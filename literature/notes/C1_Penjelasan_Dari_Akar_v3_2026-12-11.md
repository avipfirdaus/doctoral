# C1 — Penjelasan dari akar (v3)

> Ekspor Markdown dari Claude Docs (https://claude.ai/artifact/6HjHRzL3GMgt1R4ihKJtxR), 2026-12-12. Versi hidup di tautan itu; gambar di `figures/explainer_2026-12-11/`.

Dec 8, 2026 · @avip

C1 membuktikan bahwa pencarian pasien penyakit langka yang mirip secara genetik bisa dijalankan dalam keadaan terenkripsi dengan hasil tepat dan waktu wajar. C1 juga mengukur secara jujur apa yang bocor ketika kunci dipegang satu rumah sakit; celah itulah yang ditutup di J1.

## 1. Masalah: kenapa riset ini perlu

Satu rumah sakit (RS) biasanya hanya punya 0 sampai 2 kasus penyakit langka, sehingga dokter harus mencari pasien serupa di banyak RS. Tetapi genom tidak boleh dikirim, dan bahkan skor kemiripan yang dibuka berulang kali bisa dipakai membongkar genom.

![Masalah · dokter mencari pasien serupa di banyak RS](../../figures/explainer_2026-12-11/Penjelasan_v3_01_Masalah_v1_2026-12-11.png)

- **Penyakit langka itu langka.** Mencari di satu RS saja hampir pasti tidak menemukan apa-apa.
- **Genom sangat sensitif.** Genom yang bocor tidak bisa diganti seperti password, dan ikut membuka data keluarga.
- **Skor pun berbahaya.** Serangan *beacon* (Shringarpure 2015, von Thenen 2019, Saleem 2025) menunjukkan bahwa jawaban berulang, bahkan ya/tidak, bisa dipakai merekonstruksi genom.

**Pertanyaan yang dijawab C1:** "Apakah ada pasien di RS lain yang berbagi varian genetik langka dengan pasien saya?", dijawab tanpa ada pihak yang melihat genom siapa pun.

## 2. Genom diubah menjadi vektor 0/1

Setiap pasien menjadi deretan 0 dan 1 sepanjang L posisi (4.096 atau 8.192). Angka 1 berarti pasien membawa varian langka di posisi itu. Kolom yang disorot di gambar adalah varian yang dimiliki kedua pasien.

![Dari VCF ke vektor 0/1 · contoh 10 posisi](../../figures/explainer_2026-12-11/Penjelasan_v3_02_VCF_ke_Vektor_v1_2026-12-11.png)

**Kenapa dijadikan vektor 0/1?**

- **BFV hanya bisa menghitung bilangan bulat.** Vektor 0/1 adalah bentuk bilangan bulat paling sederhana.
- **Irisan menjadi satu perkalian.** Varian bersama `c = q1·x1 + q2·x2 + …`, karena 1×1 = 1 dan selain itu 0. Ini hanya butuh satu perkalian per posisi lalu dijumlahkan.
- **Ribuan posisi muat dalam satu ciphertext.** BFV mengepak 8.192 slot sekaligus, jadi satu pasien = satu ciphertext.
- **Semua RS memakai urutan posisi yang sama** (panel yang disepakati), sehingga vektor dari RS berbeda bisa dibandingkan.
- **Hanya varian langka (MAF < 1%) yang dipakai**, karena itulah yang membedakan pasien penyakit langka. Varian umum dimiliki banyak orang dan tidak membantu mencari pasien serupa.

**Istilah:** `q` = pasien milik dokter (kueri) · `x_i` = pasien ke-i di database · `|q|`, `|x_i|` = jumlah varian langka masing-masing · `c_i` = jumlah varian yang sama.

**Data yang dipakai:** 1000 Genomes kromosom 22 dalam tiga tier: JPT (104 orang Jepang), EAS (504 orang Asia Timur), dan ALL (2.504 orang). Median jumlah varian per pasien: JPT 61/125, EAS 15/31, ALL 6/12 (L = 4.096/8.192).

## 3. Mengukur kemiripan: Jaccard dan kalikan silang

Kemiripan diukur dengan Jaccard: jumlah varian yang sama dibagi jumlah gabungan varian kedua pasien. Karena BFV tidak bisa membagi, rumusnya dikali silang sehingga cukup melihat tanda sebuah bilangan bulat `Z_i`.

![Jaccard dan kalikan silang · contoh 4 dan 4 varian](../../figures/explainer_2026-12-11/Penjelasan_v3_03_Jaccard_Kalikan_Silang_v1_2026-12-11.png)

```latex
J = \frac{c_i}{|q| + |x_i| - c_i} \ge \frac{a}{b} \iff Z_i = (a+b)\,c_i - a\,(|q| + |x_i|) \ge 0
```

- **Kenapa Jaccard, bukan Hamming?** Hamming menghitung posisi yang berbeda, sehingga pasien dengan sedikit varian tampak "dekat" dengan semua orang (bias ukuran). Jaccard membagi dengan gabungan, jadi adil terhadap ukuran. Di data kita, AUC Jaccard 0,68 sampai 0,90, Hamming hanya 0,47 sampai 0,49.
- **Kenapa cukup satu perkalian?** `c_i` didapat dari perkalian `q` dengan `x_i` per posisi. Sisanya hanya penjumlahan dan perkalian dengan angka biasa. Ini disebut *depth 1*, sehingga parameter BFV kecil dan hitungan cepat.
- **Ambang `a/b` tidak dikarang.** Ambang dipilih otomatis di data kalibrasi (indeks Youden), lalu diuji di data terpisah. Contoh: 1/45 untuk tier EAS.
- **Bukan temuan C1.** Rumus offset ini sudah ada di Shimizu 2015 dan Essex 2019, dan wajib dikutip.

## 4. Tiga pengaman agar hasilnya benar dan jujur

Rumus `Z_i` bisa tertipu di tiga keadaan: dua vektor kosong, angka yang meluap, dan kueri curang. C1 memasang satu pengaman untuk masing-masing.

![Tiga pengaman · Guard 1, Guard 2, cek kueri](../../figures/explainer_2026-12-11/Penjelasan_v3_04_Tiga_Pengaman_v1_2026-12-11.png)

**Guard 1, "keranjang kosong".** Bayangkan tiap pasien punya keranjang stiker, satu stiker satu varian langka. Dua keranjang kosong memberi `Z = 3·0 - (0+0) = 0`, sehingga terbaca "mirip" padahal tidak ada yang dibandingkan. Dengan aturan minimal 1 stiker, kasus tanpa stiker bersama selalu memberi `Z` negatif. Batas atas 500 menjaga angka tetap kecil (dibutuhkan Guard 2) dan tidak membuang pasien asli: pasien terbanyak di data hanya punya 168 varian.

**Guard 2, "jam berputar".** BFV menghitung seperti jam dengan 1.032.193 angka. Separuh bawah dibaca positif, separuh atas negatif. Bila `Z` asli melewati 516.096, tandanya terbalik: "mirip" bisa terbaca "tidak mirip", atau lebih berbahaya, sebaliknya. Nilai `Z` paling ekstrem adalah `-2aw` (dua keranjang penuh tanpa irisan) dan `(b-a)w` (dua keranjang penuh identik), jadi keduanya harus di bawah batas. Contoh: ambang 1/45 aman (1.000 dan 22.000), ambang 1/1034 ditolak (516.500).

**Kenapa t = 1.032.193?** Jam kecil (`t = 65.537`) hanya mengizinkan ambang ≥ 1/66, padahal ambang terbaik untuk JPT sekitar 1/124 sampai 1/219; kemampuan menemukan pasien mirip di JPT turun dari 70% ke 15%. Jam yang lebih besar memperlambat hitungan. Angka 1.032.193 adalah bilangan prima khusus yang muat 8.192 slot dan tetap depth 1.

**Cek 3, "kueri jujur".** Jumlah varian kueri dihitung ulang oleh cloud dari kueri terenkripsi, bukan dipercaya dari dokter. Tiga cek biner acak memastikan setiap isi kueri bernilai 0 atau 1. Ide ini dari EdalatNejad 2023 dan Shimizu 2015.

**Buktinya (Table IV):** kueri kosong 36/36 ditolak, kueri 501 varian 36/36 ditolak, total 234/234 kueri curang ditolak, 12/12 kueri valid diterima, dan 960/960 uji tepi dengan dua keranjang penuh memberi hasil tepat.

## 5. Sistem C1: siapa melakukan apa

Tiga pihak terlibat: dokter yang bertanya, cloud yang menghitung, dan satu RS pemegang kunci (KH, *key-holder hospital*) yang membuka hasil. Dokter hanya menerima satu bit per pasien, tetapi KH melihat nilai `Z_i` utuh. Inilah celah yang diukur C1 dan ditutup J1.

![Alur sistem C1 · 3 pihak, 6 langkah](../../figures/explainer_2026-12-11/Penjelasan_v3_05_Alur_Sistem_v1_2026-12-11.png)

| Pihak | Memegang | Boleh tahu |
| --- | --- | --- |
| Dokter | Kueri `q` dan ambang `a/b` | Hanya bit mirip/tidak |
| Cloud | `x_i` terenkripsi dari 3 RS | Tidak bisa membuka apa pun |
| KH | Kunci rahasia BFV | Hasil cek kueri dan `Z_i` utuh (celahnya) |
| 2 RS lain | Data sendiri, sudah dititipkan terenkripsi | Harus percaya cloud dan KH tidak berkolusi |

**Parameter BFV:** `n = 8192` slot, `t = 1.032.193`, depth 1, satu ciphertext 257 KiB. Untuk L = 8.192, penjumlahan slot memakai 12 rotasi dan 1 pertukaran baris (OpenFHE 1.6.1).

## 6. Data uji dan hasil

Hitungan terenkripsi memberi keputusan yang sama persis dengan hitungan biasa, Jaccard jauh lebih baik dari Hamming, dan satu kueri untuk 504 pasien selesai sekitar 12 detik.

**Cara membuat "kunci jawaban".** Latar belakangnya data nyata 1000 Genomes kromosom 22. Kasus penyakit dibuat dengan menanam 2 dari 4 varian patogen ClinVar gen *PLA2G6* ke pasien nyata (10 kasus kalibrasi dan 10 kasus uji per tier, diulang 20 kali dengan seed acak). Dua kasus berbagi minimal satu varian dengan peluang 5/6, jadi deteksi maksimal sekitar 83%. Tulis selalu: "REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in"; ini benchmark terkontrol, bukan diagnosis klinis.

**Lima hal yang diuji**

| # | Pertanyaan | Di naskah | Hasil utama |
| --- | --- | --- | --- |
| 1 | Data seperti apa? | Table I | 3 tier × 2 panjang L; rekaman kosong yang dibuang: ALL 26 (L = 4.096) dan 1 (L = 8.192) |
| 2 | Apakah Jaccard lebih baik dari Hamming? | Fig. 2, Table II | AUC Jaccard 0,675–0,896; Hamming 0,470–0,494 (lebih buruk dari tebakan acak); ukuran saja 0,550–0,642 |
| 3 | Apakah hasil terenkripsi sama dengan hitungan biasa? | Table II | BFV 0 beda dari 292.440; Paillier 0 dari 264.880; plaintext 0 dari sekitar 225 juta |
| 4 | Berapa waktu yang dibutuhkan? | Fig. 3, Table III | Lihat tabel waktu di bawah |
| 5 | Apakah kueri curang ditolak? | Table IV | 234/234 ditolak; 12/12 kueri valid diterima; 960/960 uji tepi Guard 2 tepat |

Pertanyaan 3 adalah uji **kebenaran**, bukan uji keamanan: enkripsi tidak boleh mengubah satu keputusan pun. Keamanan dibahas di bagian 7 dan 8.

**Waktu per kueri (detik, L = 8.192, N = seluruh pasien di tier)**

| Tier | N | BFV, termasuk dekripsi | Paillier online, termasuk dekripsi | Paillier, persiapan sekali pakai per kueri |
| --- | --- | --- | --- | --- |
| JPT | 104 | 2,67 | 0,95 | 210,9 |
| EAS | 504 | 12,45 | 3,91 | 222,8 |
| ALL | 2.503 | 61,33 | 18,93 | 272,5 |

Paillier terlihat lebih cepat, tetapi butuh persiapan ratusan detik untuk **setiap** kueri, dokter melihat skor `Z_i` utuh, dan tidak ada cek kueri curang. BFV tidak butuh persiapan dan dokter hanya mendapat bit, tetapi KH melihat `Z_i`. Ini trade-off, bukan soal siapa yang menang. Angka diukur di mesin tanpa beban lain (WP5c, 7 Des 2026).

**Kenapa membandingkan dengan Paillier?** Hitungan `Z_i` sederhana, sehingga enkripsi yang hanya bisa menjumlah (Paillier, 1999) pun sanggup. Karya terdahulu memakai jenis ini: Shimizu 2015 (lifted-ElGamal), Pratapa & Essex 2024 (Okamoto–Uchiyama), Salem 2019. Jadi BFV harus menunjukkan apa yang tidak bisa diberikan Paillier. MPC sengaja disimpan untuk J1, dan CKKS tidak dipakai karena hasilnya perkiraan sehingga tanda di dekat ambang bisa terbalik. Catatan: Paillier di C1 ditulis dalam Python yang belum dioptimasi, jadi angkanya batas bawah langkah protokol.

**Batasan dan temuan tambahan (penting saat ditanya reviewer)**

- Di tier jarang (EAS, ALL), Jaccard pada ambang Youden hampir sama dengan aturan sederhana "berbagi minimal 1 varian"; beda keputusannya hanya 0,8–1,9%. Jaccard unggul di JPT yang lebih padat.
- Mode ketat (`a·w_min > b`) memblokir kueri pancingan, tetapi ambang terkalibrasi justru ada di wilayah itu, sehingga TPR jatuh ke 0 di 10 dari 11 baris. Ini trade-off privasi–utilitas, jadi mode ketat hanya opsi.

## 7. Kebocoran, ancaman, dan serangan nyata

C1 sengaja mengukur apa yang bocor ke KH: jumlah varian bersama `c_i` dan ukuran kueri `|q|` bocor 100% (1.500 dari 1.500), dan di tier ALL 57,5 sampai 76,7% varian kueri terbukti terbongkar. Serangan lain menyerang jawaban yang dibuka berulang, bahkan bila hanya satu bit.

![Mekanisme kebocoran · pemegang kunci dan serangan probe](../../figures/explainer_2026-12-11/Penjelasan_v3_06_Mekanisme_Kebocoran_v1_2026-12-11.png)

**Kenapa kebocoran ini berbahaya**

- **Kueri dokter terbongkar.** Dokter mengirim varian pasiennya sendiri. Bila KH bisa menebaknya, KH tahu kondisi genetik pasien RS lain.
- **Satu titik kegagalan.** KH yang jahat atau diretas membuka seluruh sistem.
- **Keluarga ikut terbuka.** Genom diwariskan, jadi varian yang bocor juga membuka kerabat pasien.
- **Rekonstruksi lanjutan.** Bila `c_i` dipadukan dengan korelasi antar varian (LD), alel yang tidak dikueri bisa ditebak. Angka di atas belum memasukkan serangan ini, jadi hanya batas bawah.

**Kenapa ALL paling bocor?** Pasien ALL sangat jarang variannya (median 6 sampai 12). Begitu KH tahu `c_i` untuk pasien yang variannya sedikit, posisi mana yang dimiliki kueri hampir pasti ketahuan. Di JPT yang padat, terlalu banyak kombinasi yang mungkin, sehingga tidak ada yang bisa dibuktikan.

**Jenis serangan dan kasus nyata**

| Serangan | Apa yang dibocorkan | Kasus nyata | Relevan untuk |
| --- | --- | --- | --- |
| Membership inference pada beacon | Apakah seseorang ada di kohort | Shringarpure & Bustamante, AJHG 2015: 250 kueri cukup untuk kohort 65 orang | Mode A (1 bit per kueri) |
| Inferensi dengan LD | Alel tersembunyi | von Thenen et al., Bioinformatics 2019: 5 kueri cukup bila memakai LD | Semua jawaban berulang |
| Rekonstruksi genom | Genom target | Ayoz et al., PoPETs 2021; Saleem et al., Bioinformatics 2025 (F1 sekitar 0,70) | Skor atau statistik yang bocor |
| Probe diferensial | Satu lokus per pasang kueri | Shimizu et al. 2015 (Thm S1); Pagnin 2014 | Mode B dan C1 |
| Kueri curang | Mengisolasi satu lokus | Bobot non-biner di kueri; dicegah cek biner C1 | Kueri dari klien jahat |
| Kebocoran pemegang kunci | `c_i`, `\|q\|`, varian kueri | LEAK1 kita (panel A di gambar) | C1 kunci tunggal |
| CPA^D pada HE eksak | Kunci rahasia lewat hasil dekripsi | Cheon et al., CCS 2024; Checri et al., CRYPTO 2024 | Alasan noise flooding di J1 |

C1 tidak mengklaim serangan baru. Kebocoran ke KH ditulis sebagai keterbatasan yang ditutup di J1.

## 8. Apakah riset ini terbukti tahan serangan?

Belum. C1 menunjukkan hitungannya benar dan kueri curang ditolak, tetapi C1 tidak tahan terhadap RS pemegang kunci, dan belum ada bukti keamanan formal untuk kueri berulang.

| Aspek | Status | Keterangan |
| --- | --- | --- |
| Kebenaran hasil terenkripsi | Terbukti (empiris) | 0 beda dari 292.440 pengujian BFV |
| Penolakan kueri curang | Terbukti (empiris) | 234/234 ditolak; cek biner gagal lolos dengan peluang di bawah 2^-40 |
| Kerahasiaan dari pemegang kunci | Tidak tahan di C1 | KH melihat `Z_i`; diukur sebagai keterbatasan |
| Batas bocor kueri berulang | Hanya batas hitung | Maksimal 1 bit per kueri (`I ≤ B`), bukan bukti keamanan |
| Bukti simulasi dan noise flooding | Belum ada | Rencana J1 |
| Serangan dengan LD | Belum dimodelkan | Angka kebocoran C1 hanya batas bawah |

Langkah yang direncanakan di J1:

1. Tulis model ancaman: siapa penyerang, siapa boleh berkolusi, apa yang boleh dilihat tiap pihak.
2. Buktikan secara simulasi bahwa konversi `Z_i` ke pecahan rahasia (Enc2Share dengan noise flooding) dan MPC hanya membuka 1 bit.
3. Jalankan serangan probe diferensial dan LD pada keluaran Mode A dan Mode B sebagai uji empiris.
4. Ukur kebocoran kueri berulang terhadap anggaran `B`, dengan dan tanpa LD.

## 9. Kontribusi C1 dan jembatan ke J1

C1 tidak menemukan primitif kripto baru. C1 merakit primitif yang sudah ada menjadi sistem pencarian pasien varian langka terenkripsi yang eksak, menolak kueri curang, dan cukup cepat, lalu mengukur secara jujur apa yang bocor ketika kunci dipegang satu RS.

**Tiga kontribusi yang diklaim**

1. **Pipeline BFV depth-1 yang utuh** untuk pencocokan varian langka: Guard 1, Guard 2, norma kueri yang dihitung ulang, dan 3 cek biner dengan urutan perkalian yang aman, pada parameter konkret (`n = 8192`, `t = 1.032.193`). Alurnya ada di gambar bagian 5.
2. **Bukti mutu dan waktu di data nyata:** Jaccard jauh di atas Hamming, nol beda hasil terenkripsi, dan perbandingan waktu serta privasi BFV dengan Paillier.
3. **Analisis kebijakan dan kebocoran yang eksak:** kebocoran ke KH dihitung dengan ILP, dan dampak mode ketat terhadap sensitivitas diukur.

**Yang tidak diklaim (wajib dikutip)**

- Rumus Jaccard tanpa pembagian: Shimizu 2015, Essex 2019.
- Rilis 1 bit, bukan skor: Salem 2019, Pratapa & Essex 2024.
- Menghitung ulang `|q|` dan cek biner acak di BFV: Shimizu 2015, EdalatNejad 2023.
- "Pertama" untuk pencarian pasien serupa dengan FHE: sudah ada PatDiscover 2025 dan PRISM 2025.

**Jembatan ke J1.** Setiap kelemahan C1 punya pasangan perbaikan di J1.

![Jembatan C1 ke J1 · 5 kelemahan dan perbaikannya](../../figures/explainer_2026-12-11/Penjelasan_v3_07_Jembatan_v1_2026-12-11.png)

Pembanding di C1 adalah Paillier, bukan MPC; perbandingan dengan MPC baru ada di J1.

## 10. Jejak pekerjaan dan hal yang masih terbuka

Semua angka di dokumen ini berasal dari folder hasil berikut (repo `doctoral`, commit `8ba269a`).

| Langkah | Yang dikerjakan | Folder hasil |
| --- | --- | --- |
| Uji kelayakan OpenFHE | Rotasi, pertukaran baris, depth 1 (SYNTHETIC) | `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/` |
| WP1b | VCF menjadi vektor 0/1 nyata, panel L, 64 slot cadangan | `experiments/results/wp1b_carrier_REAL_2026-12-01/` |
| WP4a | Jaccard vs Hamming tanpa enkripsi, spike-in PLA2G6, kalibrasi ambang | `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/` |
| WP4 | BFV OpenFHE lengkap: guard, cek biner, 0 beda | `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/` |
| WP4b | Pembanding Paillier | `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/` |
| LEAK1 | Serangan ILP oleh KH | `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/` |
| WP5c | Ukur ulang waktu di mesin tanpa beban (angka final) | `experiments/results/wp5c_idle_remeasure_2026-12-07/` |
| WP5a | Gambar F1–F4 dan tabel T1–T4 | `experiments/results/c1_tables_v4_2026-12-07/` |
| WP5b, WP6 | Naskah 6 halaman dan review independen | `papers/C1_master_2027/` |

**Masih terbuka**

- [ ] Venue final menunggu Sensei; ini menentukan versi 6 halaman atau 2 halaman.
- [ ] Teks pengungkapan penggunaan AI di acknowledgments, mengikuti aturan venue.
- [ ] Naskah `.tex` belum dikompilasi (TeX belum terpasang); batas 6 halaman belum dicek.
- [ ] CLAUDE.md §2 dan MASTER\_RESEARCH\_PLAN §4 masih menulis C1 = ICCE-TW 2 halaman dengan tier JPT dan EAS saja; perlu disinkronkan dengan naskah 6 halaman.
- [ ] Temuan minor review (REV30 m1–m5) masuk revisi berikutnya.
