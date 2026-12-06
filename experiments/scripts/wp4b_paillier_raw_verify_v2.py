#!/usr/bin/env python3
"""
wp4b_paillier_raw_verify_v2.py — independent re-check of the WP4b-A Paillier raw-data files and report (no Paillier; reads only).

v2 (PATCH28 / REV28 m1) adds: every per_query field (7 Paillier fields + embedded BFV v4 values against the v4 JSON),
keygen and micro-benchmark rows (no tier), clinician encryption total = offline + online per query, is_positive_SYNTHETIC and
pair_index against the pairs TSV, BFV v4 per-pair timing/sizes against the v4 JSON, and for a v2 JSON every number of the
v2 report block (N x mean, incl./excl. decrypt, measured per-query scans, re-randomisation counts, large-a costs, attack rows,
machine comparison) recomputed from the raw files and the two JSONs.
v1 checks (unchanged):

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
Usage (repo root):  python3 -I experiments/scripts/wp4b_paillier_raw_verify_v2.py experiments/results/<dir>/<stem>_v2_<date>.json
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
    v2_checks(js, check, manifest)
    print(f"\nVERIFY {'PASS' if ok_all else 'FAIL'}")
    return 0 if ok_all else 1



# ============================================================================ v2 additions (REV28 m1 + v2 report fields)
def rp(p):
    p = Path(p)
    return p if p.is_absolute() else REPO / p


def stats_equal(stats, v):
    v = np.asarray(v, dtype=float)
    if v.size != stats["n"]:
        return False
    got = {"median": np.median(v), "p95": np.percentile(v, 95), "mean": v.mean(),
           "std": v.std(ddof=1) if v.size > 1 else 0.0, "min": v.min(), "max": v.max()}
    return all(abs(got[k] - stats[k]) <= 2e-4 + 1e-6 * abs(stats[k]) for k in STATS)


def r1(x):
    return round(x + 0.0, 1)


def v2_checks(js, check, manifest):
    # ---- (a) rows without a tier: key generation and the micro-benchmark (REV28 m1, T8)
    S = defaultdict(list)
    enc = defaultdict(dict)
    pairq = defaultdict(lambda: defaultdict(list))
    qv = defaultdict(dict)
    big = defaultdict(list)
    with gzip.open(rp(js["raw_files"]["timing"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            if r["warmup"] == "1":
                continue
            op, v = r["operation"], float(r["ms"])
            if not r["tier"]:
                S[op].append(v)
                continue
            k = (r["tier"], int(r["L"]), r["query_row"])
            if op.startswith("clin_query_encrypt_"):
                enc[k][op] = v
            if op in ("rs_online_per_pair_ms", "rs_rerand_offline_rN_ms", "clin_decrypt_Z_ms"):
                pairq[k][op].append(v)
            if op in ("clin_query_encrypt_online_ms", "clin_query_encrypt_offline_rN_ms", "rs_per_query_total_primary_ms"):
                qv[k][op] = v
            if op in ("rs_norm_pow_a_other_tau_ms", "rs_affine_Z_other_tau_ms") and int(r["a"]) >= 100:
                big[f"{op}@{r['a']}/{r['b']}"].append(v)
    check("keygen_ms summary recomputed from raw rows without tier", stats_equal(js["keygen_ms"], S["keygen_ms"]),
          f"n = {len(S['keygen_ms'])}")
    mc = js["micro_crt"]
    check("micro-benchmark r^N standard / CRT summaries recomputed from raw",
          stats_equal(mc["standard_rN_ms"], S["micro_rN_standard_ms"]) and
          stats_equal(mc["crt_rN_key_holder_ms"], S["micro_rN_crt_key_holder_ms"]),
          f"n = {len(S['micro_rN_standard_ms'])} / {len(S['micro_rN_crt_key_holder_ms'])}")
    ebad = sum(abs(d["clin_query_encrypt_total_ms"] - d["clin_query_encrypt_offline_rN_ms"] - d["clin_query_encrypt_online_ms"])
               > 5e-6 for d in enc.values())
    check("per query: clinician encryption total = offline r^N + online", ebad == 0 and len(enc) == sum(
        c["n_queries"] for c in js["configs"]), f"{len(enc)} queries")

    # ---- (b) is_positive_SYNTHETIC and pair_index against the pairs TSV
    tsv = {}
    for c in js["configs"]:
        f = manifest["files"][f"{c['tier']}_L{c['L']}"]["pairs_test_tsv"]
        lines = [l for l in rp(f).read_text().splitlines() if l and not l.startswith("#")]
        hdr = lines[0].split("\t")
        for i, l in enumerate(lines[1:]):
            d = dict(zip(hdr, l.split("\t")))
            tsv[(c["tier"], c["L"], int(d["query_row"]), int(d["record_row"]))] = (i, int(d["is_positive"]))
    pbad = n = 0
    with gzip.open(rp(js["raw_files"]["pairs"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            n += 1
            t = tsv.get((r["tier"], int(r["L"]), int(r["query_row"]), int(r["record_row"])))
            pbad += t is None or t != (int(r["pair_index"]), int(r["is_positive_SYNTHETIC"]))
    check("raw_pairs is_positive_SYNTHETIC and pair_index equal the pairs TSV", pbad == 0, f"{n} rows, {pbad} bad")

    # ---- (c) every per_query field of the v1 formula (REV28 m1, T7), BFV values against the v4 JSON
    bfv = json.loads(rp(js["bfv_v4_json"]).read_text())
    bfv_pq = {(c["tier"], c["L"], str(c["t"])): c["online_per_query_from_medians"] for c in bfv["configs"]}
    fbad, nf = [], 0
    for c in js["configs"]:
        m = {k: v["median"] for k, v in c["timing_ms"].items()}
        for name, v in c["per_query"].items():
            N = v["N"]
            rs_on = m["rs_per_query_total_primary_ms"] + N * m["rs_online_per_pair_ms"]
            exp = {"clinician_query_encrypt_online_ms": r1(m["clin_query_encrypt_online_ms"]),
                   "rs_online_ms": r1(rs_on),
                   "online_ms_excluding_Z_decrypt": r1(m["clin_query_encrypt_online_ms"] + rs_on),
                   "plus_clinician_Z_decrypt_ms": r1(N * m["clin_decrypt_Z_ms"]),
                   "offline_clinician_rN_ms": r1(m["clin_query_encrypt_offline_rN_ms"]),
                   "offline_rs_rN_ms": r1(N * m["rs_rerand_offline_rN_ms"])}
            exp["no_precomputation_total_excluding_Z_decrypt_ms"] = r1(
                exp["online_ms_excluding_Z_decrypt"] + exp["offline_clinician_rN_ms"] + exp["offline_rs_rN_ms"])
            for k2, e in exp.items():
                nf += 1
                if abs(v[k2] - e) > 0.051:
                    fbad.append((c["tag"], name, k2, v[k2], e))
            for t, bv in v["bfv_v4"].items():
                ref = bfv_pq.get((c["tier"], c["L"], t), {}).get(name, {})
                for k2 in ("online_ms_excluding_Z_decrypt", "plus_key_holder_Z_decrypt_ms"):
                    nf += 1
                    if ref.get("N") != N or bv[k2] != ref.get(k2):
                        fbad.append((c["tag"], name, f"bfv_v4[{t}].{k2}", bv[k2], ref.get(k2)))
    check("every per_query field recomputed (7 Paillier fields + BFV v4 values against the v4 JSON)", not fbad,
          f"{nf} values; {fbad[:3]}")
    bt = 0
    for c in js["configs"]:
        b = next(x for x in bfv["configs"] if x["tier"] == c["tier"] and x["L"] == c["L"] and x["t"] == 1032193)
        for k2, src in (("server_eval_per_pair_ms", "server_eval_per_pair_ms"), ("decrypt_Z_test_only_ms", "decrypt_Z_test_only_ms"),
                        ("query_encrypt_ms", "query_encrypt_ms")):
            bt += c["bfv_v4_timing_t1032193"][k2] != b["timing_ms"][src]
        bt += any(c["bfv_v4_sizes"][k] != b["sizes"][k] for k in c["bfv_v4_sizes"])
    check("BFV v4 per-pair timing and sizes copied unchanged from the v4 JSON", bt == 0)

    # ---- (d) the v2 report block
    if js.get("version") != "v2":
        print("SKIP  v2 report checks (not a v2 JSON)")
        return
    v2 = js["v2_report"]
    src = rp(v2["source_v1_json"])
    check("source v1 JSON sha256 equals v2 record", sha256(src) == v2["source_v1_json_sha256"], v2["source_v1_json"])
    v1 = json.loads(src.read_text())
    diff = [k for k in set(v1) | set(js) if k not in ("version", "scope", "v2_report") and v1.get(k) != js.get(k)]
    check("v2 JSON equals the v1 JSON except version, scope and v2_report", not diff and v1["version"] == "v1", str(diff))
    check("render script sha256 equals the file now", sha256(rp(v2["render_script"])) == v2["render_script_sha256"])
    check("inputs at render == inputs before the run", v2["inputs_sha256_at_render"] == js["inputs_sha256_before"])
    vbad, nv = [], 0
    for c in js["configs"]:
        d = v2["configs"][c["tag"]]
        tm = c["timing_ms"]
        md = lambda k: tm[k]["median"]
        mn = lambda k: tm[k]["mean"]
        for name, v in d["per_query_v2"].items():
            o = c["per_query"][name]
            N = v["N"]
            on_mean = mn("clin_query_encrypt_online_ms") + mn("rs_per_query_total_primary_ms") + N * mn("rs_online_per_pair_ms")
            off_mean = mn("clin_query_encrypt_offline_rN_ms") + N * mn("rs_rerand_offline_rN_ms")
            exp = {"N": o["N"],
                   "online_ms_excluding_Z_decrypt_N_x_median": o["online_ms_excluding_Z_decrypt"],
                   "online_ms_excluding_Z_decrypt_N_x_mean": r1(on_mean),
                   "plus_clinician_Z_decrypt_ms_N_x_median": o["plus_clinician_Z_decrypt_ms"],
                   "plus_clinician_Z_decrypt_ms_N_x_mean": r1(N * mn("clin_decrypt_Z_ms")),
                   "offline_single_use_per_query_ms_N_x_median": r1(o["offline_clinician_rN_ms"] + o["offline_rs_rN_ms"]),
                   "offline_single_use_per_query_ms_N_x_mean": r1(off_mean),
                   "no_precomputation_total_excluding_Z_decrypt_ms_N_x_median": o["no_precomputation_total_excluding_Z_decrypt_ms"],
                   "no_precomputation_total_including_Z_decrypt_ms_N_x_median":
                       r1(o["no_precomputation_total_excluding_Z_decrypt_ms"] + N * md("clin_decrypt_Z_ms")),
                   "no_precomputation_total_excluding_Z_decrypt_ms_N_x_mean": r1(on_mean + off_mean),
                   "no_precomputation_total_including_Z_decrypt_ms_N_x_mean": r1(on_mean + off_mean + N * mn("clin_decrypt_Z_ms")),
                   "bfv_v4_t1032193_online_excl_decrypt_ms": o["bfv_v4"]["1032193"]["online_ms_excluding_Z_decrypt"],
                   "bfv_v4_t1032193_plus_key_holder_decrypt_ms": o["bfv_v4"]["1032193"]["plus_key_holder_Z_decrypt_ms"],
                   "bfv_v4_precomputation_per_query_ms": 0.0,
                   "paillier_response_bytes_total": N * 768,
                   "bfv_v4_Z_ct_bytes_total_cloud_to_key_holder": N * c["bfv_v4_sizes"]["ct_Z_bytes"]}
            exp["N_x_median_vs_N_x_mean_pct"] = round(100.0 * (on_mean / o["online_ms_excluding_Z_decrypt"] - 1.0), 1)
            for k2, e in exp.items():
                nv += 1
                if abs(v[k2] - e) > 0.051:
                    vbad.append((c["tag"], name, k2, v[k2], e))
        # measured per-query scans, recomputed independently from the raw timing
        mine = []
        for (tier, L, q), dd in pairq.items():
            if (tier, L) != (c["tier"], c["L"]):
                continue
            on = qv[(tier, L, q)]["clin_query_encrypt_online_ms"] + qv[(tier, L, q)]["rs_per_query_total_primary_ms"] + \
                sum(dd["rs_online_per_pair_ms"])
            off = qv[(tier, L, q)]["clin_query_encrypt_offline_rN_ms"] + sum(dd["rs_rerand_offline_rN_ms"])
            mine.append((int(q), len(dd["rs_online_per_pair_ms"]), r1(on), r1(sum(dd["clin_decrypt_Z_ms"])), r1(off)))
        theirs = [(s["query_row"], s["N_test_records"], s["online_excl_decrypt_ms"], s["clinician_decrypt_ms"],
                   s["offline_single_use_rN_ms"]) for s in d["measured_per_query_scan"]]
        nv += 1
        if sorted(mine) != sorted(theirs):
            vbad.append((c["tag"], "measured_per_query_scan", sorted(mine)[:1], sorted(theirs)[:1]))
        for k2, sm in d["measured_per_query_scan_summary"].items():
            col = {"N_test_records": 1, "online_excl_decrypt_ms": 2, "clinician_decrypt_ms": 3, "offline_single_use_rN_ms": 4}
            if k2 in col:
                nv += 1
                if abs(np.median([x[col[k2]] for x in mine]) - sm["median"]) > 1e-3:
                    vbad.append((c["tag"], "scan summary", k2))
    check("v2 per-query numbers (N x median, N x mean, incl./excl. decrypt, traffic) and measured scans recomputed", not vbad,
          f"{nv} values; {vbad[:3]}")
    rr = defaultdict(int)
    with gzip.open(rp(js["raw_files"]["pairs"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            rr[(r["is_primary_tau"], r["rerandomised"])] += 1
    c2 = v2["rerandomisation_counts"]
    check("re-randomisation counts recomputed from raw_pairs",
          (c2["primary_rows_rerandomised"], c2["primary_rows_not_rerandomised"], c2["other_tau_rows_rerandomised"],
           c2["other_tau_rows_not_rerandomised"]) == (rr[("1", "1")], rr[("1", "0")], rr[("0", "1")], rr[("0", "0")]),
          str(dict(rr)))
    check("large-a costs recomputed from raw", set(big) == set(v2["large_a_costs"]) and
          all(stats_equal(v2["large_a_costs"][k], v) for k, v in big.items()), str(sorted(big)))
    att = []
    with gzip.open(rp(js["raw_files"]["synthetic"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            if r["test"].startswith("attack"):
                att.append({"case": r["case"], "tau": f"{r['a']}/{r['b']}", "ok": r["ok"], "detail": r["detail"]})
    check("attack control rows (m3) recomputed; both present with ok = 1", att == v2["attack_control_rows_v1"] and
          len(att) == 2 and all(a["ok"] == "1" for a in att))
    mcp, mcb = v2["machine_comparison"]["paillier_wp4b_v1"], v2["machine_comparison"]["bfv_wp4_v4"]
    G = 1048576.0
    mbad = []
    for side, src_js, pe, s0, s1 in ((mcp, js, js["process_end"], js["environment"]["machine_at_start"], js["process_end"]["machine"]),
                                     (mcb, bfv, bfv["process_end"], bfv["environment"]["memory_at_start"],
                                      bfv["process_end"]["meminfo"])):
        exp = {"wall_s": src_js["wall_s"], "process_cpu_s": src_js["process_cpu_s"],
               "cpu_over_wall_pct": round(100 * src_js["process_cpu_s"] / src_js["wall_s"], 2),
               "ru_majflt": pe["ru_majflt"], "ru_nivcsw": pe["ru_nivcsw"],
               "swap_free_GiB_start_end": [round(s0["SwapFree_kib"] / G, 2), round(s1["SwapFree_kib"] / G, 2)]}
        mbad += [(side["run"], k) for k, e in exp.items() if side[k] != e]
    lb = [float(c["resources"][s]["meminfo"]["loadavg_1_5_15"][0]) for c in bfv["configs"] for s in ("start", "end")]
    mb = [c["resources"][s]["meminfo"]["MemAvailable_kib"] for c in bfv["configs"] for s in ("start", "end")]
    mbad += [] if mcb["loadavg1_min_max_over_configs"] == [min(lb), max(lb)] else [("bfv", "loadavg")]
    mbad += [] if mcb["MemAvailable_GiB_min_max_over_configs"] == [round(min(mb) / G, 1), round(max(mb) / G, 1)] else [("bfv", "mem")]
    check("machine comparison (M1) values equal the two JSONs", not mbad, str(mbad))
    mdp = rp(js["raw_files"]["pairs"]["path"]).parent / (Path(rp(v2["source_v1_json"])).name.replace("_v1_", "_v2_").replace(".json", ".md"))
    mdt = mdp.read_text() if mdp.exists() else ""
    miss = [f"{v['online_ms_excluding_Z_decrypt_N_x_mean']}" for d in v2["configs"].values() for v in d["per_query_v2"].values()
            if f"**{v['online_ms_excluding_Z_decrypt_N_x_mean']}**" not in mdt]
    check("v2 report MD exists and shows every N x mean online value", mdt != "" and not miss, f"{mdp.name}; missing {miss[:3]}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
