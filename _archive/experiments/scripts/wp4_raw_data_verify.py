#!/usr/bin/env python3
"""
wp4_raw_data_verify.py — independent re-check of the WP4 raw-data files (no OpenFHE; reads only).

For a WP4 result stem it verifies:
  * raw_pairs: Z_plain = (a+b)*inter - a*(|q|+|x|), union = |q|+|x|-inter, bits from Z and from the fraction,
    Z_decrypted == Z_plain, bit_bfv == bit_plain_Z == bit_plain_fraction, ip_decrypted == inter; row counts per
    tier x L x t x tau equal the JSON exactness counts; recomputed TP/FP/FN/TN equal the JSON.
  * raw_timing: per tier x L x t x operation (warm-up excluded) n / median / p95 equal the JSON timing summary.
  * raw sha256 equal the JSON raw_files; input SHA-256 recomputed now equal the JSON inputs_sha256_after.
Usage (repo root):
  python3 -I experiments/scripts/wp4_raw_data_verify.py experiments/results/<dir>/<stem>.json
"""
import csv
import gzip
import hashlib
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(jpath):
    jpath = Path(jpath)
    js = json.loads(jpath.read_text())
    ok_all = True

    def check(name, cond, detail=""):
        nonlocal ok_all
        ok_all &= bool(cond)
        print(f"{'PASS' if cond else 'FAIL'}  {name}{('  ' + detail) if detail else ''}")

    for k, v in js["raw_files"].items():
        check(f"sha256 raw_{k} matches JSON", sha256(REPO / v["path"]) == v["sha256"], v["sha256"][:16])

    # ---- pairs
    bad, n, conf, cnt = defaultdict(int), 0, defaultdict(lambda: defaultdict(int)), defaultdict(int)
    with gzip.open(REPO / js["raw_files"]["pairs"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            n += 1
            a, b = int(r["a"]), int(r["b"])
            inter, wq, wx = int(r["inter_plain"]), int(r["q_weight"]), int(r["x_weight"])
            z = (a + b) * inter - a * (wq + wx)
            union = wq + wx - inter
            bit_frac = int(Fraction(inter, union) >= Fraction(a, b))
            bad["Z_plain_recomputed"] += z != int(r["Z_plain"])
            bad["union_recomputed"] += union != int(r["union_plain"])
            bad["Z_decrypted_vs_plain"] += int(r["Z_decrypted"]) != z
            bad["bit_bfv_vs_Z"] += int(r["bit_bfv"]) != int(z >= 0)
            bad["bit_bfv_vs_fraction"] += int(r["bit_bfv"]) != bit_frac
            bad["bit_plain_fraction_column"] += int(r["bit_plain_fraction"]) != bit_frac
            if r["ip_decrypted"] != "":
                bad["ip_decrypted_vs_inter"] += int(r["ip_decrypted"]) != inter
            key = (r["tier"], int(r["L"]), int(r["t"]), f"{a}/{b}")
            cnt[key] += 1
            pos, bit = int(r["is_positive_SYNTHETIC"]), int(r["bit_bfv"])
            conf[key][("TP" if bit else "FN") if pos else ("FP" if bit else "TN")] += 1
    check("raw_pairs row count equals JSON", n == js["raw_files"]["pairs"]["data_rows"], str(n))
    for k, v in bad.items():
        check(f"raw_pairs {k}: 0 mismatches", v == 0, str(v))
    cmp_cnt = cmp_conf = 0
    for c in js["configs"]:
        for tau, g in c["exactness"].items():
            key = (c["tier"], c["L"], c["t"], tau)
            cmp_cnt += cnt[key] != g["pairs"]
            cmp_conf += {k: conf[key][k] for k in ("TP", "FP", "FN", "TN")} != g["bfv"]
    check("raw_pairs rows per tier x L x t x tau equal JSON exactness", cmp_cnt == 0, f"{len(cnt)} groups")
    check("raw_pairs TP/FP/FN/TN equal JSON", cmp_conf == 0)

    # ---- timing
    samples = defaultdict(list)
    with gzip.open(REPO / js["raw_files"]["timing"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            if r["warmup"] == "1":
                continue
            samples[(r["tier"], int(r["L"]), int(r["t"]), r["operation"])].append(float(r["ms"]))
    diffs, groups = 0, 0
    for c in js["configs"]:
        items = list(c["timing_ms"].items()) + [(f"keygen:{k}", s) for k, s in c["keygen_ms"].items()]
        for op, s in items:
            if not s.get("n"):
                continue
            v = np.asarray(samples[(c["tier"], c["L"], c["t"], op)])
            groups += 1
            if (v.size != s["n"] or abs(round(float(np.median(v)), 3) - s["median"]) > 0.0015
                    or abs(round(float(np.percentile(v, 95)), 3) - s["p95"]) > 0.0015):
                diffs += 1
                print(f"   differs: {c['tier']} {c['L']} {c['t']} {op}: raw n={v.size} med={np.median(v):.3f} vs {s}")
    check("raw_timing n / median / p95 equal JSON summary (warm-up excluded)", diffs == 0, f"{groups} groups")
    extra = sorted({k[3] for k in samples} - {op for c in js["configs"] for op in c["timing_ms"]}
                   - {f"keygen:{k}" for c in js["configs"] for k in c["keygen_ms"]})
    print(f"INFO  raw-only operations (not in JSON summary): {extra}")

    # ---- inputs unchanged (recomputed now)
    now = {p: sha256(REPO / p) for p in js["inputs_sha256_after"]}
    check("input SHA-256 now == before the run == after the run",
          now == js["inputs_sha256_after"] == js["inputs_sha256_before"], f"{len(now)} files")
    print(f"\nRESULT: {'ALL PASS' if ok_all else 'FAILURES'}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
