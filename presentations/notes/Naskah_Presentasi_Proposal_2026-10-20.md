# Progress Report Presentation — Tuesday, October 20, 2026

**Research Title:** Encrypted Similar-Patient Search for Rare Disease  
**Presenter:** @avip  
**Affiliation:** Graduate School of Environmental, Life, Natural Science and Technology · Okayama University  
**Focus of Today's Presentation:** Complete Research Plan from the Ground Up — Background, Deep-Dive of 3 Core Journals & Research Gap, System Architecture, How BFV Cryptography Works on Genomic Data (Concrete Example), Public Japanese Dataset (JPT) & Ecosystem Mapping, Preliminary TenSEAL Test, and Next Steps.

---

## Struktur Urutan Slide (9 Slides — Sangat Runtut & Mudah Dipahami Sensei)

1. **Slide 1:** Judul, Visi Riset, & Latar Belakang Klinis (Mengapa Penyakit Langka Butuh Pencarian Lintas RS?)
2. **Slide 2:** Masalah Privasi Genomik (Ancaman Re-identifikasi, *Beacon Attack*, & Peran *Post-Quantum*)
3. **Slide 3:** Bedah Detail 3 Jurnal Utama (*PRISM 2025*, *FAMHE 2021 / Geva 2023*, *Gong et al. 2025*)
4. **Slide 4:** Sintesis *Research Gap*, *Novelty Positioning*, & 3 *Research Questions* (RQ1–RQ3)
5. **Slide 5:** Data Genomik Publik & Peta Ekosistem Jepang (Alur FASTQ $\to$ VCF, *1000 Genomes JPT*, *MGeND*, *jMorp*, & *IRUD Okayama Univ. Hospital*)
6. **Slide 6:** Teknik Kriptografi yang Dipakai & Cara Menerapkannya pada Data Genomik (Ilustrasi Visual Langkah-demi-Langkah)
7. **Slide 7:** Arsitektur Sistem Multi-Rumah Sakit & Urutan 7 Langkah Protokol (Step 1–7)
8. **Slide 8:** Hasil Eksplorasi Awal (*Preliminary Single-Key Test* pada 104 Orang Jepang JPT $\times$ 4.096 SNP dengan TenSEAL BFV)
9. **Slide 9:** Rencana Evaluasi (*Evaluation Matrix*) & Langkah Kerja Selanjutnya (*Next Steps* Menuju Protokol Penuh)

---

## SLIDE 1: Title, Research Vision, & Clinical Background

### Konten Slide (Bahasa Inggris untuk Tampilan Slide)
* **Title:** Encrypted Similar-Patient Search for Rare Disease
* **Subtitle:** Privacy-Preserving Multi-Hospital Genotype Similarity Search with 1-Bit Decision Release
* **Clinical Motivation (Why Rare Disease?):**
  * **Scattered Patients (Data Silos):** Rare genetic diseases affect a very small number of patients. Most hospitals hold zero or only 1–2 cases, which is insufficient to confirm a clinical diagnosis.
  * **Cross-Institution Matching:** A doctor treating an undiagnosed rare-disease patient needs to search across other hospitals to ask: *"Do you have a patient with a similar rare mutation profile?"*
* **Core Research Goal:**
  * Hospitals keep patient genomes **encrypted** under a joint public key.
  * A committee of hospitals jointly decrypts **only a 1-bit answer (`1 = Similar`, `0 = Not Similar`)**.
  * Our work measures the **computational cost** and the **information leakage** of doing so.

### Penjelasan Sederhana untuk Sensei (Pegangan Anda)
* Dokter penyakit langka di satu rumah sakit tidak punya cukup pasien pembanding. Mereka perlu mencari pasien dengan mutasi serupa di rumah sakit lain, tetapi hukum privasi melarang pertukaran file DNA mentah.
* Solusi kita: setiap rumah sakit mengenkripsi data DNA pasiennya, lalu komite rumah sakit bersama-sama hanya membuka **1 bit jawaban ("Mirip / Tidak Mirip")** tanpa pernah membuka isi DNA maupun skor kemiripannya.

---

## SLIDE 2: Genomic Privacy Threats & Problem Statement

### Konten Slide
* **1. Genomes are Permanent and Familial:**
  * A leaked genome **cannot be revoked or changed**, and it automatically exposes biological relatives (parents, siblings, children).
* **2. Even "Yes/No" Answers Leak Under Repeated Queries (Beacon Attacks):**
  * **Shringarpure & Bustamante (*AJHG* 2015):** Showed that standard genomic beacons (answering *Yes/No* per variant) allow patient re-identification in **250 queries** ($N=65$ individuals, $95\%$ power) or $\sim 5,000$ queries ($N=1,000$).
  * **von Thenen et al. (*Bioinformatics* 2019):** Exploited **Linkage Disequilibrium (LD)** correlations between variants, reducing the attack to **only 5 queries** for $95\%$ confidence ($50\times$ fewer queries)!
* **3. Post-Quantum Role (RLWE Lattice Cryptography):**
  * Lattice-based (**RLWE**) homomorphic encryption naturally resists future quantum attacks (*"Harvest Now, Decrypt Later"*).
  * *Clear Positioning:* Post-quantum resistance is a built-in property of RLWE; our claimed contribution is the **application, cost benchmark vs. MPC, and leakage analysis**.

---

## SLIDE 3: Deep-Dive Breakdown of the 3 Core Reference Journals

![Breakdown of 3 Main Journals & Research Gap](figures/1_literature_gap_positioning.svg)

### Konten Slide: Breakdown 3 Jurnal Utama

#### 1. **PRISM** — *Akkaya, Erdoğmuş, & Akgün (Bioinformatics, Vol. 41, Issue 10, Oct 2025, `btaf468`)*
* **Judul:** *"PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption"*
* **Teknik & Kelebihan:** Menggunakan **Threshold BFV (OpenFHE)** dengan *Distributed Key Generation (DKG)* tanpa *trusted dealer*, serta teknik **`MUL-IN` & `ADD-IN`** (mengubah logika penyaringan menjadi penjumlahan integer, $17\times$–$22\times$ lebih cepat).
* **Keterbatasan / Gap:** Hanya untuk **penyaringan pewarisan Mendel lokus-demi-lokus (*locus-by-locus Mendelian inheritance filtering*: *recessive / dominant / de novo* pada trio keluarga maupun kohort kasus/kontrol — memeriksa apakah lokus tunggal yang persis sama dimiliki bersama oleh sampel terdampak). **Tidak bisa** menghitung kemiripan himpunan multi-lokus berpasangan (*Jaccard similarity*) antar-pasien lintas rumah sakit dan tidak mengeluarkan keputusan ambang batas 1-bit.

#### 2. **FAMHE & Geva et al.** — *Froelicher et al. (Nature Comm. 2021) & Geva et al. (PNAS 2023)*
* **Judul:** *"Truly privacy-preserving federated analytics for precision medicine with multiparty homomorphic encryption"*
* **Teknik & Kelebihan:** Membangun fondasi **Multiparty Homomorphic Encryption (MHE)** antar-rumah sakit dengan *Collective Key Generation (CKG)* dan **Noise Flooding (Smudging Lemma, $\sigma_{\text{flood}} \ge 2^{40}$)** di Lattigo & OpenFHE.
* **Keterbatasan / Gap:** Dirancang untuk **statistik populasi makro** (kurva survival *Kaplan-Meier*, regresi *Cox*, GWAS). **Tidak menangani** pencarian kemiripan pasien individu pada varian langka dan mendekripsi kurva agregat (bukan 1-bit).

#### 3. **Gong et al.** — *Gong, Wang, Zhu, et al. (IEEE TDSC, Vol. 22, Nov–Dec 2025)*
* **Judul:** *"Enabling Efficient and Privacy-Preserving Sequence Similarity Query on Encrypted Genomes"*
* **Teknik & Kelebihan:** Menggunakan **Searchable Symmetric Encryption (SSE)** dan indeks pohon **GE-Tree** di satu server cloud (*single-cloud*) untuk pencarian kemiripan sublinear $O(\log M)$.
* **Keterbatasan / Gap:** Menggunakan **kunci simetris tunggal (*single-owner*)** yang tidak bisa dipakai antar-rumah sakit independen, serta **membocorkan *access pattern*, *search pattern*, dan skor jarak** kepada server cloud.

---

## SLIDE 4: Research Gap Synthesis, Novelty, & 3 Research Questions

### Tabel Sintesis Research Gap

| Aspek | **PRISM** (*Bioinformatics* 2025) | **FAMHE / Geva** (*Nat. Comm.* 21 / *PNAS* 23) | **Gong et al.** (*IEEE TDSC* 2025) | **Riset Kita (Proposed PhD Work)** |
| :--- | :--- | :--- | :--- | :--- |
| **Model Institusi & Kunci** | Multi-party Threshold BFV (DKG) | Multi-hospital Threshold MHE (CKG) | Single-owner Symmetric Key (SSE) | **Multi-Hospital Committee ($t$-of-$n$ Threshold BFV/BGV)** |
| **Fungsi Utama Klinis** | Mendelian Trio (Ayah-Ibu-Anak) | Statistik Populasi (GWAS / Survival) | Sequence Edit-Distance Search | **Cross-Hospital Similar-Patient Search (Jaccard)** |
| **Kebocoran Evaluasi Server** | Nol (FHE penuh) | Nol (FHE penuh) | **Bocor** (*Access & Search Pattern* di pohon) | **Nol** (Evaluasi SIMD FHE penuh tanpa bocor indeks) |
| **Output yang Didekripsi** | Vektor mask kandidat varian | Kurva survival / statistik agregat | Daftar ID pasien & skor jarak | **Murni 1 Bit (`1 = Mirip`, `0 = Tidak`) + Query Budget** |
| **Evaluasi vs MPC & Beacon** | Tidak ada | Dibandingkan untuk GWAS | Tidak ada | **Fair Benchmark vs MP-SPDZ + Analisis Leakage Beacon** |

### Tiga Pertanyaan Riset (RQ1–RQ3)
1. **RQ1 (Boolean Threshold Query & Cost vs. MPC):** Bisakah komite rumah sakit $t$-of-$n$ menjawab kueri pasien mirip di atas vektor genotipe terenkripsi dengan hanya merilis **1 bit**, dan berapa biayanya dibanding baseline **MPC (MP-SPDZ)**?
2. **RQ2 (Leakage & Query Budget Control):** Apa yang bocor dari kueri 1-bit yang diulang-ulang, dan sejauh mana **Query Budget $B$** membatasinya?
3. **RQ3 (Stretch Extension — dipilih di Bulan ke-12):** Salah satu dari: *dynamic committee*, *lattice proofs of correctness*, atau *machine learning on encrypted data*.

---

## SLIDE 5: Genomic Data Pipeline & Japanese Rare-Disease Ecosystem

![Dataset Strategy & Evaluation Plan](figures/3_dataset_and_experimental_plan.svg)

### 1. Bagaimana Data Genomik Diolah (Dari Sampel Darah ke Vektor Biner `0/1`)
* **Pipeline Bioinformatika:**
  $$\text{Darah Pasien} \xrightarrow{\text{Sequencing}} \text{FASTQ }(\sim 100\text{ GB}) \xrightarrow{\text{Alignment}} \text{BAM} \xrightarrow{\text{Variant Calling}} \text{VCF }(\sim 1\text{ GB}, 4\text{–}5\text{ juta baris}) \xrightarrow{\text{Filter}} \text{Vektor Biner } \{0,1\}^m$$
* **Apa itu Varian (SNP) di File VCF?**
  * Selisih DNA pasien terhadap genom referensi (`GRCh38`). Mayoritas varian bersifat jinak (*benign*).
  * Untuk penyakit langka, kita menyaring (**Filter Funnel**): **SNP Biallelic berkualitas tinggi** $\to$ **Frekuensi Alel Populasi Langka ($\text{MAF} < 1\%$)** $\to$ **Bukti Patogenik (ClinVar / MGeND)**.
  * Setiap posisi varian diubah menjadi angka biner:
    * **`1` (Carrier):** Pasien membawa varian (`0/1` heterozigot atau `1/1` homozigot varian).
    * **`0` (Normal/Ref):** Pasien tidak membawa varian (`0/0`).

### 2. Data Publik yang Kita Gunakan & Peta Ekosistem Data Jepang
* **Mengapa Populasi Jepang membutuhkan Rujukan Lokal?** Frekuensi varian genetik sangat dipengaruhi garis keturunan (*ancestry bias*). Varian yang terlihat langka di Eropa bisa jadi umum di Jepang.
* **Peta Sumber Data Genomik Jepang yang Sudah Kita Petakan:**

| Nama Database | Fungsi Utama | Peran dalam Riset Kita |
| :--- | :--- | :--- |
| **1000 Genomes — JPT (104 Orang Tokyo)** | Data VCF publik terbuka (104 individu sehat Jepang). | **Data Uji Teknis Tahap Awal (Step 0):** Bebas izin etik, satu populasi homogen (mengontrol bias *ancestry*). |
| **jMorp / ToMMo (54KJPN)** | Frekuensi alel referensi khusus populasi Jepang ($54.000+$ orang). | Rujukan frekuensi alel lokal Jepang (pengganti `gnomAD` untuk populasi Jepang). |
| **MGeND (Medical Genomics Japan Variant DB)** | Database varian patogenik klinis dari RS di Jepang (setara **ClinVar** versi Jepang). | Sumber daftar varian penyakit langka untuk ditanam (*synthetic signature*) pada data JPT. |
| **IRUD (Initiative on Rare & Undiagnosed Diseases)** | Jaringan nasional penyakit langka & tak terdiagnosis Jepang (**Okayama University Hospital adalah salah satu RS Hub resmi!**). | Target kolaborasi **Data Klinis Riil** di Tahun ke-2/3 setelah izin komite etik (IRB) keluar. |
| **JGA / NBDC & BioBank Japan** | Repositori genomik akses terkontrol nasional Jepang. | Kandidat pengajuan data terkontrol jika diperlukan untuk ekspansi J3. |

---

## SLIDE 6: Cryptographic Technique & How It Works on Genomic Data (Sensei-Friendly Guide)

![How BFV Works on Genomic Data](figures/4_genomic_to_fhe_visual_guide.svg)

### 1. Mengapa Memilih Skema **BFV / BGV** (Berbasis Lattice RLWE)?
* Kita membandingkan 4 skema *Homomorphic Encryption* (HE):
  * **BFV / BGV (Pilihan Kita):** Bekerja pada **bilangan bulat eksak (*exact modular integers*)**, mendukung penjumlahan dan perkalian *ciphertext*, serta tahan komputer kuantum (RLWE). Sangat cocok karena hitungan jumlah mutasi yang sama harus **100% eksak tanpa galat pembulatan**.
  * **CKKS:** Untuk bilangan desimal/aproksimasi (cocok untuk *Machine Learning*, tetapi ada *approximation noise* yang bisa membuat keputusan ambang batas $d=0$ meleset).
  * **Paillier:** Hanya bisa menjumlahkan (*additive HE*), **tidak bisa mengalikan** dua *ciphertext* (`ct_A × ct_B`) untuk mencari irisan mutasi.

### 2. Cara Menerapkan Enkripsi BFV pada Vektor Genomik (Contoh Konkret 4 Tahap)
Misalkan kita punya $m = 4.096$ posisi varian SNP pada Kromosom 22. Perhatikan 6 posisi pertama:
* **Tahap 1 — Vektor Biner Pasien (Plaintext di Masing-Masing RS):**
  * **Pasien Kueri $A$ (di RS A):** `[ 1, 0, 1, 1, 0, 0, ..., 0 ]` $\to$ Total mutasi aktif $|A| = 3$.
  * **Pasien Target $B$ (di RS B):** `[ 1, 1, 0, 1, 0, 0, ..., 0 ]` $\to$ Total mutasi aktif $|B| = 3$.
  * *(Secara kasatmata, keduanya sama-sama memiliki mutasi di posisi ke-1 dan ke-4, sehingga irisan $ip = \langle A, B \rangle = 2$).*
* **Tahap 2 — Pengemasan SIMD (*SIMD Slot Packing*, `poly_modulus_degree = 8192`):**
  * Alih-alih mengenkripsi 4.096 posisi satu per satu menjadi 4.096 file enkripsi, teknik **SIMD Batching** memasukkan seluruh 4.096 angka `0/1` milik satu pasien ke dalam **1 amplop polinomial terenkripsi (*ciphertext*)** berkapasitas 8.192 slot (ukuran $\approx 422\text{ KB}$):
    $$\text{ct}_A = \text{Enc}_{pk}(1, 0, 1, 1, 0, 0, \dots), \quad \text{ct}_B = \text{Enc}_{pk}(1, 1, 0, 1, 0, 0, \dots)$$
* **Tahap 3 — Perkalian Slot & Penjumlahan Rotasi di Server (Tanpa Membuka Enkripsi):**
  1. **Perkalian Slot-demi-Slot (`EvalMult`):** Server mengalikan $\text{ct}_A \times \text{ct}_B$. Karena $1 \times 1 = 1$ dan sisanya $0$, slot yang bernilai $1$ hanyalah posisi di mana **kedua pasien sama-sama punya mutasi**:
     $$\text{ct}_{\text{mult}} = \text{Enc}_{pk}(1\times 1, \; 0\times 1, \; 1\times 0, \; 1\times 1, \; 0\times 0, \; 0\times 0) = \text{Enc}_{pk}(1, 0, 0, 1, 0, 0, \dots)$$
  2. **Penjumlahan Geser/Rotasi (`EvalRotate` + `EvalAdd`):** Menggunakan *Galois Keys*, server menggeser dan menjumlahkan isi slot sebanyak $\log_2(4096) = 12$ kali lipatan hingga **Slot ke-0** berisi total penjumlahan seluruh slot:
     $$\text{ct}_{ip} = \text{Enc}_{pk}(\text{Slot } 0: \mathbf{2}, \dots) \quad \longrightarrow \quad \text{Irisan } ip = 2 \text{ (Masih Terenkripsi!)}$$
* **Tahap 4 — Rumus Kemiripan Tanpa Pembagian (*Division-Free Jaccard*) & Dekripsi 1-Bit:**
  * Dua metrik kemiripan yang hanya butuh tambah & kali:
    1. **Hamming Distance** (untuk uji teknis dasar): $\text{Hamming}(A,B) = |A| + |B| - 2\cdot ip$.
    2. **Jaccard Similarity** (target utama penyakit langka karena sensitif terhadap irisan mutasi langka):
       $$J(A,B) = \frac{ip}{|A| + |B| - ip} \ge \frac{p}{q} \iff d = (p+q)\cdot ip - p\cdot(|A| + |B|) \ge 0$$
  * Untuk contoh di atas dengan ambang kemiripan $\frac{p}{q} = \frac{1}{2}$ ($50\%$):
    $$d = (1 + 2)\cdot(2) - 1\cdot(3 + 3) = 6 - 6 = 0 \ge 0 \implies \text{Bit } b = \mathbf{1} \text{ (Pasien Mirip!)}$$

---

## SLIDE 7: Multi-Hospital System Architecture & 7-Step Protocol Flow

![System Architecture & 7-Step Protocol Flow](figures/2_system_architecture_and_protocol_flow.svg)

### Urutan 7 Langkah Protokol Terenkripsi (Sesuai Dokumen Research Plan)
1. **Step 1 (Collective Key Generation):** Komite rumah sakit ($H_1, H_2, H_3$) membangkitkan **kunci publik gabungan ($pk$)**; tiap rumah sakit hanya memegang potongan kunci rahasia ($s_i$).
2. **Step 2 (Hospital Vector Encryption):** Tiap rumah sakit mengenkripsi vektor biner pasiennya dengan BFV/BGV menggunakan *SIMD slot packing*.
3. **Step 3 (Query Encryption):** Dokter mengenkripsi vektor pasien kueri di bawah kunci gabungan $pk$ yang sama.
4. **Step 4 (Homomorphic Inner Product & Score Offset $d$):** Server mengalikan slot demi slot, menjumlahkan slot lewat rotasi untuk mendapat $ip$, lalu membentuk *score offset* $\text{ct}_d = (p+q)\,\text{ct}_{ip} - p(\text{ct}_{|a|}+\text{ct}_{|b|})$ pada **multiplicative depth = 1**.
5. **Step 5 (Encrypted Comparison $d \ge 0 \to 1\text{ Bit}$):** Membandingkan $d$ terhadap $0$ untuk menghasilkan 1 bit terenkripsi. *(Di rencana riset, ini dicatat sebagai tantangan terbuka yang dimitigasi dengan desain **Hybrid FHE-to-MPC** menggunakan secret shares + MP-SPDZ, dan di-benchmark sebagai bagian dari RQ1).*
6. **Step 6 ($t$-of-$n$ Threshold Decryption with Noise Flooding):** Minimal $t$ anggota komite mendekripsi hanya 1 bit tersebut, di mana tiap anggota menambahkan *noise flooding* ($e_{\text{flood},i}$) terlebih dahulu.
7. **Step 7 (Per-Clinician Query Budget $B$):** Kuota kueri per dokter membatasi jumlah pertanyaan agar mencegah serangan rekonstruksi kueri berulang.

---

## SLIDE 8: Preliminary Sandbox Exploration Completed So Far (104 JPT Cohort)

### Konten Slide: Apa yang Sudah Berhasil Diuji pada Data JPT (TenSEAL BFV Prototype)
Sesuai rencana di halaman 4–5 (*"TenSEAL for single-key prototypes; Single-key FHE, then threshold"*), kami telah mengeksekusi uji teknis awal pada data nyata populasi Jepang:

* **1. Persiapan Data Nyata Populasi Jepang (`prep_jpt.py`):**
  * **Dataset:** 1000 Genomes Phase 3 — **Kromosom 22**, diekstrak khusus **104 individu Jepang (JPT, Tokyo)**.
  * **Pemrosesan:** Hanya SNP biallelic tanpa *missing genotype*, diambil sampel seragam **4.096 posisi varian** (`jpt_binary.npy` berukuran $104 \times 4.096$).
  * *Catatan Jujur:* Pada uji teknis pertama ini, filter masih menggunakan varian umum ($\text{MAF} \ge 5\%$, rata-rata 52% bernilai `1`) untuk menguji kebenaran operasi aritmetika *ciphertext* BFV.
* **2. Konfigurasi Kriptografi (`demo_hamming_he.py` — TenSEAL BFV):**
  * Parameter: `poly_modulus_degree = 8192` (memuat 4.096 varian dalam 1 *ciphertext*), `plain_modulus = 1,032,193`, lengkap dengan *Galois keys* untuk rotasi `dot product`.
  * Diuji pada 2 skenario (Query = Pasien JPT #0 vs 103 pasien JPT lainnya):
    * **S1:** Query Terenkripsi $\times$ Database Plaintext (`ct × pt`).
    * **S2:** Query Terenkripsi $\times$ Database Terenkripsi (`ct × ct`, privasi penuh).

### Tabel Hasil Pengukuran Awal (104 Individu JPT $\times$ 4.096 Varian)

| Metrik Pengukuran | Hasil Eksperimen Awal (TenSEAL BFV) | Catatan / Arti Teknis |
| :--- | :--- | :--- |
| **Akurasi S1 & S2 vs Plaintext** | **100% Identik (103 / 103 cocok eksak)** | Membuktikan operasi `dot product` & rotasi slot BFV bebas galat. |
| **Top-5 Tetangga Terdekat** | ID `#35` (1234), `#67` (1256), `#36` (1281), `#88` (1285), `#17` (1297) | Urutan dan nilai jarak sama persis antara Plaintext, S1, dan S2. |
| **Waktu Key Generation** | **0,49 detik** | Termasuk pembangkitan *Galois keys* untuk rotasi slot. |
| **Waktu Enkripsi Query / DB** | **80,5 ms** (Query) / **85,9 ms** (DB per baris) | Enkripsi 4.096 posisi varian ke dalam 1 *ciphertext*. |
| **Ukuran Ciphertext per Pasien** | **$\approx 422\text{ KB}$ per vektor** | Data mentah 4 KB membengkak $\sim 100\times$ karena polinomial RLWE. |
| **Waktu Evaluasi per Pasien** | **83,1 ms** (S1: `ct×pt`) / **102,2 ms** (S2: `ct×ct`) | Total **10,52 detik** untuk membandingkan 1 pasien terhadap 103 orang di S2. |
| **Waktu Dekripsi Hasil** | **$\approx 2\text{ ms}$** | Membuka hasil pada Slot ke-0. |

---

## SLIDE 9: Evaluation Plan, Current Limitations, & Next Immediate Steps

### 1. Kejujuran Ilmiah: Batasan Uji Awal Saat Ini (*What Is Not Yet Done*)
1. **Belum Pakai Varian Langka & Kasus Penyakit:** Data JPT adalah orang sehat dan uji pertama masih memakai $\text{MAF} \ge 5\%$. Untuk simulasi penyakit langka yang bermakna, kita harus mengubah filter ke **$\text{MAF} < 1\%$** dan **menanamkan varian patogenik (ClinVar / MGeND)**.
2. **Masih Membuka Skor Jarak (Hamming) & Single-Key:** Demo TenSEAL di atas masih mendekripsi angka jarak Hamming dan memakai 1 kunci tunggal. Sesuai *Research Plan*, kita akan beralih ke **Jaccard Tanpa Pembagian ($d = (p+q)\cdot ip - p(|a|+|b|) \ge 0$)** yang **hanya membuka 1 bit (`Ya/Tidak`)** dengan **kunci komite multi-RS di OpenFHE**.

### 2. Rencana Eksekusi Bertahap Menuju Target Awal: **Conference 1 (C1)**
* **Target Output C1:** *Boolean threshold query on public data & first cost numbers against MPC*
* **Target Venue Terdekat:** **IEEE ICCE-TW 2027 (Penghu, Taiwan)** — *Deadline: 29 Januari 2027* (Format: **2-Page Short Paper**) | *Backup Venue:* **ITC-CSCC 2027** (*Deadline: Maret/April 2027*).

| Urutan Prioritas | Waktu | Apa yang Harus Dilakukan (Action Items) | Output Konkret untuk C1 |
| :--- | :--- | :--- | :--- |
| **Prioritas 1: Kunci Dataset Penyakit Langka JPT & Setup PC Lokal** | **Pekan 1–3**<br>*(Akhir Okt – Pertengahan Nov 2026)* | 1. Jalankan environment (`Python 3.12`, `TenSEAL`, `OpenFHE`, `MP-SPDZ`) di **PC Ubuntu lokal** agar benchmark FHE vs MPC diukur di *hardware* yang sama.<br>2. Ubah filter VCF 104 orang JPT (Chr 22) ke **varian langka ($\text{MAF} < 1\%$)**.<br>3. Tanamkan $k=20$ varian patogenik (**ClinVar/MGeND**) pada 15 baris kasus (penetransi 70–100% + *noise*).<br>4. Bagi ke **3 RS Simulasi** (misal: 50, 30, 19 pasien) + sisihkan 5 kasus sebagai *held-out queries*. | Matriks data 3 RS (`H1, H2, H3`) & skor *Plaintext Ground Truth* (*Precision & Recall*). |
| **Prioritas 2: Implementasi Jaccard Tanpa Bagi & Joint-Key BFV (Step 1–4)** | **Pekan 4–6**<br>*(Pertengahan Nov – Awal Des 2026)* | 1. Ganti rumus Hamming dengan **Division-Free Jaccard Offset**: $d = (p+q)\cdot ip - p(|a|+|b|)$ pada kedalaman perkalian = 1.<br>2. Uji mulai dari dimensi $m = 64 \to 1.024 \to 4.096$ varian untuk memverifikasi *RLWE noise budget*.<br>3. Implementasikan **3-of-3 ($n$-of-$n$) Joint-Key & Noise-Flooded Decryption** menggunakan `openfhe-python` (sesuai mitigasi C1 di *Research Plan*). | Protokol BFV multi-RS berjalan 100% akurat vs *plaintext* + angka waktu *KeyGen*, *Encrypt*, & *Eval*. |
| **Prioritas 3: Step 5 (1-Bit Decision) & Benchmark Lawan MP-SPDZ** | **Pekan 7–10**<br>*(Desember 2026)* | 1. Implementasikan gerbang komparasi akhir $b = (d \ge 0)$ untuk merilis **murni 1 bit** (*Hybrid FHE-to-MPC shares*).<br>2. Buat skrip pembanding **Pure MPC di MP-SPDZ** untuk perhitungan yang sama persis.<br>3. Ukur *head-to-head* pada PC Ubuntu yang sama: **Waktu Komputasi (ms)**, **Ukuran Ciphertext / Bandwidth (KB/MB)**, dan **Scaling ($N$ pasien, $m$ varian)**. | **Tabel Utama Benchmark Cost (Threshold BFV vs MP-SPDZ)** untuk dimasukkan ke Paper C1. |
| **Prioritas 4: Penulisan Paper 2 Halaman & Submit C1** | **Pekan 11–14**<br>*(Januari 2027)* | 1. Susun naskah **2-Page IEEE Short Paper** (Arsitektur 1-Bit Jaccard + Tabel Benchmark FHE vs MPC pada data JPT).<br>2. Review dan revisi bersama Sensei.<br>3. Submit ke **IEEE ICCE-TW 2027** sebelum **29 Januari 2027**. | **Milestone C1 Tuntas!** |

### 3. Enam Pertanyaan Diskusi untuk Sensei (Alignment Check)
  1. Apakah definisi kemiripan berbasis *shared rare variants* (sebelum fenotipe) sudah sesuai untuk tahap pertama?
  2. Apakah database terenkripsi disimpan terpusat di satu server atau tersebar di masing-masing RS?
  3. Apakah *Machine Learning* pada data terenkripsi diletakkan sebagai ekstensi Tahun ke-3 (RQ3)?
  4. Apakah kombinasi **1000 Genomes JPT + penanaman varian ClinVar/MGeND** sudah tepat untuk latihan publik sebelum data **IRUD**?
  5. Untuk data riil nantinya (misal lewat jaringan IRUD Okayama Univ. Hospital), bagaimana prosedur etik yang perlu disiapkan?
  6. Apakah syarat kelulusan (3 jurnal Q1 + 2 konferensi) dihitung saat **submitted** atau harus **accepted**?

---

## 2. Naskah Bicara Bahasa Inggris (*Spoken Script* — Slide 1 s/d Slide 9)

### 🎙️ Speaking Script — SLIDE 1 (Title & Clinical Background)
> "Good morning, Sensei and lab members. Today I would like to present my complete research plan from the beginning, along with my initial data and encryption exploration: **'Encrypted Similar-Patient Search for Rare Disease.'**
>
> In rare genetic diseases, patients are scattered across many hospitals. Any single hospital usually has only one or two cases—or none at all—so doctors need to search across multiple institutions to find patients with similar genetic mutations. However, raw genomic files cannot be shared openly. Our goal is to build a system where hospitals keep genomes encrypted under a joint public key, and a committee of hospitals jointly decrypts **only a 1-bit answer—similar or not**—while we measure the cost and the leakage."

### 🎙️ Speaking Script — SLIDE 2 (Genomic Privacy Threats)
> "Why is this privacy problem so critical? First, genomes are permanent and uniquely identifying; a leak cannot be undone and affects the patient's family members as well.
>
> Second, even simple 'Yes or No' answers per variant leak identity under repeated queries. Shringarpure and Bustamante in 2015 showed that a genomic beacon of 65 people can be re-identified in 250 queries, and von Thenen et al. in 2019 showed that using Linkage Disequilibrium correlations reduces this to **just 5 queries** for 95% confidence.
>
> Third, because we use lattice-based RLWE encryption, our ciphertexts naturally resist quantum attacks, though our claimed novelty is specifically the clinical search application, the fair comparison against MPC, and the leakage analysis."

### 🎙️ Speaking Script — SLIDE 3 (Breakdown of the 3 Core Reference Journals)
> "Before designing our system, I broke down the three closest reference papers and identified their gaps:
>
> First, **PRISM**, published in *Bioinformatics* 2025, uses Threshold BFV in OpenFHE without a trusted dealer and speeds up filtering by 17 to 22 times using linear additions. **However, its gap is** that it only performs Mendelian family trio filtering—matching a child against their parents. It cannot compute cross-patient similarity or release a 1-bit threshold answer.
>
> Second, **FAMHE** in *Nature Communications* 2021 and **Geva et al.** in *PNAS* 2023 established multi-hospital Collective Key Generation and noise-flooded decryption. **However, their gap is** that they focus on macro-level cohort statistics like survival curves and GWAS, rather than individual rare-disease patient matching with 1-bit isolation.
>
> Third, **Gong et al.** in *IEEE TDSC* 2025 built a fast sequence similarity query using Searchable Symmetric Encryption and a tree index called GE-Tree. **However, their gap is** that they use a single-owner symmetric key—which cannot work across mutually distrustful hospitals—and their tree traversal leaks search patterns, access patterns, and distance scores."

### 🎙️ Speaking Script — SLIDE 4 (Research Gap & Research Questions)
> "As shown in this table, no existing study combines a multi-hospital threshold FHE committee, division-free Jaccard similarity over rare variants, strict 1-bit output release, and a head-to-head benchmark against MPC.
>
> This defines our three Research Questions: **RQ1** asks what it costs for a $t$-of-$n$ hospital committee to answer a similar-patient query releasing only 1 bit, compared to an MP-SPDZ baseline. **RQ2** measures what repeated 1-bit queries reveal and how a query budget controls it. And **RQ3** is our Month-12 extension gate—exploring dynamic committees, lattice proofs of correctness, or encrypted machine learning."

### 🎙️ Speaking Script — SLIDE 5 (Genomic Data Pipeline & Japanese Ecosystem)
> "Next, let me explain the genomic data we use. In the clinical pipeline, raw sequencing reads in FASTQ and BAM formats are约 100 GB, which are processed into a Variant Call Format—or **VCF file**—containing 4 to 5 million variant rows. To find rare disease candidates, we apply a filter funnel: keeping high-quality biallelic SNPs with low population allele frequency, and mapping each variant to a binary vector where **1 means the patient carries the mutation** and **0 means normal reference**.
>
> Because variant frequencies depend heavily on ancestry, studying East Asian and Japanese data requires local reference databases. I mapped the Japanese genomic ecosystem: for open technical testing, we use the **104 Japanese individuals (JPT)** from the **1000 Genomes Project**. For Japanese allele frequencies, **jMorp (ToMMo)** serves as the local equivalent of gnomAD; **MGeND** provides Japanese pathogenic clinical variants similar to ClinVar; and for future real clinical data, **IRUD** is Japan's national rare disease network—where **Okayama University Hospital is one of the official hub hospitals**."

### 🎙️ Speaking Script — SLIDE 6 (How BFV Cryptography Works on Genomic Vectors)
> "To make the cryptography concrete, this diagram shows step by step how BFV Homomorphic Encryption operates on our genomic vectors.
>
> Why choose **BFV**? Unlike CKKS—which is approximate—or Paillier—which cannot multiply two ciphertexts—BFV operates on **exact integers**, ensuring zero rounding error when counting shared mutations.
>
> Look at the four stages in the diagram:
> In **Stage 1**, Patient A and Patient B are each represented as binary vectors of 4,096 SNP positions. Suppose Patient A has 3 mutations, Patient B has 3 mutations, and they share 2 mutations in common.
> In **Stage 2**, instead of encrypting 4,096 numbers separately, we use **SIMD Slot Packing** (`poly_modulus_degree = 8192`) to pack all 4,096 binary positions of a patient into **one single ciphertext** of about 422 KB.
> In **Stage 3**, the untrusted server multiplies Ciphertext A and Ciphertext B slot-by-slot. Because $1 \times 1 = 1$ and all other pairs become $0$, only the shared mutations remain 1. Then, using Galois keys, the server rotates and adds the slots 12 times ($\log_2 4096$) so that **Slot 0 accumulates the exact inner product $ip = 2$**—still completely encrypted!
> Finally, in **Stage 4**, to test if Jaccard similarity $ip / (|A| + |B| - ip) \ge p/q$ without division, the server computes the integer score offset $d = (p+q) \cdot ip - p(|A| + |B|)$. If $d \ge 0$, the hospital committee jointly decrypts **only the 1-bit answer: 1 for Similar, or 0 for Not Similar**."

### 🎙️ Speaking Script — SLIDE 7 (Multi-Hospital Architecture & 7-Step Protocol)
> "Putting this into our full multi-hospital architecture gives us our 7-step encrypted pipeline:
> In **Steps 1 to 3**, the hospital committee generates a joint public key where each hospital holds only a secret key share, and both hospital vectors and the clinician's query are SIMD-encrypted.
> In **Step 4**, the server computes the inner product $ip$ and forms the division-free score offset $d$ at a multiplicative depth of 1.
> In **Step 5**, the system compares $d \ge 0$ to obtain 1 encrypted bit—where our primary mitigation against slow FHE sign polynomials is a hybrid handoff to MPC secret shares, benchmarked as part of RQ1.
> Finally, in **Steps 6 and 7**, at least $t$ committee members decrypt only that single bit after adding noise flooding, while a per-clinician query budget limits repeated queries."

### 🎙️ Speaking Script — SLIDE 8 (Preliminary Single-Key Test on 104 Japanese Genomes)
> "To verify our foundation on real human genotypes, I prepared the **1000 Genomes Chromosome 22 VCF** for the **104 Japanese (JPT) individuals** across 4,096 biallelic SNPs, and ran a single-key BFV prototype using **TenSEAL**.
>
> We tested two scenarios comparing Query Patient 0 against the other 103 Japanese individuals: Scenario 1 (`ct × pt`) and Scenario 2 (`ct × ct`, where both query and database are fully encrypted).
>
> As shown in the table, across all 103 comparisons, the encrypted BFV computation matched the plaintext result with **100% exact accuracy**, returning the exact same Top-5 nearest neighbors. Key generation took **0.49 seconds**, encrypting one patient's 4,096 variants took **85.9 milliseconds** producing a **422 KB ciphertext**, and full encrypted-versus-encrypted evaluation took **102.2 milliseconds per patient**—or **10.52 seconds** for the entire 104-person JPT cohort."

### 🎙️ Speaking Script — SLIDE 9 (Limitations, Evaluation Plan, & Next Steps)
> "Finally, I want to state clearly the limitations of this initial test and my immediate next steps.
>
> First, the JPT cohort consists of healthy individuals, and this initial technical test used common variants ($\text{MAF} \ge 5\%$) and decrypted Hamming distances under a single key.
>
> Therefore, my immediate next steps to align 100% with our Research Plan are:
> **First**, filter the JPT VCF to **rare variants ($\text{MAF} < 1\%$)**, plant a synthetic pathogenic signature guided by ClinVar/MGeND into case rows, and split the cohort across **three simulated hospitals**.
> **Second**, switch the formula from Hamming distance to our **division-free Jaccard threshold offset $d$** releasing only 1 bit.
> **Third**, transition from single-key TenSEAL to **multi-party joint-key BFV in OpenFHE** and benchmark it against **MP-SPDZ** on my local Ubuntu machine.
>
> I would greatly appreciate your guidance on the six discussion questions listed here. Thank you very much!"
