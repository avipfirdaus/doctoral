# Encrypted Similar-Patient Search for Rare Disease

**PhD Research Project** · *Graduate School of Environmental, Life, Natural Science and Technology, Okayama University*  
**Researcher:** `@avip`  
**Start Date:** October 2026 (36-Month Doctoral Program)

---

## 1. Research Overview & Clinical Background
This research builds a privacy-preserving similar-patient search system for rare genetic diseases across multiple hospitals. Participating hospitals keep patient genomes encrypted under a collective public key ($pk$ generated via Distributed Key Generation with no central Key Authority), an untrusted cloud server evaluates division-free Jaccard similarity homomorphically at **Multiplicative Depth = 1**, and the hospital committee jointly extracts **only a 1-bit Boolean answer (`1 = Similar`, `0 = Not Similar`)** via noise-flooded decryption-to-shares and lightweight MPC (`edaBits`).

- **Why Rare Disease Needs Multi-Hospital Search:** Rare-disease patients are geographically scattered across institutions; a single hospital typically holds too few cases ($0$–$2$) to establish statistical power or confirm a diagnosis.
- **Why Genomic Privacy is Critical:** Human genomes are permanent and uniquely identifying (affecting biological relatives as well). Prior work on Genomic Beacons (**Shringarpure & Bustamante, *AJHG* 2015**; **von Thenen et al., *Bioinformatics* 2019**; **Ayoz et al., *PoPETs* 2021**; **Saleem, Cicek, & Sav, *Bioinformatics* 2025, `btaf273`**) demonstrated that continuous similarity scores or unbudgeted queries allow patient re-identification and genome reconstruction via Linkage Disequilibrium (LD).
- **Claimed Novelty:** Co-design of **Depth-1 Division-Free Jaccard Cross-Multiplication in SIMD Integer FHE (BFV/BGV)** with **Single-Scalar Hybrid FHE-to-MPC 1-Bit Extraction**, backed by head-to-head empirical benchmarks against pure MPC (`MP-SPDZ`) across LAN/WAN and calibrated **Fano's Inequality** leakage bounds under a per-clinician **Query Budget $B$**.

---

## 2. Breakdown of the Core Reference Journals & Research Gap

![Literature Breakdown & Research Gap](figures/1_literature_gap_positioning.svg)

1. **PRISM — *Akkaya, Erdoğmuş, & Akgün (Bioinformatics, Vol. 41, Issue 10, Oct 2025, `btaf468`, doi:10.1093/bioinformatics/btaf468)***
   - **Contribution:** Implements Threshold BFV in OpenFHE with Distributed Key Generation (DKG, no trusted dealer) and `MUL-IN` / `ADD-IN` encodings ($17\times$–$22\times$ speedup) for rare disease variant filtering.
   - **Verified Full-Text Gap:** Engineered for **locus-by-locus Mendelian inheritance filtering (`recessive`, `dominant`, and `*de novo*` across family trios and affected/unaffected cohorts)**—checking whether the *exact same single variant locus* is shared across affected individuals and absent in unaffected controls. Cannot compute pairwise multi-locus set similarity (Jaccard $J(\mathbf{q}, \mathbf{x}_i) \ge a/b$) across unrelated patients or evaluate an FHE-to-MPC 1-bit comparison gate.
2. **FAMHE — *Froelicher et al. (Nature Communications, 2021, 12, 5910)* & *Geva et al. (PNAS, Vol. 120, No. 33, `e2304415120`, Aug 2023)***
   - **Contribution:** Establishes multi-hospital Collective Key Generation (CKG), Collective Key Switching (CKS), and noise-flooded threshold decryption ($\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$ via the Smudging Lemma) in Lattigo and OpenFHE.
   - **Gap:** Designed for **macro-level cohort statistics** (Kaplan-Meier survival curves, Cox regression, GWAS). Does not address individual rare-variant similarity search or division-free 1-bit decision isolation.
3. **PGSSQ — *Gong et al. (IEEE TDSC, Vol. 22, Issue 6, pp. 6058–6073, Nov–Dec 2025)* & *Namazi et al. (Bioinformatics, Vol. 41, Issue 3, Mar 2025, `btae754`)***
   - **Contribution:** Gong et al. achieve sublinear $\mathcal{O}(\log N)$ similarity queries via SSE + **GE-Tree**; Namazi et al. introduce Multi-Key FHE across independent hospital keys.
   - **Gap:** Gong et al. rely on a **single-owner symmetric key** and leak search/access patterns and distance scores; Namazi et al. suffer from multi-key ciphertext/relinearization expansion and output raw distance values.

---

## 3. How BFV Homomorphic Encryption Works on Genomic VCF Data

![How BFV Works on Genomic Data](figures/4_genomic_to_fhe_visual_guide.svg)

1. **VCF to Sparse Binary Vector (`0/1`):** Rare biallelic SNPs ($\text{MAF}_{\text{ref}} < 1\%$) are filtered from VCF files and mapped to binary carrier vectors $\mathbf{q}, \mathbf{x}_i \in \{0,1\}^L$ (`1` = carrier `0/1` or `1/1`, `0` = normal reference `0/0`), with pre-computed active variant counts $|\mathbf{q}| = \sum q_j$ and $|\mathbf{x}_i| = \sum x_{i,j}$.
2. **BFV SIMD Slot Packing (`n = 8,192`):** All $L \in \{4096, 8192\}$ binary variant positions of a patient are packed into a **single BFV polynomial ciphertext** ($\approx 422\text{ KB}$).
3. **Encrypted Inner Product (`⟨q, x_i⟩`):** The server multiplies ciphertexts slot-by-slot (`ct_q × ct_x`) and sums the slots using $\log_2(4096)=12$ Galois column rotations (plus $1$ row-swap rotation for $L=8192$) so Slot 0 holds the exact shared mutation count $\langle \mathbf{q}, \mathbf{x}_i \rangle$.
4. **Division-Free Jaccard Offset & Hybrid 1-Bit Decision:**
   $$J(\mathbf{q}, \mathbf{x}_i) = \frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} \ge \frac{a}{b} \iff Z_i = (a+b)\,\langle \mathbf{q}, \mathbf{x}_i \rangle - a\,(|\mathbf{q}|+|\mathbf{x}_i|) \ge 0$$
   The hospital committee converts $\llbracket Z_i \rrbracket$ to additive secret shares via noise-flooded PCKS and extracts **only the 1-bit Boolean answer** $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ (or cohort disjunction $B_{\text{OR}} = \bigvee_i b_i \in \{0,1\}$) in `MP-SPDZ`.

---

## 4. Multi-Hospital System Architecture & 7-Step Protocol Flow

![System Architecture & Protocol Flow](figures/2_system_architecture_and_protocol_flow.svg)

---

## 5. Dataset Strategy (1000 Genomes JPT + Japanese Ecosystem) & Exploratory Baseline

![Dataset Strategy & Evaluation Plan](figures/3_dataset_and_experimental_plan.svg)

### 3-Tier Public Dataset Strategy (Q1 / IEEE Transactions Standard) & Japanese Ecosystem Mapping
All three real-human evaluation tiers are extracted from the **same 1000 Genomes Project Phase 3 Chromosome 22 VCF** (`ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz`, $\approx 204\text{ MB}$):
- **Tier 1a — 1000 Genomes JPT ($N=104$ Japanese Individuals, Tokyo — $208$ haplotypes):** Single-population homogeneous cohort for **C1** and ancestry-bias control in **J1**.
- **Tier 1b — 1000 Genomes EAS ($N=504$ East Asian Individuals — $1,008$ haplotypes):** Regional super-population (`JPT` + `CHB` + `CHS` + `CDX` + `KHV`) where $\text{MAF}_{\text{EAS}} < 1\%$ ($1\text{–}10$ allele copies) is statistically well-resolved without singleton degeneracy.
- **Tier 2 — Full 1000 Genomes Phase 3 (`ALL`, $N=2,504$ Unrelated Individuals — $5,008$ haplotypes):** Partitioned across **$M=3$ hospitals ($H_1=835, H_2=835, H_3=834$)** for Q1 / *IEEE Transactions*-grade empirical scalability benchmarks in **J1** ($N \in \{104, 504, 1000, 2504\}$ and $L \in \{4096, 8192, 100000\}$).
- **Tier 3 — NCBI ClinVar Pathogenic Spike-In & Biobank Resampling ($N=10,000$–$100,000$):** Genuine Chromosome 22 `CLNSIG=Pathogenic/Likely_pathogenic` coordinates from **NCBI ClinVar** (and **MGeND**, Japan's clinical variant database) spiked into case patients ($k=20$ loci at $70\%$–$100\%$ penetrance), plus LD-preserving **HAPGEN2 / msprime** scaling.
- **jMorp / ToMMo (54KJPN) & IRUD:** Japanese population allele frequency reference (`jMorp`, local equivalent of `gnomAD`) and Japan's national rare-disease diagnostic network (`IRUD`, where **Okayama University Hospital is an official clinical hub** for future IRB-approved real data).

### Pre-Repository Single-Key BFV Exploration vs. Current Pipeline
- Prior to setting up this repository, an external exploratory test (`prep_jpt.py` + `demo_hamming_he.py` on $104$ JPT $\times 4,096$ common SNPs with $\text{MAF} \ge 5\%$ in TenSEAL) measured baseline single-key BFV arithmetic: `0.49 s` KeyGen, `~422 KB` ciphertext/patient, `102.2 ms/patient` (`ct×ct`), and `100%` arithmetic agreement.
- **Important Methodological Upgrade:** That early exploration used common SNPs ($\text{MAF} \ge 5\%$), Hamming distance, and decrypted Top-5 scores. All current research in this repository upgrades to **rare variants ($\text{MAF}_{\text{ref}} < 1\%$)**, **Exact Division-Free Jaccard Offset $Z_i$**, and **Strict 1-Bit Release via Hybrid FHE-to-MPC**.

---

## 6. Repository Contents (`C:\Users\ubvip\Documents\1 okadai\doctoral`)
- [`CLAUDE.md`](CLAUDE.md) & [`AGENTS.md`](AGENTS.md) — Single source of truth and workspace synchronization rules for Claude Code & Antigravity.
- [`MASTER_RESEARCH_PLAN_FOR_CLAUDE.md`](MASTER_RESEARCH_PLAN_FOR_CLAUDE.md) — Complete technical specification, 7-step protocol, and guardrails.
- [`SLR_dan_Roadmap_PhD_3Tahun.md`](SLR_dan_Roadmap_PhD_3Tahun.md) & [`SLR_Research_Gap_Analysis.md`](SLR_Research_Gap_Analysis.md) — Comprehensive 2021–2026 Systematic Literature Review, 6 Research Gaps, verified DOIs, calibrated Fano bounds, and 36-Month PhD Publication Roadmap.
- [`MODUL_BELAJAR_FROM_SCRATCH.md`](MODUL_BELAJAR_FROM_SCRATCH.md) — Zero-to-hero textbook with visual guides (`Genomic_Data_Funnel_From_3Billion_to_8192_FHE.png` and `figures/FHE_Genomic_Encryption_Pipeline.png`).
- [`presentation_tuesday_oct20.md`](presentation_tuesday_oct20.md), [`Presentasi_PhD_Genomic_Search_3Tahun.pptx`](Presentasi_PhD_Genomic_Search_3Tahun.pptx), & [`PhD_Proposal_V2_Concise_English.pptx`](PhD_Proposal_V2_Concise_English.pptx) — Presentation decks and scripts.
- [`fhe_genomic_sandbox.py`](fhe_genomic_sandbox.py) — Plaintext exact rational equivalence & statistical retrieval power sandbox (`fractions.Fraction`).
- `claude_workspace/` — Dedicated workspace subfolder for Claude Code's experimental scripts (`scripts/`), outputs (`outputs/`), and figures (`figures/`).
