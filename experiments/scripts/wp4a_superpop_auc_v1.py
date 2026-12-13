#!/usr/bin/env python3
"""WP4a add-on: ALL-tier search-quality AUC stratified by 1000G super-population.
Label: SYNTHETIC spike-in on REAL 1000G background. Reads only the stored seed-0 test pair files
(inter, wq, wd per pair) + rows_* files (matrix_row -> super_pop). No VCF, no downloads.
Scores follow wp4a_plaintext_similarity_v2.py pair_scores(): jaccard, neg_hamming, norm_only (= |x_i| of record).
Strata: overall / same-super-pop pairs (per super-pop and pooled) / cross-super-pop pairs.
Usage: python3 experiments/scripts/wp4a_superpop_auc_v1.py   (paths relative to repo root)
"""
import csv, glob, os, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(ROOT, "data", "processed", "wp4a_spikein_SYNTHETIC_2026-12-06")
OUT = os.path.join(ROOT, "experiments", "results", "wp4a_superpop_auc_SYNTHETIC_spikein_REAL_bg_v1_2026-12-12")
MIN_POS = 20   # minimum positives (and negatives) for a reported AUC
LABEL = "SYNTHETIC_spikein_REAL_bg"

def read_tsv(p):
    with open(p) as fh:
        lines = [l for l in fh if not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))

def auc(s, y):
    s = np.asarray(s, float); y = np.asarray(y, bool)
    n1 = int(y.sum()); n0 = len(y) - n1
    if n1 == 0 or n0 == 0: return float("nan")
    _, inv, cnt = np.unique(s, return_inverse=True, return_counts=True)
    cum = np.cumsum(cnt); r = ((cum - cnt + 1 + cum) / 2.0)[inv]
    return float((r[y].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))

def main():
    rows = []
    for L in (4096, 8192):
        pf = glob.glob(os.path.join(D, f"pairs_test_seed*_ALL_L{L}_PLA2G6_M4_m2_p100_*.tsv"))
        rf = glob.glob(os.path.join(D, f"rows_ALL_L{L}_PLA2G6_M4_m2_p100_seed*_*.tsv"))
        seeds = sorted(os.path.basename(p).split("_")[2] for p in pf)
        print(f"L={L}: pair files for seeds {seeds}", file=sys.stderr)
        for p in sorted(pf):
            seed = os.path.basename(p).split("_")[2]
            rp = [r for r in rf if f"_{seed}_" in os.path.basename(r)]
            if len(rp) != 1: sys.exit(f"missing rows file for {seed} L={L}")
            sp = {int(r["matrix_row"]): r["super_pop"] for r in read_tsv(rp[0])}
            P = read_tsv(p)
            qr = np.array([int(r["query_row"]) for r in P]); dr = np.array([int(r["record_row"]) for r in P])
            y = np.array([int(r["is_positive"]) for r in P], bool)
            inter, wq, wd = (np.array([float(r[k]) for r in P]) for k in ("inter", "wq", "wd"))
            sq = np.array([sp[i] for i in qr]); sd = np.array([sp[i] for i in dr])
            sc = {"jaccard": inter / (wq + wd - inter), "hamming": -(wq + wd - 2 * inter), "norm_only": wd}
            same = sq == sd
            strata = [("overall", "all", np.ones(len(P), bool)), ("same_superpop", "pooled", same),
                      ("cross_superpop", "pooled", ~same)]
            strata += [("same_superpop", s, same & (sq == s)) for s in ("AFR", "AMR", "EAS", "EUR", "SAS")]
            for stype, name, m in strata:
                npos, nneg = int((y & m).sum()), int((~y & m).sum())
                ok = npos >= MIN_POS and nneg >= MIN_POS
                row = {"L": L, "seed": seed, "stratum_type": stype, "stratum": name, "n_pos": npos, "n_neg": nneg,
                       "n_pos_queries": len(set(qr[y & m].tolist())), "n_pos_records": len(set(dr[y & m].tolist()))}
                for k, v in sc.items():
                    row["AUC_" + k] = round(auc(v[m], y[m]), 4) if ok else "NA"
                row["note"] = "" if ok else f"too small (<{MIN_POS} pos or neg)"
                rows.append(row)
    os.makedirs(OUT, exist_ok=True)
    fn = os.path.join(OUT, f"wp4a_superpop_auc_{LABEL}_v1_2026-12-12.csv")
    with open(fn, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(fn)

if __name__ == "__main__":
    main()
