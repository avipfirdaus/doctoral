#!/usr/bin/env python3
"""
leak1_c1_keyholder_leakage_v2.py — LEAK1 v2 (2026-12-06, PATCH27 after REV27): what the key-holding hospital (RS)
learns in C1 single-key. v1 (`leak1_c1_keyholder_leakage.py`) is kept unchanged.

Known attack, NOT a new claim (REV16-M2, `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`;
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3a). Limitation of C1, closed in J1.

Changes v1 -> v2 (REV27, `internal_review/reviews/review_LEAK1_c1_keyholder_v1_2026-12-06.md`):
  K1  HiGHS MIP presolve (scipy 1.11.4) returned false "infeasible" and one false "determined" claim. v2: presolve=False;
      solver status split (0 optimal, 1 time/iteration limit -> undecided, 2 infeasible -> hard error because the true q is
      feasible, other -> hard error); every incumbent is checked (A x = b, integral, in bounds) before it is used; every
      locus that the ILP adds over method (b) is re-checked by an INDEPENDENT disaggregated MILP (one binary variable per
      column, the claimed value flipped) that must be infeasible; counts and CPU time of these checks are recorded.
  K2  The WP1b panel keeps loci polymorphic in the whole tier INCLUDING the query, so with DB = full every non-query
      column has d >= 1 and the cardinality |q| "proved" the query's private d = 0 alleles (panel artefact).
      v2 default `--free-policy external`: columns absent from the attacker DB are modelled as unobservable loci with
      unbounded capacity, so a d = 0 column can be proven 0 (when the residual is 0) but never proven 1. The v1
      behaviour is still available as `--free-policy panel` (not used for reported numbers).
  M1  `Attack.ilp()` no longer receives q_true: candidate sets come from a first feasibility MILP solved by the attacker.
      Feasibility of the true q in the attacker's model is asserted OUTSIDE the attacker (`check_truth_feasible`).
  m1  Method (b) is named "iterated unit propagation" (per-row residual rules + global |q| rule), not "intersection".
  m3  |q| from max_i(-Z_i - a|x_i|)/a in exact integer arithmetic; c_i computed from the policy-decrypted |q| AND, separately,
      from the max-formula estimate alone (c_exact_from_max: attacker that never decrypts [[|q|]]); a > 1 tested (extra tau a = 2).
  m2/m4  per-query median [IQR]; full_poly vs full_active kept separate; split calib/test documented in the report.

Attacker: RS holds sk, its own DB X_D (query individual excluded), the public tau = a/b, and decrypts slot 0 of [[Z_i]]
for every record of ONE query. Z_i = (a+b) c_i - a(|q| + |x_i|), c_i = <q, x_i>.
Methods: (a) zero-row peeling (one pass for ones), (b) iterated unit propagation to a fixpoint, (c) exact ILP
(scipy.optimize.milp / HiGHS, presolve off, mip_rel_gap 0) over classes of identical columns.
Data labels: background REAL (1000G chr22, WP1b); spike-in case rows SYNTHETIC; non-case queries REAL.
No latency benchmark (CPU seconds of the ILP/verification are bookkeeping only).
"""
import argparse
import csv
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
WP4_RAW = ("experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/"
           "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06_raw_pairs.csv.gz")
VERSION = "v2"
DATE = "2026-12-06"
LABEL = "REAL_bg_SYNTHETIC_spikein"
MILP_OPTS = {"presolve": False, "mip_rel_gap": 0.0, "disp": False}
METHODS = ("a_zero_row", "b_unit_propagation", "c_ilp")


def sha256(path):
    h = hashlib.sha256()
    with open(os.path.join(REPO, path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def centered(z, t):
    z = np.mod(z, t)
    return np.where(z > (t - 1) // 2, z - t, z)


class SolverError(RuntimeError):
    pass


def run_milp(obj, cons, bounds, integ, time_limit, stats):
    """Solve one MILP; returns (status, x). status 0 optimal, 1 limit. Raises on infeasible/other."""
    stats["milps"] += 1
    res = milp(obj, constraints=cons, bounds=bounds, integrality=integ, options=dict(MILP_OPTS, time_limit=time_limit))
    stats["status_counts"][str(res.status)] = stats["status_counts"].get(str(res.status), 0) + 1
    if res.status == 2:
        raise SolverError(f"solver reported INFEASIBLE on a system that has a solution: {res.message}")
    if res.status not in (0, 1):
        raise SolverError(f"unexpected solver status {res.status}: {res.message}")
    x = None
    if res.x is not None:
        x = np.round(res.x).astype(np.int64)
        if not np.allclose(res.x, x, atol=1e-6):
            raise SolverError("non-integral incumbent")
        A, lb, ub = cons.A, cons.lb, cons.ub
        if not (np.array_equal(A @ x, lb) and np.array_equal(lb, ub)) or np.any(x < bounds.lb) or np.any(x > bounds.ub):
            raise SolverError("incumbent violates A x = b or bounds")
    if res.status == 1:
        stats["time_limit_hits"] += 1
    return res.status, x


# ----------------------------------------------------------------------------------------------- attacker
class Attack:
    """Key holder's recovery of q from (X_D, c, |q|). Never sees q. `active` = slots with m_j = 1."""

    def __init__(self, XD_csr, active_mask, free_policy="external"):
        assert free_policy in ("external", "panel")
        self.X = XD_csr.tocsr().astype(np.int64)
        self.Xc = self.X.tocsc()
        self.L = XD_csr.shape[1]
        self.active = active_mask.astype(bool)
        self.d = np.asarray(self.X.sum(axis=0)).ravel()
        self.policy = free_policy

    def _init_val(self):
        val = np.full(self.L, -1, np.int8)
        val[~self.active] = 0  # binary check with m_j = 0 forces these slots to 0 (REV17 M1)
        return val

    # (a) zero-row peeling; one pass for ones
    def zero_row(self, c):
        val = self._init_val()
        zrows = np.flatnonzero(c == 0)
        if zrows.size:
            val[np.unique(self.X[zrows].indices)] = 0
        n_unk = self.X @ (val == -1).astype(np.int64)
        hit = np.flatnonzero((c > 0) & (n_unk == c))
        if hit.size:
            cols = np.unique(self.X[hit].indices)
            val[cols[val[cols] == -1]] = 1
        return val

    # (b) iterated unit propagation (per-row residual rules + global |q| rule) to a fixpoint
    def propagate(self, c, w):
        val = self._init_val()
        it = 0
        while True:
            it += 1
            changed = False
            r = c - self.X @ (val == 1).astype(np.int64)
            n_unk = self.X @ (val == -1).astype(np.int64)
            if np.any(r < 0) or np.any(r > n_unk):
                raise AssertionError("inconsistent constraints")
            for rows, v in ((np.flatnonzero((r == 0) & (n_unk > 0)), 0), (np.flatnonzero((r > 0) & (r == n_unk)), 1)):
                if rows.size:
                    cols = np.unique(self.X[rows].indices)
                    cols = cols[val[cols] == -1]
                    if cols.size:
                        val[cols] = v
                        changed = True
            R = w - int((val == 1).sum())
            U = np.flatnonzero(val == -1)
            if U.size and R == 0:
                val[U] = 0
                changed = True
            elif U.size and R == U.size and self.policy == "panel":
                # only valid if the panel columns are ALL possible query loci (v1 behaviour, K2 artefact)
                val[U] = 1
                changed = True
            if not changed:
                return val, it

    def build_model(self, c, w, val):
        """Residual ILP after `val`: classes of identical undetermined polymorphic columns + one free aggregate."""
        U = np.flatnonzero(val == -1)
        free = U[self.d[U] == 0]
        poly = U[self.d[U] > 0]
        groups = {}
        for j in poly:
            s, e = self.Xc.indptr[j], self.Xc.indptr[j + 1]
            groups.setdefault(self.Xc.indices[s:e].tobytes(), []).append(int(j))
        classes = list(groups.values())
        R = w - int((val == 1).sum())
        has_free = free.size > 0 or (self.policy == "external" and R > 0)
        nC = len(classes)
        nv = nC + (1 if has_free else 0)
        size = [len(C) for C in classes]
        if has_free:
            size.append(R if self.policy == "external" else int(free.size))  # external: unbounded unobserved loci
        r = c - self.X @ (val == 1).astype(np.int64)
        rowsA, colsA = [], []
        for ci, C in enumerate(classes):
            j = C[0]
            rr = self.Xc.indices[self.Xc.indptr[j]:self.Xc.indptr[j + 1]]
            rowsA.extend(rr.tolist())
            colsA.extend([ci] * rr.size)
        used = np.unique(np.array(rowsA, np.int64)) if rowsA else np.array([], np.int64)
        remap = {int(i): k for k, i in enumerate(used)}
        A = sp.coo_matrix((np.ones(len(rowsA), np.int64), ([remap[i] for i in rowsA], colsA)),
                          shape=(used.size + 1, nv)).tolil()
        A[used.size, :] = 1
        A = A.tocsr()
        b = np.concatenate([r[used], [R]]).astype(np.int64)
        return {"A": A, "b": b, "classes": classes, "free": free, "has_free": has_free, "size": np.array(size, np.int64),
                "nC": nC, "nv": nv}

    # (c) exact ILP; no ground truth
    def ilp(self, c, w, val_b, time_limit):
        val = val_b.copy()
        stats = {"milps": 0, "time_limit_hits": 0, "status_counts": {}}
        info = {"ilp_classes": 0, "ilp_free_cols": 0, "ilp_undecided_classes": 0, "ilp_cpu_s": 0.0}
        if not (val == -1).any():
            info.update(ilp_milps=0, ilp_time_limit_hits=0, ilp_status_counts="{}")
            return val, info, None
        t0 = time.process_time()
        M = self.build_model(c, w, val)
        nv, size, nC = M["nv"], M["size"], M["nC"]
        info.update(ilp_classes=nC, ilp_free_cols=int(M["free"].size))
        cons = LinearConstraint(M["A"], M["b"], M["b"])
        bounds = Bounds(np.zeros(nv), size.astype(float))
        integ = np.ones(nv)
        status = np.full(nv, -1)  # -1 undetermined, 0 zero, 1 one, 2 undecided (time limit)
        st, k0 = run_milp(np.zeros(nv), cons, bounds, integ, time_limit, stats)  # attacker's own feasible point
        if k0 is None:
            status[:] = 2
        else:
            cz = [k for k in range(nv) if k0[k] == 0]
            co = [k for k in range(nv) if k0[k] == size[k] and not (M["has_free"] and k == nC and self.policy == "external")]
            while cz:
                obj = np.zeros(nv)
                obj[cz] = -1.0
                st, x = run_milp(obj, cons, bounds, integ, time_limit, stats)
                if x is None:
                    status[cz] = 2
                    break
                pos = [k for k in cz if x[k] > 0]
                if not pos:
                    status[cz] = 0 if st == 0 else 2
                    break
                cz = [k for k in cz if x[k] == 0]
            while co:
                obj = np.zeros(nv)
                obj[co] = 1.0
                st, x = run_milp(obj, cons, bounds, integ, time_limit, stats)
                if x is None:
                    status[co] = 2
                    break
                low = [k for k in co if x[k] < size[k]]
                if not low:
                    status[co] = 1 if st == 0 else 2
                    break
                co = [k for k in co if x[k] == size[k]]
        for k, C in enumerate(M["classes"]):
            if status[k] in (0, 1):
                val[C] = status[k]
        if M["has_free"] and status[nC] in (0, 1) and M["free"].size:
            val[M["free"]] = status[nC]
        info["ilp_undecided_classes"] = int((status == 2).sum())
        info["ilp_milps"] = stats["milps"]
        info["ilp_time_limit_hits"] = stats["time_limit_hits"]
        info["ilp_status_counts"] = json.dumps(stats["status_counts"], sort_keys=True)
        info["ilp_cpu_s"] = round(time.process_time() - t0, 3)
        return val, info, M

    # independent check of every locus that the ILP added over (b): disaggregated per-column MILP, claim flipped
    def verify(self, c, w, val_b, val_c, time_limit):
        claims = np.flatnonzero((val_b == -1) & (val_c >= 0))
        out = {"verify_loci": int(claims.size), "verify_failures": 0, "verify_undecided": 0, "verify_milps": 0,
               "verify_cpu_s": 0.0}
        if claims.size == 0:
            return out
        t0 = time.process_time()
        U = np.flatnonzero(val_b == -1)
        free = U[self.d[U] == 0]
        poly = U[self.d[U] > 0]
        R = w - int((val_b == 1).sum())
        has_free = free.size > 0 or (self.policy == "external" and R > 0)
        npv = poly.size
        nv = npv + (1 if has_free else 0)
        sub = self.Xc[:, poly].tocsr()
        r = c - self.X @ (val_b == 1).astype(np.int64)
        rows = np.flatnonzero(np.diff(sub.indptr) > 0)
        A = sp.vstack([sp.hstack([sub[rows], sp.csr_matrix((rows.size, nv - npv))]) if nv > npv else sub[rows],
                       sp.csr_matrix(np.ones((1, nv)))]).tocsr()
        b = np.concatenate([r[rows], [R]]).astype(np.int64)
        cons = LinearConstraint(A, b, b)
        ub = np.ones(nv)
        if has_free:
            ub[-1] = R if self.policy == "external" else free.size
        integ = np.ones(nv)
        pos = {int(j): k for k, j in enumerate(poly)}
        stats = {"milps": 0, "time_limit_hits": 0, "status_counts": {}}
        free_set = set(int(j) for j in free)
        free_done = False
        for j in claims:
            j = int(j)
            lb_, ub_ = np.zeros(nv), ub.copy()
            if j in pos:
                k = pos[j]
                if val_c[j] == 1:
                    ub_[k] = 0
                else:
                    lb_[k] = 1
            elif j in free_set:
                if free_done:  # free loci are interchangeable; one flipped check covers all of them
                    continue
                free_done = True
                if val_c[j] == 1:
                    if self.policy == "external":
                        raise AssertionError("free locus claimed 1 under external policy")
                    ub_[-1] = free.size - 1  # panel policy: not all free loci are 1
                else:
                    lb_[-1] = 1
            else:
                continue
            res = milp(np.zeros(nv), constraints=cons, bounds=Bounds(lb_, ub_), integrality=integ,
                       options=dict(MILP_OPTS, time_limit=time_limit))
            stats["milps"] += 1
            if res.status == 2:
                continue  # flipped value impossible: claim confirmed
            if res.status == 0:
                out["verify_failures"] += 1  # an alternative binary q exists: claim is false
            else:
                out["verify_undecided"] += 1
        out["verify_milps"] = stats["milps"]
        out["verify_cpu_s"] = round(time.process_time() - t0, 3)
        return out


# ----------------------------------------------------------------------------------------------- evaluation (uses truth)
def check_truth_feasible(M, q, val_b, policy):
    """Outside the attacker: the true q must satisfy the attacker's residual ILP (documents M1)."""
    if M is None:
        return
    k = [int(q[C].sum()) for C in M["classes"]]
    if M["has_free"]:
        k.append(int(q[M["free"]].sum()))
    k = np.array(k, np.int64)
    assert np.array_equal(M["A"] @ k, M["b"]) and np.all(k <= M["size"]), "true q infeasible in attacker model"


def score(val, q, active, d, sig_cols):
    det = val >= 0
    if (det & (val != q)).any():
        raise AssertionError(f"UNSOUND: {int((det & (val != q)).sum())} proven values differ from the truth")
    z_true, o_true, poly = active & (q == 0), active & (q == 1), d > 0
    out = {
        "zeros_total": int(z_true.sum()), "zeros_proven": int((z_true & (val == 0)).sum()),
        "zeros_poly_total": int((z_true & poly).sum()), "zeros_poly_proven": int((z_true & poly & (val == 0)).sum()),
        "ones_total": int(o_true.sum()), "ones_proven": int((o_true & (val == 1)).sum()),
        "ones_poly_total": int((o_true & poly).sum()), "ones_poly_proven": int((o_true & poly & (val == 1)).sum()),
        "ones_d0_total": int((o_true & (d == 0)).sum()), "ones_d0_proven": int((o_true & (d == 0) & (val == 1)).sum()),
        "ones_d1_total": int((o_true & (d == 1)).sum()), "ones_d1_proven": int((o_true & (d == 1) & (val == 1)).sum()),
        "ones_d2p_total": int((o_true & (d >= 2)).sum()), "ones_d2p_proven": int((o_true & (d >= 2) & (val == 1)).sum()),
        "undetermined_active": int((active & (val == -1)).sum()),
    }
    sq = [j for j in (sig_cols or []) if q[j] == 1]
    out["sig_ones_total"] = len(sq)
    out["sig_ones_proven"] = int(sum(val[j] == 1 for j in sq))
    out["full_active"] = int(out["undetermined_active"] == 0)
    out["full_poly"] = int((active & poly & (val == -1)).sum() == 0)
    return out


def recover_from_Z(Zd, wD, a, b, w_policy):
    """Attacker algebra in exact integers.
    w_hat_num = max_i(-Z_i - a|x_i|) = a|q| - (a+b) c_min  (so w_hat = |q| iff some record has c_i = 0).
    c_policy: c from the |q| that the C1 policy decrypts anyway (w_min <= |q| <= w_max check).
    c_max: c from w_hat only (attacker that never decrypts [[|q|]]); None when w_hat is not an integer."""
    num = -Zd - a * wD
    w_hat_num = int(num.max())
    cnum = Zd + a * (w_policy + wD)
    assert not np.any(cnum % (a + b)), "c from policy |q| must be integral"
    c_policy = cnum // (a + b)
    c_max = None
    if w_hat_num % a == 0:
        cm = Zd + a * (w_hat_num // a + wD)
        if not np.any(cm % (a + b)):
            c_max = cm // (a + b)
    return w_hat_num, c_policy, c_max


# ----------------------------------------------------------------------------------------------- self-test
def selftest(time_limit):
    """SYNTHETIC: algebra (a = 1 and a > 1, c_min >= 1 cases), soundness, ILP-determined set == brute force under both
    free policies (external emulated by extra all-zero columns), and the verifier never rejects a correct claim."""
    import itertools
    from math import gcd
    rng = np.random.default_rng(7)
    n_ok = n_cmin = n_a2 = 0
    for trial in range(240):
        N, L = int(rng.integers(3, 9)), int(rng.integers(6, 14))
        X = (rng.random((N, L)) < rng.uniform(0.1, 0.6)).astype(np.uint8)
        for i in np.flatnonzero(X.sum(1) == 0):
            X[i, rng.integers(0, L)] = 1
        w = int(rng.integers(1, min(L, 6) + 1))
        q = np.zeros(L, np.int8)
        q[rng.choice(L, w, replace=False)] = 1
        c = X.astype(np.int64) @ q
        a = int(rng.integers(1, 4))
        b = int(rng.integers(a, 12))
        while gcd(a, b) != 1:
            b += 1
        n_a2 += a > 1
        wx = X.sum(1).astype(np.int64)
        Z = (a + b) * c - a * (w + wx)
        w_hat_num, c_hat, c_max = recover_from_Z(Z, wx, a, b, w)
        assert np.array_equal(c_hat, c)
        if (c == 0).any():
            assert w_hat_num == a * w and c_max is not None and np.array_equal(c_max, c)
        else:
            n_cmin += 1
            assert w_hat_num < a * w  # max formula under-estimates when no disjoint record exists
            assert c_max is None or not np.array_equal(c_max, c)
        active = np.ones(L, bool)
        for policy in ("panel", "external"):
            att = Attack(sp.csr_matrix(X), active, policy)
            va = att.zero_row(c)
            vb, _ = att.propagate(c, w)
            vc, info, M = att.ilp(c, w, vb, time_limit)
            check_truth_feasible(M, q, vb, policy)
            for v in (va, vb, vc):
                score(v, q, active, att.d, None)
            ver = att.verify(c, w, vb, vc, time_limit)
            assert ver["verify_failures"] == 0 and ver["verify_undecided"] == 0
            Xb = X if policy == "panel" else np.hstack([X, np.zeros((N, w), np.uint8)])
            Lb = Xb.shape[1]
            sols = []
            for comb in itertools.combinations(range(Lb), w):
                s_ = np.zeros(Lb, np.int64)
                s_[list(comb)] = 1
                if np.array_equal(Xb.astype(np.int64) @ s_, c):
                    sols.append(s_)
            sols = np.array(sols)
            det = np.where(sols.min(0) == sols.max(0), sols[0], -1)[:L]
            assert np.array_equal(det, vc), (trial, policy, det, vc)
        n_ok += 1
    print(f"SELFTEST (SYNTHETIC) OK: {n_ok}/240 tiny instances x 2 free policies: ILP-determined set == brute force, "
          f"verifier 0 rejections; a > 1 in {n_a2} instances; no disjoint record (max-formula under-estimate, policy |q| "
          f"fallback) in {n_cmin} instances")


# ----------------------------------------------------------------------------------------------- data helpers
def load_tsv(path):
    with open(os.path.join(REPO, path)) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def primary_ab(manifest, tag, t):
    role = "operational_Youden_seed0_calibrated" if t == 1032193 else "t65537_Youden_seed0_calibrated"
    for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]:
        if e["tag"] == tag and e["role"] == role and e["t"] == t:
            return int(e["a"]), int(e["b"])
    raise KeyError((tag, role, t))


def load_wp4_bfv_Z():
    out, ab = {}, {}
    with gzip.open(os.path.join(REPO, WP4_RAW), "rt") as f:
        for r in csv.DictReader(f):
            if r["t"] != "1032193" or r["is_primary_tau"] != "1":
                continue
            ab[(r["tier"], int(r["L"]))] = (int(r["a"]), int(r["b"]))
            out[(r["tier"], int(r["L"]), int(r["query_row"]), int(r["record_row"]))] = (int(r["Z_decrypted"]),
                                                                                       int(r["Z_plain"]))
    return out, ab


def pct(n, d):
    return None if d == 0 else round(100.0 * n / d, 2)


# ----------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tiers", nargs="+", default=["JPT", "EAS", "ALL"])
    ap.add_argument("--L", nargs="+", type=int, default=[4096, 8192])
    ap.add_argument("--n-real", type=int, default=50)
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--ilp-time-limit", type=float, default=60.0)
    ap.add_argument("--free-policy", choices=["external", "panel"], default="external")
    ap.add_argument("--dbs", nargs="+", default=["full", "H1", "H2", "H3", "wp4_test_bfv"])
    ap.add_argument("--query-rows", nargs="*", type=int, default=None, help="small tests: restrict to these matrix rows")
    ap.add_argument("--max-queries", type=int, default=None, help="small tests: first N queries per tier x L")
    ap.add_argument("--no-rank", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out-dir", default=f"experiments/results/leak1_c1_keyholder_{LABEL}_{DATE}")  # same folder as v1; v1 files go to _archive after v2 passes
    args = ap.parse_args()
    if args.selftest:
        selftest(args.ilp_time_limit)
        return

    t_start = time.time()
    manifest = json.load(open(os.path.join(REPO, MANIFEST)))
    inputs = dict(manifest["real_inputs_sha256"])
    for fi in manifest["files"].values():
        for kind in ("npy", "rows_tsv", "reserved_cols_tsv"):
            inputs[fi[kind]] = fi[kind + "_sha256"]
    sha_before = {p: sha256(p) for p in inputs}
    bad = [p for p in inputs if sha_before[p] != inputs[p]]
    if bad:
        sys.exit(f"SHA-256 mismatch vs manifest before run: {bad}")
    wp4_sha = sha256(WP4_RAW)
    print(f"inputs: {len(inputs)} files, SHA-256 == manifest (before run); WP4 raw pairs sha256 {wp4_sha[:16]}")
    wp4Z, wp4ab = load_wp4_bfv_Z()
    out_dir = os.path.join(REPO, args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    stem = f"leak1_c1_keyholder_{LABEL}_{VERSION}_{DATE}"

    per_query, loci_lines, db_meta, wp4_checks = [], [], [], []
    TIER_INDEX = {"JPT": 0, "EAS": 1, "ALL": 2}  # fixed, so the query sample does not depend on --tiers order (= v1 run)
    for tier in args.tiers:
        ti = TIER_INDEX[tier]
        # query sample and hospital partition always use BOTH panels (4096, 8192), whatever --L is (= v1 full run)
        rows_by_L = {L: load_tsv(manifest["files"][f"{tier}_L{L}"]["rows_tsv"]) for L in (4096, 8192)}
        common = set.intersection(*[{r["sample"] for r in rows_by_L[L]} for L in rows_by_L])
        case_of = {L: {r["sample"]: r["is_case_SYNTHETIC"] for r in rows_by_L[L]} for L in rows_by_L}
        noncase = sorted(s for s in common if all(case_of[L][s] == "0" for L in rows_by_L))
        real_q = sorted(np.random.default_rng(args.seed + 1000 * ti).choice(
            noncase, size=min(args.n_real, len(noncase)), replace=False).tolist())
        all_samples = sorted(set().union(*[{r["sample"] for r in rows_by_L[L]} for L in rows_by_L]))
        perm = np.random.default_rng(args.seed + 1000 * ti + 1).permutation(len(all_samples))
        hosp = {all_samples[k]: f"H{(r % 3) + 1}" for r, k in enumerate(perm)}
        for L in args.L:
            tag = f"{tier}_L{L}"
            fi = manifest["files"][tag]
            X = np.load(os.path.join(REPO, fi["npy"]))
            rows = rows_by_L[L]
            assert X.shape == (len(rows), L)
            active = np.zeros(L, bool)
            for s, e, _ in manifest["m_j"][tag]["m_j=1"]:
                active[s:min(e, L)] = True
            assert int(active.sum()) == manifest["m_j"][tag]["count_m1"]
            sig_cols = sorted(int(r["col"]) for r in load_tsv(fi["reserved_cols_tsv"]) if r["status"].startswith("SIGNATURE"))
            ab = {"t1032193": (1032193,) + primary_ab(manifest, tag, 1032193),
                  "t65537": (65537,) + primary_ab(manifest, tag, 65537)}
            a0, b0 = ab["t1032193"][1:]
            ab["t1032193_a2"] = (1032193, 2, 2 * b0 + 1)  # extra a > 1 check (m3); gcd(2, odd) = 1
            for k_, (t, a, b) in ab.items():
                assert max(2 * a * 500, (b - a) * 500) <= (t - 1) // 2, f"Guard 2 fails for {k_}"
            if (tier, L) in wp4ab:
                assert wp4ab[(tier, L)] == (a0, b0)
            Xs = sp.csr_matrix(X)
            wx = np.asarray(X.sum(1)).ravel().astype(np.int64)
            sample_row = {r["sample"]: int(r["matrix_row"]) for r in rows}
            queries = ([(int(r["matrix_row"]), "case_SYNTHETIC") for r in rows
                        if r["is_case_SYNTHETIC"] == "1" and r["split_seed0"] == "test"] +
                       [(sample_row[s], "noncase_REAL") for s in real_q])
            if args.query_rows is not None:
                queries = [qq for qq in queries if qq[0] in set(args.query_rows)]
            if args.max_queries is not None:
                queries = queries[:args.max_queries]
            dbs_all = {"full": np.arange(X.shape[0]),
                       **{h: np.array([int(r["matrix_row"]) for r in rows if hosp[r["sample"]] == h]) for h in ("H1", "H2", "H3")},
                       "wp4_test_bfv": np.array([int(r["matrix_row"]) for r in rows if r["split_seed0"] == "test"])}
            dbs = {k: v for k, v in dbs_all.items() if k in args.dbs}
            for dbn, idx in dbs.items():
                da = np.asarray(Xs[idx].sum(0)).ravel()[active]
                db_meta.append({"tier": tier, "L": L, "db": dbn, "N_db": int(idx.size),
                                "rank_R": None if args.no_rank else int(np.linalg.matrix_rank(X[idx].astype(np.float64))),
                                "mean_weight": round(float(wx[idx].mean()), 2),
                                "active_cols": int(active.sum()), "active_d0_frac": round(float((da == 0).mean()), 4),
                                "active_d1_frac": round(float((da == 1).mean()), 4),
                                "active_d2p_frac": round(float((da >= 2).mean()), 4)})
            print(f"[{tag}] N={X.shape[0]} queries={len(queries)} tau={a0}/{b0} (t=1032193), "
                  f"{ab['t65537'][1]}/{ab['t65537'][2]} (t=65537), 2/{2 * b0 + 1} (a>1 check); DBs "
                  + ", ".join(f"{k}={v.size}" for k, v in dbs.items()), flush=True)
            for qr, qkind in queries:
                q = X[qr].astype(np.int8)
                w = int(q.sum())
                for dbn, idx0 in dbs.items():
                    if dbn == "wp4_test_bfv" and qkind != "case_SYNTHETIC":
                        continue
                    idx = idx0[idx0 != qr]
                    att = Attack(Xs[idx], active, args.free_policy)
                    c_true = np.asarray(Xs[idx] @ q.astype(np.int64)).ravel()
                    wD = wx[idx]
                    rec = {"tier": tier, "L": L, "query_kind": qkind, "query_row": qr, "query_sample": rows[qr]["sample"],
                           "query_split_seed0": rows[qr]["split_seed0"], "query_hospital": hosp[rows[qr]["sample"]],
                           "db": dbn, "N_db": int(idx.size), "q_weight": w, "free_policy": args.free_policy}
                    c_by = {}
                    for k_, (t, a, b) in ab.items():
                        Zp = (a + b) * c_true - a * (w + wD)
                        if dbn == "wp4_test_bfv" and k_ == "t1032193":
                            pairs = [wp4Z[(tier, L, qr, int(i))] for i in idx]
                            Zd = np.array([p[0] for p in pairs], np.int64)
                            assert np.array_equal(np.array([p[1] for p in pairs], np.int64), Zp)
                            wp4_checks.append({"tier": tier, "L": L, "query_row": qr, "n_pairs": int(idx.size),
                                               "Z_decrypted_eq_plain": int(np.array_equal(Zd, Zp))})
                        else:
                            Zd = centered(Zp, t)
                        w_hat_num, c_hat, c_max = recover_from_Z(Zd, wD, a, b, w)
                        rec[f"tau_{k_}"] = f"{a}/{b}"
                        rec[f"w_from_max_ok_{k_}"] = int(w_hat_num == a * w)
                        rec[f"c_exact_{k_}"] = int(np.array_equal(c_hat, c_true))
                        rec[f"c_exact_from_max_{k_}"] = int(c_max is not None and np.array_equal(c_max, c_true))
                        c_by[k_] = c_hat
                    assert all(np.array_equal(c_by[k], c_by["t1032193"]) for k in c_by)
                    c = c_by["t1032193"]
                    rec["records_c0"] = int((c == 0).sum())
                    rec["c_min"] = int(c.min()) if c.size else None
                    # LD-identical columns among the query's d>=2 alleles (m1 diagnostic)
                    pat = {}
                    for j in np.flatnonzero(active & (att.d > 0)):
                        key = att.Xc.indices[att.Xc.indptr[j]:att.Xc.indptr[j + 1]].tobytes()
                        pat[key] = pat.get(key, 0) + 1
                    rec["q_ones_d2p_in_identical_class"] = int(sum(
                        pat[att.Xc.indices[att.Xc.indptr[j]:att.Xc.indptr[j + 1]].tobytes()] >= 2
                        for j in np.flatnonzero((q == 1) & (att.d >= 2))))
                    va = att.zero_row(c)
                    vb, iters = att.propagate(c, w)
                    rec["propagate_iterations"] = iters
                    vc, info, M = att.ilp(c, w, vb, args.ilp_time_limit)
                    check_truth_feasible(M, q, vb, args.free_policy)
                    rec.update(info)
                    ver = att.verify(c, w, vb, vc, args.ilp_time_limit)
                    rec.update(ver)
                    if ver["verify_failures"]:
                        raise AssertionError(f"verification found a false ILP claim: {tag} {dbn} q{qr}")
                    methods = {"a_zero_row": va, "b_unit_propagation": vb, "c_ilp": vc}
                    for mname, v in methods.items():
                        s = score(v, q, active, att.d, sig_cols if qkind == "case_SYNTHETIC" else None)
                        if args.free_policy == "external":
                            assert s["ones_d0_proven"] == 0, "K2 guard: a d = 0 locus was proven 1"
                        for k, val in s.items():
                            rec[f"{mname}__{k}"] = val
                    per_query.append(rec)
                    if dbn in ("full", "H1", "wp4_test_bfv"):
                        loci_lines.append({
                            "tier": tier, "L": L, "query_kind": qkind, "query_row": qr, "db": dbn,
                            "q_support": np.flatnonzero(q).tolist(), "d_support": att.d[np.flatnonzero(q)].tolist(),
                            **{f"{m}_ones_proven": np.flatnonzero((v == 1) & (q == 1)).tolist() for m, v in methods.items()},
                            **{f"{m}_zeros_proven_count": int(((v == 0) & active).sum()) for m, v in methods.items()},
                            "ilp_added_loci_verified": int(ver["verify_loci"]),
                            "db_rows": idx.tolist(), "c": c.tolist()})
            print(f"[{tag}] done ({time.time() - t_start:.0f} s elapsed)", flush=True)

    sha_after = {p: sha256(p) for p in inputs}
    unchanged = all(sha_after[p] == sha_before[p] for p in inputs)
    if not unchanged:
        sys.exit("SHA-256 of inputs changed during run")

    def agg(sel):
        out = {"n_queries": len(sel)}
        for m in METHODS:
            def ratio(num, den):
                return pct(sum(r[f"{m}__{num}"] for r in sel), sum(r[f"{m}__{den}"] for r in sel))
            perq = [100.0 * r[f"{m}__ones_proven"] / r[f"{m}__ones_total"] for r in sel]
            perq_poly = [100.0 * r[f"{m}__ones_poly_proven"] / r[f"{m}__ones_poly_total"]
                         for r in sel if r[f"{m}__ones_poly_total"]]
            out[m] = {
                "zeros_proven_pct": ratio("zeros_proven", "zeros_total"),
                "zeros_poly_proven_pct": ratio("zeros_poly_proven", "zeros_poly_total"),
                "ones_proven_pct": ratio("ones_proven", "ones_total"),
                "ones_poly_proven_pct": ratio("ones_poly_proven", "ones_poly_total"),
                "ones_d2p_proven_pct": ratio("ones_d2p_proven", "ones_d2p_total"),
                "ones_d1_proven_pct": ratio("ones_d1_proven", "ones_d1_total"),
                "ones_d0_proven": sum(r[f"{m}__ones_d0_proven"] for r in sel),
                "sig_ones_proven_pct": ratio("sig_ones_proven", "sig_ones_total"),
                "ones_per_query_median": round(float(np.median(perq)), 2),
                "ones_per_query_q1": round(float(np.percentile(perq, 25)), 2),
                "ones_per_query_q3": round(float(np.percentile(perq, 75)), 2),
                "ones_poly_per_query_median": round(float(np.median(perq_poly)), 2) if perq_poly else None,
                "queries_full_active_pct": round(100.0 * np.mean([r[f"{m}__full_active"] for r in sel]), 2),
                "queries_full_poly_pct": round(100.0 * np.mean([r[f"{m}__full_poly"] for r in sel]), 2),
            }
        tot = sum(r["q_weight"] for r in sel)
        out.update({
            "c_exact_all": int(all(r[f"c_exact_{k}"] for r in sel for k in ("t1032193", "t65537", "t1032193_a2"))),
            "c_exact_from_max_pct": round(100.0 * np.mean([min(r[f"c_exact_from_max_{k}"] for k in
                                                                ("t1032193", "t65537", "t1032193_a2")) for r in sel]), 2),
            "w_from_max_ok_pct_t1032193": round(100.0 * np.mean([r["w_from_max_ok_t1032193"] for r in sel]), 2),
            "w_from_max_ok_pct_t65537": round(100.0 * np.mean([r["w_from_max_ok_t65537"] for r in sel]), 2),
            "w_from_max_ok_pct_a2": round(100.0 * np.mean([r["w_from_max_ok_t1032193_a2"] for r in sel]), 2),
            "q_weight_median": float(np.median([r["q_weight"] for r in sel])),
            "q_ones_d0_share_pct": pct(sum(r["c_ilp__ones_d0_total"] for r in sel), tot),
            "q_ones_d1_share_pct": pct(sum(r["c_ilp__ones_d1_total"] for r in sel), tot),
            "q_ones_d2p_share_pct": pct(sum(r["c_ilp__ones_d2p_total"] for r in sel), tot),
            "q_ones_d2p_identical_class_pct": pct(sum(r["q_ones_d2p_in_identical_class"] for r in sel),
                                                  sum(r["c_ilp__ones_d2p_total"] for r in sel)),
            "records_c0_min": min(r["records_c0"] for r in sel),
            "ilp_milps": sum(r["ilp_milps"] for r in sel),
            "ilp_time_limit_hits": sum(r["ilp_time_limit_hits"] for r in sel),
            "ilp_undecided_classes": sum(r["ilp_undecided_classes"] for r in sel),
            "verify_loci": sum(r["verify_loci"] for r in sel),
            "verify_milps": sum(r["verify_milps"] for r in sel),
            "verify_failures": sum(r["verify_failures"] for r in sel),
            "verify_undecided": sum(r["verify_undecided"] for r in sel),
            "verify_cpu_s": round(sum(r["verify_cpu_s"] for r in sel), 2),
        })
        return out

    summary = []
    groups = {"full": ["full"], "1RS(H1,H2,H3)": ["H1", "H2", "H3"], "wp4_test_bfv": ["wp4_test_bfv"]}
    for tier in args.tiers:
        for L in args.L:
            for qkind in ("case_SYNTHETIC", "noncase_REAL"):
                for g, names in groups.items():
                    sel = [r for r in per_query if r["tier"] == tier and r["L"] == L and r["query_kind"] == qkind
                           and r["db"] in names]
                    if sel:
                        s = agg(sel)
                        s.update({"tier": tier, "L": L, "query_kind": qkind, "db": g,
                                  "N_db_mean": round(float(np.mean([r["N_db"] for r in sel])), 1)})
                        summary.append(s)

    cols = sorted({k for r in per_query for k in r}, key=lambda k: (k.count("__"), k))
    with gzip.open(os.path.join(out_dir, f"{stem}_per_query.csv.gz"), "wt", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols)
        wr.writeheader()
        wr.writerows(per_query)
    with gzip.open(os.path.join(out_dir, f"{stem}_per_query_loci.jsonl.gz"), "wt") as f:
        for ln in loci_lines:
            f.write(json.dumps(ln) + "\n")
    flat = []
    for s in summary:
        row = {k: v for k, v in s.items() if not isinstance(v, dict)}
        for m in METHODS:
            for k, v in s[m].items():
                row[f"{m}__{k}"] = v
        flat.append(row)
    fcols = sorted({k for r in flat for k in r}, key=lambda k: (k.count("__"), k))
    with open(os.path.join(out_dir, f"{stem}_summary.csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=fcols)
        wr.writeheader()
        wr.writerows(flat)
    meta = {
        "label": LABEL, "data_labels": {"background": "REAL (1000G chr22, WP1b)", "spike-in case rows": "SYNTHETIC",
                                        "noncase queries": "REAL"},
        "date": DATE, "version": VERSION, "script": "experiments/scripts/leak1_c1_keyholder_leakage_v2.py",
        "script_sha256": sha256("experiments/scripts/leak1_c1_keyholder_leakage_v2.py"), "args": vars(args),
        "milp_options": MILP_OPTS, "python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__,
        "platform": platform.platform(), "wall_seconds": round(time.time() - t_start, 1),
        "inputs_sha256_before_eq_after_eq_manifest": unchanged, "inputs_sha256": sha_after,
        "wp4_raw_pairs": WP4_RAW, "wp4_raw_pairs_sha256": wp4_sha,
        "wp4_bfv_Z_checks": {"queries": len(wp4_checks), "pairs": sum(c["n_pairs"] for c in wp4_checks),
                             "all_Z_decrypted_eq_plain": int(all(c["Z_decrypted_eq_plain"] for c in wp4_checks))},
        "db_meta": db_meta, "summary": summary,
        "note": "Known attack (REV16-M2); limitation of C1 single-key, closed in J1. Not a new claim.",
    }
    with open(os.path.join(out_dir, f"{stem}.json"), "w") as f:
        json.dump(meta, f, indent=1)
    tot_v = sum(r["verify_loci"] for r in per_query)
    print(f"wrote {len(per_query)} attack rows; summary rows {len(summary)}; out {args.out_dir}")
    print(f"inputs SHA-256 unchanged: {unchanged}; WP4 BFV Z == plaintext on {meta['wp4_bfv_Z_checks']['pairs']} pairs: "
          f"{bool(meta['wp4_bfv_Z_checks']['all_Z_decrypted_eq_plain'])}")
    print(f"ILP: {sum(r['ilp_milps'] for r in per_query)} MILPs, time-limit hits "
          f"{sum(r['ilp_time_limit_hits'] for r in per_query)}, undecided classes "
          f"{sum(r['ilp_undecided_classes'] for r in per_query)}; verification: {tot_v} ILP-added loci, "
          f"{sum(r['verify_milps'] for r in per_query)} MILPs, failures {sum(r['verify_failures'] for r in per_query)}, "
          f"undecided {sum(r['verify_undecided'] for r in per_query)}, CPU {sum(r['verify_cpu_s'] for r in per_query):.1f} s")
    print(f"wall {meta['wall_seconds']} s")


if __name__ == "__main__":
    main()
