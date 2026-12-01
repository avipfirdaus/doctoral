> Dikoreksi 2026-11-25 (audit WP3): Koreksi penulis pertama COLLAGENE (Wentao Li et al., bukan Harmanci), catatan akses URL NIH GDS [PERLU VERIFIKASI], dan pembaharuan status URL GA4GH DSIP.

# Privacy-preserving genomic data: literature review

**Scope.** This is a selected evidence review of demonstrated attacks, representative primary computational studies, and official data-sharing guidance; it is not a systematic review or a claim of exhaustive coverage. “Privacy preserving” here means limiting disclosure during storage, access, computation, or release; it does not imply that genomic data are anonymous.

## Executive summary

1. **Genomes can support identification and inferences about relatives.** Aggregate genotype information can be used to test whether a known genotype contributed to a mixture, and Y-chromosome information combined with genealogy resources can support surname inference; removing direct identifiers alone is therefore not a sufficient privacy model. [1, 2]
2. The literature distinguishes protecting data during computation (for example, MPC, homomorphic encryption, and trusted execution environments) from protecting released outputs (for example, controlled access and differential privacy). Confidential computation does not by itself limit inferences from outputs. [3, 4, 7]
3. Cryptographic GWAS studies report agreement with plaintext analyses under specified threat models. Cho et al. report experiments on datasets of up to 20,679 individuals and extrapolate an 80-day runtime for one million individuals and 500,000 SNPs; Cho et al. (2025) report biobank-scale experiments that include a 410,000-participant UK Biobank cohort. These results are workflow-, hardware-, and threat-model-specific. [4, 8]
4. **Operational recommendation (author synthesis).** Combine consent/data-use restrictions and accountable access with technical safeguards chosen for a stated adversary and release surface. GA4GH frames its policy objective around confidentiality, integrity, availability, and protection of individuals, families, and communities; it does not by itself validate any complete technical stack. [9, 10]

## 1. Threat model: why de-identification is insufficient

Genomic information is correlated across loci and shared with relatives; consequently, privacy risk can depend on auxiliary information, released statistics, cohort composition, and analytic capability. Homer et al. demonstrate testing for an individual’s contribution to a DNA mixture from high-density SNP information. [1] Gymrek et al. demonstrate a pathway from Y-chromosome markers through genealogy databases to surname inference, with demographic information used to narrow candidate identities. [2] Beacon studies further show membership-inference attacks against yes/no allele-presence responses under target-genotype and reference-information assumptions, including studies of mitigation trade-offs. [12, 13] Erlich et al. report that long-range familial matching can create identity leads in a large consumer-genetics reference database, with applicability shaped by reference-database coverage and ancestry. [14]

These studies establish attacks under their respective assumptions; they do not estimate a universal re-identification rate for biobanks. Within the evidence reviewed here, they motivate distinguishing the following release- and system-level risks: [1, 2, 12–14]

- **Identity linkage:** matching sequence or variant information to identified reference or genealogy data.
- **Membership disclosure:** deciding whether a person participated in a sensitive cohort using an individual genotype and aggregate output.
- **Kinship and familial linkage:** using relatives or genealogy resources to create identity leads.
- **Computation and systems leakage:** a compute party, operator, or compromised execution environment learning inputs, intermediates, metadata, or outputs.

```mermaid
flowchart LR
  A[Genotypes + phenotypes] --> B{Where can disclosure occur?}
  B --> C[Storage / access]
  B --> D[Computation]
  B --> E[Released statistics or models]
  C --> F[Controls: consent, DAC, authn/z, audit, encryption]
  D --> G[Controls: MPC, HE, enclave, federation]
  E --> H[Controls: output review, minimization, differential privacy]
  H --> I[Residual inference risk]
  G --> I
  F --> I
```

## 2. Evidence by protection layer

| Layer / technique | What it protects under its model | Direct evidence | Principal limitation |
|---|---|---|---|
| Controlled access and governance | Authorized use, handling, and accountability | NIH’s Genomic Data Sharing policy describes sharing consistent with consent and responsible data use; GA4GH provides privacy and security guidance. [9, 10] | It does not mathematically prevent an authorized recipient from making sensitive inferences; enforcement and institutional security matter. |
| Differentially private GWAS exploration | Inference from a defined set of released answers, with a chosen privacy budget | Johnson and Shmatikov develop differentially private mechanisms for association, correlation, and block-structure questions and evaluate utility on real datasets. [3] | Utility depends on the query, workflow, and privacy parameter; this does not protect raw data during computation or arbitrary downstream releases. [3] |
| MPC / secret sharing | Inputs and intermediates from non-colluding compute parties in a stated protocol | Cho et al. report plaintext agreement for association scores on three datasets under a semi-honest, non-colluding compute-party model. [4] | Outputs can remain revealing; collusion, malicious behavior, and operational side channels are outside that basic model. [4] |
| Homomorphic encryption | Encrypted computation delegated to a server | Lu et al. implement fully homomorphic encryption for GWAS statistics; Blatt et al. report a large-scale encrypted GWAS; Bonte et al. directly compare HE and MPC for a restricted χ² GWAS. [5, 6, 15] | Computational and engineering overhead, supported workflows, and output disclosure remain deployment considerations. [5, 6, 15] |
| Federated cryptographic analysis | Cross-site analysis without centralizing raw inputs | FAMHE reproduced a survival analysis and HIV GWAS; iPRIVATES was tested in simulation and a three-hospital study; COLLAGENE and SF-GWAS report further federated analyses. The latter includes one reported 410,000-participant UK Biobank benchmark. [8, 16–18] | Federation alone does not specify protections for updates, outputs, metadata, or trust assumptions. |
| Trusted execution environments | Data in use within an enclave boundary | Kockan et al. present secure-enclave sketching for genomic analysis and querying. [7] | The protection claim depends on hardware, attestation, and side-channel assumptions; it is not equivalent to MPC or HE. [7] |

## 3. What the strongest experiments do—and do not—show

**Output privacy.** Johnson and Shmatikov study a concrete GWAS exploration workflow covering significance, correlation, and LD-block-related questions with differentially private mechanisms. [3] That study alone does not establish utility for modern biobank-scale pipelines or arbitrary public summary-statistic releases.

**Confidential computation.** Cho et al. report that secret-shared GWAS can reproduce association scores on cancer and AMD datasets, and describe a two-step approach because their genome-wide logistic-regression approach was not practical at the time. [4] This is evidence of feasibility under the paper’s semi-honest, non-collusion model, not evidence for malicious or colluding deployments. [4]

**Scaling.** Blatt et al. and Cho et al. (2025) report larger-scale HE and federated cryptographic GWAS experiments than the earlier studies cited here. [6, 8] The 410,000-participant result is a **single-paper reported benchmark**, not independent field-wide proof of deployment feasibility. Other federated studies in this selected evidence base provide non-equivalent corroborating examples at other scales and workflows. [16–18] Cross-paper speed comparisons require caution because pipelines, participant and variant counts, topology, cryptosystems, preprocessing, and included analytic stages differ. The decision-relevant benchmark is an end-to-end comparison for the intended analysis under a declared adversary model.

## 4. Consensus, disagreements, and gaps

### Conclusions supported by this selected evidence base

- **Anonymization is not a sufficient endpoint for genomes.** The cited membership, Beacon, familial-search, and identity-linkage pathways are inconsistent with a simple “remove names, then publish” model. [1, 2, 12–14]
- **No single PET covers the lifecycle.** In the reviewed studies, MPC/HE protect specified computation, differential privacy limits specified releases, and access controls constrain actors; these mechanisms address different parts of a data lifecycle. [3–6, 9, 11, 15–18]
- **Threat models matter to performance and security interpretation.** The secure-GWAS claim in Cho et al. depends on semi-honest, non-colluding computing parties and on the outputs revealed. [4]

### Disagreements or unresolved trade-offs

- **Public summary statistics versus restricted access.** Differential privacy can retain utility for some exploratory tasks, but the acceptable utility loss and privacy parameter depend on the scientific question; the cited study does not establish a field-wide release parameter or policy. [3]
- **HE/MPC versus TEE.** The cited cryptographic and enclave studies rely on different technical assumptions and evaluate different workflows, so they do not provide a standardized, end-to-end comparison for one genomic workflow. [4–7]
- **Federation versus privacy.** Keeping records at sites does not, by itself, specify protection against disclosure through updates, intermediates, metadata, or outputs. [8]

## 5. Research decisions and next experiments

1. **Adopt attack-calibrated evaluation.** For every proposed release or federated service, pre-register membership, linkage, Beacon, and familial-search attacks matching plausible auxiliary data; measure scientific utility and attack success on the *same* data split. This recommendation is limited to attack types reviewed above.
2. **Benchmark full pipelines.** Compare plaintext restricted environments, MPC, HE, TEE, and hybrid configurations for QC, ancestry adjustment, regression, and output review. Report wall-clock time, peak memory, bandwidth, cost, accuracy agreement, revealed outputs, hardware, and trust assumptions.
3. **Evaluate output controls after encrypted computation.** Pair secure GWAS with a release-review or differential-privacy layer and quantify the utility and attack-risk change.
4. **Treat relatives and communities as stakeholders.** This is an author recommendation motivated by surname and familial-search evidence: consent, data-use governance, access logs, and incident response should not be designed solely around an individual record-level model. [2, 14]

## Open questions

- Can a practical privacy-accounting scheme compose across repeated genomic summary-statistic releases, multiple phenotypes, and external reference panels?
- How robust are current claims at multi-ancestry, rare-variant, long-read, pangenome, and multi-omics scale?
- What attack suites and benchmark datasets can be openly shared without creating new harm?
- How should cryptographic or enclave assurances map to enforceable data-access agreements and breach response?

## Source coverage and limitations

This selected review uses demonstrated attack papers, representative primary computational studies, and official NIH/GA4GH policy pages. It includes attack demonstrations, DP, HE/MPC, TEE, and several federated examples, but is not systematic and may omit relevant work. It does not independently reproduce reported cryptographic runtimes or attacks. Published computational results are retained only as results reported by the cited studies.

## Sources

1. Homer, N. *et al.* “Resolving Individuals Contributing Trace Amounts of DNA to Highly Complex Mixtures Using High-Density SNP Genotyping Microarrays” (2008). https://doi.org/10.1371/journal.pgen.1000167
2. Gymrek, M. *et al.* “Identifying Personal Genomes by Surname Inference” (2013). https://doi.org/10.1126/science.1229566
3. Johnson, A., and Shmatikov, V. “Privacy-Preserving Data Exploration in Genome-Wide Association Studies” (2013). https://doi.org/10.1145/2487575.2487687
4. Cho, H., Wu, D. J., and Berger, B. “Secure Genome-Wide Association Analysis Using Multiparty Computation” (2018). https://doi.org/10.1038/nbt.4108
5. Lu, W., Yamada, Y., and Sakuma, J. “Privacy-Preserving Genome-Wide Association Studies on Cloud Environment Using Fully Homomorphic Encryption” (2015). https://doi.org/10.1186/1472-6947-15-S5-S1
6. Blatt, M. *et al.* “Secure Large-Scale Genome-Wide Association Studies Using Homomorphic Encryption” (2020). https://doi.org/10.1073/pnas.1918257117
7. Kockan, C. *et al.* “Sketching Algorithms for Genomic Data Analysis and Querying in a Secure Enclave” (2020). https://doi.org/10.1038/s41592-020-0761-8
8. Cho, H. *et al.* “Secure and Federated Genome-Wide Association Studies for Biobank-Scale Datasets” (2025). https://doi.org/10.1038/s41588-025-02109-1
9. National Institutes of Health. “Genomic Data Sharing Policy Overview.” https://www.grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/gds/overview [PERLU VERIFIKASI: HTTP 403 pada pengecekan otomatis]
10. Global Alliance for Genomics and Health. “Data Privacy and Security Policy.” https://www.ga4gh.org/product/data-privacy-and-security-policy/
11. Global Alliance for Genomics and Health. “Data Security Infrastructure Policy.” https://www.ga4gh.org/ (URL lama /product/data-security-infrastructure-policy/ 404; lihat portal resmi GA4GH)
12. Shringarpure, S. S., and Bustamante, C. D. “Privacy Risks from Genomic Data-Sharing Beacons” (2015). https://doi.org/10.1016/j.ajhg.2015.09.010
13. Raisaro, J. L. *et al.* “Addressing Beacon Re-identification Attacks: Quantification and Mitigation of Privacy Risks” (2017). https://doi.org/10.1093/jamia/ocw167
14. Erlich, Y. *et al.* “Identity Inference of Genomic Data Using Long-Range Familial Searches” (2018). https://doi.org/10.1126/science.aau4832
15. Bonte, C. *et al.* “Towards Practical Privacy-Preserving Genome-Wide Association Study” (2018). https://doi.org/10.1186/s12859-018-2541-3
16. Froelicher, D. *et al.* “Truly Privacy-Preserving Federated Analytics for Precision Medicine with Multiparty Homomorphic Encryption” (2021). https://doi.org/10.1038/s41467-021-25972-y
17. Wu, X. *et al.* “A Novel Privacy-Preserving Federated Genome-Wide Association Study Framework” (2021). https://doi.org/10.1093/bib/bbaa090
18. Li, W. *et al.* “COLLAGENE Enables Privacy-Aware Federated and Collaborative Genomic Data Analysis” (2023). https://doi.org/10.1186/s13059-023-03039-z

## Source-check method

Bibliographic identities and study-type classifications were checked against stable DOI, PMC/PubMed, OpenAlex, and/or publisher records. Policy-page content was checked directly where retrievable. This review does not claim independent replication of any cited attack or performance result.
