# Paper review — PRISM (Akkaya, Erdoğmuş & Akgün, *Bioinformatics* 2025) — v1

> **Status:** v1, 2026-12-01, ditulis Claude (thread "Paper review PRISM 2025", brief `research_management/task_specs/PREV1_paper_reviews_Shimizu_PRISM.md`). **Belum direview independen.**
> **Sumber yang saya baca sendiri hari ini:** teks penuh PMC `PMC12512125` (HTML, diunduh 2026-12-01) — §1–§8, Algoritma 1–4, Tabel 1–7, Acknowledgements, Funding, Data availability, daftar pustaka. Dicek silang dengan JATS XML Europe PMC (`/fullTextXML`).
> **Suplemen:** tidak ada. JATS XML tidak memuat elemen `<supplementary-material>` (0 kemunculan kata "supplementary"); halaman PMC juga tidak mencantumkan berkas suplemen. Halaman OUP menolak akses otomatis (HTTP 403), jadi saya tidak bisa memastikan dari situs penerbit **[PERLU VERIFIKASI di academic.oup.com]**.
> **Gambar 1–4:** hanya keterangan (caption) yang terbaca; isi grafik tidak saya baca, sehingga **tidak ada angka yang diambil dari grafik**.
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

**3 kelebihan.**
1. Hasil **eksak** (BFV bilangan bulat) dan **tanpa interaksi selama komputasi** di satu cloud; dibandingkan langsung dengan 2PC Akgün dkk. 2021 (§6.2).
2. Kunci rahasia dibagi ke panitia (DKG OpenFHE), sehingga tidak ada satu pihak pun yang memegang kunci utuh (§5.2); biaya dekripsi 2→8 anggota dilaporkan (Tabel 7).
3. Diuji pada pasien nyata (TMCO1) dan skala jutaan varian; kode terbuka di GitHub.

**3 kelemahan.**
1. **Peneliti menerima plaintext** (jumlah atau vektor nol/acak). Perlindungan terhadap peneliti yang "kepo" bergantung pada **tata kelola** (persetujuan kohort, review kueri, larangan kueri satu varian/satu gen, saringan temuan insidental; §5.4), bukan kriptografi. Tidak ada analisis kebocoran kueri berulang; *membership inference* dinyatakan di luar cakupan (§5.4).
2. **Tidak ada definisi keamanan formal maupun bukti.** §5 hanya merujuk keamanan semantik BFV. Teks tidak konsisten: §1/§5 menyebut *Threshold FHE t-out-of-n*, tetapi §2.1 menyebut "PRISM's single-key model". Kode publik (commit `f67470a`) memakai kunci aditif **N-of-N** [catatan lama v2, K1].
3. **Parameter tidak lengkap:** *n*, *t*, *q*, parameter *noise flooding*, waktu/komunikasi DKG tidak dilaporkan. Asal data timing tidak dijelaskan; ada salah tulis pseudokode (Alg. 2 baris 9 mengurangi E(s); kode memakai 2s) dan rentang "(−1, 1 − s)" yang tidak cocok dengan kode [catatan lama v2, K10].

**Hubungannya dengan riset kita (3–5 kalimat).**
PRISM adalah karya terdekat dari sisi **domain + skema** (penyakit langka, BFV OpenFHE, kunci kolektif tanpa *trusted dealer*), jadi kita **tidak boleh** mengklaim "pertama memakai threshold/multiparty BFV OpenFHE untuk penyakit langka". Bedanya konkret pada **fungsi** (PRISM: filter per lokus dalam satu keluarga/kohort; kita: kemiripan himpunan multi-lokus antar pasien tak berkerabat dengan offset Jaccard Z_i), **uji akhir** (PRISM: "= 0", tahan pembungkusan mod *t*; kita: uji tanda, butuh Guard 2), dan **keluaran** (PRISM: plaintext ke peneliti; J1 kita: 1 bit lewat Enc2Share + MP-SPDZ dengan Query Budget B). Untuk **C1 single-key**, PRISM justru **lebih kuat** dari sisi kepercayaan kunci, jadi C1 tidak boleh diklaim "lebih privat" dari PRISM. PRISM berguna sebagai rujukan pola DKG OpenFHE untuk J1 dan sebagai contoh bahwa tata kelola tanpa kuantifikasi kebocoran adalah celah yang bisa kita isi (J1).

---

## 1. Metadata

| Hal | Isi | Sumber |
|---|---|---|
| Judul | *PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption* | Crossref (dicek 2026-12-01) |
| Penulis | Güliz Akkaya (İzmir Institute of Technology), Nesli Erdoğmuş (İzmir Institute of Technology), Mete Akgün (University of Tübingen: Dept. Computer Science + Institute for Bioinformatics and Medical Informatics) | Crossref + afiliasi di PMC |
| Penulis korespondensi | Akkaya dan Akgün | PMC |
| Venue | *Bioinformatics* 41(10), article number btaf468, Oktober 2025 (collection); terbit daring 23 Agu 2025 | Crossref `published` 2025-08-23; PMC |
| DOI | `10.1093/bioinformatics/btaf468` — cocok dengan CLAUDE.md §4 #1 | Crossref API |
| PMCID / PMID | PMC12512125 / 40848286 | PMC |
| Riwayat | Received 24 Apr 2025; Revised 30 Jul 2025; Accepted 20 Agu 2025; Associate Editor: Christina Kendziorski | PMC |
| Lisensi | CC BY 4.0 | Crossref + PMC |
| Pendanaan | DFG 545857928; BMBF 01ZZ2010 | §Funding |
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

### 3.3 Protokol langkah demi langkah [FAKTA §4, Gbr. 2 (caption), §5.2]
1. Panitia menjalankan DKG → *pk*.
2. Rumah sakit mengenkripsi data numerik dengan *pk*; data dikumpulkan di cloud.
3. Peneliti mengirim kueri terenkripsi berisi kriteria pewarisan (kueri disetujui panitia dulu, §5.4.2).
4. Cloud menyaring varian secara homomorfik (Alg. 1–4).
5. Hasil terenkripsi dikirim ke anggota panitia → dekripsi parsial → peneliti menggabungkan → plaintext.
6. Daftar kandidat disaring otomatis terhadap basis data mutasi (temuan insidental), lalu dirilis (§5.4.3).

### 3.4 Rumus inti (nomor algoritma di paper)
Notasi: *v* = nilai digit data, *q* = nilai digit kueri, *s* = jumlah sampel, *a*/*u* = jumlah *affected*/*unaffected*, E(·) = ciphertext.

- **Indikator kesamaan per digit (Alg. 1 & 2 baris 2–5):** (v − q)(q − v) + 1 = 1 − (v − q)², bernilai 1 bila v = q dan 0 bila v ≠ q (untuk v, q ∈ {0,1}).
- **Alg. 1 — MUL-IN resesif/dominan:** kalikan semua indikator semua sampel (MULMANY, baris 7), kalikan hasil digit pertama dan kedua (baris 8), jumlahkan semua varian (SUM, baris 9) → **jumlah varian yang cocok**.
- **Alg. 2 — ADD-IN resesif/dominan:** jumlahkan indikator (ADDMANY, baris 7), tambahkan kedua digit (baris 8), kurangi E(s) (baris 9), kalikan E(r) acak (baris 10), shuffle (baris 11) → 0 bila lolos.
  - **[ANALISIS]** Setelah baris 8 rentangnya 0..2s, jadi baris 9 seharusnya mengurangi 2s; kode memang memakai 2s [catatan lama v2, P-3/K10]. Teks §4.3 menulis nilai gagal berada di "(−1, 1 − s)", yang juga tidak cocok dengan −2s..−1.
- **Alg. 3 — MUL-IN de novo:** M_a = Π Va[i] (baris 1); M_u = Π (1 − Vu[i]) (baris 2–5); R = M_a · M_u per digit (baris 6); tambahkan kedua digit (baris 7); SUM (baris 8).
- **Alg. 4 — ADD-IN de novo:** Σ Va[i] + Σ(1 − Vu[i]) − (a + u) per digit (baris 1–7); kalikan kedua digit (baris 8) → 0 bila salah satu digit lolos; × E(r) (baris 9); shuffle (baris 10).
- **Jumlah operasi (Tabel 3–4):** res/dom MUL-IN 4s − 1 perkalian, 6s + v − 1 penjumlahan; ADD-IN 2s + 1 dan 8·s. De novo MUL-IN 2a + 2u − 2 dan 2u + v; ADD-IN 2 dan 2a + 4u. **Simbol *v* tidak didefinisikan di paper**; dari kode paling cocok dibaca sebagai jumlah blok, dan dua rumus MUL-IN mencampur biaya per blok dengan biaya lintas blok [catatan lama v2, P-1].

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

**Angka utama (persis dari paper):**
- **Tabel 2 (MUL-IN resesif, "6.4M variant vectors"):** trio 1: varian langka ibu/ayah/proband = 860/967/1053, revealed 12, gen TMCO1, MUC12, UBXN11, **1,831 menit**; trio 2: 1062/906/1035, revealed 7, TMCO1, MUC12, **1,827 menit**.
- **§7:** 1,6 juta / 128 sampel res/dom: ADD-IN **15 s** vs MUL-IN **4 min 14 s**; 6,4 juta / 16 sampel de novo: **1,5 s** vs **33 s**; dengan 1024 core, ADD-IN 4096 sampel / 6,4 juta varian: **7,05 min** (res/dom), **1,65 min** (de novo). Unggah sekali per institusi **805 MB** untuk 6,4 juta varian.
- **Tabel 5 (res/dom, 4 anggota):** 1,6 M: 10,5 MB / 222 ms vs 201 MB / 372 ms; 3,2 M: 10,5 MB / 218 ms vs 403 MB / 698 ms; 6,4 M: 10,5 MB / 216 ms vs 805 MB / 1 s 258 ms (MUL-IN vs ADD-IN).
- **Tabel 6 (de novo, 4 anggota):** 1,6 M: 10,5 MB / 218 ms vs 201 MB / 359 ms; 3,2 M: 10,5 MB / 220 ms vs 403 MB / 665 ms; 6,4 M: 10,5 MB / 219 ms vs 805 MB / 1 s 289 ms.
- **Tabel 7 (res/dom, 3,2 M):** MUL-IN 2/4/8 anggota: ct 10,5 MB, pk 10,5 MB, sk 5,3 MB, dek. 214/218/224 ms; ADD-IN: ct 403 MB, pk 3,2 MB, sk 1,6 MB, dek. 508/698/979 ms.
- **Gbr. 3–4:** hanya pernyataan kualitatif di teks: waktu naik hampir linear; ADD-IN sebanding dengan 2PC sampai 128 sampel, 2PC lebih baik "beyond 256 samples" (§6.2); ADD-IN de novo jauh lebih datar (§6.3). **Tidak ada angka yang saya baca dari grafik.**

**[ANALISIS]**
- "Beyond 256 samples" padahal rentang uji di caption Gbr. 3 adalah 16–256; klaim itu ekstrapolasi atau berasal dari titik yang tidak ada di gambar.
- Rasio 17×: 254 s / 15 s ≈ 16,9 (cocok). Rasio 22×: 33 / 1,5 = 22 (cocok).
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
- 2PC berskala lebih baik di atas 256 sampel (§6.2).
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

---

## 7. Relevansi untuk riset kita

### 7.1 Yang sudah mereka lakukan — jangan kita klaim
- "Pertama memakai threshold/multiparty BFV (DKG OpenFHE) untuk analisis penyakit langka" — PRISM sudah (§5.2).
- "Pertama FHE satu cloud tanpa interaksi untuk genom penyakit langka multi-institusi" — PRISM sudah (§2.4).
- "Uji kesamaan genotipe eksak dalam BFV" — PRISM sudah (Alg. 1–2).
- Saringan temuan insidental berbasis ClinVar — PRISM menyebutnya (§5.4.3). (Spike-in ClinVar **bukan** dari PRISM; CLAUDE.md §3B sudah dikoreksi.)
- Jangan klaim PRISM "single-key" walaupun §2.1 menulis begitu; tulis netral: "paper menyebut threshold t-of-n; implementasi publik (commit `f67470a`) memakai kunci aditif N-of-N" (CLAUDE.md §4 #1).
- Jangan klaim "lebih cepat dari PRISM": fungsi, data, dan mesin berbeda.

### 7.2 Perbedaan konkret

| Aspek | PRISM [FAKTA] | Riset kita (CLAUDE.md §3; proposal v7) |
|---|---|---|
| Objek | Varian (lokus) dalam satu keluarga/kohort yang disetujui | Pasien (rekam) dalam basis data banyak RS; pasien tak berkerabat |
| Fungsi | Kesamaan pola genotipe per lokus (AND per digit) | Kemiripan himpunan multi-lokus: Jaccard J(**q**, **x**_i) ≥ a/b via Z_i = (a+b)⟨**q**,**x**_i⟩ − a(\|**q**\| + \|**x**_i\|) |
| Representasi | 2 digit per genotipe, sampel = ciphertext terpisah, slot = varian | Vektor carrier biner, slot = lokus satu pasien, L ∈ {4096, 8192} |
| Ambang | Tidak ada ambang kemiripan; uji "= 0" (tahan pembungkusan mod *t* prima) | Ambang τ = a/b; uji tanda 𝕀(Z_i ≥ 0) → butuh Guard 2 max(2aw, (b−a)w) ≤ (t−1)/2 |
| Depth | 2 / 12 | 1 |
| Kunci | Paper: t-of-n; kode: N-of-N | C1: single-key; J1: 3-of-3 aditif; J2: t-of-M |
| Keluaran | Plaintext ke peneliti (jumlah / vektor nol-acak) | C1: pemegang kunci tunggal (RS) melihat Z_i/c_i — **lebih lemah dari PRISM**; J1: 1 bit (Mode A/B) via Enc2Share + MP-SPDZ, tanpa pihak yang melihat skor |
| Model ancaman peneliti | Honest-but-curious + tata kelola | C1: kebijakan kueri yang ditegakkan (w_min ≤ \|q\| ≤ w_max, τ_min, B, cek biner); J1: + kanal bocor dan Query Budget B |
| Kebocoran kueri berulang | Tidak dibahas; membership di luar cakupan | Inti J1 (counting bound I ≤ B; serangan probe sebagai motivasi) |
| Data | Eksom 6 pasien + data timing tak dijelaskan | 1000G chr22 v5b REAL + spike-in ClinVar SYNTHETIC |
| "Langka" | freq < 5% | MAF dilipat < 1% |

### 7.3 Yang bisa kita pakai/kutip
- **Kutip sebagai** karya terdekat dari sisi domain+skema dan sebagai contoh model "plaintext ke peneliti + tata kelola" (latar G2 J1).
- **Pola DKG OpenFHE** (rantai `MultipartyKeyGen`, kunci relinearisasi dan `EvalSum` bersama) sebagai rujukan API untuk 3-of-3 CKG J1 — pola saja, jangan salin kode (repo tanpa lisensi) [catatan lama v2 §5.3].
- **Tabel 7** sebagai pembanding kualitatif biaya dekripsi vs jumlah anggota (n = 65536 di sana; jangan dibandingkan angka langsung).
- **Pelajaran pelaporan:** laporkan *n*, *t*, log₂ *q*, tingkat keamanan yang diset eksplisit, waktu DKG, seed RNG, dan pisahkan I/O dari komputasi — semua yang tidak ada di PRISM.
- **Kebijakan "query bundling"** (§5.4.2) mirip semangat w_min kita; bisa dikutip sebagai preseden kebijakan kueri berbasis tata kelola, lalu dibedakan: kita menegakkan w_min/τ_min/B secara teknis.

### 7.4 Pertanyaan yang mungkin diajukan reviewer/Sensei

| Pertanyaan | Jawaban singkat |
|---|---|
| "Apa bedanya dengan PRISM? Sama-sama BFV OpenFHE penyakit langka." | PRISM menyaring **lokus** dalam satu keluarga (fungsi per varian, uji "= 0"); kita mencari **pasien** yang mirip di banyak RS (fungsi himpunan, ambang Jaccard, uji tanda). Fungsi, ambang, dan keluarannya berbeda. |
| "Kenapa C1 single-key, padahal PRISM sudah threshold?" | C1 adalah prototipe fungsi dan biaya (offset Z_i depth 1 + kebijakan kueri). Kami menyatakan eksplisit bahwa C1 lebih lemah dari sisi kunci; multiparty ada di J1. |
| "PRISM juga pakai kunci bersama. Apa baru di J1?" | Bukan kuncinya. J1 menambah Enc2Share dengan *noise flooding* sehingga **tidak ada pihak yang melihat plaintext**, keluaran 1 bit lewat MP-SPDZ, dan analisis kebocoran kueri berulang dengan Query Budget B — PRISM mengirim plaintext ke peneliti dan tidak menganalisis kebocoran. |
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
- **Baru di review ini:** status suplemen (tidak ada, menurut JATS XML); metadata Crossref (terbit daring 23 Agu 2025, CC BY 4.0); pendanaan; peneliti disebut "trusted to handle … responsibly" (§5.1) tetapi dimodelkan *honest-but-curious* (§5.4); ketidakcocokan ClinVar §5.4.3 dengan keluaran jumlah MUL-IN; "beyond 256 samples" di luar rentang Gbr. 3; kolusi cloud–peneliti dan kueri tidak wellformed tidak dibahas.
- **Tidak diperiksa ulang hari ini:** kode (semua temuan K1–K12 berasal dari catatan lama v2).
