# REV33 — review independen LEAK2 (kebocoran KH ke pasien rumah sakit lain)

Reviewer read-only; satu-satunya berkas yang ditulis: `internal_review/reviews/review_LEAK2_keyholder_other_hospitals_v1_2026-12-12.md`.
Dibuat 2026-12-12 oleh koordinator; @avip Q64: "Claude menulis, Codex mereview".

Yang direview:
- Brief: `research_management/task_specs/LEAK2_keyholder_other_hospitals.md`
- Skrip: `experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py` (mode `--selftest`, `--crosscheck`)
- Hasil: `experiments/results/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/` (laporan v1 .md, JSON, CSV, `process_log/`)
- PNG `experiments/figures/process_log_2026-12-07/66–68_*`
- Konteks: LEAK1 v2 (`experiments/scripts/leak1_c1_keyholder_leakage_v2.py`, hasil `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/`), review WP6c (`internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md`, Mayor B).

Periksa:
1. Prop. 1 (keunikan dari satu τ: kandidat berjarak (a, a+b); cukup a + b ≥ w_max) dan Prop. 2 (dua τ selalu unik) benar secara matematis.
2. Model ancaman wajar: KH tahu |q| (dari LEAK1), tahu (a+b)c_i − a|x_i| untuk rekam rumah sakit lain; prior w ≤ 500 / maks tier / maks KH sendiri. Partisi rumah sakit sama dengan LEAK1.
3. Rekonstruksi seed 1–19 dari WP1b memakai fungsi WP4a tanpa perubahan; seed 0 cocok dengan ekspor; τ Youden per seed benar.
4. Angka tabel utama dan klaim "0 jawaban unik salah bila nilai sebenarnya di dalam prior" bisa direproduksi. Jalankan ulang bila perlu dengan `nice -n 19`, `OMP_NUM_THREADS=1`, keluaran ke folder sementara (jangan menulis ke repo).
5. Kalimat siap kutip di §7 laporan akurat, tanpa klaim serangan baru, label REAL/SYNTHETIC benar.

Laporan: verdict (TERIMA / TERIMA DENGAN REVISI / TOLAK), Mayor/Minor. Tidak commit, tidak menyunting berkas lain.
