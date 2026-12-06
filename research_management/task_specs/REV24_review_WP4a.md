# REV24 — Review independen WP4a (similarity plaintext, ROC, kalibrasi τ), 2026-12-06

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/WP4a_plaintext_similarity_roc_tau.md`; skrip `experiments/scripts/wp4a_plaintext_similarity.py`;
hasil `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/` (md, json, csv); bahan WP4 `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/`
(`rows_*.tsv`, `reserved_cols_*.tsv`; `*.npy` boleh dibaca dengan numpy); grafik `experiments/figures/wp4a_roc_primary_SYNTHETIC_v1_2026-12-06.png`.
**Keluaran:** satu berkas baru `internal_review/reviews/review_WP4a_plaintext_v1_2026-12-06.md`. Jangan ubah berkas lain. Tidak commit/push.

## Periksa
1. **Kepatuhan pada keputusan** (brief §Keputusan): PLA2G6 k = 4, heterogenitas alel M/m, ablation; 20 kasus/tier, split 50/50 per ID sampel, ≥ 10 seed;
   **tidak ada sampel uji JPT di kalibrasi EAS/ALL** (cek sendiri dari `rows_*.tsv` / csv kasus); Jaccard tingkat varian saja; matriks REAL tidak ditimpa
   (bandingkan SHA-256 dengan `data/processed/wp1b_carrier_REAL_2026-12-01/manifest_REAL.json`).
2. **Kebenaran kode:** pembentukan pasangan (tanpa pasangan diri, satu split), AUC/AUPRC, pemilihan τ hanya dari split kalibrasi (tanpa kebocoran uji),
   Guard 2 max(2aw,(b−a)w) ≤ (t−1)/2 dengan w = 500, cek 0-mismatch I(Z ≥ 0) vs J ≥ a/b, penanaman OR tanpa mengubah latar REAL, Guard 1.
   Jalankan ulang sebagian (mis. 2–3 seed atau `--selftest` bila ada) dan cocokkan angka dengan md/json.
3. **Metodologi:** apakah plafon TPR ≈ 0,83 (1/6 pasangan kasus–kasus tanpa lokus bersama) benar secara hitungan; apakah kontrol "norma saja" valid;
   ketidakstabilan τ antar seed dan cara melaporkannya; F1 vs Youden sebagai objektif utama C1 (beri rekomendasi beralasan); kecukupan untuk dipakai sebagai
   acuan WP4 (mask m_j = 0 pada 60 slot UNUSED dan j ≥ L, REV17 M1).
4. **Disiplin sumber dan label:** setiap angka di md punya asal di json/csv; label SYNTHETIC (spike-in) vs REAL (latar) tegas; ARSA 1★ dan asumsi
   `ASSUMED_HOMREF` diungkap; tidak ada klaim klinis ("controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors").

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor dengan tingkat (kritis / mayor / minor), lokasi (berkas:baris), bukti (perintah + keluaran),
usulan perbaikan; rekomendasi F1 vs Youden; daftar "wajib sebelum WP4".
