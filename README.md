# Encrypted Similar-Patient Search for Rare Disease

> Disinkronkan 2026-11-25 (SYNC3): Koreksi kanonik PRISM (catatan kode publik N-of-N). Koreksi audit sitasi WP3 & perbaikan tinjauan Claude REV10 (Sav 2022 Patterns, Bataa 2024 cmb.2023.0050, profil kinerja nyata FAMHE/SQUiD/SF-Relate/Namazi/PrivGenDB/Saleem, verifikasi kuartil Scopus [PERLU VERIFIKASI], pemisahan QI/GI-attack). Faktual VCF v5b, Guard 2 per CLAUDE.md §3A, MAF dilipat/referensi, Enc2Share, catatan rujukan novelty CLAUDE.md §7, peran agen review (WORKPLAN v2).

**PhD Research Project** · *Graduate School of Environmental, Life, Natural Science and Technology, Okayama University*  
**Researcher:** `@avip`  
**Start Date:** October 2026 (36-Month Doctoral Program)

---

## 1. Research Overview & Clinical Background
This research builds a privacy-preserving similar-patient search system for rare genetic diseases across multiple hospitals. Participating hospitals keep patient genomes encrypted under a collective public key ($pk$ generated via Distributed Key Generation with no central Key Authority), an untrusted cloud server evaluates division-free Jaccard similarity homomorphically at **Multiplicative Depth = 1**, and the hospital committee jointly extracts **only a 1-bit Boolean answer (`1 = Similar`, `0 = Not Similar`)** via noise-flooded decryption-to-shares and lightweight MPC (`edaBits`).

- **Why Rare Disease Needs Multi-Hospital Search:** Rare-disease patients are geographically scattered across institutions; a single hospital typically holds too few cases ($0$–$2$) to establish statistical power or confirm a diagnosis.
- **Why Genomic Privacy is Critical:** Human genomes are permanent and uniquely identifying (affecting biological relatives as well). Prior work on Genomic Beacons (**Shringarpure & Bustamante, *AJHG* 2015 [doi:10.1016/j.ajhg.2015.09.010]**; **von Thenen et al., *Bioinformatics* 2019 [doi:10.1093/bioinformatics/bty643]**; **Ayoz et al., *PoPETs* 2021 [doi:10.2478/popets-2021-0036]**; **Saleem, Cicek, & Sav, *Bioinformatics* 2025, `btaf273` [doi:10.1093/bioinformatics/btaf273]**; **Saleem & Sav, 2026 [doi:10.55730/1300-0632.4171]**) demonstrated that continuous similarity scores or unbudgeted queries allow patient re-identification and genome reconstruction via Linkage Disequilibrium (LD).
- **Claimed Novelty:** Co-design of **Depth-1 Division-Free Jaccard Cross-Multiplication in SIMD Integer FHE (BFV/BGV)** with **Single-Scalar Hybrid FHE-to-MPC 1-Bit Extraction**, backed by head-to-head empirical benchmarks against pure MPC (`MP-SPDZ`) across LAN/WAN and calibrated **Fano's Inequality** leakage bounds under a per-clinician **Query Budget $B$**. *(Note: Per CLAUDE.md §7 log 2026-11-12, division-free offset and 1-bit output release are established in literature [e.g. Essex 2019, Brainlab US 11,750,364 B2, Woods 2023, Pratapa & Essex 2024, Salem 2019]; refer to CLAUDE.md §7 for updated novelty positioning and boundaries).*

---

## 2. Breakdown of the Core Reference Journals & Research Gap

![Literature Breakdown & Research Gap](figures/1_literature_gap_positioning.svg)

1. **PRISM — *Akkaya, Erdoğmuş, & Akgün (Bioinformatics, Vol. 41, Issue 10, Oct 2025, `btaf468`, doi:10.1093/bioinformatics/btaf468)***
   - **Contribution:** Implements Threshold BFV in OpenFHE with Distributed Key Generation (DKG, no trusted dealer; note: public commit `f67470a` implements $N$-of-$N$ additive keys with plaintext output to researcher) and `MUL-IN` / `ADD-IN` encodings ($17\times$–$22\times$ speedup) for rare disease variant filtering.
   - **Verified Full-Text Gap:** Engineered for **locus-by-locus Mendelian inheritance filtering (`recessive`, `dominant`, and `*de novo*` across family trios and affected/unaffected cohorts)**—checking each variant locus independently against the genotype pattern expected per family member (recessive/dominant) or present-in-affected/absent-in-unaffected (*de novo*). Cannot compute pairwise multi-locus set similarity (Jaccard $J(\mathbf{q}, \mathbf{x}_i) \ge a/b$) across unrelated patients or evaluate an FHE-to-MPC 1-bit comparison gate.
2. **FAMHE — *Froelicher et al. (Nature Communications, 2021, 12, 5910, doi:10.1038/s41467-021-25972-y)*, *Sav et al. (Patterns, 2022, 3(5), 100487, doi:10.1016/j.patter.2022.100487)*, & *Geva et al. (PNAS, Vol. 120, No. 33, `e2304415120`, Aug 2023, doi:10.1073/pnas.2304415120)***
   - **Contribution:** Froelicher et al. (Lattigo) and Geva et al. (OpenFHE CKKS+BFV in LAN) establish multi-hospital Collective Key Generation (CKG) and Collective Key Switching (CKS) for federated analytics (noise flooding / smudging lemma for distributed decryption is formalized in Mouchet et al., PoPETs 2021); Sav et al. develop federated neural network learning on cellular data.
   - **Gap:** Designed for **macro-level cohort statistics** (Kaplan-Meier survival curves, linear regression, GWAS, cellular classification). Does not address individual rare-variant similarity search or division-free 1-bit decision isolation.
3. **PGSSQ — *Gong et al. (IEEE TDSC, Vol. 22, Issue 6, pp. 6058–6073, Nov–Dec 2025, doi:10.1109/TDSC.2025.3580140)* & *Namazi et al. (Bioinformatics, Vol. 41, Issue 3, Mar 2025, `btae754`, doi:10.1093/bioinformatics/btae754)***
   - **Contribution:** Gong et al. achieve sublinear $\mathcal{O}(\log N)$ similarity queries via SSE + **GE-Tree**; Namazi et al. introduce Multi-Key FHE across independent hospital keys.
   - **Gap:** Gong et al. rely on a **single-owner symmetric key** and leak search/access patterns and distance scores; Namazi et al. rely on a Key Authority and Certified Institution, suffer from multi-key ciphertext/relinearization expansion, error on >8,000 inputs, and output raw distance values.

---

## 3. How BFV Homomorphic Encryption Works on Genomic VCF Data

![How BFV Works on Genomic Data](figures/4_genomic_to_fhe_visual_guide.svg)

1. **VCF to Sparse Binary Vector (`0/1`):** Rare biallelic SNPs ($\text{MAF} < 1\%$, written folded as $\min(f, 1-f) < 0.01$; INFO/EAS_AF and AF derive from the same 1000G samples and are not independent external references; independent external references = gnomAD v2.1.1 [sensitivity analysis] / ToMMo jMorp [not yet downloaded]) are filtered from VCF files and mapped to binary carrier vectors $\mathbf{q}, \mathbf{x}_i \in \{0,1\}^L$ with carrier = **minor allele** on the tier (per CLAUDE.md §3B: if ALT is minor: `0/0` $\to 0$, `0/1`/`1/1` $\to 1$; if REF is minor [$f_{\text{ALT}} > 0.5$]: `0/0`/`0/1` $\to 1$, `1/1` $\to 0$), with pre-computed active variant counts $|\mathbf{q}| = \sum q_j$ and $|\mathbf{x}_i| = \sum x_{i,j}$.
2. **BFV SIMD Slot Packing (`n = 8,192`):** All $L \in \{4096, 8192\}$ binary variant positions of a patient are packed into a **single BFV polynomial ciphertext** ($256.8\text{ KiB}$ per ciphertext in OpenFHE, $513.7\text{ KiB}$ per patient for vector + norm; specifically for C1 single-key, depth 1, $\log_2 q = 120$; J1 multiparty Enc2Share with noise flooding and masking requires larger $q$, e.g., depth 2 $\implies 385.0\text{ KiB}$).
3. **Encrypted Inner Product (`⟨q, x_i⟩`):** The server multiplies ciphertexts slot-by-slot (`ct_q × ct_x`) and sums the slots using $\log_2(4096)=12$ Galois column rotations (`EvalRotate(+2^k, k=0..11)`) plus $1$ row-swap automorphism (`EvalAutomorphism(2n − 1 = 16383)` for $L=8192$, verified in OpenFHE 1.6.1) so Slot 0 holds the exact shared mutation count $\langle \mathbf{q}, \mathbf{x}_i \rangle$.
4. **Division-Free Jaccard Offset & Hybrid 1-Bit Decision:**
   $$J(\mathbf{q}, \mathbf{x}_i) = \frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} \ge \frac{a}{b} \iff Z_i = (a+b)\,\langle \mathbf{q}, \mathbf{x}_i \rangle - a\,(|\mathbf{q}|+|\mathbf{x}_i|) \ge 0$$
   The hospital committee converts $\llbracket Z_i \rrbracket$ to additive secret shares via noise-flooded Enc2Share (decryption-to-shares, Mouchet PoPETs 2021 §4.7) and extracts **only the 1-bit Boolean answer** $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ (or cohort disjunction $B_{\text{OR}} = \bigvee_i b_i \in \{0,1\}$) in `MP-SPDZ`. Guard 2 strictly requires $\max(2aw, (b-a)w) \le (t-1)/2$ for reduced $a/b$ and $|\mathbf{q}|, |\mathbf{x}_i| \le w$ (CLAUDE.md §3A).

---

## 4. Multi-Hospital System Architecture & 7-Step Protocol Flow

![System Architecture & Protocol Flow](figures/2_system_architecture_and_protocol_flow.svg)

---

## 5. Dataset Strategy (1000 Genomes JPT + Japanese Ecosystem) & Exploratory Baseline

![Dataset Strategy & Evaluation Plan](figures/3_dataset_and_experimental_plan.svg)

### 3-Tier Public Dataset Strategy (Q1 [PERLU VERIFIKASI] / IEEE Transactions Standard) & Japanese Ecosystem Mapping
All three real-human evaluation tiers are extracted from the **same 1000 Genomes Project Phase 3 Chromosome 22 VCF** (`ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`, $\approx 205.6\text{ MB}$, MD5 `afdf383a…`):
- **Tier 1a — 1000 Genomes JPT ($N=104$ Japanese Individuals, Tokyo — $208$ haplotypes):** Single-population homogeneous cohort for **C1** and ancestry-bias control in **J1**.
- **Tier 1b — 1000 Genomes EAS ($N=504$ East Asian Individuals — $1,008$ haplotypes):** Regional super-population (`JPT` + `CHB` + `CHS` + `CDX` + `KHV`) where $\text{MAF}_{\text{EAS}} < 1\%$ ($1\text{–}10$ allele copies) is statistically well-resolved without singleton degeneracy.
- **Tier 2 — Full 1000 Genomes Phase 3 (`ALL`, $N=2,504$ Unrelated Individuals — $5,008$ haplotypes):** Partitioned across **$M=3$ hospitals ($H_1=835, H_2=835, H_3=834$)** for Q1 [PERLU VERIFIKASI] / *IEEE Transactions*-grade empirical scalability benchmarks in **J1** ($N \in \{104, 504, 1000, 2504\}$ and $L \in \{4096, 8192, 100000\}$).
- **Tier 3 — NCBI ClinVar Pathogenic Spike-In & Biobank Resampling ($N=10,000$–$100,000$):** Genuine Chromosome 22 `CLNSIG=Pathogenic/Likely_pathogenic` coordinates from **NCBI ClinVar** (and **MGeND**, Japan's clinical variant database) spiked into case patients ($k=20$ loci at $70\%$–$100\%$ penetrance), plus LD-preserving **HAPGEN2 / msprime** scaling.
- **jMorp / ToMMo (54KJPN) & IRUD:** Japanese population allele frequency reference (`jMorp`, local equivalent of `gnomAD`) and Japan's national rare-disease diagnostic network (`IRUD`, where **Okayama University Hospital is an official clinical hub** for future IRB-approved real data).

### Pre-Repository Single-Key BFV Exploration vs. Current Pipeline
- Prior to setting up this repository, an external exploratory test (`prep_jpt.py` + `demo_hamming_he.py` on $104$ JPT $\times 4,096$ common SNPs with $\text{MAF} \ge 5\%$ in TenSEAL) measured baseline single-key BFV arithmetic: `0.49 s` KeyGen, `~422 KB` ciphertext/patient, `102.2 ms/patient` (`ct×ct`), and `100%` arithmetic agreement.
- **Important Methodological Upgrade:** That early exploration used common SNPs ($\text{MAF} \ge 5\%$), Hamming distance, and decrypted Top-5 scores. All current research in this repository upgrades to **rare variants ($\text{MAF} < 1\%$)**, **Exact Division-Free Jaccard Offset $Z_i$**, and **Strict 1-Bit Release via Hybrid FHE-to-MPC**. (Note: binary Hamming distance equals $|\mathbf{q}| + |\mathbf{x}_i| - 2\langle \mathbf{q}, \mathbf{x}_i \rangle$, whose fundamental flaw on sparse rare variants is size bias from $|\mathbf{x}_i|$ rather than mere zero-zero inflation).

---

## 6. Repository Contents
Full folder map, ownership and naming/versioning rules: [`CLAUDE.md` §5](CLAUDE.md).
- Canonical docs (root): [`CLAUDE.md`](CLAUDE.md), [`AGENTS.md`](AGENTS.md), [`MASTER_RESEARCH_PLAN.md`](MASTER_RESEARCH_PLAN.md), [`SLR_Research_Gap_Analysis.md`](SLR_Research_Gap_Analysis.md), [`SLR_dan_Roadmap_PhD_3Tahun.md`](SLR_dan_Roadmap_PhD_3Tahun.md), [`MODUL_BELAJAR_FROM_SCRATCH.md`](MODUL_BELAJAR_FROM_SCRATCH.md).
- `data/` — `reference/` (1000G sample panel), `raw/` (VCF, gitignored), `processed/` (Chr22 CSV, carrier matrices).
- `scripts/` — shared code: `figures/` (diagram generators), `sandbox/fhe_genomic_sandbox.py` (plaintext exact rational equivalence sandbox).
- `figures/` — canonical diagrams (SVG/PNG).
- `presentations/` — `proposal/`, `progress_report/` (versioned `.pptx`), `notes/` (speaker scripts), `generators/` (python-pptx).
- `papers/` — C1 (IEEE ICCE-TW 2027) and J1 (IEEE Access) manuscripts (Antigravity).
- `experiments/` — Claude Code experiments (`scripts/`, `results/`, `figures/`).
- `internal_review/reviews/` — Antigravity review thread independent reviews (formerly GPT/Codex).
- `research_management/` — Ghostex multi-agent brief, task briefs, status, reports.
- `literature/` — earlier literature drafts and reference PDFs.
- `_archive/` — superseded versions (safe to wipe).
- `.claude/skills/` = `.agents/skills/` (identical skills); `.agents/rules/` (Antigravity rule).
