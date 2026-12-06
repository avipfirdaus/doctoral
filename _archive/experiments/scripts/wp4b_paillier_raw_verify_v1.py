#!/usr/bin/env python3
"""
wp4b_paillier_raw_verify_v1.py — independent re-check of the WP4b-A Paillier raw-data files (no Paillier; reads only).

Written apart from wp4b_paillier_final.py (no import of it). Checks:
  * sha256 of every raw file equals the JSON raw_files; input SHA-256 recomputed now equal the JSON before/after.
  * raw_pairs: row count; Z_plain, union and the Fraction bit recomputed from (a, b, inter, |q|, |x_i|); Z_paillier == Z_plain;
    bit_paillier == 1(Z >= 0) == Fraction bit; inter, |q|, |x_i| recomputed from the input .npy matrices (every row);
    every evaluated pair carries every tau of its tier x L exactly once; rerandomised == is_primary_tau;
    Paillier TP/FP/FN/TN and rows per tier x L x tau equal the JSON.
  * BFV v4 cross-check from the BFV raw_pairs file itself: for every Paillier row, the BFV rows with the same
    (tier, L, a, b, pair_index) have the same (query, record), Z_decrypted == Z_paillier and bit_bfv == bit_paillier; the
    bfv_v4_* columns equal the BFV file; full run: every BFV row in scope is matched exactly once.
  * raw_timing: n / median / p95 / mean / std / min / max (warm-up excluded) equal the JSON per tier x L; per pair
    eval = inner product + affine, online = eval + online re-randomisation; one eval sample per evaluated pair.
  * per-query formula recomputed from the JSON medians; raw_synthetic controls all ok.
Usage (repo root):  python3 -I experiments/scripts/wp4b_paillier_raw_verify_v1.py experiments/results/<dir>/<stem>.json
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
STATS = ("median", "p95", "mean", "std", "min", "max")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(jpath):
    js = json.loads(Path(jpath).read_text())
    smoke = js["args"]["smoke"]
    ok_all = True

    def check(name, cond, detail=""):
        nonlocal ok_all
        ok_all &= bool(cond)
        print(f"{'PASS' if cond else 'FAIL'}  {name}{('  ' + detail) if detail else ''}")

    for k, v in js["raw_files"].items():
        p = Path(v["path"]) if Path(v["path"]).is_absolute() else REPO / v["path"]
        check(f"sha256 raw_{k} equals JSON", sha256(p) == v["sha256"], v["sha256"][:16])
    now = {k: sha256(REPO / k) for k in js["inputs_sha256_before"]}
    check("inputs SHA-256 now == JSON before == JSON after", now == js["inputs_sha256_before"] == js["inputs_sha256_after"],
          f"{len(now)} files")

    # ------------------------------------------------------------------ BFV v4 reference (independent read)
    tiers = {c["tier"] for c in js["configs"]}
    Ls = {c["L"] for c in js["configs"]}
    bfv = defaultdict(list)
    with gzip.open(REPO / js["bfv_v4_raw_pairs"], "rt") as fh:
        for r in csv.DictReader(fh):
            if r["tier"] in tiers and int(r["L"]) in Ls:
                bfv[(r["tier"], int(r["L"]), int(r["a"]), int(r["b"]), int(r["pair_index"]))].append(
                    (int(r["t"]), int(r["Z_decrypted"]), int(r["bit_bfv"]), int(r["query_row"]), int(r["record_row"])))
    bfv_scope = sum(len(v) for v in bfv.values())

    # ------------------------------------------------------------------ raw pairs
    manifest = json.loads((REPO / js["manifest"]).read_text())
    taus_cfg = {(c["tier"], c["L"]): {t["tau"] for t in c["taus"]} for c in js["configs"]}
    prim_cfg = {(c["tier"], c["L"]): c["primary_tau_for_timing"] for c in js["configs"]}
    bad = defaultdict(int)
    conf = defaultdict(lambda: defaultdict(int))
    per_pair = defaultdict(set)
    idx = defaultdict(list)
    matched, n = set(), 0
    with gzip.open(REPO / js["raw_files"]["pairs"]["path"] if not Path(js["raw_files"]["pairs"]["path"]).is_absolute()
                   else js["raw_files"]["pairs"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            n += 1
            tier, L, a, b, pidx = r["tier"], int(r["L"]), int(r["a"]), int(r["b"]), int(r["pair_index"])
            inter, wq, wx = int(r["inter_plain"]), int(r["q_weight"]), int(r["x_weight"])
            z = (a + b) * inter - a * (wq + wx)
            union = wq + wx - inter
            bf = int(Fraction(inter, union) >= Fraction(a, b))
            zp, bp = int(r["Z_paillier"]), int(r["bit_paillier"])
            bad["Z_plain_recomputed"] += z != int(r["Z_plain"])
            bad["union_recomputed"] += union != int(r["union_plain"])
            bad["Z_paillier_vs_plain"] += zp != z
            bad["bit_paillier_vs_Z"] += bp != int(z >= 0)
            bad["bit_paillier_vs_fraction"] += bp != bf
            bad["bit_plain_fraction_column"] += int(r["bit_plain_fraction"]) != bf
            tau = f"{a}/{b}"
            bad["tau_in_config_list"] += tau not in taus_cfg[(tier, L)]
            bad["rerandomised_iff_primary"] += int(r["rerandomised"]) != int(tau == prim_cfg[(tier, L)])
            bad["is_primary_column"] += int(r["is_primary_tau"]) != int(tau == prim_cfg[(tier, L)])
            key = (tier, L, a, b, pidx)
            rows = bfv.get(key, [])
            bad["pair_without_bfv_row"] += not rows
            bad["bfv_query_record_differs"] += sum((x[3], x[4]) != (int(r["query_row"]), int(r["record_row"])) for x in rows)
            bad["bfv_Z_differs"] += sum(x[1] != zp for x in rows)
            bad["bfv_bit_differs"] += sum(x[2] != bp for x in rows)
            bad["bfv_columns_differ"] += (int(r["bfv_v4_rows"]) != len(rows) or
                                          r["bfv_v4_t"] != ";".join(str(x[0]) for x in rows) or
                                          r["bfv_v4_Z_decrypted"] != ";".join(str(x[1]) for x in rows) or
                                          r["bfv_v4_bit"] != ";".join(str(x[2]) for x in rows))
            bad["pair_tau_duplicate"] += key in matched
            matched.add(key)
            per_pair[(tier, L, pidx)].add(tau)
            pos = int(r["is_positive_SYNTHETIC"])
            conf[(tier, L, tau)][("TP" if bp else "FN") if pos else ("FP" if bp else "TN")] += 1
            conf[(tier, L, tau)]["n"] += 1
            idx[(tier, L)].append((int(r["query_row"]), int(r["record_row"]), inter, wq, wx))
    check("raw_pairs row count equals JSON", n == js["raw_files"]["pairs"]["data_rows"], str(n))
    for k in ("Z_plain_recomputed", "union_recomputed", "Z_paillier_vs_plain", "bit_paillier_vs_Z", "bit_paillier_vs_fraction",
              "bit_plain_fraction_column", "tau_in_config_list", "rerandomised_iff_primary", "is_primary_column",
              "pair_without_bfv_row", "bfv_query_record_differs", "bfv_Z_differs", "bfv_bit_differs", "bfv_columns_differ",
              "pair_tau_duplicate"):
        check(f"raw_pairs {k}: 0", bad[k] == 0, str(bad[k]))
    check("every evaluated pair carries every tau of its tier x L",
          all(s == taus_cfg[(k[0], k[1])] for k, s in per_pair.items()), f"{len(per_pair)} pairs")
    bfv_matched = sum(len(bfv[k]) for k in matched)
    if smoke:
        print(f"SKIP  every BFV v4 row in scope matched exactly once (smoke subset: {bfv_matched}/{bfv_scope})")
    else:
        check("every BFV v4 row in scope matched exactly once", bfv_matched == bfv_scope and
              all(k in matched for k in bfv), f"{bfv_matched}/{bfv_scope}")
    cmp = 0
    for c in js["configs"]:
        for tau, g in c["exactness"].items():
            cc = conf[(c["tier"], c["L"], tau)]
            cmp += cc["n"] != g["pairs"] or {k: cc[k] for k in ("TP", "FP", "FN", "TN")} != g["paillier"]
    check("rows and Paillier TP/FP/FN/TN per tier x L x tau equal JSON", cmp == 0)
    npy_bad = npy_rows = 0
    for (tier, L), rows in idx.items():
        X = np.load(REPO / manifest["files"][f"{tier}_L{L}"]["npy"], mmap_mode="r").astype(np.int64)
        arr = np.asarray(rows, dtype=np.int64)
        for s in range(0, len(arr), 20000):
            ch = arr[s:s + 20000]
            Xq, Xr = X[ch[:, 0]], X[ch[:, 1]]
            npy_bad += int(((Xq & Xr).sum(1) != ch[:, 2]).sum() + (Xq.sum(1) != ch[:, 3]).sum() + (Xr.sum(1) != ch[:, 4]).sum())
        npy_rows += len(arr)
    check("raw_pairs inter, |q|, |x_i| equal the input .npy matrices (every row)", npy_bad == 0, f"{npy_rows} rows")

    # ------------------------------------------------------------------ raw timing
    samples = defaultdict(list)
    per_pair_t = defaultdict(dict)
    with gzip.open(REPO / js["raw_files"]["timing"]["path"] if not Path(js["raw_files"]["timing"]["path"]).is_absolute()
                   else js["raw_files"]["timing"]["path"], "rt") as fh:
        nt = 0
        for r in csv.DictReader(fh):
            nt += 1
            if r["warmup"] == "1":
                continue
            v = float(r["ms"])
            op = r["operation"]
            if r["tier"]:
                samples[(r["tier"], int(r["L"]), op)].append(v)
            if op in ("rs_inner_product_ms", "rs_affine_Z_primary_ms", "rs_eval_per_pair_ms", "rs_rerand_online_mul_ms",
                      "rs_online_per_pair_ms"):
                per_pair_t[(r["tier"], int(r["L"]), int(r["pair_index"]))][op] = v
    check("raw_timing row count equals JSON", nt == js["raw_files"]["timing"]["data_rows"], str(nt))
    derived = set()
    sbad, ncmp = [], 0
    for c in js["configs"]:
        for op, s in c["timing_ms"].items():
            if op in derived:
                continue
            v = np.asarray(samples[(c["tier"], c["L"], op)])
            ncmp += 1
            if v.size != s["n"]:
                sbad.append((c["tag"], op, "n", v.size, s["n"]))
                continue
            got = {"median": np.median(v), "p95": np.percentile(v, 95), "mean": v.mean(),
                   "std": v.std(ddof=1) if v.size > 1 else 0.0, "min": v.min(), "max": v.max()}
            for k in STATS:
                if abs(got[k] - s[k]) > 2e-4 + 1e-6 * abs(s[k]):
                    sbad.append((c["tag"], op, k, float(got[k]), s[k]))
    check("timing summaries recomputed from raw equal JSON (warm-up excluded)", not sbad, f"{ncmp} series; {sbad[:3]}")
    pbad = sum(abs(d["rs_eval_per_pair_ms"] - d["rs_inner_product_ms"] - d["rs_affine_Z_primary_ms"]) > 3e-6 or
               abs(d["rs_online_per_pair_ms"] - d["rs_eval_per_pair_ms"] - d["rs_rerand_online_mul_ms"]) > 3e-6
               for d in per_pair_t.values())
    check("per pair: eval = inner + affine; online = eval + rerand online", pbad == 0, f"{len(per_pair_t)} pairs")
    qparts = defaultdict(dict)
    with gzip.open(REPO / js["raw_files"]["timing"]["path"] if not Path(js["raw_files"]["timing"]["path"]).is_absolute()
                   else js["raw_files"]["timing"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            if r["warmup"] != "1" and r["operation"] in ("rs_norm_sum_ms", "rs_gcd_check_ms", "rs_norm_invert_ms",
                                                         "rs_norm_pow_a_primary_ms", "rs_per_query_total_primary_ms"):
                qparts[(r["tier"], r["L"], r["query_row"])][r["operation"]] = float(r["ms"])
    qbad = sum(abs(d["rs_per_query_total_primary_ms"] - d["rs_norm_sum_ms"] - d["rs_gcd_check_ms"] - d["rs_norm_invert_ms"]
                   - d["rs_norm_pow_a_primary_ms"]) > 5e-6 for d in qparts.values())
    check("per query: RS total = norm sum + gcd + invert + pow a", qbad == 0, f"{len(qparts)} queries")
    check("one eval sample per evaluated pair", all(
        c["timing_ms"]["rs_eval_per_pair_ms"]["n"] == c["pairs_evaluated"] ==
        len({k for k in per_pair_t if k[:2] == (c["tier"], c["L"])}) for c in js["configs"]))
    check("one query-encryption sample per query", all(
        c["timing_ms"]["clin_query_encrypt_total_ms"]["n"] == c["n_queries"] for c in js["configs"]))

    # ------------------------------------------------------------------ per-query formula
    fbad = 0
    for c in js["configs"]:
        m = {k: v["median"] for k, v in c["timing_ms"].items()}
        for v in c["per_query"].values():
            N = v["N"]
            on = m["clin_query_encrypt_online_ms"] + m["rs_per_query_total_primary_ms"] + N * m["rs_online_per_pair_ms"]
            fbad += abs(round(on, 1) - v["online_ms_excluding_Z_decrypt"]) > 0.15
            fbad += abs(round(N * m["clin_decrypt_Z_ms"], 1) - v["plus_clinician_Z_decrypt_ms"]) > 0.15
            fbad += abs(round(N * m["rs_rerand_offline_rN_ms"], 1) - v["offline_rs_rN_ms"]) > 0.15
    check("per-query online/offline formula recomputed from JSON medians", fbad == 0)

    # ------------------------------------------------------------------ synthetic controls
    sy_bad = sy_n = 0
    with gzip.open(REPO / js["raw_files"]["synthetic"]["path"] if not Path(js["raw_files"]["synthetic"]["path"]).is_absolute()
                   else js["raw_files"]["synthetic"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            sy_n += 1
            sy_bad += r["ok"] != "1"
            if r["test"].startswith("edge"):
                a, b, inter = int(r["a"]), int(r["b"]), int(r["inter"])
                z = (a + b) * inter - a * (int(r["q_weight"]) + int(r["x_weight"]))
                sy_bad += int(r["Z_paillier"]) != z or int(r["Z_plain"]) != z
    check("raw_synthetic: every control ok, edge Z recomputed", sy_bad == 0 and sy_n == js["raw_files"]["synthetic"]["data_rows"],
          f"{sy_n} rows")
    print(f"\nVERIFY {'PASS' if ok_all else 'FAIL'}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
