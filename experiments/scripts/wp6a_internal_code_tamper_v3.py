#!/usr/bin/env python3
"""Tamper test v3 of the manuscript-text check in generate_c1_tables_v5 (repo root; stdlib only).

v3 (2026-12-07, REV31 m4): imports generate_c1_tables_v5 and checks the v5 outputs (c1_tables_v5 .tex and captions,
the published SVG of every figure named in c1_tables_v5/c1_figures_numbers.json: F1 v5, F2-F4 v4); the end-to-end runs
write into tempfile.TemporaryDirectory (removed afterwards; v2 left three /tmp/tmp* folders per run). Adds two checks
of the v5 math-mode phrases (lone scalars in note prose). v2 is kept unchanged.

v2 (WP6a, REV30 m2): the v1 test (experiments/scripts/wp5c_internal_code_tamper_v1.py, kept unchanged) printed
"NOT STOPPED" but still exited 0. v2 counts every expected outcome and exits 1 if any check does not behave as
expected. It covers the v4 rules: internal project codes (also J1-J3, C2, Q-numbers), the Indonesian abbreviation
"RS" (use KH) and old table references ("Table 3", "(T3)"), plus an end-to-end run in which the table generator is
fed tampered manuscript text and must stop before writing.

Run:  OMP_NUM_THREADS=1 nice -n 19 python3 -I experiments/scripts/wp6a_internal_code_tamper_v3.py
"""
import glob
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts", "figures"))
import generate_c1_tables_v5 as t  # noqa: E402

fails, n = [], 0


def expect_stop(s, why):
    global n
    n += 1
    try:
        t.need_no_internal_codes(s, "tamper")
    except SystemExit as e:
        print(f"stopped ({why}): {s!r} -> {e}")
        return
    fails.append(f"NOT STOPPED ({why}): {s!r}")
    print(fails[-1])


def expect_pass(s, where="clean"):
    global n
    n += 1
    try:
        t.need_no_internal_codes(s, where)
    except SystemExit as e:
        fails.append(f"WRONGLY STOPPED: {where}: {e}")
        print(fails[-1])
        return
    print(f"passed ({where}): {s[:60]!r}")


for s in ["see WP4 v4", "REV29 said", "PATCH29 m1", "LEAK1 run", "C1 single-key", "panel salt WP1b-panel-v1",
          "as planned for J1", "Q47 decision", "OFHE1 v2", "PAIL1 run"]:
    expect_stop(s, "internal code")
for s in ["the key-holder RS decrypts", "cloud / RS"]:
    expect_stop(s, "non-English abbreviation")
for s in ["see Table 3", "Paillier (T3) on the same pairs", "Tables 2"]:
    expect_stop(s, "old table reference")
for s in ["single-key BFV", "Fig. 1", "Table III", "Table~\\ref{tab:c1-t3}", "key-holder hospital (KH)",
          "RSA keys", "cloud / hospital", "Figs. 2–4"]:
    expect_pass(s)

# tex(): IEEE references and bold vectors
n += 1
got = t.tex("Paillier (Table III), Fig. 2 and Figs. 2–4; |q| and x_i, q_j stays scalar")
want = ["Table~\\ref{tab:c1-t3}", "Fig.~\\ref{fig:c1-f2}", "Figs.~\\ref{fig:c1-f2}--\\ref{fig:c1-f4}",
        "|\\mathbf{q}|", "\\mathbf{x}_i", "q_j"]
miss = [w for w in want if w not in got]
if miss:
    fails.append(f"tex() output lacks {miss}: {got}")
    print(fails[-1])
else:
    print(f"tex() refs and bold vectors: {got}")

# v5 (REV31 m5): lone scalars in note prose are math; the English article "a" and "Part A" stay text
for src, want, avoid in (("both on the N × mean basis; 3 tiers × 2 L × 2 t)", ["$N \\times$ mean", "$\\times 2 L \\times 2 t$"], []),
                         ("power a: 0.10 ms; a norm-only score; Part A: 12", ["power $a$:"], ["$a$ norm", "Part $A$"])):
    n += 1
    got = t.tex(src)
    miss = [w for w in want if w not in got] + [w for w in avoid if w in got]
    if miss:
        fails.append(f"v5 math phrases: {miss} in {got}")
        print(fails[-1])
    else:
        print(f"v5 math phrases: {got}")

# the generated v5 outputs pass the check
# (manuscript text only: the .tex tables and captions, the SVG text, the caption strings; the .md files are working
# indexes that carry file paths such as figures/C1_..., like v3, and are not checked)
V5 = "experiments/results/c1_tables_v5_2026-12-07/"
with open(V5 + "c1_figures_numbers.json", encoding="utf-8") as fh:
    figs = json.load(fh)["figures"]
outs = sorted(glob.glob(V5 + "*.tex")) + sorted(figs[fid]["files"].replace("{svg,pdf,png}", "svg") for fid in sorted(figs))
if len(outs) != 4 + 1 + 4 or not all(os.path.exists(f) for f in outs):
    fails.append(f"expected 9 v5 manuscript outputs, found {outs}")
    print(fails[-1])
for f in outs:
    with open(f, encoding="utf-8") as fh:
        expect_pass(fh.read(), f)
with open(V5 + "c1_figures_numbers.json", encoding="utf-8") as fh:
    for fid, cap in sorted(json.load(fh)["captions"].items()):
        expect_pass(cap if isinstance(cap, str) else json.dumps(cap, ensure_ascii=False), f"caption {fid}")

# end to end: tampered manuscript text must stop the generator before any .tex or the numbers JSON is written
# (the .md of the same table is written first; it keeps source paths and is not manuscript text)
for bad, why in ((" RS", "non-English abbreviation"), (" (T3)", "old table reference"), (" WP4", "internal code")):
    n += 1
    orig = t.tex
    t.tex = lambda s, _o=orig, _b=bad: _o(s) + _b
    tmpdir = tempfile.TemporaryDirectory()
    out = tmpdir.name
    try:
        t.main(["--out-dir", out])
        fails.append(f"END-TO-END NOT STOPPED ({why})")
        print(fails[-1])
    except SystemExit as e:
        written = [x for x in os.listdir(out) if not x.endswith(".md")]
        if e.code in (0, None) or written:
            fails.append(f"END-TO-END ({why}): exit {e.code!r}, files written {written}")
            print(fails[-1])
        else:
            print(f"end-to-end stopped ({why}), no .tex / JSON written: {str(e.code)[:110]}")
    finally:
        t.tex = orig
        tmpdir.cleanup()

print(f"{n - len(fails)} / {n} checks as expected")
sys.exit(1 if fails else 0)
