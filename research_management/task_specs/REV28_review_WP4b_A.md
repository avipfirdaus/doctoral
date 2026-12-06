# REV28 — Review independen WP4b-A (pembanding Paillier untuk C1), 2026-12-06

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/WP4b_A_paillier_final.md`; skrip `experiments/scripts/wp4b_paillier_final.py`,
verifier `experiments/scripts/wp4b_paillier_raw_verify_v1.py`; hasil `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/`
(md, json, csv, `_raw_*.csv.gz`, `smoke_subset/`, `process_log/`); PNG 16–19 `…wp4b…` di `experiments/figures/process_log_2026-12-06/`.
Pembanding: WP4 v4 BFV (`experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v4_*`, sudah diterima REV26b).
**Keluaran:** satu berkas baru `internal_review/reviews/review_WP4b_A_paillier_v1_2026-12-06.md`. Jangan ubah berkas lain. Tidak commit/push.

## Batas CPU
Run LEAK1 v2 (bukan benchmark latensi) sedang berjalan. Cek Anda boleh: `nice -n 19`, 1 thread. **Jangan menjalankan ulang benchmark Paillier penuh** (3,4 jam);
run kecil (subset, < 5 menit CPU) boleh. Venv: `~/.venvs/doctoral-paillier` (jangan pasang paket).

## Periksa
1. **Kebenaran protokol Paillier:** enkripsi per lokus; ⟦|q|⟧ = ∏C_j dijumlah RS; ⟦Z_i⟧ = (a+b)Σ x_ij⟦q_j⟧ − a(⟦|q|⟧ + |x_i|) (invers modular, pangkat negatif);
   re-randomisasi r^N per rekam (wajib, CLAUDE.md §7 2026-12-01); prasyarat gcd; dekripsi dan tanda (center-lift mod N).
2. **Pemisahan waktu yang adil:** r^N offline vs online (klinisi dan RS); apa yang masuk "online per kueri"; warm-up dikeluarkan; median/p95 dari data mentah;
   rumus per kueri benar dan memakai N yang sama dengan BFV v4. Apakah perbandingan dengan angka BFV v4 (run lain, kondisi mesin berbeda) diungkap jujur?
3. **Exactness:** 0 selisih pada 264.880 evaluasi; 292.440/292.440 baris BFV v4 cocok tepat sekali — periksa sendiri sebagian (independen dari verifier penulis).
4. **Verifier:** jalankan `wp4b_paillier_raw_verify_v1.py`; uji manipulasi kecil di /tmp (lalu hapus) untuk memastikan ia gagal saat data salah.
5. **Kontrol SYNTHETIC:** serangan REV16b (r_j = p_j) tanpa/dengan re-randomisasi; vektor tepi |q| = |x_i| = 500.
6. **Klaim dan tabel "siapa melihat apa":** label "protocol-step lower bound"; tidak ada klaim "Paillier lebih cepat" atau klaim baru (EdalatNejad 2023 Fig. 8 sudah
   membandingkan BFV vs HE aditif; Titus 2018 [PERLU VERIFIKASI]); asimetri model (klinisi melihat Z_i, tanpa cek biner) dinyatakan jelas.
7. **Kondisi mesin & label** REAL bg + SYNTHETIC spike-in.

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis / mayor / minor), lokasi, bukti, usulan; daftar angka yang aman dikutip di C1.
