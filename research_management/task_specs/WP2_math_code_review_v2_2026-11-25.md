# Brief WP2 v2 — Antigravity (reviewer): Review independen matematika & kode

> v2 2026-11-25 (v1 untuk Codex → `_archive/research_management/task_specs/`). Reviewer = Antigravity (`gemini-4-neon-xhigh`), keputusan @avip Q11.
> Peran: reviewer skeptis, **read-only**. Jangan mengedit berkas apa pun selain laporanmu. Tanpa commit.
> Baca dulu: `CLAUDE.md` §3 (notasi; Guard 2 dan filter MAF dikoreksi 2026-11-24) dan §7 (terutama 2026-11-12, 2026-11-15, 2026-11-24),
> `AGENTS.md`, `.agents/skills/fhe-genomic-protocol/SKILL.md`, `research_management/WORKPLAN.md` v2 §4.
> Tujuan: memastikan kode dan matematika aman dipakai sebelum WP1b (matriks carrier + spike-in) dan WP4 (BFV C1 pada data REAL).

## Berkas yang direview
- `experiments/scripts/jaccard_bfv_singlekey.py`, `experiments/scripts/jaccard_edge_and_range_check.py`, `scripts/sandbox/fhe_genomic_sandbox.py` (calon kode WP4).
- `experiments/scripts/vcf_jpt_filter_measure.py`, `experiments/scripts/maf_validation_check.py`, `experiments/scripts/maf_external_reference_check.py` (parser VCF / filter MAF, calon dasar WP1b).
- `experiments/scripts/fano_bound_check.py`.
- Hasil terkait (untuk mencocokkan kode ↔ angka): `experiments/results/` (`jaccard_bfv_singlekey_*` = SYNTHETIC, `wp1_maf_REAL_2026-11-15/`, `maf_validation_REAL_2026-11-24/`, `maf_external_reference_REAL_2026-11-24/`).
- Review sebelumnya yang sudah menyentuh sebagian kode (jangan diulang, rujuk saja): `internal_review/reviews/review_PR2c_v1_2026-11-24.md`, `review_maf_external_reference_v1_2026-11-24.md`.

## Pertanyaan (verdict + lokasi file:baris + bukti + usulan)
1. **Ekuivalensi** J(q,x) ≥ a/b ⇔ Z = (a+b)⟨q,x⟩ − a(|q|+|x|) ≥ 0 untuk |q| ≥ 1; kasus tepi: kosong, disjoint, identik, J tepat = a/b, a/b tidak tereduksi.
2. **Guard 2:** apakah kode menegakkan max(2aw, (b−a)w) ≤ (t−1)/2 dan w_max? Adakah komentar/assert lama yang masih memakai klaim "t = 1032193 aman untuk sembarang a/b" atau "|Z| ≤ (a+b)w"? Decode bertanda (centered lift) benar?
3. **Rotasi/slot:** apa yang sebenarnya dilakukan `dot`/sum TenSEAL di `jaccard_bfv_singlekey.py` untuk L = 4096 dan 8192 (1 vs 2 ciphertext, row-swap)? Apakah klaim "12 rotasi kolom + 1 row-swap, depth 1" sesuai kode? Parameter keamanan (n, q_mod, t) ≥ 128 bit?
4. **Harness:** apakah ia mendekripsi Z hanya untuk uji (C1 single-key, pemegang kunci melihat Z — sah), dan apakah bandingannya dengan plaintext benar (bukan membandingkan dengan dirinya sendiri)? Timer mengukur apa?
5. **Parser VCF / filter MAF:** biallelic, ploidi, missing `.`, phased/unphased, `min(f,1−f)`, lokus monomorfik di tier, orientasi carrier bila REF minor, CHROM/build, duplikat POS. Apa yang wajib diperbaiki sebelum WP1b memakainya? (Terkait Q10/Q13 @avip.)
6. **fano_bound_check.py:** jalankan bila bisa (`python3 -I experiments/scripts/fano_bound_check.py`); cocokkan dengan angka Teorema 1 di dokumen (sudah dinyatakan "bukan jaminan, hanya counting bound I ≤ B" oleh review 2026-11-15). Mode B: asumsi independensi antar-pasien/kueri apa yang harus dinyatakan?
7. Bug lain, asumsi tersembunyi, path hard-coded, label REAL/SYNTHETIC yang salah.

## Keluaran satu-satunya
`internal_review/reviews/review_math_code_v1_2026-11-25.md` (Bahasa Indonesia): ringkasan, verdict 1–7, temuan KRITIS/PENTING/MINOR (lokasi, bukti,
usulan), daftar "wajib diperbaiki sebelum WP1b" dan "sebelum WP4". Tunggu kartu izin bila tulis tertahan; jangan menulis ke path lain.
Laporan akhir: path + 3–5 temuan teratas + perintah yang kamu jalankan dan hasilnya.
