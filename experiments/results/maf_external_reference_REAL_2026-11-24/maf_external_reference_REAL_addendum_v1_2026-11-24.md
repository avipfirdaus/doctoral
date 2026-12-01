# Addendum v1 to `maf_external_reference_REAL.md` (24 Nov 2026)

**Label: REAL.** This addendum narrows the conclusions of `maf_external_reference_REAL.md`. It changes no number, and the
original file, the JSON, the logs and the script are untouched. It follows up two reviews:
- `internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md`, the review of this result (KRITIS 1, PENTING 1–5, MINOR).
- `internal_review/reviews/review_PR2_v4_v1_2026-11-24.md` (REV5), mandatory fixes 1–4.

Where the original and this addendum differ, the wording below applies.

## 0. Review status and follow-up

| Review finding | Follow-up | Status |
|---|---|---|
| KRITIS 1: CHROM/build not checked by the code; duplicate handling | Wording narrowed to exact POS/REF/ALT match (§1 below) | **Code not changed.** A new script version that validates CHROM/assembly, keys on (CHROM, POS, REF, ALT) and counts duplicates explicitly needs approval and a re-run |
| PENTING 1: not found ≠ absent or false | "Two explanations" and the "strong hint" about sample overlap withdrawn (§2) | Done in wording |
| PENTING 2: Pearson is not a bias test | Original §5.1 replaced (§3) | Done in wording. Signed MAF difference near 1% not yet computed |
| PENTING 3: |x_i| difference not causal | Original §4 cause sentence replaced (§4) | Done in wording. Paired shared-locus analysis not yet run |
| PENTING 4: denominators | Table with separate categories (§1) | Done, numbers from the JSON |
| PENTING 5: independence, cohort size, licence | §5 | Done in wording; overlap and licence version [PERLU VERIFIKASI] |
| MINOR: exome "coverage", validation of AF/AC/AN | §6 | Wording only |

## 1. Matching and denominators (KRITIS 1, PENTING 4), replaces §1 and the §3 wording on "absent"

- **Matching rule in the code:** a match is an exact POS:REF:ALT key on single-character REF/ALT, plus `FILTER == PASS` and AN > 0 for "usable".
- **What the code does not check:**
  - CHROM and genome build. The inputs are chr22 GRCh37 by file name and header (`##contig=<ID=22,…,assembly=gnomAD_GRCh37>`), but no record is validated.
  - The 1000G side keeps the last duplicate key; the gnomAD side keeps the first, before the PASS check.
  - `duplicate_matches_ignored = 0` covers matched gnomAD duplicates only.
- **Status categories, as % of the pool.** The numbers come from `per_tier_pool` in the JSON. "Usable" = PASS with AF and AN > 0, using AF_eas for A1 and AF for A2.

| Pool | Not found | Found, non-PASS | PASS, no usable AF/AN | Usable | Rare → not rare (usable only) |
|---|---|---|---|---|---|
| JPT A1 (51,673) | 21,421 (41.5%) | 1,638 (3.2%) | 1 | 28,613 (55.4%) | 2,747 / 28,613 (9.6%) |
| EAS A1 (198,241) | 84,244 (42.5%) | 5,624 (2.8%) | 4 | 108,369 (54.7%) | 5,025 / 108,369 (4.6%) |
| ALL A2 (880,724) | 347,162 (39.4%) | 19,783 (2.2%) | 0 | 513,779 (58.3%) | 9,909 / 513,779 (1.9%) |

- The last column is **one direction only**: rare by 1000G, but not rare by gnomAD. The pools contain only loci that are rare by 1000G, so the reverse direction was not measured.
- "37–45% absent" in the original mixed two categories:
  - Not found proper is 36.8–44.1% across the reported rows.
  - Not usable is up to 45.3%, because it also counts non-PASS and missing AF/AN.

## 2. Loci not found (PENTING 1), replaces the interpretation in §1

- A missing exact match does **not** mean AF = 0, a validated rare variant, or a false call in 1000G.
- A sites VCF lists observed variants only. A missing match can come from many causes, and this analysis does not separate them:
  - non-observation, coverage or callability, QC;
  - variant representation, build;
  - an error in either source.
- The original sentences are withdrawn: "two explanations", and "if 1000G samples were in gnomAD, all singletons should appear … strong hint". Joint re-calling, QC, partial overlap and technology differences can all remove a variant even when the same person is included.
- The MAC breakdown in the original §1 (not-found loci are mostly 1-copy loci) is a description, not a cause.

## 3. Correlation (PENTING 2), replaces §5 point 1

- **Original:** "Jadi A1/A2 tidak bias secara sistematis. Perbedaan yang ada adalah variasi sampling pada hitungan kecil."
- **Read instead:** Pearson 0.9925 (Spearman 0.887) between 1000G EAS_AF and gnomAD AF_eas covers 681,864 exact-match usable SNPs. It uses ALT AF over the whole frequency range.
- That is descriptive consistency on matched loci only, **not** a test of bias:
  - A correlation this high can coexist with systematic differences.
  - It excludes the missing loci.
  - It does not measure agreement near the 1% cut-off.
  - The "rare" subset (0.9972) also uses ALT AF, which is near 1 at REF-minor loci.
- The status changes in §1 are not attributed to sampling alone.
- **Not yet done:** signed MAF differences, a calibration plot near 1%, a two-direction status table on the same loci, and uncertainty by AN bin.

## 4. Weights |x_i| (PENTING 3), replaces the cause sentence in §4

- **Original:** "|x_i| kira-kira 2× lebih besar. Penyebabnya, pool eksternal membuang terutama singleton".
- **Read instead:** panels drawn from the E1/E2 pools gave higher median |x_i| than WP1 panels from A1/A2, about 1.6–2.6× across the rows and repeats shown.
  - Example: JPT E2 L = 8192, repeat 0: median 314 vs A2 166; maximum 422 vs 238.
- These are **different panels**: other loci, another seed key, the PASS condition, and possibly another carrier orientation. The cause is **not isolated**. Removal of 1-copy loci is a hypothesis only.
- Maximum 422 is the largest over the five JPT E2 L = 8192 panels tested. It is not a bound for other panels, for queries, or after spike-in.
- Guard 2 must be rechecked on actual query and record weights after the panel and spike-in are fixed, for every a/b.
- The effect on background overlap and ROC was not measured.

## 5. Independence, cohort size, licence (PENTING 5), qualifies §0, §5 and §6

- **EAS size:** gnomAD v2.1.1 genomes EAS ≈ 780 people.
  - Supported by the local median AN_eas of 1,558, which gives ≈ 779 per locus.
  - The v2.1 release note, cited by the review, also gives 780 EAS genomes.
- **`eas_jpn`:** the median AN_eas_jpn of 142 gives ≈ 71 effective people per locus. That is not the cohort total; the review cites 76 jpn exomes from the v2.1 release note [PERLU VERIFIKASI for v2.1.1].
- **Sample overlap:** whether 1000G samples are in gnomAD v2.1.1 genomes or exomes, and which ones, is **[PERLU VERIFIKASI]**. gnomAD is a *different reference whose sample independence is unknown*; do not call it independent.
- **ToMMo 54KJPN:** the original §5.4 says "benar-benar independen" (truly independent). Read it as "a larger Japanese reference whose overlap is not audited".
- **Licence:**
  - The review reports that the terms page it checked did not state CC0.
  - I re-checked the source on 24 Nov 2026: `browser/about/policies/terms.md` in `github.com/broadinstitute/gnomad-browser`, latest commit 2026-05-20. Line 7 says "The primary data from the gnomAD exomes and genomes are available free of restrictions under the Creative Commons Zero Public Domain Dedication".
  - So the current page does state CC0. Whether this version of the terms applies to the v2.1.1 files (server last-modified 2020) is **[PERLU VERIFIKASI]**.
  - The no-re-identification obligation applies in any case.

## 6. Minor points

- "Exomes match 43,559 / 1,055,454 SNPs" counts exact-match records with any FILTER. It says nothing about exome callable coverage.
- AF range, AC/AN consistency and the INFO header are not validated by the script.
- The FORMAT/GT assumptions are inherited from `maf_validation_check.py`; see `maf_validation_REAL_addendum_v2_2026-11-24.md` §4.
- E pools vs A pools (original §3b) compares locus sets. It says nothing about carrier vectors, whose orientation can flip between references.

## 7. G-a (replaces §5 points 1–3; point 4 as qualified in §5 above)

- A1/A2 stay a **proposed baseline**: provisional, chr22 only, not independent, not a clinical validation. E1/E2 are reported alongside as a sensitivity analysis.
- None of this shows that A1/A2 is unbiased or optimal.
- **Sub-decision for @avip:** what to do with 1000G loci that have no usable gnomAD frequency (not found, non-PASS, or missing AF/AN).
  - Proposal, following the review: keep them in the baseline with the label `external_unknown`. Do not impute AF = 0.
  - Run a sensitivity analysis on PASS loci with usable AF/AN only, and report how the composition changes.
- Before the panel is built:
  - Fix the panel rule (label-free, before the split).
  - Add a paired analysis on shared loci with a fixed orientation.
