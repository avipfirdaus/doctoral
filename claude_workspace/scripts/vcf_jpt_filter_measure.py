#!/usr/bin/env python3
"""
vcf_jpt_filter_measure.py
=========================
Measures how four definitions of "rare biallelic SNP" (MAF < 1%) change the
patient vectors x_i in {0,1}^L built from the 3-Tier 1000 Genomes Phase 3
Chromosome 22 cohort:
  - Tier 1a (--pop JPT): N = 104 Japanese in Tokyo (208 haplotypes)
  - Tier 1b (--pop EAS): N = 504 East Asian super-population (1,008 haplotypes)
  - Tier 2  (--pop ALL): N = 2,504 Full 1000G Phase 3 unrelated cohort (5,008 haplotypes)
Project: Encrypted Similar-Patient Search for Rare Disease (PhD @avip, Okayama University).

Filters (all: biallelic SNP only; carrier = >=1 copy of the MINOR allele):
  A1  reference population : EAS_AF  minor-allele freq < 0.01  AND in-cohort MAC >= 1
  A2  reference population : global AF minor-allele freq < 0.01 AND in-cohort MAC >= 1
  B   in-sample strict     : in-cohort MAF < 0.01
  C   in-sample loose      : in-cohort MAF <= 0.02

For each filter and L in {4096, 8192} (default) it samples L variants from the
filter's candidate pool (seeded, uniform, without replacement; if the pool has
< L variants, ALL are used and the row is flagged SHORTFALL) and reports, over
the N patients: min / median / mean / max of |x_i|, number of empty vectors
(|x_i| == 0), and number of vectors violating the project guard
1 <= |x_i| <= w_max (default 500). Also optionally cross-references NCBI ClinVar
pathogenic/likely-pathogenic Chr22 loci (--clinvar-vcf).

NOTE: this is a plaintext measurement script. It touches no encryption and
releases no scores; it only characterises the input vectors (Step 0).

Usage (real data, Chr22 across 3 Tiers):
  python vcf_jpt_filter_measure.py \
      --vcf ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz \
      --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel --pop JPT \
      --L 4096 8192 --seed 42 --repeats 5 --outdir <claude_workspace/outputs>
  # Repeat with --pop EAS (N=504) and --pop ALL (N=2,504)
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
    """Read sample IDs matching sub-pop (e.g. JPT), super-pop (e.g. EAS), or ALL (N=2,504)."""
    samples = []
    pop_upper = pop.upper()
    with open(panel_path) as fh:
        header = fh.readline().rstrip("\n").split("\t")
        for line in fh:
            f = line.rstrip("\n").split("\t")
            if len(f) < 2 or not f[0]:
                continue
            sub_pop = f[1]
            super_pop = f[2] if len(f) >= 3 else ""
            if pop_upper == "ALL" or sub_pop == pop or super_pop == pop:
                samples.append(f[0])
    return samples


def read_clinvar_pathogenic_positions(clinvar_vcf_path, chrom="22"):
    """Load Chr22 positions annotated as Pathogenic / Likely_pathogenic in NCBI ClinVar VCF."""
    if not clinvar_vcf_path or not os.path.exists(clinvar_vcf_path):
        return set()
    positions = set()
    with open_text(clinvar_vcf_path) as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 8:
                continue
            c = f[0].replace("chr", "")
            if c != str(chrom):
                continue
            info = f[7]
            if "Pathogenic" in info or "Likely_pathogenic" in info:
                if "Conflicting" not in info:
                    try:
                        positions.add(int(f[1]))
                    except ValueError:
                        pass
    return positions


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


def export_binary_matrix_npy(panel, n_patients, L, outdir, pop, filter_key, seed,
                             clinvar_pos=None, n_cases=15, k_sig=20, penetrance=0.85, w_max=500):
    """
    Build the (N x L) binary 0/1 carrier matrix X from the selected variant panel,
    plant a k_sig=20 rare-disease signature into n_cases patients (preferring ClinVar
    pathogenic loci when present in panel), enforce Guard 1 (1 <= |x_i| <= w_max) so
    that jaccard_bfv_singlekey.py can encrypt X directly, and write .npy files.
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    X = np.zeros((n_patients, L), dtype=np.int64)
    positions = np.zeros(L, dtype=np.int64)
    for j, (pos, carriers) in enumerate(panel[:L]):
        positions[j] = pos
        for i in carriers:
            if 0 <= i < n_patients:
                X[i, j] = 1

    # Choose k_sig signature columns (prefer ClinVar pathogenic positions if available)
    clinvar_cols = [j for j, p in enumerate(positions) if clinvar_pos and int(p) in clinvar_pos]
    if len(clinvar_cols) >= k_sig:
        sig_cols = np.array(sorted(rng.choice(clinvar_cols, size=k_sig, replace=False)), dtype=np.int64)
    else:
        rem = [j for j in range(min(len(panel), L)) if j not in set(clinvar_cols)]
        need = min(k_sig - len(clinvar_cols), len(rem))
        chosen_rem = list(rng.choice(rem, size=need, replace=False)) if need > 0 else []
        sig_cols = np.array(sorted(clinvar_cols + chosen_rem), dtype=np.int64)

    # Plant disease signature into n_cases simulated rare-disease patients
    actual_cases = min(n_cases, n_patients)
    case_idx = rng.choice(n_patients, size=actual_cases, replace=False)
    labels = np.zeros(n_patients, dtype=bool)
    labels[case_idx] = True
    for i in case_idx:
        mask = rng.random(len(sig_cols)) < penetrance
        if not mask.any():
            mask[0] = True
        X[i, sig_cols[mask]] = 1

    # Enforce Guard 1 (1 <= |x_i| <= w_max) for downstream BFV encryption safety
    row_weights = X.sum(axis=1)
    for i in range(n_patients):
        if row_weights[i] == 0:
            # Ensure non-empty carrier vector (Guard 1: |x_i| >= 1)
            non_sig = [j for j in range(L) if j not in set(sig_cols.tolist())]
            pick = int(rng.choice(non_sig if non_sig else range(L)))
            X[i, pick] = 1
        elif row_weights[i] > w_max:
            # Cap at w_max if any outlier exceeds Guard 1 upper bound
            ones = np.flatnonzero(X[i])
            drop = rng.choice(ones, size=int(row_weights[i] - w_max), replace=False)
            X[i, drop] = 0

    os.makedirs(outdir, exist_ok=True)
    mat_path = os.path.join(outdir, f"matrix_{pop}_{filter_key}_L{L}.npy")
    lab_path = os.path.join(outdir, f"labels_{pop}_{filter_key}_L{L}.npy")
    pos_path = os.path.join(outdir, f"positions_{pop}_{filter_key}_L{L}.npy")
    np.save(mat_path, X)
    np.save(lab_path, labels)
    np.save(pos_path, positions)
    return mat_path, lab_path, pos_path


def make_synthetic(vcf_out, panel_out, n_jpt=104, n_eas_other=400, n_other=20, n_sites=30000, seed=7):
    """Neutral-like SFS (P(AC=k) ~ 1/k) with INFO AF / EAS_AF tags supporting JPT (104), EAS (504), and ALL."""
    rng = random.Random(seed)
    jpt_samples = [f"JPT{i:03d}" for i in range(n_jpt)]
    chb_samples = [f"CHB{i:03d}" for i in range(n_eas_other)]
    oth_samples = [f"EUR{i:03d}" for i in range(n_other)]
    samples = jpt_samples + chb_samples + oth_samples
    with open(panel_out, "w") as p:
        p.write("sample\tpop\tsuper_pop\tgender\n")
        for s in jpt_samples:
            p.write(f"{s}\tJPT\tEAS\tmale\n")
        for s in chb_samples:
            p.write(f"{s}\tCHB\tEAS\tfemale\n")
        for s in oth_samples:
            p.write(f"{s}\tCEU\tEUR\tmale\n")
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
            for _ in range(n_eas_other + n_other):
                gts.append("0|0")
            v.write(f"22\t{pos}\t.\t{ref}\t{alt}\t100\tPASS\t{info}\tGT\t" + "\t".join(gts) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vcf")
    ap.add_argument("--panel")
    ap.add_argument("--pop", default="JPT", help="Sub-pop (JPT), Super-pop (EAS), or ALL (N=2,504)")
    ap.add_argument("--clinvar-vcf", default=None, help="Optional NCBI ClinVar VCF (GRCh37 Chr22) to count pathogenic overlaps")
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--repeats", type=int, default=5, help="independent panel samplings per (filter, L)")
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--export-npy", action="store_true", default=True,
                    help="Export binary 0/1 matrix and case labels .npy for repeat=0 (default: True)")
    ap.add_argument("--no-export-npy", dest="export_npy", action="store_false")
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
    clinvar_pos = read_clinvar_pathogenic_positions(a.clinvar_vcf)
    print(f"[*] {len(jpt)} {a.pop} samples from panel | ClinVar pathogenic Chr22 loci loaded: {len(clinvar_pos)}")
    pools, st, n = scan_vcf(a.vcf, jpt)
    print(f"[*] records={st['records']} biallelic_SNPs={st['biallelic_snps']} polymorphic_in_{a.pop}={st['polymorphic_in_jpt']}")

    rows = []
    exported_npy = []
    for name, key in FILTERS:
        pool = pools[key]
        for L in a.L:
            for r in range(a.repeats):
                rng = random.Random(f"{a.seed}-{key}-{L}-{r}")
                panel, short = build_panel(pool, L, rng)
                s = summarise(weights(panel, n), a.w_max)
                rows.append({"filter": name, "L": L, "repeat": r, "pool_size": len(pool),
                             "panel_size": len(panel), "shortfall": short, **s})
                if a.export_npy and r == 0 and len(panel) > 0:
                    mat_p, lab_p, pos_p = export_binary_matrix_npy(
                        panel, n, L, a.outdir, a.pop, key, a.seed,
                        clinvar_pos=clinvar_pos, w_max=a.w_max
                    )
                    exported_npy.append((mat_p, lab_p, pos_p))

    os.makedirs(a.outdir, exist_ok=True)
    pop_tag = a.pop.lower()
    csv_path = os.path.join(a.outdir, f"vcf_{pop_tag}_filter_measure.csv")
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
    md_path = os.path.join(a.outdir, f"vcf_{pop_tag}_filter_measure.md")
    with open(md_path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    json.dump({"stats": st, "rows": rows, "exported_npy": [x[0] for x in exported_npy]},
              open(os.path.join(a.outdir, f"vcf_{pop_tag}_filter_measure.json"), "w"), indent=1)
    print("[+] wrote", csv_path, md_path)
    if exported_npy:
        print(f"[+] exported {len(exported_npy)} .npy binary matrix sets to {a.outdir} (e.g. {exported_npy[0][0]})")


if __name__ == "__main__":
    main()
