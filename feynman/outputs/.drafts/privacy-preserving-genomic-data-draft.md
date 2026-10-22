# Privacy-preserving genomic data: literature review

**Scope.** This is a field review of evidence available through 14 October 2026. It prioritizes demonstrated attacks, peer-reviewed methods, and official data-sharing guidance over conceptual proposals. “Privacy preserving” here means limiting disclosure during storage, access, computation, or release; it does **not** mean that genomic data have become anonymous.

## Executive summary

1. **Genomes are persistent, identifying, and partly shared with relatives.** Aggregate GWAS outputs can support membership inference, and public genealogy plus Y-chromosome information can enable surname inference; removing direct identifiers alone is therefore not a sufficient privacy model [Homer et al., 2008](https://pubmed.ncbi.nlm.nih.gov/18769715/); [Gymrek et al., 2013](https://pubmed.ncbi.nlm.nih.gov/23329047/).
2. The field separates two problems that are often conflated: **protecting data while computing** (MPC, homomorphic encryption, secure enclaves) and **protecting what is released** (controlled access and, where appropriate, differential privacy). Encryption of the computation does not bound inference from the final output; differential privacy does not itself secure raw data in use [Cho et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/); [Johnson & Shmatikov, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681528/).
3. There is credible evidence that cryptographic GWAS can reproduce plaintext analyses, but the assurance is conditional on the threat model and system configuration. An MPC pipeline reproduced associations on datasets up to 20,679 individuals, with linear scaling reported to 100,000 and an extrapolated 80-day runtime for one million individuals and 500,000 SNPs [Cho et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/). Later HE/federated work reported biobank-scale experiments, including 410,000 UK Biobank participants, but these performance results are method- and hardware-specific—not a general claim that encrypted genomics is cheap or deployment-ready [Mendelsohn et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985345/).
4. The defensible operational baseline remains **layered governance plus technical safeguards**: consent/data-use restrictions, vetted access, authentication and auditability, secure infrastructure, minimization of releases, and a method tailored to a stated adversary. GA4GH policy products explicitly frame privacy and security as confidentiality, integrity, availability, and protection of individuals, families, and communities—not merely encryption [GA4GH Data Privacy and Security Policy](https://www.ga4gh.org/product/data-privacy-and-security-policy/).

## 1. Threat model: why de-identification is insufficient

A genome is a high-dimensional, long-lived identifier. Its information is correlated across loci and overlaps with relatives, so privacy risk depends on auxiliary databases, released phenotypes/statistics, cohort composition, and future analytic capability. The key empirical warning is that aggregate allele-frequency information can be sufficient to test whether a known genotype contributed to a mixture [Homer et al., 2008](https://pubmed.ncbi.nlm.nih.gov/18769715/). Separately, Gymrek and colleagues showed a pathway from Y-chromosome markers to surnames through genealogy databases, then to candidate identities using demographic information [Gymrek et al., 2013](https://pubmed.ncbi.nlm.nih.gov/23329047/).

These results establish possibility under their respective assumptions; they do not provide a universal re-identification rate for every biobank. They do justify treating the following as distinct release-time risks:

- **Identity linkage:** match sequence/variant information to identified reference or genealogy data.
- **Membership disclosure:** decide whether a person participated in a sensitive cohort using individual genotype plus aggregate output.
- **Attribute and kinship inference:** infer phenotype, ancestry, or relatives from the genome or linked metadata.
- **Computation and systems leakage:** an analyst, cloud operator, colluding compute party, or compromised enclave learns raw data, intermediate values, metadata, or outputs.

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
| Controlled access and governance | Authorized use, handling, and accountability | NIH GDS policy requires sharing consistent with consent and specifies responsible use conditions; GA4GH policy provides privacy/security guidance [NIH GDS](https://www.grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/gds/overview); [GA4GH](https://www.ga4gh.org/product/data-privacy-and-security-policy/) | Does not mathematically prevent an authorized recipient from inferring sensitive facts; enforcement and institutional security matter. |
| Differentially private GWAS exploration | Inference from a defined set of released answers, with a chosen privacy budget | Johnson & Shmatikov designed DP answers for association, correlation and block-structure questions and evaluated utility on real datasets [2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681528/) | Utility is query/workflow and epsilon dependent; it does not protect raw data in computation or arbitrary downstream release. |
| MPC / secret sharing | Inputs and intermediates from non-colluding compute parties in a stated protocol | Secure GWAS reproduced plaintext association scores on three datasets; authors state a semi-honest, non-colluding compute-party model [Cho et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/) | Outputs remain revealing; collusion/malicious behavior and operational side channels lie outside the basic model. |
| Homomorphic encryption | Encrypted computation delegated to a server | Blatt et al. report large-scale encrypted GWAS [2020](https://doi.org/10.1073/pnas.1918257117); Lu et al. implemented FHE GWAS statistics [2015](https://doi.org/10.1186/1472-6947-15-S5-S1) | Computational/engineering overhead and limited supported workflows; output disclosure remains. |
| Federated cryptographic analysis | Cross-site analysis without centralizing raw inputs | SF-GWAS supports PCA- and mixed-model pipelines and reported tests on five datasets, including a 410k-person UK Biobank cohort [Mendelsohn et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985345/) | “Federated” alone is not a privacy guarantee: site updates, model outputs, metadata, and trust assumptions must be specified. |
| Trusted execution environments | Data in use against a host outside the enclave boundary | Secure-enclave sketching for genomic queries demonstrated a TEE-based route for genomic analysis [Koçkan et al., 2020](https://doi.org/10.1038/s41592-020-0761-8) | Security rests on hardware/attestation and side-channel assumptions; it is not equivalent to MPC/HE. |

## 3. What the strongest experiments do—and do not—show

**Output privacy.** The 2013 DP GWAS work is valuable because it evaluates a concrete analytic workflow rather than only adding noise to a single statistic: it supports significance, correlation, and LD-block-related exploration while claiming formal DP for those mechanisms [Johnson & Shmatikov, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681528/). However, its evidence should not be generalized to modern biobank-scale pipelines or to arbitrary public summary statistics without re-evaluation.

**Confidential computation.** Cho et al. show that secret-shared GWAS can accurately reproduce association scores on real cancer and AMD datasets, while explicitly conceding that their genome-wide logistic-regression approach was not then practical; they propose a two-step approach for a small set of SNPs [Cho et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/). This is strong evidence for feasibility under a transparent semi-honest/non-collusion model, not proof against a malicious or colluding deployment.

**Scaling.** Blatt et al. and later SF-GWAS demonstrate that HE and hybrid federated cryptography have materially advanced scale beyond early prototypes [Blatt et al., 2020](https://doi.org/10.1073/pnas.1918257117); [Mendelsohn et al., 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11985345/). Cross-paper speed comparisons require caution: pipeline, number of variants and participants, network topology, cryptosystem, preprocessing, and whether quality control/PCA/regression are included all differ. The most decision-relevant benchmark is an end-to-end comparison on the target analysis and a declared adversary model.

## 4. Consensus, disagreements, and gaps

### Consensus supported by the literature

- **Anonymization is not a sufficient endpoint for genomes.** Demonstrated membership and identity-linkage pathways refute a simple “remove names, then publish” model [Homer et al., 2008](https://pubmed.ncbi.nlm.nih.gov/18769715/); [Gymrek et al., 2013](https://pubmed.ncbi.nlm.nih.gov/23329047/).
- **No single PET covers the lifecycle.** MPC/HE protects specified computation, DP bounds a specified release, and access controls constrain actors; they are complementary rather than interchangeable [Cho et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/); [GA4GH DSIP](https://www.ga4gh.org/product/data-security-infrastructure-policy/).
- **Threat models must be published with performance results.** The security claim in secure GWAS depends on semi-honest, non-colluding computing parties and on what outputs are revealed [Cho et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/).

### Disagreements or unresolved trade-offs

- **Public summary statistics versus restricted access.** DP can retain some exploratory utility, but the acceptable utility loss and privacy budget depend on the scientific question; no field-wide epsilon or release policy follows from the cited studies.
- **HE/MPC versus TEE.** Cryptographic approaches reduce dependence on trusted hardware but can cost more computation; TEEs can be faster but introduce hardware/side-channel and attestation dependencies. Direct, standardized, end-to-end comparisons for the same genomic workflow are sparse.
- **Federation versus privacy.** Keeping records at sites can reduce centralization, but privacy requires protection of updates/intermediates and mitigation of inferential leakage, not locality alone.

## 5. Research decisions and next experiments

1. **Adopt attack-calibrated evaluation.** For every proposed release or federated service, pre-register membership, linkage/kinship, and reconstruction attacks matching plausible auxiliary data; measure scientific utility and attack success on the *same* data split.
2. **Benchmark full pipelines.** Compare plaintext restricted environment, MPC, HE, TEE, and hybrid configurations for QC, ancestry adjustment, regression, and output review. Report wall-clock time, peak memory, bandwidth, cost, accuracy agreement, revealed outputs, hardware, and trust assumptions.
3. **Evaluate output controls after encrypted computation.** Pair secure GWAS with a release-review/DP layer and quantify the marginal utility and attack-risk change. This directly tests the important but often assumed composability of computation privacy and output privacy.
4. **Treat relatives and communities as stakeholders.** Consent, data-use ontology, access logs, and incident response should account for group/kin implications—not only an individual record-level model.

## Open questions

- Can a practical privacy-accounting scheme compose across repeated genomic summary-statistic releases, multiple phenotypes, and external reference panels?
- How robust are current claims at multi-ancestry, rare-variant, long-read, pangenome, and multi-omics scale?
- What attack suites and benchmark datasets can be openly shared without creating new harm?
- How should cryptographic or enclave assurances map to enforceable data-access agreements and breach response?

## Source coverage and limitations

The review accepted demonstrated attack papers, primary computational studies, and official GA4GH/NIH policy pages. It did not independently reproduce cryptographic runtimes or attacks. NIH pages were discoverable by search but returned HTTP 403 to the content fetcher; their status and high-level requirements are therefore cited from the official URLs/search result and should be rechecked before compliance use. Semantic Scholar relevance search was rate-limited; OpenAlex, PubMed, primary full texts, and official pages were used as alternatives.

## Sources

- Homer et al. *Resolving individuals contributing trace amounts of DNA to highly complex mixtures using high-density SNP genotyping microarrays* (2008). https://pubmed.ncbi.nlm.nih.gov/18769715/
- Gymrek et al. *Identifying personal genomes by surname inference* (2013). https://pubmed.ncbi.nlm.nih.gov/23329047/
- Johnson & Shmatikov. *Privacy-Preserving Data Exploration in Genome-Wide Association Studies* (2013). https://doi.org/10.1145/2487575.2487687
- Cho et al. *Secure genome-wide association analysis using multiparty computation* (2018). https://doi.org/10.1038/nbt.4108
- Lu, Yamada & Sakuma. *Privacy-preserving genome-wide association studies on cloud environment using fully homomorphic encryption* (2015). https://doi.org/10.1186/1472-6947-15-S5-S1
- Blatt et al. *Secure large-scale genome-wide association studies using homomorphic encryption* (2020). https://doi.org/10.1073/pnas.1918257117
- Koçkan et al. *Sketching algorithms for genomic data analysis and querying in a secure enclave* (2020). https://doi.org/10.1038/s41592-020-0761-8
- Mendelsohn et al. *Secure and federated genome-wide association studies for biobank-scale datasets* (2025). https://pmc.ncbi.nlm.nih.gov/articles/PMC11985345/
- NIH. *Genomic Data Sharing Policy Overview*. https://www.grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/gds/overview
- GA4GH. *Data Privacy and Security Policy*. https://www.ga4gh.org/product/data-privacy-and-security-policy/
- GA4GH. *Data Security Infrastructure Policy*. https://www.ga4gh.org/product/data-security-infrastructure-policy/
