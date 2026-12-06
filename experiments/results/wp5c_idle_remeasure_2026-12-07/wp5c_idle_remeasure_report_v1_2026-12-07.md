# WP5c — Idle re-measurement of BFV + Paillier latency in one session, C1 generators v3 (2026-12-07)

**Label:** REAL 1000G chr22 background (WP1b) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0). Controlled benchmark, not clinical data.
Brief: `research_management/task_specs/WP5c_idle_latency_remeasure.md` (coordinator revision 2026-12-07: idle = no active swapping (si/so ≈ 0) and MemAvailable ≥ 8 GiB; idle swap pages allowed and recorded; governor not changed, no sudo).
Scheduled independent review: REV30. Not committed.

## 1. What was run (same scripts, same arguments)

| Step | Script (sha256 unchanged vs 2026-12-06) | Output |
|---|---|---|
| BFV | `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py` (args identical to the v4 run except `out_dir`) | `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/…_v4_2026-12-07.*` |
| Paillier | `experiments/scripts/wp4b_paillier_final.py` (sha256 `2d7f6018…`, = 2026-12-06), args identical except `out_dir`, via `wp5c_paillier_idle_wrapper_v1.py run` | `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/…_v1_2026-12-07.*` |
| Paillier report | `experiments/scripts/wp4b_paillier_report_v2.py` via `wp5c_paillier_idle_wrapper_v1.py report` | `…_v2_2026-12-07.{json,md}` |
| Verifiers | `wp4_raw_data_verify_v2.py`, `wp4b_paillier_raw_verify_v2.py` | `process_log/03_…`, `process_log/04_…` |
| Comparison | `experiments/scripts/wp5c_compare_idle_vs_2026-12-06_v1.py` | `wp5c_latency_comparison_v1_2026-12-07.{csv,md}` (this folder) |
| Generators | `scripts/figures/generate_c1_tables_v3.py`, `generate_c1_figures_v3.py` | `experiments/results/c1_tables_v3_2026-12-07/`, `figures/C1_*_v3_2026-12-07.{svg,pdf,png}` |

**Cross-check choice (coordinator 2026-12-07):** the Paillier run is cross-checked against the **idle BFV run of the same session**
(`BFV_V4_JSON` and the report's `BFV_TRANSCRIPT` point to the 2026-12-07 files). `wp4b_paillier_final.py` and `wp4b_paillier_report_v2.py`
hard-code these two path constants, so a wrapper (`experiments/scripts/wp5c_paillier_idle_wrapper_v1.py`) loads each canonical script from
its own file (its `script_sha256` stays the canonical one), replaces only that constant and calls `main()`; sidecars
`wp5c_wrapper_run.json` / `wp5c_wrapper_report.json` record the constants before/after. For the report the wrapper also replaces the fixed
`machine_comparison["note"]` sentence (written for two runs on different days; the old text is kept as `note_template_2026_12_06`).

## 2. Machine conditions (1-min samples: `process_log/machine_samples_during_*.tsv`, sampler `experiments/scripts/wp5c_machine_state_sample_v1.sh`)

| | BFV 2026-12-06 | Paillier 2026-12-06 | **BFV 2026-12-07** | **Paillier 2026-12-07** |
|---|---|---|---|---|
| Time | 15:51 JST, wall 2066 s | from 17:44 JST, wall 12263 s | 01:11–01:45 JST, wall 2058 s | 01:46–05:11 JST, wall 12274 s |
| Swap in use at start | 8 GiB (**full**, 268 KiB free) | 1.36 GiB | 1.36 GiB (idle pages) | 1.36 GiB (idle pages) |
| Swap traffic (vmstat si/so) | not sampled | not sampled | 0/0 in 34 of 35 samples; one sample si = 8 KiB/s | 0/0 in 205 of 205 samples |
| MemAvailable (GiB) | 11.4–11.5 | 19.9–20.1 | 19.6–19.7 (sampler min 19.56) | 19.9–20.0 (sampler min 19.81) |
| 1-min load (per-config start/end; incl. the benchmark ≈ 1.0) | 0.79–2.04 | 1.39–1.84 | 0.81–2.38 (sampler max 2.95, other desktop sessions) | 1.44–1.87 (sampler max 3.14) |
| Process CPU / wall, ru_majflt | 99.92 %, 0 | 99.94 %, 0 | 99.92 %, 0 | 99.92 %, 0 |
| Governor | powersave | powersave | powersave | powersave |

Before the runs: `uptime`, `free`, `swapon`, `vmstat`, `top` in `process_log/01_machine_state_before.txt` of each run folder. Other load: the
Ghostex desktop UI (~30–64 % of one core) and other agent sessions (no build or benchmark). Governor stays powersave (no sudo).

## 3. Correctness and verification

- BFV: exit 0; 0 mismatch Z/bit for every (tier, L, t, τ); all 23 overall checks PASS; `wp4_raw_data_verify_v2.py`: **RESULT: ALL PASS**.
- Paillier: exit 0; 0 mismatch vs plaintext and vs the idle BFV run; every BFV row matched exactly once; all 18 checks PASS;
  `wp4b_paillier_raw_verify_v2.py`: 48 PASS, **VERIFY PASS** (includes the BFV cross-check from the BFV raw_pairs file itself).
- Inputs unchanged (SHA-256 before = after) in both runs.

## 4. Latency: new vs 2026-12-06 (`wp5c_latency_comparison_v1_2026-12-07.md`, 402 rows)

|Δ mean| per (tier, L, t, operation): median 0.35 %, max 11.76 %. Per main operation (min / median / max of Δ mean over configurations):

| Operation | Δ mean |
|---|---|
| BFV server eval per pair | −0.88 / −0.14 / +0.29 % |
| BFV query encrypt | −0.67 / −0.24 / +0.48 % |
| BFV binary check k = 3 | −0.78 / −0.12 / +0.34 % |
| BFV decrypt Z | −0.84 / −0.16 / +0.51 % |
| Paillier RS eval per pair | −0.80 / +0.08 / +0.83 % |
| Paillier clinician r^N offline per query | −0.29 / +0.07 / +0.44 % |
| Paillier re-randomisation r^N offline per record | −0.06 / +0.19 / +0.34 % |
| Paillier clinician decrypt Z | −0.36 / +0.26 / +0.85 % |

The only rows above ±5 % are sub-microsecond operations (`rs_norm_pow_a_primary_ms`, ≈ 0.0035 ms) and `rs_gcd_check_ms` (≈ 0.03 ms).
Paillier key generation (random primes, 5 reps, std ≈ 60–70 ms) is 158 → 119 ms mean (T3 Part A), within its spread.
**Conclusion:** the swap-full condition of the 2026-12-06 BFV run did not measurably change the single-thread latencies.

T3 Part B (s per query, N = all records, N × mean), 2026-12-06 (v2) → 2026-12-07 (v3):

| Tier, L | N | BFV online | BFV + dec | Paillier online | Paillier + dec | r^{n_P} single-use | Paillier total |
|---|---|---|---|---|---|---|---|
| JPT 4096 | 104 | 2.46 → 2.46 | 2.52 → 2.53 | 0.100 → 0.099 | 0.85 → 0.85 | 107.4 → 107.1 | 108.2 → 107.9 |
| JPT 8192 | 104 | 2.60 → 2.60 | 2.66 → 2.67 | 0.186 → 0.186 | 0.94 → 0.95 | 211.3 → 210.9 | 212.3 → 211.8 |
| EAS 4096 | 504 | 11.54 → 11.51 | 11.86 → 11.83 | 0.154 → 0.155 | 3.81 → 3.84 | 117.3 → 117.7 | 121.1 → 121.6 |
| EAS 8192 | 504 | 12.14 → 12.14 | 12.46 → 12.45 | 0.255 → 0.256 | 3.92 → 3.91 | 221.8 → 222.8 | 225.7 → 226.7 |
| ALL 4096 | 2,478 | 56.19 → 55.99 | 57.72 → 57.52 | 0.434 → 0.432 | 18.36 → 18.41 | 167.8 → 167.7 | 186.1 → 186.1 |
| ALL 8192 | 2,503 | 60.13 → 59.78 | 61.68 → 61.33 | 0.673 → 0.679 | 18.91 → 18.93 | 272.3 → 272.5 | 291.2 → 291.5 |

## 5. Generators v3 (changes vs v2; for REV30)

1. `VERSION = "v3"` (output names); figures v3 imports tables v3. Inputs passed by argument: `--bfv-json`, `--bfv-timing` (idle BFV run),
   `--paillier-json` (idle Paillier v2 JSON); WP1b, WP4a, strict-mode BFV JSON (release counts only) and LEAK1 inputs unchanged (2026-12-06).
   Built-in consistency checks: BFV timing CSV = JSON (936 values), BFV median formula, Paillier N × mean = v2 report — all "checked".
2. **Idle criterion of the timing runs replaced** (`machine_conditions`). v2: "not idle" if swap in use > 0.5 GiB or 1-min load > 1.0 — the
   load includes the single-thread benchmark itself, and idle swap pages were accepted by the coordinator. v3 (coordinator's revised brief):
   "not idle" if MemAvailable < 8 GiB, swap full (SwapFree < 1 GiB), swap in use changed by > 0.05 GiB during the run, any major page fault of
   the benchmark process, or process CPU time / wall < 99 %. Negative control: v3 on the 2026-12-06 inputs still prints "not idle … BFV: swap
   full … to be re-measured". With the idle inputs the sentence is now: "Neither run showed memory pressure, swap traffic or CPU contention:
   … process CPU time / wall 99.92 / 99.92 %; the 1-min load average includes the benchmark itself." **"to be re-measured" is gone** from all
   .tex/.md outputs.
3. Manuscript text without internal codes: T1 "panel salt WP1b-panel-v1" → "panel chosen by a fixed label-free rule"; T2 "not stored by
   WP4a v2" → "not stored in the plaintext evaluation"; T4 "(WP4 v4 JSON, guard2_table)" → "(BFV run, Guard 2 table)"; caption F1 and the
   F1 box "C1 single-key …" → "Single-key BFV …"; figure titles (SVG `<title>`, PDF/PNG Title) without "C1"; caption .tex comment lines no
   longer carry figure file names (they stay in the .md). New `need_no_internal_codes` (regex `WP[0-9]|REV[0-9]|PATCH[0-9]|LEAK1|C1`) stops a
   run on every .tex (comments included), every caption and every SVG. Tamper test `experiments/scripts/wp5c_internal_code_tamper_v1.py`:
   6/6 coded strings stopped, 3/3 clean strings pass, 9/9 output files clean.
4. Two runs identical: run 2 into scratch dirs; every .tex/.md and every SVG/PDF/PNG byte-identical; the numbers JSONs equal except the
   recorded output paths.

sha256 (generators): tables v3 `1c54733fcf9ea587…`, figures v3 `4034fcc3a40e1aab…`. Outputs (first 16 hex): T1.tex `25c5ceaa2413df8d`,
T2.tex `4e2174d7e82d8e4c`, T3.tex `28fb91f5a82a96cb`, T4.tex `c53d034e5ad852ef`, C1_figure_captions.tex `976fc54f96086687`;
F1 pdf `9ba8c69dbab1a653`, F2 pdf `cbb2830e596c691d`, F3 pdf `f3f0714cb66c8648`, F4 pdf `c0070c32bc7ccf97` (full list in the transcripts
`process_log/07_…`, `08_…` and the numbers JSONs).

## 6. Open points

- Governor stays `powersave` (frequency not fixed; no sudo); swap 1.36 GiB of idle pages was present in both runs.
- The Paillier v2 report template (`wp4b_paillier_report_v2.py`, not edited) still prints fixed sentences written for 2026-12-06:
  §5 heading "Separate runs, different machine state (REV28 M1)", §9 "BFV v4 and Paillier are separate runs with different swap/memory
  state", §11 the smoke-subset provenance (no smoke subset exists in the idle folder). All numbers in those sections are computed from the
  2026-12-07 JSONs; only the JSON `note` was replaced. This report supersedes those sentences for the idle run.
- Figure file names keep the `C1_` prefix (`figures/C1_*_v3_2026-12-07.*`), as the brief specifies; an `\includegraphics` path in the LaTeX
  source would therefore contain "C1".
- v2 outputs (`c1_tables_v2_2026-12-07/`, `figures/C1_*_v2_2026-12-07.*`) stay in place until REV30 accepts v3; then propose `_archive/`.
- The BFV transcript header line appears twice (`02_wp4_run_v4_idle.txt`; behaviour of `terminal_capture_v2.py`, no effect on data).
