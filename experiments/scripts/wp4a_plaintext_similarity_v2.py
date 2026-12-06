#!/usr/bin/env python3
"""
wp4a_plaintext_similarity_v2.py — WP4a v2: plaintext similarity ROC/PR and calibration of tau = a/b (C1), 2026-12-06.

v2 (PATCH24, applies review REV24 `internal_review/reviews/review_WP4a_plaintext_v1_2026-12-06.md`):
  M1 all-pairs cross-check runs AFTER the seed loop, on every tau selected for the primary configuration over all seeds
     (plus the proposed WP4 (a, b) list); M3 disclosure paragraphs, Youden table, tau median [IQR] + decimal range;
  M4 manifest_SYNTHETIC.json in the export folder (SHA-256, m_j over n = 8192, proposed WP4 (a, b) list), export files are
     compared with the existing ones and never silently rewritten; m1 empty-prediction candidate in calibrate();
  m2 binary checks of the REAL inputs + exact wording of the hash checks; m3/m5 notes; m4 figure styles;
  M2 (decision for @avip): tabulates the trade-off "calibrated tau vs policy a*w_min > b" without a recommendation.
Sampling, seeds, splits, planting and metrics are identical to v1 (same base seed and RNG streams).

Controlled benchmark with a synthetic ClinVar spike-in on real 1000G carrier vectors.
  * Background = REAL WP1b carrier matrices (data/processed/wp1b_carrier_REAL_2026-12-01/), opened read-only;
    their SHA-256 is checked against manifest_REAL.json before and after the run. They are never written.
  * Spike-in = SYNTHETIC (planted on an in-memory copy). Every output carries the --data-label.

Design (decisions Q39-Q45, brief research_management/task_specs/WP4a_plaintext_similarity_roc_tau.md)
------------------------------------------------------------------------------------------------------
Signature (G-c): one gene, allelic heterogeneity. A configuration has a pool of M ClinVar P/LP SNVs of one gene,
placed in the first M reserved slots (POS order) of the panel; the other 64 - M reserved slots are UNUSED (all 0;
WP4 must set the binary-check mask m_j = 0 there, REV17 M1). Locus values for non-planted rows are the REAL
ALT-carrier bits from clinvar_plp_in1000G_<tier>_REAL.npy; loci absent from 1000G are filled with 0 under the
explicit assumption "absent from the 1000G site list = homozygous REF" (ASSUMED_HOMREF).
Each case draws a uniform m-subset of the M loci; each drawn locus is set to 1 (OR with the REAL bit) with
probability p ("penetrance / detection"). Loci of a pool: the gene's loci present in 1000G (same POS/REF/ALT,
site not shared), ranked by (>=2 stars first, then SHA-256 rank with salt WP4a-sig-v1); if M exceeds that number,
the pool is extended with >=2-star ClinVar SNVs of the same gene absent from 1000G (no other allele at that POS
in 1000G), SHA-256 ranked.

Split (G-l): per seed, every one of the 2,504 sample IDs gets calib/test 50/50, stratified by population (pop),
at the ID level, so the same individual has the same split in JPT, EAS and ALL (no JPT test sample can enter
EAS or ALL calibration). Per tier, 20 cases: 10 drawn from the tier's calib IDs, 10 from its test IDs
(cases are identical for L = 4096 and L = 8192; for ALL they are drawn from samples kept in both L).
Pairs: within a split only; queries = the split's cases; records = every kept row of that split except the
query (ordered pairs). Positive = record is a case (same signature), negative = record is not a case.

Metrics per pair: Jaccard <q,x>/(|q|+|x|-<q,x>), cosine <q,x>/sqrt(|q||x|), Hamming |q|+|x|-2<q,x> (score =
-Hamming; Hamming == SMC at fixed L), and the size-leakage control "norm only" (score = |x_i| of the record).
AUC = Mann-Whitney with ties 1/2; AUPRC = average precision (step-wise, ties grouped).

Calibration of tau (calibration split only): objective F1 (primary) and Youden J (secondary). The objective is
piecewise constant in tau, so for each interval (J_(k+1), J_(k)] the simplest fraction a/b (smallest b, then
smallest a) that satisfies Guard 2 for plaintext modulus t and w = 500 is chosen:
  max(2 a w, (b - a) w) <= (t - 1) / 2,  t in {1032193, 65537}.
Among intervals with the best objective, the fraction with the smallest b is taken (tie: larger tau).
Test metrics use the integer offset Z = (a+b)<q,x> - a(|q|+|x|) >= 0.

Cross-check (reference for WP4/BFV): for every selected tau, I(Z >= 0) (int64) is compared with the exact
rational test Fraction(<q,x>, |q u x|) >= Fraction(a, b) on every case-vs-record pair of the tier (both splits),
and for the primary configuration, seed 0, on every unordered pair of distinct rows of the tier.

Usage (repo root):
  python3 experiments/scripts/wp4a_plaintext_similarity_v2.py --data-label SYNTHETIC_spikein_REAL_bg \
     --real-dir data/processed/wp1b_carrier_REAL_2026-12-01 \
     --outdir experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06 \
     --export-dir data/processed/wp4a_spikein_SYNTHETIC_2026-12-06
  python3 experiments/scripts/wp4a_plaintext_similarity_v2.py --data-label SYNTHETIC_selftest --selftest
"""
import argparse
import csv
import datetime
import hashlib
import json
import math
import os
import platform
import sys
import time
from fractions import Fraction

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TIERS = ("JPT", "EAS", "ALL")
LS = (4096, 8192)
W_GUARD = 500
T_MODS = (1032193, 65537)
BASE_SEED = 20261206
SIG_SALT = "WP4a-sig-v1"
METRICS = ("jaccard", "cosine", "neg_hamming", "norm_only")
ALLOWED_LABELS = ("SYNTHETIC_spikein_REAL_bg", "SYNTHETIC_selftest")
W_MIN_GRID = (2, 3, 5, 10, 20, 50, 100, 200)     # M2 trade-off table only (policy a*w_min > b), no recommendation
N_SLOTS = 8192                         # BFV ring degree n (CLAUDE.md §3A)

# name: gene, pool size M, subset size m, penetrance/detection p, primary flag
CONFIGS = [
    ("PLA2G6_M4_m2_p100", "PLA2G6", 4, 2, 1.00, True),
    ("PLA2G6_M4_m2_p085", "PLA2G6", 4, 2, 0.85, False),
    ("PLA2G6_M3_m2_p100", "PLA2G6", 3, 2, 1.00, False),
    ("ARSA_M5_m2_p100", "ARSA", 5, 2, 1.00, False),
    ("PLA2G6_M10_m2_p100", "PLA2G6", 10, 2, 1.00, False),
]


def die(msg):
    raise RuntimeError(msg)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def read_tsv(path):
    with open(path) as fh:
        lines = [l for l in fh if not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


# ----------------------------------------------------------------------------------------------- metrics
def auc(scores, labels):
    """Mann-Whitney AUC, ties count 1/2."""
    s = np.asarray(scores, float)
    y = np.asarray(labels, bool)
    n1 = int(y.sum())
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return float("nan")
    _, inv, cnt = np.unique(s, return_inverse=True, return_counts=True)
    cum = np.cumsum(cnt)
    avg_rank = (cum - cnt + 1 + cum) / 2.0
    r = avg_rank[inv]
    return float((r[y].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def pr_roc_points(scores, labels):
    """Thresholds = distinct scores (descending); returns tp, fp at each threshold (predict score >= thr)."""
    s = np.asarray(scores, float)
    y = np.asarray(labels, bool)
    order = np.argsort(-s, kind="mergesort")
    s, y = s[order], y[order]
    last = np.r_[np.nonzero(np.diff(s))[0], len(s) - 1]
    tp = np.cumsum(y)[last]
    fp = np.cumsum(~y)[last]
    return s[last], tp, fp


def average_precision(scores, labels):
    y = np.asarray(labels, bool)
    P = int(y.sum())
    if P == 0:
        return float("nan")
    _, tp, fp = pr_roc_points(scores, labels)
    prec = tp / (tp + fp)
    rec = tp / P
    rec_prev = np.r_[0.0, rec[:-1]]
    return float(((rec - rec_prev) * prec).sum())


def pair_scores(inter, wq, wd):
    inter = inter.astype(np.float64)
    wq = wq.astype(np.float64)
    wd = wd.astype(np.float64)
    union = wq + wd - inter
    return {"jaccard": inter / union, "cosine": inter / np.sqrt(wq * wd),
            "neg_hamming": -(wq + wd - 2 * inter), "norm_only": wd.copy()}


# ------------------------------------------------------------------------------------- tau calibration
def guard2_ok(a, b, t, w=W_GUARD):
    half = (t - 1) // 2
    return 2 * a * w <= half and (b - a) * w <= half


def simplest_feasible(lo, hi, t, w=W_GUARD):
    """Smallest-denominator fraction a/b (then smallest a) with lo < a/b <= hi, 0 < a <= b, Guard 2 for t.
    lo, hi are Fractions with 0 <= lo < hi <= 1. Returns (a, b) or None."""
    half = (t - 1) // 2
    A = half // (2 * w)          # a <= A
    D = half // w                # b - a <= D
    for b in range(1, A + D + 1):
        a_lo = (lo.numerator * b) // lo.denominator + 1          # smallest a with a/b > lo
        a_hi = (hi.numerator * b) // hi.denominator              # largest a with a/b <= hi
        a_lo = max(a_lo, 1, b - D)
        a_hi = min(a_hi, b, A)
        if a_lo <= a_hi:
            return a_lo, b
    return None


def calibrate(inter, union, labels, objective, t):
    """Choose tau = a/b on calibration pairs. inter/union int arrays (J = inter/union exactly)."""
    y = np.asarray(labels, bool)
    P = int(y.sum())
    Nn = len(y) - P
    g = np.gcd(inter, union)
    num, den = inter // g, union // g
    key = num.astype(np.float64) / den.astype(np.float64)   # distinct rationals with den <= ~1e3: exact order
    order = np.argsort(-key, kind="mergesort")
    ks, ys, nums, dens = key[order], y[order], num[order], den[order]
    last = np.r_[np.nonzero(np.diff(ks))[0], len(ks) - 1]
    tp = np.cumsum(ys)[last]
    fp = np.cumsum(~ys)[last]
    vals = [Fraction(int(nums[i]), int(dens[i])) for i in last]
    levels = []
    for k, v in enumerate(vals):
        if v <= 0:
            continue
        lo = vals[k + 1] if k + 1 < len(vals) else Fraction(0)
        lo = max(lo, Fraction(0))
        TP, FP = int(tp[k]), int(fp[k])
        FN = P - TP
        if objective == "F1":
            obj = 2 * TP / (2 * TP + FP + FN) if (2 * TP + FP + FN) else 0.0
        else:
            obj = TP / P - FP / Nn
        levels.append((round(obj, 12), lo, v, TP, FP))
    # v2 (REV24 m1): the empty prediction (tau above every calibration J) is a candidate with objective 0
    if vals and vals[0] < 1:
        levels.append((0.0, max(vals[0], Fraction(0)), Fraction(1), 0, 0))
    if not levels:
        return None
    for objv in sorted({l[0] for l in levels}, reverse=True):
        best = None
        for (o, lo, hi, TP, FP) in levels:
            if o != objv:
                continue
            ab = simplest_feasible(lo, hi, t)
            if ab is None:
                continue
            cand = (ab[1], -Fraction(*ab), ab, TP, FP)
            if best is None or cand[:2] < best[:2]:
                best = cand
        if best is not None:
            a, b = best[2]
            TP, FP = best[3], best[4]
            return {"a": a, "b": b, "tau": a / b, "cal_obj": objv, "cal_TP": TP, "cal_FP": FP, "cal_empty": TP + FP == 0,
                    "cal_TPR": TP / P, "cal_FPR": FP / Nn, "cal_P": P, "cal_N": Nn}
    return None


def apply_tau(a, b, inter, wq, wd, labels):
    Z = (a + b) * inter.astype(np.int64) - a * (wq.astype(np.int64) + wd.astype(np.int64))
    pred = Z >= 0
    y = np.asarray(labels, bool)
    TP = int((pred & y).sum()); FP = int((pred & ~y).sum())
    FN = int((~pred & y).sum()); TN = int((~pred & ~y).sum())
    return {"TP": TP, "FP": FP, "FN": FN, "TN": TN,
            "TPR": TP / (TP + FN) if TP + FN else float("nan"),
            "FPR": FP / (FP + TN) if FP + TN else float("nan"),
            "precision": TP / (TP + FP) if TP + FP else float("nan"),
            "F1": 2 * TP / (2 * TP + FP + FN) if (2 * TP + FP + FN) else float("nan")}


def verify_Z_vs_rational(a, b, inter, wq, wd):
    """I(Z >= 0) (int64) vs Fraction(inter, union) >= Fraction(a, b) on every pair. Returns (n, mismatches, Zmin, Zmax)."""
    inter = inter.astype(np.int64); wq = wq.astype(np.int64); wd = wd.astype(np.int64)
    if (wq < 1).any() or (wd < 1).any():
        die("Guard 1 violated: empty vector in verification")
    Z = (a + b) * inter - a * (wq + wd)
    zbit = Z >= 0
    union = wq + wd - inter
    keyarr = inter * (1 << 32) + union
    uk, inv = np.unique(keyarr, return_inverse=True)
    tau = Fraction(a, b)
    rat = np.array([Fraction(int(k >> 32), int(k & 0xFFFFFFFF)) >= tau for k in uk], dtype=bool)
    mism = int((rat[inv] != zbit).sum())
    return int(Z.size), mism, int(Z.min()), int(Z.max())


# ------------------------------------------------------------------------------------------ data model
def load_real(real_dir):
    man = json.load(open(os.path.join(real_dir, "manifest_REAL.json")))
    if man.get("label") != "REAL":
        die("manifest label is not REAL")
    R = int(man["params"]["reserved_R"])
    data, hashes = {}, {}
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            m = man["matrices"][tag]
            path = os.path.join(REPO, m["npy"])
            h = sha256_file(path)
            if h != m["npy_sha256"]:
                die(f"REAL matrix {tag} differs from manifest")
            hashes[path] = h
            Xb = np.load(path, mmap_mode="r")
            if not np.isin(np.asarray(Xb), (0, 1)).all():
                die(f"{tag}: REAL background matrix is not binary")
            samples = read_tsv(os.path.join(REPO, m["samples_tsv"]))
            kept = [s for s in samples if s["status"] == "kept"]
            if Xb.shape != (len(kept), L - R):
                die(f"{tag}: shape {Xb.shape} != ({len(kept)}, {L - R})")
            if [int(s["matrix_row"]) for s in kept] != list(range(len(kept))):
                die(f"{tag}: matrix_row order unexpected")
            data[tag] = {"Xb": Xb, "kept": kept, "Lbg": L - R, "all_samples": samples}
    cv = {}
    for t in TIERS:
        p_npy = os.path.join(real_dir, f"clinvar_plp_in1000G_{t}_REAL.npy")
        hashes[p_npy] = sha256_file(p_npy)
        rows = read_tsv(os.path.join(real_dir, f"clinvar_plp_in1000G_{t}_REAL.tsv"))
        mat = np.load(p_npy, mmap_mode="r")
        if not np.isin(np.asarray(mat), (0, 1)).all():
            die(f"{t}: ClinVar-in-1000G matrix is not binary")
        cv[t] = {"rows": rows, "mat": mat}
    return man, R, data, cv, hashes


def star_rank(key):
    return hashlib.sha256(f"{SIG_SALT}|{key}".encode()).hexdigest()


def build_signatures(cv, loci_csv):
    """Signature pools per config. Uses the EAS TSV for the in-1000G list (same 43 rows in every tier)."""
    rows = cv["EAS"]["rows"]
    allcv = list(csv.DictReader(open(loci_csv)))
    sigs = {}
    for name, gene, M, m, p, prim in CONFIGS:
        in1k = []
        for j, r in enumerate(rows):
            if r["gene"] != gene or r["site_shared"] != "False":
                continue
            if r["carrier_allele"] != r["ALT"]:
                die(f"{gene} {r['POS']}: carrier allele is not ALT")
            key = f"22:{r['POS']}:{r['REF']}:{r['ALT']}"
            in1k.append({"key": key, "POS": int(r["POS"]), "REF": r["REF"], "ALT": r["ALT"], "gene": gene,
                         "stars": int(r["stars"]), "cv_row": j, "status": "SIGNATURE_IN_1000G"})
        in1k.sort(key=lambda d: (d["stars"] < 2, star_rank(d["key"])))
        pool = in1k[:M]
        if M > len(in1k):
            absent = []
            for r in allcv:
                if r["gene"] != gene or r["in_1000G"] != "False" or r["pos_in_1000G_other_allele"] != "":
                    continue
                if int(r["stars"]) < 2:
                    continue
                key = f"22:{r['pos']}:{r['ref']}:{r['alt']}"
                absent.append({"key": key, "POS": int(r["pos"]), "REF": r["ref"], "ALT": r["alt"], "gene": gene,
                               "stars": int(r["stars"]), "cv_row": None, "status": "SIGNATURE_ASSUMED_HOMREF",
                               "clinvar_id": r["clinvar_id"]})
            absent.sort(key=lambda d: star_rank(d["key"]))
            pool += absent[:M - len(in1k)]
        if len(pool) != M:
            die(f"{name}: only {len(pool)} loci available for M = {M}")
        if len({d["POS"] for d in pool}) != M:
            die(f"{name}: duplicate POS in pool")
        pool.sort(key=lambda d: d["POS"])
        sigs[name] = {"gene": gene, "M": M, "m": m, "p": p, "primary": prim, "loci": pool}
    return sigs


def global_split(all_samples, seed):
    """ID-level calib/test split, 50/50 per population; identical for every tier."""
    rng = np.random.default_rng([BASE_SEED, seed, 7])
    bypop = {}
    for s in all_samples:
        bypop.setdefault(s["pop"], []).append(s["sample"])
    split = {}
    for pop in sorted(bypop):
        ids = sorted(bypop[pop])
        perm = rng.permutation(len(ids))
        half = len(ids) // 2
        for r, i in enumerate(perm):
            split[ids[i]] = "calib" if r < half else "test"
    return split


def choose_cases(data, tier, split, seed, n_per_split):
    kept4 = {s["sample"] for s in data[f"{tier}_L4096"]["kept"]}
    kept8 = {s["sample"] for s in data[f"{tier}_L8192"]["kept"]}
    elig = sorted(kept4 & kept8)
    rng = np.random.default_rng([BASE_SEED, seed, TIERS.index(tier), 11])
    cases = {}
    for sp in ("calib", "test"):
        pool = [s for s in elig if split[s] == sp]
        pick = rng.choice(len(pool), size=n_per_split, replace=False)
        cases[sp] = sorted(pool[i] for i in pick)
    return cases


def plant_pattern(sig, case_ids, seed, tier, cfg_idx):
    """Per case: sorted list of pool indices set to 1."""
    rng = np.random.default_rng([BASE_SEED, seed, TIERS.index(tier), cfg_idx, 13])
    pat = {}
    for cid in case_ids:
        sub = rng.choice(sig["M"], size=sig["m"], replace=False)
        keep = rng.random(sig["m"]) < sig["p"]
        pat[cid] = sorted(int(x) for x, k in zip(sub, keep) if k)
    return pat


def reserved_block(sig, data_tl, cv_t, pat):
    """N x M uint8 block (signature loci values incl. planting) + per-locus REAL carriers among non-planted rows."""
    kept = data_tl["kept"]
    tier_idx = np.array([int(s["tier_index"]) for s in kept])
    N = len(kept)
    Rm = np.zeros((N, sig["M"]), dtype=np.uint8)
    for c, loc in enumerate(sig["loci"]):
        if loc["cv_row"] is not None:
            Rm[:, c] = np.asarray(cv_t["mat"][tier_idx, loc["cv_row"]], dtype=np.uint8)
    real_carriers = Rm.sum(0).astype(int).tolist()
    row_of = {s["sample"]: i for i, s in enumerate(kept)}
    new_bits = 0
    for cid, loci in pat.items():
        r = row_of[cid]
        for c in loci:
            new_bits += int(Rm[r, c] == 0)
            Rm[r, c] = 1
    return Rm, real_carriers, new_bits


# --------------------------------------------------------------------------------------------- selftest
def selftest():
    from scipy.stats import mannwhitneyu
    rng = np.random.default_rng(1)
    ok = 0
    for _ in range(50):
        n = int(rng.integers(5, 60))
        s = rng.integers(0, 6, n).astype(float)
        y = rng.random(n) < 0.3
        if y.sum() == 0 or (~y).sum() == 0:
            continue
        u = mannwhitneyu(s[y], s[~y]).statistic / (y.sum() * (~y).sum())
        if abs(u - auc(s, y)) > 1e-12:
            die("auc mismatch vs scipy")
        # AP brute force (threshold at each distinct score)
        ap_b, prev_r = 0.0, 0.0
        for thr in sorted(set(s), reverse=True):
            pr = s >= thr
            tp = (pr & y).sum()
            r = tp / y.sum()
            ap_b += (r - prev_r) * tp / pr.sum()
            prev_r = r
        if abs(ap_b - average_precision(s, y)) > 1e-12:
            die("AP mismatch vs brute force")
        ok += 1
    # simplest_feasible vs brute force over Farey fractions
    for _ in range(150):
        b1, b2 = int(rng.integers(1, 120)), int(rng.integers(1, 120))
        x1 = Fraction(int(rng.integers(0, b1 + 1)), b1)
        x2 = Fraction(int(rng.integers(0, b2 + 1)), b2)
        lo, hi = min(x1, x2), max(x1, x2)
        if lo == hi:
            continue
        for t in T_MODS:
            got = simplest_feasible(lo, hi, t)
            best = None
            half = (t - 1) // 2
            for b in range(1, half // (2 * W_GUARD) + half // W_GUARD + 1):
                for a in range(1, b + 1):
                    if lo < Fraction(a, b) <= hi and guard2_ok(a, b, t):
                        best = (a, b)
                        break
                if best:
                    break
            if got != best:
                die(f"simplest_feasible mismatch {lo} {hi} {t}: {got} vs {best}")
    # Z vs rational on random vectors
    X = (rng.random((40, 300)) < 0.05).astype(np.uint8)
    X[X.sum(1) == 0, 0] = 1
    G = X.astype(np.int64) @ X.T.astype(np.int64)
    w = X.sum(1)
    iu = np.triu_indices(40, 1)
    for a, b in [(1, 2), (1, 3), (3, 4), (1, 50), (7, 61), (516, 1548)]:
        n, mm, _, _ = verify_Z_vs_rational(a, b, G[iu], w[iu[0]], w[iu[1]])
        if mm:
            die("Z vs rational mismatch in selftest")
    print(f"SELFTEST OK: {ok} AUC/AP cases vs scipy/brute force; simplest_feasible vs brute force (t in {T_MODS}); "
          f"Z vs Fraction on 780 pairs x 6 tau.")


# ------------------------------------------------------------------------------------------------- main
def mean_sd(v):
    v = np.asarray([x for x in v if not (isinstance(x, float) and math.isnan(x))], float)
    if len(v) == 0:
        return {"mean": None, "sd": None, "min": None, "max": None, "n": 0}
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else 0.0,
            "min": float(v.min()), "max": float(v.max()), "n": int(len(v))}


def fmt(ms, d=3):
    if ms["n"] == 0:
        return "n/a"
    return f"{ms['mean']:.{d}f} ± {ms['sd']:.{d}f}"


def fmt_rng(ms, d=3):
    if ms["n"] == 0:
        return "n/a"
    return f"[{ms['min']:.{d}f}, {ms['max']:.{d}f}]"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-label", required=True, choices=ALLOWED_LABELS)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--real-dir", default="data/processed/wp1b_carrier_REAL_2026-12-01")
    ap.add_argument("--loci-csv", default="experiments/results/wp1b_carrier_REAL_2026-12-01/clinvar_gm_loci_REAL.csv")
    ap.add_argument("--outdir")
    ap.add_argument("--export-dir", help="write the primary configuration, seed 0, as .npy (SYNTHETIC) for WP4")
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--n-cases-per-split", type=int, default=10)
    ap.add_argument("--fig", help="optional ROC figure (PNG) for the primary configuration, test split")
    a = ap.parse_args()
    if a.selftest:
        if a.data_label != "SYNTHETIC_selftest":
            die("--selftest requires --data-label SYNTHETIC_selftest")
        selftest()
        return
    if a.data_label != "SYNTHETIC_spikein_REAL_bg" or not a.outdir:
        die("a real run needs --data-label SYNTHETIC_spikein_REAL_bg and --outdir")
    LABEL = a.data_label
    t0 = time.time()
    real_dir = os.path.join(REPO, a.real_dir)
    outdir = os.path.join(REPO, a.outdir)
    os.makedirs(outdir, exist_ok=True)
    man, R, data, cv, hashes = load_real(real_dir)
    sigs = build_signatures(cv, os.path.join(REPO, a.loci_csv))
    all_samples = data["ALL_L8192"]["all_samples"]
    if len(all_samples) != 2504:
        die("expected 2504 samples in samples_ALL_L8192_REAL.tsv")
    meta = {s["sample"]: s for s in all_samples}
    script_sha = sha256_file(os.path.abspath(__file__))

    # float32 background + weights once per tier x L
    bg = {}
    for tag, d in data.items():
        Xf = np.asarray(d["Xb"], dtype=np.float32)
        w = np.asarray(d["Xb"], dtype=np.uint8).sum(1).astype(np.int64)
        if (w < 1).any():
            die(f"{tag}: Guard 1 violated in REAL background")
        q13, q23 = np.quantile(w, [1 / 3, 2 / 3])
        bg[tag] = {"Xf": Xf, "w": w, "cut": (float(q13), float(q23))}

    auc_rows, tau_rows, case_rows, plant_rows = [], [], [], []
    strata_acc = {}   # (cfg, tag, stype, stratum) -> {metric: [scores], 'y': []}
    roc_acc = {}      # (tag, metric) -> scores/labels pooled over seeds (primary, test)
    verify_rows = []
    sig_rows = []
    export_info = {}
    export_status = {}
    policy_rows = []      # M2 trade-off (primary, t = 1032193)
    allpairs_store = {}   # tag -> (inter, wq, wd) of every unordered pair, primary configuration, seed 0
    export_dir = os.path.join(REPO, a.export_dir) if a.export_dir else None

    def write_or_check(path, payload):
        """Write bytes if the file is absent; if present, it must be byte-identical (export files are never rewritten)."""
        new_h = hashlib.sha256(payload).hexdigest()
        if os.path.exists(path):
            old_h = sha256_file(path)
            if old_h != new_h:
                die(f"export file differs from the existing one, refusing to overwrite: {os.path.relpath(path, REPO)}")
            export_status[os.path.relpath(path, REPO)] = "unchanged (identical bytes)"
        else:
            with open(path, "wb") as fh:
                fh.write(payload)
            export_status[os.path.relpath(path, REPO)] = "new"
        return new_h
    for name, s in sigs.items():
        for c, loc in enumerate(s["loci"]):
            sig_rows.append({"config": name, "pool_index": c, "key": loc["key"], "gene": loc["gene"],
                             "stars": loc["stars"], "status": loc["status"],
                             "reserved_col_L4096": 4096 - R + c, "reserved_col_L8192": 8192 - R + c})

    for seed in range(a.seeds):
        split = global_split(all_samples, seed)
        for tier in TIERS:
            cases = choose_cases(data, tier, split, seed, a.n_cases_per_split)
            case_ids = cases["calib"] + cases["test"]
            for sp in ("calib", "test"):
                for cid in cases[sp]:
                    case_rows.append({"seed": seed, "tier": tier, "sample": cid, "pop": meta[cid]["pop"],
                                      "super_pop": meta[cid]["super_pop"], "split": sp})
            for L in LS:
                tag = f"{tier}_L{L}"
                d = data[tag]
                kept = d["kept"]
                N = len(kept)
                row_of = {x["sample"]: i for i, x in enumerate(kept)}
                sp_arr = np.array([split[x["sample"]] for x in kept])
                case_rows_idx = np.array([row_of[c] for c in case_ids])
                is_case = np.zeros(N, bool)
                is_case[case_rows_idx] = True
                Gbg = (bg[tag]["Xf"][case_rows_idx] @ bg[tag]["Xf"].T).astype(np.int64)   # 20 x N, exact
                wbg = bg[tag]["w"]
                grp = np.array([x["super_pop"] if tier == "ALL" else x["pop"] for x in kept])
                for ci, (name, s) in enumerate(sigs.items()):
                    pat = plant_pattern(s, case_ids, seed, tier, ci)
                    Rm, real_car, new_bits = reserved_block(s, d, cv[tier], pat)
                    if L == 4096:
                        for cid in case_ids:
                            plant_rows.append({"seed": seed, "tier": tier, "config": name, "sample": cid,
                                               "planted_loci": ";".join(s["loci"][k]["key"] for k in pat[cid]),
                                               "n_planted": len(pat[cid])})
                    Rf = Rm.astype(np.int64)
                    inter_all = Gbg + Rf[case_rows_idx] @ Rf.T            # 20 x N
                    w_all = wbg + Rf.sum(1)
                    if w_all.max() > W_GUARD:
                        die(f"{tag}: |x| > w_max after planting")
                    # observed |x_i| (after planting), cut points = tertiles of the REAL background weights
                    stratum_w = np.digitize(w_all, bg[tag]["cut"], right=True)   # 0 low, 1 mid, 2 high
                    per_split = {}
                    for sp in ("calib", "test"):
                        qi = [k for k, c in enumerate(case_ids) if split[c] == sp]
                        recs = np.nonzero(sp_arr == sp)[0]
                        I, Wq, Wd, Y, REC = [], [], [], [], []
                        for k in qi:
                            qrow = case_rows_idx[k]
                            rr = recs[recs != qrow]
                            I.append(inter_all[k, rr]); Wq.append(np.full(len(rr), w_all[qrow]))
                            Wd.append(w_all[rr]); Y.append(is_case[rr]); REC.append(rr)
                        I, Wq, Wd = np.concatenate(I), np.concatenate(Wq), np.concatenate(Wd)
                        Y, REC = np.concatenate(Y), np.concatenate(REC)
                        per_split[sp] = (I, Wq, Wd, Y, REC)
                        sc = pair_scores(I, Wq, Wd)
                        for met in METRICS:
                            auc_rows.append({"config": name, "tier": tier, "L": L, "seed": seed, "split": sp,
                                             "metric": met, "AUC": auc(sc[met], Y), "AUPRC": average_precision(sc[met], Y),
                                             "n_pos": int(Y.sum()), "n_neg": int((~Y).sum()),
                                             "prevalence": float(Y.mean())})
                        if sp == "test":
                            for stype, lab in (("obs_weight_tertile", stratum_w[REC]), ("group", grp[REC])):
                                for st in np.unique(lab):
                                    msk = lab == st
                                    acc = strata_acc.setdefault((name, tag, stype, str(st)),
                                                                {"y": [], **{m: [] for m in METRICS}})
                                    acc["y"].append(Y[msk])
                                    for met in METRICS:
                                        acc[met].append(sc[met][msk])
                            if s["primary"]:
                                for met in METRICS:
                                    ra = roc_acc.setdefault((tag, met), {"s": [], "y": []})
                                    ra["s"].append(sc[met]); ra["y"].append(Y)
                    # calibration -> test
                    Ic, Wqc, Wdc, Yc, _ = per_split["calib"]
                    It, Wqt, Wdt, Yt, _ = per_split["test"]
                    for objective in ("F1", "Youden"):
                        for tmod in T_MODS:
                            cal = calibrate(Ic, Wqc + Wdc - Ic, Yc, objective, tmod)
                            row = {"config": name, "tier": tier, "L": L, "seed": seed, "objective": objective, "t": tmod}
                            if cal is None:
                                row.update({"a": None, "b": None, "tau": None})
                                tau_rows.append(row)
                                continue
                            te = apply_tau(cal["a"], cal["b"], It, Wqt, Wdt, Yt)
                            # cross-check on every case-vs-record pair of the tier (both splits)
                            qq = np.repeat(np.arange(len(case_ids)), N)
                            rr = np.tile(np.arange(N), len(case_ids))
                            keep = case_rows_idx[qq] != rr
                            n, mm, zmin, zmax = verify_Z_vs_rational(cal["a"], cal["b"], inter_all.ravel()[keep],
                                                                     w_all[case_rows_idx][qq][keep], w_all[rr][keep])
                            half = (tmod - 1) // 2
                            row.update({k: cal[k] for k in ("a", "b", "tau", "cal_obj", "cal_TPR", "cal_FPR")})
                            row.update({f"test_{k}": v for k, v in te.items()})
                            row.update({"guard2_ok": guard2_ok(cal["a"], cal["b"], tmod), "verify_pairs": n,
                                        "verify_mismatch": mm, "Zmin_obs": zmin, "Zmax_obs": zmax,
                                        "Z_within_half_t": (-half <= zmin and zmax <= half),
                                        "cal_empty": cal["cal_empty"], "test_n_pred_pos": te["TP"] + te["FP"]})
                            tau_rows.append(row)
                            # M2: same tau under the query policy |q| >= w_min and a*w_min > b, i.e. J > 1/w_min
                            if s["primary"] and tmod == 1032193:
                                Zt = (cal["a"] + cal["b"]) * It - cal["a"] * (Wqt + Wdt)
                                Ut = Wqt + Wdt - It
                                for wmin in W_MIN_GRID:
                                    pred = (Zt >= 0) & (Wqt >= wmin) & (It * wmin > Ut)
                                    TP = int((pred & Yt).sum()); FP = int((pred & ~Yt).sum())
                                    q_w = np.array([w_all[case_rows_idx[k]] for k, c in enumerate(case_ids)
                                                    if split[c] == "test"])
                                    policy_rows.append({"tier": tier, "L": L, "seed": seed, "objective": objective,
                                                        "w_min": wmin, "a": cal["a"], "b": cal["b"],
                                                        "tau_meets_policy": cal["a"] * wmin > cal["b"],
                                                        "test_queries_refused": int((q_w < wmin).sum()),
                                                        "test_TPR": TP / int(Yt.sum()), "test_FPR": FP / int((~Yt).sum())})
                    # all-vs-all verification + export: primary configuration, seed 0
                    if s["primary"] and seed == 0:
                        X = np.concatenate([np.asarray(d["Xb"], dtype=np.uint8), np.zeros((N, R), np.uint8)], axis=1)
                        X[:, d["Lbg"]:d["Lbg"] + s["M"]] = Rm
                        Xf = X.astype(np.float32)
                        Gfull = (Xf @ Xf.T).astype(np.int64)
                        wf = X.sum(1).astype(np.int64)
                        if not np.array_equal(wf, w_all):
                            die("weight mismatch between full and block computation")
                        if not np.array_equal(Gfull[case_rows_idx], inter_all):
                            die("inner-product mismatch between full and block computation")
                        iu = np.triu_indices(N, 1)
                        # M1 (v2): verification is run after the seed loop on every selected tau of every seed
                        allpairs_store[tag] = (Gfull[iu].astype(np.int32), wf[iu[0]].astype(np.int32),
                                               wf[iu[1]].astype(np.int32), N)
                        if export_dir:
                            import io
                            ed = export_dir
                            os.makedirs(ed, exist_ok=True)
                            npy = os.path.join(ed, f"X_{tag}_{name}_seed0_{LABEL}.npy")
                            buf = io.BytesIO()
                            np.save(buf, X)
                            npy_h = write_or_check(npy, buf.getvalue())
                            lab = os.path.join(ed, f"rows_{tag}_{name}_seed0_{LABEL}.tsv")
                            fh = io.StringIO()
                            if True:
                                wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                                wr.writerow([f"# label={LABEL}", "controlled benchmark: SYNTHETIC ClinVar spike-in on REAL 1000G background"])
                                wr.writerow(["matrix_row", "sample", "pop", "super_pop", "split_seed0", "is_case_SYNTHETIC",
                                             "planted_loci", "weight"])
                                for i, x in enumerate(kept):
                                    cid = x["sample"]
                                    wr.writerow([i, cid, x["pop"], x["super_pop"], split[cid], int(is_case[i]),
                                                 ";".join(s["loci"][k]["key"] for k in pat.get(cid, [])), int(wf[i])])
                            rows_h = write_or_check(lab, fh.getvalue().encode())
                            cols = os.path.join(ed, f"reserved_cols_{tag}_{name}_{LABEL}.tsv")
                            fh = io.StringIO()
                            if True:
                                wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                                wr.writerow([f"# label={LABEL}", "m_j = binary-check mask for WP4 (REV17 M1: 0 on UNUSED reserved slots)"])
                                wr.writerow(["col", "status", "key", "gene", "stars", "m_j"])
                                for c in range(R):
                                    if c < s["M"]:
                                        loc = s["loci"][c]
                                        wr.writerow([d["Lbg"] + c, loc["status"], loc["key"], loc["gene"], loc["stars"], 1])
                                    else:
                                        wr.writerow([d["Lbg"] + c, "UNUSED", "", "", "", 0])
                            cols_h = write_or_check(cols, fh.getvalue().encode())
                            # v2: test-split pairs of seed 0 (10 test queries x test records), tau-independent reference
                            pairs = os.path.join(ed, f"pairs_test_seed0_{tag}_{name}_{LABEL}.tsv")
                            fh = io.StringIO()
                            wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                            wr.writerow([f"# label={LABEL}", "seed 0 test split: query = test case, record = every other test row; "
                                         "Z(a,b) = (a+b)*inter - a*(wq+wd)"])
                            wr.writerow(["query_row", "record_row", "is_positive", "inter", "wq", "wd"])
                            test_rows = np.nonzero(sp_arr == "test")[0]
                            for k, c in enumerate(case_ids):
                                if split[c] != "test":
                                    continue
                                qrow = case_rows_idx[k]
                                for r_ in test_rows:
                                    if r_ == qrow:
                                        continue
                                    wr.writerow([qrow, r_, int(is_case[r_]), int(Gfull[qrow, r_]), int(wf[qrow]), int(wf[r_])])
                            pairs_h = write_or_check(pairs, fh.getvalue().encode())
                            export_info[tag] = {"npy": os.path.relpath(npy, REPO), "npy_sha256": npy_h,
                                                "rows_tsv": os.path.relpath(lab, REPO), "rows_tsv_sha256": rows_h,
                                                "reserved_cols_tsv": os.path.relpath(cols, REPO), "reserved_cols_tsv_sha256": cols_h,
                                                "pairs_test_tsv": os.path.relpath(pairs, REPO), "pairs_test_tsv_sha256": pairs_h,
                                                "shape": list(X.shape), "L": L, "L_background": d["Lbg"], "M": s["M"],
                                                "n_cases": int(is_case.sum())}
                    if seed == 0:
                        s.setdefault("real_carriers", {})[tag] = real_car
        print(f"seed {seed} done ({time.time() - t0:.1f} s)", flush=True)

    # REAL files unchanged?
    for path, h in hashes.items():
        if sha256_file(path) != h:
            die(f"REAL file changed during run: {path}")

    # ------------------------------------------------------------------ aggregate
    def sel(rows, **kw):
        return [r for r in rows if all(r.get(k) == v for k, v in kw.items())]

    summary = {}
    for name in sigs:
        for t in TIERS:
            for L in LS:
                for met in METRICS:
                    rr = sel(auc_rows, config=name, tier=t, L=L, metric=met, split="test")
                    summary[(name, t, L, met)] = {"AUC": mean_sd([r["AUC"] for r in rr]),
                                                  "AUPRC": mean_sd([r["AUPRC"] for r in rr]),
                                                  "prevalence": mean_sd([r["prevalence"] for r in rr])}
    tau_summary = {}
    for name in sigs:
        for t in TIERS:
            for L in LS:
                for obj in ("F1", "Youden"):
                    for tmod in T_MODS:
                        rr = sel(tau_rows, config=name, tier=t, L=L, objective=obj, t=tmod)
                        okr = [r for r in rr if r["a"]]
                        fr = {}
                        for r in okr:
                            fr[f"{r['a']}/{r['b']}"] = fr.get(f"{r['a']}/{r['b']}", 0) + 1
                        tau_summary[(name, t, L, obj, tmod)] = {
                            "n_seeds": len(rr), "n_feasible": len(okr),
                            "tau_counts": dict(sorted(fr.items(), key=lambda kv: -kv[1])),
                            "tau": mean_sd([r["tau"] for r in okr]),
                            "b": mean_sd([r["b"] for r in okr]),
                            "cal_obj": mean_sd([r["cal_obj"] for r in okr]),
                            **{k: mean_sd([r[f"test_{k}"] for r in okr]) for k in ("TPR", "FPR", "precision", "F1")},
                            "test_TP_FP_sum": [sum(r["test_TP"] for r in okr), sum(r["test_FP"] for r in okr)],
                            "verify_pairs": sum(r["verify_pairs"] for r in okr),
                            "verify_mismatch": sum(r["verify_mismatch"] for r in okr),
                            "guard2_all_ok": all(r["guard2_ok"] for r in okr),
                            "Z_within_half_t_all": all(r["Z_within_half_t"] for r in okr),
                            "Zmin": min([r["Zmin_obs"] for r in okr], default=None),
                            "Zmax": max([r["Zmax_obs"] for r in okr], default=None),
                            "tau_median": float(np.median([r["tau"] for r in okr])) if okr else None,
                            "tau_q25": float(np.quantile([r["tau"] for r in okr], .25)) if okr else None,
                            "tau_q75": float(np.quantile([r["tau"] for r in okr], .75)) if okr else None,
                            "n_cal_empty": sum(bool(r["cal_empty"]) for r in okr),
                            "n_cal_obj_le0": sum(r["cal_obj"] <= 0 for r in okr),
                            "n_test_pred_pos0": sum(r["test_n_pred_pos"] == 0 for r in okr),
                            "seed0_ab": next(([r["a"], r["b"]] for r in okr if r["seed"] == 0), None),
                            "max_b_ab": max(([r["b"], r["a"]] for r in okr), default=None)}
    prim = [n for n, s_ in sigs.items() if s_["primary"]][0]

    # ---------------- M4: proposed (a, b) list for WP4 (a proposal; @avip locks it)
    def medoid(name, t, L, obj, tmod):
        okr = [r for r in sel(tau_rows, config=name, tier=t, L=L, objective=obj, t=tmod) if r["a"]]
        med = float(np.median([r["tau"] for r in okr]))
        return min({(r["a"], r["b"]) for r in okr}, key=lambda ab: (abs(ab[0] / ab[1] - med), ab[1]))
    wp4_list = []
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            for obj in ("Youden", "F1"):
                ts = tau_summary[(prim, t, L, obj, 1032193)]
                a0, b0 = ts["seed0_ab"]
                wp4_list.append({"tag": tag, "role": f"operational_{obj}_seed0_calibrated", "t": 1032193, "a": a0, "b": b0,
                                 "note": "tau calibrated on the seed-0 calibration split (out-of-sample for the seed-0 test pairs)"})
                am, bm = medoid(prim, t, L, obj, 1032193)
                wp4_list.append({"tag": tag, "role": f"representative_{obj}_median_over_seeds", "t": 1032193, "a": am, "b": bm,
                                 "note": "selected fraction closest to the median tau over seeds (not out-of-sample for seed 0)"})
                if obj == "Youden":
                    ts65 = tau_summary[(prim, t, L, obj, 65537)]
                    wp4_list.append({"tag": tag, "role": "t65537_Youden_seed0_calibrated", "t": 65537,
                                     "a": ts65["seed0_ab"][0], "b": ts65["seed0_ab"][1],
                                     "note": "same, under Guard 2 for t = 65537"})
            bmax, amax = tau_summary[(prim, t, L, "F1", 1032193)]["max_b_ab"]
            bmy, amy = tau_summary[(prim, t, L, "Youden", 1032193)]["max_b_ab"]
            (bb, aa) = max((bmax, amax), (bmy, amy))
            wp4_list.append({"tag": tag, "role": "stress_largest_b_selected", "t": 1032193, "a": aa, "b": bb,
                             "note": "largest denominator selected for this tier x L over seeds and objectives"})
    for (aa, bb, tmod, role) in ((516, 1547, 1032193, "stress_guard2_boundary_a"), (1, 1033, 1032193, "stress_guard2_boundary_b_minus_a"),
                                 (32, 97, 65537, "stress_guard2_boundary_a"), (1, 66, 65537, "stress_guard2_boundary_b_minus_a"),
                                 (517, 1549, 1032193, "negative_control_guard2_must_refuse"),
                                 (1, 1034, 1032193, "negative_control_guard2_must_refuse"),
                                 (33, 100, 65537, "negative_control_guard2_must_refuse"),
                                 (1, 67, 65537, "negative_control_guard2_must_refuse")):
        if math.gcd(aa, bb) != 1:
            die(f"stress fraction {aa}/{bb} is not reduced")
        ok = guard2_ok(aa, bb, tmod)
        if ok != role.startswith("stress"):
            die(f"Guard 2 status of {aa}/{bb} (t={tmod}) does not match its role {role}")
        wp4_list.append({"tag": "every tier x L", "role": role, "t": tmod, "a": aa, "b": bb,
                         "note": "Guard 2 boundary (w = 500)" if ok else "violates Guard 2 (w = 500): WP4 must refuse it"})
    for r in wp4_list:
        r["guard2_ok"] = guard2_ok(r["a"], r["b"], r["t"])
        r["tau"] = r["a"] / r["b"]

    # ---------------- M1: all-pairs cross-check after the seed loop (primary, seed 0 matrices)
    for tag, (Gi, Wa, Wb, N) in allpairs_store.items():
        t, L = tag.split("_L")
        L = int(L)
        taus = {(r["a"], r["b"]) for r in tau_rows if r["config"] == prim and r["tier"] == t and r["L"] == L and r["a"]}
        taus |= {(r["a"], r["b"]) for r in wp4_list if r["tag"] in (tag, "every tier x L")}
        vr = {"tag": tag, "N": N, "pairs": int(len(Gi)), "n_tau_selected_all_seeds": len({(r["a"], r["b"]) for r in tau_rows
              if r["config"] == prim and r["tier"] == t and r["L"] == L and r["a"]}), "taus": []}
        for (aa, bb) in sorted(taus, key=lambda ab: (ab[1], ab[0])):
            n, mm, zmin, zmax = verify_Z_vs_rational(aa, bb, Gi, Wa, Wb)
            vr["taus"].append({"a": aa, "b": bb, "pairs": n, "mismatch": mm, "Zmin": zmin, "Zmax": zmax})
        verify_rows.append(vr)
    for r in wp4_list:
        zs = [x for v in verify_rows if r["tag"] in (v["tag"], "every tier x L") for x in v["taus"]
              if (x["a"], x["b"]) == (r["a"], r["b"])]
        r["allpairs_seed0_mismatch"] = sum(x["mismatch"] for x in zs)
        r["Zmin_seed0"] = min(x["Zmin"] for x in zs)
        r["Zmax_seed0"] = max(x["Zmax"] for x in zs)
        r["Z_within_half_t_seed0"] = -((r["t"] - 1) // 2) <= r["Zmin_seed0"] and r["Zmax_seed0"] <= (r["t"] - 1) // 2

    # ---------------- M4: manifest in the export folder
    if export_dir:
        mj_rule = {}
        for tag, e in export_info.items():
            Lt, Lbg, M = e["L"], e["L_background"], e["M"]
            mj_rule[tag] = {"m_j=1": [[0, Lbg, "background (REAL)"], [Lbg, Lbg + M, "signature loci (reserved, active)"]],
                            "m_j=0": [[Lbg + M, Lt, "UNUSED reserved slots (REV17 M1)"]] +
                                     ([[Lt, N_SLOTS, "padding j >= L (L < n)"]] if Lt < N_SLOTS else []),
                            "count_m1": Lbg + M, "count_m0": N_SLOTS - Lbg - M}
        man_out = {"label": LABEL, "date": "2026-12-06",
                   "description": "WP4 input: controlled benchmark with SYNTHETIC ClinVar spike-in on REAL 1000G chr22 carrier "
                                  "vectors (WP1b). Primary configuration, seed 0. Not clinical patient data.",
                   "generator": {"script": os.path.relpath(os.path.abspath(__file__), REPO), "script_sha256": script_sha,
                                 "first_written_by": "experiments/scripts/wp4a_plaintext_similarity.py (v1, sha256 8dfc608e...54ad3)"},
                   "configuration": {"name": prim, **{k: sigs[prim][k] for k in ("gene", "M", "m", "p")},
                                     "loci": sigs[prim]["loci"]},
                   "seed": 0, "base_seed": BASE_SEED, "split": "ID-level 50/50 per population, same in every tier",
                   "real_inputs_sha256": {os.path.relpath(p_, REPO): h for p_, h in hashes.items()},
                   "n_slots": N_SLOTS, "reserved_R": R,
                   "m_j_definition": "binary-check mask over the n = 8192 plaintext slots j = 0..n-1 (logical vector index): "
                                     "1 on background columns and active signature columns, 0 on UNUSED reserved columns and on j >= L",
                   "m_j": mj_rule,
                   "files": {**{tag: {k: v for k, v in e.items()}
                                for tag, e in export_info.items()}},
                   "export_status": export_status,
                   "wp4_proposed_ab_PROPOSAL_ONLY": wp4_list,
                   "wp4_acceptance_proposal": "decrypted BFV Z (or the BFV bit) equals the plaintext integer Z / I(Z >= 0) on every "
                                              "pair of pairs_test_seed0_*.tsv for every proposed (a, b) with guard2_ok = true; "
                                              "negative controls must be refused by the Guard 2 check before encryption."}
        with open(os.path.join(export_dir, f"manifest_{LABEL.split('_')[0]}.json"), "w") as fh:
            json.dump(man_out, fh, indent=1, default=str)

    # ---------------- M2 trade-off table
    policy_summary = {}
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            wbg_ = bg[tag]["w"]
            for wmin in W_MIN_GRID:
                for obj in ("F1", "Youden"):
                    rr = [r for r in policy_rows if r["tier"] == t and r["L"] == L and r["w_min"] == wmin and r["objective"] == obj]
                    policy_summary[(tag, wmin, obj)] = {
                        "real_records_below_w_min_pct": float(100 * (wbg_ < wmin).mean()),
                        "seeds_tau_meets_policy": sum(r["tau_meets_policy"] for r in rr), "n_seeds": len(rr),
                        "test_queries_refused_mean": float(np.mean([r["test_queries_refused"] for r in rr])),
                        "test_TPR": mean_sd([r["test_TPR"] for r in rr]), "test_FPR": mean_sd([r["test_FPR"] for r in rr])}
            for obj in ("F1", "Youden"):
                am, bm = medoid(prim, t, L, obj, 1032193)
                req = bm // am + 1            # smallest w_min with a*w_min > b
                policy_summary[(tag, "required", obj)] = {"a": am, "b": bm, "w_min_required": req,
                                                          "real_records_below_pct": float(100 * (wbg_ < req).mean())}

    strata = []
    for (name, tag, stype, st), acc in strata_acc.items():
        y = np.concatenate(acc["y"])
        row = {"config": name, "tag": tag, "stratum_type": stype, "stratum": st,
               "n_pos": int(y.sum()), "n_neg": int((~y).sum())}
        for met in METRICS:
            row[f"AUC_{met}"] = auc(np.concatenate(acc[met]), y) if y.sum() and (~y).sum() else float("nan")
        strata.append(row)

    # ------------------------------------------------------------------ outputs
    date = "2026-12-06"
    def wcsv(fn, rows):
        if not rows:
            return
        keys = list(rows[0].keys())
        for r in rows:
            for k in r:
                if k not in keys:
                    keys.append(k)
        with open(os.path.join(outdir, fn), "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=keys, lineterminator="\n")
            wr.writeheader()
            for r in rows:
                wr.writerow(r)
    wcsv(f"wp4a_auc_runs_{LABEL}.csv", auc_rows)
    wcsv(f"wp4a_tau_runs_{LABEL}.csv", tau_rows)
    wcsv(f"wp4a_strata_test_pooled_{LABEL}.csv", strata)
    wcsv(f"wp4a_cases_{LABEL}.csv", case_rows)
    wcsv(f"wp4a_planted_{LABEL}.csv", plant_rows)
    wcsv(f"wp4a_signature_loci_{LABEL}.csv", sig_rows)

    fig_path = None
    if a.fig:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, axes = plt.subplots(2, 3, figsize=(13, 8.6), sharex=True, sharey=True)
            # v2 (REV24 m4): Jaccard thick solid underneath, cosine thin dashed on top, so both stay visible
            style = {"jaccard": dict(color="#2a6fdb", lw=2.6, ls="-", zorder=3),
                     "cosine": dict(color="#1a9e77", lw=1.3, ls=(0, (4, 3)), zorder=4),
                     "neg_hamming": dict(color="#d95f02", lw=1.6, ls="-", zorder=2),
                     "norm_only": dict(color="#7f7f7f", lw=1.6, ls="-", zorder=2)}
            names = {"jaccard": "Jaccard", "cosine": "cosine", "neg_hamming": "Hamming", "norm_only": "|x_i| only"}
            for i, L in enumerate(LS):
                for j, t in enumerate(TIERS):
                    ax = axes[i, j]
                    tag = f"{t}_L{L}"
                    for met in METRICS:
                        ra = roc_acc[(tag, met)]
                        sc, yy = np.concatenate(ra["s"]), np.concatenate(ra["y"])
                        _, tp, fp = pr_roc_points(sc, yy)
                        ax.plot(np.r_[0, fp / (~yy).sum()], np.r_[0, tp / yy.sum()], **style[met],
                                label=f"{names[met]} (pooled AUC {auc(sc, yy):.3f})")
                    ax.plot([0, 1], [0, 1], color="#cccccc", lw=0.8, ls="--", zorder=1)
                    ax.set_title(f"{t}, L = {L}", fontsize=11)
                    ax.legend(fontsize=7.5, loc="lower right", frameon=False)
                    if i == 1:
                        ax.set_xlabel("FPR")
                    if j == 0:
                        ax.set_ylabel("TPR")
            fig.suptitle(f"WP4a ROC, test split pooled over {a.seeds} seeds — PLA2G6 M=4, m=2, p=1.0\n"
                         "Controlled benchmark: SYNTHETIC ClinVar spike-in on REAL 1000G chr22 carrier vectors",
                         fontsize=11)
            fig.text(0.5, 0.005, "Legend AUC = one ROC over the pooled pairs of all seeds; the report tables give mean ± sd of "
                     "per-seed AUC, so the two can differ in the 3rd decimal.", ha="center", fontsize=8, color="#555555")
            fig.tight_layout(rect=(0, 0.02, 1, 1))
            fig_path = os.path.join(REPO, a.fig)
            os.makedirs(os.path.dirname(fig_path), exist_ok=True)
            fig.savefig(fig_path, dpi=130)
        except ImportError:
            fig_path = None

    # m3: planted counts, split sizes
    planted_hist = {}
    for r in plant_rows:
        planted_hist.setdefault(r["config"], {}).setdefault(r["n_planted"], 0)
        planted_hist[r["config"]][r["n_planted"]] += 1
    split0 = global_split(all_samples, 0)
    split_sizes = {}
    for tag, d in data.items():
        cnt = {"calib": 0, "test": 0}
        for x in d["kept"]:
            cnt[split0[x["sample"]]] += 1
        split_sizes[tag] = cnt
    wcsv(f"wp4a_policy_tradeoff_runs_{LABEL}.csv", policy_rows)

    out = {"label": LABEL, "date": date, "version": "v2 (PATCH24 / REV24)",
           "description": "Controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors (not clinical patient data).",
           "software": {"python": platform.python_version(), "numpy": np.__version__,
                        "script": os.path.relpath(os.path.abspath(__file__), REPO), "script_sha256": script_sha,
                        "argv": sys.argv[1:], "runtime_s": round(time.time() - t0, 1)},
           "inputs": {"real_dir": a.real_dir, "real_manifest_label": man["label"],
                      "real_background_checked_against_manifest": [os.path.relpath(os.path.join(REPO, m_["npy"]), REPO)
                                                                   for m_ in man["matrices"].values()],
                      "real_sha256_before_after_unchanged": {os.path.relpath(p, REPO): h for p, h in hashes.items()},
                      "loci_csv": a.loci_csv},
           "params": {"seeds": a.seeds, "base_seed": BASE_SEED, "n_cases_per_split": a.n_cases_per_split,
                      "reserved_R": R, "w_guard": W_GUARD, "t": list(T_MODS), "sig_salt": SIG_SALT, "w_min_grid": list(W_MIN_GRID),
                      "pairs": "ordered (query case -> record), within split, self excluded",
                      "split": "ID-level 50/50 per population (odd populations: the extra sample goes to test), same for every tier"},
           "signatures": {n: {k: v for k, v in s.items()} for n, s in sigs.items()},
           "planted_count_histogram": planted_hist, "split_sizes_seed0": split_sizes,
           "auc_test_summary": {f"{k[0]}|{k[1]}_L{k[2]}|{k[3]}": v for k, v in summary.items()},
           "tau_summary": {f"{k[0]}|{k[1]}_L{k[2]}|{k[3]}|t={k[4]}": v for k, v in tau_summary.items()},
           "verify_all_pairs_primary_seed0": verify_rows,
           "wp4_proposed_ab_PROPOSAL_ONLY": wp4_list,
           "policy_tradeoff_summary": {f"{k[0]}|{k[1]}|{k[2]}": v for k, v in policy_summary.items()},
           "export_primary_seed0": export_info, "export_status": export_status,
           "roc_figure": os.path.relpath(fig_path, REPO) if fig_path else None}
    with open(os.path.join(outdir, f"wp4a_plaintext_{LABEL}.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)

    # ------------------------------------------------------------------ markdown
    def tau_cell(ts):
        if not ts["n_feasible"]:
            return "n/a"
        return (f"{ts['tau_median']:.4f} [{ts['tau_q25']:.4f}, {ts['tau_q75']:.4f}]; "
                f"range {ts['tau']['min']:.4f}–{ts['tau']['max']:.4f}; {len(ts['tau_counts'])} distinct")
    n_bg = len(man["matrices"])
    n_cv = len(hashes) - n_bg
    hist = {k: dict(sorted(v.items())) for k, v in planted_hist.items()}
    md = [f"# WP4a v2 — plaintext similarity, ROC/PR and τ calibration ({LABEL}, {date})", "",
          "**Label: SYNTHETIC spike-in on REAL background.** Controlled benchmark with synthetic ClinVar spike-in on real "
          "1000G carrier vectors (1000G Phase 3 chr22 v5b, WP1b matrices); not clinical patient data.", "",
          f"Script `{out['software']['script']}` (sha256 `{script_sha}`), Python {out['software']['python']}, "
          f"numpy {np.__version__}, runtime {out['software']['runtime_s']} s. REAL inputs: the {n_bg} background matrices were "
          f"checked against the SHA-256 in the WP1b manifest; the {n_cv} ClinVar-in-1000G matrices (not in that manifest) were "
          f"hashed at load time; all {len(hashes)} were binary and unchanged after the run.", "",
          "v2 applies review REV24 (PATCH24). Sampling, seeds, splits, planting and metrics are the same as v1, so the AUC "
          "tables are unchanged; what changed is listed in §10.", "",
          "## 1. Design", "",
          f"- Seeds: {a.seeds} (base {BASE_SEED}); per seed an ID-level calib/test split, 50/50 per population, "
          "identical in JPT, EAS and ALL (a JPT test individual is test in every tier). In a population of odd size the extra "
          "sample goes to test (seed 0 sizes calib/test: " + ", ".join(f"{k} {v['calib']}/{v['test']}" for k, v in split_sizes.items()) + ").",
          f"- Cases: {2 * a.n_cases_per_split} per tier ({a.n_cases_per_split} calib + {a.n_cases_per_split} test); same individuals for L = 4096 and 8192.",
          "- Pairs: ordered (query case → record), within one split, self excluded; positive = record is a case.",
          f"- Reserved slots: R = {R}; the M signature loci take the first M reserved columns, the other {R} − M are UNUSED "
          "(all 0; WP4 sets m_j = 0 there, REV17 M1).",
          "- Each case: uniform m-subset of the M pool loci; each drawn locus set to 1 (OR with the REAL bit) with probability p.",
          "- τ = a/b chosen on the calibration split only (objectives F1 and Youden J), simplest fraction in the optimal interval "
          "that meets Guard 2 max(2aw, (b−a)w) ≤ (t−1)/2 with w = 500; the empty prediction (τ above every calibration J) is also a "
          "candidate (objective 0). τ is a query parameter, not a clinical standard.", "",
          "| Configuration | gene | M | m | p | loci (POS:REF:ALT, stars, status) |", "|---|---|---|---|---|---|"]
    for n, s in sigs.items():
        loci = "; ".join(f"{l['key'][3:]} ({l['stars']}★{', ASSUMED 0/0' if l['status'] == 'SIGNATURE_ASSUMED_HOMREF' else ''})"
                         for l in s["loci"])
        md.append(f"| {n}{' (primary)' if s['primary'] else ''} | {s['gene']} | {s['M']} | {s['m']} | {s['p']} | {loci} |")
    n_ass = sum(l["status"] == "SIGNATURE_ASSUMED_HOMREF" for l in sigs["PLA2G6_M10_m2_p100"]["loci"])
    n_1s = sum(l["stars"] < 2 for l in sigs["ARSA_M5_m2_p100"]["loci"])
    md += ["", "### Disclosures", "",
           f"- **ASSUMED_HOMREF (PLA2G6_M10_m2_p100, {n_ass}/10 loci).** These ≥ 2★ ClinVar P/LP SNVs are not in the 1000G "
           "chr22 site list (and no other allele is called at their position). Their background column is set to 0 for every "
           "sample, i.e. every 1000G individual is assumed homozygous REF there. 1000G Phase 3 is low-coverage sequencing, so a "
           "rare carrier could have been missed; the assumption can only remove real background carriers (bias towards an easier "
           "benchmark for this configuration). The four loci present in 1000G keep their REAL genotypes.",
           f"- **ARSA_M5_m2_p100 includes {n_1s}/5 loci with ClinVar 1★** (single submitter): " +
           ", ".join(l["key"][3:] for l in sigs["ARSA_M5_m2_p100"]["loci"] if l["stars"] < 2) +
           ". The other three ARSA loci and all PLA2G6 loci are 2★.",
           f"- **Planted counts per case:** " + "; ".join(f"{k}: {v}" for k, v in hist.items()) +
           f" (n_planted → number of cases, over {a.seeds} seeds × 3 tiers × 20 cases). With p = 0.85, "
           f"{hist['PLA2G6_M4_m2_p085'].get(0, 0)}/{sum(hist['PLA2G6_M4_m2_p085'].values())} cases carry no planted variant "
           "but stay labelled as cases (models missed calls; expected 0.15² = 2.25 %).",
           "", "REAL ALT carriers at the pool loci before planting (per locus in pool order; independent of the seed):", ""]
    for n, s in sigs.items():
        md.append(f"- {n}: " + ", ".join(f"{tag} {v}" for tag, v in s.get("real_carriers", {}).items()))
    md += ["", f"## 2. AUC / AUPRC, test split, mean ± sd over {a.seeds} seeds — primary {prim}", "",
           "| Tier × L | prevalence | Jaccard AUC | cosine AUC | Hamming AUC | norm-only AUC | Jaccard AUPRC | cosine AUPRC | Hamming AUPRC | norm-only AUPRC |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for t in TIERS:
        for L in LS:
            s4 = [summary[(prim, t, L, m)] for m in METRICS]
            md.append(f"| {t}_L{L} | {s4[0]['prevalence']['mean']:.4f} | " + " | ".join(fmt(x["AUC"]) for x in s4) + " | "
                      + " | ".join(fmt(x["AUPRC"]) for x in s4) + " |")
    md += ["", "Per-seed range of the Jaccard and norm-only AUC (primary, test):", "",
           "| Tier × L | Jaccard AUC range | norm-only AUC range | Jaccard AUPRC range |", "|---|---|---|---|"]
    for t in TIERS:
        for L in LS:
            md.append(f"| {t}_L{L} | {fmt_rng(summary[(prim, t, L, 'jaccard')]['AUC'])} | "
                      f"{fmt_rng(summary[(prim, t, L, 'norm_only')]['AUC'])} | {fmt_rng(summary[(prim, t, L, 'jaccard')]['AUPRC'])} |")
    md += ["", "## 3. Ablations (test split, mean ± sd over seeds)", "",
           "| Configuration | Tier × L | Jaccard AUC | cosine AUC | Hamming AUC | norm-only AUC | Jaccard AUPRC |",
           "|---|---|---|---|---|---|---|"]
    for n in sigs:
        for t in TIERS:
            for L in LS:
                s4 = [summary[(n, t, L, m)] for m in METRICS]
                md.append(f"| {n} | {t}_L{L} | " + " | ".join(fmt(x["AUC"]) for x in s4) + f" | {fmt(s4[0]['AUPRC'])} |")
    md += ["", f"## 4. τ calibrated on the calibration split → test split — {prim}", "",
           "τ is given as median [Q1, Q3] over seeds, the decimal range and the number of distinct fractions. Test precision is "
           "averaged over seeds with at least one predicted positive; \"empty\" counts seeds where calibration chose the empty "
           "prediction, \"no test pos.\" seeds with no predicted positive on the test split.", ""]
    for obj in ("Youden", "F1"):
        md += [f"### Objective {obj}", "",
               "| Tier × L | t | τ median [IQR]; range; distinct | max b | cal objective | test TPR | test FPR | test precision | test F1 | empty / no test pos. | Guard 2 | Z vs rational mismatches / pairs |",
               "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for t in TIERS:
            for L in LS:
                for tmod in T_MODS:
                    ts = tau_summary[(prim, t, L, obj, tmod)]
                    md.append(f"| {t}_L{L} | {tmod} | {tau_cell(ts)} | {int(ts['b']['max']) if ts['b']['n'] else 'n/a'} | "
                              f"{fmt(ts['cal_obj'])} | {fmt(ts['TPR'])} | {fmt(ts['FPR'], 4)} | {fmt(ts['precision'])} | "
                              f"{fmt(ts['F1'])} | {ts['n_cal_empty']} / {ts['n_test_pred_pos0']} | "
                              f"{'OK' if ts['guard2_all_ok'] and ts['Z_within_half_t_all'] else 'FAIL'} | "
                              f"{ts['verify_mismatch']} / {ts['verify_pairs']} |")
        md.append("")
    md += ["### τ for the ablations (t = 1032193; test F1 mean ± sd)", "",
           "| Configuration | Tier × L | objective | τ median [IQR]; range; distinct | test TPR | test FPR | test F1 |",
           "|---|---|---|---|---|---|---|"]
    for n in sigs:
        if n == prim:
            continue
        for t in TIERS:
            for L in LS:
                for obj in ("Youden", "F1"):
                    ts = tau_summary[(n, t, L, obj, 1032193)]
                    md.append(f"| {n} | {t}_L{L} | {obj} | {tau_cell(ts)} | {fmt(ts['TPR'])} | {fmt(ts['FPR'], 4)} | {fmt(ts['F1'])} |")
    tot_p = sum(v["verify_pairs"] for v in tau_summary.values())
    tot_m = sum(v["verify_mismatch"] for v in tau_summary.values())
    av_p = sum(tt["pairs"] for v in verify_rows for tt in v["taus"])
    av_m = sum(tt["mismatch"] for v in verify_rows for tt in v["taus"])
    n_tau_av = sum(len(v["taus"]) for v in verify_rows)
    md += ["", "## 5. Cross-check I(Z ≥ 0) vs exact rational J ≥ a/b", "",
           f"- Every selected τ (all configurations, seeds, objectives, both t) on every case-vs-record pair of its tier "
           f"(both splits) of its own seed: **{tot_m} mismatches / {tot_p} pair evaluations**.",
           f"- Primary configuration, seed-0 matrices, every unordered pair of distinct rows of each tier × L, for every τ "
           f"selected for that tier × L in any of the {a.seeds} seeds (both objectives, both t) plus the proposed WP4 list of §8 "
           f"(run after the seed loop): **{av_m} mismatches / {av_p} pair evaluations** ({n_tau_av} (tier × L, τ) checks).", "",
           "| Tier × L | N | unordered pairs | τ selected over all seeds | τ checked (incl. §8) | mismatches | Z min | Z max |",
           "|---|---|---|---|---|---|---|---|"]
    for v in verify_rows:
        md.append(f"| {v['tag']} | {v['N']} | {v['pairs']} | {v['n_tau_selected_all_seeds']} | {len(v['taus'])} | "
                  f"{sum(x['mismatch'] for x in v['taus'])} | {min(x['Zmin'] for x in v['taus'])} | {max(x['Zmax'] for x in v['taus'])} |")
    md += ["", "Z min / max include the Guard-2 negative controls of §8, whose Z may leave ±(t−1)/2 (that is why WP4 must refuse them).",
           "", f"## 6. Stratified AUC, test split pooled over seeds — {prim}", "",
           "Strata of the record: its observed weight |x_i| (after planting) binned at the tertiles of the REAL background "
           "weights of the tier × L (fixed, label-free cut points; bins are not equal-sized after planting), and "
           "group (super-population in ALL, population in JPT/EAS).", "",
           "| Tier × L | stratum | n_pos | n_neg | Jaccard | cosine | Hamming | norm-only |", "|---|---|---|---|---|---|---|---|"]
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            for st in [r for r in strata if r["config"] == prim and r["tag"] == tag]:
                lab = (f"|x| tertile {['low', 'mid', 'high'][int(st['stratum'])]} (cuts {bg[tag]['cut'][0]:.1f}, {bg[tag]['cut'][1]:.1f})"
                       if st["stratum_type"] == "obs_weight_tertile" else f"group {st['stratum']}")
                md.append(f"| {tag} | {lab} | {st['n_pos']} | {st['n_neg']} | " +
                          " | ".join("n/a" if math.isnan(st[f'AUC_{m}']) else f"{st[f'AUC_{m}']:.3f}" for m in METRICS) + " |")
    md += ["", "**Norm-only control within strata (REV24 m5).** The aggregate norm-only AUC hides larger values inside strata "
           "(Simpson-type effect: the +2 planted bits matter more where the background is sparse). Per tier × L, the largest "
           "norm-only AUC in any stratum and the smallest Jaccard − norm-only margin over strata:", ""]
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            sts = [r for r in strata if r["config"] == prim and r["tag"] == tag and not math.isnan(r["AUC_norm_only"])]
            mx = max(sts, key=lambda r: r["AUC_norm_only"])
            mg = min(sts, key=lambda r: r["AUC_jaccard"] - r["AUC_norm_only"])
            md.append(f"- {tag}: aggregate norm-only {fmt(summary[(prim, t, L, 'norm_only')]['AUC'])}; max in a stratum "
                      f"{mx['AUC_norm_only']:.3f} ({mx['stratum_type']} {mx['stratum']}); smallest margin "
                      f"{mg['AUC_jaccard'] - mg['AUC_norm_only']:+.3f} ({mg['stratum_type']} {mg['stratum']}, Jaccard {mg['AUC_jaccard']:.3f}).")
    md += ["", "Tertile labels 0/1/2 = low/mid/high.", "",
           "## 7. Trade-off: calibrated τ vs the query policy a·w_min > b (REV24 M2 — data for a decision by @avip, no recommendation)", "",
           "The policy of CLAUDE.md §7 (2026-11-27) requires |q| ≥ w_min and τ > 1/w_min (a·w_min > b). Below: (i) the smallest "
           "w_min that the representative calibrated τ of §8 would satisfy and the share of REAL background records (tier × L) whose "
           "|x_i| is below it, i.e. who could not be used as a query; (ii) for a grid of w_min, the share of REAL records below "
           "w_min and the test TPR / FPR (mean ± sd over seeds) when each seed's calibrated τ is combined with the policy "
           "(predict 1 iff Z ≥ 0, |q| ≥ w_min and J > 1/w_min). Primary configuration, t = 1032193.", "",
           "| Tier × L | objective | representative τ | w_min required | REAL records below it |", "|---|---|---|---|---|"]
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            for obj in ("Youden", "F1"):
                ps = policy_summary[(tag, "required", obj)]
                md.append(f"| {tag} | {obj} | {ps['a']}/{ps['b']} | {ps['w_min_required']} | {ps['real_records_below_pct']:.1f} % |")
    md += ["", "| Tier × L | w_min | REAL records below w_min | objective | seeds whose τ meets a·w_min > b | test queries refused (of 10) | test TPR | test FPR |",
           "|---|---|---|---|---|---|---|---|"]
    for t in TIERS:
        for L in LS:
            tag = f"{t}_L{L}"
            for wmin in W_MIN_GRID:
                for obj in ("Youden", "F1"):
                    ps = policy_summary[(tag, wmin, obj)]
                    md.append(f"| {tag} | {wmin} | {ps['real_records_below_w_min_pct']:.1f} % | {obj} | "
                              f"{ps['seeds_tau_meets_policy']}/{ps['n_seeds']} | {ps['test_queries_refused_mean']:.2f} | "
                              f"{fmt(ps['test_TPR'])} | {fmt(ps['test_FPR'], 4)} |")
    md += ["", "Without the policy, the same seeds give the test TPR / FPR of §4 (t = 1032193). Per seed: "
           f"`wp4a_policy_tradeoff_runs_{LABEL}.csv`.", "",
           "## 8. Proposed (a, b) list for WP4 — PROPOSAL ONLY (@avip locks it)", "",
           "Operational candidates per tier × L (primary configuration): the τ calibrated on the seed-0 calibration split (the WP4 "
           "export is seed 0, so these are out-of-sample for its test pairs) and the selected fraction closest to the median over "
           "seeds; plus Guard 2 stress tests and negative controls. Z range = over every unordered pair of the seed-0 matrix.", "",
           "| Tier × L | role | t | a/b | τ | Guard 2 | Z min / max (seed 0, all pairs) | within ±(t−1)/2 | mismatches |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in wp4_list:
        md.append(f"| {r['tag']} | {r['role']} | {r['t']} | {r['a']}/{r['b']} | {r['tau']:.5f} | {'OK' if r['guard2_ok'] else 'REFUSE'} | "
                  f"{r['Zmin_seed0']} / {r['Zmax_seed0']} | {'yes' if r['Z_within_half_t_seed0'] else 'NO'} | {r['allpairs_seed0_mismatch']} |")
    md += ["", "Guard 2 is a worst-case bound over |q|, |x_i| ≤ w = 500. The seed-0 matrices stay far below it (Z of every "
           "proposed fraction, including the negative controls, is inside ±(t−1)/2 on the real pairs), so a wrap-around test in "
           "WP4 needs extra synthetic edge vectors (e.g. |q| = |x_i| = 500 with ⟨q, x_i⟩ = 0 and = 500); the negative controls "
           "here only test that the Guard 2 check refuses them.",
           "", "## 9. Files", "",
           f"- `wp4a_auc_runs_{LABEL}.csv`, `wp4a_tau_runs_{LABEL}.csv` (now with `cal_empty`, `test_n_pred_pos`), "
           f"`wp4a_strata_test_pooled_{LABEL}.csv`, `wp4a_cases_{LABEL}.csv`, `wp4a_planted_{LABEL}.csv`, "
           f"`wp4a_signature_loci_{LABEL}.csv`, `wp4a_policy_tradeoff_runs_{LABEL}.csv`, `wp4a_plaintext_{LABEL}.json`."]
    if export_info:
        md.append(f"- WP4 input (primary, seed 0; SYNTHETIC; .npy gitignored): `{a.export_dir}/` — X_*.npy, rows_*.tsv, "
                  "reserved_cols_*.tsv (unchanged bytes, checked), new pairs_test_seed0_*.tsv and manifest_SYNTHETIC.json "
                  "(SHA-256, m_j over n = 8192, proposed (a, b) list).")
    if fig_path:
        md.append(f"- ROC figure (primary, test split pooled): `{os.path.relpath(fig_path, REPO)}`.")
    md += ["", "## 10. Changes from v1 (REV24)", "",
           "- M1: the all-pairs cross-check now covers every τ selected over all seeds (v1 covered only the seed-0 τ while the text "
           "said all seeds).",
           "- M3: disclosure paragraphs (§1), Youden table and τ median [IQR] + decimal range (§4).",
           "- M4: manifest_SYNTHETIC.json, pairs_test_seed0_*.tsv, proposed (a, b) list (§8).",
           "- m1: the empty prediction is a calibration candidate; this can change τ only where every non-empty candidate had "
           "objective ≤ 0 (seen in v1 for Youden, t = 65537, JPT_L8192).",
           "- m2: wording of the hash checks, binary checks on all REAL inputs; carriers line no longer says \"seed 0\".",
           "- m3, m5: notes on odd population sizes, uncarried cases at p = 0.85, norm-only within strata. m4: figure styles (v2 PNG).",
           "- M2: trade-off table only (§7); the policy decision stays with @avip."]
    with open(os.path.join(outdir, f"wp4a_plaintext_{LABEL}.md"), "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))



if __name__ == "__main__":
    main()
