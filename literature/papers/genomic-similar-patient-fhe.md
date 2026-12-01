> Dikoreksi 2026-11-25 (audit WP3): Penulis BEDCrypt (Provatas and Georgakopoulos-Soares), kelengkapan judul resmi CIPHERMATCH.

# Privacy-Preserving Similar-Patient Search over Genomic Data with Fully Homomorphic Encryption: A Design Synthesis and Research Agenda

## Abstract

Similar-patient search aims to identify cohort members whose genomic representations resemble a protected query. In this setting, both sides of the comparison matter: a service should not learn the submitted genomic query unnecessarily, and a querying party should not receive the cohort genome database merely by asking for matches. Fully homomorphic encryption (FHE) is relevant because it supports specified computations on encrypted inputs [3], but it does not by itself settle representation choice, approximate similarity, encrypted ranking, or what a released answer reveals.

This paper synthesizes an FHE-oriented design for this narrowly defined task. It treats existing encrypted genomic statistics, database interrogation, string/region matching, and encrypted-data exploration as components rather than evidence of a finished end-to-end similar-patient service. The resulting architecture is explicitly **proposed**, not implemented or benchmarked here. It pairs a declared similarity function with client-side key control, server-side packed encrypted evaluation, a bounded candidate-selection stage, and a deliberately limited release interface. A qualitative evidence matrix and a proposed experimental protocol identify what should be demonstrated before effectiveness, privacy, or efficiency claims are made.

## Problem Statement

Let a query patient be represented by a vector \(q\) over an agreed set of genomic loci or derived genomic features, and let \(x_i\) represent cohort patient \(i\). A simple, auditable starting score is normalized Hamming similarity on comparable positions \(J\):

\[
\operatorname{sim}(q,x_i)=1-\frac{1}{|J|}\sum_{j\in J}\mathbf{1}[q_j\ne x_{ij}].
\]

This equation is a proposed baseline, not a claim that it is clinically sufficient. It requires a fixed feature order, an explicit encoding of missingness, and a policy for multiallelic loci and genotype representation. Other use cases may require weighted variants, sequence-region similarity, phenotype variables, or a hybrid score; those choices change both the computation and the interpretation of a returned match.

The target task is therefore not simply “encrypt a genomic database.” The service must evaluate a declared similarity relation between an encrypted query and protected cohort representations, then return an authorized and intentionally bounded result, such as candidate identifiers or encrypted scores for client-side interpretation. The design must make clear which party holds decryption capability, what the server observes, whether cohort membership is disclosed, and how repeated queries and released ranks are governed. The present draft does not assert a universal threat model or clinical utility. It provides a research blueprint for a setting in which an FHE-capable server evaluates ciphertexts under a keying arrangement selected by the deployment.

## Related Work

FHE has been applied to several genomic computations that are relevant precursors, although their tasks should not be collapsed into similar-patient retrieval. Kim and Lauter describe encrypted computation of minor-allele frequencies and chi-square statistics, as well as Hamming and approximate edit distance [7]. Those operations establish that genomic comparisons and statistics can be formulated for homomorphic evaluation. They do not, on the evidence considered here, establish an end-to-end service that indexes a patient cohort, performs an approximate patient-level search, securely selects a ranked set, and defines an output-disclosure policy. This distinction matters because a distance computation is only one stage of retrieval.

SIG-DB uses homomorphic encryption to interrogate privately held genomic databases [12]. Its relevance is architectural: it addresses a party seeking information from a database whose holder also needs protection. That is close to one confidentiality dimension of similar-patient search. Still, database interrogation is not automatically a patient-ranking system. A proposed similar-patient system must specify its unit of search (locus, region, feature vector, or patient record), comparison function, and whether the answer is a Boolean predicate, a score, or an ordered candidate set.

Work on protected clinical-data platforms also informs the boundary around genomic computation. Raisaro et al. combine homomorphic encryption and differential privacy in an i2b2-oriented genomic-data setting [10]. This is especially useful as a warning against equating encrypted computation with safe publication: differential privacy and FHE address different parts of a system. FHE concerns computation on protected inputs [3]; a privacy mechanism or governance rule may still be needed for aggregate or repeated-query outputs [10]. The cited work should not be read here as validating any particular differential-privacy parameters for similarity search; none are proposed in this draft.

Genomic GWAS demonstrates another recurring engineering pattern: represent and pack numerical genomic data so that a workload can run under an approximate-number FHE scheme. Sim et al. report a workload-specific encrypted GWAS implementation that packs SNPs with CKKS [11]. CKKS itself was introduced for arithmetic of approximate numbers [3]. Such work is relevant when a proposed score is expressed as arithmetic over encoded vectors, especially for batching. It is not direct evidence that approximate CKKS arithmetic is appropriate for equality-based Hamming comparisons, nor that numerical approximation preserves the ordering around a top-*k* cutoff. The proposed design below consequently separates an exact categorical baseline from optional arithmetic extensions and requires an empirical agreement check against plaintext scoring.

Kim et al. describe homomorphic-encryption models for secure outsourcing of genotype imputation [8]. This is further evidence of a genomics-specific encrypted workload, not of similar-patient retrieval: a system using imputed features would still need to state where imputation occurs and how uncertainty is handled.

Sequence and region similarity create a different design branch from genotype-vector matching. Bataa et al. address finding highly similar genomic sequence regions through homomorphic encryption [1]. CIPHERMATCH is presented as work on accelerating homomorphic-encryption-based string matching [6]. These works motivate considering sequence-aware candidates where a fixed locus vector is inadequate. However, local region matching, approximate edit distance, and whole-patient similarity are not interchangeable objectives. A patient-level system needs an aggregation rule across regions or variants; such a rule is a design decision, not something supplied by a string-matching result.

TETRIS is described as composing FHE techniques for private functional exploration over large datasets [5], and BEDCrypt as privacy-preserving interval analytics with homomorphic encryption [2]. These records point to relevant directions, but the available evidence does not verify genomic similar-patient ranking in either work; no transfer from their stated tasks is assumed here.

Private relatedness detection provides a nearby but distinct comparator. de Souza et al. study private detection of relatives in forensic genomics using homomorphic encryption [4]. Relationship detection has a different decision target and population interpretation from finding clinically or genomically similar patients. It nevertheless reinforces the need to define the output semantically: “related,” “similar,” and “ranked candidate” are not interchangeable disclosures. The iDASH secure genome analysis competition report provides a broader account of secure-genome-analysis competition context [9], but it should not be treated as a common benchmark for the proposed system absent matched task definitions and measurements.

This synthesis does not claim that no prior end-to-end similar-patient FHE system exists. Rather, within the supplied evidence, the cited work supplies relevant pieces—encrypted genomic statistics and distances, encrypted database interrogation, clinical-platform protection, workload-specific numerical packing, sequence/region matching, and relatedness detection—without verified evidence here of one system covering the precise proposed combination of patient-level similarity, encrypted ranking, and an explicit answer-release policy. That is a scoped evidence gap, not a novelty proof.

## Method / Design Synthesis

### Proposed architecture

The following is an author-designed architecture synthesis, labeled **proposed**. It is not an implementation diagram and does not represent a measured system.

```mermaid
flowchart LR
    Q[Query holder: genomic features q] --> E1[Encrypt under deployment key]
    C[Cohort custodian: aligned patient features x_i] --> E2[Encode and encrypt cohort representation]
    E1 --> S[Proposed FHE evaluation service]
    E2 --> S
    S --> D[Packed encrypted similarity evaluation]
    D --> R[Proposed bounded ranking / candidate-selection stage]
    R --> O[Policy-limited encrypted result]
    O --> K[Authorized key holder decrypts and interprets]
    G[Governance: feature contract, query authorization, release policy, audit] -. constrains .-> S
    G -. constrains .-> O
```

*Figure 1. **Proposed** architecture for FHE-based genomic similar-patient search. The structure is an author synthesis informed by the task decomposition in this draft; it is not a source-reported deployment or performance result.*

First, a feature contract fixes reference build, locus ordering, allele/genotype encoding, missing-data rules, and the score definition. The query holder and cohort custodian create representations compatible with that contract. Second, the system encrypts the inputs according to a deployment-specific key arrangement. This draft leaves open whether the cohort is pre-encrypted, whether a client supplies an evaluation key, and which party may decrypt results; those are security-design choices requiring a stated threat model.

Third, the server applies the proposed score in packed form where the chosen FHE scheme and encoding permit. For a categorical Hamming baseline, the crucial primitive is an encrypted equality/mismatch calculation followed by aggregation. Kim and Lauter provide evidence that Hamming and approximate edit-distance computations have been studied under encryption [7]. For a numerical extension, a weighted score could be formulated arithmetically, but approximate-number behavior and ranking stability would need direct validation in the selected scheme; CKKS-oriented GWAS work does not establish that validation [11, 3].

Fourth, candidate selection is treated as a first-class unresolved component. Computing encrypted scores is not the same as securely emitting a top-*k* list. A prototype should state whether it returns all encrypted scores for client-side ranking, uses an encrypted comparison/selection construction, or reveals a thresholded result. Each choice changes server cost and the information released. The proposed default for evaluation is to compare these alternatives explicitly rather than silently assuming an efficient, leakage-free encrypted top-*k* primitive.

Finally, the release interface should be minimal and governed. Candidate identities, scores, ranks, and membership decisions can each leak different information, particularly under repeated or adaptive queries. The FHE layer protects computation inputs under its assumptions; it does not alone determine whether the output is appropriate to disclose. Authorization, query budgeting or review, auditability, and a release policy are therefore architectural requirements in this proposal, while their concrete mechanisms remain outside the evidence available here.

### Qualitative evidence and capability matrix

| Capability relevant to the proposed system | Evidence in the cited work | What it supports for this design | What it does **not** establish | Citation provenance |
|---|---|---|---|---|
| Encrypted genomic statistics and distances | Minor-allele frequency, chi-square, Hamming, and approximate edit distance are described | Feasibility of considering encrypted comparison primitives | Patient-level ranking, output policy, or benchmarked proposed system | [7] |
| Encrypted interrogation of private genomic databases | Homomorphic encryption is used to interrogate privately held genomic databases | Database/query confidentiality is a central architectural concern | Similar-patient scoring or ranked retrieval | [12] |
| Clinical-platform protection with HE and DP | HE and differential privacy are combined in an i2b2 genomic-data setting | Output protection must be considered separately from encrypted evaluation | A DP design or guarantee for this proposal | [10] |
| Packed approximate arithmetic for a genomic workload | SNPs are packed with CKKS for encrypted GWAS | Packing and workload-specific co-design are relevant | Exact categorical matching or stable top-*k* ordering for this score | [11, 3] |
| Encrypted sequence/region similarity | Highly similar genomic regions are sought through HE | A sequence-aware branch is plausible | Whole-patient similarity semantics | [1] |
| Encrypted relatedness decision | Relatives are detected in forensic genomics using HE | Output semantics must be explicit | Clinical similarity or cohort search | [4] |
| Encrypted functional exploration/string matching | Recent records describe private functional exploration and accelerated HE string matching | Relevant engineering directions to evaluate | A verified end-to-end genomic similar-patient implementation | [5, 6] |

*Table 1. Author-compiled qualitative capability matrix. Each evidence entry is anchored to the cited primary source; it reports no cross-paper benchmark values because the cited workloads, representations, security settings, and output definitions are not established as comparable here.*

## Evidence or Experiments

### Evidence status

The evidence supports a design rationale, not an empirical result for the proposed architecture. No implementation, dataset run, accuracy measurement, latency measurement, ciphertext-size measurement, security proof for the composition, or clinical validation is reported in this paper. Numeric cross-paper comparisons are deliberately omitted because the available source facts describe heterogeneous workloads rather than a shared similar-patient benchmark.

### Proposed experimental protocol (not executed)

A future evaluation should preregister the following protocol before claiming performance or privacy properties:

1. **Task contract and data governance.** Select a lawfully governed dataset or a documented non-clinical test corpus. Freeze the reference build, feature list, genotype encoding, missingness policy, cohort split, permitted output, and access policy before tuning.
2. **Plaintext reference.** Implement the stated similarity equation in plaintext and preserve per-query scores, rankings, and tie behavior as the correctness oracle. If an approximate or weighted variant is used, state it separately.
3. **Encrypted variants.** Evaluate an exact categorical formulation and, only if relevant, an approximate arithmetic formulation. Document scheme, parameters, packing layout, key roles, precision/error criteria, and whether the cohort is encrypted once or per experiment.
4. **Selection alternatives.** Compare client-side ranking of decrypted score vectors, a bounded encrypted selection design, and a threshold-release design. Report the exact information each alternative reveals; do not call any option leakage-free without a model and analysis.
5. **Correctness measures.** Compare encrypted and plaintext scores, rank agreement, top-*k* set agreement, tie handling, and behavior under missingness. For approximate arithmetic, report score error and cutoff-instability cases rather than only average agreement.
6. **Resource measures.** Measure preprocessing separately from query-time work. Report wall-clock time, memory, ciphertext storage and communication, key-generation and encryption costs, and cohort-size/feature-count scaling. Specify hardware and software versions.
7. **Security and disclosure review.** State adversaries, collusion assumptions, key ownership, metadata exposed to the server, access-pattern assumptions, output content, repeated-query controls, and residual membership or reconstruction risks. Have the release policy reviewed independently of the cryptographic implementation.

The protocol has no results yet. Any future table of outcomes should preserve parameter settings and workloads beside each value so that readers do not mistake incomparable measurements for a general FHE performance claim.

## Limitations

This paper is a literature-grounded design synthesis, not a system report. The scoped gap statement reflects only the supplied source evidence and does not establish exhaustive coverage of the rapidly evolving literature. In particular, recent preprints and source records are used cautiously: their inclusion identifies relevant directions, not independently reproduced claims.

The proposed baseline similarity is technically convenient but may not track clinical similarity or downstream utility. The interpretation of a genomic-similarity score depends on the representation and feature-selection choices. A high score is not presented here as a diagnosis, treatment recommendation, or proof of biological relatedness. Phenotypic and clinical covariates are intentionally outside the current score and would require separate governance and validation.

The architecture states an intended deployment setting, not a cryptographic guarantee for the composed system. FHE does not eliminate operational and disclosure risk: encrypted selection is unresolved in this synthesis, and released ranks, scores, membership decisions, or repeated-query responses may disclose information; the cited i2b2 work likewise combines HE with a separate output-privacy mechanism [10]. This draft provides neither a formal security proof nor a leakage analysis for a chosen top-*k* construction. It also does not analyze server-observed access patterns, query timing, or other metadata, and it specifies no differential-privacy guarantee or protection against malicious inputs. Concrete trade-offs among FHE, searchable encryption, MPC, TEEs, and hybrids require a deployment-specific threat model.

## Conclusion

The available evidence supports treating FHE-based genomic similar-patient search as a composition problem rather than as a direct consequence of encrypted distance computation. Prior work supplies credible building blocks for encrypted genomic statistics and distance, private database interrogation, protected clinical-data workflows, packed genomic arithmetic, sequence/region matching, and relatedness detection. It does not, within the verified evidence used here, validate the particular proposed combination of patient-level similarity, encrypted selection, and policy-limited result release.

Accordingly, the contribution of this draft is a bounded blueprint and an evaluation agenda. A credible implementation should make its feature contract, threat model, key arrangement, selection procedure, output policy, and plaintext-equivalence tests explicit. Until those choices are implemented and measured under a disclosed protocol, claims about practical efficiency, clinical value, or end-to-end privacy remain open.

## Sources

1. Bataa et al. (2024). *Finding Highly Similar Regions of Genomic Sequences Through Homomorphic Encryption.* https://doi.org/10.1089/cmb.2023.0050
2. Provatas, K. A., and Georgakopoulos-Soares, I. (2026). *BEDCrypt: Privacy-preserving interval analytics with homomorphic encryption.* https://arxiv.org/abs/2602.21994 (PMC12970353)
3. Cheon et al. (2017). *Homomorphic Encryption for Arithmetic of Approximate Numbers.* https://eprint.iacr.org/2016/421
4. de Souza et al. (2024). *Private detection of relatives in forensic genomics using homomorphic encryption.* https://doi.org/10.1186/s12920-024-02037-9
5. Izabachène and Bossuat (2024). *TETRIS: Composing FHE Techniques for Private Functional Exploration Over Large Datasets.* https://arxiv.org/abs/2412.13269
6. Kabra et al. (2025). *CIPHERMATCH: Accelerating Homomorphic Encryption-Based String Matching via Memory-Efficient Data Packing and In-Flash Processing.* https://arxiv.org/abs/2503.08968
7. Kim and Lauter (2015). *Private genome analysis through homomorphic encryption.* https://doi.org/10.1186/1472-6947-15-S5-S3
8. Kim et al. (2021). *Ultrafast homomorphic encryption models enable secure outsourcing of genotype imputation.* https://doi.org/10.1016/j.cels.2021.07.010
9. Kuo et al. (2020). *iDASH secure genome analysis competition 2018: blockchain genomic data access logging, homomorphic encryption on GWAS, and DNA segment searching.* https://doi.org/10.1186/s12920-020-0715-0
10. Raisaro et al. (2018). *Protecting Privacy and Security of Genomic Data in i2b2 with Homomorphic Encryption and Differential Privacy.* https://doi.org/10.1109/TCBB.2018.2854782
11. Sim et al. (2019). *Achieving GWAS with Homomorphic Encryption.* https://arxiv.org/abs/1902.04303
12. Titus et al. (2018). *SIG-DB: Leveraging homomorphic encryption to securely interrogate privately held genomic databases.* https://doi.org/10.1371/journal.pcbi.1006454
