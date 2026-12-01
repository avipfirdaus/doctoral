# Provenance — privacy-preserving genomic data

**Date:** 2026-10-14  
**Canonical artifact:** `outputs/privacy-preserving-genomic-data.md`  
**Status:** verified artifact existence and post-review repair checks; **not** an independent reproduction of cited experiments.

## Scope and selection

Field-level selected evidence review, 2008–2026. Priority was given to primary attack/method studies with empirical evaluation, plus official NIH and GA4GH policy pages. This is not a systematic review.

## Sources consulted

| Source family | Consulted | Accepted in canonical review | Notes |
|---|---:|---:|---|
| Primary genomic privacy attacks | 6 | 5 | Homer; Gymrek; Beacon attacks; familial search. One additional Beacon paper was triaged but not cited in the concise canonical synthesis. |
| Differential privacy GWAS studies | 3 | 1 | Johnson & Shmatikov is cited; Uhler et al. and Simmons et al. remain in the primary ledger as supporting coverage. |
| HE/MPC/TEE genomic studies | 6+ | 5 | Lu; Cho 2018; Blatt; Koçkan; Bonte. |
| Federated genomic studies | 5 | 4 | SF-GWAS; FAMHE; iPRIVATES; COLLAGENE. |
| Official governance/standards pages | 4 | 3 | NIH GDS overview; GA4GH Data Privacy and Security Policy; GA4GH DSIP. |
| Review/commentary sources | several | 0 for result claims | Used only for orientation; excluded from evidentiary claims. |

## Accepted sources

The canonical review cites 18 numbered sources: 14 core attack, computational, and policy sources plus Bonte et al. (2018), Froelicher et al. (2021), Wu et al. (2021), and Li et al. (2023) [COLLAGENE; dikoreksi 2026-11-25 audit WP3, Li adalah penulis pertama]. Direct URLs are in its Sources section.

## Rejected or not used for result claims

- General review articles, including Aherrahrou et al. (2024), were not used for empirical result claims.
- Search results without a stable primary-paper/policy URL were not accepted.
- Broad Semantic Scholar results were unavailable because the anonymous relevance endpoint was rate-limited; they were not used as sole evidence.
- Broad OpenAlex results were treated as discovery metadata, not source evidence.

## Verification status

| Check | Status | Evidence |
|---|---|---|
| Primary-study triage | verified | `outputs/.drafts/privacy-preserving-genomic-data-research-primary.md` |
| Citation and URL audit | verified with access caveats | `outputs/.drafts/privacy-preserving-genomic-data-cited.md` |
| Adversarial claim review | verified | `outputs/.drafts/privacy-preserving-genomic-data-review.md` |
| FATAL issues | none found | reviewer verdict: no FATAL contradiction/misattribution |
| MAJOR issues | repaired | canonical review narrows scope, removes unsupported phenotype/reconstruction attack claims, adds comparative/federated studies, and labels 410k result as a single-paper benchmark |
| Independent experimental replication | not run | no code/benchmark reproduction was performed |
| NIH page direct content fetch | blocked | HTTP 403 in available fetcher; official URL retained and claim kept high-level |

## Intermediate research files used

- `outputs/.plans/privacy-preserving-genomic-data.md`
- `outputs/.drafts/privacy-preserving-genomic-data-research-primary.md`
- `outputs/.drafts/privacy-preserving-genomic-data-draft.md`
- `outputs/.drafts/privacy-preserving-genomic-data-cited.md`
- `outputs/.drafts/privacy-preserving-genomic-data-review.md`

## Corpus gaps

Not applicable: this was a field review rather than a lab/PI/author publication-corpus review.

## Known limitations

The review is selective rather than systematic; it does not independently reproduce attacks, cryptographic runtime, or privacy guarantees in deployed systems. Some direct publisher/PMC/NIH pages could not be fully rendered by the available fetcher, though stable bibliographic/policy URLs were retained and the verifier documented the access caveats.
