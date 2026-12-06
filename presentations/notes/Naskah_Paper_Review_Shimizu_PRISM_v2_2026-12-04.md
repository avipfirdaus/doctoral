# Naskah pembicara — Paper review: Shimizu et al. 2015 dan PRISM 2025 (v2, 2026-12-04)

> Perubahan dari v1 (2026-12-02): Shimizu menargetkan rilis hasil ambang lewat *dummy* heuristik (slide 2); nomor langkah/pesan slide 4; ukuran data de novo (slide 14); label Stage 1 dan rencana (slide 19).

Deck: `presentations/paper_review/Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx` (22 slide: judul + 20 slide isi + referensi). Catatan pembicara di pptx diambil langsung dari bagian per slide naskah ini (versi lengkap); jawaban siap pakai ada di catatan slide 21.
Sumber isi: `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md` dan `literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md`;
posisi riset dari deck Progress Report 3 slide 19–20 dan catatan rencana riset §3–§4, §7.
Label di slide: **FROM THE PAPER** (isi paper), **MY ANALYSIS** (pendapat/temuan saya), **≈ READ FROM FIGURE** (dibaca dari grafik paper, sekitar 1 digit bermakna),
**RECOMPUTED** (saya hitung ulang dari rumus paper), **PLAN** (belum ada hasil).

Perkiraan waktu: ±27–32 menit (±1,5 menit per slide), lalu diskusi.

---

## Slide 1 — Judul
Selamat siang, Sensei. Hari ini saya membahas dua paper yang saya baca penuh: Shimizu dkk. 2015 di BMC Bioinformatics dan PRISM dari Akkaya, Erdoğmuş, dan Akgün 2025 di Bioinformatics.
Saya menyampaikannya sebagai pembaca: apa isi paper, apa yang saya temukan saat mengecek detailnya, dan apa artinya untuk riset saya, yaitu mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, dengan data tetap terenkripsi.

## Slide 2 — Why these two papers
PRISM adalah titik awal proposal saya. Domainnya sama: PRISM dan riset saya sama-sama penyakit langka. Skemanya juga sama (BFV di OpenFHE, satu kunci publik bersama tanpa *trusted dealer*).
Bedanya ada di tugasnya: PRISM menyaring varian per lokus di dalam satu keluarga atau kohort affected/unaffected, sedangkan saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit.
Shimizu 2015 paling dekat secara teknik: rumus ambang tanpa pembagian yang dipakai di sana sama persis dengan Z_i saya, dan paper itu sudah menargetkan rilis hasil ambang saja (lewat *dummy* heuristik; user tetap melihat nilai TĪ asli), menghitung ulang |q| di server, dan menolak kueri non-biner.
Pertanyaan saya saat membaca: apa yang sudah ada sehingga harus saya kutip, dan di mana celah yang bisa diisi oleh pekerjaan keamanan saya.

## Slide 3 — Shimizu: the problem
Konteksnya pencarian senyawa kimia serupa untuk *drug screening*. User punya senyawa kueri rahasia; server punya basis data bernilai, misalnya hasil industri yang tidak dipublikasi.
Ada dua jenis privasi: *user privacy* (kueri tidak bocor) dan *database privacy* (isi basis data tidak keluar selain hasil). Pihak ketiga tepercaya ditolak karena hanya aman bila tidak berkolusi.
Dua serangan yang dibahas: *regression attack* — bila skor eksak dikeluarkan, kueri 0 lalu e_i membuka bit p_i, jadi seluruh rekam terbuka dalam ℓ + 1 kueri, yaitu 167 kueri untuk MACCS 166 bit (di pendahuluan paper ditulis "sekitar ℓ", 166);
dan *illegal query attack* — kueri tidak sah seperti q_i sangat besar. Pertahanannya: keluaran ambang saja, NIZK kebineran per bit, dan server menghitung |q| sendiri.

## Slide 4 — Shimizu: how the protocol works
Algoritma 1. User membuat kunci, mengenkripsi kueri bit per bit, dan melampirkan NIZK bahwa tiap bit 0 atau 1.
Server memverifikasi semua bukti, menghitung sendiri Enc(−|q|), menjumlahkan Enc(q_k) pada posisi p_k = 1 untuk mendapat Enc(|p∩q|), lalu menghitung t_j = λ1·Enc(|p∩q|) + λ2·Enc(−|p|) + λ3·Enc(−|q|).
Server menyisipkan n nilai *dummy*, mengacak, dan mengirim s_d (jumlah *dummy* ≥ 0). User mendekripsi semua, menghitung s_c, dan hasil = s_c − s_d.
Langkah ke-3 (pesan 1) berisi tepat ℓ ciphertext plus ℓ bukti NIZK; langkah ke-7 (pesan 2) berisi T dan s_d. Hanya dua pesan dan hanya HE aditif. Yang saya perhatikan: user tetap mendekripsi nilai TĪ asli, hanya disamarkan *dummy*.

## Slide 5 — Key point 1: Z_i = threshold Tversky index Shimizu
Definition 1 Shimizu: TĪ = λ1|p∩q| − λ2|p| − λ3|q|, dan TI ≥ θ jika dan hanya jika TĪ ≥ 0.
Untuk Jaccard, α = β = 1, dan θ = a/b dengan a, b koprima, maka g = 1, λ1 = a + b, λ2 = λ3 = a. Jadi TĪ identik dengan Z_i saya.
Cek silang: θ = 0,8 = 4/5 memberi (9, 4, 4), sama dengan contoh paper; rentang untuk ℓ = 166 adalah [−664, 166] = [−aℓ, (b−a)ℓ].
Kesetaraan ini berlaku untuk |q| ≥ 1 (lihat kasus 0/0 di slide 10). Contoh kecil: q = 10110, x = 11010, τ = 1/2. Irisan 2, J = 2/4 = 0,5. Z = 3·2 − 1·6 = 0 ≥ 0, jadi cocok. Angka dan keputusannya sama.
Konsekuensinya: offset tanpa pembagian bukan klaim saya. Saya mengutip Shimizu Definition 1 sebagai asalnya, lebih tua dari Essex 2019.

## Slide 6 — Shimizu: threat model, who sees what
Dua pihak saja. Server tidak melihat kueri (keamanan semantik + NIZK). User melihat jumlah cocok, tetapi juga melihat multiset nilai TĪ asli yang dicampur *dummy* — sel merah di tabel.
Penulis sendiri menulis bahwa di protokol dasar nilai TĪ "fully obtained by the user". Menurut saya jumlah rekam M juga terlihat dari |T| − n.
Yang tidak dibahas: kolusi, banyak user (*sybil*), pola kueri lintas sesi, server curang, anggaran kueri, batas |q|, dan kueri biner sah yang dipilih secara adversarial (probe e_j, *group testing*).

## Slide 7 — Shimizu: main results
Tabel 2: ChEMBL Full 1.292.344 *fingerprint*, Jaccard θ = 0,8, 10.000 *dummy*. CPU server 167,19 s, client 172,37 s; server ke client 265,33 MB, client ke server 0,03 MB.
MPC generik (Fairplay) pada 1.000 rekam butuh sekitar 4.075 dan 4.366 s, dan tidak selesai dalam 24 jam pada data penuh. Rasio 36.900× dan 12.000× ada di abstrak; cara menghitungnya tidak dijelaskan.
Kartu ungu adalah analisis saya. Cara saya membaca angka ini: hasil praktis yang kuat untuk 2015, tetapi satu core, kedua pihak di mesin yang sama tanpa jaringan, dan pembanding MPC sudah tua.

## Slide 8 — Key point 2: hit-query bound
Shimizu menunjukkan bahwa dari tanda saja tidak ada serangan deterministik, tetapi ada algoritma linear yang membuka p dalam ≤ 2ℓ kueri setelah satu kueri *hit*.
Fig. 3 memberi batas atas peluang mendapat kueri *hit* dalam x kueri. Grafik ini saya **hitung ulang** dari Persamaan S1 (ℓ = 166, w = 0,28, presisi 60 digit), bukan dibaca dari gambar.
Pada x = 10⁶ batasnya 1,18·10⁻¹² (θ = 0,7) sampai 6,13·10⁻³² (θ = 1,0), dan tumbuh tepat linear dalam x.
Tetapi asumsinya: θ ≥ 0,7, *fingerprint* padat, dan penyerang menebak acak dari model i.i.d. yang penulis sendiri sebut aproksimasi kasar.
Di varian langka dengan vektor sangat jarang dan τ terkalibrasi kecil, satu varian bersama mungkin sudah cukup untuk *hit*. Ini belum saya ukur.

## Slide 9 — Shimizu: strengths and weaknesses
Kelebihan: rumus ambang Tversky bulat yang umum, hanya HE aditif, dua pesan, skala jutaan rekam, dan sadar dua serangan dengan pertahanan konkret; detail rekayasa yang baik (|q| dihitung server).
Keterbatasan yang diakui penulis: pembuatan *dummy* yang efisien masih pekerjaan lanjut, model i.i.d. kasar, randomisasi penjaga tanda tidak diimplementasikan, Fairplay tanpa optimasi modern.
Kelemahan menurut saya: privasi keluaran heuristik (Theorem 1 bersyarat pada asumsi yang tidak dibuktikan), analisis *hit* sempit, tanpa definisi keamanan berbasis simulasi, dua pihak, dan kurva 192-bit setara ±96-bit (inferensi saya).

## Slide 10 — Shimizu: my own findings
Pertama, kasus 0/0: p = q = 0 memberi TĪ = 0 sehingga dihitung cocok palsu. Guard 1 saya (|q| ≥ 1, |x_i| ≥ 1) menutup ini.
Kedua, estimasi "≈ 3 GB" untuk MPC generik tidak cocok dengan Tabel 2: 2.128 MB × 1.292 ≈ 2,7 TB. Saya tidak akan mengutipnya.
Ketiga, Algoritma S1 apa adanya hanya selalu benar untuk Jaccard bila b − a = 1 (θ = 1/2, 2/3, 4/5). Simulasi kecil saya (SYNTHETIC, tidak disimpan di folder hasil, jadi hanya polanya yang saya tampilkan) gagal pada sebagian rekam untuk 7/10, 1/5, 1/20. Loop juga bisa kehabisan bit. Ini bukan bukti keamanan: penyerang bisa memperbaiki algoritmanya.
Keempat dan kelima, *dummy*: 10.000 *dummy* untuk 1,29 juta rekam berarti user praktis melihat histogram TĪ; dan penyerang di Fig. 4 memakai prior pangkat L sehingga suboptimal — kurvanya batas bawah kebocoran, bukan batas atas.

## Slide 11 — PRISM: problem and encodings
Data genom penyakit langka per institusi sedikit dan dibatasi GDPR. MPC biasanya butuh server yang tidak berkolusi dan banyak komunikasi; PRISM memindahkan beban ke komputasi di satu cloud.
Tugasnya menyaring varian kandidat menurut model pewarisan: resesif, dominan, de novo. Genotipe dikodekan dua digit: 00, 01, 10; tiap digit ciphertext terpisah.
MUL-IN: banyak perkalian, depth 12, keluaran jumlah varian lolos. Rumus 1 − (v − q)² di slide adalah versi resesif/dominan (Alg. 1); de novo (Alg. 3) berbeda. ADD-IN: banyak penjumlahan, depth 2, keluaran vektor teracak (0 = lolos, acak = gagal).
ADD-IN hingga 17× (resesif/dominan) dan hingga 22× (de novo) lebih cepat — itu angka puncak pada titik §7, bukan konstan — tetapi ciphertext hasilnya 201–805 MB, bukan 10,5 MB.

## Slide 12 — PRISM: how the protocol works
Panitia kunci menjalankan DKG. Rumah sakit mengenkripsi dan mengunggah ke satu cloud. Peneliti mengirim kueri terenkripsi yang disetujui panitia.
Cloud menyaring setiap varian. Hasil didekripsi bersama, peneliti menerima plaintext, lalu daftar kandidat disaring terhadap ClinVar untuk temuan insidental.
Dua catatan saya: untuk de novo tidak ada vektor kueri, hanya pembagian sampel affected/unaffected; dan langkah dekripsi ditulis dua cara (§4/Gambar 2 vs §5.2), yang mengubah siapa yang bisa menolak mendekripsi.

## Slide 13 — PRISM: threat model
Cloud honest-but-curious, dilindungi keamanan semantik BFV. Panitia: paling banyak t − 1 berkolusi. Peneliti menerima PLAINTEXT.
Pertahanan terhadap peneliti adalah tata kelola: kohort disetujui, review kueri dan larangan kueri satu varian/satu gen, saringan ClinVar. *Membership inference* di luar cakupan.
Yang tidak dibahas menurut bacaan saya: kolusi cloud–peneliti (cloud tahu permutasi), cloud malicious, kueri di luar {0,1}, kueri berulang, dan IND-CPA^D serta *noise flooding* pada dekripsi parsial.

## Slide 14 — PRISM: main results
Angka dari teks dan tabel paper. ADD-IN 15 s vs MUL-IN 254 s (1,6 juta varian, 128 sampel), dan 1,5 s vs 33 s untuk de novo (6,4 juta varian, 16 sampel).
Dekripsi interaktif ADD-IN naik dari 508 ms (2 anggota) ke 979 ms (8 anggota); MUL-IN hampir tetap, 214–224 ms.
Data nyata: dua trio, MUL-IN resesif sekitar 1,83 menit, gen TMCO1 ditemukan. Mesin: 360 vCPU, 708 GB; yang diukur hanya komputasi server.

## Slide 15 — Key point 3: PRISM vs 2PC
Gambar 3 saya baca sendiri, jadi semua angka bertanda ≈. ADD-IN lebih cepat sampai 128 sampel, tetapi pada 256 sampel 2PC sudah lebih cepat di ketiga ukuran varian.
Paper menulis "beyond 256 samples"; menurut gambar, "beyond 128" lebih tepat.
Pembandingnya timpang dan menguntungkan PRISM: satu mesin 360 vCPU tanpa jaringan, sedangkan 2PC dua server 44 vCPU lewat WAN 127 ms. Paper juga tidak menyebut apakah angka 2PC diukur ulang.
Angka "1024 core, 4096 sampel dalam hitungan menit" tidak punya mesin, tabel, atau gambar; cocok dengan proyeksi linear ×4, jadi saya perlakukan sebagai proyeksi.

## Slide 16 — PRISM: strengths and weaknesses
Kelebihan: hasil eksak, satu cloud tanpa interaksi, kunci terbagi, biaya dekripsi 2–8 anggota dilaporkan, trade-off MUL-IN/ADD-IN jelas, data pasien nyata, kode terbuka.
Keterbatasan yang diakui penulis: ciphertext ADD-IN besar, 2PC berskala lebih baik, *membership inference* di luar cakupan, pola pewarisan kompleks sebagai pekerjaan lanjut.
Kelemahan menurut saya: peneliti menerima plaintext, tidak ada definisi/bukti keamanan, parameter tidak lengkap, data timing tidak dijelaskan, dan "langka" berarti frekuensi < 5%.

## Slide 17 — PRISM: my own findings
Pertama, model kunci ditulis dua cara: "single-key model" di §2.1, t-out-of-n di §1 dan §5; kode publik (commit f67470a) memakai kunci aditif N-of-N. Saya menulisnya netral.
Kedua, saringan ClinVar butuh identitas varian, padahal ADD-IN diklaim tidak menautkan lokasi, dan MUL-IN hanya mengeluarkan jumlah tetapi Tabel 2 menampilkan nama gen. Kedua klaim tidak bisa berlaku penuh bersamaan.
Ketiga, dua alur dekripsi. Keempat, klaim "much flatter growth" ADD-IN de novo hanya benar dalam selisih absolut; di log–log kemiringannya hampir sama (dibaca dari Gambar 4).
Kelima, kesalahan kecil: Alg. 2 baris 9 seharusnya 2s; rentang "(−1, 1 − s)" keliru; simbol v tidak didefinisikan; pernyataan ketersediaan data bertentangan dengan abstrak.

## Slide 18 — Key point 4: side by side
Tabel ini merangkum perbedaannya. PRISM dan riset saya sama-sama penyakit langka; Shimizu tentang senyawa kimia. Objek data: sidik jari kimia padat, varian dalam satu keluarga atau kohort affected/unaffected, dan vektor varian langka per pasien yang sangat jarang.
Fungsi: ambang Tversky per rekam, filter Mendel per lokus, dan pencarian pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, lewat ambang Jaccard per pasien dengan uji tanda yang butuh Guard 2.
Skema: depth 1 hanya untuk evaluasi ⟦Z_i⟧; parameter penuh Stage 2 (masking, *noise flooding*, prima t untuk MPC) mungkin butuh depth 2 / n = 16384, belum diverifikasi.
Keluaran ke penanya: jumlah (Shimizu), plaintext (PRISM), dan hanya bit keputusan (riset saya). Mode B membuka indeks rekam i yang cocok.
Model ancaman Stage 1: cloud dan pemegang kunci tidak berkolusi; klinisi boleh jahat dalam memilih nilai q, tetapi ciphertext cacat di luar cakupan. Stage 2: rumah sakit semi-honest, MPC *dishonest-majority* (2 dari 3 boleh berkolusi).
Baris merah penting: di Stage 1 satu rumah sakit memegang kunci dan melihat Z_i — lebih lemah dari PRISM terhadap pemegang kunci. Baris bukti formal dan analisis kebocoran untuk riset saya masih rencana.

## Slide 19 — PRISM vs my research: same tools, different security problem
Slide ini fokus pada PRISM saja, karena PRISM paling dekat: domainnya sama, yaitu penyakit langka, dan alat kriptografinya sama. Bedanya: PRISM menyaring varian, saya mencari pasien.
Fungsi: PRISM menyaring tiap lokus secara terpisah dengan uji "= 0"; saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) — satu pasien dibandingkan dengan banyak pasien di banyak lokus, dengan uji ambang Z_i ≥ 0.
Siapa bertanya data siapa: di PRISM peneliti menganalisis trio keluarga atau kohort affected/unaffected-nya sendiri — jadi bukan hanya keluarga. Di riset saya, klinisi bertanya ke basis data pasien penyakit langka di rumah sakit lain.
Keluaran: PRISM memberi plaintext ke peneliti, dilindungi tata kelola saja. Saya hanya merilis 1 bit, dan di Stage 2 tidak ada pihak yang melihat skor (rencana).
Penyerang: di PRISM, peneliti yang bertanya tidak dimodelkan sebagai penyerang (*membership inference* di luar cakupan); yang dimodelkan hanya cloud honest-but-curious dan kurang dari t anggota panitia yang berkolusi. Di riset saya, penyerang utamanya klinisi yang bertanya berulang — kueri probe, padding, rekonstruksi LD ala Beacon — dan rumah sakit pemegang kunci (Stage 1).
Pertahanan: PRISM memakai persetujuan kohort dan review kueri (tidak boleh kueri satu varian atau satu gen), tetapi tidak ada batas teknis jumlah kueri. Rencana saya: kebijakan kueri (w_min, τ_min, cek biner, |q| dihitung ulang server, budget B), *noise flooding*, dan MPC *dishonest-majority*. Tiap komponen itu sudah terbit; yang saya kerjakan adalah komposisi dan evaluasinya.
Bukti: PRISM tidak punya. Saya merencanakan fungsi ideal F_SPQ dan sketsa bukti simulasi; belum dikerjakan.
Kalimat kunci: sama domain (penyakit langka) dan sama alat dengan PRISM; PRISM menyaring varian, saya mencari pasien. Masalah saya adalah mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, jadi ancaman utamanya kebocoran dari jawaban yang berulang. Kontribusi saya adalah model ancaman, bukti, dan evaluasi serangan–pertahanan untuk masalah itu, bukan primitif baru.
Catatan jujur: Stage 1 saya (satu kunci) lebih lemah dari PRISM terhadap pemegang kunci; ini yang ditutup di Stage 2.

## Slide 20 — What this means for my research
Yang tidak boleh saya klaim: offset Z_i, rilis keputusan ambang alih-alih skor, hitung ulang |q| dan penolakan kueri non-biner, threshold BFV OpenFHE untuk penyakit langka, "lebih cepat dari PRISM", serta komponen Stage 2 dan perpindahan ke genom: *decryption-to-shares* (Mouchet 2021), *query budget* (Raisaro 2017; Salem 2019), Jaccard privat pada SNP (Woods 2023), dan "pertama untuk SNP" (Shimizu sudah menyebut SNP sebagai arah lanjut).
Perbedaan yang jujur berlaku dua arah: domainnya sama dengan PRISM (penyakit langka), tetapi tugas saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, bukan menyaring varian, dan keluaran saya berbeda; tetapi di Stage 1 rumah sakit pemegang kunci mendekripsi Z_i dan belajar c_i, |q|, dan sebagian besar q.
Itu lebih lemah dari PRISM terhadap pemegang kunci dan lebih lemah dari Shimizu untuk privasi kueri. Arah sebaliknya: BFV memberi satu ciphertext per vektor, cek biner tanpa O(L) NIZK, dan *outsourcing* ke cloud dengan kedua sisi terenkripsi — sudah terbit (EdalatNejad 2023; SQUiD 2024), jadi pembeda terhadap baseline, bukan kebaruan. Stage 2 dimaksudkan menutupnya; masih rencana.
Yang saya pakai: Shimizu sebagai asal offset, motivasi rilis ambang, serangan setelah *hit*, dan desain baseline HE aditif; PRISM sebagai karya terdekat, pola DKG OpenFHE, biaya dekripsi Tabel 7, dan pelajaran pelaporan. Yang tidak saya kutip juga tertulis di slide.

## Slide 21 — Three lessons and questions
Tiga pelajaran. Satu: aljabar intinya sudah ada sejak 2015, jadi kontribusi saya harus di keamanan — komposisi, bukti, dan kebocoran yang diukur. Itu masih target Stage 2, dan setiap komponennya saya kutip.
Dua: kedua paper melindungi masukan dengan baik tetapi lemah di sisi keluaran; di situlah fokus saya. Tiga: laporkan parameter lengkap dan bandingkan secara adil.
Lalu tiga pertanyaan untuk Sensei (lihat slide).

## Slide 22 — References
Semua DOI di slide ini sudah dicek di Crossref: dua paper utama, komponen yang sudah terbit, komponen Stage 2, dan karya yang disebut di bagian PRISM (Cheon 2024 dan Checri 2024 untuk IND-CPA^D, Akgün dkk. sebagai pembanding 2PC — terbit daring 2020, nomor cetak 2021).

---

## Jawaban siap pakai untuk pertanyaan Sensei

**1. "Z_i Anda sama dengan threshold Tversky index Shimizu 2015. Lalu apa kontribusi Anda?"**
Benar, saya tidak mengklaimnya. Z_i adalah kasus α = β = 1, θ = a/b dari Definition 1 mereka. Komponen lain juga sudah terbit: cek biner dan hitung ulang |q| di BFV (EdalatNejad dkk. 2023), decryption-to-shares (Mouchet dkk. 2021).
Yang saya bela adalah komposisi dan evaluasinya: di Stage 2, tidak ada pihak yang melihat Z_i, dengan fungsi ideal dan sketsa bukti simulasi, serta kebocoran keluaran 1 bit yang diukur pada varian langka REAL, untuk pencarian pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit. Semua itu masih rencana dan belum terbukti baru.

**2. "Shimizu sudah menunjukkan rilis ambang aman terhadap regression attack. Kenapa perlu analisis lagi?"**
Analisis mereka mengandaikan θ ≥ 0,7, vektor padat 166 bit, dan penyerang acak i.i.d. Di varian langka dengan τ kecil, kueri *hit* bisa mudah didapat. Algoritma S1 apa adanya juga hanya selalu benar bila b − a = 1.
Kebijakan saya sendiri terbatas: τ_min hanya memblokir kueri dengan irisan c ≤ 1, tidak menahan *group testing* maupun padding positif (bila v ≥ τ·w_min). Jadi rezim ini perlu diukur, dan belum saya ukur.

**3. "Kenapa tidak pakai HE aditif seperti Shimizu, yang sudah cepat?"**
Itu akan menjadi baseline saya, dan hasilnya saya sajikan sebagai trade-off. Keunggulan pola Shimizu: kueri tersembunyi dari rumah sakit tanpa asumsi non-kolusi, karena penanya yang memegang kunci.
Keunggulan BFV: cek biner tanpa NIZK per lokus, satu ciphertext per vektor, dan bisa di-*outsource* dengan kedua sisi terenkripsi — tetapi ini sudah terbit, jadi pembeda, bukan kebaruan. Angka saya belum ada.

**4. "Bagaimana Anda menyembunyikan Z_i dari pemegang kunci?"**
Di Stage 1 tidak bisa: rumah sakit pemegang kunci melihat Z_i, sehingga belajar c_i, |q|, dan sebagian besar q. Itu keterbatasan utama yang saya tulis eksplisit.
Di Stage 2, tiga rumah sakit memegang bagian kunci; Z_i diubah menjadi *secret share* dengan *noise flooding* lalu dibandingkan di MPC, sehingga tidak ada yang mendekripsi Z_i. Shimizu memakai *dummy*, yang hanya heuristik.

**5. "Apa bedanya dengan PRISM? Sama-sama BFV OpenFHE untuk penyakit langka."** (lihat slide 19)
PRISM menyaring lokus dalam satu keluarga atau kelompok pasien sakit vs sehat (fungsi per varian, uji "= 0"). Saya juga meneliti penyakit langka, tetapi mencari pasien penyakit langka yang mirip secara genetik di banyak rumah sakit (fungsi himpunan, ambang Jaccard, uji tanda). Fungsi, ambang, dan keluarannya berbeda.
Saya tidak mengklaim "pertama memakai threshold BFV untuk penyakit langka" — PRISM sudah.

**6. "Apakah Anda lebih cepat dari PRISM?"**
Tidak saya bandingkan langsung: fungsi, data, dan mesinnya berbeda (PRISM 360 vCPU). Yang bisa saya kutip hanya biaya dekripsi multiparty (Tabel 7) secara kualitatif.

**7. "Mengapa tata kelola PRISM tidak cukup?"**
Tata kelola membatasi siapa yang boleh bertanya dan kueri apa yang disetujui, tetapi tidak membatasi apa yang dipelajari peneliti dari keluaran sah yang berulang. Paper sendiri menaruh *membership inference* di luar cakupan.

**8. "Apakah t-of-n PRISM benar-benar terimplementasi?"**
Paper menyebut t-of-n; kode publik (commit f67470a) memakai kunci aditif N-of-N. Saya menulisnya netral dan tidak menyebutnya "salah" atau "single-key".

---

## Hal yang belum pasti (untuk diri saya sendiri)
- Angka Gambar 3 dan 4 PRISM dibaca dari JPEG resolusi rendah (±1 digit bermakna).
- Pola Algoritma S1 (benar/salah per τ) berasal dari simulasi kecil saya yang tidak disimpan sebagai hasil resmi; hanya polanya yang ditampilkan, tanpa angka.
- Keamanan ±96-bit untuk secp192k1 adalah inferensi saya, bukan pernyataan paper.
- Status suplemen PRISM di situs penerbit belum dicek (halaman penerbit menolak akses otomatis).
