#!/usr/bin/env python3
"""
wp1b_spikein_pilot.py — WP1b PILOT spike-in (label SYNTHETIC_PILOT), 2026-12-01.

PILOT ONLY: G-c (signature design), G-l (case count + split) and G-m (ClinVar loci) are NOT decided. Every
output carries SYNTHETIC_PILOT in its file name and in its content. The REAL background matrices are opened
read-only (mmap) and their SHA-256 is checked before and after; the planted matrix is always a copy.

Pilot rule (provisional, for discussion only)
---------------------------------------------
- Reserved slots (R columns at the end of each panel) are filled, in POS order, with chr22 ClinVar P/LP SNVs that
  are present in 1000G with the same (POS, REF, ALT), have valid genotypes and do not share their POS with another
  VCF record. Their values are the REAL ALT-carrier bits of the kept samples. Unfilled reserved slots stay 0 and
  are labelled UNUSED_PILOT.
- Multi-gene signature: the k loci with >= 2 review stars among the filled reserved slots, with the smallest
  SHA-256("<sig-salt>|22:POS:REF:ALT") rank.
- Cases: n_cases kept rows drawn with numpy default_rng(seed); each signature locus is set to 1 with probability
  `penetrance` (OR with the existing bit, nothing is deleted).
- Sanity metric (plaintext): Jaccard of case-case pairs vs case-noncase pairs, and the AUC of that separation.

Usage (repo root):
  python3 experiments/scripts/wp1b_spikein_pilot.py \
     --real-dir data/processed/wp1b_carrier_REAL_2026-12-01 \
     --outdir-data data/processed/wp1b_spikein_SYNTHETIC_PILOT_2026-12-01 \
     --outdir-results experiments/results/wp1b_carrier_REAL_2026-12-01/spikein_SYNTHETIC_PILOT
"""
import argparse
import csv
import hashlib
import json
import os

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TIERS = ("JPT", "EAS", "ALL")
LABEL = "SYNTHETIC_PILOT"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def read_tsv(path, skip_comment=True):
    with open(path) as fh:
        lines = [l for l in fh if not (skip_comment and l.startswith("#"))]
    return list(csv.DictReader(lines, delimiter="\t"))


def auc(pos, neg):
    """Mann-Whitney AUC with ties counted as 1/2."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    allv = np.concatenate([pos, neg])
    order = allv.argsort(kind="mergesort")
    ranks = np.empty(len(allv))
    sv = allv[order]
    i = 0
    while i < len(sv):
        j = i
        while j + 1 < len(sv) and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    rp = ranks[:len(pos)].sum()
    return (rp - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def q(v):
    v = np.asarray(v, float)
    return {"min": round(float(v.min()), 4), "q25": round(float(np.quantile(v, .25)), 4),
            "median": round(float(np.median(v)), 4), "q75": round(float(np.quantile(v, .75)), 4),
            "max": round(float(v.max()), 4)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--real-dir", required=True)
    ap.add_argument("--outdir-data", required=True)
    ap.add_argument("--outdir-results", required=True)
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--k", type=int, default=20)
    ap.add_argument("--n-cases", type=int, default=10)
    ap.add_argument("--penetrance", type=float, default=0.85)
    ap.add_argument("--seed", type=int, default=20261201)
    ap.add_argument("--sig-salt", default="WP1b-pilot-sig-v1")
    a = ap.parse_args()
    os.makedirs(a.outdir_data, exist_ok=True)
    os.makedirs(a.outdir_results, exist_ok=True)
    man = json.load(open(os.path.join(a.real_dir, "manifest_REAL.json")))
    R = man["params"]["reserved_R"]
    out = {"label": LABEL, "status": "PILOT — not for results; waits for G-c, G-l, G-m",
           "params": {"k": a.k, "n_cases": a.n_cases, "penetrance": a.penetrance, "seed": a.seed,
                      "sig_salt": a.sig_salt, "reserved_R": R}, "runs": {}}
    md = [f"# WP1b pilot spike-in — {LABEL} (2026-12-01)", "",
          f"**Label: {LABEL}.** Signature planted on a COPY of the REAL background (REAL file hashes checked before/after). "
          "Pilot only: G-c, G-l and G-m are not decided; these numbers are not results.", "",
          f"Parameters: k = {a.k}, n_cases = {a.n_cases} per tier, penetrance = {a.penetrance}, seed = {a.seed}, "
          f"R = {R} reserved slots.", ""]
    for t in TIERS:
        cv_rows = read_tsv(os.path.join(a.real_dir, f"clinvar_plp_in1000G_{t}_REAL.tsv"), skip_comment=False)
        cv_mat = np.load(os.path.join(a.real_dir, f"clinvar_plp_in1000G_{t}_REAL.npy"), mmap_mode="r")
        usable = [j for j, r in enumerate(cv_rows) if r["site_shared"] == "False"]
        usable = sorted(usable, key=lambda j: int(cv_rows[j]["POS"]))[:R]
        for L in a.L:
            tag = f"{t}_L{L}"
            real_npy = os.path.join(REPO, man["matrices"][tag]["npy"])
            h_before = sha256_file(real_npy)
            assert h_before == man["matrices"][tag]["npy_sha256"], f"REAL matrix {tag} differs from manifest"
            Xb = np.load(real_npy, mmap_mode="r")
            samples = read_tsv(os.path.join(REPO, man["matrices"][tag]["samples_tsv"]), skip_comment=False)
            kept_tier_idx = np.array([int(s["tier_index"]) for s in samples if s["status"] == "kept"])
            assert len(kept_tier_idx) == Xb.shape[0]
            res_block = np.zeros((Xb.shape[0], R), dtype=np.uint8)
            res_meta = []
            for c in range(R):
                if c < len(usable):
                    j = usable[c]
                    res_block[:, c] = cv_mat[kept_tier_idx, j]
                    r = cv_rows[j]
                    res_meta.append({"col": Xb.shape[1] + c, "status": "CLINVAR_PLP_IN_1000G", "POS": int(r["POS"]),
                                     "REF": r["REF"], "ALT": r["ALT"], "gene": r["gene"], "stars": int(r["stars"]),
                                     "real_alt_carriers_kept": int(res_block[:, c].sum())})
                else:
                    res_meta.append({"col": Xb.shape[1] + c, "status": "UNUSED_PILOT"})
            X = np.concatenate([np.array(Xb, dtype=np.uint8), res_block], axis=1)  # copy
            assert X.shape[1] == L
            cand = [m for m in res_meta if m["status"] != "UNUSED_PILOT" and m["stars"] >= 2]
            if len(cand) < a.k:
                raise SystemExit(f"{tag}: only {len(cand)} >=2-star ClinVar loci in reserved slots (< k={a.k})")
            rk = lambda m: hashlib.sha256(f"{a.sig_salt}|22:{m['POS']}:{m['REF']}:{m['ALT']}".encode()).digest()
            sig = sorted(sorted(cand, key=rk)[:a.k], key=lambda m: m["POS"])
            sig_cols = np.array([m["col"] for m in sig])
            rng = np.random.default_rng([a.seed, TIERS.index(t), L])
            cases = np.sort(rng.choice(X.shape[0], size=a.n_cases, replace=False))
            plant = rng.random((a.n_cases, a.k)) < a.penetrance
            before = X[np.ix_(cases, sig_cols)].copy()
            X[np.ix_(cases, sig_cols)] |= plant.astype(np.uint8)
            new_bits = int((X[np.ix_(cases, sig_cols)] - before).sum())
            # sanity metric (plaintext Jaccard)
            w = X.sum(1).astype(np.int64)
            is_case = np.zeros(X.shape[0], bool)
            is_case[cases] = True
            C = X[cases].astype(np.int32)
            inter = C @ X.T.astype(np.int32)
            union = w[cases][:, None] + w[None, :] - inter
            J = inter / union
            cc = [J[i_, cases[k_]] for i_ in range(a.n_cases) for k_ in range(i_ + 1, a.n_cases)]  # J rows = cases, cols = all rows
            cn = J[:, ~is_case].ravel()
            h_after = sha256_file(real_npy)
            assert h_after == h_before, "REAL matrix changed!"
            npy = os.path.join(a.outdir_data, f"X_{tag}_{LABEL}.npy")
            np.save(npy, X)
            lab = os.path.join(a.outdir_data, f"labels_{tag}_{LABEL}.tsv")
            with open(lab, "w", newline="") as fh:
                wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                wr.writerow([f"# label={LABEL}", "pilot only; waits for G-c/G-l/G-m"])
                wr.writerow(["matrix_row", "sample", "is_case_SYNTHETIC", "weight_after_plant"])
                kept = [s for s in samples if s["status"] == "kept"]
                for i, s in enumerate(kept):
                    wr.writerow([i, s["sample"], int(is_case[i]), int(w[i])])
            cols = os.path.join(a.outdir_data, f"reserved_cols_{tag}_{LABEL}.tsv")
            with open(cols, "w", newline="") as fh:
                wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                wr.writerow([f"# label={LABEL}"])
                wr.writerow(["col", "status", "POS", "REF", "ALT", "gene", "stars", "real_alt_carriers_kept", "in_signature"])
                sset = set(sig_cols.tolist())
                for m in res_meta:
                    wr.writerow([m["col"], m["status"], m.get("POS", ""), m.get("REF", ""), m.get("ALT", ""),
                                 m.get("gene", ""), m.get("stars", ""), m.get("real_alt_carriers_kept", ""),
                                 m["col"] in sset])
            genes = sorted({m["gene"] for m in sig})
            run = {"npy": os.path.relpath(npy, REPO), "labels": os.path.relpath(lab, REPO),
                   "reserved_cols": os.path.relpath(cols, REPO), "shape": list(X.shape),
                   "reserved_filled": len(usable), "reserved_unused": R - len(usable),
                   "signature_loci": [f"{m['POS']}:{m['REF']}>{m['ALT']} ({m['gene']}, {m['stars']}*)" for m in sig],
                   "signature_genes": genes, "signature_real_alt_carriers_noncase": int(X[np.ix_(~is_case, sig_cols)].sum()),
                   "cases_tier_index": [int(kept_tier_idx[c]) for c in cases], "new_bits_planted": new_bits,
                   "weight_cases": q(w[is_case]), "weight_noncases": q(w[~is_case]),
                   "J_case_case": q(cc), "J_case_noncase": q(cn), "AUC_casecase_vs_casenoncase": round(auc(cc, cn), 4),
                   "real_sha256_before_after_equal": h_before == h_after}
            out["runs"][tag] = run
    with open(os.path.join(a.outdir_results, f"wp1b_spikein_{LABEL}.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    first = out["runs"][next(iter(out["runs"]))]
    md += ["## Signature (same rule for every tier and L)", "",
           f"- Reserved slots filled with ClinVar P/LP SNVs present in 1000G: {first['reserved_filled']} of {R} "
           f"({first['reserved_unused']} UNUSED_PILOT, value 0).",
           f"- k = {a.k} loci in {len(first['signature_genes'])} genes: " + ", ".join(first["signature_genes"]) + ".",
           "- Loci: " + "; ".join(first["signature_loci"]) + ".", "",
           "## Sanity check (plaintext Jaccard; SYNTHETIC_PILOT)", "",
           "| Tier × L | shape | new bits planted | REAL carriers at signature loci (non-cases) | |x| cases median | |x| non-cases median | J case–case median | J case–noncase median (max) | AUC | REAL file unchanged |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for tag, r in out["runs"].items():
        md.append(f"| {tag} | {r['shape'][0]}×{r['shape'][1]} | {r['new_bits_planted']} | {r['signature_real_alt_carriers_noncase']} | "
                  f"{r['weight_cases']['median']} | {r['weight_noncases']['median']} | {r['J_case_case']['median']} | "
                  f"{r['J_case_noncase']['median']} ({r['J_case_noncase']['max']}) | {r['AUC_casecase_vs_casenoncase']} | "
                  f"{'yes' if r['real_sha256_before_after_equal'] else 'NO'} |")
    md += ["", "Not a result: the case count, penetrance, signature design and loci are placeholders until G-c, G-l and G-m "
           "are decided. JPT and EAS signature loci are almost all monomorphic in the tier, so their background column is 0."]
    with open(os.path.join(a.outdir_results, f"wp1b_spikein_{LABEL}.md"), "w") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
