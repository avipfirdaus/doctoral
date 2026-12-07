# Master Manuscript (6-Page Anonymous Draft, v2)

## Files in This Folder
- `C1_master_v2_2026-12-07.tex` — 6-page anonymous double-blind master manuscript (`\documentclass[conference]{IEEEtran}`, US Letter, two-column), updated to final `v3` idle-session figures and tables (`2026-12-07`).
- `references_v1_2026-12-07.bib` — BibTeX bibliography (14 verified anchor citations + 5 Crossref/ePrint-checked foundational/dataset citations tagged `[PERLU VERIFIKASI]` in `note`; unchanged from `v1`).
- `README.md` — Compilation instructions, required TeX packages, relative asset links, and pre-submission checklist.
- Archived prior draft: `_archive/papers/C1_master_2027/C1_master_v1_2026-12-07.tex`.

## External Referenced Assets (Not Copied)
The manuscript reads figures and generated LaTeX tables directly from the repository via `\RepoRoot` (resolved automatically to `../..` when compiling inside `papers/C1_master_2027/`, or `.` when compiling from the repository root):
- Vector figures (`PDF`, `v3`):
  - `figures/C1_Architecture_Threat_Model_v3_2026-12-07.pdf` (Fig. 1)
  - `figures/C1_Retrieval_AUC_Youden_v3_2026-12-07.pdf` (Fig. 2)
  - `figures/C1_Cost_per_Query_vs_N_v3_2026-12-07.pdf` (Fig. 3)
  - `figures/C1_Keyholder_Leakage_v3_2026-12-07.pdf` (Fig. 4)
- Generated LaTeX tables and figure captions (`v3`):
  - `experiments/results/c1_tables_v3_2026-12-07/C1_figure_captions.tex` (`\CapCOneFigA`–`\CapCOneFigD`)
  - `experiments/results/c1_tables_v3_2026-12-07/T1.tex` (`\label{tab:c1-t1}`)
  - `experiments/results/c1_tables_v3_2026-12-07/T2.tex` (`\label{tab:c1-t2}`)
  - `experiments/results/c1_tables_v3_2026-12-07/T3.tex` (`\label{tab:c1-t3}`)
  - `experiments/results/c1_tables_v3_2026-12-07/T4.tex` (`\label{tab:c1-t4}`)

## Required TeX Live Packages
Install a standard TeX Live distribution providing:
- `IEEEtran` (`IEEEtran.cls` and `IEEEtran.bst`, typically in `texlive-publishers`)
- `amsmath`, `amssymb` (`texlive-latex-base` / `texlive-fonts-recommended`)
- `booktabs` (`texlive-latex-recommended`) — required by `T1.tex`–`T4.tex`
- `stmaryrd` (`texlive-math-extra` / `texlive-science`) — required by `T1.tex`–`T4.tex` and `C1_figure_captions.tex` for `\llbracket` and `\rrbracket`
- `graphicx`, `cite`, `url`, `microtype` (`texlive-latex-recommended`)

On Ubuntu/Debian:
```bash
sudo apt-get update && sudo apt-get install -y \
  texlive-latex-base texlive-latex-recommended \
  texlive-fonts-recommended texlive-publishers texlive-science
```

## Compilation
Run from `papers/C1_master_2027/`:
```bash
cd papers/C1_master_2027
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v2_2026-12-07.tex
bibtex C1_master_v2_2026-12-07
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v2_2026-12-07.tex
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v2_2026-12-07.tex
```

## Latency Macro Convention (`\lat{...}`)
All inline latency, wall-time, and machine-state numbers in `C1_master_v2_2026-12-07.tex` remain wrapped in `\lat{...}` (`grep -n '\\lat{' C1_master_v2_2026-12-07.tex`) for auditability against `experiments/results/c1_tables_v3_2026-12-07/c1_tables_numbers.json` and `c1_figures_numbers.json`. Never overwrite an existing version in place; create `C1_master_v3_<YYYY-MM-DD>.tex` and move `v2` to `_archive/papers/C1_master_2027/` when superseded.

## Pre-Submission Checklist
- Resolve the five `[PERLU VERIFIKASI]` `note` fields in `references_v1_2026-12-07.bib` after independent review so `[PERLU VERIFIKASI]` does not print in the camera-submitted PDF.
- Fill in `% TODO @avip: AI-use disclosure wording (venue policy)` once the target conference and its double-blind AI-disclosure rule are finalized.
- Verify the compiled PDF has exact page count `<= 6` and zero author metadata (`pdfinfo`).
