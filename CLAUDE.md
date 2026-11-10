# CLAUDE.md — Single Source of Truth for PhD Project (`doctoral`)

> **Auto-Loaded Project Memory for Claude Code & Antigravity**
> This file synchronizes all research context, unified mathematical notation, literature citations, coding guardrails, and workspace rules across **Claude** and **Antigravity**.

## 1. Imported Core Knowledge Base
Claude Code automatically resolves the following canonical project documents in `C:\Users\ubvip\Documents\1 okadai\doctoral`:
- @MASTER_RESEARCH_PLAN_FOR_CLAUDE.md
- @SLR_Research_Gap_Analysis.md
- @SLR_dan_Roadmap_PhD_3Tahun.md
- @MODUL_BELAJAR_FROM_SCRATCH.md
- @README.md

---

## 2. Project Identity, Graduation Rule, & Unified Publication Roadmap
- **Research Title:** *Encrypted Similar-Patient Search for Rare Disease*
- **Researcher:** `@avip` (PhD Student, Graduate School of Environmental, Life, Natural Science and Technology, Okayama University, Japan)
- **Start Date & Horizon:** October 2026 – September 2029 (36 Months / 3 Years)
- **Graduation Requirement & Milestone Framing (Confirmed by Supervisor):**
  - Papers count toward graduation at Okayama University **only when PUBLISHED** (not merely submitted).
  - **Year 1 Mandatory Target (First 11–12 Months):** **1 International Conference (C1) + 1 Scopus Q1 Journal (J1) PUBLISHED**.
  - **Years 2–3 Doctoral Extension Trajectory (Months 13–36):** **C2 + J2 (Q1) + Optional J3 (Q1)** (forming the complete 3-year dissertation).
- **Clean Scope Separation (Zero Overlap Between C1 and J1):**
  - **C1 (Year 1 Short Conf — 2 Pages):** *IEEE ICCE-TW 2027* (**Verified Official CFP Dates from `icce-tw.org`:** 2-Page Submission Deadline **Jan 29, 2027**; Acceptance Notification **Apr 1, 2027**; Camera-Ready **May 20, 2027**; Conference **May 31 – Jun 2, 2027** in Penghu, Taiwan; Verified Backups: *IEEE EMBC 2027* [Full: Jan 24, 2027 / 1-Page: Apr 23, 2027], *ITC-CSCC 2027* [Feb–Mar 2027]).
    - **Strict C1 Scope:** **Single-Key BFV/BGV** division-free Jaccard offset $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$ with Guards 1 & 2, Multiplicative Depth = 1, and one single-key latency/accuracy table on 1000 Genomes Phase 3 Chr 22 (**Tier 1a `JPT` $N=104$** and **Tier 1b `EAS` $N=504$**, $L \in \{4096, 8192\}$). *(No MPC, no multi-hospital key sharing, and no Fano/entropy proof in C1—preserving $>70\%$ new material for J1).*
  - **J1 (Year 1 Mandatory Scopus Q1 — Submit by Month 6 [Mar 2027], Published Month 11–12 [Aug–Sep 2027]):** *IEEE Access* (Primary Fast-Track Q1) | Backups (100% Q1): *Bioinformatics*, *IEEE JBHI*, *Computers in Biology and Medicine*.
    - **Strict J1 Scope (>70% New over C1):** **3-Hospital (`3-of-3` Additive Multiparty) BFV/BGV** + **Hybrid FHE-to-MPC 1-Bit Extraction (`edaBits` in MP-SPDZ, Mode A & Mode B)** + **Residual Unrevealed Genomic Entropy Bound & Query Budget $B$** + **Fair Head-to-Head LAN/WAN Benchmark vs. pure 3-party MP-SPDZ** evaluated across the **3-Tier 1000 Genomes Phase 3 + NCBI ClinVar Dataset (`N=104 JPT`, `N=504 EAS`, `N=2,504 Full 1000G` across 3 hospitals, plus LD-resampled `N=10,000`)**.
  - **C2 (Year 2 Extension Conf — Submit Month 15–17):** *IEEE BIBM 2027/2028* / *APBC 2028* — Oblivious MinHash LSH Blocking with static dummy bucket padding ($B_{\max}$) for sub-linear $\mathcal{O}(N/B_{\text{buckets}})$ biobank search ($N=10,000$–$100,000$).
  - **J2 (Year 2/3 Extension Scopus Q1 — Submit Month 21–22, Published Month 25–27):** *IEEE Access* (Q1) / *IEEE TDSC* (Q1) / *IEEE JBHI* (Q1) — Upgrades from `M-of-M` additive to **fault-tolerant $t$-of-$M$ Shamir Threshold FHE** ($M=5$ to $10$ hospitals, tolerating offline hospitals) + Sub-Linear LSH over WAN + Private Variant Set Alignment.
  - **J3 (Year 3 Optional Scopus Q1 — Submit Month 26–28, Published Month 31–33):**
    - *Option J3-A (PRISMA Survey / SoK):* *IEEE Access* (Q1) / *Briefings in Bioinformatics* (Q1).
    - *Option J3-B (RQ3 Technical Extension):* Lattice ZK-PoK of Query Well-Formedness ($q_j(q_j-1)=0$ and $1 \le |\mathbf{q}| \le w_{\max}$) + Dynamic LD-Aware Query Privacy Budgeting in *IEEE Access* (Q1) / *IEEE TIFS* (Q1).

---

## 3. Unified Mathematical Notation & 7-Step Protocol Rules

### A. Standardized Notation Across All Documents & Code
To prevent symbol collisions (e.g., $q$ used as both query vector and threshold denominator), all new code and manuscripts MUST use:
- **Patient Vectors:** Query vector $\mathbf{q} \in \{0,1\}^L$ with active variant count $|\mathbf{q}| = \sum_{j=1}^L q_j$; Database patient vector $\mathbf{x}_i \in \{0,1\}^L$ ($i \in \{1,\dots,N\}$) with active variant count $|\mathbf{x}_i| = \sum_{j=1}^L x_{i,j}$.
- **Dimension & Ring Parameters:** Variant panel length $L \in \{4096, 8192\}$ (or multi-batch $L = 100,000$ across $\lceil L/n \rceil = 13$ ciphertexts); RLWE cyclotomic polynomial ring degree $n = 8192$, **default plaintext modulus $t = 1032193$** (20-bit NTT prime $t \equiv 1 \pmod{16384}$ with signed range $[-516096, +516096]$, preventing modular wrap-around for any threshold $a/b$ even on dense vectors; whereas $t = 65537$ is safe only when active variant counts satisfy $|\mathbf{q}|, |\mathbf{x}_i| \le w_{\max} = 500$), ciphertext modulus $q_{\text{mod}}$.
- **Rational Jaccard Threshold & Non-Empty Guard:** $\tau = \frac{a}{b} \in (0,1] \cap \mathbb{Q}$ with coprime positive integers $a, b \in \mathbb{Z}^+$. **Non-Empty Vector Guard:** Queries and indexed records MUST satisfy $1 \le |\mathbf{q}| \le w_{\max}$ and $|\mathbf{x}_i| \ge 1$ (if both $\mathbf{q}=\mathbf{0}$ and $\mathbf{x}_i=\mathbf{0}$, $J(\mathbf{0},\mathbf{0}) = 0/0$ is undefined while $Z_i = 0$ would falsely trigger $\mathbb{I}(Z_i \ge 0) = 1$; enforcing $|\mathbf{q}| \ge 1$ guarantees $|\mathbf{q}| + |\mathbf{x}_i| \ge 1$ so disjoint vectors always yield $Z_i \le -a < 0$).
- **Integer Score Offset:** $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}| + |\mathbf{x}_i|) \in \mathbb{Z}$ for $|\mathbf{q}| \ge 1$. *(Note on maximum negative excursion: by Pigeonhole Principle on binary vectors of length $L$, $\langle \mathbf{q}, \mathbf{x}_i \rangle \ge \max(0, |\mathbf{q}|+|\mathbf{x}_i|-L)$, so the true minimum of $Z_i$ occurs when $\langle \mathbf{q}, \mathbf{x}_i \rangle = 0$ and $|\mathbf{q}|+|\mathbf{x}_i| = L$, yielding $Z_{\min} = -aL$, NOT $-2aL$).*

### B. Step 0: 3-Tier Public Dataset Strategy (Q1 / IEEE Transactions Standard) & Rare Variant Definition ($\text{MAF} < 1\%$)
- **Single Canonical Source Files (1000 Genomes Phase 3 Chr 22 + NCBI ClinVar GRCh37):**
  - `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz` ($\approx 204\text{ MB}$, containing all $N=2,504$ unrelated individuals)
  - `integrated_call_samples_v3.20130502.ALL.panel` (population & super-population metadata)
  - `clinvar_chr22.vcf.gz` (filtered from NCBI ClinVar GRCh37 `clinvar.vcf.gz` for `CLNSIG=Pathogenic` / `Likely_pathogenic` rare disease loci on Chromosome 22)
- **3-Tier Cohort Hierarchy (Extracted from the Same Phase 3 VCF):**
  1. **Tier 1a — Homogeneous Japanese Cohort (`--pop JPT`, $N = 104$ diploid individuals / $208$ haplotypes):** Used in **C1** and as the single-ancestry Japanese baseline in **J1** to eliminate population stratification bias.
  2. **Tier 1b — Homogeneous East Asian Super-Population Cohort (`--pop EAS`, $N = 504$ individuals / $1,008$ haplotypes: `JPT` 104 + `CHB` 103 + `CHS` 105 + `CDX` 93 + `KHV` 99):** Provides $1,008$ haplotypes so that $\text{MAF}_{\text{EAS}} < 1\%$ ($1\text{–}10$ allele copies) is statistically well-resolved without singleton degeneracy.
  3. **Tier 2 — Full Multi-Hospital Real Cohort (`--pop ALL`, $N = 2,504$ unrelated individuals / $5,008$ haplotypes):** Partitioned across **$M = 3$ hospitals ($H_1 = 835, H_2 = 835, H_3 = 834$ patients)** to provide Q1 / *IEEE Transactions*-grade real-genome scalability curves ($N \in \{104, 504, 1000, 2504\}$ and $L \in \{4096, 8192, 100000\}$) in **J1**.
  4. **Tier 3 — NCBI ClinVar Pathogenic Spike-In & Biobank Scaling ($N = 10,000$–$100,000$):** Following **PRISM (*Bioinformatics* 2025)**, $k = 20$ genuine Chromosome 22 pathogenic/likely-pathogenic variant coordinates from **NCBI ClinVar** (and **MGeND**) are spiked into simulated case patients at $70\%$–$100\%$ penetrance across $H_1, H_2, H_3$. For large-scale latency curves ($N = 10,000$ in `J1`; $N = 100,000$ in `C2`/`J2`), haplotypes are expanded via LD-preserving **HAPGEN2 / msprime**.
- **Exact Definition of $\text{MAF} < 1\%$:**
  Because $1\%$ of $N=104$ individuals ($208$ haplotypes) equals at most $2$ allele copies (singletons/doubletons), filtering strictly by in-sample JPT frequency $< 1\%$ yields almost exclusively singletons. Therefore, **rare biallelic SNPs** are defined by:
  1. **External Reference Population Frequency:** $\text{MAF}_{\text{ref}} < 1\%$ in **1000 Genomes East Asian (`INFO/EAS_AF < 0.01`, $N=504$) / Global (`INFO/AF < 0.01`, $N=2,504$)** or **ToMMo jMorp (54KJPN) / gnomAD**, OR
  2. **In-Sample Standalone Fallback:** Minor allele count $\text{MAC}_{\text{JPT}} \in \{1,\dots,4\}$ ($\text{MAF}_{\text{JPT}} \le 2\%$) when running standalone on $N=104$ JPT (whereas on Tier 1b `EAS` [$N=504$] and Tier 2 `ALL` [$N=2,504$], in-sample $\text{MAF} < 1\%$ directly corresponds to $\text{MAC}_{\text{EAS}} \in \{1..10\}$ and $\text{MAC}_{\text{ALL}} \in \{1..50\}$).
- **Status (27 Okt 2026):** pemilihan definisi final MAF diputuskan SETELAH pengukuran pada VCF asli: jalankan `claude_workspace/scripts/vcf_jpt_filter_measure.py` dengan `--pop JPT`, `--pop EAS`, dan `--pop ALL` (4 filter: A1 EAS_AF, A2 global AF, B in-sample MAF<1%, C in-sample MAF<=2%; L in {4096, 8192}; melaporkan min/median/mean/max |x_i| dan jumlah vektor kosong). Skrip sudah mendukung ketiga tier (`JPT`, `EAS`, `ALL`) dan diuji pada VCF sintetis; belum ada hasil data asli.
- **Binary Carrier Encoding:** `0/0` (Homozygous Reference) $\to 0$; `0/1` or `1/1` (Rare Variant Carrier) $\to 1$.

### C. Steps 1–4: Multiparty BFV/BGV SIMD Packing & Division-Free Jaccard Offset
- **No Trusted Dealer (`M-of-M` = `3-of-3` Additive Key Sharing in Year 1; `t-of-M` in Year 2):**
  - **In C1:** Single-key BFV/BGV prototype.
  - **In J1 (Year 1):** $M=3$ participating hospitals ($H_1, H_2, H_3$) generate a joint public key $pk$ via **3-of-3 Additive Collective Key Generation (CKG)** ($s = s_1 + s_2 + s_3$, semi-honest model secure against up to $M-1=2$ colluding hospitals, zero Shamir Lagrange overhead).
  - **In J2 (Year 2):** Upgraded to fault-tolerant **$t$-of-$M$ Shamir Threshold Key Sharing** ($M=5$–$10$ hospitals) so the system continues operating when up to $M-t$ hospitals are offline.
- **Row-Swap Aware Slot Aggregation ($L=8192$):** In BFV/BGV (`BatchEncoder`), $n=8192$ slots are structured as a $2 \times 4096$ matrix. Computing the full inner product $\langle \mathbf{q}, \mathbf{x}_i \rangle$ across all $8,192$ slots requires `EvalMult(ct_q, ct_x)` followed by $\log_2(4096) = 12$ cyclic column rotations (`EvalRotate`) **plus 1 conjugate row-swap rotation** (`EvalRotateRows` / Galois conjugate automorphism) so Slot 0 holds the complete sum of all $8,192$ slots at **Multiplicative Depth = 1**.
- **Division-Free Cross-Multiplication:**
  $$J(\mathbf{q}, \mathbf{x}_i) = \frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} \ge \frac{a}{b} \iff Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}| + |\mathbf{x}_i|) \ge 0$$

### D. Steps 5–7: Unified Committee Trust Model (`3-of-3` in J1), 1-Bit Release Modes, & Entropy Bound
- **Unified Trust Model (3-Hospital Committee $H_1, H_2, H_3$ in J1 — No "Key Authority" and No "2-Server" Ambiguity):** There is **NO central Key Authority** and **NO separate 2-server MPC cluster**. The exact same $M=3$ hospitals ($H_1, H_2, H_3$) act as the decryption-to-shares and MPC committee:
  - In **Step 5 (3-of-3 Noise-Flooded Distributed Decryption-to-Shares)**, the cloud sends $\llbracket Z_i \rrbracket$ to $H_1, H_2, H_3$. Each hospital $H_m$ applies statistical **Noise Flooding** ($\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$) via Public Collective Key Switching (PCKS) to produce 3-out-of-3 additive arithmetic secret shares $[Z_i]_1 + [Z_i]_2 + [Z_i]_3 \equiv Z_i \pmod t$.
  - In **Step 6 (3-Party MPC 1-Bit Sign Extraction)**, the 3 hospitals run semi-honest 3-party `edaBits` MSB extraction in **MP-SPDZ** over $\{[Z_i]_1, [Z_i]_2, [Z_i]_3\}$ to compute $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$.
- **Two Formal 1-Bit Output Modes (Granularity Design Choice):**
  - **Mode A (Hospital / Cohort Existence Mode — Strictly 1 Bit per Hospital or per Query):** The committee computes an oblivious Boolean OR tree $B_{\text{OR}} = \bigvee_{i=1}^N b_i \in \{0,1\}$ (either globally across the consortium or 1 bit per hospital $H_m$), releasing **1 bit total** without revealing which individual patient matched ($I(\mathcal{D}; B_{\text{OR}}) \le 1\text{ bit}$).
  - **Mode B (Per-Patient Match Flag — Strictly 1 Bit per Target Patient):** The system outputs $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ for candidate $i$. For any specific target patient $\mathbf{x}_i$ (assuming independent patients), $B$ queries leak at most $\sum_{k=1}^B H(b_{i,k}) \le B \cdot H_2(\alpha) \le B\text{ bits}$ about $\mathbf{x}_i$, though Mode B inherently reveals *which record index $i$ matched* (result-volume / match-index metadata).
  - **Recommended Default:** Support **both modes** as configurable clinical stages (Stage 1 Discovery uses **Mode A [1 bit per hospital/cohort]**; Stage 2 Follow-up uses **Mode B [1 bit per candidate]**).
- **Rigorous Information-Theoretic Leakage Bound (Replacing Heuristic AEP Typical-Set Claim):**
  - *Important Mathematical Distinction:* Standard Fano's Inequality over the full binary hypercube $\{0,1\}^L$ divides by $\log_2(2^L - 1) \approx L$, giving $P_e \ge \frac{H(\mathbf{X}_i) - B - 1}{L}$, which is loose ($\approx 8\%$) when $\bar{h}_{\text{LD}} \ll 1$, whereas dividing by $H(\mathbf{X}_i) = L \cdot \bar{h}_{\text{LD}}$ relies on the asymptotic AEP typical-set approximation $|\mathcal{T}_\epsilon| \approx 2^{H(\mathbf{X}_i)}$.
  - **Exact Non-Heuristic Theorem (Residual Unrevealed Genomic Entropy Ratio):** By Shannon's chain rule and Data Processing Inequality ($I(\mathbf{X}_i; \mathbf{b}_{1:B}) \le B \cdot H_2(\alpha) \le B$), the **fraction of patient $\mathbf{X}_i$'s genomic Shannon entropy that remains conditionally unrevealed** after $B$ queries satisfies the **exact identity bound**:
    $$\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} = 1 - \frac{I(\mathbf{X}_i; \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{L \cdot \bar{h}_{\text{LD}}}$$
  - **Regime 1 ($L=8,192$, $\text{MAF}_{\text{ref}} < 1\%$, $H(\mathbf{X}_i) \approx 370–655\text{ bits}$):** Under **Query Budget $B = 20$**, at least **$94.6\%–96.9\%$ of the patient's rare-variant entropy remains unrevealed** even under worst-case $H_2(\alpha)=1\text{ bit/query}$ (and **$\ge 99.2\%$** under realistic match rate $\alpha \le 0.02$). *(In contrast, $K=500$ unbudgeted queries can exhaust $H(\mathbf{X}_i)$, proving why $B \le 20$–$50$ is mandatory!)*
  - **Regime 2 ($L=100,000$ SNPs, $H(\mathbf{X}_i) = 25,000\text{ bits}$):** Even at $B = 500$ queries, **$\ge 98.0\%$ of genomic entropy remains unrevealed**.

---

## 4. Verified Anchor Citations (Ground-Truth Bibliographic Data)
Always use these exact verified citations across all manuscripts:
1. **PRISM (2025):** Güliz Akkaya, Nesli Erdoğmuş, and Mete Akgün. *"PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption"*, *Bioinformatics*, Vol. 41, Issue 10, Oct 2025, `btaf468` (`doi:10.1093/bioinformatics/btaf468`; code: `github.com/mdppml/PRISM`).
   - **Verified Full-Text Scope & Exact Gap:** Uses Threshold BFV in OpenFHE (`MUL-IN` and `ADD-IN` encodings, $17\times$–$22\times$ speedup) for **locus-by-locus Mendelian inheritance variant filtering (autosomal recessive, autosomal dominant, and *de novo* rules across family trios and affected/unaffected sample cohorts)**—checking whether the *exact same single variant locus* is present across affected samples and absent in unaffected controls. PRISM **cannot** compute pairwise multi-locus set similarity (such as Jaccard similarity $J(\mathbf{q}, \mathbf{x}_i) = \frac{|\mathbf{q}\cap\mathbf{x}_i|}{|\mathbf{q}\cup\mathbf{x}_i|} \ge \frac{a}{b}$ where patients share a subset of polygenic/oligogenic rare variants), nor does it implement a division-free Jaccard cross-multiplication offset or an FHE-to-MPC 1-bit comparison gate.
2. **FAMHE (2021) & Geva et al. (2023) & Sav et al. (2022):**
   - David Froelicher et al., *Nature Communications*, 12, 5910 (2021) (`doi:10.1038/s41467-021-25972-y`, Lattigo).
   - Ravit Geva et al., *"Collaborative privacy-preserving analysis of oncological data using multiparty homomorphic encryption"*, *PNAS*, Vol. 120, No. 33, `e2304415120`, Aug 2023 (`doi:10.1073/pnas.2304415120`, OpenFHE).
   - Sinem Sav et al., *"ava: privacy-preserving genomic analysis / genoPPML"*, *Genome Research*, 32(3), 533–543, 2022 (`doi:10.1101/gr.276139.121`).
3. **PGSSQ (2025):** Chen Gong et al., *IEEE TDSC*, Vol. 22, Issue 6, pp. 6058–6073, 2025 (`doi:10.1109/TDSC.2025.3580140`).
4. **Namazi et al. (2025):** Mina Namazi, Mohammadali Farahpoor, Erman Ayday, and Fernando Pérez-González, *Bioinformatics*, Vol. 41, Issue 3, Mar 2025, `btae754` (`doi:10.1093/bioinformatics/btae754`, `PMC11890293`).
5. **Saleem et al. (2025 & 2026) & Ayoz et al. (2021):**
   - Kerem Ayoz, Erman Ayday, and A. Ercument Cicek, *PoPETs*, 2021(3), pp. 28–48 (`doi:10.2478/popets-2021-0036`).
   - Kousar Saleem, A. Ercument Cicek, and Sinem Sav, *"Beacon Reconstruction Attack: Reconstruction of genomes in genomic data-sharing beacons using summary statistics"*, *Bioinformatics*, Vol. 41, Issue 6, Jun 2025, `btaf273` (`doi:10.1093/bioinformatics/btaf273`, two-stage attack on summary statistics, $F_1 \approx 0.70$).
   - Kousar Saleem and Sinem Sav, *"A joint optimization-based novel attack for genomic beacon reconstruction"*, *Turkish Journal of Electrical Engineering and Computer Sciences*, Vol. 34, No. 2, pp. 214–233, 2026 (`doi:10.55730/1300-0632.4171`, single-stage joint optimization on beacon summary statistics, $F_1 \approx 71.4\%$).
   - *(Methodological Note: Saleem et al. attack beacon summary statistics [AF + LD]. In similarity search, releasing raw scores/numerators enables 2-query differential perturbation $\Delta\langle \mathbf{q}, \mathbf{x}_i \rangle = \pm x_{i,j^*}$ to recover individual alleles, which then feeds into LD reconstruction).*
6. **Al Aziz et al. (2024):** Md Momin Al Aziz, Md Toufique Morshed Tamal, and Noman Mohammed, *"Secure Genomic String Search with Parallel Homomorphic Encryption"*, *Information (MDPI)*, Vol. 15, Issue 1, Article 40, Jan 2024 (`doi:10.3390/info15010040`). *(GPU/CPU-parallel bitwise TFHE on biallelic gene bit-vectors $m \in [8, 256]$ for exact Hamming distance, banded approximate edit distance, and set-maximal match; $\sim 20\times$ speedup on 32-bit Boolean gates, taking $\sim 12\text{ min}$ for $m=128$ Hamming / set-maximal match).*
7. **SecurED (2025), Zhu et al. (2022), & SEDASGX (2023):**
   - **SecurED (2025):** Jiahui Gao, Yagaagowtham Palanikumar, Dimitris Mouris, Duong Tung Nguyen, and Ni Trieu, *"SecurED: Secure Multiparty Edit Distance for Genomic Sequences"*, *PoPETs*, 2025(2), pp. 479–493 (`doi:10.56553/popets-2025-0072`). *(Exact DNA edit distance over $\{A,C,G,T\}$ via Wagner–Fischer + Ukkonen band with secure threshold finding in 2PC MP-SPDZ; Table 2 for $n=1,000\text{ bp}$: Garbled Circuits `0.704 s` LAN / `8.230 s` WAN / `255.2 MB` comm.; Secret Sharing `262.5 s` LAN / `9,971 s` WAN / `404.0 MB` comm.).*
   - **Zhu et al. (2022):** Xiaojie Zhu, Erman Ayday, Roman Vitenberg, and Narasimha Raghavan Veeraragavan, *"Privacy-Preserving Search for a Similar Genomic Makeup in the Cloud"*, *IEEE TDSC*, Vol. 19, No. 4, pp. 2771–2788, 2022 (`doi:10.1109/TDSC.2021.3074327`). *(Multi-hospital outsourced search encoding VCF SNPs `(ID, 0/1/2)` into PRF-masked customized Bloom filters hierarchically clustered by cosine similarity on a semi-honest cloud, with AES + CP-ABE record protection; $>60\times$–$95\times$ faster than prior baselines).*
   - **SEDASGX (2023):** Bao Li, Fucai Zhou, Qiang Wang, and Da Feng, *"A Secure and Efficient Dynamic Analysis Scheme for Genome Data within SGX-Assisted Servers"*, *Electronics (MDPI)*, Vol. 12, Issue 24, Article 5004, Dec 2023 (`doi:10.3390/electronics12245004`). *(Intel SGX + Path-ORAM scheme for dynamic statistical analysis [$\chi^2$, Fisher's exact test, logistic regression] on 1000G Phase 3, $\approx 2.5\times$ more efficient than non-SGX methods).*
8. **edaBits & MP-SPDZ (2020):**
   - `edaBits`: Daniel Escudero, Satrajit Ghosh, Marcel Keller, Rahul Rachuri, and Peter Scholl, *CRYPTO 2020*, LNCS 12171, pp. 823–852 (`doi:10.1007/978-3-030-56880-1_29`).
   - `MP-SPDZ`: Marcel Keller, *ACM CCS 2020*, pp. 1575–1590 (`doi:10.1145/3372297.3417872`).
9. **Pratapa & Essex (2024):** Mounika Pratapa and Aleksander Essex, *"Secure similar patients query with homomorphically evaluated thresholds"*, *Journal of Information Security and Applications*, Vol. 85, Article 103861, 2024 (`doi:10.1016/j.jisa.2024.103861`; CC BY 4.0; code: `github.com/mounikapratapa/SecureSPQ_Code`, belum dibuka). *(Full text read 2026-11-10. Two-party semi-honest, single-round SPQ; additively HE Okamoto–Uchiyama [factorization setting]; threshold via quadratic residuosity; **Boolean similar/not-similar per record** F = [ED ≤ t]; metric = squared Euclidean on genotypes {0,1,2} over user-chosen loci [0-0 matches counted]; synthetic 100,000 records from 1000G, ≤256 positions, t = 0.50; hospital decrypts and learns the bit per record; security proof assumes exactly 0 or 1 matching record; no Query Budget / LD analysis found. Closest prior work for "decision release instead of score" — so **1-bit decision release is NOT claimed as novel**; novelty = division-free Jaccard on ultra-sparse rare variants, lattice multi-hospital BFV/BGV + noise-flooded decryption-to-shares + MP-SPDZ bit, Query Budget B + LD leakage, secret-shared LSH. Compare qualitatively; also compare Salem et al. PoPETs 2019 [their ref. 13], not yet read. Note: `claude_workspace/outputs/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md`.)*

> **Threshold note (2026-11-10):** a/b (1/2, 1/3, 3/4) in test scripts are illustrative only — NOT a clinical standard nor a hospital-agreed definition; no valid reference found. Calibrate tau empirically on real data (ROC of planted same-disease vs background pairs); treat a/b as a query-time parameter and account for Query Budget B per distinct tau. Never write "threshold agreed by hospitals" in manuscripts.

---

## 5. Folder Structure, Naming & Versioning Rules (reorganized 2026-11-10)

### A. Two Machines, One Repo
`C:\Users\ubvip\Documents\1 okadai\doctoral` (Windows PC) and `/home/vipkas/Documents/doctoral` (Linux machine) are two separate clones of `github.com/avipfirdaus/doctoral`, synced only via git. Use the local machine's path; `C:\...\doctoral\X` in older documents means `<repo root>/X`. Uncommitted work on one machine is not visible on the other. All scripts resolve paths relative to the repo root (never hard-code `C:\...` or `/home/...`).

### B. Folder Map (one home per file type — no duplicates across folders)
```
<repo root>/
├── CLAUDE.md, AGENTS.md, README.md, MASTER_RESEARCH_PLAN_FOR_CLAUDE.md,
│   SLR_Research_Gap_Analysis.md, SLR_dan_Roadmap_PhD_3Tahun.md,
│   MODUL_BELAJAR_FROM_SCRATCH.md          ← canonical docs ONLY (CLAUDE.md @imports need them at root)
├── data/
│   ├── reference/   integrated_call_samples_v3.20130502.ALL.panel (+ future ClinVar subsets)
│   ├── raw/         VCF *.vcf.gz (gitignored — download per machine)
│   └── processed/   chr22_csv/ (VCF→CSV), future *.npy carrier matrices (large files gitignored)
├── scripts/         shared code: figures/ (generate_diagrams_svg.py, generate_fhe_encryption_diagram.py,
│                    generate_genomic_funnel_diagram.py), sandbox/ (fhe_genomic_sandbox.py)
├── figures/         canonical diagrams (*.svg, *.png) used by docs/slides/papers
├── presentations/
│   ├── proposal/         Proposal_*_vN_YYYY-MM-DD.pptx
│   ├── progress_report/  Progress_Report_<n>_vN_YYYY-MM-DD.pptx
│   ├── notes/            speaker scripts / naskah (*.md)
│   └── generators/       python-pptx generators (write into proposal/ or progress_report/)
├── papers/          C1_ICCE-TW_2027/, J1_IEEE_Access/ (Antigravity)
├── claude_workspace/  scripts/ outputs/ figures/ — Claude experiments, benchmark logs, audits
├── codex_workspace/   reviews/ — GPT/Codex independent review reports
├── orchestration/     COORDINATOR_BRIEF.md, briefs/, STATUS.md, reports/ (Ghostex multi-agent)
├── feynman/           older literature drafts + PDFs (Hamming-based; align to Jaccard before reuse)
├── _archive/          superseded versions, mirrored paths (safe for @avip to wipe)
├── .claude/skills/ = .agents/skills/   identical skill copies (edit both together)
└── .agents/rules/project-context.md   Antigravity always-on rule
```
*(Early exploratory scripts `prep_jpt.py`, `demo_hamming_he.py`, `genomik_demo.py` ran in an external pre-repository environment and are intentionally not stored here.)*

### C. Who Writes Where
- **Claude Code:** `claude_workspace/` (`scripts/`, `outputs/`, `figures/`) and `orchestration/`; shared data products go to `data/processed/`. Edits root/canonical files only when `@avip` asks.
- **Antigravity:** canonical root docs (Markdown) and `papers/` (LaTeX) only; references Claude's figures by path. **All `.pptx` (`presentations/`) and all images/diagrams (`figures/`) are made by Claude.**
- **GPT / Codex:** only `codex_workspace/reviews/` (read-only elsewhere).
- **Multi-Agent Orchestration (Ghostex, since 2026-11-10):** a Claude coordinator dispatches Claude / Antigravity (`antigravity`) / GPT-Codex (`codex`) threads via `orchestration/COORDINATOR_BRIEF.md`, `orchestration/briefs/`, `orchestration/STATUS.md`, `orchestration/reports/`. No agent reviews its own work; no commit/push/submit without `@avip` approval.

### D. Naming & Versioning (mandatory for every agent)
1. **Name pattern:** `<Topic>_v<N>_<YYYY-MM-DD>.<ext>` for documents, slides, figures and reports that evolve (e.g. `Progress_Report_2_v1_2026-12-01.pptx`, `jaccard_bfv_singlekey_results_2026-10-26.md`). Use `_`, no spaces; ASCII only.
2. **New version = new file:** never overwrite a previous version in place; create `_v<N+1>_<today>` instead. Generators must write the new versioned name (bump the constant in the script).
3. **Superseded version → `_archive/<same relative path>/`** (via `git mv`), keeping only the latest version in the working folder. Agents never delete files; only `@avip` wipes `_archive/`.
4. **Data labels:** synthetic results carry `SYNTHETIC` in the filename; real-data results carry `REAL`.
5. **Dated audit/report files are historical records:** do not rewrite them when paths change later.
6. Before adding a file, check its folder for an existing version to bump instead of creating a parallel duplicate.

---

## 6. Instruksi Tetap untuk Semua Sesi (ditambahkan 2026-11-10)
1. Saat meringkas percakapan, pertahankan: keputusan metode, parameter, file yang diubah, dan tugas yang belum selesai.
2. Sebelum percakapan diringkas: periksa percakapan dan CLAUDE.md, lalu usulkan tambahan HANYA untuk hal yang
   belum tercatat (keputusan metode yang disepakati, parameter penting, perubahan terakhir, hal yang belum selesai).
   Jangan menghapus atau menulis ulang isi yang ada. Tampilkan usulan dulu; simpan setelah @avip menyetujui.
3. Di akhir setiap percakapan yang mengubah file atau menghasilkan keputusan, ingatkan @avip tentang poin 2
   dan tampilkan usulan tambahan CLAUDE.md. (Didukung hook `PreCompact` + `SessionStart[compact]` di `.claude/settings.json`.)
4. Pembagian tugas: semua `.pptx` dan semua gambar/diagram (PNG/SVG; `presentations/`, `figures/`) dikerjakan
   Claude. Antigravity hanya Markdown kanonik dan LaTeX `papers/` (merujuk gambar Claude lewat path).
   GPT/Codex hanya review (`codex_workspace/reviews/`).

## 7. Log Keputusan & Perubahan
### 2026-11-10
- **Orkestrasi multi-agen (Ghostex):** koordinator Claude Opus; thread Claude (kode, benchmark, pptx, gambar),
  Antigravity (`antigravity`, dokumen + naskah), GPT/Codex (`codex`, reviewer read-only). Tidak ada agen yang
  mereview kerjanya sendiri. Brief: `orchestration/COORDINATOR_BRIEF.md` (WP1–WP8, 3 gerbang persetujuan).
- **Dua clone:** Windows `C:\Users\ubvip\Documents\1 okadai\doctoral` dan Linux `/home/vipkas/Documents/doctoral`,
  sinkron hanya lewat git (`github.com/avipfirdaus/doctoral`).
- **Reorganisasi repo:** file dipindah ke `data/`, `scripts/`, `figures/`, `presentations/`, `papers/`,
  `codex_workspace/`, `orchestration/`, `_archive/`. Semua .pptx diganti nama ke pola `_vN_YYYY-MM-DD`.
  Path `C:\...` yang hard-coded di skrip diganti path relatif repo. Blok penyalin pptx dari folder scratch
  Antigravity di `generate_genomic_funnel_diagram.py` dihapus. Generator SVG diuji: hasilnya identik byte demi byte.
- **Belum selesai:**
  - Commit reorganisasi (sudah di-stage; push dulu dari Windows bila ada perubahan di sana).
  - Jalankan koordinator Ghostex dan mulai WP1, WP2, WP3, WP3b.
  - Putuskan arsip: `Progress_Report_1_v1` vs `v2`; `Proposal_Scope_10slides_v3` vs `_with_notes_v3`.
  - VCF Chr22 asli belum diunduh ke `data/raw/`; definisi MAF final belum diputuskan (WP1).
  - Benchmark BFV single-key masih data SINTETIK; belum ada hasil REAL.
- **Commit `a009239`** (reorganisasi) di-rebase di atas `d4991ba` dari Windows (deck VCF Understanding 20 slide).
- **Deck VCF Understanding dirapikan:** `presentations/vcf_understanding/VCF_Understanding_1000G_v1_2026-11-10.pptx`,
  naskah `presentations/notes/Penjelasan_VCF_Understanding_1000G_v1_2026-11-10.md`, generator
  `presentations/generators/build_vcf_understanding_deck.js` (portabel: tema dicari di `~/.claude/skills/synced/…/pptx`, gambar dari `claude_workspace/figures/`; setup `npm install` di folder itu; diuji 2026-11-10: 20 slide, teks & tema sama, gambar identik piksel);
  `make_vcf_annotated.py` lama → `_archive/claude_workspace/scripts/make_vcf_annotated_v1.py` (versi aktif: `_v5`).
- **Commit `e7afcdb`** (generator portabel) dan **`f91801a`** (`.ghostex/` di-gitignore) sudah di-push; `origin/main` = `f91801a`.
- **Keputusan arsip (@avip):** `Progress_Report_1_v1_2026-10-28` dan `v2_2026-11-10` **dua-duanya dipertahankan**
  (tanggal berbeda). `Proposal_Scope_10slides_v3_2026-10-28.pptx` (tanpa notes) → `_archive/presentations/proposal/`;
  versi aktif: `Proposal_Scope_10slides_with_notes_v3_2026-10-28.pptx`.
- **Koordinator Ghostex ditunda** atas permintaan @avip. Prioritas berikutnya: memantapkan literature review
  untuk validasi novelty sebelum WP1–WP3b dijalankan.
