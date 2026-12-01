#!/usr/bin/env python3
"""Panel-free: converts a 1000G VCF(.gz) into Excel-openable CSV parts, ONE ROW PER VARIANT
(genotype columns for the 2504 samples are dropped - Excel cannot hold 1.1M x 2513 cells).
Columns: CHROM,POS,ID,REF,ALT,AC,AN,AF,EAS_AF,AMR_AF,AFR_AF,EUR_AF,SAS_AF,VT,MULTI_ALLELIC,IS_BIALLELIC_SNP
Usage: python vcf_gz_to_variant_csv.py --vcf FILE.vcf.gz --outdir DIR [--max-rows 500000]"""
import argparse, csv, gzip, os
KEYS = ["AC", "AN", "AF", "EAS_AF", "AMR_AF", "AFR_AF", "EUR_AF", "SAS_AF", "VT"]
ap = argparse.ArgumentParser(); ap.add_argument("--vcf", required=True); ap.add_argument("--outdir", required=True)
ap.add_argument("--max-rows", type=int, default=500000); a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
head = ["CHROM", "POS", "ID", "REF", "ALT"] + KEYS + ["MULTI_ALLELIC", "IS_BIALLELIC_SNP"]
part = n = total = 0; out = w = None
def new():
    global part, n, out, w
    if out: out.close()
    part += 1; n = 0
    p = os.path.join(a.outdir, f"chr22_variants_part{part}.csv")
    out = open(p, "w", newline="", encoding="utf-8-sig"); w = csv.writer(out); w.writerow(head); print("writing", p, flush=True)
op = gzip.open if a.vcf.endswith(".gz") else open
with op(a.vcf, "rt") as fh:
    for line in fh:
        if line[0] == "#": continue
        f = line.split("\t", 8)
        info = {}
        for it in f[7].split(";"):
            k, _, v = it.partition("=")
            info[k] = v
        ref, alt = f[3], f[4]
        snp = len(ref) == 1 and len(alt) == 1 and alt != "." and "," not in alt
        if n == 0 or n >= a.max_rows: new()
        w.writerow([f[0], f[1], f[2], ref, alt] + [info.get(k, "") for k in KEYS] + ["MULTI_ALLELIC" in info, snp])
        n += 1; total += 1
out.close(); print("rows:", total, "parts:", part)
