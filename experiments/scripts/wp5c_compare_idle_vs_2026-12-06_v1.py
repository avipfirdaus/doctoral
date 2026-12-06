#!/usr/bin/env python3
"""
wp5c_compare_idle_vs_2026-12-06_v1.py — WP5c (2026-12-07): per-operation latency of the idle re-runs vs the accepted 2026-12-06
runs (reads only; stdlib). BFV: the two `_timing.csv` summaries (tier, L, t, operation). Paillier: `configs[].timing_ms` of the two
v2 JSONs (tier, L, operation). Writes <out>/wp5c_latency_comparison_v1_2026-12-07.{csv,md}. Difference = (new - old) / old.

Usage (repo root):  python3 -I experiments/scripts/wp5c_compare_idle_vs_2026-12-06_v1.py --out-dir <dir>
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
R = "experiments/results/"
OLD_BFV = R + "wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06_timing.csv"
NEW_BFV = R + ("wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/"
               "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07_timing.csv")
OLD_PAI = R + "wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06.json"
NEW_PAI = R + ("wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/"
               "wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.json")


def sha256(p):
    return hashlib.sha256((REPO / p).read_bytes()).hexdigest()


def pct(new, old):
    return round(100.0 * (new - old) / old, 2) if old else None


def bfv_rows():
    def load(p):
        with open(REPO / p, newline="") as fh:
            return {(r["tier"], r["L"], r["t"], r["operation"]): r for r in csv.DictReader(fh)}
    o, n = load(OLD_BFV), load(NEW_BFV)
    out = []
    for k in sorted(set(o) | set(n)):
        a, b = o.get(k), n.get(k)
        row = {"scheme": "BFV", "tier": k[0], "L": k[1], "t": k[2], "operation": k[3]}
        for s in ("median", "mean"):
            ov = float(a[f"{s}_ms"]) if a else None
            nv = float(b[f"{s}_ms"]) if b else None
            row |= {f"old_{s}_ms": ov, f"new_{s}_ms": nv, f"diff_{s}_pct": pct(nv, ov) if ov and nv else None}
        row["n_old"], row["n_new"] = (a or {}).get("n"), (b or {}).get("n")
        out.append(row)
    return out


def pai_rows():
    o, n = (json.loads((REPO / p).read_text()) for p in (OLD_PAI, NEW_PAI))
    co = {(c["tier"], c["L"]): c["timing_ms"] for c in o["configs"]}
    cn = {(c["tier"], c["L"]): c["timing_ms"] for c in n["configs"]}
    out = []
    for k in sorted(set(co) | set(cn), key=lambda x: (x[0], int(x[1]))):
        for op in sorted(set(co.get(k, {})) | set(cn.get(k, {}))):
            a, b = co.get(k, {}).get(op), cn.get(k, {}).get(op)
            if not isinstance(a or b, dict) or "median" not in (a or b):
                continue
            row = {"scheme": "Paillier", "tier": k[0], "L": str(k[1]), "t": "", "operation": op}
            for s in ("median", "mean"):
                ov, nv = (a or {}).get(s), (b or {}).get(s)
                row |= {f"old_{s}_ms": ov, f"new_{s}_ms": nv, f"diff_{s}_pct": pct(nv, ov) if ov and nv else None}
            row["n_old"], row["n_new"] = (a or {}).get("n"), (b or {}).get("n")
            out.append(row)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    od = REPO / a.out_dir
    od.mkdir(parents=True, exist_ok=True)
    rows = bfv_rows() + pai_rows()
    cols = ["scheme", "tier", "L", "t", "operation", "n_old", "n_new", "old_median_ms", "new_median_ms", "diff_median_pct",
            "old_mean_ms", "new_mean_ms", "diff_mean_pct"]
    stem = "wp5c_latency_comparison_v1_2026-12-07"
    with open(od / f"{stem}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    md = [f"# WP5c — latency per operation: idle re-run (2026-12-07) vs accepted run (2026-12-06)\n",
          "SYNTHETIC ClinVar spike-in on REAL 1000G chr22 background; single thread; same scripts and arguments. "
          "Difference = (new − old) / old.\n", "Sources (sha256):"]
    md += [f"- `{p}` `{sha256(p)}`" for p in (OLD_BFV, NEW_BFV, OLD_PAI, NEW_PAI)]
    md += ["", "| scheme | tier | L | t | operation | n old/new | median old → new (ms) | Δ median | mean old → new (ms) | Δ mean |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda v: "—" if v is None else f"{v:g}"
    g = lambda v: "—" if v is None else f"{v:+.2f} %"
    for r in rows:
        md.append(f"| {r['scheme']} | {r['tier']} | {r['L']} | {r['t']} | {r['operation']} | {r['n_old']}/{r['n_new']} | "
                  f"{f(r['old_median_ms'])} → {f(r['new_median_ms'])} | {g(r['diff_median_pct'])} | "
                  f"{f(r['old_mean_ms'])} → {f(r['new_mean_ms'])} | {g(r['diff_mean_pct'])} |")
    (od / f"{stem}.md").write_text("\n".join(md) + "\n")
    d = [abs(r["diff_mean_pct"]) for r in rows if r["diff_mean_pct"] is not None]
    print(f"{len(rows)} rows; |Δ mean| max {max(d):.2f} %, median {sorted(d)[len(d) // 2]:.2f} %; wrote {a.out_dir}/{stem}.csv/.md")


if __name__ == "__main__":
    main()
