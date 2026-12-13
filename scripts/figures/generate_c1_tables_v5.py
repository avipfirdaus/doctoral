#!/usr/bin/env python3
"""C1 tables T1-T4 (booktabs .tex + .md) and a per-cell provenance file, read straight from accepted results.

v5 (2026-12-07; REV31 m4/m5, review internal_review/reviews/review_WP6a_baseline_generators_v4_v1_2026-12-07.md):
VERSION = "v5"; numbers, rows and columns unchanged from v4. (m5) lone scalars in the prose of the table notes and figure
captions (N, L, M, R, t, k, a in phrases such as "N × mean", "2 L × 2 t", "bad t", "panel length L") are set in math mode
in the .tex by explicit phrase patterns (TEX_PATTERNS_V5); table headers and row labels are left as in v4 (T2 width).
(m4) the numbers-JSON key of the T3 note "Paillier RS per-query small steps" is "Paillier hospital per-query small steps".
v4 (WP6a, 2026-12-07; brief research_management/task_specs/WP6a_baseline_and_c1_generators_v4.md, review WP6 M4/M6/M8,
m14/m15 and REV30 m1/m5): VERSION = "v4"; defaults = the idle-session timing runs of 2026-12-07 (the inputs v3 was run with);
"RS" -> "KH" (key-holder hospital) in manuscript text, and "RS" refused there; IEEE references (Table III, Fig. 4) printed
as LaTeX ref commands in the .tex; bold vectors (mathbf q, mathbf x_i) in the .tex; noise headroom of the BFV run added to the
numbers JSON (table "BFV-headroom"); plaintext baseline c_i >= 1 (shared-variant count) added to T2 and the numbers JSON;
idle test hardened (swap total 0, per-configuration swap and CPU/wall) and its sentence reworded (REV30 m1);
internal-code check widened (REV30 m5). Numbers of v3 are unchanged; the new numbers are the baseline and the headroom.
v3 (WP5c, 2026-12-07): identical to v2 except VERSION = "v3"; idle criterion replaced (machine_conditions).
WP5a (brief research_management/task_specs/WP5a_C1_figures_tables.md, plan research_management/reports/C1_WP5_plan_v1_2026-12-06.md);
v2 = PATCH29 after review REV29 (research_management/task_specs/PATCH29_WP5a_fixes.md).
Manuscript-facing text (.tex, captions, figure text and titles) carries no internal project codes; a run with a match of
INTERNAL_CODE in that text stops (need_no_internal_codes); source paths stay in .md and JSON.
Every number in the output is read from the result files below (no number is typed by hand); each cell of
c1_tables_numbers.json carries the value, the source path and the JSON key / CSV filter + column it came from.

Locked inputs (defaults; override for another timing run with --bfv-timing + --bfv-json and --paillier-json;
the timing CSV must hold the same per-operation statistics as the BFV JSON, else the run stops unless
--bfv-timing-other-run is given, which is then recorded in the provenance):
  WP1b    experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.json
  WP4a v2 experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/  (JSON + auc/tau runs CSV)
  WP4 v4  experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/…_v4_2026-12-07{.json,_timing.csv}
          (idle re-measure, final) and …_2026-12-06/…_v4_strict_2026-12-06.json (strict-mode release numbers exist only there)
  WP4b-A  experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/…_v2_2026-12-07.json (idle, final)
  LEAK1   experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_2026-12-06{.json,_summary.csv}
  WP6a    experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/…json (baseline c_i >= 1)

Cost basis (REV28b N1): one basis for every per-query number, N x mean. Per-query BFV and Paillier costs are rebuilt
from the per-operation means; the same formulas with medians reproduce the per-query values printed in the WP4 v4 and
WP4b-A v2 reports (checked at run time, the script stops if they differ).

Labels: REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in (controlled benchmark, not clinical data).

Run (stdlib only; any Python >= 3.8):
  OMP_NUM_THREADS=1 nice -n 19 python3 -I scripts/figures/generate_c1_tables_v5.py
"""
import argparse
import csv
import hashlib
import json
import os
import re
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATE = "2026-12-07"
VERSION = "v5"
R = "experiments/results/"
WP4_DIR = R + "wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/"          # strict-mode run (2026-12-06)
WP4_IDLE = R + "wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/"     # final timing run (idle, 2026-12-07)
WP4A_DIR = R + "wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/"
DEFAULTS = {
    "wp1b_json": R + "wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.json",
    "wp4a_json": WP4A_DIR + "wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.json",
    "wp4a_auc_csv": WP4A_DIR + "wp4a_auc_runs_SYNTHETIC_spikein_REAL_bg.csv",
    "wp4a_tau_csv": WP4A_DIR + "wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv",
    "bfv_json": WP4_IDLE + "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07.json",
    "bfv_timing": WP4_IDLE + "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07_timing.csv",
    "bfv_strict_json": WP4_DIR + "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_strict_2026-12-06.json",
    "paillier_json": R + "wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/"
                         "wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.json",
    "leak1_json": R + "leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/"
                      "leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v2_2026-12-06.json",
    "leak1_summary": R + "leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/"
                         "leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v2_2026-12-06_summary.csv",
    "wp6a_json": R + "wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/"
                     "wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg.json",
}
TIERS = ("JPT", "EAS", "ALL")
LS = (4096, 8192)
T_MAIN = 1032193
CONFIG = "PLA2G6_M4_m2_p100"          # primary WP4a design (CLAUDE.md §7 2026-12-06)
METRICS = (("jaccard", "Jaccard"), ("neg_hamming", "Hamming"), ("norm_only", "Norm only"))
LABEL = "REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in"


# ---------------------------------------------------------------- helpers
def rel(p):
    return os.path.relpath(os.path.join(ROOT, p) if not os.path.isabs(p) else p, ROOT)


def sha256(path):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path):
    with open(os.path.join(ROOT, path)) as f:
        return json.load(f)


def load_csv(path):
    with open(os.path.join(ROOT, path), newline="") as f:
        return list(csv.DictReader(f))


def quart(xs):
    """Median and quartiles, linear interpolation (numpy default = statistics 'inclusive')."""
    xs = sorted(xs)
    q1, q2, q3 = statistics.quantiles(xs, n=4, method="inclusive")
    return {"median": q2, "q1": q1, "q3": q3, "min": xs[0], "max": xs[-1], "n": len(xs)}


def need(cond, msg):
    if not cond:
        sys.exit("CHECK FAILED: " + msg)


# v3 (WP5c, coordinator 2026-12-07): manuscript-facing text (.tex, captions, figure text/titles) must not carry internal
# project codes; source paths stay in the .md files and the JSON provenance.
# v3 idle criterion for the timing runs (see machine_conditions)
IDLE_MEMAVAILABLE_GIB, IDLE_SWAP_FREE_GIB, IDLE_SWAP_DELTA_GIB, IDLE_CPU_OVER_WALL_PCT = 8.0, 1.0, 0.05, 99.0
# v4 (REV30 m5): wider pattern (J1-J3, C2, Q-numbers, OFHE/PAIL/LIT task codes); "RS" (Indonesian "rumah sakit") is not an
# English abbreviation: the key-holder hospital is "KH" in manuscript text (WP6 M8).
INTERNAL_CODE = re.compile(r"WP[0-9]|REV[0-9]|PATCH[0-9]|LEAK1|C1|OFHE[0-9]|PAIL[0-9]|LIT[0-9]|\b(?:C2|J[1-3])\b|\bQ[0-9]{2}\b")
NOT_ENGLISH = re.compile(r"\bRS\b")
# v4 (WP6 m15): IEEE numbering — tables are "Table III" (printed as LaTeX refs in the .tex), never "Table 3" or "(T3)"
OLD_TABLE_REF = re.compile(r"\bTable [0-9]|\(T[1-4]\)|\bTables? [0-9]")


def need_no_internal_codes(text, where):
    hits = sorted({m.group(0) for m in INTERNAL_CODE.finditer(text)})
    need(not hits, f"internal project code(s) {hits} in manuscript text: {where}")
    hits = sorted({m.group(0) for m in NOT_ENGLISH.finditer(text)})
    need(not hits, f"non-English abbreviation {hits} in manuscript text (use KH, key-holder hospital): {where}")
    hits = sorted({m.group(0) for m in OLD_TABLE_REF.finditer(text)})
    need(not hits, f"table reference not in IEEE form {hits} (use Table III): {where}")


def f3(x):
    return f"{x:.3f}"


def fpct(x, d=1):
    return f"{x:.{d}f}"


def fint(n):
    return f"{n:,}"


def tex_escape(s):
    out = s.replace("\\", r"\textbackslash{}")
    for a, b in (("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("~", r"\textasciitilde{}")):
        out = out.replace(a, b)
    return out


class Cells:
    """Registry: every printed number with its source."""

    def __init__(self):
        self.items = []

    def add(self, table, row, col, value, display, source, key):
        self.items.append({"table": table, "row": row, "col": col.replace("\n", " "), "value": value,
                           "display": display.replace("\n", " "),
                           "source": rel(source), "key": key})
        return display


# ---------------------------------------------------------------- machine conditions (PATCH29 m3: read from the inputs)
GIB = 1024 * 1024        # kiB per GiB


def _run_state(starts, ends, env_start, end_state):
    """Swap used (start, end), MemAvailable and 1-min load (min, max over every per-config start/end sample)."""
    mem = [m["MemAvailable_kib"] / GIB for m in starts + ends]
    load = [float(m["loadavg_1_5_15"][0]) for m in starts + ends]
    used = lambda m: (m["SwapTotal_kib"] - m["SwapFree_kib"]) / GIB
    return {"swap_used_GiB_start_end": [round(used(env_start), 2), round(used(end_state), 2)],
            "swap_total_GiB": round(env_start["SwapTotal_kib"] / GIB, 1),
            "MemAvailable_GiB_min_max": [round(min(mem), 1), round(max(mem), 1)],
            "loadavg1_min_max": [round(min(load), 2), round(max(load), 2)]}


def machine_conditions(bfv, pai):
    """Machine state of the BFV and the Paillier timing runs, computed from their own JSONs."""
    be, pe = bfv["environment"], pai["environment"]
    b = _run_state([c["resources"]["start"]["meminfo"] for c in bfv["configs"]],
                   [c["resources"]["end"]["meminfo"] for c in bfv["configs"]],
                   be["memory_at_start"], bfv["process_end"]["meminfo"])
    p = _run_state([c["resources"]["start"] for c in pai["configs"]], [c["resources"]["end"] for c in pai["configs"]],
                   pe["machine_at_start"], pai["process_end"]["machine"])
    b |= {"date": bfv["date"], "wall_s": bfv["wall_s"], "governor": be.get("cpu_governor"),
          "threads": be.get("OMP_NUM_THREADS"), "cpu": be.get("cpu"), "host": be.get("hostname_hash")}
    p |= {"date": pai["date"], "wall_s": pai["wall_s"], "governor": pe["machine_at_start"].get("cpu_governor"),
          "threads": pe.get("OMP_NUM_THREADS"), "cpu": pe.get("cpu"), "host": pe.get("hostname_hash"),
          "started": pe.get("started")}
    mc = pai.get("v2_report", {}).get("machine_comparison")
    if mc:          # the reviewed v2 report summarises the same samples: must agree (BFV only if it is the same run)
        pm, bm = mc["paillier_wp4b_v1"], mc["bfv_wp4_v4"]
        need(pm["MemAvailable_GiB_min_max_over_configs"] == p["MemAvailable_GiB_min_max"] and
             pm["loadavg1_min_max_over_configs"] == p["loadavg1_min_max"], "Paillier machine state vs v2_report")
        if abs(bm["wall_s"] - bfv["wall_s"]) < 0.05:
            need(bm["MemAvailable_GiB_min_max_over_configs"] == b["MemAvailable_GiB_min_max"] and
                 bm["loadavg1_min_max_over_configs"] == b["loadavg1_min_max"], "BFV machine state vs v2_report")
    # v3 (WP5c, coordinator 2026-12-07, revised brief: no active swapping and MemAvailable >= 8 GiB; idle swap pages
    # allowed). The 1-min load average includes the single-thread benchmark itself (about 1.0) and background desktop
    # activity; idle swap pages do not slow it. A run is "busy" when it shows memory pressure (MemAvailable < 8 GiB, swap
    # full: SwapFree < 1 GiB on a machine that has swap), swap activity (SwapFree changed by > 0.05 GiB over the run), a major
    # page fault in the benchmark process, or CPU scheduling starvation (process CPU time / wall < 99 % for the whole run
    # or for any configuration).
    # v4 (REV30 m1): swap total 0 is not "swap full" (edge A); SwapFree min/max over every per-configuration start/end
    # sample, not only the run's start and end (edge B); CPU time / wall also per configuration (edge D); the sentence
    # says "swap activity, major page faults or CPU scheduling starvation" and that the load average includes background
    # desktop activity (edge C: the load average is reported, not tested).
    bcfg = [(c["resources"]["start"]["meminfo"], c["resources"]["end"]["meminfo"], c["resources"]) for c in bfv["configs"]]
    pcfg = [(c["resources"]["start"], c["resources"]["end"], c["resources"]) for c in pai["configs"]]
    for r, js, s0, s1, cfgs in ((b, bfv, be["memory_at_start"], bfv["process_end"]["meminfo"], bcfg),
                                (p, pai, pe["machine_at_start"], pai["process_end"]["machine"], pcfg)):
        r["cpu_over_wall_pct"] = round(100.0 * js["process_cpu_s"] / js["wall_s"], 2)
        r["cpu_over_wall_pct_min_config"] = round(min(100.0 * c[2]["process_cpu_s"] / c[2]["wall_s"] for c in cfgs), 2)
        r["ru_majflt"] = js["process_end"]["ru_majflt"]
        samples = [s0, s1] + [m for c in cfgs for m in c[:2]]
        sfree = [m["SwapFree_kib"] for m in samples]
        r["swap_total_kib_min"] = min(m["SwapTotal_kib"] for m in samples)
        r["swap_free_GiB_min_start_end"] = round(min(s0["SwapFree_kib"], s1["SwapFree_kib"]) / GIB, 2)
        r["swap_free_GiB_min_max_all_samples"] = [round(min(sfree) / GIB, 3), round(max(sfree) / GIB, 3)]
        r["swap_free_change_GiB_all_samples"] = round((max(sfree) - min(sfree)) / GIB, 4)
        why = []
        if r["MemAvailable_GiB_min_max"][0] < IDLE_MEMAVAILABLE_GIB:
            why.append(f"MemAvailable below {IDLE_MEMAVAILABLE_GIB:g} GiB")
        if r["swap_total_kib_min"] > 0 and min(sfree) / GIB < IDLE_SWAP_FREE_GIB:
            why.append("swap full")
        if r["swap_free_change_GiB_all_samples"] > IDLE_SWAP_DELTA_GIB or \
                abs(r["swap_used_GiB_start_end"][1] - r["swap_used_GiB_start_end"][0]) > IDLE_SWAP_DELTA_GIB:
            why.append("swap in use changed during the run")
        if r["ru_majflt"]:
            why.append(f"{r['ru_majflt']} major page faults")
        if min(r["cpu_over_wall_pct"], r["cpu_over_wall_pct_min_config"]) < IDLE_CPU_OVER_WALL_PCT:
            why.append(f"CPU time / wall below {IDLE_CPU_OVER_WALL_PCT:g} %")
        r["not_idle_reasons"] = why
    busy = [n for n, r in (("BFV", b), ("Paillier", p)) if r["not_idle_reasons"]]
    same_machine = b["cpu"] == p["cpu"] and b["host"] == p["host"]
    rng = lambda v, u="": f"{v[0]:g}{u}" if v[0] == v[1] else f"{v[0]:g}–{v[1]:g}{u}"
    threads = (f"{b['threads']} thread each" if b["threads"] == p["threads"]
               else f"{b['threads']} / {p['threads']} threads")
    text = (f"BFV and Paillier were timed in separate runs ({b['date']}, {b['wall_s']:.0f} s and {p['date']}, "
            f"{p['wall_s']:.0f} s) on {'the same' if same_machine else 'different'} CPU ({b['cpu']}) of a shared desktop, "
            f"{threads}, CPU governor {b['governor']} / {p['governor']}; swap in use at start "
            f"{b['swap_used_GiB_start_end'][0]:g} / {p['swap_used_GiB_start_end'][0]:g} GiB of {b['swap_total_GiB']:g} GiB, "
            f"MemAvailable {rng(b['MemAvailable_GiB_min_max'])} / {rng(p['MemAvailable_GiB_min_max'])} GiB, "
            f"1-min load average {rng(b['loadavg1_min_max'])} / {rng(p['loadavg1_min_max'])} (BFV / Paillier).")
    if busy:
        text += (f" The machine was not idle during the {' and '.join(busy)} run{'s' if len(busy) > 1 else ''} ("
                 + "; ".join(f"{n}: {', '.join(r['not_idle_reasons'])}" for n, r in (("BFV", b), ("Paillier", p))
                             if r["not_idle_reasons"])
                 + "); latencies are to be re-measured in one session on an idle machine.")
    else:
        text += (f" Neither run showed memory pressure, swap activity, major page faults or CPU scheduling starvation: "
                 f"MemAvailable at least {IDLE_MEMAVAILABLE_GIB:g} GiB, swap in use changed by at most "
                 f"{IDLE_SWAP_DELTA_GIB:g} GiB during each run (idle swap pages only), no major page faults, process "
                 f"CPU time / wall {b['cpu_over_wall_pct']:g} / {p['cpu_over_wall_pct']:g} % (at least "
                 f"{b['cpu_over_wall_pct_min_config']:g} / {p['cpu_over_wall_pct_min_config']:g} % in every configuration); "
                 "the 1-min load average includes the benchmark itself and background desktop activity.")
    return {"bfv": b, "paillier": p, "busy_runs": busy, "same_machine": same_machine, "text": text}


# ---------------------------------------------------------------- data extraction (shared with the figure script)
def extract(paths, other_run=False):
    """Load all inputs once; return a dict with every quantity the tables and figures use."""
    D = {"paths": {k: rel(v) for k, v in paths.items()}}
    wp1b = load_json(paths["wp1b_json"])
    wp4a = load_json(paths["wp4a_json"])
    auc_rows = load_csv(paths["wp4a_auc_csv"])
    tau_rows = load_csv(paths["wp4a_tau_csv"])
    bfv = load_json(paths["bfv_json"])
    bfv_strict = load_json(paths["bfv_strict_json"])
    pai = load_json(paths["paillier_json"])
    leak = load_json(paths["leak1_json"])
    leak_sum = load_csv(paths["leak1_summary"])
    timing = load_csv(paths["bfv_timing"])

    need(wp1b.get("label") == "REAL", "WP1b label must be REAL")
    need(wp4a.get("label") == "SYNTHETIC_spikein_REAL_bg", "WP4a label")
    need(bfv.get("data_label") == "SYNTHETIC_spikein_REAL_bg" and bfv.get("exit_code") == 0, "WP4 v4 label/exit")
    need(bfv_strict.get("args", {}).get("strict_policy") is True and bfv_strict.get("exit_code") == 0, "WP4 strict run")
    need(pai.get("data_label") == "SYNTHETIC_spikein_REAL_bg" and pai.get("exit_code") == 0, "WP4b-A label/exit")

    # ---- WP1b panel (T1)
    D["wp1b"] = {"params": wp1b["params"], "matrices": wp1b["matrices"], "tier_stats": wp1b["tier_stats"]}
    D["signature"] = wp4a["signatures"][CONFIG]
    D["wp4a_params"] = wp4a["params"]
    D["split_sizes_seed0"] = wp4a["split_sizes_seed0"]

    # ---- WP4a AUC (test split, primary config, 20 seeds)
    auc = {}
    for tier in TIERS:
        for L in LS:
            for met, _ in METRICS:
                vals = [float(r["AUC"]) for r in auc_rows if r["config"] == CONFIG and r["tier"] == tier
                        and int(r["L"]) == L and r["split"] == "test" and r["metric"] == met]
                need(len(vals) == wp4a["params"]["seeds"], f"AUC seeds {tier} {L} {met}")
                q = quart(vals)
                js = wp4a["auc_test_summary"][f"{CONFIG}|{tier}_L{L}|{met}"]["AUC"]
                need(abs(statistics.mean(vals) - js["mean"]) < 1e-12 and js["n"] == len(vals),
                     f"AUC CSV vs JSON mean {tier} {L} {met}")
                q["values"] = vals
                auc[(tier, L, met)] = q
    D["auc"] = auc

    # ---- WP4a tau (Youden, t = 1032193): tau, test TPR/FPR per seed
    tau = {}
    for tier in TIERS:
        for L in LS:
            rows = [r for r in tau_rows if r["config"] == CONFIG and r["tier"] == tier and int(r["L"]) == L
                    and r["objective"] == "Youden" and int(r["t"]) == T_MAIN]
            need(len(rows) == wp4a["params"]["seeds"], f"tau seeds {tier} {L}")
            rows.sort(key=lambda r: int(r["seed"]))
            tq = quart([float(r["tau"]) for r in rows])
            js = wp4a["tau_summary"][f"{CONFIG}|{tier}_L{L}|Youden|t={T_MAIN}"]
            for k_csv, k_js in (("median", "tau_median"), ("q1", "tau_q25"), ("q3", "tau_q75")):
                need(abs(tq[k_csv] - js[k_js]) < 1e-12, f"tau quartile {k_csv} {tier} {L} vs WP4a JSON")
            need(abs(tq["min"] - js["tau"]["min"]) < 1e-12 and abs(tq["max"] - js["tau"]["max"]) < 1e-12, "tau range")
            tau[(tier, L)] = {
                "tau": tq, "n_distinct": len({(r["a"], r["b"]) for r in rows}),
                "tpr": quart([float(r["test_TPR"]) for r in rows]),
                "fpr": quart([float(r["test_FPR"]) for r in rows]),
                "points": [(float(r["test_FPR"]), float(r["test_TPR"]), int(r["seed"])) for r in rows],
                "verify_pairs": js["verify_pairs"], "verify_mismatch": js["verify_mismatch"],
                "n_distinct_js": len(js["tau_counts"]),
            }
            need(tau[(tier, L)]["n_distinct"] == tau[(tier, L)]["n_distinct_js"], "distinct tau count")
    D["tau"] = tau

    # ---- WP4 v4 exactness (both t, every tau) and raw-pairs total
    exact = {}
    for c in bfv["configs"]:
        key = (c["tier"], c["L"])
        e = exact.setdefault(key, {"evals": 0, "mismatch": 0, "per_t": {}})
        ev = sum(v["pairs"] for v in c["exactness"].values())
        mm = sum(v["mismatch_Z"] + v["mismatch_bit_vs_Z"] + v["mismatch_bit_vs_fraction"] for v in c["exactness"].values())
        need(all(v["retrieval_identical"] for v in c["exactness"].values()), "retrieval identical")
        e["evals"] += ev
        e["mismatch"] += mm
        e["per_t"][c["t"]] = {"evals": ev, "mismatch": mm, "n_tau": len(c["exactness"])}
    total_evals = sum(v["evals"] for v in exact.values())
    need(total_evals == bfv["raw_files"]["pairs"]["data_rows"], "sum of pair x tau evaluations == raw_pairs rows")
    D["bfv_exact"] = exact
    D["bfv_exact_total"] = {"evals": total_evals, "mismatch": sum(v["mismatch"] for v in exact.values()),
                            "raw_rows": bfv["raw_files"]["pairs"]["data_rows"]}
    D["paillier_totals"] = pai["totals"]

    # ---- BFV timing: per-operation stats from the timing CSV (median and mean)
    T = {}
    for r in timing:
        T.setdefault((r["tier"], int(r["L"]), int(r["t"])), {})[r["operation"]] = r
    D["bfv_timing_csv"] = T
    D["bfv_cfg"] = {(c["tier"], c["L"], c["t"]): c for c in bfv["configs"]}
    D["bfv_env"] = bfv["environment"]

    def bfv_query(tier, L, t, N, stat):
        tm = T[(tier, L, t)]
        g = lambda op: float(tm[op][stat])
        fixed = (g("query_encrypt_ms") + g("policy_norm_recompute_ms") + g("policy_binary_check_k_total_ms")
                 + g("policy_decrypt_norm_and_gamma_ms"))
        online = fixed + N * g("server_eval_per_pair_ms")
        return {"online_ms": online, "decrypt_ms": N * g("decrypt_Z_test_only_ms"), "fixed_ms": fixed,
                "per_record_ms": g("server_eval_per_pair_ms")}

    # check (PATCH29 m3): every statistic of the timing CSV (n, median, mean) equals the BFV JSON
    # (configs[*].timing_ms[op] and configs[*].keygen_ms[op] -> CSV operation "keygen:<op>"), and every CSV row is matched.
    diffs, n_cmp, matched = [], 0, set()
    for c in bfv["configs"]:
        key = (c["tier"], c["L"], c["t"])
        ops = [(op, st) for op, st in c["timing_ms"].items()] + [("keygen:" + op, st) for op, st in c["keygen_ms"].items()]
        for op, st in ops:
            r = T.get(key, {}).get(op)
            if r is None:
                diffs.append(f"{key} {op}: missing in the timing CSV")
                continue
            matched.add((key, op))
            for col, jk in (("n", "n"), ("median_ms", "median"), ("mean_ms", "mean")):
                n_cmp += 1
                if abs(float(r[col]) - float(st[jk])) > 5e-4:
                    diffs.append(f"{key} {op} {col}: CSV {r[col]} vs JSON {st[jk]}")
    extra = [(k, op) for k, ops in T.items() for op in ops if (k, op) not in matched]
    diffs += [f"{k} {op}: in the CSV, not in the JSON" for k, op in extra]
    same_run = not diffs
    if diffs:
        need(other_run, f"BFV timing CSV differs from the BFV JSON in {len(diffs)} of {n_cmp} values "
                        f"(first: {diffs[0]}); pass the JSON of the same run with --bfv-json, or --bfv-timing-other-run")
    D["checks"] = {
        "bfv_timing_csv_vs_json": (f"checked: {n_cmp} values (n, median_ms, mean_ms) equal, {len(T)} configurations"
                                   if same_run else f"DIFFERENT in {len(diffs)} of {n_cmp} values; timing CSV used as "
                                   "given (--bfv-timing-other-run)"),
        "bfv_median_formula_vs_json": "checked" if same_run else "skipped (timing CSV from another run)",
        "paillier_N_x_mean_vs_v2_report": "checked" if pai.get("v2_report", {}).get("configs") else
        "skipped (no v2_report in the Paillier JSON)"}
    for (tier, L, t), c in (D["bfv_cfg"].items() if same_run else ()):
        for v in c["online_per_query_from_medians"].values():
            q = bfv_query(tier, L, t, v["N"], "median_ms")
            need(abs(round(q["online_ms"], 1) - v["online_ms_excluding_Z_decrypt"]) <= 0.1 + 1e-9,
                 f"BFV median formula online {tier} {L} {t} N={v['N']}")
            need(abs(round(q["decrypt_ms"], 1) - v["plus_key_holder_Z_decrypt_ms"]) <= 0.1 + 1e-9,
                 f"BFV median formula decrypt {tier} {L} {t} N={v['N']}")
    D["bfv_query"] = bfv_query

    # ---- Paillier per operation and per query (N x mean)
    P = {c["tag"]: c for c in pai["configs"]}
    D["pai_cfg"] = P
    D["pai_keygen"] = pai["keygen_ms"]
    D["pai_scope"] = pai.get("scope", "")

    def pai_query(tier, L, N, stat="mean"):
        tm = P[f"{tier}_L{L}"]["timing_ms"]
        g = lambda k: tm[k][stat]
        per_q = (g("clin_query_encrypt_online_ms") + g("rs_norm_sum_ms") + g("rs_gcd_check_ms")
                 + g("rs_norm_invert_ms") + g("rs_norm_pow_a_primary_ms"))
        online = per_q + N * g("rs_online_per_pair_ms")
        dec = N * g("clin_decrypt_Z_ms")
        off = g("clin_query_encrypt_offline_rN_ms") + N * g("rs_rerand_offline_rN_ms")
        return {"online_ms": online, "decrypt_ms": dec, "offline_ms": off,
                "total_excl_ms": online + off, "total_incl_ms": online + off + dec}

    v2 = pai.get("v2_report", {}).get("configs")
    if v2:                                    # check against the reviewed v2 N x mean values
        for tag, cv in v2.items():
            tier, L = tag.split("_L")[0], int(tag.split("_L")[1])
            for v in cv["per_query_v2"].values():
                q = pai_query(tier, L, v["N"])
                for mine, theirs in (("online_ms", "online_ms_excluding_Z_decrypt_N_x_mean"),
                                     ("decrypt_ms", "plus_clinician_Z_decrypt_ms_N_x_mean"),
                                     ("offline_ms", "offline_single_use_per_query_ms_N_x_mean"),
                                     ("total_excl_ms", "no_precomputation_total_excluding_Z_decrypt_ms_N_x_mean"),
                                     ("total_incl_ms", "no_precomputation_total_including_Z_decrypt_ms_N_x_mean")):
                    need(abs(round(q[mine], 1) - v[theirs]) <= 0.15, f"Paillier N x mean {tag} N={v['N']} {mine}")
    D["pai_query"] = pai_query
    D["machine"] = machine_conditions(bfv, pai)
    rs_small = [sum(c["timing_ms"][k]["mean"] for k in ("rs_gcd_check_ms", "rs_norm_invert_ms", "rs_norm_pow_a_primary_ms"))
                for c in pai["configs"]]
    D["pai_rs_small_ms"] = (min(rs_small), max(rs_small))

    # N values per tier x L (from the BFV JSON, the same N as WP4b-A v2)
    D["N_points"] = {}
    for tier in TIERS:
        for L in LS:
            c = D["bfv_cfg"][(tier, L, T_MAIN)]["online_per_query_from_medians"]
            D["N_points"][(tier, L)] = {"test": c["N_test_records_per_query_median"]["N"],
                                       "tier": c["N_tier_rows"]["N"]}

    # ---- strict mode
    D["strict_cfg"] = {(c["tier"], c["L"], c["t"]): c for c in bfv_strict["configs"]}
    D["guard2_table"] = bfv["guard2_table"]
    D["selftests"] = bfv["selftests"]

    # ---- v4 (WP6 M4): empirical noise headroom of the BFV run given with --bfv-json (final: idle run 2026-12-07)
    def hkind(name):
        for pre, kind in (("fresh_record_vector", "fresh record vector"), ("Z_primary", "Z_i, spike-in pair (primary τ)"),
                          ("gamma_binary_check_valid", "γ, valid query"), ("gamma_binary_check_dense", "γ, dense malicious query"),
                          ("Z_edge", "Z_i, edge vectors |q| = |x_i| = 500")):
            if name.startswith(pre):
                return kind
        need(False, f"unknown noise-headroom ciphertext {name}")
    HR = {}
    for c in bfv["configs"]:
        need(c["checks"].get("noise_probe_step0_exact_and_positive") is True, f"noise probe step 0 {c['tag']}")
        for h in c["noise_headroom"]:
            HR.setdefault((hkind(h["ciphertext"]), c["t"]), []).append((h["headroom_bits"], c["tier"], c["L"], h["ciphertext"]))
    D["headroom"] = HR

    # ---- v4 (WP6 M6): plaintext baseline c_i >= 1 on the same test pairs (WP6a)
    bl = load_json(paths["wp6a_json"])
    need(bl.get("label") == "SYNTHETIC_spikein_REAL_bg", "WP6a label")
    need(bl["software"]["wp4a_library_sha256"] == wp4a["software"]["script_sha256"], "WP6a used another WP4a script")
    for k_in in ("wp4a_auc_csv", "wp4a_tau_csv", "wp4a_json"):
        need(bl["inputs_sha256"].get(rel(paths[k_in])) == sha256(paths[k_in]), f"WP6a input {k_in} differs from this run's")
    rc = bl["reproduction_checks"]
    need(rc["R0_case_lists_equal_wp4a_cases_csv"] is True and rc["R1_test_auc_auprc_equal_wp4a_auc_runs"] > 0
         and rc["R2_test_confusion_equal_wp4a_tau_runs"] > 0, "WP6a reproduction checks")
    BL = {}
    for tier in TIERS:
        for L in LS:
            sm = bl["summary"][f"{CONFIG}|{tier}|L{L}"]
            for kk in ("median", "q1", "q3"):          # the baseline's Jaccard AUC is the table's Jaccard AUC
                need(abs(sm["AUC_jaccard"][kk] - auc[(tier, L, "jaccard")][kk]) < 1e-12, f"WP6a Jaccard AUC {tier} {L}")
                need(abs(sm[f"jac_Youden_t{T_MAIN}"]["TPR"][kk] - tau[(tier, L)]["tpr"][kk]) < 1e-12, f"WP6a TPR {tier} {L}")
            BL[(tier, L)] = sm
    D["baseline"] = BL

    # ---- LEAK1
    LK = {}
    for r in leak_sum:
        LK[(r["tier"], int(r["L"]), r["db"], r["query_kind"])] = r
    D["leak"] = LK
    D["leak_json"] = leak
    return D


# ---------------------------------------------------------------- table builders
def fmt_q(q, d=3):
    return f"{q['median']:.{d}f} [{q['q1']:.{d}f}, {q['q3']:.{d}f}]"


def build_T1(D, C, P):
    cols = ["Tier", "MAF filter", "N kept / N", "L (background\n+ reserved)", "|x_i| median\n[min, max]",
            "Empty records\ndropped", "Split calib / test\n(seed 0)"]
    rows = []
    wjson = P["wp1b_json"]
    for tier in TIERS:
        rule = D["wp1b"]["params"]["tier_rule"][tier]
        for L in LS:
            m = D["wp1b"]["matrices"][f"{tier}_L{L}"]
            k = f"matrices.{tier}_L{L}"
            rn = f"{tier}, L={L}"
            w = m["weight_after"]
            ss = D["split_sizes_seed0"][f"{tier}_L{L}"]
            rows.append([
                C.add("T1", rn, cols[0], tier, tier, wjson, "params.tier_rule (tier name)"),
                C.add("T1", rn, cols[1], rule, f"{rule[1]} (folded) < 0.01", wjson, f"params.tier_rule.{tier}"),
                C.add("T1", rn, cols[2], [m["N_after"], m["N_before"]], f"{fint(m['N_after'])} / {fint(m['N_before'])}",
                      wjson, f"{k}.N_after, {k}.N_before"),
                C.add("T1", rn, cols[3], [m["L_total"], m["L_background"], m["reserved"]],
                      f"{fint(m['L_total'])} ({fint(m['L_background'])} + {m['reserved']})",
                      wjson, f"{k}.L_total, .L_background, .reserved"),
                C.add("T1", rn, cols[4], [w["median"], w["min"], w["max"]],
                      f"{w['median']:g} [{w['min']}, {w['max']}]", wjson, f"{k}.weight_after.median/min/max"),
                C.add("T1", rn, cols[5], m["n_empty_dropped"], str(m["n_empty_dropped"]), wjson, f"{k}.n_empty_dropped"),
                C.add("T1", rn, cols[6], [ss["calib"], ss["test"]], f"{fint(ss['calib'])} / {fint(ss['test'])}",
                      P["wp4a_json"], f"split_sizes_seed0.{tier}_L{L}.calib/test"),
            ])
    sig = D["signature"]
    wp = D["wp4a_params"]
    loci = ", ".join(str(l["POS"]) for l in sig["loci"])
    C.add("T1", "note", "spike-in", {"gene": sig["gene"], "M": sig["M"], "m": sig["m"], "p": sig["p"]},
          f"{sig['gene']} M={sig['M']} m={sig['m']} p={sig['p']}", P["wp4a_json"], f"signatures.{CONFIG}.gene/M/m/p")
    C.add("T1", "note", "loci", [l["POS"] for l in sig["loci"]], loci, P["wp4a_json"], f"signatures.{CONFIG}.loci[].POS")
    C.add("T1", "note", "seeds / cases", [wp["seeds"], wp["n_cases_per_split"]],
          f"{wp['seeds']} seeds, {wp['n_cases_per_split']}+{wp['n_cases_per_split']} cases", P["wp4a_json"],
          "params.seeds, params.n_cases_per_split")
    carriers = sig["real_carriers"]
    for tier in TIERS:                     # PATCH29 m5: the note prints L = 4096 only; both L must agree
        need(carriers[f"{tier}_L4096"] == carriers[f"{tier}_L8192"], f"REAL carriers at pool loci equal over L ({tier})")
    C.add("T1", "note", "REAL carriers at pool loci", carriers, json.dumps(carriers), P["wp4a_json"],
          f"signatures.{CONFIG}.real_carriers")
    stars = sorted({l["stars"] for l in sig["loci"]})
    notes = [
        f"Background: {LABEL.split(' + ')[0]} (1000 Genomes Phase 3 chr22 v5b), binary carrier of the minor allele "
        f"(folded MAF < 0.01 on the tier's INFO field: "
        + ", ".join(f"{D['wp1b']['params']['tier_rule'][t][1]} for {t}" for t in TIERS) + f"), panel chosen by a fixed label-free rule, "
        f"site policy {D['wp1b']['params']['site_policy']}, w_max = {D['wp1b']['params']['w_max']}.",
        f"Spike-in (SYNTHETIC): ClinVar P/LP SNVs of {sig['gene']} ({len(sig['loci'])} loci, "
        f"{'/'.join(str(s) for s in stars)} stars, GRCh37 positions {loci}) placed in the first M of the "
        f"R = {D['wp1b']['params']['reserved_R']} reserved slots; each case gets a random m = {sig['m']} of the "
        f"M = {sig['M']} loci with p = {sig['p']}; {wp['n_cases_per_split']} calibration + "
        f"{wp['n_cases_per_split']} test cases per tier, {wp['seeds']} seeds; ID-level 50/50 split (JPT test samples "
        f"are test in every tier). REAL carriers at the {sig['M']} loci before planting: "
        + "; ".join(f"{k} {v}" for k, v in carriers.items() if k.endswith("4096")).replace("_L4096", "") + ".",
    ]
    return {"id": "T1", "title": "Dataset and panel (" + LABEL + ").", "cols": cols, "rows": rows, "notes": notes,
            "colspec": "llrrrrr"}


def build_T2(D, C, P):
    cols = ["Tier, L", "AUC\nJaccard", "AUC\nHamming", "AUC\nnorm only", "τ (Youden) median [IQR]\n(range; distinct τ)",
            "Test TPR", "Test FPR", "c_i ≥ 1:\nTPR / FPR", "BFV mismatches\n/ evaluations"]
    rows = []
    src_auc, src_tau, src_bfv = P["wp4a_auc_csv"], P["wp4a_tau_csv"], P["bfv_json"]
    src_bl = P["wp6a_json"]
    for tier in TIERS:
        for L in LS:
            rn = f"{tier}, L={L}"
            row = [rn]
            for met, name in METRICS:
                q = D["auc"][(tier, L, met)]
                row.append(C.add("T2", rn, f"AUC {name}", {k: q[k] for k in ("median", "q1", "q3", "n")}, fmt_q(q),
                                 src_auc, f"config={CONFIG}, tier={tier}, L={L}, split=test, metric={met}; column AUC; "
                                 f"median [Q1, Q3] over {q['n']} seeds"))
            tq = D["tau"][(tier, L)]
            t = tq["tau"]
            row.append(C.add("T2", rn, cols[4], {k: t[k] for k in ("median", "q1", "q3", "min", "max")} | {"distinct": tq["n_distinct"]},
                             f"{t['median']:.4f} [{t['q1']:.4f}, {t['q3']:.4f}]\n({t['min']:.4f}–{t['max']:.4f}; {tq['n_distinct']})",
                             src_tau, f"config={CONFIG}, tier={tier}, L={L}, objective=Youden, t={T_MAIN}; column tau "
                             f"(distinct = distinct (a, b)); {len(tq['points'])} seeds"))
            for nm, kk in (("Test TPR", "tpr"), ("Test FPR", "fpr")):
                q = tq[kk]
                row.append(C.add("T2", rn, nm, {k: q[k] for k in ("median", "q1", "q3")}, fmt_q(q, 2), src_tau,
                                 f"config={CONFIG}, tier={tier}, L={L}, objective=Youden, t={T_MAIN}; column test_{kk.upper()}; "
                                 f"median [Q1, Q3] over {len(tq['points'])} seeds"))
            # v4 (WP6 M6): plaintext baseline "shares >= 1 rare variant", same test pairs, median over seeds
            bq = D["baseline"][(tier, L)]
            row.append(C.add("T2", rn, cols[7], {"TPR": bq["c_ge1_TPR"]["median"], "FPR": bq["c_ge1_FPR"]["median"]},
                             f"{bq['c_ge1_TPR']['median']:.2f} / {bq['c_ge1_FPR']['median']:.2f}", src_bl,
                             f"summary['{CONFIG}|{tier}|L{L}'].c_ge1_TPR.median / .c_ge1_FPR.median (test split, "
                             f"{bq['c_ge1_TPR']['n']} seeds)"))
            for kk in ("AUC_c", "c_ge1_TPR", "c_ge1_FPR", "c_ge2_TPR", "c_ge2_FPR", "c_cal_Youden_TPR", "c_cal_Youden_FPR"):
                C.add("T2-baseline", rn, kk, {k: bq[kk][k] for k in ("median", "q1", "q3", "min", "max", "n")},
                      fmt_q(bq[kk], 3), src_bl, f"summary['{CONFIG}|{tier}|L{L}'].{kk} (median [Q1, Q3] over seeds)")
            dd = bq[f"dis_Youden_t{T_MAIN}_c1"]
            C.add("T2-baseline", rn, "disagreement I(Z_i >= 0) vs I(c_i >= 1), pooled %",
                  {"pct": dd["pooled_pct"], "pct_pos": dd["pooled_pct_pos"], "pct_neg": dd["pooled_pct_neg"],
                   "n_disagree": dd["pooled"]["n_disagree"], "n_pairs": dd["pooled"]["n_pairs"],
                   "n_Z1_c0": dd["pooled"]["n_Z1_c0"]},
                  f"{dd['pooled_pct']:.2f}%", src_bl, f"summary['{CONFIG}|{tier}|L{L}'].dis_Youden_t{T_MAIN}_c1")
            C.add("T2-baseline", rn, "calibrated k* counts (Youden)", bq["c_cal_Youden_k_counts"],
                  json.dumps(bq["c_cal_Youden_k_counts"]), src_bl, f"summary['{CONFIG}|{tier}|L{L}'].c_cal_Youden_k_counts")
            e = D["bfv_exact"][(tier, L)]
            row.append(C.add("T2", rn, cols[8], [e["mismatch"], e["evals"]], f"{e['mismatch']} / {fint(e['evals'])}",
                             src_bfv, f"configs[tier={tier}, L={L}, both t].exactness[*].pairs and mismatch_Z + "
                             f"mismatch_bit_vs_Z + mismatch_bit_vs_fraction (summed over τ)"))
            rows.append(row)
    tot = D["bfv_exact_total"]
    C.add("T2", "total", cols[8], [tot["mismatch"], tot["evals"]], f"{tot['mismatch']} / {fint(tot['evals'])}",
          src_bfv, "sum over configs; equals raw_files.pairs.data_rows")
    pt = D["paillier_totals"]
    C.add("T2", "note", "Paillier mismatches", [pt["mismatch_plain"], pt["mismatch_bfv"], pt["pair_tau_evaluations"]],
          f"{pt['mismatch_plain']} / {fint(pt['pair_tau_evaluations'])}", P["paillier_json"],
          "totals.mismatch_plain, totals.mismatch_bfv, totals.pair_tau_evaluations")
    rows.append(["All", "", "", "", "", "", "", "", f"{tot['mismatch']} / {fint(tot['evals'])}"])
    # baseline summary for the note (v4): AUC of c_i vs Jaccard, decision disagreement by tier group
    BL = D["baseline"]
    auc_c = [BL[k]["AUC_c"]["median"] for k in BL]
    d_auc = max(abs(round(BL[k]["AUC_c"]["median"], 3) - round(D["auc"][(k[0], k[1], "jaccard")]["median"], 3)) for k in BL)
    dis = {k: BL[k][f"dis_Youden_t{T_MAIN}_c1"]["pooled_pct"] for k in BL}
    dis_ea = [v for k, v in dis.items() if k[0] != "JPT"]
    dis_j = [v for k, v in dis.items() if k[0] == "JPT"]
    C.add("T2", "note", "baseline summary", {"AUC_c_median_min_max": [min(auc_c), max(auc_c)], "max_abs_dAUC_median": d_auc,
                                              "disagree_pct_EAS_ALL_min_max": [min(dis_ea), max(dis_ea)],
                                              "disagree_pct_JPT_min_max": [min(dis_j), max(dis_j)]},
          f"AUC c_i {min(auc_c):.3f}–{max(auc_c):.3f}; |ΔAUC| ≤ {d_auc:.3f}; disagree {min(dis_ea):.1f}–{max(dis_ea):.1f}% "
          f"(EAS, ALL), {min(dis_j):.1f}–{max(dis_j):.1f}% (JPT)", src_bl,
          "summary[*].AUC_c.median; |round(AUC_c.median,3) - round(AUC Jaccard median,3)|; dis_Youden_t1032193_c1.pooled_pct")
    # v4 (WP6 M4): noise headroom (bits) of the BFV run given with --bfv-json; not printed in a table, quoted in the text
    for (kind, t), vals in sorted(D["headroom"].items(), key=lambda kv: (-kv[0][1], kv[0][0])):
        bits = [v[0] for v in vals]
        lo = min(vals)
        C.add("BFV-headroom", f"t={t}", kind, {"min": min(bits), "max": max(bits), "n": len(bits),
                                               "min_at": {"tier": lo[1], "L": lo[2], "ciphertext": lo[3]},
                                               "per_config": [{"tier": v[1], "L": v[2], "ciphertext": v[3], "bits": v[0]}
                                                              for v in vals]},
              f"{min(bits)}–{max(bits)} bits" if min(bits) != max(bits) else f"{min(bits)} bits", src_bfv,
              f"configs[t={t}].noise_headroom[ciphertext ~ {kind}].headroom_bits (successive x2 multiplications that "
              "still decrypt every slot exactly; min-max over tiers and L)")
    notes = [
        f"AUC on the test split of {D['wp4a_params']['seeds']} seeds (median [Q1, Q3]); Hamming = score −d_H; "
        "norm only = score from |x_i| alone (no genotype overlap). τ = a/b chosen on the calibration split only "
        f"(objective: Youden index, t = {T_MAIN}, Guard 2 with w = 500) and applied to the test split; τ is a "
        "query parameter, not a clinical standard.",
        "BFV column: single-key BFV (OpenFHE, n = 8192, depth 1) on the seed-0 test pairs, every locked τ and "
        "both t (1032193, 65537); a mismatch is any difference between the decrypted Z_i, the BFV bit, the plaintext "
        "bit I(Z_i ≥ 0) and the exact rational test J ≥ a/b. Paillier (Table III) on the same pairs: "
        f"{pt['mismatch_plain']} / {fint(pt['pair_tau_evaluations'])} vs plaintext, {pt['mismatch_bfv']} vs BFV.",
        "Column c_i ≥ 1: plaintext rule that the pair shares at least one rare variant (c_i = ⟨q, x_i⟩), same test pairs "
        f"(median over seeds). The AUC of c_i alone is {min(auc_c):.3f}–{max(auc_c):.3f}, within {d_auc:.3f} of Jaccard; "
        f"I(Z_i ≥ 0) at the Youden τ and I(c_i ≥ 1) disagree on {min(dis_ea):.1f}–{max(dis_ea):.1f}% of test pairs "
        f"for EAS and ALL and on {min(dis_j):.1f}–{max(dis_j):.1f}% for JPT (larger |x_i|).",
        "ROC curves per threshold were not stored in the plaintext evaluation; Fig. 2 therefore shows AUC per seed and the Youden "
        "operating points.",
    ]
    return {"id": "T2", "title": "Retrieval quality (plaintext, test split) and BFV exactness (" + LABEL + ").",
            "cols": cols, "rows": rows, "notes": notes, "colspec": "lcccccccr"}


def build_T3(D, C, P):
    """Part A per operation (mean ms, min–max over tiers); Part B per query at N = tier rows (N x mean)."""
    bj, pj, tc = P["bfv_json"], P["paillier_json"], P["bfv_timing"]
    T = D["bfv_timing_csv"]
    PC = D["pai_cfg"]

    def bfv_op(op, L):
        vals = [float(T[(tier, L, T_MAIN)][op]["mean_ms"]) for tier in TIERS]
        return vals

    def pai_op(k, L):
        return [PC[f"{tier}_L{L}"]["timing_ms"][k]["mean"] for tier in TIERS]

    def rng(vals, d, unit=""):
        lo, hi = min(vals), max(vals)
        if f"{lo:.{d}f}" == f"{hi:.{d}f}":
            return f"{lo:.{d}f}{unit}"
        return f"{lo:.{d}f}–{hi:.{d}f}{unit}"

    colsA = ["Operation (party)", "BFV L=4096", "BFV L=8192", "Paillier L=4096", "Paillier L=8192"]
    rowsA = []

    def add_row(name, bfv_spec, pai_spec):
        row = [name]
        for L in LS:
            if bfv_spec is None:
                row.append(C.add("T3A", name, f"BFV L={L}", None, "—", bj, "not applicable"))
            else:
                kind, arg, d, unit = bfv_spec
                if kind == "op":
                    v = bfv_op(arg, L)
                    row.append(C.add("T3A", name, f"BFV L={L}", v, rng(v, d, unit), tc,
                                     f"tier in JPT/EAS/ALL, L={L}, t={T_MAIN}, operation={arg}; column mean_ms (min–max over tiers)"))
                elif kind == "keygen":
                    v = [sum(float(T[(tier, L, T_MAIN)][f"keygen:{o}"]["mean_ms"]) for o in arg) for tier in TIERS]
                    row.append(C.add("T3A", name, f"BFV L={L}", v, rng(v, d, unit), tc,
                                     f"sum of mean_ms of keygen:{'+'.join(arg)}, t={T_MAIN} (min–max over tiers)"))
                elif kind == "size":
                    v = [D["bfv_cfg"][(tier, L, T_MAIN)]["sizes"][arg] for tier in TIERS]
                    need(len(set(v)) == 1, "BFV size equal over tiers")
                    row.append(C.add("T3A", name, f"BFV L={L}", v[0], f"{v[0] / 1024:.1f} KiB", bj,
                                     f"configs[L={L}, t={T_MAIN}].sizes.{arg} (bytes / 1024)"))
            pass
        for L in LS:
            if pai_spec is None:
                row.append(C.add("T3A", name, f"Paillier L={L}", None, "—", pj, "not applicable"))
            else:
                kind, arg, d, unit = pai_spec
                if kind == "op":
                    v = pai_op(arg, L)
                    if unit == "s":           # unit is given in the row label; value scaled ms -> s
                        v = [x / 1000 for x in v]
                    row.append(C.add("T3A", name, f"Paillier L={L}", v, rng(v, d), pj,
                                     f"configs[tag=<tier>_L{L}].timing_ms.{arg}.mean (min–max over tiers)"
                                     + (" / 1000" if unit == "s" else "")))
                elif kind == "keygen":
                    v = D["pai_keygen"]["mean"]
                    row.append(C.add("T3A", name, f"Paillier L={L}", v, f"{v:.{d}f}{unit}", pj, "keygen_ms.mean"))
                elif kind == "size":
                    v = [PC[f"{tier}_L{L}"]["sizes"][arg] for tier in TIERS]
                    need(len(set(v)) == 1, "Paillier size equal over tiers")
                    disp = f"{v[0] / 1024:.1f} KiB" if v[0] >= 4096 else f"{v[0]} B"
                    row.append(C.add("T3A", name, f"Paillier L={L}", v[0], disp, pj,
                                     f"configs[tag=<tier>_L{L}].sizes.{arg}"))
                elif kind == "text":
                    row.append(C.add("T3A", name, f"Paillier L={L}", None, arg, pj, "descriptive"))
        rowsA.append(row)

    add_row("Key generation, one-time (KH / clinician), ms",
            ("keygen", ("keygen_pk_sk_ms", "relin_key_ms", "rotation_keys_12_ms", "row_swap_key_ms"), 1, ""),
            ("keygen", None, 0, ""))
    add_row("Query encryption, online (clinician), ms", ("op", "query_encrypt_ms", 2, ""),
            ("op", "clin_query_encrypt_online_ms", 2, ""))
    add_row("Query r^{n_P}, offline single-use (clinician), s", None, ("op", "clin_query_encrypt_offline_rN_ms", 1, "s"))
    add_row("|q| recomputed (cloud / hospital), ms", ("op", "policy_norm_recompute_ms", 1, ""), ("op", "rs_norm_sum_ms", 1, ""))
    add_row("Binary check, k = 3 (cloud), ms", ("op", "policy_binary_check_k_total_ms", 1, ""), ("text", "not available", 0, ""))
    add_row("Policy decryption of |q|, γ (KH), ms", ("op", "policy_decrypt_norm_and_gamma_ms", 2, ""),
            ("text", "—", 0, ""))
    add_row("Evaluation per record (cloud / hospital), ms", ("op", "server_eval_per_pair_ms", 1, ""),
            ("op", "rs_online_per_pair_ms", 2, ""))
    add_row("Re-randomisation r^{n_P} per record, offline single-use (hospital), ms", None,
            ("op", "rs_rerand_offline_rN_ms", 1, ""))
    add_row("Decryption of Z_i per record (KH / clinician), ms", ("op", "decrypt_Z_test_only_ms", 2, ""),
            ("op", "clin_decrypt_Z_ms", 2, ""))
    add_row("Query size (clinician →)", ("size", "ct_query_vector_bytes", 0, ""), ("size", "query_bytes", 0, ""))
    add_row("Reply per record (→ KH / → clinician)", ("size", "ct_Z_bytes", 0, ""),
            ("size", "response_bytes_per_record", 0, ""))
    add_row("Stored per record (cloud / hospital)", ("size", "ct_per_patient_bytes", 0, ""), ("text", "plaintext x_i", 0, ""))

    colsB = ["Tier, L", "N", "BFV\nonline", "BFV +\ndecryption", "Paillier\nonline", "Paillier +\ndecryption",
             "Paillier r^{n_P}\nsingle-use", "Paillier total,\nno precomputation"]
    rowsB = []
    for tier in TIERS:
        for L in LS:
            N = D["N_points"][(tier, L)]["tier"]
            rn = f"{tier}, L={L}"
            b = D["bfv_query"](tier, L, T_MAIN, N, "mean_ms")
            p = D["pai_query"](tier, L, N)
            kb = (f"timing CSV, tier={tier}, L={L}, t={T_MAIN}: mean_ms of query_encrypt + policy_norm_recompute + "
                  f"policy_binary_check_k_total + policy_decrypt_norm_and_gamma + N x server_eval_per_pair")
            kp = (f"configs[{tier}_L{L}].timing_ms means: clin_query_encrypt_online + rs_norm_sum + rs_gcd_check + "
                  f"rs_norm_invert + rs_norm_pow_a_primary + N x rs_online_per_pair")
            rowsB.append([
                rn,
                C.add("T3B", rn, "N", N, fint(N), bj, f"configs[{tier}_L{L}].online_per_query_from_medians.N_tier_rows.N"),
                C.add("T3B", rn, "BFV online", b["online_ms"] / 1000, f"{b['online_ms'] / 1000:.2f}", tc, kb + " (s)"),
                C.add("T3B", rn, "BFV + decryption", (b["online_ms"] + b["decrypt_ms"]) / 1000,
                      f"{(b['online_ms'] + b['decrypt_ms']) / 1000:.2f}", tc, kb + " + N x decrypt_Z_test_only (s)"),
                C.add("T3B", rn, "Paillier online", p["online_ms"] / 1000, f"{p['online_ms'] / 1000:.3f}", pj, kp + " (s)"),
                C.add("T3B", rn, "Paillier + decryption", (p["online_ms"] + p["decrypt_ms"]) / 1000,
                      f"{(p['online_ms'] + p['decrypt_ms']) / 1000:.2f}", pj, kp + " + N x clin_decrypt_Z (s)"),
                C.add("T3B", rn, "Paillier r^{n_P} single-use", p["offline_ms"] / 1000, f"{p['offline_ms'] / 1000:.1f}", pj,
                      f"configs[{tier}_L{L}].timing_ms means: clin_query_encrypt_offline_rN + N x rs_rerand_offline_rN (s)"),
                C.add("T3B", rn, "Paillier total, no precomputation", p["total_incl_ms"] / 1000,
                      f"{p['total_incl_ms'] / 1000:.1f}", pj, "online + decryption + r^{n_P} single-use (s)"),
            ])
    mach = D["machine"]
    C.add("T3", "note", "machine conditions", {"bfv": mach["bfv"], "paillier": mach["paillier"]}, mach["text"],
          bj, "BFV JSON: environment, configs[*].resources.start/end.meminfo, process_end.meminfo; Paillier JSON ("
          + rel(pj) + "): environment.machine_at_start, configs[*].resources.start/end, process_end.machine")
    lo, hi = D["pai_rs_small_ms"]
    small = f"{lo:.2f} ms" if f"{lo:.2f}" == f"{hi:.2f}" else f"{lo:.2f}–{hi:.2f} ms"
    C.add("T3", "note", "Paillier hospital per-query small steps", [lo, hi], small, pj,
          "configs[*].timing_ms means: rs_gcd_check + rs_norm_invert + rs_norm_pow_a_primary (min–max over configs)")
    notes = [
        "Means in ms (Part A; min–max over the three tiers where they differ) and per-query seconds at N = all "
        "records of the tier (Part B), both on the N × mean basis. BFV: t = 1032193, n = 8192, log2 q_mod = 120, "
        "depth 1, single key held by the key-holder hospital (KH); the cloud's ⟦x_i⟧, ⟦|x_i|⟧ are encrypted once (no "
        "per-query precomputation). Paillier: 3072-bit modulus n_P (n_P ≠ N, the number of records), the hospital that "
        "holds the records evaluates, the clinician holds the key and decrypts every Z_i "
        "(exact score, no binary check, no Guard 1); the r^{n_P} mod n_P^2 factors for the query and for each reply are "
        "single-use per query; the hospital's per-record cost grows with |x_i|; Part B also includes its per-query steps "
        f"not listed in Part A (gcd check, norm inversion, power a: {small} per query); protocol-step "
        "cost in Python (phe/gmpy2), not an optimised implementation.",
        mach["text"],
    ]
    return {"id": "T3", "title": "Cost and size per operation and per query: single-key BFV vs clinician-key Paillier (" + LABEL + ").",
            "parts": [{"name": "A. Per operation", "cols": colsA, "rows": rowsA, "colspec": "lrrrr"},
                      {"name": "B. Per query, N = all records of the tier (s, N × mean)", "cols": colsB, "rows": rowsB,
                       "colspec": "lrrrrrrr"}],
            "notes": notes}


def build_T4(D, C, P):
    bj, sj = P["bfv_json"], P["bfv_strict_json"]
    # Part A: invalid / malicious queries
    agg = {}
    for (tier, L, t), c in D["bfv_cfg"].items():
        for m in c["malicious_query_tests_SYNTHETIC"]:
            a = agg.setdefault(m["kind"], {"refused": 0, "n": 0, "expected": m.get("expected_reason"),
                                           "ok_reason": 0, "gamma_exact": 0})
            a["n"] += 1
            a["refused"] += int(m["refused"])
            a["ok_reason"] += int((m.get("expected_reason") in m["reasons"]) if m.get("expected_reason") else not m["refused"])
            a["gamma_exact"] += int(bool(m.get("gamma_exact")))
    order = ["non_binary_value_2", "negative_value_minus1", "dense_random_Zt", "ones_in_UNUSED_reserved_slots",
             "ones_in_slots_ge_L", "binary_empty_q_norm_0", "binary_overweight_q_norm_501",
             "valid_control_with_signature_columns"]
    names = {"non_binary_value_2": "one q_j = 2", "negative_value_minus1": "one q_j = −1",
             "dense_random_Zt": "dense random q in Z_t", "ones_in_UNUSED_reserved_slots": "1s in unused reserved slots",
             "ones_in_slots_ge_L": "1s in slots j ≥ L (L = 4096)", "binary_empty_q_norm_0": "binary, |q| = 0",
             "binary_overweight_q_norm_501": "binary, |q| = 501",
             "valid_control_with_signature_columns": "valid control (binary, |q| = 64)"}
    need(set(order) == set(agg), "malicious kinds")
    colsA = ["Encrypted test query (SYNTHETIC)", "Expected outcome", "Refused\n/ runs", "Expected reason\n/ runs"]
    rowsA = []
    for k in order:
        a = agg[k]
        exp = {"binary_check_failed": "refused: binary check", "norm_out_of_range": "refused: 1 ≤ |q| ≤ 500",
               None: "accepted"}[a["expected"]]
        rowsA.append([names[k], exp,
                      C.add("T4A", names[k], "refused", [a["refused"], a["n"]], f"{a['refused']} / {a['n']}", bj,
                            f"configs[*].malicious_query_tests_SYNTHETIC[kind={k}].refused (all 12 configs)"),
                      C.add("T4A", names[k], "reason", [a["ok_reason"], a["n"]], f"{a['ok_reason']} / {a['n']}", bj,
                            f"configs[*].malicious_query_tests_SYNTHETIC[kind={k}]: expected_reason in reasons")])
    st = D["selftests"]
    C.add("T4A", "selftests", "rejected", [sum(s["rejected"] for s in st), len(st)],
          f"{sum(s['rejected'] for s in st)} / {len(st)}", bj, "selftests[*].rejected")

    # Part B: Guard 2
    g2 = D["guard2_table"]
    lock = [g for g in g2 if g["expected"].startswith("pass")]
    neg = [g for g in g2 if g["expected"].startswith("REJECT")]
    colsB = ["Guard 2 check", "Count", "Result"]
    lock_t = {}
    for g in lock:
        lock_t.setdefault(g["t"], []).append(g)
    rowsB = []
    for t in sorted(lock_t, reverse=True):
        gs = lock_t[t]
        rowsB.append([f"Locked τ, t = {t}",
                      C.add("T4B", f"locked t={t}", "count", len(gs), str(len(gs)), bj,
                            f"guard2_table[t={t}, expected startswith 'pass']"),
                      C.add("T4B", f"locked t={t}", "accepted", sum(g["ok"] for g in gs),
                            f"{sum(g['ok'] for g in gs)} accepted", bj, "guard2_table[*].ok")])
    neg_list = "; ".join(f"{g['tau']} (t = {g['t']})" for g in sorted(neg, key=lambda g: (g["t"], g["tau"])))
    C.add("T4B", "negative", "list", [[g["tau"], g["t"]] for g in neg], neg_list, bj,
          "guard2_table[expected startswith 'REJECT'].tau, .t (listed in the notes)")
    rowsB.append(["Negative controls (non-reduced, wrap-around, out-of-range τ)",
                  C.add("T4B", "negative", "count", len(neg), str(len(neg)), bj, "guard2_table[expected startswith 'REJECT']"),
                  C.add("T4B", "negative", "rejected", sum(not g["ok"] for g in neg),
                        f"{sum(not g['ok'] for g in neg)} rejected", bj, "guard2_table[*].ok == false")])
    ev = {"reps": 0, "Z": 0, "bit": 0}
    for c in D["bfv_cfg"].values():
        for b in c["edge_vectors_SYNTHETIC"]["boundary"]:
            ev["reps"] += b["reps"]
            ev["Z"] += b["Z_match"]
            ev["bit"] += b["bit_match"]
    rowsB.append(["Edge vectors, |q| = |x_i| = 500, boundary τ",
                  C.add("T4B", "edge", "reps", ev["reps"], str(ev["reps"]), bj,
                        "configs[*].edge_vectors_SYNTHETIC.boundary[*].reps (sum)"),
                  C.add("T4B", "edge", "exact", [ev["Z"], ev["bit"]], f"Z_i exact {ev['Z']}, bit exact {ev['bit']}", bj,
                        "…boundary[*].Z_match, bit_match (sum)")])

    # Part C: strict mode a*w_min > b (released TPR)
    colsC = ["Tier, L", "τ (role)", "TPR\ndefault", "Queries refused\n(strict)", "Released TPR\n(strict)"]
    rowsC = []
    for tier in TIERS:
        for L in LS:
            c_def = D["bfv_cfg"][(tier, L, T_MAIN)]
            c_st = D["strict_cfg"][(tier, L, T_MAIN)]
            for tinfo in c_def["taus"]:
                roles = tinfo["roles"]
                role = ("Youden seed 0" if "operational_Youden_seed0_calibrated" in roles else "") + \
                       ("; " if ("operational_Youden_seed0_calibrated" in roles and
                                 "representative_Youden_median_over_seeds" in roles) else "") + \
                       ("Youden median" if "representative_Youden_median_over_seeds" in roles else "")
                if not role:
                    continue
                tau = tinfo["tau"]
                ed, es = c_def["exactness"][tau], c_st["exactness"][tau]
                need(ed["bfv"] == es["bfv"], f"strict and default BFV counts equal {tier} {L} {tau}")
                pos = ed["bfv"]["TP"] + ed["bfv"]["FN"]
                tpr = ed["bfv"]["TP"] / pos
                rel_tp = es["released_refusal_as_no_match"]["TP"]
                nq = len(c_st["policy_queries"])
                refused = sum(1 for q in c_st["policy_queries"] if not q["accepted_by_tau"][tau])
                rn = f"{tier}, L={L}, τ={tau}"
                rowsC.append([f"{tier}, L={L}", f"{tau} ({role})",
                              C.add("T4C", rn, "TPR default", tpr, f"{tpr:.2f}", bj,
                                    f"configs[{tier}_L{L}, t={T_MAIN}].exactness['{tau}'].bfv TP/(TP+FN)"),
                              C.add("T4C", rn, "refused", [refused, nq], f"{refused} / {nq}", sj,
                                    f"configs[{tier}_L{L}, t={T_MAIN}].policy_queries[*].accepted_by_tau['{tau}'] == false"),
                              C.add("T4C", rn, "released TPR", rel_tp / pos, f"{rel_tp / pos:.2f}", sj,
                                    f"configs[{tier}_L{L}, t={T_MAIN}].exactness['{tau}'].released_refusal_as_no_match.TP / positives")])
    notes = [
        "All test queries are SYNTHETIC (malicious and edge vectors) or SYNTHETIC spike-in cases on the REAL background. "
        "Part A: 12 configurations (3 tiers × 2 L × 2 t); the cloud recomputes ⟦|q|⟧ from ⟦q⟧ and runs k = 3 random "
        "binary checks; the key-holder hospital (KH) decrypts only |q| and γ before any ⟦Z_i⟧ is computed. "
        f"Parameter self-tests (bad t, bad τ, |q| = 0 / 501, L out of range): {sum(s['rejected'] for s in st)} / {len(st)} rejected.",
        "Part B: Guard 2 requires max(2aw, (b − a)w) ≤ (t − 1)/2 with w = 500 and a/b reduced; the negative "
        f"controls (τ, t) are {neg_list} (BFV run, Guard 2 table).",
        "Part C: optional strict policy a·w_min > b with w_min = ⌊b/a⌋ + 1 (separate run, t = 1032193, seed-0 test "
        "queries); a refused query gets no answer, so its positives count as missed. Default policy: w_min = 1.",
    ]
    return {"id": "T4", "wide": True,
            "title": "Query policy: refused queries, Guard 2 and the strict-policy trade-off (" + LABEL + ").",
            "parts": [{"name": "A. Invalid and malicious encrypted queries", "cols": colsA, "rows": rowsA, "colspec": "llrr"},
                      {"name": "B. Guard 2 (plaintext modulus wrap-around)", "cols": colsB, "rows": rowsB, "colspec": "lrl"},
                      {"name": "C. Strict policy a·w_min > b: released true-positive rate", "cols": colsC, "rows": rowsC,
                       "colspec": "llrrr"}],
            "notes": notes}


# ---------------------------------------------------------------- writers
def md_table(cols, rows):
    out = ["| " + " | ".join(c.replace("\n", " ") for c in cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        out.append("| " + " | ".join(str(x).replace("|", "\\|").replace("\n", " ") for x in r) + " |")
    return "\n".join(out)


def write_md(t, path, provenance):
    lines = [f"# {t['id']} — {t['title']}", "", f"Generated by `{provenance['script']}` "
             f"(sha256 `{provenance['script_sha256'][:16]}…`); numbers and sources in `c1_tables_numbers.json`.", ""]
    parts = t.get("parts") or [{"name": None, "cols": t["cols"], "rows": t["rows"]}]
    for p in parts:
        if p["name"]:
            lines += [f"**{p['name']}**", ""]
        lines += [md_table(p["cols"], p["rows"]), ""]
    lines += ["Notes:", ""] + [f"- {n}" for n in t["notes"]] + [""]
    with open(path, "w") as f:
        f.write("\n".join(lines))


# ---------------------------------------------------------------- LaTeX conversion (PATCH29 M1, M2)
# Math expressions are matched as whole phrases (longest first) so that variables stay in one math span; every other
# character is escaped text. After conversion, a text segment may not contain < > ^ (OT1 prints < > as inverted
# punctuation) nor an underscore outside the listed identifiers (INFO field / policy names printed as text).
def _m(expr):
    return re.sub(r"(?<=\d),(?=\d{3})", "{,}", expr)          # digit-group comma only


# v4 (WP6 m14): vectors in bold, as in the manuscript text (CLAUDE.md §3A); scalars (q_j, c_i, Z_i, γ) stay italic
_INNER = [("|x_i|", r"|\mathbf{x}_i|"), ("|q|", r"|\mathbf{q}|"), ("γ_1..k", r"\gamma_{1..k}"), ("γ_1", r"\gamma_1"),
          ("γ_k", r"\gamma_k"), ("x_i", r"\mathbf{x}_i"), ("Z_i", "Z_i"), ("q", r"\mathbf{q}"), ("γ", r"\gamma")]


def _bracket(m):
    inner = m.group(1)
    for a, b in _INNER:
        if inner == a:
            return r"\llbracket " + b + r" \rrbracket"
    need(False, f"unknown bracket content for LaTeX: {inner!r}")


# v5 (REV31 m5): lone scalar letters in note/caption prose, matched only in these phrases (a generic single-letter
# rule would also hit the English article "a", "Part A" and the table headers). Tried before the v4 patterns.
TEX_PATTERNS_V5 = (
    (r"(?<=first )M(?= of the R = )", r"M"),
    (r"(?<![A-Za-z])R = (\d+)", r"R = \1"),
    (r"(?<=both )t(?= \()", r"t"),
    (r"(?<=τ, )t(?=\))", r"t"),
    (r"(?<=bad )t(?=,)", r"t"),
    (r"× (\d) L × (\d) t(?=\))", r"\times \1 L \times \2 t"),
    (r"(?<![A-Za-z])L(?= out of range)", r"L"),
    (r"(?<![A-Za-z])N(?= = all records)", r"N"),
    (r"(?<![A-Za-z])N ×(?= )", r"N \times"),
    (r"(?<=records )N(?= scanned)", r"N"),
    (r"(?<=panel length )L(?![A-Za-z0-9])", r"L"),
    (r"(?<=the )k(?= check values)", r"k"),
    (r"(?<=power )a(?=:)", r"a"),
)
TEX_PATTERNS = [(re.compile(p), r) for p, r in TEX_PATTERNS_V5 + (
    (r"max\(2aw, \(b − a\)w\) ≤ \(t − 1\)/2", r"\max(2aw, (b-a)w) \le (t-1)/2"),
    (r"a·w_min > b", r"a \cdot w_{\min} > b"),
    (r"w_min = ⌊b/a⌋ \+ 1", r"w_{\min} = \lfloor b/a \rfloor + 1"),
    (r"w_min = 1", r"w_{\min} = 1"),
    (r"w_max = (\d+)", r"w_{\max} = \1"),
    (r"< (\d+\.\d+)", r"< \1"),
    (r"r\^\{n_P\} mod n_P\^2", r"r^{n_{\mathrm{P}}} \bmod n_{\mathrm{P}}^2"),
    (r"r\^\{n_P\}", r"r^{n_{\mathrm{P}}}"),
    (r"n_P ≠ N", r"n_{\mathrm{P}} \ne N"),
    (r"n_P", r"n_{\mathrm{P}}"),
    (r"log2 q_mod = (\d+)", r"\log_2 q_{\mathrm{mod}} = \1"),
    (r"τ = a/b", r"\tau = a/b"),
    (r"J ≥ a/b", r"J \ge a/b"),
    (r"I\(Z_i ≥ 0\)", r"I(Z_i \ge 0)"),
    (r"I\(c_i ≥ (\d+)\)", r"I(c_i \ge \1)"),
    (r"c_i ≥ (\d+)", r"c_i \ge \1"),
    (r"c_i = ⟨q, x_i⟩", r"c_i = \langle \mathbf{q}, \mathbf{x}_i \rangle"),
    (r"⟨q, x_i⟩", r"\langle \mathbf{q}, \mathbf{x}_i \rangle"),
    (r"1 ≤ \|q\| ≤ (\d+)", r"1 \le |\mathbf{q}| \le \1"),
    (r"\|q\| = \|x_i\| = (\d+)", r"|\mathbf{q}| = |\mathbf{x}_i| = \1"),
    (r"\|q\| = (\d+)", r"|\mathbf{q}| = \1"),
    (r"q_j = −(\d+)", r"q_j = -\1"),
    (r"q_j = (\d+)", r"q_j = \1"),
    (r"q in Z_t", r"\mathbf{q} \in \mathbb{Z}_t"),
    (r"j ≥ L", r"j \ge L"),
    (r"−d_H", r"-d_H"),
    (r"(?<![A-Za-z])([tnkmMpLNw]) = (\d{1,3}(?:,\d{3})+(?!\d)|\d+(?:\.\d+)?)", r"\1 = \2"),
    (r"(?<![A-Za-z])a/b(?![A-Za-z])", r"a/b"),
    (r"\|x_i\|", r"|\mathbf{x}_i|"), (r"\|q\|", r"|\mathbf{q}|"), (r"c_i", r"c_i"), (r"x_i", r"\mathbf{x}_i"),
    (r"Z_i", r"Z_i"), (r"q_j", r"q_j"), (r"(?<![A-Za-z0-9_\\])q(?![A-Za-z0-9_])", r"\mathbf{q}"), (r"d_H", r"d_H"), (r"w_max", r"w_{\max}"), (r"w_min", r"w_{\min}"), (r"Z_t", r"\mathbb{Z}_t"),
    (r"τ", r"\tau"), (r"γ", r"\gamma"), (r"≤", r"\le"), (r"≥", r"\ge"), (r"≠", r"\ne"), (r"×", r"\times"),
    (r"−", "-"), (r"→", r"\rightarrow"), (r"·", r"\cdot"), (r"<", "<"), (r">", ">"),
)]
TEX_TEXT = {"–": "--", "—": "---", "…": r"\ldots{}", "★": r"$\star$"}
TEXT_UNDERSCORE_OK = ("EAS_AF", "drop_any_shared", "guard2_table")


# v4 (WP6 m15): "Table III", "Fig. 4", "Figs. 2–4" become LaTeX references to the manuscript's labels (tab:c1-tN,
# fig:c1-fN), so the printed number follows IEEEtran (TABLE III) and the float order of the paper.
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4}
REF_RX = re.compile(r"(Table|Figs?\.) (IV|III|II|I|[1-4])(?:–(IV|III|II|I|[1-4]))?(?![0-9A-Za-z])")


def _ref(kind, num):
    if kind == "Table":
        need(num in ROMAN, f"table reference must be Roman: Table {num}")
        return f"\\ref{{tab:c1-t{ROMAN[num]}}}"
    need(num.isdigit(), f"figure reference must be arabic: Fig. {num}")
    return f"\\ref{{fig:c1-f{num}}}"


def tex(s):
    """Plain text -> LaTeX: table/figure references become \\ref, math phrases become $...$ spans, the rest is escaped text."""
    s = str(s)
    out, i = [], 0
    for m in REF_RX.finditer(s):
        out.append(_tex_plain(s[i:m.start()]))
        kind, a, b = m.groups()
        r = f"{kind}~" + _ref("Table" if kind == "Table" else "Fig", a)
        if b:
            r += "--" + _ref("Table" if kind == "Table" else "Fig", b)
        out.append(r)
        i = m.end()
    out.append(_tex_plain(s[i:]))
    return "".join(out)


def _tex_plain(s):
    """Plain text -> LaTeX: math phrases become $...$ spans, the rest is escaped text."""
    s = str(s)
    out, i = [], 0
    while i < len(s):
        mb = re.compile(r"⟦([^⟧]*)⟧").match(s, i)
        if mb:
            out.append(("M", _bracket(mb)))
            i = mb.end()
            continue
        for rx, rp in TEX_PATTERNS:
            m = rx.match(s, i)
            if m:
                rep = rp
                for gi, g in enumerate(m.groups(), 1):
                    rep = rep.replace(f"\\{gi}", g)
                out.append(("M", _m(rep)))
                i = m.end()
                break
        else:
            ch = s[i]
            out.append(("T", TEX_TEXT.get(ch) or tex_escape(ch)))
            i += 1
    res, math, text = [], [], []
    for kind, v in out + [("T", "")]:
        if kind == "M":
            if text:
                res.append("".join(text))
                text = []
            math.append(v)
            continue
        if math:
            res.append("$" + " ".join(math) + "$")
            math = []
        text.append(v)
    res.append("".join(text))
    txt = "".join(res)
    plain = re.sub(r"\$[^$]*\$", "", txt)
    for w in TEXT_UNDERSCORE_OK:
        plain = plain.replace(tex_escape(w), "")
    need(not re.search(r"[<>^]|\\_", plain), f"math left in LaTeX text mode: {plain[:120]!r} (from {s[:80]!r})")
    bad = sorted({c for c in txt if ord(c) > 127})
    need(not bad, f"non-ASCII characters left in LaTeX output: {bad}")
    return txt


def tex_cell(s, align):
    """A header cell may hold a line break (\\n): a nested tabular keeps the column alignment."""
    s = str(s)
    if "\n" not in s:
        return tex(s)
    return (f"\\begin{{tabular}}[b]{{@{{}}{align}@{{}}}}" + " \\\\[0pt] ".join(tex(x) for x in s.split("\n"))
            + "\\end{tabular}")


# Width check (no LaTeX on this machine): Liberation Serif has the metrics of Times, the IEEEtran text font.
TEXT_WIDTH_PT = {"table": 3.5 * 72, "table*": 7.16 * 72}
FONT_PT = {"table": 8.0, "table*": 7.0}          # \footnotesize / \scriptsize in a 10-pt IEEEtran document
TABCOLSEP = 3.0
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"


def est_width_pt(s, size):
    try:
        from PIL import ImageFont
    except ImportError:
        return None
    f = ImageFont.truetype(SERIF, 100)
    return max(f.getlength(ln) for ln in str(s).split("\n")) * size / 100


def table_widths(parts, env, tid=""):
    """Estimated natural width of each tabular part (pt) against the text width of its float."""
    res = []
    for p in parts:
        ws = []
        for j in range(len(p["cols"])):
            cells = [p["cols"][j]] + [r[j] for r in p["rows"]]
            w = [est_width_pt(c, FONT_PT[env]) for c in cells]
            if None in w:
                return None
            ws.append(max(w))
        total = sum(ws) + 2 * TABCOLSEP * len(ws)
        res.append({"part": p["name"], "width_pt": round(total, 1), "limit_pt": TEXT_WIDTH_PT[env]})
        need(total <= TEXT_WIDTH_PT[env], f"{tid} part {p['name']!r} too wide: {total:.0f} pt > {TEXT_WIDTH_PT[env]:.0f} pt")
    return res


def write_tex(t, path, provenance):
    parts = t.get("parts") or [{"name": None, "cols": t["cols"], "rows": t["rows"], "colspec": t["colspec"]}]
    wide = t.get("wide") or any(len(p["cols"]) > 5 for p in parts)
    env = "table*" if wide else "table"
    t["widths"] = table_widths(parts, env, t["id"])
    t["env"] = env
    L = [f"% {t['id']} generated by {provenance['script']} (sha256 {provenance['script_sha256']})",
         "% numbers and sources: c1_tables_numbers.json",
         "% requires in the preamble: \\usepackage{booktabs} \\usepackage{amssymb} \\usepackage{stmaryrd}",
         f"% float: {env} ({'two-column' if wide else 'one-column'}); estimated natural width per part (pt): "
         + (", ".join(f"{w['width_pt']}" for w in t["widths"]) + f" <= {TEXT_WIDTH_PT[env]:.0f}" if t["widths"]
            else "not estimated (Pillow missing)"),
         f"\\begin{{{env}}}[t]", "\\centering", "\\scriptsize" if wide else "\\footnotesize",
         f"\\caption{{{tex(t['title'])}}}", f"\\label{{tab:c1-{t['id'].lower()}}}"]
    for p in parts:
        ncol = len(p["cols"])
        L.append(f"\\setlength{{\\tabcolsep}}{{{TABCOLSEP:g}pt}}")
        L.append(f"\\begin{{tabular}}{{{p['colspec']}}}")
        L.append("\\toprule")
        if p["name"]:
            L.append(f"\\multicolumn{{{ncol}}}{{l}}{{\\textbf{{{tex(p['name'])}}}}} \\\\")
            L.append("\\midrule")
        L.append(" & ".join(tex_cell(c, p["colspec"][j]) for j, c in enumerate(p["cols"])) + " \\\\")
        L.append("\\midrule")
        for r in p["rows"]:
            L.append(" & ".join(tex_cell(x, p["colspec"][j]) for j, x in enumerate(r)) + " \\\\")
        L.append("\\bottomrule")
        L.append("\\end{tabular}")
        L.append("\\par\\smallskip")
    L.append("\\parbox{\\linewidth}{\\scriptsize " + " ".join(tex(n) for n in t["notes"]) + "}")
    L.append(f"\\end{{{env}}}")
    check_tex(L, parts)
    need_no_internal_codes("\n".join(L), path)
    with open(path, "w") as f:
        f.write("\n".join(L) + "\n")


def check_tex(lines, parts):
    """Structural check (no LaTeX on this machine): column counts, balanced $ and braces, ASCII only."""
    for p in parts:
        need(len(p["colspec"]) == len(p["cols"]), f"colspec/cols mismatch in {p['name']}")
        for r in p["rows"]:
            need(len(r) == len(p["cols"]), f"row length {len(r)} != {len(p['cols'])} in {p['name']}: {r[:2]}")
    for ln in lines:
        if ln.startswith("%"):
            continue
        body = ln.replace("\\$", "")
        need(body.count("$") % 2 == 0, f"unbalanced $ in: {ln[:80]}")
        depth = 0
        for ch in ln.replace("\\{", "").replace("\\}", ""):
            depth += (ch == "{") - (ch == "}")
            need(depth >= 0, f"unbalanced braces in: {ln[:80]}")
        need(depth == 0, f"unbalanced braces in: {ln[:80]}")
        need(all(ord(c) < 128 for c in ln), f"non-ASCII in: {ln[:80]}")


def _pillow_version():
    try:
        import PIL
        return PIL.__version__
    except ImportError:
        return "not available (width check skipped)"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for k, v in DEFAULTS.items():
        ap.add_argument("--" + k.replace("_", "-"), default=v)
    ap.add_argument("--bfv-timing-other-run", action="store_true",
                    help="accept a timing CSV whose statistics differ from --bfv-json (recorded in the provenance)")
    ap.add_argument("--out-dir", default=f"experiments/results/c1_tables_{VERSION}_{DATE}")
    args = ap.parse_args(argv)
    paths = {k: getattr(args, k) for k in DEFAULTS}
    for k, p in paths.items():
        need(os.path.exists(os.path.join(ROOT, p)), f"input missing: {k} = {p}")
        need("_archive" not in p, f"input from _archive refused: {p}")
    out = os.path.join(ROOT, args.out_dir)
    os.makedirs(out, exist_ok=True)

    me = os.path.relpath(os.path.abspath(__file__), ROOT)
    prov = {"script": me, "script_sha256": sha256(me), "date_tag": DATE, "label": LABEL,
            "inputs": {k: {"path": rel(p), "sha256": sha256(p)} for k, p in sorted(paths.items())},
            "python": sys.version.split()[0]}
    D = extract(paths, args.bfv_timing_other_run)
    prov["consistency_checks"] = D["checks"]
    prov["pillow_for_width_check"] = _pillow_version()
    C = Cells()
    tables = [build_T1(D, C, paths), build_T2(D, C, paths), build_T3(D, C, paths), build_T4(D, C, paths)]
    for t in tables:
        write_md(t, os.path.join(out, f"{t['id']}.md"), prov)
        write_tex(t, os.path.join(out, f"{t['id']}.tex"), prov)
    prov["latex_floats"] = {t["id"]: {"env": t["env"], "estimated_widths_pt": t["widths"]} for t in tables}
    with open(os.path.join(out, "c1_tables_numbers.json"), "w") as f:
        json.dump({"provenance": prov, "cells": C.items}, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    print(f"wrote {len(tables)} tables ({len(C.items)} cells) to {rel(out)}")
    for t in tables:
        print(f"  {t['id']} ({t['env']}, est. width {[w['width_pt'] for w in t['widths'] or []]} pt"
              f" <= {TEXT_WIDTH_PT[t['env']]:.0f}): {t['title']}")
    print("consistency checks: " + json.dumps(D["checks"]))
    return D


if __name__ == "__main__":
    main()
