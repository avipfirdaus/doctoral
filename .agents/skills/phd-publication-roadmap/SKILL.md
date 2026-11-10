---
name: phd-publication-roadmap
description: Systematic Literature Review (SLR 2021-2026), 6 Research Gaps, and 3-Year PhD Publication Roadmap (C1-C2 Conferences & J1-J3 Scopus Q1 Journals) for @avip at Okayama University. Activate when drafting papers, slides, diagrams, literature reviews, or supervisor reports.
---

# PhD Publication Roadmap & SLR Alignment Skill

## 1. Core Positioning Against Verified SOTA (2021–2026)
Always position our work against the verified core literature:
1. **PRISM (*Akkaya, Erdoğmuş, & Akgün, Bioinformatics, Vol. 41, Issue 10, Oct 2025, `btaf468`, doi:10.1093/bioinformatics/btaf468*):** Uses Threshold BFV in OpenFHE + `MUL-IN`/`ADD-IN` encoding ($17\times$–$22\times$ speedup), but is restricted to **locus-by-locus Mendelian inheritance filtering (recessive, dominant, *de novo* across family trios and affected/unaffected cohorts)** and cannot compute pairwise multi-locus Jaccard set similarity or 1-bit MPC thresholding across hospitals.
2. **FAMHE (*Froelicher et al., Nature Comm. 2021, 12, 5910*) & *Geva et al., PNAS, Vol. 120, No. 33, e2304415120, Aug 2023* & *Sav et al., Genome Research 2022*:** Establish multi-hospital CKG/CKS and noise flooding ($\sigma_{\text{flood}} \ge 2^{40}\sigma_{\text{RLWE}}$), but target **macro-level cohort statistics** (Kaplan-Meier, regression, GWAS), not patient-level rare-variant similarity search.
3. **PGSSQ GE-Tree (*Gong et al., IEEE TDSC, Vol. 22, Issue 6, pp. 6058–6073, 2025, doi:10.1109/TDSC.2025.3580140*):** Achieves sub-linear $\mathcal{O}(\log N)$ search via symmetric SSE + GE-Tree, but relies on a **single-owner symmetric key** and leaks search patterns, tree traversal paths, and distance scores.
4. **Multi-Key FHE (*Namazi, Farahpoor, Ayday, & Pérez-González, Bioinformatics, Vol. 41, Issue 3, Mar 2025, `btae754`, doi:10.1093/bioinformatics/btae754*):** Suffers from ciphertext & relinearization expansion across $M$ hospitals and outputs raw distance scores.
5. **LD & Beacon Reconstruction Attacks (*Shringarpure & Bustamante, AJHG 2015*; *von Thenen et al., Bioinformatics 2019*; *Ayoz, Ayday, & Cicek, PoPETs 2021(3), 28–48, doi:10.2478/popets-2021-0036*; *Saleem, Cicek, & Sav, Bioinformatics, Vol. 41, Issue 6, Jun 2025, `btaf273`, doi:10.1093/bioinformatics/btaf273*; *Saleem & Sav, Turkish J. Elec. Eng. Comp. Sci., 34(2), 214–233, 2026, doi:10.55730/1300-0632.4171*):** Prove that summary statistics + LD reconstruct genomes ($F_1 \approx 0.70$–$0.714$); in similarity search, raw score perturbation recovers individual alleles in 2 queries, which then feed into LD reconstruction.

## 2. Publication Trajectory (Mandatory Year 1 = 1C + 1J PUBLISHED; C2/J2/J3 = Years 2–3 Extension)
- **C1 (Mandatory Year 1 Conf — Submit Jan 29, 2027):** *IEEE ICCE-TW 2027* (**Verified CFP (`icce-tw.org`):** 2-Page Paper Deadline **Jan 29, 2027**, Notification **Apr 1, 2027**, Camera-Ready **May 20, 2027**, Conf **May 31 – Jun 2, 2027** in Penghu, Taiwan; Backups: *IEEE EMBC 2027* [Jan 24 / Apr 23], *ITC-CSCC 2027* [Feb–Mar])
  - **Clean Scope (Single-Key Only, No MPC):** Division-free Jaccard cross-multiplication $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$ in single-key SIMD BFV/BGV (Depth 1, $t=1032193$, $|\mathbf{q}|,|\mathbf{x}_i| \ge 1$) + 1 single-key latency table on 1000 Genomes Phase 3 Chr 22 (**Tier 1a `JPT` $N=104$** & **Tier 1b `EAS` $N=504$**, $L \in \{4096, 8192\}$).
- **J1 (Mandatory Year 1 Scopus Q1 — Submit by Month 6 [Mar 2027], Published Month 11–12 [Aug–Sep 2027]):** *IEEE Access* (Primary Fast-Track Q1) / *Bioinformatics* (Q1) / *IEEE JBHI* (Q1) / *Computers in Biology and Medicine* (Q1)
  - **Clean Scope (>70% New over C1):** Full **3-Hospital (`3-of-3` Additive Multiparty) BFV/BGV** + Hybrid FHE-to-MPC 1-bit output (`edaBits` MSB extraction in 3-party MP-SPDZ supporting Mode A & Mode B), Residual Unrevealed Entropy bound & Query Budget $B \le 20$, and fair LAN vs. WAN benchmark against pure 3-party `MP-SPDZ` across the **3-Tier 1000G Phase 3 + NCBI ClinVar Dataset (`N=104 JPT`, `N=504 EAS`, `N=2,504 Full 1000G` across 3 hospitals, plus LD-resampled `N=10,000`)**.
- **C2 (Year 2 Extension Conf — Submit Month 15–17):** *IEEE BIBM 2027/2028* / *APBC 2028* / *RECOMB*
  - Scope: Oblivious MinHash LSH blocking with static dummy bucket padding ($B_{\max}$) for sub-linear $\mathcal{O}(N/B_{\text{buckets}})$ biobank search ($N=10,000$–$100,000$).
- **J2 (Year 2/3 Extension Scopus Q1 — Submit Month 21–22, Published Month 25–27):** *IEEE Access* (Q1) / *IEEE TDSC* (Q1) / *IEEE JBHI* (Q1) / *JAMIA* (Q1)
  - Scope: Upgrades from `3-of-3` additive to **fault-tolerant $t$-of-$M$ Shamir Threshold FHE** ($M=5$ to $10$ hospitals, tolerating offline hospitals) over WAN + Private Variant Set Alignment.
- **J3 (Scopus Q1 Journal #3 — Year 3, Submit Month 26–28, Published Month 31–33):**
  - *Option J3-A (PRISMA Survey / SoK):* *IEEE Access* (Q1) / *Briefings in Bioinformatics* (Q1) / *Computers in Biology and Medicine* (Q1).
  - *Option J3-B (Malicious Security Extension):* Lattice ZK-PoK of Query Well-Formedness ($q_j(q_j-1)=0$ and $1 \le |\mathbf{q}| \le w_{\max}$) + Dynamic LD-Aware Privacy Budget in *IEEE Access* (Q1) / *IEEE TIFS* (Q1).

## 3. Workspace File & Artifact Hygiene (Synchronized Rule)
- **Claude Code:** Save newly generated scripts, benchmark logs, and intermediate figures in `C:\Users\ubvip\Documents\1 okadai\doctoral\claude_workspace\` (`scripts/`, `outputs/`, `figures/`) unless explicitly instructed by `@avip` to edit/overwrite a root canonical file.
- **Antigravity:** Save and update canonical root documents (Markdown) and `papers/` in `C:\Users\ubvip\Documents\1 okadai\doctoral`. **All `.pptx` presentations and all images/diagrams (PNG/SVG, `presentations/`, `figures/`) are made by Claude** (decided 2026-11-10).
- **GPT / Codex:** Independent reviewer; reports only in `codex_workspace/reviews/`. Manuscripts live in `papers/` (Antigravity). Orchestration briefs and status: `orchestration/` (see `AGENTS.md`). The Windows path above is the Windows clone; on the Linux clone the repo root is `/home/vipkas/Documents/doctoral` (synced via git). Slides (Claude) go to `presentations/`, diagrams (Claude) to `figures/`; versioned names `<Topic>_v<N>_<YYYY-MM-DD>` and superseded files to `_archive/` (CLAUDE.md §5).
