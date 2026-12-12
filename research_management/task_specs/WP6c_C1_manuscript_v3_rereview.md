# WP6c — Review ulang independen naskah induk C1 v3 (2026-12-07)

> Pemilik riset: `@avip`. Dibuat oleh koordinator. Reviewer = thread baru, read-only kecuali berkas laporan.

## Yang direview (jangan diubah)
- `papers/C1_master_2027/C1_master_v3_2026-12-07.tex`, `references_v2_2026-12-07.bib`, `README.md`
- Tabel/gambar yang di-`\input`: `experiments/results/c1_tables_v4_2026-12-07/`, `figures/C1_*_v4_2026-12-07.*`

## Acuan
- Review mock sebelumnya: `internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md` (M1–M8, m1–m18)
- Review generator v4: `internal_review/reviews/review_WP6a_baseline_generators_v4_v1_2026-12-07.md` (REV31 m1–m5)
- Brief revisi: `research_management/task_specs/WP6b_C1_manuscript_v3_revision.md`
- Angka sumber: `experiments/results/c1_tables_v4_2026-12-07/c1_tables_numbers.json`, `c1_figures_numbers.json`,
  `experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/`
- Aturan proyek: `CLAUDE.md` (§3, §4 sitasi, §7 log 2026-12-06/07)

## Tugas
1. Untuk tiap M1–M8, m1–m18, REV31 m1–m5: apakah benar ditangani di v3? (TUNTAS / SEBAGIAN / BELUM, dengan baris `.tex`).
2. Cocokkan **setiap angka** di teks `.tex` dengan JSON/hasil di atas (daftar angka → kunci sumber; tandai yang tidak ditemukan).
3. Cek aturan naskah: double-blind (tanpa nama penulis/institusi/venue/alat AI), tanpa kode internal (WP/REV/PATCH/LEAK1/C1/J1/Q), tanpa klaim "first/novel" untuk offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif; tidak ada "threshold agreed by hospitals"; label REAL/SYNTHETIC benar; tiap `\cite` ada di `.bib` dan cocok dengan CLAUDE.md §4.
4. Penilaian reviewer konferensi singkat (skor −2..+2, alasan) dan apakah naskah muat ≤ 6 halaman (perkiraan; TeX belum terpasang, jangan pasang).
5. Temuan baru: Mayor/Minor dengan perbaikan yang diusulkan.

## Larangan
Tidak mengedit berkas apa pun selain laporan; tidak commit/push; tidak sudo; tidak memasang paket.

## Keluaran
`internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md`, lalu laporan singkat: verdict (TERIMA / TERIMA DENGAN REVISI / TOLAK), jumlah Mayor/Minor, angka yang tidak cocok.
