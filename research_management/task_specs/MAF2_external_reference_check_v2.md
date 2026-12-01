# Brief MAF2 — Claude: `maf_external_reference_check` versi 2 + run ulang (REAL)

> Dibuat 2026-11-25 oleh koordinator. Keputusan @avip: Q13 = ya (tulis versi baru + run ulang), Q14 = lokus tanpa frekuensi gnomAD usable
> **tetap di baseline dengan label `external_unknown`** (+ analisis sensitivitas lokus PASS usable). Q10 = parser `maf_validation_check` tidak dibuat v2.
> Aturan: `CLAUDE.md` §3–§6, `AGENTS.md`, `research_management/WORKPLAN.md` v2 §4. Tanpa commit. Hasilmu akan direview Antigravity (bukan kamu).

## Konteks
- Skrip v1: `experiments/scripts/maf_external_reference_check.py`; hasil v1: `experiments/results/maf_external_reference_REAL_2026-11-24/` (md, json, addendum v1, process_log).
- Review v1: `internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md` (KRITIS 1: CHROM tidak dicek kode; PENTING 1–5) dan
  `internal_review/reviews/review_PR2_v4_v1_2026-11-24.md` (analisis yang diminta: selisih MAF bertanda dekat 1%, analisis berpasangan, tabel status dua arah).
- Data: `data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`, panel `data/reference/integrated_call_samples_v3.20130502.ALL.panel`,
  gnomAD v2.1.1 chr22 genomes + exomes di `data/raw/gnomad_v2.1.1_2026-11-24/` (baca README di sana). Jangan mengunduh apa pun.
- Thread review WP2 (Antigravity) sedang membaca skrip v1 secara read-only — jangan ubah v1.

## Yang dikerjakan
1. **Skrip baru** `experiments/scripts/maf_external_reference_check_v2.py` (v1 tidak diubah dan tidak diarsipkan dulu; ia dirujuk hasil v1):
   - Validasi CHROM (`22` di 1000G dan gnomAD) dan build (header `##reference`/`##contig` GRCh37) — gagal keras bila tidak cocok.
   - Duplikat POS/REF/ALT di kedua sisi: hitung dan tangani eksplisit (laporkan, jangan diam-diam ambil yang terakhir).
   - Status per lokus pool 1000G: `usable_PASS`, `found_nonPASS`, `found_AN0_or_missing_AF`, `not_found` (→ `external_unknown`); genomes vs exomes dilaporkan terpisah dan gabungan dengan aturan tertulis.
   - Analisis berpasangan pada lokus usable: selisih MAF bertanda (gnomAD EAS/ALL − 1000G EAS/ALL), khususnya jendela dekat ambang (mis. MAF 1000G ∈ [0,005; 0,02]); tabel silang dua arah (langka→tidak langka dan tidak langka→langka) per tier JPT/EAS/ALL.
   - Panel `external_unknown`: hitung \|x_i\| (min/median/maks, vektor kosong) untuk baseline (A1/A2 + label) dan sensitivitas PASS-usable saja, L ∈ {4096, 8192}, aturan panel sama dengan v1 (sebutkan aturannya dan bahwa itu belum aturan final G-b).
   - Python + numpy, jalankan dengan `python3 -I`; tidak ada path hard-coded di luar repo.
2. **Run** (±6,5 menit, ±1 GB RAM): jalankan di background dan tunggu notifikasinya; jangan mengakhiri turn tanpa mengatakan job masih berjalan.
3. **Hasil baru** di folder baru `experiments/results/maf_external_reference_v2_REAL_2026-11-25/` (`.md` + `.json`, label REAL). Jangan menimpa folder v1.
   `.md` menyatakan jujur: korelasi ≠ uji bias; tidak ditemukan ≠ AF 0; overlap sampel 1000G–gnomAD dan lisensi CC0 [PERLU VERIFIKASI]; perbedaan \|x_i\| antar panel tidak kausal.
4. Transkrip + PNG proses lewat `experiments/scripts/terminal_capture.py` ke `experiments/figures/process_log_2026-11-25/`.
5. Bila kesimpulan berbeda dari v1/addendum v1, tulis bedanya di bagian "Perubahan dari v1" pada `.md` baru (jangan edit berkas v1).

## Laporan akhir (sekali)
Tabel angka kunci (dengan path JSON), status per tier, hasil analisis dekat 1%, \|x_i\| baseline vs PASS-only, perbedaan dari v1, perintah verifikasi + hasil,
hal ragu, dan usulan baris `CLAUDE.md` §7. Jangan ubah deck PR2 v5; usulkan saja bila angkanya perlu diperbarui.
