# Review PRISM (Akkaya, Erdoğmuş & Akgün 2025): paper + kode, dengan bahasa sederhana

> **Status:** draf v1, 2026-11-25, ditulis Claude (brief LIT1). **Belum direview**; reviewer independen = thread review Antigravity.
> **Sitasi (CLAUDE.md §4 #1):** Güliz Akkaya, Nesli Erdoğmuş, Mete Akgün, *"PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption"*, *Bioinformatics* 41(10), btaf468, 2025, `doi:10.1093/bioinformatics/btaf468`.
> **Sumber yang dibaca:**
> - Teks penuh HTML PMC (`PMC12512125`, PMID 40848286, tercantum di halaman itu; lisensi CC BY 4.0), diunduh 2026-11-25. Semua teks, Algoritma 1–4, dan Tabel 1–7 terbaca. **Gambar 1–4 hanya berupa gambar**: angka per titik di Gambar 3–4 **tidak** saya baca dari pikselnya. Halaman PMC tidak memuat suplemen ("Associated Data" hanya berisi pernyataan ketersediaan data).
> - Kode `https://github.com/mdppml/PRISM`, commit **`f67470aee23dbd774b7cae92943e008a13f5f9ca`** (29 Jul 2025, "Update saveData.h"; 57 commit). Di-clone ke scratchpad, di luar repo kita. **Hanya dibaca**: tidak di-build, tidak dijalankan, dependensinya tidak dipasang. Rujukan `file:baris` di bawah mengacu ke commit ini.
> **Label:** catatan ini tidak berisi hasil eksperimen kita. Contoh angka kecil diberi label **ilustrasi**. Bagian yang merupakan pendapat kita diberi label **[analisis kita]**.

---

## 1. Ringkasan dalam 5 kalimat (bahasa sederhana)

1. Beberapa rumah sakit punya data DNA pasien penyakit langka, tetapi tidak boleh saling memperlihatkannya.
2. PRISM menyuruh tiap rumah sakit mengunci datanya dengan "gembok ajaib" (enkripsi homomorfik BFV), lalu menitipkannya ke satu server cloud yang bisa berhitung tanpa membuka gembok.
3. Peneliti mengirim "pertanyaan" yang juga terkunci, misalnya: *"varian mana yang pada ibu dan ayah heterozigot, tetapi pada anak homozigot?"* (pola resesif). Cloud lalu memeriksa **setiap varian satu per satu** untuk semua anggota keluarga.
4. Kunci untuk membuka hasil dibagi ke panitia rumah sakit. Hasil hanya bisa dibuka bila panitia ikut membuka bersama-sama, sehingga tidak ada satu pihak pun yang bisa membukanya sendirian.
5. Mereka membuat dua resep: **MUL-IN** (banyak perkalian, lambat, hasilnya satu angka jumlah) dan **ADD-IN** (banyak penjumlahan, sampai 17×/22× lebih cepat, tetapi hasilnya berupa daftar panjang yang besar).

---

## 2. Masalah yang dipecahkan dan istilah dasar

### 2.1 Masalahnya
- **Analogi:** setiap rumah sakit hanya punya 1–2 kepingan puzzle. Gambar utuh baru terlihat bila kepingan dari banyak rumah sakit digabung, tetapi kepingan itu rahasia.
- **Teknis (paper §1):** data per institusi sedikit dan aturan privasi (GDPR) ketat. MPC biasanya butuh beberapa server yang tidak boleh berkolusi dan banyak komunikasi. PRISM memilih FHE di **satu cloud**: komunikasi berat hanya terjadi saat unggah data dan unduh hasil.

### 2.2 Istilah (analogi dulu, lalu versi teknis)

| Istilah | Analogi | Teknis (sesuai paper) |
|---|---|---|
| **Varian** | "Salah ketik" pada buku resep DNA dibanding kamus referensi | Baris dalam berkas VCF (posisi + alel) |
| **Genotipe 0/0, 0/1, 1/1** | Dua salinan buku (dari ibu dan dari ayah): dua-duanya benar / satu salah ketik / dua-duanya salah ketik | Homozigot referensi / heterozigot / homozigot alternatif |
| **Trio** | Keluarga kecil: ibu, ayah, anak sakit | Mother, Father, Proband (Tabel 2) |
| **Resesif** | Anak sakit karena *dua* salinannya rusak; orang tua masing-masing menyimpan satu salinan rusak tetapi sehat | §3.1: anak homozigot, kedua orang tua heterozigot |
| **Dominan** | Satu salinan rusak sudah cukup membuat sakit | §3.1: anak heterozigot, salinan rusak dari salah satu orang tua |
| **De novo** | Salah ketik "baru", tidak ada di orang tua | §3.1: semua *affected* membawa mutasi yang sama, tidak ada di anggota keluarga yang *unaffected* |
| **Affected / unaffected** | Yang sakit / yang sehat dalam keluarga atau kohort | Dua kelompok sampel pada filter de novo (Algoritma 3–4) |
| **FHE / BFV** | Kotak kaca terkunci: isinya bisa dijumlah dan dikalikan dari luar tanpa membuka kunci | BFV (Brakerski/Fan–Vercauteren), varian RNS (Bajard dkk.), aritmetika bilangan bulat eksak mod *t* |
| **SIMD / packing** | Satu kotak berisi ribuan laci; satu perintah bekerja di semua laci sekaligus | `MakePackedPlaintext`: satu ciphertext memuat banyak nilai |
| **Threshold FHE** | Brankas dengan beberapa anak kunci; dibuka hanya bila cukup banyak pemegang kunci hadir | §5.1–5.2: kunci rahasia dipecah ke *Key Management Committee* (3–5 anggota) |
| **DKG** | Para pemegang kunci membuat gembok bersama tanpa ada yang memegang kunci utuh | §5.2: protokol interaktif OpenFHE menghasilkan satu *collective public key*; tiap anggota memegang *sk_i* |
| **Dekripsi interaktif** | Tiap pemegang kunci membuka "sebagian", lalu potongannya digabung | §5.2: tiap anggota mengirim *partial decryption* ke peneliti, peneliti menggabungkannya |

---

## 3. Cara kerja langkah demi langkah

### 3.1 Pengkodean genotipe (paper §4.1, Tabel 1)
Setiap genotipe ditulis sebagai **dua digit**:

| VCF | Kode | Arti |
|---|---|---|
| `./.` | 00 | dianggap homozigot referensi (data hilang diperlakukan sama dengan 0/0) |
| `0/0` | 00 | homozigot referensi |
| `x/0` (x > 0) | 01 | heterozigot "penyebab penyakit" |
| `x/x` | 10 | homozigot "penyebab penyakit" |

Di kode, setiap digit dienkripsi sebagai **ciphertext terpisah**: digit pertama (bit "homozigot") masuk berkas `_0`, digit kedua (bit "heterozigot") masuk berkas `_1` (`saveData.h:212-237`). Jadi setiap sampel punya 2 ciphertext per blok, dan satu blok berisi 25.000 varian (`saveData.h:20`, `blockSize = 25000`).

> **[analisis kita]** Pada pengkodean ini `./.` (data hilang) sama dengan `0/0`, dan semua alel ALT digabung menjadi "x". Paper tidak membahas varian multialelik maupun genotipe `0/x`.

### 3.2 Filter resesif dan dominan: "apakah pola genotipe keluarga persis sama dengan pola yang ditanyakan?"
- **Analogi:** peneliti membawa "kartu jawaban", yaitu genotipe yang diharapkan untuk setiap anggota keluarga (misalnya ibu 01, ayah 01, anak 10 untuk resesif). Cloud mencocokkan kartu itu dengan setiap baris varian. Sebuah baris lolos hanya bila **semua digit semua anggota** cocok.
- **Kunci matematikanya:** untuk bit *v* (data) dan *q* (kueri), nilai (v − q)(q − v) + 1 = 1 − (v − q)² bernilai **1 bila v = q** dan **0 bila v ≠ q** (Algoritma 1–2 baris 2–5; `recessive_dominant_mul-in.cpp:31-34`). Saya sudah memeriksa keempat kombinasi (0,0)→1, (0,1)→0, (1,0)→0, (1,1)→1.
- Kueri di kode adalah ciphertext berisi nilai yang sama di semua 25.000 slot, satu ciphertext per digit per sampel (`readData.h:157-186`). Contoh di kode: `{1,0, 1,0, 0,1, 0,0, …}`, artinya sampel 1 = 10, sampel 2 = 10, sampel 3 = 01, sisanya 00. Ini hanya contoh yang di-hard-code.

**MUL-IN (Algoritma 1):** kalikan semua indikator kecocokan (2s ciphertext) → 1 bila semua cocok, 0 bila tidak (`recessive_dominant_mul-in.cpp:40`, `EvalMultMany`). Hasil semua blok dijumlahkan (`EvalAddMany`, baris 172), lalu semua slot dijumlahkan (`EvalSum(…, blockSize)`, baris 55). Hasil akhirnya **satu angka: jumlah varian yang lolos**.

**ADD-IN (Algoritma 2):** jumlahkan semua indikator kecocokan, lalu kurangi 2s (jumlah digit) → **0 bila semua cocok**, negatif bila tidak (`recessive_dominant_add-in.cpp:40-41`). Hasilnya dikalikan vektor acak terenkripsi bernilai 1–1000 (baris 137, 155), lalu **urutan ciphertext blok** diacak (`std::shuffle`, baris 164). Peneliti mendekripsi semua blok dan menghitung jumlah slot bernilai 0 (baris 97-105).

**Contoh tangan (ilustrasi):** trio, s = 3, jadi 6 digit. Kueri resesif: ibu 01, ayah 01, anak 10.

| Baris varian | Ibu | Ayah | Anak | Indikator per digit | MUL-IN (hasil kali) | ADD-IN (jumlah − 6) | ADD-IN × r (contoh r) |
|---|---|---|---|---|---|---|---|
| A | 01 | 01 | 10 | 1,1,1,1,1,1 | **1** (lolos) | 6 − 6 = **0** | 0 × 37 = **0** (lolos) |
| B | 01 | 00 | 10 | 1,1,1,0,1,1 | 0 | 5 − 6 = −1 | −1 × 37 = −37 ≡ *t* − 37 |
| C | 00 | 00 | 00 | 1,0,1,0,0,1 | 0 | 3 − 6 = −3 | −3 × 500 = −1500 ≡ *t* − 1500 |

MUL-IN memberi peneliti angka **1** (satu varian lolos). ADD-IN memberi peneliti daftar `[0, t−37, t−1500, …]` (urutan blok diacak), dan peneliti menghitung jumlah nol, yaitu 1.

> **Ketidakcocokan kecil paper vs kode [analisis kita]:** paper §4.3 menulis bahwa nilai "gagal" berada dalam rentang "(−1, 1 − s)". Dari kode, nilai sebelum dikali *r* adalah bilangan bulat dari −2s sampai −1 (karena ada 2s digit), lalu dikali *r* ∈ [1, 1000].

### 3.3 Filter de novo
- **Analogi:** "semua yang sakit punya salah ketik ini, dan semua yang sehat tidak punya". Pemeriksaan dilakukan **per digit**: sekali untuk bit homozigot, sekali untuk bit heterozigot. Varian lolos bila salah satu dari dua pemeriksaan itu lolos.
- **MUL-IN (Algoritma 3; `denovo_mul-in.cpp:28-58`):** untuk setiap digit, kalikan nilai semua *affected* dengan (1 − nilai) semua *unaffected* (baris 46: `EvalSub(ciphertextNot, …)`), lalu jumlahkan hasil kedua digit (baris 58).
- **ADD-IN (Algoritma 4; `denovo_add-in.cpp:28-59, 170-181`):** untuk setiap digit, jumlahkan nilai *affected* ditambah (1 − nilai) *unaffected*, lalu kurangi (a + u) → 0 bila lolos. Hasil kedua digit **dikalikan** (baris 171), sehingga menjadi 0 bila salah satu digit lolos. Hasil itu dikali vektor acak (baris 172), lalu urutan blok diacak (baris 181).

**Contoh tangan (ilustrasi):** affected = 2 anak (P1, P2), unaffected = ibu (M) dan ayah (F).

| Baris | P1 | P2 | M | F | Digit hom (ADD-IN) | Digit het (ADD-IN) | Hasil kali | Lolos? |
|---|---|---|---|---|---|---|---|---|
| D | 01 | 01 | 00 | 00 | (0+0)+(1+1) − 4 = −2 | (1+1)+(1+1) − 4 = 0 | 0 | ya |
| E | 01 | 01 | 01 | 00 | (0+0)+(1+1) − 4 = −2 | (1+1)+(0+1) − 4 = −1 | 2 | tidak |

Pada MUL-IN, baris D memberi digit het 1·1·1·1 = 1 dan digit hom 0, sehingga hasilnya 1.

> **[analisis kita]** Karena pemeriksaan "sehat tidak punya" dilakukan per digit, seorang *unaffected* yang **heterozigot** tidak menggagalkan kandidat de novo yang **homozigot** pada affected (1 − 0 = 1 pada digit hom). Paper tidak membahas kasus ini.

### 3.4 Alur kunci, enkripsi, dan dekripsi antar pihak (paper §4, Gbr. 2, §5.1–5.2)
1. Panitia (*Key Management Committee*) menjalankan DKG → satu kunci publik bersama *pk*, dan tiap anggota memegang *sk_i*.
2. Setiap rumah sakit mengenkripsi data dengan *pk* lalu mengunggahnya ke cloud.
3. Peneliti mengirim kueri terenkripsi (filter resesif/dominan). Kueri ini harus disetujui panitia dulu (§5.4.2).
4. Cloud menghitung filter (MUL-IN atau ADD-IN).
5. Hasil terenkripsi dikirim ke anggota panitia → tiap anggota membuat *partial decryption* → **peneliti** menggabungkan semuanya dan melihat **plaintext** hasil.
6. Daftar kandidat disaring otomatis terhadap basis data mutasi penyakit (contoh ClinVar) untuk membuang temuan insidental (§5.4.3), baru kemudian dirilis ke peneliti.

### 3.5 Model ancaman (paper §5)
- **Panitia:** maksimal t − 1 anggota boleh berkolusi; paper menyebutnya model "t-out-of-n" (§5.1).
- **Cloud:** *honest-but-curious*; dilindungi keamanan semantik BFV.
- **Peneliti:** *honest-but-curious*. Penyalahgunaan dicegah dengan **tata kelola**: akses hanya ke keluarga/kohort yang disetujui, kueri direview panitia, kueri satu varian atau satu gen dilarang ("query bundling", wajib genome-wide atau exome-wide), dan temuan insidental disaring (§5.4).
- **Di luar cakupan (dinyatakan eksplisit, §5.4):** serangan *membership inference* atau *uniqueness* terhadap kohort yang disetujui.
- **Apa yang bocor ke peneliti (§5.3):** MUL-IN membocorkan **jumlah** varian yang lolos. ADD-IN membocorkan vektor teracak berisi nol (varian lolos) dan nilai acak (varian gagal). Paper mengklaim vektor ini "tidak menautkan ke lokasi asli".

---

## 4. Eksperimen dan hasil (hanya angka yang tertulis di paper)

### 4.1 Lingkungan dan parameter

| Hal | Nilai di paper | Lokasi | Nilai di kode |
|---|---|---|---|
| Mesin | Google Cloud high-CPU, 360 vCPU AMD Genoa, 708 GB RAM | §6 | — |
| Skema/pustaka | BFV-RNS via OpenFHE | §6 | `CCParams<CryptoContextBFVRNS>` (`saveData.h:325`) |
| Keamanan | 128-bit | §4.2, §6 | **Tidak diset** di kode; `SetSecurityLevel` dikomentari (`saveData.h:255, 428`). Bergantung pada default OpenFHE versi yang mereka pakai **[PERLU VERIFIKASI]** |
| Depth | 2 (ADD-IN), 12 (MUL-IN) | §6 | `encrypt.cpp` hard-code `multDepth = 12`; README menyuruh mengubahnya manual ke 2 untuk ADD-IN |
| Ring dimension *n* | **tidak ditemukan di paper** | — | `SetRingDim(65536)` (`saveData.h:328`) |
| Plaintext modulus *t* | **tidak ditemukan di paper** | — | `SetPlaintextModulus(7340033)` (`saveData.h:326`) |
| Ciphertext modulus *q* | **tidak ditemukan di paper** | — | Tidak diset; dicetak saat runtime (`log2 q`), tetapi tidak ada log di repo |
| Thread | OpenMP, 256 thread | §6 | Hard-code `omp_set_num_threads(64)` di keempat program; README menyebut `omp_set_num_threads(1)` |
| Anggota panitia | 4 (Tabel 5–6); 2/4/8 (Tabel 7) | §7 | `numberOfParties = 4` (`saveData.h:21`); fungsi 2P/4P/8P tersedia |

> **[analisis kita]** *t* = 7.340.033 adalah bilangan prima dan memenuhi *t* ≡ 1 (mod 2·65536), jadi cocok untuk batching dengan *n* = 65536. Nilainya juga **lebih besar dari 6.400.000**, sehingga jumlah varian lolos pada MUL-IN (paling banyak 6,4 juta) tidak "membungkus" modulo *t*. Pola ini sama dengan Guard 2 kita: pilih *t* lebih besar dari nilai maksimum keluaran. Dari kode, setiap ciphertext hanya memakai 25.000 dari 65.536 slot.

### 4.2 Data
- **Data nyata (§6.1):** eksom 6 pasien *cerebrofaciothoracic dysplasia* (Alanay dkk. 2014, rujukan paper), anotasi VEP (Ensembl 91, hg19), disaring **rare (freq < 5%)** dengan dampak high/moderate.
- **Data timing (§6.2–6.3 + kode):** paper tidak menjelaskan asal datanya. Di kode, data dibuat **acak** dengan `std::rand()` tanpa *seed* (`saveData.h:135-161`). Hanya **4 sampel acak + 1 sampel nol** (`sample_c`) yang dibuat. Untuk 16–256 sampel, berkas ciphertext yang sama dipakai berulang (`readData.h:204-229, 231-263`). Untuk pengukuran waktu FHE ini wajar karena waktu tidak bergantung pada isi data, tetapi ketepatan hasil tidak diuji pada data sintetis besar **[analisis kita]**.
- **Ketersediaan data:** abstrak menyebut "the source code and the data used in this work" ada di GitHub, tetapi bagian *Data availability* menulis "No new data were generated or analysed". Repo hanya berisi generator data acak dan `build/experimentData/file.txt` (1 baris). Data pasien tidak ada (wajar).

### 4.3 Hasil (angka persis dari paper)

**Tabel 2 (data nyata, resesif, MUL-IN, "6.4M variant vectors"):**

| Trio | Anggota | #Rare variants | #Revealed variants | Gen | Waktu (menit) |
|---|---|---|---|---|---|
| 1 | Ibu / Ayah / Proband | 860 / 967 / 1053 | 12 | TMCO1, MUC12, UBXN11 | 1,831 |
| 2 | Ibu / Ayah / Proband | 1062 / 906 / 1035 | 7 | TMCO1, MUC12 | 1,827 |

Gen penyebab yang terbukti (TMCO1) ditemukan.

> **Tidak jelas di paper [analisis kita]:** (a) MUL-IN hanya mengembalikan **jumlah**, tetapi Tabel 2 menampilkan **nama gen** dan "revealed variants". Paper tidak menjelaskan bagaimana identitas varian diperoleh dari sebuah jumlah. (b) "6.4M variant vectors" padahal tiap anggota hanya punya ±1.000 varian langka; paper tidak menjelaskan (kemungkinan diisi sampai 6,4 juta slot, **tidak terverifikasi**).

**Diskusi (§7):**
- ADD-IN vs MUL-IN: hingga **17×** (resesif/dominan) dan **22×** (de novo).
- 1,6 juta varian / 128 sampel (resesif/dominan): ADD-IN **15 s** vs MUL-IN **4 menit 14 s** (254/15 ≈ 16,9 ≈ 17×).
- 6,4 juta varian / 16 sampel (de novo): ADD-IN **1,5 s** vs MUL-IN **33 s** (= 22×).
- Dengan 1024 core, ADD-IN 4096 sampel / 6,4 juta varian: **7,05 menit** (resesif/dominan), **1,65 menit** (de novo).
- Gambar 3: ADD-IN setara dengan 2PC Akgün dkk. 2021 sampai 128 sampel; 2PC lebih baik "beyond 256 samples" (rentang uji 16–256). Setup 2PC: dua server Google Cloud, 44 vCPU, 176 GB, latensi 127 ms, 154 Mbps. Angka per titik **tidak saya baca** dari gambar.

**Tabel 3–4 (jumlah operasi; s = sampel, a/u = affected/unaffected; **v tidak didefinisikan di paper**, kemungkinan jumlah blok/varian, tidak terverifikasi):**

| Model | Operasi | MUL-IN | ADD-IN |
|---|---|---|---|
| Resesif/dominan | Perkalian | 4s − 1 | 2s + 1 |
| | Penjumlahan | 6s + v − 1 | 8·s |
| De novo | Perkalian | 2a + 2u − 2 | 2 |
| | Penjumlahan | 2u + v | 2a + 4u |

Cek terhadap kode **[analisis kita]**: resesif MUL-IN = 2s `EvalMult` + (2s − 1) dalam `EvalMultMany` = 4s − 1 ✓. ADD-IN = 2s + 1 (×*r*) ✓. De novo ADD-IN = 2 (digit × digit, × *r*) ✓. Kedalaman MUL-IN resesif kira-kira 1 + ⌈log₂ 2s⌉ (6 untuk s = 16, 10 untuk s = 256), masih di bawah depth 12 ✓.

**Tabel 5–6 (4 anggota panitia; ukuran ciphertext hasil / waktu dekripsi):**

| Varian | Model | MUL-IN | ADD-IN |
|---|---|---|---|
| 1,6 M | Res/dom | 10,5 MB / 222 ms | 201 MB / 372 ms |
| 3,2 M | Res/dom | 10,5 MB / 218 ms | 403 MB / 698 ms |
| 6,4 M | Res/dom | 10,5 MB / 216 ms | 805 MB / 1 s 258 ms |
| 1,6 M | De novo | 10,5 MB / 218 ms | 201 MB / 359 ms |
| 3,2 M | De novo | 10,5 MB / 220 ms | 403 MB / 665 ms |
| 6,4 M | De novo | 10,5 MB / 219 ms | 805 MB / 1 s 289 ms |

**Tabel 7 (res/dom, 3,2 M varian; ciphertext / pk / sk / waktu dekripsi):**

| Metode | Anggota | Ct (MB) | pk (MB) | sk (MB) | Dek. (ms) |
|---|---|---|---|---|---|
| MUL-IN | 2 / 4 / 8 | 10,5 | 10,5 | 5,3 | 214 / 218 / 224 |
| ADD-IN | 2 / 4 / 8 | 403 | 3,2 | 1,6 | 508 / 698 / 979 |

Komunikasi (§7): unggah satu kali per institusi sampai **805 MB untuk 6,4 juta varian**, lalu unduh hasil.

**Cocok dengan audit kita** (`internal_review/reviews/citation_audit_v1_2026-11-25.md` baris 56, 242): 17×/22× ✓; trio 6,4 juta resesif = 1,83 menit (1,831 dan 1,827; MUL-IN) ✓; 1,6 juta / 128 sampel = 15 s (ADD-IN) ✓.

**Tidak ditemukan di paper:** *n*, *t*, *q*, distribusi kunci, parameter *noise flooding*/*smudging*, waktu DKG, biaya komunikasi DKG, dan pembagian a/u pada eksperimen de novo.

---

## 5. Bedah kode

### 5.1 Struktur dan teknologi

```
PRISM/ (commit f67470a)
├── README.md                       cara build & jalankan
├── CMakeLists.txt                  template contoh OpenFHE
├── encrypt.cpp                     membuat data acak + DKG + enkripsi (31 baris)
├── saveData.h                      konstanta, generator data, serialisasi, generateCryptoContext2P/4P/8P
├── readData.h                      deserialisasi, kueri, vektor acak, daftar berkas sampel
├── recessive_dominant_mul-in.cpp   Algoritma 1
├── recessive_dominant_add-in.cpp   Algoritma 2
├── denovo_mul-in.cpp               Algoritma 3
├── denovo_add-in.cpp               Algoritma 4
└── build/parameters.txt            M=sample_1, F=sample_2, AC=sample_3, UC=sample_4,sample_c
```
- **Bahasa:** C++ (CMake menyetel C++11 lalu C++17), OpenMP, OpenFHE. **Versi OpenFHE tidak dipatok** (`find_package(OpenFHE)` tanpa versi). Tidak ada Python.
- **Lisensi:** repo **tidak punya berkas LICENSE**. Paper-nya CC BY 4.0, tetapi kodenya tidak berlisensi eksplisit, jadi jangan menyalin kodenya (sesuai brief).

### 5.2 Peta berkas → fungsi → bagian paper

| Berkas:baris | Fungsi | Paper |
|---|---|---|
| `saveData.h:17-21` | Konstanta: `DATAFOLDER=/dev/shm/experimentData`, `numberOfSamples=16`, `numberOfVariants=1600000`, `blockSize=25000`, `numberOfParties=4` | §6 (pengaturan eksperimen) |
| `saveData.h:135-207` | `generateData`, `generateSamples`: genotipe acak {10, 01, 00} untuk 4 sampel + `sample_c` semua 00 | tidak dijelaskan di paper |
| `saveData.h:209-246` | `encryptVCFData`: tiap digit genotipe → `MakePackedPlaintext` per 25.000 varian → `Encrypt(pk)` → serialisasi | §4.1–4.2 |
| `saveData.h:324-419` | `generateCryptoContext4P`: parameter BFV + DKG 4 pihak + kunci mult/sum bersama | §5.2 (DKG) |
| `saveData.h:248-321`, `421-521` | Versi 2 pihak dan 8 pihak | Tabel 7 |
| `readData.h:108-154` | Ciphertext konstanta 1, 2s, s | E(1), E(s), E(a+u) di Algoritma |
| `readData.h:157-186` | `getQuery`: kueri contoh hard-code | "Q[i]" Algoritma 1–2 |
| `readData.h:188-202` | `getRandomVector`: acak 1–1000 (`mt19937`) | E(r) Algoritma 2, 4 |
| `recessive_dominant_mul-in.cpp:22-44, 133-175` | Filter + jumlah blok + `EvalSum` | Algoritma 1 |
| `recessive_dominant_add-in.cpp:22-45, 149-164` | Filter + ×*r* + shuffle | Algoritma 2 |
| `denovo_mul-in.cpp:21-62` | Filter de novo | Algoritma 3 |
| `denovo_add-in.cpp:21-67, 168-181` | Filter de novo + digit×digit + ×*r* + shuffle | Algoritma 4 |
| `*:getResult` (mis. `recessive_dominant_mul-in.cpp:60-81`) | `MultipartyDecryptLead` (pihak 1) + `MultipartyDecryptMain` (pihak lain) + `MultipartyDecryptFusion` | §5.2 dekripsi interaktif |

### 5.3 Cara mereka memanggil OpenFHE
- **Operasi:** `EvalSub`, `EvalAdd`, `EvalMult` (ct × ct), `EvalMultMany`, `EvalAddMany`, `EvalSum(ct, blockSize)`. **Tidak ada pemanggilan `EvalRotate` langsung.** Rotasi hanya terjadi di dalam `EvalSum`, dan kuncinya dibuat lewat `EvalSumKeyGen` / `MultiEvalSumKeyGen`.
- **DKG / kunci bersama (`saveData.h:350-389`):**
  1. `KeyGen()` untuk pihak 1, lalu `MultipartyKeyGen(pk sebelumnya)` berantai untuk pihak 2, 3, 4. *pk* pihak terakhir menjadi kunci bersama.
  2. Kunci relinearisasi bersama: `KeySwitchGen` → `MultiKeySwitchGen` (per pihak) → `MultiAddEvalKeys` (berantai) → `MultiMultEvalKey` (per pihak) → `MultiAddEvalMultKeys` → `InsertEvalMultKey`.
  3. Kunci penjumlahan bersama: `EvalSumKeyGen` → `MultiEvalSumKeyGen` → `MultiAddEvalSumKeys` → `InsertEvalSumKey`.
- **Dekripsi:** Lead/Main/Fusion dengan **semua** `numberOfParties` kunci (`recessive_dominant_mul-in.cpp:204-208`).

### 5.4 Cara menjalankan (menurut README; tidak saya jalankan)
`cd build && cmake -DWITH_INTEL_HEXL=ON DWITH_NTL=ON -DWITH_TCM=ON -DWITH_OPENMP=ON .. && make`, lalu `./encrypt`, lalu program filter. Atur `numberOfSamples`/`numberOfVariants` di `saveData.h` dan `multDepth` di `encrypt.cpp`.

### 5.5 Kecocokan dan ketidakcocokan kode vs paper [analisis kita, dari membaca saja; tidak diuji]

| # | Temuan | Bukti |
|---|---|---|
| K1 | **Threshold t-of-n di paper vs N-of-N di kode.** Paper §5.1–5.2 menyebut t-out-of-n dan "at least t members". Kode memakai rantai `MultipartyKeyGen` (kunci aditif) dan dekripsi dengan **semua** pihak. Tidak ada pemanggilan pembagian kunci Shamir, sehingga satu anggota yang offline akan menghentikan dekripsi. | `saveData.h:352-355`; `recessive_dominant_mul-in.cpp:204-208` |
| K2 | **Paper menyebut dirinya "single-key" di §2.1** ("unlike PRISM's single-key model … practical single-key FHE framework"), bertentangan dengan §1/§5 (threshold). Kemungkinan sisa revisi. | paper §2.1 |
| K3 | **DKG disimulasikan dalam satu proses**: semua *sk_i* dibuat di satu program lalu disimpan sebagai berkas di `/dev/shm`. Waktu dan komunikasi DKG tidak diukur. | `saveData.h:393-401` |
| K4 | **Shuffle ADD-IN hanya mengacak urutan 64 ciphertext blok**, bukan slot di dalam blok. Indeks varian di dalam blok (0–24.999) tetap. Klaim §5.3 "tidak menautkan ke lokasi asli" hanya berlaku sebagian. Shuffle dilakukan cloud, jadi bila cloud berkolusi dengan peneliti, lokasi terbuka. | `recessive_dominant_add-in.cpp:162-164` |
| K5 | **Vektor acak *r* dibuat sekali dan dipakai untuk semua blok.** Slot ke-j di setiap blok dikali *r_j* yang sama, dengan *r* ∈ [1, 1000]. Nilai gagal = −k·r (k = jumlah digit tak cocok, paling banyak 2s), sehingga sebagian informasi k bisa bocor, misalnya rasio antarblok pada slot yang sama atau faktorisasi nilai kecil. Ini bukan *masking* yang seragam. | `recessive_dominant_add-in.cpp:137, 155`; `readData.h:188-202` |
| K6 | **Kemungkinan *data race*:** `push_back` ke `std::vector` di dalam `#pragma omp parallel for` (hasil filter, daftar kunci, *partial decryption*). Ini perilaku tak terdefinisi di C++. | mis. `recessive_dominant_mul-in.cpp:133-139, 65-73, 88-91` |
| K7 | **CMakeLists merujuk berkas lama** (`main.cpp`, `main2.cpp`, `denovo.cpp`, `denovo2.cpp`) yang sudah di-rename, sehingga build apa adanya kemungkinan gagal. Perintah README `./recessive_dominant_add-in.cpp` menjalankan berkas `.cpp`, bukan biner. | `CMakeLists.txt:51-55`; `README.md:37-42` |
| K8 | **Waktu "filtering" termasuk membaca ciphertext dari disk** (RAM-disk `/dev/shm`) di dalam loop. | `recessive_dominant_mul-in.cpp:30` |
| K9 | **Thread 64 di kode vs 256 di paper vs 1 di README.** | lihat §4.1 |
| K10 | **Rentang nilai ADD-IN** di paper "(−1, 1 − s)" vs kode {−2s, …, −1} sebelum ×*r*. | §3.2 di atas |
| K11 | **Sampel > 4 adalah salinan `sample_c` (semua 00)**; data acak tidak di-*seed*. | `readData.h:214-220`; `saveData.h:144` |
| K12 | **Keamanan 128-bit tidak diset eksplisit** (bergantung default). | `saveData.h:255` (dikomentari) |
| ✓ | Rumus filter, jumlah operasi (Tabel 3–4), depth 2/12, BFV-RNS, dan Lead/Main/Fusion **cocok** dengan paper. | §3, §4.3 di atas |

---

## 6. Kelebihan dan keterbatasan

**Kelebihan (klaim paper, didukung angka di paper):**
- Kode terbuka dan rumus sederhana, mudah diikuti.
- Hasil eksak (BFV bilangan bulat, bukan CKKS).
- Satu cloud tanpa interaksi selama komputasi; komunikasi utama hanya unggah dan unduh.
- Bekerja pada data pasien nyata (TMCO1 ditemukan) dan skala jutaan varian.
- Trade-off MUL-IN vs ADD-IN diukur jelas (waktu vs ukuran hasil, Tabel 5–7).
- Kunci dibagi ke panitia, sehingga tidak ada satu pemegang kunci tunggal.

**Keterbatasan (dinyatakan paper):** ADD-IN menghasilkan ciphertext besar (sampai 805 MB); 2PC lebih baik di atas 256 sampel; serangan membership/uniqueness di luar cakupan; rencana ke depan: pola pewarisan lebih kompleks.

**Keterbatasan (analisis kita):**
- Privasi terhadap peneliti bergantung pada **tata kelola** (review kueri, larangan kueri satu gen), bukan kriptografi.
- Keluaran = **plaintext ke peneliti** (jumlah atau vektor nol/acak), bukan 1 bit.
- Tidak ada analisis kebocoran untuk kueri berulang dan tidak ada Query Budget.
- t-of-n tidak terimplementasi (K1).
- *Masking* ADD-IN lemah (K4, K5).
- Tidak ada *noise flooding* eksplisit di kode. Apakah *partial decryption* OpenFHE versi mereka sudah memakai *smudging* yang cukup: **[PERLU VERIFIKASI]**. Isu IND-CPA^D pada FHE eksak/threshold dibahas Cheon dkk. (CCS 2024) dan Checri dkk. (CRYPTO 2024), CLAUDE.md §4 #10.
- Parameter *n*/*t*/*q* tidak dilaporkan di paper.
- DKG tidak diukur.
- Data timing acak dan diulang.
- Inkonsistensi teks (K2, Tabel 2 vs MUL-IN).

---

## 7. Hubungan dengan riset @avip

### 7.1 Yang sama
- BFV eksak di OpenFHE (C1 kita: OpenFHE, Q17 di `research_management/STATUS.md`).
- Kunci kolektif tanpa *trusted dealer* (J1: 3-of-3 aditif).
- Domain penyakit langka, data VCF.
- Pilih *t* lebih besar dari nilai maksimum keluaran (sejalan dengan Guard 2).

### 7.2 Yang berbeda

| Aspek | PRISM | Riset kita |
|---|---|---|
| Pertanyaan | Varian **mana** (per lokus) yang mengikuti pola pewarisan dalam satu keluarga/kohort? | Pasien **mana** yang mirip dengan pasien kueri (himpunan banyak lokus)? |
| Arah slot SIMD | Slot = varian (lokus); sampel = ciphertext terpisah | Slot = lokus satu pasien; nilai = ⟨**q**, **x**_i⟩ via rotasi |
| Fungsi | Kesamaan genotipe per digit + AND/OR | Jaccard tanpa pembagian Z_i = (a+b)⟨**q**,**x**_i⟩ − a(\|**q**\|+\|**x**_i\|) ≥ 0 |
| Depth | 2 (ADD-IN) / 12 (MUL-IN) | 1 |
| Rotasi | Hanya `EvalSum` | 12 `EvalRotate(+2^k)` + 1 automorfisme 16383 (L = 8192) |
| Keluaran | Plaintext jumlah atau vektor nol/acak ke peneliti | 1 bit (Mode A/B) via Enc2Share + MP-SPDZ (J1) |
| Kunci (kode) | N-of-N aditif, 2/4/8 pihak | C1 single-key; J1 3-of-3 aditif; J2 t-of-M |
| Kebocoran | Tata kelola; tanpa kuantifikasi | Query Budget B + counting bound (J1) |
| Data | Eksom 6 pasien + data acak | 1000G chr22 v5b (REAL) + spike-in ClinVar (SYNTHETIC) |
| Definisi "langka" | freq < 5% (VEP) | MAF dilipat < 1% (CLAUDE.md §3B) |

### 7.3 Yang bisa kita pakai/pelajari (tanpa menyalin kode; hanya pola API)
- **WP4 (C1, OpenFHE):**
  - Pola serialisasi ciphertext/kunci (`Serial::SerializeToFile`, `SerializeEvalMultKey`) untuk mengukur ukuran byte.
  - Pemisahan program enkripsi vs evaluasi.
  - Contoh nyata `EvalSum` sebagai pembanding rotasi manual kita.
- **Pelajaran negatif untuk WP4:**
  - Setel `SetSecurityLevel` secara eksplisit dan catat log₂ *q*.
  - Pakai *seed* RNG.
  - Hindari `push_back` di dalam `omp parallel for`.
  - Pisahkan waktu I/O dari waktu komputasi.
  - Laporkan *n*/*t*/*q* di paper (PRISM tidak).
- **J1 (multiparty):**
  - Urutan pembuatan kunci bersama (§5.3 di atas) adalah templat langsung untuk 3-of-3 CKG di OpenFHE C++. Nama API di openfhe-python kemungkinan sama **[PERLU VERIFIKASI]**.
  - Untuk Jaccard kita, kunci rotasi bersama untuk indeks +2^k dan automorfisme 16383 diperlukan. PRISM hanya membuat kunci `EvalSum`, jadi fungsi multiparty untuk kunci rotasi harus dicari sendiri di OpenFHE **[PERLU VERIFIKASI]**.
  - Tabel 7 (waktu dekripsi 2→8 pihak) bisa menjadi pembanding kualitatif. Angka itu berlaku untuk *n* = 65536 dan ukuran hasil mereka, **jangan dibandingkan langsung** dengan angka kita.
- **Yang tidak bisa diambil:** Lead/Main/Fusion PRISM menghasilkan **plaintext** untuk satu pihak. Untuk J1 kita butuh **Enc2Share** (Mouchet dkk. PoPETs 2021 §4.7) dengan *noise flooding*, sehingga tiap rumah sakit memegang *share*, bukan plaintext. Ini harus dibangun sendiri.

### 7.4 Yang tidak boleh kita klaim
- Jangan klaim "pertama memakai threshold BFV/DKG OpenFHE untuk penyakit langka": PRISM sudah melakukannya.
- Jangan klaim C1 single-key "lebih privat" dari PRISM. **C1 justru lebih lemah**: pemegang kunci tunggal bisa mendekripsi Z_i dan data (CLAUDE.md §7, 2026-11-12). Keunggulan privasi baru muncul di J1.
- Jangan klaim PRISM "tidak multiparty" atau "single-key" (meskipun §2.1 mereka menulis begitu). Klaim yang aman: **kode mereka N-of-N; tidak ada t-of-n terimplementasi; keluaran plaintext ke peneliti; tidak ada analisis kebocoran kueri berulang**. Formulasi ini berasal dari pembacaan kita atas commit `f67470a` dan sebaiknya ditulis demikian.
- Jangan klaim kecepatan kita "lebih cepat dari PRISM": fungsi, data, dan mesinnya berbeda (360 vCPU vs i5-9400 di `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`).

### 7.5 Koreksi yang disarankan untuk dokumen kanonik kita (perlu persetujuan @avip; Antigravity yang mengedit)
1. **CLAUDE.md §3B Tier 3 dan MASTER §5A** menulis spike-in ClinVar k = 20 dengan penetransi 70–100% "**Following PRISM**". PRISM **tidak** melakukan spike-in ClinVar. Mereka memakai eksom 6 pasien nyata dan data timing acak; ClinVar hanya disebut sebagai saringan temuan insidental (§5.4.3). Atribusi "Following PRISM" sebaiknya dihapus.
2. **MASTER §3 Paper 1** menulis PRISM menyingkat Threshold FHE sebagai "TFHE". Kata "TFHE" **tidak ditemukan** di teks HTML paper (pencarian 2026-11-25; gambar tidak dicek). Catatan yang sama ada di SLR §1(a).
3. **MASTER §3** menggambarkan ADD-IN sebagai "summing variant values for affected samples and 1 − val for unaffected". Itu hanya ADD-IN **de novo**. ADD-IN resesif/dominan menjumlahkan indikator kecocokan genotipe per digit.
4. **"Threshold BFV … t-of-n"**: sebaiknya ditambah catatan bahwa kode = N-of-N (K1).

---

## 8. Glosarium singkat
- **BFV-RNS:** BFV dengan representasi angka berbasis CRT (Bajard dkk.), lebih cepat.
- **Plaintext modulus *t*:** "ukuran jam" untuk nilai pesan; nilai di atas *t* membungkus (wrap-around).
- **Ring dimension *n*:** jumlah slot (di sini 65.536) dan juga parameter keamanan.
- **Multiplicative depth:** berapa kali perkalian berantai yang muat sebelum noise terlalu besar.
- **EvalSum:** menjumlahkan semua slot dalam satu ciphertext (memakai rotasi di dalamnya).
- **Lead / Main / Fusion:** tiga langkah dekripsi multipihak OpenFHE (pihak pemimpin, pihak lain, penggabungan).
- **MUL-IN / ADD-IN:** resep yang banyak perkalian / banyak penjumlahan.
- **Query bundling:** aturan tata kelola PRISM yang melarang kueri satu varian atau satu gen.
- **Temuan insidental:** penyakit lain yang ikut terlihat tetapi tidak diminta pasien.
- **Enc2Share (kita):** mengubah ciphertext menjadi *share* aditif tanpa membuka nilainya.

## 9. Pertanyaan untuk Sensei (opsional)
1. Apakah rumah sakit Jepang (IRUD) lebih membutuhkan filter per-lokus gaya PRISM, pencarian pasien mirip (kita), atau keduanya sebagai dua tahap?
2. Apakah kita perlu menyediakan mode "PRISM-like" di J1 sebagai baseline fungsional, atau cukup perbandingan kualitatif?
3. Apakah kelemahan t-of-n PRISM (kode N-of-N) layak disebut di paper kita, atau cukup ditulis netral ("implementasi publik memakai N-of-N")?
4. Untuk J1 dengan *M* = 3 anggota, apakah perlu juga mengukur waktu dan komunikasi DKG (PRISM tidak melaporkannya)?

---
*Diperiksa terhadap: teks PMC12512125 (seluruh §1–§8, Algoritma 1–4, Tabel 1–7) dan kode commit `f67470a` (semua berkas, 1.907 baris). Hitungan tangan di §3 diverifikasi dengan skrip Python kecil di scratchpad (indikator kecocokan, *t* prima, *t* ≡ 1 mod 131072, 6,4 juta < *t*).*
