# PATCH24 — Terapkan temuan REV24 ke WP4a, 2026-12-06

**Agen:** thread Claude WP4a (penulis). Review: `internal_review/reviews/review_WP4a_plaintext_v1_2026-12-06.md` (Antigravity, TERIMA DENGAN REVISI).
Cek setiap temuan di sumber dulu; bila Anda tidak setuju, tulis alasannya di laporan, jangan diam-diam lewati.

## Terapkan
- **M1:** pindahkan verifikasi semua-pasangan agar memakai semua τ dari semua seed (konfigurasi utama), atau ubah klaim md agar sesuai. Koordinator sudah
  memastikan di `wp4a_plaintext_similarity.py` ±baris 618 bahwa cek ini hanya memakai τ seed 0.
- **M3:** di md, paragraf terpisah tentang `ASSUMED_HOMREF` (6/10 lokus PLA2G6_M10) dan 2/5 lokus 1★ ARSA_M5; tabel Youden di samping F1;
  τ dilaporkan sebagai median [IQR] + rentang desimal, bukan hanya pecahan teratas.
- **M4:** `manifest_SYNTHETIC.json` di folder ekspor (SHA-256 tiap berkas, seed, konfigurasi, definisi m_j di seluruh n = 8192 slot: 1 untuk latar +
  lokus signature, 0 untuk slot UNUSED dan j ≥ L) dan **usulan** daftar (a, b) untuk WP4: perwakilan per tier × L untuk F1 dan Youden + uji tekan Guard 2.
  Daftar itu usulan; @avip yang mengunci. Isi bit `X_*.npy` tidak boleh berubah (cek SHA-256 sebelum/sesudah).
- **m1** (kandidat prediksi kosong di Youden), **m2** (jumlah berkas yang dicek manifest), **m3** (laporkan 22/1.200 kasus n_planted = 0 pada p = 0,85),
  **m4** (garis Jaccard tidak tertutup cosine di grafik → grafik v2), **m5** (catat paradoks Simpson norma-saja di ALL_L4096 per strata).
- **M2 jangan diselesaikan sendiri** (keputusan @avip): cukup tambahkan di md satu bagian yang menghitung trade-off τ terkalibrasi vs kebijakan
  a·w_min > b (persentase rekam REAL yang ditolak per tier × L untuk beberapa w_min), tanpa rekomendasi kebijakan.

## Keluaran dan aturan
- Hasil baru ke `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`; folder v1 dibiarkan apa adanya (koordinator yang mengarsipkan).
  Skrip: perbarui sebagai `experiments/scripts/wp4a_plaintext_similarity_v2.py` (v1 dibiarkan). Grafik `..._v2_2026-12-06.png`.
- Matriks REAL tidak diubah. Tidak commit/push.

## Laporan
Tabel temuan → status (diterapkan / ditolak + alasan); angka yang berubah dibanding v1; SHA-256 `X_*.npy` sebelum/sesudah; usulan daftar (a, b) WP4.
