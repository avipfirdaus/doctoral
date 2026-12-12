# Master Manuscript (6-Page Anonymous Draft, v3)

## Files in This Folder
- `C1_master_v3_2026-12-07.tex` -- 6-page anonymous double-blind master manuscript (`\documentclass[conference]{IEEEtran}`, US Letter, two-column), revised to incorporate independent review revisions, the shared-variant baseline analysis, and the measured key-holder leakage on other hospitals' records; reads `v5` tables/captions and Fig. 1 `v5`, Figs. 2--4 `v4` (`2026-12-07`).
- `references_v2_2026-12-07.bib` -- BibTeX bibliography (all 19 verified entries anchored in project bibliography; `[PERLU VERIFIKASI]` tags removed; `jagadeesh2019` preprint DOI locator included).
- `README.md` -- Compilation instructions, required TeX packages, relative asset links, and pre-submission checklist.
- Archived prior files: `_archive/papers/C1_master_2027/{C1_master_v1_2026-12-07.tex, C1_master_v2_2026-12-07.tex, references_v1_2026-12-07.bib}`.

## External Referenced Assets (Not Copied)
The manuscript reads figures and generated LaTeX tables directly from `../..` relative to `papers/C1_master_2027/`:
- Vector figures (`PDF`; Fig. 1 `v5`, Figs. 2--4 `v4`):
  - `figures/C1_Architecture_Threat_Model_v5_2026-12-07.pdf` (Fig. 1)
  - `figures/C1_Retrieval_AUC_Youden_v4_2026-12-07.pdf` (Fig. 2)
  - `figures/C1_Cost_per_Query_vs_N_v4_2026-12-07.pdf` (Fig. 3)
  - `figures/C1_Keyholder_Leakage_v4_2026-12-07.pdf` (Fig. 4)
- Generated LaTeX tables and figure captions (`v5`):
  - `experiments/results/c1_tables_v5_2026-12-07/C1_figure_captions.tex` (`\CapCOneFigA`--`\CapCOneFigD`)
  - `experiments/results/c1_tables_v5_2026-12-07/T1.tex` (`\label{tab:c1-t1}`)
  - `experiments/results/c1_tables_v5_2026-12-07/T2.tex` (`\label{tab:c1-t2}`)
  - `experiments/results/c1_tables_v5_2026-12-07/T3.tex` (`\label{tab:c1-t3}`)
  - `experiments/results/c1_tables_v5_2026-12-07/T4.tex` (`\label{tab:c1-t4}`)

## Required TeX Live Packages
Install a standard TeX Live distribution providing:
- `IEEEtran` (`IEEEtran.cls` and `IEEEtran.bst`, typically in `texlive-publishers`)
- `amsmath`, `amssymb` (`texlive-latex-base` / `texlive-fonts-recommended`)
- `booktabs` (`texlive-latex-recommended`) -- required by `T1.tex`--`T4.tex`
- `stmaryrd` (`texlive-math-extra` / `texlive-science`) -- required by `T1.tex`--`T4.tex` and `C1_figure_captions.tex` for `\llbracket` and `\rrbracket`
- `graphicx`, `cite`, `url`, `microtype` (`texlive-latex-recommended`)

On Ubuntu/Debian:
```bash
sudo apt-get update && sudo apt-get install -y \
  texlive-latex-base texlive-latex-recommended \
  texlive-fonts-recommended texlive-publishers texlive-science
```

## Compilation (Run Inside `papers/C1_master_2027/` Only)
Because `\bibliography{references_v2_2026-12-07}` and `\RepoRoot` (`../..`) resolve relative to the manuscript directory, always compile from `papers/C1_master_2027/`:
```bash
cd papers/C1_master_2027
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v3_2026-12-07.tex
bibtex C1_master_v3_2026-12-07
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v3_2026-12-07.tex
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v3_2026-12-07.tex
```

## Latency Macro Convention (`\lat{...}`)
Inline latency, wall-time, and machine-state numbers in `C1_master_v3_2026-12-07.tex` remain wrapped in `\lat{...}` (`grep -n '\\lat{' C1_master_v3_2026-12-07.tex`) for auditability against `experiments/results/c1_tables_v5_2026-12-07/c1_tables_numbers.json` and `c1_figures_numbers.json`. Never overwrite an existing version in place; create `C1_master_v4_<YYYY-MM-DD>.tex` and move `v3` to `_archive/papers/C1_master_2027/` when superseded.

## Pre-Submission Checklist
- Fill in `% TODO: AI-use disclosure wording (venue policy)` once the target conference and its double-blind AI-disclosure rule are finalized.
- Verify the compiled PDF has exact page count `<= 6` (the 2026-12-12 patch added about 30 words of body text against an estimated 0.1--0.2 page margin), no `Overfull \hbox` on `T2` (`508.7 pt` estimated width), Roman table cross-references (`TABLE I`--`TABLE IV`), and zero author metadata (`pdfinfo`).
