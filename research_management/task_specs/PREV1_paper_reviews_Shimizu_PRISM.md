# PREV1 — Paper review teks penuh: Shimizu 2015 dan PRISM 2025, 2026-12-01

**Permintaan @avip:** paper review untuk dua artikel, dengan membaca full paper secara lengkap. Satu thread per paper.
**Target:** bagian "Ringkasan 1 halaman" siap paling lambat **12.20 JST** (@avip rapat dengan Sensei pukul 13.00);
review lengkap boleh selesai sesudahnya. Laporkan saat ringkasan siap, lalu lanjutkan bila belum lengkap.

## Paper
- **Shimizu et al. 2015**, "Privacy-preserving search for chemical compound databases", *BMC Bioinformatics* 16(Suppl 18):S6,
  doi:10.1186/1471-2105-16-S18-S6 (open access; baca HTML/PDF BMC + Additional file 1, termasuk Alg. S1, Thm S1, Fig. 3, Tabel 2).
  → keluaran: `literature/notes/paper_review_Shimizu2015_v1_2026-12-01.md`
- **PRISM — Akkaya, Erdoğmuş & Akgün 2025**, *Bioinformatics* 41(10) btaf468, doi:10.1093/bioinformatics/btaf468 (open access; baca
  teks utama + supplementary). Catatan lama yang SUDAH ADA (baca untuk dibandingkan, jangan disalin mentah):
  `literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md` (termasuk audit kode `github.com/mdppml/PRISM` commit `f67470a`).
  → keluaran: `literature/notes/paper_review_PRISM_Akkaya2025_v1_2026-12-01.md`

## Format review (bahasa Indonesia, istilah teknis Inggris boleh)
0. **Ringkasan 1 halaman** (untuk dibaca @avip sebelum rapat): masalah, ide inti, hasil utama, 3 kelebihan, 3 kelemahan, dan
   "hubungannya dengan riset kita" dalam 3–5 kalimat.
1. Metadata (judul, penulis lengkap, venue, DOI — cek Crossref sendiri), kode/data yang tersedia.
2. Masalah & motivasi; model ancaman (pihak, asumsi, apa yang dilindungi, apa yang bocor).
3. Metode: primitif kriptografi, protokol langkah demi langkah, rumus inti (dengan nomor persamaan/algoritma di paper).
4. Analisis keamanan: definisi, teorema, bukti (seberapa formal), serangan yang dibahas.
5. Eksperimen: data, parameter, tingkat keamanan, mesin, angka utama (dengan nomor tabel/gambar). Tandai angka yang dibaca dari grafik.
6. Kelebihan dan kelemahan/keterbatasan (yang diakui penulis vs temuan Anda sendiri).
7. **Relevansi untuk riset kita** (Encrypted Similar-Patient Search for Rare Disease; lihat CLAUDE.md §3 dan
   `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3e): apa yang sudah mereka lakukan sehingga tidak boleh kita klaim,
   apa bedanya secara konkret (objek data, skema, ambang, model ancaman, keluaran), apa yang bisa kita pakai/kutip, dan pertanyaan yang mungkin
   diajukan reviewer/Sensei beserta jawaban singkat.
8. Kutipan penting (pendek, dengan halaman/bagian).

## Aturan
- Baca teks penuh sendiri; setiap klaim tentang isi paper diberi lokasi (bagian/halaman/tabel). Bila sesuatu tidak ditemukan, tulis "tidak ditemukan".
- Bedakan fakta dari paper vs analisis Anda. Sitasi lain hanya dari CLAUDE.md §4, `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`,
  atau DOI yang Anda cek sendiri di Crossref.
- Jangan ubah berkas lain. Tidak commit/push.
