#!/usr/bin/env python3
"""Print the key tables of maf_external_reference_v2_REAL.json (read-only; for the process-log transcript/PNG).

Usage (from repo root):
  python3 -I experiments/scripts/maf_external_reference_v2_summary.py \
     experiments/results/maf_external_reference_v2_REAL_2026-11-25/maf_external_reference_v2_REAL.json
"""
import json
import sys
from collections import defaultdict

d = json.load(open(sys.argv[1]))
print(f"label={d['label']}  replication: baseline vs WP1 {d['replication_baseline_vs_wp1']['identical']}/"
      f"{d['replication_baseline_vs_wp1']['rows']}, status vs v1 {d['replication_vs_v1']['identical']}/{d['replication_vs_v1']['rows']}")
print("== status (genomes) per pool: usable / nonPASS / AN0-missing / not_found / external_unknown ==")
for t, f, r in (("JPT", "A1_EAS_AF<0.01", "eas"), ("EAS", "A1_EAS_AF<0.01", "eas"), ("ALL", "A2_globalAF<0.01", "glob")):
    x = d["status_per_tier_pool"][t][f][f"genomes_{r}"]
    c = d["status_per_tier_pool"][t][f][f"combined_{r}"]
    print(f"  {t} {f[:2]} n={x['n']}: {x['usable_PASS']} / {x['found_nonPASS']} / {x['found_AN0_or_missing_AF']} / "
          f"{x['not_found']} / {x['external_unknown']} ({x['frac']['external_unknown']:.1%}); combined usable {c['usable_PASS']}")
print("== two-direction cross-table (usable loci) ==")
for t in ("JPT", "EAS", "ALL"):
    for r in ("eas", "glob"):
        x = d["cross_table_two_direction"][t][r]
        a, b = x["1000G_rare"], x["1000G_not_rare"]
        print(f"  {t} {r:4s}: rare->not {a['gnomAD_not_rare']}/{a['gnomAD_rare'] + a['gnomAD_not_rare']} "
              f"({x['rare_to_not_rare_frac_of_usable']:.2%}) | not->rare {b['gnomAD_rare']}/{b['gnomAD_rare'] + b['gnomAD_not_rare']} "
              f"({x['not_rare_to_rare_frac_of_usable']:.2%}) | net {x['net_change_rare_count_usable']:+d}")
print("== window 1000G MAF in [0.005, 0.02]: signed MAF diff gnomAD - 1000G ==")
for t, r in (("EAS", "eas"), ("JPT", "eas"), ("ALL", "glob")):
    w = d["paired_genomes_usable"][t][r]["window"]
    m, z = w["signed_MAF_diff_gnomAD_minus_1000G"], w["rough_z_ALTAF"]
    print(f"  {t} {r:4s}: n={m['n']} median={m['median']:+.5f} mean={m['mean']:+.5f} q05..q95=[{m['q05']:+.4f},{m['q95']:+.4f}] "
          f"neg={m['frac_neg']:.1%} |z|>1.96={z['frac_abs_gt_1.96']:.1%}")
print("== |x_i| over 5 repeats: median range / max / empty range ==")
g = defaultdict(list)
for row in d["panel_rows"]:
    g[(row["tier"], row["filter"][:2], row["L"], row["variant"])].append(row)
for t, f in (("JPT", "A1"), ("EAS", "A1"), ("ALL", "A2")):
    for L in (4096, 8192):
        parts = []
        for v in ("baseline", "drop", "pass_only"):
            rs = g[(t, f, L, v)]
            md = [x["median"] for x in rs]
            em = [x["empty"] for x in rs]
            parts.append(f"{v} {min(md):g}-{max(md):g}/{max(x['max'] for x in rs)}/{min(em)}-{max(em)}")
        print(f"  {t} {f} L={L}: " + " | ".join(parts))
print(f"total seconds {d['stats_1000G']['total_seconds']}")
