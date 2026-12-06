#!/usr/bin/env python3
"""LEAK1 v2 integrity check (2026-12-06, PATCH27 / REV27 m4). v1 (`leak1_integrity_check.py`) is kept unchanged.

Usage (repo root): python3 -I experiments/scripts/leak1_integrity_check_v2.py <results dir>
Checks, independently of the attack script:
 1. SHA-256 of the 27 manifest inputs == manifest; SHA-256 of the WP4 v4 raw pairs == value recorded in the run JSON.
 2. Per-query raw rows: c_i exact for every row and every tau (t = 1032193, t = 65537, a = 2 check); |q| from max_i
    and c from max_i alone are printed as INFO (they are attack measurements, not integrity conditions).
 3. Anti-K1: no solver status other than 0/1 in any ILP row; 0 verification failures; ILP time-limit hits counted.
 4. Anti-K2: under the `external` free policy no d = 0 allele is ever proven 1 (all methods).
 5. Soundness bookkeeping: proven <= total in every row and method; c_ilp >= b >= a for proven ones/zeros.
 6. summary.csv re-computed from the per-query raw rows (micro-averaged ratios) and compared field by field.
"""
import csv
import gzip
import hashlib
import json
import sys

R = sys.argv[1]
stem = "leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v2_2026-12-06"
fail = 0


def check(ok, msg):
    global fail
    fail += not ok
    print(("OK   " if ok else "FAIL ") + msg)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


m = json.load(open("data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json"))
exp = dict(m["real_inputs_sha256"])
for fi in m["files"].values():
    for k in ("npy", "rows_tsv", "reserved_cols_tsv"):
        exp[fi[k]] = fi[k + "_sha256"]
n_ok = sum(sha(p) == h for p, h in exp.items())
check(n_ok == len(exp), f"{n_ok}/{len(exp)} input files == manifest SHA-256 (REAL + SYNTHETIC exports unchanged)")
J = json.load(open(f"{R}/{stem}.json"))
check(sha(J["wp4_raw_pairs"]) == J["wp4_raw_pairs_sha256"], f"WP4 v4 raw pairs SHA-256 == run record ({J['wp4_raw_pairs_sha256'][:16]})")
check(J["args"]["free_policy"] == "external", "free policy = external (K2 fix)")
check(J["milp_options"].get("presolve") is False, "MILP presolve = False (K1 fix)")

rows = list(csv.DictReader(gzip.open(f"{R}/{stem}_per_query.csv.gz", "rt")))
taus = ("t1032193", "t65537", "t1032193_a2")
check(all(r[f"c_exact_{k}"] == "1" for r in rows for k in taus), f"c_i exact on {len(rows)} rows x {len(taus)} taus")
w_ok = {k: sum(r[f"w_from_max_ok_{k}"] == "1" for r in rows) for k in taus}
print(f"INFO |q| from max_i (measurement, not an integrity condition): {w_ok} of {len(rows)} rows")
cm_ok = {k: sum(r[f"c_exact_from_max_{k}"] == "1" for r in rows) for k in taus}
print(f"INFO c_i exact from the max_i formula alone (measurement): {cm_ok} of {len(rows)} rows")
bad_status = [r for r in rows if any(s not in ("0", "1") for s in json.loads(r["ilp_status_counts"] or "{}"))]
check(not bad_status, f"anti-K1: solver statuses only 0/1 ({sum(int(r['ilp_milps'] or 0) for r in rows)} MILPs; "
                      f"time-limit hits {sum(int(r['ilp_time_limit_hits'] or 0) for r in rows)})")
check(sum(int(r["verify_failures"]) for r in rows) == 0,
      f"anti-K1: 0 verification failures over {sum(int(r['verify_loci']) for r in rows)} ILP-added loci "
      f"({sum(int(r['verify_milps']) for r in rows)} MILPs, undecided {sum(int(r['verify_undecided']) for r in rows)})")
M = ("a_zero_row", "b_unit_propagation", "c_ilp")
check(all(r[f"{m_}__ones_d0_proven"] == "0" for r in rows for m_ in M), "anti-K2: 0 d = 0 alleles proven 1 (all methods)")
mono = all(int(r[f"{M[0]}__{k}"]) <= int(r[f"{M[1]}__{k}"]) <= int(r[f"{M[2]}__{k}"])
           for r in rows for k in ("ones_proven", "zeros_proven"))
check(mono, "monotone: proven(a) <= proven(b) <= proven(c) on every row")
bounds = all(int(r[f"{m_}__{k}_proven"]) <= int(r[f"{m_}__{k}_total"]) for r in rows for m_ in M
             for k in ("ones", "zeros", "ones_poly", "zeros_poly", "ones_d1", "ones_d2p"))
check(bounds, "proven <= total for every count")

S = list(csv.DictReader(open(f"{R}/{stem}_summary.csv")))
groups = {"full": {"full"}, "1RS(H1,H2,H3)": {"H1", "H2", "H3"}, "wp4_test_bfv": {"wp4_test_bfv"}}
mism = 0
fields = [("ones_proven", "ones_total", "ones_proven_pct"), ("ones_poly_proven", "ones_poly_total", "ones_poly_proven_pct"),
          ("zeros_poly_proven", "zeros_poly_total", "zeros_poly_proven_pct"), ("ones_d2p_proven", "ones_d2p_total", "ones_d2p_proven_pct")]
for s in S:
    sel = [r for r in rows if r["tier"] == s["tier"] and r["L"] == s["L"] and r["query_kind"] == s["query_kind"]
           and r["db"] in groups[s["db"]]]
    mism += len(sel) != int(s["n_queries"])
    for m_ in M:
        for num, den, key in fields:
            D = sum(int(r[f"{m_}__{den}"]) for r in sel)
            v = None if D == 0 else round(100.0 * sum(int(r[f"{m_}__{num}"]) for r in sel) / D, 2)
            got = s[f"{m_}__{key}"]
            mism += (got == "" and v is not None) or (got != "" and (v is None or abs(float(got) - v) > 0.005))
check(mism == 0, f"summary.csv recomputed from raw rows: {len(S)} rows x {len(M)} methods x {len(fields)} ratios, {mism} mismatches")
print(f"{'ALL CHECKS PASSED' if fail == 0 else f'{fail} CHECK(S) FAILED'}")
sys.exit(1 if fail else 0)
