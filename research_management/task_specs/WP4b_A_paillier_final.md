# WP4b-A — Pembanding Paillier final untuk C1, 2026-12-06

**Agen:** thread Claude (Opus). **Reviewer hasil:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip (2026-12-06):** "mulai WP4b-A"; **|q| dijumlahkan RS** (bukan dikirim klinisi); pisahkan waktu r^N online vs offline;
benchmark hanya saat CPU kosong supaya adil dibanding BFV v4.

## Baca dulu
- `CLAUDE.md` §7 2026-11-27 (baseline WP4b), 2026-12-01 (PAIL1, koreksi WP4b = WP4b-A, re-randomisasi r^N per rekam wajib), 2026-12-06.
- PAIL1: `experiments/scripts/paillier_feasibility.py`, `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/`, review REV18 dan REV16b di `internal_review/reviews/`.
- WP4 v4 (pembanding): `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (…_v4_*), terutama format data mentah,
  `_raw_pairs.csv.gz` (pair_index, τ) dan kondisi mesin; skrip `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py`.
- Input: `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (manifest, `X_*_seed0_*.npy`, `rows_*.tsv`, `pairs_test_seed0_*.tsv`).

## Desain
- Paillier 3072-bit (≈128 bit), venv `~/.venvs/doctoral-paillier` (phe 1.5.0). Klinisi memegang kunci, mengenkripsi q per lokus (L ciphertext).
- RS menghitung ⟦Z_i⟧ = (a+b)·Σ_j x_{i,j}⟦q_j⟧ − a(⟦|q|⟧ + |x_i|), dengan **⟦|q|⟧ = Σ_j ⟦q_j⟧ dijumlahkan RS** (sekali per kueri);
  **re-randomisasi r^N per rekam wajib**; catat prasyarat gcd(N, φ(N)) = 1 dan gcd(C_j, N) = 1.
- Waktu terpisah: enkripsi kueri (klinisi, per kueri), ⟦|q|⟧ (RS, per kueri), eval per rekam tanpa re-randomisasi, r^N **offline** (prakomputasi),
  obfuscate **online**, dekripsi Z (klinisi), ukuran KiB per kueri dan per rekam. Formula online per kueri untuk N yang sama dengan BFV.
- **Kebenaran:** Z dan bit Paillier = plaintext = BFV v4 pada pasangan dan τ yang sama (0 mismatch), Guard 2 tidak relevan untuk Paillier tetapi catat rentang Z.
- Tabel "siapa melihat apa" (klinisi melihat Z_i semua rekam; RS tidak melihat q) — tanpa klaim baru (EdalatNejad Fig. 8, Titus 2018 sudah membandingkan BFV vs HE aditif).

## Jadwal CPU (penting)
1. Implementasi + uji kebenaran pada subset kecil boleh langsung.
2. **Benchmark penuh baru dijalankan setelah koordinator mengirim pesan "CPU kosong, jalankan benchmark".** Sebelum itu, kirim laporan singkat bahwa
   skrip siap dan berapa perkiraan durasinya (akhiri giliran Anda).
3. Saat benchmark: OMP_NUM_THREADS=1, warm-up, catat kondisi mesin otomatis (governor, swap, loadavg, MemAvailable), data mentah lengkap seperti WP4 v4
   (setiap sampel waktu, per pasangan, sumber daya), verifier independen seperti `wp4_raw_data_verify_v2.py`.

## Keluaran dan aturan
- Skrip baru `experiments/scripts/wp4b_paillier_final.py` (+ verifier). Hasil ke `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_<tanggal>/`;
  PNG proses via `terminal_capture_v2.py`. Label "protocol-step lower bound" di tajuk bila implementasi tidak dioptimasi.
- Jangan ubah data REAL/ekspor (cek SHA-256), CLAUDE.md, skrip lama. Jangan pasang paket global. Tidak commit/push.

## Laporan
Path; tabel kebenaran; tabel latensi/ukuran Paillier vs BFV v4 (median/p95, online vs offline); formula per kueri; kondisi mesin; hal yang belum diuji.
