# Brief OFHE1 — Claude: Uji kelayakan OpenFHE untuk WP4 (C1), data SYNTHETIC

> Dibuat 2026-11-25 oleh koordinator. Keputusan @avip: Q17 = WP4 memakai OpenFHE (`openfhe-python`), Q18 = uji kelayakan sekarang.
> Aturan: `CLAUDE.md` §3 (Guard 1/2 versi koreksi), §5, `AGENTS.md`, `.claude/skills/fhe-genomic-protocol/SKILL.md`, `research_management/WORKPLAN.md` v2 §4.
> Tanpa commit. Hasil direview Antigravity (bukan kamu). Ini **bukan** WP4: tanpa data REAL, tanpa matriks carrier.

## Tujuan
Membuktikan bahwa satu pasien L = 8192 muat di **1 ciphertext BFV** OpenFHE dan ⟨q,x⟩ dapat dijumlahkan ke slot 0 dengan rotasi + row-swap
(atau `EvalSum`) pada depth perkalian 1, lalu ⟦Z_i⟧ = (a+b)⟦⟨q,x_i⟩⟧ − a(⟦|q|⟧ + ⟦|x_i|⟧) **identik** dengan plaintext.

## Langkah
1. **Lingkungan:** venv di luar repo `~/.venvs/doctoral-openfhe` (Python 3.12). Pasang `openfhe` dari PyPI (atau build `openfhe-python` bila wheel tidak ada).
   Catat versi OpenFHE/openfhe-python, cara instal, dan waktu instal. Jangan memasang apa pun ke Python sistem. Jangan `sudo`.
   Bila instal gagal, berhenti dan laporkan error lengkap + opsi (build dari sumber, conda) — jangan terus mencoba berjam-jam.
2. **Skrip** `experiments/scripts/openfhe_bfv_feasibility.py`:
   - Parameter: BFV, ring n = 8192 (atau yang dipilih OpenFHE untuk 128-bit `HEStd_128_classic` dengan depth 1 — laporkan n dan log2 q aktual),
     `--plain-modulus` ∈ {65537, 1032193} (keduanya ≡ 1 mod 16384), batch size 8192, multiplicative depth 1.
   - Kunci: keygen, relin (EvalMult), rotasi yang dibutuhkan (EvalSum keys atau EvalAtIndex untuk ±2^k dan row-swap). Jelaskan jumlah rotasi aktual dan apakah ada row-swap.
   - Data SYNTHETIC deterministik (seed tetap): vektor biner L ∈ {4096, 8192}; kasus tepi: disjoint, identik, J tepat = a/b, |q| = 1, bobot = w_max = 500,
     ditambah ±100 pasangan acak dengan bobot realistis (contoh 5–300). Guard 1: tolak |q| = 0 / |x| = 0.
   - Guard 2 **proaktif**: sebelum enkripsi, cek a/b tereduksi dan max(2aw, (b−a)w) ≤ (t−1)/2; tolak dengan pesan jelas. Uji juga τ yang gagal (mis. τ = 1/1034 di t = 1032193, w = 500; τ = 1/100 di t = 65537, w = 500).
   - τ contoh 1/2, 1/3, 1/5, 1/20 (ilustratif, bukan klinis). Decode bertanda (centered lift) slot 0; bandingkan Z dan bit I(Z ≥ 0) dengan plaintext: target 0 mismatch.
   - Validasi input biner {0,1}. Label `SYNTHETIC` di JSON dan nama folder.
   - Ukur (median dari ≥ 5 ulangan): keygen, enkripsi vektor, enkripsi norma, EvalMult, penjumlahan slot, affine Z, dekripsi (hanya uji), ukuran ciphertext
     (vektor + norma, serialisasi biner) dan ukuran kunci evaluasi. Pisahkan timer per operasi (jangan amortisasi diam-diam).
   - Catat: slot 1..n−1 dari ⟦Z⟧ masih berisi nilai lain (perlu masking sebelum Enc2Share di J1) — cukup dicatat, tidak dikerjakan.
3. **Hasil** `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/` (`.md` + `.json`); bandingkan singkat dengan harness TenSEAL lama
   (`experiments/results/jaccard_bfv_singlekey_*`, 2 ct × 4096, SYNTHETIC) — jangan menjalankan ulang TenSEAL (tidak terpasang).
4. Transkrip + PNG proses ke `experiments/figures/process_log_2026-11-25/` lewat `experiments/scripts/terminal_capture.py`.

## Rujukan
Temuan WP2 yang harus dihindari di skrip baru: `internal_review/reviews/review_math_code_v1_2026-11-25.md` (bagian "sebelum WP4").

## Laporan akhir (sekali)
Versi + cara instal, parameter aktual (n, log2 q, t, keamanan), jumlah rotasi/row-swap, hasil 0 mismatch (atau tidak), tabel waktu + ukuran (path JSON),
apa yang perlu diubah di dokumen (klaim "12 rotasi + 1 row-swap") bila implementasi berbeda, hal ragu, usulan baris CLAUDE.md §7.
