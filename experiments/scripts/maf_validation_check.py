#!/usr/bin/env python3
"""
maf_validation_check.py
=======================
Validity checks for the MAF (< 1%) definitions used in WP1
(`vcf_jpt_filter_measure.py`, results in experiments/results/wp1_maf_REAL_2026-11-15/).
Project: Encrypted Similar-Patient Search for Rare Disease (PhD @avip, Okayama University).

READ-ONLY on the raw VCF: it never writes to data/raw/, never plants a signature and
never exports a carrier matrix. Plaintext only (no encryption, no scores).

The four WP1 filters are rebuilt exactly as in WP1 (biallelic SNP, polymorphic in the tier):
  A1  INFO/EAS_AF minor freq < 0.01 (carrier allele = EAS_AF minor allele)
  A2  INFO/AF     minor freq < 0.01 (carrier allele = AF minor allele)
  B   in-sample MAF < 0.01          (carrier allele = in-tier minor allele)
  C   in-sample MAF <= 0.02

Checks (one gzip pass for per-locus statistics, a second pass to rebuild panel weights):
  1. INFO vs recomputed: INFO/AC, INFO/AN, INFO/AF vs genotypes of all 2,504 samples;
     INFO/EAS_AF vs genotypes of the 504 EAS samples (tolerance = half a unit of the last
     printed decimal). Shows whether the "reference" frequencies come from the same samples.
  2. Pool identity: the actual locus sets (CHROM:POS:REF:ALT + record index) of A1 vs B,
     A2 vs B and A1 vs A2 per tier, with intersection / set differences and the reason
     for each difference.
  3. AF vs MAF: loci with AF > 0.5 (minor allele = REF) and how many pool loci use REF
     as the carrier allele; loci where the reference-defined minor allele differs from the
     in-tier minor allele.
  4. Resolution: minor/carrier allele count (MAC) distribution in each pool and in the WP1
     panels (same seeds as WP1: random.Random(f"{seed}-{key}-{L}-{r}").sample).
  5. Replication guard: rebuilt |x_i| summaries (min/median/mean/max/empty/>w_max) for all
     WP1 rows are compared with the WP1 JSON files; any mismatch is reported.

Usage (from repo root):
  python3 experiments/scripts/maf_validation_check.py \
      --vcf data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
      --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel \
      --wp1-dir experiments/results/wp1_maf_REAL_2026-11-15 \
      --outdir experiments/results/maf_validation_REAL_2026-11-24
"""
import argparse
import json
import os
import random
import statistics
import subprocess
import sys
import time

import numpy as np

TIERS = ["JPT", "EAS", "ALL"]
FILTERS = [("A1_EAS_AF<0.01", "ref_eas"), ("A2_globalAF<0.01", "ref_glob"),
           ("B_inSample_MAF<0.01", "in_strict"), ("C_inSample_MAF<=0.02", "in_loose")]
MAC_BINS = [(1, 1, "1"), (2, 2, "2"), (3, 4, "3-4"), (5, 10, "5-10"), (11, 50, "11-50"), (51, 10**9, ">50")]


def log(msg):
    print(msg, flush=True)


def read_panel(path):
    tiers = {t: [] for t in TIERS}
    with open(path) as fh:
        fh.readline()
        for line in fh:
            f = line.rstrip("\n").split("\t")
            if len(f) < 3 or not f[0]:
                continue
            tiers["ALL"].append(f[0])
            if f[1] == "JPT":
                tiers["JPT"].append(f[0])
            if f[2] == "EAS":
                tiers["EAS"].append(f[0])
    return tiers


def vcf_lines(path):
    """Decompress with an external gzip process (faster than the gzip module)."""
    p = subprocess.Popen(["gzip", "-dc", path], stdout=subprocess.PIPE, bufsize=1 << 22)
    for line in p.stdout:
        yield line
    p.wait()
    if p.returncode != 0:
        sys.exit(f"ERROR: gzip exit code {p.returncode}")


def info_get(info, key):
    for item in info.split(";"):
        if item.startswith(key + "="):
            return item[len(key) + 1:].split(",")[0]
    return None


def decimals(s):
    if "e" in s.lower():
        mant, exp = s.lower().split("e")
        d = len(mant.split(".")[1]) if "." in mant else 0
        return max(0, d - int(exp))
    return len(s.split(".")[1]) if "." in s else 0


def dosage(gt_blob, n):
    """ALT dosage (0/1/2) per sample from the raw GT block. Returns (dos, n_nonstandard)."""
    if len(gt_blob) == 4 * n:
        arr = np.frombuffer(gt_blob, dtype=np.uint8).reshape(n, 4)
        a, b = arr[:, 0], arr[:, 2]
        ok = ((a == 48) | (a == 49)) & ((b == 48) | (b == 49))
        if ok.all():
            return (a == 49).astype(np.int8) + (b == 49).astype(np.int8), 0
    # slow path: anything that is not a clean "a|b" diploid call
    gts = gt_blob.decode().rstrip("\n").split("\t")
    dos = np.zeros(n, dtype=np.int8)
    bad = 0
    for i, g in enumerate(gts):
        g = g.split(":", 1)[0]
        if len(g) == 3 and g[0] in "01" and g[2] in "01":
            dos[i] = (g[0] == "1") + (g[2] == "1")
        else:
            bad += 1
            dos[i] = -1
    return dos, bad


def pass1(vcf, tiers):
    """Per-locus statistics for every biallelic SNP."""
    t0 = time.time()
    col_idx = None
    recs = []           # (record_index, pos, ref, alt)
    info_ac, info_an, info_af_s, info_eas_s = [], [], [], []
    ac = {t: [] for t in TIERS}
    an = {t: [] for t in TIERS}
    n_records = 0
    nonstandard_calls = 0
    nonstandard_sites = 0
    for line in vcf_lines(vcf):
        if line.startswith(b"##"):
            continue
        if line.startswith(b"#CHROM"):
            cols = line.decode().rstrip("\n").split("\t")
            name2col = {s: i - 9 for i, s in enumerate(cols) if i >= 9}
            n = len(cols) - 9
            for t in TIERS:
                miss = [s for s in tiers[t] if s not in name2col]
                if miss:
                    sys.exit(f"ERROR: {len(miss)} {t} panel samples not in VCF header")
            M = np.zeros((n, 3), dtype=np.float64)
            for k, t in enumerate(TIERS):
                M[[name2col[s] for s in tiers[t]], k] = 1.0
            col_idx = {t: np.array([name2col[s] for s in tiers[t]]) for t in TIERS}
            continue
        n_records += 1
        f = line.split(b"\t", 9)
        ref, alt = f[3], f[4]
        if len(ref) != 1 or len(alt) != 1 or alt == b"." or b"," in alt:
            continue
        dos, bad = dosage(f[9], n)
        info = f[7].decode()
        recs.append((n_records - 1, int(f[1]), ref.decode(), alt.decode()))
        iac, ian = info_get(info, "AC"), info_get(info, "AN")
        info_ac.append(int(iac) if iac is not None else -1)
        info_an.append(int(ian) if ian is not None else -1)
        info_af_s.append(info_get(info, "AF"))
        info_eas_s.append(info_get(info, "EAS_AF"))
        if bad:
            nonstandard_calls += bad
            nonstandard_sites += 1
            valid = (dos >= 0).astype(np.float64)
            d = np.where(dos >= 0, dos, 0).astype(np.float64)
            s_ac = d @ M
            s_an = 2.0 * (valid @ M)
        else:
            s_ac = dos.astype(np.float64) @ M
            s_an = 2.0 * M.sum(axis=0)
        for k, t in enumerate(TIERS):
            ac[t].append(int(s_ac[k]))
            an[t].append(int(s_an[k]))
        if len(recs) % 200000 == 0:
            log(f"    pass1: {len(recs):,} biallelic SNPs, {time.time() - t0:,.0f} s")
    st = {"records": n_records, "biallelic_snps": len(recs), "n_samples_vcf": n,
          "nonstandard_calls": nonstandard_calls, "nonstandard_sites": nonstandard_sites,
          "pass1_seconds": round(time.time() - t0, 1)}
    arrays = {
        "rec": np.array([r[0] for r in recs], dtype=np.int64),
        "pos": np.array([r[1] for r in recs], dtype=np.int64),
        "ref": [r[2] for r in recs], "alt": [r[3] for r in recs],
        "info_ac": np.array(info_ac), "info_an": np.array(info_an),
        "info_af_s": info_af_s, "info_eas_s": info_eas_s,
    }
    for t in TIERS:
        arrays["ac_" + t] = np.array(ac[t], dtype=np.int64)
        arrays["an_" + t] = np.array(an[t], dtype=np.int64)
    return arrays, st, col_idx


def to_float(lst):
    return np.array([float(s) if s is not None else np.nan for s in lst])


def check_info(A):
    """Check 1: INFO fields vs recomputed values."""
    out = {}
    ac_all, an_all = A["ac_ALL"], A["an_ALL"]
    out["INFO_AC_vs_recomputed_ALL"] = {
        "loci": int(len(ac_all)), "exact_match": int((A["info_ac"] == ac_all).sum()),
        "mismatch": int((A["info_ac"] != ac_all).sum()), "max_abs_diff": int(np.abs(A["info_ac"] - ac_all).max())}
    out["INFO_AN_vs_recomputed_ALL"] = {
        "exact_match": int((A["info_an"] == an_all).sum()), "mismatch": int((A["info_an"] != an_all).sum())}
    for tag, key, tier in (("AF", "info_af_s", "ALL"), ("EAS_AF", "info_eas_s", "EAS")):
        s = A[key]
        val = to_float(s)
        present = ~np.isnan(val)
        rec = A["ac_" + tier] / A["an_" + tier]
        tol = np.array([0.5 * 10 ** (-decimals(x)) if x is not None else np.nan for x in s])
        diff = np.abs(val - rec)
        beyond = present & (diff > tol + 1e-12)
        dec = [decimals(x) for x in s if x is not None]
        idx_bad = np.flatnonzero(beyond)[:10]
        out[f"INFO_{tag}_vs_recomputed_{tier}"] = {
            "loci_with_tag": int(present.sum()), "loci_missing_tag": int((~present).sum()),
            "max_abs_diff": float(np.nanmax(diff)),
            "beyond_rounding_tolerance": int(beyond.sum()),
            "printed_decimals_min_max": [int(min(dec)), int(max(dec))],
            "examples_beyond": [f"{A['pos'][i]}:{A['ref'][i]}:{A['alt'][i]} INFO={s[i]} recomputed={rec[i]:.6f}"
                                for i in idx_bad],
        }
        # does the INFO value cross the 0.01 decision boundary vs the recomputed value?
        info_rare = present & (np.minimum(val, 1 - val) < 0.01)
        rec_rare = np.minimum(rec, 1 - rec) < 0.01
        out[f"INFO_{tag}_vs_recomputed_{tier}"]["rare_decision_disagreements"] = int((present & (info_rare != rec_rare)).sum())
    return out


def build_pools(A):
    """Exact re-implementation of WP1 pools. Returns pools[tier][key] = (indices, carrier_is_alt, mac)."""
    af = to_float(A["info_af_s"])
    eas = to_float(A["info_eas_s"])
    pools = {}
    extra = {}
    for t in TIERS:
        ac, an = A["ac_" + t], A["an_" + t]
        poly = (an > 0) & (ac > 0) & (ac < an)
        alt_minor_in = ac <= an - ac
        mac_in = np.minimum(ac, an - ac)
        maf_in = np.where(an > 0, mac_in / np.maximum(an, 1), 1.0)
        P = {}
        for key, sel in (("in_strict", poly & (maf_in < 0.01)), ("in_loose", poly & (maf_in <= 0.02))):
            idx = np.flatnonzero(sel)
            P[key] = (idx, alt_minor_in[idx], mac_in[idx])
        for key, refv in (("ref_eas", eas), ("ref_glob", af)):
            ok = ~np.isnan(refv)
            sel = poly & ok & (np.minimum(refv, 1 - refv) < 0.01)
            idx = np.flatnonzero(sel)
            car_alt = refv[idx] < 0.5
            mac = np.where(car_alt, ac[idx], an[idx] - ac[idx])
            P[key] = (idx, car_alt, mac)
        pools[t] = P
        extra[t] = {"polymorphic": int(poly.sum())}
    return pools, extra, af, eas


def compare_sets(A, pools, af, eas):
    """Check 2: locus-level identity of pools."""
    out = {}
    for t in TIERS:
        P = pools[t]
        ac, an = A["ac_" + t], A["an_" + t]
        maf_in = np.minimum(ac, an - ac) / an
        res = {}
        for a_key, b_key in (("ref_eas", "in_strict"), ("ref_glob", "in_strict"), ("ref_eas", "ref_glob")):
            sa, sb = set(P[a_key][0].tolist()), set(P[b_key][0].tolist())
            a_only = sorted(sa - sb)
            b_only = sorted(sb - sa)
            r = {"n_a": len(sa), "n_b": len(sb), "intersection": len(sa & sb),
                 "a_minus_b": len(a_only), "b_minus_a": len(b_only), "identical_sets": sa == sb}
            if b_key == "in_strict":
                refv = eas if a_key == "ref_eas" else af
                # why do they differ? classify by in-tier MAF / reference MAF
                r["a_minus_b_inTier_MAF_ge_0.01"] = int(sum(1 for i in a_only if maf_in[i] >= 0.01))
                r["b_minus_a_ref_MAF_ge_0.01"] = int(sum(1 for i in b_only if min(refv[i], 1 - refv[i]) >= 0.01))
                r["a_minus_b_examples"] = [f"{A['pos'][i]}:{A['ref'][i]}:{A['alt'][i]} inTierMAF={maf_in[i]:.4f} ref={refv[i]}"
                                           for i in a_only[:5]]
                r["b_minus_a_examples"] = [f"{A['pos'][i]}:{A['ref'][i]}:{A['alt'][i]} inTierMAF={maf_in[i]:.4f} ref={refv[i]}"
                                           for i in b_only[:5]]
            res[f"{a_key}_vs_{b_key}"] = r
        out[t] = res
    # duplicate keys (same POS:REF:ALT on two records) - sanity
    keys = [f"{p}:{r}:{a}" for p, r, a in zip(A["pos"].tolist(), A["ref"], A["alt"])]
    out["duplicate_POS_REF_ALT_keys_among_biallelic_SNPs"] = len(keys) - len(set(keys))
    return out


def check_minor(A, pools, af, eas):
    """Check 3: AF > 0.5 and carrier allele = REF."""
    out = {"biallelic_SNPs_INFO_AF_gt_0.5": int(np.nansum(af > 0.5)),
           "biallelic_SNPs_INFO_AF_eq_0.5": int(np.nansum(af == 0.5)),
           "biallelic_SNPs_INFO_EAS_AF_gt_0.5": int(np.nansum(eas > 0.5)),
           "biallelic_SNPs_INFO_EAS_AF_eq_0.5": int(np.nansum(eas == 0.5))}
    for t in TIERS:
        ac, an = A["ac_" + t], A["an_" + t]
        r = {}
        for name, key in FILTERS:
            idx, car_alt, mac = pools[t][key]
            alt_minor_in = ac[idx] <= an[idx] - ac[idx]
            r[name] = {"pool": int(len(idx)), "carrier_allele_REF": int((~car_alt).sum()),
                       "carrier_allele_ALT": int(car_alt.sum()),
                       "carrier_allele_is_not_inTier_minor": int((car_alt != alt_minor_in).sum())}
        out[t] = r
    return out


def mac_hist(mac):
    mac = np.asarray(mac)
    n = len(mac)
    h = {}
    for lo, hi, lab in MAC_BINS:
        c = int(((mac >= lo) & (mac <= hi)).sum())
        h[lab] = {"n": c, "frac": round(c / n, 4) if n else None}
    return h


def wp1_panels(pools, Ls, seed, repeats):
    """Same sampling as WP1: random.Random(f"{seed}-{key}-{L}-{r}").sample(pool, L)."""
    panels = []
    for t in TIERS:
        for name, key in FILTERS:
            idx, car_alt, mac = pools[t][key]
            for L in Ls:
                for r in range(repeats):
                    rng = random.Random(f"{seed}-{key}-{L}-{r}")
                    if len(idx) <= L:
                        sel = list(range(len(idx)))
                    else:
                        sel = rng.sample(range(len(idx)), L)   # identical index choice to rng.sample(pool, L)
                    sel = np.array(sorted(sel), dtype=np.int64)
                    panels.append({"tier": t, "filter": name, "key": key, "L": L, "repeat": r,
                                   "loci": idx[sel], "car_alt": car_alt[sel], "mac": mac[sel]})
    return panels


def pass2(vcf, A, panels, col_idx):
    """Re-read the VCF and accumulate |x_i| for every WP1 panel."""
    t0 = time.time()
    rec_to_bi = {int(r): i for i, r in enumerate(A["rec"].tolist())}
    member = {}
    for p_id, p in enumerate(panels):
        for loc, ca in zip(p["loci"].tolist(), p["car_alt"].tolist()):
            member.setdefault(loc, []).append((p_id, bool(ca)))
    W = [np.zeros(len(col_idx[p["tier"]]), dtype=np.int64) for p in panels]
    n = None
    rec_i = -1
    for line in vcf_lines(vcf):
        if line.startswith(b"##"):
            continue
        if line.startswith(b"#CHROM"):
            n = len(line.split(b"\t")) - 9
            continue
        rec_i += 1
        bi = rec_to_bi.get(rec_i)
        if bi is None or bi not in member:
            continue
        f = line.split(b"\t", 9)
        dos, _ = dosage(f[9], n)
        for p_id, ca in member[bi]:
            d = dos[col_idx[panels[p_id]["tier"]]]
            W[p_id] += (d >= 1) if ca else ((d >= 0) & (d <= 1))
    return W, round(time.time() - t0, 1)


def summarise(w, w_max):
    w = w.tolist()
    return {"min": min(w), "median": statistics.median(w), "mean": round(statistics.fmean(w), 2),
            "max": max(w), "empty": sum(1 for x in w if x == 0), "gt_wmax": sum(1 for x in w if x > w_max)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vcf", required=True)
    ap.add_argument("--panel", required=True)
    ap.add_argument("--wp1-dir", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--w-max", type=int, default=500)
    a = ap.parse_args()
    T0 = time.time()

    tiers = read_panel(a.panel)
    log(f"[*] panel: JPT={len(tiers['JPT'])} EAS={len(tiers['EAS'])} ALL={len(tiers['ALL'])}")
    log("[*] pass 1: per-locus allele counts for all biallelic SNPs (3 tiers at once)")
    A, st, col_idx = pass1(a.vcf, tiers)
    log(f"[*] records={st['records']:,} biallelic_SNPs={st['biallelic_snps']:,} "
        f"nonstandard_calls={st['nonstandard_calls']} pass1={st['pass1_seconds']} s")

    res = {"label": "REAL", "inputs": {"vcf": a.vcf, "panel": a.panel, "wp1_dir": a.wp1_dir,
                                        "seed": a.seed, "repeats": a.repeats, "L": a.L, "w_max": a.w_max},
           "stats": st}
    res["check1_info_vs_recomputed"] = check_info(A)
    pools, extra, af, eas = build_pools(A)
    res["polymorphic_per_tier"] = {t: extra[t]["polymorphic"] for t in TIERS}
    res["pool_sizes"] = {t: {name: int(len(pools[t][key][0])) for name, key in FILTERS} for t in TIERS}
    res["check2_pool_identity"] = compare_sets(A, pools, af, eas)
    res["check3_af_vs_maf"] = check_minor(A, pools, af, eas)

    panels = wp1_panels(pools, a.L, a.seed, a.repeats)
    c4 = {}
    for t in TIERS:
        c4[t] = {}
        for name, key in FILTERS:
            c4[t][name] = {"pool": mac_hist(pools[t][key][2])}
            for L in a.L:
                ps = [p for p in panels if p["tier"] == t and p["filter"] == name and p["L"] == L]
                c4[t][name][f"panel_L{L}_repeat0"] = mac_hist(ps[0]["mac"])
                c4[t][name][f"panel_L{L}_all_repeats"] = mac_hist(np.concatenate([p["mac"] for p in ps]))
    res["check4_mac_distribution"] = c4

    log(f"[*] pass 2: rebuild |x_i| for {len(panels)} WP1 panels")
    W, s2 = pass2(a.vcf, A, panels, col_idx)
    res["stats"]["pass2_seconds"] = s2
    # replication guard vs WP1 JSON
    wp1 = {}
    for t in TIERS:
        path = os.path.join(a.wp1_dir, f"vcf_{t.lower()}_filter_measure.json")
        for row in json.load(open(path))["rows"]:
            wp1[(t, row["filter"], row["L"], row["repeat"])] = row
    fields = ["pool_size", "min", "median", "mean", "max", "empty", "gt_wmax"]
    mism = []
    for p, w in zip(panels, W):
        s = summarise(w, a.w_max)
        s["pool_size"] = int(len(pools[p["tier"]][p["key"]][0]))
        ref = wp1.get((p["tier"], p["filter"], p["L"], p["repeat"]))
        if ref is None:
            mism.append({"panel": [p["tier"], p["filter"], p["L"], p["repeat"]], "reason": "missing in WP1"})
            continue
        bad = {k: [s[k], ref[k]] for k in fields if float(s[k]) != float(ref[k])}
        if bad:
            mism.append({"panel": [p["tier"], p["filter"], p["L"], p["repeat"]], "diff_rebuilt_vs_wp1": bad})
    res["check5_replication_vs_wp1"] = {"rows_compared": len(panels), "rows_mismatch": len(mism),
                                        "fields": fields, "mismatches": mism[:20]}
    res["stats"]["total_seconds"] = round(time.time() - T0, 1)

    os.makedirs(a.outdir, exist_ok=True)
    jpath = os.path.join(a.outdir, "maf_validation_REAL.json")
    with open(jpath, "w") as fh:
        json.dump(res, fh, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    log(f"[*] replication vs WP1: {len(panels) - len(mism)}/{len(panels)} rows identical")
    log(f"[*] total {res['stats']['total_seconds']} s")
    log("[+] wrote " + jpath)
    # compact console summary for the transcript
    c1 = res["check1_info_vs_recomputed"]
    log(f"    INFO/AC vs recomputed ALL: mismatch={c1['INFO_AC_vs_recomputed_ALL']['mismatch']}")
    for k in ("INFO_AF_vs_recomputed_ALL", "INFO_EAS_AF_vs_recomputed_EAS"):
        log(f"    {k}: max|diff|={c1[k]['max_abs_diff']:.2e} beyond_rounding={c1[k]['beyond_rounding_tolerance']} "
            f"rare_decision_disagreements={c1[k]['rare_decision_disagreements']}")
    for t in TIERS:
        for k, r in res["check2_pool_identity"][t].items():
            log(f"    {t} {k}: |A|={r['n_a']} |B|={r['n_b']} |A&B|={r['intersection']} "
                f"A-B={r['a_minus_b']} B-A={r['b_minus_a']} identical={r['identical_sets']}")


if __name__ == "__main__":
    main()
