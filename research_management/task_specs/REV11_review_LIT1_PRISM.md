# Brief REV11 — Antigravity (reviewer): Review independen catatan PRISM (LIT1, karya Claude)

> Dibuat 2026-11-25 oleh koordinator. Kamu reviewer **read-only** (WORKPLAN v2 §3). Tanpa commit. Satu-satunya berkas yang kamu tulis adalah keluaran di bawah.

## Yang direview
`literature/notes/review_PRISM_Akkaya2025_v1_2026-11-25.md` (penulis: thread Claude; brief `research_management/task_specs/LIT1_PRISM_paper_code_review.md`).

## Sumber kebenaran
- Paper teks penuh: https://pmc.ncbi.nlm.nih.gov/articles/PMC12512125/ (Akkaya, Erdoğmuş, Akgün, *Bioinformatics* 41(10) btaf468, `doi:10.1093/bioinformatics/btaf468`).
- Kode: https://github.com/mdppml/PRISM pada commit `f67470aee23dbd774b7cae92943e008a13f5f9ca`. Clone ke direktori kosong baru **di luar repo** (mis. /tmp/rev11_prism), checkout commit itu, **baca saja** — jangan build/jalankan, jangan pasang dependensi.
- Konteks: `CLAUDE.md` §3–§4, `internal_review/reviews/citation_audit_v1_2026-11-25.md` (baris PRISM).

## Pertanyaan (verdict SETUJU / SEBAGIAN / TIDAK + baris berkas)
1. **Angka**: setiap angka paper (17×/22×, 1,83 menit, 15 s, Tabel 1–7, dataset) cocok dengan lokasi yang disebut? Sampel ≥ 15.
2. **Klaim kode** (path:baris): parameter (n = 65536, t = 7.340.033, depth, 25.000 slot), alur kunci N-of-N aditif (bukan Shamir t-of-n), dekripsi Lead/Main/Fusion, pengacakan ADD-IN (permutasi 64 blok, pengali 1–1000), temuan K1–K12 — cek ≥ 10 rujukan path:baris.
3. **Klaim "paper vs kode tidak cocok"** (t-of-n vs N-of-N; §2.1 "single-key" vs §5; Tabel 2 MUL-IN melaporkan nama gen; "TFHE" tidak ada di teks) — benar atau berlebihan?
4. **Klaim tentang dokumen kanonik kita** (§7.5: CLAUDE.md §3B Tier 3 / MASTER §5A "Following PRISM" untuk spike-in; "TFHE" di MASTER §3 / SLR §1(a); ADD-IN di MASTER §3) — benar?
5. **Bahasa bayi & kejelasan** untuk mahasiswa S3 berlatar kriptografi klasik: analogi tepat? ada istilah tanpa penjelasan? contoh hitungan tangan benar dan berlabel ilustrasi?
6. **Sitasi/angka tak bersumber**, PMCID/DOI yang tidak dicek, kalimat yang melampaui sumber; Markdown rusak.

## Keluaran satu-satunya
`internal_review/reviews/review_LIT1_PRISM_notes_v1_2026-11-25.md` (Bahasa Indonesia): ringkasan, verdict 1–6, temuan KRITIS/PENTING/MINOR (berkas:baris), daftar perbaikan wajib. Jangan menyalin kode PRISM ke repo (kutip pendek + path:baris saja).
Laporan akhir: path + 3–5 temuan teratas.
