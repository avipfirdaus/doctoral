# Literature-review plan: privacy-preserving genomic data

**Date:** 2026-10-14  
**Scope:** Field review, not a publication-corpus review. Time range: 2008–2026, with foundational earlier work cited only when necessary.

## Questions
1. What privacy threats are specific to genomic data (re-identification, membership inference, kinship leakage, phenotype inference, cross-dataset linkage)?
2. What technical approaches are supported by primary research: controlled access/trust environments, de-identification and aggregate release, differential privacy, secure multiparty computation/homomorphic encryption, federated analysis, and trusted execution environments?
3. What are the demonstrated privacy–utility–cost trade-offs, and which claims have attack evidence or empirical validation?
4. What governance and data-sharing frameworks complement technical methods?
5. What limitations, disagreements, and research priorities remain?

## Sources and method
- Prioritize peer-reviewed papers, preprints with primary experiments, official GA4GH/National Academies/NIH documentation, and publicly available reference implementations where relevant.
- Search Semantic Scholar, OpenAlex, PubMed, arXiv/alphaXiv, and official standards pages; use web retrieval for current standards/docs.
- Exclude commentary-only sources when a primary paper or authoritative standard covers the same claim.
- Verify URLs and citation support in a separate verifier pass; run an adversarial reviewer pass and repair fatal issues.

## Expected sections
1. Executive summary
2. Threat model and why genomes are unusually difficult to protect
3. Taxonomy of protections and evidence
4. Evidence-backed trade-offs and attacks
5. Consensus, disagreements, and gaps
6. Research agenda / next experiments
7. Sources

## Task ledger
| Task | Owner | Status |
|---|---|---|
| Plan and workspace check | Lead | done |
| Broad primary-literature triage | Researcher | done |
| Standards/governance and current official documentation | Lead | done |
| Draft synthesis | Lead | done |
| Citation and URL audit | Verifier | done |
| Claim-coverage review | Reviewer | done (no FATAL; MAJOR repairs applied) |
| Final artifact and provenance verification | Lead | done |

## Verification log
| Check | Status | Evidence |
|---|---|---|
| Plan file written | verified | `outputs/.plans/privacy-preserving-genomic-data.md` |
| CHANGELOG presence checked | verified | no `CHANGELOG.md` in workspace |
| Primary source ledger written | verified | `outputs/.drafts/privacy-preserving-genomic-data-research-primary.md` |
| Citation-audited draft written | verified | `outputs/.drafts/privacy-preserving-genomic-data-cited.md` |
| Reviewer pass | verified | `outputs/.drafts/privacy-preserving-genomic-data-review.md`; no FATAL issues, MAJOR repairs applied |
| Final Markdown and provenance exist | verified | `outputs/privacy-preserving-genomic-data.md`; `outputs/privacy-preserving-genomic-data.provenance.md` |
