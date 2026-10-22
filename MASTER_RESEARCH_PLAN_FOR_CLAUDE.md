# MASTER RESEARCH PLAN & SYSTEM CONTEXT (FOR CLAUDE AI INTEGRATION)

> **System Instruction for Claude:**  
> Read and internalize this document as the **single source of truth** for `@avip`'s PhD research project at **Okayama University** (started October 2026). All code, experiments, literature discussions, and paper drafts you generate must strictly adhere to the scope, equations, threat model, dataset pipeline, and alignment guardrails defined below.

---

## 1. Project Identity & Core Positioning
- **Research Title:** *Encrypted Similar-Patient Search for Rare Disease*
- **Researcher:** `@avip` (PhD Student, Graduate School of Environmental, Life, Natural Science and Technology, Okayama University, Japan)
- **Start Date & Duration:** October 2026 (36 Months / 3 Years)
- **Graduation & Publication Target:** **3 Q1 Journal Papers (J1–J3) + 2 International Conferences (C1–C2)** within 36 months.
- **Executive Summary:**
  This research builds a privacy-preserving similar-patient search system for rare genetic diseases across multiple hospitals. Participating hospitals keep patient genomes encrypted under a joint public key, a committee of hospitals jointly decrypts **only a 1-bit answer (`1 = Similar`, `0 = Not Similar`)**, and the research measures both the **computational/communication cost** and the **information leakage** of doing so.
- **Claimed Novelty (Crucial Positioning for Reviewers):**
  We do **not** claim a new cryptographic primitive. Threshold FHE already exists mathematically. Our novelty lies in:
  1. **The Clinical Application:** Cross-hospital rare-disease similar-patient search over sparse binary variant vectors releasing strictly **1 bit**.
  2. **Empirical Cost Evidence:** A fair, head-to-head benchmark of Threshold FHE (BFV/BGV) against a pure **Multi-Party Computation (MPC / MP-SPDZ)** baseline on identical data and hardware.
  3. **Formal & Empirical Leakage Analysis:** Quantifying information leakage under repeated 1-bit queries (Beacon-style / Linkage Disequilibrium attacks) and bounding risk via a per-clinician **Query Budget ($B$)**.

---

## 2. Background, Motivation, & Privacy Threat Landscape
1. **Supervisor's Frame & Guidance:**
   - Efficiently encrypt, search, and evaluate similarity over genomic databases.
   - **Practise on public data first**; target **rare disease**; simulate **1 to 3 hospitals** sharing data with a training/reference and test (query) split.
   - Use **real clinical data later and very carefully** once obtained by the supervisor and approved by institutional ethics (IRB) rules.
   - Machine learning on encrypted data is positioned as a potential extension (Year 3 / RQ3), whereas the core foundation is a **similar-or-not search over an encrypted database without AI**.
2. **Why Rare Disease Requires Cross-Hospital Search:**
   - Rare-disease patients are geographically scattered. Most hospitals hold zero or only 1–2 cases, so meaningful clinical comparison requires querying across multiple institutions.
3. **Why Genomic Privacy is Uniquely Critical:**
   - **Permanent & Familial:** Unlike passwords, leaked genomes cannot be revoked or reissued, and a leak automatically exposes biological relatives (parents, siblings, children).
   - **Even "Yes/No" Answers Leak Under Repeated Queries (Genomic Beacon Attacks):**
     - **Shringarpure & Bustamante (*AJHG*, 2015):** Using a Likelihood-Ratio Test (LRT) over independent SNPs, an attacker re-identifies membership in a GA4GH Beacon of $N = 65$ individuals (CEU cohort) with **250 queries** ($95\%$ power, $\alpha = 0.05$), or $\approx 5,000$ queries for $N = 1,000$ ($m = \mathcal{O}(N)$).
     - **von Thenen et al. (*Bioinformatics*, 2019 / Bilkent MS Thesis 2017):** Exploited **Linkage Disequilibrium (LD)** correlations between SNPs via high-order Markov chains (*Query-Inference / QI-Attack*), achieving a **$50\times$ query reduction** — requiring **only 5 queries** for $95\%$ power (and **10 queries** for $>99\%$ power) on $N = 65$ individuals!
   - **Post-Quantum Role:** Lattice-based Ring Learning With Errors (**RLWE**) homomorphic encryption resists quantum attacks (*"Harvest Now, Decrypt Later"*). Note: Post-quantum storage/transport is a natural property of RLWE, not our claimed theoretical novelty.

---

## 3. Deep-Dive Breakdown of the 3 Core Reference Journals & Research Gap

### Paper 1: PRISM (*Bioinformatics*, Oct 2025)
- **Citation:** Güliz Akkaya, Nesli Erdoğmuş, and Mete Akgün. *"PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption"*, *Bioinformatics*, Vol. 41, Issue 10, 2025 (`btaf468`). Code: `github.com/mdppml/PRISM`.
- **What They Did:** Implemented **Threshold BFV in OpenFHE** with **Distributed Key Generation (DKG)** (no centralized trusted dealer). Proposed `ADD-IN` (addition-intensive encoding) to replace boolean multiplications with linear integer sums over SIMD-packed VCF variants, achieving a **$17\times$–$22\times$ speedup** over `MUL-IN`.
- **Limitation / Gap:** PRISM is strictly engineered for **Mendelian Family Trio filtering** (matching an affected child against their biological mother and father for autosomal recessive, dominant, or *de novo* inheritance). It **cannot** compute cross-patient similarity (Jaccard index) across unrelated patients at different hospitals, nor does it evaluate a 1-bit threshold comparison gate.

### Paper 2: FAMHE (*Nature Communications*, 2021) & Geva et al. (*PNAS*, 2023)
- **Citations:**
  - David Froelicher et al. *"Truly privacy-preserving federated analytics for precision medicine with multiparty homomorphic encryption"*, *Nature Communications*, 12, 5910 (2021). (Implemented in **Lattigo**, Go).
  - Ravit Geva et al. *"Collaborative privacy-preserving analysis of oncological data using multiparty homomorphic encryption"*, *PNAS*, 120(33), e2304415120 (2023). (Implemented in **OpenFHE** across 3 medical centers).
- **What They Did:** Pioneered multi-hospital **Collective Key Generation (CKG)** and **Collective Key Switching (CKS) / Threshold Decryption**. Established formal **Noise Flooding (Smudging Lemma)** parameters:
  $$\sigma_{\text{flood}} \ge 2^{\lambda_{\text{stat}}} \cdot B_{\text{noise}} \cdot \sqrt{N_{\text{ring}}}$$
  with statistical security $\lambda_{\text{stat}} \ge 40$ bits (or $80$ bits), dedicating $40$–$60$ bits of modulus $q$ to absorb smudging noise so partial decryptions never leak secret key shares $s_i$.
- **Limitation / Gap:** Built for **macro-level cohort statistics** (Kaplan-Meier survival curves, Cox proportional hazards regression, GWAS). Does **not** address patient-level rare-variant similarity search, division-free Jaccard thresholding, or strict 1-bit decision isolation.

### Paper 3: Gong et al. (*IEEE TDSC*, Nov–Dec 2025)
- **Citation:** Chen Gong, Xiangyu Wang, Dan Zhu, Cheng Huang, Zhuoran Ma, and Jianfeng Ma. *"Enabling Efficient and Privacy-Preserving Sequence Similarity Query on Encrypted Genomes"*, *IEEE Transactions on Dependable and Secure Computing (TDSC)*, Vol. 22, Issue 6, pp. 6058–6073, 2025.
- **What They Did:** Built a fast sequence similarity query system using **Searchable Symmetric Encryption (SSE)** and a hierarchical tree index (**GE-Tree**) on a single outsourced cloud server, achieving sublinear $\mathcal{O}(\log M)$ search time.
- **Limitation / Gap:**
  1. **Single-Owner Symmetric Key Model:** Cannot operate across mutually distrustful hospitals where no single authority is allowed to hold the master symmetric key.
  2. **Severe Information Leakage:** Tree traversal over SSE leaks **Search Patterns** (repeated queries), **Access Patterns** (which GE-Tree nodes are visited), and outputs ranked sequence IDs/distance bounds rather than a 1-bit flag. Collusion between the cloud and a querier compromises the index.

### Summary of Our Uncontested Research Gap
No existing work combines: **(1) Decentralized multi-hospital Threshold BFV/BGV ($t$-of-$n$ committee)** + **(2) Division-free Jaccard similarity over sparse rare-disease variants ($\text{MAF} < 1\%$)** + **(3) Strictly 1-bit decision release with zero intermediate score or access-pattern leakage** + **(4) Fair benchmark against MP-SPDZ and formal leakage control under Beacon/LD attacks**.

---

## 4. Research Questions (RQ1–RQ3) & 36-Month Publication Plan

### Research Questions
1. **RQ1 (Boolean Threshold Query & Cost vs. MPC — Year 1):** Can a $t$-of-$n$ hospital committee answer a similar-patient query over encrypted genotype vectors while releasing only 1 bit, and what does it cost to encrypt, search, and compare relative to an **MP-SPDZ** baseline?
2. **RQ2 (Leakage & Query Budget Control — Year 2):** What does repeated 1-bit querying reveal under Beacon-style inference attacks, and how far does a per-clinician **query budget $B$** reduce reconstruction risk?
3. **RQ3 (Stretch Extension — Chosen at Month 12 Gate for Year 3):** One of: (a) a dynamic hospital committee, (b) lattice-based zero-knowledge proofs of query correctness, or (c) machine learning on encrypted genomic data.

### Publication Roadmap (3 Q1 Journals + 2 International Conferences)
| Output | Target Venue / Tier | Timing / Deadline | Core Scope |
| :--- | :--- | :--- | :--- |
| **C1 (Conf #1)** | **IEEE ICCE-TW 2027 (Penghu, Taiwan)** *(2-Page Short Paper)* | **Deadline: Jan 29, 2027** (By Month 4–5) | Boolean threshold query on public data (1000 Genomes + planted signatures), first cost numbers against MPC (RQ1). |
| **J1 (Q1 Journal #1)** | Fast-Track Q1 (*IEEE Access* / *MDPI Mathematics* / *Bioinformatics* / *IEEE JBHI*) | **Submit in Year 1** (~Month 9–10) | Full multi-hospital system & empirical study ($N=1,000$ patients, WAN simulation, full BFV vs. MP-SPDZ benchmark — RQ1). |
| **C2 (Conf #2)** | International Conference | **By Month 16** (Year 2) | Repeated-query attack model & empirical query budget evaluation (RQ2). |
| **J2 (Q1 Journal #2)** | Q1 Journal (*IEEE TDSC* / *JAMIA*) | **Submit in Year 2** | Formal leakage analysis (aggregate 1-bit entropy vs. LD Beacon attacks), query budget $B$, and its cost (RQ2). |
| **J3 (Q1 Journal #3)** | Q1 Journal | **Submit Months 26–28** (Year 3) | Chosen RQ3 extension (or full-scale clinical evaluation once IRB-approved real data is integrated). |

---

## 5. Complete Technical Architecture, Mathematical Formulation, & 7-Step Protocol

### A. Step 0: Public Data Pipeline & Japanese Genomic Ecosystem
- **Public Population VCF:** Start from **1000 Genomes Project Phase 3 VCF** (specifically the **104 Japanese individuals in Tokyo — JPT cohort on Chromosome 22**). Using a single population (JPT) controls for **ancestry bias**, as rare variants cluster strongly by population.
- **Rare Variant Filtering:** Keep **biallelic SNPs** with Minor Allele Frequency **$\text{MAF} < 1\%$** in one region. Map genotypes to binary vectors $a, b \in \{0,1\}^m$:
  - `1` = Carrier (`0/1` heterozygous or `1/1` homozygous alt)
  - `0` = Reference (`0/0` homozygous ref)
- **Synthetic Rare-Disease Signature Planting:** Because 1000 Genomes JPT consists of healthy individuals, plant a synthetic disease signature of **$k$ rare pathogenic variants** (guided by **ClinVar** or Japan's **MGeND**) into a small set of case rows, with **70% to 100% of the signature present per case plus natural background noise**. State openly in all papers that this is simulated to evaluate cost and correctness, not clinical diagnostic accuracy.
- **Multi-Hospital Split:** Partition individuals across **3 simulated hospitals ($H_1, H_2, H_3$)** with **uneven case counts**, and hold out a subset of cases as **clinician test queries**.
- **Japanese Genomic Database Mapping (Context for Future Real Data at Okayama University):**
  - **1000 Genomes JPT (104 individuals):** Open public technical baseline.
  - **jMorp / ToMMo (54KJPN):** Japanese allele frequency database (local equivalent of `gnomAD`).
  - **MGeND:** Japanese clinical pathogenic variant database (local equivalent of `ClinVar`).
  - **IRUD (Initiative on Rare and Undiagnosed Diseases):** Japan's national rare-disease network — **Okayama University Hospital is an official IRUD Clinical Hub** (prime candidate for future IRB-approved clinical data).
  - **JGA / NBDC & BioBank Japan:** Controlled-access Japanese repositories.

### B. Mathematical Formulation: Division-Free Jaccard Thresholding
Given binary rare-variant vectors $a, b \in \{0,1\}^m$, active variant counts (norms) $|a| = \sum_{k=1}^m a_k$ and $|b| = \sum_{k=1}^m b_k$, and shared variant count (inner product) $ip = \langle a, b \rangle = \sum_{k=1}^m a_k b_k$:
- Standard Jaccard similarity is:
  $$J(a,b) = \frac{|a \cap b|}{|a \cup b|} = \frac{ip}{|a| + |b| - ip}$$
- Because exact integer FHE schemes (**BFV / BGV**) cannot perform division, we test whether $J(a,b) \ge \frac{p}{q}$ (for integer threshold parameters $p, q$, e.g., $\frac{p}{q} = \frac{1}{2}$ for $50\%$) by cross-multiplying into an exact integer **Score Offset $d$**:
  $$J(a,b) = \frac{ip}{|a| + |b| - ip} \ge \frac{p}{q} \iff (p+q)\,ip \ge p\,(|a| + |b|) \iff d = (p+q)\,ip - p\,(|a| + |b|) \ge 0$$
  - $d \ge 0 \implies b = 1$ (**Similar**)
  - $d < 0 \implies b = 0$ (**Not Similar**)

### C. The 7-Step Encrypted Pipeline
1. **Step 1 (Collective Key Generation):** A committee of hospitals generates a joint public key $pk = (b, a) \in R_q^2$. Each member $H_i$ holds only a secret key share $s_i$.
2. **Step 2 (Hospital Vector SIMD Encryption):** Each hospital encrypts its patient binary vectors $b \in \{0,1\}^m$ and norms $|b|$ with **BFV or BGV**, packing thousands of variant positions into a single ciphertext via **SIMD slot packing** (`poly_modulus_degree = 8192`).
3. **Step 3 (Query Encryption):** The clinician encrypts the query vector $a$ and norm $|a|$ under the same joint key $pk$.
4. **Step 4 (Homomorphic Inner Product & Score Offset $d$):** The untrusted server multiplies ciphertexts slot-by-slot (`EvalMult(ct_a, ct_b)`), sums the slots via $\log_2(m)$ cyclotomic rotations (`EvalRotate` + `EvalAdd`) to obtain $\text{ct}_{ip}$ in Slot 0, and computes the linear score offset $\text{ct}_d = (p+q)\,\text{ct}_{ip} - p(\text{ct}_{|a|} + \text{ct}_{|b|})$ at **multiplicative depth = 1**.
5. **Step 5 (Encrypted Comparison $d \ge 0$ to 1 Bit — Resolution & Mitigation):**
   - *Why Step 5 is non-trivial:* Directly decrypting $\text{ct}_d$ leaks the exact score margin $d$ (violating the 1-bit rule). Evaluating $\text{sign}(d)$ purely inside BFV requires a polynomial of degree $t-1$ (multiplicative depth $12$–$16$, taking seconds and requiring huge ring parameters).
   - *Primary Resolution (Hybrid FHE-to-MPC via Decryption-to-Shares):*
     1. Server sends $\text{ct}_d$ to the hospital committee.
     2. Instead of decrypting to plaintext, each committee member $H_i$ samples a random arithmetic share $[d]_i \in \mathbb{Z}_t$ and executes noise-flooded **Public Collective Key Switching (PCKS)**:
        $$h_i = c_1 \cdot s_i + e_{\text{flood},i} - \Delta \cdot [d]_i \pmod q$$
        yielding additive secret shares $\sum_{i=1}^n [d]_i \equiv d \pmod t$ where no party learns $d$.
     3. The committee evaluates the single comparison gate $b = ([d] \ge 0)$ in **MP-SPDZ** (using *edaBits* in $< 2\text{ ms}$).
6. **Step 6 ($t$-of-$n$ Threshold Decryption with Noise Flooding):** At least $t$ committee members jointly reconstruct only the 1-bit result $b \in \{0,1\}$, with noise flooding ($\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$) protecting secret key shares.
7. **Step 7 (Per-Clinician Query Budget $B$):** Enforces a strict limit $B$ on the number of queries a clinician can submit. Because each query outputs an aggregate threshold over thousands of loci rather than single-SNP presence, individual locus LD correlations are masked, and each response leaks $\le 1\text{ bit}$ of Shannon entropy ($I(Y;b) \le 1\text{ bit}$).

### D. Threat Model
- **Semi-honest (Honest-but-Curious) Parties:** The untrusted server and up to $t-1$ committee members may collude, but they follow the protocol specification.
- **Metadata Transparency:** Access patterns, ciphertext sizes, and query timings are **not** hidden and are stated explicitly as scope limitations. Security is argued via simulation against an ideal functionality $\mathcal{F}_{\text{SimilarPatient}}$ that returns only the bit $b$. Malicious security (e.g., ZKP of server execution) is out of scope except as a potential Year-3 RQ3 extension.

---

## 6. Evaluation Plan & Tooling Stack

### 5 Core Evaluation Questions
1. **Is it correct?** Agreement of the encrypted 1-bit output with **Plaintext Jaccard** against threshold $p/q$ on every pair (must be **100% exact**).
2. **Is the signal real?** **Precision and Recall (Sensitivity)** of similarity matching at retrieving planted rare-disease case patients.
3. **What does it cost?** Key generation, encryption, and query latency; ciphertext size; scaling with number of patients $N$ and variants $m$ — benchmarked head-to-head against **MPC (MP-SPDZ)** on the **same data and hardware**.
4. **What leaks?** Number of repeated queries required to recover membership or genotype vectors, evaluated against the **Query Budget $B$** vs. no budget.
5. **Is the comparison fair?** Threat models of Threshold FHE and MPC stated side-by-side.

### Software & Cryptographic Libraries
- **OpenFHE (Python 3.12 wrapper / C++):** For joint-key BFV and threshold decryption in noise-flooding mode.
- **TenSEAL:** For single-key BFV prototypes.
- **MP-SPDZ:** For the pure MPC baseline and the Step 5 hybrid comparison gate.
- **Lattigo (Go):** Fallback library if OpenFHE's Python wrapper lacks specific $t$-of-$n$ threshold interfaces.

---

## 7. Current Progress (As of Oct 20, 2026) & Strict Alignment Guardrails for Claude

### What Has Already Been Completed & Verified
1. **Mathematical Sandbox Verification (`fhe_genomic_sandbox.py`):**
   - Simulated $100$ patients ($15$ rare-disease cases planted with $k=20$ pathogenic loci at $85\%$ penetrance, $85$ controls) across $1,000$ rare variant loci ($\text{MAF} < 1\%$) at threshold $J(a,b) \ge 1/2$.
   - Verified **100.0% agreement** ($0$ discrepancies across $99$ pairs) between plaintext Jaccard and the division-free score offset $d = (p+q)\cdot ip - p(|a|+|b|) \ge 0$, achieving **100% Precision** and **85.71% Recall**.
2. **Real Japanese VCF Preparation (`prep_jpt.py` on 1000 Genomes JPT):**
   - Extracted **104 Japanese individuals (JPT, Tokyo)** from **1000 Genomes Phase 3 Chromosome 22 VCF** (`ALL.chr22.phase3...vcf.gz`), sampling $4,096$ biallelic SNPs into `jpt_binary.npy` ($104 \times 4096$).
3. **Preliminary Single-Key BFV Benchmark on JPT Data (`demo_hamming_he.py` via TenSEAL):**
   - Configured BFV with `poly_modulus_degree = 8192`, `plain_modulus = 1,032,193`, and Galois keys.
   - Evaluated Query Patient #0 against all $103$ remaining JPT individuals under S1 (`ct × pt`) and S2 (`ct × ct`):
     - **Accuracy:** **100% exact match** with plaintext across all $103$ pairs.
     - **KeyGen Time:** `0.49 s`
     - **Encryption Time:** `80.5 ms` (query) / `85.9 ms` (DB per patient)
     - **Ciphertext Size:** `~422 KB` per patient vector ($\sim 100\times$ expansion from $4\text{ KB}$ raw binary)
     - **Query Evaluation Time:** `83.1 ms / patient` (S1) and `102.2 ms / patient` (S2 `ct × ct`, `10.52 s` total for $103$ patients)
     - **Decryption Time:** `~2 ms`

### ⚠️ STRICT GUARDRAILS FOR CLAUDE IN NEXT CODING STEPS
When assisting `@avip` with the next scripts and experiments, you **MUST** enforce the following corrections to align the preliminary JPT test with the official Research Plan:
1. **DO NOT focus on Mendelian Family Trio filtering:** Trio analysis (Mother/Father/Child) was only a background concept demo (`genomik_demo.py`) illustrating PRISM (2025). Our research is **cross-patient similarity search across hospitals**, NOT trio inheritance filtering.
2. **Switch JPT Variant Filter from Common ($\text{MAF} \ge 5\%$) to RARE ($\text{MAF} < 1\%$):**
   - The initial `prep_jpt.py` used $\text{MAF} \ge 0.05$ ($52\%$ ones, dense vectors) purely to test BFV arithmetic.
   - For the actual research pipeline (Step 0), filter biallelic SNPs to **rare variants ($\text{MAF} < 1\%$)** (or use population frequency < 1% + plant $k$ ClinVar/MGeND rare pathogenic variants into case rows at $70\%$–$100\%$ penetrance), and partition the cohort across **3 uneven simulated hospitals**.
3. **Replace Hamming Distance Score Decryption with Division-Free Jaccard + 1-Bit Decision:**
   - Do **not** decrypt raw Hamming distances or output Top-5 distance rankings in the main protocol (that violates our core 1-bit privacy guarantee).
   - Compute the homomorphic inner product $ip = \langle a, b \rangle$ and evaluate the **division-free Jaccard score offset**:
     $$d = (p+q)\cdot ip - p\cdot(|a| + |b|) \ge 0$$
     releasing **strictly 1 bit** ($b \in \{0,1\}$).
4. **Transition from Single-Key TenSEAL to Multi-Hospital Threshold BFV (OpenFHE) & MP-SPDZ Baseline:**
   - Use TenSEAL only as the single-key baseline; implement the **joint-key / threshold decryption** pipeline in **OpenFHE** (or **Lattigo**) with **noise flooding**, and write the equivalent **MP-SPDZ** benchmark script for RQ1 (targeting **Conference C1: IEEE ICCE-TW 2027, deadline Jan 29, 2027**).

---

## 8. Six Open Questions for the Supervisor (Lab Alignment)
1. **Definition of Similarity:** Does "similar" mean shared rare variants only (our core focus), shared phenotype, or both?
2. **Database Topology:** Is the encrypted database held by one untrusted server/party, or stored distributedly across the hospitals that share the joint key?
3. **Role of AI / Machine Learning:** Confirm that ML on encrypted data is positioned only as a possible Year-3 extension (RQ3), keeping Year 1–2 focused on the encrypted similarity search and MPC/leakage evaluation.
4. **Public Dataset Approval:** Confirm the 1000 Genomes JPT + planted ClinVar/MGeND rare-disease signature setup for Step 0 practice.
5. **Real Clinical Data Plan:** Which hospitals (e.g., IRUD network via Okayama University Hospital), how many patients/variants, and which IRB ethics rules apply later?
6. **Graduation Counting Rule:** Do the 3 Q1 journal and 2 conference outputs count toward graduation at Okayama University when **submitted**, or only when **accepted**?
