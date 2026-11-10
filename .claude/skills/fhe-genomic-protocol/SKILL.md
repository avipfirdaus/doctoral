---
name: fhe-genomic-protocol
description: Cryptographic, genomic VCF pipeline, and benchmarking rules for the Encrypted Similar-Patient Search for Rare Disease PhD project. Activate whenever writing or reviewing FHE (OpenFHE/TenSEAL/Lattigo), MPC (MP-SPDZ), VCF preprocessing, or leakage simulation code.
---

# FHE Genomic Protocol & Coding Guardrails

## 1. Genomic Data Preprocessing (Step 0 — 3-Tier Q1 / IEEE Transactions Dataset Strategy)
- **3-Tier Cohort Hierarchy (from `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz`):**
  1. **Tier 1a (`--pop JPT`, $N=104$ diploid individuals / $208$ haplotypes):** Homogeneous Japanese cohort for **C1** and single-population ancestry control in **J1**.
  2. **Tier 1b (`--pop EAS`, $N=504$ East Asian individuals / $1,008$ haplotypes):** Super-population cohort (`JPT`+`CHB`+`CHS`+`CDX`+`KHV`) where $\text{MAF}_{\text{EAS}} < 1\%$ ($1\text{–}10$ allele copies) avoids singleton degeneracy.
  3. **Tier 2 (`--pop ALL`, $N=2,504$ unrelated individuals / $5,008$ haplotypes):** Partitioned across **$M=3$ hospitals ($H_1=835, H_2=835, H_3=834$)** for Q1 / *IEEE Transactions* scalability curves ($N \in \{104, 504, 1000, 2504\}$ and $L \in \{4096, 8192, 100000\}$) in **J1**, scaled up to $N=10,000$–$100,000$ via LD-preserving **HAPGEN2 / msprime**.
- **Rare Variant Definition ($\text{MAF} < 1\%$) & Tier 3 NCBI ClinVar Pathogenic Spike-In:**
  - Filter for biallelic SNPs using **external reference population frequency $\text{MAF}_{\text{ref}} < 1\%$** (`INFO/EAS_AF < 0.01` from 1000G East Asian $N=504$, `INFO/AF < 0.01` from 1000G Global $N=2504$, or ToMMo jMorp 54KJPN / gnomAD) with in-cohort $\text{MAC} \ge 1$, OR compare against in-sample $\text{MAF} < 1\%$ and $\text{MAF} \le 2\%$.
  - Plant $k=20$ genuine Chromosome 22 `CLNSIG=Pathogenic/Likely_pathogenic` rare variant coordinates from **NCBI ClinVar (`clinvar.vcf.gz`) / MGeND** at $70\%$–$100\%$ penetrance into simulated case patients across **3 uneven hospitals ($H_1, H_2, H_3$)**.
- **Binary Carrier Encoding & Non-Empty Guard:** Map genotypes to sparse binary vectors $\mathbf{x}_i \in \{0,1\}^L$ ($L \in \{4096, 8192\}$):
  - `0/0` (Homozygous Reference) $\to 0$
  - `0/1` or `1/1` (Rare Variant Carrier) $\to 1$
- **Pre-Computed Norms & Guard 1 (Non-Empty & Bounded Weight):** Always pre-compute each patient's active mutation count $|\mathbf{x}_i| = \sum_{j=1}^L x_{i,j}$ locally before encryption, and enforce **$1 \le |\mathbf{q}| \le w_{\max}$ and $1 \le |\mathbf{x}_i| \le w_{\max}$** ($w_{\max} = 500$). This prevents the undefined $J(\mathbf{0},\mathbf{0}) = 0/0 \implies Z_i = 0 \implies \text{false bit } 1$ edge case.

## 2. Exact Integer FHE & Division-Free Jaccard Offset
- **Scheme & Ring Parameters (Guard 2 — Wrap-Around Prevention):** Exact integer RLWE schemes (**BFV** or **BGV**) with SIMD `BatchEncoder` (`poly_modulus_degree` $n = 8192$, **default `plain_modulus` $t = 1032193$** whose signed range $[-516096, +516096]$ prevents modular wrap-around even on dense vectors where $Z_{\min} = -aL$; whereas $t = 65537$ is safe only under $|\mathbf{q}|, |\mathbf{x}_i| \le w_{\max} = 500$). Joint public key $pk$ generated via **Distributed / Collective Key Generation (CKG/DKG)** among the hospital committee (no central Key Authority / no trusted dealer).
- **Standardized Division-Free Cross-Multiplication Formula & Threshold Calibration Guardrail:**
  For query vector $\mathbf{q} \in \{0,1\}^L$ ($|\mathbf{q}| \ge 1$), database vector $\mathbf{x}_i \in \{0,1\}^L$ ($|\mathbf{x}_i| \ge 1$), and rational query-time threshold $\tau = \frac{a}{b} \in (0,1] \cap \mathbb{Q}$ ($a,b \in \mathbb{Z}^+$):
  $$J(\mathbf{q}, \mathbf{x}_i) = \frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} \ge \frac{a}{b} \iff Z_i = (a+b)\,\langle \mathbf{q}, \mathbf{x}_i \rangle - a\,(|\mathbf{q}| + |\mathbf{x}_i|) \ge 0$$
  *(Note: Values $1/2, 1/3, 3/4$ in test scripts are illustrative only—NOT a clinical standard nor a "hospital-agreed definition". Never write "threshold agreed by hospitals" in manuscripts; calibrate $\tau = a/b$ empirically via ROC on real data and charge Query Budget $B$ per distinct $\tau$. Also note **Pratapa & Essex, JISA 2024, `doi:10.1016/j.jisa.2024.103861`**, which released a 2-party Boolean decision on squared Euclidean distance over $\le 256$ loci via Okamoto–Uchiyama HE: do not claim 1-bit decision release alone as novel; our novelty is division-free Jaccard on ultra-sparse rare variants + multi-hospital lattice BFV/BGV + noise-flooded decryption-to-shares + MP-SPDZ `edaBits` + Query Budget $B$ & LD analysis).*
- **Multiplicative Depth & Row-Swap Aggregation:** Keep homomorphic evaluation strictly at **Multiplicative Depth = 1**. For $L=8192$ packed across the $2 \times 4096$ BFV/BGV batching matrix, execute `EvalMult(ct_q, ct_x)` followed by $12$ column rotations (`EvalRotate`) **plus $1$ row-swap rotation (`EvalRotateRows`)** so Slot 0 holds the complete inner product $\langle \mathbf{q}, \mathbf{x}_i \rangle$.

## 3. Strict 1-Bit Output, Committee MPC Gate, & Rigorous Entropy Bound
- **Forbidden Leakages:** Never decrypt continuous Jaccard similarity scores, raw intersection count $\langle \mathbf{q}, \mathbf{x}_i \rangle$, or raw Jaccard score offset $Z_i$. Never focus on Mendelian Family Trio filtering (that is PRISM 2025).
- **Step 5 (Distributed Decryption-to-Shares):** The $M$-hospital committee ($M=3$ in Year 1) runs noise-flooded Public Collective Key Switching ($\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$) to convert $\llbracket Z_i \rrbracket$ into additive arithmetic secret shares $\sum_{m=1}^M [Z_i]_m \equiv Z_i \pmod t$.
- **Step 6 (MPC 1-Bit Extraction & Configurable Output Modes):** The hospital committee evaluates $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ in the **MP-SPDZ** framework (Keller, ACM CCS 2020) using `edaBits` mixed-circuit conversion (Escudero et al., CRYPTO 2020) and supports:
  - **Mode A (Default Discovery — 1 Bit per Hospital $B_m = \bigvee_{i \in H_m} b_i$ or Global OR $B_{\text{OR}} = \bigvee_{i=1}^N b_i \in \{0,1\}$):** Hides which individual patient index $i$ matched.
  - **Mode B (Case Follow-up — 1 Bit per Target Patient $b_i \in \{0,1\}$):** Leaks at most $H_2(\alpha) \le 1$ bit of Shannon information about target patient $\mathbf{x}_i$ per query (assuming independent patients), bounded by per-clinician **Query Budget $B \le 20$** so that the **Residual Unrevealed Genomic Entropy Ratio** satisfies $\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{H(\mathbf{X}_i)} \ge 94.6\%–99.2\%$.

## 4. Workspace File Output Rule
- **Claude Code** writes new experimental scripts, CSV logs, and draft reports inside `claude_workspace/`; **Antigravity** maintains canonical root documents in `C:\Users\ubvip\Documents\1 okadai\doctoral\`; `.pptx` and images are made by Claude. **GPT/Codex** reviews code and math read-only and writes reports to `codex_workspace/reviews/`; Claude applies the fixes. Input data: `data/reference/` (panel), `data/raw/` (VCF, gitignored), `data/processed/` (CSV/.npy); results named with `SYNTHETIC`/`REAL` and `_YYYY-MM-DD` (CLAUDE.md §5).
