# REV32 — Independent review of C1 v5 generators

- **Review date:** 2026-12-12
- **Reviewer:** Copilot (independent, read-only except this report)
- **Scope:** `scripts/figures/generate_c1_{figures,tables}_v5.py`, F1 v5 and F2–F4 v4 artifacts, `experiments/results/c1_tables_v5_2026-12-07/`, and the v4-to-v5 diff/tamper checks.

## Verdict

**TERIMA DENGAN REVISI** — 0 critical, 0 major, 1 minor outstanding. The output changes are limited to the intended F1 clarification, math-mode styling, and one JSON key rename. REV31 m3 and m4 are resolved; m5 is only partially resolved because the nested subscript in the unchanged F3 remains 4.61 pt.

## Findings

### Minor — REV31 m5 is partially open: F3 nested subscript remains 4.61 pt

The v5 table generator converts the identified standalone scalar variables in table notes and figure captions to math mode, and the diff check confirms the intended math-only LaTeX changes. However, the figure generator deliberately retains F3 as v4 and enforces byte identity for F2–F4. Consequently, the nested subscript `P` in `r^{n_P}` remains at 4.61 pt in `figures/C1_Cost_per_Query_vs_N_v4_2026-12-07.{svg,pdf,png}`. It is small but legible in the rendered PNG; this is cosmetic, not a correctness issue. To close m5 literally, either explicitly accept this existing minimum as readable or revise/version F3 and rerun its rendering checks.

## Checks and evidence

- **F1 model and layout:** F1 v5 now says all `N` records are encrypted by their respective `M = 3` hospitals under the KH public key, matching the system model in `papers/C1_master_2027/C1_master_v3_2026-12-07.tex`. Visual inspection of the full PNG found no clipped or overlapping text. The PDF has one page, the expected title and creation date, and no `/Author` metadata.
- **Intended-only changes:** `wp6a_c1_numbers_diff_v4_v5_v1.py` passed: 311/312 table cells unchanged; the sole renamed T3 JSON key retains its value; all 321 plotted numbers are unchanged; and the eight noted LaTeX differences are math-mode-only. F2–F4 are byte-identical to their v4 artifacts per the diff check and the recorded generator run.
- **Tamper checks:** `wp6a_internal_code_tamper_v3.py` passed 42/42 expected checks, rejecting internal-code, abbreviation, and table-reference tampering while accepting clean examples.
- **REV31 m3:** Resolved; the Cloud box no longer says the records were uploaded by the KH and now describes encryption/upload by all three hospitals.
- **REV31 m4:** Resolved; the JSON key now says “Paillier hospital per-query small steps,” with its value unchanged. The v3 tamper run completed without unexpected failures.
- **Table generation:** The table generator completed into `/tmp`; its consistency checks passed (936 timing values and the reported formula/input checks), and regenerated Markdown was byte-identical to the existing v5 outputs. The locally available Python lacks Pillow, so the regenerated temporary `.tex` files differ only in width-estimate comments (“not estimated”); this is not a change to the stored v5 outputs.
- **Renderer limitation:** The requested `~/.venvs/doctoral-figures/bin/python` is absent in this review environment, and the available Python lacks CairoSVG/Pillow/fontTools. Therefore, I could not independently rerun the figure renderer here. The repository’s dated process log `experiments/results/c1_tables_v5_2026-12-07/process_log/02_figures_run.txt` records a successful run with the requested venv and the expected 40-box F1 check, along with byte-identical F2–F4 redraws.

## Residual non-blocking note

REV31 m2 remains pending TeX compilation: the recorded T2 width estimate is 508.7 pt against 515.52 pt, but compilation was not available in this review environment. No table content or width-related regression was found.
