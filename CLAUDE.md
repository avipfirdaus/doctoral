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
    - **Strict C1 Scope:** **Single-Key BFV/BGV** division-free Jaccard offset $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$ with Guards 1 & 2, Multiplicative Depth = 1, and one single-key latency/accuracy table on 1000 Genomes JPT ($N=104$, $L \in \{4096, 8192\}$). *(No MPC, no multi-hospital key sharing, and no Fano/entropy proof in C1—preserving $>70\%$ new material for J1).*
  - **J1 (Year 1 Mandatory Scopus Q1 — Submit by Month 6 [Mar 2027], Published Month 11–12 [Aug–Sep 2027]):** *IEEE Access* (Primary Fast-Track Q1) | Backups (100% Q1): *Bioinformatics*, *IEEE JBHI*, *Computers in Biology and Medicine*.
    - **Strict J1 Scope (>70% New over C1):** **3-Hospital (`3-of-3` Additive Multiparty) BFV/BGV** + **Hybrid FHE-to-MPC 1-Bit Extraction (`edaBits` in MP-SPDZ, Mode A & Mode B)** + **Residual Unrevealed Genomic Entropy Bound & Query Budget $B$** + **Fair Head-to-Head LAN/WAN Benchmark vs. pure 3-party MP-SPDZ**.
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

### B. Step 0: Genomic Data Representation & Rare Variant Definition ($\text{MAF} < 1\%$)
- **Cohort:** 1000 Genomes Project Phase 3 VCF — Japanese in Tokyo (**JPT**, $N=104$ diploid individuals / $208$ haplotypes on Chromosome 22) as single-population ancestry control, scaled up to $N=1,000$–$100,000$ via LD-preserving **HAPGEN2 / msprime**.
- **Exact Definition of $\text{MAF} < 1\%$:**
  Because $1\%$ of $N=104$ individuals ($208$ haplotypes) equals at most $2$ allele copies (singletons/doubletons), filtering strictly by in-sample JPT frequency $< 1\%$ yields almost exclusively singletons. Therefore, **rare biallelic SNPs** are defined by:
  1. **External Reference Population Frequency:** $\text{MAF}_{\text{ref}} < 1\%$ in **1000 Genomes East Asian (EAS, $N=504$) / Global** or **ToMMo jMorp (54KJPN) / gnomAD**, OR
  2. **In-Sample Standalone Fallback:** Minor allele count $\text{MAC} \in \{1,\dots,4\}$ ($\text{MAF}_{\text{JPT}} \le 2\%$) when running standalone on the $N=104$ JPT VCF, combined with **planted rare pathogenic signatures** ($k=20$ ClinVar/MGeND loci planted at $70\%$–$100\%$ penetrance in case patients across 3 simulated hospitals $H_1, H_2, H_3$).
- **Status (27 Okt 2026):** pemilihan definisi final MAF diputuskan SETELAH pengukuran pada VCF asli: jalankan `claude_workspace/scripts/vcf_jpt_filter_measure.py` (4 filter: A1 EAS_AF, A2 global AF, B in-sample MAF<1%, C in-sample MAF<=2%; L in {4096, 8192}; melaporkan min/median/mean/max |x_i| dan jumlah vektor kosong). Skrip sudah diuji pada VCF sintetis saja; belum ada hasil data asli.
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
6. **Al Aziz et al. (2024):** Md Momin Al Aziz, Md Toufique Morshed Tamal, and Noman Mohammed, *Information (MDPI)*, Vol. 15, Issue 1, Article 40, 2024 (`doi:10.3390/info15010040`).
7. **edaBits & MP-SPDZ (2020):**
   - `edaBits`: Daniel Escudero, Satrajit Ghosh, Marcel Keller, Rahul Rachuri, and Peter Scholl, *CRYPTO 2020*, LNCS 12171, pp. 823–852 (`doi:10.1007/978-3-030-56880-1_29`).
   - `MP-SPDZ`: Marcel Keller, *ACM CCS 2020*, pp. 1575–1590 (`doi:10.1145/3372297.3417872`).

---

## 5. Complete Directory Map & Workspace Output Rules (`C:\Users\ubvip\Documents\1 okadai\doctoral`)
- **Canonical Root Documents:**
  - `CLAUDE.md`, `AGENTS.md`, `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `SLR_Research_Gap_Analysis.md`, `MODUL_BELAJAR_FROM_SCRATCH.md`, `presentation_tuesday_oct20.md`, `README.md`.
- **Root Presentations & Visuals:**
  - `Presentasi_PhD_Genomic_Search_3Tahun.pptx`, `PhD_Proposal_V2_Concise_English.pptx`, `Genomic_Data_Funnel_From_3Billion_to_8192_FHE.png`, and `figures/` (`1_literature_gap_positioning.svg` through `4_genomic_to_fhe_visual_guide.svg`, `FHE_Genomic_Encryption_Pipeline.png`).
- **Root Python Scripts:**
  - `fhe_genomic_sandbox.py` (Plaintext exact rational equivalence & statistical power sandbox).
  - `generate_diagrams.py`, `generate_fhe_encryption_diagram.py`, `generate_genomic_funnel_diagram.py`, `generate_phd_presentation.py`, `generate_phd_presentation_v2_en.py`.
  - *(Note: Early exploratory scripts `prep_jpt.py`, `demo_hamming_he.py`, and `genomik_demo.py` were executed in an external pre-repository Colab/local test environment and are intentionally not stored in this folder).*
- **Unified File Location Rule (No Conflict Between `CLAUDE.md` and Skills):**
  - All files belong inside `C:\Users\ubvip\Documents\1 okadai\doctoral`.
  - **Claude Code:** Save newly created experimental scripts, benchmark outputs, and intermediate figures inside `C:\Users\ubvip\Documents\1 okadai\doctoral\claude_workspace\` (`scripts/`, `outputs/`, `figures/`) unless `@avip` explicitly instructs you to edit/overwrite a canonical file in the root directory.
  - **Antigravity:** Save or update canonical documents, slides, and diagrams in `C:\Users\ubvip\Documents\1 okadai\doctoral\` (and `figures/`).
