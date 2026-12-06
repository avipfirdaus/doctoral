# LEAK1 — Ukur kebocoran C1 ke RS pemegang kunci pada data kita, 2026-12-06

**Agen:** thread Claude. **Reviewer hasil:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip (2026-12-06):** "mulai ukur kebocoran C1".

## Latar
Di C1 single-key, RS pemegang kunci yang mendekripsi Z_i belajar lebih dari 1 bit: c_i = ⟨q,x_i⟩ (dari Z_i dan |x_i|),
|q| = max_i(−Z_i/a − |x_i|) (atau dari Z_i untuk rekam disjoint), dan sebagian besar q lewat *zero-row peeling* (rekam dengan c_i = 0 membuktikan
q_j = 0 di supp(x_i)), lalu irisan / LP biner memulihkan q_j = 1. Angka yang ada hanya hitungan reviewer pada data SYNTHETIC
(EAS ≈ 53–62%, ALL 1 RS ≈ 97,5–100%; `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`,
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` ±baris 180–200). C1 wajib menyebut ini dengan angka dari kita sendiri.

## Baca dulu
- `CLAUDE.md` §3A, §7 2026-12-01 (kebocoran C1), 2026-12-06 (WP4a v2, Q47).
- Kedua berkas di atas (definisi serangan dan tabel SYNTHETIC reviewer).
- Data: `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (`X_*_seed0_*.npy`, `rows_*.tsv`, `manifest_SYNTHETIC.json`) dan latar REAL
  `data/processed/wp1b_carrier_REAL_2026-12-01/`. Hasil WP4 v4 (Z per pasangan): `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/`.

## Tugas (plaintext/numpy; tidak perlu OpenFHE)
1. Skrip baru `experiments/scripts/leak1_c1_keyholder_leakage.py`. Model penyerang = RS pemegang kunci yang melihat semua Z_i untuk satu kueri
   (τ = a/b diketahui) dan memegang X miliknya sendiri. Pulihkan: c_i (semua i), |q|, lalu q lewat (a) zero-row peeling, (b) peeling + irisan,
   (c) LP/ILP biner bila pustaka tersedia di venv yang ada (jangan pasang paket global; bila tidak ada, catat).
2. Ukur per tier (JPT, EAS, ALL) × L ∈ {4096, 8192}, untuk semua kueri uji seed 0 (kasus SYNTHETIC) **dan** kueri dari individu REAL non-kasus
   (mis. 50 kueri acak per tier, seed tetap): % lokus q_j = 0 yang terbukti, % q_j = 1 yang pulih eksak, % kueri yang pulih penuh, termasuk lokus signature.
   Variasikan ukuran database penyerang (N penuh vs 1 RS dari 3, mis. ALL dibagi H1/H2/H3).
3. Bandingkan dengan yang dilihat pemegang kunci di Paillier (WP4b-A: klinisi memegang kunci → RS tidak melihat Z_i) sebagai tabel "siapa melihat apa"
   (analisis, tanpa run Paillier).
4. Hasil ke `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (md + json + csv, **data mentah per kueri**),
   PNG proses via `experiments/scripts/terminal_capture_v2.py` ke `experiments/figures/process_log_2026-12-06/`.

## Aturan
- Beban CPU ringan; **jangan jalankan benchmark latensi apa pun** (ada benchmark lain). Jangan ubah data REAL/ekspor (cek SHA-256), CLAUDE.md, skrip lama. Tidak commit/push.
- Label tegas: latar REAL, spike-in SYNTHETIC, kueri REAL non-kasus = REAL. Ini serangan yang sudah diketahui (bukan klaim baru); tulis sebagai keterbatasan C1 yang ditutup di J1.

## Laporan
Path; tabel pemulihan per tier × L × ukuran DB × jenis kueri; perbandingan dengan angka reviewer; data mentah; hal yang belum diuji.
