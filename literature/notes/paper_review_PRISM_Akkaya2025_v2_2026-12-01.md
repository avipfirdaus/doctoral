# Paper review — PRISM (Akkaya, Erdoğmuş & Akgün, *Bioinformatics* 2025) — v2

> **Status:** v2, 2026-12-01, ditulis Claude (thread "Paper review PRISM 2025", brief `research_management/task_specs/PREV1_paper_reviews_Shimizu_PRISM.md`). Merevisi v1 berdasarkan review independen **REV20** (Antigravity, `internal_review/reviews/review_PREV1_paper_reviews_v1_2026-12-01.md` Bagian I: TERIMA DENGAN REVISI, 0 kritis / 2 mayor / 2 minor). **v2 belum dicek ulang reviewer.** v1 diarsipkan di `_archive/literature/notes/paper_review_PRISM_Akkaya2025_v1_2026-12-01.md`.
>
> **Changelog v1 → v2** (rincian per temuan di §10)
> - **P-M1:** §7 diselaraskan dengan CLAUDE.md §7 dan proposal v7 §3a/§3d/§3e: daftar "jangan klaim" untuk komponen C1/J1, Teorema 1 sebagai lemma sekunder, kebocoran c_i/|q|/q ke RS di C1, perbandingan "lebih lemah" dipisah per pihak.
> - **P-M2:** Gambar 3 saya baca sendiri. Analisis "beyond 256 samples" dikoreksi: titik silang terjadi antara 128 dan 256 sampel. Asimetri mesin/jaringan PRISM vs 2PC ditambahkan. Angka 1024 core ditandai sebagai tidak jelas diukur atau diproyeksikan.
> - **P-m1:** ditambahkan alur §4/Gbr. 2 vs §5.2, konflik ClinVar dengan ADD-IN, de novo tanpa Q[i], dan kemiringan Gbr. 4.
> - **P-m2:** dana Open Access Tübingen; tag [FAKTA]/[ANALISIS]; rentang "(−1, 1 − s)"; catatan depth J1.
> **Sumber yang saya baca sendiri hari ini:** teks penuh PMC `PMC12512125` (HTML, diunduh 2026-12-01) — §1–§8, Algoritma 1–4, Tabel 1–7, Acknowledgements, Funding, Data availability, daftar pustaka. Dicek silang dengan JATS XML Europe PMC (`/fullTextXML`).
> **Suplemen:** tidak ada. JATS XML tidak memuat elemen `<supplementary-material>` (0 kemunculan kata "supplementary"); halaman PMC juga tidak mencantumkan berkas suplemen. Halaman OUP menolak akses otomatis (HTTP 403), jadi saya tidak bisa memastikan dari situs penerbit **[PERLU VERIFIKASI di academic.oup.com]**.
> **Gambar 1–4:** di v1 hanya caption yang terbaca. Di v2, **Gambar 2, 3, dan 4 saya lihat sendiri** (JPEG PMC `btaf468f2/f3/f4.jpg`, 675×372 / 700×344 / 700×342 px, MD5 `8230540b…`, `a13c170d…`, `d841738a…`, diunduh 2026-12-01). Gambar 3–4 memakai sumbu log–log (runtime dalam menit vs 2^4–2^8 sampel). Semua angka yang dibaca dari grafik ditandai **[dibaca dari grafik, ±]**: resolusinya rendah, jadi ketelitiannya kira-kira satu digit bermakna. Gambar 1 (contoh VCF dari Danecek dkk.) tidak saya buka.
> **Kode:** tidak saya baca ulang hari ini. Temuan kode diambil dari catatan lama `literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md` §5 (audit `github.com/mdppml/PRISM` commit `f67470a`, lolos cek REV11) dan diberi label **[catatan lama v2]**.
> **Label:** **[FAKTA paper §x]** = isi paper dengan lokasinya; **[ANALISIS]** = pendapat saya. Tidak ada angka eksperimen kita di sini.

---

## 0. Ringkasan 1 halaman (untuk rapat dengan Sensei)

**Masalah.** Data genom penyakit langka tersebar di banyak rumah sakit dan dilindungi aturan privasi (GDPR), sehingga analisis bersama sulit. MPC biasanya butuh beberapa server yang tidak boleh berkolusi dan banyak komunikasi (§1, §2.2).

**Ide inti.** Rumah sakit mengenkripsi genotipe pasien dengan BFV (OpenFHE) di bawah satu kunci publik bersama, lalu mengunggahnya ke **satu cloud**. Peneliti mengirim kueri terenkripsi berupa pola genotipe yang diharapkan per anggota keluarga. Cloud menyaring **setiap varian satu per satu** menurut model pewarisan Mendel (resesif, dominan, de novo). Hasil terenkripsi didekripsi bersama oleh *Key Management Committee* dan **plaintext-nya diterima peneliti** (§4, §5.2). Ada dua resep:
- **MUL-IN:** banyak perkalian, depth 12, keluaran = **jumlah** varian yang lolos.
- **ADD-IN:** banyak penjumlahan, depth 2, keluaran = vektor teracak berisi **0 (lolos)** atau nilai acak (gagal) (§4.3, Alg. 1–4).

**Hasil utama (angka dari paper).**
- ADD-IN hingga **17×** lebih cepat (resesif/dominan) dan **22×** (de novo) dibanding MUL-IN (abstrak, §7). Contoh: 1,6 juta varian / 128 sampel = **15 s vs 4 menit 14 s**; 6,4 juta varian / 16 sampel de novo = **1,5 s vs 33 s** (§7).
- Data nyata: eksom 2 trio *cerebrofaciothoracic dysplasia*, MUL-IN resesif, **1,831 / 1,827 menit**, gen penyebab TMCO1 ditemukan (Tabel 2).
- Ciphertext hasil: MUL-IN **10,5 MB**, ADD-IN **201–805 MB**; dekripsi 4 anggota panitia **216–222 ms** (MUL-IN) vs **359 ms – 1 s 289 ms** (ADD-IN) (Tabel 5–6). Dekripsi ADD-IN naik dari **508 ms** (2 anggota) ke **979 ms** (8 anggota) (Tabel 7).
- Mesin: 360 vCPU AMD Genoa, 708 GB RAM, 256 thread (§6).
- Versus 2PC Akgün dkk. 2021 (Gbr. 3, dibaca sendiri): ADD-IN lebih cepat sampai 128 sampel, tetapi **pada 256 sampel 2PC sudah lebih cepat** di ketiga ukuran varian. Pembandingnya pun timpang: PRISM 360 vCPU tanpa jaringan, 2PC 2 × 44 vCPU lewat WAN 127 ms [dibaca dari grafik + ANALISIS; lihat §5].

**3 kelebihan.**
1. Hasil **eksak** (BFV bilangan bulat) dan **tanpa interaksi selama komputasi** di satu cloud; dibandingkan langsung dengan 2PC Akgün dkk. 2021 (§6.2).
2. Kunci rahasia dibagi ke panitia (DKG OpenFHE), sehingga tidak ada satu pihak pun yang memegang kunci utuh (§5.2); biaya dekripsi 2→8 anggota dilaporkan (Tabel 7).
3. Diuji pada pasien nyata (TMCO1) dan skala jutaan varian; kode terbuka di GitHub.

**3 kelemahan.**
1. **Peneliti menerima plaintext** (jumlah atau vektor nol/acak). Perlindungan terhadap peneliti yang "kepo" bergantung pada **tata kelola** (persetujuan kohort, review kueri, larangan kueri satu varian/satu gen, saringan temuan insidental; §5.4), bukan kriptografi. Tidak ada analisis kebocoran kueri berulang; *membership inference* dinyatakan di luar cakupan (§5.4).
2. **Tidak ada definisi keamanan formal maupun bukti.** §5 hanya merujuk keamanan semantik BFV. Teks tidak konsisten: §1/§5 menyebut *Threshold FHE t-out-of-n*, tetapi §2.1 menyebut "PRISM's single-key model". Kode publik (commit `f67470a`) memakai kunci aditif **N-of-N** [catatan lama v2, K1].
3. **Parameter tidak lengkap:** *n*, *t*, *q*, parameter *noise flooding*, waktu/komunikasi DKG tidak dilaporkan. Asal data timing tidak dijelaskan; ada salah tulis pseudokode (Alg. 2 baris 9 mengurangi E(s); kode memakai 2s) dan rentang "(−1, 1 − s)" yang tidak cocok dengan kode [catatan lama v2, K10].

**Hubungannya dengan riset kita (3–5 kalimat).**
PRISM adalah karya terdekat dari sisi **domain + skema** (penyakit langka, BFV OpenFHE, kunci kolektif tanpa *trusted dealer*), jadi kita **tidak boleh** mengklaim "pertama memakai threshold/multiparty BFV OpenFHE untuk penyakit langka". Bedanya konkret pada **fungsi** (PRISM: filter per lokus dalam satu keluarga/kohort; kita: kemiripan himpunan multi-lokus antar pasien tak berkerabat dengan offset Jaccard Z_i), **uji akhir** (PRISM: "= 0", tahan pembungkusan mod *t*; kita: uji tanda, butuh Guard 2), dan **keluaran** (PRISM: plaintext ke peneliti; J1 kita: 1 bit lewat Enc2Share + MP-SPDZ dengan Query Budget B). Enc2Share, rilis 1 bit, Query Budget, dan offset Z_i masing-masing **sudah terbit** di karya lain (CLAUDE.md §7; proposal v7 §3e), jadi pembeda terhadap PRISM ini bukan klaim kebaruan. Untuk **C1 single-key**, PRISM justru **lebih kuat terhadap pemegang kunci**: RS pemegang kunci di C1 belajar c_i, |q|, dan sebagian besar q (v7 §3a), sehingga C1 tidak boleh diklaim "lebih privat" dari PRISM. PRISM berguna sebagai rujukan pola DKG OpenFHE untuk J1 dan sebagai contoh model "plaintext + tata kelola" tanpa kuantifikasi kebocoran.

---

## 1. Metadata

| Hal | Isi | Sumber |
|---|---|---|
| Judul | *PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption* | Crossref (dicek 2026-12-01) |
| Penulis | Güliz Akkaya (İzmir Institute of Technology), Nesli Erdoğmuş (İzmir Institute of Technology), Mete Akgün (University of Tübingen: Dept. Computer Science + Institute for Bioinformatics and Medical Informatics) | Crossref + afiliasi di PMC |
| Penulis korespondensi | Akkaya dan Akgün | PMC |
| Venue | *Bioinformatics* 41(10), article number btaf468, Oktober 2025 (collection); terbit daring 23 Agu 2025; cetak 2 Okt 2025 | Crossref `published-online` 2025-08-23, `published-print` 2025-10-02; PMC |
| DOI | `10.1093/bioinformatics/btaf468` — cocok dengan CLAUDE.md §4 #1 | Crossref API |
| PMCID / PMID | PMC12512125 / 40848286 | PMC |
| Riwayat | Received 24 Apr 2025; Revised 30 Jul 2025; Accepted 20 Agu 2025; Associate Editor: Christina Kendziorski | PMC |
| Lisensi | CC BY 4.0 | Crossref + PMC |
| Pendanaan | DFG 545857928; BMBF 01ZZ2010; Open Access Publication Fund of the University of Tübingen | §Funding; Crossref `funder` (3 entri) |
| Kode | `https://github.com/mdppml/PRISM.git` (abstrak). Repo tanpa berkas LICENSE [catatan lama v2 §5.1] | abstrak |
| Data | Abstrak: "source code and the data used in this work can be found in" GitHub. *Data availability*: "No new data were generated or analysed". Data pasien tidak dibagikan; repo hanya berisi generator data acak [catatan lama v2 §4.2] | abstrak; *Data availability* |
| Suplemen | Tidak ada (lihat kepala berkas) | JATS XML |

---

## 2. Masalah, motivasi, dan model ancaman

### 2.1 Masalah dan motivasi [FAKTA paper §1, §2]
- Data per institusi sedikit dan aturan privasi ketat; analisis kolaboratif diperlukan (§1).
- MPC "often requires multiple non-colluding servers" dan komunikasi besar (§1, §2.2). PRISM memindahkan beban dari komunikasi ke komputasi di satu server (§2.2, §2.4).
- Pembanding langsung satu-satunya untuk filter pewarisan: 2PC Akgün dkk. 2021, yang tidak mendukung de novo (§6.2, §6.3).
- Klaim kebaruan: "first study that utilizes FHE for privacy-preserving rare disease analysis across multiple inheritance models" (abstrak, §1, §8).

### 2.2 Pihak dan asumsi [FAKTA paper §5.1–§5.4]

| Pihak | Peran | Asumsi |
|---|---|---|
| Data Owners (rumah sakit) | Mengenkripsi data dengan *pk* bersama, unggah ke cloud | Tidak dirinci |
| Key Management Committee (3–5 institusi) | DKG; dekripsi parsial | Paling banyak *t* − 1 anggota berkolusi ("t-out-of-n", §5.1) |
| Cloud Server | Menghitung filter | *Honest-but-curious*; dilindungi keamanan semantik BFV (§5.1) |
| Researcher | Mengirim kueri, menggabungkan dekripsi parsial, menerima plaintext | "trusted to handle the final decrypted results responsibly" (§5.1); di §5.4 dimodelkan *honest-but-curious* |

### 2.3 Apa yang dilindungi dan apa yang bocor
- **Dilindungi dari cloud:** genotipe dan kueri (keamanan semantik BFV) [FAKTA §5.1].
- **Bocor ke peneliti:** MUL-IN → jumlah varian lolos; ADD-IN → vektor teracak berisi 0 untuk varian lolos dan nilai acak untuk yang gagal. Paper mengklaim vektor ini "does not link them to their original location or reveal the genotypes of non-matching variants" [FAKTA §5.3].
- **Pertahanan terhadap peneliti** = tata kelola: akses hanya ke keluarga/kohort yang disetujui (§5.4.1), review kueri wajib dan *query bundling* — kueri satu varian atau satu gen dilarang (§5.4.2), saringan otomatis temuan insidental terhadap basis data mutasi (contoh ClinVar) sebelum daftar dirilis (§5.4.3).
- **Di luar cakupan:** *membership inference* dan *uniqueness attack* terhadap kohort yang disetujui (§5.4).
- **[ANALISIS]**
  - Klaim §5.3 untuk ADD-IN hanya sebagian benar: di kode, shuffle hanya mengacak **urutan ciphertext blok** (blok 25.000 varian), bukan slot di dalam blok, dan vektor acak *r* (1–1000) dipakai ulang untuk semua blok [catatan lama v2, K4–K5].
  - MUL-IN mengembalikan satu angka, tetapi Tabel 2 menampilkan nama gen dan "#Revealed variants". Paper tidak menjelaskan bagaimana identitas varian diperoleh dari keluaran berupa jumlah. Hal yang sama berlaku untuk penyaringan ClinVar §5.4.3, yang membutuhkan daftar varian, bukan jumlah.
  - **Konflik yang sama juga berlaku untuk ADD-IN (v2, REV20 P-m1):** §5.4.3 menyaring "the final list of candidate variants" terhadap ClinVar, padahal §5.3 mengklaim vektor ADD-IN "does not link them to their original location". Untuk mencocokkan dengan ClinVar, posisi/identitas varian harus diketahui oleh pihak yang menjalankan saringan. Paper tidak menjelaskan siapa yang memegang pemetaan lokasi ini (cloud yang mengacak? panitia?) dan bagaimana pemetaan itu tidak sampai ke peneliti. Jadi, salah satu klaim §5.3 atau §5.4.3 tidak bisa berlaku penuh bersamaan.
  - Model ancaman tidak membahas **peneliti berkolusi dengan cloud** (cloud tahu permutasi shuffle) maupun cloud yang menyimpang (malicious).
  - Tidak dibahas: IND-CPA^D / kebocoran noise dari dekripsi sah pada FHE eksak dan threshold (Cheon dkk. CCS 2024; Checri dkk. CRYPTO 2024; CLAUDE.md §4 #10), dan *noise flooding* pada dekripsi parsial.

---

## 3. Metode

### 3.1 Primitif [FAKTA §3.2, §5.2, §6]
- BFV-RNS (Bajard dkk. 2017) di OpenFHE, keamanan RLWE, 128-bit; depth 2 (ADD-IN) atau 12 (MUL-IN).
- DKG interaktif OpenFHE → satu *pk* bersama; tiap anggota memegang *sk_i*; dekripsi interaktif: tiap anggota mengirim dekripsi parsial ke peneliti, peneliti menggabungkan (§5.2).
- SIMD: data dipecah per blok, satu blok = satu vektor = satu plaintext (§4.2, §4.3); multithreading per blok (§4.3).
- **Tidak ada** di paper: nilai *n*, *t*, *q*, ukuran blok, distribusi kunci, parameter *smudging*. Dari kode: *n* = 65536, *t* = 7.340.033, blok 25.000 varian [catatan lama v2 §4.1].

### 3.2 Pengkodean genotipe [FAKTA §4.1, Tabel 1]
`./.` → 00, `0/0` → 00, `x/0` → 01 (heterozigot "disease-causing"), `x/x` → 10 (homozigot "disease-causing"), dengan x > 0.
**[ANALISIS]** Data hilang disamakan dengan 0/0; semua alel ALT digabung; varian multialelik dan `0/x` tidak dibahas. Dua digit diproses sebagai dua ciphertext terpisah ("first and second allelic values", Alg. 1 baris 8).

### 3.3 Protokol langkah demi langkah [FAKTA §4, Gbr. 2 (dilihat sendiri di v2), §5.2]
1. Panitia menjalankan DKG → *pk*.
2. Rumah sakit mengenkripsi data numerik dengan *pk*; data dikumpulkan di cloud.
3. Peneliti mengirim kueri terenkripsi berisi kriteria pewarisan (kueri disetujui panitia dulu, §5.4.2). **Catatan (v2, REV20 P-m1):** ini hanya berlaku untuk resesif/dominan (Alg. 1–2 punya masukan Q[i]). Alg. 3–4 (de novo) **tidak punya vektor kueri Q[i]**; masukannya hanya himpunan sampel *affected* V_a dan *unaffected* V_u. Untuk de novo, "kueri" peneliti praktis berupa pembagian sampel affected/unaffected. Paper tidak menjelaskan apakah pembagian ini dirahasiakan dari cloud.
4. Cloud menyaring varian secara homomorfik (Alg. 1–4).
5. Hasil terenkripsi → dekripsi parsial oleh anggota panitia → peneliti menggabungkan → plaintext.
6. Daftar kandidat disaring otomatis terhadap basis data mutasi (temuan insidental), lalu dirilis (§5.4.3).

**Inkonsistensi alur langkah 5 (v2, REV20 P-m1) [FAKTA + ANALISIS]:**
- **§4 (paragraf pembuka) dan Gbr. 2:** cloud mengirim hasil terfilter **langsung ke rumah sakit anggota panitia** ("The filtered data are transmitted to the hospitals that are part of the key management committee"). Di Gbr. 2, Hospital A dan B diberi bingkai merah (anggota panitia) dan menerima "Filtered Data" dari cloud; dua panah "Partial Decryption Result 1/2" menuju peneliti. Hospital C dan D hanya mengunggah genom. Peneliti hanya mengirim "Query" ke cloud.
- **§5.2:** "After the researcher receives the final encrypted result from the cloud, she must initiate an interactive decryption protocol … The researcher sends the ciphertext to at least t members of the committee." Di sini **peneliti** yang menerima ciphertext dari cloud lalu meneruskannya ke panitia.
- **[ANALISIS]** Bedanya penting untuk model ancaman. Pada versi §5.2, peneliti memegang ciphertext hasil dan menentukan anggota mana yang dimintai dekripsi. Pada versi §4/Gbr. 2, panitia yang menerima hasil dan bisa menolak sebelum ada yang sampai ke peneliti. Paper tidak memilih salah satunya.

### 3.4 Rumus inti (nomor algoritma di paper) [FAKTA Alg. 1–4, Tabel 3–4, kecuali butir bertanda ANALISIS]
Notasi: *v* = nilai digit data, *q* = nilai digit kueri, *s* = jumlah sampel, *a*/*u* = jumlah *affected*/*unaffected*, E(·) = ciphertext.

- **Indikator kesamaan per digit (Alg. 1 & 2 baris 2–5):** (v − q)(q − v) + 1 = 1 − (v − q)², bernilai 1 bila v = q dan 0 bila v ≠ q (untuk v, q ∈ {0,1}).
- **Alg. 1 — MUL-IN resesif/dominan:** kalikan semua indikator semua sampel (MULMANY, baris 7), kalikan hasil digit pertama dan kedua (baris 8), jumlahkan semua varian (SUM, baris 9) → **jumlah varian yang cocok**.
- **Alg. 2 — ADD-IN resesif/dominan:** jumlahkan indikator (ADDMANY, baris 7), tambahkan kedua digit (baris 8), kurangi E(s) (baris 9), kalikan E(r) acak (baris 10), shuffle (baris 11) → 0 bila lolos.
  - **[ANALISIS]** Setelah baris 8 rentangnya 0..2s, jadi baris 9 seharusnya mengurangi 2s; kode memang memakai 2s [catatan lama v2, P-3/K10].
  - **[ANALISIS] Rentang "(−1, 1 − s)" di §4.3 keliru dalam tiga hal (diperjelas di v2, REV20 P-m2):**
    1. Ujung-ujungnya ditulis terbalik: −1 > 1 − s untuk s ≥ 3, jadi interval yang benar harus ditulis dari bawah ke atas.
    2. Bahkan untuk **satu digit**, nilai gagal adalah {−s, …, −1} (jumlah s indikator dikurangi s). Ujung bawahnya −s, bukan 1 − s.
    3. Untuk **dua digit** seperti di Alg. 2 dan kode, nilai gagal adalah {−2s, …, −1}, sebelum dikali *r*.
- *Tabel 3–4 di bawah:* rumusnya [FAKTA]; tafsiran *v* dan catatan satuan [ANALISIS].
- **Alg. 3 — MUL-IN de novo:** M_a = Π Va[i] (baris 1); M_u = Π (1 − Vu[i]) (baris 2–5); R = M_a · M_u per digit (baris 6); tambahkan kedua digit (baris 7); SUM (baris 8).
- **Alg. 4 — ADD-IN de novo:** Σ Va[i] + Σ(1 − Vu[i]) − (a + u) per digit (baris 1–7); kalikan kedua digit (baris 8) → 0 bila salah satu digit lolos; × E(r) (baris 9); shuffle (baris 10).
- **Jumlah operasi (Tabel 3–4) [FAKTA]:** res/dom MUL-IN 4s − 1 perkalian, 6s + v − 1 penjumlahan; ADD-IN 2s + 1 dan 8·s. De novo MUL-IN 2a + 2u − 2 dan 2u + v; ADD-IN 2 dan 2a + 4u. **Simbol *v* tidak didefinisikan di paper** [FAKTA].
  - **[ANALISIS]** Dari kode, *v* paling cocok dibaca sebagai jumlah blok, dan dua rumus MUL-IN mencampur biaya per blok dengan biaya lintas blok [catatan lama v2, P-1].

---

## 4. Analisis keamanan [FAKTA §5]
- **Definisi formal:** tidak ditemukan. Tidak ada fungsi ideal, simulator, atau game.
- **Teorema/bukti:** tidak ditemukan. Klaim keamanan disandarkan pada "semantic security of the underlying threshold homomorphic encryption scheme" (§5, kalimat pembuka) dan model kepercayaan t-out-of-n (§5.1).
- **Serangan yang dibahas:** peneliti yang menyalahgunakan akses untuk belajar pasien lain atau temuan insidental (§5.4). Pertahanannya tata kelola (§5.4.1–§5.4.3), disebut sebagai "multi-layered security model".
- **Serangan yang disebut di luar cakupan:** *membership inference*, *uniqueness attacks* (§5.4).
- **Tidak dibahas:** kueri berulang/adaptif, kolusi cloud–peneliti, cloud *malicious*, kueri tidak wellformed dari peneliti (mis. nilai kueri di luar {0,1}), IND-CPA^D, *noise flooding* dekripsi parsial, kebocoran dari jumlah (MUL-IN) atau dari pola nilai acak (ADD-IN).
- **[ANALISIS] Seberapa formal:** rendah. Bagian keamanan adalah deskripsi model kepercayaan dan kebijakan, bukan analisis kriptografis. Klaim §7 bahwa threshold "moving the system's security from a policy-based to a cryptographically-enforced guarantee" berlaku untuk akses ke kunci, tetapi tidak untuk apa yang dipelajari peneliti dari keluaran sah.

---

## 5. Eksperimen

| Hal | Isi | Lokasi |
|---|---|---|
| Mesin | Google Cloud high-CPU, 360 vCPU AMD Genoa, 708 GB RAM; OpenMP 256 thread | §6 |
| Skema | BFV-RNS, OpenFHE, 128-bit; depth 2 (ADD-IN) / 12 (MUL-IN) | §6 |
| Data nyata | Eksom 6 pasien *cerebrofaciothoracic dysplasia* (Alanay dkk. 2014); VEP Ensembl 91, hg19; disaring "rare (freq <5%)", dampak high/moderate (filter_vep, VCF Explorer) | §6.1 |
| Data timing | 1,6 / 3,2 / 6,4 juta varian; 16–256 sampel. **Asal data tidak dijelaskan di paper.** Kode: data acak `std::rand()` tanpa seed, 4 sampel acak + 1 sampel nol dipakai ulang [catatan lama v2 §4.2, K11] | §6.2–§6.3 |
| Panitia | 4 anggota (Tabel 5–6); 2/4/8 (Tabel 7) | §7 |
| Pembanding | 2PC Akgün dkk. 2021: dua server Google Cloud di lokasi berbeda, 44 vCPU, 176 GB, latensi 127 ms, 154 Mbps; hanya resesif/dominan | §6.2 |
| Yang diukur | Waktu sisi server saja ("server-side computation only", §6.2), ukuran ciphertext hasil, waktu dekripsi interaktif, ukuran pk/sk | §6, §7 |

**Asimetri mesin dan jaringan PRISM vs 2PC (v2, REV20 P-M2) [FAKTA §6, §6.2 + ANALISIS]:**
- PRISM: **satu** mesin 360 vCPU / 708 GB, 256 thread, dan yang dilaporkan hanya waktu komputasi server (tanpa unggah, tanpa jaringan).
- 2PC: **dua** server masing-masing 44 vCPU / 176 GB (total 88 vCPU, ±4× lebih sedikit dari PRISM) yang berkomunikasi lewat WAN 127 ms / 154 Mbps; waktu 2PC dengan sendirinya memuat latensi jaringan.
- Paper tidak menyebut apakah angka 2PC diukur ulang atau diambil dari Akgün dkk. 2021 ("The 2PC setup … used …", §6.2). Paper juga tidak mengoreksi perbedaan sumber daya ini.
- **[ANALISIS]** Pembandingan ini menguntungkan PRISM, tetapi pada 256 sampel 2PC tetap lebih cepat (Gbr. 3, di bawah). Jadi kesimpulan "ADD-IN comparable to 2PC" (§6.2) bergantung pada mesin PRISM yang jauh lebih besar.

**Angka utama [FAKTA, persis dari teks/tabel paper kecuali yang diberi tanda]:**
- **Tabel 2 (MUL-IN resesif, "6.4M variant vectors"):** trio 1: varian langka ibu/ayah/proband = 860/967/1053, revealed 12, gen TMCO1, MUC12, UBXN11, **1,831 menit**; trio 2: 1062/906/1035, revealed 7, TMCO1, MUC12, **1,827 menit**.
- **§7:** 1,6 juta / 128 sampel res/dom: ADD-IN **15 s** vs MUL-IN **4 min 14 s**; 6,4 juta / 16 sampel de novo: **1,5 s** vs **33 s**. Unggah sekali per institusi **805 MB** untuk 6,4 juta varian.
- **§7, angka 1024 core — status tidak jelas (v2, REV20 P-M2):** "With more cores (e.g. 1024), ADD-IN processes 4096 samples/6.4M variants in minutes (7.05 min recessive/dominant, 1.65 min de novo)".
  - [FAKTA] Mesin uji di §6 hanya 360 vCPU. Paper tidak menyebut mesin 1024 core, tidak ada tabel atau gambar untuk 4096 sampel, dan tidak menyatakan apakah angka ini diukur atau dihitung.
  - [ANALISIS] Kedua angka cocok dengan proyeksi linear dari titik 256 sampel di Gbr. 3–4: × (4096/256) sampel ÷ (1024/256) core = × 4. ADD-IN res/dom 6,4 M di 256 sampel ≈ 1,7–1,75 min → ≈ 7,0 min; de novo ≈ 0,41 min → ≈ 1,6 min [dibaca dari grafik, ±].
  - **Perlakuan:** anggap sebagai **proyeksi** di luar mesin uji sampai paper menunjukkan sebaliknya. Jangan dikutip sebagai hasil pengukuran.
- **Tabel 5 (res/dom, 4 anggota):** 1,6 M: 10,5 MB / 222 ms vs 201 MB / 372 ms; 3,2 M: 10,5 MB / 218 ms vs 403 MB / 698 ms; 6,4 M: 10,5 MB / 216 ms vs 805 MB / 1 s 258 ms (MUL-IN vs ADD-IN).
- **Tabel 6 (de novo, 4 anggota):** 1,6 M: 10,5 MB / 218 ms vs 201 MB / 359 ms; 3,2 M: 10,5 MB / 220 ms vs 403 MB / 665 ms; 6,4 M: 10,5 MB / 219 ms vs 805 MB / 1 s 289 ms.
- **Tabel 7 (res/dom, 3,2 M):** MUL-IN 2/4/8 anggota: ct 10,5 MB, pk 10,5 MB, sk 5,3 MB, dek. 214/218/224 ms; ADD-IN: ct 403 MB, pk 3,2 MB, sk 1,6 MB, dek. 508/698/979 ms.
- **Gbr. 3–4, teks paper [FAKTA]:** waktu naik hampir linear; ADD-IN "comparable to 2PC … up to 128 samples, but 2PC shows better runtime scaling beyond 256 samples" (§6.2); de novo: "MUL-IN runtime grows linearly; ADD-IN shows much flatter growth" (§6.3).

**Gbr. 3 dibaca sendiri (v2, REV20 P-M2) [dibaca dari grafik, ±; log–log; runtime dalam menit]:**

| Sampel | Ukuran | ADD-IN | 2PC | Yang lebih cepat |
|---|---|---|---|---|
| 2^4 = 16 | 1,6 M / 3,2 M / 6,4 M | ≈ 0,035 / 0,06 / 0,11 | ≈ 0,19 / 0,32 / 0,58 | ADD-IN |
| 2^7 = 128 | 1,6 M / 3,2 M / 6,4 M | ≈ 0,24 / 0,48 / 0,88 | ≈ 0,31 / 0,60 / 1,1 | ADD-IN (selisih kecil) |
| 2^8 = 256 | 1,6 M / 3,2 M / 6,4 M | ≈ 0,50 / 0,95 / 1,7 | ≈ 0,37 / 0,67 / 1,3 | **2PC** |

- MUL-IN pada 256 sampel ≈ 8,6 / 12 / 20 min (1,6 / 3,2 / 6,4 M).
- Cek silang dengan teks §7: ADD-IN 1,6 M / 128 ≈ 0,24 min ≈ 15 s ✓; MUL-IN ≈ 4,2 min ≈ 4 min 14 s ✓.
- Garis 2PC jauh lebih landai di log–log (naik ±2× dari 16 ke 256 sampel), sedangkan ADD-IN naik ±15× pada rentang yang sama.

**[ANALISIS]**
- **Koreksi v1:** di v1 saya menulis bahwa "beyond 256 samples" berasal dari titik di luar gambar. Itu keliru, karena saya belum melihat grafiknya. Pada gambar, **titik silang ADD-IN vs 2PC berada antara 128 dan 256 sampel di ketiga ukuran varian, dan pada 256 sampel (titik yang ada di gambar) 2PC sudah lebih cepat.** Frasa paper "beyond 256 samples" justru menggeser titik balik ke kanan; "beyond 128 samples" lebih tepat.
- Rasio 17×: 254 s / 15 s ≈ 16,9 (cocok). Rasio 22×: 33 / 1,5 = 22 (cocok; Gbr. 4 di 16 sampel, 6,4 M: MUL-IN ≈ 0,55 min, ADD-IN ≈ 0,025 min [dibaca dari grafik]).
- **Gbr. 4 dibaca sendiri (v2, REV20 P-m1) [dibaca dari grafik, ±]:** dari 16 ke 256 sampel, MUL-IN naik ≈ 0,20 → 2,5 min (1,6 M) dan ≈ 0,55 → 7,8 min (6,4 M), atau ±12–14×. ADD-IN naik ≈ 0,0105 → 0,20 min (1,6 M) dan ≈ 0,025 → 0,41 min (6,4 M), atau ±16–19×. Di log–log, kedua kelompok garis **hampir sejajar**; ADD-IN bahkan sedikit lebih curam. Klaim §6.3 "ADD-IN shows much flatter growth" hanya benar dalam **selisih absolut** (skala linear), karena konstanta ADD-IN ±12–22× lebih kecil. Kemiringan relatifnya tidak lebih datar. Ini cocok dengan Tabel 4: keduanya Θ(a + u) operasi per blok.
- Pk ADD-IN (3,2 MB) lebih kecil daripada MUL-IN (10,5 MB) karena depth berbeda (2 vs 12) — penjelasan ini tidak ditulis di paper.
- Waktu DKG, komunikasi DKG, waktu enkripsi di sisi rumah sakit, dan waktu unggah tidak dilaporkan.
- Waktu dekripsi diukur, tetapi tidak dijelaskan apakah termasuk transfer jaringan antar-anggota (kemungkinan dijalankan di satu mesin [catatan lama v2, K3]).

---

## 6. Kelebihan dan kelemahan

### 6.1 Kelebihan
- Eksak (BFV), satu cloud, tanpa interaksi selama komputasi [FAKTA §2.4, §6.2].
- Kunci terbagi ke panitia; biaya dekripsi 2–8 anggota diukur (Tabel 7) [FAKTA].
- Trade-off waktu vs ukuran keluaran MUL-IN/ADD-IN dilaporkan jelas (Tabel 3–7) [FAKTA].
- Validasi pada data pasien nyata dengan gen penyebab yang sudah diketahui (Tabel 2) [FAKTA].
- Kode terbuka [FAKTA abstrak].

### 6.2 Keterbatasan yang diakui penulis
- Ciphertext ADD-IN besar, waktu unduh naik (§7).
- 2PC berskala lebih baik "beyond 256 samples" (§6.2). Menurut Gbr. 3, 2PC sudah lebih cepat **pada** 256 sampel (lihat §5).
- *Membership inference* / *uniqueness* di luar cakupan (§5.4).
- Pola pewarisan kompleks sebagai pekerjaan lanjutan (§8).

### 6.3 Keterbatasan temuan saya [ANALISIS]
1. Peneliti menerima plaintext; privasi terhadap peneliti bergantung pada tata kelola; tidak ada kuantifikasi kebocoran atau anggaran kueri.
2. Tidak ada definisi/bukti keamanan formal.
3. Inkonsistensi "single-key" (§2.1) vs threshold (§1, §5); kode N-of-N [catatan lama v2, K1–K2].
4. Parameter *n*/*t*/*q* dan *smudging* tidak dilaporkan; keamanan 128-bit tidak diset eksplisit di kode [catatan lama v2, K12].
5. Tabel 2 (nama gen) tidak cocok dengan keluaran MUL-IN (hanya jumlah).
6. Pseudokode Alg. 2 baris 9 dan rentang "(−1, 1 − s)" keliru; simbol *v* di Tabel 3–4 tidak didefinisikan.
7. Data timing tidak dijelaskan di paper; di kode berupa data acak berulang; ketepatan tidak diuji pada data besar.
8. *Data availability* bertentangan dengan abstrak.
9. "Rare" = freq < 5% (§6.1), bukan < 1%.
10. Pada de novo, *unaffected* heterozigot tidak menggagalkan kandidat homozigot pada *affected* karena pemeriksaan per digit [catatan lama v2 §3.3].
11. **Pembanding 2PC timpang (v2, REV20 P-M2):** 360 vCPU tanpa jaringan vs 2 × 44 vCPU lewat WAN 127 ms. Meski begitu, 2PC sudah lebih cepat pada 256 sampel (Gbr. 3). Angka 1024 core / 4096 sampel tidak jelas apakah diukur (§5).
12. **Alur dekripsi tidak konsisten (v2, REV20 P-m1):** §4/Gbr. 2 (cloud → panitia) vs §5.2 (cloud → peneliti → panitia) (§3.3).
13. **Saringan ClinVar §5.4.3 bertentangan dengan klaim ADD-IN tanpa tautan lokasi (§5.3)**, tidak hanya dengan MUL-IN (§2.3).
14. **Klaim "much flatter growth" ADD-IN de novo (§6.3)** hanya berlaku dalam selisih absolut. Di log–log, kemiringannya hampir sama (Gbr. 4; §5).

---

## 7. Relevansi untuk riset kita

### 7.1 Yang sudah mereka lakukan — jangan kita klaim
- "Pertama memakai threshold/multiparty BFV (DKG OpenFHE) untuk analisis penyakit langka" — PRISM sudah (§5.2).
- "Pertama FHE satu cloud tanpa interaksi untuk genom penyakit langka multi-institusi" — PRISM sudah (§2.4).
- "Uji kesamaan genotipe eksak dalam BFV" — PRISM sudah (Alg. 1–2).
- Saringan temuan insidental berbasis ClinVar — PRISM menyebutnya (§5.4.3). (Spike-in ClinVar **bukan** dari PRISM; CLAUDE.md §3B sudah dikoreksi.)
- Jangan klaim PRISM "single-key" walaupun §2.1 menulis begitu; tulis netral: "paper menyebut threshold t-of-n; implementasi publik (commit `f67470a`) memakai kunci aditif N-of-N" (CLAUDE.md §4 #1).
- Jangan klaim "lebih cepat dari PRISM": fungsi, data, dan mesin berbeda.

**Pengingat (v2, REV20 P-M1): komponen yang membedakan kita dari PRISM tidak otomatis baru.** Setiap pembeda di §7.2–§7.4 hanya berarti "PRISM tidak melakukannya", **bukan** "belum ada yang melakukannya". Komponen berikut sudah terbit di karya lain dan **tidak boleh** diklaim baru (CLAUDE.md §7 2026-11-12, 2026-11-15, 2026-11-27; proposal v7 §3e tabel A):
- Offset Jaccard/Tversky tanpa pembagian Z_i: Shimizu 2015 Def. 1; Essex 2019; paten Brainlab US 11,750,364 B2; di BFV: EdalatNejad 2023 Alg. 5.
- Server menghitung ulang |q|: Shimizu 2015 Alg. 1 langkah 5b; EdalatNejad 2023 Alg. 5.
- Cek biner acak tanpa ZK di BFV: EdalatNejad 2023 §6.3/Alg. 4.
- Rilis 1 bit, bukan skor: Salem 2019; Pratapa & Essex 2024.
- Decryption-to-shares (Enc2Share) dan benchmark MHE vs MP-SPDZ: Mouchet 2021 §4.7.
- Query Budget: Raisaro 2017; Salem 2019 (DP-SVT).
- Jaccard privat atas SNP: Woods 2023 (MP-SPDZ). Threshold PSI (Ghosh–Simkin 2019, PKC 2023) ikut mempersempit kebaruan J1.
- Kemiripan dengan kueri dan DB sama-sama terenkripsi HE di cloud: SQUiD 2024; Kim & Lauter 2015.

Posisi kebaruan C1 saat ini sempit dan **menunggu gerbang G-z** (v7 §3e bagian C). Kandidat kontribusi J1 (belum terbukti baru): komposisi end-to-end dengan fungsi ideal F_SPQ dan sketsa bukti simulasi (v7 §3c), plus pengukuran kebocoran keluaran 1 bit (v7 §3d #4).

### 7.2 Perbedaan konkret

| Aspek | PRISM [FAKTA] | Riset kita (CLAUDE.md §3; proposal v7) |
|---|---|---|
| Objek | Varian (lokus) dalam satu keluarga/kohort yang disetujui | Pasien (rekam) dalam basis data banyak RS; pasien tak berkerabat |
| Fungsi | Kesamaan pola genotipe per lokus (AND per digit) | Kemiripan himpunan multi-lokus: Jaccard J(**q**, **x**_i) ≥ a/b via Z_i = (a+b)⟨**q**,**x**_i⟩ − a(\|**q**\| + \|**x**_i\|) |
| Representasi | 2 digit per genotipe, sampel = ciphertext terpisah, slot = varian | Vektor carrier biner, slot = lokus satu pasien, L ∈ {4096, 8192} |
| Ambang | Tidak ada ambang kemiripan; uji "= 0" (tahan pembungkusan mod *t* prima) | Ambang τ = a/b; uji tanda 𝕀(Z_i ≥ 0) → butuh Guard 2 max(2aw, (b−a)w) ≤ (t−1)/2 |
| Depth | 2 / 12 | C1: 1 (evaluasi ⟦Z_i⟧). J1: depth 1 untuk ⟦Z_i⟧, tetapi parameter J1 (masking seluruh R_t sebelum Enc2Share, *flooding*, *t* untuk MPC) kemungkinan memaksa depth 2 / log₂ *q* lebih besar / *n* = 16384 [PERLU VERIFIKASI, G-k] (v7 §3c) |
| Kunci | Paper: t-of-n; kode: N-of-N | C1: single-key; J1: 3-of-3 aditif; J2: t-of-M |
| Keluaran — terhadap **pemegang kunci** | Tidak ada pemegang kunci tunggal; hasil dibuka panitia untuk peneliti | C1: **lebih lemah dari PRISM.** RS pemegang kunci tunggal mendekripsi Z_i untuk semua i, sehingga belajar c_i = ⟨q, x_i⟩ eksak, \|q\| (lewat rekam dengan c_i = 0), dan sebagian besar q lewat *zero-row peeling* dari satu kueri (v7 §3a, REV16-M2; simulasi reviewer SYNTHETIC). J1: tidak ada pihak yang melihat Z_i (Enc2Share + MP-SPDZ) |
| Keluaran — terhadap **peneliti/klinisi** | Plaintext: jumlah (MUL-IN) atau vektor nol/acak (ADD-IN) | C1 dan J1: hanya bit keputusan (Mode A: 1 bit per kueri; Mode B: 1 bit per kandidat) (v7 §3a, CLAUDE.md §3D) |
| Model ancaman peneliti | Honest-but-curious + tata kelola | C1: kebijakan kueri ditegakkan oleh pemegang kunci (w_min ≤ \|q\| ≤ w_max, τ_min, B, cek biner); semua komponennya sudah terbit (§7.1). J1: + kanal bocor |
| Kebocoran kueri berulang | Tidak dibahas; membership di luar cakupan | J1: diukur dengan attribute advantage, membership advantage, rekonstruksi vs B, dan kueri sampai pengungkapan pertama (v7 §3d #4). Teorema 1 (counting bound I ≤ B) hanya **lemma sekunder** (CLAUDE.md §7 2026-11-15). Serangan probe = motivasi (Q30) |
| Data | Eksom 6 pasien + data timing tak dijelaskan | 1000G chr22 v5b REAL + spike-in ClinVar SYNTHETIC |
| "Langka" | freq < 5% | MAF dilipat < 1% |

### 7.3 Yang bisa kita pakai/kutip
- **Kutip sebagai** karya terdekat dari sisi domain+skema dan sebagai contoh model "plaintext ke peneliti + tata kelola" (latar G2 J1).
- **Pola DKG OpenFHE** (rantai `MultipartyKeyGen`, kunci relinearisasi dan `EvalSum` bersama) sebagai rujukan API untuk 3-of-3 CKG J1 — pola saja, jangan salin kode (repo tanpa lisensi) [catatan lama v2 §5.3].
- **Tabel 7** sebagai pembanding kualitatif biaya dekripsi vs jumlah anggota (n = 65536 di sana; jangan dibandingkan angka langsung).
- **Pelajaran pelaporan:** laporkan *n*, *t*, log₂ *q*, tingkat keamanan yang diset eksplisit, waktu DKG, seed RNG, dan pisahkan I/O dari komputasi — semua yang tidak ada di PRISM.
- **Kebijakan "query bundling"** (§5.4.2) mirip semangat w_min kita; bisa dikutip sebagai preseden kebijakan kueri berbasis tata kelola. Bedanya: di C1, w_min/τ_min/B diperiksa oleh pemegang kunci, bukan disetujui panitia. Penegakan teknis seperti ini sendiri **bukan hal baru**: hitung ulang |q| ada di Shimizu 2015, cek biner di EdalatNejad 2023, dan Query Budget di Raisaro 2017 (§7.1). Lagi pula τ_min hanya memblokir kueri dengan irisan c ≤ 1, tidak menahan *group testing* c ≥ 2 atau *padding* positif (CLAUDE.md §7 2026-11-27).

### 7.4 Pertanyaan yang mungkin diajukan reviewer/Sensei

| Pertanyaan | Jawaban singkat |
|---|---|
| "Apa bedanya dengan PRISM? Sama-sama BFV OpenFHE penyakit langka." | PRISM menyaring **lokus** dalam satu keluarga (fungsi per varian, uji "= 0"); kita mencari **pasien** yang mirip di banyak RS (fungsi himpunan, ambang Jaccard, uji tanda). Fungsi, ambang, dan keluarannya berbeda. |
| "Kenapa C1 single-key, padahal PRISM sudah threshold?" | C1 adalah prototipe pipeline dan biaya: evaluasi ⟦Z_i⟧ depth 1 dengan kebijakan kueri, pada 1000G REAL. Offset dan kebijakannya dikutip dari prior art (Shimizu 2015, EdalatNejad 2023), bukan diklaim baru. Kami menyatakan eksplisit bahwa C1 lebih lemah terhadap pemegang kunci: RS belajar c_i, \|q\|, dan sebagian besar q (v7 §3a). Multiparty ada di J1. Posisi akhir C1 menunggu G-z. |
| "PRISM juga pakai kunci bersama. Apa baru di J1?" | Bukan kuncinya, dan juga bukan primitifnya: Enc2Share (Mouchet 2021), rilis 1 bit (Salem 2019; Pratapa & Essex 2024), dan Query Budget (Raisaro 2017) sudah terbit. Kandidat kontribusi J1 (belum terbukti baru): **komposisi end-to-end** untuk ambang Jaccard multi-RS dengan fungsi ideal F_SPQ dan sketsa bukti simulasi (v7 §3c), serta **pengukuran kebocoran** keluaran 1 bit pada varian langka REAL (attribute/membership advantage vs B; v7 §3d #4). Bedanya terhadap PRISM: PRISM mengirim plaintext ke peneliti dan tidak mengukur kebocoran. |
| "Bisakah filter PRISM dipakai sebagai baseline?" | Tidak untuk fungsi yang sama (per lokus vs per pasien). Bisa dikutip sebagai pembanding kualitatif biaya dekripsi multiparty. |
| "PRISM 17–22× lebih cepat dengan ADD-IN; apakah Anda lebih cepat?" | Tidak dibandingkan langsung: mesin (360 vCPU vs mesin kita), fungsi, dan data berbeda. |
| "Mengapa tata kelola PRISM tidak cukup?" | Tata kelola tidak membatasi apa yang dipelajari peneliti dari keluaran sah yang berulang; paper sendiri menaruh *membership inference* di luar cakupan (§5.4). |
| "Apakah t-of-n PRISM benar terimplementasi?" | Paper menyebut t-of-n; kode publik commit `f67470a` memakai N-of-N aditif. Tulis netral, jangan sebut "salah". |

---

## 8. Kutipan penting (pendek)

| # | Kutipan | Lokasi |
|---|---|---|
| 1 | "PRISM is built upon a Threshold FHE scheme … ensures no single entity can unilaterally decrypt sensitive data." | Abstrak (Results) |
| 2 | "this is the first study that utilizes FHE for privacy-preserving rare disease analysis across multiple inheritance models" | Abstrak; serupa di §1, §8 |
| 3 | "unlike PRISM's single-key model" / "within a practical single-key FHE framework" | §2.1 |
| 4 | "no more than a pre-defined threshold (t−1) of committee members will collude … t-out-of-n" | §5.1 |
| 5 | "The researcher is trusted to handle the final decrypted results responsibly" | §5.1 |
| 6 | "Each member returns a partial decryption result to the researcher, who reconstructs the final filtered data" | §4 (paragraf pembuka) |
| 7 | "Decryption reveals the matching variants (as zeros) but does not link them to their original location" | §5.3 |
| 8 | "membership inference or uniqueness attacks … are considered out of scope" | §5.4 |
| 9 | "Single-variant or single-gene queries are forbidden." | §5.4.2 |
| 10 | "within the range of (−1, 1 − s) in other cases" | §4.3 |
| 11 | "2PC shows better runtime scaling beyond 256 samples" | §6.2 |
| 12 | "No new data were generated or analysed in support of this research." | *Data availability* |

---

## 9. Perbandingan dengan catatan lama v2 (2026-11-25)
- **Dikonfirmasi ulang dari teks penuh hari ini:** semua angka Tabel 2, 5, 6, 7 dan §7; Alg. 2 baris 9 (E(s)); rentang "(−1, 1 − s)"; "single-key" di §2.1; t-of-n di §5.1; *v* tidak didefinisikan; parameter *n*/*t*/*q* tidak ada di paper; ClinVar hanya di §5.4.3.
- **Baru di review ini:** status suplemen (tidak ada, menurut JATS XML); metadata Crossref (terbit daring 23 Agu 2025, cetak 2 Okt 2025, CC BY 4.0); pendanaan; peneliti disebut "trusted to handle … responsibly" (§5.1) tetapi dimodelkan *honest-but-curious* (§5.4); ketidakcocokan ClinVar §5.4.3 dengan keluaran MUL-IN **dan** ADD-IN; kolusi cloud–peneliti dan kueri tidak wellformed tidak dibahas. Di v2 ditambah: pembacaan Gbr. 2–4, titik silang ADD-IN vs 2PC, asimetri mesin, status angka 1024 core, alur dekripsi §4 vs §5.2, dan de novo tanpa Q[i].
- **Ditarik di v2:** klaim v1 bahwa "beyond 256 samples" berada di luar rentang Gbr. 3 (lihat §5).
- **Tidak diperiksa ulang hari ini:** kode (semua temuan K1–K12 berasal dari catatan lama v2).

---

## 10. Tanggapan review REV20 (v1 → v2)

Sumber: `internal_review/reviews/review_PREV1_paper_reviews_v1_2026-12-01.md`, Bagian I.2.

| Temuan | Keputusan | Diterapkan di | Catatan |
|---|---|---|---|
| **P-M1.1** overclaim "Apa baru di J1?" | **Diterima** | §7.4 baris J1, §0 | Primitif disebut sudah terbit (Mouchet 2021, Salem 2019, Pratapa & Essex 2024, Raisaro 2017). Kontribusi J1 ditulis sebagai *kandidat* (komposisi + F_SPQ + sketsa bukti + pengukuran kebocoran), tidak sebagai klaim. |
| **P-M1.2** pengingat "jangan klaim" C1 | **Diterima** | §7.1 (kotak pengingat baru), §7.3 butir query bundling, §7.4 baris C1 | Daftar diambil dari CLAUDE.md §7 dan v7 §3e tabel A; ditambah status G-z. |
| **P-M1.3** counting bound sebagai "inti J1" | **Diterima** | §7.2 baris kebocoran | Teorema 1 = lemma sekunder; ukuran utama dari v7 §3d #4. |
| **P-M1.4** REV16-M2 + "lebih lemah" per pihak | **Diterima** | §7.2 (baris keluaran dipecah: pemegang kunci vs peneliti/klinisi), §0, §7.4 | — |
| **P-M2.1** analisis Gbr. 3 keliru | **Diterima.** Gbr. 3 saya baca sendiri | §5 (tabel bacaan Gbr. 3 + koreksi), §0, §6.2 | Bacaan saya cocok dengan REV20 di titik 256 sampel (selisih ≤ 0,05 min, wajar untuk resolusi 700 px). Saya tambahkan titik 16 dan 128 sampel dan cek silang dengan angka teks §7 (15 s; 4 min 14 s), yang cocok. |
| **P-M2.2** asimetri mesin/jaringan | **Diterima** | §5 (paragraf baru), §6.3 #11 | Saya tambahkan bahwa paper tidak menyebut apakah angka 2PC diukur ulang atau diambil dari Akgün 2021. |
| **P-M2.3** angka 1024 core sebagai ekstrapolasi | **Diterima sebagian** | §5 (butir terpisah, keluar dari daftar "persis dari paper") | Saya setuju angka ini tidak boleh dikutip sebagai pengukuran, dan cek ×4 dari Gbr. 3–4 cocok. Tetapi saya **tidak** menulis "pasti proyeksi", karena paper tidak menyatakan cara memperolehnya. Bisa jadi diukur di mesin lain yang tidak dilaporkan. Rumusan v2: "tidak jelas diukur atau diproyeksikan; perlakukan sebagai proyeksi". |
| **P-m1.1** alur §4/Gbr. 2 vs §5.2 | **Diterima.** Gbr. 2 saya lihat sendiri | §3.3 (paragraf inkonsistensi), §6.3 #12 | Gbr. 2: Hospital A dan B (bingkai merah) menerima "Filtered Data" dan mengirim "Partial Decryption Result 1/2" ke peneliti. Ditambahkan dampaknya ke model ancaman. |
| **P-m1.2** ClinVar vs ADD-IN | **Diterima** | §2.3, §6.3 #13 | — |
| **P-m1.3** de novo tanpa Q[i] | **Diterima** | §3.3 langkah 3 | Dicek di teks Alg. 3–4: masukan hanya Va, Vu, a, u, E(1), E(a+u), E(r). |
| **P-m1.4** kemiringan Gbr. 4 | **Diterima.** Gbr. 4 saya baca sendiri | §5, §6.3 #14 | Bacaan saya: ADD-IN naik ±16–19× vs MUL-IN ±12–14× dari 16 ke 256 sampel, jadi ADD-IN bahkan sedikit lebih curam di log–log. Ini menguatkan temuan REV20. |
| **P-m2.1** dana Open Access Tübingen | **Diterima** | §1 | Dicek di §Funding dan Crossref `funder`. Tanggal cetak 2 Okt 2025 juga ditambahkan. |
| **P-m2.2** tag [FAKTA]/[ANALISIS] | **Diterima** | §3.4 (judul + butir *v*), §5 (judul daftar angka; butir grafik ditandai "dibaca dari grafik") | — |
| **P-m2.3** rentang "(−1, 1 − s)" | **Diterima** | §3.4 | Tiga kesalahan dirinci: urutan terbalik, ujung −s untuk satu digit, dan −2s untuk dua digit. |
| **P-m2.4** depth J1 | **Diterima** | §7.2 baris depth | Ditulis [PERLU VERIFIKASI, G-k] sesuai v7 §3c. |

**Ditolak:** tidak ada. **Diterima sebagian:** P-M2.3 (alasan di tabel).
