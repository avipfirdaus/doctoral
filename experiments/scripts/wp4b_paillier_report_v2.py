#!/usr/bin/env python3
"""
wp4b_paillier_report_v2.py — regenerate the WP4b-A report as v2 from the EXISTING v1 run (no Paillier rerun), PATCH28/REV28.

Reads only: the v1 JSON (archived), the v1 raw files (_raw_timing/_raw_pairs/_raw_synthetic.csv.gz, unchanged), the BFV v4 JSON
and the BFV v4 run transcript header (start time). Writes `<stem>_v2_<date>.{json,md}` next to the raw files.

What v2 adds (REV28):
  M1  disclosure that the BFV v4 numbers come from a separate run under different machine conditions (swap, MemAvailable, loadavg,
      CPU/wall, ru_majflt, ru_nivcsw, both quoted from the two JSONs); whole-run process_cpu_s, ru_majflt, ru_nivcsw, Threads.
  M2  per-query scan from the raw data: measured per-query sums (test N) and N x mean next to N x median; "no precomputation"
      totals excluding AND including the clinician's decryption; r^N precomputation is single-use per query (Paillier) whereas
      the BFV database encryption is one-time (0 ms precomputation per query).
  m2  rerandomised = 1 exactly on the primary tau, 0 on the other tau (counts from raw_pairs); a = 1 on every primary tau, with
      the cost of a large a (516/1547) from raw_timing.
  m3  proof from the data that the v1 run executed the REV16b attack control (both rows present, ok = 1); the v2 run script
      (wp4b_paillier_final_v2.py) fails hard when no tau with gcd(a+b, phi(N)) = 1 is found.
  m4  sharper §6 (direction of the per-record traffic) and §7 (tau and query count visible to the RS; non-collusion assumption
      in BFV C1; Guard 1 not enforceable by the Paillier RS).
  m5  provenance of the smoke subset (script sha differs from the full run).
  m6  interval notation [-(N-1)/2, +(N-1)/2]; no duplicated phrase in the header.
Usage (repo root; system python3 with numpy):
  nice -n 19 python3 -I experiments/scripts/wp4b_paillier_report_v2.py --v1-json _archive/experiments/results/<dir>/<stem>_v1_<date>.json
"""
import argparse
import copy
import csv
import gzip
import hashlib
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
VERSION = "v2"
BFV_TRANSCRIPT = "experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/process_log/09_wp4_run_v4.txt"
GIB = 1048576.0


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rp(p):
    p = Path(p)
    return p if p.is_absolute() else REPO / p


def st(v):
    a = np.asarray(v, dtype=float)
    return {"n": int(a.size), "median": round(float(np.median(a)), 4), "p95": round(float(np.percentile(a, 95)), 4),
            "mean": round(float(a.mean()), 4), "std": round(float(a.std(ddof=1)) if a.size > 1 else 0.0, 4),
            "min": round(float(a.min()), 4), "max": round(float(a.max()), 4)}


# ============================================================================ derived numbers (raw data only)
def derive(js):
    """Everything v2 adds, computed from the v1 raw files."""
    cfgs = {(c["tier"], c["L"]): c for c in js["configs"]}
    prim = {k: c["primary_tau_for_timing"] for k, c in cfgs.items()}
    per_q = defaultdict(lambda: defaultdict(dict))        # (tier, L) -> query_row -> op -> value / list
    pair_ops = ("rs_online_per_pair_ms", "rs_eval_per_pair_ms", "rs_rerand_offline_rN_ms", "clin_decrypt_Z_ms")
    q_ops = ("clin_query_encrypt_online_ms", "clin_query_encrypt_offline_rN_ms", "rs_per_query_total_primary_ms")
    big_a = defaultdict(list)
    xw = defaultdict(list)
    with gzip.open(rp(js["raw_files"]["timing"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            if r["warmup"] == "1" or not r["tier"]:
                continue
            k, op, v = (r["tier"], int(r["L"])), r["operation"], float(r["ms"])
            if op in pair_ops:
                per_q[k][r["query_row"]].setdefault(op, []).append(v)
                if op == "rs_eval_per_pair_ms":
                    xw[k].append(int(r["x_weight"]))
            elif op in q_ops:
                per_q[k][r["query_row"]][op] = v
            elif op in ("rs_norm_pow_a_other_tau_ms", "rs_affine_Z_other_tau_ms") and int(r["a"]) >= 100:
                big_a[(op, f"{r['a']}/{r['b']}")].append(v)
    out = {}
    for k, c in cfgs.items():
        tm = c["timing_ms"]
        scans = []
        for q, d in sorted(per_q[k].items(), key=lambda kv: int(kv[0])):
            n = len(d["rs_online_per_pair_ms"])
            online = d["clin_query_encrypt_online_ms"] + d["rs_per_query_total_primary_ms"] + sum(d["rs_online_per_pair_ms"])
            dec = sum(d["clin_decrypt_Z_ms"])
            off = d["clin_query_encrypt_offline_rN_ms"] + sum(d["rs_rerand_offline_rN_ms"])
            scans.append({"query_row": int(q), "N_test_records": n, "online_excl_decrypt_ms": round(online, 1),
                          "clinician_decrypt_ms": round(dec, 1), "offline_single_use_rN_ms": round(off, 1),
                          "total_excl_decrypt_ms": round(online + off, 1), "total_incl_decrypt_ms": round(online + off + dec, 1),
                          "rs_scan_sum_ms": round(sum(d["rs_online_per_pair_ms"]), 2),
                          "rs_scan_N_x_median_ms": round(n * tm["rs_online_per_pair_ms"]["median"], 2)})
        pq = {}
        for name, v in c["per_query"].items():
            N = v["N"]
            mean_on = tm["clin_query_encrypt_online_ms"]["mean"] + tm["rs_per_query_total_primary_ms"]["mean"] + \
                N * tm["rs_online_per_pair_ms"]["mean"]
            dec_med, dec_mean = N * tm["clin_decrypt_Z_ms"]["median"], N * tm["clin_decrypt_Z_ms"]["mean"]
            off_clin_mean = tm["clin_query_encrypt_offline_rN_ms"]["mean"]
            off_rs_mean = N * tm["rs_rerand_offline_rN_ms"]["mean"]
            pq[name] = {
                "N": N,
                "online_ms_excluding_Z_decrypt_N_x_median": v["online_ms_excluding_Z_decrypt"],
                "online_ms_excluding_Z_decrypt_N_x_mean": round(mean_on, 1),
                "N_x_median_vs_N_x_mean_pct": round(100.0 * (mean_on / v["online_ms_excluding_Z_decrypt"] - 1.0), 1),
                "plus_clinician_Z_decrypt_ms_N_x_median": v["plus_clinician_Z_decrypt_ms"],
                "plus_clinician_Z_decrypt_ms_N_x_mean": round(dec_mean, 1),
                "offline_single_use_per_query_ms_N_x_median": round(v["offline_clinician_rN_ms"] + v["offline_rs_rN_ms"], 1),
                "offline_single_use_per_query_ms_N_x_mean": round(off_clin_mean + off_rs_mean, 1),
                "no_precomputation_total_excluding_Z_decrypt_ms_N_x_median": v["no_precomputation_total_excluding_Z_decrypt_ms"],
                "no_precomputation_total_including_Z_decrypt_ms_N_x_median":
                    round(v["no_precomputation_total_excluding_Z_decrypt_ms"] + dec_med, 1),
                "no_precomputation_total_excluding_Z_decrypt_ms_N_x_mean": round(mean_on + off_clin_mean + off_rs_mean, 1),
                "no_precomputation_total_including_Z_decrypt_ms_N_x_mean":
                    round(mean_on + off_clin_mean + off_rs_mean + dec_mean, 1),
                "bfv_v4_t1032193_online_excl_decrypt_ms": v["bfv_v4"].get("1032193", {}).get("online_ms_excluding_Z_decrypt"),
                "bfv_v4_t1032193_plus_key_holder_decrypt_ms": v["bfv_v4"].get("1032193", {}).get("plus_key_holder_Z_decrypt_ms"),
                "bfv_v4_precomputation_per_query_ms": 0.0,
                "paillier_response_bytes_total": N * c["sizes"]["response_bytes_per_record"],
                "bfv_v4_Z_ct_bytes_total_cloud_to_key_holder": N * c["bfv_v4_sizes"]["ct_Z_bytes"],
            }
        w = np.asarray(xw[k])
        out[c["tag"]] = {"measured_per_query_scan": scans,
                         "measured_per_query_scan_summary": {
                             k2: st([s[k2] for s in scans]) for k2 in ("N_test_records", "online_excl_decrypt_ms",
                                                                      "clinician_decrypt_ms", "offline_single_use_rN_ms",
                                                                      "total_excl_decrypt_ms", "total_incl_decrypt_ms")},
                         "rs_scan_sum_vs_N_x_median_pct": round(100.0 * (sum(s["rs_scan_sum_ms"] for s in scans) /
                                                                         sum(s["rs_scan_N_x_median_ms"] for s in scans) - 1.0), 1),
                         "x_weight_evaluated_pairs": {"median": float(np.median(w)), "mean": round(float(w.mean()), 2),
                                                      "max": int(w.max())},
                         "per_query_v2": pq,
                         "primary_tau": prim[k], "primary_a": int(prim[k].split("/")[0])}
    # rerandomised counts (m2)
    rr = defaultdict(int)
    with gzip.open(rp(js["raw_files"]["pairs"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            rr[(r["is_primary_tau"], r["rerandomised"])] += 1
    # REV16b control rows in the v1 run (m3)
    att = []
    with gzip.open(rp(js["raw_files"]["synthetic"]["path"]), "rt") as fh:
        for r in csv.DictReader(fh):
            if r["test"].startswith("attack"):
                att.append({"case": r["case"], "tau": f"{r['a']}/{r['b']}", "ok": r["ok"], "detail": r["detail"]})
    return out, {"primary_rows_rerandomised": rr[("1", "1")], "primary_rows_not_rerandomised": rr[("1", "0")],
                 "other_tau_rows_rerandomised": rr[("0", "1")], "other_tau_rows_not_rerandomised": rr[("0", "0")]}, \
        {f"{op}@{t}": st(v) for (op, t), v in sorted(big_a.items())}, att


def machine_compare(js, bfv):
    m0, m1 = js["environment"]["machine_at_start"], js["process_end"]["machine"]
    b0, b1 = bfv["environment"]["memory_at_start"], bfv["process_end"]["meminfo"]
    hdr = (rp(BFV_TRANSCRIPT).read_text().splitlines() or [""])[0]
    mt = re.search(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d JST)", hdr)
    lp = [float(c["resources"]["start"]["loadavg_1_5_15"][0]) for c in js["configs"]] + \
        [float(c["resources"]["end"]["loadavg_1_5_15"][0]) for c in js["configs"]]
    lb = [float(c["resources"]["start"]["meminfo"]["loadavg_1_5_15"][0]) for c in bfv["configs"]] + \
        [float(c["resources"]["end"]["meminfo"]["loadavg_1_5_15"][0]) for c in bfv["configs"]]
    ma = [c["resources"][s]["MemAvailable_kib"] for c in js["configs"] for s in ("start", "end")]
    mb = [c["resources"][s]["meminfo"]["MemAvailable_kib"] for c in bfv["configs"] for s in ("start", "end")]

    def side(name, start, wall, cpu, maj, niv, s0, s1, gov, lav, mav, thr):
        return {"run": name, "started": start, "wall_s": wall, "process_cpu_s": cpu, "cpu_over_wall_pct": round(100 * cpu / wall, 2),
                "ru_majflt": maj, "ru_nivcsw": niv, "threads": thr, "governor": gov,
                "swap_free_GiB_start_end": [round(s0["SwapFree_kib"] / GIB, 2), round(s1["SwapFree_kib"] / GIB, 2)],
                "swap_total_GiB": round(s0["SwapTotal_kib"] / GIB, 1),
                "MemAvailable_GiB_min_max_over_configs": [round(min(mav) / GIB, 1), round(max(mav) / GIB, 1)],
                "loadavg1_min_max_over_configs": [min(lav), max(lav)]}
    return {"paillier_wp4b_v1": side("Paillier WP4b-A v1", js["environment"]["started"], js["wall_s"], js["process_cpu_s"],
                                     js["process_end"]["ru_majflt"], js["process_end"]["ru_nivcsw"], m0, m1,
                                     m0.get("cpu_governor"), lp, ma, js["process_end"].get("Threads")),
            "bfv_wp4_v4": side("BFV WP4 v4", mt.group(1) if mt else None, bfv["wall_s"], bfv["process_cpu_s"],
                               bfv["process_end"]["ru_majflt"], bfv["process_end"]["ru_nivcsw"], b0, b1,
                               bfv["environment"].get("cpu_governor"), lb, mb, None),
            "same_cpu": js["environment"]["cpu"] == bfv["environment"]["cpu"],
            "same_host": js["environment"]["hostname_hash"] == bfv["environment"]["hostname_hash"],
            "note": ("Two separate runs on the same shared desktop (governor powersave, not a dedicated idle machine, frequency "
                     "not fixed); single thread each, ru_majflt = 0 and CPU/wall > 99.9 % in both, but swap/MemAvailable "
                     "differ. Ratios Paillier/BFV are single-thread, non-dedicated measurements; re-measure both on an idle "
                     "machine with a fixed governor if a final C1 latency table needs it.")}


# ============================================================================ report
def render_md(js):
    e, p = js["environment"], []
    m0 = e["machine_at_start"]
    v2 = js["v2_report"]
    w = p.append
    w(f"# WP4b-A — Paillier baseline (clinician key) — {js['data_label']} (report {js['version']}, {js['date']})\n")
    w("**PROTOCOL-STEP LOWER BOUND.** " + js["scope"] + "\n")
    w("**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, "
      "seed 0) + SYNTHETIC control/edge vectors. Every test query is a SYNTHETIC spike-in case on the REAL background. "
      "Same pairs and τ as WP4 v4 (BFV). Controlled benchmark, not clinical data.\n")
    w(f"**Report v2 = the v1 run re-rendered (PATCH28 / REV28), no Paillier rerun.** Data produced by `{js['script']}` "
      f"(sha256 `{js['script_sha256']}`, unchanged). v2 numbers computed by `{v2['render_script']}` (sha256 "
      f"`{v2['render_script_sha256']}`) from the v1 JSON `{v2['source_v1_json']}` (sha256 `{v2['source_v1_json_sha256']}`) and "
      f"the unchanged raw files (§8). Changes v1 → v2: §13.\n")
    w(f"{e['cpu']}, {e['logical_cpus']} logical CPUs, OMP_NUM_THREADS={e['OMP_NUM_THREADS']}, {e['os']}, Python {e['python']}, "
      f"phe {e['phe']}, gmpy2 {e['gmpy2']} ({e['gmp']}), phe uses gmpy2: {e['phe_uses_gmpy2']}. Run started {e['started']}, "
      f"wall {js['wall_s']} s. Arguments: `{json.dumps(js['args'])}`.\n")
    w(f"Inputs (+ BFV v4 JSON) SHA-256 identical before/after the run: **{js['inputs_unchanged']}**; "
      f"identical again when v2 was rendered: **{v2['inputs_unchanged_at_render']}**.\n")
    w("## 1. Key and validity assumptions\n")
    w(f"Modulus {js['key_bits']} bit (≈128-bit security); ciphertext {js['configs'][0]['sizes']['ciphertext_bytes']} B. "
      f"Key generation (phe, {js['keygen_ms']['n']} reps after 1 warm-up): median {js['keygen_ms']['median']} ms, "
      f"p95 {js['keygen_ms']['p95']} ms. Key validity per configuration key: "
      + "; ".join(f"{c['tag']}: {c['key_validity']}" for c in js["configs"]) + ". "
      "gcd(N, φ(N)) = 1 is checked with the secret key (in deployment: assumption of a valid public key); "
      "gcd(C_j, N) = 1 for all j is checked by the RS with ONE gcd on [[|q|]] = ∏ C_j per query: "
      + ", ".join(f"{c['tag']} {c['gcd_Cj_N_all_1']}" for c in js["configs"]) + ". "
      "Decryption maps Z_N to the signed interval [-(N-1)/2, +(N-1)/2] (N odd).\n")
    w("## 2. Correctness (Paillier vs plaintext Fraction and vs BFV v4 raw_pairs, same pairs and τ)\n")
    w("| tier | L | τ | BFV t | pairs | mismatch Z (plain) | mismatch bit (Fraction) | BFV rows matched | mismatch Z (BFV) | "
      "mismatch bit (BFV) | Z range | Paillier TP/FP/FN/TN |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for t in c["taus"]:
            g = c["exactness"][t["tau"]]
            pc = g["paillier"]
            w(f"| {c['tier']} | {c['L']} | {t['tau']} | {','.join(map(str, t['bfv_t_values']))} | {g['pairs']} | "
              f"{g['mismatch_Z_plain']} | {g['mismatch_bit_fraction']} | {g['bfv_rows_matched']} | {g['mismatch_Z_bfv']} | "
              f"{g['mismatch_bit_bfv']} | [{g['Zmin']}, {g['Zmax']}] | {pc['TP']}/{pc['FP']}/{pc['FN']}/{pc['TN']} |")
    rr = v2["rerandomisation_counts"]
    w(f"\nTotal pair × τ evaluations: {js['totals']['pair_tau_evaluations']}; BFV v4 rows matched "
      f"{js['totals']['bfv_rows_matched']} of {js['totals']['bfv_rows_in_scope']} in scope (a Paillier (pair, τ) matches one "
      f"BFV row per t at which v4 evaluated that τ); Z/bit mismatches vs plain {js['totals']['mismatch_plain']}, vs BFV "
      f"{js['totals']['mismatch_bfv']}. Guard 2 is not relevant for Paillier (plaintext space Z_N, |Z| ≤ "
      f"{js['totals']['max_abs_Z']} ≪ N/2).\n")
    w(f"**Re-randomisation scope (REV28 m2).** Every reply at the primary τ (the τ that is timed) is re-randomised: "
      f"{rr['primary_rows_rerandomised']} rows `rerandomised = 1` (not re-randomised: {rr['primary_rows_not_rerandomised']}). "
      f"The other τ re-use the same [[c_i]] and are decrypted only to check exactness, without re-randomisation: "
      f"{rr['other_tau_rows_not_rerandomised']} rows `rerandomised = 0` (re-randomised: {rr['other_tau_rows_rerandomised']}). "
      "The 18 edge-vector evaluations and the controls (§3) are re-randomised. Re-randomisation does not change the plaintext, "
      "so the exactness of the other τ is not affected; it only removes ~25.4 ms per (pair, τ) of timing that is not reported.\n")
    w("**a = 1 on every primary τ** (" + ", ".join(f"{c['tag']} {v2['configs'][c['tag']]['primary_tau']}" for c in js["configs"]) +
      "), so `rs_norm_pow_a_primary_ms` (≈3–4 µs) performs no modular multiplication. Cost for a large a, from the raw "
      "timing of the non-primary τ: " + "; ".join(f"{k}: median {v['median']} ms (n = {v['n']})"
                                                    for k, v in v2["large_a_costs"].items()) +
      ". Both stay far below the per-query norm sum (31–64 ms).\n")
    w("## 3. SYNTHETIC controls\n")
    cr = js["controls"]
    for k, v in cr.items():
        if k not in ("edge_details", "attack_demo"):
            w(f"- {k}: {'PASS' if v else 'FAIL'}")
    w(f"- REV16b attack demo (r_j = p_j, SYNTHETIC L = 200): {json.dumps(cr.get('attack_demo'))}")
    w("- Edge vectors |q| = |x_i| = 500 (L = 1000, SYNTHETIC), τ that bound or wrap in BFV: " +
      "; ".join(f"{d['tau']} {d['pair']} Z={d['Z_paillier']} ({'exact' if d['exact'] else 'WRONG'})" for d in cr["edge_details"]))
    a3 = v2["attack_control_rows_v1"]
    w(f"- **REV28 m3 (silent skip).** In the v1 script, if no candidate τ had gcd(a+b, φ(N)) = 1 the attack control was "
      f"skipped without failing the exit code. The v1 run is NOT affected: τ = {cr['attack_demo']['tau']} was used and the raw "
      f"synthetic file holds both attack rows ({'; '.join(f'{r['case']} τ {r['tau']} ok = {r['ok']}' for r in a3)}). The run "
      f"script v2 (`experiments/scripts/wp4b_paillier_final_v2.py`, not run on the benchmark) searches the smallest odd prime "
      f"k ≥ 5 with gcd(k, φ(N)) = 1 (τ = 1/(k − 1)) and raises an error if none is found.\n")
    w("## 4. Latency (ms; median / p95 / mean ± std (n); warm-up excluded, kept raw)\n")
    keys = ["clin_query_encrypt_total_ms", "clin_query_encrypt_offline_rN_ms", "clin_query_encrypt_online_ms",
            "rs_norm_sum_ms", "rs_gcd_check_ms", "rs_norm_invert_ms", "rs_norm_pow_a_primary_ms",
            "rs_inner_product_ms", "rs_affine_Z_primary_ms", "rs_eval_per_pair_ms", "rs_rerand_offline_rN_ms",
            "rs_rerand_online_mul_ms", "rs_online_per_pair_ms", "clin_decrypt_Z_ms"]
    w("| tier | L | " + " | ".join(keys) + " |")
    w("|---|---|" + "---|" * len(keys))
    f = lambda s: f"{s['median']} / {s['p95']} / {s['mean']} ± {s['std']} ({s['n']})" if s.get("n") else "–"
    for c in js["configs"]:
        w(f"| {c['tier']} | {c['L']} | " + " | ".join(f(c["timing_ms"].get(k, {})) for k in keys) + " |")
    w("\nThe RS evaluation per record (`rs_inner_product_ms`, hence `rs_eval_per_pair_ms` and `rs_online_per_pair_ms`) does "
      "|x_i| − 1 multiplications mod N², so it grows with |x_i| (BFV: constant). |x_i| of the evaluated pairs (median / mean / "
      "max): " + "; ".join(f"{t} {d['x_weight_evaluated_pairs']['median']:g} / {d['x_weight_evaluated_pairs']['mean']} / "
                            f"{d['x_weight_evaluated_pairs']['max']}" for t, d in v2["configs"].items()) + ".")
    mb = js.get("micro_crt")
    if mb:
        w(f"\nOptional micro-benchmark (key holder only, NOT in the main tables): r^N standard {mb['standard_rN_ms']['median']} ms "
          f"vs CRT {mb['crt_rN_key_holder_ms']['median']} ms (n = {mb['crt_rN_key_holder_ms']['n']}; equal: {mb['crt_equals_standard']}).\n")
    w("## 5. Paillier vs BFV v4 (per pair and per query)\n")
    mc = v2["machine_comparison"]
    pa, bf = mc["paillier_wp4b_v1"], mc["bfv_wp4_v4"]
    w(f"**Separate runs, different machine state (REV28 M1).** The BFV v4 numbers are copied from the v4 JSON: a separate "
      f"run (started {bf['started']}, wall {bf['wall_s']} s) on the same CPU/host (same CPU: {mc['same_cpu']}, same host hash: "
      f"{mc['same_host']}) but with swap {bf['swap_free_GiB_start_end'][0]}→{bf['swap_free_GiB_start_end'][1]} of "
      f"{bf['swap_total_GiB']} GiB free, MemAvailable {bf['MemAvailable_GiB_min_max_over_configs'][0]}–"
      f"{bf['MemAvailable_GiB_min_max_over_configs'][1]} GiB, loadavg1 {bf['loadavg1_min_max_over_configs'][0]}–"
      f"{bf['loadavg1_min_max_over_configs'][1]}; the Paillier run had swap {pa['swap_free_GiB_start_end'][0]}→"
      f"{pa['swap_free_GiB_start_end'][1]} GiB free, MemAvailable {pa['MemAvailable_GiB_min_max_over_configs'][0]}–"
      f"{pa['MemAvailable_GiB_min_max_over_configs'][1]} GiB, loadavg1 {pa['loadavg1_min_max_over_configs'][0]}–"
      f"{pa['loadavg1_min_max_over_configs'][1]}. Both: governor `{pa['governor']}` / `{bf['governor']}`, 1 thread, ru_majflt "
      f"{pa['ru_majflt']} / {bf['ru_majflt']}, CPU/wall {pa['cpu_over_wall_pct']} % / {bf['cpu_over_wall_pct']} %. "
      + mc["note"] + " Details: §8.\n")
    w("Per record (medians; Paillier p95 in brackets):\n")
    w("| tier | L | Paillier RS eval/pair | + rerand online | rerand r^N (offline, single-use) | clin decrypt Z | BFV server_eval_per_pair (t=1032193, separate run) | BFV decrypt Z |")
    w("|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        tm, b = c["timing_ms"], c.get("bfv_v4_timing_t1032193", {})
        w(f"| {c['tier']} | {c['L']} | {tm['rs_eval_per_pair_ms']['median']} (p95 {tm['rs_eval_per_pair_ms']['p95']}) | "
          f"{tm['rs_online_per_pair_ms']['median']} (p95 {tm['rs_online_per_pair_ms']['p95']}) | "
          f"{tm['rs_rerand_offline_rN_ms']['median']} | {tm['clin_decrypt_Z_ms']['median']} | "
          f"{b.get('server_eval_per_pair_ms', {}).get('median', '–')} (p95 {b.get('server_eval_per_pair_ms', {}).get('p95', '–')}) | "
          f"{b.get('decrypt_Z_test_only_ms', {}).get('median', '–')} |")
    w("\n**Measured per-query scan (REV28 M2).** Sum over the actual test records of each query, from the raw data (10 queries "
      "per configuration): online = clinician online encryption + RS per-query steps + Σ (inner product + affine + online "
      "re-randomisation); offline single-use = clinician L × r^N + RS Σ r^N; decrypt = Σ clinician decryption. Median over the "
      "10 queries [min, max]; N = test records of the query.\n")
    w("| tier | L | N (median [min, max]) | online excl. decrypt (ms) | clinician decrypt (ms) | offline single-use r^N (s) | "
      "total excl. decrypt (s) | total incl. decrypt (s) | Σ RS scan vs N × median |")
    w("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        d = v2["configs"][c["tag"]]
        s = d["measured_per_query_scan_summary"]
        g = lambda k, sc=1.0, nd=1: (f"{s[k]['median'] / sc:.{nd}f} [{s[k]['min'] / sc:.{nd}f}, {s[k]['max'] / sc:.{nd}f}]")
        w(f"| {c['tier']} | {c['L']} | {g('N_test_records', 1, 0)} | {g('online_excl_decrypt_ms')} | {g('clinician_decrypt_ms')} | "
          f"{g('offline_single_use_rN_ms', 1000, 2)} | {g('total_excl_decrypt_ms', 1000, 2)} | {g('total_incl_decrypt_ms', 1000, 2)} | "
          f"{d['rs_scan_sum_vs_N_x_median_pct']:+.1f} % |")
    w("\n**Per query at the same N as the BFV v4 formula.** Because the Paillier RS cost grows with |x_i| and |x_i| is skewed "
      "in ALL, N × median under-estimates the scan; N × mean (from the same raw samples) is reported next to it and is the "
      "value to quote (the measured sums above agree with N × mean). Totals are given excluding and including the clinician's "
      "decryption of the N replies. **The Paillier offline part is single-use per query**: L fresh r_j^N for the query "
      "ciphertexts and N fresh r_i^N for the re-randomised replies are consumed by every query and may not be reused; it "
      "therefore bounds the sustained single-thread query rate (≈ total excl. decrypt per query). The BFV database encryption "
      "is one-time for all later queries; BFV has **0 ms precomputation per query** (its online column is the whole per-query "
      "cost, from the separate v4 run).\n")
    w("| tier | L | N | Paillier online excl. dec. (N×median / **N×mean**) (ms) | Δ | + N × clinician decrypt (ms) | "
      "offline single-use per query: clin + RS (s) | total, no precomputation, excl. / incl. decrypt (s, N×mean) | "
      "BFV v4 online t=1032193 (s) | BFV + N × key-holder decrypt (s) | BFV precomputation per query |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for name, v in v2["configs"][c["tag"]]["per_query_v2"].items():
            o = c["per_query"][name]
            w(f"| {c['tier']} | {c['L']} | {v['N']} | {v['online_ms_excluding_Z_decrypt_N_x_median']} / "
              f"**{v['online_ms_excluding_Z_decrypt_N_x_mean']}** | {v['N_x_median_vs_N_x_mean_pct']:+.1f} % | "
              f"{v['plus_clinician_Z_decrypt_ms_N_x_mean']} | {o['offline_clinician_rN_ms'] / 1000:.1f} + "
              f"{o['offline_rs_rN_ms'] / 1000:.2f} | {v['no_precomputation_total_excluding_Z_decrypt_ms_N_x_mean'] / 1000:.1f} / "
              f"**{v['no_precomputation_total_including_Z_decrypt_ms_N_x_mean'] / 1000:.1f}** | "
              f"{v['bfv_v4_t1032193_online_excl_decrypt_ms'] / 1000:.2f} | {v['bfv_v4_t1032193_plus_key_holder_decrypt_ms'] / 1000:.3f} | "
              f"0 ms |")
    w("\nThe N × median values of report v1 are kept in the JSON (`per_query`, unchanged) and in the column above. Never quote "
      "the Paillier online column without the decryption column, the single-use offline precomputation, and the privacy "
      "limits of §7 (the clinician sees every Z_i; no binary check, no Guard 1; the RS holds x_i in plaintext).\n")
    w("## 6. Sizes and direction of traffic\n")
    w("| tier | L | query (L ciphertexts), clinician → RS | reply per record | RS storage per record | BFV query ct, clinician → cloud | BFV Z ct per record, cloud → key-holder RS | BFV per patient (cloud storage) |")
    w("|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        s, b = c["sizes"], c.get("bfv_v4_sizes", {})
        kib = lambda x: f"{x / 1024:.1f} KiB" if isinstance(x, (int, float)) else "–"
        w(f"| {c['tier']} | {c['L']} | {kib(s['query_bytes'])} ({s['query_ciphertexts']} × {s['ciphertext_bytes']} B) | "
          f"{s['response_bytes_per_record']} B, RS → clinician | plaintext x_i | {kib(b.get('ct_query_vector_bytes'))} | "
          f"{kib(b.get('ct_Z_bytes'))} | {kib(b.get('ct_per_patient_bytes'))} |")
    w("\nPer query at the BFV N: " + "; ".join(
        f"{c['tag']} N = {v['N']}: Paillier {v['paillier_response_bytes_total'] / 1048576:.2f} MiB RS → clinician vs BFV "
        f"{v['bfv_v4_Z_ct_bytes_total_cloud_to_key_holder'] / 1048576:.1f} MiB cloud → key-holder RS (the BFV clinician receives "
        f"only the bit)" for c in js["configs"] for v in [list(v2['configs'][c['tag']]['per_query_v2'].values())[-1]]) +
      ". Paillier sizes are raw fixed-width integers (no framing); BFV sizes are OpenFHE binary serialisation (v4).\n")
    w("## 7. Who sees what (no new claim; BFV vs additive HE was compared before: EdalatNejad et al., PoPETs 2023, "
      "doi:10.56553/popets-2023-0091, Fig. 8; Titus et al. 2018 [PERLU VERIFIKASI])\n")
    w("| party | Paillier WP4b-A (this run) | BFV C1 single key (WP4 v4) |")
    w("|---|---|---|")
    w("| clinician | holds the key; sees Z_i of EVERY record exactly (score, bounds on c_i and |x_i|, |x_i| mod (a+b); "
      "alleles via 2-query differentials) | sends [[q]]; sees only what the key holder releases |")
    w("| RS / cloud | holds x_i in plaintext; sees only ciphertexts of q (IND-CPA) and learns nothing of q under semi-honest "
      "behaviour, but sees the public τ = a/b and the clinician's identity and number of queries; must re-randomise every "
      "reply (else supp(x_i) leaks, §3) | cloud sees ciphertexts, the public τ and the query count; confidentiality of q "
      "against the cloud rests on non-collusion of cloud and key-holder RS (WP4 v4 §10) |")
    w("| key holder ≠ clinician | n/a (clinician is the key holder) | hospital key holder decrypts |q|, γ and Z_i → learns "
      "c_i for all i and much of q (CLAUDE.md §7 2026-12-01); closed only in J1 |")
    w("| query validity | none enforceable by the RS beyond group membership (one gcd on ∏C_j) and its own [[|q|]]: q_j ∈ {0,1} "
      "and Guard 1 (1 ≤ |q| ≤ w_max) are NOT enforced (q = 0 reveals |x_i| = −Z_i/a for all N records in one query; "
      "q_j = 2^j reveals ~3,050 loci per query in a 3072-bit plaintext; both are analysis from REV28 m4, NOT tested here); a fix needs O(L) ZK proofs | k = 3 random binary "
      "checks + |q| range (Q30) |")
    w("| output | exact Z_i (Mode B only; 1 bit would need an interactive comparison) | key holder releases the bit |\n")
    w("## 8. Resources and machine state (recorded automatically)\n")
    w(f"Machine at start: governor `{m0.get('cpu_governor')}`, cur {m0.get('cpu_cur_khz')} kHz (max {e.get('cpu_max_khz')}), "
      f"RAM {m0.get('MemTotal_kib', 0) / GIB:.1f} GiB total, MemAvailable {m0.get('MemAvailable_kib', 0) / GIB:.1f} GiB, "
      f"swap {m0.get('SwapFree_kib', 0) / GIB:.2f} of {m0.get('SwapTotal_kib', 0) / GIB:.1f} GiB free, loadavg "
      f"{m0.get('loadavg_1_5_15')}.\n")
    pe = js["process_end"]
    w(f"**Whole run (REV28 M1):** process_cpu_s {js['process_cpu_s']} s of wall {js['wall_s']} s "
      f"({pa['cpu_over_wall_pct']} %), ru_majflt {pe['ru_majflt']}, ru_nivcsw {pe['ru_nivcsw']}, Threads {pe.get('Threads')}, "
      f"VmHWM {pe['VmHWM_kib'] / 1024:.0f} MiB.\n")
    w("| tier | L | wall (s) | CPU (s) | peak RSS (MiB) | loadavg1 start→end | MemAvailable start→end (GiB) | swap free start→end (GiB) | governor |")
    w("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        r = c["resources"]; s0, s1 = r["start"], r["end"]
        w(f"| {c['tier']} | {c['L']} | {r['wall_s']} | {r['process_cpu_s']} | {(r.get('peak_rss_kib') or 0) / 1024:.0f} | "
          f"{s0.get('loadavg_1_5_15', ['?'])[0]}→{s1.get('loadavg_1_5_15', ['?'])[0]} | "
          f"{s0.get('MemAvailable_kib', 0) / GIB:.1f}→{s1.get('MemAvailable_kib', 0) / GIB:.1f} | "
          f"{s0.get('SwapFree_kib', 0) / GIB:.2f}→{s1.get('SwapFree_kib', 0) / GIB:.2f} | {s0.get('cpu_governor')} |")
    w("\n**Paillier run vs BFV v4 run** (both values from the two JSONs; loadavg1 and MemAvailable over the per-configuration "
      "start/end samples):\n")
    w("| | started | wall (s) | CPU (s) | CPU/wall | ru_majflt | ru_nivcsw | swap free start→end (GiB) | MemAvailable (GiB) | loadavg1 | governor |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    for s in (pa, bf):
        w(f"| {s['run']} | {s['started']} | {s['wall_s']} | {s['process_cpu_s']} | {s['cpu_over_wall_pct']} % | {s['ru_majflt']} | "
          f"{s['ru_nivcsw']} | {s['swap_free_GiB_start_end'][0]}→{s['swap_free_GiB_start_end'][1]} of {s['swap_total_GiB']} | "
          f"{s['MemAvailable_GiB_min_max_over_configs'][0]}–{s['MemAvailable_GiB_min_max_over_configs'][1]} | "
          f"{s['loadavg1_min_max_over_configs'][0]}–{s['loadavg1_min_max_over_configs'][1]} | {s['governor']} |")
    w("\nRaw data (gzip CSV, streamed during the v1 run; unchanged, re-hashed at render):\n")
    for k, v in js["raw_files"].items():
        w(f"- `{v['path']}`: {v['data_rows']} rows, sha256 `{v['sha256']}` (same at render: {v2['raw_sha256_unchanged_at_render'][k]})")
    w("\n## 9. Not covered (written, not claimed closed)\n")
    for t in js["not_covered"]:
        w(f"- {t}")
    w("- machine: shared desktop, governor powersave (frequency not fixed), not a dedicated idle machine; BFV v4 and Paillier "
      "are separate runs with different swap/memory state (§5, §8)")
    w("- the per-record Paillier cost depends on |x_i|; per-query numbers are for these cohorts' |x_i| distributions (§4, §5)")
    w("\n## 10. Automatic checks of the v1 run (all fed the exit code)\n")
    for k, v in js["overall_checks"].items():
        w(f"- {k}: {'SKIPPED (smoke subset)' if v is None else ('PASS' if v else 'FAIL')}")
    w(f"\nExit code of the v1 run: {js['exit_code']}. Independent check of this v2 report and the raw data: "
      "`experiments/scripts/wp4b_paillier_raw_verify_v2.py`.\n")
    w("## 11. Provenance (REV28 m5)\n")
    w("- The smoke subset (`smoke_subset/`, labelled SMOKE, not for any table) was produced by the script with sha256 "
      "`6cc286f2…`; the script was then edited (output stem tagged with the tier subset for split runs only) and the full run "
      f"used sha256 `{js['script_sha256']}`, which is the file in the repository now. The smoke numbers are not used anywhere.")
    w("- The data-producing script `experiments/scripts/wp4b_paillier_final.py` (v1) is unchanged. "
      "`experiments/scripts/wp4b_paillier_final_v2.py` carries the m3/m6 fixes for future runs and was not used for these data.\n")
    w("## 12. Scope note\n")
    w("Protocol-step lower bound for the clinician-key Paillier variant (WP4b-A): what the protocol steps cost in phe/gmpy2, "
      "not an optimised implementation and not a like-for-like security comparison with BFV C1 (§7).\n")
    w("## 13. Changes v1 → v2 (REV28)\n")
    for t in v2["changes"]:
        w(f"- {t}")
    return "\n".join(p)


CHANGES = [
    "M1: §5 and §8 disclose that the BFV v4 numbers are from a separate run with different swap/MemAvailable/loadavg "
    "(quoted from both JSONs); whole-run process_cpu_s, ru_majflt, ru_nivcsw, Threads printed; §9 lists the machine limitation.",
    "M2: per-query scan measured from the raw data (sums over the actual test records) and N × mean next to N × median; "
    "totals excluding and including the clinician decryption; the Paillier offline r^N part is labelled single-use per query, "
    "BFV precomputation per query = 0 ms (one-time DB encryption).",
    "m1: verifier v2 (`wp4b_paillier_raw_verify_v2.py`) checks every per_query field (incl. the BFV v4 values against the v4 "
    "JSON), keygen and micro-benchmark rows, query encryption total = offline + online, is_positive against the TSV, and all v2 "
    "numbers.",
    "m2: re-randomisation scope (counts from raw_pairs) and a = 1 on every primary τ (with the large-a cost) written in §2.",
    "m3: v1 run shown unaffected from the raw data; the hard error is in the run script v2 only.",
    "m4: §6 traffic direction per query; §7 τ/query count visible to the RS, non-collusion assumption for BFV C1, Guard 1 not "
    "enforceable by the Paillier RS.",
    "m5: provenance note §11.",
    "m6: header no longer repeats the 'implementation-time' phrase; signed interval written [-(N-1)/2, +(N-1)/2].",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v1-json", required=True)
    args = ap.parse_args()
    src = rp(args.v1_json)
    js1 = json.loads(src.read_text())
    if js1.get("version") != "v1" or js1["args"]["smoke"] or js1["exit_code"] != 0:
        raise SystemExit("expects the full v1 run JSON with exit code 0")
    raw_ok = {k: sha256(rp(v["path"])) == v["sha256"] for k, v in js1["raw_files"].items()}
    if not all(raw_ok.values()):
        raise SystemExit(f"raw files changed since the v1 run: {raw_ok}")
    inputs_now = {k: sha256(rp(k)) for k in js1["inputs_sha256_before"]}
    bfv = json.loads(rp(js1["bfv_v4_json"]).read_text())
    derived, rr, big_a, att = derive(js1)
    js = copy.deepcopy(js1)
    js["version"] = VERSION
    js["scope"] = ("Clinician-key Paillier evaluation of [[Z_i]] (WP4b-A) = protocol-step lower bound, not an "
                   "implementation-time lower bound (phe/gmpy2 in Python, no CRT encryption, no packing). A 1-bit release "
                   "needs an interactive comparison (Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004), not "
                   "implemented or measured.")
    js["v2_report"] = {
        "patch": "research_management/task_specs/PATCH28_apply_REV28_fixes.md",
        "review": "internal_review/reviews/review_WP4b_A_paillier_v1_2026-12-06.md",
        "no_rerun": True,
        "render_script": str(Path(__file__).resolve().relative_to(REPO)),
        "render_script_sha256": sha256(Path(__file__)),
        "source_v1_json": str(src.relative_to(REPO)) if src.is_relative_to(REPO) else str(src),
        "source_v1_json_sha256": sha256(src),
        "bfv_v4_transcript": BFV_TRANSCRIPT,
        "raw_sha256_unchanged_at_render": raw_ok,
        "inputs_sha256_at_render": inputs_now,
        "inputs_unchanged_at_render": inputs_now == js1["inputs_sha256_before"],
        "configs": derived,
        "rerandomisation_counts": rr,
        "large_a_costs": big_a,
        "attack_control_rows_v1": att,
        "machine_comparison": machine_compare(js1, bfv),
        "changes": CHANGES,
    }
    if not js["v2_report"]["inputs_unchanged_at_render"]:
        raise SystemExit("inputs changed since the v1 run")
    stem = Path(js1["raw_files"]["pairs"]["path"]).name.replace("_raw_pairs.csv.gz", "").replace("_v1_", "_v2_")
    od = rp(js1["raw_files"]["pairs"]["path"]).parent
    jp, mp = od / f"{stem}.json", od / f"{stem}.md"
    if jp.exists() or mp.exists():
        raise SystemExit(f"refusing to overwrite {jp} / {mp}")
    jp.write_text(json.dumps(js, indent=1, ensure_ascii=False) + "\n")
    mp.write_text(render_md(js) + "\n")
    print(f"raw files unchanged: {raw_ok}; inputs unchanged: {js['v2_report']['inputs_unchanged_at_render']}")
    for t, d in derived.items():
        for name, v in d["per_query_v2"].items():
            print(f"{t} N={v['N']}: online N×median {v['online_ms_excluding_Z_decrypt_N_x_median']} / N×mean "
                  f"{v['online_ms_excluding_Z_decrypt_N_x_mean']} ms ({v['N_x_median_vs_N_x_mean_pct']:+.1f} %); total incl. "
                  f"decrypt {v['no_precomputation_total_including_Z_decrypt_ms_N_x_mean'] / 1000:.1f} s")
        s = d["measured_per_query_scan_summary"]["online_excl_decrypt_ms"]
        print(f"   {t} measured scan online (test N): median {s['median']} ms [{s['min']}, {s['max']}]; "
              f"Σ RS scan vs N×median {d['rs_scan_sum_vs_N_x_median_pct']:+.1f} %")
    print(f"rerandomisation counts {rr}; attack rows {att}")
    print(f"wrote {jp.relative_to(REPO)} and {mp.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
