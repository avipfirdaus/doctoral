# Master Manuscript (6-Page Anonymous Draft, v6)

## Files in This Folder
- `C1_master_v6_2026-12-13.tex` -- 6-page anonymous double-blind master manuscript (`\documentclass[conference]{IEEEtran}`, US Letter, two-column). v6 is a text patch of v5: the three tiers are described as nested population tiers with no causal claim from tier differences, and two captions are completed; result numbers unchanged.
- `references_v4_2026-12-13.bib` -- BibTeX bibliography (same 19 entries; braced surname `{Al Badawi}`, ePrint URL restored).
- `README.md` -- Compilation instructions, required TeX packages, relative asset links, and pre-submission checklist.
- Archived prior files: `_archive/papers/C1_master_2027/{C1_master_v1_2026-12-07.tex .. C1_master_v5_2026-12-13.tex, references_v1_2026-12-07.bib .. references_v3_2026-12-13.bib}`.

## External Referenced Assets (Not Copied)
The manuscript reads figures, captions and generated LaTeX tables directly from `../..` relative to `papers/C1_master_2027/`:
- Vector figures (`PDF`, all `v6`, from `scripts/figures/generate_c1_figures_v6.py`; `generate_c1_figures_v7.py` redraws them byte-identically and writes the current captions):
  - `figures/C1_Architecture_Threat_Model_v6_2026-12-13.pdf` (Fig. 1)
  - `figures/C1_Retrieval_AUC_Youden_v6_2026-12-13.pdf` (Fig. 2)
  - `figures/C1_Cost_per_Query_vs_N_v6_2026-12-13.pdf` (Fig. 3)
  - `figures/C1_Keyholder_Leakage_v6_2026-12-13.pdf` (Fig. 4)
- Figure captions: `experiments/results/c1_figures_v7_2026-12-13/C1_figure_captions.tex` (`\CapCOneFigA`--`\CapCOneFigD`)
- Generated LaTeX tables (`v5`): `experiments/results/c1_tables_v5_2026-12-07/T1.tex`--`T4.tex` (`\label{tab:c1-t1}`--`\label{tab:c1-t4}`)

## Required TeX Live Packages
Install a standard TeX Live distribution providing:
- `IEEEtran` (`IEEEtran.cls` and `IEEEtran.bst`, typically in `texlive-publishers`)
- `amsmath`, `amssymb` (`texlive-latex-base` / `texlive-fonts-recommended`)
- `booktabs` (`texlive-latex-recommended`) -- required by `T1.tex`--`T4.tex`
- `stmaryrd` (`texlive-math-extra` / `texlive-science`) -- required by `T1.tex`--`T4.tex` and `C1_figure_captions.tex` for `\llbracket` and `\rrbracket`
- `graphicx`, `cite`, `url`, `microtype`, `etoolbox` (`texlive-latex-recommended`)

On Ubuntu/Debian:
```bash
sudo apt-get update && sudo apt-get install -y \
  texlive-latex-base texlive-latex-recommended \
  texlive-fonts-recommended texlive-publishers texlive-science
```

## Compilation (Run Inside `papers/C1_master_2027/` Only)
Because `\bibliography{references_v4_2026-12-13}` and `\RepoRoot` (`../..`) resolve relative to the manuscript directory, always compile from `papers/C1_master_2027/`:
```bash
cd papers/C1_master_2027
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v6_2026-12-13.tex
bibtex C1_master_v6_2026-12-13
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v6_2026-12-13.tex
pdflatex -interaction=nonstopmode -halt-on-error C1_master_v6_2026-12-13.tex
```

## Latency Macro Convention (`\lat{...}`)
Inline latency, wall-time, and machine-state numbers in `C1_master_v6_2026-12-13.tex` remain wrapped in `\lat{...}` (`grep -n '\\lat{' C1_master_v6_2026-12-13.tex`) for auditability against `experiments/results/c1_tables_v5_2026-12-07/c1_tables_numbers.json` and `experiments/results/c1_figures_v7_2026-12-13/c1_figures_numbers.json`. Never overwrite an existing version in place; create `C1_master_v7_<YYYY-MM-DD>.tex` and move `v6` to `_archive/papers/C1_master_2027/` when superseded.

## Pre-Submission Checklist
- Check the AI-use disclosure wording against the chosen venue's policy.
- Compiled check (2026-12-13, pdfLaTeX + BibTeX): 6 pages including the disclosure, no overfull boxes or unresolved references, empty PDF Author field, part of the right column of page 6 still free.
