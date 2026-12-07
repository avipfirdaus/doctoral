#!/usr/bin/env python3
"""Diff of every number cell of the C1 tables/figures v3 vs v4 (repo root; stdlib only).

Cells are matched on (table, row, column) for the tables and (figure, what) for the plotted numbers. A cell counts as
an intended change only in the classes below; anything else (a value that moved, a cell that disappeared) is printed
as UNEXPECTED and the script exits 1.

Intended v4 changes (brief WP6a, research_management/task_specs/WP6a_baseline_and_c1_generators_v4.md):
  added    T2 column "c_i >= 1: TPR / FPR", T2-baseline (JSON only), T2 note "baseline summary", BFV-headroom (JSON only)
  renamed  T3 row labels "(cloud / RS)" -> "(cloud / hospital)", "(RS)" -> "(hospital)", "key holder" -> "KH"
  text     machine-condition sentence (REV30 m1: per-configuration CPU/wall and swap samples; same measured numbers)
  source   path of an input that is identical in content (sha256 equal) is not a change

Run:  OMP_NUM_THREADS=1 nice -n 19 python3 -I experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
V3 = "experiments/results/c1_tables_v3_2026-12-07/"
V4 = "experiments/results/c1_tables_v4_2026-12-07/"
ROW_RENAME = {
    "|q| recomputed (cloud / RS), ms": "|q| recomputed (cloud / hospital), ms",
    "Evaluation per record (cloud / RS), ms": "Evaluation per record (cloud / hospital), ms",
    "Re-randomisation r^{n_P} per record, offline single-use (RS), ms":
        "Re-randomisation r^{n_P} per record, offline single-use (hospital), ms",
    "Stored per record (cloud / RS)": "Stored per record (cloud / hospital)",
    "Key generation, one-time (key holder / clinician), ms": "Key generation, one-time (KH / clinician), ms",
    "Policy decryption of |q|, γ (key holder), ms": "Policy decryption of |q|, γ (KH), ms",
    "Decryption of Z_i per record (key holder / clinician), ms": "Decryption of Z_i per record (KH / clinician), ms",
    "Reply per record (→ key holder / → clinician)": "Reply per record (→ KH / → clinician)",
    "Paillier RS per-query small steps": "Paillier RS per-query small steps",
}
ADDED_TABLES = {"T2-baseline", "BFV-headroom"}
ADDED_COLS = {("T2", "c_i ≥ 1: TPR / FPR"), ("T2", "baseline summary")}
TEXT_CELLS = {("T3", "note", "machine conditions")}   # REV30 m1 sentence; numbers checked below


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def tkey(c):
    return (c["table"], ROW_RENAME.get(c["row"], c["row"]), c["col"])


def same_content(a, b):
    """True if two source paths name files with equal sha256 (from either generator's provenance)."""
    return a == b or SHA.get(a) is not None and SHA.get(a) == SHA.get(b)


def subset_equal(old, new):
    """Every measured value of the v3 cell is unchanged in v4 (v4 may add keys, e.g. per-configuration minima)."""
    if isinstance(old, dict):
        return isinstance(new, dict) and all(k in new and subset_equal(v, new[k]) for k, v in old.items())
    return old == new


out, bad = [], []
t3, t4 = load(V3 + "c1_tables_numbers.json"), load(V4 + "c1_tables_numbers.json")
SHA = {}
for prov in (t3["provenance"], t4["provenance"]):
    for v in prov["inputs"].values():
        SHA[v["path"]] = v["sha256"]
c3 = {tkey(c): c for c in t3["cells"]}
c4 = {(c["table"], c["row"], c["col"]): c for c in t4["cells"]}
need_keys = len(c3) == len(t3["cells"]) and len(c4) == len(t4["cells"])
if not need_keys:
    bad.append("cell keys are not unique")
counts = {"unchanged": 0, "renamed row (same value)": 0, "source path only (same sha256)": 0, "added": 0, "text": 0}
for k, a in c3.items():
    b = c4.get(k)
    if b is None:
        bad.append(f"UNEXPECTED removed: {k}")
        continue
    if a["value"] != b["value"] or a["display"] != b["display"]:
        if k in TEXT_CELLS and subset_equal(a["value"], b["value"]):
            counts["text"] += 1
            out.append(f"text     {k}: {a['display'][:90]!r}\n         -> {b['display'][:90]!r}")
        else:
            bad.append(f"UNEXPECTED value change {k}: {a['display']!r} -> {b['display']!r}")
        continue
    if a["source"] != b["source"]:
        if same_content(a["source"], b["source"]):
            counts["source path only (same sha256)"] += 1
        else:
            bad.append(f"UNEXPECTED source change {k}: {a['source']} -> {b['source']}")
        continue
    if a["row"] != b["row"]:
        counts["renamed row (same value)"] += 1
        out.append(f"renamed  {a['table']}: {a['row']!r} -> {b['row']!r}")
    else:
        counts["unchanged"] += 1
for k, b in c4.items():
    if k in c3:
        continue
    if k[0] in ADDED_TABLES or (k[0], k[2]) in ADDED_COLS:
        counts["added"] += 1
        out.append(f"added    {k[0]} | {k[1]} | {k[2]!r}: {b['display'][:80]}")
    elif k not in c3:
        bad.append(f"UNEXPECTED added: {k}")

# plotted figure numbers: (figure, what) -> value must be identical
f3, f4 = load(V3 + "c1_figures_numbers.json"), load(V4 + "c1_figures_numbers.json")
n3 = {(n["figure"], n["what"]): n for n in f3["numbers"]}
n4 = {(n["figure"], n["what"]): n for n in f4["numbers"]}
fsame = 0
for k in sorted(set(n3) | set(n4)):
    a, b = n3.get(k), n4.get(k)
    if a is None or b is None:
        bad.append(f"UNEXPECTED figure number {'added' if a is None else 'removed'}: {k}")
    elif a["value"] != b["value"]:
        bad.append(f"UNEXPECTED figure number change {k}: {a['value']} -> {b['value']}")
    elif not same_content(a["source"], b["source"]):
        bad.append(f"UNEXPECTED figure source change {k}: {a['source']} -> {b['source']}")
    else:
        fsame += 1

print("\n".join(out))
print(f"\ntables: v3 {len(t3['cells'])} cells, v4 {len(t4['cells'])} cells; " + ", ".join(f"{k} {v}" for k, v in counts.items()))
print(f"figures: {fsame} / {len(n3)} plotted numbers identical (v4 has {len(n4)})")
for b in bad:
    print(b)
print("RESULT:", "only intended changes" if not bad else f"{len(bad)} unexpected difference(s)")
sys.exit(1 if bad else 0)
