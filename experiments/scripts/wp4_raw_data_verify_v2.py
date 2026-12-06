#!/usr/bin/env python3
"""
wp4_raw_data_verify_v2.py — independent re-check of the WP4 raw-data files (no OpenFHE; reads only).

v2 (2026-12-06, PATCH26 / REV26 m4) adds to v1 (wp4_raw_data_verify.py, kept unchanged):
  * raw_synthetic: row count; per tier x L x t x test the row count equals the JSON test lists; Z_plain, union and the
    plaintext bits recomputed from (a, b, inter, |q|, |x|); Z_decrypted == centre-lift(Z_plain mod t) on every row and
    "wrapped" (Z_decrypted != Z_plain) exactly when |Z_plain| > (t-1)/2; gamma_decrypted == gamma_expected; the policy
    decision recomputed from the decrypted |q| and gamma; malicious rows: decrypted |q| == true |q| (mod t) and the
    expected refusal reason present; noise-headroom rows equal the JSON.
  * raw_timing: n / median / p95 / mean / std / min / max equal the JSON summary (warm-up excluded).
  * raw_pairs: v1 checks + inter, |q| and |x_i| recomputed from the input .npy matrices (read-only, every row);
    released_bit == bit_bfv iff the query was accepted for that tau, else empty; released TP/FP/FN/TN equal the JSON.
  * raw sha256 equal the JSON raw_files; input SHA-256 recomputed now equal the JSON before/after.
Usage (repo root):
  python3 -I experiments/scripts/wp4_raw_data_verify_v2.py experiments/results/<dir>/<stem>.json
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
STAT_KEYS = ("median", "p95", "mean", "std", "min", "max")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def center_lift(v, t):
    v %= t
    return v - t if v > (t - 1) // 2 else v


def stats(v):
    return {"median": float(np.median(v)), "p95": float(np.percentile(v, 95)), "mean": float(v.mean()),
            "std": float(v.std(ddof=1)) if v.size > 1 else 0.0, "min": float(v.min()), "max": float(v.max())}


def conf_key(pos, bit):
    return ("TP" if bit else "FN") if pos else ("FP" if bit else "TN")


def main(jpath):
    js = json.loads(Path(jpath).read_text())
    args = js["args"]
    ok_all = True

    def check(name, cond, detail=""):
        nonlocal ok_all
        ok_all &= bool(cond)
        print(f"{'PASS' if cond else 'FAIL'}  {name}{('  ' + detail) if detail else ''}")

    for k, v in js["raw_files"].items():
        check(f"sha256 raw_{k} matches JSON", sha256(REPO / v["path"]) == v["sha256"], v["sha256"][:16])

    # ------------------------------------------------------------------ pairs
    manifest = json.loads((REPO / js["manifest"]).read_text())
    bad, n = defaultdict(int), 0
    conf, rel, cnt = (defaultdict(lambda: defaultdict(int)) for _ in range(3))
    idx = defaultdict(list)                                           # (tier, L) -> rows for the .npy cross-check
    with gzip.open(REPO / js["raw_files"]["pairs"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            n += 1
            a, b = int(r["a"]), int(r["b"])
            inter, wq, wx = int(r["inter_plain"]), int(r["q_weight"]), int(r["x_weight"])
            z = (a + b) * inter - a * (wq + wx)
            union = wq + wx - inter
            bit_frac = int(Fraction(inter, union) >= Fraction(a, b))
            bit = int(r["bit_bfv"])
            bad["Z_plain_recomputed"] += z != int(r["Z_plain"])
            bad["union_recomputed"] += union != int(r["union_plain"])
            bad["Z_decrypted_vs_plain"] += int(r["Z_decrypted"]) != z
            bad["bit_bfv_vs_Z"] += bit != int(z >= 0)
            bad["bit_bfv_vs_fraction"] += bit != bit_frac
            bad["bit_plain_fraction_column"] += int(r["bit_plain_fraction"]) != bit_frac
            if r["ip_decrypted"] != "":
                bad["ip_decrypted_vs_inter"] += int(r["ip_decrypted"]) != inter
            acc = r["query_accepted_for_tau"] == "1"
            bad["released_bit_consistent_with_acceptance"] += (r["released_bit"] != str(bit)) if acc else (r["released_bit"] != "")
            key = (r["tier"], int(r["L"]), int(r["t"]), f"{a}/{b}")
            cnt[key]["n"] += 1
            pos = int(r["is_positive_SYNTHETIC"])
            conf[key][conf_key(pos, bit)] += 1
            rel[key][conf_key(pos, bit if acc else 0)] += 1
            idx[(r["tier"], int(r["L"]))].append((int(r["query_row"]), int(r["record_row"]), inter, wq, wx))
    check("raw_pairs row count equals JSON", n == js["raw_files"]["pairs"]["data_rows"], str(n))
    for k, v in bad.items():
        check(f"raw_pairs {k}: 0 mismatches", v == 0, str(v))
    cmp_cnt = cmp_conf = cmp_rel = 0
    for c in js["configs"]:
        for tau, g in c["exactness"].items():
            key = (c["tier"], c["L"], c["t"], tau)
            cmp_cnt += cnt[key]["n"] != g["pairs"]
            cmp_conf += {k: conf[key][k] for k in ("TP", "FP", "FN", "TN")} != g["bfv"]
            cmp_rel += {k: rel[key][k] for k in ("TP", "FP", "FN", "TN")} != g["released_refusal_as_no_match"]
    check("raw_pairs rows per tier x L x t x tau equal JSON exactness", cmp_cnt == 0, f"{len(cnt)} groups")
    check("raw_pairs BFV TP/FP/FN/TN equal JSON", cmp_conf == 0)
    check("raw_pairs released TP/FP/FN/TN (refusal = no answer) equal JSON", cmp_rel == 0)
    npy_bad, npy_rows = 0, 0
    for (tier, L), rows in idx.items():
        X = np.load(REPO / manifest["files"][f"{tier}_L{L}"]["npy"], mmap_mode="r").astype(np.int64)
        arr = np.asarray(rows, dtype=np.int64)
        for s in range(0, len(arr), 20000):
            ch = arr[s:s + 20000]
            Xq, Xr = X[ch[:, 0]], X[ch[:, 1]]
            npy_bad += int(((Xq & Xr).sum(1) != ch[:, 2]).sum() + (Xq.sum(1) != ch[:, 3]).sum() + (Xr.sum(1) != ch[:, 4]).sum())
        npy_rows += len(arr)
    check("raw_pairs inter, |q|, |x_i| equal the input .npy matrices (every row)", npy_bad == 0, f"{npy_rows} rows")

    # ------------------------------------------------------------------ timing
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
            st = stats(v) if v.size else {}
            if v.size != s["n"] or any(abs(round(st[k], 3) - s[k]) > 0.0015 for k in STAT_KEYS):
                diffs += 1
                print(f"   differs: {c['tier']} {c['L']} {c['t']} {op}: raw n={v.size} {st} vs {s}")
    check("raw_timing n / median / p95 / mean / std / min / max equal JSON summary (warm-up excluded)", diffs == 0,
          f"{groups} groups")
    extra = sorted({k[3] for k in samples} - {op for c in js["configs"] for op in c["timing_ms"]}
                   - {f"keygen:{k}" for c in js["configs"] for k in c["keygen_ms"]})
    print(f"INFO  raw-only operations (not in JSON summary): {extra}")

    # ------------------------------------------------------------------ synthetic
    sb, sn = defaultdict(int), 0
    scount = defaultdict(int)
    head = defaultdict(list)
    with gzip.open(REPO / js["raw_files"]["synthetic"]["path"], "rt") as fh:
        for r in csv.DictReader(fh):
            sn += 1
            t = int(r["t"])
            key = (r["tier"], int(r["L"]), t)
            scount[key + (r["test"],)] += 1
            if r["test"] == "noise_headroom_bits":
                head[key].append((r["case"], int(r["rep"])))
                continue
            if r["Z_plain"] != "":
                a, b = int(r["a"]), int(r["b"])
                inter, wq, wx = int(r["inter"]), int(r["q_weight"]), int(r["x_weight"])
                z, zd = (a + b) * inter - a * (wq + wx), int(r["Z_decrypted"])
                union = wq + wx - inter
                sb["Z_plain_recomputed"] += z != int(r["Z_plain"])
                sb["union_recomputed"] += union != int(r["union"])
                sb["bit_plain_Z"] += int(r["bit_plain_Z"]) != int(z >= 0)
                sb["bit_plain_fraction"] += int(r["bit_plain_fraction"]) != int(Fraction(inter, union) >= Fraction(a, b))
                sb["Z_decrypted_eq_centre_lift_Z_plain"] += zd != center_lift(z, t)
                sb["wrapped_iff_outside_signed_range"] += (zd != z) != (abs(z) > (t - 1) // 2)
                sb["wrap_only_in_forced_negative_controls"] += (zd != z) and r["test"] != "forced_negative_control_wrap_demo"
                sb["bit_dec_from_Z_decrypted"] += int(r["bit_dec"]) != int(zd >= 0)
            g_dec = [int(x) for x in r["gamma_decrypted"].split(";")]
            g_exp = [int(x) for x in r["gamma_expected"].split(";")]
            sb["gamma_decrypted_eq_expected"] += g_dec != g_exp
            sb["gamma_count_equals_k"] += len(g_dec) != args["k_checks"]
            qn = int(r["q_norm_decrypted"])
            reasons = [x for x in r["policy_reasons"].split(";") if x]
            exp_r = (["binary_check_failed"] if any(g != 0 for g in g_dec) else []) + \
                    (["norm_out_of_range"] if (qn < max(1, args["w_min"]) or qn > args["w_max"]) else [])
            sb["policy_reasons_recomputed"] += reasons != exp_r
            sb["policy_accepted_iff_no_reason"] += int(r["policy_accepted"]) != int(not reasons)
            if r["test"] == "malicious_query":
                sb["malicious_q_norm_decrypted_eq_true_norm_mod_t"] += qn != int(r["q_weight"])
                want = None if r["case"].startswith("valid_control") else (
                    "norm_out_of_range" if r["case"].startswith("binary_") else "binary_check_failed")
                sb["malicious_expected_reason"] += (bool(reasons) if want is None else want not in reasons)
    check("raw_synthetic row count equals JSON", sn == js["raw_files"]["synthetic"]["data_rows"], str(sn))
    for k, v in sb.items():
        check(f"raw_synthetic {k}: 0 mismatches", v == 0, str(v))
    cbad = 0
    for c in js["configs"]:
        key = (c["tier"], c["L"], c["t"])
        ev = c["edge_vectors_SYNTHETIC"]
        want = {"boundary_Z": sum(1 for r in c["boundary_tests_SYNTHETIC"] if "Z_dec" in r),
                "edge_guard2_boundary": sum(r["reps"] for r in ev["boundary"]),
                "forced_negative_control_wrap_demo": len(ev["forced_negative_controls"] or []),
                "malicious_query": len(c["malicious_query_tests_SYNTHETIC"]),
                "noise_headroom_bits": len(c["noise_headroom"])}
        for test, w in want.items():
            if scount[key + (test,)] != w:
                cbad += 1
                print(f"   differs: {key} {test}: raw {scount[key + (test,)]} vs JSON {w}")
        if sorted(head[key]) != sorted((h["ciphertext"], h["headroom_bits"]) for h in c["noise_headroom"]):
            cbad += 1
            print(f"   differs: {key} noise headroom raw {head[key]}")
    check("raw_synthetic rows per tier x L x t x test and headroom bits equal JSON", cbad == 0, f"{len(js['configs'])} configs")

    # ------------------------------------------------------------------ inputs unchanged (recomputed now)
    now = {p: sha256(REPO / p) for p in js["inputs_sha256_after"]}
    check("input SHA-256 now == before the run == after the run",
          now == js["inputs_sha256_after"] == js["inputs_sha256_before"], f"{len(now)} files")
    print(f"\nRESULT: {'ALL PASS' if ok_all else 'FAILURES'}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
