#!/usr/bin/env python3
"""LEAK1 integrity check (2026-12-06): input SHA-256 vs manifest after the run, and raw per-query consistency.
Usage (repo root): python3 -I experiments/scripts/leak1_integrity_check.py <results dir>"""
import json, hashlib, csv, gzip, sys
m = json.load(open("data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json"))
exp = dict(m["real_inputs_sha256"])
for fi in m["files"].values():
    for k in ("npy", "rows_tsv", "reserved_cols_tsv"):
        exp[fi[k]] = fi[k + "_sha256"]
bad = 0
for p, h in sorted(exp.items()):
    got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    bad += got != h
    print(("OK  " if got == h else "BAD ") + got[:16] + "  " + p)
print(f"{len(exp) - bad}/{len(exp)} input files == manifest SHA-256 (REAL + SYNTHETIC exports unchanged)")
R = sys.argv[1]; stem = "leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06"
rows = list(csv.DictReader(gzip.open(f"{R}/{stem}_per_query.csv.gz", "rt")))
c_ok = all(r["c_exact_t1032193"] == "1" and r["c_exact_t65537"] == "1" for r in rows)
w_ok = sum(r["w_from_max_ok_t1032193"] == "1" for r in rows)
print(f"per-query raw rows: {len(rows)}; c_i exact for all rows (both t): {c_ok}; |q| from max_i: {w_ok}/{len(rows)}")
