# PATCH WP6c — tambalan naskah induk C1 v3 (2026-12-07)

Dasar: `internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md` (TERIMA DENGAN REVISI; Mayor A/B + 12 Minor).
Berkas: `papers/C1_master_2027/C1_master_v3_2026-12-07.tex` (+ `README.md` bila perlu). Sunting di tempat (v3 belum pernah di-commit, jadi tidak perlu v4).

Kerjakan:
1. **Mayor A:** tulis jujur bahwa AUC c_i ≈ Jaccard (±0,010) dan aturan c_i ≥ k* terkalibrasi memberi titik operasi sama (k* = 1 EAS/ALL; JPT L=8192 0,71/0,43 vs 0,69/0,41); "curbing JPT false positives" hanya relatif terhadap aturan tetap c_i ≥ 1 (baris 140, 163); abstrak menyebut pembanding c_i, bukan hanya Hamming. Angka hanya dari JSON/hasil yang dirujuk review.
2. **Mayor B:** ganti "unquantified" (baris 91, 158) dengan satu klausa berlabel analisis (bukan diukur): KH mengetahui (a+b)c_i − a|x_i| pada rekam RS lain; bila a+b > |x_i| maks, c_i dan |x_i| terbuka dalam satu kueri; dua τ pada q sama membukanya eksak.
3. **Konteks angka:** baris 140 rentang AUC c_i EAS/ALL = 0,857–0,888 (0,669 milik JPT); baris 144 label "hospital share" diperbaiki sesuai isi kolom (termasuk enkripsi kueri klinisi).
4. **M7:** ringkas abstrak (target ≤ 110 kata, ≤ 7 angka).
5. Semua Minor di review yang menyangkut `.tex`. Opsional: volume balasan BFV per kueri (≈126 MiB EAS / ≈628 MiB ALL) bila muat.
6. F1: ganti path gambar F1 ke `figures/C1_Architecture_Threat_Model_v5_2026-12-07` **hanya bila berkas itu sudah ada**; kalau belum, biarkan v4 dan sebutkan di laporan.

Tetap: double-blind, tanpa kode internal, tanpa klaim first/novel, ≤ 6 halaman, ASCII. Tidak commit, tidak pdflatex.
Laporan: tabel butir → baris → perubahan; daftar angka baru → sumber.

## Tambahan 2026-12-12 (pelaksana diganti: thread Claude, Q64 @avip "Claude menulis, Codex mereview")
- Thread penulis sebelumnya (Antigravity) berhenti di tengah tambalan karena kuota. Cek dulu isi `C1_master_v3_2026-12-07.tex` sekarang terhadap
  butir 1–6 di atas; jangan mengulang yang sudah benar.
- Butir 6: F1 v5 dan tabel v5 SUDAH ADA → semua `\input` tabel/captions ke `experiments/results/c1_tables_v5_2026-12-07/`, F1 ke
  `figures/C1_Architecture_Threat_Model_v5_2026-12-07`; F2–F4 tetap `_v4`. Perbarui `README.md` bila memuat path.
- Butir 2 (Mayor B) kini terukur: pakai kalimat di §7 laporan
  `experiments/results/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_v1_2026-12-07.md`
  (LEAK2 masih menunggu review Codex; tandai angka LEAK2 di laporan Anda agar bisa disesuaikan bila review mengubahnya). Hanya kalimat pendek; jangan klaim serangan baru.
- Anda menyunting naskah (bukan menulis ulang); tetap ≤ 6 halaman, ASCII, double-blind, tanpa kode internal. Tidak commit.
