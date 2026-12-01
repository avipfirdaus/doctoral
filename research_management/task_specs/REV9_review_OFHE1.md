# Brief REV9 — Antigravity (reviewer): Review independen uji kelayakan OpenFHE (OFHE1, SYNTHETIC)

> Dibuat 2026-11-25 oleh koordinator. Pembuat: Claude (thread `G8p1u`). Kamu reviewer **read-only** (Q11). Tanpa commit; jangan ubah berkas yang direview.

## Yang direview
- `experiments/scripts/openfhe_bfv_feasibility.py`
- `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/` (`.json`, `.md`, `_notes_v1_2026-11-25.md`, `process_log/`)
- Brief pembuat: `research_management/task_specs/OFHE1_openfhe_feasibility.md`
Lingkungan untuk menjalankan ulang (boleh, read-only terhadap repo; tulis keluaran uji hanya ke /tmp): `~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/openfhe_bfv_feasibility.py --help`.

## Rujukan
`CLAUDE.md` §3A/§3C (Guard 1/2, rotasi + row-swap), `internal_review/reviews/review_math_code_v1_2026-11-25.md` (temuan "sebelum WP4" yang harus dihindari), harness lama `experiments/scripts/jaccard_bfv_singlekey.py`.

## Pertanyaan (verdict + lokasi file:baris + bukti)
1. Kebenaran kriptografi: parameter (n, log2 q = 120, t, `HEStd_128_classic`, depth 1) benar-benar dipakai; rotasi 12 × `EvalRotate` + `EvalAutomorphism(2n−1)` benar menjumlahkan 8192 slot ke slot 0; centered lift benar.
2. Uji ketepatan: 0 mismatch sungguh dibandingkan dengan plaintext independen (bukan dengan dirinya sendiri)? Kasus tepi (Z = 0, ±1, bobot 500, bit hanya di baris 2) benar-benar tercakup? Jumlah evaluasi 1.904 terhitung dari JSON?
3. Guard 1/2 proaktif sesuai CLAUDE.md §3A; contoh τ yang ditolak benar.
4. Timer dan ukuran: per operasi, tanpa amortisasi tersembunyi; ukuran ciphertext (vektor + norma) dan kunci; warmup/median wajar. Perbandingan dengan TenSEAL dinyatakan tidak setara.
5. Kebocoran slot 1..n−1 ⟦Z⟧ = (a+b)⟨q,x⟩: dicatat benar? Usulan masking (× e₀) cukup, atau perlu catatan noise/depth?
6. Temuan WP2 untuk WP4 (Guard 2, `--plain-modulus`, label JSON, validasi biner, timer, ukuran ct) sudah dihindari? Apa yang masih perlu sebelum skrip ini jadi dasar WP4 (data REAL)?
7. Usulan perubahan dokumen di `_notes_` (12 + 1 tetap; 422 KB → 256,8 KiB/ct) tepat?

## Keluaran satu-satunya
`internal_review/reviews/review_OFHE1_openfhe_feasibility_v1_2026-11-25.md` (Bahasa Indonesia): ringkasan, verdict 1–7, temuan KRITIS/PENTING/MINOR, daftar wajib sebelum WP4.
Laporan akhir: path + 3–5 temuan teratas + perintah yang dijalankan.
