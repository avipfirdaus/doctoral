# PRV3 — Deck paper review versi bahasa bayi (Shimizu 2015 & PRISM 2025), 2026-12-02

**Permintaan @avip** (diteruskan thread G10k2): "Buatkan ppt baru terkait paper review 2 jurnal itu dengan menyertakan gambar itu dan gunakan
bahasa bayi dalam penjelasannya juga sertakan notes presenter bahasa bayi agar mudah. Acuan di file Penjelasan bahasa bayi."

1. **Jangan menimpa** deck formal `presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx`. Berkas baru:
   - Deck: `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v1_2026-12-02.pptx`
   - Generator: `presentations/generators/build_paper_review_shimizu_prism_bahasa_bayi.js`
2. **Acuan penuh:** `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md` (tidak ada fakta baru di luar
   dokumen ini dan review v2). Isi slide bahasa Indonesia "bahasa bayi": kalimat pendek, analogi (perpustakaan resep rahasia, kotak terkunci,
   gembok bersama, panitia pemegang potongan kunci, dll.), contoh angka kecil; tanda ≈ untuk bacaan grafik; label RENCANA untuk bagian riset yang
   belum dikerjakan. Riset @avip selalu disebut "pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit";
   PRISM juga penyakit langka (bedanya menyaring varian vs mencari pasien; PRISM juga kohort affected/unaffected).
   Visual: diagram/kartu/tabel sederhana; boleh memakai ulang chart native dari deck formal.
3. **Speaker notes setiap slide** dalam bahasa bayi: kalimat lisan pendek siap dibaca, plus "Sebenarnya lebih rumit: …" dan antisipasi pertanyaan bila relevan.
4. **Wajib** sertakan dua PNG (embedded penuh, rasio aspek terjaga, tidak terpotong), masing-masing satu slide khusus:
   - `figures/PhD_Research_Positioning_Shimizu_PRISM_v1_2026-12-02.png` — "Peta posisi riset"; notes menjelaskan tiap tingkat (prior art → dua celah → kontribusi RENCANA).
   - `figures/Two_Layer_Security_Architecture_v1_2026-12-02.png` — "Arsitektur keamanan dua lapis"; notes menjelaskan alur kiri→kanan secara sederhana.
   Gambar berbahasa Inggris; jelaskan istilahnya di slide/notes.
5. **QA:** metadata creator/lastModifiedBy = avip; 0 kata terlarang (Claude, AI, agent, thread, nama alat, REV+angka, C1, J1) di seluruh XML pptx,
   notes, dan generator output; render LibreOffice → PDF → cek visual semua slide. Tidak commit/push.
6. **Laporan:** path deck, generator, PDF; jumlah slide; hasil grep; hal yang belum pasti.
