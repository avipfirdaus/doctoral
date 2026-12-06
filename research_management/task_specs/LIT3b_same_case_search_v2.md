# LIT3b — Revisi catatan pencarian kasus sama ke v2 (setelah REV23), 2026-12-04

**Agen:** thread Claude. Reviewer berikutnya = thread Antigravity terpisah (bukan Anda).
**Masukan:** `internal_review/reviews/review_LIT3_same_case_v1_2026-12-04.md` (REV23: TERIMA DENGAN REVISI, 5 mayor, 6 minor).
**Berkas:** `literature/notes/same_case_search_v1_2026-12-02.md` → buat `literature/notes/same_case_search_v2_2026-12-04.md`; v1 → `_archive/literature/notes/` via `git mv`.

**Kerjakan:**
1. Terapkan semua temuan mayor dan minor REV23, termasuk:
   - koreksi PatDiscover (varian CKKS, BFV Iliashenko–Zucca, keluaran bisa SUM, §5.4 *frequency attacks* + rate-limiting, kolusi Discovery Server + klien, Appendix C);
   - hapus nama "PhenoPriv" untuk Jagadeesh 2019;
   - kalimat pembeda C1 harus menyebut kebocoran c_i, |q| dan zero-row peeling ke RS pemegang kunci (CLAUDE.md §7 2026-12-01).
   Bila tidak setuju dengan satu temuan, jangan terapkan; tulis alasannya.
2. Tambahkan paper yang terlewat:
   - MedCo 2019 (doi:10.1109/TCBB.2018.2854776);
   - BLOOM, Yuan 2017, Drynx, COLLAGENE, Zhou 2026, FedPSS, Shen 2026;
   - sumber Jepang: IRUD / IRUD Exchange, MGeND, PubCaseFinder, Shimizu–Nuida–Rätsch 2016, Ishimaki 2016, Sudo 2019, Nakagawa 2022.
   Untuk setiap paper:
   - cek sendiri DOI-nya via Crossref sebelum ditulis;
   - baca abstraknya (teks penuh bila open access);
   - isi kolom tabel yang sama dengan entri lain.
3. Perbarui daftar klaim "pertama" yang dilarang dan rekomendasi kutipan untuk C1/J1, dengan mempertimbangkan MedCo (kunci kolektif HE, eksplorasi kohort).
4. Tandai jelas yang hanya dari abstrak vs teks penuh. Zhao dkk. 2019 tetap "belum terbaca (paywall)".

**Aturan:**
- Sitasi hanya dengan DOI yang dicek; selain itu tandai [PERLU VERIFIKASI].
- Jangan ubah CLAUDE.md atau berkas lain.
- Tidak commit/push.

**Laporan:**
- path;
- daftar temuan REV23 → DITERAPKAN / DITOLAK (alasan);
- daftar paper baru (DOI dicek);
- perubahan pada daftar klaim terlarang;
- usulan teks untuk CLAUDE.md §4 (MedCo + penutupan catatan "§5.4 belum terbaca"), untuk disetujui @avip.
