# REV22 — Review independen deck & gambar 2026-12-02 (+ cek ulang tambalan REV21), 2026-12-04

**Agen:** thread review Antigravity, read-only. Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:**
1. Gambar `figures/PhD_Research_Positioning_Shimizu_PRISM_v1_2026-12-02.{png,svg}` dan `figures/Two_Layer_Security_Architecture_v1_2026-12-02.{png,svg}`
   (generator `scripts/figures/generate_positioning_architecture_v1.py`; brief `research_management/task_specs/FIG1_positioning_architecture_png.md`).
2. Deck bahasa bayi `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v1_2026-12-02.pptx` (31 slide; generator
   `presentations/generators/build_paper_review_shimizu_prism_bahasa_bayi.js`; Penjelasan `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md`;
   brief `research_management/task_specs/PRV3_paper_review_deck_bahasa_bayi.md`).
3. Deck `presentations/paper_review/Paper_Review_PRISM_v2_2026-12-02.pptx` (20 slide; generator `presentations/generators/build_paper_review_prism_v2.js`;
   brief `research_management/task_specs/PRV4_paper_review_PRISM_only_v2.md`).
4. Cek ulang tambalan REV21 pada `presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx` + naskah: setiap temuan di
   `internal_review/reviews/review_paper_review_deck_v1_2026-12-02.md` → TERTUTUP / SEBAGIAN / TERBUKA.

**Sumber kebenaran:** `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md`, `literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md`,
paper asli (doi:10.1186/1471-2105-16-S18-S6; doi:10.1093/bioinformatics/btaf468, PMC12512125), CLAUDE.md §3, §4, §7 (terutama 2026-12-01 dan 2026-12-02).

**Periksa (semua bahan):**
- Angka/klaim cocok dengan sumber; angka baca-grafik ditandai "≈"; RENCANA dibedakan dari hasil.
- Teknis benar: Z_i ↔ Tversky Shimizu Def. 1; PRISM = filter per lokus, kode publik N-of-N, keluaran plaintext ke peneliti; C1 single-key membocorkan c_i,
  |q| dan sebagian besar q ke RS pemegang kunci; aturan Stage 2 (koin publik komite, mask R_t di Enc2Share, MPC dishonest-majority, Mode B membuka indeks i).
- Tidak ada overclaim; tidak ada kata "pertama" (lihat daftar larangan CLAUDE.md §7 2026-12-02). Kalimat posisi: PRISM menyaring varian, @avip mencari pasien.
- Kalimat baku riset: "pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit".
- Larangan: tidak ada "Claude"/"AI"/agen/thread/nama alat/nomor REV/"C1"/"J1"/venue di slide, catatan pembicara, metadata (author = avip). Deck PRISM v2: tanpa kata
  "bayi" dan "bahasa sederhana" (cek XML, termasuk notes dan docProps).
- Bahasa bayi: analogi tidak membuat klaim teknis yang salah.
- Tampilan: render ke PDF (soffice --headless) di folder sementara Anda (bukan di repo), cek tiap slide/gambar: terpotong, tumpang tindih, kontras, terbaca di proyektor.

**Keluaran:** satu berkas baru `internal_review/reviews/review_decks_figures_v1_2026-12-04.md`: putusan per bahan (TERIMA / TERIMA DENGAN REVISI / TOLAK),
temuan bernomor (kritis/mayor/minor) dengan lokasi (slide/baris), bukti, usulan perbaikan; tabel status temuan REV21. Jangan ubah berkas lain. Tidak commit/push.
Laporan akhir: path berkas, putusan per bahan, jumlah temuan per tingkat.
