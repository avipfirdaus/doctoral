# PATCH WP6h: naskah C1 v5 -> v6 (narasi nested population tiers; teks saja)
Keputusan @avip (2026-12-13): JPT, EAS, ALL tetap tiga tier utama (tabel dan gambar hasil utama tidak berubah). Jangan ubah angka hasil.
Berkas baru `C1_master_v6_<tanggal>.tex` (v5 ke `_archive/` via git mv; .bib tetap kecuali perlu). Baca hanya Experimental Setup (Empirical Evaluation), Discussion, abstrak/kontribusi, dan baris yang menyebut tier.
R1 Pakai istilah "nested population tiers" konsisten: JPT subset EAS subset ALL, satu VCF 1000G chr22; nyatakan bukan kohort independen dan bukan replikasi.
R2 Satu kalimat justifikasi: tier memberi kondisi eksperimen berbeda (ukuran DB N = 104/504/2.504, komposisi populasi, sparsity pembawa median |x_i| 6-125) untuk menilai retrieval, biaya, kebocoran.
R3 Satu kalimat: EAS = kondisi menengah antara JPT homogen dan ALL besar+beragam.
R4 Netralkan bahasa kausal (termasuk "denser JPT" dan FPR 0.41 vs 0.72 di Evaluation): laporkan sebagai perbedaan antar tier, tanpa menyebut ukuran/ancestry sebagai penyebab AUC/sparsity/kebocoran.
R5 Discussion/Limitations: satu kalimat bahwa ukuran, komposisi, dan panel berubah bersamaan (confounded), jadi tidak ada klaim kausal.
R6 Analisis per super-populasi BUKAN di naskah ini; tambahkan hanya satu kalimat bahwa analisis per ancestry adalah pekerjaan suplemen lanjutan (tanpa angka).
R7 Fokus, kontribusi, batasan keamanan, abstrak (<= 110 kata, <= 7 angka) tidak berubah.
Ditambah minor WP6g: pulihkan "decrypts $Z_i$ and" di caption Fig. 1; `$N$` di caption Fig. 3. Jika caption ada di generator gambar, jangan ubah generator bila tidak perlu; bila perlu tulis versi baru dan jalankan ulang, angka tetap 321/321.
Aturan tetap: double-blind, tanpa nama venue/kode internal, tanpa klaim first/novel, tanpa "threshold agreed by hospitals". <= 6 halaman, 0 overfull/undefined, Author kosong. Jangan commit. Laporan <= 15 baris dengan daftar perubahan per R.
