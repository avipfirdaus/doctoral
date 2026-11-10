# Catatan 2026-11-10: Pratapa & Essex (2024) dan status ambang a/b

## A. Ambang a/b bukan standar yang disepakati
- Nilai a/b (1/2, 1/3, 3/4) hanyalah contoh di harness uji kebenaran kriptografi (`jaccard_bfv_singlekey.py`), bukan definisi klinis dan bukan kesepakatan rumah sakit.
- Tidak ditemukan rujukan yang menetapkan ambang Jaccard untuk pencarian pasien serupa pada data genomik. Konvensi 0,5 berasal dari bidang lain (near-duplicate/MinHash), heuristik saja.
- Estimasi (asumsi, belum diukur): 1 varian bersama pada |q|=|x|=39 memberi J = 1/77 ≈ 0,013. 20 varian bersama pada |q|=|x|≈59 memberi J = 20/98 ≈ 0,20. Ambang 1/2 hanya terpenuhi untuk kerabat dekat. Di data sintetis, 1/2 dan 3/4 memberi recall 0.
- Rencana: kalibrasi tau empiris pada data asli (distribusi J pasangan "penyakit sama" ditanam vs latar belakang, ROC/recall pada FPR target), laporkan sweep a/b sebagai parameter kueri. Hitung biaya Query Budget B per tau berbeda.
- Larangan klaim: jangan menulis "ambang disepakati rumah sakit".

## B. Pratapa & Essex (2024), JISA 85, 103861 (teks penuh 13 hlm. dibaca)
Judul: *Secure similar patients query with homomorphically evaluated thresholds*. DOI 10.1016/j.jisa.2024.103861. CC BY 4.0. Kode: github.com/mounikapratapa/SecureSPQ_Code (belum dibuka).

Fakta terverifikasi dari teks:
- Keluaran Boolean: F(R_U, R_H) = 1 jika jarak <= t (hlm. 3). Hasil akhir = daftar rekaman pasien mirip (hlm. 6).
- Metrik: jarak Euclid kuadrat atas genotipe {0,1,2} pada lokus pilihan penanya (§3.2). Kecocokan 0-0 ikut dihitung.
- Enkripsi: HE aditif Okamoto-Uchiyama (CS_SPQ, setting faktorisasi bilangan bulat; bukan Paillier, bukan lattice). Ambang dievaluasi lewat quadratic residuosity / simbol Legendre (§3.3, Teorema 3.1). t masuk ke pembuatan kunci.
- Dua pihak (pengguna dan rumah sakit), semi-honest, satu putaran. Rumah sakit mendekripsi nilai tersamar dan memperoleh bit per rekaman; pengguna dan rumah sakit sama-sama tahu rekaman mana yang cocok (§5.1).
- Bukti keamanan menganggap tepat 0 atau 1 rekaman cocok; kasus banyak kecocokan dihilangkan (§6). Tidak ditemukan Query Budget atau analisis LD.
- Eksperimen: SNP 1000 Genomes diperbesar acak menjadi 100.000 rekaman sintetis, hingga 256 posisi (Tabel 5: maks 1359 posisi pada 256-bit), t = 0,50 (§7).
- Pembanding utama: Salem et al., PoPETs 2019 (ref. [13]): Boolean lewat sub-protokol pembanding multi-putaran. Tabel 1 (hlm. 3) memuat 14 karya (Wang 2015 s.d. Cheng 2023).
- §7.4: LSH (hiperbidang acak) plaintext di sisi rumah sakit sebagai optimasi (pi_A).

Implikasi kebaruan (berdasarkan satu paper ini saja):
- "Rilis keputusan 1-bit, bukan skor" bukan kebaruan murni (sudah ada di paper ini dan Salem 2019).
- Kontribusi yang masih tampak terbuka: Jaccard eksak tanpa pembagian untuk vektor sangat jarang; setting lattice multi-rumah sakit dengan dekripsi ke shares + MPC; Query Budget + analisis LD; LSH secret-shared.
- Klaim "belum ada yang memakai Jaccard di setting ini" belum boleh ditulis sebelum Salem 2019, SQUiD, Aziz 2017 dan lainnya dicek.
- Bukan pembanding benchmark langsung (Euclid <=256 posisi vs Jaccard L=4096/8192); bandingkan secara kualitatif kecuali kode diimplementasikan ulang.
