#!/usr/bin/env python3
"""WP5c: tamper test of need_no_internal_codes in generate_c1_tables_v3 (repo root; stdlib)."""
import sys
sys.path.insert(0, "scripts/figures")
import generate_c1_tables_v3 as t
ok = 0
for s in ["see WP4 v4", "REV29 said", "PATCH29 m1", "LEAK1 run", "C1 single-key", "panel salt WP1b-panel-v1"]:
    try:
        t.need_no_internal_codes(s, "tamper"); print("NOT STOPPED:", s)
    except SystemExit as e:
        ok += 1; print("stopped:", e)
for s in ["single-key BFV", "Fig. 1", "Table 3"]:
    t.need_no_internal_codes(s, "clean"); ok += 1; print("passed clean:", s)
import glob
for f in glob.glob("experiments/results/c1_tables_v3_2026-12-07/*.tex") + glob.glob("figures/C1_*_v3_2026-12-07.svg"):
    t.need_no_internal_codes(open(f).read(), f); ok += 1
print(f"{ok} / 9 + {len(glob.glob('experiments/results/c1_tables_v3_2026-12-07/*.tex')) + len(glob.glob('figures/C1_*_v3_2026-12-07.svg'))} checks as expected")
