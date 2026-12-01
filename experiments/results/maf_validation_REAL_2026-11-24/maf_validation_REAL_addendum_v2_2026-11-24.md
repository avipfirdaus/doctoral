# Addendum v2 to `maf_validation_REAL.md` (24 Nov 2026)

**Label: REAL.** This addendum narrows a few claims in `maf_validation_REAL.md`. It does not change any number, and the
original file is left untouched as a historical record (CLAUDE.md §5D.5). It follows the "Perbaikan wajib" list in the
Codex review `internal_review/reviews/review_PR2c_v1_2026-11-24.md` (KRITIS 1, PENTING 2–4, MINOR 1). Where the original
and this addendum differ, the wording below applies.

**v2 (24 Nov 2026):** v1 is archived at `_archive/experiments/results/maf_validation_REAL_2026-11-24/`. Following review REV5
(`internal_review/reviews/review_PR2_v4_v1_2026-11-24.md`), v2 updates the gnomAD review status (§6) and states that
JPT ⊂ EAS_AF is an inference (§2). §1 and §3–5 are unchanged from v1.

## 1. Filter definitions (KRITIS 1)

The filters that were actually run (`maf_validation_check.py`, `build_pools`, identical to WP1) are:

| Code | Rule as run |
|---|---|
| A1 | `min(EAS_AF, 1 − EAS_AF) < 0.01` (EAS_AF from INFO) and the locus is polymorphic in the tier |
| A2 | `min(AF, 1 − AF) < 0.01` (AF from INFO) and the locus is polymorphic in the tier |
| B | `min(f_tier, 1 − f_tier) < 0.01` and polymorphic in the tier |
| C | `min(f_tier, 1 − f_tier) ≤ 0.02` and polymorphic in the tier |

**Carrier orientation:**
- The carrier allele is the minor allele according to the filter's own reference: EAS_AF for A1, AF for A2, the tier frequency for B and C.
- It is fixed once per locus, and every patient and query uses the same orientation.

| Minor allele by the reference | 0/0 | 0/1 | 1/1 |
|---|---|---|---|
| ALT (f < 0.5) | 0 | 1 | 1 |
| REF (f > 0.5) | 1 | 1 | 0 |

- A raw filter `EAS_AF < 0.01` / `AF < 0.01` is a **different** filter: it would drop the REF-minor loci counted in §3 (for example 228 in JPT A1 and 525 in ALL A2).
- Wherever the original text writes "`INFO/EAS_AF` minor < 0.01" or "EAS_AF<0.01", read it as the folded rule above. This includes the G-a wording in §6.

## 2. Provenance of INFO (PENTING 2), replaces the wording of §1 conclusion and §6 point 2

- **Original:** "INFO/AF is computed from the 2,504 samples … INFO/EAS_AF from the 504 EAS samples".
- **Read instead:** INFO/AC equals the recount at every locus, and AF/EAS_AF agree within print rounding. This is **consistent with** INFO having been computed from the same samples and is strong empirical evidence.
- What it does not show:
  - The provenance of INFO was not checked against primary 1000G documentation.
  - The tolerance of half a unit in the last printed decimal is loose for values printed with few decimals.
- The practical conclusion is unchanged: A1/A2 are **not independent references**.
- For JPT, EAS_AF presumably includes the 104 JPT samples themselves (JPT ⊂ EAS in the sample panel). This is an inference consistent with the data; the primary provenance was not checked.

## 3. Replication (PENTING 4), replaces the first sentence of §0

- **Original:** "Pool keempat filter dan panel acak WP1 … dibangun ulang persis".
- **Read instead:** 120 of 120 WP1 summary rows match on the compared fields: pool_size, min, median, mean (rounded), max, empty, gt_wmax.
- That is agreement of summaries, **not** proof that the same panel loci or the same per-person vectors were rebuilt. Different panels can share the same summary.
- The per-locus comparisons in §2 are comparisons of **pools**, not of panels.

## 4. Parser scope (PENTING 3)

`dosage`, `pass1` and `pass2` assume the layout of this VCF:
- GT is the first FORMAT field.
- Calls are diploid and biallelic, with the two allele characters at positions 0 and 2.

What is not validated explicitly:
- The FORMAT order, the separator (`|` vs `/`), and the field delimiters.
- The base alphabet of REF/ALT. SNPs are selected only by length 1.

Consequences:
- "0 non-standard calls" is a statement about this file under those assumptions. It does not prove that every call is `a|b`.
- A partly missing GT is treated as fully missing.
- Do not reuse the script on another VCF without explicit FORMAT/GT validation, or without switching to a tested VCF parser.

## 5. MAC units (MINOR 1), §4

- MAC counts **allele copies** of the carrier allele in the tier, not people.
- "Singleton" means 1 copy, and therefore 1 carrier. "Doubleton" means 2 copies: one homozygote or two heterozygotes.
- "±86% of slots are carried by only 1–2 JPT people" should read: in the JPT A1 panel (L = 8192, repeat 0), about 86% of loci have ≤ 2 copies and therefore ≤ 2 carriers.
- "> 50 copies in ALL" means a frequency of at least about 1% of 5,008 alleles. Such a locus is not rare in ALL, but not automatically "common".

## 6. G-a (PENTING 2), replaces §6 point 4

Recommendation (provisional, chr22 only):
- JPT and EAS use A1. ALL uses A2. Both are written as folded rules, with the locus polymorphic in the tier and the carrier being the minor allele by that reference.
- This is an operational choice based on resolution and ancestry fit. It is not a clinical validation and not an independent reference.
- These data do not show that A1/A2 is best by discriminative power; that is tested in WP4a.

External reference:
- See `experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL.md` and its addendum `maf_external_reference_REAL_addendum_v1_2026-11-24.md`. That gnomAD v2.1.1 check is a sensitivity analysis.
- It **was reviewed** on 24 Nov 2026 (`internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md`). Its conclusions were narrowed in that addendum; the code findings (CHROM/build validation) are still open.
- The gnomAD check does not show A1/A2 to be unbiased or optimal.
- Sub-decision for @avip: 1000G loci without a usable gnomAD frequency. Proposal: keep them, labelled `external_unknown`, and run a PASS-only sensitivity analysis.
- §5 of the original ("no new download") was superseded later the same day, when @avip approved the gnomAD download (task Q6).
