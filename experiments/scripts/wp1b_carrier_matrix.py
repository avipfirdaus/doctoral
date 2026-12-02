#!/usr/bin/env python3
"""
wp1b_carrier_matrix.py — WP1b (2026-12-01): REAL background carrier matrices, fixed panel rule,
and the G-m ClinVar feasibility data. No spike-in happens in this script.

What it does
------------
1. Validates the 1000G VCF header (reference hs37d5/b37, contig 22 length 51,304,566) and the ClinVar
   header (##reference=GRCh37). Every data record must have CHROM = 22.
2. Keeps biallelic SNPs only: FILTER = PASS, REF and ALT single bases in {A,C,G,T}, REF != ALT, no comma in ALT.
   Variant key = (CHROM, POS, REF, ALT).
3. Site policy for shared positions (default `drop_any_shared`): an SNP is dropped from the background pool
   when its POS appears in more than one VCF record (any type). This removes the split multiallelic site
   22:43236421 G>A / G>T (WP2 review K3) and SNPs that share a position with an indel or multiallelic record.
4. Genotypes: FORMAT must contain GT; diploid only; separator '|' or '/'; alleles in {0,1}. A locus with any
   missing call ('.', also partial '0/.'), a non-diploid call or a bad allele is dropped and counted.
5. G-a filter per tier: JPT and EAS -> A1 folded min(EAS_AF, 1 - EAS_AF) < 0.01; ALL -> A2 folded
   min(AF, 1 - AF) < 0.01; the locus must be polymorphic in the tier. Carrier = minor allele by that reference
   frequency (ALT minor: 0/0 -> 0, 0/1 and 1/1 -> 1; REF minor: 0/0 and 0/1 -> 1, 1/1 -> 0).
6. G-b panel rule (fixed, label-free, decided before any split):
   - Every chr22 ClinVar P/LP SNV key (first CLNSIG term, any review status) is excluded from the background pool.
   - Background loci = the (L - R) eligible loci with the smallest rank
     SHA-256("<salt>|22:POS:REF:ALT")[:8] (big-endian integer). This is a fixed pseudo-random choice that does not
     depend on any sample or label. Panels are nested: the L = 4096 background is a subset of the L = 8192 one.
   - Columns 0..L-R-1 hold the background loci sorted by (POS, REF, ALT); columns L-R..L-1 are R reserved
     spike-in slots, left UNASSIGNED in the REAL output (assignment waits for G-c / G-m).
7. Guard 1 (G-d): rows with |x_i| = 0 over the background columns are removed from the index; their sample IDs are
   written. Guard 2 report: max |x_i| <= w_max. Nothing is injected or deleted at random.
8. G-m data: every chr22 ClinVar P/LP SNV with its presence in 1000G, tier eligibility and carriers; per-gene table.
   The ALT-carrier vectors of ClinVar P/LP SNVs present in 1000G are saved (REAL) for the pilot's reserved slots.

Outputs (REAL)
--------------
  data/processed/wp1b_carrier_REAL_2026-12-01/   carrier_bg_<TIER>_L<L>_REAL.npy (gitignored; uint8, rows = kept samples)
                                                 panel_<TIER>_L<L>_REAL.tsv, samples_<TIER>_L<L>_REAL.tsv,
                                                 clinvar_plp_in1000G_<TIER>_REAL.npy (+ .tsv), manifest_REAL.json
  experiments/results/wp1b_carrier_REAL_2026-12-01/  wp1b_carrier_REAL.{md,json}, clinvar_gm_*_REAL.{csv,md}

Usage (repo root):
  python3 experiments/scripts/wp1b_carrier_matrix.py --selftest
  python3 experiments/scripts/wp1b_carrier_matrix.py \
     --vcf data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
     --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel \
     --clinvar data/raw/clinvar_GRCh37_2026-11-15/clinvar.vcf.gz \
     --outdir-data data/processed/wp1b_carrier_REAL_2026-12-01 \
     --outdir-results experiments/results/wp1b_carrier_REAL_2026-12-01
"""
import argparse
import collections
import csv
import datetime
import gzip
import hashlib
import heapq
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TIERS = ("JPT", "EAS", "ALL")
TIER_RULE = {"JPT": ("A1", "EAS_AF"), "EAS": ("A1", "EAS_AF"), "ALL": ("A2", "AF")}
BASES = {b"A", b"C", b"G", b"T"}
GRCH37_CHR22_LEN = 51304566
PLP = {"Pathogenic", "Likely_pathogenic", "Pathogenic/Likely_pathogenic"}
STARS = {  # same map as clinvar_chr22_availability.py (WP1 companion)
    "practice_guideline": 4,
    "reviewed_by_expert_panel": 3,
    "criteria_provided,_multiple_submitters,_no_conflicts": 2,
    "criteria_provided,_single_submitter": 1,
    "criteria_provided,_conflicting_classifications": 1,
}
GT_RE = re.compile(rb"([0-9]+|\.)([|/])([0-9]+|\.)")
NONDIPLOID_RE = re.compile(rb"[0-9.]+|([0-9.]+[|/]){2,}[0-9.]+")


class VcfError(Exception):
    pass


# ----------------------------------------------------------------------------------------------- headers
def check_1000g_header(meta_lines):
    refs = [l for l in meta_lines if l.startswith("##reference=")]
    if not refs or not any(t in refs[0] for t in ("hs37d5", "GRCh37", "b37", "human_g1k_v37")):
        raise VcfError(f"1000G header: reference is not GRCh37/b37: {refs[:1]}")
    c22 = [l for l in meta_lines if l.startswith("##contig=<ID=22,")]
    if not c22:
        raise VcfError("1000G header: no ##contig=<ID=22,...> line")
    if "assembly=b37" not in c22[0] or f"length={GRCH37_CHR22_LEN}" not in c22[0]:
        raise VcfError(f"1000G header: contig 22 is not b37 / length {GRCH37_CHR22_LEN}: {c22[0]}")
    return {"reference": refs[0], "contig22": c22[0]}


def check_clinvar_header(meta_lines):
    refs = [l for l in meta_lines if l.startswith("##reference=")]
    if refs != ["##reference=GRCh37"]:
        raise VcfError(f"ClinVar header: expected ##reference=GRCh37, got {refs}")
    fd = [l for l in meta_lines if l.startswith("##fileDate=")]
    return {"reference": refs[0], "fileDate": fd[0] if fd else ""}


# ----------------------------------------------------------------------------------------------- parsing
def parse_info(info):
    d = {}
    for it in info.split(";"):
        if "=" in it:
            k, v = it.split("=", 1)
            d[k] = v
    return d


def parse_freq(s):
    if s is None or s == "" or "," in s:
        raise VcfError(f"bad frequency value {s!r}")
    f = float(s)
    if not (0.0 <= f <= 1.0):
        raise VcfError(f"frequency out of range {s!r}")
    return f


def fold(f):
    return min(f, 1.0 - f)


def gt_dosage_fast(fmt, field, n):
    """Vectorised path for FORMAT = GT and calls written exactly as 'a|b' / 'a/b' with a, b in {0,1}."""
    if fmt != b"GT":
        return None
    buf = field.rstrip(b"\r\n")
    if len(buf) != 4 * n - 1:
        return None
    a = np.frombuffer(buf + b"\t", dtype=np.uint8).reshape(n, 4)
    if not (a[:, 3] == 9).all() or not ((a[:, 1] == 124) | (a[:, 1] == 47)).all():
        return None
    a0, a1 = a[:, 0], a[:, 2]
    if not (((a0 == 48) | (a0 == 49)).all() and ((a1 == 48) | (a1 == 49)).all()):
        return None
    return (a0 - 48) + (a1 - 48)


def gt_dosage_strict(fmt, field, n):
    """Per-sample parser. Returns (dosage or None, status)."""
    keys = fmt.split(b":")
    if b"GT" not in keys:
        return None, "bad_format"
    gi = keys.index(b"GT")
    calls = field.rstrip(b"\r\n").split(b"\t")
    if len(calls) != n:
        return None, "sample_count_mismatch"
    d = np.empty(n, dtype=np.uint8)
    status = "ok"
    for i, c in enumerate(calls):
        parts = c.split(b":")
        if gi >= len(parts):
            return None, "bad_format"
        gt = parts[gi]
        m = GT_RE.fullmatch(gt)
        if not m:
            if NONDIPLOID_RE.fullmatch(gt):
                return None, "non_diploid"
            return None, "bad_allele"
        x, y = m.group(1), m.group(3)
        if x == b"." or y == b".":
            status = "missing"
            continue
        xi, yi = int(x), int(y)
        if xi > 1 or yi > 1:
            return None, "bad_allele"
        d[i] = xi + yi
    if status != "ok":
        return None, status
    return d, "ok"


def gt_dosage(fmt, field, n):
    d = gt_dosage_fast(fmt, field, n)
    if d is not None:
        return d, "ok"
    return gt_dosage_strict(fmt, field, n)


def classify(ref, alt):
    if len(ref) == 1 and len(alt) == 1 and ref in BASES and alt in BASES and ref != alt:
        return "snp"
    if b"," in alt and len(ref) == 1 and all(len(x) == 1 for x in alt.split(b",")):
        return "multiallelic_snp"
    return "other"


def rank_of(salt, key):
    pos, ref, alt = key
    h = hashlib.sha256(f"{salt}|22:{pos}:{ref}:{alt}".encode()).digest()
    return int.from_bytes(h[:8], "big")


# ----------------------------------------------------------------------------------------------- inputs
def read_panel(path):
    rows = []
    with open(path) as fh:
        head = fh.readline().rstrip("\n").split("\t")
        if head[:3] != ["sample", "pop", "super_pop"]:
            raise VcfError(f"panel header unexpected: {head}")
        for line in fh:
            f = line.rstrip("\n").split("\t")
            if len(f) >= 3 and f[0]:
                rows.append((f[0], f[1], f[2]))
    return rows


def tier_members(panel_rows, tier):
    if tier == "ALL":
        return [r for r in panel_rows]
    if tier == "EAS":
        return [r for r in panel_rows if r[2] == "EAS"]
    return [r for r in panel_rows if r[1] == tier]


def open_bytes(path):
    """Decompress with an external gzip process when available (second core), else in-process."""
    if path.endswith(".gz") and shutil.which("gzip"):
        p = subprocess.Popen(["gzip", "-dc", path], stdout=subprocess.PIPE, bufsize=1 << 22)
        return p.stdout, p
    if path.endswith(".gz"):
        return gzip.open(path, "rb"), None
    return open(path, "rb"), None


def load_clinvar(path):
    meta, recs, counts = [], {}, collections.Counter()
    with gzip.open(path, "rt") if path.endswith(".gz") else open(path) as fh:
        for line in fh:
            if line.startswith("##"):
                meta.append(line.rstrip("\n"))
                continue
            if line.startswith("#"):
                hdr = check_clinvar_header(meta)
                continue
            f = line.split("\t", 8)
            if f[0] != "22":
                continue
            info = parse_info(f[7].rstrip("\n"))
            sig = info.get("CLNSIG", "")
            first = sig.split("|")[0]
            if first not in PLP:
                continue
            counts["plp_records"] += 1
            ref, alt = f[3], f[4]
            if not (len(ref) == 1 and len(alt) == 1 and ref in "ACGT" and alt in "ACGT" and ref != alt):
                continue
            counts["plp_snv"] += 1
            rev = info.get("CLNREVSTAT", "")
            if rev not in STARS and rev != "no_assertion_criteria_provided":
                counts[f"revstat_unmapped:{rev}"] += 1
            key = (int(f[1]), ref, alt)
            recs[key] = {"pos": key[0], "ref": ref, "alt": alt, "clinvar_id": f[2], "clnsig": sig,
                         "stars": STARS.get(rev, 0), "revstat": rev,
                         "gene": info.get("GENEINFO", "").split(":")[0], "geneinfo": info.get("GENEINFO", "")}
    return hdr, recs, counts


# ----------------------------------------------------------------------------------------------- main pass
def scan(vcf_path, panel_rows, clinvar, salt, cap_bg, site_policy, log=print):
    stats = collections.Counter()
    tier_stats = {t: collections.Counter() for t in TIERS}
    heaps = {t: [] for t in TIERS}
    cv_seen = {}
    cv_pos = {k[0] for k in clinvar}
    cv_pos_other_allele = collections.defaultdict(list)
    tie = [0]
    stream, proc = open_bytes(vcf_path)
    meta, header_info, n, idx, members = [], None, None, None, None
    group, gpos, last_pos = [], None, -1

    def process(group):
        n_rec = len(group)
        kinds = [classify(f[3], f[4]) for f in group]
        n_snp_in_group = sum(1 for k in kinds if k == "snp")
        for f, kind in zip(group, kinds):
            stats["records"] += 1
            stats[f"kind_{kind}"] += 1
            if f[6] != b"PASS":
                stats["non_pass"] += 1
                continue
            if kind != "snp":
                continue
            pos = int(f[1])
            key = (pos, f[3].decode(), f[4].decode())
            shared = n_rec > 1
            if shared:
                stats["snp_shared_pos_with_snp" if n_snp_in_group > 1 else "snp_shared_pos_with_other_only"] += 1
            is_cv = key in clinvar
            if not is_cv and pos in cv_pos:
                cv_pos_other_allele[pos].append(key)
            try:
                info = parse_info(f[7].decode())
                freq = {"AF": parse_freq(info.get("AF")), "EAS_AF": parse_freq(info.get("EAS_AF"))}
            except (VcfError, ValueError):
                stats["bad_af"] += 1
                continue
            elig = {t: fold(freq[TIER_RULE[t][1]]) < 0.01 for t in TIERS}
            for t in TIERS:
                if elig[t]:
                    tier_stats[t]["maf_eligible_by_info"] += 1
            if not any(elig.values()) and not is_cv:
                continue
            d, st = gt_dosage(f[8], f[9], n)
            if st != "ok":
                stats[f"gt_{st}"] += 1
                if is_cv:
                    cv_seen[key] = {"gt_status": st, "site_shared": shared, "AF": freq["AF"], "EAS_AF": freq["EAS_AF"]}
                continue
            if is_cv:
                cv_seen[key] = {"gt_status": "ok", "site_shared": shared, "AF": freq["AF"], "EAS_AF": freq["EAS_AF"],
                                "rs": f[2].decode()}
            for t in TIERS:
                dt = d[idx[t]]
                ac_alt = int(dt.sum())
                poly = 0 < ac_alt < 2 * len(idx[t])
                if is_cv:
                    cv_seen[key][f"alt_carriers_{t}"] = int((dt >= 1).sum())
                    cv_seen[key][f"ac_alt_{t}"] = ac_alt
                    cv_seen[key][f"polymorphic_{t}"] = poly
                    cv_seen[key][f"maf_eligible_{t}"] = elig[t]
                    cv_seen[key][f"in_pool_{t}"] = bool(elig[t] and poly and not (shared and site_policy == "drop_any_shared"))
                    cv_seen[key][f"_carrier_vec_{t}"] = np.packbits(dt >= 1)
                if not (elig[t] and poly):
                    continue
                ts = tier_stats[t]
                ts["eligible_polymorphic"] += 1
                if shared and site_policy == "drop_any_shared":
                    ts["dropped_shared_pos"] += 1
                    continue
                if is_cv:
                    ts["excluded_clinvar_plp_key"] += 1
                    continue
                ts["pool"] += 1
                minor_is_alt = freq[TIER_RULE[t][1]] < 0.5
                if not minor_is_alt:
                    ts["pool_ref_minor"] += 1
                r = rank_of(salt, key)
                hp = heaps[t]
                if len(hp) < cap_bg or r < -hp[0][0]:
                    car = (dt >= 1) if minor_is_alt else (dt <= 1)
                    item = (-r, tie[0], key, minor_is_alt, freq[TIER_RULE[t][1]], int(car.sum()), f[2].decode(),
                            np.packbits(car))
                    tie[0] += 1
                    if len(hp) < cap_bg:
                        heapq.heappush(hp, item)
                    else:
                        heapq.heapreplace(hp, item)

    for line in stream:
        if line.startswith(b"##"):
            meta.append(line.decode().rstrip("\n"))
            continue
        if line.startswith(b"#CHROM"):
            header_info = check_1000g_header(meta)
            cols = line.decode().rstrip("\n").split("\t")
            if cols[:9] != ["#CHROM", "POS", "ID", "REF", "ALT", "QUAL", "FILTER", "INFO", "FORMAT"]:
                raise VcfError(f"unexpected VCF columns {cols[:9]}")
            samples = cols[9:]
            n = len(samples)
            col_of = {s: i for i, s in enumerate(samples)}
            if len(col_of) != n:
                raise VcfError("duplicate sample IDs in VCF header")
            members, idx = {}, {}
            for t in TIERS:
                mem = tier_members(panel_rows, t)
                miss = [m[0] for m in mem if m[0] not in col_of]
                if miss:
                    raise VcfError(f"{len(miss)} {t} panel samples missing from VCF, e.g. {miss[:3]}")
                members[t] = mem
                idx[t] = np.array([col_of[m[0]] for m in mem], dtype=np.int64)
            log(f"[*] VCF samples={n}; tier sizes " + ", ".join(f"{t}={len(idx[t])}" for t in TIERS))
            continue
        if header_info is None:
            raise VcfError("data line before #CHROM header")
        f = line.split(b"\t", 9)
        if f[0] != b"22":
            stats["bad_chrom"] += 1
            continue
        pos = int(f[1])
        if pos < last_pos:
            raise VcfError(f"VCF not sorted at POS {pos}")
        last_pos = pos
        if pos != gpos:
            if group:
                process(group)
            group, gpos = [], pos
        group.append(f)
        if stats["records"] and stats["records"] % 200000 == 0 and len(group) == 1:
            log(f"    ... {stats['records']} records")
    if group:
        process(group)
    if proc is not None:
        proc.wait()
        if proc.returncode != 0:
            raise VcfError(f"gzip exited with {proc.returncode}")
    if stats["bad_chrom"]:
        raise VcfError(f"{stats['bad_chrom']} records with CHROM != 22")
    return {"stats": stats, "tier_stats": tier_stats, "heaps": heaps, "cv_seen": cv_seen,
            "cv_pos_other_allele": cv_pos_other_allele, "members": members, "header": header_info, "n": n}


# ----------------------------------------------------------------------------------------------- outputs
def summ(w):
    if len(w) == 0:
        return {"n": 0}
    return {"n": int(len(w)), "min": int(w.min()), "median": float(np.median(w)), "mean": round(float(w.mean()), 2),
            "max": int(w.max())}


def balanced3(n):
    """Sizes of a 3-way split as in CLAUDE.md §3B (2504 -> 835/835/834)."""
    b, rem = divmod(n, 3)
    return [b + (1 if k < rem else 0) for k in range(3)]


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def build_outputs(res, a, clinvar, cv_hdr, cv_counts, log=print):
    os.makedirs(a.outdir_data, exist_ok=True)
    os.makedirs(a.outdir_results, exist_ok=True)
    R, w_max = a.reserved, a.w_max
    out = {"label": "REAL", "date": a.date, "params": {"L": a.L, "reserved_R": R, "w_max": w_max, "salt": a.salt,
                                                       "site_policy": a.site_policy, "tier_rule": TIER_RULE},
           "vcf_stats": dict(res["stats"]), "tier_stats": {t: dict(v) for t, v in res["tier_stats"].items()},
           "header_1000g": res["header"], "header_clinvar": cv_hdr, "clinvar_counts": dict(cv_counts),
           "matrices": {}}
    for t in TIERS:
        ranked = sorted(res["heaps"][t], key=lambda it: -it[0])  # ascending rank
        mem = res["members"][t]
        for L in a.L:
            L_bg = L - R
            if len(ranked) < L_bg:
                raise VcfError(f"SHORTFALL {t} L={L}: pool top list {len(ranked)} < {L_bg}")
            sel = sorted(ranked[:L_bg], key=lambda it: it[2])
            X = np.stack([np.unpackbits(it[7])[:len(mem)] for it in sel], axis=1).astype(np.uint8)
            assert X.shape == (len(mem), L_bg) and np.isin(X, (0, 1)).all()
            w = X.sum(axis=1)
            empty = np.where(w == 0)[0]
            over = np.where(w > w_max)[0]
            keep = np.where(w > 0)[0]
            Xk = np.ascontiguousarray(X[keep])
            tag = f"{t}_L{L}"
            npy = os.path.join(a.outdir_data, f"carrier_bg_{tag}_REAL.npy")
            np.save(npy, Xk)
            # panel manifest
            ptsv = os.path.join(a.outdir_data, f"panel_{tag}_REAL.tsv")
            with open(ptsv, "w", newline="") as fh:
                wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                wr.writerow(["# label=REAL", f"tier={t}", f"L={L}", f"background={L_bg}", f"reserved={R}",
                             f"rule={TIER_RULE[t][0]} folded {TIER_RULE[t][1]}<0.01, polymorphic in tier",
                             f"salt={a.salt}", f"site_policy={a.site_policy}"])
                wr.writerow(["col", "status", "CHROM", "POS", "REF", "ALT", "ID", "carrier_allele", "freq_source",
                             "freq_value", "folded_freq", "carriers_in_tier", "rank", "is_clinvar_spikein"])
                for j, it in enumerate(sel):
                    (pos, ref, alt), minor_is_alt, fv = it[2], it[3], it[4]
                    wr.writerow([j, "BACKGROUND", "22", pos, ref, alt, it[6], alt if minor_is_alt else ref,
                                 TIER_RULE[t][1], fv, round(fold(fv), 6), it[5], -it[0], "False"])
                for j in range(L_bg, L):
                    wr.writerow([j, "RESERVED_UNASSIGNED", "", "", "", "", "", "", "", "", "", "", "", "pending G-c/G-m"])
            stsv = os.path.join(a.outdir_data, f"samples_{tag}_REAL.tsv")
            row_of = {int(i): r for r, i in enumerate(keep)}
            with open(stsv, "w", newline="") as fh:
                wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
                wr.writerow(["tier_index", "sample", "pop", "super_pop", "weight_bg", "status", "matrix_row"])
                for i, (s, pop, sp) in enumerate(mem):
                    st = "kept" if w[i] > 0 else "dropped_empty_guard1"
                    wr.writerow([i, s, pop, sp, int(w[i]), st, row_of.get(i, "")])
            n_ref_minor = sum(1 for it in sel if not it[3])
            n_after = len(keep)
            out["matrices"][tag] = {
                "npy": os.path.relpath(npy, REPO), "npy_sha256": sha256_file(npy), "shape_kept": list(Xk.shape),
                "panel_tsv": os.path.relpath(ptsv, REPO), "samples_tsv": os.path.relpath(stsv, REPO),
                "L_total": L, "L_background": L_bg, "reserved": R, "ref_minor_columns": n_ref_minor,
                "N_before": len(mem), "N_after": n_after,
                "weight_before": summ(w), "weight_after": summ(w[keep]),
                "empty_dropped": [{"sample": mem[i][0], "pop": mem[i][1], "super_pop": mem[i][2]} for i in empty],
                "n_empty_dropped": int(len(empty)), "n_over_wmax": int(len(over)),
                "guard2_max_le_wmax": bool(w.max() <= w_max),
                "split_H123_before": balanced3(len(mem)) if t == "ALL" else None,
            }
            if t == "ALL":
                out["matrices"][tag]["split_H123_after_balanced_sizes"] = balanced3(n_after)
            log(f"[+] {tag}: kept {n_after}/{len(mem)}, empty {len(empty)}, |x| {summ(w[keep])}, REF-minor cols {n_ref_minor}")

    # ---- ClinVar G-m tables
    cv_rows = []
    for key in sorted(clinvar):
        r = dict(clinvar[key])
        s = res["cv_seen"].get(key)
        r["in_1000G"] = s is not None
        r["gt_status"] = s["gt_status"] if s else ""
        r["site_shared"] = s["site_shared"] if s else ""
        r["AF"] = s["AF"] if s else ""
        r["EAS_AF"] = s["EAS_AF"] if s else ""
        r["pos_in_1000G_other_allele"] = ";".join(f"{k[1]}>{k[2]}" for k in res["cv_pos_other_allele"].get(key[0], []))
        for t in TIERS:
            for c in ("alt_carriers", "ac_alt", "polymorphic", "maf_eligible", "in_pool"):
                r[f"{c}_{t}"] = s.get(f"{c}_{t}", "") if s and s["gt_status"] == "ok" else ""
        cv_rows.append(r)
    cvcsv = os.path.join(a.outdir_results, "clinvar_gm_loci_REAL.csv")
    with open(cvcsv, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(cv_rows[0].keys()))
        wr.writeheader()
        wr.writerows(cv_rows)
    genes = collections.defaultdict(collections.Counter)
    for r in cv_rows:
        g = genes[r["gene"] or "?"]
        two = r["stars"] >= 2
        g["snv_all"] += 1
        g["snv_2star"] += two
        g["in1000G_all"] += r["in_1000G"]
        g["in1000G_2star"] += r["in_1000G"] and two
        for t in TIERS:
            p = r[f"in_pool_{t}"] is True
            c = r[f"alt_carriers_{t}"] not in ("", 0)
            g[f"pool_{t}_all"] += p
            g[f"pool_{t}_2star"] += p and two
            g[f"carrier_{t}_all"] += c
    gcols = ["snv_all", "snv_2star", "in1000G_all", "in1000G_2star"] + \
            [f"pool_{t}_{s}" for t in TIERS for s in ("all", "2star")] + [f"carrier_{t}_all" for t in TIERS]
    gcsv = os.path.join(a.outdir_results, "clinvar_gm_per_gene_REAL.csv")
    with open(gcsv, "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["gene"] + gcols)
        for gname in sorted(genes, key=lambda x: (-genes[x]["snv_2star"], -genes[x]["snv_all"], x)):
            wr.writerow([gname] + [genes[gname][c] for c in gcols])
    out["clinvar_gm"] = {"loci_csv": os.path.relpath(cvcsv, REPO), "per_gene_csv": os.path.relpath(gcsv, REPO),
                         "n_plp_snv": len(cv_rows),
                         "n_plp_snv_2star": sum(1 for r in cv_rows if r["stars"] >= 2),
                         "n_in1000G": sum(1 for r in cv_rows if r["in_1000G"]),
                         "n_in1000G_2star": sum(1 for r in cv_rows if r["in_1000G"] and r["stars"] >= 2),
                         "n_pos_match_other_allele": sum(1 for r in cv_rows if r["pos_in_1000G_other_allele"]),
                         "genes": {g: dict(c) for g, c in genes.items()}}
    for t in TIERS:
        out["clinvar_gm"][f"in_pool_{t}_all"] = sum(1 for r in cv_rows if r[f"in_pool_{t}"] is True)
        out["clinvar_gm"][f"in_pool_{t}_2star"] = sum(1 for r in cv_rows if r[f"in_pool_{t}"] is True and r["stars"] >= 2)
        out["clinvar_gm"][f"alt_carrier_loci_{t}"] = sum(1 for r in cv_rows if r[f"alt_carriers_{t}"] not in ("", 0))

    # ---- REAL ALT-carrier vectors of ClinVar P/LP SNVs present in 1000G (input for the pilot's reserved slots)
    in_keys = [k for k in sorted(clinvar) if k in res["cv_seen"] and res["cv_seen"][k]["gt_status"] == "ok"]
    for t in TIERS:
        mem = res["members"][t]
        M = np.stack([np.unpackbits(res["cv_seen"][k][f"_carrier_vec_{t}"])[:len(mem)] for k in in_keys], axis=1) \
            if in_keys else np.zeros((len(mem), 0), np.uint8)
        np.save(os.path.join(a.outdir_data, f"clinvar_plp_in1000G_{t}_REAL.npy"), M.astype(np.uint8))
        with open(os.path.join(a.outdir_data, f"clinvar_plp_in1000G_{t}_REAL.tsv"), "w", newline="") as fh:
            wr = csv.writer(fh, delimiter="\t", lineterminator="\n")
            wr.writerow(["col", "CHROM", "POS", "REF", "ALT", "gene", "stars", "carrier_allele", "alt_carriers",
                         "site_shared", "rows=all tier samples in panel order (no Guard-1 drop)"])
            for j, k in enumerate(in_keys):
                wr.writerow([j, "22", k[0], k[1], k[2], clinvar[k]["gene"], clinvar[k]["stars"], k[2],
                             int(M[:, j].sum()), res["cv_seen"][k]["site_shared"], ""])
    return out


# ----------------------------------------------------------------------------------------------- report
def write_report(out, a):
    js = os.path.join(a.outdir_results, "wp1b_carrier_REAL.json")
    with open(js, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    man = os.path.join(a.outdir_data, "manifest_REAL.json")
    with open(man, "w") as fh:
        json.dump({k: out[k] for k in ("label", "date", "params", "inputs", "software", "matrices", "header_1000g",
                                       "header_clinvar")}, fh, indent=1, default=str)
    vs, ts, gm = out["vcf_stats"], out["tier_stats"], out["clinvar_gm"]
    L = ["# WP1b — REAL background carrier matrices (no spike-in), 2026-12-01", "",
         "**Label: REAL.** 1000G Phase 3 chr22 v5b. No signature is planted here; the pilot spike-in is in "
         "`spikein_SYNTHETIC_PILOT/`.", "",
         f"Script: `experiments/scripts/wp1b_carrier_matrix.py` (sha256 `{out['software']['script_sha256'][:16]}…`). "
         f"VCF MD5 `{out['inputs']['vcf_md5']}`; ClinVar MD5 `{out['inputs']['clinvar_md5']}` ({out['header_clinvar']['fileDate']}); "
         f"panel MD5 `{out['inputs']['panel_md5']}`.", "",
         "## 1. Validation of the VCF", "", "| Check | Count |", "|---|---|",
         f"| Records (all CHROM = 22) | {vs.get('records', 0)} |",
         f"| Records with CHROM != 22 | {vs.get('bad_chrom', 0)} |",
         f"| Non-PASS records | {vs.get('non_pass', 0)} |",
         f"| Biallelic SNP records (ACGT, REF != ALT) | {vs.get('kind_snp', 0)} |",
         f"| Multiallelic SNP records (comma ALT) | {vs.get('kind_multiallelic_snp', 0)} |",
         f"| Other records (indel / SV / symbolic) | {vs.get('kind_other', 0)} |",
         f"| SNPs sharing POS with another biallelic SNP (split multiallelic) | {vs.get('snp_shared_pos_with_snp', 0)} |",
         f"| SNPs sharing POS only with indel / multiallelic / other records | {vs.get('snp_shared_pos_with_other_only', 0)} |",
         f"| Bad or missing AF/EAS_AF | {vs.get('bad_af', 0)} |",
         f"| Loci dropped: missing GT / non-diploid / bad allele / bad FORMAT | {vs.get('gt_missing', 0)} / {vs.get('gt_non_diploid', 0)} / {vs.get('gt_bad_allele', 0)} / {vs.get('gt_bad_format', 0)} |",
         "", f"Header: `{out['header_1000g']['reference']}`; `{out['header_1000g']['contig22']}`.", "",
         "## 2. Panel rule (G-b) and pools", "",
         f"- Filter (G-a): JPT/EAS A1 folded `EAS_AF`, ALL A2 folded `AF`, threshold 0.01, polymorphic in tier; carrier = minor allele by that frequency.",
         f"- Site policy `{out['params']['site_policy']}`: SNPs whose POS has more than one VCF record are excluded from the pool.",
         f"- All chr22 ClinVar P/LP SNV keys (CHROM:POS:REF:ALT) are excluded from the background pool.",
         f"- Background = the L − R eligible loci with the smallest SHA-256 rank (salt `{out['params']['salt']}`), sorted by position; "
         f"R = {out['params']['reserved_R']} reserved slots at the end, UNASSIGNED in the REAL output.",
         "", "| Tier | eligible by INFO | eligible + polymorphic | dropped (shared POS) | excluded (ClinVar P/LP key) | pool | pool REF-minor |",
         "|---|---|---|---|---|---|---|"]
    for t in TIERS:
        s = ts[t]
        L.append(f"| {t} | {s.get('maf_eligible_by_info', 0)} | {s.get('eligible_polymorphic', 0)} | {s.get('dropped_shared_pos', 0)} | "
                 f"{s.get('excluded_clinvar_plp_key', 0)} | {s.get('pool', 0)} | {s.get('pool_ref_minor', 0)} |")
    L += ["", "## 3. |x_i| per tier × L (background columns; after Guard 1)", "",
          "| Tier | L total | background cols | N before | N after | min | median | mean | max | empty dropped | > w_max (500) | REF-minor cols |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for tag, m in out["matrices"].items():
        w = m["weight_after"]
        L.append(f"| {tag.split('_')[0]} | {m['L_total']} | {m['L_background']} | {m['N_before']} | {m['N_after']} | {w['min']} | "
                 f"{w['median']} | {w['mean']} | {w['max']} | {m['n_empty_dropped']} | {m['n_over_wmax']} | {m['ref_minor_columns']} |")
    L += ["", "Guard 2 check (max |x_i| ≤ w_max = 500): " +
          ", ".join(f"{k} {'OK' if m['guard2_max_le_wmax'] else 'FAIL'}" for k, m in out["matrices"].items()), "",
          "## 4. Guard 1 (G-d): empty records removed", ""]
    for tag, m in out["matrices"].items():
        if m["n_empty_dropped"]:
            ids = ", ".join(f"{d['sample']} ({d['pop']}/{d['super_pop']})" for d in m["empty_dropped"])
            L.append(f"- **{tag}**: {m['n_empty_dropped']} removed (N {m['N_before']} → {m['N_after']}): {ids}.")
        else:
            L.append(f"- {tag}: 0 removed.")
    for tag, m in out["matrices"].items():
        if m.get("split_H123_after_balanced_sizes"):
            L.append(f"- {tag}: H1/H2/H3 sizes {m['split_H123_before']} before → {m['split_H123_after_balanced_sizes']} if re-balanced "
                     f"after removal (no sample-to-hospital assignment exists yet; G-l).")
    L += ["", "## 5. ClinVar P/LP SNVs (G-m data; decision not taken here)", "",
          f"- chr22 P/LP SNVs: {gm['n_plp_snv']} ({gm['n_plp_snv_2star']} with ≥ 2 stars); present in 1000G with same "
          f"(POS, REF, ALT): {gm['n_in1000G']} ({gm['n_in1000G_2star']} with ≥ 2 stars); same POS but other allele in 1000G: {gm['n_pos_match_other_allele']}.",
          "- Loci that would enter the tier pool (eligible + polymorphic + site policy) if they were not excluded: " +
          "; ".join(f"{t} {gm[f'in_pool_{t}_all']} (≥ 2 stars {gm[f'in_pool_{t}_2star']})" for t in TIERS) + ".",
          "- Loci with ≥ 1 ALT carrier: " + "; ".join(f"{t} {gm[f'alt_carrier_loci_{t}']}" for t in TIERS) + ".",
          f"- Per locus: `{gm['loci_csv']}`; per gene: `{gm['per_gene_csv']}`.", ""]
    G = gm["genes"]
    cols = ["snv_all", "snv_2star", "in1000G_all", "in1000G_2star", "pool_JPT_all", "pool_EAS_all", "pool_ALL_all",
            "pool_ALL_2star"]
    L += ["### Per gene: maximum over genes and number of genes with ≥ 20 loci", "",
          "| Count per gene | max over genes | genes with ≥ 20 | genes with ≥ 1 |", "|---|---|---|---|"]
    for c in cols:
        v = [G[g].get(c, 0) for g in G]
        L.append(f"| {c} | {max(v)} | {sum(x >= 20 for x in v)} | {sum(x >= 1 for x in v)} |")
    L += ["", "### Top 15 genes by ≥ 2-star SNVs", "", "| gene | " + " | ".join(cols) + " |",
          "|---|" + "---|" * len(cols)]
    for g in sorted(G, key=lambda x: (-G[x].get("snv_2star", 0), -G[x].get("snv_all", 0), x))[:15]:
        L.append(f"| {g} | " + " | ".join(str(G[g].get(c, 0)) for c in cols) + " |")
    L.append("")
    with open(os.path.join(a.outdir_results, "wp1b_carrier_REAL.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")


# ----------------------------------------------------------------------------------------------- selftest
def selftest(tmp):
    """SYNTHETIC unit tests of the parser and validation rules."""
    ok = 0

    def check(cond, msg):
        nonlocal ok
        if not cond:
            raise AssertionError(msg)
        ok += 1
        print(f"  PASS {msg}")

    n = 3
    check(list(gt_dosage(b"GT", b"0|1\t1|1\t0|0\n", n)[0]) == [1, 2, 0], "fast path 0|1 1|1 0|0")
    check(list(gt_dosage(b"GT", b"0/1\t1/0\t0/0", n)[0]) == [1, 1, 0], "unphased 0/1")
    check(gt_dosage(b"GT", b"./.\t0|0\t0|0", n)[1] == "missing", "./. -> missing")
    check(gt_dosage(b"GT", b"0/.\t0|0\t0|0", n)[1] == "missing", "partial 0/. -> missing")
    check(gt_dosage(b"GT", b"1\t0|0\t0|0", n)[1] == "non_diploid", "haploid 1 -> non_diploid")
    check(gt_dosage(b"GT", b"0/0/1\t0|0\t0|0", n)[1] == "non_diploid", "triploid 0/0/1 -> non_diploid")
    check(gt_dosage(b"GT", b"0X1\t0|0\t0|0", n)[1] == "bad_allele", "0X1 -> bad_allele")
    check(gt_dosage(b"GT", b"10|0\t0|0\t0|0", n)[1] == "bad_allele", "multi-digit allele 10|0 -> bad_allele")
    check(gt_dosage(b"GT", b"2|0\t0|0\t0|0", n)[1] == "bad_allele", "allele 2 in biallelic -> bad_allele")
    check(list(gt_dosage(b"DP:GT", b"5:0|1\t7:1|1\t3:0|0", n)[0]) == [1, 2, 0], "FORMAT=DP:GT strict path")
    check(gt_dosage(b"DP", b"5\t7\t3", n)[1] == "bad_format", "FORMAT without GT -> bad_format")
    check(gt_dosage(b"GT", b"0|1\t0|0", n)[1] == "sample_count_mismatch", "sample count mismatch")
    check(classify(b"A", b"G") == "snp" and classify(b"A", b"A") == "other" and classify(b"N", b"A") == "other"
          and classify(b"A", b"*") == "other" and classify(b"A", b"C,G") == "multiallelic_snp", "classify alphabet / REF==ALT / *")
    check(fold(0.5) == 0.5 and not fold(0.5) < 0.01 and fold(0.995) < 0.01, "fold: AF=0.5 not rare, AF=0.995 rare")
    for bad in ("1.2", "-0.1", "0.1,0.2", ""):
        try:
            parse_freq(bad)
            check(False, f"parse_freq should reject {bad!r}")
        except VcfError:
            check(True, f"parse_freq rejects {bad!r}")
    try:
        check_1000g_header(["##reference=GRCh38", "##contig=<ID=22,assembly=b37,length=51304566>"])
        check(False, "wrong build should raise")
    except VcfError:
        check(True, "1000G header GRCh38 rejected")
    try:
        check_1000g_header(["##reference=hs37d5", "##contig=<ID=22,assembly=b37,length=50818468>"])
        check(False, "wrong contig length should raise")
    except VcfError:
        check(True, "1000G header with GRCh38 chr22 length rejected")
    try:
        check_clinvar_header(["##reference=GRCh38"])
        check(False, "ClinVar GRCh38 should raise")
    except VcfError:
        check(True, "ClinVar header GRCh38 rejected")

    # end-to-end on a tiny VCF: 4 JPT + 2 CHB (EAS) + 2 GBR
    samples = [("J1", "JPT", "EAS"), ("J2", "JPT", "EAS"), ("J3", "JPT", "EAS"), ("J4", "JPT", "EAS"),
               ("C1", "CHB", "EAS"), ("C2", "CHB", "EAS"), ("G1", "GBR", "EUR"), ("G2", "GBR", "EUR")]
    hdr = ["##fileformat=VCFv4.1", "##reference=ftp://x/hs37d5.fa.gz", "##contig=<ID=22,assembly=b37,length=51304566>",
           "#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\t" + "\t".join(s[0] for s in samples)]

    def rec(pos, ref, alt, af, eas, gts, filt="PASS", fmt="GT", rid="."):
        return f"22\t{pos}\t{rid}\t{ref}\t{alt}\t100\t{filt}\tAC=1;AF={af};EAS_AF={eas};AMR_AF=0\t{fmt}\t" + "\t".join(gts)

    z = ["0|0"] * 8
    lines = [
        rec(100, "A", "G", 0.001, 0.001, ["0|1"] + z[1:]),                       # rare, ALT minor, J1 carrier
        rec(200, "C", "T", 0.999, 0.999, ["1|1", "0|1"] + ["1|1"] * 6),          # REF minor: J2 (0|1) carrier
        rec(300, "G", "A", 0.001, 0.001, ["0|1"] + z[1:], filt="LowQual"),      # non-PASS
        rec(400, "G", "A", 0.001, 0.001, ["0|1"] + z[1:]),                       # split multiallelic (shared POS)
        rec(400, "G", "T", 0.001, 0.001, z[:1] + ["0|1"] + z[2:]),
        rec(500, "T", "C", 0.001, 0.001, ["./."] + z[1:]),                       # missing -> dropped
        rec(600, "A", "C", 0.5, 0.5, ["0|1"] * 8),                               # AF = 0.5 -> not rare
        rec(700, "A", "T", 0.001, 0.0, z[:6] + ["0|1", "0|0"]),                  # rare, monomorphic in EAS
        rec(800, "C", "G", 0.001, 0.001, z[:4] + ["0|1"] + z[5:]),               # ClinVar key -> excluded from pool
        rec(900, "T", "G", 0.001, 0.001, ["0|1"] + z[1:], fmt="DP:GT") .replace("0|1", "4:0|1").replace("0|0", "4:0|0"),
        rec(1000, "A", "AT", 0.001, 0.001, z),                                    # indel
    ]
    vcf = os.path.join(tmp, "selftest_SYNTHETIC.vcf")
    with open(vcf, "w") as fh:
        fh.write("\n".join(hdr + lines) + "\n")
    clin = {(800, "C", "G"): {"gene": "X", "stars": 2}}
    res = scan(vcf, samples, clin, "t", cap_bg=10, site_policy="drop_any_shared", log=lambda *x: None)
    vs, ts = res["stats"], res["tier_stats"]
    check(vs["records"] == 11 and vs["non_pass"] == 1, "records counted, non-PASS counted")
    check(vs["snp_shared_pos_with_snp"] == 2, "split multiallelic POS 400 detected (2 SNP records)")
    check(vs["gt_missing"] == 1, "missing-GT locus dropped")
    keys = {t: sorted(it[2][0] for it in res["heaps"][t]) for t in TIERS}
    check(keys["JPT"] == [100, 200, 900], f"JPT pool = 100, 200 (REF-minor), 900 (DP:GT); got {keys['JPT']}")
    check(keys["EAS"] == [100, 200, 900], f"EAS pool excludes 700 (monomorphic in EAS), 800 (ClinVar); got {keys['EAS']}")
    check(keys["ALL"] == [100, 200, 700, 900], f"ALL pool; got {keys['ALL']}")
    check(ts["EAS"]["excluded_clinvar_plp_key"] == 1 and ts["ALL"]["dropped_shared_pos"] == 2, "ClinVar key excluded; shared POS dropped")
    it200 = [it for it in res["heaps"]["JPT"] if it[2][0] == 200][0]
    car = np.unpackbits(it200[7])[:4]
    check(it200[3] is False and list(car) == [0, 1, 0, 0], "REF-minor orientation: 1|1 -> 0, 0|1 -> 1")
    check(res["cv_seen"][(800, "C", "G")]["alt_carriers_EAS"] == 1, "ClinVar locus carriers recorded")
    print(f"[selftest SYNTHETIC] {ok} checks passed")


# ----------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vcf")
    ap.add_argument("--panel")
    ap.add_argument("--clinvar")
    ap.add_argument("--outdir-data")
    ap.add_argument("--outdir-results")
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--reserved", type=int, default=64, help="R reserved spike-in slots per panel (provisional)")
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--salt", default="WP1b-panel-v1")
    ap.add_argument("--site-policy", choices=["drop_any_shared", "keep"], default="drop_any_shared")
    ap.add_argument("--date", default="2026-12-01")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        with tempfile.TemporaryDirectory() as tmp:
            selftest(tmp)
        return
    for need in ("vcf", "panel", "clinvar", "outdir_data", "outdir_results"):
        if not getattr(a, need):
            ap.error(f"--{need.replace('_', '-')} is required")
    t0 = datetime.datetime.now()
    panel_rows = read_panel(a.panel)
    cv_hdr, clinvar, cv_counts = load_clinvar(a.clinvar)
    print(f"[*] ClinVar {cv_hdr['fileDate']}: chr22 P/LP records {cv_counts['plp_records']}, P/LP SNVs {len(clinvar)}")
    res = scan(a.vcf, panel_rows, clinvar, a.salt, max(a.L) - a.reserved, a.site_policy)
    print(f"[*] scan done in {(datetime.datetime.now() - t0).total_seconds():.0f} s")
    out = build_outputs(res, a, clinvar, cv_hdr, cv_counts)
    out["inputs"] = {"vcf": os.path.relpath(os.path.abspath(a.vcf), REPO), "vcf_md5": md5_file(a.vcf),
                     "panel": os.path.relpath(os.path.abspath(a.panel), REPO), "panel_md5": md5_file(a.panel),
                     "clinvar": os.path.relpath(os.path.abspath(a.clinvar), REPO), "clinvar_md5": md5_file(a.clinvar)}
    out["software"] = {"python": platform.python_version(), "numpy": np.__version__,
                       "script": os.path.relpath(os.path.abspath(__file__), REPO), "script_sha256": sha256_file(__file__),
                       "runtime_s": round((datetime.datetime.now() - t0).total_seconds(), 1)}
    write_report(out, a)
    print(f"[*] wrote {a.outdir_results}/wp1b_carrier_REAL.md and {a.outdir_data}/manifest_REAL.json "
          f"({out['software']['runtime_s']} s)")


if __name__ == "__main__":
    try:
        main()
    except VcfError as e:
        sys.exit(f"ERROR: {e}")
