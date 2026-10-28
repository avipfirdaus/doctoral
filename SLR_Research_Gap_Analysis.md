# Systematic Literature Review & Research Gap Analysis (2021–2026)
## Topic: Privacy-Preserving Similar-Patient Search on Genomic Data

**Target Positioning:** PhD Dissertation Chapter 2 | Paper C1 (*IEEE ICCE-TW / Backup Conf*) | Paper J1 (*IEEE Access / Bioinformatics / IEEE JBHI — Scopus Q1*)  
**Investigation Window:** 2021 – 2026  
**Primary Venues Covered:** *IEEE S&P, ACM CCS, USENIX Security, NDSS, CRYPTO, IEEE TDSC, IEEE TIFS, PoPETs, Nature Communications, PNAS, Genome Research, Genome Biology, Bioinformatics (Oxford), RECOMB, JAMIA, IEEE JBHI, Computers in Biology and Medicine, IEEE Access, MDPI Information/Electronics*.

---

### Executive Summary & Review Scope

Modern clinical decision-support systems and rare-disease diagnostics rely on identifying cohorts of patients exhibiting similar genetic variations (e.g., shared rare pathogenic single nucleotide polymorphisms [SNPs]) across multiple hospitals. However, sharing raw genomic data across institutional boundaries violates patient privacy regulations (HIPAA, GDPR, APPI Japan) and exposes individuals and their biological relatives to permanent re-identification and genetic discrimination.

This document synthesizes representative advancements from **2021 to 2026** across 5 cryptographic paradigms, resolves all citation DOIs against published metadata, derives the unified **Fano's Inequality bound** for both single-ciphertext rare panels ($L=8,192$, $\text{MAF}_{\text{ref}} < 1\%$) and genome-wide panels ($L=100,000$), and isolates the **6 Open Research Gaps (G1–G6)** that anchor our 36-month PhD publication roadmap.

---

## 1. Taxonomy & Methodological Landscape (2021–2026)

Existing privacy-preserving similar-patient search protocols are categorized into five methodological paradigms:

```
                                  Privacy-Preserving Similar-Patient Search
                                                    │
         ┌──────────────────┬───────────────────────┼───────────────────────┬──────────────────┐
         ▼                  ▼                       ▼                       ▼                  ▼
    (a) FHE / MHE       (b) SMPC                (c) SSE & Trees         (d) TEEs           (e) Hybrids
    (BFV, BGV, CKKS,   (GC, Secret Sharing,    (GE-Tree, Inverted      (Intel SGX,         (FHE-to-MPC,
     TFHE, MK-FHE)      edaBits, MP-SPDZ)       Indexes, Bloom/PRF)     AMD SEV-SNP)        Oblivious LSH)
```

### (a) Homomorphic Encryption (FHE, TFHE, MK-FHE, & Multiparty/Threshold FHE)
* **Mathematical Foundation:** Lattice-based cryptography founded on the Ring Learning With Errors (RLWE) hardness assumption over cyclotomic polynomial quotient rings $\mathcal{R}_q = \mathbb{Z}_{q_{\text{mod}}}[X]/(X^n + 1)$, where $n$ is a power of two ($2^{12}=4,096$ to $2^{15}=32,768$).
  * **BGV & BFV:** Exact integer arithmetic over $\mathcal{R}_t = \mathbb{Z}_t[X]/(X^n + 1)$. Ideal for sparse binary carrier vectors $\mathbf{x}_i \in \{0,1\}^L$ and exact inner products $\langle \mathbf{q}, \mathbf{x}_i \rangle$.
  * **CKKS:** Supports fixed-point approximate real/complex arithmetic. Used for cohort survival curves and approximate cosine similarity, but introduces floating-point approximation noise into LSBs and requires high-degree Chebyshev/Goldschmidt polynomials for division.
  * **Torus FHE (TFHE):** Computes gate-by-gate programmable bootstrapping over the Torus in milliseconds per gate (*Al Aziz et al., Information 2024*), enabling direct Boolean comparisons, but lacks massive SIMD slot packing throughput across thousands of SNPs. *(Note: In genomic literature, **PRISM [Akkaya et al., Bioinformatics 2025]** uses the acronym "TFHE" to denote **Threshold FHE over BFV** in OpenFHE, not Torus FHE).*
  * **Multiparty / Threshold FHE (MHE) vs. Multi-Key FHE (MK-FHE):** In MHE (*Froelicher et al., Nature Comm. 2021*; *Sav et al., Genome Research 2022*; *Geva et al., PNAS 2023*), a committee of $M$ hospitals generates a single collective public key $pk$ via Distributed/Collective Key Generation (DKG/CKG) so ciphertext size remains constant $\mathcal{O}(1)$ with respect to $M$. In contrast, MK-FHE (*Namazi et al., Bioinformatics 2025*) encrypts under independent hospital keys, causing ciphertext size and distributed relinearization overhead to scale with $M$.
* **SIMD Batching & Row-Swap Aggregation:** RLWE schemes pack $n = 8,192$ slots into a $2 \times 4,096$ matrix via the Chinese Remainder Theorem (CRT). Summing across all $8,192$ slots after `EvalMult` requires $\log_2(4096) = 12$ cyclic column rotations (`EvalRotate`) plus $1$ conjugate row-swap rotation (`EvalRotateRows`) at **Multiplicative Depth = 1**.

### (b) Secure Multi-Party Computation (SMPC: Secret Sharing, Garbled Circuits, `edaBits`)
* **Mathematical Foundation:** Distributed evaluation among non-colluding servers or a hospital committee:
  * **Linear Secret Sharing (LSSS):** Splits integers into additive/Shamir shares $[x]_1 + \dots + [x]_M \equiv x \pmod t$.
  * **Garbled Circuits (GC) & `edaBits`:** **Escudero, Ghosh, Keller, Rachuri, & Scholl (*CRYPTO 2020*)** introduced *extended doubly-authenticated bits* (`edaBits`), implemented in **MP-SPDZ** (**Keller, *ACM CCS 2020***), enabling fast switching between arithmetic shares $\mathbb{Z}_t$ and Boolean shares $\mathbb{Z}_2$ for sign/MSB extraction $\mathbb{I}(Z_i \ge 0)$.
* **Genomic Bottleneck:** While MPC evaluates a single scalar comparison $\mathbb{I}(Z_i \ge 0)$ in milliseconds, evaluating the entire $L$-locus inner product across $N$ patients purely inside MPC incurs massive communication bandwidth and round-trip latency penalties over multi-hospital WAN links (50–100 ms RTT).

### (c) Searchable Symmetric Encryption (SSE & Encrypted Index Trees)
* Achieves sublinear $\mathcal{O}(\log N)$ search time via hierarchical tree indexes (**GE-Tree**, *Gong et al., IEEE TDSC 2025*), but requires a single-owner symmetric key and leaks **search patterns**, **tree traversal access patterns**, and candidate volume counts.

### (d) Trusted Execution Environments (TEEs: Intel SGX, AMD SEV-SNP)
* Hardware enclaves (*Li, Zhou, Wang, & Feng [SEDASGX], Electronics 2023* for SGX + Path-ORAM statistical analysis; *Kockan et al., Nature Methods 2020* for enclave sketching queries; *Widanage et al. [HySec-Flow], IEEE CLOUD 2021*) provide near-native speed but rely on hardware vendor trust roots and remain subject to microarchitectural side-channel considerations unless paired with heavy ORAM.

### (e) Hybrid Frameworks (SIMD FHE + Lightweight Committee MPC, Oblivious LSH)
* Combines **non-interactive SIMD BFV/BGV** on the cloud (compressing $L$ variant comparisons into $1$ encrypted integer offset $\llbracket Z_i \rrbracket$ per candidate at Depth 1) with **Noise-Flooded Decryption-to-Shares + Committee MPC (`edaBits`)** on that single scalar $\llbracket Z_i \rrbracket$ to release strictly 1 bit.

---

## 2. Verified Comparative SOTA Matrix (15 Key Papers, 2021–2026)

| # | Reference / Authors (Year, Venue, Quartile, Verified DOI) | Core Cryptographic Primitive | Genomic Representation | Similarity / Analytic Metric | Output Granularity | Trust Architecture | Performance Profile | Leakage Profile & Vulnerabilities |
|---|---|---|---|---|---|---|---|---|
| **1** | **Akkaya, Erdoğmuş, & Akgün (2025) [PRISM]**<br>*Bioinformatics* (Q1), 41(10), `btaf468`<br>[DOI: 10.1093/bioinformatics/btaf468](https://doi.org/10.1093/bioinformatics/btaf468) | Threshold BFV in OpenFHE (DKG + `MUL-IN` & `ADD-IN` encoding) | Trio & affected/unaffected cohort VCF variant arrays | Locus-wise Mendelian inheritance filtering (Recessive, Dominant, *de novo*) | Encrypted candidate variant flags / counts | Multi-institutional committee (threshold key, no trusted dealer) | $17\times$–$22\times$ speedup via `ADD-IN`; filters millions of variants in seconds | **Locus-Wise Mendelian Filter Only:** Checks whether the *exact same single locus* is shared across affected samples and absent in unaffected controls; cannot compute pairwise multi-locus Jaccard set similarity or 1-bit MPC thresholding. |
| **2** | **Gong, Wang, Zhu, Huang, Ma, & Ma (2025) [PGSSQ]**<br>*IEEE TDSC* (Q1), 22(6), 6058–6073<br>[DOI: 10.1109/TDSC.2025.3580140](https://doi.org/10.1109/TDSC.2025.3580140) | Symmetric Searchable Encryption (SSE) + **GE-Tree** | High-dimensional DNA sequences & variant strings | Approximate Edit Distance (ETM & DTM) | Candidate sequence IDs within threshold | Single symmetric key owner + untrusted cloud | Sub-linear $\mathcal{O}(\log N)$ search (~hundreds of ms to seconds) | **Single-Key & High Leakage:** Leaks search pattern, GE-Tree traversal access pattern, and candidate volume; unsuitable for multi-hospital trust. |
| **3** | **Namazi, Farahpoor, Ayday, & Pérez-González (2025)**<br>*Bioinformatics* (Q1), 41(3), `btae754`<br>[DOI: 10.1093/bioinformatics/btae754](https://doi.org/10.1093/bioinformatics/btae754) | Multi-Key Homomorphic Encryption (MK-HE) | Multi-locus binary/genotype VCF vectors | Inner product / Hamming genetic distance | Decrypted similarity scores to authorized querier | Decentralized multi-hospital (independent keys per hospital) | Minutes for multi-hospital cohort ($10^4$ SNPs); high relinearization comm. | **Ciphertext Expansion & Score Leakage:** Ciphertext and relinearization overhead grow with party count $M$; raw score output leaks locus variance. |
| **4** | **Saleem, Cicek, & Sav (2025)**<br>*Bioinformatics* (Q1), 41(6), `btaf273`<br>[DOI: 10.1093/bioinformatics/btaf273](https://doi.org/10.1093/bioinformatics/btaf273)<br>& **Saleem & Sav (2026)**, *Turkish J. Elec. Eng. Comp. Sci.*, 34(2), 214–233, `doi:10.55730/1300-0632.4171` | Two-Stage (2025) & Single-Stage Joint Optimization (2026) Beacon Attacks using LD & AF | Multi-population VCF (HapMap, OpenSNP) | Linkage Disequilibrium ($r^2$) + Allele Frequency consistency | Reconstructed individual genotypes | GA4GH Beacon / summary-stat query interface | Executes in $<30\text{ s}$; achieves **$F_1 \approx 0.70$–$0.714$** genome reconstruction (vs. $0.45$ baseline) | **Threat to Summary/Score Release:** Proves that summary statistics + LD reconstruct genomes; in similarity search, raw score perturbation recovers individual alleles that feed into LD reconstruction. |
| **5** | **Gao, Palanikumar, Mouris, Nguyen, & Trieu (2025) [SecurED]**<br>*PoPETs* (Q1), 2025(2), 479–493<br>[DOI: 10.56553/popets-2025-0072](https://doi.org/10.56553/popets-2025-0072) | SMPC (Secret Sharing & Garbled Circuits in MP-SPDZ; Wagner–Fischer + Ukkonen band with secure threshold finding) | Nucleotide sequences over $\{A,C,G,T\}$ (iDASH 2016 Chr3 *ZNF717* & PGP) | **Exact** DNA Edit Distance | Exact edit distance (with threshold bound $T'$ revealed) | Semi-honest 2PC (with optional delegation to $N \ge 2$ servers) | Table 2 ($n=1,000\text{ bp}$): **GC: `0.704 s` (LAN), `8.230 s` (WAN), `255.2 MB` comm.**; **SS ($\tau=4$): `262.5 s` (LAN), `9,971 s` (WAN), `404.0 MB` comm.** ($2\times$–$24\times$ speedup) | **Our Analysis (Pairwise WAN Cost & Output Granularity):** High communication ($255$–$404\text{ MB}$/pair) and WAN penalty when repeated across a cohort; reveals bound $T'$ and exact distance. |
| **6** | **Blindenbach, Kang, Hong, Karam, Lehner, & Gürsoy (2024) [SQUiD]**<br>*Genome Biology* (Q1), 25(1), 314<br>[DOI: 10.1186/s13059-024-03447-9](https://doi.org/10.1186/s13059-024-03447-9) | Multiparty / BGV-CKKS Homomorphic Encryption | Biobank-scale SNP genotype matrices (1000G / UKB) | Linear weighted sum (PRS) & inner-product similarity | Decrypted cohort counts & similarity vectors | Outsourced cloud + multi-party decryption | 10–45 s per 100k SNPs; $\approx 256\text{ KB}$ per packed vector | **No Division-Free 1-Bit Gate:** Relies on linear inner products or approximate CKKS and releases continuous similarity counts. |
| **7** | **Hong et al. (2024) [SF-Relate]**<br>*Genome Research* (Q1), 34, 1–13<br>[DOI: 10.1101/gr.279057.124](https://doi.org/10.1101/gr.279057.124) | Hybrid IBD-LSH + Multiparty FHE (Lattigo) | Phased haplotype SNP panels (UK Biobank) | Identity-by-Descent (IBD) kinship estimation | Classified kinship degree (discrete bins) | Federated hospital network | $>99\%$ recall on 2nd-degree relatives; $<1\text{ hr}$ for $10^5$ samples | Tailored for familial kinship (IBD segments) rather than unphased rare pathogenic variant Jaccard matching. |
| **8** | **Bataa, Song, Park, Kim, Cheon, & Kim (2024)**<br>*J. Comput. Biol.* (Q2), 31(4), 312–328<br>[DOI: 10.1089/cmb.2023.0241](https://doi.org/10.1089/cmb.2023.0241) | Word-wise & Bit-wise FHE (CKKS / BGV) | Genomic sequence blocks | Local sequence similarity & approximate distance | Matched sequence regions & scores | Single outsourced cloud server | $>10\times$ faster than bitwise HE; evaluation keys reach hundreds of MB | High multiplicative depth for non-linear comparisons; requires expensive bootstrapping. |
| **9** | **Al Aziz, Tamal, & Mohammed (2024)**<br>*MDPI Information* (Q2), 15(1), 40<br>[DOI: 10.3390/info15010040](https://doi.org/10.3390/info15010040) | GPU/CPU-Parallel Bitwise **TFHE** (CUDA/cuFFT + OpenMP/AVX, compound gates, Karatsuba mult., 110-bit security) | Biallelic gene bit-vectors $\mathbf{q}, \mathbf{y} \in \{0,1\}^m$ ($m \in [8, 256]$) | Exact Hamming distance, **banded (approximate) edit distance**, & **set-maximal match** (incl. threshold) | Encrypted integer distance decrypted by researcher | Outsourced cloud server (holding public key) + client | $\sim 20\times$ speedup on 32-bit Boolean gates ($14.5\times$ on mult.); Hamming / set-maximal ($m=128$): $\sim 12\text{ min}$; banded ED: $\sim 11\text{ min}$ ($m=8$) to $\sim 2\text{ hr}$ ($m=32$) | **Small Bit-Vector Scale ($m \le 256$):** Bitwise TFHE lacks RLWE SIMD slot packing throughput; takes minutes to hours even for $m \le 128$ and decrypts raw integer distances. |
| **10** | **Geva, Gusev, Polyakov, Micciancio, Vaikuntanathan, Goldwasser, et al. (2023)**<br>*PNAS* (Q1), 120(33), `e2304415120`<br>[DOI: 10.1073/pnas.2304415120](https://doi.org/10.1073/pnas.2304415120) | Multiparty FHE (OpenFHE CKKS) + Interactive Bootstrapping | Multi-center clinical & oncological data | Kaplan-Meier survival analysis & logistic regression | Aggregated cohort survival curves & model weights | 3-center hospital federation (CKG/CKS + noise flooding) | Minutes over WAN; formal smudging noise parameters ($\sigma_{\text{flood}} \ge 2^{40}\sigma$) | **Macro-Cohort Scope:** Built for cohort survival/regression statistics, not patient-level rare-variant Jaccard search. |
| **11** | **Li, Zhou, Wang, & Feng (2023) [SEDASGX]**<br>*MDPI Electronics* (Q2), 12(24), 5004<br>[DOI: 10.3390/electronics12245004](https://doi.org/10.3390/electronics12245004) | Hardware TEE (Intel SGX enclaves + Path-ORAM + AES-GCM + IBE) | Dynamic VCF-derived genome blocks (1000G Phase 3, $N=2,504$, GRCh37) | **Genomic statistical analysis ($\chi^2$ test, Fisher's exact test, logistic regression)** | Encrypted statistical analysis results | Edge & cloud SGX enclaves + patients/users | Nearly **$2.5\times$ more efficient than non-SGX methods** with dynamic updates & Path-ORAM access hiding | **TEE Statistical Analysis (Not Similarity Search):** Performs cohort statistical tests ($\chi^2$, Fisher, logistic regression) rather than patient similarity search, and relies on Intel SGX hardware trust root. |
| **12** | **Sav, Pyrgelis, Troncoso-Pastoriza, Froelicher, & Hubaux (2022)**<br>*Genome Research* (Q1), 32(3), 533–543<br>[DOI: 10.1101/gr.276139.121](https://doi.org/10.1101/gr.276139.121) | Multiparty FHE (Lattigo CKKS) + Secret Sharing | Federated genomic & transcriptomic matrices | Federated neural network & linear classification | Model predictions / cohort parameters | Federated hospitals (no trusted dealer) | Minutes across WAN nodes | Designed for federated ML training/inference rather than exact integer rare-variant similarity search. |
| **13** | **Zhu, Ayday, Vitenberg, & Veeraragavan (2022)**<br>*IEEE TDSC* (Q1), **19(4), 2771–2788**<br>[DOI: 10.1109/TDSC.2021.3074327](https://doi.org/10.1109/TDSC.2021.3074327) | **PRF-masked customized Bloom filters** + hierarchical clustering index (MDS + Ward) + AES + **CP-ABE** | VCF SNPs encoded as $(\text{ID}, \text{value})$ pairs with minor-allele count $\text{value} \in \{0,1,2\}$ | **Cosine similarity** over Bloom-filter encodings (threshold $\varepsilon$ + result cap $k$) | Patient pseudonyms + AES/CP-ABE encrypted affiliated clinical records | Multiple hospitals (individual keys, index merging) + single semi-honest cloud + trusted sequencer | **$>60\times$ faster than Wang et al. and $>95\times$ faster than Asharov et al.** | **Our Analysis:** Relies on PRF-masked Bloom filter clustering on a non-colluding cloud and returns pseudonyms/records above threshold $\varepsilon$, rather than RLWE homomorphic evaluation with 1-bit MPC threshold isolation. |
| **14** | **Jafarbeiki, Sakzad, & Steinfeld (2022) [PrivGenDB]**<br>*Inform. Med. Unlocked* (Q2), **31**, 100988<br>[DOI: 10.1016/j.imu.2022.100988](https://doi.org/10.1016/j.imu.2022.100988) | Searchable Symmetric Encryption (SSE) over SNP-Phenotype database | Encrypted SNP-Phenotype relational records | Count, Boolean, and $k'$-out-of-$k$ match queries | Matched record IDs / counts | Honest-but-curious cloud + data owner | Sub-second query execution on $5 \times 10^4$ records | **Our Analysis:** Single-owner SSE paradigm; does not compute division-free Jaccard similarity across multi-hospital RLWE ciphertexts. |
| **15** | **Froelicher, Troncoso-Pastoriza, Pyrgelis, Sav, et al. (2021) [FAMHE]**<br>*Nature Communications* (Q1), 12, 5910<br>[DOI: 10.1038/s41467-021-25972-y](https://doi.org/10.1038/s41467-021-25972-y) | Multiparty Homomorphic Encryption (MHE / Lattigo) | Phenotypic + genomic GWAS/survival matrices | Kaplan-Meier survival & GWAS $\chi^2$ statistics | Aggregated clinical curves & $p$-values | Federated clinical nodes with CKG/PCKS | 15–40 s per query across 3 nodes; $<25\text{ MB}$ comm. | **Macro-Level Aggregation:** No patient-level rare-variant Jaccard threshold or 1-bit MPC comparison gate. |

*(Additional foundational attack, tree-search, & primitive anchors: **Dan Zhu, Hui Zhu, Xiangyu Wang, Rongxing Lu, & Dengguo Feng [CASPER], IEEE Transactions on Cloud Computing, 11(2):1286–1302, 2023 [doi:10.1109/TCC.2021.3131287]** for encrypted genetic BK-tree approximate edit distance; **Kockan et al., Nature Methods, 17(3):295–301, 2020** for SGX sketching queries; **Shringarpure & Bustamante, AJHG 2015**; **von Thenen et al., Bioinformatics 2019**; **Ayoz, Ayday, & Cicek, PoPETs 2021 [doi:10.2478/popets-2021-0036]**; **Escudero et al. [edaBits], CRYPTO 2020**; **Keller [MP-SPDZ], ACM CCS 2020**).*

---

## 3. Genomic Privacy Threat Analysis: Beacon Attacks, Linkage Disequilibrium, & Calibrated Fano Bounds

### 3.1 Why Continuous Scores or Ranked Outputs Fail Against LD Attacks
Let a patient’s rare-variant carrier profile be $\mathbf{x}_i \in \{0, 1\}^L$ (or allelic dosage $\in \{0,1,2\}^L$ in general GWAS). Nearby loci $j$ and $l$ exhibit statistical Linkage Disequilibrium (LD) correlation $r_{jl}^2$, forming public covariance matrix $\boldsymbol{\Sigma}_{\text{LD}}$.
- When a system releases a **continuous similarity score** $J(\mathbf{q}, \mathbf{x}_i) \in [0,1]$, or releases numerator $\langle \mathbf{q}, \mathbf{x}_i \rangle$ and denominator $|\mathbf{q} \cup \mathbf{x}_i|$ separately, a single perturbed query $\mathbf{q}^{(1)} = \mathbf{q}^{(0)} \oplus \mathbf{e}_{j^*}$ immediately reveals the exact locus value $x_{i,j^*} = |\Delta \langle \mathbf{q}, \mathbf{x}_i \rangle| \in \{0,1\}$ in **2 queries**.
- Even if sensitive ClinVar loci are blocked, **Saleem, Cicek, & Sav (*Bioinformatics*, 2025, `btaf273`)** prove that continuous summary observations allow a single-stage LD-regularized optimization program to reconstruct unqueried alleles across the genome with **$F_1 \approx 0.70$**.

### 3.2 Unified Mathematical Proof: Strictly 1-Bit Release & Calibrated Fano's Inequality
In our protocol, the hospital committee never reveals $\langle \mathbf{q}, \mathbf{x}_i \rangle$, $|\mathbf{x}_i|$, or the integer margin $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$. Instead, it supports two formal 1-bit output modes:
- **Mode A (Cohort Existence / Beacon Mode — Strictly 1 Bit per Query):** The committee evaluates an oblivious OR-tree $B_{\text{OR}} = \bigvee_{i=1}^N \mathbb{I}(Z_i \ge 0) \in \{0,1\}$, releasing **at most 1 bit per query across the entire cohort** ($I(\mathcal{D}; B_{\text{OR}, 1:B}) \le B \cdot H_2(\alpha_{\text{cohort}}) \le B\text{ bits}$).
- **Mode B (Per-Patient Match Flag — Strictly 1 Bit per Target Patient $\mathbf{x}_i$):** The committee releases $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ for candidate $i$. Because $b_i$ is a deterministic function of $(\mathbf{q}, \mathbf{x}_i)$ alone (conditionally independent of $\mathbf{x}_{j \neq i}$ given $\mathbf{x}_i$), **for any specific target patient $\mathbf{x}_i$, a clinician with Query Budget $B$ learns at most**:
  $$I(\mathbf{X}_i; \mathbf{b}_{i, 1:B}) \le \sum_{k=1}^B H(b_{i,k}) \le B \cdot H_2(\alpha) \le B\text{ bits}$$
  where $\alpha = \mathbb{P}(b_{i,k} = 1) \ll 0.5$ is the rare-disease threshold match probability and $H_2(\alpha) = -\alpha \log_2 \alpha - (1-\alpha)\log_2(1-\alpha) \le 1\text{ bit}$.

#### Theorem 1 (Exact Non-Heuristic Residual Unrevealed Genomic Entropy Ratio & Fano Bound)
Let $\mathbf{X}_i \in \{0,1\}^L$ have joint LD-adjusted entropy $H(\mathbf{X}_i) = L \cdot \bar{h}_{\text{LD}}$.
1. **Exact Non-Heuristic Identity (Residual Unrevealed Genomic Entropy Ratio):** By Shannon's chain rule and the Data Processing Inequality ($I(\mathbf{X}_i; \mathbf{b}_{i, 1:B}) \le B \cdot H_2(\alpha) \le B$), the **fraction of patient $\mathbf{X}_i$'s genomic Shannon entropy that remains conditionally unrevealed** after $B$ queries satisfies the exact identity bound (with zero AEP typical-set approximation):
   $$\frac{H(\mathbf{X}_i \mid \mathbf{b}_{i, 1:B})}{H(\mathbf{X}_i)} = 1 - \frac{I(\mathbf{X}_i; \mathbf{b}_{i, 1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{L \cdot \bar{h}_{\text{LD}}}$$
2. **Fano Reconstruction Error Bound:** Standard Fano's Inequality over the full binary hypercube $\{0,1\}^L$ yields $P_e \ge \frac{H(\mathbf{X}_i) - B \cdot H_2(\alpha) - 1}{L}$ (which is loose when $\bar{h}_{\text{LD}} \ll 1$), whereas on the AEP typical set $|\mathcal{T}_\epsilon| \approx 2^{H(\mathbf{X}_i)}$ it yields $P_e \ge 1 - \frac{B \cdot H_2(\alpha) + 1}{L \cdot \bar{h}_{\text{LD}}}$. Therefore, we state our primary formal guarantee in terms of the **exact Residual Unrevealed Entropy Ratio** $\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)}$ alongside empirical per-locus reconstruction $F_1$.

#### Exact Calibration to Both Project Parameter Regimes:
1. **Regime 1 — Step 0 Single-Ciphertext Rare-Variant Panel ($L = 8,192$, $\text{MAF}_{\text{ref}} < 1\%$):**
   - For rare variants with average carrier frequency $\approx 0.5\%–1\%$, per-locus binary entropy is $H_2(0.005) \approx 0.0454\text{ bits}$ to $H_2(0.01) \approx 0.0808\text{ bits}$ ($\bar{h}_{\text{LD}} \approx 0.045–0.08\text{ bits/SNP}$), giving total patient rare-variant entropy **$H(\mathbf{X}_i) \approx 370\text{ to }655\text{ bits}$**.
   - **Why Query Budget $B \le 20$ is Mandatory Here:** If an adversary were allowed $K = 500$ worst-case adaptive boundary-walking queries ($H_2(\alpha)=1\text{ bit/query}$), the unrevealed entropy on $L=8,192$ would drop to $1 - \frac{500}{655} \approx 23.7\%$ (and $0\%$ for $L=4,096$). By enforcing a per-clinician **Query Budget $B = 10\text{ to }20$ queries**, at least **$94.6\%–96.9\%$ of the patient's rare-variant entropy remains unrevealed** (even under worst-case $H_2(\alpha)=1\text{ bit}$), and **$\ge 99.2\%$** remains unrevealed under realistic clinical match rate $\alpha \le 0.02$ ($H_2(0.02) \approx 0.141\text{ bits/query}$)!
2. **Regime 2 — Multi-Batch Clinical Exome Panel ($L = 100,000$ SNPs across $13$ BFV Ciphertexts):**
   - With $\bar{h}_{\text{LD}} = 0.25\text{ bits/SNP}$ ($H(\mathbf{X}_i) = 25,000\text{ bits}$), even under an institutional budget of $B = 500$ worst-case 1-bit queries, **$\ge 98.0\%$ of genomic entropy remains unrevealed**.

---

## 4. Formal Isolation of the 6 Open Research Gaps (G1–G6)

To maintain 100% numbering consistency with `SLR_dan_Roadmap_PhD_3Tahun.md` and `CLAUDE.md`, all documents use the following **6 Open Research Gaps**:

- **Gap 1 (Target C1 & J1 — Year 1): The Non-Linear / Division Evaluator Barrier in Integer FHE (BFV/BGV).**
  Exact integer FHE cannot divide $\langle \mathbf{q}, \mathbf{x}_i \rangle$ by $|\mathbf{q} \cup \mathbf{x}_i|$. Prior works either degrade to Hamming/Inner Product (biased by total mutation count $|\mathbf{x}_i|$) or use approximate CKKS polynomials. **Our Resolution:** Division-free algebraic cross-multiplication $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|) \ge 0$ at **Multiplicative Depth = 1**.
- **Gap 2 (Target J1 Q1 — Year 1): Output Information Leakage & Ranked/Score Vulnerability to LD Attacks.**
  Releasing continuous similarity scores or Top-$k$ lists enables LD-based genome reconstruction (*Saleem et al., 2025*). **Our Resolution:** Noise-flooded Decryption-to-Shares + Hospital Committee MPC (`edaBits`) releasing strictly 1 bit ($b_i$ or $B_{\text{OR}}$) bounded by Query Budget $B$ and Theorem 1.
- **Gap 3 (Target C1 & J1 Q1 — Year 1): Absence of Fair, Head-to-Head Empirical Benchmarks (FHE vs. MPC).**
  Lack of standardized evaluations comparing modern integer FHE (OpenFHE/TenSEAL/Lattigo), pure MPC (`MP-SPDZ`), and Hybrid FHE-to-MPC on identical 1000 Genomes VCF cohorts across calibrated LAN and WAN profiles.
- **Gap 4 (Target C2 & J2 Q1 — Year 2): Linear $\mathcal{O}(N)$ Biobank Scan vs. Access-Pattern Leakage in Sub-Linear Trees.**
  Pure FHE/MPC scans all $N$ patients ($\mathcal{O}(N)$), while SSE trees (*Gong et al., 2025*) leak tree access patterns. **Our Resolution:** Oblivious MinHash LSH blocking with static dummy bucket padding ($B_{\max}$).
- **Gap 5 (Target J2 Q1 — Year 2/3): Multi-Hospital WAN & Key Scaling Bottleneck.**
  Pure MPC suffers from WAN round-trip latency, while MK-FHE (*Namazi et al., 2025*) expands ciphertext/relinearization size with hospital count $M$. **Our Resolution:** Constant-size ciphertext Multiparty/Threshold BFV ($t$-of-$M$ hospital committee) + 1-round PCKS over WAN + Private Variant Set Alignment.
- **Gap 6 (Target J3-B Q1 — Year 3): Vulnerability to Malicious Querying Adversaries.**
  Semi-honest protocols allow a malicious client to inject non-binary query weights ($q_j \gg 1$) to isolate single loci. **Our Resolution:** Lattice ZK-PoK verifying $q_j(q_j-1)=0$ and $w_{\min} \le |\mathbf{q}| \le w_{\max}$ in zero knowledge.

---

## 5. Strategic Positioning for Year 1 Outputs (C1 and J1 Q1)

```
[Query Clinician]
  └── Encrypts Binary Carrier Vector [[q]] & Norm [[|q|]] under Collective Key pk (BFV/BGV SIMD, n=8192)
        │
[Untrusted Cloud Server]
  └── Evaluates Depth-1 Cross-Multiplied Jaccard Offset:
      [[Z_i]] = (a + b)·[[<q, x_i>]] - a·([[|q|]] + [[|x_i|]])
      (Multiplicative Depth = 1 | 12 Column Rotations + 1 Row-Swap | Zero Division !)
        │
[M-Hospital Committee (H_1, ..., H_M) — No Central Key Authority]
  └── Step 5: Noise-Flooded Collective Decryption-to-Shares (PCKS, sigma_flood >= 2^40 * sigma_RLWE)
              yielding additive arithmetic shares [Z_i]_1 + ... + [Z_i]_M = Z_i mod t
  └── Step 6: Lightweight MP-SPDZ edaBits Sign Extraction: [b_i]_B = I(Z_i >= 0)
              (and optional Oblivious OR-Tree [B_OR]_B = OR_i [b_i]_B)
        │
[Authorized Clinician Output (Enforced Query Budget B <= 20)]
  └── Receives STRICTLY 1 BIT: B_OR in {0,1} (Mode A) or b_i in {0,1} (Mode B)
      (Zero intermediate score, intersection, or norm leakage)
```
