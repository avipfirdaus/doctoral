#!/usr/bin/env python3
"""
leak1_c1_keyholder_leakage.py — LEAK1 (2026-12-06): what the key-holding hospital (RS) learns in C1 single-key.

Known attack, NOT a new claim (REV16-M2, `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`;
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3a). This script measures it on our own data.
It is written as a limitation of C1 that J1 (3-of-3 + Enc2Share + MPC) closes.

Attacker model
--------------
RS holds the secret key and its own database X_D (rows = records, binary carrier vectors), knows the public tau = a/b,
and decrypts slot 0 of [[Z_i]] for every record i of ONE query q (C1 single-key; Mode A/B both need every Z_i).
  Z_i = (a+b) c_i - a(|q| + |x_i|),   c_i = <q, x_i>.
1. |q| = max_i ( -Z_i/a - |x_i| )  (equality where c_i = 0); C1 policy also decrypts the recomputed |q| (w_min <= |q| <= w_max).
2. c_i = (Z_i + a(|q| + |x_i|)) / (a+b), exact, for every i.
3. Recover q in {0,1}^L from X_D q = c, sum(q) = |q|:
   (a) zero-row peeling  : every row with c_i = 0 proves q_j = 0 on supp(x_i); then ONE pass: a row whose remaining
                           candidate set has exactly c_i columns proves them all = 1.
   (b) peeling + intersection (unit propagation to a fixpoint): per row, residual r_i = c_i - #proven ones in supp(x_i);
                           r_i = 0 -> remaining candidates are 0; r_i = #candidates -> all 1; global cardinality |q|
                           (all ones found -> rest 0). Repeated until nothing changes.
   (c) exact ILP (scipy.optimize.milp / HiGHS, mip_rel_gap = 0): after (b), columns with identical patterns in X_D are
                           merged into classes (they are interchangeable), plus one aggregate for columns absent from X_D.
                           A column is "determined" iff its value is the same in EVERY binary solution; tested by
                           iteratively maximising sum(k_C) over candidate-zero classes / sum(|C| - k_C) over candidate-one
                           classes. Time-limited MILPs that do not prove optimality leave classes "undecided" (not counted).
   Soundness is asserted for every method and every query: a proven value must equal the true q_j.

Data labels: background = REAL 1000G chr22 carrier vectors (WP1b); ClinVar spike-in (case rows) = SYNTHETIC;
queries from non-case individuals = REAL vectors. No OpenFHE run here (plaintext Z; WP4 v4 showed decrypted BFV Z ==
plaintext Z, and the `wp4_test_bfv` DB variant re-uses the BFV-decrypted Z from WP4 v4 raw pairs directly).
No latency benchmark: only counts are reported; CPU kept light (single thread, run under nice).
"""
import argparse
import csv
import datetime
import gzip
import hashlib
import json
import os
import platform
import sys
import time

import numpy as np
import scipy
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SPIKE_DIR = "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06"
MANIFEST = f"{SPIKE_DIR}/manifest_SYNTHETIC.json"
CONF = "PLA2G6_M4_m2_p100"
WP4_RAW = ("experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/"
           "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06_raw_pairs.csv.gz")
VERSION = "v1"
DATE = "2026-12-06"
LABEL = "REAL_bg_SYNTHETIC_spikein"


def sha256(path):
    h = hashlib.sha256()
    with open(os.path.join(REPO, path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def centered(z, t):
    z = np.mod(z, t)
    return np.where(z > (t - 1) // 2, z - t, z)


# ----------------------------------------------------------------------------------------------- attack core
class Attack:
    """Recovery of q from (X_D, c, w) by the key holder. `active` = columns that may hold a 1 (m_j = 1)."""

    def __init__(self, XD_csr, active_mask):
        self.X = XD_csr.tocsr().astype(np.int32)
        self.XT = self.X.T.tocsr()
        self.Xc = self.X.tocsc()
        self.L = XD_csr.shape[1]
        self.active = active_mask.astype(bool)
        self.d = np.asarray(self.X.sum(axis=0)).ravel()  # carriers per column in the attacker DB

    # (a) zero-row peeling, single pass for ones
    def zero_row(self, c, w):
        val = np.full(self.L, -1, np.int8)
        val[~self.active] = 0  # policy: binary check with m_j = 0 forces these slots to 0 (REV17 M1)
        zrows = np.flatnonzero(c == 0)
        if zrows.size:
            cols = np.unique(self.X[zrows].indices)
            val[cols] = 0
        unk = (val == -1).astype(np.int32)
        n_unk = self.X @ unk
        hit = np.flatnonzero((c > 0) & (n_unk == c))
        if hit.size:
            cols = np.unique(self.X[hit].indices)
            cols = cols[val[cols] == -1]
            val[cols] = 1
        return val

    # (b) unit propagation to a fixpoint (peeling + intersection) incl. global cardinality |q|
    def propagate(self, c, w, val=None):
        if val is None:
            val = np.full(self.L, -1, np.int8)
            val[~self.active] = 0
        it = 0
        while True:
            it += 1
            changed = False
            one = (val == 1).astype(np.int32)
            unk = (val == -1).astype(np.int32)
            r = c - self.X @ one
            n_unk = self.X @ unk
            if np.any(r < 0) or np.any(r > n_unk):
                raise AssertionError("inconsistent constraints (should not happen with true c)")
            z_rows = np.flatnonzero((r == 0) & (n_unk > 0))
            if z_rows.size:
                cols = np.unique(self.X[z_rows].indices)
                cols = cols[val[cols] == -1]
                if cols.size:
                    val[cols] = 0
                    changed = True
            o_rows = np.flatnonzero((r > 0) & (r == n_unk))
            if o_rows.size:
                cols = np.unique(self.X[o_rows].indices)
                cols = cols[val[cols] == -1]
                if cols.size:
                    val[cols] = 1
                    changed = True
            R = w - int((val == 1).sum())
            U = np.flatnonzero(val == -1)
            if U.size and R == 0:
                val[U] = 0
                changed = True
            elif U.size and R == U.size:
                val[U] = 1
                changed = True
            if not changed:
                return val, it

    # (c) exact ILP on the residual problem after (b)
    def ilp(self, c, w, val_b, q_true, time_limit):
        val = val_b.copy()
        U = np.flatnonzero(val == -1)
        info = {"ilp_classes": 0, "ilp_free_cols": 0, "ilp_milps": 0, "ilp_timeouts": 0, "ilp_seconds": 0.0, "ilp_undecided_classes": 0}
        if U.size == 0:
            return val, info
        t0 = time.process_time()
        free = U[self.d[U] == 0]
        poly = U[self.d[U] > 0]
        # classes of identical columns among undetermined polymorphic columns
        groups = {}
        for j in poly:
            s, e = self.Xc.indptr[j], self.Xc.indptr[j + 1]
            key = self.Xc.indices[s:e].tobytes()
            groups.setdefault(key, []).append(j)
        classes = list(groups.values())
        nC = len(classes)
        has_free = free.size > 0
        nv = nC + (1 if has_free else 0)
        size = np.array([len(C) for C in classes] + ([free.size] if has_free else []), float)
        ktrue = np.array([int(q_true[C].sum()) for C in classes] + ([int(q_true[free].sum())] if has_free else []), float)
        info.update(ilp_classes=nC, ilp_free_cols=int(free.size))
        # equality constraints: rows touching undetermined columns, plus cardinality
        one = (val == 1).astype(np.int32)
        r = c - self.X @ one
        rowsA, colsA = [], []
        for ci, C in enumerate(classes):
            j = C[0]
            s, e = self.Xc.indptr[j], self.Xc.indptr[j + 1]
            rr = self.Xc.indices[s:e]
            rowsA.extend(rr.tolist())
            colsA.extend([ci] * rr.size)
        used_rows = np.unique(np.array(rowsA, int)) if rowsA else np.array([], int)
        remap = {int(i): k for k, i in enumerate(used_rows)}
        A = sp.coo_matrix((np.ones(len(rowsA)), ([remap[i] for i in rowsA], colsA)), shape=(used_rows.size + 1, nv)).tolil()
        A[used_rows.size, :] = 1.0
        b = np.concatenate([r[used_rows].astype(float), [float(w - one.sum())]])
        A = A.tocsr()
        assert np.allclose(A @ ktrue, b), "true q must satisfy the ILP"
        cons = LinearConstraint(A, b, b)
        bounds = Bounds(np.zeros(nv), size)
        integ = np.ones(nv)

        def solve(obj):
            info["ilp_milps"] += 1
            res = milp(obj, constraints=cons, bounds=bounds, integrality=integ,
                       options={"time_limit": time_limit, "mip_rel_gap": 0.0, "disp": False})
            optimal = res.status == 0
            if not optimal:
                info["ilp_timeouts"] += 1
            x = np.round(res.x).astype(int) if res.x is not None else None
            return optimal, x

        status = np.full(nv, -1)  # -1 undetermined, 0 determined zero, 1 determined one, 2 undecided (timeout)
        cz = [k for k in range(nv) if ktrue[k] == 0]
        co = [k for k in range(nv) if ktrue[k] == size[k]]
        while cz:
            obj = np.zeros(nv)
            obj[cz] = -1.0  # maximise sum over candidate-zero classes
            opt, x = solve(obj)
            if x is None:
                status[cz] = 2
                break
            pos = [k for k in cz if x[k] > 0]
            if not pos:
                if opt:
                    status[cz] = 0
                else:
                    status[cz] = 2
                break
            cz = [k for k in cz if x[k] == 0]
        while co:
            obj = np.zeros(nv)
            obj[co] = 1.0  # minimise sum over candidate-one classes
            opt, x = solve(obj)
            if x is None:
                status[co] = 2
                break
            low = [k for k in co if x[k] < size[k]]
            if not low:
                if opt:
                    status[co] = 1
                else:
                    status[co] = 2
                break
            co = [k for k in co if x[k] == size[k]]
        for k, C in enumerate(classes):
            if status[k] in (0, 1):
                val[C] = status[k]
        if has_free and status[nC] in (0, 1):
            val[free] = status[nC]
        info["ilp_undecided_classes"] = int((status == 2).sum())
        info["ilp_seconds"] = round(time.process_time() - t0, 3)
        return val, info


def score(val, q, active, d, sig_cols):
    """Counts for one method. Asserts soundness."""
    det = val >= 0
    wrong = det & (val != q)
    if wrong.any():
        raise AssertionError(f"UNSOUND: {int(wrong.sum())} proven values differ from the truth")
    act = active
    z_true = act & (q == 0)
    o_true = act & (q == 1)
    poly = d > 0
    out = {
        "zeros_total": int(z_true.sum()), "zeros_proven": int((z_true & (val == 0)).sum()),
        "zeros_poly_total": int((z_true & poly).sum()), "zeros_poly_proven": int((z_true & poly & (val == 0)).sum()),
        "ones_total": int(o_true.sum()), "ones_proven": int((o_true & (val == 1)).sum()),
        "ones_d0_total": int((o_true & (d == 0)).sum()), "ones_d0_proven": int((o_true & (d == 0) & (val == 1)).sum()),
        "ones_d1_total": int((o_true & (d == 1)).sum()), "ones_d1_proven": int((o_true & (d == 1) & (val == 1)).sum()),
        "ones_d2p_total": int((o_true & (d >= 2)).sum()), "ones_d2p_proven": int((o_true & (d >= 2) & (val == 1)).sum()),
        "undetermined_active": int((act & (val == -1)).sum()),
    }
    if sig_cols is not None and len(sig_cols):
        sq = [j for j in sig_cols if q[j] == 1]
        out["sig_ones_total"] = len(sq)
        out["sig_ones_proven"] = int(sum(val[j] == 1 for j in sq))
    else:
        out["sig_ones_total"] = 0
        out["sig_ones_proven"] = 0
    out["full_active"] = int(out["undetermined_active"] == 0)
    out["full_poly"] = int(((act & poly) & (val == -1)).sum() == 0)
    return out


# ----------------------------------------------------------------------------------------------- self-test
def selftest(time_limit):
    """SYNTHETIC checks: (1) c and |q| recovery algebra; (2) soundness; (3) ILP-determined set == brute force on tiny cases."""
    import itertools
    rng = np.random.default_rng(7)
    ok = 0
    for trial in range(200):
        N, L = rng.integers(3, 9), rng.integers(6, 15)
        X = (rng.random((N, L)) < rng.uniform(0.1, 0.5)).astype(np.uint8)
        X[X.sum(1) == 0, rng.integers(0, L)] = 1
        w = int(rng.integers(1, min(L, 6) + 1))
        q = np.zeros(L, np.int8)
        q[rng.choice(L, w, replace=False)] = 1
        c = X.astype(int) @ q
        a, b = 1, int(rng.integers(1, 9))
        Z = (a + b) * c - a * (w + X.sum(1))
        c_hat = (Z + a * (w + X.sum(1))) // (a + b)
        assert np.array_equal(c_hat, c)
        if (c == 0).any():
            assert int(np.max(-Z / a - X.sum(1))) == w
        active = np.ones(L, bool)
        att = Attack(sp.csr_matrix(X), active)
        va = att.zero_row(c, w)
        vb, _ = att.propagate(c, w)
        vc, _ = att.ilp(c, w, vb, q, time_limit)
        for v in (va, vb, vc):
            score(v, q, active, att.d, None)
        # brute force: the set of all binary q' with Xq' = c and sum = w
        sols = [np.array(s) for s in itertools.product([0, 1], repeat=int(L))
                if sum(s) == w and np.array_equal(X.astype(int) @ np.array(s), c)]
        S = np.array(sols)
        det = np.where(S.min(0) == S.max(0), S[0], -1)
        assert np.array_equal(det, vc), (trial, det, vc)
        ok += 1
    # larger SYNTHETIC instance: soundness + monotonicity a <= b <= c
    N, L, w = 400, 2048, 20
    p = np.clip(1.0 / rng.integers(1, 200, L), 0, 0.02)
    X = (rng.random((N, L)) < p).astype(np.uint8)
    X = X[X.sum(1) > 0]
    q = np.zeros(L, np.int8)
    q[rng.choice(L, w, replace=False)] = 1
    c = X.astype(int) @ q
    att = Attack(sp.csr_matrix(X), np.ones(L, bool))
    va = att.zero_row(c, w)
    vb, _ = att.propagate(c, w)
    vc, info = att.ilp(c, w, vb, q, time_limit)
    sa, sb, sc = (score(v, q, np.ones(L, bool), att.d, None) for v in (va, vb, vc))
    assert sa["zeros_proven"] <= sb["zeros_proven"] <= sc["zeros_proven"]
    assert sa["ones_proven"] <= sb["ones_proven"] <= sc["ones_proven"]
    print(f"SELFTEST (SYNTHETIC) OK: {ok}/200 tiny instances, ILP-determined set == brute force; "
          f"large instance N={X.shape[0]} L={L} |q|={w}: ones proven a/b/c = {sa['ones_proven']}/{sb['ones_proven']}/"
          f"{sc['ones_proven']} of {w}; zeros proven a/b/c = {sa['zeros_proven']}/{sb['zeros_proven']}/{sc['zeros_proven']}"
          f" of {sa['zeros_total']}; MILPs {info['ilp_milps']}")


# ----------------------------------------------------------------------------------------------- data
def load_rows(path):
    rows = []
    with open(os.path.join(REPO, path)) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    rd = csv.DictReader(lines, delimiter="\t")
    for r in rd:
        rows.append(r)
    return rows


def load_reserved(path):
    out = []
    with open(os.path.join(REPO, path)) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    for r in csv.DictReader(lines, delimiter="\t"):
        out.append(r)
    return out


def primary_ab(manifest, tag, t):
    role = "operational_Youden_seed0_calibrated" if t == 1032193 else "t65537_Youden_seed0_calibrated"
    for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]:
        if e["tag"] == tag and e["role"] == role and e["t"] == t:
            return int(e["a"]), int(e["b"])
    raise KeyError((tag, role, t))


def load_wp4_bfv_Z():
    """{(tier, L, query_row, record_row): Z_decrypted} for the primary tau at t = 1032193 (WP4 v4)."""
    out, ab = {}, {}
    with gzip.open(os.path.join(REPO, WP4_RAW), "rt") as f:
        for r in csv.DictReader(f):
            if r["t"] != "1032193" or r["is_primary_tau"] != "1":
                continue
            k = (r["tier"], int(r["L"]))
            ab[k] = (int(r["a"]), int(r["b"]))
            out[(r["tier"], int(r["L"]), int(r["query_row"]), int(r["record_row"]))] = (
                int(r["Z_decrypted"]), int(r["Z_plain"]))
    return out, ab


# ----------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tiers", nargs="+", default=["JPT", "EAS", "ALL"])
    ap.add_argument("--L", nargs="+", type=int, default=[4096, 8192])
    ap.add_argument("--n-real", type=int, default=50, help="REAL non-case queries per tier")
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--ilp-time-limit", type=float, default=60.0, help="seconds per MILP")
    ap.add_argument("--no-ilp", action="store_true")
    ap.add_argument("--no-rank", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out-dir", default=f"experiments/results/leak1_c1_keyholder_{LABEL}_{DATE}")
    args = ap.parse_args()

    if args.selftest:
        selftest(args.ilp_time_limit)
        return

    t_start = time.time()
    manifest = json.load(open(os.path.join(REPO, MANIFEST)))
    # --- input integrity (before)
    inputs = {}
    for tag, fi in manifest["files"].items():
        for kind in ("npy", "rows_tsv", "reserved_cols_tsv"):
            inputs[fi[kind]] = fi[kind + "_sha256"]
    inputs.update(manifest["real_inputs_sha256"])
    sha_before = {p: sha256(p) for p in inputs}
    bad = [p for p in inputs if sha_before[p] != inputs[p]]
    if bad:
        sys.exit(f"SHA-256 mismatch vs manifest before run: {bad}")
    print(f"inputs: {len(inputs)} files, SHA-256 == manifest (before run)")

    wp4Z, wp4ab = load_wp4_bfv_Z()
    out_dir = os.path.join(REPO, args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    stem = f"leak1_c1_keyholder_{LABEL}_{VERSION}_{DATE}"

    # Query individuals and hospital partition: by sample ID, fixed seed, same individuals for both L
    per_query, loci_lines, db_meta, wp4_checks = [], [], [], []
    for ti, tier in enumerate(args.tiers):
        rows_by_L = {}
        for L in args.L:
            tag = f"{tier}_L{L}"
            rows_by_L[L] = load_rows(manifest["files"][tag]["rows_tsv"])
        common = set.intersection(*[{r["sample"] for r in rows_by_L[L]} for L in args.L])
        noncase = sorted(s for s in common if all(
            next(r for r in rows_by_L[L] if r["sample"] == s)["is_case_SYNTHETIC"] == "0" for L in args.L))
        rng = np.random.default_rng(args.seed + 1000 * ti)
        real_q = sorted(rng.choice(noncase, size=min(args.n_real, len(noncase)), replace=False).tolist())
        all_samples = sorted(set().union(*[{r["sample"] for r in rows_by_L[L]} for L in args.L]))
        perm = np.random.default_rng(args.seed + 1000 * ti + 1).permutation(len(all_samples))
        hosp = {all_samples[k]: f"H{(r % 3) + 1}" for r, k in enumerate(perm)}

        for L in args.L:
            tag = f"{tier}_L{L}"
            fi = manifest["files"][tag]
            X = np.load(os.path.join(REPO, fi["npy"]))
            rows = rows_by_L[L]
            assert X.shape[0] == len(rows) and X.shape[1] == L
            mj = manifest["m_j"][tag]
            active = np.zeros(L, bool)
            for s, e, _ in mj["m_j=1"]:
                active[s:min(e, L)] = True
            assert int(active.sum()) == mj["count_m1"]
            res = load_reserved(fi["reserved_cols_tsv"])
            key2col = {r["key"]: int(r["col"]) for r in res if r["status"].startswith("SIGNATURE")}
            sig_cols = sorted(key2col.values())
            ab = {1032193: primary_ab(manifest, tag, 1032193), 65537: primary_ab(manifest, tag, 65537)}
            if (tier, L) in wp4ab:
                assert wp4ab[(tier, L)] == ab[1032193], "primary tau differs from WP4 v4 raw pairs"
            Xs = sp.csr_matrix(X)
            wx = np.asarray(X.sum(1)).ravel().astype(np.int64)
            sample_row = {r["sample"]: int(r["matrix_row"]) for r in rows}
            case_q = [int(r["matrix_row"]) for r in rows if r["is_case_SYNTHETIC"] == "1" and r["split_seed0"] == "test"]
            queries = [(qr, "case_SYNTHETIC") for qr in case_q] + [(sample_row[s], "noncase_REAL") for s in real_q]
            test_rows = [int(r["matrix_row"]) for r in rows if r["split_seed0"] == "test"]
            dbs = {"full": np.arange(X.shape[0])}
            for h in ("H1", "H2", "H3"):
                dbs[h] = np.array([int(r["matrix_row"]) for r in rows if hosp[r["sample"]] == h])
            dbs["wp4_test_bfv"] = np.array(test_rows)
            # rank over R of each DB (query row not removed; informational, compares with REV16)
            for dbn, idx in dbs.items():
                rk = None if args.no_rank else int(np.linalg.matrix_rank(X[idx].astype(np.float64)))
                db_meta.append({"tier": tier, "L": L, "db": dbn, "N_db": int(idx.size), "rank_R": rk,
                                "rank_over_L": None if rk is None else round(rk / L, 4),
                                "mean_weight": round(float(wx[idx].mean()), 2)})
            attackers = {}
            for dbn, idx in dbs.items():
                attackers[dbn] = (idx, Attack(Xs[idx], active))
            print(f"[{tag}] N={X.shape[0]} queries: {len(case_q)} case_SYNTHETIC + {len(real_q)} noncase_REAL; "
                  f"tau(t=1032193)={ab[1032193][0]}/{ab[1032193][1]} tau(t=65537)={ab[65537][0]}/{ab[65537][1]}; "
                  f"DB sizes " + ", ".join(f"{k}={v[0].size}" for k, v in attackers.items()), flush=True)
            for qr, qkind in queries:
                q = X[qr].astype(np.int8)
                w = int(q.sum())
                qsample = rows[qr]["sample"]
                for dbn, (idx0, att0) in attackers.items():
                    if dbn == "wp4_test_bfv" and qkind != "case_SYNTHETIC":
                        continue
                    keep = idx0 != qr  # the query individual is not in the attacker's DB
                    idx = idx0[keep]
                    att = att0 if keep.all() else Attack(Xs[idx], active)
                    XD = Xs[idx]
                    c_true = np.asarray(XD @ q.astype(np.int64)).ravel()
                    wD = wx[idx]
                    rec = {"tier": tier, "L": L, "query_kind": qkind, "query_row": qr, "query_sample": qsample,
                           "query_hospital": hosp[qsample], "db": dbn, "N_db": int(idx.size), "q_weight": w}
                    # --- decryption seen by the key holder, for both t
                    c_hats = {}
                    for t, (a, b) in ab.items():
                        Zp = (a + b) * c_true - a * (w + wD)
                        assert np.all(np.abs(Zp) <= (t - 1) // 2), "Guard 2"
                        if dbn == "wp4_test_bfv" and t == 1032193:
                            Zd = np.array([wp4Z[(tier, L, qr, int(i))][0] for i in idx], np.int64)
                            zp_wp4 = np.array([wp4Z[(tier, L, qr, int(i))][1] for i in idx], np.int64)
                            assert np.array_equal(zp_wp4, Zp), "plaintext Z differs from WP4 v4 Z_plain"
                            wp4_checks.append({"tier": tier, "L": L, "query_row": qr, "n_pairs": int(idx.size),
                                               "Z_decrypted_eq_plain": int(np.array_equal(Zd, Zp))})
                        else:
                            Zd = centered(Zp, t)  # what slot 0 decrypts to (Guard 2 holds)
                        w_max_est = -Zd / a - wD
                        w_hat = int(np.floor(w_max_est.max() + 1e-9))
                        num = Zd + a * (w + wD)
                        assert np.all(num % (a + b) == 0)
                        c_hat = num // (a + b)
                        c_hats[t] = c_hat
                        rec[f"tau_t{t}"] = f"{a}/{b}"
                        rec[f"w_from_max_ok_t{t}"] = int(w_hat == w)
                        rec[f"c_exact_t{t}"] = int(np.array_equal(c_hat, c_true))
                    assert np.array_equal(c_hats[1032193], c_hats[65537])
                    c = c_hats[1032193]
                    rec["records_c0"] = int((c == 0).sum())
                    rec["records_c_pos"] = int((c > 0).sum())
                    rec["q_ones_in_db_poly"] = int(((q == 1) & (att.d > 0)).sum())
                    va = att.zero_row(c, w)
                    vb, iters = att.propagate(c, w)
                    rec["propagate_iterations"] = iters
                    methods = {"a_zero_row": va, "b_peel_intersect": vb}
                    if not args.no_ilp:
                        vc, info = att.ilp(c, w, vb, q, args.ilp_time_limit)
                        methods["c_ilp"] = vc
                        rec.update(info)
                    for mname, v in methods.items():
                        s = score(v, q, active, att.d, sig_cols if qkind == "case_SYNTHETIC" else None)
                        for k, val in s.items():
                            rec[f"{mname}__{k}"] = val
                    per_query.append(rec)
                    if dbn in ("full", "H1", "wp4_test_bfv"):
                        loci_lines.append({
                            "tier": tier, "L": L, "query_kind": qkind, "query_row": qr, "db": dbn,
                            "q_support": np.flatnonzero(q).tolist(),
                            "d_support": att.d[np.flatnonzero(q)].tolist(),
                            **{f"{m}_ones_proven": np.flatnonzero((v == 1) & (q == 1)).tolist() for m, v in methods.items()},
                            **{f"{m}_zeros_proven_count": int(((v == 0) & active).sum()) for m, v in methods.items()},
                            "db_rows": idx.tolist(), "c": c.tolist()})
            print(f"[{tag}] done ({time.time() - t_start:.0f} s elapsed)", flush=True)

    # --- input integrity (after)
    sha_after = {p: sha256(p) for p in inputs}
    unchanged = all(sha_after[p] == sha_before[p] for p in inputs)
    if not unchanged:
        sys.exit("SHA-256 of inputs changed during run")

    # --- summary
    def agg(sel):
        out = {"n_queries": len(sel)}
        if not sel:
            return out
        for m in ("a_zero_row", "b_peel_intersect", "c_ilp"):
            if f"{m}__zeros_total" not in sel[0]:
                continue
            def ratio(num, den):
                N_, D_ = sum(r[f"{m}__{num}"] for r in sel), sum(r[f"{m}__{den}"] for r in sel)
                return None if D_ == 0 else round(100.0 * N_ / D_, 2)
            out[m] = {
                "zeros_proven_pct": ratio("zeros_proven", "zeros_total"),
                "zeros_poly_proven_pct": ratio("zeros_poly_proven", "zeros_poly_total"),
                "ones_proven_pct": ratio("ones_proven", "ones_total"),
                "ones_d2p_proven_pct": ratio("ones_d2p_proven", "ones_d2p_total"),
                "ones_d1_proven_pct": ratio("ones_d1_proven", "ones_d1_total"),
                "ones_d0_total": sum(r[f"{m}__ones_d0_total"] for r in sel),
                "sig_ones_proven_pct": ratio("sig_ones_proven", "sig_ones_total"),
                "ones_proven_per_query_median": float(np.median([100.0 * r[f"{m}__ones_proven"] / r[f"{m}__ones_total"]
                                                                  for r in sel])),
                "queries_full_active_pct": round(100.0 * np.mean([r[f"{m}__full_active"] for r in sel]), 2),
                "queries_full_poly_pct": round(100.0 * np.mean([r[f"{m}__full_poly"] for r in sel]), 2),
            }
        out["c_exact_all"] = int(all(r["c_exact_t1032193"] and r["c_exact_t65537"] for r in sel))
        out["w_from_max_ok_pct"] = round(100.0 * np.mean([r["w_from_max_ok_t1032193"] for r in sel]), 2)
        out["q_weight_median"] = float(np.median([r["q_weight"] for r in sel]))
        out["ones_in_db_poly_pct"] = round(100.0 * sum(r["q_ones_in_db_poly"] for r in sel) /
                                           sum(r["q_weight"] for r in sel), 2)
        out["ilp_timeouts"] = sum(r.get("ilp_timeouts", 0) for r in sel)
        out["ilp_undecided_classes"] = sum(r.get("ilp_undecided_classes", 0) for r in sel)
        return out

    summary = []
    for tier in args.tiers:
        for L in args.L:
            for qkind in ("case_SYNTHETIC", "noncase_REAL"):
                for dbset in ("full", "1RS(H1,H2,H3)", "wp4_test_bfv"):
                    names = {"full": ["full"], "1RS(H1,H2,H3)": ["H1", "H2", "H3"], "wp4_test_bfv": ["wp4_test_bfv"]}[dbset]
                    sel = [r for r in per_query if r["tier"] == tier and r["L"] == L and r["query_kind"] == qkind
                           and r["db"] in names]
                    if not sel:
                        continue
                    s = agg(sel)
                    s.update({"tier": tier, "L": L, "query_kind": qkind, "db": dbset,
                              "N_db_mean": round(float(np.mean([r["N_db"] for r in sel])), 1)})
                    summary.append(s)

    # --- write raw + summary
    cols = sorted({k for r in per_query for k in r}, key=lambda k: (k.count("__"), k))
    with gzip.open(os.path.join(out_dir, f"{stem}_per_query.csv.gz"), "wt", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols)
        wr.writeheader()
        for r in per_query:
            wr.writerow(r)
    with gzip.open(os.path.join(out_dir, f"{stem}_per_query_loci.jsonl.gz"), "wt") as f:
        for ln in loci_lines:
            f.write(json.dumps(ln) + "\n")
    flat = []
    for s in summary:
        row = {k: v for k, v in s.items() if not isinstance(v, dict)}
        for m in ("a_zero_row", "b_peel_intersect", "c_ilp"):
            if m in s:
                for k, v in s[m].items():
                    row[f"{m}__{k}"] = v
        flat.append(row)
    fcols = sorted({k for r in flat for k in r}, key=lambda k: (k.count("__"), k))
    with open(os.path.join(out_dir, f"{stem}_summary.csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=fcols)
        wr.writeheader()
        for r in flat:
            wr.writerow(r)
    meta = {
        "label": LABEL, "data_labels": {"background": "REAL (1000G chr22, WP1b)", "spike-in case rows": "SYNTHETIC",
                                        "noncase queries": "REAL"},
        "date": DATE, "version": VERSION,
        "script": "experiments/scripts/leak1_c1_keyholder_leakage.py",
        "script_sha256": sha256("experiments/scripts/leak1_c1_keyholder_leakage.py"),
        "args": vars(args), "python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__,
        "platform": platform.platform(), "wall_seconds": round(time.time() - t_start, 1),
        "inputs_sha256_before_eq_after_eq_manifest": unchanged, "inputs_sha256": sha_after,
        "wp4_raw_pairs": WP4_RAW, "wp4_raw_pairs_sha256": sha256(WP4_RAW),
        "wp4_bfv_Z_checks": {"queries": len(wp4_checks), "pairs": sum(c["n_pairs"] for c in wp4_checks),
                             "all_Z_decrypted_eq_plain": int(all(c["Z_decrypted_eq_plain"] for c in wp4_checks))},
        "db_meta": db_meta, "summary": summary,
        "note": "Known attack (REV16-M2); limitation of C1 single-key, closed in J1. Not a new claim.",
    }
    with open(os.path.join(out_dir, f"{stem}.json"), "w") as f:
        json.dump(meta, f, indent=1)
    print(f"wrote {len(per_query)} attack rows; summary rows {len(summary)}; out {args.out_dir}")
    print(f"inputs SHA-256 unchanged after run: {unchanged}; WP4 BFV-decrypted Z == plaintext Z on "
          f"{meta['wp4_bfv_Z_checks']['pairs']} pairs: {bool(meta['wp4_bfv_Z_checks']['all_Z_decrypted_eq_plain'])}")
    print(f"wall {meta['wall_seconds']} s")


if __name__ == "__main__":
    main()
