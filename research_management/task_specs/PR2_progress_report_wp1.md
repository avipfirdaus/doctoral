# PR2 — Progress Report deck: WP1 (rare-variant / MAF measurement on real 1000G chr22)

**Owner:** Claude (all .pptx and images are Claude's job, CLAUDE.md §6.4).
**Requested by @avip:** 2026-11-18. **Do not commit, push, email or upload** — @avip approves first.

## Goal
One progress-report deck for the supervisor that explains what WP1 did, what it found, and which
decision is needed. Audience: supervisor (Sensei) — crypto background, not a geneticist.

## Output (follow CLAUDE.md §5D naming/versioning)
- Deck: `presentations/progress_report/Progress_Report_2_v1_<YYYY-MM-DD>.pptx`
  (check the folder first; `Progress_Report_1_v1/v2` exist — do not overwrite them).
- Generator: `presentations/generators/` (reuse the style of `build_vcf_understanding_deck.js`
  or the python-pptx generators there; write the versioned name).
- Speaker script: `presentations/notes/Naskah_Progress_Report_2_v1_<YYYY-MM-DD>.md`.
- New charts/figures → `experiments/figures/` (versioned names).
- Language: match `presentations/progress_report/Progress_Report_1_v2_2026-11-10.pptx`
  (open it first and reuse its language, theme and layout); naskah in Bahasa Indonesia.

## Sources (use ONLY these numbers — no invented figures)
- WP1 results (REAL): `experiments/results/wp1_maf_REAL_2026-11-15/vcf_{jpt,eas,all}_filter_measure.{md,csv,json}`, `run_*.txt`
- Process screenshots: `experiments/figures/process_log_2026-11-15/01_*.png`, `05_*`, `06_*`, `07_*`
- Brief: `research_management/task_specs/WP1_vcf_maf_measure.md`; context: CLAUDE.md §3B and §7 (2026-11-15 entries)
- Script: `experiments/scripts/vcf_jpt_filter_measure.py` (run with `--no-export-npy`)

## Content to cover (suggested ~8–10 slides)
1. Why WP1: decide what "rare (MAF < 1%)" means before any encryption benchmark; check Guards 1/2.
2. Data: 1000G Phase 3 chr22 **v5b** (205,612,353 B, MD5 `afdf383a…`), 2,504 samples, GRCh37;
   tiers JPT 104 / EAS 504 / ALL 2,504 (JPT ⊂ EAS → sensitivity test, not replication).
3. Pipeline: 1,103,547 records → 1,055,454 biallelic SNPs → polymorphic 155,475 / 304,669 / 1,051,673
   → 4 filters (A1 EAS_AF<0.01, A2 AF<0.01, B in-sample <1%, C in-sample ≤2%) → L ∈ {4096, 8192} → carrier 0/1.
4. Main table: median |x_i| per tier × filter × L (from the .md files) — make a chart.
5. Guard 2: max |x_i| = 238 < w_max 500 in every case → t = 65537 already safe; t = 1032193 safe.
6. Guard 1: empty vectors only in ALL at L=4096 (1–26); none in JPT/EAS (C1 tiers).
7. Finding: EAS A1 ≡ B, ALL A2 ≡ B (INFO AF computed from the same samples).
   |x_i| depends strongly on the panel-L selection rule.
8. Decision needed (gate a): proposal JPT/EAS → A1 `EAS_AF<0.01`, ALL → A2 `AF<0.01`; panel-L rule must reserve slots for ClinVar spike-in loci.
9. Next steps: numpy carrier matrix `data/processed/*.npy`; WP4a (spike-in + ROC + τ calibration); BFV benchmark on REAL data (still SYNTHETIC now).
10. Appendix: process screenshots 01, 05–07.

## Out of scope
ClinVar availability results (now in `experiments/results/clinvar_chr22_REAL_2026-11-15/`) are WP4a material —
at most one "next step" mention, no detailed slides. No IACR/venue content.

## Rules
- Label results REAL; no claim of novelty for the Z_i offset; never write "threshold agreed by hospitals".
- No AI/tool names in new paths (§5D.7).
- Render every slide to an image and check for overflow/overlap before finishing.
- Report back: file paths, slide list, anything unclear. Do not edit CLAUDE.md — propose §7 lines instead.
