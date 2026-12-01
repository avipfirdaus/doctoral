# Review PRISM (Akkaya, Erdoğmuş & Akgün 2025): paper + kode, dengan bahasa sederhana — v2

> **Status:** v2, 2026-11-25, ditulis Claude (brief LIT1). Merevisi v1 berdasarkan review independen Antigravity REV11 (`internal_review/reviews/review_LIT1_PRISM_notes_v1_2026-11-25.md`). **v2 lolos cek ulang REV11 (Antigravity, 2026-11-25): 12/12 temuan selesai, 0 kritis/penting; 1 catatan minor N-1 di berkas review.** v1 diarsipkan di `_archive/literature/notes/review_PRISM_Akkaya2025_v1_2026-11-25.md`.
>
> **Changelog v1 → v2** (rincian per temuan ada di §10 *Tanggapan review*)
> - **K-1 (kritis):** analisis *t* = 7.340.033 ditulis ulang di §4.1 dan §7.1. Dekode OpenFHE bersifat bertanda dalam [−(t−1)/2, +(t−1)/2] = [−3.670.016, +3.670.016]. Rumusan Guard 2 kita yang benar ditulis lengkap. Ditambahkan juga perbedaan antara uji "= 0" (PRISM) dan uji tanda (kita).
> - **P-1:** kedelapan rumus Tabel 3–4 dicek terhadap kode (§4.3). Dua rumus penjumlahan MUL-IN mencampur satuan per-blok dan lintas-blok; arti *v* dijelaskan.
> - **P-2:** K11 dipecah per pola: resesif/dominan vs de novo, ditambah catatan bahwa *a = u = s/2* di-hard-code.
> - **P-3:** bug pseudokode Algoritma 2 baris 9 (E(s) seharusnya E(2s)) disorot di §3.2 dan K10.
> - **P-4 + M-1..M-7:** penjelasan istilah baru (§2.2, §8). Arti *t* dan dekode bertanda dijelaskan sebelum contoh. Contoh "t − 37" diganti dengan nilai bertanda −37. Kolom × *r* ditambah di tabel de novo. Markdown judul Tabel 3–4 diperbaiki. Rujukan `EvalAddMany` (baris 49) dirapikan. 64/128/256 blok. K12 untuk fungsi 4P. Kutipan §7.5 butir 4. `[sic]` pada README. `(CLAUDE.md §4 #10)` untuk Mouchet. "sampai" dihapus. TFHE di gambar.
> - **Tambahan (dicek sendiri):** `git log -S MultipartyKeyGen` menunjukkan API multipihak pertama kali masuk di commit terakhir `f67470a` (2025-07-29), sehari sebelum tanggal revisi paper (30 Jul 2025). Ini mendukung dugaan K2.
>
> **Sitasi (CLAUDE.md §4 #1):** Güliz Akkaya, Nesli Erdoğmuş, Mete Akgün, *"PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption"*, *Bioinformatics* 41(10), btaf468, 2025, `doi:10.1093/bioinformatics/btaf468`.
> **Sumber yang dibaca:**
> - Teks penuh HTML PMC (`PMC12512125`, PMID 40848286, tercantum di halaman itu; lisensi CC BY 4.0), diunduh 2026-11-25. Semua teks, Algoritma 1–4, dan Tabel 1–7 terbaca. **Gambar 1–4 tidak saya baca isinya**; angka per titik di Gambar 3–4 tidak dikutip. Halaman PMC tidak memuat suplemen.
> - Kode `https://github.com/mdppml/PRISM`, commit **`f67470aee23dbd774b7cae92943e008a13f5f9ca`** (29 Jul 2025, "Update saveData.h"; 57 commit). Di-clone ke scratchpad di luar repo, **hanya dibaca**: tidak di-build, tidak dijalankan, dependensi tidak dipasang. Semua rujukan `file:baris` mengacu ke commit ini.
> **Label:** tidak ada hasil eksperimen kita di sini. Contoh angka kecil diberi label **ilustrasi**. Pendapat kita diberi label **[analisis kita]**.

---

## 1. Ringkasan dalam 5 kalimat (bahasa sederhana)

1. Beberapa rumah sakit punya data DNA pasien penyakit langka, tetapi tidak boleh saling memperlihatkannya.
2. PRISM menyuruh tiap rumah sakit mengunci datanya dengan "gembok ajaib" (enkripsi homomorfik BFV), lalu menitipkannya ke satu server cloud yang bisa berhitung tanpa membuka gembok.
3. Peneliti mengirim "pertanyaan" yang juga terkunci, misalnya: *"varian mana yang pada ibu dan ayah heterozigot, tetapi pada anak homozigot?"* (pola resesif). Cloud lalu memeriksa **setiap varian satu per satu** untuk semua anggota keluarga.
4. Kunci untuk membuka hasil dibagi ke panitia rumah sakit. Hasil hanya bisa dibuka bila panitia membuka bersama-sama, sehingga tidak ada satu pihak pun yang bisa membukanya sendirian.
5. Mereka membuat dua resep: **MUL-IN** (banyak perkalian, lambat, hasilnya satu angka jumlah) dan **ADD-IN** (banyak penjumlahan, sampai 17×/22× lebih cepat, tetapi hasilnya berupa daftar panjang yang besar).

---

## 2. Masalah yang dipecahkan dan istilah dasar

### 2.1 Masalahnya
- **Analogi:** setiap rumah sakit hanya punya 1–2 kepingan puzzle. Gambar utuh baru terlihat bila kepingan dari banyak rumah sakit digabung, tetapi kepingan itu rahasia.
- **Teknis (paper §1):** data per institusi sedikit dan aturan privasi (GDPR) ketat. Alternatifnya, **MPC** (*secure multi-party computation*: beberapa server menghitung bersama atas potongan data rahasia), biasanya butuh server yang tidak boleh berkolusi dan banyak komunikasi. PRISM memilih FHE di **satu cloud**: komunikasi berat hanya terjadi saat unggah data dan unduh hasil.

### 2.2 Istilah (analogi dulu, lalu versi teknis)

| Istilah | Analogi | Teknis (sesuai paper) |
|---|---|---|
| **VCF** (*Variant Call Format*) | Daftar "salah ketik" seseorang dibanding kamus DNA standar | Berkas teks standar: satu baris per varian (kromosom, posisi, REF, ALT, genotipe per sampel); paper §3.1, Gbr. 1 |
| **Varian, alel, REF/ALT** | "Salah ketik" pada satu halaman; **alel** = versi huruf di halaman itu; **REF** = huruf di kamus, **ALT** = huruf lain | Baris VCF; REF = alel referensi, ALT = alel alternatif |
| **Multialelik** | Satu halaman punya lebih dari satu versi salah ketik | Varian dengan ≥ 2 alel ALT. Paper tidak membahasnya; Tabel 1 menggabung semua ALT menjadi "x" |
| **Genotipe 0/0, 0/1, 1/1** | Dua salinan buku (dari ibu dan ayah): dua-duanya benar / satu salah ketik / dua-duanya salah ketik | Homozigot referensi / heterozigot / homozigot alternatif |
| **Eksom** | Hanya bab-bab "resep protein" dari buku DNA (±1–2% isi buku) | Sekuensing bagian pengode protein; data nyata PRISM = eksom (§6.1) |
| **VEP, Ensembl 91, hg19** | Alat anotasi "salah ketik ini kira-kira merusak apa", plus edisi kamus yang dipakai | VEP = *Variant Effect Predictor* (Ensembl rilis 91); hg19 = genom referensi GRCh37 (§6.1) |
| **Trio / proband** | Keluarga kecil: ibu, ayah, anak sakit. **Proband** = pasien indeks, yaitu anak sakit yang membuat keluarga ini diperiksa | Mother, Father, Proband (Tabel 2) |
| **Kohort** | Sekelompok orang yang diteliti bersama | Kumpulan sampel yang disetujui untuk satu analisis (§5.4.1) |
| **Resesif** | Anak sakit karena *dua* salinannya rusak; orang tua masing-masing menyimpan satu salinan rusak tetapi sehat | §3.1: anak homozigot, kedua orang tua heterozigot |
| **Dominan** | Satu salinan rusak sudah cukup membuat sakit | §3.1: anak heterozigot, satu salinan rusak dari salah satu orang tua |
| **De novo** | Salah ketik "baru", tidak ada di orang tua | §3.1: semua *affected* membawa mutasi yang sama, tidak ada di anggota keluarga yang *unaffected* |
| **Affected / unaffected** | Yang sakit / yang sehat | Dua kelompok sampel pada filter de novo (Algoritma 3–4) |
| **FHE / BFV** | Kotak kaca terkunci: isinya bisa dijumlah dan dikalikan dari luar tanpa membuka kunci | BFV (Brakerski/Fan–Vercauteren), varian RNS (Bajard dkk.), aritmetika bilangan bulat eksak mod *t* |
| **Plaintext modulus *t*** | "Ukuran jam": setelah *t* − 1, hitungan kembali ke 0 | Semua pesan dihitung mod *t*. OpenFHE menampilkan pesan **bertanda** di [−(t−1)/2, +(t−1)/2], jadi −37 tampil sebagai −37, bukan *t* − 37 (lihat §4.1) |
| **SIMD / packing** | Satu kotak berisi ribuan laci; satu perintah bekerja di semua laci sekaligus | `MakePackedPlaintext`: satu ciphertext memuat banyak nilai |
| **Relinearisasi** | Setelah dua kotak dikalikan, hasilnya jadi "kotak dobel" yang lebih besar; relinearisasi memadatkannya kembali ke ukuran normal memakai kunci evaluasi khusus | Kunci *EvalMult* (relinearization key); di PRISM dibuat bersama oleh panitia (§5.3) |
| **Threshold FHE** | Brankas dengan beberapa anak kunci; dibuka hanya bila cukup banyak pemegang kunci hadir | §5.1–5.2: kunci rahasia dipecah ke *Key Management Committee* (3–5 anggota) |
| **DKG** | Para pemegang kunci membuat gembok bersama tanpa ada yang memegang kunci utuh | §5.2: protokol interaktif OpenFHE menghasilkan satu *collective public key*; tiap anggota memegang *sk_i* |
| **Dekripsi interaktif** | Tiap pemegang kunci membuka "sebagian", lalu potongannya digabung | §5.2: tiap anggota mengirim *partial decryption* ke peneliti, peneliti menggabungkannya |
| **Honest-but-curious** | "Jujur tapi kepo": mengikuti aturan, tetapi mengintip apa pun yang bisa dilihat | *Semi-honest*: menjalankan protokol dengan benar sambil mencoba menyimpulkan informasi (§5.1, §5.4) |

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

> **[analisis kita]** `./.` (data hilang) disamakan dengan `0/0`, dan semua alel ALT digabung menjadi "x". Paper tidak membahas varian multialelik maupun genotipe `0/x`.

### 3.2 Filter resesif dan dominan: "apakah pola genotipe keluarga persis sama dengan pola yang ditanyakan?"
- **Analogi:** peneliti membawa "kartu jawaban", yaitu genotipe yang diharapkan untuk setiap anggota keluarga (misalnya ibu 01, ayah 01, anak 10 untuk resesif). Cloud mencocokkan kartu itu dengan setiap baris varian. Sebuah baris lolos hanya bila **semua digit semua anggota** cocok.
- **Kunci matematikanya:** untuk bit *v* (data) dan *q* (kueri), nilai (v − q)(q − v) + 1 = 1 − (v − q)² bernilai **1 bila v = q** dan **0 bila v ≠ q** (Algoritma 1–2 baris 2–5; `recessive_dominant_mul-in.cpp:31-34`). Keempat kombinasi sudah dicek: (0,0)→1, (0,1)→0, (1,0)→0, (1,1)→1.
- Kueri di kode adalah ciphertext berisi nilai yang sama di 25.000 slot, satu ciphertext per digit per sampel (`readData.h:157-186`). Contoh hard-code: `{1,0, 1,0, 0,1, 0,0, …}`, artinya sampel 1 = 10, sampel 2 = 10, sampel 3 = 01, sisanya 00.

**MUL-IN (Algoritma 1):** kalikan semua indikator kecocokan (2s ciphertext) → 1 bila semua cocok, 0 bila tidak (`recessive_dominant_mul-in.cpp:40`, `EvalMultMany`). Hasil semua blok dijumlahkan dengan `EvalAddMany` (baris 49, dipanggil lewat `sumFilteringResults` di baris 172), lalu semua slot dijumlahkan dengan `EvalSum(…, blockSize)` (baris 55, dipanggil di baris 175). Hasil akhirnya **satu angka: jumlah varian yang lolos**.

**ADD-IN (Algoritma 2):** jumlahkan semua 2s indikator kecocokan (rentang 0..2s), lalu kurangi **2s** → **0 bila semua cocok**, negatif bila tidak (`recessive_dominant_add-in.cpp:40-41`; konstanta `numberOfSamples * 2` di `readData.h:130`). Hasilnya dikalikan vektor acak terenkripsi bernilai 1–1000 (baris 137, 155), lalu **urutan ciphertext blok** diacak (`std::shuffle`, baris 164). Peneliti mendekripsi semua blok dan menghitung slot bernilai 0 (baris 97-105).

> **Bug pseudokode di paper (P-3) [analisis kita]:** Algoritma 2 baris 8 menjumlahkan hasil kedua digit (rentang 0..2s), tetapi baris 9 menulis `SUB(R, E(s))`. Bagian *Require* mendefinisikan E(s) sebagai "encrypted count of samples". Bila diikuti harfiah, varian yang lolos bernilai **s**, bukan 0. **Kode benar**: yang dikurangkan adalah 2s (`readData.h:130`). Jadi pseudokode paper keliru, implementasinya tidak.

**Contoh tangan (ilustrasi):** trio, s = 3, jadi 6 digit; yang dikurangkan = 2s = 6. Kueri resesif: ibu 01, ayah 01, anak 10. Nilai di kolom terakhir adalah nilai **bertanda** seperti yang ditampilkan OpenFHE (secara internal −37 disimpan sebagai *t* − 37; lihat istilah *t* di §2.2).

| Baris varian | Ibu | Ayah | Anak | Indikator per digit | MUL-IN (hasil kali) | ADD-IN (jumlah − 6) | ADD-IN × r (contoh r) |
|---|---|---|---|---|---|---|---|
| A | 01 | 01 | 10 | 1,1,1,1,1,1 | **1** (lolos) | 6 − 6 = **0** | 0 × 37 = **0** (lolos) |
| B | 01 | 00 | 10 | 1,1,1,0,1,1 | 0 | 5 − 6 = −1 | −1 × 37 = **−37** |
| C | 00 | 00 | 00 | 1,0,1,0,0,1 | 0 | 3 − 6 = −3 | −3 × 500 = **−1500** |

MUL-IN memberi peneliti angka **1** (satu varian lolos). ADD-IN memberi peneliti daftar `[0, −37, −1500, …]` (urutan blok diacak), dan peneliti menghitung jumlah nol, yaitu 1.

> **Ketidakcocokan rentang (K10) [analisis kita]:** paper §4.3 menulis nilai "gagal" berada dalam "(−1, 1 − s)". Dari kode, nilai sebelum × *r* adalah bilangan bulat −2s..−1, lalu dikali *r* ∈ [1, 1000].

### 3.3 Filter de novo
- **Analogi:** "semua yang sakit punya salah ketik ini, dan semua yang sehat tidak punya". Pemeriksaan dilakukan **per digit** (sekali untuk bit homozigot, sekali untuk bit heterozigot). Varian lolos bila salah satu dari dua pemeriksaan itu lolos.
- **MUL-IN (Algoritma 3; `denovo_mul-in.cpp:28-58`):** untuk setiap digit, kalikan nilai semua *affected* dengan (1 − nilai) semua *unaffected* (baris 46: `EvalSub(ciphertextNot, …)`), lalu jumlahkan hasil kedua digit (baris 58).
- **ADD-IN (Algoritma 4; `denovo_add-in.cpp:28-59, 170-181`):** untuk setiap digit, jumlahkan nilai *affected* ditambah (1 − nilai) *unaffected*, lalu kurangi (a + u) → 0 bila lolos. Hasil kedua digit **dikalikan** (baris 171), sehingga menjadi 0 bila salah satu digit lolos. Hasil itu dikali vektor acak (baris 172), lalu urutan blok diacak (baris 181).
- **Di kode, a = u = s/2 di-hard-code:** ciphertext indeks `j < numberOfSamples` = affected (`denovo_mul-in.cpp:34`, `denovo_add-in.cpp:34`; `readData.h:241`). Paper tidak menyebut pembagian a/u yang dipakai di eksperimen.

**Contoh tangan (ilustrasi):** affected = 2 anak (P1, P2), unaffected = ibu (M) dan ayah (F), jadi a + u = 4.

| Baris | P1 | P2 | M | F | Digit hom (ADD-IN) | Digit het (ADD-IN) | Hasil kali | × r (contoh r = 37) | Lolos? |
|---|---|---|---|---|---|---|---|---|---|
| D | 01 | 01 | 00 | 00 | (0+0)+(1+1) − 4 = −2 | (1+1)+(1+1) − 4 = 0 | 0 | **0** | ya |
| E | 01 | 01 | 01 | 00 | (0+0)+(1+1) − 4 = −2 | (1+1)+(0+1) − 4 = −1 | 2 | **74** | tidak |

Pada MUL-IN, baris D memberi digit het 1·1·1·1 = 1 dan digit hom 0, sehingga hasilnya 1.

> **[analisis kita]** Karena pemeriksaan "sehat tidak punya" dilakukan per digit, seorang *unaffected* yang **heterozigot** tidak menggagalkan kandidat de novo **homozigot** pada affected (1 − 0 = 1 pada digit hom). Paper tidak membahas kasus ini.

### 3.4 Alur kunci, enkripsi, dan dekripsi antar pihak (paper §4, Gbr. 2, §5.1–5.2)
1. Panitia (*Key Management Committee*) menjalankan DKG → satu kunci publik bersama *pk*, dan tiap anggota memegang *sk_i*.
2. Setiap rumah sakit mengenkripsi data dengan *pk* lalu mengunggahnya ke cloud.
3. Peneliti mengirim kueri terenkripsi (filter resesif/dominan). Kueri ini harus disetujui panitia dulu (§5.4.2).
4. Cloud menghitung filter (MUL-IN atau ADD-IN).
5. Hasil terenkripsi dikirim ke anggota panitia → tiap anggota membuat *partial decryption* → **peneliti** menggabungkannya dan melihat **plaintext** hasil.
6. Daftar kandidat disaring otomatis terhadap basis data mutasi penyakit (contoh ClinVar) untuk membuang temuan insidental (§5.4.3), baru kemudian dirilis ke peneliti.

### 3.5 Model ancaman (paper §5)
- **Panitia:** maksimal t − 1 anggota boleh berkolusi; paper menyebutnya "t-out-of-n" (§5.1).
- **Cloud:** *honest-but-curious*; dilindungi keamanan semantik BFV.
- **Peneliti:** *honest-but-curious*. Penyalahgunaan dicegah dengan **tata kelola**: akses hanya ke keluarga/kohort yang disetujui, kueri direview panitia, kueri satu varian atau satu gen dilarang ("query bundling", wajib genome-wide atau exome-wide), dan temuan insidental disaring (§5.4).
- **Di luar cakupan (§5.4):** serangan *membership inference* atau *uniqueness* terhadap kohort yang disetujui.
- **Yang bocor ke peneliti (§5.3):** MUL-IN membocorkan **jumlah** varian lolos. ADD-IN membocorkan vektor teracak berisi nol (lolos) dan nilai acak (gagal). Paper mengklaim vektor ini "tidak menautkan ke lokasi asli".

---

## 4. Eksperimen dan hasil (hanya angka yang tertulis di paper)

### 4.1 Lingkungan dan parameter

| Hal | Nilai di paper | Lokasi | Nilai di kode |
|---|---|---|---|
| Mesin | Google Cloud high-CPU, 360 vCPU AMD Genoa, 708 GB RAM | §6 | — |
| Skema/pustaka | BFV-RNS via OpenFHE | §6 | `CCParams<CryptoContextBFVRNS>` (`saveData.h:325`) |
| Keamanan | 128-bit | §4.2, §6 | **Tidak diset**. Di fungsi aktif `generateCryptoContext4P` (`saveData.h:324-342`, dipanggil `encrypt.cpp:29`) baris `SetSecurityLevel` tidak ada sama sekali; yang ada hanya cetak `GetSecurityLevel()` (baris 335). Di 2P/8P baris itu dikomentari (`saveData.h:255, 428`). Hasilnya bergantung pada default OpenFHE versi yang mereka pakai **[PERLU VERIFIKASI]** (versi tidak dipatok) |
| Depth | 2 (ADD-IN), 12 (MUL-IN) | §6 | `encrypt.cpp:26` hard-code `multDepth = 12`; README menyuruh mengubahnya manual ke 2 untuk ADD-IN |
| Ring dimension *n* | **tidak ditemukan di paper** | — | `SetRingDim(65536)` (`saveData.h:328`) |
| Plaintext modulus *t* | **tidak ditemukan di paper** | — | `SetPlaintextModulus(7340033)` (`saveData.h:326`) |
| Ciphertext modulus *q* | **tidak ditemukan di paper** | — | Tidak diset; dicetak saat runtime (`log2 q`), tidak ada log di repo |
| Thread | OpenMP, 256 thread | §6 | `omp_set_num_threads(64)` di keempat program; README menyebut `omp_set_num_threads(1)` |
| Anggota panitia | 4 (Tabel 5–6); 2/4/8 (Tabel 7) | §7 | `numberOfParties = 4` (`saveData.h:21`); fungsi 2P/4P/8P tersedia |

**Analisis *t* = 7.340.033 (dikoreksi di v2, K-1) [analisis kita]**
- *t* prima dan *t* ≡ 1 (mod 2·65536), jadi cocok untuk batching dengan *n* = 65536. Setiap ciphertext hanya memakai 25.000 dari 65.536 slot.
- **Dekode bertanda.** OpenFHE mengembalikan nilai `GetPackedValue()` BFV secara **bertanda** di [−(t−1)/2, +(t−1)/2] = **[−3.670.016, +3.670.016]**. Pada t = 1032193, rentang bertanda ini juga yang tercatat di CLAUDE.md §3A.
  - **MUL-IN:** jumlah varian lolos (paling banyak 6,4 juta) memang < *t*, jadi residu tak-bertanda mod *t* tetap unik dan tidak ada informasi yang hilang. Tetapi bila jumlahnya > 3.670.016, `recessive_dominant_mul-in.cpp:97` (dan `denovo_mul-in.cpp:114`) akan **mencetak bilangan negatif**, karena kode tidak mengangkat nilai ke [0, t − 1]. Pada eksperimen mereka (4 sampel acak, kueri sempit) jumlah sebesar itu tidak mungkin tercapai, tetapi rentang aman "tanpa koreksi" adalah ≤ 3.670.016, bukan ≤ 6,4 juta.
  - **ADD-IN resesif/dominan:** |nilai| ≤ 2s · 1000 = 512.000 untuk s = 256, masih di dalam rentang bertanda.
  - **ADD-IN de novo:** hasil kali dua digit bisa mencapai (a+u)² · 1000 = 65.536.000 untuk s = 256, jadi **membungkus** mod *t*. Ini tidak masalah untuk PRISM: Z_t adalah lapangan (*t* prima), sehingga hasil kali faktor tak-nol mod *t* tidak pernah 0. Uji "= 0" tetap benar walaupun nilainya membungkus.
- **Bedanya dengan kita (bukan "pola yang sama" seperti ditulis di v1):** PRISM hanya butuh uji **sama dengan nol**, yang tahan terhadap pembungkusan di lapangan prima. Kita butuh uji **tanda** 𝕀(Z_i ≥ 0), sehingga pembungkusan sekecil apa pun merusak hasil. Karena itu **Guard 2 kita (CLAUDE.md §3A)** jauh lebih ketat daripada sekadar "*t* lebih besar dari nilai maksimum": bila |**q**|, |**x**_i| ≤ w dan a/b tereduksi dengan 0 < a ≤ b, maka −2aw ≤ Z_i ≤ (b−a)w, sehingga **wajib max(2aw, (b−a)w) ≤ (t−1)/2**. Contoh: t = 1032193, w = 500 → a ≤ 516 dan b − a ≤ 1032.

### 4.2 Data
- **Data nyata (§6.1):** eksom 6 pasien *cerebrofaciothoracic dysplasia* (Alanay dkk. 2014, rujukan paper), anotasi VEP (Ensembl 91, hg19), disaring **rare (freq < 5%)** dengan dampak high/moderate.
- **Data timing (§6.2–6.3 + kode):** paper tidak menjelaskan asal datanya. Di kode, data dibuat **acak** dengan `std::rand()` tanpa *seed* (`saveData.h:135-161`): hanya **4 sampel acak + 1 sampel nol** (`sample_c`, semua 00). Untuk 16–256 sampel, berkas ciphertext yang sama dipakai berulang dengan pola yang berbeda per model (lihat K11). Untuk pengukuran waktu FHE ini wajar karena waktu tidak bergantung pada isi data, tetapi ketepatan hasil tidak diuji pada data besar **[analisis kita]**.
- **Ketersediaan data:** abstrak menyebut "the source code and the data used in this work" ada di GitHub, tetapi *Data availability* menulis "No new data were generated or analysed". Repo hanya berisi generator data acak dan `build/experimentData/file.txt` (1 baris). Data pasien tidak ada (wajar).

### 4.3 Hasil (angka persis dari paper)

**Tabel 2 (data nyata, resesif, MUL-IN, "6.4M variant vectors"):**

| Trio | Anggota | #Rare variants | #Revealed variants | Gen | Waktu (menit) |
|---|---|---|---|---|---|
| 1 | Ibu / Ayah / Proband | 860 / 967 / 1053 | 12 | TMCO1, MUC12, UBXN11 | 1,831 |
| 2 | Ibu / Ayah / Proband | 1062 / 906 / 1035 | 7 | TMCO1, MUC12 | 1,827 |

Gen penyebab yang terbukti (TMCO1) ditemukan.

> **Tidak jelas di paper [analisis kita]:** (a) MUL-IN hanya mengembalikan **jumlah** (§4.3, §5.3), tetapi Tabel 2 menampilkan **nama gen** dan "revealed variants". Paper tidak menjelaskan bagaimana identitas varian diperoleh, dan hal yang sama berlaku untuk penyaringan ClinVar di §5.4.3. (b) "6.4M variant vectors" padahal tiap anggota hanya punya ±1.000 varian langka; paper tidak menjelaskannya (kemungkinan diisi sampai 6,4 juta slot, **tidak terverifikasi**).

**Diskusi (§7):**
- ADD-IN vs MUL-IN: hingga **17×** (resesif/dominan) dan **22×** (de novo).
- 1,6 juta varian / 128 sampel (resesif/dominan): ADD-IN **15 s** vs MUL-IN **4 menit 14 s** (254/15 ≈ 16,9 ≈ 17×).
- 6,4 juta varian / 16 sampel (de novo): ADD-IN **1,5 s** vs MUL-IN **33 s** (= 22×).
- Dengan 1024 core, ADD-IN 4096 sampel / 6,4 juta varian: **7,05 menit** (resesif/dominan), **1,65 menit** (de novo).
- Gambar 3: ADD-IN setara dengan 2PC Akgün dkk. 2021 sampai 128 sampel; 2PC lebih baik "beyond 256 samples" (rentang uji 16–256). Setup 2PC: dua server Google Cloud, 44 vCPU, 176 GB, latensi 127 ms, 154 Mbps. Angka per titik **tidak saya baca** dari gambar.

**Tabel 3–4 (jumlah operasi). Simbol:** s = jumlah sampel, a/u = affected/unaffected. **Simbol v tidak didefinisikan di paper**; dari kode, v paling cocok dibaca sebagai jumlah blok, v = numberOfVariants / blockSize.

| Model | Operasi | MUL-IN | ADD-IN |
|---|---|---|---|
| Resesif/dominan | Perkalian | 4s − 1 | 2s + 1 |
| | Penjumlahan | 6s + v − 1 | 8·s |
| De novo | Perkalian | 2a + 2u − 2 | 2 |
| | Penjumlahan | 2u + v | 2a + 4u |

**Cek kedelapan rumus terhadap kode (P-1) [analisis kita]** (`EvalSub` dihitung sebagai penjumlahan; `EvalMultMany`/`EvalAddMany` atas k item = k − 1 operasi):

| # | Rumus paper | Hitungan dari kode | Status |
|---|---|---|---|
| 1 | Res/dom MUL-IN ×: 4s − 1 | per blok: 2s `EvalMult` (baris 33) + (2s − 1) di `EvalMultMany` (baris 40) | ✓ per blok |
| 2 | Res/dom MUL-IN +: 6s + v − 1 | per blok: 2s × (2 `EvalSub` + 1 `EvalAdd`) = 6s (baris 31-34); lintas blok: `EvalAddMany` atas v blok = v − 1 (baris 49/172) | ⚠ **satuan campuran**: 6s per blok + (v − 1) lintas blok; operasi per blok tidak dikali v; rotasi/penjumlahan di dalam `EvalSum` (baris 55) tidak dihitung |
| 3 | Res/dom ADD-IN ×: 2s + 1 | per blok: 2s `EvalMult` + 1 × r (baris 155) | ✓ per blok |
| 4 | Res/dom ADD-IN +: 8s | per blok: 6s + (2s − 1) `EvalAddMany` (baris 40) + 1 `EvalSub` (baris 41) = 8s | ✓ per blok |
| 5 | De novo MUL-IN ×: 2a + 2u − 2 | per blok: 2 × `EvalMultMany` atas (a + u) item = 2(a + u − 1) (`denovo_mul-in.cpp:56-57`) | ✓ per blok |
| 6 | De novo MUL-IN +: 2u + v | per blok: 2u `EvalSub` (baris 46) + 1 `EvalAdd` (baris 58) = 2u + 1; lintas blok: v − 1 → total 2u + v | ⚠ **satuan campuran** (sama dengan #2); `EvalSum` tidak dihitung |
| 7 | De novo ADD-IN ×: 2 | per blok: digit × digit (baris 171) + × r (baris 172) | ✓ per blok |
| 8 | De novo ADD-IN +: 2a + 4u | per blok: 2u `EvalSub` + 2(a + u − 1) `EvalAddMany` (baris 56-57) + 2 `EvalSub` (baris 58-59) = 2a + 4u | ✓ per blok |

Kesimpulan: 6 dari 8 rumus cocok **per blok**. Dua rumus penjumlahan MUL-IN menjumlahkan biaya per blok dengan biaya lintas blok tanpa mengalikan biaya per blok dengan v. Karena itu Tabel 3–4 sebaiknya dibaca sebagai "biaya satu blok (+ agregasi akhir)", bukan biaya total. Kedalaman MUL-IN resesif kira-kira 1 + ⌈log₂ 2s⌉ (6 untuk s = 16, 10 untuk s = 256), masih di bawah depth 12 ✓.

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

Komunikasi (§7): unggah satu kali per institusi **805 MB untuk 6,4 juta varian**, lalu unduh hasil.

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
- **Lisensi:** repo **tidak punya berkas LICENSE**. Paper-nya CC BY 4.0, tetapi kodenya tidak berlisensi eksplisit, jadi jangan menyalin kodenya.
- **Riwayat:** `git log -S MultipartyKeyGen` hanya menemukan commit terakhir `f67470a` (2025-07-29). Artinya kode multipihak/threshold baru masuk sehari sebelum tanggal revisi paper (Revised 2025 Jul 30). Sisa versi *single-key* masih terlihat di komentar `recessive_dominant_add-in.cpp:186` (`//PrivateKey<DCRTPoly> sk = readSecretKey("/key-private.txt");`).

### 5.2 Peta berkas → fungsi → bagian paper

| Berkas:baris | Fungsi | Paper |
|---|---|---|
| `saveData.h:17-21` | Konstanta: `DATAFOLDER=/dev/shm/experimentData`, `numberOfSamples=16`, `numberOfVariants=1600000`, `blockSize=25000`, `numberOfParties=4` | §6 |
| `saveData.h:135-207` | `generateData`, `generateSamples`: genotipe acak {10, 01, 00} untuk 4 sampel + `sample_c` semua 00 | tidak dijelaskan |
| `saveData.h:209-246` | `encryptVCFData`: tiap digit → `MakePackedPlaintext` per 25.000 varian → `Encrypt(pk)` → serialisasi | §4.1–4.2 |
| `saveData.h:324-419` | `generateCryptoContext4P`: parameter BFV + DKG 4 pihak + kunci mult/sum bersama | §5.2 |
| `saveData.h:248-321`, `421-521` | Versi 2 pihak dan 8 pihak | Tabel 7 |
| `readData.h:108-154` | Ciphertext konstanta 1, 2s (`:130`), s (de novo) | E(1), E(s), E(a+u) |
| `readData.h:157-186` | `getQuery`: kueri contoh hard-code | Q[i] Algoritma 1–2 |
| `readData.h:188-202` | `getRandomVector`: acak 1–1000 (`mt19937`) | E(r) Algoritma 2, 4 |
| `readData.h:204-229` / `231-263` | Daftar berkas sampel resesif-dominan / de novo | — |
| `recessive_dominant_mul-in.cpp:22-55, 133-175` | Filter + jumlah blok + `EvalSum` | Algoritma 1 |
| `recessive_dominant_add-in.cpp:22-45, 149-164` | Filter + × r + shuffle | Algoritma 2 |
| `denovo_mul-in.cpp:21-62` | Filter de novo | Algoritma 3 |
| `denovo_add-in.cpp:21-67, 168-181` | Filter de novo + digit × digit + × r + shuffle | Algoritma 4 |
| `*:getResult` (mis. `recessive_dominant_mul-in.cpp:60-81`) | `MultipartyDecryptLead` (pihak 1) + `MultipartyDecryptMain` (pihak lain) + `MultipartyDecryptFusion` | §5.2 |

### 5.3 Cara mereka memanggil OpenFHE
- **Operasi:** `EvalSub`, `EvalAdd`, `EvalMult` (ct × ct), `EvalMultMany`, `EvalAddMany`, `EvalSum(ct, blockSize)`. **Tidak ada pemanggilan `EvalRotate` langsung.** Rotasi hanya terjadi di dalam `EvalSum`, dan kuncinya dibuat lewat `EvalSumKeyGen` / `MultiEvalSumKeyGen`.
- **DKG / kunci bersama (`saveData.h:350-389`):**
  1. `KeyGen()` untuk pihak 1, lalu `MultipartyKeyGen(pk sebelumnya)` berantai untuk pihak 2, 3, 4. *pk* terakhir = kunci bersama.
  2. Kunci relinearisasi bersama: `KeySwitchGen` → `MultiKeySwitchGen` (per pihak) → `MultiAddEvalKeys` (berantai) → `MultiMultEvalKey` (per pihak) → `MultiAddEvalMultKeys` → `InsertEvalMultKey`.
  3. Kunci penjumlahan bersama: `EvalSumKeyGen` → `MultiEvalSumKeyGen` → `MultiAddEvalSumKeys` → `InsertEvalSumKey`.
- **Dekripsi:** Lead/Main/Fusion dengan **semua** `numberOfParties` kunci (`recessive_dominant_mul-in.cpp:204-208`).

### 5.4 Cara menjalankan (menurut README; tidak saya jalankan)
`cd build && cmake -DWITH_INTEL_HEXL=ON DWITH_NTL=ON [sic: kurang "-" di README.md:30] -DWITH_TCM=ON -DWITH_OPENMP=ON .. && make`, lalu `./encrypt`, lalu program filter. Atur `numberOfSamples`/`numberOfVariants` di `saveData.h` dan `multDepth` di `encrypt.cpp`.

### 5.5 Kecocokan dan ketidakcocokan kode vs paper [analisis kita, dari membaca saja; tidak diuji]

| # | Temuan | Bukti |
|---|---|---|
| K1 | **Threshold t-of-n di paper vs N-of-N di kode.** Paper §5.1–5.2 menyebut t-out-of-n dan "at least t members". Kode memakai rantai `MultipartyKeyGen` (kunci aditif) dan dekripsi dengan **semua** pihak; tidak ada pemanggilan pembagian kunci Shamir. Satu anggota offline akan menghentikan dekripsi. | `saveData.h:352-355`; `recessive_dominant_mul-in.cpp:204-208` |
| K2 | **Paper menyebut dirinya "single-key" di §2.1** ("unlike PRISM's single-key model … practical single-key FHE framework"), bertentangan dengan §1/§5 (threshold). Kemungkinan sisa revisi; riwayat commit mendukung dugaan ini (§5.1). | paper §2.1; `git log -S MultipartyKeyGen` |
| K3 | **DKG disimulasikan dalam satu proses**: semua *sk_i* dibuat di satu program lalu disimpan sebagai berkas di `/dev/shm`. Waktu dan komunikasi DKG tidak diukur. | `saveData.h:393-401`; `encrypt.cpp` tanpa timer |
| K4 | **Shuffle ADD-IN hanya mengacak urutan ciphertext blok** (64 blok untuk default 1,6 juta varian; 128 untuk 3,2 juta; 256 untuk 6,4 juta), bukan slot di dalam blok. Indeks varian di dalam blok (0–24.999) tetap. Klaim §5.3 "tidak menautkan ke lokasi asli" hanya berlaku sebagian. Shuffle dilakukan cloud, jadi bila cloud berkolusi dengan peneliti, lokasi terbuka. | `recessive_dominant_add-in.cpp:162-164`; `denovo_add-in.cpp:179-181` |
| K5 | **Vektor acak *r* dibuat sekali dan dipakai untuk semua blok.** Slot ke-j di semua blok dikali *r_j* yang sama, dengan *r* ∈ [1, 1000]. Nilai gagal = −k·r (k = jumlah digit tak cocok, ≤ 2s). Akibatnya rasio antarblok pada slot yang sama membocorkan rasio k. REV11 menambahkan: FPB (gcd) nilai-nilai di slot j lintas blok kemungkinan besar langsung memulihkan *r_j*. Ini bukan *masking* yang seragam. | `recessive_dominant_add-in.cpp:137, 155`; `denovo_add-in.cpp:154, 172`; `readData.h:188-202` |
| K6 | **Kemungkinan *data race*:** `push_back` ke `std::vector` di dalam `#pragma omp parallel for` (hasil filter, daftar kunci, *partial decryption*). Ini perilaku tak terdefinisi di C++. | mis. `recessive_dominant_mul-in.cpp:65-73, 88-91, 133-139, 203-206` |
| K7 | **CMakeLists merujuk berkas lama** (`main.cpp`, `main2.cpp`, `denovo.cpp`, `denovo2.cpp`) yang sudah di-rename, sehingga build apa adanya kemungkinan gagal. README menjalankan `./recessive_dominant_add-in.cpp` (berkas `.cpp`, bukan biner) dan menulis `DWITH_NTL=ON` tanpa `-`. | `CMakeLists.txt:51-55`; `README.md:30, 37-42` |
| K8 | **Waktu "filtering" termasuk membaca ciphertext dari disk** (RAM-disk `/dev/shm`) di dalam loop. | `recessive_dominant_mul-in.cpp:30` |
| K9 | **Thread 64 di kode vs 256 di paper vs 1 di README.** | `README.md:25`; §4.1 |
| K10 | **Rentang nilai ADD-IN** di paper "(−1, 1 − s)" vs kode −2s..−1 sebelum × r. **Pseudokode Algoritma 2 baris 9 mengurangi E(s), seharusnya E(2s)**; kode benar (2s). | §3.2; `readData.h:130` |
| K11 | **Pemakaian ulang berkas sampel berbeda per model** (data acak juga tidak di-*seed*, `saveData.h:144`). **Resesif/dominan** (`getSampleFilenames`, `readData.h:204-229`): sampel 1–4 = `sample_1..4`; sampel ≥ 5 semuanya `sample_5` = `sample_c` (semua 00) (`readData.h:214-220`). **De novo** (`getSampleFilenamesDeNovo`, `readData.h:231-263`): setengah pertama (affected, 1..s/2) memakai `sample_1..4` bergiliran (`k % 4`, baris 241-250); setengah kedua (unaffected) semuanya `sample_5` (baris 251-253). Pembagian **a = u = s/2** di-hard-code. | lihat kolom kiri |
| K12 | **Keamanan 128-bit tidak diset eksplisit**: tidak ada sama sekali di fungsi aktif 4P; dikomentari di 2P/8P. | `saveData.h:324-342, 255, 428` |
| ✓ | Rumus filter, depth 2/12, BFV-RNS, dan Lead/Main/Fusion **cocok** dengan paper. Jumlah operasi Tabel 3–4: 6/8 cocok per blok, 2 rumus bersatuan campuran (§4.3). | §3, §4.3 |

---

## 6. Kelebihan dan keterbatasan

**Kelebihan (klaim paper, didukung angka di paper):**
- Kode terbuka dan rumus sederhana.
- Hasil eksak (BFV bilangan bulat, bukan CKKS).
- Satu cloud tanpa interaksi selama komputasi.
- Bekerja pada data pasien nyata (TMCO1 ditemukan) dan skala jutaan varian.
- Trade-off MUL-IN vs ADD-IN diukur jelas (Tabel 5–7).
- Kunci dibagi ke panitia, sehingga tidak ada pemegang kunci tunggal.

**Keterbatasan (dinyatakan paper):** ciphertext ADD-IN besar (sampai 805 MB); 2PC lebih baik di atas 256 sampel; serangan membership/uniqueness di luar cakupan; pola pewarisan kompleks = rencana ke depan.

**Keterbatasan (analisis kita):**
- Privasi terhadap peneliti bergantung pada **tata kelola**, bukan kriptografi.
- Keluaran = **plaintext ke peneliti** (jumlah atau vektor nol/acak), bukan 1 bit.
- Tidak ada analisis kebocoran untuk kueri berulang dan tidak ada Query Budget.
- t-of-n tidak terimplementasi (K1).
- *Masking* ADD-IN lemah (K4, K5).
- Tidak ada **noise flooding / smudging** eksplisit di kode. Analoginya: sebelum menyerahkan "potongan pembukaan", tiap pemegang kunci menambahkan derau acak besar agar potongan itu tidak membocorkan anak kuncinya. Apakah *partial decryption* OpenFHE versi mereka sudah melakukannya dengan cukup: **[PERLU VERIFIKASI]**.
- Isu **IND-CPA^D** belum dibahas. IND-CPA^D adalah keamanan bila penyerang juga melihat hasil dekripsi yang sah; pada FHE eksak/threshold, hasil dekripsi itu bisa membocorkan noise lalu kunci. Isu ini dibahas Cheon dkk. (CCS 2024) dan Checri dkk. (CRYPTO 2024), CLAUDE.md §4 #10.
- Parameter *n*/*t*/*q* tidak dilaporkan di paper; DKG tidak diukur; data timing acak dan diulang.
- Inkonsistensi teks: K2, Tabel 2 vs MUL-IN, dan Algoritma 2 baris 9.

---

## 7. Hubungan dengan riset @avip

### 7.1 Yang sama (dan bedanya yang halus)
- BFV eksak di OpenFHE (C1 kita: OpenFHE, Q17 di `research_management/STATUS.md`).
- Kunci kolektif tanpa *trusted dealer* (J1: 3-of-3 aditif, yaitu pola N-of-N yang sama dengan kode PRISM).
- Domain penyakit langka, data VCF.
- **Pemilihan *t* (dikoreksi di v2):** kedua proyek harus memilih *t* sesuai rentang keluaran, tetapi syaratnya **tidak sama**. PRISM cukup memastikan uji "= 0" tidak tertukar; di lapangan prima ini tahan terhadap pembungkusan. Kita butuh uji tanda, sehingga wajib Guard 2: max(2aw, (b−a)w) ≤ (t−1)/2 dengan dekode bertanda (lihat §4.1).

### 7.2 Yang berbeda

| Aspek | PRISM | Riset kita |
|---|---|---|
| Pertanyaan | Varian **mana** (per lokus) yang mengikuti pola pewarisan dalam satu keluarga/kohort? | Pasien **mana** yang mirip dengan pasien kueri (himpunan banyak lokus)? |
| Arah slot SIMD | Slot = varian (lokus); sampel = ciphertext terpisah | Slot = lokus satu pasien; ⟨**q**, **x**_i⟩ via rotasi |
| Fungsi | Kesamaan genotipe per digit + AND/OR | Jaccard tanpa pembagian Z_i = (a+b)⟨**q**,**x**_i⟩ − a(\|**q**\|+\|**x**_i\|) ≥ 0 |
| Uji akhir | Sama dengan nol (tahan pembungkusan) | Tanda (butuh Guard 2) |
| Depth | 2 (ADD-IN) / 12 (MUL-IN) | 1 |
| Rotasi | Hanya `EvalSum` | 12 `EvalRotate(+2^k)` + 1 automorfisme 16383 (L = 8192) |
| Keluaran | Plaintext jumlah atau vektor nol/acak ke peneliti | 1 bit (Mode A/B) via Enc2Share + MP-SPDZ (J1) |
| Kunci (kode) | N-of-N aditif, 2/4/8 pihak | C1 single-key; J1 3-of-3 aditif; J2 t-of-M |
| Kebocoran | Tata kelola; tanpa kuantifikasi | Query Budget B + counting bound (J1) |
| Data | Eksom 6 pasien + data acak | 1000G chr22 v5b (REAL) + spike-in ClinVar (SYNTHETIC) |
| Definisi "langka" | freq < 5% (VEP) | MAF dilipat < 1% (CLAUDE.md §3B) |

**Automorfisme 16383 (istilah):** analoginya, menukar dua baris rak laci sekaligus. Secara teknis, slot BFV untuk *n* = 8192 tersusun sebagai matriks 2 × 4096; automorfisme Galois X → X^{16383} (= 2n − 1) menukar kedua baris, sehingga setelah 12 rotasi kolom slot 0 memuat jumlah seluruh 8192 slot (CLAUDE.md §3C).

### 7.3 Yang bisa kita pakai/pelajari (tanpa menyalin kode; hanya pola API)
- **WP4 (C1, OpenFHE):**
  - Pola serialisasi ciphertext/kunci (`Serial::SerializeToFile`, `SerializeEvalMultKey`) untuk mengukur ukuran byte.
  - Pemisahan program enkripsi vs evaluasi.
  - `EvalSum` sebagai pembanding rotasi manual kita.
- **Pelajaran negatif untuk WP4:**
  - Setel `SetSecurityLevel` secara eksplisit dan catat log₂ *q*.
  - Pakai *seed* RNG.
  - Hindari `push_back` di dalam `omp parallel for`.
  - Pisahkan waktu I/O dari waktu komputasi.
  - Laporkan *n*/*t*/*q*.
  - **Dekode hasil sebagai nilai bertanda dan periksa Guard 2 sebelum menafsirkan tanda Z_i.**
- **J1 (multiparty):**
  - Urutan pembuatan kunci bersama (§5.3) adalah templat langsung untuk 3-of-3 CKG di OpenFHE C++. Padanan nama API di openfhe-python **[PERLU VERIFIKASI]**.
  - Kunci rotasi bersama untuk +2^k dan automorfisme 16383 diperlukan untuk kita; PRISM hanya membuat kunci `EvalSum`, jadi fungsi multipartynya harus dicari sendiri **[PERLU VERIFIKASI]**.
  - Tabel 7 (dekripsi 2→8 pihak) bisa menjadi pembanding kualitatif. Angka itu berlaku untuk *n* = 65536 dan ukuran hasil mereka, jadi **jangan dibandingkan langsung**.
- **Yang tidak bisa diambil:** Lead/Main/Fusion PRISM menghasilkan **plaintext** untuk satu pihak. Untuk J1 kita butuh **Enc2Share** (Mouchet dkk. PoPETs 2021 §4.7, CLAUDE.md §4 #10) dengan *noise flooding*, sehingga tiap rumah sakit memegang *share*, bukan plaintext.

### 7.4 Yang tidak boleh kita klaim
- Jangan klaim "pertama memakai threshold BFV/DKG OpenFHE untuk penyakit langka": PRISM sudah melakukannya.
- Jangan klaim C1 single-key "lebih privat" dari PRISM. **C1 justru lebih lemah**: pemegang kunci tunggal bisa mendekripsi Z_i dan data (CLAUDE.md §7, 2026-11-12).
- Jangan klaim PRISM "single-key" (meskipun §2.1 mereka menulis begitu). Klaim yang aman: **implementasi publik (commit `f67470a`) memakai N-of-N; tidak ada t-of-n terimplementasi; keluaran plaintext ke peneliti; tidak ada analisis kebocoran kueri berulang**.
- Jangan klaim "lebih cepat dari PRISM": fungsi, data, dan mesinnya berbeda (360 vCPU vs i5-9400 di `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`).

### 7.5 Koreksi yang disarankan untuk dokumen kanonik kita (perlu persetujuan @avip; Antigravity yang mengedit; tidak diubah oleh catatan ini)
1. **CLAUDE.md §3B Tier 3 (baris 55) dan MASTER §5A (baris 111)** menulis spike-in ClinVar k = 20 penetransi 70–100% "**Following PRISM**". PRISM **tidak** melakukan spike-in ClinVar; ClinVar hanya disebut sebagai saringan temuan insidental (§5.4.3). Atribusi ini sebaiknya dihapus.
2. **MASTER §3 Paper 1 (baris 48), SLR-EN §1(a), dan SLR-ID §1(a)** menulis PRISM menyingkat Threshold FHE sebagai "TFHE". Kata "TFHE" **tidak ada** di teks HTML paper (pencarian saya). REV11 juga memeriksa keempat gambar dan tidak menemukannya.
3. **MASTER §3 (baris 48)** menggambarkan ADD-IN sebagai "summing variant values for affected samples and 1 − val for unaffected". Itu hanya ADD-IN **de novo**; ADD-IN resesif/dominan menjumlahkan indikator kecocokan genotipe per digit.
4. **Rujukan "Threshold BFV" / "Threshold FHE" untuk PRISM** (CLAUDE.md §4 #1, MASTER §3): sebaiknya ditambah catatan bahwa implementasi publiknya N-of-N (K1).

---

## 8. Glosarium singkat
- **VCF:** *Variant Call Format*, berkas daftar varian per sampel.
- **Alel / REF / ALT / multialelik:** versi huruf di satu posisi / versi kamus / versi lain / lebih dari satu versi lain.
- **Eksom:** bagian genom pengode protein.
- **VEP / Ensembl / hg19:** alat anotasi efek varian / basis data genom / genom referensi GRCh37.
- **Proband:** pasien indeks (anak sakit) dalam keluarga.
- **Kohort:** kelompok sampel yang diteliti bersama.
- **MPC:** komputasi bersama oleh beberapa pihak atas potongan data rahasia.
- **Honest-but-curious (semi-honest):** mengikuti protokol tetapi mencoba menyimpulkan informasi.
- **BFV-RNS:** BFV dengan representasi angka berbasis **CRT** (*Chinese Remainder Theorem*: satu bilangan besar disimpan sebagai sisa bagi beberapa bilangan prima kecil), sehingga lebih cepat (Bajard dkk.).
- **Plaintext modulus *t* / dekode bertanda:** "ukuran jam" pesan; OpenFHE menampilkan pesan di [−(t−1)/2, +(t−1)/2].
- **Ring dimension *n*:** jumlah slot (di PRISM 65.536) sekaligus parameter keamanan.
- **Multiplicative depth:** berapa kali perkalian berantai yang muat sebelum noise terlalu besar.
- **Relinearisasi:** memadatkan ciphertext hasil perkalian kembali ke ukuran normal memakai kunci evaluasi.
- **EvalSum:** menjumlahkan semua slot dalam satu ciphertext (memakai rotasi di dalamnya).
- **Automorfisme Galois (16383):** permutasi slot; 16383 menukar dua baris slot pada *n* = 8192.
- **Lead / Main / Fusion:** tiga langkah dekripsi multipihak OpenFHE (pihak pemimpin, pihak lain, penggabungan).
- **Noise flooding / smudging:** menambahkan derau acak besar pada potongan dekripsi agar tidak membocorkan kunci.
- **IND-CPA^D:** keamanan bila penyerang juga melihat hasil dekripsi yang sah.
- **MUL-IN / ADD-IN:** resep yang banyak perkalian / banyak penjumlahan.
- **Query bundling:** aturan PRISM yang melarang kueri satu varian atau satu gen.
- **Temuan insidental:** penyakit lain yang ikut terlihat tetapi tidak diminta pasien.
- **Enc2Share (kita):** mengubah ciphertext menjadi *share* aditif tanpa membuka nilainya.

## 9. Pertanyaan untuk Sensei (opsional)
1. Apakah rumah sakit Jepang (IRUD) lebih membutuhkan filter per-lokus gaya PRISM, pencarian pasien mirip (kita), atau keduanya sebagai dua tahap?
2. Apakah kita perlu menyediakan mode "PRISM-like" di J1 sebagai baseline fungsional, atau cukup perbandingan kualitatif?
3. Apakah kelemahan t-of-n PRISM (kode N-of-N) layak disebut di paper kita, atau cukup ditulis netral ("implementasi publik memakai N-of-N")?
4. Untuk J1 dengan *M* = 3, apakah perlu juga mengukur waktu dan komunikasi DKG (PRISM tidak melaporkannya)?

---

## 10. Tanggapan review (REV11 → v2)

| Temuan | Keputusan | Diterapkan di | Catatan |
|---|---|---|---|
| **K-1** dekode bertanda & Guard 2 | **Diterima** (dengan nuansa) | §2.2 (*t*), §3.2 (contoh −37), §4.1 (analisis *t*), §7.1, §7.2 (baris "Uji akhir"), §7.3 | Nuansa: kalimat v1 "tidak membungkus modulo *t*" benar untuk residu tak-bertanda, dan tidak ada informasi yang hilang (bisa diangkat ke [0, t−1]). Yang keliru adalah tampilan bertanda di kode PRISM dan, lebih penting, penyamaan dengan Guard 2. Saya tambahkan analisis bahwa uji "= 0" PRISM tahan pembungkusan di lapangan prima (de novo ADD-IN bahkan membungkus mod *t*), sedangkan uji tanda kita tidak. |
| **P-1** cek 8 rumus Tabel 3–4 | **Diterima** | §4.3 (tabel cek 8 rumus), K-✓ | Hitungan sendiri cocok dengan REV11: 6/8 per blok, 2 bersatuan campuran; v dibaca sebagai jumlah blok (tafsiran, karena paper tidak mendefinisikan v). |
| **P-2** K11 per pola | **Diterima** | §3.3, §4.2, K11 | Dicek di `readData.h:204-263`. |
| **P-3** Algoritma 2 baris 9 E(s) vs E(2s) | **Diterima** | §3.2 (kotak bug), K10, §6 | Dicek di teks Algoritma 2 dan `readData.h:130`. |
| **P-4** istilah bahasa sederhana | **Diterima** | §2.1 (MPC), §2.2 (VCF, alel/REF/ALT, multialelik, eksom, VEP/hg19, proband, kohort, *t*, relinearisasi, honest-but-curious), §6 (flooding, IND-CPA^D), §7.2 (automorfisme), §8 | — |
| **M-1** Markdown judul Tabel 3–4 | **Diterima** | §4.3 | Bold bersarang dihapus. |
| **M-2** baris `EvalAddMany` | **Diterima** | §3.2 | Baris 49, dipanggil di 172; `EvalSum` baris 55, dipanggil di 175. |
| **M-3** 64/128/256 blok | **Diterima** | K4 | — |
| **M-4** K12 di fungsi 4P | **Diterima** | §4.1, K12 | Default OpenFHE 1.6.1 menurut REV11 = `HEStd_128_classic`; tetap [PERLU VERIFIKASI] karena versi PRISM tidak dipatok. |
| **M-5** kutipan "t-of-n" §7.5 | **Diterima** | §7.5 butir 4 | Ditulis ulang tanpa frasa yang terkesan mengutip dokumen kita. |
| **M-6** `[sic]` README | **Diterima** | §5.4, K7 | — |
| **M-7** Mouchet §4 #10, "sampai", TFHE di gambar | **Diterima** | §7.3, §4.3, §7.5 butir 2 | Pemeriksaan gambar dikreditkan ke REV11 (saya sendiri tidak membuka gambar). |
| Narasi REV11: kolom × r di tabel de novo | **Diterima** | §3.3 | — |
| Tambahan REV11: gcd memulihkan *r_j* | **Diterima sebagai catatan** | K5 | Dikreditkan ke REV11; tidak saya uji. |

**Tidak ada temuan yang ditolak.**

---
*Diperiksa terhadap: teks PMC12512125 (seluruh §1–§8, Algoritma 1–4, Tabel 1–7) dan kode commit `f67470a` (semua berkas, 1.907 baris), plus `git log -S MultipartyKeyGen`. Hitungan tangan dan batas rentang di §3–§4 dicek dengan aritmetika Python kecil di scratchpad.*
