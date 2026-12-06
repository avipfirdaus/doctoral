# REV29 — Review independen WP5a (gambar F1–F4 dan tabel T1–T4 naskah C1), 2026-12-07

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/WP5a_C1_figures_tables.md` dan rencana `research_management/reports/C1_WP5_plan_v1_2026-12-06.md`;
generator `scripts/figures/generate_c1_tables_v1.py`, `scripts/figures/generate_c1_figures_v1.py`; keluaran `figures/C1_*_v1_2026-12-06.{svg,pdf,png}`
dan `experiments/results/c1_tables_v1_2026-12-06/` (T1–T4 `.tex`/`.md`, `c1_tables_numbers.json`, `c1_figures_numbers.json`, `C1_figure_captions.{md,tex}`, `process_log/`);
PNG 26–31 `…wp5a…` di `experiments/figures/process_log_2026-12-06/`.
**Sumber data (sudah diterima reviewer):** WP1b `experiments/results/wp1b_carrier_REAL_2026-12-01/`; WP4a v2 `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`;
WP4 v4 (+ strict) `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v4_*`; WP4b-A v2 `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_*`;
LEAK1 v2 `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_*`. Angka aman dikutip: `CLAUDE.md` §7 2026-12-06.
**Keluaran:** satu berkas baru `internal_review/reviews/review_WP5a_C1_figures_tables_v1_2026-12-07.md`. Jangan ubah berkas lain. Tidak commit/push.

## Batas CPU
Generator ringan; jalankan dengan `OMP_NUM_THREADS=1 nice -n 19`, keluaran ulang ke folder sementara (`--out-dir`, `--fig-dir`, `--tables-dir`), jangan menimpa berkas repo.
Tidak ada benchmark. Jangan memasang paket.

## Periksa
1. **Kecocokan angka:** ambil sampel acak ≥ 25 sel dari `c1_tables_numbers.json` dan ≥ 15 titik dari `c1_figures_numbers.json`; telusuri sendiri ke JSON/CSV sumber.
   Khusus: T3/F3 satu basis **N × mean** (catatan N1 REV28b), BFV vs Paillier konsisten; mismatch BFV 0/292.440; LEAK1 lokus d = 0 tidak dihitung terbukti,
   DB 1 RS = angka utama dan DB penuh ditandai batas atas; mode ketat (angka rilis dari JSON strict).
2. **Kejujuran penyajian:** F2 tanpa kurva ROC (WP4a tidak menyimpan titik ROC) — apakah keterangan cukup jelas dan tidak menyesatkan; F3 menyambung titik dari tier berbeda;
   perbandingan latensi dari dua run dengan kondisi mesin berbeda diberi catatan; Paillier selalu disertai dekripsi, prakomputasi r^N sekali pakai, batas privasi
   (klinisi melihat Z_i, tanpa cek biner). Label "REAL background + SYNTHETIC spike-in" ada di semua keterangan.
3. **F1 model ancaman:** konsisten dengan desain WP4 v4 dan LEAK1 v2 (siapa melihat apa, asumsi non-kolusi cloud–RS, koin cek biner); tidak ada klaim baru
   (offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif — `CLAUDE.md` §7 2026-11-27).
4. **Notasi** `CLAUDE.md` §3 (q, x_i, |q|, Z_i, τ = a/b, t); tidak ada nama venue, nama alat/agen AI, atau "threshold agreed by hospitals".
5. **Reprodusibilitas:** jalankan ulang kedua generator dan bandingkan sha256 dengan keluaran di repo; cek pemeriksaan konsistensi yang menghentikan generator benar-benar bekerja
   (mis. ubah satu nilai input di salinan sementara).
6. **Kelayakan cetak:** lebar 7,16 in, font ≥ 8 pt, terbaca hitam-putih; `.tex` booktabs (tidak ada LaTeX di mesin: cukup cek struktur).
7. **Nama berkas & folder** sesuai `CLAUDE.md` §5D.

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor dengan tingkat (kritis / mayor / minor), lokasi (berkas + baris/sel), bukti (nilai sumber vs nilai keluaran), usulan perbaikan;
tabel sampel angka yang dicek. Jangan menulis ulang generator.
