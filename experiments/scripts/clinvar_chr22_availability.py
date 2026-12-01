#!/usr/bin/env python3
"""
clinvar_chr22_availability.py  (WP1 companion, descriptive only — REAL data, no planting)
==========================================================================================
Answers: how many ClinVar GRCh37 chr22 Pathogenic / Likely_pathogenic biallelic SNVs exist,
how many are present in the 1000 Genomes Phase 3 chr22 VCF (same POS/REF/ALT), and what
their allele frequencies / carrier counts are in JPT, EAS and ALL.

P/LP rule: first CLNSIG term (before '|') is one of Pathogenic, Likely_pathogenic,
Pathogenic/Likely_pathogenic. Conflicting / VUS / benign are excluded. Review status
(CLNREVSTAT) is reported so a later spike-in can require >= 1 star.

Usage (from repo root):
  python3 experiments/scripts/clinvar_chr22_availability.py \
    --clinvar data/raw/clinvar_GRCh37_2026-11-15/clinvar.vcf.gz \
    --vcf data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
    --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel \
    --outdir experiments/results/clinvar_chr22_REAL_2026-11-15
"""
import argparse
import collections
import csv
import gzip
import os

PLP = {"Pathogenic", "Likely_pathogenic", "Pathogenic/Likely_pathogenic"}
STARS = {
    "practice_guideline": 4,
    "reviewed_by_expert_panel": 3,
    "criteria_provided,_multiple_submitters,_no_conflicts": 2,
    "criteria_provided,_single_submitter": 1,
    "criteria_provided,_conflicting_classifications": 1,
}


def info_dict(s):
    d = {}
    for it in s.split(";"):
        if "=" in it:
            k, v = it.split("=", 1)
            d[k] = v
    return d


def read_panel(path):
    pop_of = {}
    with open(path) as fh:
        fh.readline()
        for line in fh:
            f = line.rstrip("\n").split("\t")
            if len(f) >= 3 and f[0]:
                pop_of[f[0]] = (f[1], f[2])
    return pop_of


def load_clinvar(path):
    recs = {}
    sig_counts = collections.Counter()
    with gzip.open(path, "rt") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = line.split("\t", 8)
            if f[0] != "22":
                if recs or sig_counts:
                    # ClinVar VCF is sorted by chromosome; stop after chr22 block
                    if f[0] not in ("22",) and int_or(f[0]) and int_or(f[0]) > 22:
                        break
                continue
            info = info_dict(f[7].rstrip("\n"))
            sig = info.get("CLNSIG", "")
            first = sig.split("|")[0]
            sig_counts[first] += 1
            if first not in PLP:
                continue
            ref, alt = f[3], f[4]
            snv = len(ref) == 1 and len(alt) == 1 and alt in "ACGT" and ref in "ACGT"
            recs[(int(f[1]), ref, alt)] = {
                "pos": int(f[1]), "ref": ref, "alt": alt, "clnsig": sig,
                "snv": snv, "clnvc": info.get("CLNVC", ""),
                "stars": STARS.get(info.get("CLNREVSTAT", ""), 0),
                "revstat": info.get("CLNREVSTAT", ""),
                "gene": info.get("GENEINFO", "").split(":")[0],
                "mc": info.get("MC", "").split("|")[-1] if info.get("MC") else "",
                "rs": info.get("RS", ""),
            }
    return recs, sig_counts


def int_or(x):
    try:
        return int(x)
    except ValueError:
        return None


def scan_1000g(vcf, pop_of, wanted_pos):
    hits = {}
    with gzip.open(vcf, "rt") as fh:
        for line in fh:
            if line.startswith("##"):
                continue
            if line.startswith("#CHROM"):
                cols = line.rstrip("\n").split("\t")
                idx = {"JPT": [], "EAS": [], "ALL": []}
                for i, s in enumerate(cols[9:], start=9):
                    sub, sup = pop_of.get(s, ("", ""))
                    idx["ALL"].append(i)
                    if sup == "EAS":
                        idx["EAS"].append(i)
                    if sub == "JPT":
                        idx["JPT"].append(i)
                continue
            p = line.find("\t")
            pos = int(line[p + 1:line.find("\t", p + 1)])
            if pos not in wanted_pos:
                continue
            f = line.rstrip("\n").split("\t")
            info = info_dict(f[7])
            for alt_i, alt in enumerate(f[4].split(","), start=1):
                key = (pos, f[3], alt)
                row = {"multiallelic": "," in f[4],
                       "AF": info.get("AF", "").split(",")[alt_i - 1] if info.get("AF") else "",
                       "EAS_AF": info.get("EAS_AF", "").split(",")[alt_i - 1] if info.get("EAS_AF") else ""}
                a = str(alt_i)
                for pop, ids in idx.items():
                    ac = carriers = 0
                    for i in ids:
                        g = f[i].split(":", 1)[0]
                        c = g.replace("/", "|").split("|").count(a)
                        ac += c
                        carriers += 1 if c else 0
                    row[f"AC_{pop}"] = ac
                    row[f"carriers_{pop}"] = carriers
                hits[key] = row
    return hits, {k: len(v) for k, v in idx.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clinvar", required=True)
    ap.add_argument("--vcf", required=True)
    ap.add_argument("--panel", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()

    recs, sig_counts = load_clinvar(a.clinvar)
    pop_of = read_panel(a.panel)
    hits, nsamp = scan_1000g(a.vcf, pop_of, {k[0] for k in recs})

    os.makedirs(a.outdir, exist_ok=True)
    rows = []
    for k, r in sorted(recs.items()):
        h = hits.get(k)
        row = dict(r)
        row["in_1000G"] = h is not None
        for c in ("multiallelic", "AF", "EAS_AF", "AC_JPT", "carriers_JPT", "AC_EAS", "carriers_EAS", "AC_ALL", "carriers_ALL"):
            row[c] = h[c] if h else ""
        rows.append(row)
    csv_path = os.path.join(a.outdir, "clinvar_chr22_PLP_REAL.csv")
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    snv = [r for r in rows if r["snv"]]
    snv1 = [r for r in snv if r["stars"] >= 1]
    snv2 = [r for r in snv if r["stars"] >= 2]
    in1kg = [r for r in snv if r["in_1000G"]]
    def fl(x):
        try:
            return float(x)
        except (TypeError, ValueError):
            return None
    rare_glob = [r for r in in1kg if fl(r["AF"]) is not None and fl(r["AF"]) < 0.01]
    common_eas = [r for r in in1kg if fl(r["EAS_AF"]) is not None and fl(r["EAS_AF"]) >= 0.01]
    carr = {p: sum(1 for r in in1kg if r[f"carriers_{p}"]) for p in ("JPT", "EAS", "ALL")}
    genes = collections.Counter(r["gene"] for r in snv1)

    L = ["# ClinVar GRCh37 chr22 P/LP availability (REAL, descriptive; no planting)", "",
         f"ClinVar file: `{a.clinvar}`; 1000G: `{a.vcf}`; samples JPT={nsamp['JPT']}, EAS={nsamp['EAS']}, ALL={nsamp['ALL']}", "",
         "P/LP = first CLNSIG term in {Pathogenic, Likely_pathogenic, Pathogenic/Likely_pathogenic}.", "",
         "| Quantity | Count |", "|---|---|",
         f"| chr22 P/LP records (all variant types) | {len(rows)} |",
         f"| of which biallelic SNVs (REF/ALT single base) | {len(snv)} |",
         f"| SNVs with review >= 1 star | {len(snv1)} |",
         f"| SNVs with review >= 2 stars | {len(snv2)} |",
         f"| SNVs present in 1000G chr22 (same POS/REF/ALT) | {len(in1kg)} |",
         f"| ... with 1000G global AF < 0.01 | {len(rare_glob)} |",
         f"| ... with 1000G EAS_AF >= 0.01 (not rare in EAS) | {len(common_eas)} |",
         f"| ... with >= 1 carrier in JPT / EAS / ALL | {carr['JPT']} / {carr['EAS']} / {carr['ALL']} |",
         f"| distinct genes among >=1-star SNVs | {len(genes)} |", "",
         "Top genes (>=1-star SNVs): " + ", ".join(f"{g or '?'} ({n})" for g, n in genes.most_common(15)), "",
         "## SNVs present in 1000G", "",
         "| POS | REF>ALT | gene | CLNSIG | stars | AF | EAS_AF | carriers JPT/EAS/ALL |", "|---|---|---|---|---|---|---|---|"]
    for r in in1kg:
        L.append(f"| {r['pos']} | {r['ref']}>{r['alt']} | {r['gene']} | {r['clnsig']} | {r['stars']} | {r['AF']} | {r['EAS_AF']} | "
                 f"{r['carriers_JPT']}/{r['carriers_EAS']}/{r['carriers_ALL']} |")
    L += ["", "## All chr22 CLNSIG first-term counts (context)", "", "| CLNSIG | n |", "|---|---|"]
    for s, n in sig_counts.most_common():
        L.append(f"| {s} | {n} |")
    md_path = os.path.join(a.outdir, "clinvar_chr22_PLP_REAL.md")
    with open(md_path, "w") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L[:22]))
    print("[+] wrote", csv_path, md_path)


if __name__ == "__main__":
    main()
