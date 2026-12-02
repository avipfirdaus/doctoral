# PRV2 — Deck presentasi paper review: Shimizu 2015 dan PRISM 2025, 2026-12-02

**Permintaan @avip:** PPT untuk mempresentasikan dua paper review, dari sudut pandang @avip sebagai orang yang membaca dan membahas paper.
Paparan harus mudah dipahami, dengan banyak visualisasi. Rapat dengan Sensei hari ini 2026-12-02 pukul 12.00 JST → **deck siap ≤ 10.00 JST**.

## Sumber (satu-satunya sumber isi)
- `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md`
- `literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md`
- Untuk posisi riset kita: deck `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` slide 19–20 dan CLAUDE.md §3–§4, §7.
Angka hanya dari kedua review di atas (atau paper aslinya). Angka yang dibaca dari grafik diberi tanda "≈ (read from figure)".

## Larangan mutlak (cek sebelum lapor)
- Tidak ada kata "Claude", "AI", "agent", "thread", "Antigravity", "Gemini", "GPT", "Codex", "generated", "coordinator", "REV19/REV20" atau sejenisnya
  di teks slide, catatan pembicara, judul, maupun metadata berkas (docProps: author/creator/lastModifiedBy/title — set author = "avip" atau kosong).
- Sudut pandang orang pertama @avip: "I read…", "My observations", "In my view", "What this means for my research". Review independen internal
  disebut "after re-checking against the full text" bila perlu, tanpa nama alat.
- Venue/tenggat konferensi tidak dibahas.

## Struktur yang disarankan (±16–20 slide inti, bahasa Inggris sederhana; naskah pembicara bahasa Indonesia)
1. Judul + "Why these two papers" (PRISM = titik awal proposal; Shimizu = paling dekat secara teknik).
2. Untuk tiap paper: masalah (1 slide, visual), cara kerja (diagram alur pihak-pihak + apa yang terenkripsi/terbuka), model ancaman
   (siapa melihat apa — diagram/tabel berwarna), hasil utama (grafik/tabel yang digambar ulang dari angka review; tandai bila dibaca dari gambar),
   kelebihan / kelemahan (kartu), "my observations" (temuan sendiri, mis. Shimizu 0/0, angka 3 GB yang tidak konsisten, Alg. S1 hanya benar untuk b−a=1;
   PRISM: plaintext ke peneliti, tidak ada bukti formal, asimetri mesin di Gbr. 3).
3. Visual kunci wajib:
   - Identitas Z_i ↔ Tversky berambang Shimizu Def. 1 (α=β=1, θ=a/b), dengan contoh angka kecil.
   - Shimizu Fig. 3: batas atas peluang (Eq. S1) vs x untuk θ = 0,7–1,0 (pakai tabel nilai hitung ulang di review v2, skala log).
   - PRISM: ADD-IN vs MUL-IN dan 2PC (Gbr. 3/4, dibaca dari gambar, tandai ≈), plus catatan asimetri 360 vCPU vs 2×44 vCPU WAN.
   - Tabel pembanding 3 kolom: Shimizu / PRISM / riset saya (objek data, skema, fungsi, keluaran, model ancaman, bukti formal).
4. "What this means for my research": apa yang tidak boleh saya klaim (daftar), apa bedanya secara jujur (trade-off dua arah, C1 lebih lemah dari PRISM
   terhadap pemegang kunci; Stage 2 menutupnya), apa yang saya pakai/kutip.
5. Penutup: 3 pelajaran utama + pertanyaan untuk diskusi.
6. Lampiran: referensi (DOI dari review, sudah dicek Crossref).

## Teknis
- Ikuti gaya dan perangkat deck PR3 (`presentations/generators/build_progress_report_3.js`, pptxgenjs; skill pptx). Grafik = chart pptx native atau
  gambar yang Anda buat sendiri ke `experiments/figures/` (versi + tanggal), bukan salinan gambar paper (hak cipta; gambar ulang dari angka).
- Keluaran:
  - Deck: `presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx`
  - Generator: `presentations/generators/build_paper_review_shimizu_prism.js`
  - Naskah pembicara (Indonesia, bahasa mudah, per slide + jawaban siap pakai untuk 6–8 pertanyaan Sensei):
    `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md`
- Render ke PDF (soffice) ke scratchpad Anda, cek visual setiap slide (tidak terpotong/tumpang tindih), dan grep larangan di atas pada XML pptx + naskah.
- Tidak commit/push. Laporkan: path, jumlah slide, path PDF, hasil grep larangan, dan hal yang belum pasti.
