# WP5c — Ukur ulang latensi BFV + Paillier dalam satu sesi di mesin sepi, lalu jalankan ulang generator C1 (2026-12-07)

**Agen:** thread Claude Opus (penulis). **Reviewer independen terjadwal:** REV30, thread review Antigravity (`gemini-4-neon-xhigh`).
**Keputusan @avip (Q52, 2026-12-07):** "mulai ukur ulang idle" — satu sesi, mesin sepi (tanpa beban paralel, tanpa swap penuh); governor **tidak wajib** diubah
(butuh sudo — jangan pakai sudo); hasilnya dipakai untuk tabel/gambar final C1. Aturan proyek: `CLAUDE.md` §3, §5, §7 (2026-12-06, 2026-12-07) dan `AGENTS.md`. Tidak commit/push.

## Tujuan
Satu sesi pengukuran berurutan dengan kondisi mesin yang sama untuk kedua skema, memakai **skrip kanonik yang sudah diterima tanpa perubahan logika**:
1. BFV: `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py` (venv `~/.venvs/doctoral-openfhe`) dengan **argumen yang sama persis** dengan run v4 (lihat `args` di
   `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06.json`; run lalu ±35 menit).
   Mode ketat tidak perlu diukur ulang (hanya hitungan rilis, bukan latensi), kecuali generator membutuhkannya.
2. Paillier: `experiments/scripts/wp4b_paillier_final.py` (venv `~/.venvs/doctoral-paillier`) dengan argumen yang sama dengan run v2
   (lihat `args` di `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06.json`; run lalu ±3,4 jam).
   Cek silang Paillier ↔ BFV (`--bfv-v4-json`/raw pairs atau setara) diarahkan ke **run BFV idle yang baru** dari sesi yang sama; catat di laporan. Laporan v2 dibuat oleh `wp4b_paillier_report_v2.py` dan diverifikasi oleh `wp4b_paillier_raw_verify_v2.py` — pakai keduanya untuk run baru.
3. Jalankan ulang `scripts/figures/generate_c1_tables_v2.py` dan `generate_c1_figures_v2.py` dengan argumen timing/JSON baru (lihat `--help`), keluaran ke versi baru
   `experiments/results/c1_tables_v3_<tgl>/` dan `figures/C1_*_v3_<tgl>.*` (konstanta versi di generator boleh dinaikkan ke v3 atau lewat argumen; v2 tetap di tempat sampai REV30 menerima,
   baru setelah itu diusulkan ke `_archive/`).

## Syarat mesin (wajib dicatat di JSON/laporan)
- Sebelum mulai: cek `uptime`, `free -g`, `swapon --show`, `vmstat`, `ps` proses berat (CPU > 5%), governor. **Revisi 2026-12-07 (koordinator, sesuai kata @avip "tanpa swap penuh"):** syaratnya tanpa swapping aktif (si/so ≈ 0) dan MemAvailable ≥ 8 GiB; swap lama yang menganggur (±1,4 GiB) diterima dan dicatat. Bila ada swapping aktif atau ada proses berat milik sesi lain
  (mis. sesi agen lain menjalankan build/benchmark), **jangan mulai**; laporkan ke koordinator lewat akhir giliran. Jangan membunuh proses apa pun.
- Selama run: `OMP_NUM_THREADS=1`, satu benchmark pada satu waktu, tanpa `nice` (benchmark adalah satu-satunya beban berat); jalankan di background dan tunggu notifikasinya.
- Catat sampel kondisi mesin (loadavg, MemAvailable, swap, governor) di awal/tengah/akhir tiap run; skrip sudah menulis sebagian di JSON.
- Thread lain (penulisan LaTeX WP5b) mungkin berjalan paralel tetapi tidak menjalankan proses CPU berat; bila Anda melihat beban lain naik, catat dan laporkan.

## Keluaran
- Folder hasil baru dengan label: `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_<tgl>/` dan
  `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_<tgl>/` (jangan menimpa folder 2026-12-06).
- Verifikasi data mentah dengan `experiments/scripts/wp4_raw_data_verify_v2.py` dan `wp4b_paillier_raw_verify_v2.py`; 0 mismatch harus tetap 0.
- PNG proses di `experiments/figures/process_log_<tgl>/` via `experiments/scripts/terminal_capture_v2.py` (path relatif repo).

## Laporan
1. Kondisi mesin kedua run (tabel) dan perbandingan dengan run 2026-12-06 (per operasi: lama vs baru, % beda).
2. Angka per kueri baru di T3/F3 (N × mean) dan apakah keterangan "to be re-measured" hilang.
3. Hasil verifier (mismatch), sha256 keluaran generator, dua run generator identik.
4. Hal yang belum selesai/ragu (mis. governor tetap powersave).
