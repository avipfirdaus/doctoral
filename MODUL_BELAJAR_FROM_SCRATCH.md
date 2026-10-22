# BUKU PANDUAN BELAJAR DARI NOL (ZERO-TO-HERO GUIDE)
## Memahami Topik Disertasi: *"Privacy-Preserving Similar-Patient Search on Genomic Data"*
*(Dirancang khusus untuk pembaca dengan dasar Kriptografi Klasik seperti AES & RSA yang baru pertama kali masuk ke bidang Genomik, FHE, dan MPC)*

---

## PETA KONSEP BESAR (BIG PICTURE DALAM 1 MENIT)

Bayangkan Anda sedang membangun **"Mesin Pencari Pasien Kembar Genetik Rahasia"** antar-rumah sakit:
1. **Masalahnya:** Dokter di RS A punya pasien penyakit langka. Dokter ingin bertanya ke RS B: *"Apakah di RS B ada pasien yang mutasi DNA-nya mirip minimal 50% dengan pasien saya?"* Tapi hukum melarang RS A dan RS B memperlihatkan data DNA pasien.
2. **Kenapa AES/RSA biasa tidak cukup?** Karena AES harus didekripsi dulu baru bisa dihitung kemiripannya. Jika didekripsi di server cloud, data DNA bocor ke pemilik server cloud.
3. **Solusi Bertahap PhD Anda (3 Tahun):**
   - **Tahun 1 (C1 & J1 Q1):** Menghitung kemiripan DNA dalam keadaan terenkripsi menggunakan **FHE (BFV/BGV)** dengan trik **Kali Silang (*Cross-Multiplication*)** agar tidak perlu operasi pembagian, lalu menggunakan **MPC** agar jawaban yang keluar **hanya 1 bit (`1` = Mirip, `0` = Tidak)** sehingga pencuri data tidak bisa menebak sisa DNA pasien.
   - **Tahun 2 (C2 & J2 Q1):** Mempercepat pencarian untuk 100.000 pasien menggunakan **Laci Indeks Rahasia (*Oblivious LSH*)** dan menggabungkan banyak rumah sakit menggunakan **Kunci Bersama (*Multiparty FHE*)**.
   - **Tahun 3 (Opsional J3 Q1):** Mencegah dokter curang yang memasukkan angka palsu menggunakan **Bukti Tanpa Membuka Rahasia (*Zero-Knowledge Proof* / ZKP)**.

---

## MODUL 1: Memahami Data Genomik dari Nol (DNA $\to$ SNP $\to$ VCF $\to$ Vektor Biner)

Anda **tidak perlu** menjadi ahli biologi. Di mata ilmu komputer dan kriptografi, data genomik hanyalah **barisan angka `0` dan `1`**. Begini asal-usulnya secara urut:

### 1.1 Apa itu DNA dan Sekuens Genom?
- Tubuh manusia memiliki buku instruksi genetik (DNA) yang terdiri dari **3 miliar huruf** yang disusun dari 4 alfabet kimia: **`A`, `C`, `G`, `T`**.
- Fakta mengejutkan: **99,9% dari 3 miliar huruf tersebut SAMA PERSIS** pada semua manusia di bumi!

### 1.2 Apa itu SNP (*Single Nucleotide Polymorphism*)?
- Karena 99,9% hurufnya sama, ilmuwan medis hanya peduli pada **0,1% lokasi titik huruf yang berbeda** antar-manusia.
- Titik lokasi di mana satu huruf DNA bisa berbeda antar-orang disebut **SNP** (dibaca: *snip*).
- Contoh di posisi ke-1000 pada Kromosom 22:
  - Mayoritas manusia normal punya huruf **`C`** (disebut *Reference Allele*).
  - Sebagian kecil orang mengalami mutasi menjadi huruf **`T`** (disebut *Variant / Alternate Allele*).

### 1.3 Apa itu File VCF (*Variant Call Format*) & Bagaimana Mengubahnya Jadi Vektor `0` dan `1`?
- Ketika pasien melakukan tes DNA di rumah sakit, mesin *sequencing* menghasilkan file teks bernama **VCF**.
- File VCF hanya mencatat posisi SNP mana saja yang mengalami mutasi:
  - Jika pada titik SNP ke-$j$ pasien **tidak mengalami mutasi** (normal) $\to$ kita beri nilai **`0`**.
  - Jika pada titik SNP ke-$j$ pasien **mengalami mutasi** (membawa varian penyakit) $\to$ kita beri nilai **`1`**.
- **Kesimpulan Modul 1:**
  Di dalam program komputer Anda, 1 orang pasien direpresentasikan sebagai **vektor biner sepanjang $L$ titik SNP**.
  Contoh untuk $L = 5$ titik SNP:
  - **Pasien Kueri Dokter ($\mathbf{q}$):** `[1, 0, 1, 1, 0]` *(artinya pasien ini punya mutasi di titik ke-1, ke-3, dan ke-4).*
  - **Pasien di Database RS ($\mathbf{x}$):** `[1, 1, 1, 0, 0]` *(artinya pasien ini punya mutasi di titik ke-1, ke-2, dan ke-3).*

---

## MODUL 2: Bagaimana Mengukur Kemiripan Dua Pasien? (Indeks Jaccard)

Sekarang kita punya dua vektor biner:
- Pasien Kueri $\mathbf{q} = [1, 0, 1, 1, 0]$
- Pasien Database $\mathbf{x} = [1, 1, 1, 0, 0]$

Bagaimana cara komputer menentukan apakah kedua pasien ini "mirip"?

### 2.1 Mengapa Tidak Memakai Pencocokan Biasa (Hamming Distance)?
- Dalam genomik penyakit langka, mutasi (`1`) itu sangat jarang. Dari $1.000$ titik SNP, seorang pasien mungkin hanya punya $10$ titik yang bernilai `1`, sedangkan $990$ titik lainnya bernilai `0` (normal).
- Jika kita menghitung semua titik yang sama (termasuk `0` ketemu `0`), maka dua orang dengan penyakit yang **sama sekali berbeda** akan terlihat **98% mirip** hanya karena sama-sama punya angka `0` di 980 tempat!

### 2.2 Solusi Standar Medis: *Jaccard Similarity*
Oleh karena itu, bioinformatika menggunakan **Indeks Kemiripan Jaccard** $J(\mathbf{q}, \mathbf{x})$, yang **hanya membandingkan posisi yang bernilai `1` (mutasi aktif)**:

$$J(\mathbf{q}, \mathbf{x}) = \frac{|\mathbf{q} \cap \mathbf{x}|}{|\mathbf{q} \cup \mathbf{x}|} = \frac{\text{Jumlah titik di mana KEDUANYA bernilai } 1 \text{ (Irisan)}}{\text{Jumlah titik di mana MINIMAL SALAH SATU bernilai } 1 \text{ (Gabungan)}}$$

**Contoh Hitung Tangan dengan Angka Kecil:**
Mari kita hitung untuk $\mathbf{q} = [1, 0, 1, 1, 0]$ dan $\mathbf{x} = [1, 1, 1, 0, 0]$:
1. **Hitung Irisan $|\mathbf{q} \cap \mathbf{x}|$ (titik yang sama-sama `1`):**
   Caranya sangat mudah di matematika: **kalikan elemen seletak lalu jumlahkan (*Inner Product* / *Dot Product*)**:
   $$\langle \mathbf{q}, \mathbf{x} \rangle = (1\times 1) + (0\times 1) + (1\times 1) + (1\times 0) + (0\times 0) = 1 + 0 + 1 + 0 + 0 = \mathbf{2}$$
   *(Benar! Mereka sama-sama bernilai `1` di posisi ke-1 dan ke-3).*
2. **Hitung Total Mutasi Masing-Masing (Norma / Bobot Hamming):**
   - Jumlah angka `1` pada $\mathbf{q}$: $|\mathbf{q}| = 1 + 0 + 1 + 1 + 0 = \mathbf{3}$.
   - Jumlah angka `1` pada $\mathbf{x}$: $|\mathbf{x}| = 1 + 1 + 1 + 0 + 0 = \mathbf{3}$.
3. **Hitung Gabungan $|\mathbf{q} \cup \mathbf{x}|$:**
   Rumus himpunan dasar SMP:
   $$|\mathbf{q} \cup \mathbf{x}| = |\mathbf{q}| + |\mathbf{x}| - \langle \mathbf{q}, \mathbf{x} \rangle = 3 + 3 - 2 = \mathbf{4}$$
4. **Hitung Skor Jaccard:**
   $$J(\mathbf{q}, \mathbf{x}) = \frac{\text{Irisan}}{\text{Gabungan}} = \frac{2}{4} = \mathbf{0.5} \quad (50\%)$$

Jika dokter menetapkan ambang batas kemiripan $\tau = \frac{1}{2}$ (50%), maka karena $0.5 \ge 0.5$, Pasien $\mathbf{x}$ dinyatakan **MIRIP (Match = `1`)**!

---

## MODUL 3: Dari AES & RSA Menuju *Fully Homomorphic Encryption* (FHE)

Anda sudah memahami **AES** dan **RSA**. Sekarang mari kita hubungkan pengetahuan Anda ke **FHE (BFV/BGV)**.

### 3.1 Mengapa AES Tidak Bisa Dipakai?
- Pada **AES**, jika angka `3` dienkripsi menjadi `0x8F2A` dan angka `5` menjadi `0x19C4`, Anda **tidak bisa** menjumlahkan `0x8F2A + 0x19C4` untuk mendapatkan enkripsi dari `8`.
- AES mengacak bit secara total (*confusion & diffusion*). Untuk menghitung kemiripan Jaccard dengan AES, server cloud harus mendekripsi data dulu $\to$ **Privasi Bocor!**

### 3.2 Jembatan dari RSA (Yang Sudah Anda Kenal) ke Homomorphic Encryption
Ingat rumus enkripsi **RSA**: untuk pesan $m$, *ciphertext*-nya adalah $E(m) = m^e \bmod N$.
Apa yang terjadi jika server mengalikan dua *ciphertext* RSA tanpa tahu kunci rahasianya?
$$E(m_1) \times E(m_2) = (m_1^e \times m_2^e) \bmod N = (m_1 \times m_2)^e \bmod N = E(m_1 \times m_2)$$
Lihat! Ketika didekripsi oleh pemilik kunci, hasilnya adalah $m_1 \times m_2$!
- Sifat di mana kita bisa melakukan operasi matematika langsung di atas *ciphertext* disebut **Homomorphic Encryption**.
- Sayangnya, RSA hanya bisa **perkalian** (tidak bisa penjumlahan, dan tidak aman karena sifatnya deterministik).

### 3.3 Apa Itu FHE (*Fully Homomorphic Encryption*: Skema BFV, BGV, dan CKKS)?
Pada tahun 2009–2014, para kriptografer menemukan FHE berbasis **Kisi Polinomial (*Lattice / Ring-LWE*)** yang mendukung **PENJUMLAHAN sekaligus PERKALIAN** di atas data terenkripsi:
- **Penjumlahan Homomorfik (`EvalAdd`):** $\llbracket a \rrbracket + \llbracket b \rrbracket = \llbracket a + b \rrbracket$
- **Perkalian Homomorfik (`EvalMult`):** $\llbracket a \rrbracket \times \llbracket b \rrbracket = \llbracket a \times b \rrbracket$

Ada 2 keluarga besar FHE yang sering muncul di paper Anda:
1. **BFV & BGV (*Exact Integer FHE*):**
   - Bekerja khusus untuk **bilangan bulat eksak** (seperti `0`, `1`, `2`, `-5` modulo bilangan prima $t$).
   - Hasil dekripsinya **100% tepat tanpa koma meleset sedikit pun**.
2. **CKKS (*Approximate Floating-Point FHE*):**
   - Bekerja untuk bilangan desimal/pecahan, tetapi hasilnya **tidak eksak** (selalu ada galat/*noise* di belakang koma, misalnya `0.5000` bisa berubah menjadi `0.4982`). Untuk mutasi penyakit langka, galat ini berbahaya!

### 3.4 Apa Itu "SIMD Batching" dan "Multiplicative Depth" di FHE?
Dua istilah ini selalu muncul di paper FHE:
1. **SIMD Batching (1 Amplop Isi 8.192 Angka):**
   - Di BFV/BGV, satu *ciphertext* bukanlah satu angka, melainkan sebuah polinomial derajat $n = 8.192$.
   - Artinya, kita bisa memasukkan **8.192 titik SNP** milik satu pasien ke dalam **1 *ciphertext* tunggal**!
   - Saat kita mengalikan *ciphertext* dokter $\llbracket \mathbf{q} \rrbracket$ dengan *ciphertext* pasien $\llbracket \mathbf{x} \rrbracket$, ke-8.192 titik SNP dikalikan serentak dalam **1 kali operasi (< 5 milidetik)**!
2. **Multiplicative Depth (Kedalaman Perkalian & Noise):**
   - Agar aman, setiap *ciphertext* FHE diberi sedikit "derau acak" (*noise*).
   - Setiap kali Anda menjumlahkan dua *ciphertext*, *noise*-nya hanya bertambah sedikit.
   - **TAPI setiap kali Anda mengalikan dua *ciphertext* (`EvalMult`), *noise*-nya membengkak secara eksponensial!**
   - Jika Anda melakukan terlalu banyak perkalian beruntun (misalnya $(a \times b) \times c \times d \dots$, disebut *Multiplicative Depth* tinggi), *noise*-nya akan meluap dan merusak data! Untuk membersihkan *noise* tersebut diperlukan proses bernama **Bootstrapping** yang sangat lambat (memakan waktu detik hingga menit).
   - **Prinsip Emas FHE:** Semakin kecil *Multiplicative Depth* protokol Anda (ideal: **Depth = 1**), semakin cepat dan ringan sistem Anda!

---

## MODUL 4: Memahami GAP 1 & Solusi Pertama Anda (Cross-Multiplication di BFV/BGV)

Sekarang Anda langsung paham mengapa terjadi **GAP 1** di literatur:
- Kita ingin menghitung Jaccard Similarity:
  $$J(\mathbf{q}, \mathbf{x}) = \frac{|\mathbf{q} \cap \mathbf{x}|}{|\mathbf{q} \cup \mathbf{x}|} \ge \tau$$
- Skema **BFV/BGV** hanya punya tombol tambah (`+`), kurang (`-`), dan kali (`×`) atas bilangan bulat. **TIDAK ADA operasi pembagian (`÷`) di dalam BFV/BGV!**
- Para peneliti terdahulu akhirnya menyerah:
  - Ada yang mengirimkan angka pembilang $|\mathbf{q} \cap \mathbf{x}|$ dan penyebut $|\mathbf{q} \cup \mathbf{x}|$ ke dokter agar dibagi sendiri $\to$ **Bocor!**
  - Ada yang pindah ke CKKS dan mengaproksimasi pembagian dengan deret polinomial pangkat 15 $\to$ **Lambat (Depth tinggi) dan tidak akurat!**

### Solusi Cerdas Anda (Paper C1 — Tahun 1): *Division-Free Cross-Multiplication*
Misalkan ambang batas kemiripan yang dicari dokter adalah pecahan rasional $\tau = \frac{\tau_{\text{num}}}{\tau_{\text{den}}}$ (contoh: $\tau = 50\% = \frac{1}{2}$, berarti $\tau_{\text{num}} = 1$ dan $\tau_{\text{den}} = 2$).
Kita tulis ulang pertidaksamaan Jaccard menggunakan kali silang SMP:
$$\frac{|\mathbf{q} \cap \mathbf{x}_i|}{|\mathbf{q} \cup \mathbf{x}_i|} \ge \frac{\tau_{\text{num}}}{\tau_{\text{den}}} \iff \tau_{\text{den}} \cdot |\mathbf{q} \cap \mathbf{x}_i| - \tau_{\text{num}} \cdot |\mathbf{q} \cup \mathbf{x}_i| \ge 0$$

Substitusikan $|\mathbf{q} \cap \mathbf{x}_i| = \langle \mathbf{q}, \mathbf{x}_i \rangle$ dan $|\mathbf{q} \cup \mathbf{x}_i| = |\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle$:
$$Z_i = (\tau_{\text{den}} + \tau_{\text{num}})\langle \mathbf{q}, \mathbf{x}_i \rangle - \tau_{\text{num}}|\mathbf{q}| - \tau_{\text{num}}|\mathbf{x}_i| \ge 0$$

**Mengapa rumus $Z_i$ ini menjadi terobosan untuk C1?**
1. **Nol Pembagian:** Tidak ada operasi pembagian sama sekali! Semua bilangan bulat eksak.
2. **Multiplicative Depth = 1:** Hanya ada **satu kali perkalian** antara kueri $\mathbf{q}$ dan data pasien $\mathbf{x}_i$ (saat menghitung $\langle \mathbf{q}, \mathbf{x}_i \rangle$). Tidak butuh *bootstrapping*!
3. **100% Akurat:** Jika $Z_i \ge 0$, pasti $J(\mathbf{q}, \mathbf{x}_i) \ge \tau$. Jika $Z_i < 0$, pasti $J(\mathbf{q}, \mathbf{x}_i) < \tau$.

---

## MODUL 5: Memahami GAP 2, Serangan Biologis *Linkage Disequilibrium* (LD), & Solusi MPC 1-Bit Anda (Jurnal J1 Q1)

Mungkin Anda bertanya: *"Kalau server cloud sudah berhasil menghitung $\llbracket Z_i \rrbracket$ dengan FHE, kenapa tidak langsung dikirim saja $\llbracket Z_i \rrbracket$ itu ke dokter untuk didekripsi?"*

Di sinilah letak **GAP 2** dan inti dari **Jurnal Q1 Pertama Anda (J1)**:

### 5.1 Bahaya Jika Dokter Melihat Angka $Z_i$ (Atau Skor Kemiripan)
Misalkan $\tau = \frac{1}{2}$ ($\tau_{\text{num}}=1, \tau_{\text{den}}=2$), sehingga rumus kita adalah $Z_i = 3\langle \mathbf{q}, \mathbf{x}_i \rangle - |\mathbf{q}| - |\mathbf{x}_i|$.
- Jika dokter mendekripsi $\llbracket Z_i \rrbracket$ dan mendapatkan angka bulat **$Z_i = -12$**, dokter tahu persis seberapa jauh kuerinya dari pasien tersebut.
- **Serangan Perturbasi 2 Kueri:**
  - Kueri 1: Dokter mengirim $\mathbf{q}^{(0)}$, mendapat $Z^{(0)} = -12$.
  - Kueri 2: Dokter mengubah **satu titik SNP saja** pada lokasi sensitif ke-$j^*$ (misal gen kanker payudara BRCA1) dari `0` menjadi `1`.
  - Jika pada Kueri 2 nilai $Z^{(1)}$ naik menjadi $-10$ (bertambah $+2$), dokter **langsung tahu 100% bahwa pasien di rumah sakit tersebut positif mengidap mutasi kanker pada titik $j^*$!**

### 5.2 Apa Itu *Linkage Disequilibrium* (LD) & Serangan Beacon?
- Di biologi genetika manusia, titik-titik SNP yang berdekatan di kromosom **diwariskan secara bergandengan (*Linkage Disequilibrium* / LD)**.
- Analogi sederhana: Bayangkan di suatu populasi, **95% orang yang punya mutasi di Titik #1 pasti juga punya mutasi di Titik #2 dan Titik #3**. Tabel korelasi ini (disebut matriks LD) bersifat publik dan bisa diunduh siapa saja dari internet (1000 Genomes Project).
- Jadi, walaupun rumah sakit menyembunyikan Titik #1, jika sistem membocorkan skor kemiripan pada titik-titik di sekitarnya, penyerang dapat menggunakan rumus optimasi matematika (*Saleem et al., Bioinformatics 2025*) untuk **menebak/merekonstruksi hingga 70% isi DNA pasien**!

### 5.3 Solusi Anda: *Hybrid FHE-to-MPC dengan Rilis Strictly 1-Bit* + Bukti *Fano's Inequality*
Agar penyerang tidak bisa melakukan serangan selisih skor maupun serangan LD:
- Dokter **DILARANG** melihat angka $Z_i$ (tidak boleh tahu apakah $Z_i = -12$ atau $Z_i = -10$).
- Dokter **HANYA BOLEH** menerima **1 bit boolean tunggal** $b_i \in \{0, 1\}$:
  - $b_i = 1$ jika $Z_i \ge 0$ (Pasien Mirip)
  - $b_i = 0$ jika $Z_i < 0$ (Pasien Tidak Mirip)
- Perhatikan apa yang terjadi pada Serangan 2 Kueri tadi jika outputnya hanya 1 bit:
  - Kueri 1 ($Z^{(0)} = -12$) $\to$ Dokter hanya menerima angka **`0`**.
  - Kueri 2 ($Z^{(1)} = -10$) $\to$ Dokter tetap hanya menerima angka **`0`**!
  - Tidak ada perubahan output ($\Delta b = 0$)! Penyerang **buta total** dan tidak mendapatkan informasi apa pun tentang mutasi pasien!

### 5.4 Bagaimana Cara Mengekstrak 1 Bit Tanda ($Z_i \ge 0$) dengan MPC (*Multi-Party Computation*)?
Karena FHE lambat dalam mengecek tanda positif/negatif, kita gunakan jembatan ke **MPC (*Additive Secret Sharing*)**:
1. **Apa itu *Additive Secret Sharing*?**
   Cara menyembunyikan angka rahasia $Z_i = -12$ dengan memecahnya menjadi dua angka acak di dua server yang tidak bersekongkol:
   - Server Cloud 1 memegang angka $\langle Z_i \rangle_1 = +540$
   - Server Komite 2 memegang angka $\langle Z_i \rangle_2 = -552$
   - Perhatikan: Server 1 hanya melihat $+540$ (acak), Server 2 hanya melihat $-552$ (acak). Tapi jika dijumlahkan: $540 + (-552) = -12$!
2. **Jembatan FHE-ke-MPC Anda:**
   - Server Cloud menambahkan angka peredam acak $r_i$ di dalam FHE: $\llbracket Z_i + r_i \rrbracket$.
   - Server Komite mendekripsi $\llbracket Z_i + r_i \rrbracket$ sehingga Server Cloud memegang $\langle Z_i \rangle_1 = -r_i$ dan Server Komite memegang $\langle Z_i \rangle_2 = Z_i + r_i$.
   - Kedua server menjalankan protokol ringan (`edaBits` di *framework* **MP-SPDZ**) hanya untuk mengecek bit tanda (*Most Significant Bit* / MSB) apakah $\langle Z_i \rangle_1 + \langle Z_i \rangle_2 \ge 0$, lalu mengirimkan hasil **1 bit (`0` atau `1`)** ke dokter!
3. **Apa Itu *Fano's Inequality* (Bukti Teoritis Anda di J1)?**
   - Dalam Teori Informasi (Claude Shannon), **Ketaksamaan Fano** adalah rumus matematika yang menghitung **batas minimum kesalahan tebakan penyerang ($P_e$)** jika jumlah informasi yang bocor dibatasi maksimal 1 bit per kueri:
     $$P_e \ge 1 - \frac{K + 1}{L \cdot \bar{h}_{\text{LD}}}$$
   - Artinya: Jika seorang pasien punya $L = 100.000$ titik SNP (dengan entropi efektif pasca-LD $\bar{h}_{\text{LD}} = 0.25$, yaitu $25.000$ bit rahasia) dan dokter dibatasi maksimal $K = 500$ kueri, maka **peluang penyerang gagal menebak DNA pasien adalah minimal $1 - \frac{501}{25000} = 98,0\%$!**

---

## MODUL 6: Memahami Algoritma Tahun 2 & Tahun 3 (LSH, Multiparty FHE, dan ZKP)

Setelah Tahun 1 selesai, di Tahun 2 dan Tahun 3 Anda meningkatkan sistem tersebut agar siap dipakai di biobank raksasa dan jaringan banyak rumah sakit:

### 6.1 Tahun 2 (Paper C2): *Oblivious LSH Sub-Linear Indexing* (Menutup GAP 4)
- **Masalah:** Di Tahun 1, jika biobank punya $N = 100.000$ pasien, server FHE harus menghitung rumus $Z_i$ sebanyak $100.000$ kali (*Linear Scan* $O(N)$).
- **Apa itu LSH (*Locality-Sensitive Hashing*)?**
  - LSH adalah algoritma yang merangkum vektor SNP pasien menjadi "kode pos genetik" pendek, lalu memasukkan pasien-pasien yang kode posnya mirip ke dalam **laci (*bucket*) yang sama**.
  - Saat dokter mencari pasien, kita cukup memeriksa **1 laci saja** (misal isi 1 laci hanya 2.500 pasien, sehingga pencarian **40x lebih cepat**!).
- **Masalah Kebocoran LSH Biasa:** Jika server cloud melihat kita membuka "Laci Nomor 7", server cloud jadi tahu kelompok genetik pasien kita (*Access Pattern Leakage*).
- **Solusi Anda (*Homomorphic Multiplexer*):**
  - Kita memiliki $B$ laci yang ukurannya disamakan.
  - Dokter mengirim daftar kunci laci terenkripsi: $\big[\llbracket 0 \rrbracket, \llbracket 0 \rrbracket, \dots, \llbracket 1 \rrbracket_{\text{Laci 7}}, \dots, \llbracket 0 \rrbracket\big]$.
  - Server mengalikan setiap laci dengan daftar tersebut dan menjumlahkannya. Karena semuanya dikalikan di dalam FHE, **server tidak tahu laci mana yang dikalikan $\llbracket 1 \rrbracket$ dan mana yang dikalikan $\llbracket 0 \rrbracket$**, tetapi hasil akhirnya hanya berisi pasien dari Laci Nomor 7!

### 6.2 Tahun 2/3 (Jurnal J2 Q1): *Multiparty FHE Lintas Rumah Sakit* (Menutup GAP 5)
- **Masalah:** Bagaimana jika data pasien tersebar di $M = 10$ Rumah Sakit berbeda di berbagai kota (jaringan WAN)?
  - Kalau pakai *Multi-Key FHE* biasa (*Namazi et al., 2025*), ukuran amplop enkripsinya membengkak 10x lipat.
- **Solusi Anda (*Multiparty / Threshold BFV via Lattigo*):**
  - Ke-10 rumah sakit membuat **1 Kunci Publik Bersama ($pk_{\text{fed}}$)**, sementara potongan kunci rahasianya ($sk_1, \dots, sk_{10}$) dipegang masing-masing RS.
  - Kehebatannya: Ukuran amplop *ciphertext* **tetap kecil (sama ukurannya dengan 1 RS!)** walaupun jumlah rumah sakit bertambah jadi 20 atau 50 RS, dan komunikasinya di internet (WAN) hanya butuh **2 putaran singkat**.

### 6.3 Tahun 3 (Opsional Jurnal J3-B Q1): *Zero-Knowledge Proof (ZKP)* (Menutup GAP 6)
- **Masalah:** Bagaimana jika dokter pengueri berbuat curang? Bukannya mengenkripsi angka biner `0` atau `1`, ia malah mengenkripsi angka `1.000.000` pada satu titik SNP untuk memaksa rumus $Z_i$ menjadi positif!
- **Solusi Anda (*Lattice ZK-PoK*):**
  - Perhatikan sifat matematika sederhana ini: di seluruh alam semesta, hanya angka **`0`** dan **`1`** yang memenuhi persamaan:
    $$q \times (q - 1) = 0$$
    *(Jika $q=0 \implies 0\times(-1)=0$. Jika $q=1 \implies 1\times 0 = 0$. Jika $q=1.000.000 \implies \neq 0$!)*
  - Dengan **Zero-Knowledge Proof (ZKP)**, dokter melampirkan "sertifikat bukti matematis" bahwa semua angka di dalam amplop FHE-nya memenuhi $q_j(q_j - 1) = 0$ (artinya 100% biner jujur), tanpa server bisa melihat apakah angka tersebut `0` atau `1`!

---

## RINGKASAN KAMUS ISTILAH CEPAT (CHEAT SHEET UNTUK PRESENTASI)

| Istilah Teknis di Slide | Arti Sederhananya dalam 1 Kalimat |
| :--- | :--- |
| **SNP & VCF** | Titik lokasi mutasi DNA manusia yang diubah menjadi barisan angka biner `0` (normal) dan `1` (mutasi). |
| **Jaccard Similarity** | Rumus mengukur kemiripan dua pasien dengan membagi jumlah mutasi yang sama (Irisan) dengan total gabungan mutasi keduanya (Gabungan). |
| **BFV / BGV (Integer FHE)** | Enkripsi yang memungkinkan penjumlahan dan perkalian bilangan bulat secara eksak tanpa membuka kunci, tapi tidak punya tombol pembagian. |
| **SIMD Batching** | Kemampuan FHE memasukkan 8.192 titik SNP ke dalam 1 amplop enkripsi sehingga bisa dikalikan serentak dalam sekali jalan. |
| **Cross-Multiplication** | Trik kali silang kita ($Z_i = (\tau_{\text{den}}+\tau_{\text{num}})\langle \mathbf{q},\mathbf{x}_i\rangle - \tau_{\text{num}}|\mathbf{q}| - \tau_{\text{num}}|\mathbf{x}_i| \ge 0$) untuk mengecek kemiripan Jaccard di FHE tanpa operasi pembagian. |
| **Linkage Disequilibrium (LD)** | Sifat biologis di mana mutasi DNA yang bersebelahan saling berkorelasi, yang bisa dipakai pencuri data untuk menebak sisa DNA jika sistem membocorkan skor kemiripan. |
| **MPC & Secret Sharing** | Memecah angka rahasia menjadi dua angka acak di dua server berbeda untuk mengekstrak hanya 1 bit tanda (`1` = Mirip, `0` = Tidak). |
| **Fano's Inequality** | Teorema matematika yang membuktikan bahwa jika output dibatasi 1 bit per kueri, pencuri data pasti gagal $\ge 98\%$ dalam menebak DNA pasien. |
| **Oblivious LSH + Multiplexer** | Mengelompokkan 100.000 pasien ke dalam laci-laci kemiripan dan mengambil 1 laci secara buta menggunakan perkalian FHE agar pencariannya 40x lebih cepat tanpa ketahuan laci mana yang dibuka. |
| **Multiparty FHE (Lattigo)** | Enkripsi FHE dengan kunci bersama untuk banyak rumah sakit di mana ukuran datanya tetap kecil (konstan) dan hemat trafik internet (WAN). |
| **Zero-Knowledge Proof (ZKP)** | Bukti matematis ($q(q-1)=0$) untuk memastikan dokter tidak memasukkan angka palsu di luar `0` dan `1` ke dalam kueri terenkripsi. |
