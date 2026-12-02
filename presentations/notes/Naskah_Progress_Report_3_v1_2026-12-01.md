# Naskah Progress Report 3 (v1, 2026-12-01): fokus ulang ke security

Deck: `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` (21 slide inti + 5 lampiran, slide berbahasa Inggris; slide 19–20 tentang kesinambungan ke Stage 2 ditambahkan 1 Des pukul 11.07).
Generator: `presentations/generators/build_progress_report_3.js`. Brief: `research_management/task_specs/PR3_progress_report_security_refocus.md`.
Sumber utama: `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (selanjutnya "usulan v7").

Revisi REV19 (1 Des malam; `internal_review/reviews/review_PR3_deck_v1_2026-12-01.md`, TERIMA DENGAN REVISI): M1–M5 dan m1, m2, m4–m8 (bagian deck/naskah) diterapkan; rapat dipindah ke 2 Des pukul 12.00 JST.

Aturan deck ini: tidak membahas venue, tenggat konferensi, aturan kelulusan, atau jadwal publikasi. "Stage 1" = tahap single-key (C1);
"Stage 2" = tahap multi-rumah sakit (J1). Setiap angka punya label REAL / SYNTHETIC / ANALYSIS dan path sumber (daftar di akhir naskah).
Status review: WP1b (REAL) **diterima review independen (REV17, `internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md`)**; uji Paillier PAIL1 (SYNTHETIC) selesai 1 Des dan **diterima review independen (REV18, `internal_review/reviews/review_PAIL1_paillier_v1_2026-12-01.md`)**.

---

**Slide 1 — Judul.** Laporan ketiga. Sejak PR2 fokus riset dipindah: pencarian pasien serupa tetap objeknya, tetapi kontribusinya kini security.
Urutannya: dari mana kita datang, masalah yang ditargetkan, desain, kontribusi yang jujur, hasil sementara, yang masih kurang, dan pertanyaan.

**Slide 2 — Dari mana kita datang.** PR2 (24 Nov) menetapkan data REAL: 1000 Genomes Phase 3 chr22 v5b, 1.055.454 SNP bialelik, tiga tier
(JPT 104, EAS 504, ALL 2.504). "Langka" = MAF terlipat < 1% (JPT/EAS memakai EAS_AF, ALL memakai AF global), lokus polimorfik di tier, carrier = alel minor.
Uji validitas: INFO/AC sama dengan hitung ulang dari genotipe di 1.055.454 dari 1.055.454 SNP, jadi EAS_AF/AF berasal dari sampel yang sama, bukan referensi independen.
Pada panel JPT A1 (L = 8192) 69,8% lokus hanya punya satu salinan alel. Cek gnomAD: 2.747 dari 28.613 lokus usable JPT A1 (9,6%) tidak langka di gnomAD EAS.
ClinVar chr22: 43 SNV patogenik/likely patogenik ada di 1000G. Lalu masukan asisten Sensei: tenaga terlalu banyak ke bioinformatika dan statistik klinis,
padahal lab ini di bidang information security. Jawaban kami (27 Nov): similarity search menjadi objek, security menjadi kontribusi utama. (Angka gnomAD sama di versi v2 yang sudah memvalidasi CHROM/build: `experiments/results/maf_external_reference_v2_REAL_2026-11-25/`, direview REV8.)

**Slide 3 — Yang berubah.** Tetap: data WP1, aturan MAF, ketersediaan ClinVar, sirkuit BFV depth 1, kebenaran plaintext sebelum run terenkripsi.
Baru: model ancaman dan kebijakan kueri yang ditegakkan sistem, aljabar serangan 1 bit, cek literatur, baseline Paillier, review kebocoran.
Dibekukan/ditunda: ROC antar-metrik sebagai kontribusi, Jaccard tingkat gen, HPO, gnomAD/jMorp lanjutan, survei TEE/FPGA/packing; MPC dan multi-RS hanya di Stage 2.
Dua lapis yang dulu tercampur kini dipisah: Lapis 1 keamanan protokol (tidak ada pihak yang belajar lebih dari keluaran fungsionalitas ideal F_SPQ; dibuktikan dengan simulasi),
Lapis 2 privasi keluaran (apa yang bisa disimpulkan penanya adaptif dari bit yang dirilis; dibatasi kebijakan, diukur dengan serangan). Bukti Lapis 1 tidak menjamin Lapis 2.

**Slide 4 — Masalah.** Klinisi memegang vektor carrier q ∈ {0,1}^L, rumah sakit memegang x_i; pertanyaannya apakah Jaccard ≥ τ = a/b, dijawab 1 bit per rekam (Mode B)
atau 1 bit per kohort (Mode A). Uji tanpa pembagian: Z_i = (a+b)⟨q,x_i⟩ − a(|q|+|x_i|) ≥ 0, depth 1 di BFV, dengan Guard 1 dan Guard 2; ini tidak diklaim baru
(Shimizu 2015 Def. 1; Essex 2019). Masalah utamanya: 1 bit pun adalah oracle. Probe satu lokus q = e_j membuka x_ij bila τ ≤ 1/|x_i|; padding nol membuka x_ij bila
τ ≤ 1/(|q|+|x_i|−1); padding positif/group testing bekerja bila penyerang tahu r alel target. Pada Mode B, q = e_j dengan τ kecil membuka kolom j untuk semua pasien
dalam satu kueri. Serangan ini sudah terbit (Shimizu 2015, Edge & Coop 2020, Ney et al. 2020, Pagnin et al. 2014), jadi di sini hanya motivasi.

**Slide 5 — Model ancaman Stage 1.** Tiga pihak. Rumah sakit pemegang kunci (semi-honest) memegang x_i dan kunci rahasia; ia melihat Z_i, |q|, nilai cek γ, τ, dan identitas klinisi.
Cloud (semi-honest) hanya melihat ciphertext, dilindungi IND-CPA RLWE. Klinisi adalah musuh utama: boleh mengirim q tidak biner, norma palsu, τ adaptif.
Asumsi ditulis eksplisit: cloud tidak berkolusi dengan RS (kalau tidak, RS mendekripsi ⟦q⟧); pemilih koin r tidak berkolusi dengan klinisi; klinisi terautentikasi dan non-anonim (tanpa Sybil).
Di luar cakupan: ciphertext malformed (IND-CPA^D; Cheon et al. CCS 2024, Checri et al. CRYPTO 2024), dan kebocoran c_i serta |q| ke pemegang kunci (slide 11), yang baru selesai di Stage 2.

**Slide 6 — Desain Stage 1.** Klinisi mengenkripsi q sekali dan tidak mengirim |q|. Cloud menghitung ⟦c_i⟧ (1 ct×ct + 12 rotasi, + 1 automorfisme bila L = 8192),
⟦|q|⟧ dengan rotasi yang sama sekali per kueri, dan ⟦γ⟧ untuk cek biner. Pemegang kunci mendekripsi γ, |q|, Z_i, menerapkan kebijakan dalam plaintext, lalu hanya melepas bit.
Sirkuit: ⟦Z_i⟧ = (a+b)⟦c_i⟧ − a⟦|q|⟧ − a⟦|x_i|⟧; ⟦|x_i|⟧ disiarkan offline di L slot panel dengan tata letak baris yang sama; γ = jumlah slot (r·q)·(q − m) dengan
m_j = 1 di slot panel dan 0 di luar; r diambil setelah ⟦q⟧ diterima; k = 3 cek. Arah Stage 2 (rencana saja): 3 RS, kunci kolektif 3-of-3 tanpa dealer, Enc2Share dengan
noise flooding untuk mengubah ⟦Z_i⟧, ⟦|q|⟧, ⟦γ⟧ menjadi share aditif, satu perbandingan di MPC; tidak ada pihak yang melihat Z_i atau |q|; bukti simulasi semi-honest. Catatan REV17 M1: mask m bernilai 1 hanya di slot panel yang aktif (latar + slot cadangan yang sudah terisi lokus); slot cadangan yang tidak terpakai dan slot j ≥ L diberi 0, karena kalau tidak, kolom-kolom nol permanen itu menjadi slot dummy gratis untuk padding.

**Slide 7 — Kebijakan kueri.** Lima kebijakan: |q| dihitung ulang server (depth +0, 12–13 rotasi per kueri); cek biner acak (1 pt×ct + 1 ct×ct, depth 1, per kueri, ×k);
w_min ≤ |q| ≤ w_max (plaintext); τ_min > 1/w_min ketat dengan w_min ≥ 2 (cek a·w_min > b pada τ publik); budget B per klinisi, kegagalan cek memakan satu unit.
Kolom terakhir menunjukkan semua mekanisme ini sudah terbit (Shimizu 2015, EdalatNejad 2023, Raisaro 2017, Salem 2019); untuk τ_min hanya sebagian (Shimizu mengasumsikan θ ≥ 0,7).
Soundness cek biner (T2, aljabar SYNTHETIC): lolos palsu tepat 1/t per cek: 2^−16 (t = 65.537), 2^−19,98 (t = 1.032.193). Budget saja (k = 1, B = 20) hanya 2^−11,7 / 2^−15,7.
k = 3 memberi ≤ 2^−48 dan 2^−59,9 per kueri. Koin Fiat–Shamir r = H(⟦q⟧, i) bisa "digiling" offline, jadi butuh k = 8 (t = 65.537) atau k = 7 (t = 1.032.193).
Mask m memaksa slot tak terpakai bernilai 0. Pembatasan ukuran kueri w_min ≤ |q| ≤ w_max sendiri adalah kontrol klasik basis data statistik (Denning et al. 1979, "The Tracker"; daftar penulis masih [PERLU VERIFIKASI] di lit2 v2).

**Slide 8 — Apa yang dihentikan kebijakan, dan apa yang tidak.** Lemma: bit = 1 ⇔ c ≥ ceil(τ(u+v)/(1+τ)). τ_min > 1/w_min memblokir semua kueri dengan irisan c ≤ 1
(probe dan padding nol; 82.791.960 kasus, 0 pelanggaran). Group testing c ≥ 2 tidak terblokir (contoh w_min = 20, τ = 1/19, u = 20, v = 2, c = 2 → J = 1/10 ≥ τ).
Padding positif tetap bekerja bila v ≥ τ·w_min; pengetahuan awal minimum r_min = ceil(max(τ(w_min+v)/(1+τ), τv)) − 1 (bentuk tertutup, cocok dengan brute force pada 82.800 kasus).
Grafik: r_min vs v untuk w_min = 20 (tabel T2, aljabar, bukan data), misalnya τ = 1/10: v = 12 → 2, v = 60 → 7, v = 238 → 23. Rekam dengan v < τ·w_min aman,
tetapi juga tidak pernah cocok dengan kueri sah (titik buta utilitas). Untuk satu target, pada τ yang sama dan penyerang kuat, "bisa diprobe ⇔ bisa ditemukan".
Kesimpulan: kebijakan menaikkan pengetahuan awal yang dibutuhkan, tidak menutup kebocoran. T2: 31/33 cek PASS; 2 FAIL disengaja adalah klaim lama yang terbukti salah. Grafik kini tanpa label angka (sebelumnya bertumpuk); nilai r_min ada di tabel kecil di bawah grafik.

**Slide 9 — Temuan implementasi BFV SIMD (OpenFHE 1.6.1, SYNTHETIC).** (1) Bila norma hanya di slot 0, slot 1..n−1 dari ⟦Z⟧ memuat (a+b)⟨q,x⟩: 4095/8191 slot
(L = 4096) dan 8191/8191 (L = 8192). Perbaikan untuk single-key: siarkan ⟦|x_i|⟧ di slot panel dan pakai tata letak yang sama untuk ketiga suku; bila tidak selaras,
baris 2 membocorkan −a|q| (dipakai sebagai kontrol negatif). (2) Mask perkalian ×e0 setelah ct×ct merusak dekripsi: 0/20 benar pada t = 1.032.193, depth 1, log2 q = 120;
20/20 pada t = 65.537 atau depth 2 (log2 q = 180; ciphertext 256,8 → 385,0 KiB). Mask aditif 20/20. Jadi masking di Stage 2 harus aditif atau depth 2.
(3) Urutan cek biner penting: urutan harfiah (q·q − q)·r benar hanya 0–1/20 di t = 1.032.193 depth 1, sehingga 19 dari 20 kueri jujur akan ditolak; (r·q)·(q − m) benar 20/20 di semua sel.
(4) Pada L = 4096, angka 1 di slot 4096–4114 lolos cek 20/20 bila m = semua-1, dan ditolak 20/20 bila m = 1 hanya di panel. Catatan: OpenFHE 1.6.1 tidak punya EvalRotateRows;
penjumlahan slot = EvalRotate(+2^k, k = 0..11) dan untuk L = 8192 satu EvalAutomorphism(16383). 20 ulangan per sel = margin empiris, bukan analisis noise. Temuan 4 kini menyebut juga REV17 M1: m_j = 0 pada slot cadangan yang tidak terpakai di dalam [0, L).

**Slide 10 — Kebenaran dan biaya BFV (SYNTHETIC).** 1.904 evaluasi Z di 4 konfigurasi, 0 mismatch pada ⟨q,x⟩, Z, dan bit. Median (t = 1.032.193), L = 4096 / 8192:
enkripsi vektor 4,485 / 4,478 ms; ct×ct 6,839 / 6,811 ms; penjumlahan slot 14,846 / 16,139 ms; affine Z 0,318 / 0,320 ms; online per pasangan 31,023 / 32,330 ms.
Ciphertext 256,8 KiB, per pasien (vektor + norma) 513,7 KiB; kunci relinearisasi 513,1 KiB; kunci rotasi 6,01 MiB (L = 4096) dan 6,51 MiB (L = 8192).
Parameter n = 8192, log2 q = 120, HEStd_128_classic; mesin i5-9400 dengan OMP_NUM_THREADS = 1. Catatan: "online per pasangan" mengenkripsi ulang kueri untuk tiap pasangan
(sekitar 9 ms lebih kecil bila kueri dienkripsi sekali); cek kebijakan belum diukur waktunya; belum ada data REAL; dekripsi hanya untuk pengujian.

**Slide 11 — Kebocoran q di Stage 1 (review independen REV16; angka simulasi milik reviewer, SYNTHETIC).** Aljabarnya langsung: pemegang kunci tahu Z_i, a, b, |x_i|,
sehingga c_i = (Z_i + a(|q|+|x_i|))/(a+b) eksak untuk semua rekam. |q| = max_i(−Z_i/a − |x_i|) bila ada rekam dengan c_i = 0, bahkan tanpa mendekripsi ⟦|q|⟧
(rekam itu ada di 10/10 ulangan). Setiap rekam dengan c_i = 0 membuktikan q_j = 0 di seluruh supp(x_i) (zero-row peeling); irisan/LP lalu menetapkan q_j = 1.
Grafik (satu kueri, 10 ulangan, spektrum dikalibrasi ke N, L, rerata |x_i| WP1 REAL; disimulasikan in-memory oleh reviewer, tidak ada di `experiments/results/`):
lokus polimorfik terbukti 0 = 50,0 / 80,4 / 92,0 / 87,6 / 95,4 / 98,2%; alel kueri q_j = 1 pulih eksak (peeling) = 0,0 / 0,0 / 55,5 / 4,7 / 97,5 / 99,5%
untuk JPT-like (|q| 60), JPT-like (|q| 20), EAS-like L 4096, EAS-like L 8192 (|q| 32), ALL satu RS (N 835), ALL-like (N 2504). Data REAL (LD, singleton) bisa menggeser angkanya.
Mitigasi: randomisasi ρ·Z_i + s tidak layak di BFV depth 1 (Guard 2 menghabiskan hampir seluruh t; misalnya τ = 1/5, w = 500 → ρ ≤ 258); cloud shuffle π hanya parsial;
penyelesaian formal ada di Stage 2, karena tidak ada pihak yang mendekripsi Z_i.

**Slide 12 — Baseline Paillier: angka kelayakan pertama (SYNTHETIC; diterima review independen REV18, `internal_review/reviews/review_PAIL1_paillier_v1_2026-12-01.md`).** WP4b-A: Paillier 3072-bit, klinisi pemegang kunci. Klinisi mengirim
L + 1 ciphertext; rumah sakit menghitung ⟦Z_i⟧ = (a+b)·Σ_{j∈supp(x_i)}⟦q_j⟧ − a·⟦|q|⟧ − a·|x_i| di atas x_i plaintext miliknya, lalu me-re-randomisasi dengan r^N segar per rekam (REV16b).
ρ·Z_i + s dicabut karena klinisi jahat memecahnya dalam satu kueri dengan bobot superincreasing (REV16 K1).
Hasil PAIL1: 240/240 pasangan benar (0 mismatch Z dan bit); enkripsi kueri L lokus 104,65 s (L = 4096) dan 208,07 s (L = 8192); ukuran kueri 3,00 dan 6,00 MiB;
per rekam di rumah sakit 26,0–29,7 ms (|x_i| 20–250), didominasi re-randomisasi sekitar 25,5 ms; balasan per rekam 768 B. Satu core, `phe` Python tanpa optimasi.
Wajib dibaca dengan hati-hati: (1) ini **batas bawah untuk langkah protokol** (rilis 1 bit dan perlindungan klinisi jahat hanya menambah biaya), **bukan implementasi teroptimasi**
(tanpa r^N offline, CRT, packing); (2) **klinisi melihat Z_i eksak**, belum ada rilis 1 bit; (3) |q| dikirim klinisi dan tidak diverifikasi; (4) **belum dibandingkan secara adil dengan BFV**,
itu tugas WP4b (fungsi skor Z_i yang sama, hanya evaluasi, pada data REAL; bukan rilis 1 bit). Angka BFV OFHE1 v2 (SYNTHETIC) ditaruh berdampingan dengan catatan **tidak sebanding langsung**: BFV memakai OpenFHE C++, kedua sisi terenkripsi, cloud yang menghitung,
desain 1 bit; Paillier memakai `phe` Python, rumah sakit menghitung di atas x_i plaintext, dan Z_i dibuka. Trade-off keamanan lengkap ada di Lampiran B.

**Slide 13 — Kontribusi (1/2): yang sudah terbit.** Dari cek literatur WP9 dan dua review: offset Jaccard/Tversky tanpa pembagian (Shimizu 2015 Def. 1; Essex 2019; di BFV EdalatNejad 2023 Alg. 5);
hitung ulang |q| oleh server (Shimizu Alg. 1 langkah 5b; EdalatNejad Alg. 5); cek biner acak di BFV tanpa ZK (EdalatNejad §6.3/Alg. 4); serangan pada oracle ambang/jarak 1 bit
(Shimizu Teorema S1 setelah kueri hit; Pagnin 2014; Edge & Coop 2020; Ney et al. 2020); kueri dan DB sama-sama terenkripsi di cloud dengan HE lattice (SQUiD 2024 Fig. 4D; Kim & Lauter 2015);
komparasi BFV vs HE aditif (EdalatNejad Fig. 8; Titus 2018); frasa "trade-off privasi–utilitas" (Venkatesaramani 2023; Shimizu Fig. 3); ditambah rilis 1 bit, Enc2Share, budget kueri,
dan threshold PSI. Tidak satu pun diklaim baru.

**Slide 14 — Kontribusi (2/2): yang tersisa sempit.** Keputusan 1 Des: Stage 1 diposisikan sebagai studi sistem/empiris sempit dengan semua komponen dikutip. Tiga kandidat:
(1) lantai kebijakan (w_min, τ_min) untuk τ kecil pada vektor varian langka REAL, memperluas analisis kueri hit Shimizu (θ ≥ 0,7, hit jarang) ke rezim τ kecil di mana hit mudah didapat;
aljabar selesai (SYNTHETIC), kurva REAL belum; risikonya hasil negatif dan turunan pendek. (2) Pelajaran implementasi BFV SIMD (slide 9); terukur SYNTHETIC; mungkin sudah dikenal praktisi,
kebaruannya belum dicari khusus. (3) Evaluasi terkendali pada varian langka: 1000G REAL, L ∈ {4096, 8192}, ambang Jaccard, keamanan 128-bit di kedua sisi pembanding, parameter lengkap;
data siap (WP1b), kelayakan Paillier selesai (SYNTHETIC), run REAL belum; tidak ada klaim "pertama" tanpa pencarian terarah. Desain gabungan hanya kerangka penyajian: di sirkuit hanya Z_i, |q|, dan γ;
sisanya cek plaintext di pemegang kunci. Bobot security yang sebenarnya ada di Stage 2.

**Slide 15 — Data siap: panel tetap dan matriks carrier (WP1b, REAL; diterima review independen REV17, `internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md`, 0 ketidakcocokan terhadap VCF mentah).**
VCF divalidasi: 1.103.547 record, semua CHROM 22, 0 non-PASS; situs multialelik terpecah dikeluarkan. Panel = L − 64 lokus latar menurut peringkat hash ber-salt + 64 slot cadangan;
semua kunci ClinVar P/LP dikeluarkan dari latar. Median |x_i| (L = 4096 / 8192): JPT 61 / 125, EAS 15 / 31, ALL 6 / 12; maksimum JPT 93 / 168, EAS 36 / 73, ALL 32 / 53; semua ≤ w_max = 500.
Guard 1: ALL membuang 26 rekam kosong (L = 4096) dan 1 (L = 8192); JPT dan EAS tidak ada. Spot-check: 120 kolom dihitung ulang dari VCF mentah, 0 mismatch.
ClinVar chr22: 3.620 SNV P/LP, 43 ada di 1000G, maksimum 5 per gen, jadi signature satu gen dengan 20 lokus tidak tersedia dari lokus 1000G.
Pilot spike-in (SYNTHETIC_PILOT, pada salinan) **terlalu mudah**: AUC 0,997–1,0, dan norma |x_i| saja sudah memberi AUC sekitar 0,97 (REV17). Jadi pilot ini **bukan hasil**.
Langkah berikutnya: desain spike-in yang realistis (heterogenitas alel, penetrance lebih rendah). Tambahan REV17 M1 (temuan keamanan): slot cadangan yang tidak terpakai adalah kolom nol permanen di dalam [0, L); di WP4 mask cek biner harus m_j = 0 di sana (depth +0), kalau tidak klinisi jahat mendapat 21–44 slot dummy gratis untuk padding. AUC norma saja ±0,97 berlaku untuk EAS/ALL L = 4096 (JPT 0,85; EAS L = 8192 0,94).

**Slide 16 — Ringkasan hasil.** Satu baris per hasil dengan label, status, dan path. "Reviewed" berarti dicek thread review independen, bukan penulisnya.
WP1 dan uji MAF dicek dalam review deck PR2; gnomAD direview 24 Nov; WP1b selesai 1 Des dan diterima REV17; uji kelayakan BFV v2 menjawab review REV9;
aljabar serangan direview REV13; pemulihan q = hitungan reviewer; ρZ+s dan re-randomisasi Paillier = analisis dari review; baseline Paillier selesai 1 Des (SYNTHETIC) dan diterima REV18. Perbaikan REV19 m1: baris gnomAD kini merujuk versi v2 (`maf_external_reference_v2_REAL_2026-11-25/`, REV8); aljabar serangan "direview REV13, addendum belum direview"; ρZ + s dan re-randomisasi merujuk REV16 dan REV16b.

**Slide 17 — Yang masih kurang.** Penghambat hasil Stage 1: belum ada run BFV pada data REAL (WP4) dan biaya kebijakan belum diukur; WP4a belum mulai (similarity plaintext pada pasangan tanam
dengan TPR dan FPR, kalibrasi τ pada individu terpisah, kurva serangan kecil pada REAL); desain signature terbuka (satu gen vs multi-gen, k, jumlah kasus, split kalibrasi/uji; pilot terlalu mudah karena |x_i| saja memberi AUC ≈ 0,97);
perbandingan adil BFV vs Paillier (WP4b) belum ada dan Paillier masih membuka Z_i; tiga pencarian literatur terarah sebelum menulis. Keterbatasan yang diselesaikan kemudian: kebocoran c_i, |q|, dan sebagian besar q di Stage 1;
bukti formal belum ditulis (F_SPQ, sketsa bukti simulasi, parameter flooding diturunkan untuk Q = B(N+1+k) panggilan Enc2Share, bukan disalin "2^40σ"); ciphertext malformed (IND-CPA^D);
parameter Stage 2 (field perbandingan MPC, t, log2 q, n) belum ditetapkan, n = 16384 kemungkinan tetapi belum diukur; dokumen proyek masih menulis klinisi mengirim ⟦|q|⟧. Ciphertext malformed (IND-CPA^D) tidak ditangani di Stage 1 maupun di Stage 2 semi-honest; itu untuk tahap lanjut (ZK well-formedness). Juga dicatat: mask harus mengecualikan slot cadangan tak terpakai (REV17 M1).

**Slide 18 — Langkah berikutnya (urutan kerja, tanpa tanggal).** (1) desain spike-in realistis (heterogenitas alel, penetrance lebih rendah; WP1b sudah diterima REV17); (2) WP4a plaintext: pasangan tanam, TPR/FPR, kalibrasi τ, kurva serangan kecil;
(3) WP4 BFV pada REAL: dasar → + hitung ulang |q| → + cek biner k = 3, 0 mismatch dengan plaintext; (4) WP4b-A Paillier pada fungsi dan data yang sama, dengan/tanpa re-randomisasi;
(5) pencarian terarah, draf, mock review independen. Paralel untuk Stage 2: F_SPQ reaktif dan sketsa bukti simulasi (urutan hibrida), uji kecil Enc2Share (Lattigo multiparty BGV vs OpenFHE manual,
dengan flooding dan mask aditif di seluruh R_t), dan pemilihan jalur perbandingan MPC bersama t, log2 q, n. Langkah 4 kini ditulis "fungsi skor Z_i yang sama (hanya evaluasi), data REAL", karena WP4b-A tidak mencakup rilis 1 bit maupun cek kebijakan.

**Slide 19 — Dari Stage 1 ke Stage 2: yang dibawa dan yang berubah (PLAN; direvisi sesuai REV19 M1).** Alurnya: Stage 1 single-key (sirkuit BFV depth 1 untuk ⟦Z_i⟧, ⟦|q|⟧, ⟦γ⟧;
kebijakan kueri di pemegang kunci; data WP1b REAL yang sudah diterima REV17). Masalah yang ditemukan: RS pemegang kunci mendekripsi Z_i, sehingga mendapat c_i untuk semua rekam dan |q|,
lalu dengan zero-row peeling/LP memulihkan sebagian besar q (REV16, slide 11); randomisasi Z_i tidak layak di depth 1. Stage 2 dengan tiga rumah sakit tanpa pemegang kunci tunggal:
(1) CKG 3-of-3 tanpa dealer (s = s1 + s2 + s3); (2) cloud mengevaluasi **rumus depth 1 yang sama** untuk ⟦Z_i⟧, ⟦|q|⟧, ⟦γ⟧, tetapi koin cek r berasal dari **koin publik komite**
(komitmen lalu pembukaan seed setelah ⟦q⟧ diterima), bukan dipilih cloud, karena koalisi cloud + klinisi termasuk kelas lawan; bila t MPC ±52–60 bit, satu cek (k = 1) sudah cukup (usulan v7 §3a);
(3) Enc2Share dengan **mask aditif per rumah sakit di seluruh R_t, dibangkitkan di dalam langkah Enc2Share**, ditambah noise flooding, menghasilkan share; tidak ada pihak yang mendekripsi Z_i.
Flooding menutup sisi IND-CPA^D dari share dekripsi untuk RS semi-honest; ciphertext malformed dari klien jahat tetap ancaman terpisah; (4) MPC **dishonest-majority** (tahan 2 dari 3 RS berkolusi)
hanya untuk satu perbandingan per rekam (edaBits, MP-SPDZ) ditambah cek kebijakan; (5) keluaran: Mode A (1 bit, OR atas kohort) atau Mode B (1 bit per pasien; indeks rekam i ikut terlihat).
Yang dipakai ulang dari Stage 1: **aljabar** sirkuit depth 1 (Z_i, |q|, γ) dan uji kebenarannya, prinsip mask m, aturan kebijakan (dipindah ke dalam MPC), data WP1b REAL, desain spike-in,
ground truth plaintext, dan harness 0 mismatch. Yang **tidak** dipakai apa adanya: rencana rotasi/tata letak slot dan pemilihan koin r. Yang berubah: mask di seluruh R_t per rumah sakit di dalam Enc2Share;
flooding diturunkan untuk Q = B(N+1+k) panggilan; n, t, log2 q dipilih bersama field MPC. Usulan v7 §3c menulis "kemungkinan besar n = 16384" [PERLU VERIFIKASI, belum diukur]; bila benar,
matriks slot menjadi 2 × 8192, L = 8192 muat di satu baris (13 rotasi kolom, automorfisme konjugat 2n − 1 = 32767), jadi rencana rotasi Stage 1 tidak bisa disalin. Di luar model: ketiga RS berkolusi.
Sumber: usulan v7 §3a, §3c, §4, Lampiran C; REV16 M2; REV19 M1. Semua rencana, belum ada hasil.

**Slide 20 — Di mana kontribusi direncanakan (PLAN; direvisi sesuai REV19 M2 dan masukan koordinator).** Tabel per tahap, ditulis jujur, dengan kolom yang sudah diketahui dan wajib dikutip.
Stage 1: **hanya kerangka penyajian** (sejalan dengan slide 14): sirkuit depth 1 (Z_i, |q|, γ) ditambah cek kebijakan plaintext di pemegang kunci; kandidat kontribusinya lantai (w_min, τ_min) pada varian langka REAL,
pelajaran BFV SIMD, dan evaluasi terkendali 128-bit termasuk baseline Paillier. Yang sudah diketahui: **Shimizu et al. 2015** (BMC Bioinformatics 16(Suppl 18):S6, doi:10.1186/1471-2105-16-S18-S6):
offset Z_i identik dengan indeks Tversky berambang di Definition 1 dengan α = β = 1 dan θ = a/b; Shimizu juga sudah merilis tanda saja, server menghitung ulang |q|, dan Conclusion-nya menyebut
pencarian pola SNP di basis data genom pribadi sebagai arah lanjut (`literature/notes/paper_review_Shimizu2015_v1_2026-12-01.md` Bagian 7–8); juga EdalatNejad 2023 dan SQUiD 2024 (slide 13).
Status: hasil sementara ada (slide 8–12, 15), belum final.
Stage 2: (a) F_SPQ + sketsa bukti simulasi semi-honest untuk komposisi CKG → evaluasi → Enc2Share/flooding → MPC. Sudah diketahui: Enc2Share (Mouchet 2021); threshold BFV untuk penyakit langka (PRISM 2025);
MHE di kedokteran (FAMHE 2021, Geva 2023); edaBits/MP-SPDZ (Escudero 2020, Keller 2020); threshold PSI (Ghosh & Simkin 2019, 2023; Branco et al. 2021).
(b) Parameter flooding untuk Q = B(N+1+k) panggilan: smudging (Mouchet 2021); CPA^D FHE eksak/threshold (Cheon 2024, Checri 2024).
(c) Kebocoran keluaran 1 bit di bawah LD dan budget B: rilis 1 bit (Salem 2019, Pratapa & Essex 2024, Shimizu 2015); Beacon/LD (Shringarpure & Bustamante 2015, von Thenen 2019, Venkatesaramani 2023); budget (Raisaro 2017).
(d) Benchmark adil vs MPC murni, fungsi identik, LAN/WAN: MHE vs MPC (Mouchet 2021); Jaccard SNP privat di MP-SPDZ (Woods 2023). Semuanya rencana, belum ada hasil.
Later: t-of-M dengan RS offline (Helium 2024; kebaruan belum dicek), LSH dengan kebocoran pola akses, dan klien jahat (ZK well-formedness); LSH/ZK belum dicari.
Batas kebaruan: tidak ada blok penyusun yang diklaim baru; klaimnya ada pada komposisi, bukti, parameter, dan kebocoran yang diukur. Sumber: usulan v7 §3c, §3e, §4, Lampiran C; CLAUDE.md §4 #1, #2, #8, #10 dan §7 (2026-11-12).

**Slide 21 — Pertanyaan untuk Sensei.** (1) Apakah fokus security sudah tepat, dengan Stage 1 yang sempit (studi sistem/empiris, semua komponen dikutip) dan kontribusi security utama di Stage 2?
Alternatifnya: jadikan pengukuran serangan pada data REAL (kandidat 1) inti Stage 1. (2) Bolehkah kebocoran c_i, |q|, dan sebagian besar q ke pemegang kunci diterima sebagai keterbatasan
Stage 1 yang ditulis eksplisit? Usulan: ya, dengan cloud shuffle sebagai mitigasi parsial opsional. (3) Signature kasus tanam: satu gen (lokus ClinVar yang tidak ada di 1000G, diasumsikan homozigot REF),
multi-gen (43 lokus yang ada di 1000G), atau k lebih kecil? (4) Model klien: cukupkah "jahat hanya pada nilai q" (cek biner, norma dihitung ulang), dengan ciphertext malformed sebagai keterbatasan?
(5) Kedalaman bukti formal yang diharapkan di tahun pertama: sketsa atau bukti simulasi penuh? Untuk pertanyaan 3, REV17 §3.4–§3.5 menyarankan opsi hibrida: satu gen nyata berjangkar 1000G (PLA2G6 k = 4 atau ARSA k = 5) dengan tangga kesulitan, tanpa asumsi homozigot REF.

## Lampiran
- **A — Sketsa Stage 2 (judul tanpa kode internal):** kelas lawan menuntut MPC dishonest-majority; mask R_t dibangkitkan per RS di dalam Enc2Share; Q = B(N+1+k) per klinisi, dan sepanjang umur satu kunci kolektif U klinisi memberi U·Q panggilan kecuali kunci dirotasi (REV19 m6). Isi lainnya: F_SPQ reaktif (masukan, pemeriksaan, keluaran, kebocoran yang diizinkan, kelas lawan sampai koalisi cloud + klinisi + M−1 RS);
  kanal bocor (mask aditif seluruh R_t; σ_flood diturunkan untuk Q = B(N+1+k); log2 q, n, t bersama field MPC ±52–60 bit; dua jenis CPA^D); urutan hibrida H0–H4. Rencana saja.
- **B — Siapa melihat apa:** BFV single-key vs Paillier (usulan v7 §3b). Dikoreksi REV19 M4 / REV16b N2: dari satu Z_i klinisi tidak mendapat c_i dan |x_i| eksak (satu persamaan, dua peubah); yang bocor Z_i utuh, batas pada c_i dan |x_i|, dan alel tunggal lewat ΔZ_i dua kueri. Ukuran kueri: L ciphertext (L + 1 di PAIL1).
- **C — Daftar rujukan** (30 entri, dua kolom) dengan DOI dari CLAUDE.md §4 dan catatan lit2 v2 Bagian 6 / §5; ditambah Escudero, Keller, Denning et al. 1979, Venkatesaramani Genome Research, PRISM, FAMHE, Geva, Woods, von Thenen, Shringarpure, Ghosh & Simkin 2023, Branco 2021.
- **D — Log proses WP1b** (gambar kini berasio asli, ditumpuk atas–bawah; REV19 M5) (`experiments/figures/process_log_2026-12-01/02_*`, `03_*`).
- **E — Log proses OFHE1 v2 dan urutan cek biner** (`experiments/figures/process_log_2026-11-25/05_*`, `experiments/figures/process_log_2026-11-27/T2_binary_check_order_*`).

## Sumber setiap angka
| Slide | Angka | Label | Sumber |
|---|---|---|---|
| 2 | 1.055.454 SNP; tier 104/504/2.504; INFO/AC 1.055.454/1.055.454; 69,8% singleton; gnomAD 2.747/28.613 (9,6%); ClinVar 43 | REAL | `experiments/results/wp1_maf_REAL_2026-11-15/`; `experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL.md`; `experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL_addendum_v1_2026-11-24.md`; versi v2 dengan validasi CHROM/build (angka sama, REV8): `experiments/results/maf_external_reference_v2_REAL_2026-11-25/maf_external_reference_v2_REAL.md`; `experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md` |
| 4, 8 | Lemma, probe, padding, r_min, 82.791.960 / 82.800 kasus, contoh group testing, tabel r_min, 31/33 PASS | SYNTHETIC | `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` §1, §4 |
| 7 | 1/t, 2^−16, 2^−19,98, k = 3 → 2^−48 / 2^−59,9, B = 20 → 2^−11,7 / 2^−15,7, Fiat–Shamir k = 8 / 7 | SYNTHETIC (aljabar) | idem §2 |
| 6, 9 | Tata letak siaran offline, −a\|q\| sebagai kontrol negatif | SYNTHETIC | `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md` §1b–1d |
| 9 | 4095/8191, 8191/8191; ×e0 0/20 vs 20/20; 256,8 → 385,0 KiB | SYNTHETIC | `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md` + `..._notes_v2_2026-11-25.md` |
| 9 | Urutan cek 0–1/20 vs 20/20; slot 4096–4114 20/20 lolos / ditolak | SYNTHETIC | `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` §3 |
| 10 | Waktu median, 1.904 evaluasi / 0 mismatch, ukuran ct dan kunci, parameter, mesin | SYNTHETIC | `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md`; catatan ±9 ms dari notes v2 |
| 11 | Persentase pemulihan, 10/10 ulangan | SYNTHETIC (hitungan reviewer) | `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md` M2; usulan v7 §3a |
| 11 | ρ ≤ 258 (τ = 1/5, w = 500) | ANALYSIS | usulan v7 §3a |
| 12 | K1 (superincreasing); re-randomisasi r^N mod N² | ANALYSIS (review) | `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`; `internal_review/reviews/review_REFOCUS1_v7_recheck_v1_2026-12-01.md` |
| 12 | 240/240 benar; enkripsi kueri 104,65 / 208,07 s; kueri 3,00 / 6,00 MiB; per rekam 26,0–29,7 ms (re-randomisasi ±25,5 ms); 768 B | SYNTHETIC (diterima REV18) | `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.md`; `paillier_feasibility_SYNTHETIC_notes_v1_2026-12-01.md` |
| 12 | Angka BFV berdampingan (4,485 / 4,478 ms; 31,02 / 32,33 ms; 256,8 KiB), tidak sebanding langsung | SYNTHETIC | `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/` |
| 13 | Rujukan prior art | LITERATURE | `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` §1.3, §2, §5.1, Bagian 6; usulan v7 §3e |
| 14 | Keputusan 1 Des (opsi 1) | — | `research_management/STATUS.md` (log 2026-12-01) |
| 15 | Validasi VCF, panel R = 64, median/maks \|x_i\|, Guard 1 26/1, spot-check 120/0, ClinVar 3.620/43/maks 5 | REAL | `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md` §1–§5; `gm_feasibility_REAL.md`; `process_log/03_spotcheck_REAL.txt` |
| 15 | Status diterima; AUC norma saja ±0,97 (EAS/ALL L = 4096; JPT 0,85); slot cadangan tak terpakai (M1) | REVIEW | `internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md` (REV17, M1, M2) |
| 15 | AUC pilot 0,997–1,0 (bukan hasil) | SYNTHETIC_PILOT | `experiments/results/wp1b_carrier_REAL_2026-12-01/spikein_SYNTHETIC_PILOT/wp1b_spikein_SYNTHETIC_PILOT.md` |
| Lamp. A | Q = B(N+1+k), field ±52–60 bit, n = 16384 | ANALYSIS / PLAN | usulan v7 §3c |
