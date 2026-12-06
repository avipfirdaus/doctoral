# PATCH22 — Terapkan temuan REV22 ke gambar dan deck, 2026-12-04

**Agen:** thread Claude. Reviewer berikutnya = thread Antigravity terpisah (bukan Anda).
**Laporan review:** `internal_review/reviews/review_decks_figures_v1_2026-12-04.md` (REV22). Terapkan SEMUA temuan mayor dan minor
F1-*, B1-*, P2-*, serta sisa minor bahan 4 (deck formal) bila murah. Bila Anda tidak setuju dengan satu temuan, jangan terapkan; tulis alasannya di laporan.

**Bahan dan versi baru (CLAUDE.md §5D: versi baru = berkas baru; versi lama → `_archive/<path sama>/` via `git mv`; jangan hapus):**
- Gambar: generator `scripts/figures/generate_positioning_architecture_v1.py` → `_v2.py`, keluaran
  `figures/PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.{png,svg}`, `figures/Two_Layer_Security_Architecture_v2_2026-12-04.{png,svg}`.
- Deck bahasa bayi → `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v2_2026-12-04.pptx` (bump konstanta di
  `presentations/generators/build_paper_review_shimizu_prism_bahasa_bayi.js`; pakai gambar v2) + `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v2_2026-12-04.md`.
- Deck PRISM → `presentations/paper_review/Paper_Review_PRISM_v3_2026-12-04.pptx` (generator `build_paper_review_prism_v2.js`: bump nama keluaran; judul/footer di slide
  cukup "Paper review PRISM 2025"; pakai gambar v2).
- Deck formal: hanya bila Anda menambal minor-nya → `Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx`; kalau tidak, biarkan.

**Inti perbaikan (detail di laporan REV22):**
- Shimizu 2015: bukan "only the sign is released". Klien pemegang kunci tetap mendekripsi nilai TĪ asli di antara *dummy* heuristik; tujuannya hitungan
  (count). Sumber: `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md` baris 36, 54–56, 114.
- Noise flooding: jangan tulis "σ_flood ≥ 2⁴⁰·σ" sebagai syarat proyek; ikuti `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3c
  (parameter diturunkan untuk Q = B(N+1+k)).
- "download time grows" = waktu unduh, bukan unggah.
- Tabel hasil PRISM: tambahkan ukuran dataset de novo (6,4 juta varian, 16 sampel) sesuai review PRISM v2; "≈" hanya untuk angka baca grafik.

**Aturan yang tetap berlaku:**
- Tidak ada "Claude"/"AI"/agen/thread/nama alat/nomor REV/"C1"/"J1"/venue di slide, catatan, metadata (author = avip); hapus juga sisa "PptxGenJS" di metadata bila bisa.
- Deck PRISM tanpa kata "bayi" dan "bahasa sederhana".
- Tanpa kata "pertama". Kalimat baku riset dan kalimat posisi PRISM (CLAUDE.md §7 2026-12-02) tidak diubah.

**Bukti selesai:**
- grep XML (slide, notes, docProps, chart, xlsx tertanam) untuk kata terlarang = 0;
- jumlah slide sama;
- render PDF dengan soffice di scratchpad Anda (bukan repo) dan cek visual slide yang berubah;
- sha256 setiap berkas baru.

Tidak commit/push. Jangan unggah ke Drive.

**Laporan:**
- daftar temuan → TERTUTUP / DITOLAK (alasan);
- path berkas baru dan berkas yang diarsipkan;
- hasil grep;
- sha256;
- path PDF hasil render.
