#!/usr/bin/env python3
"""
vcf_jpt_filter_measure.py
=========================
Measures how three definitions of "rare biallelic SNP" (MAF < 1%) change the
patient vectors x_i in {0,1}^L built from the 1000 Genomes Phase 3 JPT cohort
(N = 104 -> 208 haplotypes).  Project: Encrypted Similar-Patient Search for
Rare Disease (PhD @avip, Okayama University).

Filters (all: biallelic SNP only; carrier = >=1 copy of the MINOR allele):
  A1  reference population : EAS_AF  minor-allele freq < 0.01  AND MAC_JPT >= 1
  A2  reference population : global AF minor-allele freq < 0.01 AND MAC_JPT >= 1
  B   in-sample strict     : MAF_JPT < 0.01   -> MAC_JPT in {1,2}   (of 208)
  C   in-sample loose      : MAF_JPT <= 0.02  -> MAC_JPT in {1,2,3,4}

For each filter and L in {4096, 8192} (default) it samples L variants from the
filter's candidate pool (seeded, uniform, without replacement; if the pool has
< L variants, ALL are used and the row is flagged SHORTFALL) and reports, over
the N patients: min / median / mean / max of |x_i|, number of empty vectors
(|x_i| == 0), and number of vectors violating the project guard
1 <= |x_i| <= w_max (default 500).

NOTE: this is a plaintext measurement script. It touches no encryption and
releases no scores; it only characterises the input vectors (Step 0).

Usage (real data, Chr22):
  python vcf_jpt_filter_measure.py \
      --vcf ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz \
      --panel integrated_call_samples_v3.20130502.ALL.panel --pop JPT \
      --L 4096 8192 --seed 42 --repeats 5 --outdir <claude_workspace/outputs>

Usage (self-test on synthetic data):
  python vcf_jpt_filter_measure.py --make-synthetic synth.vcf --panel-out synth.panel
  python vcf_jpt_filter_measure.py --vcf synth.vcf --panel synth.panel --pop JPT
"""
import argparse
import csv
import gzip
import json
import os
import random
import statistics
import sys

FILTERS = [
    ("A1_EAS_AF<0.01", "ref_eas"),
    ("A2_globalAF<0.01", "ref_glob"),
    ("B_inSample_MAF<0.01", "in_strict"),
    ("C_inSample_MAF<=0.02", "in_loose"),
]


def open_text(path):
    return gzip.open(path, "rt") if path.endswith(".gz") else open(path, "rt")


def read_panel(panel_path, pop):
    samples = []
    with open(panel_path) as fh:
        header = fh.readline().rstrip("\n").split("\t")
        for line in fh:
            f = line.rstrip("\n").split("\t")
            if len(f) < 2:
                continue
            if f[1] == pop:
                samples.append(f[0])
    return samples


def info_float(info, key):
    """First numeric value of INFO key (biallelic -> single value)."""
    for item in info.split(";"):
        if item.startswith(key + "="):
            try:
                return float(item[len(key) + 1:].split(",")[0])
            except ValueError:
                return None
    return None


def minor_carriers(gts, minor_is_alt):
    """Indices of patients carrying >=1 copy of the minor allele; also MAC, AN."""
    carriers, mac, an = [], 0, 0
    target = "1" if minor_is_alt else "0"
    for idx, g in enumerate(gts):
        a = (g[0], g[2]) if len(g) >= 3 else (g[0], ".")
        c = 0
        for al in a:
            if al in "01":
                an += 1
                if al == target:
                    c += 1
        if c:
            carriers.append(idx)
            mac += c
    return carriers, mac, an


def scan_vcf(vcf_path, jpt_samples):
    """Single pass. Returns candidate pools per filter: list of (pos, carriers)."""
    pools = {key: [] for _, key in FILTERS}
    stats = {"records": 0, "biallelic_snps": 0, "polymorphic_in_jpt": 0}
    col_idx = None
    with open_text(vcf_path) as fh:
        for line in fh:
            if line.startswith("##"):
                continue
            if line.startswith("#CHROM"):
                cols = line.rstrip("\n").split("\t")
                name2col = {s: i for i, s in enumerate(cols) if i >= 9}
                missing = [s for s in jpt_samples if s not in name2col]
                if missing:
                    sys.exit(f"ERROR: {len(missing)} panel samples not in VCF header, e.g. {missing[:3]}")
                col_idx = [name2col[s] for s in jpt_samples]
                continue
            stats["records"] += 1
            f = line.rstrip("\n").split("\t")
            ref, alt = f[3], f[4]
            if len(ref) != 1 or len(alt) != 1 or alt == "." or "," in alt:
                continue  # biallelic SNP only
            stats["biallelic_snps"] += 1
            gts = [f[i].split(":", 1)[0] for i in col_idx]
            n = len(gts)
            # JPT allele counts
            alt_ac = sum(g.count("1") for g in gts)
            an = sum(g.count("0") + g.count("1") for g in gts)
            if an == 0 or alt_ac == 0 or alt_ac == an:
                continue  # monomorphic in JPT -> cannot be a carrier variant
            stats["polymorphic_in_jpt"] += 1
            pos = int(f[1])
            minor_is_alt_jpt = alt_ac <= an - alt_ac
            mac_jpt = min(alt_ac, an - alt_ac)
            maf_jpt = mac_jpt / an
            # in-sample filters (minor allele defined by JPT counts)
            in_strict = maf_jpt < 0.01
            in_loose = maf_jpt <= 0.02
            if in_strict or in_loose:
                car, _, _ = minor_carriers(gts, minor_is_alt_jpt)
                if in_strict:
                    pools["in_strict"].append((pos, car))
                if in_loose:
                    pools["in_loose"].append((pos, car))
            # reference-population filters (minor allele defined by the ref pop)
            info = f[7]
            for tag, key in (("EAS_AF", "ref_eas"), ("AF", "ref_glob")):
                af = info_float(info, tag)
                if af is None:
                    continue
                if min(af, 1.0 - af) < 0.01:
                    minor_is_alt_ref = af < 0.5
                    car, mac, _ = minor_carriers(gts, minor_is_alt_ref)
                    if mac >= 1:  # present in JPT as the ref-pop minor allele
                        pools[key].append((pos, car))
    return pools, stats, n


def build_panel(pool, L, rng):
    if len(pool) <= L:
        return sorted(pool, key=lambda x: x[0]), len(pool) < L
    return sorted(rng.sample(pool, L), key=lambda x: x[0]), False


def weights(panel, n_patients):
    w = [0] * n_patients
    for _, car in panel:
        for i in car:
            w[i] += 1
    return w


def summarise(w, w_max):
    return {
        "min": min(w),
        "median": statistics.median(w),
        "mean": round(statistics.fmean(w), 2),
        "max": max(w),
        "empty": sum(1 for x in w if x == 0),
        "gt_wmax": sum(1 for x in w if x > w_max),
    }


def make_synthetic(vcf_out, panel_out, n_jpt=104, n_other=20, n_sites=30000, seed=7):
    """Neutral-like SFS (P(AC=k) ~ 1/k) with INFO AF / EAS_AF tags."""
    rng = random.Random(seed)
    samples = [f"JPT{i:03d}" for i in range(n_jpt)] + [f"OTH{i:03d}" for i in range(n_other)]
    with open(panel_out, "w") as p:
        p.write("sample\tpop\tsuper_pop\tgender\n")
        for s in samples:
            p.write(f"{s}\t{'JPT' if s.startswith('JPT') else 'CEU'}\tX\tmale\n")
    ks = list(range(1, 60))
    wts = [1.0 / k for k in ks]
    with open(vcf_out, "w") as v:
        v.write("##fileformat=VCFv4.1\n")
        v.write("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\t" + "\t".join(samples) + "\n")
        for site in range(n_sites):
            pos = 16050000 + site * 37
            kind = rng.random()
            ref, alt = "A", "G"
            if kind < 0.03:
                ref, alt = "A", "AT"      # indel (must be skipped)
            elif kind < 0.05:
                alt = "G,T"               # multi-allelic (must be skipped)
            n_hap = 2 * n_jpt
            ac = rng.choices(ks, wts)[0]
            hap = [0] * n_hap
            for h in rng.sample(range(n_hap), min(ac, n_hap)):
                hap[h] = 1
            eas = round(max(0.0, ac / n_hap * rng.uniform(0.3, 1.6)), 4)
            glob = round(eas * rng.uniform(0.5, 1.5), 4)
            info = f"AC={ac};AN={n_hap};AF={glob};EAS_AF={eas};VT=SNP"
            gts = []
            for i in range(n_jpt):
                gts.append(f"{hap[2*i]}|{hap[2*i+1]}")
            for _ in range(n_other):
                gts.append("0|0")
            v.write(f"22\t{pos}\t.\t{ref}\t{alt}\t100\tPASS\t{info}\tGT\t" + "\t".join(gts) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vcf")
    ap.add_argument("--panel")
    ap.add_argument("--pop", default="JPT")
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--repeats", type=int, default=5, help="independent panel samplings per (filter, L)")
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--make-synthetic")
    ap.add_argument("--panel-out")
    a = ap.parse_args()

    if a.make_synthetic:
        make_synthetic(a.make_synthetic, a.panel_out or a.make_synthetic + ".panel")
        print("synthetic VCF written:", a.make_synthetic)
        return
    if not (a.vcf and a.panel):
        ap.error("--vcf and --panel are required")

    jpt = read_panel(a.panel, a.pop)
    print(f"[*] {len(jpt)} {a.pop} samples from panel")
    pools, st, n = scan_vcf(a.vcf, jpt)
    print(f"[*] records={st['records']} biallelic_SNPs={st['biallelic_snps']} polymorphic_in_{a.pop}={st['polymorphic_in_jpt']}")

    rows = []
    for name, key in FILTERS:
        pool = pools[key]
        for L in a.L:
            for r in range(a.repeats):
                rng = random.Random(f"{a.seed}-{key}-{L}-{r}")
                panel, short = build_panel(pool, L, rng)
                s = summarise(weights(panel, n), a.w_max)
                rows.append({"filter": name, "L": L, "repeat": r, "pool_size": len(pool),
                             "panel_size": len(panel), "shortfall": short, **s})

    os.makedirs(a.outdir, exist_ok=True)
    csv_path = os.path.join(a.outdir, "vcf_jpt_filter_measure.csv")
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # aggregated markdown (repeat 0 = reference run; range over repeats for empties)
    lines = [f"# VCF {a.pop} filter measurement (N={n}, seed={a.seed}, repeats={a.repeats}, w_max={a.w_max})", "",
             f"records={st['records']}, biallelic SNPs={st['biallelic_snps']}, polymorphic in {a.pop}={st['polymorphic_in_jpt']}", "",
             "| Filter | pool | L | panel | min | median | mean | max | empty (repeat0) | empty range over repeats | >w_max (max over repeats) |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, _ in FILTERS:
        for L in a.L:
            rs = [x for x in rows if x["filter"] == name and x["L"] == L]
            r0 = rs[0]
            emp = [x["empty"] for x in rs]
            gt = max(x["gt_wmax"] for x in rs)
            flag = " (SHORTFALL)" if r0["shortfall"] else ""
            lines.append(f"| {name} | {r0['pool_size']} | {L} | {r0['panel_size']}{flag} | {r0['min']} | {r0['median']} | "
                         f"{r0['mean']} | {r0['max']} | {r0['empty']} | {min(emp)}-{max(emp)} | {gt} |")
    md_path = os.path.join(a.outdir, "vcf_jpt_filter_measure.md")
    with open(md_path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    json.dump({"stats": st, "rows": rows}, open(os.path.join(a.outdir, "vcf_jpt_filter_measure.json"), "w"), indent=1)
    print("[+] wrote", csv_path, md_path)


if __name__ == "__main__":
    main()
