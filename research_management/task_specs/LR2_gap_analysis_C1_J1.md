# Brief LR2 — Claude (deep research): Gap yang membuat C1 layak + baseline novelty J1

> Pemilik riset: `@avip`. Dibuat 2026-11-10 sebagai sesi Claude mandiri (bukan koordinator).
> **Pakai skill `anthropic-skills:deep-research`** untuk riset literatur (subagen paralel, banyak sumber).

## Baca dulu
1. `CLAUDE.md` (§2 lingkup C1/J1, §3 notasi, §4 sitasi terverifikasi) dan `MASTER_RESEARCH_PLAN.md` §1 (klaim novelty).
2. `experiments/results/novelty_validation_v1_2026-11-10.md` — temuan kunci:
   - Z_i tanpa pembagian **sudah ada**: Essex, IEEE TIFS 2019 (threshold Dice, AHE, output 1 bit) dan paten Brainlab US11750364B2.
   - Rilis 1 bit + batas kueri (DP sparse vector) **sudah ada**: Salem et al., PoPETs 2019.
   - Klaim yang belum ditemukan pesaingnya: multiparty BFV + decryption-to-shares + bit MSB di MPC untuk pencarian pasien serupa multi-RS; batas kebocoran teori-informasi dengan LD.
3. Bila sudah ada: `research_management/reports/slr_expansion_v1_2026-11-10.md` (sapuan SLR Antigravity). Jangan ulangi yang sudah ada di sana; tambahkan.

## Pertanyaan riset
**A. C1 (IEEE ICCE-TW 2027, 2 halaman, single-key BFV).** Kontribusi apa yang masih *benar-benar* baru dan layak untuk
konferensi 2 halaman, setelah Essex 2019 dan Salem 2019? Uji kandidat ini (dan cari yang lain) terhadap literatur:
- Jaccard vs Euclidean/Hamming/Dice pada vektor varian langka ultra-sparse (inflasi 0-0), dengan ROC pasangan *planted* ClinVar.
- SIMD BFV (1 ciphertext per pasien, atau **beberapa pasien per ciphertext**) vs AHE per elemen (Essex/Pratapa: DGK/Okamoto–Uchiyama/Paillier): biaya, ukuran ciphertext, depth.
- Guard eksplisit (vektor kosong, wrap-around mod t) dan pemilihan t untuk varian langka.
- Kalibrasi τ = a/b empiris untuk penyakit langka (belum ada standar klinis — cari apakah ada literatur ambang kemiripan genotipe/fenotipe pasien, mis. Matchmaker Exchange, Exomiser, phenotype similarity).
- Apakah ada paper yang sudah melakukan ambang Jaccard/Dice dengan BFV/BGV/CKKS SIMD pada data genomik? (Kalau ada, C1 harus bergeser lagi.)
Untuk setiap kandidat: siapa yang sudah melakukannya (DOI), apa yang tersisa, dan apakah cukup untuk 2 halaman.

**B. J1 (IEEE Access, Q1).** Bangun baseline perbandingan yang kuat:
- Tabel model ancaman: siapa pegang kunci, siapa tahu skor/bit/indeks, jumlah pihak, kolusi, budget kueri — untuk
  Essex 2019, Salem 2019, Pratapa & Essex 2024, PRISM 2025, Namazi 2025, Zhu 2022, Asharov 2018, Wang 2015, Jagadeesh 2017, SecurED 2025, Mouchet 2021, dan paper baru yang Anda temukan.
- Pekerjaan hybrid HE→MPC / threshold-FHE decryption-to-shares / konversi share yang paling dekat (genomik maupun umum), terutama 2020–2026.
- Pekerjaan batas kebocoran untuk kueri berulang (Beacon, DP-SVT, teori informasi, LD) dan bagaimana Teorema 1 dibedakan.
- Baseline eksperimen yang wajar untuk benchmark J1 (implementasi publik yang bisa dijalankan: kode PRISM, SecureSPQ_Code, MP-SPDZ, Lattigo/OpenFHE multiparty).

**C. Perluas.** Gap lain yang belum ada di G1–G6 (`SLR_Research_Gap_Analysis.md` §4) dan layak dipertimbangkan.

## Aturan
1. **Jangan mengarang.** Setiap paper punya DOI/arXiv/ePrint yang dibuka; tandai `[penuh]`/`[abstrak]`; yang tidak terverifikasi → `[PERLU VERIFIKASI]`.
2. Notasi CLAUDE.md §3; jangan menulis "threshold agreed by hospitals".
3. **Hanya menulis:** `experiments/results/gap_analysis_C1_J1_v1_2026-11-10.md` (boleh lampiran `_sources` di folder yang sama).
   Jangan mengubah dokumen kanonik, skill, `papers/`. Tidak commit/push. Tidak mengunduh data klinis.
4. Laporan akhir ke @avip dalam Bahasa Indonesia.

## Format keluaran
1. Ringkasan eksekutif (≤ 10 kalimat): rekomendasi kontribusi C1 (1–3 opsi, diurutkan) dan klaim inti J1.
2. Bagian A, B, C sesuai pertanyaan di atas, dengan tabel.
3. Daftar pustaka baru (format IEEE + DOI) dan daftar yang gagal diverifikasi.
4. Usulan perubahan (bukan perubahan langsung) untuk CLAUDE.md §2/§4 dan MASTER §1.
5. Hal yang belum terjawab.
