# WP5a — Gambar F1–F4 dan tabel T1–T4 untuk naskah induk C1 (6 halaman), 2026-12-06

**Agen:** thread Claude Opus (penulis). **Reviewer independen terjadwal:** REV29, thread review Antigravity (`gemini-4-neon-xhigh`),
keluaran `internal_review/reviews/review_WP5a_C1_figures_tables_v1_<tgl>.md`. Anda tidak mereview kerja Anda sendiri sebagai pengganti REV29.
**Keputusan @avip (Q50–Q53, 2026-12-06):** naskah induk 6 halaman (format IEEE conference, 2 kolom); venue belum final (jangan menulis nama venue
di gambar/tabel); "mulai WP5a". Rencana lengkap: `research_management/reports/C1_WP5_plan_v1_2026-12-06.md` §2 (baca dulu).
Aturan proyek: `CLAUDE.md` (§3 notasi, §5 folder & versi, §7 log 2026-12-06 untuk angka yang aman dikutip) dan `AGENTS.md`. Tidak commit/push.

## Tujuan
Generator yang membaca **langsung** JSON/CSV hasil yang sudah diterima reviewer dan mengeluarkan gambar + tabel siap dipakai naskah LaTeX
(ditulis Antigravity nanti di `papers/`). Tidak ada angka yang disalin tangan. Tidak ada eksperimen baru.

## Input terkunci (hanya ini; jangan baca versi di `_archive/`)
- WP1b: `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.json`
- WP4a v2: `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/` (`*.json`, `wp4a_auc_runs_*.csv`, `wp4a_tau_runs_*.csv`,
  `wp4a_policy_tradeoff_runs_*.csv`, `wp4a_strata_test_pooled_*.csv`) — bila ROC per titik tidak tersimpan, buat F2 dari data yang ada
  (mis. AUC per seed / titik Youden) dan laporkan keterbatasannya; **jangan** menjalankan ulang WP4a tanpa tanya koordinator.
- WP4 v4: `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v4_2026-12-06*` dan `…_v4_strict_2026-12-06*`
  (catatan: angka rilis mode ketat hanya ada di JSON/MD strict, tidak di `_exactness.csv`).
- WP4b-A v2: `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06.json`
  (+ `_v1_*_timing.csv`/raw yang dirujuk JSON v2).
- LEAK1 v2: `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_2026-12-06{.json,_summary.csv}`.

## Keluaran
| ID | Isi | Catatan wajib |
|---|---|---|
| F1 | Arsitektur C1 + model ancaman: klinisi, cloud, RS pemegang kunci; ⟦q⟧ → cek biner k = 3 + hitung ulang \|q\| → ⟦Z_i⟧ → dekripsi; kotak "siapa melihat apa" (RS pemegang kunci melihat Z_i, c_i, \|q\|) | Diagram, bukan data; tanpa nama venue/alat AI |
| F2 | ROC/AUC Jaccard vs Hamming vs norma per tier (JPT/EAS/ALL, split uji, 20 seed, median + IQR) + titik Youden | |
| F3 | Biaya per kueri vs N (skala log): BFV online vs Paillier online, online+dekripsi, tanpa prakomputasi | **Satu basis seragam N × mean** (catatan N1 REV28b), sama dengan T3 |
| F4 | Kebocoran ke pemegang kunci per tier: % alel q_j = 1 terbukti, % nol terbukti; DB 1 RS (utama) vs DB penuh (batas atas, ditandai jelas) | Lokus d = 0 tidak dihitung terbukti |
| T1 | Dataset & panel: tier, N, L, median \|x_i\|, rekam kosong dibuang, spike-in PLA2G6 M = 4 | |
| T2 | AUC median [IQR], τ Youden median [IQR] + rentang, TPR/FPR uji, mismatch BFV 0/292.440 | |
| T3 | Biaya & ukuran per operasi BFV vs Paillier (enkripsi kueri, cek biner, eval per rekam, dekripsi, r^N offline sekali pakai, ukuran kueri/balasan) | **N × mean**; catat kondisi mesin (run terpisah, powersave, swap) di keterangan |
| T4 | Kebijakan kueri: kueri jahat ditolak (\|q\| = 0, \|q\| = 501), Guard 2 (33 τ terkunci, kontrol negatif), trade-off mode ketat a·w_min > b (TPR yang dirilis) | |

- Gambar: `figures/C1_<Nama>_v1_<tgl>.{svg,pdf,png}` (lebar 1 kolom 3,5 in atau 2 kolom 7,16 in; font ≥ 8 pt pada ukuran cetak; terbaca hitam-putih).
- Tabel: `experiments/results/c1_tables_v1_<tgl>/` berisi `T1..T4.tex` (booktabs) + `.md` + `c1_tables_numbers.json` (setiap sel: nilai + path sumber + kunci JSON/kolom CSV).
- Generator: `scripts/figures/generate_c1_figures_v1.py` dan `scripts/figures/generate_c1_tables_v1.py` (path relatif repo, `script_sha256` dan SHA-256 input dicatat di keluaran).
- Keterangan setiap gambar/tabel memuat label **REAL background + SYNTHETIC spike-in**.
- Dokumentasi proses: PNG transkrip di `experiments/figures/process_log_<tgl>/` via `experiments/scripts/terminal_capture_v2.py`.

## Lingkungan
- `matplotlib` **tidak terpasang** (cek: `~/.venvs/doctoral-figures`, python sistem). Default: buat plot sebagai SVG tulisan tangan (pola
  `scripts/figures/generate_positioning_architecture_v2.py`) lalu konversi dengan `cairosvg` (ada di `~/.venvs/doctoral-figures`).
  **Jangan memasang paket baru** tanpa izin; bila menurut Anda matplotlib jauh lebih aman/cepat, sebutkan di laporan dan tunggu.
- Generator ringan saja; jalankan dengan `nice -n 19` dan 1 thread (latensi sedang/akan diukur ulang di mesin ini).

## Larangan
- Tidak mengutip angka di luar input di atas; angka SYNTHETIC reviewer lama (EAS 53–62%) tidak boleh dipakai.
- Tidak klaim baru (offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif) — tidak ada teks klaim di gambar.
- Paillier: selalu bersama dekripsi, prakomputasi r^N sekali pakai, dan batas privasi (klinisi melihat Z_i, tanpa cek biner).
- Tidak mengubah berkas di luar path keluaran di atas; tidak menghapus berkas.

## Bukti selesai (masuk laporan)
1. Perintah untuk menjalankan kedua generator dari nol + hasil ulang deterministik (hash keluaran sama pada dua run).
2. Tabel cek silang: ≥ 10 angka kunci di T2/T3/F4 dibandingkan dengan nilai di MD laporan sumber (WP4 v4, WP4b-A v2 §5, LEAK1 v2).
3. PNG setiap gambar dirender dan dicek (tidak ada teks terpotong/tumpang tindih) — lampirkan path.
4. Daftar keterbatasan/keraguan (mis. ROC per titik tidak tersedia).
5. Catatan untuk tahap ukur ulang idle: generator harus bisa dijalankan ulang dengan path hasil timing baru lewat argumen (`--bfv-timing`, `--paillier-json`).
