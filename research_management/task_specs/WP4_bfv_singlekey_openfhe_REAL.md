# WP4 — BFV single-key C1 di OpenFHE pada data REAL (+ spike-in SYNTHETIC), 2026-12-06

**Agen:** thread Claude (Opus). **Reviewer hasil:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip (2026-12-06):** "mulai" WP4; Q46 objektif τ = Youden (F1 dilaporkan juga); Q47 kebijakan a·w_min > b = mode ketat opsional
(trade-off privasi–utilitas); Q49 daftar (a, b) dikunci = kolom Youden + uji batas Guard 2 + kontrol negatif, ditambah **(33, 98)**.

## Baca dulu
- `CLAUDE.md` §3A–§3C, §7 2026-11-25 (OFHE1 v2), 2026-11-27 (Q30, tata letak C1, T2), 2026-12-01 (aturan WP4/C1: m_j = 0 slot cadangan UNUSED dan j ≥ L),
  2026-12-06 (WP4a v2, Q46–Q47, catatan REV24b).
- Desain C1: `research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md`, `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (bagian C1).
- **Wajib sebelum WP4** (penuhi semuanya, laporkan per butir): `internal_review/reviews/review_math_code_v1_2026-11-25.md` (bagian "Wajib Diperbaiki Sebelum WP4"),
  `internal_review/reviews/review_OFHE1_openfhe_feasibility_v1_2026-11-25.md`, dan REV9 cek ulang (N1: pisahkan `query_encrypt_ms` dari
  `server_eval_per_pair_ms`, 1 sampel per pasangan unik tanpa pseudo-replication; N2: validasi (L, t, τ) di awal `main()`; loader `.npy` + metadata, `--data-label` wajib, w_max dari args).
- Kode acuan: `experiments/scripts/openfhe_bfv_feasibility_v2.py`, `binary_check_order_openfhe.py`, `attack_algebra_check.py`; hasil
  `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/` (+ addendum).
- Input WP4: `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (`manifest_SYNTHETIC.json` → `m_j`, `wp4_proposed_ab_PROPOSAL_ONLY`,
  `wp4_acceptance_proposal`; `X_*_seed0_*.npy`, `rows_*.tsv`, `pairs_test_seed0_*.tsv`, `reserved_cols_*.tsv`); hasil `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`.

## Yang dibangun (skrip baru `experiments/scripts/wp4_bfv_singlekey_openfhe.py`, venv `~/.venvs/doctoral-openfhe`)
1. OpenFHE BFV single-key, n = 8192, 1 ciphertext 8192 slot; penjumlahan `EvalRotate(+2^k, k = 0..11)` + `EvalAutomorphism(16383)`;
   `both_rows = (L == 8192)` seragam untuk ketiga suku Z (−a|q| sebagai kontrol negatif); ⟦|x_i|⟧ disiarkan offline (default C1); depth 1;
   C1 tanpa masking slot (catat bahwa J1 wajib masking sebelum Enc2Share). Catat parameter aktual (log2 q, ring, keamanan 128 bit, sisa noise).
2. **t utama = 1032193**; t = 65537 sebagai pembanding. Validasi t prima NTT (t ≡ 1 mod 2n) dan **Guard 2** max(2aw, (b−a)w) ≤ (t−1)/2 di awal; tolak (a, b) tidak tereduksi.
3. **Kebijakan kueri C1 (Q30)** di sisi server: |q| dihitung ulang server dari ⟦q⟧; w_min ≤ |q| ≤ w_max; **cek biner acak** γ = Σ_j (r_j q_j)(q_j − m_j)
   dengan urutan (r⊙q)⊙(q−m), **k = 3** cek (≤ 2^−40), **m_j = 0 untuk 60 slot UNUSED dan semua j ≥ L** (dari manifest), 1 untuk latar + 4 lokus signature.
   Mode ketat a·w_min > b = opsi (flag), dilaporkan terpisah; bukan default (Q47).
4. **Daftar (a, b) terkunci:** kolom Youden (seed 0 dan median) per tier × L dari manifest + uji batas Guard 2 (516/1547, 1/1033 untuk t = 1032193;
   32/97, 1/66 untuk t = 65537) yang harus lolos + kontrol negatif yang harus DITOLAK (517/1549, 1/1034, 33/100, 1/67, **33/98**). F1 boleh dihitung tambahan.
5. **Kriteria lulus:** bit BFV identik dengan I(Z ≥ 0) plaintext (dan dengan J ≥ a/b `Fraction`) pada **semua** pasangan `pairs_test_seed0_*` untuk JPT dan EAS
   × L ∈ {4096, 8192} (ALL bila waktu cukup) → **0 mismatch**. Tambah vektor tepi SINTETIS |q| = |x_i| = 500 (berlabel SYNTHETIC) untuk menguji wrap-around
   di batas Guard 2 (kontrol negatif harus memperlihatkan wrap bila dipaksa lewat flag uji).
6. **Benchmark:** `OMP_NUM_THREADS=1`, warm-up, median/p95/mean ± std; pisahkan keygen, `query_encrypt_ms`, cek biner, `server_eval_per_pair_ms`,
   dekripsi Z (TEST ONLY, diberi label), ukuran ciphertext per pasien/kueri; script sha256 + versi pustaka + CPU di JSON.

## Keluaran dan aturan
- Hasil ke `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (md + json + csv); PNG proses ke
  `experiments/figures/process_log_<tanggal>/` via `experiments/scripts/terminal_capture.py`.
- Jangan ubah matriks REAL/ekspor WP4a (cek SHA-256 vs manifest sebelum/sesudah), CLAUDE.md, dokumen kanonik, atau skrip lama. Tidak commit/push.
- Jangan pasang paket global tanpa izin. Angka hanya dari run Anda; label REAL (latar) / SYNTHETIC (spike-in, vektor tepi) tegas.
- Kebocoran C1 ke pemegang kunci (c_i, |q|, zero-row peeling; CLAUDE.md §7 2026-12-01) ditulis sebagai keterbatasan, bukan diklaim tertutup.

## Laporan
Path; status tiap butir "wajib sebelum WP4"; parameter OpenFHE aktual; tabel 0-mismatch per tier × L × (a, b) × t; hasil kontrol negatif dan vektor tepi;
tabel latensi/ukuran; hal yang belum diuji; usulan untuk WP4b-A (Paillier) agar sebanding.
