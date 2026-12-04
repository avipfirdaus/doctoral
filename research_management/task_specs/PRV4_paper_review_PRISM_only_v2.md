# PRV4 — Deck paper review versi 2: hanya PRISM, tanpa kata "bayi", 2026-12-02

**Permintaan @avip:** "Buat versi 2 yang hanya bahas PRISM saja dan hapus kata-kata bayi."

- **Dasar:** deck `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v1_2026-12-02.pptx` dan generatornya. Jangan ubah/ timpa v1 itu
  maupun deck formal.
- **Berkas baru:**
  - Deck: `presentations/paper_review/Paper_Review_PRISM_v2_2026-12-02.pptx`
  - Generator: `presentations/generators/build_paper_review_prism_v2.js`
- **Isi:** hanya PRISM (Akkaya, Erdoğmuş & Akgün 2025) + slide "PRISM vs riset saya" + "Artinya untuk riset saya" + kedua gambar
  (`figures/PhD_Research_Positioning_Shimizu_PRISM_v1_2026-12-02.png`, `figures/Two_Layer_Security_Architecture_v1_2026-12-02.png`, slide khusus, utuh).
  Semua slide Shimizu dihapus; Shimizu hanya boleh disebut singkat bila perlu (mis. di gambar posisi / daftar "tidak saya klaim"). Judul, kamus, referensi
  disesuaikan ke PRISM.
- **Bahasa:** tetap sederhana dan mudah dipahami (kalimat pendek, analogi, contoh angka kecil, ≈ untuk bacaan grafik, RENCANA untuk yang belum dikerjakan),
  tetapi **tidak ada kata "bayi"** di mana pun: judul, slide, notes, nama berkas, metadata. Ganti istilah semacam "bahasa bayi" dengan "bahasa sederhana"
  atau hapus saja.
- **Notes presenter** setiap slide tetap ada (format "Ucapkan: …", "Sebenarnya lebih rumit: …", "Kalau Sensei bertanya: …").
- Riset @avip disebut "pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit"; PRISM juga penyakit langka
  (menyaring varian, keluarga + kohort affected/unaffected).
- **QA:** metadata creator/lastModifiedBy = avip; grep 0 untuk Claude, AI, agent, thread, nama alat, REV+angka, C1, J1, **bayi**; render PDF dan cek visual
  semua slide. Tidak commit/push. Laporkan path deck, generator, PDF, jumlah slide, hasil grep.
