# Brief WP3 v2 — Antigravity (reviewer): Audit sitasi

> v2 2026-11-25 (v1 untuk Codex → `_archive/research_management/task_specs/`). Reviewer = Antigravity (`gemini-4-neon-xhigh`), keputusan @avip Q11.
> Peran: **read-only + web**. Jangan mengedit dokumen. Tanpa commit. Sumber: halaman DOI/Crossref/penerbit/arXiv/ePrint saja.

## Cakupan
1. Semua referensi `CLAUDE.md` §4 (1–9) dan sitasi yang disebut di §7 (mis. Essex IEEE TIFS 2019; paten Brainlab US 11,750,364 B2; Salem PoPETs 2019;
   Woods JMIR 2023; HE-PPJoin 2022; BEDCrypt 2026; Mouchet PoPETs 2021 `Enc2Share`; Scooby/HEDS SCN 2022; Raisaro JAMIA 2017; Cheon ePrint 2024/127 / CCS 2024;
   Checri CRYPTO 2024; Ghosh–Simkin 2019 / PKC 2023; jMorp NAR doi:10.1093/nar/gkad978).
2. Tabel 15 paper di `SLR_Research_Gap_Analysis.md` §2 dan daftar referensi `SLR_dan_Roadmap_PhD_3Tahun.md`.
3. `research_management/reports/slr_expansion_v1_2026-11-10.md` (21 paper; metadata yang sudah dicurigai: penulis Raisaro 2017, entri 21 "Gamble",
   DOI PKC 2021 _2 Branco–Döttling–Pu vs _13 Badrinarayanan et al.) dan `experiments/results/gap_analysis_C1_J1_v1_2026-11-10.md`.
4. Daftar referensi `literature/papers/genomic-similar-patient-fhe.md` dan `literature/outputs/privacy-preserving-genomic-data*.md` (bila ada).

## Khusus
(a) Salem et al., PoPETs 2019 — temukan, DOI, ringkas model output; (b) Shringarpure & Bustamante AJHG 2015 dan von Thenen et al. Bioinformatics 2019 — DOI
dan angka (250 kueri / 5 kueri) benar?; (c) klaim kinerja yang dikutip ada di paper? (Namazi "~3,5 menit, ~180 MB"; SQUiD "10–45 s, 256 KB"; FAMHE
"15–40 s, <25 MB"; SecurED Tabel 2; Al Aziz "~12 min m=128"; Zhu 2022 ">60×/95×"; SEDASGX "2,5×"; PRISM "17×–22×"); (d) kuartil Scopus yang ditulis
(Q1/Q2) — tandai "tidak terverifikasi" bila tidak bisa dicek, jangan menebak.

## Keluaran satu-satunya
`internal_review/reviews/citation_audit_v1_2026-11-25.md`: tabel referensi | dokumen asal | status (OK / salah / tidak terverifikasi) | koreksi | URL sumber,
lalu daftar klaim kinerja yang tidak ditemukan, lalu daftar prioritas perbaikan (untuk naskah C1 dulu). Tunggu kartu izin bila tulis tertahan.
Laporan akhir: path + jumlah OK/salah/tidak terverifikasi + 5 koreksi terpenting.
