# WP6d — review independen tambalan naskah C1 v3 (2026-12-12)

Reviewer read-only (Copilot; penulis tambalan = thread Claude). Satu-satunya berkas yang ditulis:
`internal_review/reviews/review_WP6d_C1_manuscript_v3_patch_v1_2026-12-12.md`.

Yang direview: `papers/C1_master_2027/C1_master_v3_2026-12-07.tex`, `README.md`, `references_v2_2026-12-07.bib`
(salinan sebelum tambalan: `/tmp/claude-1000/s/897813397837/scratchpad/C1_master_v3_before_patch.tex`, bila masih ada — pakai `diff`).

Acuan:
- Brief tambalan `research_management/task_specs/PATCH_WP6c_C1_manuscript_v3.md`
- Review sebelumnya `internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md` (Mayor A/B, 12 Minor)
- Angka: `experiments/results/c1_tables_v5_2026-12-07/c1_tables_numbers.json`, `c1_figures_numbers.json`;
  LEAK2 `experiments/results/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/…_v1_2026-12-07.md` (§5, §7; review `internal_review/reviews/review_LEAK2_keyholder_other_hospitals_v1_2026-12-12.md`)
- Aturan: `CLAUDE.md` §3, §4, §7

Periksa:
1. Mayor A/B dan tiap Minor WP6c: TUNTAS / SEBAGIAN / BELUM (baris).
2. Tiap angka baru/berubah cocok dengan sumbernya (daftar angka → kunci/bagian). Kalimat LEAK2 di baris ~91 dan ~158 akurat dan tidak mengklaim serangan baru.
3. Aturan naskah: double-blind, tanpa kode internal, tanpa klaim first/novel (offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif), tanpa "threshold agreed by hospitals", label REAL/SYNTHETIC, tiap `\cite` ada di `.bib` dan cocok CLAUDE.md §4, ASCII.
4. Path `\input`/`\includegraphics` ada (tabel v5, F1 v5, F2–F4 v4).
5. Perkiraan panjang ≤ 6 halaman (TeX belum terpasang; jangan pasang).

Laporan: verdict (TERIMA / TERIMA DENGAN REVISI / TOLAK), Mayor/Minor dengan perbaikan. Tidak commit, tidak menyunting berkas lain.
