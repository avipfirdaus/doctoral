# Encrypted Similar-Patient Search for Rare Disease

**PhD Research Project** · *Graduate School of Environmental, Life, Natural Science and Technology, Okayama University*  
**Researcher:** @avip  
**Start Date:** October 2026  

---

## 1. Research Overview & Clinical Background
This research builds a privacy-preserving similar-patient search system for rare genetic diseases across multiple hospitals. Participating hospitals keep patient genomes encrypted under a collective public key, a committee of hospitals jointly decrypts **only a 1-bit answer (`1 = Similar`, `0 = Not Similar`)**, and this work empirically measures both the computational cost and the information leakage of doing so.

- **Why Rare Disease Needs Multi-Hospital Search:** Rare-disease patients are geographically scattered across institutions; a single hospital typically holds too few cases ($0$–$2$) to establish statistical power or confirm a diagnosis.
- **Why Genomic Privacy is Critical:** Human genomes are permanent and uniquely identifying (affecting biological relatives as well). Prior work on Genomic Beacons (**Shringarpure & Bustamante, *AJHG* 2015**; **von Thenen et al., *Bioinformatics* 2019**) demonstrated that even simple *Yes/No* per-variant answers allow patient re-identification in as few as **5 queries** when exploiting Linkage Disequilibrium (LD).
- **Claimed Novelty:** Application to rare-disease similarity search and rigorous empirical evidence (head-to-head cost benchmark against MPC/MP-SPDZ and formal repeated-query leakage analysis), *not* inventing a new cryptographic primitive.

---

## 2. Breakdown of the 3 Core Reference Journals & Research Gap

![Literature Breakdown & Research Gap](figures/1_literature_gap_positioning.svg)

1. **PRISM — *Akkaya, Erdoğmuş, & Akgün (Bioinformatics, Oct 2025)***
   - **Contribution:** Implements Threshold BFV in OpenFHE with Distributed Key Generation (DKG, no trusted dealer) and `ADD-IN` linear encoding ($17\times$–$22\times$ speedup over `MUL-IN`) for rare disease variant filtering.
   - **Gap:** Restricted to **Mendelian Family Trio filtering** (Proband, Mother, Father). Cannot compute cross-patient similarity metrics (Jaccard) across unrelated individuals or output a 1-bit threshold comparison.
2. **FAMHE — *Froelicher et al. (Nature Communications, 2021)* & *Geva et al. (PNAS, 2023)***
   - **Contribution:** Establishes multi-hospital Collective Key Generation (CKG), Collective Key Switching (CKS), and noise-flooded threshold decryption ($\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$ via the Smudging Lemma) in Lattigo and OpenFHE.
   - **Gap:** Designed for **macro-level cohort statistics** (Kaplan-Meier survival curves, Cox regression, GWAS). Does not address individual rare-variant similarity search or division-free 1-bit decision isolation.
3. **Gong et al. — *(IEEE Transactions on Dependable and Secure Computing / TDSC, Nov–Dec 2025)***
   - **Contribution:** Achieves sublinear $O(\log M)$ sequence similarity queries over encrypted genomes using Searchable Symmetric Encryption (SSE) and a hierarchical **GE-Tree** index on a single cloud server.
   - **Gap:** Relies on a **single-owner symmetric key** (unsuitable for mutually distrustful hospitals) and suffers from **high information leakage** (leaks search patterns, tree traversal access patterns, and distance scores).

---

## 3. How BFV Homomorphic Encryption Works on Genomic VCF Data

![How BFV Works on Genomic Data](figures/4_genomic_to_fhe_visual_guide.svg)

1. **VCF to Binary Vector (`0/1`):** Biallelic SNPs are filtered from VCF files and mapped to binary vectors $a, b \in \{0,1\}^m$ (`1` = carrier `0/1` or `1/1`, `0` = normal reference `0/0`), with active variant counts $|a| = \sum a_k$ and $|b| = \sum b_k$.
2. **BFV SIMD Slot Packing (`N = 8,192`):** Instead of encrypting each variant separately, all $m = 4,096$ binary variant positions of a patient are packed into a **single BFV polynomial ciphertext** ($\approx 422\text{ KB}$).
3. **Encrypted Inner Product (`ip = ⟨a, b⟩`):** The server multiplies ciphertexts slot-by-slot (`ct_a × ct_b`, keeping `1` only where both patients carry the mutation) and sums the slots using $\log_2(m) = 12$ Galois rotations so Slot 0 holds the exact shared mutation count $ip$.
4. **Division-Free Jaccard Offset & 1-Bit Decision:**
   $$J(a,b) = \frac{ip}{|a| + |b| - ip} \ge \frac{p}{q} \iff d = (p+q)\,ip - p\,(|a|+|b|) \ge 0$$
   The hospital committee jointly decrypts **only the 1-bit boolean answer** $b = (d \ge 0) \in \{0,1\}$.

---

## 4. Multi-Hospital System Architecture & 7-Step Protocol Flow

![System Architecture & Protocol Flow](figures/2_system_architecture_and_protocol_flow.svg)

---

## 5. Dataset Strategy (1000 Genomes JPT + Japanese Ecosystem) & Preliminary Results

![Dataset Strategy & Evaluation Plan](figures/3_dataset_and_experimental_plan.svg)

### Public Japanese Cohort & Database Mapping
- **1000 Genomes JPT (104 Japanese Individuals, Tokyo — Chr 22):** Open VCF dataset used for technical testing and single-population ancestry control.
- **jMorp / ToMMo (54KJPN):** Japanese population allele frequency reference (local equivalent of `gnomAD`).
- **MGeND:** Japanese clinical pathogenic variant repository (local equivalent of `ClinVar`).
- **IRUD (Initiative on Rare and Undiagnosed Diseases):** Japan's national rare-disease diagnostic network, where **Okayama University Hospital is an official clinical hub** (target for future IRB-approved real data).

### Preliminary Single-Key BFV Exploration (104 JPT $\times$ 4,096 SNPs via TenSEAL)
- **Correctness (S1 `ct×pt` & S2 `ct×ct`):** **100% exact agreement** across all 103 comparisons against plaintext.
- **Key Generation Time:** `0.49 s` (`poly_modulus_degree = 8192`, `plain_modulus = 1,032,193`).
- **Ciphertext Size per Patient:** `~422 KB` (for 4,096 packed SNPs).
- **Encrypted Evaluation Time (`ct×ct`):** `102.2 ms / patient` (`10.52 s` total across 103 target individuals).

---

## 6. Repository Contents
- [`presentation_tuesday_oct20.md`](presentation_tuesday_oct20.md) — Complete 9-slide progress report presentation + English speaking script & Sensei-friendly explanations.
- [`figures/1_literature_gap_positioning.svg`](figures/1_literature_gap_positioning.svg) — Visual breakdown of the 3 core reference papers and research gap.
- [`figures/2_system_architecture_and_protocol_flow.svg`](figures/2_system_architecture_and_protocol_flow.svg) — Visual diagram of the 3-phase architecture and 7-step protocol flow.
- [`figures/3_dataset_and_experimental_plan.svg`](figures/3_dataset_and_experimental_plan.svg) — Visual diagram of Step 0 Japanese JPT data pipeline and the 5-point evaluation plan.
- [`figures/4_genomic_to_fhe_visual_guide.svg`](figures/4_genomic_to_fhe_visual_guide.svg) — Step-by-step concrete visual guide showing how BFV encryption works on genomic VCF vectors.
- [`fhe_genomic_sandbox.py`](fhe_genomic_sandbox.py) — Python sandbox script verifying division-free Jaccard equivalence.
