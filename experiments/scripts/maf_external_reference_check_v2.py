#!/usr/bin/env python3
"""
maf_external_reference_check_v2.py
==================================
Version 2 of the external-reference check for the WP1 MAF (< 1%) definitions (brief MAF2, 2026-11-25).
Project: Encrypted Similar-Patient Search for Rare Disease (PhD @avip, Okayama University).
v1 (`maf_external_reference_check.py`) is NOT modified; its results stay in
experiments/results/maf_external_reference_REAL_2026-11-24/.

READ-ONLY on all raw data. Plaintext only; no planting, no carrier export. Python + numpy only.

Changes vs v1 (review_maf_external_reference_v1_2026-11-24.md, KRITIS 1, PENTING 1-5; review_PR2_v4 REV5):
  1. Hard checks (exit code 2 on failure):
       - every 1000G record and every gnomAD record has CHROM == "22";
       - header ##contig ID=22 has length 51,304,566 (GRCh37 chr22; GRCh38 chr22 is 50,818,468) and
         assembly b37 / gnomAD_GRCh37; the 1000G ##reference names hs37d5 (GRCh37 + decoy).
  2. Match key = (CHROM, POS, REF, ALT), single-base A/C/G/T REF and ALT on both sides.
     Duplicates are counted on both sides and handled explicitly:
       - 1000G key on >1 biallelic SNP record -> every copy gets status `ambiguous_duplicate_1000G` (not matched);
       - gnomAD key on >1 record of one file -> that locus gets status `ambiguous_duplicate_gnomAD` (not used).
     Also counted: gnomAD multi-ALT records (skipped), non-ACGT alleles, unsorted POS, AF outside [0,1],
     AC/AN vs AF inconsistency.
  3. Status per 1000G locus, per gnomAD file (genomes G, exomes X) and per reference frequency (eas = AF_eas/AN_eas,
     glob = AF/AN):
       usable_PASS              exactly one record, FILTER == PASS, AN > 0, AF present and in [0,1]
       found_nonPASS            exactly one record, FILTER != PASS
       found_AN0_or_missing_AF  exactly one record, PASS, but AN missing/0 or AF missing/invalid
       not_found                no record with the same key
       ambiguous_duplicate_*    see 2.
     external_unknown = every status except usable_PASS (Q14 decision: such loci STAY in the baseline, labelled).
     Combined genomes+exomes rule (reported as counts only; pools/panels use genomes, as v1):
       usable if G usable; else usable if X usable (source = exomes); else the G status if G has a record;
       else the X status if X has a record; else not_found.
  4. Paired analysis on usable loci (genomes): signed MAF difference gnomAD - 1000G (both folded, and ALT AF with a
     fixed orientation), per tier (loci polymorphic in the tier), all loci and the window 1000G MAF in [0.005, 0.02];
     calibration table by 1000G MAF bin; rough two-proportion z on ALT AF; AN bins.
     1000G frequencies for differences = recomputed from genotypes (ac/an of EAS or ALL; identical to INFO/AC,
     validation 2026-11-24); the "rare" decision in cross-tables = INFO/EAS_AF or INFO/AF folded < 0.01 (pool rule).
  5. Two-direction cross-table per tier: 1000G rare yes/no x gnomAD {rare, not rare, external_unknown}.
  6. Panels (rule identical to WP1/v1: random sample of L loci from the pool, random.Random(f"{seed}-{key}-{L}-{r}"),
     5 repeats; this is NOT the final G-b panel rule) for JPT/EAS/ALL x A1/A2 x L in {4096, 8192}:
       baseline   = WP1 panel from pool A1/A2 (external_unknown loci kept, labelled)  -> replication guard vs WP1 JSON
       drop       = the same baseline panel minus its external_unknown loci (paired, same orientation, L' < L)
       pass_only  = new random panel of L loci from the pool restricted to usable_PASS (key suffix "_usable")
     Carrier allele = 1000G reference minor allele (as A1/A2), in all three variants.

Usage (from repo root):
  python3 -I experiments/scripts/maf_external_reference_check_v2.py \
     --vcf data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
     --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel \
     --gnomad-genomes data/raw/gnomad_v2.1.1_2026-11-24/gnomad.genomes.r2.1.1.sites.22.vcf.bgz \
     --gnomad-exomes  data/raw/gnomad_v2.1.1_2026-11-24/gnomad.exomes.r2.1.1.sites.22.vcf.bgz \
     --wp1-dir experiments/results/wp1_maf_REAL_2026-11-15 \
     --v1-json experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL.json \
     --outdir experiments/results/maf_external_reference_v2_REAL_2026-11-25
"""
import argparse
import json
import os
import random
import re
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import maf_validation_check as mv  # noqa: E402  (read-only reuse; that file is not modified)

TIERS = mv.TIERS
FILTERS = mv.FILTERS
CHROM = b"22"
GRCH37_CHR22_LEN = 51304566
ACGT = {b"A", b"C", b"G", b"T"}
ST = ["usable_PASS", "found_nonPASS", "found_AN0_or_missing_AF", "not_found",
      "ambiguous_duplicate_gnomAD", "ambiguous_duplicate_1000G"]
S_USE, S_NONPASS, S_AN0, S_NF, S_DUPG, S_DUP1 = range(6)
REFS = {"eas": ("AF_eas", "AN_eas", "AC_eas"), "glob": ("AF", "AN", "AC")}
POOL_REF = {"ref_eas": "eas", "ref_glob": "glob", "in_strict": None, "in_loose": None}
# 1000G folded MAF bins (the rare cut-off is "< 0.01", so [0.005, 0.01) / [0.01, 0.02] split exactly there)
MAF_BINS = [("(0, 0.001]", lambda m: (m > 0) & (m <= 0.001)),
            ("(0.001, 0.0025]", lambda m: (m > 0.001) & (m <= 0.0025)),
            ("(0.0025, 0.005)", lambda m: (m > 0.0025) & (m < 0.005)),
            ("[0.005, 0.01)", lambda m: (m >= 0.005) & (m < 0.01)),
            ("[0.01, 0.02]", lambda m: (m >= 0.01) & (m <= 0.02)),
            ("(0.02, 0.05]", lambda m: (m > 0.02) & (m <= 0.05)),
            ("(0.05, 0.5]", lambda m: (m > 0.05) & (m <= 0.5))]
WINDOW = (0.005, 0.02)


def log(m):
    print(m, flush=True)


def fail(m):
    print("FATAL: " + m, flush=True)
    sys.exit(2)


def check_header(lines, source, want_assembly):
    """Validate ##contig for 22 (length + assembly) and, for 1000G, ##reference."""
    contig = [l for l in lines if l.startswith(b"##contig=<ID=22,")]
    if len(contig) != 1:
        fail(f"{source}: expected exactly one ##contig=<ID=22,...> line, found {len(contig)}")
    c = contig[0].decode()
    m_len = re.search(r"length=(\d+)", c)
    m_asm = re.search(r"assembly=([^,>]+)", c)
    if not m_len or int(m_len.group(1)) != GRCH37_CHR22_LEN:
        fail(f"{source}: contig 22 length is not GRCh37 ({GRCH37_CHR22_LEN}): {c.strip()}")
    if not m_asm or m_asm.group(1) not in want_assembly:
        fail(f"{source}: contig 22 assembly not in {want_assembly}: {c.strip()}")
    out = {"contig_22": c.strip(), "length_ok": True, "assembly": m_asm.group(1)}
    ref = [l.decode().strip() for l in lines if l.startswith(b"##reference=")]
    out["reference_line"] = ref[0] if ref else None
    return out


def pass1_v2(vcf, tiers):
    """mv.pass1 logic (same selection: single-char REF/ALT, no ',' or '.') + CHROM / header / alphabet checks."""
    t0 = time.time()
    hdr = []
    col_idx = None
    recs = []
    info_ac, info_an, info_af_s, info_eas_s = [], [], [], []
    ac = {t: [] for t in TIERS}
    an = {t: [] for t in TIERS}
    n_records = 0
    bad_chrom = 0
    non_acgt = 0
    for line in mv.vcf_lines(vcf):
        if line.startswith(b"##"):
            hdr.append(line)
            continue
        if line.startswith(b"#CHROM"):
            h = check_header(hdr, "1000G", {"b37", "GRCh37"})
            refl = h["reference_line"] or ""
            if "hs37d5" not in refl and "GRCh37" not in refl and "human_g1k_v37" not in refl:
                fail(f"1000G: ##reference does not name a GRCh37 assembly: {refl}")
            cols = line.decode().rstrip("\n").split("\t")
            name2col = {s: i - 9 for i, s in enumerate(cols) if i >= 9}
            n = len(cols) - 9
            for t in TIERS:
                miss = [s for s in tiers[t] if s not in name2col]
                if miss:
                    fail(f"{len(miss)} {t} panel samples not in VCF header")
            M = np.zeros((n, 3), dtype=np.float64)
            for k, t in enumerate(TIERS):
                M[[name2col[s] for s in tiers[t]], k] = 1.0
            col_idx = {t: np.array([name2col[s] for s in tiers[t]]) for t in TIERS}
            continue
        n_records += 1
        f = line.split(b"\t", 9)
        if f[0] != CHROM:
            bad_chrom += 1
            continue
        ref, alt = f[3], f[4]
        if len(ref) != 1 or len(alt) != 1 or alt == b"." or b"," in alt:
            continue
        if ref not in ACGT or alt not in ACGT:
            non_acgt += 1
        dos, bad = mv.dosage(f[9], n)
        info = f[7].decode()
        recs.append((n_records - 1, int(f[1]), ref.decode(), alt.decode()))
        iac, ian = mv.info_get(info, "AC"), mv.info_get(info, "AN")
        info_ac.append(int(iac) if iac is not None else -1)
        info_an.append(int(ian) if ian is not None else -1)
        info_af_s.append(mv.info_get(info, "AF"))
        info_eas_s.append(mv.info_get(info, "EAS_AF"))
        if bad:
            valid = (dos >= 0).astype(np.float64)
            d = np.where(dos >= 0, dos, 0).astype(np.float64)
            s_ac, s_an = d @ M, 2.0 * (valid @ M)
        else:
            s_ac, s_an = dos.astype(np.float64) @ M, 2.0 * M.sum(axis=0)
        for k, t in enumerate(TIERS):
            ac[t].append(int(s_ac[k]))
            an[t].append(int(s_an[k]))
        if len(recs) % 250000 == 0:
            log(f"    1000G pass1: {len(recs):,} biallelic SNPs, {time.time() - t0:,.0f} s")
    if bad_chrom:
        fail(f"1000G: {bad_chrom} records with CHROM != 22")
    st = {"records": n_records, "biallelic_snps": len(recs), "records_chrom_not_22": bad_chrom,
          "biallelic_snps_non_ACGT": non_acgt, "header": h, "pass1_seconds": round(time.time() - t0, 1)}
    A = {"rec": np.array([r[0] for r in recs], dtype=np.int64), "pos": np.array([r[1] for r in recs], dtype=np.int64),
         "ref": [r[2] for r in recs], "alt": [r[3] for r in recs],
         "info_ac": np.array(info_ac), "info_an": np.array(info_an), "info_af_s": info_af_s, "info_eas_s": info_eas_s}
    for t in TIERS:
        A["ac_" + t] = np.array(ac[t], dtype=np.int64)
        A["an_" + t] = np.array(an[t], dtype=np.int64)
    return A, st, col_idx


def parse_gnomad(path, source, key2idx, n):
    """Per 1000G locus: record count, PASS flag and AF/AN/AC (global + eas) of the (single) matching record."""
    t0 = time.time()
    fields = ["AF", "AN", "AC", "AF_eas", "AN_eas", "AC_eas"]
    rx = {f: re.compile(rb"(?:^|;)" + re.escape(f.encode()) + rb"=([^;]+)") for f in fields}
    val = {f: np.full(n, np.nan) for f in fields}
    count = np.zeros(n, dtype=np.int32)
    is_pass = np.zeros(n, dtype=bool)
    hdr = []
    c = {"records": 0, "chrom_not_22": 0, "multi_alt_records_skipped": 0, "non_snp_records": 0,
         "snp_non_ACGT": 0, "biallelic_snp_records": 0, "duplicate_keys_in_file_biallelic_snp": 0,
         "unsorted_pos_steps": 0, "matched_records": 0, "AF_outside_0_1": 0, "AC_AN_vs_AF_inconsistent": 0}
    last_pos, pos_keys = -1, set()
    for line in mv.vcf_lines(path):
        if line.startswith(b"##"):
            hdr.append(line)
            continue
        if line.startswith(b"#CHROM"):
            h = check_header(hdr, source, {"gnomAD_GRCh37", "GRCh37", "b37"})
            continue
        c["records"] += 1
        p = line.split(b"\t", 8)
        if p[0] != CHROM:
            c["chrom_not_22"] += 1
            continue
        ref, alt = p[3], p[4]
        if b"," in alt:
            c["multi_alt_records_skipped"] += 1
            continue
        if len(ref) != 1 or len(alt) != 1:
            c["non_snp_records"] += 1
            continue
        if ref not in ACGT or alt not in ACGT:
            c["snp_non_ACGT"] += 1
            continue
        c["biallelic_snp_records"] += 1
        pos = int(p[1])
        if pos != last_pos:
            if pos < last_pos:
                c["unsorted_pos_steps"] += 1
            last_pos, pos_keys = pos, set()
        k3 = ref + b":" + alt
        if k3 in pos_keys:
            c["duplicate_keys_in_file_biallelic_snp"] += 1
        pos_keys.add(k3)
        i = key2idx.get(p[1] + b":" + k3)
        if i is None:
            continue
        c["matched_records"] += 1
        count[i] += 1
        if count[i] > 1:
            continue  # flagged as ambiguous_duplicate_gnomAD by status(); first record's values are not used
        is_pass[i] = p[6] == b"PASS"
        info = p[7]
        for f in fields:
            m = rx[f].search(info)
            if m:
                try:
                    val[f][i] = float(m.group(1).split(b",")[0])
                except ValueError:
                    pass
        for af_k, an_k, ac_k in (("AF", "AN", "AC"), ("AF_eas", "AN_eas", "AC_eas")):
            af, an_, ac_ = val[af_k][i], val[an_k][i], val[ac_k][i]
            if not np.isnan(af) and (af < 0 or af > 1):
                c["AF_outside_0_1"] += 1
            if not np.isnan(af) and not np.isnan(an_) and not np.isnan(ac_) and an_ > 0:
                if abs(ac_ / an_ - af) > 1e-5 + 1e-3 * af:
                    c["AC_AN_vs_AF_inconsistent"] += 1
        if c["records"] % 1000000 == 0:
            log(f"    {source}: {c['records']:,} records, {c['matched_records']:,} matched, {time.time() - t0:,.0f} s")
    if c["chrom_not_22"]:
        fail(f"{source}: {c['chrom_not_22']} records with CHROM != 22")
    c["header"] = h
    c["matched_1000G_loci"] = int((count >= 1).sum())
    c["1000G_loci_with_gt1_record"] = int((count > 1).sum())
    c["seconds"] = round(time.time() - t0, 1)
    return {"val": val, "count": count, "pass": is_pass, "meta": c}


def status(g, ref, dup1):
    """Status code per locus for one gnomAD file and one reference frequency (eas/glob)."""
    af_k, an_k, _ = REFS[ref]
    af, an_ = g["val"][af_k], g["val"][an_k]
    cnt, ps = g["count"], g["pass"]
    s = np.full(len(cnt), S_NF, dtype=np.int8)
    one = cnt == 1
    s[one & ~ps] = S_NONPASS
    good = one & ps & ~np.isnan(af) & (af >= 0) & (af <= 1) & ~np.isnan(an_) & (an_ > 0)
    s[one & ps & ~good] = S_AN0
    s[good] = S_USE
    s[cnt > 1] = S_DUPG
    s[dup1] = S_DUP1
    return s


def combine(sg, sx):
    s = sg.copy()
    from_x = (sg != S_USE) & (sx == S_USE)
    s[from_x] = S_USE
    nf_g = (sg == S_NF) & (sx != S_NF) & ~from_x
    s[nf_g] = sx[nf_g]
    return s, from_x


def status_counts(s, idx):
    v = s[idx]
    n = len(idx)
    out = {ST[k]: int((v == k).sum()) for k in range(len(ST))}
    out["external_unknown"] = int(n - out["usable_PASS"])
    out["n"] = n
    out["frac"] = {k: (round(out[k] / n, 4) if n else None) for k in ST + ["external_unknown"]}
    return out


def minor(v):
    return np.minimum(v, 1 - v)


def qstats(d):
    d = d[~np.isnan(d)]
    if len(d) == 0:
        return {"n": 0}
    q = np.quantile(d, [0.05, 0.25, 0.5, 0.75, 0.95])
    return {"n": int(len(d)), "mean": float(d.mean()), "q05": float(q[0]), "q25": float(q[1]), "median": float(q[2]),
            "q75": float(q[3]), "q95": float(q[4]), "frac_pos": round(float((d > 0).mean()), 4),
            "frac_neg": round(float((d < 0).mean()), 4), "frac_zero": round(float((d == 0).mean()), 4)}


def paired(idx_sel, f1, an1, ac1, fg, ang):
    """Signed differences on loci idx_sel (all arrays aligned to 1000G index)."""
    m1, mg = minor(f1[idx_sel]), minor(fg[idx_sel])
    d_fold = mg - m1
    d_alt = fg[idx_sel] - f1[idx_sel]
    n1, n2 = an1[idx_sel].astype(float), ang[idx_sel]
    pbar = (ac1[idx_sel] + fg[idx_sel] * n2) / (n1 + n2)
    se = np.sqrt(pbar * (1 - pbar) * (1 / n1 + 1 / n2))
    z = np.where(se > 0, d_alt / np.where(se > 0, se, 1), 0.0)
    flip = (f1[idx_sel] < 0.5) != (fg[idx_sel] < 0.5)
    return {"signed_MAF_diff_gnomAD_minus_1000G": qstats(d_fold),
            "signed_ALTAF_diff_gnomAD_minus_1000G": qstats(d_alt),
            "rough_z_ALTAF": {"n": int(len(z)), "mean": float(z.mean()) if len(z) else None,
                              "frac_abs_gt_1.96": round(float((np.abs(z) > 1.96).mean()), 4) if len(z) else None,
                              "frac_z_gt_1.96": round(float((z > 1.96).mean()), 4) if len(z) else None,
                              "frac_z_lt_-1.96": round(float((z < -1.96).mean()), 4) if len(z) else None},
            "minor_allele_orientation_differs": int(flip.sum()),
            "gnomAD_minor_lt_0.01": int((mg < 0.01).sum())}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vcf", required=True)
    ap.add_argument("--panel", required=True)
    ap.add_argument("--gnomad-genomes", required=True)
    ap.add_argument("--gnomad-exomes", required=True)
    ap.add_argument("--wp1-dir", required=True)
    ap.add_argument("--v1-json", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--w-max", type=int, default=500)
    a = ap.parse_args()
    for pth in (a.vcf, a.panel, a.gnomad_genomes, a.gnomad_exomes, a.v1_json):
        if not os.path.exists(pth):
            fail(f"missing input {pth}")
    T0 = time.time()
    res = {"label": "REAL", "script": "experiments/scripts/maf_external_reference_check_v2.py", "inputs": vars(a),
           "status_codes": ST, "window_1000G_MAF": list(WINDOW)}

    tiers = mv.read_panel(a.panel)
    log(f"[*] panel: JPT={len(tiers['JPT'])} EAS={len(tiers['EAS'])} ALL={len(tiers['ALL'])}")
    log("[*] 1000G pass 1 (CHROM/header checks, per-locus allele counts)")
    A, st, col_idx = pass1_v2(a.vcf, tiers)
    res["stats_1000G"] = st
    log(f"    records={st['records']:,} biallelic SNPs={st['biallelic_snps']:,} CHROM!=22: {st['records_chrom_not_22']} "
        f"non-ACGT: {st['biallelic_snps_non_ACGT']} ({st['pass1_seconds']} s)")
    log(f"    header: {st['header']['contig_22']} | {st['header']['reference_line']}")
    pools, extra, af1k_info, eas1k_info = mv.build_pools(A)
    n = len(A["pos"])

    # 1000G keys and duplicates (explicit)
    keys = [f"{p}:{r}:{x}".encode() for p, r, x in zip(A["pos"].tolist(), A["ref"], A["alt"])]
    key_count = {}
    for k in keys:
        key_count[k] = key_count.get(k, 0) + 1
    dup1 = np.array([key_count[k] > 1 for k in keys], dtype=bool)
    key2idx = {k: i for i, k in enumerate(keys) if key_count[k] == 1}
    res["duplicates_1000G"] = {"loci_on_duplicate_key": int(dup1.sum()),
                               "duplicate_keys": int(sum(1 for v in key_count.values() if v > 1))}
    log(f"    1000G duplicate (CHROM,POS,REF,ALT) keys: {res['duplicates_1000G']}")

    G = parse_gnomad(a.gnomad_genomes, "gnomAD-genomes", key2idx, n)
    log(f"[*] genomes: {json.dumps({k: v for k, v in G['meta'].items() if k != 'header'})}")
    X = parse_gnomad(a.gnomad_exomes, "gnomAD-exomes", key2idx, n)
    log(f"[*] exomes: {json.dumps({k: v for k, v in X['meta'].items() if k != 'header'})}")
    res["gnomad_genomes"], res["gnomad_exomes"] = G["meta"], X["meta"]

    S = {}
    for ref in REFS:
        S[("G", ref)] = status(G, ref, dup1)
        S[("X", ref)] = status(X, ref, dup1)
        S[("C", ref)], S[("C_from_exomes", ref)] = combine(S[("G", ref)], S[("X", ref)])

    # --- status per tier / pool ---
    per = {}
    for t in TIERS:
        per[t] = {}
        for name, key in FILTERS:
            idx = pools[t][key][0]
            r = {"pool": int(len(idx))}
            for ref in REFS:
                r[f"genomes_{ref}"] = status_counts(S[("G", ref)], idx)
                r[f"exomes_{ref}"] = status_counts(S[("X", ref)], idx)
                r[f"combined_{ref}"] = status_counts(S[("C", ref)], idx)
                r[f"combined_{ref}"]["usable_from_exomes_only"] = int(S[("C_from_exomes", ref)][idx].sum())
            pr = POOL_REF[key]
            if pr:
                mac = pools[t][key][2]
                sg = S[("G", pr)][idx]
                r["mac_by_genomes_status"] = {ST[k]: mv.mac_hist(mac[sg == k]) for k in range(4)}
            per[t][name] = r
    res["status_per_tier_pool"] = per

    # --- replication vs v1 (genomes, pool status) ---
    v1 = json.load(open(a.v1_json))
    rep = []
    for t in TIERS:
        for name, key in FILTERS:
            o = v1["per_tier_pool"][t][name]
            r = per[t][name]
            ref = POOL_REF[key] or "eas"
            g = r[f"genomes_{ref}"]
            pairs = {"pool": (r["pool"], o["pool"]),
                     "found_any": (g["n"] - g["not_found"], o["found_genomes_any"]),
                     "found_PASS": (g["usable_PASS"] + g["found_AN0_or_missing_AF"], o["found_genomes_PASS"])}
            sk = "status_gnomadG_AF_eas" if ref == "eas" else "status_gnomadG_AF"
            pairs["usable"] = (g["usable_PASS"], o[sk]["usable"])
            diff = {k: v for k, v in pairs.items() if v[0] != v[1]}
            rep.append({"tier": t, "pool": name, "ref": ref, "identical": not diff, "diff_v2_vs_v1": diff})
    res["replication_vs_v1"] = {"rows": len(rep), "identical": sum(x["identical"] for x in rep), "detail": rep}
    log(f"[*] replication vs v1 status counts: {res['replication_vs_v1']['identical']}/{len(rep)} rows identical")

    # --- paired analysis + two-direction cross-table per tier ---
    f1 = {"eas": A["ac_EAS"] / A["an_EAS"], "glob": A["ac_ALL"] / A["an_ALL"]}
    an1 = {"eas": A["an_EAS"], "glob": A["an_ALL"]}
    ac1 = {"eas": A["ac_EAS"], "glob": A["ac_ALL"]}
    info_rare = {"eas": ~np.isnan(eas1k_info) & (minor(eas1k_info) < 0.01),
                 "glob": ~np.isnan(af1k_info) & (minor(af1k_info) < 0.01)}
    info_missing = {"eas": np.isnan(eas1k_info), "glob": np.isnan(af1k_info)}
    pa, xt = {}, {}
    for t in TIERS:
        ac_t, an_t = A["ac_" + t], A["an_" + t]
        poly = (an_t > 0) & (ac_t > 0) & (ac_t < an_t)
        pa[t], xt[t] = {}, {}
        for ref in REFS:
            af_k, an_k, _ = REFS[ref]
            fg, ang = G["val"][af_k], G["val"][an_k]
            use = S[("G", ref)] == S_USE
            m1 = minor(f1[ref])
            sel_all = np.flatnonzero(poly & use)
            sel_win = np.flatnonzero(poly & use & (m1 >= WINDOW[0]) & (m1 <= WINDOW[1]))
            d = {"all_usable": paired(sel_all, f1[ref], an1[ref], ac1[ref], fg, ang),
                 "window": paired(sel_win, f1[ref], an1[ref], ac1[ref], fg, ang)}
            cal = []
            for lab, bm in MAF_BINS:
                sb = np.flatnonzero(poly & use & bm(m1))
                pq = paired(sb, f1[ref], an1[ref], ac1[ref], fg, ang)
                cal.append({"bin_1000G_MAF": lab, "n": int(len(sb)),
                            "median_1000G_MAF": float(np.median(m1[sb])) if len(sb) else None,
                            "median_gnomAD_MAF": float(np.median(minor(fg[sb]))) if len(sb) else None,
                            "mean_1000G_MAF": float(m1[sb].mean()) if len(sb) else None,
                            "mean_gnomAD_MAF": float(minor(fg[sb]).mean()) if len(sb) else None,
                            "frac_gnomAD_rare": round(float((minor(fg[sb]) < 0.01).mean()), 4) if len(sb) else None,
                            "signed_MAF_diff": pq["signed_MAF_diff_gnomAD_minus_1000G"],
                            "rough_z_frac_abs_gt_1.96": pq["rough_z_ALTAF"]["frac_abs_gt_1.96"]})
            d["calibration_by_1000G_MAF_bin"] = cal
            anb = []
            for lo, hi in ((0, 1000), (1000, 1500), (1500, 2000), (2000, 10 ** 9)) if ref == "eas" else \
                    ((0, 20000), (20000, 28000), (28000, 31000), (31000, 10 ** 9)):
                sb = sel_win[(ang[sel_win] >= lo) & (ang[sel_win] < hi)]
                q = paired(sb, f1[ref], an1[ref], ac1[ref], fg, ang)
                anb.append({"gnomAD_AN_bin": [lo, hi], "n": int(len(sb)),
                            "signed_MAF_diff": q["signed_MAF_diff_gnomAD_minus_1000G"],
                            "rough_z_frac_abs_gt_1.96": q["rough_z_ALTAF"]["frac_abs_gt_1.96"]})
            d["window_by_gnomAD_AN_bin"] = anb
            pa[t][ref] = d
            # two-direction cross-table, universe = polymorphic in tier
            g_rare = use & (minor(fg) < 0.01)
            g_not = use & ~(minor(fg) < 0.01)
            unk = ~use
            tab = {}
            for lab, rowm in (("1000G_rare", poly & info_rare[ref]),
                              ("1000G_not_rare", poly & ~info_rare[ref] & ~info_missing[ref])):
                tab[lab] = {"n": int(rowm.sum()), "gnomAD_rare": int((rowm & g_rare).sum()),
                            "gnomAD_not_rare": int((rowm & g_not).sum()),
                            "external_unknown": int((rowm & unk).sum())}
            tab["1000G_info_missing"] = int((poly & info_missing[ref]).sum())
            r1, r0 = tab["1000G_rare"], tab["1000G_not_rare"]
            tab["rare_to_not_rare_frac_of_usable"] = round(r1["gnomAD_not_rare"] / max(1, r1["gnomAD_rare"] + r1["gnomAD_not_rare"]), 4)
            tab["not_rare_to_rare_frac_of_usable"] = round(r0["gnomAD_rare"] / max(1, r0["gnomAD_rare"] + r0["gnomAD_not_rare"]), 4)
            tab["net_change_rare_count_usable"] = r0["gnomAD_rare"] - r1["gnomAD_not_rare"]
            xt[t][ref] = tab
    res["paired_genomes_usable"] = pa
    res["cross_table_two_direction"] = xt

    # --- panels: baseline / drop / pass_only ---
    panels = []
    for t in TIERS:
        for name, key in FILTERS[:2]:
            idx, car_alt, mac = pools[t][key]
            unk = S[("G", POOL_REF[key])][idx] != S_USE
            uidx = np.flatnonzero(~unk)
            for L in a.L:
                for r in range(a.repeats):
                    rng = random.Random(f"{a.seed}-{key}-{L}-{r}")
                    sel = list(range(len(idx))) if len(idx) <= L else rng.sample(range(len(idx)), L)
                    sel = np.array(sorted(sel), dtype=np.int64)
                    base = {"tier": t, "filter": name, "key": key, "L": L, "repeat": r, "pool": int(len(idx))}
                    panels.append({**base, "variant": "baseline", "loci": idx[sel], "car_alt": car_alt[sel],
                                   "mac": mac[sel], "n_unknown": int(unk[sel].sum())})
                    keep = sel[~unk[sel]]
                    panels.append({**base, "variant": "drop", "loci": idx[keep], "car_alt": car_alt[keep],
                                   "mac": mac[keep], "n_unknown": 0})
                    rng2 = random.Random(f"{a.seed}-{key}_usable-{L}-{r}")
                    s2 = list(range(len(uidx))) if len(uidx) <= L else rng2.sample(range(len(uidx)), L)
                    s2 = uidx[np.array(sorted(s2), dtype=np.int64)]
                    panels.append({**base, "variant": "pass_only", "pool": int(len(uidx)), "loci": idx[s2],
                                   "car_alt": car_alt[s2], "mac": mac[s2], "n_unknown": 0})
    log(f"[*] 1000G pass 2: |x_i| for {len(panels)} panels (baseline/drop/pass_only)")
    W, s2t = mv.pass2(a.vcf, A, panels, col_idx)
    res["stats_1000G"]["pass2_seconds"] = s2t
    rows = []
    for k, (p, w) in enumerate(zip(panels, W)):
        s = mv.summarise(w, a.w_max)
        row = {"tier": p["tier"], "filter": p["filter"], "variant": p["variant"], "L": p["L"], "repeat": p["repeat"],
               "pool_size": p["pool"], "panel_size": int(len(p["loci"])), "n_external_unknown_loci": p["n_unknown"], **s}
        if p["variant"] == "drop":
            wb = W[k - 1]  # baseline panel is the previous entry
            diff = wb - w
            row["paired_unknown_carriers_per_person"] = {"min": int(diff.min()), "median": float(np.median(diff)),
                                                         "mean": round(float(diff.mean()), 2), "max": int(diff.max())}
            row["persons_emptied_by_drop"] = int(((wb > 0) & (w == 0)).sum())
        rows.append(row)
    res["panel_rows"] = rows

    wp1 = {}
    for t in TIERS:
        for row in json.load(open(os.path.join(a.wp1_dir, f"vcf_{t.lower()}_filter_measure.json")))["rows"]:
            wp1[(t, row["filter"], row["L"], row["repeat"])] = row
    fields = ["pool_size", "min", "median", "mean", "max", "empty", "gt_wmax"]
    mism = []
    for row in rows:
        if row["variant"] != "baseline":
            continue
        ref = wp1[(row["tier"], row["filter"], row["L"], row["repeat"])]
        bad = {f: [row[f], ref[f]] for f in fields if float(row[f]) != float(ref[f])}
        if bad:
            mism.append({"panel": [row["tier"], row["filter"], row["L"], row["repeat"]], "diff": bad})
    nb = sum(1 for r in rows if r["variant"] == "baseline")
    res["replication_baseline_vs_wp1"] = {"rows": nb, "identical": nb - len(mism), "mismatches": mism}
    res["stats_1000G"]["total_seconds"] = round(time.time() - T0, 1)

    os.makedirs(a.outdir, exist_ok=True)
    jp = os.path.join(a.outdir, "maf_external_reference_v2_REAL.json")
    with open(jp, "w") as fh:
        json.dump(res, fh, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

    # ---- console summary (transcript) ----
    log(f"[+] wrote {jp}")
    log(f"[*] baseline panels vs WP1: {nb - len(mism)}/{nb} rows identical")
    for t, name, ref in (("JPT", "A1_EAS_AF<0.01", "eas"), ("EAS", "A1_EAS_AF<0.01", "eas"), ("ALL", "A2_globalAF<0.01", "glob")):
        g = per[t][name][f"genomes_{ref}"]
        c = per[t][name][f"combined_{ref}"]
        log(f"    {t} {name} pool={g['n']}: usable={g['usable_PASS']} nonPASS={g['found_nonPASS']} "
            f"AN0/missing={g['found_AN0_or_missing_AF']} not_found={g['not_found']} dupG={g['ambiguous_duplicate_gnomAD']} "
            f"dup1000G={g['ambiguous_duplicate_1000G']} | combined usable={c['usable_PASS']} (exomes-only {c['usable_from_exomes_only']})")
    for t in TIERS:
        for ref in REFS:
            x = xt[t][ref]
            w = pa[t][ref]["window"]["signed_MAF_diff_gnomAD_minus_1000G"]
            z = pa[t][ref]["window"]["rough_z_ALTAF"]
            log(f"    {t} {ref}: rare {x['1000G_rare']} | not rare {x['1000G_not_rare']} | rare->not {x['rare_to_not_rare_frac_of_usable']}"
                f" not->rare {x['not_rare_to_rare_frac_of_usable']} | window n={w.get('n')} median d={w.get('median')}"
                f" mean d={w.get('mean')} |z|>1.96={z['frac_abs_gt_1.96']}")
    for row in rows:
        if row["repeat"] == 0 and ((row["tier"] != "ALL" and row["filter"].startswith("A1")) or
                                   (row["tier"] == "ALL" and row["filter"].startswith("A2"))):
            extra_s = f" unk_loci={row['n_external_unknown_loci']}" if row["variant"] == "baseline" else ""
            if row["variant"] == "drop":
                extra_s = f" paired_unknown_carriers_median={row['paired_unknown_carriers_per_person']['median']}"
            log(f"    {row['tier']} {row['filter'][:2]} L={row['L']} {row['variant']:9s} panel={row['panel_size']} "
                f"median={row['median']} max={row['max']} empty={row['empty']}{extra_s}")
    log(f"[*] total {res['stats_1000G']['total_seconds']} s")


if __name__ == "__main__":
    main()
