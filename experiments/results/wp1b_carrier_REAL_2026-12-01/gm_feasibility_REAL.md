# G-m — Kelayakan lokus ClinVar P/LP chr22 untuk signature k = 20 (REAL, 2026-12-01)

**Label: REAL** (hitungan dari ClinVar GRCh37 rilis 2026-11-08 dan 1000G chr22 v5b). **Keputusan G-c / G-l / G-m tidak diambil di sini.**
Sumber angka: `wp1b_carrier_REAL.md` §5, `clinvar_gm_loci_REAL.csv` (per lokus), `clinvar_gm_per_gene_REAL.csv` (per gen),
semuanya keluaran `experiments/scripts/wp1b_carrier_matrix.py` (log `process_log/02_carrier_matrix_REAL.txt`).

Definisi:
- P/LP = istilah CLNSIG pertama ∈ {Pathogenic, Likely_pathogenic, Pathogenic/Likely_pathogenic}.
- SNV = REF/ALT satu basa ACGT, REF ≠ ALT.
- "Ada di 1000G" = kunci (CHROM, POS, REF, ALT) sama, record PASS bialelik.
- "Masuk pool tier" = lolos filter G-a tier (folded EAS_AF untuk JPT/EAS, folded AF untuk ALL, < 0,01), polimorfik di tier, dan posisinya tidak dipakai bersama record lain.

## 1. Angka

| Besaran | Semua review | ≥ 2 bintang |
|---|---|---|
| SNV P/LP chr22 | 3.620 | 1.226 |
| ... ada di 1000G (kunci 4-tupel) | 43 (21 gen) | 32 (19 gen) |
| ... masuk pool JPT / EAS / ALL | 1 / 8 / 42 | 0 / 4 / 32 |
| POS sama tetapi alel 1000G berbeda (tidak dihitung "ada") | 55 | — |

Catatan:
- Selisih 43 vs 42 di ALL: UPB1 22:24896179 G>C ada di 1000G tetapi tidak punya pembawa ALT (monomorfik).
- Tidak ada lokus ClinVar yang ada di 1000G yang posisinya dipakai bersama record lain, dan tidak ada GT yang ditolak.

Per gen (maksimum di antara gen):

| Hitungan per gen | maks | gen dengan ≥ 20 lokus |
|---|---|---|
| SNV P/LP (semua) | 353 (LZTR1) | 41 |
| SNV P/LP ≥ 2 bintang | 211 (CHEK2) | 14 |
| Ada di 1000G (semua / ≥ 2 bintang) | 5 / 4 | 0 / 0 |
| Masuk pool EAS (semua) | 3 (PLA2G6) | 0 |
| Masuk pool ALL (≥ 2 bintang) | 4 (PLA2G6, ADA2) | 0 |

Gen dengan ≥ 20 SNV ≥ 2 bintang (semuanya hampir tidak ada di 1000G):
- CHEK2 211, LZTR1 204, ARSA 119, PLA2G6 59, DEPDC5 55, NF2 49, TRMU 37.
- TYMP 34, MLC1 34, ADSL 29, SMARCB1 27, MYH9 23, ADA2 22, TRIOBP 22.

## 2. Jawaban: apakah k = 20 per signature mungkin?

| Opsi | Sumber lokus | JPT | EAS | ALL | Catatan |
|---|---|---|---|---|---|
| **A. Satu gen, hanya lokus yang ada di 1000G** | ≤ 5 per gen | tidak | tidak | tidak | Maks 4–5 lokus per gen. |
| **B. Multi-gen, hanya lokus yang polimorfik di pool tier** | pool tier | tidak (1) | tidak (8) | ya (42; 32 ≥ 2★) | Hanya ALL yang punya pembawa nyata di semua lokus. |
| **C. Multi-gen, lokus 1000G lewat slot cadangan (dipakai pilot)** | 43 lokus 1000G (32 ≥ 2★) | ya | ya | ya | Di JPT/EAS kolom latar hampir semua 0 (pembawa nyata: JPT 1 lokus, EAS 8). ALL punya pembawa nyata non-kasus di lokus signature (pilot: 27–28 bit). |
| **D. Satu gen, lokus ClinVar yang tidak ada di 1000G, lewat slot cadangan** | 14 gen dengan ≥ 20 SNV ≥ 2★ | ya | ya | ya | Kolom latar diisi 0 dengan **asumsi** "tidak ada di daftar situs 1000G = homozigot REF" (1000G low-coverage, tidak tervalidasi). Harus ditulis sebagai asumsi. |
| **E. k lebih kecil** | per gen ≤ 4–5 (lokus nyata) | — | — | — | Mengubah desain k = 20 di CLAUDE.md §3B; perlu keputusan G-c. |

Caveat untuk semua opsi:
- k = 20 varian patogenik per pasien (satu gen atau lintas gen) adalah konstruksi benchmark, bukan model klinis.
- Sesuai review Codex 2026-11-15, makalah harus menyebutnya "benchmark terkontrol dengan spike-in sintetis".

## 3. Kaitan dengan panel (G-b)

- Panel REAL menyisakan **R = 64 slot cadangan** (nilai sementara; perlu konfirmasi).
- R = 64 cukup untuk opsi C (43 lokus) atau satu signature opsi D (20 lokus) per panel.
- Semua kunci P/LP SNV chr22 dikeluarkan dari pool latar, sehingga lokus spike-in tidak pernah muncul dua kali.
