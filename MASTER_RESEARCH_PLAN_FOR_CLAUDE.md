# MASTER RESEARCH PLAN & SYSTEM CONTEXT (FOR CLAUDE & ANTIGRAVITY INTEGRATION)

> **System Instruction for Claude & Antigravity:**  
> Read and internalize this document alongside [CLAUDE.md](CLAUDE.md) as the **single source of truth** for `@avip`'s PhD research project at **Okayama University** (started October 2026). All code, experiments, literature discussions, and paper drafts must strictly adhere to the unified notation, equations, threat model, dataset pipeline, and alignment guardrails defined below.

---

## 1. Project Identity, Graduation Rule, & Core Positioning
- **Research Title:** *Encrypted Similar-Patient Search for Rare Disease*
- **Researcher:** `@avip` (PhD Student, Graduate School of Environmental, Life, Natural Science and Technology, Okayama University, Japan)
- **Start Date & Duration:** October 2026 – September 2029 (36 Months / 3 Years)
- **Graduation Requirement (Confirmed by Supervisor):** Papers count toward graduation at Okayama University **only when PUBLISHED** (not merely submitted or accepted).
  - **Mandatory Graduation Target (Year 1 / 11–12 Months):** **1 International Conference (C1) + 1 Scopus Q1 Journal (J1) PUBLISHED**.
  - **Doctoral Extension Trajectory (Years 2–3 / Months 13–36):** **C2 + J2 (Q1) + Optional J3 (Q1)**.
- **Executive Summary:**
  This research builds a privacy-preserving similar-patient search system for rare genetic diseases across multiple hospitals. Participating hospitals ($M=3$ in Year 1 using **3-of-3 additive multiparty key sharing**; extended to fault-tolerant **$t$-of-$M$ threshold sharing** in Year 2) keep patient genomes encrypted under a collective public key ($pk$), convert the homomorphic score offset into additive secret shares via noise-flooded decryption-to-shares, and extract **only a 1-bit Boolean answer (`1 = Similar`, `0 = Not Similar`)** in 3-party `MP-SPDZ`.
- **Claimed Novelty (Crucial Positioning for Reviewers):**
  We do **not** claim to invent a new underlying lattice primitive, algebraic cross-multiplication itself, or the bare concept of releasing a Boolean decision instead of a continuous score (which was explored in a 2-party Okamoto–Uchiyama Euclidean-distance setting over $\le 256$ loci by **Pratapa & Essex, *JISA* 2024, `doi:10.1016/j.jisa.2024.103861`**, and via multi-round comparison sub-protocols by **Salem et al., *PoPETs* 2019**). Instead, our novelty lies in:
  1. **Architectural Co-Design for Rare-Disease Search:** Combining **Depth-1 Division-Free Jaccard Cross-Multiplication on Ultra-Sparse Rare Variants in Multiparty SIMD Integer FHE (BFV/BGV)** (which eliminates `0-0` normal-allele inflation unlike Euclidean/Hamming distance and compresses $L \in \{4096, 8192\}$ rare SNPs into a single encrypted scalar offset $\llbracket Z_i \rrbracket$ with zero network traffic) with **Noise-Flooded Decryption-to-Shares + Lightweight MPC (`edaBits`)** across an $M$-hospital committee ($M=3$) so no single hospital decrypts the threshold indicator and only a **1-bit Boolean output** is released.
  2. **Empirical Cost Evidence:** A fair, head-to-head benchmark of Threshold FHE + Hybrid 1-Bit MPC against a pure **Multi-Party Computation (MP-SPDZ)** baseline on identical 1000 Genomes VCF data and calibrated LAN/WAN profiles.
  3. **Formal & Empirical Leakage Analysis:** Quantifying information leakage under repeated 1-bit queries (Beacon-style / Linkage Disequilibrium attacks) via calibrated **Fano's Inequality / Residual Unrevealed Entropy bounds** and bounding risk via a per-clinician **Query Budget ($B$)** accounted per distinct query-time threshold $\tau = a/b$.

---

## 2. Background, Motivation, & Privacy Threat Landscape
1. **Supervisor's Frame & Guidance:**
   - Efficiently encrypt, search, and evaluate similarity over genomic databases.
   - **Practise on public data first**; target **rare disease**; simulate **1 to 3 hospitals ($H_1, H_2, H_3$)** sharing data with a reference/database and test (query) split.
   - Use **real clinical data later and very carefully** once obtained by the supervisor and approved by institutional ethics (IRB) rules.
   - Machine learning on encrypted data is positioned only as a potential Year 3 extension (RQ3), keeping Years 1–2 focused on **encrypted similar-patient search without AI**.
2. **Why Rare Disease Requires Cross-Hospital Search:**
   - Rare-disease patients are geographically scattered. Most hospitals hold zero or only 1–2 cases, so meaningful clinical comparison requires querying across multiple institutions.
3. **Why Genomic Privacy is Uniquely Critical:**
   - **Permanent & Familial:** Unlike passwords, leaked genomes cannot be revoked or reissued, and a leak automatically exposes biological relatives (parents, siblings, children).
   - **Even "Yes/No" or Summary Answers Leak Under Repeated Queries (Genomic Beacon & LD Attacks):**
     - **Shringarpure & Bustamante (*AJHG*, 2015):** Using a Likelihood-Ratio Test (LRT) over independent SNPs, an attacker re-identifies membership in a GA4GH Beacon of $N = 65$ individuals (CEU cohort) with **250 queries** ($95\%$ power, $\alpha = 0.05$), or $\approx 5,000$ queries for $N = 1,000$.
     - **von Thenen et al. (*Bioinformatics*, 2019):** Exploited **Linkage Disequilibrium (LD)** correlations between SNPs via high-order Markov chains (*QI-Attack*), achieving a **$50\times$ query reduction** — requiring **only 5 queries** for $95\%$ power on $N = 65$ individuals!
     - **Ayoz, Ayday, & Cicek (*PoPETs*, 2021, `doi:10.2478/popets-2021-0036`), Saleem, Cicek, & Sav (*Bioinformatics*, 2025, `btaf273`), & Saleem & Sav (*Turkish J. Elec. Eng. Comp. Sci.*, 2026, `doi:10.55730/1300-0632.4171`):** Demonstrated that releasing summary statistics (allele frequencies + presence bits) enables two-stage and single-stage LD optimization to reconstruct patient genomes ($F_1 \approx 0.70$–$0.714$). In similarity search, releasing raw scores or numerators enables 2-query differential perturbation ($\Delta\langle\mathbf{q},\mathbf{x}_i\rangle = \pm x_{i,j^*}$) to recover individual alleles, which then feed into LD reconstruction.
   - **Post-Quantum Role:** Lattice-based Ring Learning With Errors (**RLWE**) homomorphic encryption resists quantum attacks (*"Harvest Now, Decrypt Later"*). Note: Post-quantum storage/transport is a natural property of RLWE, not our claimed theoretical novelty.

---

## 3. Deep-Dive Breakdown of the Core Reference Journals & Research Gap

### Paper 1: PRISM (*Bioinformatics*, Oct 2025)
- **Verified Citation:** Güliz Akkaya, Nesli Erdoğmuş, and Mete Akgün. *"PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption"*, *Bioinformatics*, Vol. 41, Issue 10, Oct 2025, `btaf468` (`doi:10.1093/bioinformatics/btaf468`). Code: `github.com/mdppml/PRISM`.
- **What They Did:** Implemented **Threshold BFV in OpenFHE** (abbreviated as "TFHE" for Threshold FHE in their text, NOT Torus FHE) with **Distributed Key Generation (DKG)** (no centralized trusted dealer). Proposed `MUL-IN` (returning the encrypted count of passing variants) and `ADD-IN` (addition-intensive encoding summing variant values for affected samples and $1-\text{val}$ for unaffected samples), achieving a **$17\times$–$22\times$ speedup** over `MUL-IN`.
- **Verified Full-Text Limitation / Exact Gap:** PRISM is engineered for **locus-by-locus Mendelian inheritance variant filtering** (**autosomal recessive, autosomal dominant, and *de novo* inheritance rules across family trios and affected/unaffected sample cohorts**—checking whether the *exact same single variant locus* is shared across affected individuals and absent in unaffected controls). It **cannot** compute pairwise cross-patient multi-locus set similarity (Jaccard index $J(\mathbf{q}, \mathbf{x}_i) = \frac{|\mathbf{q}\cap\mathbf{x}_i|}{|\mathbf{q}\cup\mathbf{x}_i|} \ge \frac{a}{b}$ where patients match on a subset of polygenic/oligogenic rare loci), nor does it evaluate a division-free Jaccard cross-multiplication offset or an FHE-to-MPC 1-bit comparison gate.

### Paper 2: FAMHE (*Nature Communications*, 2021), Sav et al. (*Genome Research*, 2022), & Geva et al. (*PNAS*, 2023)
- **Verified Citations:**
  - David Froelicher et al. *"Truly privacy-preserving federated analytics for precision medicine with multiparty homomorphic encryption"*, *Nature Communications*, 12, 5910 (2021) (`doi:10.1038/s41467-021-25972-y`, implemented in **Lattigo**, Go).
  - Sinem Sav et al. *"Privacy-preserving federated neural network learning for disease-associated cell classification / genomic analysis"*, *Genome Research*, 32(3), 533–543 (2022) (`doi:10.1101/gr.276139.121`, Lattigo MHE).
  - Ravit Geva, Alexander Gusev, Yuriy Polyakov, Daniele Micciancio, Vinod Vaikuntanathan, Ahmad Al Badawi, Shafi Goldwasser, et al. *"Collaborative privacy-preserving analysis of oncological data using multiparty homomorphic encryption"*, *PNAS*, Vol. 120, No. 33, `e2304415120`, Aug 2023 (`doi:10.1073/pnas.2304415120`, implemented in **OpenFHE** across 3 medical centers).
- **What They Did:** Pioneered multi-hospital **Collective Key Generation (CKG)** and **Collective Key Switching (CKS) / Threshold Decryption**. Established formal **Noise Flooding (Smudging Lemma)** parameters:
  $$\sigma_{\text{flood}} \ge 2^{\lambda_{\text{stat}}} \cdot B_{\text{noise}} \cdot \sqrt{n}$$
  with statistical security $\lambda_{\text{stat}} \ge 40$ bits, dedicating $40$–$60$ bits of modulus $q_{\text{mod}}$ to absorb smudging noise so partial decryptions never leak secret key shares $s_m$.
- **Limitation / Gap:** Built for **macro-level cohort statistics** (Kaplan-Meier survival curves, Cox regression, logistic regression, GWAS). Does **not** address patient-level rare-variant similarity search, division-free Jaccard thresholding, or strict 1-bit decision isolation.

### Paper 3: Gong et al. (*IEEE TDSC*, Nov–Dec 2025), Namazi et al. (*Bioinformatics*, Mar 2025), & Pratapa & Essex (*JISA*, 2024)
- **Verified Citations:**
  - Chen Gong, Xiangyu Wang, Dan Zhu, Cheng Huang, Zhuoran Ma, and Jianfeng Ma. *"Enabling Efficient and Privacy-Preserving Sequence Similarity Query on Encrypted Genomes"*, *IEEE Transactions on Dependable and Secure Computing (TDSC)*, Vol. 22, Issue 6, pp. 6058–6073, 2025 (`doi:10.1109/TDSC.2025.3580140`).
  - Mina Namazi, Mohammadali Farahpoor, Erman Ayday, and Fernando Pérez-González. *"Privacy-preserving framework for genomic computations via multi-key homomorphic encryption"*, *Bioinformatics*, Vol. 41, Issue 3, Mar 2025, `btae754` (`doi:10.1093/bioinformatics/btae754`).
  - Mounika Pratapa and Aleksander Essex. *"Secure similar patients query with homomorphically evaluated thresholds"*, *Journal of Information Security and Applications (JISA)*, Vol. 85, Article 103861, 2024 (`doi:10.1016/j.jisa.2024.103861`).
- **Limitations / Gaps:**
  1. **Gong et al. (SSE + GE-Tree):** Achieves sublinear $\mathcal{O}(\log N)$ search on a single cloud server, but relies on a **single-owner symmetric key** and leaks **Search Patterns**, **Access Patterns** (visited tree nodes), and ranked distance bounds.
  2. **Namazi et al. (MK-FHE):** Avoids a single key, but independent Multi-Key FHE ciphertexts and relinearization keys expand with the number of hospitals $M$, and the protocol outputs decrypted distance values rather than a 1-bit threshold flag.
  3. **Pratapa & Essex (2024, Okamoto–Uchiyama HE + Quadratic Residuosity):** Evaluates a Boolean decision $F = [\text{ED} \le t]$ per record in a 2-party single-round setting, making it the closest prior work on releasing a decision bit rather than a raw score. However, it computes **squared Euclidean distance** over $\le 256$ loci (counting `0-0` normal matches, which fails on ultra-sparse $L \in \{4096, 8192\}$ rare-variant vectors), relies on integer-factorization Okamoto–Uchiyama HE where the hospital directly decrypts and learns each record's match bit (proof assumes 0 or 1 match), embeds $t$ into key generation, and provides no Query Budget $B$ or LD leakage analysis.

### Summary of Our Uncontested Research Gap (6 Unified Gaps: G1–G6)
- **G1 (FHE Division Barrier — Target C1 & J1):** Exact Jaccard thresholding in BFV/BGV without division or CKKS approximation errors at Multiplicative Depth = 1.
- **G2 (Score/Rank Leakage under LD Attacks — Target J1):** Suppressing continuous score and Top-$k$ leakage via hybrid FHE-to-MPC 1-bit extraction + calibrated Fano's Inequality bound and Query Budget $B$.
- **G3 (Fair FHE vs. MPC Benchmark — Target C1 & J1):** Standardized head-to-head comparison of BFV/BGV, Hybrid FHE-MPC, and pure MP-SPDZ (`edaBits`) on identical 1000 Genomes VCF cohorts over LAN and WAN.
- **G4 ($\mathcal{O}(N)$ Scan vs. Access-Pattern Leakage — Target C2 & J2):** Sub-linear biobank indexing via Oblivious MinHash LSH with dummy bucket padding.
- **G5 (Multi-Hospital WAN & Key Scaling — Target J2):** Constant-size ciphertext Multiparty/Threshold BFV across $M$ hospitals ($t$-of-$M$ threshold) + Private Variant Set Alignment.
- **G6 (Malicious Querying Client — Target J3-B):** Lattice ZK-PoK of query well-formedness ($q_j \in \{0,1\}$ and bounded Hamming weight $|\mathbf{q}|$).

---

## 4. Synchronized Research Questions & 36-Month Publication Plan

### Research Questions
1. **RQ1 (Division-Free Hybrid 1-Bit Protocol, Leakage Bound, & Cost vs. MPC — Year 1 [C1 & J1]):** Can an $M$-hospital committee ($M=3$ in Year 1) answer a similar-patient query over encrypted rare-variant vectors while releasing strictly 1 bit (with provable Fano's Inequality resistance under Query Budget $B$), and what does it cost relative to a pure **MP-SPDZ** baseline across LAN and WAN?
2. **RQ2 (Sub-Linear Biobank Indexing & Multi-Hospital Federated Scaling — Year 2 [C2 & J2]):** How can we accelerate encrypted search from linear $\mathcal{O}(N)$ to sub-linear time on biobank-scale cohorts ($N=10,000$–$100,000$) via oblivious LSH blocking without leaking access patterns, and scale across $M=3$–$10$ hospitals with heterogeneous VCF panels?
3. **RQ3 (Systematic Synthesis & Malicious Query Defense — Year 3 [J3-A or J3-B]):** How can we synthesize the 5 cryptographic genomic search paradigms into a PRISMA benchmark survey (J3-A) and/or defend against malicious querying adversaries via Lattice ZK-PoK of query correctness and dynamic LD-aware privacy budgets (J3-B)?

### Unified Publication Roadmap (Graduation Requirement: 1C + 1J PUBLISHED in Year 1; C2/J2/J3 as Years 2–3 Extension)
| Output & Status | Target Venue / Tier & Verified Dates | Submission & Publication Schedule | Clean Scope Separation (Zero C1/J1 Duplication) |
| :--- | :--- | :--- | :--- |
| **C1 (Mandatory Year 1 Conf)** | **IEEE ICCE-TW 2027 (Penghu, Taiwan)** *(2-Page Short Paper; **Verified CFP (`icce-tw.org`):** Deadline **Jan 29, 2027**, Notification **Apr 1, 2027**, Camera-Ready **May 20, 2027**, Conf **May 31–Jun 2, 2027**; Backups: IEEE EMBC 2027 [Jan 24 / Apr 23], ITC-CSCC 2027 [Feb–Mar])* | **Submit Jan 29, 2027 (Month 4)** $\to$ **Published in IEEE Xplore Month 9–10** | **G1 Only (Single-Key Prototype):** Division-free Jaccard offset $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$ with Guards 1 & 2 ($t=1032193$, $|\mathbf{q}|,|\mathbf{x}_i|\ge 1$), Depth 1, and 1 single-key latency table on 1000G Phase 3 Chr 22 (**Tier 1a `JPT` $N=104$** & **Tier 1b `EAS` $N=504$**). *(No MPC, no multi-hospital CKG, no Fano proof in C1).* |
| **J1 (Mandatory Year 1 Q1 Journal)** | **IEEE Access (Primary Fast-Track Q1)** \| Backups (100% Q1): *Bioinformatics*, *IEEE JBHI*, *Computers in Biology and Medicine* | **Submit by Month 6 (Mar 2027)** $\to$ **Published Month 11–12 (Aug–Sep 2027)** (Year 1) | **G1 + G2 + G3 (>70% new over C1):** **3-Hospital (`3-of-3` Additive Multiparty) BFV/BGV** + Hybrid FHE-to-MPC 1-bit gate (`edaBits`, Mode A & Mode B) + Residual Unrevealed Entropy bound & Query Budget $B$ + Fair LAN/WAN benchmark vs. 3-party MP-SPDZ across the **3-Tier 1000G Phase 3 + NCBI ClinVar Dataset (`N=104 JPT`, `N=504 EAS`, `N=2,504 Full 1000G` across 3 hospitals, plus LD-resampled `N=10,000`)**. |
| **C2 (Year 2 Extension Conf)** | **IEEE BIBM 2027/2028** / *APBC 2028* / *RECOMB* | **Submit Month 15–17** $\to$ **Published Month 20–21** (Year 2) | **G4:** Oblivious MinHash LSH blocking with dummy bucket padding for sub-linear biobank search ($N=10,000$–$100,000$). |
| **J2 (Year 2/3 Extension Q1)** | **IEEE Access (Q1)** \| Backups (100% Q1): *IEEE TDSC*, *IEEE JBHI*, *JAMIA* | **Submit Month 21–22** $\to$ **Published Month 25–27** (Year 2/3) | **G4 + G5 (>55% new over C2):** Upgrades from `3-of-3` additive to **fault-tolerant $t$-of-$M$ Shamir Threshold BFV** ($M=5$–$10$ hospitals, tolerating offline hospitals) over WAN + Private Variant Set Alignment. |
| **J3 (Year 3 Optional Q1)** | **IEEE Access (Q1)** \| Backups (100% Q1): *Briefings in Bioinformatics* (J3-A) / *IEEE TIFS* (J3-B) | **Submit Month 26–28** $\to$ **Published Month 31–33** (Year 3) | **Option J3-A:** PRISMA Survey & Threat Modeling SoK.<br>**Option J3-B (G6):** Lattice ZK-PoK of query well-formedness ($1 \le |\mathbf{q}| \le w_{\max}$) + dynamic LD-aware budget. |

---

## 5. Complete Technical Architecture, Unified Notation, & 7-Step Protocol

### A. Step 0: 3-Tier Public Data Pipeline (Q1 / IEEE Transactions Standard), $\text{MAF} < 1\%$ Definition, & Japanese Genomic Ecosystem
- **3-Tier Public Population VCF (`ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz`):**
  All three real-human evaluation tiers are extracted from the **exact same 1000 Genomes Project Phase 3 Chromosome 22 VCF** ($\approx 204\text{ MB}$) and its sample panel (`integrated_call_samples_v3.20130502.ALL.panel`):
  1. **Tier 1a — Homogeneous Japanese Cohort (`--pop JPT`, $N = 104$ individuals, $208$ haplotypes):** Controls for ancestry/population stratification bias and serves as the primary cohort for **C1** and the Japanese baseline in **J1**.
  2. **Tier 1b — Homogeneous East Asian Super-Population (`--pop EAS`, $N = 504$ individuals, $1,008$ haplotypes: `JPT` 104 + `CHB` 103 + `CHS` 105 + `CDX` 93 + `KHV` 99):** Provides $1,008$ East Asian haplotypes so that $\text{MAF}_{\text{EAS}} < 1\%$ ($1\text{–}10$ allele copies) is statistically rich and free of singleton degeneracy.
  3. **Tier 2 — Full Multi-Hospital Real Cohort (`--pop ALL`, $N = 2,504$ unrelated individuals, $5,008$ haplotypes):** Partitioned across **3 hospitals ($H_1 = 835, H_2 = 835, H_3 = 834$ patients)** to provide Q1 / *IEEE Transactions*-grade empirical scalability curves ($N \in \{104, 504, 1000, 2504\}$ and $L \in \{4096, 8192, 100000\}$) in **J1**.
- **Exact Definition of Rare Variants ($\text{MAF} < 1\%$):**
  - In a small sample of $N = 104$ diploid individuals ($208$ haplotypes), an in-sample frequency $< 1\%$ corresponds to $\le 2$ allele copies (almost exclusively singletons).
  - Therefore, Step 0 defines **rare biallelic SNPs** using **External Reference Population Allele Frequency $\text{MAF}_{\text{ref}} < 1\%$** (`INFO/EAS_AF < 0.01` from **1000 Genomes East Asian [EAS, $N=504$]** or `INFO/AF < 0.01` from **Global [$N=2,504$]**, or **ToMMo jMorp 54KJPN / gnomAD**), OR in-sample minor allele count $\text{MAC}_{\text{JPT}} \in \{1,\dots,4\}$ ($\text{MAF}_{\text{JPT}} \le 2\%$) when operating standalone on $N=104$ JPT (while on Tier 1b `EAS` [$N=504$] and Tier 2 `ALL` [$N=2,504$], in-sample $\text{MAF} < 1\%$ directly corresponds to $\text{MAC}_{\text{EAS}} \in \{1..10\}$ and $\text{MAC}_{\text{ALL}} \in \{1..50\}$).
  - Genotypes are encoded as binary carrier vectors $\mathbf{q}, \mathbf{x}_i \in \{0,1\}^L$ ($L \in \{4096, 8192\}$, plus multi-batch $L = 100,000$ across $13$ ciphertexts):
    - `1` = Carrier (`0/1` heterozygous or `1/1` homozygous alternate)
    - `0` = Reference (`0/0` homozygous reference)
- **Tier 3 — NCBI ClinVar Pathogenic Spike-In & Biobank Resampling ($N = 10,000$–$100,000$):** Following **PRISM (*Bioinformatics* 2025)**, download `clinvar.vcf.gz` (GRCh37 Chromosome 22 `CLNSIG=Pathogenic` / `Likely_pathogenic` rare disease loci) and plant a disease signature of **$k = 20$ genuine ClinVar (or MGeND) pathogenic variant coordinates** into case rows at **70% to 100% penetrance** over the real 1000 Genomes background. For large-scale latency curves ($N = 10,000$ in `J1`; $N = 100,000$ in `C2`/`J2`), expand haplotypes via LD-preserving **HAPGEN2 / msprime**. State openly in all papers that this evaluates cryptographic cost, exactness, and statistical retrieval power—not clinical diagnostic discovery.
- **Multi-Hospital Split:** Partition individuals across **3 simulated hospitals ($H_1, H_2, H_3$)** with **uneven case counts**, and hold out a subset of cases as **clinician test queries**.
- **Japanese Genomic Database Mapping (Context for Future Real Data at Okayama University):**
  - **1000 Genomes JPT ($N=104$):** Open public technical baseline.
  - **jMorp / ToMMo (54KJPN):** Japanese population allele frequency reference (local equivalent of `gnomAD`).
  - **MGeND:** Japanese clinical pathogenic variant database (local equivalent of `ClinVar`).
  - **IRUD (Initiative on Rare and Undiagnosed Diseases):** Japan's national rare-disease network — **Okayama University Hospital is an official IRUD Clinical Hub** (candidate for future IRB-approved real data).

### B. Unified Mathematical Formulation: Division-Free Jaccard Thresholding & Edge-Case Guards
Given binary rare-variant query vector $\mathbf{q} \in \{0,1\}^L$, database patient vector $\mathbf{x}_i \in \{0,1\}^L$, pre-computed active variant counts (norms) $|\mathbf{q}| = \sum_{j=1}^L q_j$ and $|\mathbf{x}_i| = \sum_{j=1}^L x_{i,j}$, and shared variant count (inner product) $\langle \mathbf{q}, \mathbf{x}_i \rangle = \sum_{j=1}^L q_j x_{i,j}$:
- **Guard 1 (Non-Empty Vector Guard):** Valid queries and indexed rare-disease records MUST satisfy $1 \le |\mathbf{q}| \le w_{\max}$ and $1 \le |\mathbf{x}_i| \le w_{\max}$ (e.g., $w_{\max} = 500$ for $\text{MAF}_{\text{ref}} < 1\%$). If both $\mathbf{q} = \mathbf{0}$ and $\mathbf{x}_i = \mathbf{0}$, $J(\mathbf{0}, \mathbf{0}) = 0/0$ is undefined while $Z_i = 0$ would falsely evaluate $\mathbb{I}(Z_i \ge 0) = 1$. Requiring $|\mathbf{q}| \ge 1$ guarantees $|\mathbf{q}| + |\mathbf{x}_i| \ge 1$, so disjoint vectors ($\langle \mathbf{q}, \mathbf{x}_i \rangle = 0$) always yield $Z_i = -a(|\mathbf{q}| + |\mathbf{x}_i|) \le -a < 0$.
- **Guard 2 (`plain_modulus` Wrap-Around Guard):** Set `plain_modulus` **$t = 1,032,193$** (20-bit NTT prime, signed range $[-516096, +516096]$) as the default so $Z_i$ never wraps around modulo $t$ even on dense vectors ($Z_{\min} = -aL$). When using $t = 65,537$ (signed range $[-32768, +32768]$), enforcing $|\mathbf{q}|, |\mathbf{x}_i| \le w_{\max} = 500$ keeps $|Z_i| \le (a+b)w_{\max} \ll 32,768$.
- **Division-Free Cross-Multiplication Formula:** For any rational query-time threshold $\tau = \frac{a}{b} \in (0,1] \cap \mathbb{Q}$ (with coprime integers $a, b \in \mathbb{Z}^+$):
  $$J(\mathbf{q}, \mathbf{x}_i) = \frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} \ge \frac{a}{b} \iff Z_i = (a+b)\,\langle \mathbf{q}, \mathbf{x}_i \rangle - a\,(|\mathbf{q}| + |\mathbf{x}_i|) \ge 0$$
  - $Z_i \ge 0 \implies b_i = 1$ (**Similar / Match**)
  - $Z_i < 0 \implies b_i = 0$ (**Not Similar / No Match**)
  - **Threshold Calibration Guardrail:** Fractions such as $1/2, 1/3, 3/4$ in cryptographic test harnesses (`jaccard_bfv_singlekey.py`) are illustrative algebraic test points only—**not** a fixed clinical standard or a "threshold agreed by hospitals" (never write that phrase in manuscripts). In empirical evaluations, calibrate $\tau = a/b$ on real rare-variant data via ROC analysis (planted same-disease pairs vs. background pairs, e.g., $20$ shared signature variants on $|\mathbf{q}|,|\mathbf{x}_i| \approx 59 \implies J \approx 20/98 \approx 0.20$), treat $a/b$ as a query-time parameter, and charge the per-clinician **Query Budget $B$** for each distinct $\tau$ queried.

### C. The 7-Step Encrypted Pipeline (Unified Committee Architecture)
1. **Step 1 (Collective / Distributed Key Generation — CKG/DKG):** The committee of $M$ hospitals ($M=3$: $H_1, H_2, H_3$ in Year 1; $t$-of-$M$ threshold in Year 2) generates a joint public key $pk = (p_0, p_1) \in \mathcal{R}_q^2$ without any central Key Authority or trusted dealer. Each hospital $H_m$ holds only its secret key share $s_m$.
2. **Step 2 (Hospital Vector SIMD Encryption):** Each hospital encrypts its patient binary vectors $\mathbf{x}_i \in \{0,1\}^L$ and norms $|\mathbf{x}_i|$ under $pk$ using **BFV or BGV** (`poly_modulus_degree` $n = 8192$, `plain_modulus` $t \in \{65537, 1032193\}$).
3. **Step 3 (Query Encryption):** The clinician encrypts the query vector $\mathbf{q} \in \{0,1\}^L$ and norm $|\mathbf{q}|$ under the same joint key $pk$.
4. **Step 4 (Homomorphic Inner Product & Score Offset $\llbracket Z_i \rrbracket$):**
   - The untrusted cloud server multiplies ciphertexts slot-by-slot (`EvalMult(ct_q, ct_x)`).
   - **Row-Swap Aware Slot Summation:** Because BFV/BGV `BatchEncoder` organizes $n=8192$ slots as a $2 \times 4096$ matrix, summing $L=4096$ slots requires $\log_2(4096) = 12$ cyclic column rotations (`EvalRotate` + `EvalAdd`), whereas summing all $L=8192$ slots requires **$12$ column rotations plus $1$ row-swap rotation (`EvalRotateRows`)** so Slot 0 holds the exact inner product $\langle \mathbf{q}, \mathbf{x}_i \rangle$.
   - The server then evaluates the affine linear combination $\llbracket Z_i \rrbracket = (a+b)\,\llbracket \langle \mathbf{q}, \mathbf{x}_i \rangle \rrbracket - a(\llbracket |\mathbf{q}| \rrbracket + \llbracket |\mathbf{x}_i| \rrbracket)$ at **Multiplicative Depth = 1**.
5. **Step 5 (Noise-Flooded Distributed Decryption-to-Shares):**
   - Directly decrypting $\llbracket Z_i \rrbracket$ would leak the integer margin $Z_i$. Evaluating $\mathbb{I}(Z_i \ge 0)$ purely inside BFV requires a degree-$(t-1)$ comparison polynomial (depth $12$–$16$).
   - Instead, the cloud sends the scalar ciphertext $\llbracket Z_i \rrbracket$ to the hospital committee $H_1, \dots, H_M$. Each hospital $H_m$ samples a random arithmetic mask $[Z_i]_m \in \mathbb{Z}_t$ and executes 1-round **Public Collective Key Switching / Decryption-to-Shares (PCKS)** with statistical **Noise Flooding** ($\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$ via the Smudging Lemma):
     $$h_{i,m} = c_1 \cdot s_m + e_{\text{flood},m} - \Delta_t \cdot [Z_i]_m \pmod{q_{\text{mod}}}$$
     yielding additive secret shares $\sum_{m=1}^M [Z_i]_m \equiv Z_i \pmod t$ across the hospital committee, where no party learns $Z_i$.
6. **Step 6 (Hospital Committee MPC 1-Bit Extraction & Output Modes):**
   - The hospital committee executes a single comparison gate $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ over the secret shares $\{[Z_i]_m\}_{m=1}^M$ in **MP-SPDZ** using mixed arithmetic-binary `edaBits` (Escudero et al., *CRYPTO 2020*; Keller, *ACM CCS 2020*).
   - Depending on the clinical query policy, the committee opens **strictly 1 bit**:
     - **Mode A (Cohort Existence / Beacon Mode — 1 Bit per Query):** Evaluates an oblivious OR-tree $B_{\text{OR}} = \bigvee_{i=1}^N b_i \in \{0,1\}$, releasing **1 bit total per query** across the cohort ($I(\mathcal{D}; B_{\text{OR}}) \le 1\text{ bit}$).
     - **Mode B (Per-Patient Match Flag — 1 Bit per Target Patient):** Releases $b_i \in \{0,1\}$ for candidate $i$. Because $b_i$ depends solely on $(\mathbf{q}, \mathbf{x}_i)$, each query leaks at most $H(b_i) = H_2(\alpha) \le 1\text{ bit}$ about target patient $\mathbf{x}_i$ (where $\alpha = \mathbb{P}(b_i = 1) \ll 0.5$ is the rare-disease match rate).
7. **Step 7 (Per-Clinician Query Budget $B$ & Rigorous Residual Unrevealed Entropy Bound):**
   - Enforces a strict query budget $B$ per clinician. By Shannon's chain rule and Data Processing Inequality ($I(\mathbf{X}_i; \mathbf{b}_{1:B}) \le B \cdot H_2(\alpha) \le B$), for any target patient $\mathbf{X}_i \in \{0,1\}^L$ with LD-adjusted entropy $H(\mathbf{X}_i) = L \cdot \bar{h}_{\text{LD}}$, the **Residual Unrevealed Genomic Entropy Ratio** satisfies the exact non-heuristic identity bound:
     $$\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} = 1 - \frac{I(\mathbf{X}_i; \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{L \cdot \bar{h}_{\text{LD}}}$$
   - **Step 0 Single-Ciphertext Regime ($L = 8,192$, $\text{MAF}_{\text{ref}} < 1\%$, $H(\mathbf{X}_i) \approx 370$–$655\text{ bits}$):** Under a clinical **Query Budget $B = 10$–$20$ queries**, at least **$94.6\%–96.9\%$ of the patient's rare-variant entropy remains unrevealed** (worst-case $H_2(\alpha)=1\text{ bit}$) and **$\ge 99.2\%$** remains unrevealed under realistic match rate $\alpha \le 0.02$. *(In contrast, allowing $K=500$ unbudgeted boundary queries on $L=8,192$ would lower unrevealed entropy to $\sim 23.7\%$, proving mathematically why Query Budget $B \le 20$ is essential!)*
   - **Full Multi-Batch Clinical Regime ($L = 100,000$ SNPs across 13 ciphertexts, $H(\mathbf{X}_i) = 25,000\text{ bits}$):** Even up to $B = 500$ queries, **$\ge 98.0\%$ of genomic entropy remains unrevealed**.

---

## 6. Current Progress & Historical Context of Pre-Repository Exploratory Scripts

### 1. In-Repository Plaintext Algebraic Sandbox (`fhe_genomic_sandbox.py`)
- Located at `scripts/sandbox/fhe_genomic_sandbox.py`. Uses Python's exact rational `fractions.Fraction` on $100$ simulated patients ($15$ rare-disease cases planted with $k=20$ pathogenic loci at $85\%$ penetrance, $85$ controls) across $L = 4,096$ rare variant loci ($\text{MAF}_{\text{ref}} < 1\%$).
- Confirms **100.0% exact algebraic equivalence** ($0$ discrepancies across $99$ pairs) between rational Jaccard $J(\mathbf{q}, \mathbf{x}_i) \ge a/b$ and the division-free integer offset $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|) \ge 0$. *(Note: This script is a plaintext mathematical verification sandbox, not an RLWE encryption benchmark).*

### 2. Pre-Repository Exploratory Scripts (`prep_jpt.py`, `demo_hamming_he.py`, `genomik_demo.py`)
- **Provenance Note:** These three exploratory scripts were run in an external pre-repository environment (local/Colab test prior to Oct 20, 2026) and are **not stored in this folder**.
- They extracted $N=104$ JPT individuals from 1000 Genomes Chr22 VCF ($4,096$ SNPs) and tested single-key BFV in TenSEAL (`poly_modulus_degree = 8192`, `plain_modulus = 1,032,193`, KeyGen `0.49 s`, ciphertext size `~422 KB`, `ct×ct` evaluation `102.2 ms / patient`).
- **Why Those Pre-Repo Scripts Are Superseded (Strict Guardrails):**
  1. `genomik_demo.py` tested Mendelian Trio filtering (PRISM's scope, not ours).
  2. `prep_jpt.py` used common SNPs ($\text{MAF} \ge 5\%$) instead of rare variants ($\text{MAF}_{\text{ref}} < 1\%$).
  3. `demo_hamming_he.py` computed **Hamming Distance** and decrypted Top-5 distance scores (which fails on sparse rare-variant vectors because `0-0` normal matches dominate $\sim 99\%$ of slots, and score decryption violates our 1-bit privacy guarantee).
  - All new scripts in this repository (`claude_workspace/scripts/` or root) MUST implement **Step 0 ($\text{MAF}_{\text{ref}} < 1\%$) + Exact Division-Free Jaccard Offset $Z_i$ + Hybrid FHE-to-MPC 1-Bit Extraction**.

---

## 7. Lab Alignment Questions & Resolved Decisions
1. **Definition of Similarity:** Shared rare variants ($\text{MAF}_{\text{ref}} < 1\%$) via Exact Jaccard threshold $J(\mathbf{q}, \mathbf{x}_i) \ge a/b$.
2. **Database & Committee Topology:** Encrypted patient vectors evaluated on an untrusted cloud server; secret key shares held by a $t$-of-$M$ hospital committee ($M=3$ in Year 1) with no central Key Authority.
3. **Role of AI / Machine Learning:** Kept out of Years 1–2; reserved only as a potential Year 3 extension.
4. **Public Dataset Setup (3-Tier Q1 / Transactions Standard):** 1000 Genomes Phase 3 Chr 22 across **Tier 1a (`N=104 JPT`)**, **Tier 1b (`N=504 EAS`)**, and **Tier 2 (`N=2,504 Full 1000G` across 3 hospitals)** + **Tier 3 (`NCBI ClinVar` / `MGeND` pathogenic spike-in & `HAPGEN2/msprime` scaling to `N=10,000–100,000`)**.
5. **Real Clinical Data Plan:** Future integration via Okayama University Hospital (official **IRUD** Clinical Hub) pending IRB approval.
6. **Graduation Counting Rule (RESOLVED):** **Published** status is required for graduation (not merely submitted/accepted).
