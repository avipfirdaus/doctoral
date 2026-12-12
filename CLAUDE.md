# CLAUDE.md — Single Source of Truth for PhD Project (`doctoral`)

> **Auto-Loaded Project Memory for Claude Code & Antigravity**
> This file synchronizes all research context, unified mathematical notation, literature citations, coding guardrails, and workspace rules across **Claude** and **Antigravity**.

## 1. Imported Core Knowledge Base
Claude Code automatically resolves the following canonical project documents in `C:\Users\ubvip\Documents\1 okadai\doctoral`:
- @MASTER_RESEARCH_PLAN.md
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
- **Dimension & Ring Parameters:** Variant panel length $L \in \{4096, 8192\}$ (or multi-batch $L = 100,000$ across $\lceil L/n \rceil = 13$ ciphertexts); RLWE cyclotomic polynomial ring degree $n = 8192$, **default plaintext modulus $t = 1032193$** (20-bit NTT prime $t \equiv 1 \pmod{16384}$ with signed range $[-516096, +516096]$, ~~preventing modular wrap-around for any threshold $a/b$ even on dense vectors~~ **[koreksi 2026-11-24, review Codex REV4: tidak berlaku untuk sembarang $a/b$]**. Syarat benar (Guard 2): bila $|\mathbf{q}|, |\mathbf{x}_i| \le w$ dan $a/b$ tereduksi dengan $0 < a \le b$, maka $-2aw \le Z_i \le (b-a)w$, sehingga wajib $\max(2aw, (b-a)w) \le (t-1)/2$ (mis. $t = 1032193$, $w = 500$: $a \le 516$ dan $b - a \le 1032$; $t = 65537$, $w = 500$: $\tau = 1/20$ aman, $\tau = 1/100$ gagal), ciphertext modulus $q_{\text{mod}}$.
- **Rational Jaccard Threshold & Non-Empty Guard:** $\tau = \frac{a}{b} \in (0,1] \cap \mathbb{Q}$ with coprime positive integers $a, b \in \mathbb{Z}^+$. **Non-Empty Vector Guard:** Queries and indexed records MUST satisfy $1 \le |\mathbf{q}| \le w_{\max}$ and $|\mathbf{x}_i| \ge 1$ (if both $\mathbf{q}=\mathbf{0}$ and $\mathbf{x}_i=\mathbf{0}$, $J(\mathbf{0},\mathbf{0}) = 0/0$ is undefined while $Z_i = 0$ would falsely trigger $\mathbb{I}(Z_i \ge 0) = 1$; enforcing $|\mathbf{q}| \ge 1$ guarantees $|\mathbf{q}| + |\mathbf{x}_i| \ge 1$ so disjoint vectors always yield $Z_i \le -a < 0$).
- **Integer Score Offset:** $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}| + |\mathbf{x}_i|) \in \mathbb{Z}$ for $|\mathbf{q}| \ge 1$. *(Note on maximum negative excursion: by Pigeonhole Principle on binary vectors of length $L$, $\langle \mathbf{q}, \mathbf{x}_i \rangle \ge \max(0, |\mathbf{q}|+|\mathbf{x}_i|-L)$, so the true minimum of $Z_i$ occurs when $\langle \mathbf{q}, \mathbf{x}_i \rangle = 0$ and $|\mathbf{q}|+|\mathbf{x}_i| = L$, yielding $Z_{\min} = -aL$, NOT $-2aL$).*

### B. Step 0: 3-Tier Public Dataset Strategy (Q1 / IEEE Transactions Standard) & Rare Variant Definition ($\text{MAF} < 1\%$)
- **Single Canonical Source Files (1000 Genomes Phase 3 Chr 22 + NCBI ClinVar GRCh37):**
  - `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz` (**v5b**, dikoreksi 2026-11-25 dari v5a; 205.612.353 B, MD5 `afdf383a…`, containing all $N=2,504$ unrelated individuals)
  - `integrated_call_samples_v3.20130502.ALL.panel` (population & super-population metadata)
  - `clinvar_chr22.vcf.gz` (filtered from NCBI ClinVar GRCh37 `clinvar.vcf.gz` for `CLNSIG=Pathogenic` / `Likely_pathogenic` rare disease loci on Chromosome 22)
- **3-Tier Cohort Hierarchy (Extracted from the Same Phase 3 VCF):**
  1. **Tier 1a — Homogeneous Japanese Cohort (`--pop JPT`, $N = 104$ diploid individuals / $208$ haplotypes):** Used in **C1** and as the single-ancestry Japanese baseline in **J1** to eliminate population stratification bias.
  2. **Tier 1b — Homogeneous East Asian Super-Population Cohort (`--pop EAS`, $N = 504$ individuals / $1,008$ haplotypes: `JPT` 104 + `CHB` 103 + `CHS` 105 + `CDX` 93 + `KHV` 99):** Provides $1,008$ haplotypes so that $\text{MAF}_{\text{EAS}} < 1\%$ ($1\text{–}10$ allele copies) is statistically well-resolved without singleton degeneracy.
  3. **Tier 2 — Full Multi-Hospital Real Cohort (`--pop ALL`, $N = 2,504$ unrelated individuals / $5,008$ haplotypes):** Partitioned across **$M = 3$ hospitals ($H_1 = 835, H_2 = 835, H_3 = 834$ patients)** to provide Q1 / *IEEE Transactions*-grade real-genome scalability curves ($N \in \{104, 504, 1000, 2504\}$ and $L \in \{4096, 8192, 100000\}$) in **J1**.
  4. **Tier 3 — NCBI ClinVar Pathogenic Spike-In & Biobank Scaling ($N = 10,000$–$100,000$):** ~~Following **PRISM (*Bioinformatics* 2025)**,~~ *(koreksi 2026-11-25, Q25/LIT1: PRISM tidak melakukan spike-in ClinVar; ClinVar di PRISM hanya saringan temuan insidental §5.4.3 — desain spike-in ini milik kita)* $k = 20$ genuine Chromosome 22 pathogenic/likely-pathogenic variant coordinates from **NCBI ClinVar** (and **MGeND**) are spiked into simulated case patients at $70\%$–$100\%$ penetrance across $H_1, H_2, H_3$. For large-scale latency curves ($N = 10,000$ in `J1`; $N = 100,000$ in `C2`/`J2`), haplotypes are expanded via LD-preserving **HAPGEN2 / msprime**.
- **Exact Definition of $\text{MAF} < 1\%$:**
  Because $1\%$ of $N=104$ individuals ($208$ haplotypes) equals at most $2$ allele copies (singletons/doubletons), filtering strictly by in-sample JPT frequency $< 1\%$ yields almost exclusively singletons. Therefore, **rare biallelic SNPs** are defined by:
  1. **Reference Population Frequency:** $\text{MAF}_{\text{ref}} < 1\%$ in **1000 Genomes East Asian (`INFO/EAS_AF`, dilipat: $\min(f, 1-f) < 0.01$, $N=504$) / Global (`INFO/AF`, dilipat, $N=2,504$)** *(koreksi 2026-11-24: INFO/AC cocok dengan hitung ulang dari genotipe pada 1.055.454/1.055.454 SNP — `experiments/results/maf_validation_REAL_2026-11-24/` — jadi EAS_AF/AF berasal dari sampel 1000G yang sama, **bukan referensi independen**; referensi independen = gnomAD (analisis sensitivitas, `experiments/results/maf_external_reference_REAL_2026-11-24/`) / jMorp)* or **ToMMo jMorp (54KJPN) / gnomAD**, OR
  2. **In-Sample Standalone Fallback:** Minor allele count $\text{MAC}_{\text{JPT}} \in \{1,\dots,4\}$ ($\text{MAF}_{\text{JPT}} \le 2\%$) when running standalone on $N=104$ JPT (whereas on Tier 1b `EAS` [$N=504$] and Tier 2 `ALL` [$N=2,504$], in-sample $\text{MAF} < 1\%$ directly corresponds to $\text{MAC}_{\text{EAS}} \in \{1..10\}$ and $\text{MAC}_{\text{ALL}} \in \{1..50\}$).
- **Status (27 Okt 2026):** pemilihan definisi final MAF diputuskan SETELAH pengukuran pada VCF asli: jalankan `experiments/scripts/vcf_jpt_filter_measure.py` dengan `--pop JPT`, `--pop EAS`, dan `--pop ALL` (4 filter: A1 EAS_AF, A2 global AF, B in-sample MAF<1%, C in-sample MAF<=2%; L in {4096, 8192}; melaporkan min/median/mean/max |x_i| dan jumlah vektor kosong). Skrip sudah mendukung ketiga tier (`JPT`, `EAS`, `ALL`) dan diuji pada VCF sintetis; belum ada hasil data asli.
- **Binary Carrier Encoding:** carrier = **alel minor** pada tier (koreksi 2026-11-25, sesuai §7 2026-11-24): bila ALT minor, `0/0` $\to 0$; `0/1`, `1/1` $\to 1$; bila REF minor ($f_{\text{ALT}} > 0{,}5$), `0/0`, `0/1` $\to 1$; `1/1` $\to 0$. ~~`0/0` (Homozygous Reference) $\to 0$; `0/1` or `1/1` (Rare Variant Carrier) $\to 1$~~ (hanya benar bila ALT minor).

### C. Steps 1–4: Multiparty BFV/BGV SIMD Packing & Division-Free Jaccard Offset
- **No Trusted Dealer (`M-of-M` = `3-of-3` Additive Key Sharing in Year 1; `t-of-M` in Year 2):**
  - **In C1:** Single-key BFV/BGV prototype.
  - **In J1 (Year 1):** $M=3$ participating hospitals ($H_1, H_2, H_3$) generate a joint public key $pk$ via **3-of-3 Additive Collective Key Generation (CKG)** ($s = s_1 + s_2 + s_3$, semi-honest model secure against up to $M-1=2$ colluding hospitals, zero Shamir Lagrange overhead).
  - **In J2 (Year 2):** Upgraded to fault-tolerant **$t$-of-$M$ Shamir Threshold Key Sharing** ($M=5$–$10$ hospitals) so the system continues operating when up to $M-t$ hospitals are offline.
- **Row-Swap Aware Slot Aggregation ($L=8192$):** In BFV/BGV (`BatchEncoder`), $n=8192$ slots are structured as a $2 \times 4096$ matrix. Computing the full inner product $\langle \mathbf{q}, \mathbf{x}_i \rangle$ across all $8,192$ slots requires `EvalMult(ct_q, ct_x)` followed by $\log_2(4096) = 12$ cyclic column rotations (`EvalRotate`) **plus 1 conjugate row-swap rotation** (~~`EvalRotateRows`~~ Galois conjugate automorphism) so Slot 0 holds the complete sum of all $8,192$ slots at **Multiplicative Depth = 1**. *(Koreksi 2026-11-25, Q23, OFHE1 v2: di OpenFHE 1.6.1 tidak ada `EvalRotateRows`; pakai `EvalRotate(+2^k, k = 0..11)` [12 kunci rotasi positif] + 1 row-swap `EvalAutomorphism(2n − 1 = 16383)` — terverifikasi SYNTHETIC, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`. Slot 1..n−1 dari ⟦Z_i⟧ memuat (a+b)⟨q,x_i⟩ dan harus disingkirkan sebelum Enc2Share; masking ×e₀ gagal pada t = 1032193, depth 1, log2 q = 120 → pakai mask aditif / slot-0-only atau naikkan q/depth.)*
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
   - **Verified Full-Text Scope & Exact Gap:** Uses Threshold BFV in OpenFHE (`MUL-IN` and `ADD-IN` encodings, $17\times$–$22\times$ speedup) for **locus-by-locus Mendelian inheritance variant filtering (autosomal recessive, autosomal dominant, and *de novo* rules across family trios and affected/unaffected sample cohorts)**—checking ~~whether the *exact same single variant locus* is present across affected samples and absent in unaffected controls~~ **[koreksi 2026-11-25, review SYNC3 L-2: frasa itu hanya tepat untuk *de novo*]** each variant locus independently against the genotype pattern expected per family member (recessive/dominant) or present-in-affected/absent-in-unaffected (*de novo*). PRISM **cannot** compute pairwise multi-locus set similarity (such as Jaccard similarity $J(\mathbf{q}, \mathbf{x}_i) = \frac{|\mathbf{q}\cap\mathbf{x}_i|}{|\mathbf{q}\cup\mathbf{x}_i|} \ge \frac{a}{b}$ where patients share a subset of polygenic/oligogenic rare variants), nor does it implement a division-free Jaccard cross-multiplication offset or an FHE-to-MPC 1-bit comparison gate.
   - *(Catatan kode, Q25/LIT1 2026-11-25, `literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md`: paper §5 menyebut threshold t-of-n, tetapi implementasi publik `github.com/mdppml/PRISM` commit `f67470a` memakai kunci aditif **N-of-N** [`MultipartyKeyGen`, dekripsi Lead/Main/Fusion oleh semua pihak]; keluaran = plaintext untuk peneliti; ADD-IN resesif/dominan menjumlahkan indikator kecocokan genotipe, sedangkan "nilai untuk affected + (1 − nilai) untuk unaffected" hanya ADD-IN de novo; paper tidak menyingkat Threshold FHE sebagai "TFHE". Jangan klaim PRISM "single-key" dan jangan klaim kita yang pertama memakai threshold BFV OpenFHE untuk penyakit langka.)*
2. **FAMHE (2021) & Geva et al. (2023) & Sav et al. (2022):**
   - David Froelicher et al., *Nature Communications*, 12, 5910 (2021) (`doi:10.1038/s41467-021-25972-y`, Lattigo).
   - Ravit Geva et al., *"Collaborative privacy-preserving analysis of oncological data using multiparty homomorphic encryption"*, *PNAS*, Vol. 120, No. 33, `e2304415120`, Aug 2023 (`doi:10.1073/pnas.2304415120`, OpenFHE).
   - *(Catatan audit WP3 2026-11-25: FAMHE — 9 penulis Froelicher, Troncoso-Pastoriza, Raisaro, Cuendet, Sa Sousa, Cho, Berger, Fellay, Hubaux [bukan Pyrgelis/Sav/Bossuat]; angka di teks utama: Kaplan–Meier < 12 s, GWAS regresi linier < 1 jam / < 5 jam. Geva — 21 penulis [Micciancio, Vaikuntanathan, Al Badawi, Goldwasser = 4 terakhir]; eksperimen LAN, OpenFHE CKKS + BFV; σ_flood ≥ 2^40σ tidak ditemukan di teks utama → jangan atribusikan ke Geva tanpa halaman.)*
   - ~~Sinem Sav et al., *"ava: privacy-preserving genomic analysis / genoPPML"*, *Genome Research*, 32(3), 533–543, 2022 (`doi:10.1101/gr.276139.121`).~~ **[Koreksi 2026-11-25, audit WP3 `internal_review/reviews/citation_audit_v1_2026-11-25.md`, dicek koordinator via Crossref: DOI lama milik Li et al., *Genome Research* 32(3):545–557 (RNase footprinting).]** Benar: Sinem Sav, Jean-Philippe Bossuat, Juan R. Troncoso-Pastoriza, Manfred Claassen, and Jean-Pierre Hubaux, *"Privacy-preserving federated neural network learning for disease-associated cell classification"*, *Patterns*, 3(5), 100487, 2022 (`doi:10.1016/j.patter.2022.100487`).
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
9. **Pratapa & Essex (2024):** Mounika Pratapa and Aleksander Essex, *"Secure similar patients query with homomorphically evaluated thresholds"*, *Journal of Information Security and Applications*, Vol. 85, Article 103861, 2024 (`doi:10.1016/j.jisa.2024.103861`; CC BY 4.0; code: `github.com/mounikapratapa/SecureSPQ_Code`, belum dibuka). *(Full text read 2026-11-10. Two-party semi-honest, single-round SPQ; additively HE Okamoto–Uchiyama [factorization setting]; threshold via quadratic residuosity; **Boolean similar/not-similar per record** F = [ED ≤ t]; metric = squared Euclidean on genotypes {0,1,2} over user-chosen loci [0-0 matches counted]; synthetic 100,000 records from 1000G, ≤256 positions, t = 0.50; hospital decrypts and learns the bit per record; security proof assumes exactly 0 or 1 matching record; no Query Budget / LD analysis found. Closest prior work for "decision release instead of score" — so **1-bit decision release is NOT claimed as novel**; novelty = division-free Jaccard on ultra-sparse rare variants, lattice multi-hospital BFV/BGV + noise-flooded decryption-to-shares + MP-SPDZ bit, Query Budget B + LD leakage, secret-shared LSH. Compare qualitatively; also compare Salem et al. PoPETs 2019 [their ref. 13], not yet read. Note: `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md`.)*
10. **Anchor tambahan terverifikasi (audit WP3, 2026-11-25; metadata dicek ulang koordinator via Crossref):**
   - Aleksander Essex, *"Secure Approximate String Matching for Privacy-Preserving Record Linkage"*, *IEEE TIFS*, 14(10), 2623–2632, 2019 (`doi:10.1109/TIFS.2019.2903651`).
   - Shiva Ashish Thumparthy (assignee Brainlab AG), *"Fuzzy datamatching using homomorphic encryption"*, US Patent 11,750,364 B2, granted 5 Sep 2023.
   - Ahmed Salem, Pascal Berrang, Mathias Humbert, and Michael Backes, *"Privacy-Preserving Similar Patient Queries for Combined Biomedical Data"*, *PoPETs*, 2019(1), 47–67 (`doi:10.2478/popets-2019-0004`). *(Setting 2 = keluaran Boolean 1 bit; §9.1 DP-SVT.)*
   - Andrew Woods, Skyler T. Kramer, Dong Xu, and Wei Jiang, *"Secure Comparisons of Single Nucleotide Polymorphisms Using Secure Multiparty Computation: Method Development"*, *JMIR Bioinformatics and Biotechnology*, 4, e44700, 2023 (`doi:10.2196/44700`).
   - Christian Mouchet, Juan R. Troncoso-Pastoriza, Jean-Philippe Bossuat, and Jean-Pierre Hubaux, *"Multiparty Homomorphic Encryption from Ring-Learning-with-Errors"*, *PoPETs*, 2021(4), 291–311 (`doi:10.2478/popets-2021-0071`; Enc2Share §4.7).
   - Christian Mouchet, Sylvain Chatel, Apostolos Pyrgelis, and Carmela Troncoso, *"Helium: Scalable MPC among Lightweight Participants and under Churn"*, *ACM CCS 2024*, 3038–3052 (`doi:10.1145/3658644.3670346`).
   - Jung Hee Cheon, Hyeongmin Choe, Alain Passelègue, Damien Stehlé, and Elias Suvanto, *"Attacks Against the IND-CPA^D Security of Exact FHE Schemes"*, *ACM CCS 2024*, 2505–2519 (`doi:10.1145/3658644.3690341`; ePrint 2024/127).
   - Marina Checri, Renaud Sirdey, Aymen Boudguiga, and Jean-Paul Bultel, *"On the Practical CPA^D Security of 'exact' and Threshold FHE Schemes and Libraries"*, *CRYPTO 2024*, LNCS, 3–33 (`doi:10.1007/978-3-031-68382-4_1`; ePrint 2024/116).
   - Satrajit Ghosh and Mark Simkin, *"The Communication Complexity of Threshold Private Set Intersection"*, *CRYPTO 2019*, LNCS 11693, 3–29 (`doi:10.1007/978-3-030-26951-7_1`); and *"Threshold Private Set Intersection with Better Communication Complexity"*, *PKC 2023*, 251–272 (`doi:10.1007/978-3-031-31371-4_9`).
   - Pedro Branco, Nico Döttling, and Sihang Pu, *"Multiparty Cardinality Testing for Threshold Private Intersection"*, *PKC 2021*, LNCS 12711, 32–60 (`doi:10.1007/978-3-030-75248-4_2`; bukan `_13`).
   - Ilia Iliashenko and Vincent Zucca, *"Faster homomorphic comparison operations for BGV and BFV"*, *PoPETs*, 2021(3), 246–264 (`doi:10.2478/popets-2021-0046`).
   - Rajagopal Venkatesaramani, Zhiyu Wan, Bradley Malin, and Yevgeniy Vorobeychik, *"Defending Against Membership Inference Attacks on Beacon Services"*, *ACM TOPS*, 26(3), 1–32, 2023 (`doi:10.1145/3603627`).
   - Jean Louis Raisaro et al. (18 penulis; Raisaro, Tramèr, Ji, Bu, Zhao, Carey, …), *"Addressing Beacon re-identification attacks: quantification and mitigation of privacy risks"*, *JAMIA*, 24(4), 799–805, 2017 (`doi:10.1093/jamia/ocw167`).
   - Kana Shimizu, Koji Nuida, Hiromi Arai, Shigeo Mitsunari, et al., *"Privacy-preserving search for chemical compound databases"*, *BMC Bioinformatics*, 16(Suppl 18):S6, 2015 (`doi:10.1186/1471-2105-16-S18-S6`, dicek Crossref 2026-12-01). *(Offset Z_i identik dengan indeks Tversky berambang Def. 1 dengan α = β = 1, θ = a/b; ~~rilis tanda saja~~ **[koreksi 2026-12-04, REV22: klien tetap mendekripsi nilai TĪ asli di antara *dummy* acak; hanya tanda yang dimaksudkan bocor, dan itu bergantung pada distribusi *dummy* yang tidak bisa dibedakan]**; server menghitung ulang |q|; serangan oracle 1 bit setelah kueri "hit" [Thm S1]. Review teks penuh: `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md`.)*
   - **Kasus sama (LIT3, 2026-12-02; DOI dicek Crossref; `literature/notes/same_case_search_v1_2026-12-02.md`):**
     - Jan Pennekamp, Johannes Lohmöller, Niels Pressel, Sandra Geisler, Felix M. Mottaghy, and Klaus Wehrle, *"PatDiscover: Privacy-Preserving Discoverability of Patients"*, *2025 ACSAC Workshops*, pp. 169–184 (`doi:10.1109/ACSACW69556.2025.00022`). *(Paling dekat: penemuan pasien serupa lintas institusi dengan FHE BFV/CKKS di OpenFHE + uji ambang di dalam HE, motivasi penyakit langka; bedanya atribut klinis [bukan genotipe], satu key manager, klien mendekripsi hasil per pasien. ~~§5.4 belum terbaca penuh.~~ **[2026-12-04, LIT3 v2/REV23b: §5.4 dibaca — kueri berulang dapat membuka statistik frekuensi atribut, *rate-limiting* opsional hanya disebut kualitatif; Lamp. C: klien jahat di luar [0,1] membalik sgn CKKS, tanpa cek *well-formedness*; Boolean = BFV depth 1, Enum/Range/Distance depth 16–21, CKKS depth 13–25.]**)*
     - Karthik A. Jagadeesh, David J. Wu, Johannes A. Birgmeier, Dan Boneh, and Gill Bejerano, *"Keeping patient phenotypes and genotypes private while seeking disease diagnoses"*, bioRxiv preprint, 2019 (`doi:10.1101/746230`). *(Fenotipe HPO; secret sharing + garbled circuits; skenario klinis paling mirip.)*
     - Mete Akgün, Ali Burak Ünal, Bekir Ergüner, Nico Pfeifer, and Oliver Kohlbacher, *"Identifying disease-causing mutations with privacy protection"*, *Bioinformatics*, 36(21), 5205–5213, 2020 (`doi:10.1093/bioinformatics/btaa641`). *(MPC per lokus dengan dua proxy; pendahulu PRISM.)*
   - Kasra EdalatNejad, Mathilde Raynal, Wouter Lueks, and Carmela Troncoso, *"Private Collection Matching Protocols"*, *PoPETs*, 2023(3), 446–468 (`doi:10.56553/popets-2023-0091`, dicek Crossref 2026-12-06). *(Cek biner acak di BFV tanpa ZK [§6.3/Alg. 4], server menghitung ulang |q| [Alg. 5], perbandingan BFV vs HE aditif [Fig. 8]. Jangan klaim ketiganya sebagai kontribusi baru; **wajib dikutip di C1**.)*
   - **Kasus sama, tambahan LIT3 v2 (2026-12-04; DOI dicek Crossref; `literature/notes/same_case_search_v2_2026-12-04.md`; REV23/REV23b TERIMA):**
     - Jean Louis Raisaro, Juan Ramon Troncoso-Pastoriza, Mickael Misbach, Joao Sa Sousa, Sylvain Pradervand, Edoardo Missiaglia, Olivier Michielin, Bryan Ford, and Jean-Pierre Hubaux, *"MedCo: Enabling Secure and Privacy-Preserving Exploration of Distributed Clinical and Genomic Data"*, *IEEE/ACM TCBB*, 16(4), 1328–1341, 2019 (`doi:10.1109/TCBB.2018.2854776`). *(Kunci kolektif EC-ElGamal tanpa key manager tunggal [Anytrust], DP dengan anggaran privasi per investigator, eksplorasi kohort klinis-genomik 3 situs; pencocokan deterministik [SPU melihat pola cocok lokal]; keluaran hitungan/pseudonim; asumsi investigator–SPU tidak berkolusi. Jangan klaim "pertama" untuk kunci kolektif multi-RS atau anggaran privasi per peneliti.)*
     - Weizhuang Zhou et al. (22 penulis), *"Secure bioinformatics: privacy-preserving federated analytics using homomorphic encryption"*, *Bioinformatics*, 42(5), `btag081`, 2026 (`doi:10.1093/bioinformatics/btag081`). *(MHE OpenFHE CKKS + MP-SPDZ dengan konversi HE2MPC untuk 2–4 skalar agregat [suplemen Alg. 1–4 dibaca REV23b], perbandingan dengan MPC murni, LAN 1 Gbps saja; tanpa definisi keamanan, bukti, derivasi flooding, maupun cek validitas kueri. **Pembeda J1 = pilar security formal [bukti simulasi, σ_flood untuk Q = B(N+1+k), kebijakan kueri ditegakkan di MPC, analisis kueri berulang] + benchmark WAN, bukan arsitektur hibrida.** Jangan klaim "pertama" untuk MHE+MPC/OpenFHE+MP-SPDZ pada data genomik.)*
   - **Pustaka dasar C1 (WP6 + koordinator, dicek Crossref/ePrint 2026-12-07; "simpan 13"):**
     - Junfeng Fan and Frederik Vercauteren, *"Somewhat Practical Fully Homomorphic Encryption"*, Cryptology ePrint Archive, Paper 2012/144 (`https://eprint.iacr.org/2012/144`; skema BFV).
     - Pascal Paillier, *"Public-Key Cryptosystems Based on Composite Degree Residuosity Classes"*, *EUROCRYPT '99*, LNCS 1592, 223–238 (`doi:10.1007/3-540-48910-X_16`).
     - Ahmad Al Badawi et al. (21 penulis), *"OpenFHE: Open-Source Fully Homomorphic Encryption Library"*, *Proc. 10th Workshop on Encrypted Computing & Applied Homomorphic Cryptography (WAHC)*, 53–63, 2022 (`doi:10.1145/3560827.3563379`).
     - The 1000 Genomes Project Consortium, *"A global reference for human genetic variation"*, *Nature*, 526, 68–74, 2015 (`doi:10.1038/nature15393`).
     - Melissa J. Landrum et al. (22 penulis), *"ClinVar: improving access to variant interpretations and supporting evidence"*, *Nucleic Acids Research*, 46(D1), D1062–D1067, 2018 (`doi:10.1093/nar/gkx1153`).
   - *Catatan audit untuk entri lama:* #4 Namazi — memakai Key Authority + Certified Institution; angka "~3,5 menit / ~180 MB" di SLR tidak ada di paper. #5 Saleem 2025 — F1 70% vs 45% benar; "<30 s" tidak ditemukan; dua langkah bergantian (yang single-stage = Saleem & Sav 2026). #6 Al Aziz — angka m=128 belum terverifikasi (MDPI 403). Label kuartil Scopus (Q1/Q2) di semua dokumen **belum terverifikasi** (perlu scopus.com/sources).

> **Threshold note (2026-11-10):** a/b (1/2, 1/3, 3/4) in test scripts are illustrative only — NOT a clinical standard nor a hospital-agreed definition; no valid reference found. Calibrate tau empirically on real data (ROC of planted same-disease vs background pairs); treat a/b as a query-time parameter and account for Query Budget B per distinct tau. Never write "threshold agreed by hospitals" in manuscripts.

---

## 5. Folder Structure, Naming & Versioning Rules (reorganized 2026-11-10)

### A. Two Machines, One Repo
`C:\Users\ubvip\Documents\1 okadai\doctoral` (Windows PC) and `/home/vipkas/Documents/doctoral` (Linux machine) are two separate clones of `github.com/avipfirdaus/doctoral`, synced only via git. Use the local machine's path; `C:\...\doctoral\X` in older documents means `<repo root>/X`. Uncommitted work on one machine is not visible on the other. All scripts resolve paths relative to the repo root (never hard-code `C:\...` or `/home/...`).

### B. Folder Map (one home per file type — no duplicates across folders)
```
<repo root>/
├── CLAUDE.md, AGENTS.md, README.md, MASTER_RESEARCH_PLAN.md,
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
├── experiments/  scripts/ results/ figures/ — Claude experiments, benchmark logs, audits
├── internal_review/   reviews/ — GPT/Codex independent review reports
├── research_management/  WORKPLAN.md, task_specs/, STATUS.md, reports/ (Ghostex multi-agent)
├── literature/           older literature drafts + PDFs (Hamming-based; align to Jaccard before reuse)
├── _archive/          superseded versions, mirrored paths (safe for @avip to wipe)
├── .claude/skills/ = .agents/skills/   identical skill copies (edit both together)
└── .agents/rules/project-context.md   Antigravity always-on rule
```
*(Early exploratory scripts `prep_jpt.py`, `demo_hamming_he.py`, `genomik_demo.py` ran in an external pre-repository environment and are intentionally not stored here.)*

### C. Who Writes Where
- **Claude Code:** `experiments/` (`scripts/`, `results/`, `figures/`) and `research_management/`; shared data products go to `data/processed/`. Edits root/canonical files only when `@avip` asks.
- **Antigravity:** canonical root docs (Markdown) and `papers/` (LaTeX) only; references Claude's figures by path. **All `.pptx` (`presentations/`) and all images/diagrams (`figures/`) are made by Claude.**
- **GPT / Codex:** only `internal_review/reviews/` (read-only elsewhere). **[Sejak 2026-11-24 (Q11): reviewer independen = thread review Antigravity `gemini-4-neon-xhigh`; Codex tidak dipakai lagi; naskah Antigravity direview Claude. Lihat `research_management/WORKPLAN.md` §3.]**
- **Multi-Agent Orchestration (Ghostex, since 2026-11-10):** a Claude coordinator dispatches Claude / Antigravity (`antigravity`) / GPT-Codex (`codex`) threads via `research_management/WORKPLAN.md`, `research_management/task_specs/`, `research_management/STATUS.md`, `research_management/reports/`. No agent reviews its own work; no commit/push/submit without `@avip` approval.

### D. Naming & Versioning (mandatory for every agent)
1. **Name pattern:** `<Topic>_v<N>_<YYYY-MM-DD>.<ext>` for documents, slides, figures and reports that evolve (e.g. `Progress_Report_2_v1_2026-12-01.pptx`, `jaccard_bfv_singlekey_results_2026-10-26.md`). Use `_`, no spaces; ASCII only.
2. **New version = new file:** never overwrite a previous version in place; create `_v<N+1>_<today>` instead. Generators must write the new versioned name (bump the constant in the script).
3. **Superseded version → `_archive/<same relative path>/`** (via `git mv`), keeping only the latest version in the working folder. Agents never delete files; only `@avip` wipes `_archive/`.
4. **Data labels:** synthetic results carry `SYNTHETIC` in the filename; real-data results carry `REAL`.
5. **Dated audit/report files are historical records:** do not rewrite them when paths change later.
6. Before adding a file, check its folder for an existing version to bump instead of creating a parallel duplicate.
7. **Research-style path names (2026-11-15):** no AI/tool names in paths. Use `experiments/` (`scripts/`, `results/`, `figures/`),
   `internal_review/reviews/`, `research_management/` (`WORKPLAN.md`, `task_specs/`, `reports/`), `literature/`, `process_log_<date>/`.
   Exceptions required by the tools: `CLAUDE.md`, `AGENTS.md`, `.claude/`, `.agents/`. Every important processing step is documented
   as a PNG in `experiments/figures/process_log_<date>/` via `experiments/scripts/terminal_capture.py` (+ `.txt` transcript).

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
   GPT/Codex hanya review (`internal_review/reviews/`) — **sejak 2026-11-24 diganti thread review Antigravity (Q11)**.

## 7. Log Keputusan & Perubahan
### 2026-11-10
- **Orkestrasi multi-agen (Ghostex):** koordinator Claude Opus; thread Claude (kode, benchmark, pptx, gambar),
  Antigravity (`antigravity`, dokumen + naskah), GPT/Codex (`codex`, reviewer read-only). Tidak ada agen yang
  mereview kerjanya sendiri. Brief: `research_management/WORKPLAN.md` (WP1–WP8, 3 gerbang persetujuan).
- **Dua clone:** Windows `C:\Users\ubvip\Documents\1 okadai\doctoral` dan Linux `/home/vipkas/Documents/doctoral`,
  sinkron hanya lewat git (`github.com/avipfirdaus/doctoral`).
- **Reorganisasi repo:** file dipindah ke `data/`, `scripts/`, `figures/`, `presentations/`, `papers/`,
  `internal_review/`, `research_management/`, `_archive/`. Semua .pptx diganti nama ke pola `_vN_YYYY-MM-DD`.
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
  `presentations/generators/build_vcf_understanding_deck.js` (portabel: tema dicari di `~/.claude/skills/synced/…/pptx`, gambar dari `experiments/figures/`; setup `npm install` di folder itu; diuji 2026-11-10: 20 slide, teks & tema sama, gambar identik piksel);
  `make_vcf_annotated.py` lama → `_archive/experiments/scripts/make_vcf_annotated_v1.py` (versi aktif: `_v5`).
- **Commit `e7afcdb`** (generator portabel) dan **`f91801a`** (`.ghostex/` di-gitignore) sudah di-push; `origin/main` = `f91801a`.
- **Keputusan arsip (@avip):** `Progress_Report_1_v1_2026-10-28` dan `v2_2026-11-10` **dua-duanya dipertahankan**
  (tanggal berbeda). `Proposal_Scope_10slides_v3_2026-10-28.pptx` (tanpa notes) → `_archive/presentations/proposal/`;
  versi aktif: `Proposal_Scope_10slides_with_notes_v3_2026-10-28.pptx`.
- **Koordinator Ghostex ditunda** atas permintaan @avip. Prioritas berikutnya: memantapkan literature review
  untuk validasi novelty sebelum WP1–WP3b dijalankan.

### 2026-11-11
- **VCF yang dipakai adalah rilis v5b, bukan v5a:** `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`
  (205.612.353 B, MD5 `afdf383a32fcef939ca8a468bef23759`; `.tbi` MD5 `cc3050934aa50a2f03bf3c25c12152ec`), diunduh dari FTP resmi
  IGSR ke `data/raw/` (gitignored) di clone Linux. Diverifikasi: VCFv4.1, 2.504 sampel, GRCh37 (contig `22`). Penyebutan v5a di §3B,
  MASTER, README, skill, `WP1_vcf_maf_measure.md`, dan `vcf_jpt_filter_measure.py` belum dikoreksi (perlu persetujuan @avip).
  WP1 (pengukuran MAF, h̄_LD) sekarang tidak terblokir data.
- **Paket VCF untuk Sensei:** `data/raw/share_sensei_2026-11-11/` (VCF + `.tbi` + panel + `MD5SUMS.txt` + `README_for_Sensei.md`),
  brief `research_management/task_specs/VCF1_share_vcf_to_sensei.md`. @avip mengirim sendiri lewat Teams (3 berkas). Data publik, tanpa data klinis.

### 2026-11-12
- **Validasi novelty selesai (LR1 + LR2):**
  - LR2 Claude: `experiments/results/gap_analysis_C1_J1_v1_2026-11-10.md` (+ `_sources/`); `novelty_validation_v1_2026-11-10.md`.
  - LR1 Antigravity: `research_management/reports/slr_expansion_v1_2026-11-10.md` (21 paper; macet dua kali karena izin Write tertahan).
  - **Tidak boleh diklaim baru:** offset Z_i tanpa pembagian (Essex IEEE TIFS 2019; paten Brainlab US 11,750,364 B2); rilis 1 bit
    (Salem PoPETs 2019; Pratapa & Essex 2024); Jaccard privat atas SNP (Woods JMIR 2023 di MP-SPDZ; HE-PPJoin 2022; BEDCrypt 2026);
    jembatan decryption-to-shares (Mouchet PoPETs 2021 `Enc2Share` §4.7; Scooby/HEDS SCN 2022); benchmark MHE vs MP-SPDZ (Mouchet 2021);
    Query Budget (Raisaro JAMIA 2017; Salem 2019 DP-SVT).
  - **Koreksi:** mekanisme "inflasi 0-0" Hamming keliru (untuk vektor biner Hamming = |q|+|x_i|−2⟨q,x_i⟩); cacat sebenarnya bias ukuran |x_i|.
    C1 single-key membocorkan Z_i ke pemegang kunci, jadi C1 tidak mengklaim keunggulan privasi.
- **Revisi RQ/gap Tahun 1 (usulan; lihat juga review Codex 2026-11-15):**
  - C1: G-C1a ROC/AUC Jaccard vs Hamming/SMC/cosine pada 1000G Chr22 asli (JPT 104, EAS 504) + ClinVar k=20; G-C1b kalibrasi τ empiris;
    G-C1c Guard 1/2 sebagai syarat kebenaran + pilihan t.
  - J1: G-J1a komposisi 3-of-3 CKG → 1 skalar ⟦Z_i⟧ → Enc2Share + flooding → bit MP-SPDZ (Mode A/B), tidak ada pihak yang melihat skor;
    G-J1b benchmark hybrid vs baseline MPC dengan fungsi identik, LAN/WAN; G-J1c kebocoran di bawah LD (w_min, τ_min,
    DP-SVT, evaluasi multi-metrik; Teorema 1 hanya counting bound).
  - Risiko J1: kompatibilitas t dengan perbandingan prime-field MP-SPDZ; IND-CPA-D (Cheon ePrint 2024/127 / CCS 2024; Checri CRYPTO 2024)
    → noise flooding wajib; Step 5 diganti nama dari PCKS menjadi Enc2Share.
  - Usulan perubahan dokumen U1–U11 (LR2 §4) dan LR1 §6 belum diterapkan; Antigravity yang memperbarui MASTER/SLR.
  - Wajib baca teks penuh sebelum submit: Woods 2023, Mahdi JBHI 2019, Son IEEE Access 2025, LPSQ, NegSPQ, "RLWE Dice PPRL" (Randall?), threshold PSI.
- **Status Tahun 2–3 (belum divalidasi; LR1/LR2 hanya C1/J1):** ancaman awal C2/G4 (AMPPERE, HElix/MatcHEd, SF-Relate, Karapiperis TKDE 2015)
  dan J2/G5 (Helium CCS 2024; t-of-M kemungkinan tidak baru). Kandidat J2: G9 DP-SVT di dalam FHE→MPC, G10 kebocoran kerabat,
  G11 genotipe + HPO. Sebagian G6 (pengecekan bentuk/noise ciphertext klien) dipindah ke J1. J3-A survey paling aman (+ G12 regulasi).
- **Kandidat gap non-matematis (belum divalidasi):** hybrid HE+TEE (TEE untuk Step 6 / penegak budget), akselerator FPGA untuk depth-1 scan,
  packing sparse/per-lokus tanpa rotasi, metrik tingkat gen/berbobot/HPO, oblivious top-k. Sensei menyebut TEE dan FPGA.
  Usulan: LR3 tiga cabang (HE+TEE, FPGA/GPU low-depth BFV, packing sparse), setelah J1 disubmit kecuali @avip memutuskan lebih awal.

### 2026-11-15
- **Review Codex selesai** (`internal_review/reviews/review_LR1_LR2_novelty_v1_2026-11-15.md`, brief `research_management/task_specs/REV1_review_LR1_LR2.md`):
  positioning C1/J1 sebagian dapat dipakai. Koreksi: baseline J1 harus fungsi identik (Z_i + 1 perbandingan, dishonest majority);
  share E2S masuk MPC sebagai input rahasia (field, decoding slot, representasi bertanda didefinisikan); t dipilih per jalur perbandingan
  MP-SPDZ (≈52 bit hanya jalur statistik k+s); Guard 2 membatasi a,b (−2aw ≤ Z ≤ (b−a)w, τ direduksi gcd, penyebut dibatasi);
  angka 94,6–99,2% Teorema 1 dihapus sebagai jaminan (counting bound I ≤ B jadi lemma sekunder); Mode A diukur TPR/FPR/advantage;
  threshold PSI (Ghosh–Simkin 2019 / PKC 2023) mempersempit novelty J1; HE-PPJoin: threshold BGV, uji ambang di luar HE.
  C1: Hamming≡SMC pada L tetap (satu baseline), ablation spike-in, JPT⊂EAS (bukan kohort independen), kalibrasi τ di data terpisah,
  sebut "benchmark terkontrol dengan spike-in sintetis". U4/U7/U10/U11 diterima; U1–U3, U5, U6, U8, U9 sebagian.
  Metadata yang perlu diperbaiki (belum diubah di LR1/LR2): penulis Raisaro 2017 (LR1), entri 21 "Gamble", DOI PKC 2021 _2 (Branco–Döttling–Pu) vs _13 (Badrinarayanan et al.).
- **Sandbox Codex di Linux rusak** (`bwrap: loopback: Failed RTM_NEWADDR`): Codex butuh izin escalated per perintah; Antigravity juga
  tertahan bila izin Write tidak disetujui di Ghostex.
- **Belum selesai:**
  - Keputusan @avip: rumusan RQ/gap; penerapan U1–U11 oleh Antigravity berdasarkan review Codex; koreksi v5a → v5b; jalur perbandingan/t untuk J1; waktu LR3.
  - Jalankan WP1 (MAF pada VCF v5b) dan susun protokol data + desain ROC C1 sesuai review Codex §5.
  - Berkas belum di-commit: brief LR1/LR2/VCF1/REV1, laporan LR1, gap_analysis + _sources, novelty_validation, review Codex, CLAUDE.md §7.
  - Benchmark BFV masih SINTETIK.
- **Rencana pemrosesan data C1 (usulan, belum final):** latar 1000G chr22 v5b (REAL) + spike-in ClinVar P/LP k=20 (SYNTHETIC).
  Urutan: SNP biallelic → definisi MAF (WP1) → carrier 0/1 → pilih L lokus dengan aturan tetap tanpa label, sebelum split → Guard 1/2
  → spike-in + ablation → split kalibrasi/uji per individu & signature → ROC Jaccard/cosine/Hamming per |x_i| & ancestry
  → kalibrasi τ=a/b (penyebut dibatasi) → BFV single-key vs plaintext. Terbuka: aturan L (harus menampung lokus ClinVar),
  ketersediaan 20 SNP P/LP di chr22, ukuran kasus/split. Tiga tier JPT/EAS/ALL = uji sensitivitas definisi "langka", bukan replikasi.
- **Brief koordinator (WP1–WP8) perlu revisi** setelah review Codex: tambah WP4a (ROC + ClinVar + kalibrasi τ) di antara WP1 dan WP4;
  WP7 memakai Enc2Share + baseline fungsi identik (bukan "PCKS"). Belum direvisi.
- **WP1 dijalankan mandiri (tanpa koordinator) atas persetujuan @avip**, ditambah pengecekan deskriptif ClinVar GRCh37 chr22 P/LP
  (jumlah SNP biallelic, kecocokan posisi dengan VCF 1000G, frekuensi per tier). WP1 inti tidak butuh ClinVar.
- **Rename path** (claude_workspace→experiments, outputs→results, codex_workspace→internal_review, orchestration→research_management,
  briefs→task_specs, COORDINATOR_BRIEF→WORKPLAN, feynman→literature, MASTER_RESEARCH_PLAN_FOR_CLAUDE→MASTER_RESEARCH_PLAN). Belum di-commit.
- **WP1 selesai** (REAL, `experiments/results/wp1_maf_REAL_2026-11-15/`): maks |x_i| = 238 (< w_max 500, semua tier/filter);
  vektor kosong hanya ALL L=4096 (1–26); EAS: A1≡B, ALL: A2≡B (AF di INFO dihitung dari sampel yang sama). Usulan: JPT/EAS → A1
  EAS_AF<0.01, ALL → A2 AF<0.01 (menunggu keputusan @avip). |x_i| sangat bergantung aturan panel L. Run ALL ±46 menit (Python murni).
- **ClinVar GRCh37** (rilis 2026-11-08, MD5 cocok) di `data/raw/clinvar_GRCh37_2026-11-15/`: chr22 P/LP 7.214 record, 3.620 SNV
  (1.226 ≥2 bintang), hanya 43 ada di 1000G (pembawa JPT/EAS/ALL = 1/8/42) → panel L harus menyisakan slot untuk lokus spike-in.
  Skrip: `experiments/scripts/clinvar_chr22_availability.py`. Keputusan terbuka: signature satu gen vs multi-gen.
- **Naskah VCF Understanding v2** (`presentations/notes/Penjelasan_VCF_Understanding_1000G_v2_2026-11-15.md`): tambah alasan tiga tier
  JPT/EAS/ALL + hasil WP1, koreksi argumen Hamming (bias ukuran |x|, bukan inflasi 0-0) dan rilis v5b; v1 diarsipkan ke
  `_archive/presentations/notes/`. Deck `.pptx` (slide 16, generator baris 334/343) masih memakai argumen lama.
- **Deck VCF Understanding v2** (`presentations/vcf_understanding/VCF_Understanding_1000G_v2_2026-11-15.pptx`): slide 16 dikoreksi
  (bias ukuran |x|, contoh jarak 25 vs 50, J = 0,23); v1 diarsipkan ke `_archive/presentations/vcf_understanding/`.
- **Target IACR (permintaan Sensei; tambahan, TIDAK mengubah jalur lulus C1+J1):**
  - Tahun 1: tanpa deliverable tambahan; definisi keamanan formal + sketsa bukti ditulis rapi di J1 (dibutuhkan juga oleh review Codex F02/F07) sebagai fondasi.
  - Tahun 2 (bln 13–24): "jalur IACR" paralel/menggantikan C2. Topik paling berbentuk IACR: G6/J3-B (lattice ZK-PoK well-formedness kueri, dimajukan),
    protokol threshold set-similarity dengan bukti formal, atau akselerator FPGA (arah Sensei) → TCHES. Target: TCHES / IACR CiC (deadline per kuartal),
    ASIACRYPT 2028 / PKC 2029; ACNS 2028 sebagai batu loncatan. Tahun 3: EUROCRYPT/CRYPTO 2029 hanya bila hasil Tahun 2 kuat. Deadline [PERLU VERIFIKASI].
- **Alternatif C1 di atas ICCE-TW (dicek 2026-11-15):** IEEE EMBC 2027 (full paper 4 hlm, deadline 24 Jan 2027, notifikasi 16 Apr, Singapura 11 Jul;
  dari listing pihak ketiga, situs resmi 2027 belum ada) paling cocok dengan plan sekarang; risiko: bentrok dengan ICCE-TW (tak bisa submit ganda) dan
  bila ditolak April, cadangan tersisa sempit. ACNS 2027 cycle 2 (21 Jan, LNCS, situs resmi) terlalu berat untuk isi single-key C1. IWSEC/DBSec 2027 belum
  diumumkan dan terbit terlalu lambat untuk syarat lulus. Keputusan venue C1 ada di @avip/Sensei.
- **Metrik (disetujui @avip 2026-11-16):** Jaccard tetap utama (depth 1; cosine butuh depth 2). C1 = varian-level + spike-in S1 + ablation
  (+1 kalimat keterbatasan). J1 = tambah Jaccard tingkat gen + spike-in S2 heterogenitas alel (dikerjakan Feb–Mar 2027). HPO/bobot ditunda ke Tahun 2–3.
- **WP1 dijalankan dengan `--no-export-npy`** (mode default skrip menanam signature dan mengubah vektor). Usulan berikutnya: bangun matriks carrier
  sekali dengan numpy ke `data/processed/*.npy` (Python murni ±46 menit untuk ALL).
- **Definisi P/LP ClinVar:** istilah CLNSIG pertama ∈ {Pathogenic, Likely_pathogenic, Pathogenic/Likely_pathogenic}. Parser substring di skrip WP1
  lama terlalu longgar; jangan dipakai untuk spike-in.
- **Dokumentasi proses:** PNG 01–07 di `experiments/figures/process_log_2026-11-15/` (transkrip di `experiments/results/wp1_maf_REAL_2026-11-15/process_log/`).
- **Belum selesai:** `presentations/notes/Naskah_Presentasi_10slide_v2_2026-10-27.md` masih memakai path lama; brief sesi Ghostex yang sedang tidur
  masih merujuk path lama.
- **Hasil ClinVar dipisah dari WP1 (2026-11-16):** `clinvar_chr22_PLP_REAL.{md,csv}` + transkrip 02–04 dipindah ke
  `experiments/results/clinvar_chr22_REAL_2026-11-15/` (bahan WP4a, bukan WP1). Folder WP1 kini hanya berisi pengukuran MAF (transkrip 01, 05–07).

### 2026-11-18
- **Koreksi WP1:** vektor kosong di ALL ada di L=4096 (0–26) DAN L=8192 (0–2), bukan hanya L=4096 (1–26);
  JPT/EAS tetap tanpa vektor kosong. Usulan: buang rekam kosong dari indeks ALL (Guard 1).
- **Deck PR2 v1** (`presentations/progress_report/Progress_Report_2_v1_2026-11-18.pptx`, 12 slide, REAL WP1;
  generator `presentations/generators/build_progress_report_2_wp1.js`, naskah `presentations/notes/Naskah_Progress_Report_2_v1_2026-11-18.md`).
  Grafik berupa chart pptx native (matplotlib tidak terpasang). Brief: `research_management/task_specs/PR2_progress_report_wp1.md`.
- **Urutan evaluasi:** WP1 → aturan panel L + spike-in → WP4a similarity PLAINTEXT (ROC/AUPRC, kalibrasi τ) → WP4 BFV
  (harus identik dengan plaintext). Jaccard tingkat gen diusulkan jadi pembanding wajib di C1 (belum diputuskan).
- **Catatan baru:** `literature/notes/catatan_metode_similarity_klinis_v1_2026-11-18.md` (dipindah dari `docs/2026-11-18/`)
  dan `experiments/figures/matchmaking_flow_v1_2026-11-18.png`. Nama alat/paper klinis (MME, Exomiser, Phenomizer, LIRICAL) [PERLU VERIFIKASI].

### 2026-11-24
- **Koordinator riset dibuat** (atas permintaan @avip): sesi Ghostex `S0h:P55ww:G734p` "Koordinator Riset PhD" (Opus, effort high).
  Playbook hidup: `research_management/COORDINATOR_PLAYBOOK.md` — dibaca setelah playbook Ghostex dan menang bila berbeda;
  CLAUDE.md tetap di atasnya, perintah @avip di atas keduanya. Teks overrides Ghostex: `research_management/COORDINATOR_OVERRIDES.md`
  (berlaku hanya untuk proyek doctoral). Koordinator tidak commit/push tanpa izin @avip; Gemini dan Claude cloud = cadangan, perlu izin
  sebelum dipakai. Tugas awal: pasang overrides, standing instructions, link sesi deck PR2, sinkron STATUS.md, gerbang G-a..G-i di board,
  satu thread Codex mereview playbook. Tahap 0 dst. menunggu jawaban gerbang dan kata "mulai" dari @avip.
- **Setup koordinator selesai:** standing instructions terpasang; sesi deck PR2 `G288w` di-link sebagai thread; STATUS.md disinkronkan;
  gerbang di board. Overrides Ghostex **hanya bisa dipasang @avip lewat UI** (CLI `--set-overrides` ditolak dari sesi mana pun, termasuk koordinator).
- **Review Codex REV2** (`internal_review/reviews/review_coordinator_playbook_v1_2026-11-24.md`, brief `research_management/task_specs/REV2_review_coordinator_playbook.md`)
  diterima seluruhnya → **playbook v2**. Aturan baru: thread di-resolve hanya setelah commit yang disetujui @avip (tanpa izin: tetap terbuka, On hold);
  koordinator dan thread Claude lain **bukan** reviewer independen hasil Claude (QA teknis ≠ review); jawaban gerbang ≠ kata "mulai";
  spike-in di latar REAL tetap berlabel SYNTHETIC. Overrides v2 ditulis di `COORDINATOR_OVERRIDES.md` (perlu dipasang ulang lewat UI).
- **Pengecualian §5D (G-r, disetujui @avip):** `research_management/COORDINATOR_PLAYBOOK.md` dan `research_management/STATUS.md` bernama tetap tanpa `_vN`;
  riwayat lewat git + changelog playbook §11.
- **Gerbang baru G-j..G-r** (playbook §7): G-j setujui draf C1 + submit; G-k jalur perbandingan MP-SPDZ/field/t (J1); G-l ukuran kasus + split;
  G-m cek lokus P/LP layak (43 total ≠ 20 per gen); G-n RQ/gap + U1–U11; G-o LR3/IACR; G-p revisi WORKPLAN + brief; G-q overrides (v1 terpasang); G-r ya.
- **Review deck PR2 v2 oleh Codex (REV3)** dimulai: brief `research_management/task_specs/REV3_review_PR2_deck.md`, keluaran `internal_review/reviews/review_PR2_deck_v1_2026-11-24.md`.
- **Belum selesai:** playbook v2 perlu direview Codex (setelah REV3); pasang ulang overrides v2; gerbang G-a..G-i, G-l..G-p; commit (G-i).
- **Reviewer independen diganti (Q11 @avip):** sejak 2026-11-24 Antigravity (`--model gemini-4-neon-xhigh`, thread review terpisah dari thread
  penulisan) menggantikan GPT/Codex sebagai reviewer hasil Claude; naskah/dokumen Antigravity direview thread Claude Opus baru. §5C/§6.4 dibaca
  dengan penggantian ini. Playbook koordinator v3. Thread Codex lama hanya menyelesaikan tugas yang sudah berjalan.
- **Uji MAF REAL** (`experiments/results/maf_validation_REAL_2026-11-24/` + addendum v2): INFO/AC = hitung ulang pada 1.055.454/1.055.454 SNP →
  EAS_AF/AF konsisten dengan sampel 1000G yang sama (bukan referensi independen); EAS A1 ≡ B, ALL A2 ≡ B per lokus; JPT A1 ∩ B = 44.445;
  panel JPT A1 L=8192: 69,8% singleton (salinan alel). Filter ditulis dilipat `min(f,1−f)<0,01`, lokus polimorfik di tier; carrier = alel minor
  (bila REF minor: 0/0, 0/1 → 1; 1/1 → 0). Run numpy 2:19; "±46 menit" WP1 hanya estimasi (tidak tercatat di log).
- **Cek MAF eksternal gnomAD v2.1.1** (`experiments/results/maf_external_reference_REAL_2026-11-24/` + addendum v1; data `data/raw/gnomad_v2.1.1_2026-11-24/`):
  Pearson 0,9925 pada lokus cocok = konsistensi, bukan uji bias; gnomAD EAS ±780 genom; lokus tidak ditemukan ≠ AF 0; selisih |x_i| antar panel
  tidak kausal (JPT E2 L=8192 maks 422). Kode belum memvalidasi CHROM/build (Q13 terbuka). CC0 dan overlap sampel 1000G [PERLU VERIFIKASI].
  **G-a = rekomendasi sementara** (JPT/EAS → A1, ALL → A2, chr22), gnomAD = analisis sensitivitas. Subkeputusan 1a (Q14): lokus tanpa frekuensi
  eksternal usable → usulan tetap di baseline berlabel `external_unknown`.
- **jMorp 54KJPN tidak diunduh** (Q8 terbuka): tanpa DTA; mengunduh = menerima Conditions of Use (larangan identifikasi/kontak donor, izin untuk
  komersial, notifikasi `dist@megabank.tohoku.ac.jp` bila data olahan diberikan ke pihak ketiga, sitasi doi:10.1093/nar/gkad978); 45 GB (GRCh37, seluruh autosom).
- **Deck PR2 v5** (`presentations/progress_report/Progress_Report_2_v5_2026-11-24.pptx`, 26 slide, sha256 `84940f434499…`; naskah + Penjelasan v5;
  v1–v4 di `_archive/`): melewati review REV3–REV5 (Codex) dan REV6 (Antigravity: siap dipresentasikan). Query Budget B hanya membatasi jumlah jawaban;
  metadata/indeks Mode B ancaman terpisah.
- **Investigasi bwrap** (`research_management/reports/codex_bwrap_loopback_investigation_v1_2026-11-24.md`): penyebab = AppArmor userns restriction
  Ubuntu 24.04 tanpa profil untuk `/usr/bin/bwrap`; Opsi A (profil AppArmor bwrap, sudo) direkomendasikan, belum dijalankan.
- **Belum selesai:** Q8 jMorp, Q10 parser, Q13 skrip gnomAD v2, Q14 `external_unknown`; gerbang G-a..G-p; commit seluruh berkas 2026-11-24.

### 2026-11-25
- **OFHE1 v2 (SYNTHETIC, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`):** OpenFHE 1.6.1 tidak punya
  `EvalRotateRows`; penjumlahan slot memakai `EvalRotate(+2^k, k = 0..11)` + `EvalAutomorphism(16383)` untuk L = 8192.
  Slot 1..n−1 dari ⟦Z_i⟧ memuat (a+b)⟨q,x_i⟩; masking ×e₀ gagal pada t = 1032193, depth 1, log2 q = 120.
- **Audit sitasi WP3** (`internal_review/reviews/citation_audit_v1_2026-11-25.md`): DOI Sav 2022 dikoreksi ke *Patterns*
  (10.1016/j.patter.2022.100487); daftar penulis FAMHE/Geva dikoreksi; anchor tambahan §4 #10 ditambahkan.
- **Q25/LIT1 PRISM** (`literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md`): PRISM tidak melakukan spike-in ClinVar;
  kode publik commit `f67470a` = kunci aditif N-of-N, keluaran plaintext; deskripsi ADD-IN de novo vs resesif/dominan.
- **VCF = v5b** dikoreksi di §3B. Carrier = alel minor pada tier.
- **SYNC2/SYNC3:** dokumen kanonik (MASTER, SLR, Roadmap, MODUL, README) disinkronkan oleh Antigravity dan direview Claude (REV10).

### 2026-11-27
- **Fokus ulang ke security (Q26–Q28):** atas masukan asisten Sensei, genomic similarity search = objek; kontribusi dominan =
  security (model ancaman, bukti, serangan, pertahanan, biaya keamanan). Usulan mencakup 3 tahun.
- **Definisi published (Q29):** = muncul di IEEE Xplore / Springer LNCS / Scopus, bukan saat presentasi.
- **Target waktu:** C1 disubmit dan sebisa mungkin diterima di semester 1 (notifikasi ≤ akhir Mar 2027); J1 di semester 2
  (submit ≤ 31 Mar, maks 15 Apr 2027). IEEE Access hanya Accept/Reject dan resubmit hanya sekali. **[USULAN v6, belum direview independen]** DP-SVT dipindah ke J2.
- **Q30 (C1):** C1 = desain sistem + komparasi (BFV depth 1 vs HE aditif Paillier/OU), tanpa MP-SPDZ; serangan probe 1 bit
  hanya motivasi. Kebijakan kueri: |q| dihitung ulang server, w_min ≤ |q| ≤ w_max, τ_min (a·w_min > b), Query Budget B,
  asumsi autentikasi/anti-sybil.
- **T2/WP10 (SYNTHETIC, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/` + addendum, REV13):**
  - Cek biner γ = Σ_j (r_j q_j)(q_j − m_j) dengan urutan (r⊙q)⊙(q−m) = 20/20; urutan literal 0–1/20 pada t = 1032193, depth 1, log2 q = 120.
  - k = 3 cek untuk ≤ 2^−40 (k = 2 hanya 2^−39,95); Fiat–Shamir k = 8 (t = 65537) / k = 7 (t = 1032193).
  - τ_min > 1/w_min ketat (w_min ≥ 2) hanya memblokir kueri dengan irisan c ≤ 1; tidak menahan group testing c ≥ 2 atau padding positif.
  - r_min = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1, layak bila v ≥ τ·w_min.
- **Tata letak C1:** siaran offline ⟦|x_i|⟧ sebagai default (rotasi per pasien menambah ±67–69% waktu evaluasi);
  `both_rows = (L == 8192)` seragam untuk ketiga suku Z, dengan −a|q| sebagai kontrol negatif; "tanpa masking" hanya untuk C1
  (J1 tetap wajib masking sebelum Enc2Share); benchmark WP4 wajib `OMP_NUM_THREADS=1`.
- **T0/WP9 (`literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`, REV14 + REV14b): JANGAN klaim baru:**
  - Cek biner acak tanpa ZK di BFV (EdalatNejad et al., PoPETs 2023, doi:10.56553/popets-2023-0091, §6.3/Alg. 4).
  - Server menghitung ulang |q| (Shimizu et al., BMC Bioinformatics 2015, doi:10.1186/1471-2105-16-S18-S6, Alg. 1 5b; EdalatNejad Alg. 5).
  - Offset Tversky/Jaccard tanpa pembagian (Shimizu Def. 1).
  - Serangan probe setelah kueri "hit" (Shimizu Thm S1; Pagnin 2014) dan probe berpadding (Edge & Coop 2020; Ney).
  - Kueri dan DB sama-sama terenkripsi HE di cloud (SQUiD 2024 Fig. 4D; Kim & Lauter 2015). Non-HE: Zhu 2022 (Bloom), Gong 2025 (SSE).
  - Perbandingan BFV vs HE aditif (EdalatNejad Fig. 8; Titus 2018 — parameter SEAL tidak dilaporkan).
  - Trade-off privasi–utilitas (Venkatesaramani 2023; Shimizu Fig. 3).
  - DOI di atas dicek Crossref oleh koordinator dan REV14; belum masuk §4 (perlu persetujuan terpisah).
- **Pratapa & Essex 2024:** RS membangkitkan kunci dan mengenkripsi DB offline, pengguna yang menghitung, RS mendapat bit;
  Tabel 5 membatasi rentang nilai fungsi (bukan jumlah lokus); untuk Jaccard yang menentukan ≈ (a+b)·w_max.
- **[USULAN v6, belum direview independen]** **Baseline WP4b:** Paillier 3072-bit dengan klinisi memegang kunci (pola Shimizu/Titus/Ruan). Di C1 BFV, kerahasiaan q terhadap
  RS bergantung pada non-kolusi cloud–RS, dan **[USULAN v6, belum direview independen]** RS pemegang kunci belajar c_i = ⟨q,x_i⟩ untuk semua i [ANALISIS, belum diuji].
- **ICCE-TW 2023–2026:** konferensi Juli; DOI Crossref dibuat 43–101 hari sesudahnya; perkiraan 2027 ≈ 15 Jul – 11 Sep
  (proksi, bukan tanggal Xplore).
- **Usulan aktif:** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md` (v1–v5 di `_archive/`).
  Gerbang baru G-s..G-z; G-z = posisi kebaruan C1 (opsi 1/2/3) dan apakah WP4b dikerjakan untuk C1.
- **Pemetaan WP:** T0 → WP9, T1 → WP1b, T2 → WP10, T3 → WP4a, T4 → WP4, T4b → WP4b, T5 → WP5/6, WP-SEC1 → WP7a.
- **Koreksi:** PMC5558784 di `research_management/reports/slr_expansion_v2_2026-11-25.md` baris 41 salah (bukan Wan 2017);
  diperbaiki di revisi SLR berikutnya.
- **Belum selesai:** keputusan G-z / jalur C1 / G-a, G-b, G-d; izin pustaka Paillier; revisi kanonik §3C (klinisi tidak lagi
  mengirim ⟦|q|⟧) menunggu G-x; tanggal batas hitung lulus dari Sensei; commit semua berkas 2026-11-25 dan 2026-11-27.

### 2026-12-01
- **Keputusan form Q31–Q37:** G-z = opsi 1 (studi sistem/empiris sempit); G-t ditunda sampai tanggal batas dari Sensei; G-a/G-b/G-d disetujui
  (MAF terlipat min(AF, 1−AF) < 0,01, carrier = alel minor, laporkan rekam kosong ALL yang dibuang); WP1b dimulai, spike-in multi-gen hanya pilot
  sampai G-c/G-l/G-m; Paillier hanya uji kelayakan kecil di venv terisolasi (WP4b penuh menunggu G-z + review skema randomisasi).
- **Koreksi butir [USULAN v6] (setelah REV16/REV16b, `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`, `…_v7_recheck_v1_…`):**
  - Randomisasi keluaran ρZ_i + s dicabut (klinisi jahat memecahnya dalam 1 kueri dengan bobot superincreasing).
  - WP4b = WP4b-A: batas bawah biaya ⟦Z_i⟧ dengan kunci di klinisi; wajib re-randomisasi r^N per rekam (tanpa itu supp(x_i) bocor 100% bila r_j terstruktur).
  - Kebocoran C1 single-key ke RS pemegang kunci: c_i dari slot 0, |q| = max_i(−Z_i/a − |x_i|), sebagian besar q via zero-row peeling
    (EAS ≈53–62%, ALL 1 RS ≈97,5–100%; SYNTHETIC, hitungan reviewer). Klaim security C1 wajib menyebut ini; ditutup di J1.
  - DP-SVT ke J2 tetap. Usulan aktif: `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (v6 di `_archive/`).
- **WP1b (REAL, REV17 TERIMA, `experiments/results/wp1b_carrier_REAL_2026-12-01/`):** median |x_i| JPT 61/125, EAS 15/31, ALL 6/12 (L = 4096/8192);
  rekam kosong ALL 26 (L = 4096) dan 1 (L = 8192). Panel salt `WP1b-panel-v1`, R = 64 slot cadangan, `drop_any_shared`. G-m: 43 lokus ClinVar
  P/LP ada di 1000G, di 21 gen, maks 5 per gen (satu gen + lokus 1000G saja tidak mungkin). **Aturan WP4/C1:** mask cek biner m_j = 0 untuk slot
  cadangan UNUSED di dalam [0, L) dan j ≥ L (REV17 M1). Pilot spike-in terlalu mudah (AUC norma |x_i| saja ≈ 0,97) → WP4a pakai desain realistis
  (usulan REV17: hibrida satu gen PLA2G6 k = 4 / ARSA k = 5, heterogenitas alel).
- **PAIL1 (SYNTHETIC, REV18 TERIMA, `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/`):** Paillier 3072-bit (phe 1.5.0) 240/240 benar;
  enkripsi kueri 104,65 s (L = 4096) / 208,07 s (L = 8192); per rekam 26–30 ms (re-randomisasi ±25,5 ms); 768 B/rekam. Batas bawah langkah protokol,
  bukan implementasi teroptimasi; klinisi melihat Z_i; belum sebanding dengan BFV. WP4b final: mesin kosong, pisahkan r^N online vs offline.
- **Shimizu 2015 ditambahkan ke §4 #10.** Jangan klaim baru: offset Z_i, rilis tanda saja, hitung ulang |q|, "pertama untuk SNP" (Shimizu menyebut
  SNP sebagai arah lanjut). Shimizu tidak punya Guard 1 (0/0 → cocok palsu). Shimizu vs C1 = trade-off dua arah.
- **Aturan Stage 2/J1 (v7 §3a/§3c, REV19 M1):** koin r cek biner dari koin publik komite RS (bukan cloud); masking R_t per RS di dalam Enc2Share;
  MPC dishonest-majority; Mode B membuka indeks i; n = 16384 [PERLU VERIFIKASI].
- **Berkas:** deck PR3 `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` (+ generator, naskah, panduan Penjelasan; REV19 TERIMA
  DENGAN REVISI, tambalan diterapkan, belum dicek ulang); paper review `literature/notes/paper_review_{PRISM_Akkaya2025,Shimizu2015}_v2_2026-12-01.md`
  (REV20, tambalan diterapkan). Rapat Sensei dipindah ke 2026-12-02 12.00 JST.
- **Info venue (belum dipakai):** COMPSAC 2027 Tokyo 13–16 Jul, short paper 6 hlm, tenggat 31 Jan 2027, IEEE Xplore.
- **Belum selesai:** G-c/G-l/G-m (desain spike-in); tiga pertanyaan WP1b (R = 64, `drop_any_shared`, Guard 1 di kolom latar); |q| di WP4b dikirim
  klinisi atau dijumlah RS; tanggapan Sensei; B35 (profil AppArmor bwrap); PMC5558784 di slr_expansion_v2; lit2 v2 masih merujuk v5; revisi §3C menunggu G-x.

### 2026-12-02
- **Bahan rapat Sensei (12.00 JST):** `presentations/paper_review/` berisi 3 deck — formal `Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx`
  (REV21 TERIMA DENGAN REVISI, tambalan diterapkan, belum dicek ulang), bahasa bayi `Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v1_2026-12-02.pptx`
  (31 slide), dan `Paper_Review_PRISM_v2_2026-12-02.pptx` (20 slide, hanya PRISM). Generator di `presentations/generators/build_paper_review_*.js`;
  naskah + Penjelasan di `presentations/notes/`. Gambar `figures/PhD_Research_Positioning_Shimizu_PRISM_v1_2026-12-02.{png,svg}` dan
  `figures/Two_Layer_Security_Architecture_v1_2026-12-02.{png,svg}` (generator `scripts/figures/generate_positioning_architecture_v1.py`).
- **Aturan deck untuk Sensei:** tanpa pembahasan venue; ditulis dari sudut pandang @avip (slide, notes, metadata tanpa nama alat/agen, nomor REV,
  C1/J1; author = avip). Deck PRISM v2 tidak memuat kata "bayi" maupun "bahasa sederhana".
- **Kalimat baku:** riset = mencari "pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit".
  Posisi terhadap PRISM: domain sama (penyakit langka) dan alat sama; PRISM menyaring varian, @avip mencari pasien; kontribusi = model ancaman,
  bukti, evaluasi serangan–pertahanan, bukan primitif baru.
- **LIT3 pencarian kasus sama** (`literature/notes/same_case_search_v1_2026-12-02.md`, 24 paper baru; belum direview independen): PatDiscover 2025,
  Jagadeesh 2019, Akgün 2020 ditambahkan ke §4 #10. **Jangan klaim "pertama"** untuk: penemuan pasien serupa lintas institusi dengan FHE, uji ambang
  BFV OpenFHE untuk pencocokan pasien, cohort discovery penyakit langka yang privat, MPC lintas situs untuk penyakit langka. Yang belum ditemukan hanya
  kombinasinya (tulis "belum ditemukan", bukan "pertama"). PatDiscover dan Jagadeesh 2019 wajib dikutip di related work C1 dan J1.
- **Belum selesai:** review independen kedua gambar, deck bahasa bayi, deck PRISM v2, cek ulang tambalan REV21, review LIT3; baca teks penuh Zhao dkk. 2019
  dan PatDiscover §5.4; pencarian sumber Jepang (IRUD/MGeND); form Q38 setelah rapat Sensei (G-c/G-l/G-m spike-in PLA2G6 k = 4 / ARSA k = 5,
  pertanyaan WP1b, |q| di WP4b).

### 2026-12-04
- **Keputusan form Q38/Q39:** abaikan tanggal batas lulus dan venue untuk sekarang; target = **draf C1 siap submit 29 Jan 2027**
  (G-t/G-f tidak memblokir). G-c: spike-in satu gen **PLA2G6 k = 4** (heterogenitas alel, usulan REV17).
- **Deck + gambar v2** (REV22 → tambalan PATCH22 → REV22b TERIMA untuk keempatnya): `figures/PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.{png,svg}`,
  `figures/Two_Layer_Security_Architecture_v2_2026-12-04.{png,svg}` (generator `scripts/figures/generate_positioning_architecture_v2.py`);
  `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v2_2026-12-04.pptx` (31 slide), `Paper_Review_PRISM_v3_2026-12-04.pptx` (20),
  `Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx` (22); naskah + Penjelasan v2; metadata disapu `presentations/generators/scrub_embedded_metadata.js`. v1 diarsipkan.
- **LIT3 v2** (`literature/notes/same_case_search_v2_2026-12-04.md`; REV23 → REV23b TERIMA): MedCo 2019 dan Zhou 2026 masuk §4 #10. J1 tetap layak
  hanya bila memuat semua pilar security + WAN (bahan G-n untuk Sensei). Catatan REV23b untuk naskah (tanpa LIT3 v3):
  - N1: pembeda terhadap Zhou 2026 = fungsi ambang 1 bit per pasien (N+1+k konversi BFV eksak, masking R_t) + pilar security formal + kebocoran kueri berulang + LAN/WAN.
  - N2: EdalatNejad dkk. 2023 (PoPETs, doi:10.56553/popets-2023-0091) **wajib dikutip di C1**.
  - N3: kontras Mode B vs MedCo F2 — kebocoran ke penanya sama (indeks/pseudonim cocok); kebocoran ke cloud/SPU dan model kolusi berbeda (J1 lebih kuat).
  - N4: koreksi editorial (penunjuk AnoniMME §2b/§2e; kualifikasi "controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors"; Nakagawa 2022 = 2PC (2,2)-SS + trusted initializer).

### 2026-12-06
- **Keputusan form Q40–Q45:** R = 64 slot cadangan (**wajib di WP4: masker cek biner m_j = 0 pada semua slot cadangan tak terpakai**, REV17 M1);
  `drop_any_shared` dipertahankan; Guard 1 dihitung pada kolom latar saja; G-l = 20 kasus per tier, split kalibrasi/uji 50/50, **multi-seed (≥ 10 seed)**,
  tanpa kebocoran sampel uji JPT ke kalibrasi EAS (JPT ⊂ EAS); G-e = Jaccard tingkat gen tetap di J1 (bukan C1); **"mulai" WP4a**.
- **WP4a v2 (SYNTHETIC spike-in di latar REAL; REV24 TERIMA DENGAN REVISI → PATCH24 → REV24b TERIMA):**
  `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`, skrip `experiments/scripts/wp4a_plaintext_similarity_v2.py`
  (v1 di `_archive/`), bahan WP4 `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (`manifest_SYNTHETIC.json`: SHA-256, m_j atas n = 8192,
  daftar (a, b) usulan). Desain utama PLA2G6 M = 4, m = 2, p = 1,0; 20 seed. AUC Jaccard uji JPT 0,68–0,75, EAS 0,86–0,88, ALL 0,89–0,90;
  norma saja 0,55–0,64; Hamming ≈ 0,47–0,50 (bias ukuran). Plafon TPR ≈ 0,83 (1/6 pasangan kasus tanpa lokus bersama → argumen Jaccard tingkat gen di J1).
  I(Z ≥ 0) vs J ≥ a/b: 0 mismatch / 225.456.048 evaluasi (175 τ). t = 65537 membatasi τ ≥ 1/66 (w = 500) dan menurunkan TPR JPT → WP4 pakai t = 1032193.
- **Q46:** objektif kalibrasi τ utama C1 = **Youden**, F1 dilaporkan juga. τ dilaporkan sebagai median [IQR] + rentang (tidak stabil antar seed).
- **Q47:** konflik τ terkalibrasi vs kebijakan a·w_min > b (75–100% rekam REAL ditolak) ditulis di C1 sebagai **trade-off privasi–utilitas**;
  a·w_min > b = mode ketat opsional, bukan klaim bersamaan dengan τ WP4a.
- **G-n:** posisi J1 dibahas ulang dengan Sensei (ringkasan 1 halaman: J1 layak hanya dengan bukti simulasi, σ_flood untuk Q = B(N+1+k),
  kebijakan kueri di MPC, benchmark WAN).
- **Catatan WP4 dari REV24b:** tambah kontrol (33, 98) untuk t = 65537; uji wrap-around butuh vektor tepi sintetis |q| = |x_i| = 500;
  docstring skrip v2 masih menyebut "F1 (primary)".
- **Belum selesai:** daftar (a, b) WP4 dikunci (Q49) + "mulai" WP4; ringkasan G-n untuk Sensei; teks penuh Zhao 2019; Shen 2026; B35 bwrap; PMC5558784; revisi §3C menunggu G-x.
- **WP4 v4 (SYNTHETIC spike-in di latar REAL; REV26 TERIMA DENGAN REVISI → PATCH26 → REV26b TERIMA):**
  skrip `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py`, hasil `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/`
  (`…_v4_*` dan `…_v4_strict_*`, data mentah `_raw_*.csv.gz`; v1/v3 di `_archive/`).
  - 0 mismatch pada 292.440 evaluasi pasangan × τ; enkripsi kueri/DB 4,55 ms (pustaka saja); cek biner k = 3 ±77 ms;
    eval per pasangan 22,6 ms (L = 4096) / 23,9 ms (L = 8192); headroom 516/1547 9–10 bit; kueri terenkripsi |q| = 0 dan |q| = 501 ditolak.
  - Mode ketat a·w_min > b (`--w-min auto`): hampir semua kueri EAS/ALL ditolak pada τ Youden (TPR yang dirilis 0–0,07) → hanya opsi (Q47).
  - Kondisi ukur: swap penuh, governor powersave; angka latensi final diukur ulang di mesin idle.
  - Alat baru: `experiments/scripts/terminal_capture_v2.py`, `experiments/scripts/wp4_raw_data_verify_v2.py`.
- **WP4b-A Paillier (SYNTHETIC spike-in di latar REAL; REV28 TERIMA DENGAN REVISI → PATCH28 → REV28b TERIMA):** laporan
  `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_*` (v1 di `_archive/`), skrip run `experiments/scripts/wp4b_paillier_final.py`
  (kanonik), verifier `experiments/scripts/wp4b_paillier_raw_verify_v2.py`.
  - Paillier 3072-bit, kunci di klinisi; ⟦|q|⟧ dijumlah RS; r^N per rekam wajib (tanpa r^N supp(x_i) pulih 20/20).
  - 0 selisih pada 264.880 evaluasi; 292.440/292.440 baris BFV v4 cocok.
  - Per kueri: r^N offline **sekali pakai** 104/208 s (klinisi, L = 4096/8192); RS online 0,13–1,12 ms/rekam; dekripsi Z 7,2 ms/rekam; kueri 3/6 MiB vs BFV 257 KiB.
  - Kutip `N × mean` (bukan median) dengan satu basis per baris, selalu bersama dekripsi, prakomputasi sekali pakai, dan batas privasi (klinisi melihat Z_i,
    tanpa cek biner). Batas bawah langkah protokol; run BFV v4 dan Paillier terpisah dengan kondisi mesin berbeda.
- **LEAK1 v2 (kebocoran C1 ke RS pemegang kunci; latar REAL + spike-in SYNTHETIC; REV27 TERIMA DENGAN REVISI → PATCH27 → REV27b TERIMA):** skrip
  `experiments/scripts/leak1_c1_keyholder_leakage_v2.py`, `leak1_integrity_check_v2.py`; hasil `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_*` (v1 di `_archive/`).
  - `scipy.optimize.milp` (HiGHS, scipy 1.11.4) wajib `presolve=False` (presolve memberi klaim palsu dan infeasible palsu).
  - Lokus d = 0 tidak pernah dihitung terbukti 1; angka utama C1 = DB 1 RS dari 3 dan split uji WP4; DB penuh hanya batas atas.
  - Aman dikutip: c_i dan |q| bocor 100% (1.500/1.500); alel q_j = 1 terbukti di DB 1 RS: JPT 0%, EAS 0–1,4%, ALL 57,5–76,7%. Inferensi LD belum diukur, jadi angka ini
    batas bawah. Bukan klaim serangan baru; ditulis sebagai keterbatasan C1 yang ditutup di J1.
  - Angka SYNTHETIC reviewer lama (EAS 53–62%) tidak boleh dikutip sebagai hasil 1000G.
- **Keputusan form Q50–Q53 (WP5, draf C1):** naskah kerja C1 = **naskah induk 6 halaman** (versi 2 halaman diturunkan bila venue akhirnya ICCE-TW;
  tidak boleh submit ganda); venue final menunggu Sensei; latensi BFV + Paillier diukur ulang dalam satu sesi di mesin sepi (tanpa beban paralel/swap,
  governor tidak wajib diubah) **tanpa memblokir WP5a/WP5b**, lalu generator dijalankan ulang; WP5a dimulai. F3/T3 memakai satu basis **N × mean**.
  Rencana: `research_management/reports/C1_WP5_plan_v1_2026-12-06.md`; brief `research_management/task_specs/WP5a_C1_figures_tables.md`.
  Izin memasang `matplotlib` di venv terisolasi `~/.venvs/doctoral-figures`.
- **CFP COMPSAC 2027 (dicek di `ieeecompsac.computer.org/2027/`, 2026-12-06):** Tokyo 13–16 Jul 2027; full paper due 31 Jan 2027 (tenggat short paper
  tidak disebut terpisah); notifikasi **7 Apr 2027** (melewati target notifikasi ≤ akhir Mar); camera-ready 1 Jun; full 10 hlm, **short 6 hlm**
  (termasuk gambar & referensi), letter; simposium **SEPT** (Security, Privacy & Trust in Computing) ada; review **double-blind**; submit ganda dilarang;
  konten buatan AI wajib diungkap di acknowledgments; IEEE Xplore hanya tersirat (teks open access).

### 2026-12-07
- **WP5a v2 (REV29 TERIMA DENGAN REVISI → PATCH29 → REV29b TERIMA):** generator `scripts/figures/generate_c1_tables_v2.py` (stdlib) dan
  `scripts/figures/generate_c1_figures_v2.py` (venv `doctoral-figures`, SVG tulisan tangan + cairosvg; matplotlib diizinkan tetapi tidak dipakai);
  keluaran `figures/C1_*_v2_2026-12-07.{svg,pdf,png}` (F1 arsitektur/model ancaman, F2 AUC + titik Youden, F3 biaya per kueri vs N, F4 kebocoran pemegang kunci)
  dan `experiments/results/c1_tables_v2_2026-12-07/` (T1–T4 `.tex`/`.md`, JSON angka dengan sumber per sel, keterangan); v1 di `_archive/`.
  - Satu basis biaya **N × mean** di T3/F3. F2 = AUC per seed + titik Youden (WP4a tidak menyimpan titik ROC per ambang).
  - Notasi: modulus Paillier = **n_P** (N = jumlah rekam).
  - Gambar naskah tanpa Author di metadata (double-blind); tanggal PDF dikunci lewat metadata (cairo mengabaikan `SOURCE_DATE_EPOCH`).
  - CSV timing BFV wajib sama dengan JSON-nya (kecuali `--bfv-timing-other-run`); kalimat kondisi mesin dibaca dari JSON input.
  - `.tex` belum pernah dikompilasi (tidak ada TeX di mesin Linux); butuh `booktabs`, `amssymb`, `stmaryrd`.
- **WP5c ukur ulang latensi idle (REV30 TERIMA, `internal_review/reviews/review_WP5c_idle_remeasure_v1_2026-12-07.md`):** BFV v4 dan Paillier diukur ulang
  dalam satu sesi (01.11–05.11 JST, 7 Des) dengan skrip kanonik tanpa perubahan logika; hasil `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/`,
  `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/`, laporan `experiments/results/wp5c_idle_remeasure_2026-12-07/`.
  - Kondisi: tanpa swapping aktif, RAM tersedia ≥ 19,6 GiB, governor powersave, swap lama 1,36 GiB menganggur (desktop bersama; tulis apa adanya di naskah).
  - Selisih dengan run 6 Des: median 0,35%, semua operasi utama dalam ±1%; mismatch 0 (kedua verifier PASS).
  - **Angka final C1** dari `experiments/results/c1_tables_v3_2026-12-07/` dan `figures/C1_*_v3_2026-12-07.*` (generator `scripts/figures/generate_c1_{tables,figures}_v3.py`);
    contoh ALL L = 8192: BFV online 59,78 s; Paillier total 291,5 s. v2 di `_archive/`.
  - Kriteria idle: tanpa swapping aktif (si/so ≈ 0), swap tidak penuh, MemAvailable ≥ 8 GiB, tanpa major page fault, CPU/wall ≥ 99%.
  - Teks naskah/tabel bebas kode internal (WP/REV/PATCH/LEAK1/C1); dicek oleh generator v3.
  - Temuan minor REV30 (m1–m5, "Paillier (T3)" → "Table 3", docstring v3 masih menyebut `_v2`) digabung ke revisi setelah WP6.
- **WP6 mock review naskah C1 v2** (`internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md`): weak reject / revisi teks mayor (M1–M8).
  Singkatan pemegang kunci BFV = **KH** (*key-holder hospital*), bukan "RS"; di sisi Paillier pemegang rekam ditulis "hospital".
- **WP6a baseline "berbagi ≥ 1 varian langka" (c_i ≥ 1)** (SYNTHETIC spike-in di latar REAL; REV31 TERIMA,
  `experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/`, skrip `experiments/scripts/wp6a_shared_variant_baseline_v1.py`):
  pada EAS/ALL hampir setara Jaccard pada τ Youden (ketidaksesuaian pasangan uji 0,8–1,9%, |ΔAUC| ≤ 0,010, semua ketidaksesuaian c ≥ 1 dengan Z < 0);
  JPT 14,5–28%. Wajib dibahas jujur di Discussion C1 (review WP6c Mayor A: aturan c_i ≥ k* terkalibrasi memberi titik operasi yang sama).
- **Generator C1 v4** (`scripts/figures/generate_c1_{tables,figures}_v4.py`, keluaran `experiments/results/c1_tables_v4_2026-12-07/`, `figures/C1_*_v4_2026-12-07.*`):
  KH/"hospital", `Table~\ref`, vektor tebal, headroom dari run idle di JSON (edge 8–12 bit, spike-in 13–16 bit), kolom c ≥ 1 di T2,
  uji tamper v2 keluar 1 bila gagal. v3 diarsipkan setelah REV31 TERIMA.

### 2026-12-12
- **Antigravity kehabisan kuota sampai ±13 Des (Q64).** Penulis tambalan naskah diganti thread Claude; reviewer sementara = Copilot
  (Codex tertahan layar "Update Codex?", Gemini CLI tidak berjalan). Kembali ke Antigravity (Q11) setelah kuota pulih.
- **LEAK2 (SYNTHETIC spike-in di latar REAL; review Copilot TERIMA DENGAN REVISI, 2 minor diterapkan):**
  `experiments/results/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/`, skrip `experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py`.
  KH mengetahui V_i = (a+b)c_i − a|x_i| untuk rekam rumah sakit lain; solusi unik bila a+b ≥ w_max (satu τ) dan selalu unik dengan dua τ berbeda pada q yang sama.
  Prior tier-maks: unik dan benar median 100% (terendah per seed 19,2%, ALL L=4096); prior maks KH sendiri 85,7–100% median dengan 251 jawaban unik-tapi-salah dari 415.412.
  Kebocoran tingkat hitungan, bukan alel (alel terbukti maks 0,28%; ILP/LD belum diukur). Bukan klaim serangan baru.
- **Naskah induk C1 v3** (`papers/C1_master_2027/C1_master_v3_2026-12-07.tex`, `references_v2`) lolos review WP6c dan WP6d (TERIMA DENGAN REVISI, tambalan diterapkan);
  abstrak ≤ 110 kata dan ≤ 7 angka; memakai tabel/F1 v5 (`experiments/results/c1_tables_v5_2026-12-07/`, `figures/C1_Architecture_Threat_Model_v5_2026-12-07.*`), F2–F4 tetap v4.
  Belum dikompilasi (TeX belum terpasang): halaman ≤ 6, lebar T2, DOI Jagadeesh ganda, metadata PDF masih terbuka. Generator v5 lolos review (REV32).
- **Belum selesai:** review LEAK2/v5 ulang oleh Antigravity bila diminta; pasang TeX lalu kompilasi; gerbang G-j; Q10/Q13/Q14 lama.
