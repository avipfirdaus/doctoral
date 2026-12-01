# Brief REV8 — Antigravity (reviewer): Review independen MAF2 (cek gnomAD v2, REAL)

> Dibuat 2026-11-25 oleh koordinator. Pembuat: Claude (thread `G7g0b`). Kamu reviewer **read-only** (Q11). Tanpa commit; jangan ubah berkas yang direview.

## Yang direview
- `experiments/scripts/maf_external_reference_check_v2.py`, `experiments/scripts/maf_external_reference_v2_summary.py`
- `experiments/results/maf_external_reference_v2_REAL_2026-11-25/` (`.md`, `.json`, `process_log/`)
- Brief pembuat: `research_management/task_specs/MAF2_external_reference_check_v2.md`

## Rujukan
v1: `experiments/scripts/maf_external_reference_check.py`, `experiments/results/maf_external_reference_REAL_2026-11-24/` (+ addendum v1);
review sebelumnya: `internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md`, `review_math_code_v1_2026-11-25.md` (temuan parser), `review_PR2_v4_v1_2026-11-24.md`.
Keputusan @avip: Q14/Q9 lokus tanpa frekuensi gnomAD usable tetap di baseline berlabel `external_unknown`; Q8 jMorp ditunda. Data di `data/raw/` (boleh dibaca, jangan diubah).

## Pertanyaan (verdict + lokasi + bukti)
1. Apakah KRITIS 1 dan PENTING 1–5 review gnomAD v1 sekarang tertangani di kode/hasil? Validasi CHROM/build dan duplikat benar-benar gagal keras / eksplisit?
2. Aturan status per lokus (usable_PASS, found_nonPASS, AN0/missing, not_found → external_unknown) benar dan konsisten antara kode, JSON, .md?
3. Analisis dekat ambang 1% dan tabel silang dua arah: definisi, denominator, uji z (aproksimasi) dan interpretasinya wajar? Klaim "gnomAD sistematis lebih rendah dekat 1%" didukung angka?
4. Angka di .md = JSON (cek sampel ≥ 10 angka termasuk tabel status, dua arah, |x_i| baseline/drop/PASS-only, maks 299). Replikasi 12/12 dan 60/60 sungguh dihitung (bukan diasumsikan)?
5. Klaim yang terlalu kuat (kausal, independensi gnomAD, CC0) atau label REAL/SYNTHETIC yang salah? Hal yang perlu diuji sintetis (duplikat, CHROM salah, REF minor)?

## Keluaran satu-satunya
`internal_review/reviews/review_MAF2_external_reference_v2_v1_2026-11-25.md` (Bahasa Indonesia): ringkasan, verdict 1–5, temuan KRITIS/PENTING/MINOR, daftar perbaikan wajib.
Laporan akhir: path + 3–5 temuan teratas + perintah yang dijalankan.
