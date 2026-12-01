#!/usr/bin/env python3
"""
maf_external_reference_check.py
===============================
External-reference check for the WP1 MAF (< 1%) definitions.
Project: Encrypted Similar-Patient Search for Rare Disease (PhD @avip, Okayama University).

READ-ONLY on all raw data (1000G VCF, gnomAD sites VCFs). Plaintext only; no planting, no export.

Steps
  1. Rebuild the WP1 per-locus statistics and pools A1/A2/B/C per tier (JPT/EAS/ALL) with the
     functions of maf_validation_check.py (exact WP1 replication, verified 120/120 rows on 2026-11-24).
  2. Match every 1000G biallelic SNP to gnomAD v2.1.1 (GRCh37) chr22 sites by POS+REF+ALT
     (genomes = main reference; exomes = secondary, coding regions only).
  3. Report per tier and pool: loci found (any FILTER / PASS), Pearson and Spearman correlation of
     1000G INFO/EAS_AF vs gnomAD AF_eas (and 1000G AF vs gnomAD AF; JPT in-sample AF vs exome AF_eas_jpn),
     and how many pool loci change "rare" status (minor AF < 0.01) under the external reference.
  4. Build the external-reference pools
       E1 = polymorphic in tier AND gnomAD-genomes AF_eas minor < 0.01 (PASS, AN_eas > 0)
       E2 = polymorphic in tier AND gnomAD-genomes AF     minor < 0.01 (PASS, AN > 0)
     (carrier allele = minor allele by the external reference) and compare them locus-by-locus with A1/A2.
  5. Impact on |x_i|: random panels L = 4096/8192 drawn from E1/E2 with the WP1 sampling scheme
     (random.Random(f"{seed}-{key}-{L}-{r}"), 5 repeats); min/median/mean/max, empty vectors, > w_max.

Usage (from repo root):
  python3 experiments/scripts/maf_external_reference_check.py \
     --vcf data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
     --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel \
     --gnomad-genomes data/raw/gnomad_v2.1.1_2026-11-24/gnomad.genomes.r2.1.1.sites.22.vcf.bgz \
     --gnomad-exomes  data/raw/gnomad_v2.1.1_2026-11-24/gnomad.exomes.r2.1.1.sites.22.vcf.bgz \
     --outdir experiments/results/maf_external_reference_REAL_2026-11-24
"""
import argparse
import json
import os
import re
import sys
import time

import numpy as np
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import maf_validation_check as mv  # noqa: E402  (read-only reuse; that file is not modified)

TIERS = mv.TIERS
FILTERS = mv.FILTERS
EXT_POOLS = [("E1_gnomadG_AF_eas<0.01", "ext_eas"), ("E2_gnomadG_AF<0.01", "ext_glob")]


def log(m):
    print(m, flush=True)


def parse_gnomad(path, key2idx, fields):
    """Return dict of arrays (aligned with 1000G biallelic SNP index) for the requested INFO fields."""
    t0 = time.time()
    n = len(key2idx)
    out = {f: np.full(n, np.nan) for f in fields}
    found = np.zeros(n, dtype=bool)
    is_pass = np.zeros(n, dtype=bool)
    rx = {f: re.compile(rb"(?:^|;)" + re.escape(f.encode()) + rb"=([^;]+)") for f in fields}
    n_lines = n_match = n_dup = 0
    for line in mv.vcf_lines(path):
        if line.startswith(b"#"):
            continue
        n_lines += 1
        p = line.split(b"\t", 8)
        ref, alt = p[3], p[4]
        if len(ref) != 1 or len(alt) != 1:
            continue
        i = key2idx.get(p[1] + b":" + ref + b":" + alt)
        if i is None:
            continue
        if found[i]:
            n_dup += 1
            continue
        found[i] = True
        n_match += 1
        is_pass[i] = p[6] == b"PASS"
        info = p[7]
        for f in fields:
            m = rx[f].search(info)
            if m:
                try:
                    out[f][i] = float(m.group(1).split(b",")[0])
                except ValueError:
                    pass
        if n_lines % 2000000 == 0:
            log(f"    {os.path.basename(path)}: {n_lines:,} records, {n_match:,} matched, {time.time() - t0:,.0f} s")
    meta = {"records": n_lines, "matched_1000G_biallelic_SNPs": n_match, "duplicate_matches_ignored": n_dup,
            "seconds": round(time.time() - t0, 1)}
    return out, found, is_pass, meta


def corr(x, y):
    ok = ~np.isnan(x) & ~np.isnan(y)
    if ok.sum() < 3:
        return {"n": int(ok.sum())}
    pr = stats.pearsonr(x[ok], y[ok])[0]
    sr = stats.spearmanr(x[ok], y[ok])[0]
    return {"n": int(ok.sum()), "pearson": round(float(pr), 4), "spearman": round(float(sr), 4),
            "median_abs_diff": float(np.median(np.abs(x[ok] - y[ok])))}


def minor(v):
    return np.minimum(v, 1 - v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vcf", required=True)
    ap.add_argument("--panel", required=True)
    ap.add_argument("--gnomad-genomes", required=True)
    ap.add_argument("--gnomad-exomes", default=None)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--w-max", type=int, default=500)
    a = ap.parse_args()
    T0 = time.time()

    tiers = mv.read_panel(a.panel)
    log(f"[*] panel: JPT={len(tiers['JPT'])} EAS={len(tiers['EAS'])} ALL={len(tiers['ALL'])}")
    log("[*] 1000G pass: per-locus allele counts (biallelic SNPs)")
    A, st, col_idx = mv.pass1(a.vcf, tiers)
    pools, extra, af1k, eas1k = mv.build_pools(A)
    log(f"[*] 1000G biallelic SNPs={st['biallelic_snps']:,} ({st['pass1_seconds']} s)")
    key2idx = {f"{p}:{r}:{x}".encode(): i for i, (p, r, x) in enumerate(zip(A["pos"].tolist(), A["ref"], A["alt"]))}

    res = {"label": "REAL", "inputs": vars(a), "stats_1000G": st}
    log("[*] gnomAD genomes v2.1.1 chr22")
    G, g_found, g_pass, g_meta = parse_gnomad(a.gnomad_genomes, key2idx, ["AF", "AN", "AF_eas", "AN_eas", "AC_eas"])
    res["gnomad_genomes"] = g_meta
    log(f"    matched {g_meta['matched_1000G_biallelic_SNPs']:,} of {len(key2idx):,} ({g_meta['seconds']} s)")
    X = None
    if a.gnomad_exomes:
        log("[*] gnomAD exomes v2.1.1 chr22")
        X, x_found, x_pass, x_meta = parse_gnomad(a.gnomad_exomes, key2idx,
                                                 ["AF", "AN", "AF_eas", "AN_eas", "AF_eas_jpn", "AN_eas_jpn"])
        res["gnomad_exomes"] = x_meta
        log(f"    matched {x_meta['matched_1000G_biallelic_SNPs']:,} ({x_meta['seconds']} s)")

    # sample sizes of the external references (allele numbers at matched PASS sites)
    def an_summary(v, mask):
        v = v[mask & ~np.isnan(v)]
        return {"median": float(np.median(v)), "max": float(v.max())} if len(v) else {}
    res["allele_numbers"] = {"genomes_AN": an_summary(G["AN"], g_pass), "genomes_AN_eas": an_summary(G["AN_eas"], g_pass)}
    if X is not None:
        res["allele_numbers"].update({"exomes_AN_eas": an_summary(X["AN_eas"], x_pass),
                                      "exomes_AN_eas_jpn": an_summary(X["AN_eas_jpn"], x_pass)})

    # --- external "rare" flags (PASS and AN > 0 required) ---
    g_eas_ok = g_pass & (G["AN_eas"] > 0) & ~np.isnan(G["AF_eas"])
    g_glob_ok = g_pass & (G["AN"] > 0) & ~np.isnan(G["AF"])
    g_eas_rare = g_eas_ok & (minor(G["AF_eas"]) < 0.01)
    g_glob_rare = g_glob_ok & (minor(G["AF"]) < 0.01)

    # --- per tier / pool: coverage, correlation, status change ---
    jpt_af = A["ac_JPT"] / A["an_JPT"]
    per = {}
    for t in TIERS:
        per[t] = {}
        for name, key in FILTERS:
            idx = pools[t][key][0]
            r = {"pool": int(len(idx)),
                 "found_genomes_any": int(g_found[idx].sum()), "found_genomes_PASS": int(g_pass[idx].sum())}
            if X is not None:
                r["found_exomes_any"] = int(x_found[idx].sum())
            # status under external reference (genomes)
            for lab, ok, rare in (("gnomadG_AF_eas", g_eas_ok, g_eas_rare), ("gnomadG_AF", g_glob_ok, g_glob_rare)):
                r[f"status_{lab}"] = {"usable": int(ok[idx].sum()), "still_rare": int(rare[idx].sum()),
                                      "becomes_not_rare": int((ok & ~rare)[idx].sum()),
                                      "no_usable_reference": int((~ok)[idx].sum())}
            mac = pools[t][key][2]
            r["mac_by_gnomadG_status"] = {"PASS": mv.mac_hist(mac[g_pass[idx]]),
                                          "found_nonPASS": mv.mac_hist(mac[g_found[idx] & ~g_pass[idx]]),
                                          "not_found": mv.mac_hist(mac[~g_found[idx]])}
            r["corr_1000G_EAS_AF_vs_gnomadG_AF_eas"] = corr(eas1k[idx], np.where(g_eas_ok[idx], G["AF_eas"][idx], np.nan))
            r["corr_1000G_AF_vs_gnomadG_AF"] = corr(af1k[idx], np.where(g_glob_ok[idx], G["AF"][idx], np.nan))
            per[t][name] = r
    res["per_tier_pool"] = per

    # --- genome-wide (all matched biallelic SNPs) correlations ---
    gw = {"1000G_EAS_AF_vs_gnomadG_AF_eas": corr(eas1k, np.where(g_eas_ok, G["AF_eas"], np.nan)),
          "1000G_AF_vs_gnomadG_AF": corr(af1k, np.where(g_glob_ok, G["AF"], np.nan))}
    rare_eas = minor(eas1k) < 0.01
    gw["1000G_EAS_AF_vs_gnomadG_AF_eas_on_1000G_EAS_rare"] = corr(
        np.where(rare_eas, eas1k, np.nan), np.where(g_eas_ok, G["AF_eas"], np.nan))
    if X is not None:
        x_eas_ok = x_pass & (X["AN_eas"] > 0)
        x_jpn_ok = x_pass & (X["AN_eas_jpn"] > 0)
        gw["1000G_EAS_AF_vs_gnomadE_AF_eas"] = corr(eas1k, np.where(x_eas_ok, X["AF_eas"], np.nan))
        gw["1000G_JPT_inSample_AF_vs_gnomadE_AF_eas_jpn"] = corr(jpt_af, np.where(x_jpn_ok, X["AF_eas_jpn"], np.nan))
        gw["gnomadG_AF_eas_vs_gnomadE_AF_eas"] = corr(np.where(g_eas_ok, G["AF_eas"], np.nan),
                                                      np.where(x_eas_ok, X["AF_eas"], np.nan))
    res["correlations_all_matched"] = gw

    # --- external pools E1/E2 and identity vs A1/A2 ---
    ext_pools = {}
    ident = {}
    for t in TIERS:
        ac, an = A["ac_" + t], A["an_" + t]
        poly = (an > 0) & (ac > 0) & (ac < an)
        ext_pools[t] = {}
        for key, rare, refv in (("ext_eas", g_eas_rare, G["AF_eas"]), ("ext_glob", g_glob_rare, G["AF"])):
            idx = np.flatnonzero(poly & rare)
            car_alt = refv[idx] < 0.5
            mac = np.where(car_alt, ac[idx], an[idx] - ac[idx])
            keep = mac >= 1
            ext_pools[t][key] = (idx[keep], car_alt[keep], mac[keep])
        ident[t] = {}
        for (ek, ak) in (("ext_eas", "ref_eas"), ("ext_glob", "ref_glob"), ("ext_eas", "in_strict")):
            se, sa = set(ext_pools[t][ek][0].tolist()), set(pools[t][ak][0].tolist())
            ident[t][f"{ek}_vs_{ak}"] = {"n_ext": len(se), "n_1000G": len(sa), "intersection": len(se & sa),
                                         "ext_only": len(se - sa), "1000G_only": len(sa - se),
                                         "jaccard": round(len(se & sa) / max(1, len(se | sa)), 4)}
        ident[t]["mac_ext_eas_pool"] = mv.mac_hist(ext_pools[t]["ext_eas"][2])
        ident[t]["mac_ext_glob_pool"] = mv.mac_hist(ext_pools[t]["ext_glob"][2])
    for t in TIERS:
        log(f"    {t} MAC E1 pool: {ident[t]['mac_ext_eas_pool']}")
        log(f"    {t} MAC E2 pool: {ident[t]['mac_ext_glob_pool']}")
    res["external_pools_identity"] = ident

    # --- impact on |x_i|: panels from E1/E2 (same sampling scheme as WP1) ---
    import random
    panels = []
    for t in TIERS:
        for name, key in EXT_POOLS:
            idx, car_alt, mac = ext_pools[t][key]
            for L in a.L:
                for r in range(a.repeats):
                    rng = random.Random(f"{a.seed}-{key}-{L}-{r}")
                    sel = list(range(len(idx))) if len(idx) <= L else rng.sample(range(len(idx)), L)
                    sel = np.array(sorted(sel), dtype=np.int64)
                    panels.append({"tier": t, "filter": name, "key": key, "L": L, "repeat": r,
                                   "loci": idx[sel], "car_alt": car_alt[sel], "mac": mac[sel], "pool": int(len(idx))})
    log(f"[*] 1000G second pass: |x_i| for {len(panels)} external-reference panels")
    W, s2 = mv.pass2(a.vcf, A, panels, col_idx)
    rows = []
    for p, w in zip(panels, W):
        s = mv.summarise(w, a.w_max)
        rows.append({"tier": p["tier"], "filter": p["filter"], "L": p["L"], "repeat": p["repeat"],
                     "pool_size": p["pool"], "panel_size": int(len(p["loci"])), **s})
    res["impact_rows"] = rows
    # WP1 reference rows for side-by-side
    wp1 = {}
    for t in TIERS:
        for row in json.load(open(os.path.join("experiments/results/wp1_maf_REAL_2026-11-15",
                                               f"vcf_{t.lower()}_filter_measure.json")))["rows"]:
            wp1[(t, row["filter"], row["L"], row["repeat"])] = row
    res["stats_1000G"]["pass2_seconds"] = s2
    res["stats_1000G"]["total_seconds"] = round(time.time() - T0, 1)

    os.makedirs(a.outdir, exist_ok=True)
    jp = os.path.join(a.outdir, "maf_external_reference_REAL.json")
    json.dump(res, open(jp, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

    # console summary (transcript)
    log(f"[+] wrote {jp}")
    log(f"    AN (genomes) median={res['allele_numbers']['genomes_AN']}, AN_eas={res['allele_numbers']['genomes_AN_eas']}")
    for k, v in gw.items():
        log(f"    corr {k}: {v}")
    for t in TIERS:
        for name in ("A1_EAS_AF<0.01", "A2_globalAF<0.01"):
            r = per[t][name]
            sk = "status_gnomadG_AF_eas" if name.startswith("A1") else "status_gnomadG_AF"
            log(f"    {t} {name}: pool={r['pool']} found_any={r['found_genomes_any']} foundPASS={r['found_genomes_PASS']} {sk}={r[sk]}")
            for st_, h in r["mac_by_gnomadG_status"].items():
                log(f"        MAC | {st_}: " + ", ".join(f"{k}={v['n']} ({v['frac']})" for k, v in h.items()))
    for t in TIERS:
        for k, v in ident[t].items():
            if k.startswith("ext_"):
                log(f"    {t} {k}: {v}")
    log("    |x_i| repeat0 (external pool)  vs  WP1 repeat0 (A1 for E1, A2 for E2):")
    for t in TIERS:
        for name, key in EXT_POOLS:
            wname = "A1_EAS_AF<0.01" if key == "ext_eas" else "A2_globalAF<0.01"
            for L in a.L:
                rs = [x for x in rows if x["tier"] == t and x["filter"] == name and x["L"] == L]
                r0 = rs[0]
                emp = [x["empty"] for x in rs]
                w0 = wp1[(t, wname, L, 0)]
                log(f"    {t} {name} L={L}: pool={r0['pool_size']} median={r0['median']} max={r0['max']} "
                    f"empty={r0['empty']} ({min(emp)}-{max(emp)}) >wmax={max(x['gt_wmax'] for x in rs)} | "
                    f"WP1 {wname}: median={w0['median']} max={w0['max']} empty={w0['empty']}")
    log(f"[*] total {res['stats_1000G']['total_seconds']} s")


if __name__ == "__main__":
    main()
