#!/usr/bin/env python3
"""
convert_1000g_for_windows.py
============================
Turns the raw 1000 Genomes files into formats that open directly in Windows
(Excel / Notepad / VS Code):

  1) integrated_call_samples_v3.20130502.ALL.panel  (tab-separated text, no extension Windows knows)
        -> panel_all.csv        (UTF-8 with BOM, opens correctly in Excel)
        -> panel_<POP>.csv      (only the chosen population, default JPT)
        -> panel.xlsx           (only if openpyxl is installed)
        -> panel_summary.csv    (sample counts per population / super-population)
  2) (optional) ALL.chr22....genotypes.vcf.gz  (1.1M rows x 2504 columns - Excel cannot open it)
        -> vcf_<POP>_variants_partN.csv   one row per biallelic SNP polymorphic in <POP>,
           columns: CHROM,POS,ID,REF,ALT,AC,AN,MAF,MAC,AF_global,EAS_AF,N_carriers
           (split into parts of at most --max-rows rows because Excel's limit is 1,048,576 rows)
        -> with --genotypes also adds one column per sample (0 = 0|0, 1 = one alt allele, 2 = two)

Pure standard library (openpyxl only for the optional .xlsx).  Reads .vcf and .vcf.gz.

Examples (Windows, PowerShell):
  python convert_1000g_for_windows.py --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel --outdir out
  python convert_1000g_for_windows.py --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel ^
      --vcf ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz --pop JPT --outdir out
"""
import argparse
import collections
import csv
import gzip
import os
import sys


def open_text(path):
    return gzip.open(path, "rt", encoding="utf-8") if path.endswith(".gz") else open(path, "rt", encoding="utf-8")


def convert_panel(panel_path, pop, outdir):
    rows = []
    with open_text(panel_path) as fh:
        header = fh.readline().rstrip("\r\n").split("\t")
        for line in fh:
            line = line.rstrip("\r\n")
            if not line:
                continue
            f = line.split("\t")
            f += [""] * (len(header) - len(f))      # the real panel has trailing empty columns
            rows.append(f[:len(header)])
    header = [h if h else f"col{i+1}" for i, h in enumerate(header)]
    # drop columns that are empty in every row
    keep = [i for i in range(len(header)) if any(r[i] for r in rows)]
    header = [header[i] for i in keep]
    rows = [[r[i] for i in keep] for r in rows]

    def write_csv(name, data):
        p = os.path.join(outdir, name)
        with open(p, "w", newline="", encoding="utf-8-sig") as o:   # BOM -> Excel reads UTF-8 correctly
            w = csv.writer(o)
            w.writerow(header)
            w.writerows(data)
        print(f"[+] {p}  ({len(data)} rows)")

    write_csv("panel_all.csv", rows)
    pop_col = header.index("pop") if "pop" in header else 1
    sel = [r for r in rows if r[pop_col] == pop]
    write_csv(f"panel_{pop}.csv", sel)

    sp_col = header.index("super_pop") if "super_pop" in header else 2
    cnt = collections.Counter((r[sp_col], r[pop_col]) for r in rows)
    p = os.path.join(outdir, "panel_summary.csv")
    with open(p, "w", newline="", encoding="utf-8-sig") as o:
        w = csv.writer(o)
        w.writerow(["super_pop", "pop", "n_samples"])
        for (sp, po), n in sorted(cnt.items()):
            w.writerow([sp, po, n])
    print(f"[+] {p}")

    try:
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "panel_all"
        ws.append(header)
        for r in rows:
            ws.append(r)
        ws2 = wb.create_sheet(f"panel_{pop}")
        ws2.append(header)
        for r in sel:
            ws2.append(r)
        ws3 = wb.create_sheet("summary")
        ws3.append(["super_pop", "pop", "n_samples"])
        for (sp, po), n in sorted(cnt.items()):
            ws3.append([sp, po, n])
        p = os.path.join(outdir, "panel.xlsx")
        wb.save(p)
        print(f"[+] {p}")
    except ImportError:
        print("[i] openpyxl not installed -> skipped panel.xlsx (CSV files open in Excel anyway; pip install openpyxl to get .xlsx)")
    return [r[0] for r in sel]


def convert_vcf(vcf_path, samples, pop, outdir, with_genotypes, max_rows):
    part, nrow, total = 0, 0, 0
    out, writer = None, None
    base_cols = ["CHROM", "POS", "ID", "REF", "ALT", "AC", "AN", "MAF", "MAC", "AF_global", "EAS_AF", "N_carriers"]

    def new_part():
        nonlocal part, out, writer, nrow
        if out:
            out.close()
        part += 1
        nrow = 0
        p = os.path.join(outdir, f"vcf_{pop}_variants_part{part}.csv")
        out = open(p, "w", newline="", encoding="utf-8-sig")
        writer = csv.writer(out)
        writer.writerow(base_cols + (samples if with_genotypes else []))
        print(f"[+] writing {p}")

    def info_val(info, key):
        for it in info.split(";"):
            if it.startswith(key + "="):
                return it[len(key) + 1:].split(",")[0]
        return ""

    col_idx = None
    with open_text(vcf_path) as fh:
        for line in fh:
            if line.startswith("##"):
                continue
            if line.startswith("#CHROM"):
                cols = line.rstrip("\r\n").split("\t")
                name2col = {s: i for i, s in enumerate(cols) if i >= 9}
                missing = [s for s in samples if s not in name2col]
                if missing:
                    sys.exit(f"ERROR: {len(missing)} panel samples not in VCF header, e.g. {missing[:3]}")
                col_idx = [name2col[s] for s in samples]
                new_part()
                continue
            f = line.rstrip("\r\n").split("\t")
            if len(f[3]) != 1 or len(f[4]) != 1 or f[4] == "." or "," in f[4]:
                continue
            gts = [f[i].split(":", 1)[0] for i in col_idx]
            ac = sum(g.count("1") for g in gts)
            an = sum(g.count("0") + g.count("1") for g in gts)
            if an == 0 or ac == 0 or ac == an:
                continue
            mac = min(ac, an - ac)
            minor_alt = ac <= an - ac
            tgt = "1" if minor_alt else "0"
            ncar = sum(1 for g in gts if tgt in (g[0], g[2] if len(g) > 2 else ""))
            if nrow >= max_rows:
                new_part()
            row = [f[0], f[1], f[2], f[3], f[4], ac, an, round(mac / an, 6), mac,
                   info_val(f[7], "AF"), info_val(f[7], "EAS_AF"), ncar]
            if with_genotypes:
                row += [g.count("1") for g in gts]
            writer.writerow(row)
            nrow += 1
            total += 1
    if out:
        out.close()
    print(f"[+] {total} biallelic SNPs polymorphic in {pop} written in {part} file(s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--panel", required=True)
    ap.add_argument("--vcf")
    ap.add_argument("--pop", default="JPT")
    ap.add_argument("--outdir", default="converted")
    ap.add_argument("--genotypes", action="store_true", help="add one 0/1/2 column per sample to the variant table")
    ap.add_argument("--max-rows", type=int, default=1_000_000)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    samples = convert_panel(a.panel, a.pop, a.outdir)
    if a.vcf:
        convert_vcf(a.vcf, samples, a.pop, a.outdir, a.genotypes, a.max_rows)


if __name__ == "__main__":
    main()
