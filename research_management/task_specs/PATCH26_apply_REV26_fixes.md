# PATCH26 — Terapkan temuan REV26 ke WP4, 2026-12-06

**Agen:** thread Claude WP4 (penulis). Review: `internal_review/reviews/review_WP4_bfv_singlekey_v1_2026-12-06.md` (Antigravity, TERIMA DENGAN REVISI, 0 kritis, 4 mayor, 7 minor).
Cek tiap temuan di sumber dulu; bila menolak, tulis alasannya di laporan.

## Terapkan
- **M1:** label kueri uji = REAL latar + spike-in SYNTHETIC (bukan "REAL test queries"); ganti nama kunci JSON/kolom/teks yang menyebut "real queries".
- **M2:** perbaiki dedup `seen` di tabel Guard 2 (kunci harus memuat t) sehingga semua τ terkunci per t berlabel benar dan masuk `guard2_locked_taus_pass`
  (koordinator sudah memastikan bug ini di sumber).
- **M3:** keluarkan konversi Python `center_lift` dari wilayah yang diukur (vektorisasi / pra-encode di luar timer, atau ukur terpisah) sehingga
  `query_encrypt_ms`, `db_encrypt_*_ms`, dan cek biner mencerminkan biaya pustaka; laporkan biaya konversi sebagai baris sendiri.
- **M4:** `--strict-policy` dan `--w-min > 1` tidak boleh crash; uji `norm_out_of_range` terenkripsi (|q| = 0 dan |q| = w_max + 1) masuk `malicious_tests`.
  Jalankan mode ketat sekali sebagai data trade-off (Q47), dilaporkan terpisah dari default.
- **m1–m7:** semua yang berada dalam lingkup WP4 (PNG 07/08 v2 bila perlu perbaikan `terminal_capture` → buat `terminal_capture_v2.py`, jangan ubah yang lama;
  `noise_probe` untuk 516/1547; nilai keras `n_nonzero_gamma`; argumen mati; verifier v2 memvalidasi `raw_synthetic` dan mean/std/min/max; catatan kondisi mesin di §10).
  Skrip lama WP2 P6 (`fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`) di luar lingkup — cukup catat.

## Run
- **Jalankan ulang bersih sebagai v4** (semua tier × L × t, data mentah lengkap seperti v3, OMP_NUM_THREADS=1). v3 dipindah ke `_archive/` setelah v4 lulus.
  Tetap catat kondisi mesin otomatis (swap, governor, loadavg).
- Skrip: `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py` (v3 tetap; koordinator mengarsipkan), verifier `wp4_raw_data_verify_v2.py`.
- Input REAL/ekspor WP4a tidak berubah (SHA-256 sebelum/sesudah). Tidak commit/push.

## Laporan
Tabel temuan → status; angka yang berubah v3 → v4 (terutama enkripsi kueri/DB dan cek biner); hasil mode ketat; hasil verifier v2; usulan tambahan CLAUDE.md §7 (diperbarui).
