# WP6a — Baseline "c_i ≥ 1" (plaintext) + generator tabel/gambar C1 v4 (2026-12-07)

**Agen:** thread Claude Opus (penulis). **Reviewer independen terjadwal:** REV31, thread review Antigravity (`gemini-4-neon-xhigh`), keluaran `internal_review/reviews/review_WP6a_baseline_generators_v4_v1_<tgl>.md`.
**Keputusan @avip (Q54–Q55, 2026-12-07):** "mulai" baseline c_i ≥ 1 dari data WP4a yang sudah ada; generator v4 dulu, naskah sesudahnya.
Aturan proyek: `CLAUDE.md` (§3, §5D, §7 s.d. 2026-12-07) dan `AGENTS.md`. Tidak commit/push. Tidak memasang paket. Semua run `OMP_NUM_THREADS=1 nice -n 19`. Tidak ada benchmark latensi baru.

## Latar
Review WP6 (`internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md`, baca M4, M6, M7, M8 dan minor terkait tabel/gambar) dan REV30 (`internal_review/reviews/review_WP5c_idle_remeasure_v1_2026-12-07.md`, m1–m5).
τ Youden terkalibrasi sangat kecil (≈ 1/32 s.d. 1/219), sehingga "Z_i ≥ 0" hampir setara "berbagi ≥ 1 varian langka". Reviewer akan bertanya apakah aturan sederhana c_i = ⟨q, x_i⟩ ≥ 1 (atau ≥ 2) sama baiknya.

## Tugas A — baseline plaintext
1. Dari bahan WP4a yang sudah ada (`data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/`, `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`, skrip `experiments/scripts/wp4a_plaintext_similarity_v2.py` — pakai ulang fungsi/split/seed yang sama, jangan mengubah skrip v2), hitung pada **split uji yang sama, 20 seed, ketiga tier, L ∈ {4096, 8192}**:
   - TPR/FPR aturan c_i ≥ 1 dan c_i ≥ 2 (dan AUC c_i sebagai skor kontinu), dibandingkan dengan Jaccard pada τ Youden (TPR/FPR yang sudah ada).
   - Berapa persen pasangan yang keputusannya berbeda antara I(Z_i ≥ 0) pada τ Youden dan I(c_i ≥ 1).
2. Skrip baru `experiments/scripts/wp6a_shared_variant_baseline_v1.py`, keluaran `experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/` (JSON + CSV + MD, `script_sha256`, SHA-256 input). Label: REAL background + SYNTHETIC spike-in.
3. Laporkan jujur bila c_i ≥ 1 setara Jaccard: itu temuan untuk Diskusi, bukan masalah yang disembunyikan.

## Tugas B — generator v4
`scripts/figures/generate_c1_tables_v4.py` dan `generate_c1_figures_v4.py` (dari v3; konstanta versi v4, keluaran `experiments/results/c1_tables_v4_2026-12-07/` dan `figures/C1_*_v4_2026-12-07.*`). v3 tetap di tempat sampai REV31 menerima. Perubahan:
1. "RS" (singkatan Indonesia) → "KH" (key holder) di F1, F4, keterangan, tabel; definisikan sekali di keterangan.
2. Rujukan tabel gaya IEEE: "Table III"/"TABLE III" (bukan "Table 3"/"(T3)"), termasuk T2 "Paillier (T3)".
3. Notasi vektor tebal (`\mathbf{q}`, `\mathbf{x}_i`) di `.tex` tabel dan keterangan, sesuai teks naskah (`CLAUDE.md` §3A); SVG: konsisten secara visual.
4. Headroom BFV (M4): ambil dari run idle 2026-12-07 (bukan 2026-12-06) bila generator menampilkannya; tambahkan kunci di `c1_tables_numbers.json` agar naskah bisa mengutip angka final.
5. Baseline Tugas A: tambahkan ke T2 (kolom/baris ringkas) atau ke JSON angka saja bila T2 terlalu lebar — pilih yang muat 6 halaman, jelaskan alasannya.
6. REV30 minor: docstring v3 yang masih menyebut `_v2`; skrip uji tamper harus exit ≠ 0 saat gagal (buat versi v2 skrip itu, jangan ubah v1); catat m3/m4 (laporan WP5c/Paillier) hanya sebagai catatan, jangan menulis ulang laporan bertanggal.
7. Pertahankan semua pemeriksaan v3 (kode internal, CSV = JSON, N × mean, determinisme). Angka non-latensi dan latensi tidak boleh berubah kecuali yang disebut di atas.

## Bukti selesai
Dua run generator identik (sha256), diff angka v3 vs v4 (hanya yang disengaja berubah), PNG semua gambar dicek (tanpa teks terpotong), PNG proses di `experiments/figures/process_log_2026-12-07/` (lanjutkan nomor setelah 53) via `experiments/scripts/terminal_capture_v2.py`. Laporan: perintah, path, hasil baseline (tabel ringkas), daftar perubahan generator, hal yang ragu.
