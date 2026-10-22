# Primary-literature triage — privacy-preserving genomic data (2008–2026)

**Scope/status: done.** This is a bounded ledger of **16 primary empirical/methods studies** selected to span re-identification and membership inference, differential privacy (DP), secure multiparty computation (MPC)/homomorphic encryption (HE), and federated genomic analysis. It intentionally excludes reviews from the ledger. “Privacy-preserving” is not treated as a blanket outcome: attack assumptions, released outputs, adversary/collusion models, and empirical scale differ materially across papers.

## Evidence table

| # | Source | URL | Key claim | Type | Confidence |
|---:|---|---|---|---|---|
| 1 | Homer et al. (2008) | https://doi.org/10.1371/journal.pgen.1000167 | SNP-array mixture membership/presence test detected a known contributor at <0.1% in constructed mixtures. | primary | high |
| 2 | Gymrek et al. (2013) | https://doi.org/10.1126/science.1229566 | Y-STR genealogy searches plus metadata could infer surnames and narrow identities for some public genomes. | primary | high |
| 3 | Shringarpure & Bustamante (2015) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4667107/ | Likelihood-ratio membership inference against allele-presence Beacons succeeded in both simulation and limited real-data demonstrations. | primary | high |
| 4 | Raisaro et al. (2017) | https://doi.org/10.1093/jamia/ocw167 | Allele-frequency-informed Beacon attack and evaluated mitigations quantify privacy–utility trade-offs. | primary | high |
| 5 | von Thenen et al. (2019) | https://doi.org/10.1093/bioinformatics/bty643 | Linkage/allele-inference strengthened Beacon re-identification in its simulated setting. | primary | high |
| 6 | Erlich et al. (2018) | https://doi.org/10.1126/science.aau4832 | Long-range familial search can generate an identity lead for a large fraction of a studied European-descent dataset. | primary | high |
| 7 | Johnson & Shmatikov (2013) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4681528/ | DP exploratory GWAS methods retained useful significance and correlation-block utility in evaluated cohorts. | primary | high |
| 8 | Uhler, Slavković & Fienberg (2013) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4623434/ | DP release methods covered allele frequencies, χ²/p-values, and penalized logistic regression. | primary | high |
| 9 | Simmons, Sahinalp & Berger (2016) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4994706/ | DP GWAS framework protected phenotype information while accommodating population stratification. | primary | high |
| 10 | Cho, Wu & Berger (2018) | https://doi.org/10.1038/nbt.4108 | MPC GWAS recapitulated plaintext associations on three real disease datasets. | primary | high |
| 11 | Bonte et al. (2018) | https://doi.org/10.1186/s12859-018-2541-3 | Directly compared practical HE and MPC approaches for χ² GWAS. | primary | high |
| 12 | Blatt et al. (2020) | https://doi.org/10.1073/pnas.1918257117 | Noninteractive HE GWAS was demonstrated on >25,000 real participants; larger runtime is extrapolated. | primary | high |
| 13 | Froelicher et al. (2021) | https://doi.org/10.1038/s41467-021-25972-y | Multiparty HE federated analyses reproduced published survival and HIV-GWAS studies without revealing intermediate data. | primary | high |
| 14 | Wu et al. (2021; online 2020) | https://doi.org/10.1093/bib/bbaa090 | iPRIVATES evaluated federated GWAS against simulations and a three-hospital ankylosing-spondylitis study. | primary | high |
| 15 | Harmanci et al. (2023) | https://doi.org/10.1186/s13059-023-03039-z | COLLAGENE implemented secure federated GWAS/meta-analysis and measured agreement, time, and memory. | primary | high |
| 16 | Cho et al. (2025) | https://doi.org/10.1038/s41588-025-02109-1 | SF-GWAS evaluated secure federated PCA/LMM GWAS through UK Biobank scale (410,000 people). | primary | high |

## Citation-ready source ledger

### Re-identification and membership-inference evidence

**[1] Homer et al. — “Resolving Individuals Contributing Trace Amounts of DNA to Highly Complex Mixtures Using High-Density SNP Genotyping Microarrays” (2008), _PLoS Genetics_ 4(8):e1000167.** DOI: https://doi.org/10.1371/journal.pgen.1000167 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC2516199/

* **Finding:** The authors developed a SNP-array statistic for testing whether a known individual contributed to a DNA mixture and reported detection below 0.1% contribution in constructed mixtures. [1]
* **Method/evidence:** Simulation plus experimental high-density genotyping-array mixtures; the analysis uses the target genotype and mixture allele signals. [1]
* **Caveat:** This is a targeted presence test in constructed mixtures, not an estimate of universal re-identification risk from released GWAS summaries; it presupposes a candidate genotype. [1]

**[2] Gymrek et al. — “Identifying Personal Genomes by Surname Inference” (2013), _Science_ 339:321–324.** DOI: https://doi.org/10.1126/science.1229566 • PubMed: https://pubmed.ncbi.nlm.nih.gov/23329047/

* **Finding:** Querying public Y-chromosome STR genealogy databases recovered a surname under the study’s conservative decision rule for an estimated ~12% of US Caucasian males; demographic information then reduced the candidate list (median 12 men). [2]
* **Method/evidence:** Evaluation on 911 men/521 surnames and demonstrations involving public genomes, combining paternal-line markers, genealogy resources, and public demographic metadata. [2]
* **Caveat:** The headline estimate is population-, sex-, lineage-, database-, and threshold-specific; Y-line surname inference does not generalize directly to all people or genomes. [2]

**[3] Shringarpure & Bustamante — “Privacy Risks from Genomic Data-Sharing Beacons” (2015), _American Journal of Human Genetics_ 97:631–646.** DOI: https://doi.org/10.1016/j.ajhg.2015.09.010 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC4667107/

* **Finding:** A likelihood-ratio test on yes/no Beacon responses detected membership with 250 SNP queries for a 65-European Beacon and with 1,000 queries for one Personal Genome Project individual; a 1,000-person simulation used 5,000 queries. [3]
* **Method/evidence:** Simulated and real Beacon queries, explicitly including sensitivity to sequencing/calling differences and relatives. [3]
* **Caveat:** Query counts depend on Beacon composition and the attacker having a target genome (or relevant genotypes); they are not universal breach rates. [3]

**[4] Raisaro et al. — “Addressing Beacon re-identification attacks: quantification and mitigation of privacy risks” (2017), _JAMIA_ 24:799–805.** DOI: https://doi.org/10.1093/jamia/ocw167 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC5881894/

* **Finding:** In the authors’ 1000 Genomes-derived Beacon (251 of 502 European-ancestry samples), a rare-allele-first attack achieved 100% power at 5% false-positive rate in three queries; hiding/flipping rare responses or query budgets traded utility for reduced attack power. [4]
* **Method/evidence:** Frequency-informed membership attack plus three mitigation experiments, quantifying both detection power and altered answer utility. [4]
* **Caveat:** Results use simulated Beacon membership and a strong adversary with target genotypes and suitable allele-frequency knowledge; mitigation efficacy is parameter- and deployment-dependent. [4]

**[5] von Thenen, Ayday & Cicek — “Re-identification of individuals in genomic data-sharing beacons via allele inference” (2019), _Bioinformatics_ 35:365–371.** DOI: https://doi.org/10.1093/bioinformatics/bty643 • PubMed: https://pubmed.ncbi.nlm.nih.gov/30052749/

* **Finding:** Exploiting linkage disequilibrium and a high-order Markov model, the reported attack inferred membership with 95% confidence after five queries in a simulated 65-European Beacon, including when variants with minor-allele frequency <0.05 were hidden. [5]
* **Method/evidence:** Allele-inference and query-inference attacks evaluated on simulated Beacons at varied allele-frequency hiding thresholds. [5]
* **Caveat:** The five-query result is a confidence result under a small simulated Beacon and specific reference/LD assumptions, not a general result for production Beacons. [5]

**[6] Erlich et al. — “Identity inference of genomic data using long-range familial searches” (2018), _Science_ 362:690–694.** DOI: https://doi.org/10.1126/science.aau4832 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC7549546/

* **Finding:** In a database of 1.28 million consumer-genetics profiles, the authors estimated that nearly 60% of people of European descent in their data would have a third cousin or closer match; genealogy and demographics can turn such a match into an identity lead. [6]
* **Method/evidence:** Empirical distribution of identity-by-descent matches and genealogical/demographic reconstruction exercises. [6]
* **Caveat:** Coverage is strongly shaped by reference-database size and ancestry; a relative match is not itself a complete identification. [6]

### Differential-privacy (DP) genomic-analysis evidence

**[7] Johnson & Shmatikov — “Privacy-Preserving Data Exploration in Genome-Wide Association Studies” (2013), _KDD 2013_.** DOI: https://doi.org/10.1145/2487575.2487687 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC4681528/

* **Finding:** The paper introduced DP procedures for interactive GWAS exploration: estimating significant-SNP counts/locations, p-values, correlations, and correlation blocks. In the authors’ evaluations, it returned the exact number of significant SNPs most of the time and estimated typical GWAS p-values more accurately than the compared method. [7]
* **Method/evidence:** Formal DP mechanisms evaluated over hundreds of thousands of SNPs; utility analyses include p-value and correlation-block accuracy. [7]
* **Caveat:** Utility is conditional on cohort size, data distribution, query workload, and privacy budget (ε); formal DP does not eliminate non-DP risks from inputs or downstream interpretation. [7]

**[8] Uhler, Slavković & Fienberg — “Privacy-Preserving Data Sharing for Genome-Wide Association Studies” (2013), _Journal of Privacy and Confidentiality_ 5(1):137–166.** DOI/preprint record: https://arxiv.org/abs/1205.0739 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC4623434/

* **Finding:** The authors developed DP releases for minor-allele frequencies, χ² statistics, p-values, and a DP penalized logistic-regression approach; they tested the methods in simulations and a 685-dog hair-length GWAS. [8]
* **Method/evidence:** Formal DP analysis plus simulation and a canine association dataset. [8]
* **Caveat:** The real-data illustration is a relatively small nonhuman GWAS; privacy–utility behavior must be re-evaluated for contemporary human cohorts and chosen ε. [8]

**[9] Simmons, Sahinalp & Berger — “Enabling Privacy-Preserving GWASs in Heterogeneous Human Populations” (2016), _Cell Systems_ 3:54–61.** DOI: https://doi.org/10.1016/j.cels.2016.06.004 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC4994706/

* **Finding:** PrivSTRAT and PrivLMM adapt DP to protect phenotype information while producing EIGENSTRAT- and linear-mixed-model-based GWAS statistics that correct population stratification; the authors tested both real and simulated datasets. [9]
* **Method/evidence:** DP statistics for stratified/heterogeneous populations; accuracy and runtime comparisons against their nonprivate analysis targets. [9]
* **Caveat:** The stated protection targets phenotype information in the paper’s model; results and utility depend on stratification, sample size, and parameterization. [9]

### Secure computation, HE, and federated-analysis evidence

**[10] Cho, Wu & Berger — “Secure genome-wide association analysis using multiparty computation” (2018), _Nature Biotechnology_ 36:547–551.** DOI: https://doi.org/10.1038/nbt.4108 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC5990440/

* **Finding:** Secure MPC GWAS recapitulated plaintext association results on lung cancer (n=9,098), bladder cancer (n=10,678), and age-related macular degeneration (n=20,679) datasets; the AMD run found 262 significant loci in nine previously reported regions. [10]
* **Method/evidence:** Secret-sharing/MPC pipeline covering QC, population structure, and association testing on real disease GWAS data; the authors report extrapolated 80-day computation for 1 million people × 500,000 SNPs. [10]
* **Caveat:** The privacy claim assumes noncolluding, honest-but-curious computing parties, and published association/QC outputs remain potential disclosure channels; the largest runtime is an extrapolation. [10]

**[11] Bonte et al. — “Towards practical privacy-preserving genome-wide association study” (2018), _BMC Bioinformatics_ 19:537.** DOI: https://doi.org/10.1186/s12859-018-2541-3 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6302495/

* **Finding:** The study implemented two secure χ² GWAS approaches—one HE-based, one MPC-based—and compared their security properties and practical execution time. [11]
* **Method/evidence:** Protocol/implementation comparison for a binary (yes/no) association response, designed to protect both input data and selected output disclosure. [11]
* **Caveat:** It covers a restricted GWAS test/output model rather than an end-to-end contemporary GWAS pipeline with all covariates, stratification, and output attacks. [11]

**[12] Blatt et al. — “Secure large-scale genome-wide association studies using homomorphic encryption” (2020), _PNAS_ 117:11608–11613.** DOI: https://doi.org/10.1073/pnas.1918257117 • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC7261120/

* **Finding:** The HE framework ran accurate encrypted GWAS on a real dataset of >25,000 individuals without user interaction. The χ² implementation completed 25,000 people × 49,152 SNPs in 8 minutes under the paper’s memory constraints. [12]
* **Method/evidence:** HE implementations of allelic χ² and logistic-regression approximation; statistical comparisons to plaintext results (reported polygenic-score R² >0.99). [12]
* **Caveat:** The 100,000-person × 500,000-SNP 5.6-hour figure is an extrapolation, not a measured end-to-end run; the base arrangement does not prevent HE-cloud/coordinator collusion. [12]

**[13] Froelicher et al. — “Truly privacy-preserving federated analytics for precision medicine with multiparty homomorphic encryption” (2021), _Nature Communications_ 12:5910.** DOI: https://doi.org/10.1038/s41467-021-25972-y • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8505638/

* **Finding:** FAMHE used multiparty HE to reproduce two published centralized analyses in a federated setting—Kaplan–Meier survival analysis and an HIV GWAS—without revealing intermediate data. [13]
* **Method/evidence:** Federated encrypted computation; the HIV example used 1,857 people and >4 million variants, and the reported fast variant completed in under an hour across 12 providers. [13]
* **Caveat:** These are controlled reproductions of two studies, not evidence of broad routine clinical deployment; final outputs require their own disclosure policy/protection. [13]

**[14] Wu et al. — “A novel privacy-preserving federated genome-wide association study framework and its application in identifying potential risk variants in ankylosing spondylitis” (2021; online 2020), _Briefings in Bioinformatics_ 22:bbaa090.** DOI: https://doi.org/10.1093/bib/bbaa090 • PubMed: https://pubmed.ncbi.nlm.nih.gov/32591779/

* **Finding:** iPRIVATES matched centralized top-SNP rankings in its simulations (no mismatches in tested lists of 100–5,000 SNPs) and was applied to three hospitals/1,169 people for ankylosing spondylitis. [14]
* **Method/evidence:** Federated computation using exchanged aggregate statistics rather than patient-level genotypes; real-world disease application plus simulations. [14]
* **Caveat:** Central-equivalence and runtime are empirical for its tested setup; aggregate sharing and the trusted-participant/service model are not a formal guarantee against every inference or collusion threat. [14]

**[15] Harmanci et al. — “COLLAGENE enables privacy-aware federated and collaborative genomic data analysis” (2023), _Genome Biology_ 24:197.** DOI: https://doi.org/10.1186/s13059-023-03039-z • Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10496350/

* **Finding:** COLLAGENE combines shared-key HE, MPC, and masking for secure federated GWAS and meta-analysis. On its simulated three-site GWAS, secure-vs-plaintext federated p-values had Spearman R² >0.99; secure meta-analysis took ~311 s and ~1 GB peak memory, with R²=0.95 vs pooled PLINK2. [15]
* **Method/evidence:** Software/toolbase evaluation using simulated 1000 Genomes-derived data and a late-onset Alzheimer’s disease dataset. [15]
* **Caveat:** The protocol assumes parties follow it and requires trust in the KeyMaker key service; the authors note final-result governance and malicious deviations remain concerns. [15]

**[16] Cho et al. — “Secure and federated genome-wide association studies for biobank-scale datasets” (2025), _Nature Genetics_ 57(4):809–814.** DOI: https://doi.org/10.1038/s41588-025-02109-1 • PubMed: https://pubmed.ncbi.nlm.nih.gov/39994472/

* **Finding:** SF-GWAS integrates federated analysis with HE/MPC for GWAS pipelines using principal components or linear mixed models. The authors evaluated five datasets, including 410,000 UK Biobank participants, and report an order-of-magnitude runtime improvement over prior methods. [16]
* **Method/evidence:** Secure/federated implementations benchmarked against plaintext results and prior secure methods at biobank scale. [16]
* **Caveat:** The reported scale/benchmark is compelling but paper-specific; “federated” does not by itself protect released GWAS outputs, and deployment security depends on its stated threat model and participating infrastructure. [16]

## Reviews explicitly screened but **not** included as primary evidence

* Aherrahrou, Tairi & Aherrahrou, “Genomic privacy preservation in genome-wide association studies: taxonomy, limitations, challenges, and vision” (2024), _Briefings in Bioinformatics_ — labelled **Review** in PubMed; useful for orientation, not used for result claims here. https://pubmed.ncbi.nlm.nih.gov/39073827/
* Review literature was used only to map terminology during search, never as the basis for the primary-study claims above.

## Coverage Status

**Checked directly (primary full text or first-party record):** [1], [3]–[5], [7]–[13], [15]; the study/abstract records and publisher pages were also checked for [2], [6], [14], and [16]. Exact titles, venues, and persistent DOI/PMC/PubMed URLs were verified.

**Cross-cutting synthesis:** The attack studies show progressively stronger membership/identity inference when a target genotype, allele-frequency/LD reference, genealogy resource, or relatives’ data are available [1]–[6]. The protection studies separately demonstrate (i) formal DP utility under specified privacy budgets [7]–[9], and (ii) input/intermediate-data confidentiality through cryptographic or federated protocols, commonly with plaintext-concordance benchmarks [10]–[16]. This is an **inference across studies**, not a claim that any one technique solves all output-disclosure risks.

**Blocked / unresolved searches:** Semantic Scholar’s anonymous relevance endpoint rate-limited (HTTP 429); broad OpenAlex semantic search timed out (HTTP 504); several PMC/Publisher pages could not be extracted by the runtime despite their stable URLs. Those failures did not prevent direct checking of the cited records/full-text pages available through other fetches. No systematic replication audit, code audit, or independent recalculation of reported metrics was performed.

## Sources

1. Homer et al., _Resolving Individuals Contributing Trace Amounts of DNA to Highly Complex Mixtures Using High-Density SNP Genotyping Microarrays_ — https://doi.org/10.1371/journal.pgen.1000167
2. Gymrek et al., _Identifying Personal Genomes by Surname Inference_ — https://doi.org/10.1126/science.1229566
3. Shringarpure & Bustamante, _Privacy Risks from Genomic Data-Sharing Beacons_ — https://pmc.ncbi.nlm.nih.gov/articles/PMC4667107/
4. Raisaro et al., _Addressing Beacon re-identification attacks: quantification and mitigation of privacy risks_ — https://doi.org/10.1093/jamia/ocw167
5. von Thenen, Ayday & Cicek, _Re-identification of individuals in genomic data-sharing beacons via allele inference_ — https://doi.org/10.1093/bioinformatics/bty643
6. Erlich et al., _Identity inference of genomic data using long-range familial searches_ — https://doi.org/10.1126/science.aau4832
7. Johnson & Shmatikov, _Privacy-Preserving Data Exploration in Genome-Wide Association Studies_ — https://pmc.ncbi.nlm.nih.gov/articles/PMC4681528/
8. Uhler, Slavković & Fienberg, _Privacy-Preserving Data Sharing for Genome-Wide Association Studies_ — https://pmc.ncbi.nlm.nih.gov/articles/PMC4623434/
9. Simmons, Sahinalp & Berger, _Enabling Privacy-Preserving GWASs in Heterogeneous Human Populations_ — https://doi.org/10.1016/j.cels.2016.06.004
10. Cho, Wu & Berger, _Secure genome-wide association analysis using multiparty computation_ — https://doi.org/10.1038/nbt.4108
11. Bonte et al., _Towards practical privacy-preserving genome-wide association study_ — https://doi.org/10.1186/s12859-018-2541-3
12. Blatt et al., _Secure large-scale genome-wide association studies using homomorphic encryption_ — https://doi.org/10.1073/pnas.1918257117
13. Froelicher et al., _Truly privacy-preserving federated analytics for precision medicine with multiparty homomorphic encryption_ — https://doi.org/10.1038/s41467-021-25972-y
14. Wu et al., _A novel privacy-preserving federated genome-wide association study framework and its application in identifying potential risk variants in ankylosing spondylitis_ — https://doi.org/10.1093/bib/bbaa090
15. Harmanci et al., _COLLAGENE enables privacy-aware federated and collaborative genomic data analysis_ — https://doi.org/10.1186/s13059-023-03039-z
16. Cho et al., _Secure and federated genome-wide association studies for biobank-scale datasets_ — https://doi.org/10.1038/s41588-025-02109-1
