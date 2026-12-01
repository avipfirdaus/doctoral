# Brief REV4 — Codex: Review independen hasil PR2c (uji MAF + Penjelasan v3 + deck/naskah PR2 v3)

> Dibuat 2026-11-24 oleh koordinator. Pembuat: Claude (thread `G5en3`). Codex = reviewer read-only.
> Brief pembuat: `research_management/task_specs/PR2c_maf_validation_and_v3_revisions.md`. Review sebelumnya: `internal_review/reviews/review_PR2_deck_v1_2026-11-24.md`.

## Yang direview (jangan diubah)
1. `experiments/scripts/maf_validation_check.py` + `experiments/results/maf_validation_REAL_2026-11-24/` (md, json, process_log).
2. `presentations/notes/Penjelasan_Similarity_Search_v3_2026-11-24.md` (bandingkan dengan `_archive/presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md`).
3. `presentations/progress_report/Progress_Report_2_v3_2026-11-24.pptx` (25 slide) + `presentations/notes/Naskah_Progress_Report_2_v3_2026-11-24.md` + generator `presentations/generators/build_progress_report_2_wp1.js`.

## Pertanyaan
A. Kode uji MAF benar? (parsing genotipe, biallelic, AF vs MAF lipat, hitung ulang AC/AF, perbandingan daftar lokus, MAC). Angka di .md cocok .json?
B. Kesimpulan G-a didukung hasil? Klaim "INFO dari sampel yang sama" terbukti?
C. Semua perbaikan wajib REV3 1–6 benar-benar diterapkan (cek per slide dan naskah)? Ada kesalahan baru?
D. Guard 2 baru: syarat −2aw ≤ Z_i ≤ (b−a)w dan max(2aw,(b−a)w) ≤ (t−1)/2 benar? Klaim pembuat bahwa CLAUDE.md §3A salah ("t = 1032193 aman untuk sembarang a/b") benar?
E. Penjelasan v3 menjawab 7 anotasi @avip dengan benar dan mudah dipahami; angka hanya dari experiments/results/; sitasi dari CLAUDE.md §4 atau [PERLU VERIFIKASI].

## Keluaran satu-satunya
`internal_review/reviews/review_PR2c_v1_2026-11-24.md` (Bahasa Indonesia): ringkasan, verdict A–E, temuan KRITIS/PENTING/MINOR dengan lokasi + bukti + saran, daftar perbaikan wajib.
Read-only selain itu; tanpa commit. Sandbox Linux rusak: minta izin escalated seperlunya. Render tidak wajib.
