# WP6d - Independent review of the C1 v3 manuscript patch (2026-12-12)

**Reviewer:** Copilot, independent reviewer (not the patch author).
**Verdict:** **TERIMA DENGAN REVISI** - no critical issue; two items remain before submission.
**Scope:** `papers/C1_master_2027/C1_master_v3_2026-12-07.tex`, its `README.md` and `references_v2_2026-12-07.bib`, prior review `review_WP6c_C1_manuscript_v3_v1_2026-12-07.md`, WP6d patch brief, generated v5 tables/Fig. 1, and LEAK2 results/review.
**Restriction honored:** This report is the only file created. The manuscript, README, bibliography, experiment outputs, and repository history were not changed.

## Summary

The patch resolves the prior review's core framing and model-description concerns: it compares Jaccard against calibrated shared-variant counting, explains the KH's per-record leakage on other hospitals' records, adopts the v5 table/Fig. 1 assets, and qualifies the synthetic Paillier experiment. The main remaining content issue is the LEAK2 seed-minimum summary at manuscript line 158: `19--44%` omits a reported JPT/L=4096 minimum of 91.9%. The abstract also exceeds the patch brief's limits under a reproducible plain-text count (112 words and more than seven numerical elements).

## Findings

### Mayor A - TUNTAS

At lines 55 and 140, the abstract and evaluation now say that shared-variant counting ranks similarly to Jaccard, report `|Delta AUC| <= 0.010`, and state that a count threshold calibrated like Jaccard reaches comparable operating points. The JPT L=8192 comparison (`0.71/0.43` vs. `0.69/0.41`) is appropriately distinguished from the fixed `c_i >= 1` comparison. The conclusion at line 163 no longer presents Jaccard as having superior ranking power. The reported values are consistent with the WP6a baseline JSON and the v5 table-number JSON.

### Mayor B - SEBAGIAN

The text at lines 91 and 158 correctly replaces the former "unquantified" characterization with the exposed quantity `V_i = (a+b)c_i - a|x_i|`, describes the solution spacing, identifies the tier-maximum prior as an oracle, and states the exact two-distinct-threshold result without claiming a new attack. The measured median uniqueness of 100% for every tier x L row is supported by LEAK2.

However, the parenthetical `seed minimum 19--44% when a+b is below that maximum` is incomplete/misleading as a summary of the table. LEAK2 reports minima of 91.9% (JPT, L=4096), 44.4% (JPT, L=8192), 100% (both EAS rows), 19.2% (ALL, L=4096), and 22.0% (ALL, L=8192). The lower `a+b` condition occurs in two JPT/L=4096 seeds as well as in other rows, so the 19--44% range does not describe all affected configurations. Replace it with the complete minima, or a narrower unambiguous statement such as "the lowest observed seed minimum was 19.2% (ALL, L=4096)." Source: LEAK2 report section 5 and its JSON `summary[*].tiermax_unique_pct` / `seeds_apb_ge_tiermax`.

## Prior WP6c findings

### Mayor items

| Item | Status | Manuscript location | Review |
|---|---|---:|---|
| M1 - System model and other-hospital records | TUNTAS, with Mayor B qualifier above | 47, 91, 158 | Fig. 1 v5 and line 91 now agree that all three hospitals encrypt their records under the KH public key, and the cloud-KH non-collusion assumption is clear. |
| M2 - Avoiding score exposure | TUNTAS | 163 | The conclusion explicitly contrasts clinician exposure under Paillier with KH exposure under BFV. |
| M3 - Shimizu binary-check distinction | TUNTAS | 158 | The NIZK distinction is attributed to Shimizu; no unsupported absence claim was added. |
| M4 - BFV headroom | TUNTAS | 140 | The `8--12` / `13--16` bit ranges are retained with the edge/spike-in distinction. |
| M5 - Paillier timing labels | TUNTAS | 55, 144 | Online timing is distinguished from single-use precomputation and includes decryption where stated. |
| M6 - Shared-count baseline and strict policy | TUNTAS | 140, 158 | The new calibrated `c_i >= k*` comparison resolves the original framing issue (Mayor A). |
| M7 - Abstract density and limits | SEBAGIAN | 54-56 | The abstract has 112 whitespace tokens after stripping comments, expanding `\lat{}` and `\emph{}`, removing TeX commands/delimiters, and treating `~` as a space. It also contains at least eight distinct numeric elements (the simple digit-token count is 10). Both exceed the patch brief's limits of 110 words and seven numbers. |
| M8 - "RS" terminology | TUNTAS | 70, 91, 153, 158 | The manuscript uses KH/hospital terminology; no stale "RS" wording was found. |

### Minor items

| Item | Status | Manuscript location | Review |
|---|---|---:|---|
| m1 - ClinVar 5/6 ceiling | TUNTAS | 137, 158 | The planted-pair expectation is stated and carried into Discussion. |
| m2 - Invalid-run counts | TUNTAS | 150, 163 | Counts are presented as runs/classes, not conflated with unique queries. |
| m3 - Exactness context | TUNTAS | 153 | Exact decrypted BFV values are compared to plaintext on the stated pairs. |
| m4 - Query-zero scope | TUNTAS | 153 | The claim is restricted to loci polymorphic in the database. |
| m5 - Strict-policy probes | TUNTAS | 118, 158 | The text distinguishes blocked `c_i <= 1` probes from `c_i >= 2` group testing and positive padding. |
| m6 - PatDiscover depth | TUNTAS | 86 | BFV and CKKS depth ranges are retained. |
| m7 - Synthetic label | TUNTAS | 55, 65, 137, 158, 163 | The spike-in is consistently labelled SYNTHETIC against REAL 1000G background. |
| m8 - Paillier message sizes | TUNTAS | 121 | `768 B each` is separated from `3.0/6.0 MiB per query`. |
| m9 - Conclusion data label | TUNTAS | 163 | The conclusion says controlled synthetic spike-in on real carrier vectors. |
| m10 - Abstract Paillier party/timing | TUNTAS | 55, 144 | The abstract says Paillier exposes exact scores to the clinician; the timing text separates online and precomputation. |
| m11 - Security parameter and measurement wording | TUNTAS | 113, 121, 144, 158 | The recorded security/timing context is present; the structured-randomness limitation is identified. |
| m12 - Beacon privacy-utility citation | TUNTAS | 158 | The trade-off statement is supported by the cited beacon work. |
| m13 - Guard 2 necessary bounds | TUNTAS | 110 | Both `a <= 32` and `b-a <= 65` are given for `t=65537`, avoiding the former necessary-vs-sufficient ambiguity. |
| m14 - Notation and SlotSum | TUNTAS | 113, generated tables | Bold vectors and the SlotSum notation are consistent with the prior review. |
| m15 - Table references | TUNTAS in source | 140, 144 | Cross-references use `Table~\ref`; printed Roman numerals remain compilation-dependent. |
| m16 - Bibliography flags | TUNTAS, compile check open | Bibliography | `[PERLU VERIFIKASI]` notes are absent. `jagadeesh2019` still has the DOI in both `doi` and `note`; whether IEEEtran prints it twice was not verifiable without compilation. |
| m17 - README compilation instructions | TUNTAS | README | Compilation is directed to the manuscript folder and required packages/assets are documented. |
| m18 - Number rounding | No action required | - | No new rounding issue found. |

### REV31 generator follow-ups carried forward

| Item | Status | Review |
|---|---|---|
| m1 - Conditional disagreement rates | TUNTAS | The manuscript reports pooled disagreement rates and does not mislabel them as class-conditional rates. |
| m2 - T2 width / overfull box | OPEN - compilation required | The stored estimate is 508.7 pt against 515.52 pt; no TeX engine is available to verify the rendered table. |
| m3 - F1 upload/encryption wording | TUNTAS | The v5 asset is present and matches the system model. |
| m4 - JSON key and temporary paths | TUNTAS | REV32 records the intended key rename; these are not printed as manuscript claims. |
| m5 - F3 nested `P` subscript | PARTIAL | REV32 records the `P` in `r^{n_P}` at 4.61 pt in the unchanged v4 F3. It is legible but remains a cosmetic follow-up. |

## New or changed quantitative claims

| Claim | Source and check |
|---|---|
| Abstract AUC `0.675--0.896`; EAS N=504; BFV `12.45 s`; Paillier `3.91 s` online including decryption and `222.8 s` single-use precomputation | `c1_tables_numbers.json`, T2 and T3B, EAS L=8192; values match. |
| Up to `76.7%` of query alleles proven in the KH's ALL database | `c1_figures_numbers.json`, F4, one-of-three KH case; matches the reported 76.69% rounded to one decimal place. |
| Shared-count AUC `0.669--0.888`, `|Delta AUC| <= 0.010`, `k*=1` on EAS/ALL, and JPT L=8192 `0.71/0.43` vs. `0.69/0.41` | WP6a baseline JSON and `c1_tables_numbers.json` T2-baseline; values and context match. |
| LEAK2: 100% median uniqueness per tier x L; seed minima and two-threshold result | LEAK2 report section 5: medians and two-threshold result match. The manuscript's `19--44%` seed-minimum summary does not match all row minima; see Mayor B. |
| BFV/Paillier mismatch and invalid-run totals in abstract/conclusion | `c1_tables_numbers.json` T2/T4 and source outputs cited by the prior review; no changed value mismatch found. |

## Editorial and artifact checks

- **Double-blind and internal labels:** No author identity, internal task code, first/novel claim, or "threshold agreed by hospitals" phrase was found in the manuscript prose. The source comment at line 166 is generic and not identifying.
- **Prior-art positioning:** Offset, 1-bit release, norm recomputation, randomized BFV checks, and BFV-vs-additive-HE comparisons remain attributed to prior work. The text explicitly says it proposes no new primitive.
- **Data labels and citations:** REAL/SYNTHETIC labels are consistent. The previous review's 19/19 cite-key match and DOI/URL anchoring in `CLAUDE.md` section 4 remain applicable; this patch does not change the bibliography entries.
- **Paths:** All v5 table inputs and captions, Fig. 1 v5, and Figs. 2-4 v4 referenced by the manuscript/README exist.
- **Page count and bibliography output:** `pdflatex` and `bibtex` are unavailable. The README estimates a 0.1-0.2 page margin after the approximately 30-word patch, but the six-page limit, float placement, T2 overfull box, duplicate DOI rendering, and final PDF metadata remain unverified. No TeX was installed, as instructed.

## Required follow-up

1. Rephrase the LEAK2 seed-minimum range at line 158 so it accurately describes all tier x L rows, or state the single lowest observed seed minimum without implying the 19-44% range is complete.
2. Reduce the abstract to at most 110 words and seven numeric elements under the venue's counting convention.
3. Before submission, compile with the target IEEE template and check page count, T2 width, bibliography DOI duplication, and anonymous PDF metadata.
