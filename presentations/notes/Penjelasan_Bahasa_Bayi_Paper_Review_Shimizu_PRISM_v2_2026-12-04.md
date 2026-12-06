# Penjelasan bahasa bayi — Paper review Shimizu 2015 dan PRISM 2025 (v2, 2026-12-04)

> Perubahan dari v1 (2026-12-02): syarat *noise flooding* diturunkan untuk Q = B(N+1+k) pemanggilan (bukan angka tetap); "waktu unduh" (bukan unggahan); ukuran data de novo (6,4 juta varian, 16 sampel); 25.000 varian per kotak ditandai sebagai angka dari kode publik; *mask* seragam R_t di Enc2Share; nomor langkah Slide 4.

Untuk siapa: untuk saya sendiri (@avip), supaya paham kedua paper dari nol dan bisa bicara dengan kalimat pendek di depan Sensei.

Dasar isi (tidak ada fakta baru di sini):
- Review Shimizu: `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md`
- Review PRISM: `literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md`
- Deck final: `presentations/paper_review/Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx` (22 slide)
- Naskah lengkap: `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v2_2026-12-04.md`

Cara membaca:
- Analogi hanya alat bantu. Bila analogi menyederhanakan, ada kalimat **"Sebenarnya lebih rumit: …"** sesudahnya.
- Tanda **≈** berarti angka dibaca dari grafik paper, jadi hanya kira-kira.
- **[RENCANA]** berarti bagian riset saya yang belum dikerjakan, jadi belum ada hasilnya.
- Istilah teknis dicetak **tebal** saat pertama muncul, lalu dijelaskan dengan kalimat pendek dan contoh angka kecil. Semua istilah juga ada di kamus (Bagian E).

---

## Bagian 0 — Gambaran satu menit

- Ada dua paper.
  - **Shimizu 2015** mencari **molekul obat** yang mirip, tanpa membuka rahasia kedua pihak.
  - **PRISM 2025** mencari **varian gen penyebab penyakit langka** di dalam keluarga (dan kelompok pasien sakit vs sehat), dengan data yang tetap terenkripsi.
- Riset saya juga tentang **penyakit langka**: saya mencari **pasien penyakit langka yang mirip secara genetik** (berbagi varian langka) di banyak rumah sakit. Datanya juga tetap terenkripsi.
  - Jadi PRISM dan riset saya sama-sama penyakit langka. Bedanya: PRISM menyaring **varian** satu per satu; saya mencari **pasien** yang mirip.
- Kenapa dua paper ini penting:
  - Rumus saya (Z_i) **sudah ada** di Shimizu 2015. Jadi rumus itu bukan kebaruan saya.
  - Alat saya (BFV di OpenFHE, kunci dibagi) **sudah dipakai** PRISM untuk penyakit langka. Jadi alat itu juga bukan kebaruan saya.
  - Celah yang tersisa ada di **keamanan sisi jawaban**: apa yang bocor bila orang bertanya berulang-ulang.

---

## Bagian A — Shimizu dkk. 2015 (BMC Bioinformatics)

### A1. Cerita masalahnya

Bayangkan sebuah **perpustakaan resep rahasia**.
- Pemilik perpustakaan (**server**) punya jutaan resep molekul obat. Sebagian adalah hasil industri yang tidak pernah dipublikasi, jadi sangat berharga.
- Seorang tamu (**user**) membawa satu resep rahasia (**kueri**). Ia ingin tahu: "Berapa banyak resep di perpustakaan yang mirip dengan resep saya?"
- Masalahnya, dua-duanya tidak mau membuka rahasia.
  - Tamu tidak mau menunjukkan resepnya. Inilah **user privacy**: kueri tidak bocor.
  - Pemilik tidak mau tamu melihat isi perpustakaan, kecuali jawaban "berapa yang mirip". Inilah **database privacy**: isi basis data tidak bocor selain hasil.
- Kenapa tidak memakai juru tengah tepercaya? Juru tengah hanya aman bila ia tidak bersekongkol dengan salah satu pihak. Shimizu tidak mau bergantung pada itu.

Contoh pemakaian dari paper:
- Memeriksa pustaka senyawa sebelum membelinya.
- Menyaring senyawa yang sudah dipatenkan.
- Mengecek hasil negatif yang tidak pernah dipublikasi.

### A2. Istilah dasar: sidik jari molekul, Jaccard, Tversky, ambang

**Fingerprint MACCS (166 bit)**
- Satu molekul diringkas menjadi 166 pertanyaan ya/tidak. Contoh: "Ada cincin benzena?" atau "Ada atom nitrogen?"
- Jawabannya deretan 0 dan 1 sepanjang ℓ = 166.
- Paper memakai huruf **p** untuk molekul di perpustakaan dan **q** untuk molekul kueri.

Contoh kecil dengan 5 bit saja:
- q = 1 0 1 1 0 → ada 3 angka 1, jadi |q| = 3.
- p = 1 1 0 1 0 → |p| = 3.
- Posisi yang sama-sama 1: posisi 1 dan 4. Jadi irisannya |p∩q| = 2.

**Jaccard**
- Rumusnya: irisan dibagi gabungan, J = |p∩q| / (|p| + |q| − |p∩q|).
- Contoh: J = 2 / (3 + 3 − 2) = 2/4 = 0,5.
- Artinya, dari semua ciri yang dimiliki salah satu, separuhnya dimiliki keduanya.

**Tversky index (TI)**
- Ini versi umum dari Jaccard, dengan dua "tombol pengatur" α dan β.
- Rumusnya: TI = |p∩q| / (|p∩q| + α·|p∖q| + β·|q∖p|).
  - |p∖q| = ciri yang hanya dimiliki p. Di contoh: 1 (posisi 2).
  - |q∖p| = ciri yang hanya dimiliki q. Di contoh: 1 (posisi 3).
- α = β = 1 memberi Jaccard: 2 / (2 + 1 + 1) = 0,5.
- α = β = 1/2 memberi Dice: 2 / (2 + 0,5 + 0,5) = 2/3.

**Ambang (threshold) θ**
- Kita tidak bertanya "berapa nilai kemiripannya?".
- Kita hanya bertanya "apakah kemiripannya ≥ θ?". Contoh: θ = 0,8.
- Jawabannya hanya ya atau tidak.

**Threshold Tversky index (TĪ), yaitu rumus tanpa pembagian (Definition 1 Shimizu)**
- Pembagian sulit dihitung di dalam kotak terkunci. Jadi Shimizu mengalikan silang:
  - TĪ = λ1·|p∩q| − λ2·|p| − λ3·|q|, dengan λ1, λ2, λ3 bilangan bulat.
  - TI ≥ θ **jika dan hanya jika** TĪ ≥ 0.
- Untuk Jaccard dengan θ = a/b (a dan b tidak punya faktor bersama): λ1 = a + b dan λ2 = λ3 = a.
- Itu **persis rumus Z_i saya**: Z_i = (a+b)·⟨q, x_i⟩ − a·(|q| + |x_i|).
  - ⟨q, x_i⟩ adalah irisan antara kueri dan pasien ke-i, ditulis dengan notasi saya.
- Contoh dengan θ = 1/2 (a = 1, b = 2):
  - Z = 3·2 − 1·(3 + 3) = 6 − 6 = 0.
  - 0 ≥ 0, jadi hasilnya "mirip". Jaccard juga 0,5 ≥ 0,5. Keputusannya sama, tanpa pembagian.
- Cek dengan contoh paper: θ = 0,8 = 4/5 memberi (λ1, λ2, λ3) = (9, 4, 4). Itu sama dengan angka di paper.
- Untuk ℓ = 166, nilai TĪ bisa dari −664 sampai 166.
- Kesetaraan ini berlaku bila |q| ≥ 1. Kasus vektor kosong dibahas di A9.

### A3. Kotak terkunci: HE aditif dan lifted ElGamal

**Enkripsi homomorfik (HE)**
- Bayangkan kotak terkunci yang punya keajaiban. Orang lain bisa mengolah isinya tanpa membuka kotak.
- **HE aditif** hanya bisa **menjumlah**. Contoh:
  - Kotak[2] ⊕ Kotak[3] = Kotak[5].
  - 4 ⊗ Kotak[2] = Kotak[8], karena mengalikan dengan angka biasa sama dengan menjumlah berulang.
- Yang tidak bisa dilakukan: mengalikan isi dua kotak satu sama lain.

**Lifted ElGamal di kurva eliptik secp192k1**
- Ini jenis gembok HE aditif yang dipakai Shimizu.
- Cara kerjanya: angka disimpan "di pangkat". Saat membuka, kita harus menebak pangkatnya.
- Akibatnya, membuka gembok hanya cepat bila angkanya kecil, misalnya di rentang −664…166. Itu sebabnya rentang TĪ harus kecil.
- Sebenarnya lebih rumit: membuka gembok = memecahkan logaritma diskret di rentang kecil. Kurva 192-bit setara kira-kira 96-bit keamanan, dan angka 96-bit itu inferensi saya, bukan pernyataan paper.

**Ciphertext dan plaintext**
- Plaintext = isi asli, misalnya angka 5.
- Ciphertext = kotak terkunci berisi 5. Dari luar tampak seperti angka acak.

### A4. Cara kerjanya langkah demi langkah (Algoritma 1)

Pihaknya hanya dua: user (memegang kunci) dan server (memegang perpustakaan dalam bentuk biasa).

1. **User membuat gembok dan kunci.** Gembok (pk) dikirim ke server. Kunci (sk) disimpan sendiri.
2. **User mengunci kueri bit demi bit.** Untuk ℓ = 166 bit ada 166 kotak: Kotak[q_1], …, Kotak[q_166].
   - Tiap kotak disertai bukti kecil bahwa isinya hanya 0 atau 1. Bukti ini disebut **NIZK**.
   - **NIZK (non-interactive zero-knowledge proof)**: bukti "isi kotak ini 0 atau 1" yang tidak membuka isinya. Contoh: server yakin Kotak[q_7] berisi 0 atau 1, tetapi tidak tahu yang mana.
   - Sebenarnya lebih rumit: buktinya berbentuk "salah satu dari dua cabang benar" (bukti OR). Paper hanya memberi intuisinya, bukan bukti formal.
3. **User mengirim 166 kotak + 166 bukti.** Ini **pesan pertama**.
4. **Server memeriksa semua bukti.** Bila satu saja gagal, protokol berhenti.
5. **Server menghitung TĪ di dalam kotak, untuk setiap molekul j di perpustakaan.**
   - Server **menghitung sendiri** Kotak[−|q|] dari 166 kotak tadi. Server tidak mau menerima angka |q| dari user, karena angka itu bisa dipalsukan.
   - Kotak[|p∩q|] didapat dengan menjumlah kotak q_k di posisi tempat molekul p punya angka 1. Contoh: bila p = 1 1 0 1 0, server menjumlah Kotak[q_1] ⊕ Kotak[q_2] ⊕ Kotak[q_4].
   - Lalu: Kotak[TĪ] = λ1 ⊗ Kotak[|p∩q|] ⊕ λ2 ⊗ Kotak[−|p|] ⊕ λ3 ⊗ Kotak[−|q|].
6. **Server menambah kotak palsu (dummy) lalu mengocok semuanya.**
   - Isi dummy berupa angka acak. Server tahu berapa dummy yang bernilai ≥ 0. Jumlah itu disebut s_d.
   - Analogi: kartu asli dicampur kartu palsu di dalam satu tumpukan, lalu dikocok.
7. **Server mengirim tumpukan T dan angka s_d.** Ini **pesan kedua**.
8. **User membuka semua kotak** dan menghitung s_c = berapa yang bernilai ≥ 0.
9. **Hasil = s_c − s_d** = jumlah molekul yang mirip.

Contoh angka kecil:
- Ada 3 molekul asli dengan TĪ = 5, −10, 0.
- Ada 2 dummy dengan nilai 7 dan −3, jadi s_d = 1.
- User membuka 5 nilai, dan yang ≥ 0 ada tiga (5, 0, 7). Jadi s_c = 3.
- Hasil = 3 − 1 = 2 molekul mirip. Benar: 5 dan 0.

Yang saya perhatikan:
- User tetap **melihat nilai TĪ asli** (5, −10, 0). Nilai itu hanya tersamar di antara dummy.
- Jadi "user hanya tahu jumlah" bergantung pada seberapa baik dummy menyamar.

### A5. Siapa melihat apa

| Pihak | Kueri q | Isi perpustakaan p | Nilai TĪ | Jumlah hasil |
|---|---|---|---|---|
| User (pemegang kunci) | ya, miliknya sendiri | hanya lewat jawaban | **ya, nilai asli tercampur dummy** | ya |
| Server | tidak, hanya kotak dan bukti | ya, plaintext | tidak, terkunci | tidak |

Catatan:
- Penulis sendiri menulis bahwa di protokol dasar nilai TĪ "fully obtained by the user".
- Menurut saya, jumlah molekul M juga terlihat dari (jumlah kotak − jumlah dummy).
- Yang tidak dibahas paper:
  - Persekongkolan (kolusi).
  - Banyak akun palsu (**sybil**).
  - Pola kueri dari waktu ke waktu.
  - Server yang curang.
  - Batas jumlah kueri dan batas |q|.
  - Kueri 0/1 yang sah tetapi sengaja dipilih untuk menyerang (probe, group testing).

### A6. Dua serangan, dan "kueri hit"

**Serangan 1 — regression attack (kalau skor penuh dikirim)**
- Analogi: kamu boleh bertanya "berapa nilai kemiripan resepmu dengan resepku?" berkali-kali.
- Contoh dengan 4 bit, rahasia p = 1 0 1 1 (|p| = 3), Jaccard θ = 1/2, jadi TĪ = 3·irisan − |p| − |q|:
  - Tanya dengan q = 0000. Skornya TĪ = 0 − 3 − 0 = −3. Ini titik awal.
  - Tanya dengan q = 1000. Skornya 3·1 − 3 − 1 = −1. Naik 2 dari titik awal, jadi bit 1 dari p adalah 1.
  - Tanya dengan q = 0100. Skornya 3·0 − 3 − 1 = −4. Turun 1, jadi bit 2 dari p adalah 0.
  - Begitu seterusnya untuk bit 3 dan 4. Lima kueri cukup untuk membuka semua 4 bit.
- Rumusnya: dengan kueri 0 lalu e_1, …, e_ℓ (vektor yang hanya punya satu angka 1), seluruh p terbuka dalam **ℓ + 1 kueri**. Untuk MACCS itu 167 kueri. Di pendahuluan paper ditulis "sekitar ℓ", yaitu 166.
- Pertahanan Shimizu: **jangan kirim skor, kirim hanya hasil ambang** (mirip atau tidak).

**Serangan 2 — illegal query attack (kueri tidak sah)**
- Penyerang menaruh angka raksasa di satu posisi, misalnya q_7 = 1.000.000 dan sisanya 0.
- Jawaban lalu hanya ditentukan oleh bit p_7. Jadi bit itu terbuka.
- Pertahanan Shimizu: NIZK memaksa setiap bit bernilai 0 atau 1, dan server menghitung |q| sendiri.

**Kueri hit dan batas di Fig. 3**
- **Kueri hit** = kueri yang jawabannya "mirip" (TĪ > 0).
- Shimizu menunjukkan dua hal:
  - Dari jawaban ya/tidak saja, tidak ada serangan **pasti** sebelum mendapat kueri hit.
  - Tetapi **setelah** punya satu kueri hit, penyerang bisa membalik bit satu per satu dan membuka p dalam ≤ 2ℓ kueri (Teorema S1, Algoritma S1).
- Jadi Shimizu menghitung peluang penyerang **menebak acak** dan mendapat kueri hit.
- Angka yang saya hitung ulang dari rumus paper (ℓ = 166, peluang bit 1 = 0,28):
  - Untuk θ = 0,7 dan sejuta tebakan, batas atas peluangnya 1,18 × 10⁻¹².
  - Untuk θ = 1,0, batasnya 6,13 × 10⁻³².
  - Peluang ini naik tepat sebanding jumlah tebakan: 10× lebih banyak tebakan, 10× lebih besar peluangnya.
- Analogi: menebak kombinasi gembok koper 166 digit secara asal, sejuta kali, hampir pasti gagal.
- Sebenarnya lebih rumit: angka sekecil itu hanya berlaku bila θ ≥ 0,7, vektornya padat (sekitar 28% angka 1), dan penyerang menebak acak dengan model yang penulis sendiri sebut "rather rough approximation".
- Di data saya keadaannya lain. Vektor varian langka sangat jarang (sedikit angka 1), dan τ yang terkalibrasi bisa kecil. Satu varian bersama mungkin sudah cukup untuk "hit". Ini **belum saya ukur**.

### A7. Hasilnya (Tabel 2 paper)

Data: ChEMBL lengkap, 1.292.344 molekul, Jaccard θ = 0,8, dan 10.000 dummy.

- Protokol Shimizu:
  - CPU server 167,19 s, CPU user 172,37 s. Jadi kira-kira 3 menit per pihak.
  - Server ke user 265,33 MB. User ke server 0,03 MB.
- **MPC generik** (Fairplay):
  - Pada 1.000 molekul saja butuh sekitar 4.075 s (server) dan 4.366 s (user).
  - Pada data penuh tidak selesai dalam 24 jam.
  - **MPC (multi-party computation)** = beberapa pihak menghitung bersama tanpa saling membuka data. Contoh: dua orang menghitung siapa yang lebih kaya tanpa menyebut gajinya.
- Rasio "36.900× lebih cepat" dan "12.000× lebih hemat komunikasi" ada di abstrak. Cara menghitungnya tidak dijelaskan.
- Cara saya membaca angka ini:
  - Untuk tahun 2015, hasilnya kuat.
  - Tetapi hanya 1 core CPU, dan kedua pihak di mesin yang sama tanpa jaringan.
  - Pembanding MPC-nya versi lama, tanpa optimasi modern.

### A8. Kelebihan dan kelemahan

Kelebihan:
- Rumus ambang Tversky dalam bilangan bulat, berlaku umum (Jaccard, Dice).
- Hanya butuh HE aditif dan hanya dua pesan.
- Skala jutaan molekul.
- Sadar dua serangan dan punya pertahanan konkret. Contoh rekayasa yang baik: server menghitung |q| sendiri.

Keterbatasan yang diakui penulis:
- Cara membuat dummy yang efisien masih pekerjaan lanjut.
- Model peluangnya kasar.
- Pengacakan yang menjaga tanda (r1·TĪ + r2) tidak diimplementasikan.
- Pembanding MPC tanpa optimasi modern.

Kelemahan menurut saya:
- Privasi keluaran hanya heuristik.
  - Theorem 1 berbunyi "kalau user tidak bisa membedakan dummy dari asli, maka …".
  - Tetapi bagian "kalau" itu tidak dibuktikan, hanya diuji dengan simulasi.
- Analisis kueri hit sempit (θ ≥ 0,7, data padat).
- Tidak ada definisi keamanan formal berbasis simulasi.
- Hanya dua pihak.
- Kurva 192-bit setara kira-kira 96-bit keamanan. Ini inferensi saya.

### A9. Temuan saya sendiri saat mengecek detail

1. **Vektor kosong memberi "mirip" palsu.**
   - Bila p = 0 dan q = 0, Jaccard = 0/0, yang tidak terdefinisi.
   - Tetapi TĪ = 0 ≥ 0, jadi dihitung "mirip".
   - NIZK hanya memeriksa setiap bit 0 atau 1, jadi q = 0 lolos.
   - Guard 1 saya (|q| ≥ 1, |x_i| ≥ 1) menutup kasus ini.
2. **Angka "≈ 3 GB" tidak cocok.**
   - Teks menulis MPC generik pada data penuh butuh ≈ 3 GB komunikasi.
   - Tabel 2: 2.128 MB untuk 1.000 molekul. Dikali 1.292 hasilnya ≈ 2,7 TB, bukan 3 GB.
   - Saya tidak akan mengutip angka 3 GB itu.
3. **Algoritma S1 apa adanya hanya selalu benar bila b − a = 1.**
   - Contoh θ yang aman: 1/2, 2/3, 4/5.
   - Alasannya: setiap membalik satu bit, TĪ naik atau turun sebesar a atau b. Langkah yang tidak sama besar bisa membuat tebakan bit salah.
   - Simulasi kecil saya (SYNTHETIC) menunjukkan salah pada sebagian molekul untuk θ = 7/10, 1/5, 1/20. Simulasi itu tidak disimpan di folder hasil, jadi di slide hanya polanya yang ditampilkan.
   - Loop-nya juga bisa kehabisan bit. Contoh aljabar saya: ℓ = 100, |p| = 40, τ = 1/20.
   - Bukti Teorema S1 menukar indeks di kedua kasus, tetapi kesimpulannya tetap benar.
   - **Ini bukan kabar baik untuk keamanan.** Penyerang bisa memperbaiki algoritmanya. Artinya hanya: saya tidak boleh mengutip "≤ 2ℓ kueri untuk sembarang τ".
4. **Dummy terlalu sedikit.**
   - 10.000 dummy untuk 1,29 juta molekul.
   - Jadi user praktis melihat histogram nilai TĪ seluruh perpustakaan.
5. **Penyerang di Fig. 4 kurang pintar.**
   - Ia menimbang tebakan awal dengan pangkat L (jumlah kueri), jadi strateginya tidak optimal.
   - Akibatnya, kurva Fig. 4 adalah **batas bawah** kebocoran. Kebocoran sebenarnya bisa lebih besar.

---

## Bagian B — PRISM (Akkaya, Erdoğmuş & Akgün 2025, Bioinformatics)

### B1. Cerita masalahnya

- **Penyakit langka**: pasiennya sedikit dan tersebar.
  - Satu rumah sakit hanya punya sedikit data.
  - Aturan privasi (misalnya **GDPR** di Eropa) membatasi pengumpulan genom mentah.
- Tugas PRISM: dari jutaan **varian** (titik berbeda di DNA), saring yang cocok dengan **pola pewarisan** penyakit di sebuah keluarga atau kohort.
- Analogi: sebuah keluarga punya buku resep (DNA) dengan jutaan halaman. Kita mencari halaman yang salah ketik dengan pola tertentu.
  - Misalnya: salah ketik ada di anak yang sakit dan bukan di orang tuanya.
- Kenapa tidak memakai MPC biasa? Menurut paper, MPC sering butuh beberapa server yang dijamin tidak bersekongkol, dan komunikasinya besar.
- PRISM memindahkan beban dari "banyak bicara di jaringan" ke "banyak menghitung di **satu cloud**".

### B2. Istilah dasar

**Varian, genotipe, dan kode dua digit**
- Untuk setiap varian, seseorang bisa punya 0, 1, atau 2 salinan alel "penyebab penyakit".
- Kode PRISM (Tabel 1 paper):

| Genotipe di VCF | Kode | Arti |
|---|---|---|
| `./.` atau `0/0` | 00 | hilang dianggap sama dengan referensi |
| `x/0` | 01 | heterozigot, satu salinan |
| `x/x` | 10 | homozigot, dua salinan |

- Setiap digit dikunci sebagai **ciphertext terpisah**.

**Tiga pola pewarisan**
- **Resesif**: anak sakit punya dua salinan (10). Ayah dan ibu masing-masing satu salinan (01), dan mereka tidak sakit.
- **Dominan**: satu salinan (01) sudah cukup untuk sakit.
- **De novo**: varian baru muncul di anak yang sakit. Varian itu ada pada semua yang sakit (affected) dan tidak ada pada yang tidak sakit (unaffected).
- PRISM bukan hanya untuk trio keluarga. PRISM juga bisa dipakai pada **kohort affected/unaffected**.

**BFV (gembok yang bisa menjumlah dan mengali)**
- Kotak terkunci yang bisa **menjumlah dan mengalikan** isi dua kotak. Contoh: Kotak[2] × Kotak[3] = Kotak[6].
- Satu kotak bisa memuat ribuan angka sekaligus, satu angka per "laci". Ini disebut **SIMD**.
- Contoh: di kode publik PRISM (commit `f67470a`; angka ini tidak disebut di paper), satu kotak berisi 25.000 varian sekaligus. Satu operasi mengerjakan semua laci bersamaan.
- Sebenarnya lebih rumit: BFV berbasis kisi (lattice, RLWE). Setiap kotak membawa "derau" (noise) kecil yang bertambah setiap kali dihitung. Kalau deraunya terlalu besar, isi kotak rusak.

**Depth (kedalaman perkalian)**
- Depth = berapa kali perkalian harus dilakukan **berurutan**.
- Contoh: a × b × c × d bisa dihitung (a×b) × (c×d). Itu dua tingkat, jadi depth 2.
- Depth makin besar, gembok makin berat dan lambat.

**OpenFHE**
- Pustaka perangkat lunak terbuka untuk HE. PRISM dan riset saya sama-sama memakainya.

**DKG dan threshold (kunci dibagi ke panitia)**
- **DKG (distributed key generation)**: panitia membuat **satu gembok bersama** (pk). Kuncinya dipecah, dan setiap anggota memegang satu potong (sk_i). Tidak ada satu orang pun yang memegang kunci utuh, dan tidak ada "dealer" tepercaya.
- **Threshold t-of-n**: dari n anggota, cukup t anggota untuk membuka.
  - Contoh 3-of-5: 3 dari 5 rumah sakit setuju, kotak terbuka. 2 orang saja tidak bisa.
- **N-of-N**: semua anggota harus ikut membuka.
- Sebenarnya lebih rumit: "membuka" di sini adalah **dekripsi parsial**. Setiap anggota membuat potongan hasil dari potongan kuncinya, lalu potongan-potongan itu digabung.

**Honest-but-curious (semi-honest)**
- Pihak yang **patuh pada aturan**, tetapi **mengintip** semua yang ia terima.
- Contoh: petugas pos yang mengantar surat dengan benar, tetapi mencoba membaca amplop dari luar.
- Lawannya **malicious**: pihak yang boleh curang, misalnya mengirim hasil palsu.

### B3. Cara kerjanya langkah demi langkah

1. **Panitia kunci (3–5 institusi) menjalankan DKG** dan menghasilkan satu gembok bersama.
2. **Rumah sakit mengunci genotipe** dengan gembok itu, lalu mengunggahnya sekali ke **satu cloud**.
3. **Peneliti mengirim kueri terkunci**, yaitu genotipe yang diharapkan per anggota keluarga. Contoh: anak 10, ayah 01, ibu 01. Kueri ini **disetujui panitia** dulu.
   - Untuk de novo **tidak ada vektor kueri**. "Kuerinya" hanya pembagian: siapa yang sakit, siapa yang tidak.
4. **Cloud menyaring setiap varian** di dalam kotak, tanpa berbicara dengan siapa pun selama menghitung.
5. **Hasil dibuka bersama oleh panitia**, lalu peneliti menggabungkan potongannya dan menerima **plaintext**.
6. **Daftar kandidat disaring terhadap ClinVar** (basis data varian penyakit) untuk membuang **temuan insidental** (penyakit lain yang tidak dicari), lalu dirilis.

Catatan saya tentang langkah 5: paper menulisnya dengan dua cara berbeda.
- Di §4 dan Gambar 2: cloud → panitia → peneliti.
- Di §5.2: cloud → peneliti → panitia.
- Bedanya penting. Pada versi pertama, panitia bisa menolak membuka **sebelum** apa pun sampai ke peneliti.

### B4. Dua cara menghitung: MUL-IN dan ADD-IN (dengan angka kecil)

Untuk setiap orang dan setiap digit, cek "apakah datanya sama dengan kueri?".
- Rumus cek (resesif/dominan, Alg. 1): 1 − (v − q)².
  - Nilainya 1 bila sama dan 0 bila beda.
  - Contoh: v = 1, q = 1 → 1 − 0 = 1 (sama). v = 0, q = 1 → 1 − 1 = 0 (beda).

Contoh: satu varian, 3 orang (ayah, ibu, anak), satu digit saja. Hasil cek = 1, 1, 1 (semua cocok) atau 1, 0, 1 (ibu tidak cocok).

**MUL-IN** (banyak perkalian)
- Kalikan semua hasil cek:
  - 1 × 1 × 1 = 1, artinya lolos.
  - 1 × 0 × 1 = 0, artinya gagal.
- Lalu jumlahkan untuk semua varian. Keluarannya **jumlah varian yang lolos**, misalnya "12".
- Butuh banyak perkalian berurutan, jadi **depth 12**.
- Ukuran hasilnya kecil: 10,5 MB.

**ADD-IN** (banyak penjumlahan)
- Jumlahkan hasil cek lalu kurangi jumlah yang diharapkan:
  - 1 + 1 + 1 − 3 = 0, artinya lolos.
  - 1 + 0 + 1 − 3 = −1, artinya gagal.
- Kalikan dengan angka acak r, misalnya r = 37: hasil gagal −1 menjadi −37. Hasil lolos tetap 0.
- Lalu urutan dikocok. Keluarannya **vektor teracak**: 0 = lolos, angka acak = gagal.
- Hanya **depth 2**, jadi jauh lebih cepat. Tetapi ukuran hasilnya besar: 201–805 MB.
- Sebenarnya lebih rumit:
  - Ada dua digit per genotipe, sehingga yang dikurangi seharusnya 2s, bukan s (s = jumlah sampel). Paper menulis s, kodenya memakai 2s.
  - De novo memakai rumus lain (Alg. 3–4).

**Kecepatan**
- ADD-IN **hingga 17×** lebih cepat untuk resesif/dominan: 15 s vs 254 s (1,6 juta varian, 128 sampel).
- ADD-IN **hingga 22×** lebih cepat untuk de novo: 1,5 s vs 33 s (6,4 juta varian, 16 sampel).
- "Hingga" berarti itu angka di titik terbaik, bukan di semua ukuran.

### B5. Siapa melihat apa

| Pihak | Genotipe | Kueri | Hasil saringan | Dilindungi oleh / diasumsikan |
|---|---|---|---|---|
| Rumah sakit (pemilik data) | miliknya sendiri | tidak | tidak | tidak dirinci |
| Cloud | terkunci | terkunci | terkunci (tetapi cloud tahu urutan kocokan) | keamanan BFV; honest-but-curious |
| Anggota panitia | tidak | menyetujui kueri | dekripsi parsial | paling banyak t − 1 bersekongkol |
| Peneliti | tidak | ya | **PLAINTEXT** | "dipercaya bertanggung jawab" |

Pertahanan terhadap peneliti hanya **tata kelola** (aturan, bukan matematika):
- Hanya keluarga atau kohort yang disetujui.
- Review kueri wajib. Kueri satu varian atau satu gen dilarang.
- Saringan ClinVar sebelum hasil dirilis.

**Membership inference** ("apakah orang X ada di data ini?") dinyatakan di luar cakupan.

Yang tidak dibahas menurut bacaan saya:
- Peneliti bersekongkol dengan cloud. Cloud tahu urutan kocokan.
- Cloud yang curang.
- Kueri dengan nilai di luar {0,1}.
- Kueri berulang.
- **IND-CPA^D** dan **noise flooding**:
  - **IND-CPA^D** = ukuran keamanan ketika penyerang juga melihat **hasil dekripsi yang sah**. Untuk HE eksak seperti BFV, sudah ada serangan yang mengambil informasi kunci dari sisa derau di hasil dekripsi (Cheon dkk. 2024; Checri dkk. 2024).
    - Contoh gambaran: dari ratusan hasil dekripsi, penyerang mengumpulkan "remah" derau dan perlahan menebak potongan kunci.
  - **Noise flooding** = setiap anggota menambahkan derau acak **besar** ke dekripsi parsialnya, sehingga remah derau tadi tenggelam.
    - Analogi: berbisik di ruangan yang sangat bising, sehingga suara napasmu tidak bisa dikenali.
    - Di proyek saya, besar derau harus diturunkan untuk total Q = B(N+1+k) pemanggilan Enc2Share per klinisi (N skor, satu |q|, dan k cek per kueri, dikali B kueri), bukan menyalin satu angka tetap "2⁴⁰·σ".
    - Sebenarnya lebih rumit: besar derau harus dipilih dengan perhitungan (lemma smudging), dan derau yang terlalu besar bisa merusak isi kotak.

### B6. Hasilnya

- **Mesin**: Google Cloud, 360 vCPU AMD Genoa, 708 GB RAM, 256 jalur paralel OpenMP. BFV 128-bit. **Yang diukur hanya komputasi server.**
- **Data nyata (Tabel 2)**: eksom dua trio dengan penyakit *cerebrofaciothoracic dysplasia*.
  - MUL-IN resesif butuh 1,831 dan 1,827 menit.
  - Varian yang terungkap: 12 dan 7. Gen penyebab TMCO1 ditemukan.
  - "Langka" di paper ini berarti frekuensi < 5%.
- **Ukuran hasil dan waktu dekripsi (Tabel 5, 4 anggota panitia)**:
  - MUL-IN 10,5 MB, 216–222 ms.
  - ADD-IN 201 / 403 / 805 MB, 372 / 698 / 1.258 ms (1,6 / 3,2 / 6,4 juta varian).
- **Biaya dekripsi bersama (Tabel 7, 3,2 juta varian)**:
  - ADD-IN 508 → 698 → 979 ms untuk 2 → 4 → 8 anggota.
  - MUL-IN hampir tetap: 214–224 ms (Tabel 7).
- **Unggahan**: 805 MB sekali per institusi untuk 6,4 juta varian.

### B7. PRISM vs 2PC (Key point 3)

**2PC (two-party computation)**
- MPC dengan dua server. Data dipecah menjadi dua bagian acak, dan masing-masing server memegang satu bagian.
- Contoh: angka 7 dipecah menjadi 10 dan −3. Server A memegang 10, server B memegang −3. Sendirian, tidak ada yang tahu 7.
- Pembanding di paper adalah 2PC dari Akgün dkk., yang hanya mendukung resesif/dominan.

Dibaca dari Gambar 3 (semua angka ≈, menit, resesif/dominan):

| Sampel | ADD-IN 1,6 juta | 2PC 1,6 juta | ADD-IN 6,4 juta | 2PC 6,4 juta |
|---|---|---|---|---|
| 16 | ≈ 0,035 | ≈ 0,19 | ≈ 0,11 | ≈ 0,58 |
| 128 | ≈ 0,24 | ≈ 0,31 | ≈ 0,88 | ≈ 1,1 |
| 256 | ≈ 0,50 | ≈ 0,37 | ≈ 1,7 | ≈ 1,3 |

- Sampai 128 sampel, ADD-IN lebih cepat. Pada 256 sampel, **2PC sudah lebih cepat**.
- Paper menulis "beyond 256". Menurut gambar, "beyond 128" lebih tepat.
- **Pembandingnya timpang dan menguntungkan PRISM:**
  - PRISM: satu mesin raksasa 360 vCPU, tanpa jaringan.
  - 2PC: dua server @ 44 vCPU (total 88, kira-kira 4× lebih sedikit) yang harus berbicara lewat internet jarak jauh (WAN, jeda 127 ms, 154 Mbps).
  - Analogi: lomba masak di mana satu peserta punya 360 kompor di satu dapur, peserta lain punya 88 kompor di dua dapur yang berjauhan dan harus saling menelepon.
  - Paper juga tidak menyebut apakah angka 2PC diukur ulang atau diambil dari paper lama.
- Angka "1024 core, 4096 sampel dalam hitungan menit" tidak punya mesin, tabel, atau grafik. Angka itu cocok dengan proyeksi linear ×4, jadi saya perlakukan sebagai **proyeksi**, bukan pengukuran.

### B8. Kelebihan dan kelemahan

Kelebihan:
- Hasil eksak (bilangan bulat).
- Satu cloud, tanpa bolak-balik selama menghitung.
- Kunci dibagi ke panitia. Biaya dekripsi untuk 2/4/8 anggota dilaporkan.
- Trade-off MUL-IN vs ADD-IN jelas.
- Diuji pada pasien nyata dengan gen penyebab yang diketahui. Kodenya terbuka.

Keterbatasan yang diakui penulis:
- Hasil ADD-IN besar, dan waktu unduh makin lama untuk data besar.
- 2PC berskala lebih baik di atas 256 sampel.
- Membership inference dan uniqueness attack di luar cakupan.
- Pola pewarisan rumit ditunda.

Kelemahan menurut saya:
- Peneliti menerima plaintext. Privasi terhadap peneliti hanya tata kelola, tanpa batas kueri.
- Tidak ada definisi keamanan formal, fungsi ideal, atau bukti. Paper hanya menyebut "semantic security of BFV".
- Parameter (n, t, q, ukuran blok, derau dekripsi) tidak dilaporkan di paper.
- Asal data untuk uji waktu tidak dijelaskan.
- "Langka" = frekuensi < 5%, bukan < 1%.

### B9. Temuan saya sendiri saat mengecek detail

1. **Model kunci ditulis dua cara.**
   - §2.1 menyebut "PRISM's single-key model". §1 dan §5 menyebut t-out-of-n.
   - Kode publik (commit f67470a) memakai kunci aditif N-of-N, jadi semua anggota ikut membuka.
   - Saya menulisnya netral dan **tidak pernah** menyebut PRISM "single-key".
2. **Keluaran vs saringan ClinVar bertabrakan.**
   - Untuk menyaring dengan ClinVar, identitas varian harus diketahui.
   - Padahal ADD-IN diklaim "tidak menautkan ke lokasi aslinya".
   - MUL-IN hanya memberi jumlah, tetapi Tabel 2 menampilkan nama gen.
   - Kedua klaim tidak bisa sama-sama berlaku penuh.
3. **Dua alur dekripsi** (lihat B3).
4. **"Much flatter growth"** (de novo, §6.3).
   - Dibaca dari Gambar 4 (≈): dari 16 ke 256 sampel, MUL-IN naik ≈ 12–14×, ADD-IN ≈ 16–19×.
   - Di grafik log–log, garisnya hampir sejajar. ADD-IN hanya "lebih datar" dalam selisih absolut, karena konstantanya lebih kecil.
5. **Kesalahan kecil.**
   - Alg. 2 baris 9 seharusnya 2s.
   - Rentang "(−1, 1 − s)" terbalik dan keliru. Yang benar −s…−1 untuk satu digit, −2s…−1 untuk dua digit.
   - Simbol v di Tabel 3–4 tidak didefinisikan.
   - Pernyataan ketersediaan data bertentangan dengan abstrak.

---

## Bagian C — Apa artinya untuk riset saya

### C.1. Riset saya dalam satu cerita

- Seorang **klinisi** punya pasien penyakit langka. Profil varian langka pasien ditulis sebagai deretan 0/1 sepanjang L = 4096 atau 8192, misalnya q = 0 0 1 0 … 1. Isinya sangat jarang angka 1.
- Rumah sakit lain punya banyak pasien x_1, x_2, …, x_N.
- Pertanyaannya: "**Apakah ada pasien penyakit langka lain yang mirip secara genetik (berbagi varian langka) dengan pasien saya, di rumah sakit mana pun?**"
- Jadi riset saya, seperti PRISM, tentang penyakit langka. Bedanya: PRISM menyaring **varian**; saya mencari **pasien**.
- Rumus kemiripan:
  - Jaccard ≥ τ, dengan τ = a/b.
  - Ini dihitung tanpa pembagian sebagai Z_i = (a+b)·⟨q, x_i⟩ − a·(|q| + |x_i|) ≥ 0.
  - Seperti di A2, rumus ini **milik Shimizu**.
- Yang ingin saya rilis **hanya 1 bit** (ya/tidak), tanpa skor.
  - **Mode A**: 1 bit per kueri, "ada yang mirip di kohort ini atau tidak".
  - **Mode B**: 1 bit per kandidat. Mode B **membuka indeks i** pasien yang cocok.
- Dua penjaga rumus:
  - **Guard 1**: |q| ≥ 1 dan |x_i| ≥ 1, supaya tidak ada 0/0 yang dihitung "mirip" (masalah di A9).
  - **Guard 2**: angka Z_i tidak boleh "memutar" melewati batas gembok BFV (t = 1.032.193). Syaratnya max(2aw, (b−a)w) ≤ (t − 1)/2.
    - Analogi: odometer mobil yang kembali ke 000000 setelah 999999.
    - Contoh: w = 500 aman bila a ≤ 516 dan b − a ≤ 1032.
- Ada dua tahap:
  - **Stage 1 (satu kunci)**:
    - Satu rumah sakit memegang kunci. Cloud menghitung Z_i di dalam kotak BFV, depth 1.
    - Rumah sakit pemegang kunci **membuka Z_i**.
    - Dari Z_i ia bisa menghitung irisan c_i = ⟨q, x_i⟩, ukuran |q|, dan **sebagian besar q**.
    - Ini kelemahan terbesar saya, dan saya tulis terang-terangan.
  - **Stage 2 (tiga rumah sakit)** [RENCANA]:
    - Kunci dibagi ke 3 rumah sakit, dengan model 3-of-3.
    - Z_i tidak pernah dibuka. Z_i diubah menjadi potongan acak (**Enc2Share**) dengan **noise flooding**, lalu ketiga rumah sakit membandingkan "Z_i ≥ 0?" dengan **MPC dishonest-majority**.
    - Yang keluar hanya bit.

Istilah Stage 2 dengan angka kecil:
- **Secret sharing (potongan rahasia)**: Z = 7 dipecah menjadi 100, −50, −43. Jumlahnya 7, tetapi setiap potongan sendirian tampak acak.
- **Enc2Share**: kotak terkunci berisi Z diubah **langsung** menjadi potongan-potongan seperti itu, satu untuk setiap rumah sakit, tanpa ada yang melihat Z.
  - Ini dari Mouchet dkk. 2021, jadi bukan temuan saya.
  - Sebenarnya lebih rumit: hitungannya modulo t di dalam dekripsi parsial; setiap rumah sakit menambahkan *mask* acak seragam atas seluruh R_t di dalam Enc2Share, dan juga derau besar (noise flooding).
- **MPC dishonest-majority**: tetap aman walaupun mayoritas, yaitu 2 dari 3 rumah sakit, bersekongkol.
- **Fungsi ideal F_SPQ** [RENCANA]:
  - Bayangkan dunia ideal: ada sahabat jujur yang menerima q dan semua x_i, lalu hanya mengumumkan bit jawabannya.
  - **Bukti simulasi** menunjukkan bahwa protokol nyata tidak membocorkan lebih banyak daripada dunia ideal itu.

### C.2. Tabel tiga kolom (slide 18) dalam bahasa bayi

| Pertanyaan | Shimizu 2015 | PRISM 2025 | Riset saya |
|---|---|---|---|
| Datanya apa? | sidik jari molekul, 166 bit, padat | varian penyakit langka dalam satu trio keluarga atau kohort affected/unaffected | juga penyakit langka: vektor varian langka per pasien, 1000G chr22 (REAL), L = 4096/8192, sangat jarang |
| Gemboknya? | HE aditif (lifted ElGamal) | BFV, kunci bersama lewat DKG, depth 2/12 | BFV, depth 1 untuk ⟦Z_i⟧ (parameter penuh Stage 2 mungkin depth 2 / n = 16384, belum diverifikasi) |
| Menghitung apa? | ambang Tversky per molekul | saringan Mendel per lokus, uji "= 0" | mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit: ambang Jaccard per pasien, uji tanda Z_i ≥ 0 (butuh Guard 2) |
| Penanya dapat apa? | jumlah (dan melihat nilai TĪ di antara dummy) | plaintext: jumlah atau vektor 0/acak | hanya bit keputusan; Mode B membuka indeks i |
| Siapa pegang kunci? | penanya sendiri | panitia (paper t-of-n; kode N-of-N) | Stage 1: satu rumah sakit, **melihat Z_i**; Stage 2: tidak ada yang sendirian |
| Model ancaman | dua pihak; user bisa jahat, dihadang NIZK | cloud honest-but-curious; peneliti diatur tata kelola | Stage 1: cloud dan pemegang kunci tidak bersekongkol, klinisi boleh jahat dalam memilih nilai q (ciphertext rusak di luar cakupan); Stage 2: MPC dishonest-majority |
| Bukti formal | Theorem 1, bersyarat pada asumsi yang tidak dibuktikan | tidak ada | [RENCANA] fungsi ideal + sketsa simulasi |
| Analisis kebocoran | batas kueri hit (θ ≥ 0,7) + simulasi dummy | tidak ada | [RENCANA] diukur di bawah LD dan budget B |

### C.3. Slide 19 — PRISM vs riset saya: alat sama, masalah keamanan beda

Pesan intinya: **PRISM dan saya sama-sama bekerja untuk penyakit langka dan memakai kotak perkakas yang sama, tetapi membangun rumah yang berbeda, dengan pencuri yang berbeda.** PRISM menyaring varian; saya mencari pasien.

- **Fungsi.**
  - PRISM memeriksa setiap lokus sendiri-sendiri: "apakah polanya sama persis (= 0)?".
  - Saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit: satu pasien dibandingkan dengan banyak pasien, di banyak lokus sekaligus: "apakah Z_i ≥ 0?".
- **Siapa bertanya tentang data siapa.**
  - Di PRISM, peneliti menganalisis trio keluarganya atau kohort affected/unaffected-nya sendiri. Jadi bukan hanya keluarga.
  - Di riset saya, klinisi bertanya ke basis data pasien penyakit langka di **rumah sakit lain**, yaitu pasien orang lain.
- **Keluaran.**
  - PRISM memberi plaintext ke peneliti, dan hanya tata kelola yang menjaga.
  - Saya hanya 1 bit. Di Stage 2 tidak ada pihak yang melihat skor [RENCANA].
- **Penyerang pada keluaran.**
  - Di PRISM, peneliti yang bertanya **tidak dimodelkan sebagai penyerang**, dan membership inference di luar cakupan. Yang dimodelkan hanya cloud honest-but-curious dan kurang dari t anggota panitia yang bersekongkol.
  - Di riset saya, penyerang utamanya **klinisi yang bertanya berulang**, ditambah rumah sakit pemegang kunci di Stage 1. Cara klinisi menyerang:
    - **Probe**: kueri yang sengaja dibuat untuk "mengetuk" satu varian.
    - **Padding**: menambah varian tambahan supaya kueri lolos batas minimal.
    - **Rekonstruksi LD ala Beacon**: varian yang berdekatan di DNA sering "ikut bersama" (linkage disequilibrium). Dari jawaban ya/tidak berulang, penyerang menebak varian lain.
- **Pertahanan.**
  - PRISM memakai persetujuan kohort dan review kueri (tidak boleh kueri satu varian atau satu gen), tetapi **tidak ada batas teknis jumlah kueri**.
  - Rencana saya [RENCANA], dan **setiap potongnya sudah terbit**:
    - **w_min**: kueri minimal punya w_min varian. Contoh: w_min = 5.
    - **τ_min**: ambang minimal. Contoh: dengan w_min = 5, τ harus > 1/5. Akibatnya, satu varian bersama (irisan = 1) tidak pernah cukup untuk "mirip".
      - Sebenarnya lebih rumit: τ_min hanya memblokir kecocokan dengan irisan ≤ 1. Group testing (irisan ≥ 2) dan padding positif tetap lolos.
    - **Cek biner**: server memeriksa, dengan angka acak, bahwa kueri hanya berisi 0/1.
      - Sebenarnya lebih rumit: angka acaknya harus dari panitia rumah sakit, bukan dari cloud.
    - **|q| dihitung ulang oleh server**, seperti Shimizu.
    - **Budget B**: batas jumlah kueri per klinisi.
    - **Noise flooding** dan **MPC dishonest-majority**.
- **Bukti.** PRISM tidak punya. Saya merencanakan F_SPQ dan sketsa bukti simulasi [RENCANA].
- **Kalimat kunci (diucapkan apa adanya):**
  - Sama domain (penyakit langka) dan sama alat kriptografi dengan PRISM. PRISM menyaring varian, saya mencari pasien.
  - Masalah saya adalah mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, jadi ancaman utamanya kebocoran dari jawaban yang berulang.
  - Kontribusi saya adalah model ancaman, bukti, dan evaluasi serangan–pertahanan untuk masalah itu, bukan primitif baru.
- **Catatan jujur.**
  - Stage 1 saya (satu kunci) lebih lemah dari PRISM terhadap pemegang kunci. Ini yang ditutup di Stage 2.
  - PRISM juga mencakup kohort affected/unaffected, bukan hanya keluarga.

### C.4. Yang tidak boleh saya klaim, yang beda (dua arah), dan yang saya pakai

**Tidak boleh saya klaim:**
- Rumus Z_i tanpa pembagian. Asalnya Shimizu Def. 1; juga Essex 2019 dan paten Brainlab.
- Merilis keputusan ambang, bukan skor (Shimizu; Salem 2019; Pratapa & Essex 2024).
- Server menghitung ulang |q| dan menolak kueri non-biner (Shimizu; EdalatNejad 2023).
- Threshold/multiparty BFV di OpenFHE untuk penyakit langka, dan satu cloud tanpa interaksi (PRISM).
- "Lebih cepat dari PRISM". Fungsi, data, dan mesinnya berbeda.
- Potongan Stage 2 dan perpindahan ke genom:
  - Decryption-to-shares (Mouchet 2021).
  - Query budget (Raisaro 2017; Salem 2019).
  - Jaccard privat pada SNP (Woods 2023).
  - "Pertama untuk SNP". Shimizu sudah menyebut SNP sebagai arah lanjut.

**Beda yang jujur, dua arah:**
- Arah yang menguntungkan saya: domainnya sama dengan PRISM (penyakit langka), tetapi tugasnya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit (kemiripan himpunan antar-pasien yang tidak berkerabat), bukan menyaring varian; dan penanya hanya mendapat bit.
- Arah yang merugikan saya: di Stage 1, rumah sakit pemegang kunci membuka Z_i dan belajar c_i, |q|, dan sebagian besar q.
  - Itu **lebih lemah dari PRISM** terhadap pemegang kunci.
  - Itu juga **lebih lemah dari Shimizu** untuk privasi kueri, karena di Shimizu penanya sendiri yang memegang kunci.
- Arah lain yang menguntungkan BFV:
  - Satu kotak per vektor, bukan 166 kotak.
  - Cek biner tanpa ribuan NIZK.
  - Kedua sisi bisa terenkripsi di cloud.
  - Tetapi semua ini **sudah terbit** (EdalatNejad 2023; SQUiD 2024). Jadi ini pembeda terhadap baseline, bukan kebaruan.
- Stage 2 dimaksudkan menutup celah pemegang kunci [RENCANA].

**Yang saya pakai dan kutip:**
- Shimizu:
  - Asal rumus.
  - Motivasi rilis ambang.
  - Serangan setelah kueri hit.
  - Algoritma 1 sebagai desain baseline HE aditif saya.
- PRISM:
  - Karya terdekat (domain + skema).
  - Pola DKG OpenFHE.
  - Biaya dekripsi Tabel 7 (kualitatif).
  - Pelajaran pelaporan: laporkan n, t, log2 q, waktu DKG, seed.

**Yang tidak saya kutip:**
- "3 GB".
- Alg. S1 sebagai "≤ 2ℓ untuk sembarang τ".
- Fig. 4 sebagai batas atas.
- "1024 core" sebagai pengukuran.
- PRISM sebagai "single-key".

### C.5. Tiga pelajaran dan tiga pertanyaan untuk Sensei

Tiga pelajaran:
1. Rumus intinya sudah ada sejak 2015. Kontribusi saya harus di **keamanan**: komposisi, bukti, dan kebocoran yang diukur. Itu masih target Stage 2, dan setiap potongnya saya kutip.
2. Kedua paper menjaga **masukan** dengan baik, tetapi lemah di sisi **jawaban**. Shimizu memakai dummy heuristik. PRISM memberi plaintext dan bergantung pada tata kelola. Di sisi jawaban inilah fokus saya.
3. Laporkan semuanya dan bandingkan secara adil. Kedua paper punya parameter yang hilang, pembanding timpang, atau angka yang tidak cocok.

Tiga pertanyaan:
- **Q1.** Stage 1 mengutip Shimizu untuk rumus dan lebih lemah terhadap pemegang kunci. Bolehkah Stage 1 diposisikan sebagai studi sistem/biaya, dengan rezim varian langka sebagai bagian yang diukur?
- **Q2.** Apakah baseline HE aditif saya sebaiknya mengikuti desain Shimizu (penanya memegang kunci), walaupun itu mengubah siapa yang dipercaya?
- **Q3.** Untuk Stage 2, seberapa formal argumen keamanannya: sketsa simulasi, atau bukti penuh?

---

## Bagian D — Naskah final per slide (bahasa bayi, siap diucapkan)

Aturan pakai: baca pelan, satu kalimat satu napas. Istilah dalam *miring* boleh diucapkan dalam bahasa Inggris.

### Slide 1 — Judul
- Selamat siang, Sensei.
- Hari ini saya membahas dua paper.
- Paper pertama: Shimizu dan kawan-kawan, 2015.
- Paper kedua: PRISM, dari Akkaya, Erdoğmuş, dan Akgün, 2025.
- Saya membaca keduanya secara penuh.
- Saya akan menyampaikan tiga hal: isinya, temuan saya, dan artinya untuk riset saya.
- Riset saya: mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, dengan data tetap terenkripsi.

### Slide 2 — Why these two papers
- PRISM paling dekat dengan domain saya.
- Sama-sama penyakit langka. Sama-sama BFV di OpenFHE, dengan kunci bersama.
- Bedanya ada di tugasnya.
- PRISM menyaring varian di dalam satu keluarga atau kohort affected/unaffected.
- Saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit.
- Shimizu paling dekat dengan teknik saya.
- Rumus ambang di paper itu sama persis dengan Z_i saya.
- Shimizu juga sudah merilis hasil ambang saja, menghitung ulang |q| di server, dan menolak kueri yang bukan 0/1.
- Jadi pertanyaan saya: apa yang sudah ada dan harus dikutip? Di mana celah untuk pekerjaan keamanan saya?

### Slide 3 — Shimizu: the problem
- Konteksnya: mencari molekul obat yang mirip.
- *User* punya molekul rahasia. *Server* punya basis data yang berharga.
- Dua-duanya tidak mau membuka rahasia.
- Pihak ketiga tepercaya ditolak, karena hanya aman bila tidak bersekongkol.
- Serangan pertama: *regression attack*.
- Kalau skor dikirim, kueri 0 lalu kueri satu-bit membuka seluruh rekam dalam ℓ + 1 kueri. Untuk 166 bit, itu 167 kueri.
- Serangan kedua: kueri tidak sah, misalnya angka sangat besar di satu posisi.
- Pertahanannya tiga: kirim hasil ambang saja, NIZK per bit, dan server menghitung |q| sendiri.

### Slide 4 — Shimizu: how the protocol works
- *User* membuat kunci dan mengunci kuerinya bit demi bit.
- Setiap bit disertai bukti NIZK bahwa isinya 0 atau 1.
- Jadi ada ℓ kotak dan ℓ bukti. Itu langkah ke-3 di gambar (pesan ke-1).
- *Server* memeriksa semua bukti.
- *Server* menghitung sendiri |q| yang terkunci, lalu menghitung TĪ untuk setiap molekul.
- *Server* menambah *dummy*, mengocok, lalu mengirim semuanya. Itu langkah ke-7 (pesan ke-2).
- *User* membuka semua kotak, menghitung yang ≥ 0, lalu mengurangi jumlah *dummy* yang ≥ 0.
- Hanya dua pesan, dan hanya HE aditif.
- Yang saya perhatikan: *user* tetap melihat nilai TĪ asli. Nilai itu hanya tersamar *dummy*.

### Slide 5 — Key point 1: Z_i adalah threshold Tversky index Shimizu
- Ini poin kunci pertama.
- Definition 1 Shimizu: TĪ = λ1 kali irisan, dikurangi λ2 kali |p|, dikurangi λ3 kali |q|.
- Untuk Jaccard dengan θ = a/b: λ1 = a + b, dan λ2 = λ3 = a.
- Itu sama persis dengan Z_i saya.
- Cek silang: θ = 0,8 memberi 9, 4, 4. Sama dengan paper.
- Contoh kecil: Jaccard 2 per 4 = 0,5. Z = 6 − 6 = 0. Keputusannya sama: cocok.
- Kesetaraan ini berlaku bila |q| ≥ 1.
- Jadi rumus ini bukan klaim saya. Saya mengutip Shimizu sebagai asalnya.

### Slide 6 — Shimizu: threat model, who sees what
- Hanya dua pihak.
- *Server* tidak melihat kueri.
- *User* melihat jumlah yang cocok.
- Tetapi *user* juga melihat nilai TĪ asli yang dicampur *dummy*. Itu sel merah di tabel.
- Penulis sendiri mengakui hal ini.
- Menurut saya, jumlah rekam juga terlihat.
- Yang tidak dibahas: kolusi, akun palsu, pola kueri, *server* curang, budget kueri, batas |q|, dan kueri 0/1 sah yang dipilih untuk menyerang.

### Slide 7 — Shimizu: main results
- Data: 1,29 juta molekul ChEMBL, θ = 0,8, dan 10 ribu *dummy*.
- Waktunya sekitar 3 menit per pihak: 167 detik di server, 172 detik di *user*.
- Komunikasinya 265 MB dari server, dan hanya 0,03 MB dari *user*.
- MPC generik butuh lebih dari satu jam untuk seribu molekul saja.
- Untuk data penuh, MPC generik tidak selesai dalam 24 jam.
- Kartu ungu adalah pendapat saya.
- Untuk tahun 2015, hasil ini kuat.
- Tetapi hanya satu core, tanpa jaringan, dan pembanding MPC-nya versi lama.

### Slide 8 — Key point 2: hit-query bound
- Ini poin kunci kedua.
- Dari jawaban ya/tidak saja, tidak ada serangan pasti.
- Tetapi setelah satu kueri "hit", rekam bisa dibuka dalam paling banyak 2ℓ kueri.
- Grafik ini saya hitung ulang dari rumus paper, bukan saya baca dari gambar.
- Peluang mendapat "hit" dengan menebak sangat kecil. Untuk θ = 0,7 dan sejuta tebakan, batasnya sekitar 1,2 kali 10 pangkat minus 12.
- Tetapi syaratnya: θ ≥ 0,7, datanya padat, dan penyerangnya menebak acak.
- Data saya sangat jarang, dan τ saya bisa kecil.
- Satu varian bersama mungkin sudah cukup untuk "hit".
- Ini belum saya ukur.

### Slide 9 — Shimizu: strengths and weaknesses
- Kelebihannya: rumus bilangan bulat yang umum, hanya HE aditif, dua pesan, skala jutaan rekam, dan sadar serangan.
- Keterbatasan yang diakui penulis: pembuatan *dummy*, model peluang yang kasar, dan pengacakan yang tidak diimplementasikan.
- Kelemahan menurut saya: privasi keluaran hanya heuristik.
- Theorem 1 bergantung pada asumsi yang tidak dibuktikan.
- Tidak ada definisi keamanan formal.
- Kurva 192-bit setara kira-kira 96-bit. Ini inferensi saya.

### Slide 10 — Shimizu: my own findings
- Ini temuan saya sendiri.
- Satu: vektor kosong. 0 dan 0 dihitung "mirip". Guard 1 saya menutup ini.
- Dua: angka "3 GB" tidak cocok dengan tabel. Seharusnya sekitar 2,7 TB. Saya tidak akan mengutipnya.
- Tiga: Algoritma S1 apa adanya hanya selalu benar bila b − a = 1.
- Simulasi kecil saya gagal pada sebagian rekam untuk τ lain.
- Tetapi ini bukan bukti keamanan, karena penyerang bisa memperbaiki algoritmanya.
- Empat: *dummy*-nya terlalu sedikit, jadi *user* melihat histogram basis data.
- Lima: penyerang di Gambar 4 kurang optimal. Jadi kurvanya batas bawah kebocoran.

### Slide 11 — PRISM: problem and encodings
- Sekarang PRISM.
- Data penyakit langka per institusi sedikit, dan dibatasi aturan privasi.
- PRISM memindahkan beban dari komunikasi ke komputasi di satu *cloud*.
- Tugasnya: menyaring varian menurut pola pewarisan, yaitu resesif, dominan, dan de novo.
- Genotipe ditulis dua digit: 00, 01, 10.
- MUL-IN: banyak perkalian, depth 12. Hasilnya jumlah varian yang lolos.
- Rumus di kartu adalah versi resesif/dominan. De novo berbeda.
- ADD-IN: banyak penjumlahan, depth 2. Hasilnya vektor 0 atau angka acak.
- ADD-IN hingga 17 kali dan hingga 22 kali lebih cepat.
- Tetapi hasilnya 201 sampai 805 MB, bukan 10,5 MB.

### Slide 12 — PRISM: how the protocol works
- Panitia membuat kunci bersama.
- Rumah sakit mengunci data dan mengunggah ke satu *cloud*.
- Peneliti mengirim kueri yang sudah disetujui panitia.
- *Cloud* menyaring setiap varian.
- Hasil dibuka bersama, lalu peneliti menerima plaintext.
- Lalu daftar disaring dengan ClinVar.
- Dua catatan saya.
- Pertama, de novo tidak punya vektor kueri.
- Kedua, langkah dekripsi ditulis dua cara di paper. Ini mengubah siapa yang bisa menolak.

### Slide 13 — PRISM: threat model
- *Cloud* diasumsikan *honest-but-curious*: patuh, tetapi mengintip.
- Paling banyak t − 1 anggota panitia bersekongkol.
- Peneliti menerima plaintext.
- Pertahanan terhadap peneliti hanya tata kelola: kohort disetujui, review kueri, dan saringan ClinVar.
- *Membership inference* di luar cakupan.
- Yang tidak dibahas: *cloud* bersekongkol dengan peneliti, *cloud* curang, kueri berulang, dan IND-CPA^D dengan *noise flooding*.

### Slide 14 — PRISM: main results
- Angka ini dari teks dan tabel paper.
- ADD-IN 15 detik, MUL-IN 254 detik.
- Untuk de novo (6,4 juta varian, 16 sampel): 1,5 detik lawan 33 detik.
- Dekripsi ADD-IN naik dari 508 ke 979 milidetik, dari 2 ke 8 anggota.
- MUL-IN tetap 214–224 milidetik.
- Data nyata: dua trio, sekitar 1,8 menit, dan gen TMCO1 ditemukan.
- Mesinnya 360 vCPU, dan hanya waktu server yang diukur.

### Slide 15 — Key point 3: PRISM vs 2PC
- Ini poin kunci ketiga.
- Angka di grafik ini saya baca sendiri dari gambar paper, jadi semuanya kira-kira.
- Sampai 128 sampel, ADD-IN lebih cepat.
- Pada 256 sampel, 2PC sudah lebih cepat.
- Pembandingnya timpang.
- PRISM memakai satu mesin 360 vCPU tanpa jaringan.
- 2PC memakai dua server 44 vCPU lewat internet jarak jauh.
- Angka "1024 core" tidak punya data. Saya anggap proyeksi.

### Slide 16 — PRISM: strengths and weaknesses
- Kelebihannya: hasil eksak, satu *cloud*, kunci dibagi, data pasien nyata, dan kode terbuka.
- Keterbatasan yang diakui penulis: hasil ADD-IN besar, dan 2PC lebih baik di skala besar.
- Kelemahan menurut saya: peneliti menerima plaintext, dan tidak ada bukti keamanan.
- Parameternya juga tidak lengkap.
- "Langka" di sini berarti frekuensi kurang dari 5 persen.

### Slide 17 — PRISM: my own findings
- Satu: model kunci ditulis dua cara. Kode publiknya N-of-N. Saya menulisnya netral.
- Dua: saringan ClinVar butuh identitas varian, padahal ADD-IN diklaim tidak menautkan lokasi. Dua klaim ini bertabrakan.
- Tiga: ada dua alur dekripsi.
- Empat: "jauh lebih datar" hanya benar dalam selisih absolut.
- Lima: ada beberapa salah ketik kecil di algoritma dan tabel.

### Slide 18 — Key point 4: side by side
- Ini poin kunci keempat: perbandingan tiga kolom.
- PRISM dan riset saya sama-sama penyakit langka. Shimizu tentang molekul obat.
- Data: molekul padat, varian keluarga atau kohort, dan varian langka per pasien yang sangat jarang.
- Tugas saya: mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit.
- Keluaran: jumlah, plaintext, dan hanya bit.
- Mode B saya membuka indeks pasien yang cocok.
- Baris merah penting: di Stage 1, satu rumah sakit memegang kunci dan melihat Z_i.
- Itu lebih lemah dari PRISM terhadap pemegang kunci.
- Depth 1 hanya untuk menghitung Z_i. Parameter penuh Stage 2 belum diverifikasi.
- Bukti dan analisis kebocoran saya masih rencana.

### Slide 19 — PRISM vs my research: same tools, different security problem
- Slide ini hanya PRISM lawan riset saya.
- Kami sama-sama penyakit langka.
- PRISM menyaring setiap lokus. Saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit.
- Di PRISM, peneliti menganalisis keluarga atau kohortnya sendiri.
- Di riset saya, klinisi bertanya tentang pasien penyakit langka di rumah sakit lain.
- PRISM memberi plaintext. Saya hanya 1 bit.
- Di PRISM, peneliti tidak dimodelkan sebagai penyerang.
- Di riset saya, penyerang utamanya klinisi yang bertanya berulang, dan rumah sakit pemegang kunci.
- PRISM punya review kueri, tetapi tidak ada batas teknis jumlah kueri.
- Rencana saya: kebijakan kueri, *noise flooding*, dan MPC *dishonest-majority*. Setiap potongnya sudah terbit.
- Kalimat kunci: sama domain, yaitu penyakit langka, dan sama alat dengan PRISM.
- PRISM menyaring varian, saya mencari pasien.
- Masalah saya adalah mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, jadi ancaman utamanya kebocoran dari jawaban berulang.
- Kontribusi saya adalah model ancaman, bukti, dan evaluasi serangan–pertahanan, bukan primitif baru.
- Catatan jujur: Stage 1 saya lebih lemah dari PRISM terhadap pemegang kunci. Itu yang ditutup di Stage 2.

### Slide 20 — What this means for my research
- Kolom merah: yang tidak boleh saya klaim.
- Rumus Z_i, rilis ambang, hitung ulang |q|, BFV *threshold* untuk penyakit langka, dan "lebih cepat dari PRISM".
- Juga potongan Stage 2, dan "pertama untuk SNP".
- Kolom kuning: perbedaan jujur, dua arah.
- Domain saya sama dengan PRISM, yaitu penyakit langka. Tugas saya beda: mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, bukan menyaring varian.
- Stage 1 saya lebih lemah dari PRISM dan dari Shimizu dalam hal kunci dan privasi kueri.
- BFV punya keunggulan teknis, tetapi itu sudah terbit, jadi bukan kebaruan.
- Kolom hijau: yang saya pakai dan kutip, dan yang tidak saya kutip.

### Slide 21 — Three lessons and questions
- Pelajaran satu: rumusnya sudah ada sejak 2015. Kontribusi saya harus di keamanan. Itu masih target Stage 2.
- Pelajaran dua: kedua paper lemah di sisi jawaban. Di situ fokus saya.
- Pelajaran tiga: laporkan semua parameter, dan bandingkan secara adil.
- Lalu tiga pertanyaan untuk Sensei.
- Q1: bolehkah Stage 1 diposisikan sebagai studi sistem dan biaya?
- Q2: apakah baseline HE aditif saya sebaiknya mengikuti desain Shimizu?
- Q3: untuk Stage 2, cukup sketsa simulasi, atau perlu bukti penuh?
- Terima kasih, Sensei.

### Slide 22 — References
- Ini daftar rujukan.
- Semua DOI sudah saya cek di Crossref.

---

## Bagian E — Kamus istilah dan pertanyaan Sensei

### E1. Kamus (1 baris per istilah)

- **2PC**: dua server menghitung bersama dari potongan data acak. Contoh: 7 = 10 + (−3).
- **ADD-IN**: cara PRISM dengan banyak penjumlahan (depth 2). Hasilnya 0 = lolos, acak = gagal.
- **Affected / unaffected**: orang yang sakit / tidak sakit dalam kohort.
- **BFV**: gembok kisi yang bisa menjumlah dan mengali bilangan bulat. Banyak angka muat dalam satu kotak.
- **Budget B**: batas jumlah kueri per klinisi.
- **Ciphertext / plaintext**: isi terkunci / isi asli.
- **ClinVar**: basis data publik varian dan hubungannya dengan penyakit.
- **De novo / resesif / dominan**: varian baru di anak / perlu dua salinan / cukup satu salinan.
- **Depth**: jumlah perkalian berurutan. Contoh: (a×b)×(c×d) = depth 2.
- **DKG**: panitia membuat satu gembok bersama. Kunci dipecah, dan tidak ada yang memegang kunci utuh.
- **Dishonest-majority MPC**: tetap aman walaupun mayoritas pihak (2 dari 3) bersekongkol.
- **Dummy**: nilai palsu yang dicampur dengan nilai asli untuk menyamarkan.
- **Enc2Share**: kotak terkunci langsung diubah menjadi potongan rahasia untuk setiap rumah sakit (Mouchet 2021).
- **F_SPQ (fungsi ideal)**: "sahabat jujur" khayalan yang hanya mengumumkan bit jawaban. Ini patokan untuk bukti.
- **Fingerprint MACCS**: 166 pertanyaan ya/tidak tentang sebuah molekul.
- **Group testing**: menguji banyak varian sekaligus dalam satu kueri, lalu mempersempit.
- **Guard 1**: |q| ≥ 1 dan |x_i| ≥ 1, supaya 0/0 tidak dihitung "mirip".
- **Guard 2**: Z_i tidak boleh memutar melewati batas t, seperti odometer.
- **HE (homomorphic encryption)**: kotak terkunci yang isinya bisa diolah tanpa dibuka.
- **HE aditif**: HE yang hanya bisa menjumlah (dan mengali dengan angka biasa).
- **Honest-but-curious (semi-honest)**: patuh pada aturan, tetapi mengintip.
- **Hit (kueri hit)**: kueri yang jawabannya "mirip".
- **IND-CPA^D**: keamanan ketika penyerang juga melihat hasil dekripsi sah. BFV bisa bocor tanpa noise flooding.
- **Jaccard**: irisan dibagi gabungan. Contoh: 2/4 = 0,5.
- **LD (linkage disequilibrium)**: varian yang berdekatan sering ikut bersama, sehingga yang satu memberi petunjuk tentang yang lain.
- **Lifted ElGamal**: gembok HE aditif. Membuka butuh menebak pangkat, jadi rentang angkanya harus kecil.
- **Malicious**: pihak yang boleh curang.
- **Membership inference**: menebak apakah orang X ada di dalam data.
- **Mode A / Mode B**: 1 bit per kueri / 1 bit per kandidat (membuka indeks i).
- **MPC**: beberapa pihak menghitung bersama tanpa saling membuka data.
- **MUL-IN**: cara PRISM dengan banyak perkalian (depth 12). Hasilnya jumlah varian lolos.
- **N-of-N / t-of-n**: semua anggota harus ikut membuka / cukup t dari n anggota.
- **NIZK**: bukti "isi kotak 0 atau 1" tanpa membuka isinya.
- **Noise flooding**: menambah derau besar ke dekripsi parsial supaya remah derau tidak membocorkan kunci.
- **OpenFHE**: pustaka perangkat lunak terbuka untuk HE.
- **Padding**: menambah varian di kueri supaya lolos batas minimal.
- **Probe**: kueri yang dibuat untuk mengetuk satu varian tertentu.
- **Regression attack**: kueri berulang dengan skor penuh membuka rekam bit demi bit.
- **Secret sharing**: rahasia dipecah menjadi potongan acak yang jumlahnya sama dengan rahasia. Contoh: 7 = 100 − 50 − 43.
- **SIMD**: satu kotak berisi banyak laci angka yang dihitung bersamaan.
- **Simulation proof**: bukti bahwa protokol nyata tidak bocor lebih dari dunia ideal.
- **Stage 1 / Stage 2**: satu rumah sakit memegang kunci / tiga rumah sakit berbagi kunci (rencana).
- **Sybil**: satu penyerang memakai banyak akun.
- **Threshold θ atau τ**: ambang kemiripan. Jawabannya hanya ya/tidak.
- **TĪ / Z_i**: rumus ambang tanpa pembagian. ≥ 0 berarti mirip.
- **Tversky index**: Jaccard dengan dua tombol pengatur α dan β.
- **τ_min / w_min**: ambang minimal / jumlah varian minimal di kueri.

### E2. Delapan pertanyaan Sensei, dijawab dengan bahasa bayi

**1. "Z_i Anda sama dengan rumus Shimizu. Lalu apa kontribusi Anda?"**
- Benar, Sensei. Rumus itu milik Shimizu, dan saya mengutipnya.
- Potongan lain juga sudah terbit: cek biner dan hitung ulang |q| (EdalatNejad 2023), serta Enc2Share (Mouchet 2021).
- Yang saya kerjakan adalah susunan dan pengujiannya untuk mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit: tidak ada pihak yang melihat Z_i (Stage 2), ada fungsi ideal dan sketsa bukti, dan kebocoran 1 bit diukur pada varian langka REAL.
- Semua itu masih rencana. Belum terbukti baru.

**2. "Shimizu sudah aman terhadap regression attack. Kenapa analisis lagi?"**
- Analisis Shimizu mengandaikan θ ≥ 0,7, data padat 166 bit, dan penyerang yang menebak acak.
- Data saya sangat jarang dan τ-nya bisa kecil. Jadi kueri "hit" bisa mudah didapat.
- Algoritma S1 apa adanya juga hanya selalu benar bila b − a = 1.
- Kebijakan saya pun terbatas: τ_min tidak menahan group testing atau padding positif.
- Jadi rezim ini harus diukur, dan itu belum saya lakukan.

**3. "Kenapa tidak pakai HE aditif seperti Shimizu?"**
- HE aditif akan menjadi baseline saya. Hasilnya saya sajikan sebagai trade-off.
- Keunggulan Shimizu: penanya memegang kunci, jadi rumah sakit tidak melihat kueri, tanpa asumsi tidak bersekongkol.
- Keunggulan BFV: satu kotak per vektor, cek biner tanpa NIZK per lokus, dan bisa ditaruh di cloud dengan kedua sisi terkunci.
- Tetapi keunggulan BFV itu sudah terbit, jadi itu pembeda, bukan kebaruan.
- Angka saya belum ada.

**4. "Bagaimana Anda menyembunyikan Z_i dari pemegang kunci?"**
- Di Stage 1 tidak bisa, Sensei.
- Rumah sakit pemegang kunci melihat Z_i, lalu bisa menghitung c_i, |q|, dan sebagian besar q.
- Itu keterbatasan utama yang saya tulis terang-terangan.
- Di Stage 2, kunci dibagi ke tiga rumah sakit. Z_i diubah menjadi potongan acak dengan noise flooding, lalu dibandingkan dengan MPC.
- Jadi tidak ada yang membuka Z_i. Shimizu memakai dummy, yang hanya heuristik.

**5. "Apa bedanya dengan PRISM? Sama-sama BFV OpenFHE untuk penyakit langka."** (slide 19)
- Kami sama-sama penyakit langka.
- PRISM menyaring setiap lokus di dalam satu keluarga atau kohort affected/unaffected, dengan uji "= 0".
- Saya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit, dengan ambang Jaccard dan uji tanda.
- Penyerang yang saya pikirkan juga berbeda: klinisi yang bertanya berulang.
- Saya tidak mengklaim "pertama memakai BFV threshold untuk penyakit langka". PRISM sudah melakukannya.

**6. "Apakah Anda lebih cepat dari PRISM?"**
- Tidak saya bandingkan langsung.
- Fungsi, data, dan mesinnya berbeda. PRISM memakai 360 vCPU.
- Yang bisa saya kutip hanya biaya dekripsi bersama di Tabel 7, secara kualitatif.

**7. "Kenapa tata kelola PRISM tidak cukup?"**
- Tata kelola mengatur siapa boleh bertanya dan kueri apa yang disetujui.
- Tetapi tata kelola tidak membatasi apa yang dipelajari dari jawaban sah yang berulang.
- PRISM sendiri menaruh membership inference di luar cakupan.

**8. "Apakah t-of-n PRISM benar-benar diimplementasikan?"**
- Paper menyebut t-of-n.
- Kode publiknya (commit f67470a) memakai kunci aditif N-of-N, jadi semua anggota harus ikut membuka.
- Saya menulisnya netral. Saya tidak menyebut PRISM "salah" atau "single-key".
