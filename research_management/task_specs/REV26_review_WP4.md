# REV26 — Review independen WP4 (BFV single-key C1, OpenFHE, latar REAL), 2026-12-06

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/WP4_bfv_singlekey_openfhe_REAL.md`; skrip `experiments/scripts/wp4_bfv_singlekey_openfhe.py` (v3)
dan `experiments/scripts/wp4_raw_data_verify.py`; hasil `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (md, json, csv,
`_raw_*.csv.gz`, `process_log/`); PNG 07–10 di `experiments/figures/process_log_2026-12-06/`; arsip run v1/v2 di `_archive/`.
**Keluaran:** satu berkas baru `internal_review/reviews/review_WP4_bfv_singlekey_v1_2026-12-06.md`. Jangan ubah berkas lain. Tidak commit/push.
Venv OpenFHE: `~/.venvs/doctoral-openfhe` (boleh dipakai untuk menjalankan ulang sebagian; jangan pasang paket).

## Periksa
1. **Kebenaran kriptografi & sirkuit:** depth 1; penjumlahan slot `EvalRotate(+2^k, k = 0..11)` + `EvalAutomorphism(16383)`; `both_rows` untuk L = 8192;
   Z_i = (a+b)⟨q,x_i⟩ − a(|q|+|x_i|); parameter (log2 q = 120, HEStd_128_classic) sesuai klaim; center-lift dan tanda benar.
2. **Kebijakan kueri C1:** |q| dihitung ulang server; w_min ≤ |q| ≤ w_max; cek biner γ urutan (r⊙q)⊙(q−m), k = 3; **m_j = 0 pada 60 slot UNUSED dan j ≥ L**
   (bandingkan dengan `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json`); kueri jahat ditolak; koin r (catat bahwa bukan CSPRNG).
3. **Guard 2 dan daftar (a, b) terkunci** (Youden + batas + kontrol negatif termasuk 33/98): penolakan di awal, perilaku wrap saat dipaksa, vektor tepi |q| = |x_i| = 500.
4. **Exactness:** 0 mismatch Z / bit / Fraction pada semua pasangan; cocok dengan seed 0 WP4a (TP/FP/FN/TN). Jalankan `wp4_raw_data_verify.py` dan
   periksa sendiri sebagian baris `_raw_pairs.csv.gz` secara independen.
5. **Benchmark & data mentah:** OMP_NUM_THREADS=1, warm-up dikeluarkan, median/p95 cocok dengan `_raw_timing.csv.gz`; tanpa pseudo-replication;
   pemisahan query_encrypt / cek biner / server_eval per pasangan; ukuran ciphertext/kunci; kondisi mesin (swap penuh, governor powersave) diungkap.
6. **Butir "wajib sebelum WP4"** (`internal_review/reviews/review_math_code_v1_2026-11-25.md`, `review_OFHE1_openfhe_feasibility_v1_2026-11-25.md`): status yang diklaim benar?
7. **Label & keterbatasan:** REAL (latar) vs SYNTHETIC (spike-in, vektor tepi); kebocoran C1 ke pemegang kunci ditulis sebagai keterbatasan; tidak ada klaim baru
   yang dilarang CLAUDE.md §7 (EdalatNejad, Shimizu).

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis / mayor / minor), lokasi (berkas:baris), bukti (perintah + keluaran), usulan perbaikan;
daftar "wajib sebelum WP5 (draf C1)".
