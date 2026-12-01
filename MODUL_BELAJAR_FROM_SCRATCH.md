# MODUL BELAJAR DARI NOL (ZERO-TO-HERO):
## Privacy-Preserving Similar-Patient Search on Genomic Data

> Disinkronkan 2026-11-25 (SYNC2 revisi Q23/P4 OpenFHE): Koreksi audit sitasi WP3 & perbaikan tinjauan Claude REV10 (Sav 2022 Patterns, Bataa 2024 cmb.2023.0050, profil kinerja nyata FAMHE/SQUiD/SF-Relate/Namazi/PrivGenDB/Saleem, verifikasi kuartil Scopus [PERLU VERIFIKASI], pemisahan QI/GI-attack). Faktual Guard 2 per CLAUDE.md §3A, MAF dilipat/referensi, Enc2Share (menggantikan nama PCKS), catatan Teorema 1.

*(Disusun Khusus untuk Background Kriptografi Klasik [AES/RSA] menuju Genomic Security, FHE, MPC, LSH & ZKP — Tersinkronisasi Penuh dengan `CLAUDE.md`)*

> **Daftar File Visual Pendukung di Folder Ini (`C:\Users\ubvip\Documents\1 okadai\doctoral`):**
> 1. `figures/Genomic_Data_Funnel_From_3Billion_to_8192_FHE.png` — Visualisasi penyaringan data DNA dari 3,08 miliar huruf hingga 8.192 slot vektor biner FHE (Kotak 1 & Kotak 2).
> 2. `figures/FHE_Genomic_Encryption_Pipeline.png` — Visualisasi 7 langkah enkripsi dan komputasi kemiripan pasien di atas FHE (Kotak 1 s/d Kotak 7).

---

# BAGIAN 0: BEDAH TUNTAS KOTAK 1 & KOTAK 2 (DARI 3 MILIAR HURUF DNA MENJADI VEKTOR BINER `0` DAN `1`)
*(Rangkuman Utuh dari Seluruh Tanya-Jawab Fundamental Biologi & Struktur Data Genomik)*

Sebelum masuk ke rumus kriptografi, bagian ini merangkum secara utuh dan berurutan seluruh jawaban atas pertanyaan mendasar mengenai bagaimana data biologis manusia yang sangat besar diubah menjadi deretan angka `0` dan `1` yang siap dienkripsi.

![Diagram Penyaringan Data Genomik 3 Miliar ke 8192 Slot FHE](figures/Genomic_Data_Funnel_From_3Billion_to_8192_FHE.png)

---

### 0.1. Berapa Jumlah Pasti Huruf DNA Manusia? Apakah Pas 3.000.000.000?
- **Angka 3 Miliar adalah pembulatan** agar mudah disebut.
- Jumlah pastinya menurut standar referensi terbaru (**GRCh38 / hg38** atau **T2T-CHM13**) adalah sekitar **3.088.269.832 ($\approx 3,08$ miliar) huruf** untuk **1 set genom (haploid)**.
- Karena setiap manusia mewarisi **1 set dari Ayah** dan **1 set dari Ibu**, di dalam setiap sel tubuh manusia sebenarnya terdapat sepasang untai DNA ($\approx 6,17$ miliar huruf). Dalam komputasi genomik, 1 set urutan dari Nomor Urut `1` sampai `3.088.269.832` dijadikan sistem koordinat standar.
- **Analogi Buku:** Bayangkan Buku Resep Manusia yang memiliki **3.088.269.832 nomor halaman/kotak huruf**, di mana setiap kotak hanya boleh diisi oleh salah satu dari 4 huruf basa nitrogen: **A** (*Adenine*), **C** (*Cytosine*), **G** (*Guanine*), atau **T** (*Thymine*).

---

### 0.2. Apa Itu "Kamus Referensi" (GRCh38)? Dari Mana Asalnya & Bagaimana Yakin Itu Mewakili Mayoritas Manusia?
Saat mesin laboratorium membaca DNA pasien, mesin tidak langsung tahu mana yang mutasi tanpa pembanding. Pembanding standar dunia tersebut bernama **Human Reference Genome (GRCh38 / hg38)** yang dikelola oleh *Genome Reference Consortium*.

1. **Sejarah Awal (20–60 Pendonor):**
   Saat *Human Genome Project* selesai tahun 2003, buku referensi awal memang disusun dari gabungan DNA sekitar 20–60 pendonor anonim sebagai "Titik Nol".
2. **Validasi Modern pada Jutaan Manusia (*1000 Genomes Project*, *ToMMo jMorp*, & *gnomAD*):**
   Setelah teknologi *Next-Generation Sequencing* (NGS) menjadi murah, para ilmuwan memetakan DNA dari:
   - **2.504 orang** dari 26 populasi dunia (*1000 Genomes Project*, termasuk **104 orang Jepang di Tokyo [JPT]**),
   - **54.000+ orang Jepang** di database **ToMMo jMorp (54KJPN)**,
   - Lebih dari **800.000 hingga 1.000.000+ manusia** lintas benua di database **gnomAD** (*Genome Aggregation Database*) dan **UK Biobank**.
3. **Kesimpulan Statistik & Definisi Varian Langka ($\text{MAF} < 1\%$):**
   - Huruf yang dimiliki oleh mayoritas umat manusia ($>99\%$ populasi) ditetapkan sebagai **`REF` (Normal = `0`)**, sedangkan huruf minoritas ditetapkan sebagai **Varian/Mutasi `ALT` (`1`)**.
   - **Penting untuk Step 0 Riset Kita:** Karena sampel publik JPT hanya berjumlah $N = 104$ orang ($208$ kromosom haplotipe), frekuensi $< 1\%$ di dalam sampel JPT saja berarti paling banyak hanya 2 salinan alel (*singleton/doubleton*). Oleh sebab itu, status **"Varian Langka ($\text{MAF} < 1\%$)"** didefinisikan dengan frekuensi minor dilipat $\min(f, 1-f) < 0,01$ (di mana INFO/EAS_AF dan AF berasal dari sampel 1000G yang sama sehingga bukan referensi eksternal independen; referensi independen = gnomAD v2.1.1 [analisis sensitivitas] atau ToMMo jMorp 54KJPN [belum diunduh])—atau $\text{MAC} \in \{1,\dots,4\}$ ($\text{MAF}_{\text{JPT}} \le 2\%$) bila diuji mandiri pada file VCF JPT—ditambah penyisipan (*planting*) $k=20$ varian patogenik langka dari **ClinVar / MGeND**.

---

### 0.3. Mengapa 99,9% Huruf DNA Sama Persis di Halaman yang Sama pada Semua Manusia?
Jika kita membandingkan DNA dua manusia secara acak dari nomor halaman `1` sampai `3.088.269.832`, maka **99,9% ($\approx 3.083.000.000$ halaman) berisi huruf yang sama persis di lokasi halaman yang sama** karena kombinasi 2 alasan ilmiah:
1. **Alasan 1 — Titik Vital / *Purifying Selection* ($\approx 5\% - 10\%$ dari genom):**
   Bagian ini mengatur mesin dasar sel, jantung, dan otak. Jika terjadi mutasi yang merusak di titik ini (*Lethal Mutation*), janin **gagal berkembang sejak fase awal embrio**. Akibatnya, semua manusia yang berhasil lahir dan hidup **pasti memiliki huruf yang 100% identik** di titik-titik vital ini.
2. **Alasan 2 — Warisan Leluhur yang Sama & Penyalinan DNA yang Akurat ($\approx 90\%$ sisanya):**
   Seluruh manusia modern berasal dari leluhur yang sama dan mesin penyalin DNA sangat akurat, sehingga miliaran halaman lainnya belum berubah sejak zaman nenek moyang manusia. Karena 99,9% halaman ini sama pada semua orang, komputer **mengabaikannya**.

---

### 0.4. Membedakan 0,1% Titik Variasi (SNP): Variasi Normal (*Benign*) vs. Mutasi Penyakit (*Pathogenic*)
Di luar 99,9% halaman yang sama tadi, terdapat sekitar **0,1% ($\approx 4 \text{ hingga } 5 \text{ juta}$ halaman per orang)** yang hurufnya berbeda dari Kamus Referensi, disebut **SNP (*Single Nucleotide Polymorphism*)**.
1. **Variasi Fisik Normal (*Benign SNP* — $>98\%$ dari SNP):** Hanya membedakan warna mata, rambut lurus/ikal, atau golongan darah. Tidak dipakai untuk mencari penyakit langka.
2. **Titik Mutasi Penyakit (*ClinVar / MGeND Panel*):** Titik SNP langka yang terbukti secara klinis dan molekuler memicu penyakit genetik langka. Terdaftar resmi dengan kode internasional **`rsID`** di database **ClinVar** (AS) dan **MGeND** (Jepang).

---

### 0.5. Apa Arti "5 Halaman" di Gambar vs. Angka `8.192` dan `100.000`?
1. **Formulir Kuesioner Standar (Urutan Alamat Wajib Fix):**
   Seluruh rumah sakit ($H_1, H_2, H_3$) menyepakati daftar urutan alamat halaman SNP penyakit yang **100% sama persis** sepanjang $L$ slot (misal $L = 4.096$ atau $8.192$ titik). Lima angka `[1, 0, 1, 1, 0]` di gambar hanyalah **5 slot pertama** yang diperbesar agar bisa dihitung langsung dengan mata.
2. **Mengapa Wadah FHE Berukuran Persis `8.192` ($2^{13}$)?**
   Angka `8.192` berasal dari **syarat matematika Lattice FHE** ($\mathcal{R}_q = \mathbb{Z}_{q_{\text{mod}}}[X]/(X^n + 1)$), di mana algoritma *Number Theoretic Transform* (NTT) mewajibkan derajat polinomial $n$ berupa perpangkatan dua ($n = 2^{13} = 8.192$ slot, yang diorganisasikan sebagai matriks $2 \times 4.096$).
3. **Bagaimana Jika Panel Penyakit Ada `100.000` Titik atau Ditemukan Titik Baru?**
   - Untuk $L = 100.000$ titik SNP, data cukup dibagi ke dalam **13 wadah (*batches*) FHE** ($13 \times 8.192 = 106.496$ slot, sisa slot kosong diisi angka `0` / *zero-padding*).
   - Jika ditemukan titik mutasi penyakit baru di masa depan, cukup ditambahkan ke slot kosong berikutnya (*Append-Only*).

---

# BAGIAN 1: GAMBARAN BESAR & MASALAH UTAMA (THE BIG PICTURE)

Bayangkan **Rumah Sakit 1 ($H_1$)** memiliki pasien anak dengan penyakit genetik langka. Dokter ingin mencari apakah di **Rumah Sakit 2 ($H_2$)** atau **Rumah Sakit 3 ($H_3$)** ada pasien dengan mutasi DNA langka yang serupa.
- **Mengapa Tidak Bisa Pakai AES atau RSA?** Karena AES dan RSA tidak bisa menghitung kemiripan di atas data yang sedang terenkripsi (*Cloud Server* harus membuka kunci terlebih dahulu, yang berarti membocorkan DNA pasien).
- **Solusi Kita:** Menggunakan **Multiparty / Threshold Homomorphic Encryption (BFV/BGV)** yang dipadukan dengan **Komite Rumah Sakit MPC (`MP-SPDZ`)**.

---

# BAGIAN 2: RUMUS KEMIRIPAN PASIEN (JACCARD SIMILARITY & NOTASI STANDAR)

Dalam seluruh kode dan naskah makalah kita, digunakan **notasi standar tunggal** berikut:
- **Vektor Pasien Kueri $\mathbf{q} \in \{0,1\}^L$:** Misalnya $[1, 0, 1, 1, 0]$ $\rightarrow$ jumlah mutasi aktif $|\mathbf{q}| = 3$.
- **Vektor Pasien Database $\mathbf{x}_i \in \{0,1\}^L$:** Misalnya $[1, 1, 0, 1, 0]$ $\rightarrow$ jumlah mutasi aktif $|\mathbf{x}_i| = 3$.
- **Irisan (*Inner Product*):** $\langle \mathbf{q}, \mathbf{x}_i \rangle = \sum_{j=1}^L q_j x_{i,j} = 1(1) + 0(1) + 1(0) + 1(1) + 0(0) = \mathbf{2}$.
- **Gabungan (*Union*):** $|\mathbf{q} \cup \mathbf{x}_i| = |\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle = 3 + 3 - 2 = \mathbf{4}$.
- **Rumus Jaccard Similarity ($J$):**
  $$J(\mathbf{q}, \mathbf{x}_i) = \frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} = \frac{2}{4} = \mathbf{0,50}$$

---

# BAGIAN 3: ENKRIPSI DATA GENOM DENGAN FHE (KOTAK 3 S/D KOTAK 6)

![Alur 7 Langkah Enkripsi Genomik dengan FHE](figures/FHE_Genomic_Encryption_Pipeline.png)

### 3.1. Pembangkitan Kunci Kolektif Tanpa *Trusted Dealer* (CKG / DKG)
Berbeda dengan sistem kriptografi terpusat yang memakai satu "Key Authority", pada sistem multi-rumah sakit kita (**Step 1**):
- **Tidak ada *Key Authority* tunggal!** Komite rumah sakit ($H_1, H_2, H_3$) menjalankan protokol **Collective / Distributed Key Generation (CKG/DKG)** untuk membentuk satu Kunci Publik Bersama $pk$.
- Kunci rahasia $s$ terpecah menjadi bagian-bagian rahasia $s_1, s_2, s_3$ di masing-masing rumah sakit ($s = s_1 + s_2 + s_3$), sehingga tidak ada satu pun rumah sakit atau server cloud yang bisa mendekripsi data seorang diri!

### 3.2. Evaluasi *Inner Product* & *Row-Swap* di Dalam FHE (Step 4)
1. Saat menghitung $\langle \mathbf{q}, \mathbf{x}_i \rangle$ di atas *ciphertext* BFV/BGV berderajat $n = 8.192$, struktur `BatchEncoder` membagi $8.192$ slot menjadi matriks **2 baris $\times$ 4.096 kolom**.
2. Oleh karena itu, setelah mengalikan slot demi slot (`EvalMult(ct_q, ct_x)`), *Cloud Server* melakukan **$\log_2(4096) = 12$ kali rotasi kolom (`EvalRotate(+2^k, k=0..11)` [12 kunci rotasi positif, bukan 24] + `EvalAdd`) ditambah 1 kali rotasi pertukaran baris via automorfisme Galois (`EvalAutomorphism(2n − 1 = 16383)`, karena `EvalRotateRows` tidak ada di OpenFHE 1.6.1)** agar **Slot 0** berisi hasil penjumlahan utuh dari seluruh $8.192$ slot (terverifikasi di OpenFHE 1.6.1 [SYNTHETIC, OFHE1 v2])!

### 3.3. Solusi *Cross-Multiplication Score Offset* $Z_i$ & Dua Guard Keamanan (Gap 1 — Multiplicative Depth = 1)
Untuk menguji apakah kemiripan Jaccard melewati ambang batas rasional $\tau = \frac{a}{b}$ (dengan bilangan bulat positif $a, b \in \mathbb{Z}^+$, misalnya $\frac{a}{b} = \frac{1}{2}$), kita mengalikan silang penyebutnya sehingga operasi pembagian hilang sepenuhnya:
$$\frac{\langle \mathbf{q}, \mathbf{x}_i \rangle}{|\mathbf{q}| + |\mathbf{x}_i| - \langle \mathbf{q}, \mathbf{x}_i \rangle} \ge \frac{a}{b} \iff Z_i = (a + b)\,\langle \mathbf{q}, \mathbf{x}_i \rangle - a\,(|\mathbf{q}| + |\mathbf{x}_i|) \ge 0$$
- **Guard 1 (Mencegah Bug Vektor Kosong $0/0$):** Kueri dan rekam wajib memiliki minimal 1 mutasi aktif ($1 \le |\mathbf{q}|, |\mathbf{x}_i| \le w_{\max} = 500$). Jika kedua vektor kosong ($|\mathbf{q}|=0, |\mathbf{x}_i|=0$), Jaccard $0/0$ tidak terdefinisi namun $Z_i = 0$ akan menghasilkan bit `1` palsu. Dengan syarat $|\mathbf{q}| \ge 1$, maka jika irisan $\langle \mathbf{q}, \mathbf{x}_i \rangle = 0$, nilai $Z_i = -a(|\mathbf{q}| + |\mathbf{x}_i|) \le -a < 0$ pasti bernilai negatif (menghasilkan bit `0`).
- **Guard 2 (Mencegah *Modular Wrap-Around*):** Kita menetapkan **`plain_modulus` default $t = 1.032.193$** (rentang bertanda $[-516.096, +516.096]$). Dengan $|\mathbf{q}|, |\mathbf{x}_i| \le w$ dan rasio $a/b$ tereduksi ($0 < a \le b$), rentang ekskursi offset adalah $-2aw \le Z_i \le (b-a)w$. Syarat mutlak pencegahan *modular wrap-around* adalah $\max(2aw, (b-a)w) \le (t-1)/2$ (lihat `CLAUDE.md` §3A; klaim lama bahwa $t = 1.032.193$ mencegah *wrap-around* untuk sembarang $a/b$ telah dikoreksi per review Codex 2026-11-24, karena untuk $\tau$ sangat kecil dengan $b-a \ge 1033$ [misalnya $\tau = 1/1034$, di mana $(b-a)w = 1033 \times 500 = 516.500 > 516.096$], $(b-a)w$ melampaui $(t-1)/2$). Untuk $t = 1.032.193$ dan $w = 500$, nilai $a \le 516$ dan $b-a \le 1032$ aman; untuk $t = 65.537$ dan $w = 500$, $\tau = 1/20$ aman sedangkan $\tau = 1/100$ gagal.

Pada contoh kita ($a=1, b=2, \langle \mathbf{q}, \mathbf{x}_i \rangle = 2, |\mathbf{q}|=3, |\mathbf{x}_i|=3$):
$$Z_i = (1 + 2)(2) - 1(3 + 3) = 6 - 6 = \mathbf{0} \ge 0 \implies b_i = \mathbf{1} \text{ (MATCH!)}$$
Seluruh perhitungan $\llbracket Z_i \rrbracket$ di sisi *Cloud Server* hanya membutuhkan **Multiplicative Depth = 1**!

---

# BAGIAN 4: MENGAPA SKOR TIDAK BOLEH DIBUKA & BAGAIMANA KOMITE RS MENGEKSTRAKSI 1 BIT? (STEP 5–7)

### 4.1. Bahaya Merilis Skor Kemiripan atau $Z_i$ (Serangan *Linkage Disequilibrium*)
Jika nilai $Z_i$, jumlah irisan $\langle \mathbf{q}, \mathbf{x}_i \rangle$, atau skor persentase didekripsi langsung kepada dokter, penyerang dapat mengirim kueri berulang yang diubah 1 lokus demi 1 lokus dan memanfaatkan matriks korelasi **Linkage Disequilibrium (LD)** (*Saleem, Cicek, & Sav, Bioinformatics 2025, `btaf273`, `doi:10.1093/bioinformatics/btaf273`*) untuk merekonstruksi genom pasien di database.

### 4.2. Jembatan *Noise-Flooded Decryption-to-Shares* & Komite MPC (`edaBits`)
Bagaimana cara mengecek apakah $Z_i \ge 0$ tanpa membuka angka $Z_i$ dan tanpa memakai "Key Authority" tunggal?
1. **Step 5 (*Noise-Flooded Distributed Decryption-to-Shares* / Enc2Share, Mouchet PoPETs 2021 §4.7):**
   *Cloud Server* mengirimkan *ciphertext* skalar $\llbracket Z_i \rrbracket$ kepada **Komite Rumah Sakit ($H_1, H_2, H_3$)**. Alih-alih mendekripsi menjadi angka terbuka, setiap rumah sakit $H_m$ menyuntikkan derau pelindung statistik (**Noise Flooding** $\sigma_{\text{flood}} \ge 2^{40} \cdot \sigma_{\text{RLWE}}$ sebagai parameter proyek [CLAUDE.md §3D], menerapkan teknik *smudging* pada protokol Enc2Share (*Mouchet et al., PoPETs 2021 §4.7*)) dan menghasilkan pecahan rahasia aditif (*additive secret shares*):
   $$[Z_i]_1 + [Z_i]_2 + [Z_i]_3 \equiv Z_i \pmod t$$
   Tidak ada satu pun rumah sakit yang mengetahui nilai $Z_i$!
2. **Step 6 (Ekstraksi Tanda 1-Bit di *MP-SPDZ* via `edaBits`):**
   Komite rumah sakit menjalankan sirkuit perbandingan ringan menggunakan **`edaBits`** (*Escudero et al., CRYPTO 2020*; *Keller, ACM CCS 2020*) di dalam **MP-SPDZ** hanya pada 1 angka skalar yang sudah dipecah tadi untuk mengekstrak bit tanda:
   $$b_i = \mathbb{I}(Z_i \ge 0) \in \{0, 1\}$$
   Sistem mendukung **2 Mode Output 1-Bit**:
   - **Mode A (Cohort Existence — 1 Bit per Kueri):** Komite menghitung gerbang OR *oblivious* $B_{\text{OR}} = \bigvee_{i=1}^N b_i \in \{0,1\}$ (1 bit total untuk seluruh database).
   - **Mode B (Per-Patient Flag — 1 Bit per Pasien Target):** Komite mengeluarkan $b_i \in \{0,1\}$ (1 bit informasi tentang pasien $\mathbf{x}_i$).
3. **Step 7 (Anggaran Kueri Klinis $B$ & Rasio Entropi Genomik Tersisa yang Rigorous):**
   Dengan membatasi setiap dokter pada **Query Budget $B = 10\text{ hingga }20$ kueri**, identitas entropi kondisional Shannon ($\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{H(\mathbf{X}_i)}$) menjamin bahwa pada panel varian langka 1-*ciphertext* ($L = 8.192$, $\text{MAF} < 1\%$, entropi $H(\mathbf{X}_i) \approx 370–655\text{ bit}$), minimal **$94,6\%–99,2\%$ entropi varian langka pasien tetap tersembunyi** (dan **$\ge 98,0\%$** hingga $B = 500$ kueri pada panel eksome penuh $L = 100.000$ SNP). *(Catatan: angka 94,6%–99,2% dan $\ge 98,0\%$ adalah counting bound $I \le B$ saja, bukan jaminan empiris penuh; review Codex 2026-11-15).*

---

# BAGIAN 5: TANTANGAN SKALA BIOBANK & MULTI-RUMAH SAKIT (TAHUN 2 — C2 & J2 Q1 [PERLU VERIFIKASI])

1. **Masalah Pencarian Linier $\mathcal{O}(N)$ pada Ratusan Ribu Pasien (Gap 4 — Target C2):**
   Pada Tahun 2, kita merancang **Oblivious MinHash LSH Blocking** dengan *static dummy bucket padding* ($B_{\max}$) agar waktu pencarian menjadi sub-linier tanpa membocorkan pola akses *bucket*.
2. **Skalabilitas Federasi $M$ Rumah Sakit Lintas WAN (Gap 5 — Target J2 Q1 [PERLU VERIFIKASI]):**
   Menggabungkan $M = 3\text{ hingga }10$ rumah sakit dengan skema **$t$-of-$M$ Threshold BFV** (ukuran *ciphertext* tetap konstan $\mathcal{O}(1)$) serta modul **Private Variant Set Alignment** untuk menyelaraskan daftar SNP antar-rumah sakit.

---

# BAGIAN 6: MENGANTISIPASI KLIEN JAHAT (*MALICIOUS CLIENT*) DENGAN ZKP (TAHUN 3 — J3-B Q1 [PERLU VERIFIKASI])

Bagaimana jika pengirim kueri adalah penyerang aktif (*Malicious Adversary*) yang sengaja memasukkan angka bukan `0` dan `1` (misalnya memasukkan `[999999, 0, 0, ...]` ke dalam *ciphertext* $\llbracket \mathbf{q} \rrbracket$) untuk mengisolasi 1 lokus SNP tertentu?
- **Solusi Tahun 3 (J3-B Q1 [PERLU VERIFIKASI]):** Kita mengintegrasikan **Lattice-Based Zero-Knowledge Proof of Ciphertext Well-Formedness (ZK-PoK)**. Sebelum kueri diproses, klien wajib melampirkan bukti matematis $\pi$ yang membuktikan bahwa setiap slot $q_j \in \{0,1\}$ (memenuhi $q_j(q_j - 1) = 0$) dan jumlah mutasi $|\mathbf{q}|$ berada dalam batas biologis wajar $[w_{\min}, w_{\max}]$ **tanpa membocorkan isi kueri $\mathbf{q}$ sedikit pun!**
