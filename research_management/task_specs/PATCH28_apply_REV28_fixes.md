# PATCH28 — Terapkan temuan REV28 ke WP4b-A (tanpa run ulang benchmark), 2026-12-06

**Agen:** thread Claude WP4b-A (penulis). Review: `internal_review/reviews/review_WP4b_A_paillier_v1_2026-12-06.md` (TERIMA DENGAN REVISI, 0 kritis, 2 mayor, 6 minor).
Cek tiap temuan di sumber dulu; bila menolak, tulis alasannya. **Jangan menjalankan ulang benchmark Paillier** — semua perbaikan dari JSON + data mentah yang ada.

## Terapkan
- **M1:** laporan v2 mengungkap bahwa angka BFV v4 berasal dari run lain dengan kondisi mesin berbeda (swap, MemAvailable, loadavg; kutip dari JSON v4 dan JSON Paillier);
  cetak process_cpu_s, ru_majflt, ru_nivcsw seluruh run.
- **M2:** waktu scan per kueri memakai jumlah/mean dari data mentah (bukan N × median), atau laporkan keduanya dengan label; perjelas kolom "tanpa prakomputasi"
  (termasuk/tidak termasuk dekripsi) dan bedakan prakomputasi r^N **sekali pakai per kueri** (Paillier) dari enkripsi DB **sekali saja** (BFV).
- **m1–m6:** verifier v2 (`experiments/scripts/wp4b_paillier_raw_verify_v2.py`) menutup titik buta m1; catatan rerandomised=0 pada τ non-utama dan a = 1 pada τ utama;
  tangani `ab is None` di `controls()` sebagai error keras (perubahan ini hanya di skrip v2 baru bila perlu, catat bahwa run v1 tidak terdampak — buktikan dari data);
  presisi §6/§7; catatan sha smoke vs run penuh; notasi interval.
- Laporan baru `…_v2_2026-12-06.{md,json}` dibangkitkan ulang dari data yang ada (skrip render baru bila perlu); v1 md/json → `_archive/` dengan path relatif sama.
  PNG proses berikutnya (nomor bebas berikutnya di `experiments/figures/process_log_2026-12-06/`, cek dulu — LEAK1 v2 juga menulis di sana).

## Aturan
CPU: `nice -n 19`, 1 thread (LEAK1 v2 sedang berjalan). Data input tidak berubah (SHA-256). Tidak commit/push.
Laporan: tabel temuan → status; angka yang berubah; hasil verifier v2; usulan tambahan CLAUDE.md §7 (diperbarui).
