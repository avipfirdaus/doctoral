# REV32 — review independen generator C1 v5 (2026-12-07)

Reviewer read-only (Codex; sebelumnya ditujukan ke Antigravity, diganti per Q64 2026-12-12); satu-satunya berkas yang ditulis: `internal_review/reviews/review_C1_generators_v5_v1_2026-12-07.md`.

Yang direview:
- `scripts/figures/generate_c1_figures_v5.py`, `scripts/figures/generate_c1_tables_v5.py` (bandingkan dengan `_v4`)
- `figures/C1_Architecture_Threat_Model_v5_2026-12-07.{svg,pdf,png}` vs v4
- `experiments/results/c1_tables_v5_2026-12-07/` vs `c1_tables_v4_2026-12-07/`
- `experiments/scripts/wp6a_c1_numbers_diff_v4_v5_v1.py`, `experiments/scripts/wp6a_internal_code_tamper_v3.py`, PNG `experiments/figures/process_log_2026-12-07/61–65_*`

Acuan: `internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md` (F1), `internal_review/reviews/review_WP6a_baseline_generators_v4_v1_2026-12-07.md` (REV31 m3–m5), naskah `papers/C1_master_2027/C1_master_v3_2026-12-07.tex` baris ~91 (model sistem).

Periksa:
1. Teks kotak Cloud F1 v5 sesuai model sistem naskah (M = 3 rumah sakit mengenkripsi rekamnya sendiri di bawah pk KH); tidak ada teks terpotong/bertumpuk; PDF tanpa Author; tanpa nama alat/agen/kode internal.
2. Angka tabel/gambar v5 identik dengan v4 (hanya perubahan yang disengaja: kunci JSON "hospital", gaya math di catatan tabel). Jalankan sendiri skrip diff dan tamper bila perlu dengan `nice -n 19` dan `OMP_NUM_THREADS=1` (venv `~/.venvs/doctoral-figures` untuk gambar); jangan menulis ke folder repo.
3. REV31 m3–m5 benar-benar tuntas; tidak ada regresi.

Laporan: verdict (TERIMA / TERIMA DENGAN REVISI / TOLAK), Mayor/Minor. Tidak commit.
