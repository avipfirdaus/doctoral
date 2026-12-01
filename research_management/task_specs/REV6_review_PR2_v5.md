# Brief REV6 — Antigravity (reviewer): Review independen PR2 v5 + addendum MAF/gnomAD

> Dibuat 2026-11-24 oleh koordinator. Pembuat: Claude (thread `G5en3`). Kamu berperan sebagai **reviewer read-only** (pengganti Codex,
> keputusan @avip Q11). Jangan menulis naskah/kode dan jangan mengubah berkas yang direview.

## Yang direview
1. `presentations/progress_report/Progress_Report_2_v5_2026-11-24.pptx` (26 slide; sha256 diawali `84940f434499`). Teks: unzip `ppt/slides/slideN.xml`, `ppt/notesSlides/`, `ppt/charts/`.
2. `presentations/notes/Naskah_Progress_Report_2_v5_2026-11-24.md`, `presentations/notes/Penjelasan_Similarity_Search_v5_2026-11-24.md`.
3. `experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL_addendum_v1_2026-11-24.md`,
   `experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL_addendum_v2_2026-11-24.md`.
Generator: `presentations/generators/build_progress_report_2_wp1.js`.

## Sumber kebenaran
- Hasil: `experiments/results/wp1_maf_REAL_2026-11-15/`, `clinvar_chr22_REAL_2026-11-15/`, `maf_validation_REAL_2026-11-24/`, `maf_external_reference_REAL_2026-11-24/` (md + json).
- Review sebelumnya (oleh Codex): `internal_review/reviews/review_PR2_v4_v1_2026-11-24.md` (perbaikan wajib 1–4), `review_maf_external_reference_v1_2026-11-24.md`, `review_PR2c_v1_2026-11-24.md`.
- `CLAUDE.md` §3 (notasi; Guard 2 dan filter MAF dikoreksi 2026-11-24), §4 (sitasi), §7.

## Pertanyaan (verdict SETUJU / SEBAGIAN / TIDAK + lokasi slide/baris)
A. Perbaikan wajib 1–4 REV5 benar-benar diterapkan?
B. Setiap angka di deck/naskah/Penjelasan cocok dengan JSON/MD hasil (sebutkan path)? Label REAL/SYNTHETIC/ilustrasi jelas?
C. Klaim: tidak ada klaim baru untuk Z_i/1 bit; C1 single-key tanpa klaim privasi output; τ parameter kueri; korelasi ≠ uji bias; "tidak ditemukan" ≠ AF 0; Guard 2 sesuai CLAUDE.md §3A.
D. Kesalahan baru atau kontradiksi antar deck, naskah, Penjelasan dan addendum.
E. Apakah deck siap dipresentasikan ke Sensei? Apa yang masih terlalu padat (mis. slide 9)?

## Keluaran satu-satunya
`internal_review/reviews/review_PR2_v5_v1_2026-11-24.md` (Bahasa Indonesia): ringkasan, verdict A–E, temuan KRITIS/PENTING/MINOR dengan lokasi + bukti + saran, daftar perbaikan wajib.
Tanpa commit. Bila izin tulis tertahan, tunggu kartu izin; jangan menulis ke path lain. Laporan akhir: path + 3–5 temuan teratas.
