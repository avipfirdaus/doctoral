# PATCH27 — Terapkan temuan REV27 ke LEAK1, 2026-12-06

**Agen:** thread Claude LEAK1 (penulis). Review: `internal_review/reviews/review_LEAK1_c1_keyholder_v1_2026-12-06.md` (Antigravity, TERIMA DENGAN REVISI,
2 kritis, 2 mayor, 4 minor). Cek tiap temuan di sumber dulu; bila menolak, tulis alasannya.
Koordinator sudah memastikan K1 di sumber: `milp(...)` tanpa `presolve=False`, dan setiap `res.status != 0` dihitung sebagai "timeout" (baris ±189–193).

## Terapkan (skrip baru `experiments/scripts/leak1_c1_keyholder_leakage_v2.py`; v1 tetap, koordinator mengarsipkan)
- **K1:** `presolve=False`; pisahkan status (0 optimal, 1 batas waktu/iterasi, 2 infeasible → error keras karena q asli layak, lainnya → error). Klaim "terbukti" hanya dari
  solusi optimal yang sudah diverifikasi; tambahkan verifikasi independen: untuk setiap lokus yang diklaim pulih, cek bahwa tidak ada q alternatif biner yang memenuhi
  semua kendala dengan nilai berbeda (mis. MILP feasibility dengan kendala q_j dibalik) — catat jumlah dan waktu cek.
- **K2:** laporkan pemulihan untuk DB = penuh **tanpa** pemulihan artifisial lokus d = 0 (panel dibangun atas seluruh tier termasuk kueri); jadikan DB 1 RS dan split WP4
  sebagai angka utama C1; DB penuh hanya sebagai batas atas dengan catatan artefak panel.
- **M1:** hapus `q_true` dari `Attack.ilp()` (assert kelayakan boleh tetap di luar penyerang, dalam fungsi uji terpisah, dan didokumentasikan).
- **M2:** lengkapi tabel §4 (cek biner/klinisi jahat, asumsi non-kolusi Cloud–RS, Mode A vs Mode B) — tanpa klaim baru, sitasi dari CLAUDE.md §4 atau [PERLU VERIFIKASI].
- **m1–m4:** median |q| EAS, pembedaan penjelasan selisih ALL 1 RS vs EAS L=4096, nama metode (b) = propagasi unit berulang, syarat kegagalan max_i(−Z_i/a − |x_i|) + uji a > 1.

## ⚠️ Jadwal CPU
Benchmark latensi Paillier sedang berjalan (selesai ±21.15 JST). Sekarang hanya boleh menulis kode dan uji kecil dengan `nice -n 19`, 1 thread, < 1 menit CPU per perintah.
**Run penuh v2 baru setelah koordinator mengirim "CPU bebas, jalankan LEAK1 v2".** Sebelum itu, kirim laporan singkat (skrip siap + hasil uji kecil) dan akhiri giliran.

## Run (setelah sinyal) dan laporan
Run penuh v2 (semua tier × L × DB, data mentah seperti v1, self-test), verifier/integritas, PNG proses via `terminal_capture_v2.py` (nomor berikutnya yang bebas di
`experiments/figures/process_log_2026-12-06/` atau folder bertanggal baru). v1 hasil → `_archive/` setelah v2 lulus. Laporan: tabel temuan → status; tabel v1 → v2; daftar angka aman
untuk C1. Tidak commit/push.
