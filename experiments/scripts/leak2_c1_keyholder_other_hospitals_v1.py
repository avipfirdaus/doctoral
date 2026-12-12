#!/usr/bin/env python3
"""
leak2_c1_keyholder_other_hospitals_v1.py — LEAK2 v1 (2026-12-07): what the key-holder hospital (KH) learns in C1
single-key about the patients of the OTHER two hospitals (brief `research_management/task_specs/LEAK2_keyholder_other_hospitals.md`;
review `internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md`, Mayor B).

Not a new attack claim: a counting / linear-algebra consequence of C1's single-key model, written as a limitation
of C1 that J1 (no party decrypts Z_i) closes.

Model. M = 3 hospitals encrypt their records under the KH public key; the KH decrypts slot 0 of [[Z_i]] for every
record i of every query: Z_i = (a+b) c_i - a(|q| + |x_i|), c_i = <q, x_i>. The KH knows a, b and |q| (decrypted at the
query-policy step; LEAK1 v2 also recovers |q| from its own DB in 1,500/1,500 queries). For a record of another hospital
the KH does not know |x_i|, so it knows only V_i = Z_i + a|q| = (a+b) c_i - a |x_i|. Guard 2 holds for every tau used,
so the decrypted centred value is the integer Z_i (checked).

Measured, per query and per other-hospital record: the set S of integer pairs (c, w) with (a+b)c - a w = V_i,
0 <= c <= min(|q|, w), 1 <= w <= w_max, for
  * w_max = 500 (policy bound, Guard 1/2), w_max = max |x| of the tier panel after planting (stronger prior), and
    w_max = max |x| of the KH's own records (realistic prior; can exclude the truth -> counted separately);
  * one tau = the Youden tau calibrated on that seed's calibration split (WP4a v2 tau_runs, t = 1032193), and
  * two taus on the same q: Youden tau + each other distinct (a, b) of the WP4 list (manifest, t = 1032193).
Analytic check (Prop. 1): S = {(c_i + a k, |x_i| + (a+b) k) : k in an integer interval containing 0}; |S| = 1 iff
k = +1 and k = -1 are both infeasible; a + b >= w_max is sufficient. Prop. 2: two distinct taus give a linear system with
determinant a1 b2 - a2 b1 != 0, so (c_i, |x_i|) is unique. Both are checked against the enumeration on every record.
Optional upper bound (--alleles): if the KH also knew the seed's test queries q exactly (e.g. a colluding clinician),
iterated unit propagation (LEAK1 v2 `Attack.propagate`, unchanged) over the known c_i of all test queries and |x_i|
proves alleles of x_i; every proven value is checked against the truth.

Data. Background REAL (1000G chr22 carrier vectors, WP1b); spike-in case rows SYNTHETIC (ClinVar PLA2G6 M=4, m=2,
p=1.0). Seeds 0..19 are rebuilt with the UNCHANGED functions of `experiments/scripts/wp4a_plaintext_similarity_v2.py`
(global_split, choose_cases, plant_pattern, reserved_block). Checks: seed 0 inner products / weights equal the exported
`X_*_seed0` matrices; every seed's Youden tau applied to the rebuilt test pairs reproduces WP4a's test TP/FP/FN/TN.
Hospital partition = LEAK1 v2 rule (perm seed 20261206 + 1000*tier_index + 1 over the sorted kept samples, H1..H3).
KH = H1; "other" = H2 + H3. DB = the seed's test split (WP4 DB; primary) and, secondary, the full tier panel.
Plaintext only; no encryption; no latency numbers.
"""
import argparse
import csv
import gzip
import hashlib
import importlib.util
import json
import os
import platform
import sys
import time
from collections import Counter

import numpy as np
import scipy.sparse as sp

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SPIKE_DIR = "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06"
MANIFEST = f"{SPIKE_DIR}/manifest_SYNTHETIC.json"
WP4A_SCRIPT = "experiments/scripts/wp4a_plaintext_similarity_v2.py"
LEAK1_SCRIPT = "experiments/scripts/leak1_c1_keyholder_leakage_v2.py"
TAU_RUNS = ("experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/"
            "wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv")
REAL_DIR = "data/processed/wp1b_carrier_REAL_2026-12-01"
LOCI_CSV = "experiments/results/wp1b_carrier_REAL_2026-12-01/clinvar_gm_loci_REAL.csv"
PRIMARY = "PLA2G6_M4_m2_p100"
T = 1032193
W_POLICY = 500
LEAK1_SEED = 20261206
TIER_INDEX = {"JPT": 0, "EAS": 1, "ALL": 2}
VERSION, DATE, LABEL = "v1", "2026-12-07", "REAL_bg_SYNTHETIC_spikein"


def load_module(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(REPO, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha256(path):
    h = hashlib.sha256()
    with open(os.path.join(REPO, path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def centered(z, t=T):
    z = np.mod(z, t)
    return np.where(z > (t - 1) // 2, z - t, z)


# --------------------------------------------------------------------------------------- solution sets
def solution_grid(V, a, b, wq, wmax):
    """valid[i, c] = True iff (c, w) with w = ((a+b)c - V_i)/a is an admissible solution; also returns w."""
    c = np.arange(wq + 1, dtype=np.int64)[None, :]
    num = (a + b) * c - V[:, None]
    ok = (num % a) == 0
    w = num // a
    ok &= (w >= 1) & (w <= wmax) & (c <= w)
    return ok, w


def prop1_unique(c, w, a, b, wq, wmax):
    """Prop. 1: unique iff neither neighbour k = +1 nor k = -1 is admissible (feasible k form an interval)."""
    up = (c + a <= wq) & (w + a + b <= wmax)                       # c + a <= w + a + b holds since c <= w
    dn = (c - a >= 0) & (w - a - b >= 1) & (c - a <= w - a - b)
    return ~(up | dn)


def joint_count(V1, a1, b1, V2, a2, b2, wq, wmax):
    ok1, w1 = solution_grid(V1, a1, b1, wq, wmax)
    ok2, w2 = solution_grid(V2, a2, b2, wq, wmax)
    ok = ok1 & ok2 & (w1 == w2)
    return ok, w1


def brute_force_set(V, a, b, wq, wmax):
    return [(c, w) for c in range(wq + 1) for w in range(max(c, 1), wmax + 1) if (a + b) * c - a * w == V]


def selftest():
    rng = np.random.default_rng(11)
    n = 0
    for _ in range(4000):
        a = int(rng.integers(1, 6)); b = int(rng.integers(a, 60))
        if np.gcd(a, b) != 1:
            continue
        wmax = int(rng.integers(5, 80)); wq = int(rng.integers(1, wmax + 1))
        w = int(rng.integers(1, wmax + 1)); c = int(rng.integers(0, min(wq, w) + 1))
        V = (a + b) * c - a * w
        S = brute_force_set(V, a, b, wq, wmax)
        ok, ww = solution_grid(np.array([V]), a, b, wq, wmax)
        S2 = [(int(k), int(ww[0, k])) for k in np.flatnonzero(ok[0])]
        assert S == S2, (a, b, wq, wmax, c, w, S, S2)
        assert (c, w) in S
        assert bool(prop1_unique(np.array([c]), np.array([w]), a, b, wq, wmax)[0]) == (len(S) == 1)
        ks = sorted((cc - c) // a for cc, _ in S)
        assert ks == list(range(ks[0], ks[-1] + 1)) and 0 in ks          # interval in k
        if a + b >= wmax:
            assert len(S) == 1
        a2 = int(rng.integers(1, 6)); b2 = int(rng.integers(a2, 60))
        if np.gcd(a2, b2) == 1 and a * b2 != a2 * b:
            V2 = (a2 + b2) * c - a2 * w
            okj, wj = joint_count(np.array([V]), a, b, np.array([V2]), a2, b2, wq, wmax)
            J = [(int(k), int(wj[0, k])) for k in np.flatnonzero(okj[0])]
            assert J == [(c, w)], (J, c, w)
        n += 1
    print(f"selftest OK: {n} random instances (enumeration == brute force, truth in S, Prop. 1 == |S|=1, "
          f"k-interval, a+b>=w_max => unique, two distinct taus => unique and equal to truth)")


# --------------------------------------------------------------------------------------- helpers
def read_tsv(rel):
    with open(os.path.join(REPO, rel)) as f:
        return list(csv.DictReader([ln for ln in f if not ln.startswith("#")], delimiter="\t"))


def med_rng(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return {"median": round(float(np.median(v)), 4), "min": round(float(np.min(v)), 4), "max": round(float(np.max(v)), 4),
            "n": len(v)}


def pct(n, d):
    return None if d == 0 else 100.0 * n / d


def crosscheck(out_dir):
    """Independent path for seed 0, DB = test: exported pairs_test TSV + rows TSV (LEAK1 partition re-derived from the
    rows TSV), pure-Python brute force over (c, w); compared with the main run's per-query CSV."""
    manifest = json.load(open(os.path.join(REPO, MANIFEST)))
    stem = f"leak2_c1_keyholder_other_hospitals_{LABEL}_{VERSION}_{DATE}"
    main_rows = {}
    with gzip.open(os.path.join(REPO, out_dir, f"{stem}_per_query.csv.gz"), "rt") as f:
        for r in csv.DictReader(f):
            if r["seed"] == "0" and r["db"] == "test":
                main_rows[(r["tier"], int(r["L"]), int(r["query_row"]))] = r
    n_cmp = n_pairs = 0
    for tier in TIER_INDEX:
        ti = TIER_INDEX[tier]
        rows = {L: read_tsv(manifest["files"][f"{tier}_L{L}"]["rows_tsv"]) for L in (4096, 8192)}
        samples = sorted(set().union(*[{r["sample"] for r in rows[L]} for L in rows]))
        perm = np.random.default_rng(LEAK1_SEED + 1000 * ti + 1).permutation(len(samples))
        h = {samples[k]: (r % 3) + 1 for r, k in enumerate(perm)}
        for L in (4096, 8192):
            tag = f"{tier}_L{L}"
            a = b = None
            for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]:
                if e["tag"] == tag and e["role"] == "operational_Youden_seed0_calibrated" and e["t"] == T:
                    a, b = int(e["a"]), int(e["b"])
            hosp_row = {int(r["matrix_row"]): h[r["sample"]] for r in rows[L]}
            wts = [int(r["weight"]) for r in rows[L]]
            test_w = [wts[i] for i, r in enumerate(rows[L]) if r["split_seed0"] == "test"]
            kh_w = [wts[i] for i, r in enumerate(rows[L]) if r["split_seed0"] == "test" and h[r["sample"]] == 1]
            tier_wmax, kh_wmax = max(wts), max(kh_w)
            byq = {}
            for r in read_tsv(manifest["files"][tag]["pairs_test_tsv"]):
                byq.setdefault(int(r["query_row"]), []).append(r)
            for qrow, prs in byq.items():
                cnt = {"w500": 0, "tiermax": 0, "khmax": 0}
                for r in prs:
                    if hosp_row[int(r["record_row"])] == 1:
                        continue
                    c, wq, wd = int(r["inter"]), int(r["wq"]), int(r["wd"])
                    V = (a + b) * c - a * (wq + wd) + a * wq
                    n_pairs += 1
                    for pname, wmax in (("w500", W_POLICY), ("tiermax", tier_wmax), ("khmax", kh_wmax)):
                        if wd > wmax:
                            continue
                        S = brute_force_set(V, a, b, wq, wmax)
                        assert (c, wd) in S
                        cnt[pname] += int(len(S) == 1)
                m = main_rows[(tier, L, qrow)]
                for pname in cnt:
                    if int(m[f"{pname}_unique"]) != cnt[pname]:
                        sys.exit(f"crosscheck MISMATCH {tag} q{qrow} {pname}: main {m[pname + '_unique']} vs {cnt[pname]}")
                if (int(m["a"]), int(m["b"])) != (a, b) or int(m["tier_wmax"]) != tier_wmax or int(m["kh_wmax"]) != kh_wmax:
                    sys.exit(f"crosscheck MISMATCH {tag} q{qrow}: tau or priors differ")
                n_cmp += 1
    print(f"crosscheck OK: seed 0, DB = test, {n_cmp} queries / {n_pairs} other-hospital pairs; brute force from the exported "
          f"pairs_test TSVs == main-run unique counts for w_max in {{500, tier max, KH max}}; tau and priors equal")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--tiers", nargs="+", default=["JPT", "EAS", "ALL"])
    ap.add_argument("--L", nargs="+", type=int, default=[4096, 8192])
    ap.add_argument("--dbs", nargs="+", default=["test", "full"])
    ap.add_argument("--no-alleles", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--crosscheck", action="store_true", help="independent seed-0 check against an existing main run")
    ap.add_argument("--out-dir", default=f"experiments/results/leak2_c1_keyholder_other_hospitals_{LABEL}_{DATE}")
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if args.crosscheck:
        crosscheck(args.out_dir)
        return

    t0 = time.time()
    wp4a = load_module(WP4A_SCRIPT, "wp4a_v2")
    leak1 = load_module(LEAK1_SCRIPT, "leak1_v2")
    manifest = json.load(open(os.path.join(REPO, MANIFEST)))
    inputs = {}
    for fi in manifest["files"].values():
        for kind in ("npy", "rows_tsv", "reserved_cols_tsv", "pairs_test_tsv"):
            if kind in fi:
                inputs[fi[kind]] = fi[kind + "_sha256"]
    bad = [p for p in inputs if sha256(p) != inputs[p]]
    if bad:
        sys.exit(f"SHA-256 mismatch vs manifest: {bad}")
    other_inputs = {p: sha256(p) for p in (TAU_RUNS, WP4A_SCRIPT, LEAK1_SCRIPT, LOCI_CSV)}
    print(f"inputs: {len(inputs)} exported files == manifest SHA-256; tau_runs {other_inputs[TAU_RUNS][:16]}", flush=True)

    # REAL background + ClinVar (load_real checks SHA-256 against the WP1b REAL manifest)
    man_real, R, data, cv, real_hashes = wp4a.load_real(os.path.join(REPO, REAL_DIR))
    sigs = wp4a.build_signatures(cv, os.path.join(REPO, LOCI_CSV))
    names = list(sigs)
    ci_primary = names.index(PRIMARY)
    sig = sigs[PRIMARY]
    all_samples = data["ALL_L8192"]["all_samples"]
    print(f"REAL WP1b loaded (R = {R}); primary config {PRIMARY} = CONFIGS index {ci_primary}", flush=True)

    # per-seed Youden tau and WP4a test confusion counts
    tau = {}
    with open(os.path.join(REPO, TAU_RUNS)) as f:
        for r in csv.DictReader(f):
            if r["config"] == PRIMARY and r["objective"] == "Youden" and r["t"] == str(T):
                tau[(r["tier"], int(r["L"]), int(r["seed"]))] = {
                    "a": int(r["a"]), "b": int(r["b"]),
                    "conf": tuple(int(r[k]) for k in ("test_TP", "test_FP", "test_FN", "test_TN"))}
    ab_list = {}
    for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]:
        if e["t"] == T and e["guard2_ok"]:
            tags = [f"{ti}_L{L}" for ti in TIER_INDEX for L in (4096, 8192)] if e["tag"] == "every tier x L" else [e["tag"]]
            for tg in tags:
                ab_list.setdefault(tg, set()).add((int(e["a"]), int(e["b"])))

    # hospital partition: LEAK1 v2 rule
    hosp = {}
    for tier in args.tiers:
        ti = TIER_INDEX[tier]
        kept_union = sorted(set().union(*[{s["sample"] for s in data[f"{tier}_L{L}"]["kept"]} for L in (4096, 8192)]))
        rows_union = sorted(set().union(*[{r["sample"] for r in read_tsv(manifest["files"][f"{tier}_L{L}"]["rows_tsv"])}
                                          for L in (4096, 8192)]))
        assert kept_union == rows_union, "kept samples differ from exported rows"
        perm = np.random.default_rng(LEAK1_SEED + 1000 * ti + 1).permutation(len(kept_union))
        hosp[tier] = {kept_union[k]: (r % 3) + 1 for r, k in enumerate(perm)}

    bg = {}
    for tier in args.tiers:
        for L in args.L:
            d = data[f"{tier}_L{L}"]
            bg[(tier, L)] = (np.asarray(d["Xb"], dtype=np.float32), np.asarray(d["Xb"], dtype=np.uint8).sum(1).astype(np.int64))

    per_query, per_record_seed, allele_rows, checks = [], [], [], []
    size_hist = {}          # (tier, L, db, prior) -> Counter of |S|
    wrong = Counter()
    for seed in range(args.seeds):
        split = wp4a.global_split(all_samples, seed)
        for tier in args.tiers:
            cases = wp4a.choose_cases(data, tier, split, seed, 10)
            case_ids = cases["calib"] + cases["test"]
            for L in args.L:
                tag = f"{tier}_L{L}"
                d = data[tag]
                kept = d["kept"]
                N = len(kept)
                row_of = {x["sample"]: i for i, x in enumerate(kept)}
                sp_arr = np.array([split[x["sample"]] for x in kept])
                case_idx = np.array([row_of[c] for c in case_ids])
                is_case = np.zeros(N, bool)
                is_case[case_idx] = True
                pat = wp4a.plant_pattern(sig, case_ids, seed, tier, ci_primary)
                Rm, _, _ = wp4a.reserved_block(sig, d, cv[tier], pat)
                Xf, wbg = bg[(tier, L)]
                Rf = Rm.astype(np.int64)
                inter = (Xf[case_idx] @ Xf.T).astype(np.int64) + Rf[case_idx] @ Rf.T        # 20 x N exact
                w_all = wbg + Rf.sum(1)
                tier_wmax = int(w_all.max())
                h_of = np.array([hosp[tier][x["sample"]] for x in kept])
                test_q = [k for k, c in enumerate(case_ids) if split[c] == "test"]
                # ---- check 1 (seed 0): rebuilt == exported matrix
                if seed == 0:
                    X = np.load(os.path.join(REPO, manifest["files"][tag]["npy"]))
                    Xe = X.astype(np.int64)
                    ok_c = np.array_equal(Xe[case_idx] @ Xe.T, inter)
                    ok_w = np.array_equal(Xe.sum(1), w_all)
                    rows0 = read_tsv(manifest["files"][tag]["rows_tsv"])
                    ok_rows = ([r["sample"] for r in rows0] == [x["sample"] for x in kept] and
                               [r["split_seed0"] for r in rows0] == sp_arr.tolist() and
                               [r["is_case_SYNTHETIC"] == "1" for r in rows0] == is_case.tolist())
                    checks.append({"check": "seed0_rebuild_equals_export", "tag": tag, "ok": bool(ok_c and ok_w and ok_rows)})
                    if not (ok_c and ok_w and ok_rows):
                        sys.exit(f"{tag}: rebuilt seed 0 differs from the exported matrix")
                # ---- check 2 (every seed): Youden tau on rebuilt test pairs == WP4a test confusion
                tz = tau[(tier, L, seed)]
                a, b = tz["a"], tz["b"]
                assert np.gcd(a, b) == 1 and max(2 * a * W_POLICY, (b - a) * W_POLICY) <= (T - 1) // 2
                recs_test = np.nonzero(sp_arr == "test")[0]
                TP = FP = FN = TN = 0
                for k in test_q:
                    rr = recs_test[recs_test != case_idx[k]]
                    pred = (a + b) * inter[k, rr] - a * (w_all[case_idx[k]] + w_all[rr]) >= 0
                    y = is_case[rr]
                    TP += int((pred & y).sum()); FP += int((pred & ~y).sum())
                    FN += int((~pred & y).sum()); TN += int((~pred & ~y).sum())
                ok_conf = (TP, FP, FN, TN) == tz["conf"]
                checks.append({"check": "youden_conf_equals_wp4a", "tag": tag, "seed": seed, "ok": bool(ok_conf)})
                if not ok_conf:
                    sys.exit(f"{tag} seed {seed}: rebuilt test confusion {(TP, FP, FN, TN)} != WP4a {tz['conf']}")
                others_tau = sorted(ab_list[tag] - {(a, b)})
                dbs = {"test": recs_test, "full": np.arange(N)}
                for dbn in args.dbs:
                    idx = dbs[dbn]
                    kh_idx = idx[h_of[idx] == 1]
                    kh_wmax = int(w_all[kh_idx].max())
                    oth_all = idx[h_of[idx] != 1]
                    learned_w = np.zeros(N, bool)           # |x_i| learned uniquely in >= 1 test query (prior = tier max)
                    pair_rows = []                          # (record indices) per test query, for the c-via-|x| count
                    for k in test_q:
                        qrow = case_idx[k]
                        rr = oth_all[oth_all != qrow]
                        c, w = inter[k, rr], w_all[rr]
                        wq = int(w_all[qrow])
                        Z = (a + b) * c - a * (wq + w)
                        Zd = centered(Z)
                        assert np.array_equal(Zd, Z), "wrap-around"
                        V = Zd + a * wq                                       # what the KH knows per record
                        rec = {"seed": seed, "tier": tier, "L": L, "db": dbn, "query_row": int(qrow),
                               "query_sample": case_ids[k], "q_weight": wq, "a": a, "b": b, "n_other": int(rr.size),
                               "tier_wmax": tier_wmax, "kh_wmax": kh_wmax, "n_c_ge1_true": int((c >= 1).sum())}
                        for pname, wmax in (("w500", W_POLICY), ("tiermax", tier_wmax), ("khmax", kh_wmax)):
                            ok, wg = solution_grid(V, a, b, wq, wmax)
                            cnt = ok.sum(1)
                            in_prior = w <= wmax
                            truth_in = ok[np.arange(rr.size), c] & in_prior
                            if not np.array_equal(truth_in, in_prior):
                                raise AssertionError("truth admissible but missing from S")
                            uniq = cnt == 1
                            cu = np.argmax(ok, axis=1)
                            wu = wg[np.arange(rr.size), cu]
                            n_wrong = int((uniq & ((cu != c) | (wu != w))).sum())
                            wrong[pname] += n_wrong
                            p1 = prop1_unique(c, w, a, b, wq, wmax)
                            if not np.array_equal(p1[in_prior], uniq[in_prior]):
                                raise AssertionError("Prop. 1 disagrees with enumeration")
                            rec[f"{pname}_unique"] = int((uniq & in_prior).sum())
                            rec[f"{pname}_unique_c_ge1"] = int((uniq & in_prior & (c >= 1)).sum())
                            rec[f"{pname}_c_ge1_certain"] = int((in_prior & (cnt > 0) & ~ok[:, 0] & (c >= 1)).sum())
                            rec[f"{pname}_truth_excluded"] = int((~in_prior).sum())
                            rec[f"{pname}_unique_wrong"] = n_wrong
                            # attacker GUESS (not a proof): take the smallest-w element of S (= smallest c)
                            rec[f"{pname}_minw_guess_correct"] = int((in_prior & (cu == c) & (wu == w)).sum())
                            rec[f"{pname}_minw_guess_correct_c_ge1"] = int((in_prior & (cu == c) & (wu == w) & (c >= 1)).sum())
                            rec[f"{pname}_prop1_suff_apb_ge_wmax"] = int(a + b >= wmax)
                            size_hist.setdefault((tier, L, dbn, pname), Counter()).update(cnt[in_prior].tolist())
                            if pname == "tiermax":
                                learned_w[rr[uniq]] = True
                                pair_rows.append(rr)
                        # two taus on the same q (prior w_max = 500)
                        n2u, n2w = [], 0
                        for (a2, b2) in others_tau:
                            Z2 = centered((a2 + b2) * c - a2 * (wq + w))
                            assert np.array_equal(Z2, (a2 + b2) * c - a2 * (wq + w))
                            okj, wj = joint_count(V, a, b, Z2 + a2 * wq, a2, b2, wq, W_POLICY)
                            cntj = okj.sum(1)
                            cuj = np.argmax(okj, axis=1)
                            n2w += int(((cntj == 1) & ((cuj != c) | (wj[np.arange(rr.size), cuj] != w))).sum())
                            n2u.append(int((cntj == 1).sum()))
                            # closed form (Prop. 2, Cramer) must give the truth: det = a*b2 - a2*b != 0
                            det = a * b2 - a2 * b
                            V2 = Z2 + a2 * wq
                            assert det != 0
                            num_c, num_w = a * V2 - a2 * V, (a + b) * V2 - (a2 + b2) * V
                            if not (np.all(num_c % det == 0) and np.array_equal(num_c // det, c)
                                    and np.all(num_w % det == 0) and np.array_equal(num_w // det, w)):
                                raise AssertionError("Prop. 2 closed form disagrees with the truth")
                        wrong["two_tau"] += n2w
                        rec["two_tau_n_pairs"] = len(others_tau)
                        rec["two_tau_unique_min"] = min(n2u) if n2u else None
                        rec["two_tau_unique_all"] = int(all(u == rr.size for u in n2u)) if n2u else None
                        rec["two_tau_wrong"] = n2w
                        per_query.append(rec)
                    oth_nq = np.setdiff1d(oth_all, case_idx[test_q])
                    # |x_i| does not depend on q: once learned in one query, c_i = (V_i + a|x_i|)/(a+b) follows in every query
                    n_pairs_seed = sum(int(r_.size) for r_ in pair_rows)
                    n_pairs_c_via_w = sum(int(learned_w[r_].sum()) for r_ in pair_rows)
                    per_record_seed.append({"seed": seed, "tier": tier, "L": L, "db": dbn, "n_other_records": int(oth_nq.size),
                                            "w_learned_in_ge1_query_tiermax": int(learned_w[oth_nq].sum()),
                                            "pairs": n_pairs_seed, "pairs_c_determined_via_learned_w": n_pairs_c_via_w})
                    # ---- allele inference upper bound (KH also knows the test queries exactly)
                    if not args.no_alleles and dbn == "test":
                        active = np.zeros(L, bool)
                        for s_, e_, _ in manifest["m_j"][tag]["m_j=1"]:
                            active[s_:min(e_, L)] = True
                        Xq = np.concatenate([np.asarray(d["Xb"][case_idx[test_q]], np.uint8), np.zeros((len(test_q), R), np.uint8)], 1)
                        Xq[:, d["Lbg"]:d["Lbg"] + sig["M"]] = Rm[case_idx[test_q]]
                        att = leak1.Attack(sp.csr_matrix(Xq), active, "external")
                        ones_tot = ones_pr = zeros_pr = full = 0
                        rec_any_one = 0
                        for i in oth_nq:
                            xi = np.concatenate([np.asarray(d["Xb"][i], np.int8), np.zeros(R, np.int8)])
                            xi[d["Lbg"]:d["Lbg"] + sig["M"]] = Rm[i]
                            ci = (Xq.astype(np.int64) @ xi.astype(np.int64))
                            assert np.array_equal(ci, inter[test_q, i])
                            val, _ = att.propagate(ci, int(w_all[i]))
                            det_ = val >= 0
                            if (det_ & (val != xi)).any():
                                raise AssertionError("UNSOUND allele claim")
                            o = (xi == 1) & active
                            ones_tot += int(o.sum()); ones_pr += int((o & (val == 1)).sum())
                            zeros_pr += int(((xi == 0) & active & (val == 0)).sum())
                            rec_any_one += int((o & (val == 1)).any())
                            full += int(not (active & (val == -1)).any())
                        allele_rows.append({"seed": seed, "tier": tier, "L": L, "n_other_records": int(oth_nq.size),
                                            "n_queries": len(test_q), "x_ones_total": ones_tot, "x_ones_proven": ones_pr,
                                            "x_zeros_proven": zeros_pr, "records_with_ge1_one_proven": rec_any_one,
                                            "records_fully_determined": full})
            print(f"seed {seed:2d} {tier} done ({time.time() - t0:.0f} s)", flush=True)

    # ------------------------------------------------------------------- aggregate
    summary = []
    for tier in args.tiers:
        for L in args.L:
            for dbn in args.dbs:
                rows = [r for r in per_query if r["tier"] == tier and r["L"] == L and r["db"] == dbn]
                bys = {}
                for r in rows:
                    bys.setdefault(r["seed"], []).append(r)
                ent = {"tier": tier, "L": L, "db": dbn, "n_seeds": len(bys), "queries": len(rows),
                       "pairs": int(sum(r["n_other"] for r in rows)),
                       "tau_b_range": [min(r["b"] for r in rows), max(r["b"] for r in rows)],
                       "tau_a_values": sorted({r["a"] for r in rows}),
                       "tier_wmax_range": [min(r["tier_wmax"] for r in rows), max(r["tier_wmax"] for r in rows)],
                       "kh_wmax_range": [min(r["kh_wmax"] for r in rows), max(r["kh_wmax"] for r in rows)],
                       "seeds_apb_ge_w500": sum(int(v[0]["w500_prop1_suff_apb_ge_wmax"]) for v in bys.values()),
                       "seeds_apb_ge_tiermax": sum(int(v[0]["tiermax_prop1_suff_apb_ge_wmax"]) for v in bys.values())}
                for pname in ("w500", "tiermax", "khmax"):
                    def ps(key, den_key="n_other"):
                        return [pct(sum(r[key] for r in v), sum(r[den_key] if isinstance(den_key, str) else 0 for r in v))
                                for v in bys.values()]
                    ent[f"{pname}_unique_pct"] = med_rng(ps(f"{pname}_unique"))
                    ent[f"{pname}_unique_c_ge1_pct_of_pairs"] = med_rng(ps(f"{pname}_unique_c_ge1"))
                    ent[f"{pname}_unique_c_ge1_pct_of_c_ge1"] = med_rng(ps(f"{pname}_unique_c_ge1", "n_c_ge1_true"))
                    ent[f"{pname}_c_ge1_certain_pct_of_c_ge1"] = med_rng(ps(f"{pname}_c_ge1_certain", "n_c_ge1_true"))
                    ent[f"{pname}_truth_excluded_pct"] = med_rng(ps(f"{pname}_truth_excluded"))
                    ent[f"{pname}_minw_guess_correct_pct"] = med_rng(ps(f"{pname}_minw_guess_correct"))
                    ent[f"{pname}_minw_guess_correct_c_ge1_pct_of_c_ge1"] = med_rng(ps(f"{pname}_minw_guess_correct_c_ge1", "n_c_ge1_true"))
                    ent[f"{pname}_unique_wrong_total"] = int(sum(r[f"{pname}_unique_wrong"] for r in rows))
                    h = size_hist.get((tier, L, dbn, pname), Counter())
                    tot = sum(h.values())
                    ent[f"{pname}_size_hist_pct"] = {str(s): round(100.0 * n / tot, 3) for s, n in sorted(h.items())} if tot else {}
                ent["c_ge1_true_pct_of_pairs"] = med_rng([pct(sum(r["n_c_ge1_true"] for r in v), sum(r["n_other"] for r in v))
                                                          for v in bys.values()])
                ent["two_tau_pairs_per_query"] = sorted({r["two_tau_n_pairs"] for r in rows})
                ent["two_tau_queries_all_pairs_unique_pct"] = round(100.0 * np.mean([r["two_tau_unique_all"] for r in rows]), 3)
                ent["two_tau_wrong_total"] = int(sum(r["two_tau_wrong"] for r in rows))
                pr = [r for r in per_record_seed if r["tier"] == tier and r["L"] == L and r["db"] == dbn]
                ent["records_w_learned_ge1_query_tiermax_pct"] = med_rng([pct(r["w_learned_in_ge1_query_tiermax"], r["n_other_records"]) for r in pr])
                ent["pairs_c_determined_via_learned_w_tiermax_pct"] = med_rng([pct(r["pairs_c_determined_via_learned_w"], r["pairs"]) for r in pr])
                ent["n_other_records_range"] = [min(r["n_other_records"] for r in pr), max(r["n_other_records"] for r in pr)]
                if dbn == "test":
                    ar = [r for r in allele_rows if r["tier"] == tier and r["L"] == L]
                    if ar:
                        ent["alleles_ub_ones_proven_pct"] = med_rng([pct(r["x_ones_proven"], r["x_ones_total"]) for r in ar])
                        ent["alleles_ub_records_ge1_one_pct"] = med_rng([pct(r["records_with_ge1_one_proven"], r["n_other_records"]) for r in ar])
                        ent["alleles_ub_records_full_pct"] = med_rng([pct(r["records_fully_determined"], r["n_other_records"]) for r in ar])
                summary.append(ent)

    out_dir = os.path.join(REPO, args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    stem = f"leak2_c1_keyholder_other_hospitals_{LABEL}_{VERSION}_{DATE}"
    after = {p: sha256(p) for p in inputs}
    unchanged = all(after[p] == inputs[p] for p in inputs) and all(sha256(p) == h for p, h in other_inputs.items())
    if not unchanged:
        sys.exit("inputs changed during run")
    result = {
        "label": LABEL, "version": VERSION, "date": DATE,
        "data_note": "background REAL (1000G chr22 carrier vectors, WP1b); spike-in case rows SYNTHETIC (ClinVar PLA2G6 "
                     "M=4, m=2, p=1.0); controlled benchmark, not clinical data",
        "model": "KH = H1 knows a, b, |q|, Z_i of every record; for records of H2/H3 it knows V_i = (a+b)c_i - a|x_i|",
        "params": {"seeds": args.seeds, "tiers": args.tiers, "L": args.L, "dbs": args.dbs, "t": T, "w_policy": W_POLICY,
                   "tau": "Youden, calibrated per seed on the calibration split (WP4a v2 tau_runs, t = 1032193)",
                   "second_tau": "every other distinct (a, b) of the manifest WP4 list for the tier x L (t = 1032193, guard2_ok)",
                   "hospital_partition": "LEAK1 v2 rule: perm(seed 20261206 + 1000*tier_index + 1) over sorted kept samples, H(r%3+1)",
                   "queries": "the seed's 10 test-split SYNTHETIC case rows", "alleles": not args.no_alleles},
        "checks": {"seed0_rebuild_equals_export": all(c["ok"] for c in checks if c["check"] == "seed0_rebuild_equals_export"),
                   "youden_conf_equals_wp4a_all_seeds": all(c["ok"] for c in checks if c["check"] == "youden_conf_equals_wp4a"),
                   "n_conf_checks": sum(c["check"] == "youden_conf_equals_wp4a" for c in checks),
                   "unique_wrong": dict(wrong), "prop1_matches_enumeration": True,
                   "inputs_unchanged": unchanged},
        "summary": summary,
        "inputs_sha256": {**inputs, **other_inputs, **{os.path.relpath(p, REPO): h for p, h in real_hashes.items()}},
        "env": {"python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform(),
                "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"), "runtime_s": round(time.time() - t0, 1)},
        "script": os.path.relpath(os.path.abspath(__file__), REPO), "script_sha256": sha256(os.path.relpath(os.path.abspath(__file__), REPO)),
    }
    with open(os.path.join(out_dir, f"{stem}.json"), "w") as f:
        json.dump(result, f, indent=1)
    with gzip.open(os.path.join(out_dir, f"{stem}_per_query.csv.gz"), "wt", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(per_query[0]))
        wr.writeheader(); wr.writerows(per_query)
    if allele_rows:
        with open(os.path.join(out_dir, f"{stem}_alleles_ub.csv"), "w", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(allele_rows[0]))
            wr.writeheader(); wr.writerows(allele_rows)
    with open(os.path.join(out_dir, f"{stem}_summary.csv"), "w", newline="") as f:
        keys = ["tier", "L", "db", "pairs", "tau_b_range"]
        mets = ["w500_unique_pct", "tiermax_unique_pct", "khmax_unique_pct", "khmax_truth_excluded_pct",
                "w500_minw_guess_correct_pct", "tiermax_unique_c_ge1_pct_of_c_ge1",
                "w500_unique_c_ge1_pct_of_c_ge1", "c_ge1_true_pct_of_pairs", "records_w_learned_ge1_query_tiermax_pct",
                "pairs_c_determined_via_learned_w_tiermax_pct",
                "alleles_ub_ones_proven_pct", "alleles_ub_records_full_pct"]
        wr = csv.writer(f)
        wr.writerow(keys + [f"{m}_{s}" for m in mets for s in ("median", "min", "max")] +
                    ["two_tau_queries_all_pairs_unique_pct", "w500_unique_wrong_total", "two_tau_wrong_total"])
        for e in summary:
            row = [e[k] if not isinstance(e[k], list) else f"{e[k][0]}-{e[k][1]}" for k in keys]
            for m in mets:
                v = e.get(m)
                row += [v["median"], v["min"], v["max"]] if v else ["", "", ""]
            row += [e["two_tau_queries_all_pairs_unique_pct"], e["w500_unique_wrong_total"], e["two_tau_wrong_total"]]
            wr.writerow(row)
    print(json.dumps(result["checks"]))
    for e in summary:
        f = lambda v: "-" if v is None else f"{v['median']:.1f} [{v['min']:.1f}-{v['max']:.1f}]"
        print(f"{e['tier']} L={e['L']} db={e['db']:4s} pairs={e['pairs']:7d} b={e['tau_b_range']} "
              f"uniq500={f(e['w500_unique_pct'])} uniqTier={f(e['tiermax_unique_pct'])} uniqKH={f(e['khmax_unique_pct'])} "
              f"minw-guess500={f(e['w500_minw_guess_correct_pct'])} wLearned={f(e['records_w_learned_ge1_query_tiermax_pct'])} cViaW={f(e['pairs_c_determined_via_learned_w_tiermax_pct'])} c>=1 uniqTier/c>=1={f(e['tiermax_unique_c_ge1_pct_of_c_ge1'])} two-tau all-unique={e['two_tau_queries_all_pairs_unique_pct']}% "
              f"wrong={e['w500_unique_wrong_total']}/{e['two_tau_wrong_total']}"
              + (f" allelesUB ones={f(e.get('alleles_ub_ones_proven_pct'))}" if e.get("alleles_ub_ones_proven_pct") else ""))
    print(f"written {out_dir}/{stem}.* ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
