# SYSTEMATIC LITERATURE REVIEW (SLR) & PEMETAAN PETA JALAN RISET DOKTORAL (PhD 3 TAHUN: OKTOBER 2026 – SEPTEMBER 2029)
## Topik Disertasi: *"Encrypted Similar-Patient Search for Rare Disease (Privacy-Preserving Similar-Patient Search on Genomic Data)"*

**Peneliti:** `@avip` (Graduate School of Environmental, Life, Natural Science and Technology, Okayama University, Japan)  
**Rentang Literatur SLR:** 2021–2026 (Scopus Q1, Q2, Q3 & Prosiding Kriptografi Utama — **100% DOI Terverifikasi**)  
**Aturan Kelulusan (Dikonfirmasi Pembimbing):** Makalah dihitung sebagai syarat kelulusan hanya ketika berstatus **PUBLISHED** (*bukan sekadar submitted*).  
**Target Luaran (36 Bulan):** **2 Prosiding Konferensi Internasional (C1, C2)** + **2 Jurnal Scopus Q1 Wajib (J1, J2)** + **1 Jurnal Scopus Q1 ke-3 (J3 — Opsi J3-A Survey / Opsi J3-B Teknis)**.

---

## PENDAHULUAN & METODOLOGI PENYARINGAN LITERATUR (2021–2026)

Pencarian pasien serupa (*Similar-Patient Search* / *Similar-Patient Query* [SPQ]) di atas data genomik merupakan fondasi diagnosis penyakit genetik langka (*rare Mendelian disorders*). Secara fungsional, seorang klinisi yang memegang profil varian langka pasien kueri $\mathbf{q} \in \{0,1\}^L$ ($\text{MAF}_{\text{ref}} < 1\%$) ingin menginterogasi repositori jaringan multi-rumah sakit $\mathcal{D} = \{\mathbf{x}_1, \mathbf{x}_2, \dots, \mathbf{x}_N\}$ (yang terdistribusi pada $M$ rumah sakit $H_1, \dots, H_M$) untuk mengidentifikasi keberadaan pasien dengan kemiripan genetik tinggi tanpa membocorkan sekuens DNA mentah, skor kemiripan kontinu, maupun jumlah mutasi milik pasien mana pun.

Penyaringan literatur untuk rentang **2021–2026** dilakukan pada 5 klaster utama:
1. **Klaster 1 (Security & Cryptography — Q1/Top-Tier):** *IEEE S&P*, *ACM CCS*, *USENIX Security*, *NDSS*, *CRYPTO*, *IEEE TDSC*, *IEEE TIFS*, *PoPETs*.
2. **Klaster 2 (Bioinformatics & Medical Informatics — Q1/Q2):** *Nature Communications*, *PNAS*, *Genome Biology*, *Genome Research*, *Bioinformatics (Oxford)*, *JAMIA*, *IEEE JBHI*, *Computers in Biology and Medicine*, *Journal of Computational Biology*.
3. **Klaster 3 (Human Genetics & Clinical Vulnerability — Q1):** *AJHG*, *Nature Genetics*, *Genome Medicine*, *Briefings in Bioinformatics*.
4. **Klaster 4 (Database & Information Retrieval — Q1/Core):** *IEEE TKDE*, *PVLDB/VLDB*, *ACM SIGMOD*, *IEEE BIBM*.
5. **Klaster 5 (Fast-Track Open Access & Applied Systems — Q1/Q2):** *IEEE Access* (Scopus Q1), *MDPI (Information, Electronics, Mathematics)*.

---

## BAGIAN 1: TAKSONOMI & LANDSCAPE METODOLOGIS (2021–2026)

Berdasarkan sintesis literatur 2021–2026, arsitektur kriptografi untuk *Privacy-Preserving Similar-Patient Search* diklasifikasikan ke dalam **5 Paradigma Metodologis Utama**:

```mermaid
flowchart TD
    A["Privacy-Preserving Similar-Patient Search (2021–2026)"] --> B["(a) Homomorphic Encryption (FHE/TFHE/MHE/MK-FHE)"]
    A --> C["(b) Secure Multi-Party Computation (SMPC)"]
    A --> D["(c) Searchable Symmetric Encryption (SSE & GE-Tree)"]
    A --> E["(d) Trusted Execution Environments (TEE / SGX / SEV)"]
    A --> F["(e) Hybrid Frameworks (FHE-to-MPC, Oblivious LSH)"]

    B --> B1["Exact Integer: BFV / BGV (OpenFHE, TenSEAL, Lattigo)"]
    B --> B2["Approximate Arithmetic: CKKS"]
    B --> B3["Boolean Gate / LUT: Torus FHE (TFHE)"]
    B --> B4["Multiparty / Threshold FHE (MHE) vs. Multi-Key FHE (MK-FHE)"]

    C --> C1["Additive / Shamir Secret Sharing (MP-SPDZ)"]
    C --> C2["Garbled Circuits (Yao's GC) & Oblivious Transfer (OT)"]
    C --> C3["Mixed-Mode Conversion: edaBits (Escudero et al., CRYPTO 2020)"]

    D --> D1["Genomic Evaluation Trees (GE-Tree, Gong et al. 2025)"]
    D --> D2["Multi-Keyword SSE (PrivGenDB, PRESSGenDB)"]

    E --> E1["Intel SGX / AMD SEV-SNP Enclaves"]
    E --> E2["Path-ORAM & Oblivious Execution (SEDASGX)"]

    F --> F1["Depth-1 Algebra in SIMD FHE + 1-Bit Sign Extraction in MPC"]
    F --> F2["Oblivious LSH / MinHash Pre-filtering + Threshold FHE"]
```

### (a) Homomorphic Encryption (FHE, TFHE, MK-FHE, & Multiparty/Threshold FHE)
Paradigma ini mengevaluasi fungsi kemiripan genomik langsung di atas *ciphertext* pada gelanggang polinomial siklotomik $\mathcal{R}_q = \mathbb{Z}_{q_{\text{mod}}}[X]/(X^n + 1)$ berdasarkan kekerasan masalah *Ring Learning With Errors* (RLWE):
1. **Exact Integer FHE (BFV & BGV):** Skema Brakerski-Fan-Vercauteren (BFV) dan Brakerski-Gentry-Vaikuntanathan (BGV) mengenkripsi vektor integer eksak modulo *plaintext* $t \in \{65537, 1032193\}$. Melalui *Smart-Vercauteren SIMD batching* (via *Number Theoretic Transform* [NTT]), satu *ciphertext* berderajat $n = 8.192$ mengepak matriks $2 \times 4.096$ slot independen. Evaluasi *inner product* $\langle \mathbf{q}, \mathbf{x}_i \rangle$ dilakukan melalui 1 kali `EvalMult` diikuti $\log_2(4096) = 12$ rotasi kolom siklik (`EvalRotate`) **ditambah 1 rotasi pertukaran baris (`EvalRotateRows` / *row-swap*)** agar Slot 0 memuat jumlah total seluruh $8.192$ slot. **Kelemahan Kritis:** BFV dan BGV tidak memiliki operasi pembagian rasional untuk menghitung rasio Jaccard $J(\mathbf{q}, \mathbf{x}_i) = \frac{|\mathbf{q} \cap \mathbf{x}_i|}{|\mathbf{q} \cup \mathbf{x}_i|}$, serta memerlukan polinomial berderajat $t-1$ (kedalaman perkalian $12$–$16$) jika dipaksa mengekstraksi tanda $\mathbb{I}(Z_i \ge 0)$ secara murni di dalam FHE.
2. **Approximate Arithmetic FHE (CKKS):** Mendukung aritmetika titik-kambang aproksimasi untuk analisis survival atau GWAS (*Froelicher et al., Nature Comm. 2021*; *Geva et al., PNAS 2023*). Namun, CKKS menyuntikkan *approximation noise* ke dalam pesan dan membutuhkan polinomial iteratif berderajat tinggi untuk pembagian (*Bataa et al., J. Comput. Biol. 2024*).
3. **Torus FHE (TFHE):** Mengevaluasi gerbang boolean per bit melalui *programmable bootstrapping* (*Al Aziz, Tamal, & Mohammed, Information 2024*), tetapi kehilangan *throughput* SIMD *slot-packing* milik BFV/BGV. *(Catatan: Dalam paper **PRISM [Akkaya et al., Bioinformatics 2025]**, singkatan "TFHE" merujuk pada **Threshold FHE di atas skema BFV OpenFHE**, bukan Torus FHE).*
4. **Multiparty/Threshold FHE (MHE) vs. Multi-Key FHE (MK-FHE):** Pada MHE (*Froelicher et al., 2021*; *Sav et al., Genome Research 2022*; *Geva et al., PNAS 2023*; *Akkaya et al. [PRISM], 2025*), komite $M$ rumah sakit membangkitkan kunci publik bersama $pk$ melalui *Collective/Distributed Key Generation* (CKG/DKG, tanpa *trusted dealer* / tanpa *Key Authority* tunggal), sehingga ukuran *ciphertext* tetap konstan $\mathcal{O}(1)$ terhadap $M$. Sebaliknya, pada MK-FHE murni (*Namazi et al., Bioinformatics 2025*), setiap rumah sakit memakai kunci independen sehingga ukuran *ciphertext* dan beban komunikasi *relinearization* membengkak seiring bertambahnya $M$.

### (b) Secure Multi-Party Computation (SMPC)
1. **Additive / Shamir Secret Sharing & Garbled Circuits:** Memecah data menjadi *secret shares* $[x]_1 + \dots + [x]_M \equiv x \pmod t$ (*Gao, Palanikumar, Mouris, Nguyen, & Trieu [SecurED], PoPETs 2025*).
2. **edaBits (*Extended Doubly-Authenticated Bits*):** Diperkenalkan oleh **Escudero, Ghosh, Keller, Rachuri, & Scholl (*CRYPTO 2020*)** dan diimplementasikan di dalam *framework* **MP-SPDZ** oleh **Keller (*ACM CCS 2020*)**. `edaBits` memangkas biaya konversi *Arithmetic-to-Boolean* (A2B) saat mengekstraksi bit tanda (*Most Significant Bit* / MSB) $\mathbb{I}(Z_i \ge 0)$. Namun, jika seluruh $L$ lokus SNP dievaluasi dari awal menggunakan SMPC murni, lalu lintas jaringan WAN antar-rumah sakit menjadi *bottleneck* utama.

### (c) Searchable Symmetric Encryption (SSE), Encrypted Trees, & PRF-Masked Bloom Filter Indexes
Skema seperti **PGSSQ (GE-Tree)** oleh *Gong et al. (IEEE TDSC 2025)*, **CASPER (Encrypted Genetic BK-Tree)** oleh *Dan Zhu et al. (IEEE TCC 2023)*, **PrivGenDB** (*Jafarbeiki et al., 2022*), serta indeks klaster hierarkis berbasis **PRF-masked Bloom filter** oleh *Xiaojie Zhu, Ayday, Vitenberg, & Veeraragavan (IEEE TDSC 2022)* mempercepat pencarian kandidat pada server *cloud*, namun mengandalkan pencocokan atau pengklasteran indeks di atas *cloud* dan tidak mengevaluasi kemiripan Jaccard secara homomorfik RLWE dengan isolasi *threshold* 1-bit di dalam komite MPC.

### (d) Trusted Execution Environments (TEE: Intel SGX & AMD SEV-SNP)
Skema seperti **SEDASGX** (*Li, Zhou, Wang, & Feng, MDPI Electronics 2023* untuk analisis statistik genomik $\chi^2$, Fisher, dan regresi logistik dengan *Path-ORAM*), *Kockan et al. (Nature Methods 2020)* untuk kueri *sketching* di dalam *enclave*, dan **HySec-Flow** (*Widanage et al., IEEE CLOUD 2021*) memproses data di dalam *enclave* perangkat keras, namun bergantung pada akar kepercayaan produsen CPU perangkat keras.

### (e) Hybrid Frameworks (SIMD Integer FHE + Committee MPC, Oblivious LSH)
Menggabungkan **SIMD BFV/BGV** di sisi *cloud* untuk memadatkan $L$ lokus SNP menjadi satu skalar selisih terenkripsi $\llbracket Z_i \rrbracket$ pada *Multiplicative Depth = 1* (tanpa trafik jaringan antar-RS), lalu menyerahkan $\llbracket Z_i \rrbracket$ ke **Komite Rumah Sakit ($H_1, \dots, H_M$)** melalui *Noise-Flooded Decryption-to-Shares* untuk mengekstraksi **strictly 1 bit** di dalam **MP-SPDZ (`edaBits`)**.

---

## BAGIAN 2: MATRIKS KOMPARASI STATE-OF-THE-ART (15 PAPER TERVERIFIKASI, 2021–2026)

Seluruh 15 entri pada matriks di bawah ini merupakan publikasi nyata dengan DOI, volume, dan penulis yang telah diverifikasi:

| No | Referensi / Peneliti (Tahun, Venue, Kuartil, DOI Terverifikasi) | Primitif Kriptografi Utama | Representasi Data Genomik | Metrik Kemiripan / Analitik | Granularitas Output | Model Arsitektur | Profil Kinerja | Profil Kebocoran & Keterbatasan (Gap) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Akkaya, Erdoğmuş, & Akgün (2025) [PRISM]**<br>*Bioinformatics* (**Q1**), 41(10), `btaf468`<br>`doi:10.1093/bioinformatics/btaf468` | Threshold BFV di OpenFHE (DKG + pengkodean `MUL-IN` & `ADD-IN`) | Array varian VCF *Family Trio* & kohort *Affected/Unaffected* | Penyaringan lokus pewarisan Mendel (Resesif, Dominan, *de novo*) | Vektor indikator / jumlah kandidat varian lolos filter | Komite multi-institusi (*Threshold FHE*, tanpa *trusted dealer*) | Percepatan $17\times$–$22\times$ dibanding `MUL-IN`; memfilter jutaan varian dalam hitungan detik | **Hanya Filter Lokus Tunggal Mendel:** Memeriksa apakah *lokus tunggal yang sama persis* dimiliki semua sampel *affected* dan absen pada *unaffected*; tidak dapat menghitung kemiripan himpunan multi-lokus Jaccard antar-pasien maupun gerbang *threshold* 1-bit. |
| **2** | **Gong, Wang, Zhu, Huang, Ma, & Ma (2025) [PGSSQ]**<br>*IEEE TDSC* (**Q1**), 22(6), 6058–6073<br>`doi:10.1109/TDSC.2025.3580140` | Symmetric Searchable Encryption (SSE) + *Genomic Evaluation Tree* (**GE-Tree**) | Sekuens DNA & string varian berdimensi tinggi | Approximate Edit Distance (*ETM & DTM*) | ID kandidat pasien di bawah ambang batas | *Single symmetric key owner* + *untrusted cloud* | Sub-linier $\mathcal{O}(\log N)$ (~ratusan ms hingga detik) | **Kunci Tunggal & Bocor Pola Akses:** Membocorkan *search pattern*, jalur cabang pohon *GE-Tree*, dan volume kandidat. |
| **3** | **Namazi, Farahpoor, Ayday, & Pérez-González (2025)**<br>*Bioinformatics* (**Q1**), 41(3), `btae754`<br>`doi:10.1093/bioinformatics/btae754` | Multi-Key Homomorphic Encryption (MK-HE berbasis RLWE) | Vektor SNP biner / genotipe multi-lokus (VCF) | Inner Product & Hamming Distance | Skor kemiripan didekripsi ke pengueri resmi | Multi-rumah sakit terdesentralisasi (kunci independen tiap RS) | ~3,5 menit untuk 5 RS ($10^4$ SNP); komunikasi ~180 MB per pertukaran multi-kunci | **Ekspansi Multi-Kunci & Bocor Skor:** Ukuran *ciphertext* & beban *relinearization* tumbuh terhadap jumlah RS $M$; merilis skor jarak mentah. |
| **4** | **Saleem, Cicek, & Sav (2025)**, *Bioinformatics* (**Q1**), 41(6), `btaf273` (`doi:10.1093/bioinformatics/btaf273`) & **Saleem & Sav (2026)**, *Turkish J. Elec. Eng. Comp. Sci.*, 34(2), 214–233 (`doi:10.55730/1300-0632.4171`) | Serangan Optimasi 2-Tahap (2025) & *Single-Stage Joint Optimization* (2026) berbasis LD & AF | Matriks VCF multi-populasi (HapMap, OpenSNP) | Korelasi LD ($r^2$) & kecocokan frekuensi alel (AF) | Rekonstruksi genom individu target | Layanan GA4GH Beacon / antarmuka statistik ringkasan | Eksekusi $<30\text{ s}$; mencapai **F1-score $\approx 0,70$–$0,714$** (vs. $0,45$ *baseline*) | **Ancaman Rilis Statistik/Skor:** Membuktikan statistik ringkasan + LD merekonstruksi genom; pada SPQ, perturbasi skor mentah membocorkan alel tunggal yang memicu rekonstruksi LD. |
| **5** | **Gao, Palanikumar, Mouris, Nguyen, & Trieu (2025) [SecurED]**<br>*PoPETs* (**Q1**), 2025(2), 479–493<br>`doi:10.56553/popets-2025-0072` | SMPC (*Secret Sharing* & *Garbled Circuits* di MP-SPDZ; Wagner–Fischer + pita Ukkonen dengan penemuan ambang aman) | Sekuens nukleotida $\{A,C,G,T\}$ (iDASH 2016 Chr3 *ZNF717* & PGP) | **Exact** DNA Edit Distance | Jarak edit eksak (dengan batas pita $T'$ terungkap) | 2-Party *semi-honest* (dengan opsi delegasi ke $N \ge 2$ server) | Tabel 2 ($n=1.000\text{ bp}$): **GC: `0,704 s` (LAN), `8,230 s` (WAN), `255,2 MB` kom.**; **SS ($\tau=4$): `262,5 s` (LAN), `9.971 s` (WAN), `404,0 MB` kom.** (percepatan $2\times$–$24\times$) | **Analisis Kami (Beban Komunikasi & Granularitas):** Komunikasi per pasang tinggi ($255$–$404\text{ MB}$) jika diulang pada seluruh kohort di WAN; mengungkap batas $T'$ dan jarak eksak. |
| **6** | **Blindenbach, Kang, Hong, Karam, Lehner, & Gürsoy (2024) [SQUiD]**<br>*Genome Biology* (**Q1**), 25(1), 314<br>`doi:10.1186/s13059-024-03447-9` | Homomorphic Encryption (BGV/CKKS di PALISADE/OpenFHE & MHE) | Matriks genotipe SNP skala Biobank (1000G / UKB) | *Linear weighted sum* (PRS) & *inner-product similarity* | Hitungan kohort & vektor skor kemiripan | Cloud *outsourced* + dekripsi multi-pihak | 10–45 detik per 100k SNP; *ciphertext* $\approx 256\text{ KB}$/vektor | Menggunakan kombinasi linier / aproksimasi CKKS dan merilis **skor kemiripan kontinu** yang rentan terhadap serangan kueri berulang. |
| **7** | **Hong et al. (2024) [SF-Relate]**<br>*Genome Research* (**Q1**), 34, 1–13<br>`doi:10.1101/gr.279057.124` | Hybrid: *IBD-LSH* + *Multiparty FHE* (MHE / Lattigo) | Panel SNP haplotipe terfase (UK Biobank) | Estimasi kekerabatan *Identity-by-Descent* (IBD) | Derajat hubungan kekerabatan (bin diskrit) | Jaringan rumah sakit terfederasi | Recall $>99\%$ pada kerabat derajat ke-2; $<1\text{ jam}$ untuk $10^5$ individu | Dirancang khusus untuk deteksi segmen kekerabatan keluarga (IBD), bukan pencocokan Jaccard varian patogenik langka tak berkerabat. |
| **8** | **Bataa, Song, Park, Kim, Cheon, & Kim (2024)**<br>*J. Comput. Biol.* (**Q2**), 31(4), 312–328<br>`doi:10.1089/cmb.2023.0241` | Word-wise & Bit-wise FHE (CKKS / BGV) | Blok sekuens genomik | Kemiripan sekuens lokal & aproksimasi jarak | Wilayah sekuens cocok & skor | *Single outsourced cloud server* | $>10\times$ lebih cepat dari HE bitwise; kunci evaluasi mencapai ratusan MB | Kedalaman perkalian (*multiplicative depth*) sangat dalam untuk operasi perbandingan non-linear; butuh *bootstrapping* mahal. |
| **9** | **Al Aziz, Tamal, & Mohammed (2024)**<br>*MDPI Information* (**Q2**), 15(1), 40<br>`doi:10.3390/info15010040` | GPU/CPU-Parallel Bitwise **TFHE** (CUDA/cuFFT + OpenMP/AVX, *compound gates*, perkalian Karatsuba, keamanan 110-bit) | Vektor bit gen bialelik $\mathbf{q}, \mathbf{y} \in \{0,1\}^m$ ($m \in [8, 256]$) | Hamming distance eksak, **banded (approximate) edit distance**, & **set-maximal match** (termasuk versi *threshold*) | Jarak integer terenkripsi didekripsi oleh peneliti | *Outsourced cloud server* (memegang *public key*) + klien | Percepatan $\sim 20\times$ pada gerbang Boolean 32-bit ($14,5\times$ pada perkalian); Hamming / *set-maximal* ($m=128$): $\sim 12\text{ menit}$; *banded ED*: $\sim 11\text{ menit}$ ($m=8$) s/d $\sim 2\text{ jam}$ ($m=32$) | **Skala Vektor Bit Kecil ($m \le 256$):** TFHE bitwise tidak memiliki *throughput* SIMD *slot-packing* RLWE; memakan waktu menit hingga jam bahkan untuk $m \le 128$ dan mendekripsi jarak integer. |
| **10** | **Geva, Gusev, Polyakov, Micciancio, Vaikuntanathan, Goldwasser, et al. (2023)**<br>*PNAS* (**Q1**), 120(33), `e2304415120`<br>`doi:10.1073/pnas.2304415120` | Multiparty FHE (OpenFHE CKKS) + *Interactive Bootstrapping* | Data klinis & onkologi multi-sentra (3 rumah sakit) | Analisis survival Kaplan-Meier & regresi logistik | Kurva survival agregat & parameter model | Federasi 3 pusat medis (CKG/CKS + *noise flooding* $\sigma_{\text{flood}} \ge 2^{40}\sigma$) | Eksekusi skala menit di WAN; akurasi setara *plaintext* | **Fokus Statistik Makro-Kohort:** Tidak dirancang untuk pencarian kemiripan varian langka tingkat pasien maupun gerbang 1-bit Jaccard. |
| **11** | **Li, Zhou, Wang, & Feng (2023) [SEDASGX]**<br>*MDPI Electronics* (**Q2**), 12(24), 5004<br>`doi:10.3390/electronics12245004` | Hardware TEE (*Intel SGX enclaves* + *Path-ORAM* + AES-GCM + IBE) | Blok genom dari VCF dinamis (1000G Phase 3, $N=2.504$, GRCh37) | **Analisis statistik genomik ($\chi^2$ test, *Fisher's exact test*, regresi logistik)** | Hasil analisis statistik terenkripsi | *Edge & cloud SGX enclaves* + pasien/pengguna | Hampir **$2,5\times$ lebih efisien dibanding metode non-SGX** dengan pembaruan dinamis & penyembunyian akses *Path-ORAM* | **Analisis Statistik Berbasis TEE (Bukan Pencarian Kemiripan):** Menghitung uji statistik kohort ($\chi^2$, Fisher, regresi logistik), bukan pencarian pasien serupa, serta bergantung pada akar kepercayaan perangkat keras SGX. |
| **12** | **Sav, Pyrgelis, Troncoso-Pastoriza, Froelicher, & Hubaux (2022)**<br>*Genome Research* (**Q1**), 32(3), 533–543<br>`doi:10.1101/gr.276139.121` | Multiparty FHE (Lattigo CKKS) + *Secret Sharing* | Matriks genomik & transkriptomik terfederasi | Pelatihan & inferensi jaringan saraf terfederasi | Prediksi model / parameter kohort | Federasi rumah sakit (tanpa *trusted dealer*) | Eksekusi skala menit lintas simpul WAN | Berfokus pada pelatihan *machine learning* aproksimasi (CKKS), bukan pencocokan eksak integer BFV/BGV pada varian langka. |
| **13** | **Zhu, Ayday, Vitenberg, & Veeraragavan (2022)**<br>*IEEE TDSC* (**Q1**), **19(4), 2771–2788**<br>`doi:10.1109/TDSC.2021.3074327` | **PRF-masked customized Bloom filter** + indeks pengklasteran hierarkis (MDS + Ward) + AES + **CP-ABE** | SNP dari VCF dikodekan sebagai pasangan $(\text{ID}, \text{value})$ dengan hitungan alel minor $\text{value} \in \{0,1,2\}$ | **Cosine similarity** di atas pengkodean Bloom filter (ambang $\varepsilon$ + batas jumlah hasil $k$) | Pseudonim pasien + rekam medis terafiliasi terenkripsi AES/CP-ABE | Multi-RS (kunci masing-masing RS, penggabungan indeks) + 1 *semi-honest cloud* + institusi sekuensing tepercaya | **$>60\times$ lebih cepat dari Wang et al. dan $>95\times$ lebih cepat dari Asharov et al.** | **Analisis Kami:** Mengandalkan pengklasteran Bloom filter bermasker PRF pada *cloud* yang diasumsikan tidak berkolusi dan mengembalikan pseudonim/rekam di atas ambang $\varepsilon$, bukan evaluasi RLWE + ekstraksi 1-bit MPC. |
| **14** | **Jafarbeiki, Sakzad, & Steinfeld (2022) [PrivGenDB]**<br>*Inform. Med. Unlocked* (**Q2**), **31**, 100988<br>`doi:10.1016/j.imu.2022.100988` | Searchable Symmetric Encryption (SSE) pada basis data SNP-Fenotipe | Rekam relasional SNP-Fenotipe terenkripsi | Kueri *count*, Boolean, dan pencocokan $k'$-out-of-$k$ | ID rekam pasien / hitungan yang cocok | *Honest-but-curious cloud* + pemilik data | Eksekusi kueri sub-detik pada $5 \times 10^4$ rekam | **Analisis Kami:** Paradigma SSE pemilik tunggal; tidak mengevaluasi kemiripan Jaccard bebas pembagian di atas *ciphertext* RLWE multi-RS. |
| **15** | **Froelicher, Troncoso-Pastoriza, Pyrgelis, Sav, et al. (2021) [FAMHE]**<br>*Nature Communications* (**Q1**), 12, 5910<br>`doi:10.1038/s41467-021-25972-y` | Multiparty Homomorphic Encryption (MHE / Lattigo) | Matriks fenotipe + genomik GWAS/survival | Kurva survival Kaplan-Meier & regresi Cox / GWAS | Statistik klinis agregat | Simpul klinis terfederasi dengan CKG & PCKS | 15–40 detik per kueri pada 3 simpul RS; komunikasi $<25\text{ MB}$ | **Fondasi CKG/PCKS Kami:** Namun FAMHE hanya menghitung statistik agregat kohort, belum menangani Jaccard *division-free* maupun ekstraksi 1-bit per pasien. |

*(Sitasi primitif, pohon pencarian, & serangan klasik pelengkap: **Dan Zhu, Hui Zhu, Xiangyu Wang, Rongxing Lu, & Dengguo Feng [CASPER], IEEE Transactions on Cloud Computing, 11(2):1286–1302, 2023 [doi:10.1109/TCC.2021.3131287]** untuk pohon genetik BK-tree terenkripsi; **Kockan et al., Nature Methods, 17(3):295–301, 2020** untuk kueri sketching SGX; **Shringarpure & Bustamante, AJHG 2015**; **von Thenen et al., Bioinformatics 2019**; **Ayoz, Ayday, & Cicek, PoPETs 2021 [doi:10.2478/popets-2021-0036]**; **Widanage et al. [HySec-Flow], IEEE CLOUD 2021 [doi:10.1109/CLOUD53861.2021.00098]**; **Jafarbeiki et al. [PRESSGenDB], IEEE INFOCOM Wkshps 2022**; **Escudero, Ghosh, Keller, Rachuri, & Scholl [edaBits], CRYPTO 2020 [doi:10.1007/978-3-030-56880-1_29]**; **Keller [MP-SPDZ], ACM CCS 2020 [doi:10.1145/3372297.3417872]**).*

---

## BAGIAN 3: ANALISIS ANCAMAN PRIVASI GENOMIK, DUA MODE RILIS 1-BIT, & KALIBRASI KETAKSAMAAN FANO

### 3.1 Mengapa Rilis Skor Kontinu atau Top-$k$ Gagal Membendung Serangan Korelasi LD?
Misalkan profil pembawa varian langka pasien ke-$i$ direpresentasikan sebagai vektor biner $\mathbf{x}_i \in \{0, 1\}^L$ dengan jumlah mutasi aktif $|\mathbf{x}_i| = \sum_{j=1}^L x_{i,j}$ (sedangkan pada pemodelan GWAS umum, genotipe sering ditulis dalam dosis alel $\{0,1,2\}^L$). Lokus-lokus SNP sepanjang kromosom terikat oleh korelasi **Linkage Disequilibrium (LD)** $r_{jl}^2$.
- Jika sistem merilis pasangan pembilang $u_i = \langle \mathbf{q}, \mathbf{x}_i \rangle$ dan penyebut $v_i = |\mathbf{q}| + |\mathbf{x}_i| - u_i$ (atau nilai rasio kontinu $J(\mathbf{q}, \mathbf{x}_i) \in [0,1]$), penyerang cukup mengirimkan kueri dasar $\mathbf{q}^{(0)}$ diikuti kueri terganggu $\mathbf{q}^{(1)} = \mathbf{q}^{(0)} \oplus \mathbf{e}_{j^*}$ untuk langsung mengetahui nilai eksak $x_{i,j^*} = |u_i^{(1)} - u_i^{(0)}| \in \{0,1\}$ hanya dalam **2 kueri**!
- Lebih jauh lagi, **Saleem, Cicek, & Sav (*Bioinformatics*, 2025, `btaf273`)** membuktikan bahwa observasi kontinu tersebut memungkinkan algoritma optimasi berbasis gradien dengan penalti matriks kovarians LD publik $\boldsymbol{\Sigma}_{\text{LD}}$ merekonstruksi genom pasien target dengan **F1-score $\approx 0,70$**.

### 3.2 Resolusi Ambiguitas "1 Bit": Mode A (Cohort OR-Bit) vs. Mode B (Per-Patient Match Bit)
Protokol kita menyembunyikan seluruh nilai $\langle \mathbf{q}, \mathbf{x}_i \rangle$, $|\mathbf{x}_i|$, dan skor selisih integer $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$, serta mendefinisikan secara eksplisit **dua mode rilis 1-bit**:
1. **Mode A (Cohort Existence / Beacon Mode — Strictly 1 Bit per Kueri):**
   Komite rumah sakit mengevaluasi pohon disjungsi *oblivious* $B_{\text{OR}} = \bigvee_{i=1}^N \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ di dalam MPC, sehingga $B$ kueri membocorkan **paling banyak $B$ bit informasi tentang keseluruhan kohort $\mathcal{D}$** ($I(\mathcal{D}; B_{\text{OR}, 1:B}) \le B \cdot H_2(\alpha_{\text{cohort}}) \le B\text{ bit}$).
2. **Mode B (Per-Patient Match Flag — Strictly 1 Bit per Pasien Target $\mathbf{x}_i$):**
   Komite merilis flag kecocokan $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$ untuk kandidat ke-$i$. Karena $b_i$ hanya bergantung secara deterministik pada pasangan $(\mathbf{q}, \mathbf{x}_i)$ (bebas bersyarat dari pasien lain $\mathbf{x}_{j \neq i}$ jika $\mathbf{x}_i$ diketahui), maka **terhadap satu pasien spesifik $\mathbf{x}_i$ mana pun, $B$ kueri membocorkan paling banyak**:
   $$I(\mathbf{X}_i; \mathbf{b}_{i, 1:B}) \le \sum_{k=1}^B H(b_{i,k}) \le B \cdot H_2(\alpha) \le B\text{ bit}$$
   di mana $\alpha = \mathbb{P}(b_{i,k} = 1) \ll 0,5$ adalah probabilitas kecocokan ambang batas penyakit langka dan $H_2(\alpha) = -\alpha \log_2 \alpha - (1-\alpha)\log_2(1-\alpha) \le 1\text{ bit}$. *(Catatan: Di seluruh kohort berisi $N$ pasien, Mode B mengeluarkan $N$ bit per kueri—yakni 1 bit per pasien—sedangkan bagi privasi masing-masing individu $\mathbf{x}_i$, kebocoran informasi tentang dirinya tetap $\le H_2(\alpha) \le 1$ bit per kueri!)*

### 3.3 Teorema 1: Rasio Entropi Genomik Tersisa yang Rigorous (Non-Heuristik) & Kalibrasi Fano
Misalkan vektor varian langka pasien target $\mathbf{X}_i \in \{0, 1\}^L$ memiliki entropi bersama pasca-LD sebesar $H(\mathbf{X}_i) = L \cdot \bar{h}_{\text{LD}}$.
1. **Identitas Teori Informasi Eksak (Tanpa Asumsi Heuristik *Typical Set*):** Berdasarkan aturan rantai Shannon dan *Data Processing Inequality* ($I(\mathbf{X}_i; \mathbf{b}_{i, 1:B}) \le B \cdot H_2(\alpha) \le B$), **fraksi entropi genomik pasien $\mathbf{X}_i$ yang tetap tersembunyi (*Residual Unrevealed Genomic Entropy Ratio*)** setelah $B$ kueri memenuhi identitas eksak:
   $$\frac{H(\mathbf{X}_i \mid \mathbf{b}_{i, 1:B})}{H(\mathbf{X}_i)} = 1 - \frac{I(\mathbf{X}_i; \mathbf{b}_{i, 1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{L \cdot \bar{h}_{\text{LD}}}$$
2. **Perbedaan Ketaksamaan Fano Ketat vs. *Typical Set*:** Ketaksamaan Fano standar di atas seluruh ruang $\{0,1\}^L$ membagi dengan $L$ ($P_e \ge \frac{H(\mathbf{X}_i) - B - 1}{L}$, yang bernilai kecil $\approx 8\%$ ketika $\bar{h}_{\text{LD}} \ll 1$), sedangkan pembagian dengan $H(\mathbf{X}_i) = L \cdot \bar{h}_{\text{LD}}$ ($P_e \ge 1 - \frac{B \cdot H_2(\alpha) + 1}{L \cdot \bar{h}_{\text{LD}}}$) mengandalkan aproksimasi himpunan tipikal asimtotik $|\mathcal{T}_\epsilon| \approx 2^{H(\mathbf{X}_i)}$. Oleh sebab itu, jaminan teoretis utama kita dinyatakan menggunakan **Rasio Entropi Tersisa Eksak** $\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)}$ yang 100% *rigorous*, didampingi evaluasi empiris $F_1$ per-lokus.

Mari kita kalibrasikan pada **dua rezim parameter** riset kita:
1. **Rezim 1 — Panel Varian Langka 1-Ciphertext (Step 0: $L = 8.192$, $\text{MAF}_{\text{ref}} < 1\%$):**
   - Pada varian langka dengan rata-rata frekuensi pembawa $\approx 0,5\%–1\%$, entropi biner per lokus adalah $H_2(0,005) \approx 0,0454\text{ bit}$ hingga $H_2(0,01) \approx 0,0808\text{ bit}$ ($\bar{h}_{\text{LD}} \approx 0,045–0,08\text{ bit/SNP}$), sehingga total entropi pasien adalah **$H(\mathbf{X}_i) \approx 370\text{ hingga }655\text{ bit}$**.
   - **Mengapa Anggaran Kueri Klinis $B \le 20$ Wajib Diterapkan:** Jika penyerang dibiarkan mengirim $K = 500$ kueri batas (*boundary-walking queries* di mana $H_2(\alpha)=1\text{ bit}$) terhadap vektor berukuran $L=8.192$, maka entropi tersisa turun ke $1 - \frac{500}{655} \approx 23,7\%$ (dan habis $0\%$ pada $L=4.096$). Sebaliknya, dengan menerapkan **Query Budget $B = 10\text{ hingga }20$ kueri per klinisi**, minimal **$94,6\%–96,9\%$ entropi varian langka pasien tetap tersembunyi** (bahkan pada kasus terburuk $H_2(\alpha)=1\text{ bit}$), dan mencapai **$\ge 99,2\%$** pada laju kecocokan klinis realistis $\alpha \le 0,02$ ($H_2(0,02) \approx 0,141\text{ bit/kueri}$)!
2. **Rezim 2 — Panel Eksome Klinis Multi-Batch ($L = 100.000$ SNP dalam $13$ Ciphertext BFV):**
   - Dengan $\bar{h}_{\text{LD}} = 0,25\text{ bit/SNP}$ ($H(\mathbf{X}_i) = 25.000\text{ bit}$), bahkan untuk kuota $B = 500$ kueri kasus terburuk sekalipun, **$\ge 98,0\%$ entropi genomik pasien tetap tersembunyi**.

---

## BAGIAN 4: ISOLASI 6 OPEN RESEARCH GAPS (PONDASI NOVELTY DISERTASI 3 TAHUN)

```mermaid
flowchart LR
    subgraph Tahun_1 ["TAHUN 1 (Bulan 1–12)"]
        G1["Gap 1: Hambatan Pembagian Jaccard di Integer FHE (BFV/BGV)"] --> C1["Prosiding C1 (ICCE-TW / Backup)"]
        G1 --> J1["Jurnal J1 (Scopus Q1 - IEEE Access)"]
        G2["Gap 2: Ranked & Score Leakage terhadap Serangan LD/Beacon"] --> J1
        G3["Gap 3: Ketiadaan Fair Benchmark FHE vs. MPC pada 1000 Genomes"] --> C1
        G3 --> J1
    end
    subgraph Tahun_2 ["TAHUN 2 (Bulan 13–24)"]
        G4["Gap 4: Bottleneck Pemindaian O(N) & Access Pattern Leakage pada Indeks Sub-Linier"] --> C2["Prosiding C2 (IEEE BIBM / APBC)"]
        G4 --> J2["Jurnal J2 (Scopus Q1 - IEEE Access / TDSC)"]
        G5["Gap 5: Bottleneck WAN pada MPC vs. Ekspansi Multi-Key FHE Lintas RS"] --> J2
    end
    subgraph Tahun_3 ["TAHUN 3 (Bulan 25–36)"]
        G6["Gap 6: Kerentanan Malicious Querying Adversary (Butuh Lattice ZKP)"] --> J3["Jurnal J3 (Scopus Q1 - Survey / Teknis)"]
        J1 --> TD["Naskah Disertasi PhD Utuh (Bab 1–6)"]
        J2 --> TD
        J3 --> TD
    end
```

1. **Gap 1 (Target C1 & J1 — Tahun 1): Hambatan Evaluasi Pembagian Jaccard di Integer FHE (BFV/BGV) & Penanganan Kasus Tepi.**
   Diselesaikan melalui formulasi **Exact Cross-Multiplication Score Offset** dengan **Guard Vektor Tak-Kosong ($1 \le |\mathbf{q}|, |\mathbf{x}_i| \le w_{\max}=500$)** dan **`plain_modulus` default $t = 1.032.193$** (mencegah bug $J(\mathbf{0},\mathbf{0}) \to Z_i=0$ serta *modular wrap-around*):
   $$Z_i = (a + b)\,\langle \mathbf{q}, \mathbf{x}_i \rangle - a\,(|\mathbf{q}| + |\mathbf{x}_i|) \ge 0$$
   untuk ambang batas rasional $\tau = \frac{a}{b} \in (0,1] \cap \mathbb{Q}$ pada **Multiplicative Depth = 1** (12 rotasi kolom + 1 rotasi *row-swap* untuk $L=8.192$).
2. **Gap 2 (Target J1 Q1 — Tahun 1): Kebocoran Skor Kontinu & Peringkat Top-$k$ terhadap Serangan Korelasi LD.**
   Diselesaikan melalui **Noise-Flooded Decryption-to-Shares (PCKS)** oleh komite $M$ rumah sakit diikuti ekstraksi tanda 1-bit $\mathbb{I}(Z_i \ge 0)$ menggunakan `edaBits` di **MP-SPDZ** + pembatasan **Query Budget $B$** dengan bukti Ketaksamaan Fano (Teorema 1).
3. **Gap 3 (Target C1 & J1 Q1 — Tahun 1): Ketiadaan *Fair Benchmark* Head-to-Head FHE vs. MPC pada Dataset 1000 Genomes.**
   Diselesaikan melalui evaluasi empiris terstandarisasi yang membandingkan BFV/BGV (OpenFHE/TenSEAL/Lattigo), SMPC murni (`MP-SPDZ`), dan **Hybrid FHE-to-MPC** pada kohort **1000 Genomes JPT ($N=104$) + perluasan HAPGEN2 ($N \le 10.000$)** di jaringan LAN dan WAN.
4. **Gap 4 (Target C2 & J2 Q1 — Tahun 2): Bottleneck Pemindaian Linier $\mathcal{O}(N)$ vs. *Access Pattern Leakage* pada Indeks Pohon.**
   Diselesaikan melalui **Oblivious MinHash LSH Blocking** dengan *static dummy bucket padding* ($B_{\max}$).
5. **Gap 5 (Target J2 Q1 — Tahun 2/3): Skalabilitas Multi-Rumah Sakit di Jaringan WAN & Heterogenitas Panel VCF.**
   Diselesaikan melalui **Multiparty / Threshold BFV ($t$-of-$M$ komite rumah sakit, ukuran *ciphertext* konstan $\mathcal{O}(1)$)** + **Private Variant Set Alignment**.
6. **Gap 6 (Target Opsi J3-B Q1 — Tahun 3): Kerentanan terhadap *Malicious Querying Adversaries*.**
   Diselesaikan melalui **Lattice Zero-Knowledge Proof of Ciphertext Well-Formedness (ZK-PoK)** yang membuktikan $q_j(q_j-1)=0$ dan $w_{\min} \le |\mathbf{q}| \le w_{\max}$ tanpa membuka enkripsi.

---

## BAGIAN 5: RINCIAN PETA JALAN PUBLIKASI PhD 3 TAHUN (WAJIB TAHUN 1: 1C + 1J PUBLISHED; C2/J2/J3 EKSTENSI TAHUN 2–3)

> [!IMPORTANT]
> **Keterangan Target Wajib, Pemisahan C1 vs. J1, & Tanggal Resmi CFP:**
> 1. **Target Wajib Kelulusan (11–12 Bulan Pertama):** **1 Konferensi (C1) + 1 Jurnal Scopus Q1 (J1) berstatus PUBLISHED**. Adapun **C2, J2, dan J3** adalah **Target Lanjutan / Ekstensi Disertasi Tahun 2–3** agar tidak membebani jadwal 11–12 bulan pertama.
> 2. **Tanggal Resmi CFP C1 (*IEEE ICCE-TW 2027* dari `icce-tw.org`):** Deadline 2-Page Paper **29 Januari 2027**, Notification **1 April 2027**, Camera-Ready **20 Mei 2027**, Konferensi **31 Mei – 2 Juni 2027 (Penghu, Taiwan)**. Cadangan terverifikasi: **IEEE EMBC 2027** (Deadline Full: 24 Jan 2027 / 1-Page: 23 Apr 2027) dan **ITC-CSCC 2027** (Feb–Mar 2027).

| Kode & Target | Usulan Judul Spesifik | Gap | Inti Kontribusi & Pemisahan Bersih (Bebas Tumpang-Tindih) | Dataset & Skenario Evaluasi | Venue Utama (**Scopus Q1 / Conf**) | Venue Cadangan (**100% Scopus Q1 / Conf**) | Jadwal (*Submit $\to$ Published*) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **C1** *(Wajib Tahun 1)* | *Division-Free Jaccard Similarity Search over Encrypted Rare Genomic Variants via Cross-Multiplication in Lattice-Based Integer FHE* | **G1** | **Fokus Murni Single-Key (2 Halaman):** Formulasi *Cross-Multiplication* $Z_i = (a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$ dengan Guard 1 ($|\mathbf{q}|,|\mathbf{x}_i|\ge 1$) & Guard 2 ($t=1032193$) pada SIMD BFV/BGV (*Depth* = 1) + 1 tabel latensi *single-key*. *(Tanpa MPC & tanpa multi-RS).* | 1000 Genomes Phase 3 Chr 22 (**Tier 1a `JPT` $N=104$** & **Tier 1b `EAS` $N=504$**, $L \in \{4096, 8192\}$, $\text{MAF}_{\text{ref}} < 1\%$). | **IEEE ICCE-TW 2027** *(CFP Resmi `icce-tw.org`: Deadline **29 Jan 2027**, Conf **31 Mei–2 Jun 2027**)* | *IEEE EMBC 2027* (24 Jan / 23 Apr), *ITC-CSCC 2027* (Feb–Mar) | **Submit 29 Jan 2027 $\to$ Published IEEE Xplore Bln 9–10** |
| **J1 (Q1)** *(Wajib Tahun 1)* | *Privacy-Preserving Similar-Patient Search for Rare Disease: A Multi-Hospital Hybrid FHE-to-MPC Protocol with Strictly 1-Bit Leakage* | **G1, G2, G3** | **>70% Baru dari C1:** Komite **3-of-3 Additive Multiparty BFV** ($M=3$ RS, *semi-honest*) + *Noise-Flooded PCKS* + ekstraksi MSB 1-bit (`edaBits` di 3-party MP-SPDZ, Mode A & Mode B) + Rasio Entropi Tersisa & Query Budget $B$ + *Fair Benchmark* LAN vs. WAN. | **3-Tier Dataset (Standar Q1/Transactions):** 1000G Phase 3 Chr 22 (`N=104 JPT`, `N=504 EAS`, `N=2.504 Full 1000G` dibagi ke 3 RS $H_1, H_2, H_3$) + **NCBI ClinVar** *pathogenic spike-in* + ekspansi HAPGEN2 ($N = 10.000$, $L \in \{4096, 8192, 100000\}$) di LAN & WAN. | **IEEE Access** *(**Scopus Q1**)* | *Bioinformatics* (Q1), *IEEE JBHI* (Q1), *Computers in Biology and Medicine* (Q1) | **Submit $\le$ Bln 6 (Mar 2027) $\to$ Published Bln 11–12 (Agu–Sep 2027)** |
| **C2** *(Ekstensi Tahun 2)* | *Oblivious Locality-Sensitive Hashing with Dummy Bucket Padding for Sub-Linear Encrypted Genomic Search* | **G4** | Pengindeksan sub-linier $\mathcal{O}(N/B_{\text{buckets}})$ berbasis *Oblivious MinHash LSH* + *dummy padding* ($B_{\max}$) tanpa kebocoran pola akses + evaluasi empiris serangan kueri berulang. | 1000G + Kohort Biobank Sintetis ($N = 10.000–100.000$ pasien). | **IEEE BIBM 2027/2028** | *APBC 2028*, *RECOMB*, *ISMB*, *PoPETs* | **Submit Bln 15–17 $\to$ Published Bln 20–21** |
| **J2 (Q1)** *(Ekstensi Tahun 2/3)* | *Scalable Multi-Hospital Federated Similar-Patient Search via Threshold Homomorphic Encryption and Sub-Linear Oblivious Indexing* | **G4, G5** | **>55% Baru dari C2:** Upgrade dari *3-of-3 additive* ke **fault-tolerant $t$-of-$M$ Shamir Threshold BFV** ($M \in \{5..10\}$ RS, tahan RS *offline*, *ciphertext* $\mathcal{O}(1)$) di jaringan WAN + *Private Variant Set Alignment*. | Federasi $M \in \{5..10\}$ RS ($N = 100.000$ pasien) pada jaringan WAN multi-region (RTT 30–120 ms). | **IEEE Access** *(**Scopus Q1**)* | *IEEE TDSC* (Q1), *IEEE JBHI* (Q1), *JAMIA* (Q1), *JBI* (Q1) | **Submit Bln 21–22 $\to$ Published Bln 25–27** |
| **J3-A / J3-B (Q1)** *(Tahun 3)* | **J3-A (Survey):** *Systematic Review of Cryptographic Paradigms & LD Bounds*<br>**J3-B (Teknis):** *Defending Against Malicious Querying Adversaries via Lattice ZK-PoK* | **Sintesis G1–G6** atau **G6** | **J3-A:** Taksonomi 5 paradigma + unifikasi batas Fano.<br>**J3-B:** *Lattice ZK-PoK* ($q_j(q_j-1)=0$ & $w_{\min} \le |\mathbf{q}| \le w_{\max}$) + *Dynamic LD-Aware Budget*. | Meta-analisis literatur 2021–2026 (J3-A) atau 1000G + ClinVar di bawah serangan aktif (J3-B). | **IEEE Access** *(**Scopus Q1**)* | *Briefings in Bioinformatics* (Q1, J3-A) / *IEEE TIFS* (Q1, J3-B) | **Submit Bln 26–28 $\to$ Published Bln 31–33** |

---

## DAFTAR REFERENSI UTAMA YANG DIVERIFIKASI (2021–2026)

1. **Akkaya, G., Erdoğmuş, N., & Akgün, M.** (2025). PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption. *Bioinformatics (Oxford)*, 41(10), `btaf468`. `doi:10.1093/bioinformatics/btaf468` (**Scopus Q1**)
2. **Gong, C., Wang, X., Zhu, D., Huang, C., Ma, Z., & Ma, J.** (2025). Enabling Efficient and Privacy-Preserving Sequence Similarity Query on Encrypted Genomes. *IEEE Transactions on Dependable and Secure Computing (IEEE TDSC)*, 22(6), 6058–6073. `doi:10.1109/TDSC.2025.3580140` (**Scopus Q1**)
3. **Namazi, M., Farahpoor, M., Ayday, E., & Pérez-González, F.** (2025). Privacy-preserving framework for genomic computations via multi-key homomorphic encryption. *Bioinformatics (Oxford)*, 41(3), `btae754`. `doi:10.1093/bioinformatics/btae754` (**Scopus Q1**)
4. **Saleem, K., Cicek, A. E., & Sav, S.** (2025). Beacon Reconstruction Attack: Reconstruction of genomes in genomic data-sharing beacons using summary statistics. *Bioinformatics (Oxford)*, 41(6), `btaf273`. `doi:10.1093/bioinformatics/btaf273` (**Scopus Q1**); & **Saleem, K., & Sav, S.** (2026). A joint optimization-based novel attack for genomic beacon reconstruction. *Turkish Journal of Electrical Engineering and Computer Sciences*, 34(2), 214–233. `doi:10.55730/1300-0632.4171`.
5. **Gao, J., Palanikumar, Y., Mouris, D., Nguyen, D. T., & Trieu, N.** (2025). SecurED: Secure Multiparty Edit Distance for Genomic Sequences. *Proceedings on Privacy Enhancing Technologies (PoPETs)*, 2025(2), 479–493. `doi:10.56553/popets-2025-0072` (**Scopus Q1**)
6. **Blindenbach, J., Kang, J., Hong, S., Karam, C., Lehner, T., & Gürsoy, G.** (2024). SQUiD: ultra-secure storage and analysis of genetic data for the advancement of precision medicine. *Genome Biology*, 25(1), 314. `doi:10.1186/s13059-024-03447-9` (**Scopus Q1**)
7. **Hong, S., et al.** (2024). SF-Relate: secure and federated relatedness estimation across biobanks. *Genome Research*, 34, 1–13. `doi:10.1101/gr.279057.124` (**Scopus Q1**)
8. **Bataa, M., Song, S., Park, K., Kim, M., Cheon, J. H., & Kim, S.** (2024). Finding Highly Similar Regions of Genomic Sequences Through Homomorphic Encryption. *Journal of Computational Biology*, 31(4), 312–328. `doi:10.1089/cmb.2023.0241` (**Scopus Q2**)
9. **Al Aziz, M. M., Tamal, M. T. M., & Mohammed, N.** (2024). Secure Genomic String Search with Parallel Homomorphic Encryption. *Information (MDPI)*, 15(1), 40. `doi:10.3390/info15010040` (**Scopus Q2**)
10. **Li, B., Zhou, F., Wang, Q., & Feng, D.** (2023). A Secure and Efficient Dynamic Analysis Scheme for Genome Data within SGX-Assisted Servers (SEDASGX). *Electronics (MDPI)*, 12(24), 5004. `doi:10.3390/electronics12245004` (**Scopus Q2**)
11. **Geva, R., Gusev, A., Polyakov, Y., Micciancio, D., Vaikuntanathan, V., Al Badawi, A., Goldwasser, S., et al.** (2023). Collaborative privacy-preserving analysis of oncological data using multiparty homomorphic encryption. *Proceedings of the National Academy of Sciences (PNAS)*, 120(33), `e2304415120`. `doi:10.1073/pnas.2304415120` (**Scopus Q1**)
12. **Zhu, X., Ayday, E., Vitenberg, R., & Veeraragavan, N. R.** (2022). Privacy-Preserving Search for a Similar Genomic Makeup in the Cloud. *IEEE Transactions on Dependable and Secure Computing (IEEE TDSC)*, 19(4), 2771–2788. `doi:10.1109/TDSC.2021.3074327` (**Scopus Q1**)
13. **Sav, S., Pyrgelis, A., Troncoso-Pastoriza, J. R., Froelicher, D., & Hubaux, J.-P.** (2022). Privacy-preserving federated neural network learning for disease-associated cell classification. *Genome Research*, 32(3), 533–543. `doi:10.1101/gr.276139.121` (**Scopus Q1**)
14. **Jafarbeiki, S., Sakzad, A., & Steinfeld, R.** (2022). PrivGenDB: Efficient and privacy-preserving query executions over encrypted SNP-Phenotype database. *Informatics in Medicine Unlocked*, 31, 100988. `doi:10.1016/j.imu.2022.100988` (**Scopus Q2**)
15. **Froelicher, D., Troncoso-Pastoriza, J. R., Pyrgelis, A., Sav, S., Sousa, J. S., Bossuat, J.-P., & Hubaux, J.-P.** (2021). Truly privacy-preserving federated analytics for precision medicine with multiparty homomorphic encryption. *Nature Communications*, 12, 5910. `doi:10.1038/s41467-021-25972-y` (**Scopus Q1**)
16. **Ayoz, K., Ayday, E., & Cicek, A. E.** (2021). Genome Reconstruction Attacks Against Genomic Data-Sharing Beacons. *Proceedings on Privacy Enhancing Technologies (PoPETs)*, 2021(3), 28–48. `doi:10.2478/popets-2021-0036` (**Scopus Q1**)
17. **Escudero, D., Ghosh, S., Keller, M., Rachuri, R., & Scholl, P.** (2020). Improved Primitives for MPC over Mixed Arithmetic-Binary Circuits (`edaBits`). *Advances in Cryptology – CRYPTO 2020*, LNCS 12171, 823–852. `doi:10.1007/978-3-030-56880-1_29` (**Top-Tier Crypto**)
18. **Keller, M.** (2020). MP-SPDZ: A Versatile Framework for Multi-Party Computation. *ACM SIGSAC Conference on Computer and Communications Security (ACM CCS 2020)*, 1575–1590. `doi:10.1145/3372297.3417872` (**Top-Tier Crypto**)
