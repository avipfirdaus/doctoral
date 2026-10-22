# Draft plan — `genomic-similar-patient-fhe`

## Proposed title
**Privacy-Preserving Similar-Patient Search over Genomic Data with Fully Homomorphic Encryption: A Design Synthesis and Research Agenda**

## Target artifact
`papers/genomic-similar-patient-fhe.md` — paper-style Markdown draft. The Related Work section will be in English and target approximately 800 words.

## Structure
1. Title
2. Abstract
3. Problem Statement
4. Related Work (≈800 English words)
5. Method / Design Synthesis
6. Evidence and Proposed Evaluation
7. Limitations
8. Conclusion
9. Sources appendix (direct primary-source URLs)

## Key claims to make (bounded)
- Genomic records are unusually sensitive and the search task has two confidentiality targets: the cohort database and the query genome/phenotype.
- FHE permits computation over ciphertexts, but an FHE-only similar-patient system must explicitly address encrypted top-*k* selection, approximate comparisons, ciphertext packing, and leakage from outputs/access patterns.
- Existing work provides relevant but incomplete building blocks: encrypted genomic computation/search, secure string matching, secure cohort/query systems, and encrypted nearest-neighbor retrieval. This is a synthesis claim, not a claim that no prior system exists.
- Proposed contribution is a **design and evaluation blueprint**, not a deployed or benchmarked implementation; no performance results will be claimed.

## Source material to draw from
- Ishimaki et al., *Privacy-Preserving String Search for Genome Sequences using Fully Homomorphic Encryption* (2016), Semantic Scholar record: https://www.semanticscholar.org/paper/6ed9c194826496d1328d8e9d484ab8e243814572
- BEDCrypt, *Privacy-preserving interval analytics with homomorphic encryption* (2026), arXiv:2602.21994: https://arxiv.org/abs/2602.21994
- CIPHERMATCH, *Accelerating Homomorphic Encryption-Based String Matching* (2025), arXiv:2503.08968: https://arxiv.org/abs/2503.08968
- TETRIS, *Composing FHE Techniques for Private Functional Exploration Over Large Datasets* (2024), arXiv:2412.13269: https://arxiv.org/abs/2412.13269
- S3PHER, *Secure and Searchable System for Patient-driven HEalth data shaRing* (2024), arXiv:2404.11372: https://arxiv.org/abs/2404.11372
- Additional primary sources will be retrieved before drafting for FHE primitives, encrypted genomic analyses, and private similarity/top-*k* techniques.

## Verification log
| Item | Verification criterion | Status before drafting | Evidence / action |
|---|---|---|---|
| FHE primitive description | Cite a primary cryptography paper or authoritative primary scheme paper; avoid security claims beyond its stated model. | Pending | Retrieve a scheme source (e.g., CKKS/BFV family) and cite directly. |
| Prior genomic FHE work | Verify title/year/task from paper record or full text. | Partly verified | Ishimaki 2016 record; BEDCrypt/CIPHERMATCH/TETRIS/S3PHER arXiv metadata retrieved. Read primary text before relying on details. |
| Related-work gap | Phrase as scoped synthesis; check against retrieved sources for direct end-to-end similar-patient search claim. | Pending | Verify representative works and state uncertainty. |
| Architecture figure | Must be conceptual and labeled “proposed”; Mermaid source embedded in draft. | Planned | No empirical provenance required; it is an author-designed schematic. |
| Quantitative comparison table | Include only sourced, definition-compatible values; otherwise use qualitative capability matrix with citations. | Planned | No benchmark numbers unless primary sources establish comparable settings. |
| Experiments | No results without executed artifacts. | Verified constraint | Provide a preregistered-style proposed protocol and placeholders only. |

## Draft-safety sweep
Before delivery: search the draft for absolute/superlative language and unsupported numerics; replace with qualified language or remove. Confirm all citations map to URLs in the Sources appendix and that the final draft exists at the requested path.
