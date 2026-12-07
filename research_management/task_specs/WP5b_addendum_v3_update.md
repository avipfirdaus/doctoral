# WP5b addendum — perbarui naskah induk C1 ke tabel/gambar final v3 (2026-12-07)

**Agen:** thread penulisan Antigravity yang sama (WP5b). **Reviewer independen terjadwal:** WP6, thread Claude Opus baru (mock review + cek sitasi + angka vs JSON).
**Keputusan @avip (2026-12-07):** "commit WP5c", "push", "mulai WP6 setelah v3". WP5c sudah di-commit (`c5225c5`); tabel/gambar v2 sekarang di `_archive/`.
Aturan brief asal `research_management/task_specs/WP5b_C1_master_manuscript.md` tetap berlaku (double-blind, tanpa nama venue/alat AI/kode internal, sitasi §4 atau [PERLU VERIFIKASI], tidak commit/push).

## Tugas
1. Buat versi baru `papers/C1_master_2027/C1_master_v2_2026-12-07.tex` (jangan menimpa v1). Pindahkan v1 ke `_archive/papers/C1_master_2027/` (mv biasa; v1 belum terlacak git). `.bib` boleh tetap v1 bila tidak berubah; bila berubah, buat `references_v2_…` dan arsipkan v1 dengan cara sama. Perbarui `README.md`.
2. Ganti semua rujukan ke `experiments/results/c1_tables_v3_2026-12-07/` (T1–T4, `C1_figure_captions.tex`) dan `figures/C1_*_v3_2026-12-07.pdf`, termasuk `\IfFileExists` untuk `\RepoRoot`.
3. Ganti setiap angka di dalam `\lat{}` dengan nilai v3 dari `experiments/results/c1_tables_v3_2026-12-07/c1_tables_numbers.json` / `c1_figures_numbers.json` (basis N × mean). Angka non-latensi tidak berubah (cek tetap sama dengan JSON v3). Buang frasa "non-idle runs"/"to be re-measured" bila tidak berlaku lagi.
4. Kalimat kondisi mesin (temuan m1 REV30) di Setup/Evaluasi, apa adanya: satu sesi berurutan, single-thread, desktop bersama tanpa beban berat lain, governor `powersave`, tanpa swapping aktif, swap lama ±1,36 GiB menganggur. Sumber: `experiments/results/wp5c_idle_remeasure_2026-12-07/` (laporan + JSON) dan keterangan T3 v3. Jangan menulis "tanpa gangguan CPU sama sekali".
5. Tabel T2 v3 (berkas Claude, jangan diedit) memuat teks "Paillier (T3)"; di teks naskah sendiri selalu tulis "Table~\ref{tab:c1-t3}". Catat di laporan bila keterangan Claude perlu diperbaiki.
6. Jangan menjalankan `pdflatex` (TeX belum terpasang); cukup sumber yang rapi.

## Laporan
Path berkas, daftar setiap `\lat{}` lama → baru dengan kunci JSON sumber, angka non-latensi yang dicek ulang, estimasi panjang (masih ≤ 6 hlm?), hal yang ragu.
