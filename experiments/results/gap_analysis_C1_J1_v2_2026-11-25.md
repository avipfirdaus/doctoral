# Analisis Gap C1 dan J1 (v2, 2026-11-25)

> **Koreksi dari v1 (audit WP3):** Versi v2 ini menerapkan koreksi audit sitasi WP3 (`internal_review/reviews/citation_audit_v1_2026-11-25.md`):
> 1. Branco–Döttling–Pu (PKC 2021) di §3.1: mengoreksi tautan DOI dari `_13` (milik Badrinarayanan et al.) menjadi `10.1007/978-3-030-75248-4_2` (*"Multiparty Cardinality Testing for Threshold Private Intersection"*).
> 2. Pengelly et al. (2017) [25]: nomor artikel dikoreksi dari `13377` menjadi `13509` (Crossref).
> 3. SF-Relate [31]: judul resmi dikoreksi menjadi *"Secure discovery of genetic relatives across large-scale and distributed genomic data sets"*, *Genome Research*, 34(9):1312–1323, Matthew M. Hong et al.
> 4. MME API di baris 221 (§2C G11): rujukan `PMC5473253` (Mungall et al.) diganti dengan rujukan primer spesifik MME API Buske et al. (2015, `10.1002/humu.22850`, pp. 922–927).
> 5. Brainlab [6]: nama assignee USPTO dikoreksi menjadi Brainlab AG (bukan Brainlab SE).
> 6. Pembaruan DOI terverifikasi Crossref untuk entri yang sebelumnya bertanda `[PERLU VERIFIKASI]` (Essex 2019, Asharov 2018, Yao 2021, Boddeti 2018, Buske 2015, Helium CCS 2024, Cheon CCS 2024, Checri CRYPTO 2024, Choe 2026, Liu 2025, Venkatesaramani TOPS 2023, Erlich 2014, Sequre, EPISODE, Cheng 2018, Iliashenko 2021, Humbert CCS 2013, Köpf 2007).
> 7. Kuartil Scopus (Q1/Q2 [PERLU VERIFIKASI]): menambahkan penanda `[PERLU VERIFIKASI]` pada seluruh target kuartil.

> **Status baca.** Laporan ini menyintesis lima catatan riset di `experiments/results/gap_analysis_C1_J1_v1_2026-11-10_sources/` (`c1_simd_he_threshold_prior_art.md`, `c1_similarity_metrics_thresholds.md`, `j1_threat_model_table.md`, `j1_hybrid_he_mpc_and_baselines.md`, `j1_leakage_bounds_and_new_gaps.md`). Laporan ini dibangun di atas `novelty_validation_v1_2026-11-10.md` dan `pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md`. Label kedalaman baca mengikuti catatan sumber: **[penuh]** = teks penuh dibaca; **[sebagian]** = teks penuh diekstrak, lalu bagian kunci dibaca atau dicari dengan kata kunci; **[abstrak]** = abstrak, metadata, atau halaman dokumentasi saja; **[PERLU VERIFIKASI]** = metadata atau isi belum dikonfirmasi di sumber primer. Bagian yang diberi label "analisis kami, bukan dari literatur" adalah turunan tim riset sendiri, bukan pernyataan paper mana pun.
> **Belum direview Codex.** Sapuan SLR Antigravity (`research_management/reports/slr_expansion_v1_2026-11-10.md`) belum ada di repo saat laporan ini ditulis, jadi isinya belum digabungkan.
> **Tidak ada dokumen kanonik yang diubah.** Bagian 4 hanya berisi usulan.

---

## 1. Ringkasan eksekutif

C1 tidak perlu ganti topik. Namun C1 tidak boleh mengklaim offset Z_i, uji ambang kemiripan himpunan yang terenkripsi, atau rilis 1 bit sebagai hal baru, karena ketiganya sudah ada di Essex (IEEE TIFS 2019), paten Brainlab US 11,750,364 B2, dan Salem et al. (PoPETs 2019).

**Rekomendasi C1 peringkat 1** adalah studi empiris Jaccard vs Hamming/SMC/cosine pada vektor varian langka asli 1000G Chr22 (JPT N=104, EAS N=504) dengan tanda tangan ClinVar k=20 yang ditanam. Studi ini melaporkan ROC/AUC, menunjukkan bias ukuran |x_i|, dan mengalibrasi τ=a/b secara empiris, lalu dijalankan ujung ke ujung di SIMD BFV dengan kesesuaian 100% terhadap plaintext. Sejauh penelusuran ini, belum ada yang melakukannya untuk pencocokan pasien varian langka. **Peringkat 2** adalah catatan rekayasa: Guard 1 dan Guard 2 dirumuskan eksplisit sebagai syarat kebenaran uji tanda di Z_t, pilihan t (termasuk biaya t sekitar 60 bit yang nanti dibutuhkan J1), dan pembahasan tata letak packing. **Peringkat 3** adalah perbandingan biaya SIMD BFV vs AHE per elemen dalam setting *outsourced* yang kedua sisinya terenkripsi. Opsi ini hanya layak bila kami mengukurnya sendiri, karena belum ada angka Paillier atau Okamoto–Uchiyama yang bisa dikutip. Opsi 1 dan 2 digabung sudah cukup untuk 2 halaman; opsi 3 cukup menjadi satu baris tabel.

**Klaim inti J1** adalah komposisi berikut, diterapkan pada Jaccard varian langka: komite MHE 3-of-3, lalu Enc2Share (Mouchet et al. 2021), lalu perbandingan MPC yang hanya merilis 1 bit (Mode A/B). Dalam komposisi ini tidak ada satu pihak pun, termasuk penanya, yang melihat skor. Komposisi ini tidak ditemukan pada 11 karya pembanding maupun karya tambahan. Sebaliknya, jembatan E2S, benchmark MHE vs MP-SPDZ, dan *query budget* bukan hal baru (Mouchet 2021; Salem 2019 dengan SVT; Raisaro 2017), sehingga rumusan G3 dan klaim budget harus diubah.

**Tiga risiko bisa menggugurkan J1** bila tidak ditangani:

- t = 1032193 (20 bit) kemungkinan terlalu kecil untuk perbandingan *prime-field* di MP-SPDZ, yang butuh sekitar 52 bit atau lebih.
- Serangan IND-CPA-D berlaku juga untuk threshold BFV/BGV.
- Teorema 1 pada dasarnya hanya *counting bound*. Teorema ini tidak menahan serangan keanggotaan satu kueri di Mode A atau serangan satu lokus di Mode B.

Karena itu J1 perlu menambahkan batas bawah (*floor*) w_min dan τ, opsi DP-SVT di dalam MPC, dan evaluasi kebocoran multi-metrik.

---

## 2A. Bagian A — C1 (IEEE ICCE-TW 2027, 2 halaman, single-key BFV)

### A.0 Prior art yang membatasi C1

Inti algoritmik C1 sudah punya pendahulu langsung. **Essex (IEEE TIFS 2019)** menyusun ulang ambang Dice menjadi bentuk linear bertanda dan mengevaluasinya di bawah HE aditif (varian DGK + residu kuadrat), dengan keluaran 1 bit per pasangan. Karena Dice = 2J/(1+J), ambang Jaccard a/b setara persis dengan ambang Dice 2a/(a+b) ([preprint Essex](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf)) [penuh; DOI 10.1109/TIFS.2019.2903651 PERLU VERIFIKASI di IEEE Xplore]. **Paten Brainlab US 11,750,364 B2** memakai indeks Tversky (generalisasi Jaccard) dalam bentuk linear bertanda di atas BFV/BGV/GSW dengan packing. Ukuran bernilai non-negatif berarti cocok ([USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11750364)) [abstrak/potongan klaim]. Menurut catatan validasi sebelumnya, tanda di paten ini dicek setelah dekripsi.

Satu hal baru dari catatan sumber: **tidak ada paper yang ditemukan menjalankan konstruksi C1 secara utuh**, yaitu ambang Jaccard eksak menjadi offset integer tanpa pembagian, depth 1 di SIMD BFV/BGV, pada vektor carrier varian langka genomik, lengkap dengan penanganan eksplisit vektor kosong dan *wrap-around* mod t. Pekerjaan terdekat di lattice HE sebagai berikut:

- BEDCrypt menghitung Jaccard interval genomik di BFV N=8192, tetapi skornya didekripsi klien ([arXiv:2602.21994](https://arxiv.org/pdf/2602.21994)) [abstrak].
- Yao et al. 2024 menghitung varian Jaccard untuk *entity resolution* data kesehatan di CKKS dan mengembalikan skor terenkripsi yang didekripsi bersama oleh pemilik data ([arXiv:2405.18430](https://arxiv.org/abs/2405.18430)) [sebagian].
- AMPPERE menghitung varian Jaccard di PALISADE dan Sharemind dengan *blocking* MinHash-LSH ([arXiv:2108.09879](https://arxiv.org/abs/2108.09879)) [abstrak].
- Hu et al. (IEEE TIFS 2024) menguji ambang kardinalitas |A∩B| ≥ T, tetapi di TFHE dengan *programmable bootstrapping*, bukan BFV SIMD ([A*STAR OAR](https://oar.a-star.edu.sg/storage/0/0r7y720jgv/tifs3402355.pdf)) [sebagian].
- HElix dan MatcHEd memakai keluarga TFHE/CGGI untuk keanggotaan dan kemiripan MinHash ([ePrint 2024/1088](https://eprint.iacr.org/2024/1088); [ePrint 2024/1091](https://eprint.iacr.org/2024/1091)) [abstrak].

Kesimpulannya, **C1 tidak perlu bergeser lagi**, tetapi klaimnya harus sempit.

Yao et al. 2024 juga memberi bukti terbit yang berguna untuk keputusan desain proyek. Perbandingan non-interaktif di CKKS butuh **depth perkalian 12 plus bootstrapping** dan memakai memori sekitar **16–17× lebih banyak** daripada versi interaktif ([arXiv:2405.18430](https://arxiv.org/abs/2405.18430)) [sebagian]. Angka ini mendukung pilihan menahan bagian FHE di depth 1 dan mengeluarkan uji tanda dari FHE (ke MPC di J1).

### A.1 Pengujian per kandidat kontribusi

| # | Kandidat | Siapa sudah melakukannya (DOI/ID) | Apa yang masih tersisa | Cukup untuk 2 halaman? |
|---|---|---|---|---|
| A1 | **Jaccard vs Euclidean/Hamming/Dice/cosine pada vektor varian langka ultra-sparse, ROC dengan pasangan ClinVar yang ditanam** | Jaccard sudah direkomendasikan untuk data varian langka yang sparse, tetapi untuk **struktur populasi**, bukan pencocokan pasien: Prokopenko et al. 2016, doi:10.1093/bioinformatics/btv752 [abstrak]; locStra, doi:10.1002/gepi.22356 [penuh]. Masalah *double-zero* dikenal di ekologi (Legendre & Legendre) [PERLU VERIFIKASI]. Bias ukuran Tanimoto dikenal di kemoinformatika: Todeschini et al. 2012, doi:10.1021/ci300261r [abstrak]. Jaccard/UI pada himpunan HPO sudah standar di sisi **fenotipe** MME (DECIPHER, RD-Connect) [penuh, halaman partisipan MME]. *Spike-in* varian patogenik ke latar 1000G adalah praktik standar (Exomiser/PHIVE, doi:10.1101/gr.160325.113 [abstrak]; PRISM 2025). | **Belum ditemukan** paper yang membandingkan Jaccard vs Hamming/SMC/cosine dengan ROC/AUC untuk kemiripan carrier varian langka **tingkat pasien**, dan belum ada yang mengalibrasi ambang kemiripan genotipe lewat ROC pada tanda tangan multi-lokus yang ditanam. Dice tidak perlu diuji sebagai pesaing karena urutannya monoton dengan Jaccard, sehingga ROC-nya identik. | **Ya, dan ini yang terkuat.** Biayanya murah karena cukup plaintext ditambah satu tabel BFV, dan mengisi gap empiris yang nyata. Klaimnya ditulis sebagai "sejauh penelusuran kami", karena ketiadaan bukti berasal dari pencarian terbatas. |
| A2 | **SIMD BFV (1 ciphertext per pasien) vs AHE per elemen (DGK/OU/Paillier)** | SIMD batching situs genomik sudah ada sejak iDASH 2015: Kim & Lauter, BGV/HElib 630 slot dan YASHE 4096 slot, hasil per situs didekripsi, tanpa rotasi dan tanpa ambang, doi:10.1186/1472-6947-15-S5-S3 [sebagian]. Batching banyak templat per ciphertext untuk wajah menurunkan biaya dari 48,7 MB / 12,8 s menjadi 16 KB / 0,01 s per pasangan (Boddeti 2018, arXiv:1805.00577 [abstrak]). AHE per elemen dipakai Essex 2019 dan Pratapa & Essex 2024. | Belum ada **angka terbit** Paillier/DGK/OU yang bisa dikutip untuk perbandingan langsung. Argumen strukturalnya kuat: AHE tidak bisa mengalikan dua ciphertext tanpa interaksi, sehingga dalam setting outsourced dengan q dan x_i sama-sama terenkripsi, BFV depth 1 secara struktural diperlukan. Sebaliknya, bila basis data plaintext di RS (setting Pratapa & Essex), AHE hanya butuh |x_i| ≈ 5–60 penjumlahan homomorfik dan kemungkinan lebih murah. | **Hanya sebagai pelengkap.** Layak bila kami mengukur Paillier/OU sendiri (`python-phe`/`gmpy2` belum terpasang). Tanpa pengukuran, cukup satu paragraf argumen struktural. |
| A2b | **Banyak pasien per ciphertext (tata letak pasien-mayor: slot j = pasien j, satu ciphertext per lokus)** | Belum ditemukan paper genomik yang memakai tata letak ini untuk Jaccard atau inner product varian langka. Analog terdekat adalah Boddeti 2018 (wajah). | Trade-off-nya (analisis kami, bukan dari literatur): bila q plaintext di server, cukup |q| penjumlahan ciphertext tanpa rotasi, dan semua Z_i keluar terpaket dalam satu ciphertext. Tetapi ini **melanggar** model ancaman karena q harus rahasia. Dengan q terenkripsi, dibutuhkan L perkalian ct×pt atau ct×ct. | Cukup sebagai satu kalimat diskusi desain, bukan kontribusi. |
| A3 | **Guard eksplisit (vektor kosong; *wrap-around* mod t) dan pemilihan t untuk varian langka** | Belum ditemukan paper yang membahas eksplisit *false match* J(0,0) atau *wrap-around* offset bertanda untuk kemiripan. Literatur perbandingan BGV/BFV (Iliashenko & Zucca, PoPETs 2021 [PERLU VERIFIKASI]) bekerja dengan domain masukan terbatas di Z_t, yang secara implisit sama dengan Guard 2. Paket R Ravages mencatat bahwa individu tanpa varian langka mendapat Jaccard nol dengan semua orang, termasuk dirinya sendiri ([Ravages refman](https://cran.r-project.org/web/packages/Ravages/refman/Ravages.html)) [abstrak]. Ini preseden genomik untuk Guard 1. | Merumuskan Guard 1 (\|q\| ≥ 1) dan Guard 2 (\|Z_i\| < t/2) sebagai **syarat kebenaran** uji tanda di Z_t, ditambah pilihan t. Pilihan t kini juga harus memperhitungkan kebutuhan J1 (t sekitar 60 bit, lihat B.2 dan §4). | **Ya, sebagai poin pendukung**, bukan kontribusi utama. Pakai frasa "kami membuat eksplisit", bukan "pertama". |
| A4 | **Kalibrasi empiris τ = a/b untuk penyakit langka** | Sistem *matchmaking* nyata (MME: GeneMatcher, PhenomeCentral, PatientMatcher, RD-Connect, DECIPHER, seqr, IRUD) mencocokkan di **tingkat gen**. Mereka memakai *cutoff* peringkat (top-10/top-50) atau bobot yang tidak dikalibrasi (PatientMatcher 0,75/0,25; RD-Connect 0,5/0,5), bukan ambang numerik terkalibrasi ([partisipan MME](https://matchmakerexchange.org/participants.html)) [penuh]. LIRICAL dan Exomiser mengeluarkan peringkat dengan probabilitas, tanpa ambang penerimaan tetap (doi:10.1016/j.ajhg.2020.06.021 [abstrak]; doi:10.1038/s41598-017-13841-y [abstrak]). Yates et al. (JAMIA 2021, doi:10.1093/jamia/ocab050 [penuh]) memakai Jaccard HPO dengan satu-satunya "ambang" J = 0, yaitu tidak ada sisi. | **Tidak ada standar klinis.** Ini mengonfirmasi aturan proyek: τ harus dikalibrasi empiris dan diperlakukan sebagai parameter waktu-kueri. Estimasi proyek J ≈ 20/98 ≈ 0,20 menunjukkan τ = 1/2 (ambang 0,50 yang dipakai Pratapa & Essex pada metrik lain) akan melewatkan hampir semua pasangan yang ditanam. | **Ya, sebagai bagian dari A1** (titik operasi maks-Youden atau FPR ≤ 1%, beserta aproksimasi rasional a/b). |
| A5 | **Apakah ambang Jaccard/Dice di BFV/BGV/CKKS SIMD pada data genomik sudah ada?** | Jaccard tanpa ambang terenkripsi: BEDCrypt (BFV, skor didekripsi klien), Yao 2024 (CKKS, skor didekripsi bersama), AMPPERE (PALISADE), EsPRESSo (PSI-CA, doi:10.3233/JCS-130482 [abstrak]), Woods et al. 2023 (MPC, Jaccard SNP, mengeluarkan skor, doi:10.2196/44700 [abstrak]). Ambang dengan skema lain: Essex 2019 (AHE), Pratapa & Essex 2024 (OU), Hu 2024 (TFHE), HElix/MatcHEd (TFHE). Bentuk Tversky linear di BFV/BGV: paten Brainlab. | **Tidak ditemukan** kombinasi BFV/BGV eksak + vektor carrier varian langka + ambang Jaccard via offset depth 1 + Guard. Satu petunjuk belum terlacak: Essex 2019 menyebut "solusi fully homomorphic berbasis RLWE untuk menghitung koefisien Dice" untuk PPRL. Paper itu belum teridentifikasi; mungkin Randall et al. [PERLU VERIFIKASI], dan **wajib dicek sebelum submit**. | C1 **tidak perlu bergeser**, asalkan klaimnya sempit (lihat A.3). |
| A6 | **(kandidat tambahan) Pemetaan "UI/Jaccard fenotipe ke Jaccard genotipe"** | UI score di DECIPHER/RD-Connect pada dasarnya Jaccard atas himpunan HPO yang diperluas ke leluhur [penuh, halaman MME]. | Membingkai C1 sebagai penerapan prinsip *set-overlap* yang sudah diterima di sisi fenotipe ke sisi genotipe, sebagai **pelengkap** pencocokan tingkat gen MME, bukan pengganti. | Cukup sebagai kalimat motivasi di pendahuluan. |

### A.2 Mekanisme "inflasi 0-0" harus dikoreksi menjadi bias ukuran

Klaim proyek bahwa Hamming/Euclidean "gagal karena kecocokan 0-0 mendominasi sekitar 99% slot" tidak tepat secara mekanisme. Untuk q dan x_i biner, **Euclidean kuadrat = Hamming = |q| + |x_i| − 2⟨q, x_i⟩**, dan rumus ini sama sekali tidak memuat jumlah 0-0. Jumlah 0-0 hanya masuk ke *simple matching coefficient* SMC = 1 − d_H/L. Di sana ia menambahkan offset yang hampir konstan, sehingga semua kemiripan termampat mendekati 1, tetapi urutan untuk |x_i| tetap tidak berubah. Cacat yang sebenarnya untuk peringkat dan ambang adalah **bias ukuran**: d_H mengecil bila |x_i| kecil, berapa pun irisannya. Inferensi ini berasal dari catatan sumber dan selaras dengan literatur *double-zero* ekologi serta bias ukuran Tanimoto.

Contoh hitung (analisis kami, bukan dari literatur). Ambil L = 8192 dan |q| = 59:

- (a) Rekam penyakit sama, |x_i| = 59, berbagi 20 varian: d_H = 78, SMC = 0,9905, J = 0,204.
- (b) Rekam tak berkaitan, |x_i| = 59, berbagi 0: d_H = 118, SMC = 0,9856, J = 0.
- (c) Rekam tak berkaitan yang hampir kosong, |x_i| = 1, berbagi 0: d_H = 60, SMC = 0,9927, J = 0.

**Hamming/Euclidean menaruh (c) di atas pasangan cocok yang sebenarnya (a)**, sedangkan Jaccard menaruh (a) di urutan pertama. Seluruh rentang berguna SMC hanya 0,9856–0,9927. Ini versi terkuantifikasi dari klaim "sekitar 99% 0-0" dan cocok dijadikan satu tabel di C1.

### A.3 Batas kejujuran model ancaman C1 (analisis kami, bukan dari literatur)

Satu hal belum tertulis di dokumen proyek. Pada prototipe single-key C1, pemegang kunci mendekripsi Z_i dan mengetahui **margin integer**, bukan hanya bit. Jadi dari sisi keluaran, C1 **lebih lemah** daripada Essex 2019 dan salah satu setting Salem 2019, yang hanya merilis bit. Salem §9.1 sendiri menyatakan bahwa skor yang diketahui memudahkan inferensi SNP ([PoPETs 2019](https://petsymposium.org/popets/2019/popets-2019-0004.pdf)) [penuh]. Karena itu C1 harus dibingkai sebagai **prototipe kebenaran, akurasi, dan biaya**, dengan isolasi 1 bit ditunda ke J1. Hindari kalimat apa pun yang mengesankan keunggulan privasi C1 atas Essex atau Salem.

Selain itu, desain "12 rotasi kolom + 1 *row-swap* dalam satu ciphertext n = 8192" **belum pernah diukur**. Data SINTETIS internal (TenSEAL 0.3.18, t = 1032193) memberi:

- 422,4 KB per ciphertext 4096 slot;
- *dot* ct×ct sekitar 48,6 ms per pasangan (L = 4096) dan 97,3 ms (L = 8192, dijalankan sebagai 2 × 4096);
- 0 ketidakcocokan dari 1.485 evaluasi.

Namun TenSEAL menolak menjumlahkan 8192 slot dalam satu ciphertext ("step count too large"). Jalur ini perlu SEAL/OpenFHE langsung dan tidak boleh disajikan sebagai hasil terukur (berkas lokal `jaccard_bfv_singlekey_results_2026-10-26.md`, bukan sumber terbit).

### A.4 Rumusan kontribusi C1 yang direkomendasikan

Kalimat yang aman: *"Sejauh penelusuran kami, ini evaluasi pertama ambang Jaccard eksak tanpa pembagian atas vektor carrier varian langka terenkripsi di SIMD BFV pada data 1000 Genomes asli (JPT/EAS). Kami (i) membandingkan Jaccard dengan Hamming/SMC/cosine lewat ROC pada tanda tangan ClinVar yang ditanam, (ii) mengalibrasi τ = a/b secara empiris, dan (iii) merumuskan secara eksplisit syarat kebenaran uji tanda di Z_t (Guard 1/2). Uji ambang linear untuk koefisien kemiripan himpunan mengikuti Essex (2019) dan bentuk Tversky (US 11,750,364 B2)."*

Kutip juga Yao 2024, BEDCrypt, dan Hu 2024 sebagai karya bertetangga, serta Prokopenko 2016 untuk alasan pemilihan Jaccard pada varian langka. Isi 2 halaman yang disarankan (analisis kami):

- satu gambar ROC (4 metrik × JPT/EAS);
- satu tabel berisi AUC, τ terkalibrasi, dan fraksi *false match* Hamming dari rekam ber-|x_i| kecil;
- satu tabel biaya BFV (KeyGen, ukuran ciphertext, ms/pasangan, kesesuaian 1(Z_i ≥ 0) dengan plaintext) untuk t = 1032193 dan t sekitar 60 bit.

---

## 2B. Bagian B — J1 (IEEE Access, Q1 [PERLU VERIFIKASI])

### B.1 Tabel model ancaman

Kolom "Siapa tahu apa" menjawab siapa yang mengetahui skor, bit, atau indeks rekam.

| # | Karya (status baca) | Pihak & peran | Pemegang kunci dekripsi | Siapa tahu apa | Kolusi / adversari | Granularitas output | Budget kueri / DP | Metrik · primitif |
|---|---|---|---|---|---|---|---|---|
| 1 | Essex, IEEE TIFS 14(10):2623–2632, 2019 [sebagian/penuh preprint; DOI PERLU VERIFIKASI] | 2 pihak pemegang rekam P_A, P_B | Satu pemegang kunci (HE aditif gaya DGK) | "Untuk setiap d_ij = 1, P_A mengetahui i": **indeks rekam yang cocok** | Semi-honest 2PC | Bit ambang per pasangan, berujung pada indeks | Tidak ada | Dice ambang pada bigram · DGK + residu kuadrat |
| 2 | Salem, Berrang, Humbert, Backes, PoPETs 2019(1):47–67, doi:10.2478/popets-2019-0004 [penuh] | 2: pengguna (dokter) dan RS | **RS memegang kunci privat Paillier** dan mendekripsi `res` | Tiga setting: (i) kedua pihak hanya tahu bit; (ii) satu pihak tahu nilai, pihak lain tahu bit; (iii) RS tidak tahu apa-apa, pengguna tahu nilai | Inti semi-honest; §9: pertahanan terhadap pengguna jahat (profiling + DP) dan RS jahat (*proof of decryption*) | Bit atau skor per pasien | **Ada: SVT (DP)**, batas c hasil positif dari k kueri; contoh δ = 1e−10 memberi ε ≈ 11,64 | Euclidean (berbobot), Pearson · Paillier, 1–2 ronde |
| 3 | Pratapa & Essex, JISA 85:103861, 2024, doi:10.1016/j.jisa.2024.103861 [penuh] | 2: pengguna dan RS, 1 ronde | Kunci OU; t ditanam saat KeyGen; RS mendekripsi nilai tersamar | RS mendapat bit per rekam; **kedua pihak tahu rekam mana yang cocok** | Semi-honest; bukti mengasumsikan tepat 0 atau 1 rekam cocok | Boolean per rekam, berujung pada daftar | Tidak ada | Euclidean kuadrat pada {0,1,2} · OU + residu kuadrat |
| 4 | PRISM, Bioinformatics 41(10) btaf468, 2025 [sebagian] | RS, *cloud* honest-but-curious, peneliti, Komite Manajemen Kunci (3–5 institusi) | **t-of-n threshold BFV, DKG** | **Peneliti menggabungkan ≥ t dekripsi parsial** dan mengetahui *count* (MUL-IN) atau varian mana yang cocok (ADD-IN, diacak) | Semi-honest; ≤ t−1 anggota berkolusi | Count / flag varian (bukan kemiripan pasien) | **Tidak ada DP**; hanya tata kelola (persetujuan komite, larangan kueri satu varian/gen, filter ClinVar) | Filter Mendel per lokus · threshold BFV (OpenFHE) |
| 5 | Namazi et al., Bioinformatics 41(3) btae754, 2025 [sebagian] | **Institusi tersertifikasi tepercaya (CI), Key Authority (KA)**, SPU *cloud*, pemilik data, penanya | Multi-key RLWE (Chen et al. 2019), dekripsi terdistribusi | **Penanya menggabungkan share** dan mengetahui hasil plaintext Z | Semi-honest; kolusi pengguna–SPU hanya dibahas informal; inferensi kueri berulang di luar cakupan | Satu hasil Z per kueri | Tidak ada | Skor risiko SNP berbobot, paternitas, SPQ jarak terpotong min(\|a_i−b_i\|, c), Levenshtein · MK-HE; ring 2^14, t = 2^16, depth 2 |
| 6 | Zhu, Ayday, Vitenberg, Veeraragavan, IEEE TDSC 19(4), 2022 [sebagian: model ancaman arXiv 1912.02045] | RS (kunci masing-masing), 1 CSP, dokter, institusi sekuensing tepercaya (CI) | Kunci per RS; CP-ABE untuk akses rekam | Klien mengetahui **pseudonim** di atas ambang cosine ε_c (maks. k_c), lalu rekam medis | CI tepercaya; CSP semi-honest; **kolusi CSP + 1 RS memungkinkan brute force** (pernyataan paper) | Pseudonim / rekam | Hanya batas jumlah hasil k_c | Cosine pada Bloom filter · PRF-Bloom + indeks hierarkis, AES, CP-ABE |
| 7 | Asharov, Halevi, Lindell, Rabin, PoPETs 2018(4), **doi:10.1515/popets-2018-0034** (terverifikasi di PDF) [penuh] | 2: klien dan server (DB plaintext) | Tanpa kunci HE; GC + OT | **Klien tahu indeks k rekam terdekat**; server tidak tahu apa-apa | Semi-honest 2PC | Indeks top-k | Tidak ada; *preprocessing* untuk "jumlah kueri tak terbatas" | Aproksimasi edit distance · Yao GC + OT |
| 8 | Wang et al. (GENSETS), ACM CCS 2015:492–503, doi:10.1145/2810103.2813725 [sebagian] | Penanya dan tiap RS (2PC per pasangan); 2 tahap | Tanpa kunci HE; GC | Klien mendapat hasil ambang edit distance; **tahap 1 membocorkan RS mana yang punya pusat klaster dekat** | Semi-honest; fungsionalitas ideal dilonggarkan (keacakan *sketch* r terungkap) | Hasil ambang per genom / RS kandidat | Tidak ada | Aproksimasi edit distance (selisih himpunan) · GC |
| 9 | Jagadeesh et al., Science 357(6352):692–695, 2017, doi:10.1126/science.aam9710 [abstrak] | Pemegang data dengan vektor gen 0/1; 2PC antar-RS | Tanpa HE; Yao GC | Pihak hanya tahu gen keluaran (MAX/SETDIFF/INTERSECTION) | Semi-honest [PERLU VERIFIKASI] | Gen kausal / gen bersama | Tidak ditemukan | Operasi himpunan tingkat gen · Yao GC |
| 10 | SecurED, PoPETs 2025(2):479–493, doi:10.56553/popets-2025-0072 [PERLU VERIFIKASI detail ancaman; dari SLR repo] | 2PC (opsional didelegasikan ke ≥ 2 server) | Share MPC | Edit distance eksak, batas pita T′ terungkap | Semi-honest; server delegasi tidak berkolusi | Jarak eksak / ambang | Tidak diketahui | Edit distance eksak · MP-SPDZ GC/SS |
| 11 | Mouchet, Troncoso-Pastoriza, Bossuat, Hubaux, PoPETs 2021(4):291–311, doi:10.2478/popets-2021-0071 [penuh menurut catatan hybrid, §4.7 dikutip; catatan tabel ancaman menandai detail protokol PERLU VERIFIKASI] | N pihak, primitif MPC generik | Kunci N-of-N, s = Σ s_i | Ditentukan aplikasi | **Semi-honest, mayoritas tidak jujur** (toleran N−1 kolutor, inferensi) | n/a | n/a | — · multiparty BFV, CKG, CKS/PCKS dengan *smudging*, **Enc2Share/Share2Enc** |
| 12 | Hu et al., IEEE TIFS 2024, doi:10.1109/TIFS.2024.3402355 [sebagian] (baru) | Klien (himpunan kecil) dan server *cloud* | FHE (TFHE) | Token bersama hanya bila kardinalitas memenuhi ambang | — | Token ambang | — | Ambang PSI-CA \|A∩B\| · TFHE PBS |
| 13 | Yao et al., arXiv:2405.18430, 2024 [sebagian] (baru) | Pemilik data + komputasi | CKKS (OpenFHE); dekripsi kolektif | **Pemilik data mendekripsi skor** pasangan | — | Skor | — | Varian Jaccard · CKKS |
| 14 | Cheng, Hou, Wang, ASIACCS 2018 [abstrak]; EPISODE, ASIACCS 2019, doi:10.1145/3321705.3329800 [abstrak; penulis PERLU VERIFIKASI] (baru) | Penyimpanan outsourced (2 *cloud*) | Hybrid SS + GC + HE parsial | — | — | Kueri sekuens serupa | — | Sekuens serupa |
| **J1** | **Proposal kami** | 3 RS (komite), *cloud* tak tepercaya, klinisi | **3-of-3 aditif (CKG), tidak ada pemegang tunggal** | **Tidak ada pihak, termasuk penanya, yang melihat Z_i atau skor**; klinisi hanya menerima b_i (Mode B) atau B_OR (Mode A) | Semi-honest, toleran 2 RS berkolusi | 1 bit per kueri (A) atau per kandidat (B) | Budget B (+ usulan DP-SVT di MPC, §4) | Jaccard varian langka · BFV/BGV multiparty + Enc2Share + MP-SPDZ |

Sumber per baris: Essex ([preprint](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf)); Salem ([PoPETs PDF](https://petsymposium.org/popets/2019/popets-2019-0004.pdf)); Pratapa & Essex ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2214212624001637)); PRISM ([OUP](https://academic.oup.com/bioinformatics/article/41/10/btaf468/8238621)); Namazi ([OUP](https://academic.oup.com/bioinformatics/article/41/3/btae754/7930213)); Zhu ([arXiv 1912.02045](https://arxiv.org/pdf/1912.02045)); Asharov ([PoPETs PDF](https://petsymposium.org/popets/2018/popets-2018-0034.pdf)); Wang ([PDF penulis](https://homes.luddy.indiana.edu/yh33/mypub/ped.pdf)); Jagadeesh ([Stanford](https://crypto.stanford.edu/~dabo/abstracts/genome.html)); Mouchet ([PDF](https://crysp.petsymposium.org/popets/2021/popets-2021-0071.pdf), [ePrint 2020/304](https://eprint.iacr.org/2020/304)); EPISODE ([ACM DL](https://dl.acm.org/doi/10.1145/3321705.3329800)); Cheng 2018 ([Boise State](https://scholarworks.boisestate.edu/cgi/viewcontent.cgi?article=1162&context=cs_facpubs)).

Polanya jelas. **Pada Essex, Salem, dan Pratapa & Essex ada satu pemegang kunci** (RS atau salah satu dari dua pihak) yang mendekripsi dan mengetahui bit atau skor per rekam. Asharov, Wang, Jagadeesh, dan SecurED adalah 2PC tanpa kunci HE, sehingga klien mengetahui keluaran secara langsung. PRISM dan Namazi memang memecah dekripsi, tetapi pada keduanya **penanya menggabungkan share dan melihat hasil plaintext**. Satu-satunya karya dengan mekanisme budget formal adalah Salem 2019 (SVT). Mode A (bit eksistensi tingkat kohort) belum punya padanan SPQ. Analog kasarnya adalah tahap 1 Wang 2015, yang membocorkan RS mana yang punya pusat klaster dekat, dan Beacon GA4GH, yang merilis bit eksistensi untuk satu alel. Karena itu Mode A sebaiknya dibingkai sebagai **"beacon kemiripan"** dan wajib mengutip literatur serangan Beacon (B.3).

Koreksi untuk dokumen kanonik: Namazi 2025 **memiliki Key Authority dan institusi tersertifikasi tepercaya**; angka kinerja lama di SLR ("~3,5 menit untuk 5 RS, 10^4 SNP, ~180 MB") tidak ada di teks paper dan telah dihapus di SLR, digantikan parameter nyata teks penuh (ring $2^{14}$, $t=2^{16}$, depth 2, ~13 s per perkalian, ~17–53 s pada ukuran masukan 8000 tanpa dataset nyata) ([OUP](https://academic.oup.com/bioinformatics/article/41/3/btae754/7930213)). Lihat §4.

### B.2 Prior art hybrid HE→MPC dan decryption-to-shares

| Karya (status) | Apa yang sudah ada | Relasi ke J1 |
|---|---|---|
| Mouchet et al., PoPETs 2021, doi:10.2478/popets-2021-0071 [penuh, §4.7] | **Enc2Share** didefinisikan eksplisit: tiap P_i (i ≥ 2) mengambil sampel M_i ← R_t dan menambahkan −ΔM_i ke share dekripsinya (KeySwitch dengan s′ = 0). P_1 tidak membuka share-nya dan menurunkan M_1 = m − Σ M_i. Ada juga Share2Enc dan ColBootstrap. §5 menyatakan perpindahan representasi "pivotal" karena perbandingan adalah keterbatasan MHE. Evaluasinya **membandingkan dengan MP-SPDZ (Overdrive)** ([PDF](https://crysp.petsymposium.org/popets/2021/popets-2021-0071.pdf)). | Step 5 J1 adalah **instans** Enc2Share, bukan kontribusi. G3 melemah karena benchmark MHE vs MP-SPDZ sudah ada untuk sirkuit generik. Catatan: Enc2Share **bukan** PCKS. PCKS adalah *public-key switching*, sehingga penamaan di CLAUDE.md perlu diluruskan (§4). Angka percepatan PSI berbeda antar-catatan (8,6× dan 39,3× lebih hemat komunikasi menurut abstrak, vs 1029× LAN dan 15,3× terhadap Kolesnikov pada 15 pihak menurut isi). Kemungkinan pembandingnya berbeda [PERLU VERIFIKASI sebelum dikutip]. |
| Lattigo v6 `multiparty/mpbgv` [abstrak: dokumen paket] | `EncToShareProtocol` dan `ShareToEncProtocol` untuk BGV, dengan parameter **distribusi noise-flooding** ([pkg.go.dev](https://beta.pkg.go.dev/github.com/tuneinsight/lattigo/v6/multiparty/mpbgv)). | Jalur implementasi terpendek untuk hybrid J1. |
| Sequre / Shechi (Smajlović et al.; Genome Biology 2023; USENIX Security 2025) [abstrak/dokumen] | Berpindah otomatis MHE→MPC untuk **setiap operator perbandingan** lewat E2S Lattigo, lalu MPC Beaver, lalu S2E ([dokumen switching](https://0xtcg.github.io/sequre/user-guide/switching); [USENIX](https://usenix.org/conference/usenixsecurity25/presentation/smajlovic)). | **Implementasi generik terdekat** dari "skor MHE → E2S → perbandingan MPC". Model kepercayaan MPC-nya (helper CP0?) [PERLU VERIFIKASI]. Bisa jadi titik pembanding ketiga. |
| SF-GWAS, Cho et al., Nature Genetics 2025, doi:10.1038/s41588-025-02109-1 [abstrak] | MHE (CKKS Lattigo) + MPC untuk GWAS PCA/LMM hingga 410 ribu individu UKB ([Nature Genetics](https://www.nature.com/articles/s41588-025-02109-1)). | Preseden genomik MHE+MPC, tetapi untuk statistik, bukan pencarian kemiripan. |
| SF-Relate, Hong, Froelicher, Magner, Popic, Berger, Cho, Genome Research 34(9):1312, 2024, doi:10.1101/gr.279057.124 [abstrak] | LSH + MHE untuk koefisien kekerabatan pasangan antar 2 pihak; 97% kerabat derajat ≤ 3 terdeteksi pada 200 ribu individu dalam sekitar 15 jam ([PDF](https://genome.cshlp.org/content/genome/34/9/1312.full.pdf)). | **Analog pencocokan pasangan genomik terdekat** sekaligus preseden "LSH + MHE" untuk C2. Apakah keluarannya bit ambang dari MPC [PERLU VERIFIKASI]. Angka di SLR (">99% recall derajat-2; <1 jam untuk 10^5") tidak cocok dengan catatan ini. |
| Helium, Mouchet et al., ACM CCS 2024, ePrint 2024/194 [abstrak] | Kerangka MPC berbasis MHE untuk peserta ringan dengan *churn* ([ePrint](https://eprint.iacr.org/2024/194)). | Relevan untuk J2 (RS *offline*). |
| Cheetah, Huang et al., USENIX Security 2022, ePrint 2022/207 [abstrak] | Bagian linear dengan HE, lalu share, lalu non-linear murah (OT) pada 2PC ([ePrint](https://eprint.iacr.org/2022/207)). | Pola "HE linear → share → perbandingan" sudah standar di 2PC single-key. |
| Pratapa & Essex, kode SecureSPQ [penuh: README] | OU + QR, tanpa MPC, single key; LSH plaintext "not secure" ([repo](https://github.com/mounikapratapa/SecureSPQ_Code)). | Pembanding kualitatif. |
| CDN01, SPDZ (2012), Asharov et al. (EUROCRYPT 2012, asal-usul *smudging*), Boneh et al. (CRYPTO 2018, t-of-N), Overdrive (EUROCRYPT 2018), Gazelle/Delphi/Chameleon/ABY/Pegasus | Jangkar historis threshold HE untuk MPC. | Semua [PERLU VERIFIKASI]; jangan dikutip sebelum dicek. |

Rumusan klaim J1 yang dapat dipertahankan, mengikuti catatan sumber: *"Kami menginstansiasi jembatan MHE→Enc2Share→MPC yang sudah dikenal (Mouchet et al. 2021) untuk pencarian kemiripan himpunan varian langka. L lokus dimampatkan menjadi satu skalar Z_i per kandidat, sehingga hanya satu Enc2Share dan satu perbandingan per kandidat yang melintasi batas FHE/MPC."* Pencarian terfokus tidak menemukan pekerjaan genomik yang memakai pola ini untuk kemiripan atau *record linkage* dengan rilis 1 bit. Ketiadaan ini berasal dari satu pencarian lanjutan dan masih harus dikonfirmasi lewat Scholar/ePrint.

**Catatan keamanan yang wajib masuk J1:**

- **IND-CPA-D pada BFV/BGV eksak.** Cheon, Choe, Passelègue, Stehlé, Suvanto (ePrint 2024/127) menunjukkan bahwa serangan IND-CPA-D dan pemulihan kunci juga mengenai BFV/BGV bila kebenaran dekripsinya longgar, dan serangan ini **meluas ke versi threshold** ([ePrint 2024/127](https://eprint.iacr.org/2024/127)) [abstrak; venue CCS 2024 PERLU VERIFIKASI].
- **Smudging wajib pada threshold.** Checri, Sirdey, Boudguiga, Bultel (CRYPTO 2024) menyatakan threshold BFV/BGV/CKKS "tidak aman tanpa *smudging noise* setelah dekripsi parsial" ([ePrint 2024/116](https://eprint.iacr.org/2024/116)) [abstrak].
- **Serangan terbaru.** Choe, Kang, Stehlé (ePrint 2026/2546) melaporkan tiga serangan IND-CPA-D baru pada BFV/BGV, dua di antaranya memulihkan kunci ([ePrint 2026/2546](https://eprint.iacr.org/2026/2546)) [abstrak].
- **Mode OpenFHE.** OpenFHE punya mode `NOISE_FLOODING_MULTIPARTY` vs `FIXED_NOISE_MULTIPARTY`. Seorang *maintainer* menyarankan *flooding* untuk jaminan kuat ([forum](https://openfhe.discourse.group/t/security-guarantees-and-best-practices-for-fixed-noise-multiparty-vs-noise-flooding-multiparty/1784)) [abstrak].
- **Ukuran modulus untuk MP-SPDZ.** Perbandingan *prime-field* di MP-SPDZ dengan prime yang diberikan saat *runtime* butuh modulus minimal sekitar "panjang bit cleartext + parameter keamanan statistik" ([dokumen MP-SPDZ](https://mp-spdz.readthedocs.io/en/latest/non-linear.html)) [penuh, halaman dokumen].

Turunannya (inferensi catatan sumber, belum dicek ke kode sumber `Compiler/comparison.py`):

- Dengan |Z_i| ≤ sekitar 2^11–2^12 (a, b kecil, w_max = 500) dan s = 40, prime perlu **sekitar 52 bit atau lebih**. **t = 1032193 (20 bit) terlalu kecil.**
- `semi2k` bekerja di ring Z_{2^k}, sehingga hybrid harus memakai protokol *prime-field* (`semi`/`mascot`/`hemi`) dengan `-P t`, atau share dikonversi lebih dulu.
- E2S Mouchet menghasilkan share polinomial di R_t. Decoding slot bersifat linear sehingga bisa dilakukan lokal, tetapi hanya slot 0 yang boleh masuk MPC, karena slot lain memuat jumlah parsial rotasi.

### B.3 Batas kebocoran untuk kueri berulang dan posisi Teorema 1

| Karya (status) | Temuan | Implikasi untuk J1 |
|---|---|---|
| Shringarpure & Bustamante, AJHG 97(5):631–646, 2015, doi:10.1016/j.ajhg.2015.09.010 [abstrak] | LRT atas jawaban ya/tidak Beacon menyimpulkan keanggotaan. Rekomendasinya: larang kueri anonim dan tetapkan ukuran Beacon minimum ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4667107)). Angka "250 kueri untuk N = 65" di dokumen proyek [PERLU VERIFIKASI]. | Mode A/B secara fungsional adalah Beacon. |
| Raisaro et al., JAMIA 24(4):799–805, 2017, doi:10.1093/jamia/ocw167 [abstrak] | Salah satu dari tiga mitigasinya adalah **budget akses per pengguna untuk tiap genom**, yang menuntut akun non-anonim ([OUP](https://academic.oup.com/jamia/article/24/4/799/3038412)). | **Preseden langsung "Query Budget B".** B bukan mekanisme baru. |
| von Thenen, Ayday, Çiçek, Bioinformatics 35(3):365–371, 2019, doi:10.1093/bioinformatics/bty643 [abstrak] | Dengan LD dan rantai Markov orde tinggi: keanggotaan pada Beacon 65 orang Eropa terdeteksi dengan keyakinan 95% dalam **5 kueri**, bahkan bila SNP MAF < 0,05 disembunyikan. **Budget per pengguna tidak melindungi** ([bioRxiv](https://www.biorxiv.org/content/10.1101/200147v1)). Istilah "QI-attack" [PERLU VERIFIKASI]. | Klaim "1 bit + B = 20 sudah cukup" tidak bisa dipertahankan sendirian. |
| Venkatesaramani, Wan, Malin, Vorobeychik, ACM TOPS 26(3), 2023, arXiv 2112.13301 [abstrak] dan Genome Research 33(7), 2023, arXiv 2302.01763 [abstrak] | Membalik sejumlah minimal jawaban; optimasi supresi + modifikasi jawaban terhadap dua penyerang LRT, satu di antaranya adaptif ([arXiv TOPS](https://arxiv.org/pdf/2112.13301); [arXiv GR](https://arxiv.org/abs/2302.01763)). Tidak ditemukan versi *Science Advances*. | Kandidat mekanisme respons untuk G9. |
| Al Aziz et al., BMC Med. Genomics 2017, doi:10.1186/s12920-017-0278-x [abstrak]; Cho, Simmons, Kim, Berger, RECOMB 2020, bioRxiv 10.1101/2020.01.16.909010 [abstrak] | *Randomized response* untuk jawaban Beacon; mekanisme DP yang diklaim optimal untuk count kohort dan Beacon ([BMC](https://bmcmedgenomics.biomedcentral.com/track/pdf/10.1186/s12920-017-0278-x); [bioRxiv](https://www.biorxiv.org/content/10.1101/2020.01.16.909010.full.pdf)). | Pembanding DP. |
| Salem et al. 2019 §9.1 [penuh] | SVT dengan ambang ber-noise; batas c hasil positif dari k kueri, kueri berikutnya tidak dijawab ([PoPETs](https://petsymposium.org/popets/2019/popets-2019-0004.pdf)). | Pembanding wajib untuk budget. |
| Lyu, Su, Li, PVLDB 10(6):637–648, 2017, doi:10.14778/3055330.3055331 [abstrak] | Kebanyakan varian SVT yang terbit ternyata tidak privat; pada setting interaktif SVT tetap tepat ([arXiv](https://arxiv.org/abs/1603.01699v2)). | Bila SVT dipakai, ikuti varian yang benar. |
| Smith, FoSSaCS 2009, doi:10.1007/978-3-642-00596-1_21 [abstrak] | Kebocoran berbasis Shannon "tidak dapat membatasi ancaman"; usulannya min-entropy H∞ = −log V ([Springer](https://link.springer.com/content/pdf/10.1007/978-3-642-00596-1_21.pdf)). | Kritik langsung terhadap metrik Teorema 1. |
| Wagner, ACM TOPS 20(1), 2017, doi:10.1145/3020003 [abstrak] | Hanya 7 dari 23 metrik privasi genomik yang kuat, dan tidak ada yang andal sendirian ([arXiv](https://arxiv.org/pdf/1607.05840)). | Pakai beberapa metrik sekaligus. |
| Köpf & Basin, CCS 2007 / JCS 2011 [abstrak; DOI PERLU VERIFIKASI] | n kueri adaptif dengan r keluaran membocorkan paling banyak n·log r ([dblp](https://dblp1.uni-trier.de/rec/conf/ccs/KopfB07.html)). | Formalisme adaptif yang standar. |
| Erlich & Narayanan, Nat. Rev. Genet. 15:409–421, 2014, arXiv 1310.3197 [abstrak] | Taksonomi *identity tracing*, *attribute disclosure*, *completion*. Contoh: sekitar 310 juta kandidat setara 28,2 bit ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4151119)). Angka "33 bit" **tidak ditemukan** di paper ini. | Kelas ancaman untuk J1. |
| Humbert, Ayday, Hubaux, Telenti, ACM CCS 2013 [abstrak; DOI PERLU VERIFIKASI] | Kebocoran genom kerabat; serangan *belief propagation* ([PDF](https://typeset.io/pdf/addressing-the-concerns-of-the-lacks-family-quantification-qkg2phua7u.pdf)). | Mematahkan asumsi "pasien independen" pada Mode B. |

**Pembeda Teorema 1.** DP-SVT (Salem) memberi jaminan per individu terhadap perubahan distribusi keluaran. Jaminan ini *compose* dan tahan kueri adaptif, dan budget hanya terpakai oleh jawaban positif. Teorema 1 memberi batas Shannon agregat tentang **seluruh vektor** target dan dinormalisasi oleh H(X_i) = L·h̄_LD. Pembeda yang jujur: Teorema 1 mengukur sisa ketidakpastian vektor varian langka di bawah LD, dan bersifat **pelengkap**, bukan pengganti, bagi DP. Kripto (FHE + MPC) menentukan *apa* yang dirilis, sedangkan DP/SVT membatasi *berapa banyak* yang terungkap lewat rilis berulang.

**Kelemahan Teorema 1** (inferensi catatan sumber, diperluas; label "analisis kami, bukan dari literatur" berlaku untuk turunan serangan):

1. **Counting bound.** I(X_i; b_{1:B}) ≤ H(b_{1:B}) ≤ B berlaku untuk keluaran B-bit *apa pun*. Isi non-trivialnya hanya faktor H_2(α) dan normalisasi oleh H(X_i).
2. **Faktor H_2(α) gugur pada penyerang adaptif.** Aturan rantai memberi Σ_k H(b_k | b_{<k}). Penyerang yang menelusuri batas mendorong probabilitas cocok bersyarat menuju 0,5, sehingga pernyataan kasus terburuknya hanya ≤ B. Ini sesuai kerangka Köpf & Basin.
3. **h̄_LD belum diukur.** Angka 370–655 bit mengasumsikan lokus independen pada MAF 0,5–1%, padahal LD nyata menurunkan H(X_i). Pengukurannya butuh VCF asli (WP1).
4. **Min-entropy (analisis kami berdasarkan Smith 2009).** B jawaban biner menaikkan peluang tebak satu-kali hingga **2^B ≈ 10^6 untuk B = 20**. Mengidentifikasi satu rekam di antara N = 2.504 hanya butuh log2 2504 ≈ 11,3 bit. Jadi "94,6–96,9% entropi Shannon tidak terungkap" dan "pasien dapat diidentifikasi ulang" **bisa benar sekaligus**, dan J1 harus menyatakannya terbuka.
5. **Pengungkapan terlokalisasi.** Satu bit di lokus ClinVar adalah pengungkapan penuh atribut paling sensitif, padahal rasio Shannon residual masih sekitar 99,99%.
6. **Serangan oracle keanggotaan Mode A (analisis kami, bukan dari literatur).** Penyerang yang memegang genom target mengirim q = x_target. Hasilnya J = 1 ≥ τ, sehingga B_OR = 1 tepat ketika target ada di kohort. Pada vektor ultra-sparse, non-anggota kecil kemungkinannya melewati τ. Akibatnya keanggotaan terputus dalam **sekitar 1 kueri**, jauh di bawah B = 20. Guard 1 dan budget tidak menolong.
7. **Serangan satu lokus Mode B (analisis kami, bukan dari literatur).**
   - Dengan q = e_j (|q| = 1), J = x_{i,j}/|x_i|, sehingga bila τ ≤ 1/|x_i| maka b_i = x_{i,j} persis. Satu kueri membuka status carrier di satu lokus ClinVar, dan Guard 1 mengizinkannya.
   - Batas bawah w_min saja tidak cukup. Penyerang bisa mengisi q dengan lokus yang tidak dibawa siapa pun, sehingga J = x_{i,j}/(|x_i| + w − 1) tetap deterministik terhadap x_{i,j}.
   - Kombinasi **w_min dan τ_min > 1/w_min** memblokir deteksi satu lokus bersama, karena satu lokus bersama memberi J ≤ 1/max(|q|, |x_i|) ≤ 1/w_min. Tetapi kombinasi ini hanya menggeser serangan ke uji subset k lokus (gaya *group testing*), tidak menghilangkannya.
   - Trade-off utilitas: kueri nyata ber-|q| ≈ 59 dengan J ≈ 0,2 masih lolos τ_min sekitar 0,1 bila w_min ≥ 10.
8. **Kekerabatan (Humbert 2013).** Bit cocok pada x_i juga memberi informasi tentang kerabat. Data keluarga IRUD akan memperbesar efek ini.

Paket evaluasi kebocoran J1 yang disarankan, mengikuti saran Wagner untuk menggabungkan metrik kuat: (i) kebocoran min-entropy / *vulnerability*; (ii) *membership advantage* (TPR − FPR) penyerang LRT pada 1000G asli; (iii) posterior per lokus ClinVar; (iv) F1 rekonstruksi LD gaya Saleem; (v) rasio Shannon residual sebagai metrik **sekunder**. Mitigasi yang dirancang dan dievaluasi: w_min dan τ_min, *blacklist* lokus, ukuran kohort minimum, dan **SVT di dalam MP-SPDZ**, yaitu noise Laplace pada Z_i atau ambang plus pencacah jawaban positif c yang disimpan sebagai *secret-share*. Belum ditemukan karya yang menjalankan SVT di dalam FHE→MPC untuk kemiripan genomik, tetapi **ketiadaannya belum terverifikasi**; pekerjaan DP-in-MPC (mis. Böhler & Kerschbaum, CCS 2021) belum dicek.

### B.4 Baseline eksperimen yang dapat dijalankan

| Repo | Lisensi | Rilis / push terakhir | Kegunaan untuk J1 | Status |
|---|---|---|---|---|
| [data61/MP-SPDZ](https://github.com/data61/MP-SPDZ) | BSD-3-Clause | v0.4.4 (2026-10-16) | Baseline MPC murni 3 pihak + separuh MPC dari hybrid (edaBits, `semi`/`mascot`/`hemi` prime-field; `semi2k`, `replicated-ring`) | [penuh] |
| [tuneinsight/lattigo](https://github.com/tuneinsight/lattigo) | Apache-2.0 | v6.2.0 (2026-02-02) | CKG, PCKS, Thresholdizer, `mpbgv` EncToShare/ShareToEnc dengan *flooding*. **Jalur terpendek untuk hybrid** | [penuh] README; [abstrak] dokumen paket |
| [openfheorg/openfhe-development](https://github.com/openfheorg/openfhe-development) | BSD-2-Clause | v1.6.1 (2026-10-09) | Threshold BFV/BGV dengan NOISE_FLOODING; **tidak ada API E2S khusus**, jadi harus dibangun manual dari MultipartyDecrypt + mask | [penuh] metadata API |
| [mdppml/PRISM](https://github.com/mdppml/PRISM) | **tidak ada** | 2025-07-29 | Filter Mendel, data sintetis; hanya sebagai titik konteks biaya | [penuh] README |
| [mounikapratapa/SecureSPQ_Code](https://github.com/mounikapratapa/SecureSPQ_Code) | **tidak ada** | 2024-08-25 | OU + QR 2 pihak; pembanding kualitatif | [penuh] README |
| [hhcho/sfgwas](https://github.com/hhcho/sfgwas) | MIT | 2025-03-19 | Contoh MHE+MPC Lattigo | [penuh] metadata |
| [froelich/sf-relate](https://github.com/froelich/sf-relate) | belum dicek | belum dicek | LSH + MHE kekerabatan (cabang `mpc`) | [abstrak] |
| [0xTCG/sequre](https://github.com/0xTCG/sequre) | Apache-2.0 | 2026-11-09 | E2S/S2E otomatis untuk perbandingan; titik pembanding ketiga | [penuh] README |

Desain benchmark yang disarankan, dari inferensi catatan sumber:

1. **MPC murni:** program MP-SPDZ yang menerima x_i dan q dalam bentuk *secret-share*, lalu menghitung ⟨q, x_i⟩, norma, Z_i, dan LTZ di bawah `semi`/`semi2k` (mayoritas tidak jujur, sesuai 3-of-3). `replicated-ring` dilaporkan terpisah dengan label mayoritas jujur.
2. **Hybrid:** *driver* Go Lattigo dengan urutan berikut: CKG 3 pihak, evaluasi Z_i di *cloud*, EncToShare dengan *flooding*, lalu share slot 0 ditulis ke `Player-Data/Input-P*-0`, lalu LTZ/OR di MP-SPDZ dengan `-P t`.
3. **Single-key BFV** (hasil C1) sebagai batas bawah biaya.
4. **Sequre/Shechi** setelah model kepercayaannya dicek.

PRISM dan SecureSPQ tidak berlisensi, jadi semua hak dilindungi secara default. Jalankan hanya untuk perbandingan internal, jangan sebarkan kode turunannya, dan minta izin penulis sebelum menerbitkan. Pengaturan Mouchet 2021 untuk MP-SPDZ Overdrive (mesin dan emulasi jaringan sama) dipakai sebagai templat benchmark yang adil.

---

## 2C. Bagian C — Gap baru di luar G1–G6

| Gap | Target | Bukti dari literatur | Isi usulan |
|---|---|---|---|
| **G7. Threshold BFV yang aman terhadap CPA-D sebagai layanan kueri** | J1 (prioritas tinggi) | Cheon et al. ePrint 2024/127; Checri et al. ePrint 2024/116 (CRYPTO 2024); Choe, Kang, Stehlé ePrint 2026/2546 [semua abstrak] | Parameter *smudging* disetel terhadap serangan 2024–2026; probabilitas gagal dekripsi ≤ 2^−λ dari batas noise (bukan rata-rata); pengecekan kebenaran bentuk / batas noise ciphertext klien (sebagian G6 dipindah ke J1). Ketiadaan analisis CPA-D khusus untuk PCKS/E2S gaya MHE dengan *flooding* belum terverifikasi. |
| **G8. 1 bit ≠ privat (oracle keanggotaan dan atribut)** | J1 (prioritas tinggi) | Shringarpure 2015; von Thenen 2019 (budget tidak cukup); Raisaro 2017; Venkatesaramani 2023 | Serangan Mode A satu kueri dan Mode B satu lokus (analisis kami); mitigasi w_min, τ_min, *blacklist*, kohort minimum; evaluasi *membership advantage* LRT. |
| **G9. Kebijakan respons optimal privasi–utilitas (DP-SVT di dalam FHE→MPC)** | J1/J2 | Salem 2019 §9.1; Lyu 2017; Cho 2020; Al Aziz 2017; Venkatesaramani TOPS/GR 2023 | Perbandingan dengan noise + pencacah c sebagai *secret-share* di MP-SPDZ; DP terhadap klinisi adaptif. Melampaui Salem, yang menjalankan SVT di luar pipeline multi-RS terenkripsi [arsitektur Salem PERLU VERIFIKASI]. |
| **G10. Kebocoran kerabat** | J2 | Humbert CCS 2013; SF-Relate 2024 | Budget yang sadar kekerabatan; evaluasi pada pedigri. |
| **G11. Kemiripan gabungan genotipe + fenotipe HPO terenkripsi** | J2/J3 | API MME bertukar profil genotipe + HPO; privasinya bergantung pada akses bertingkat, *consent*, dan de-identifikasi, **bukan kriptografi** ([Buske et al., Hum. Mutat. 2015, doi:10.1002/humu.22850](https://doi.org/10.1002/humu.22850); [Panduan Consent MME](https://www.matchmakerexchange.org/assets/files/MMEConsentPolicyGuidance_Mar2017_final.pdf)) | Weighted Jaccard pada himpunan HPO leluhur cocok dengan bentuk *cross-multiplication* yang sama. Motivasi klinis kuat (IRUD memakai skor gabungan fenotipe–gen). |
| **G12. Pemetaan regulasi / IRB** | Lintas | Panduan consent MME; taksonomi Erlich & Narayanan | Arti hukum satu bit yang dirilis (APPI, GA4GH Framework). Belum ada sumber APPI/GA4GH yang diambil. |
| **G13. Evaluasi kebocoran multi-metrik** | J1 | Smith 2009; Wagner 2017 | Ganti rasio Shannon tunggal dengan paket 5 metrik (B.3). |
| **G14 (baru dari Bagian A). Benchmark metrik kemiripan genotipe tingkat pasien** | C1 | Tidak ditemukan ROC Jaccard vs Hamming/SMC/cosine untuk pencocokan pasien varian langka; Prokopenko 2016 dan locStra hanya untuk struktur populasi | Inilah kontribusi empiris C1 (opsi 1). |
| **G15 (baru, rekayasa). Kompatibilitas modulus FHE↔MPC** | J1 | Dokumen MP-SPDZ (modulus ≥ bitlen + s); Mouchet E2S di R_t | Pemilihan t bersama yang memenuhi NTT (t ≡ 1 mod 2n), batas \|Z_i\|, dan perbandingan *prime-field*; biaya terhadap log q. |

Kandidat yang **belum didukung bukti** di sesi ini dan wajib diberi label [PERLU VERIFIKASI] sebelum diklaim:

- kebocoran volume hasil di Mode B (Σ b_i membuka prevalensi kohort);
- privasi pola kueri terhadap *cloud* (waktu, ukuran, pola akses LSH; terkait G4);
- normalisasi VCF heterogen (*left-alignment*, pemecahan multialel, *liftover*);
- pembaruan basis data dinamis di bawah budget tetap;
- keadilan antar-leluhur (filter EAS_AF vs AF global memilih lokus berbeda, sehingga *recall* dan kebocoran tidak setara);
- komputasi terverifikasi terhadap *cloud* jahat;
- status pasca-kuantum *preprocessing* MP-SPDZ (berbasis OT/HE).

---

## 3. Daftar pustaka baru

Format IEEE. "Baru" berarti belum ada di daftar sitasi terverifikasi CLAUDE.md §4. Label baca mengikuti catatan sumber.

**Pesaing langsung dan SPQ**
- [1] A. Essex, "Secure approximate string matching for privacy-preserving record linkage," *IEEE Trans. Inf. Forensics Security*, vol. 14, no. 10, pp. 2623–2632, 2019, doi: 10.1109/TIFS.2019.2903651 [penuh; DOI terverifikasi di Crossref].
- [2] A. Salem, P. Berrang, M. Humbert, and M. Backes, "Privacy-preserving similar patient queries for combined biomedical data," *Proc. Priv. Enhancing Technol.*, vol. 2019, no. 1, pp. 47–67, 2019, doi: 10.2478/popets-2019-0004 [penuh].
- [3] G. Asharov, S. Halevi, Y. Lindell, and T. Rabin, "Privacy-preserving search of similar patients in genomic data," *Proc. Priv. Enhancing Technol.*, vol. 2018, no. 4, pp. 104–124, 2018, doi: 10.1515/popets-2018-0034 [penuh].
- [4] X. S. Wang, Y. Huang, Y. Zhao, H. Tang, X. Wang, and D. Bu, "Efficient genome-wide, privacy-preserving similar patient query based on private edit distance," in *Proc. ACM CCS*, 2015, pp. 492–503, doi: 10.1145/2810103.2813725 [sebagian].
- [5] K. A. Jagadeesh, D. J. Wu, J. A. Birgmeier, D. Boneh, and G. Bejerano, "Deriving genomic diagnoses without revealing patient genomes," *Science*, vol. 357, no. 6352, pp. 692–695, 2017, doi: 10.1126/science.aam9710 [abstrak].
- [6] Brainlab AG (inv. S. A. Thumparthy), "Fuzzy datamatching using homomorphic encryption," U.S. Patent 11,750,364 B2, Sep. 5, 2023 [abstrak/potongan klaim].
- [7] C. Blundo, E. De Cristofaro, and P. Gasti, "EsPRESSo: Efficient privacy-preserving evaluation of sample set similarity," *J. Comput. Security*, vol. 22, no. 3, pp. 355–381, 2014, doi: 10.3233/JCS-130482 [abstrak].
- [8] A. Woods, S. T. Kramer, D. Xu, and W. Jiang, "Secure comparisons of single nucleotide polymorphisms using secure multiparty computation: Method development," *JMIR Bioinform. Biotech.*, vol. 4, e44700, 2023, doi: 10.2196/44700 [abstrak].

**HE threshold / kemiripan di lattice atau TFHE**
- [9] K. A. Provatas and I. Georgakopoulos-Soares, "BEDCrypt: Privacy-preserving interval analytics with homomorphic encryption," arXiv:2602.21994, 2026 [abstrak; preprint].
- [10] Y. Yao, J. Cecil, P. Angyan, N. Bahroos, and S. Ravi, "Feasibility of privacy-preserving entity resolution on confidential healthcare datasets using homomorphic encryption," arXiv:2405.18430, 2024 [sebagian].
- [11] Y. Yao, T. Ghai, S. Ravi, and P. Szekely, "AMPPERE: A universal abstract machine for privacy-preserving entity resolution evaluation," in *Proc. ACM CIKM*, 2021, pp. 2394–2403, doi: 10.1145/3459637.3482318 (arXiv:2108.09879) [abstrak].
- [12] Hu, Zhao, Tan, Aung, Wang, "Enabling threshold functionality for private set intersection protocols in cloud computing," *IEEE Trans. Inf. Forensics Security*, vol. 19, pp. 6184–6196, 2024, doi: 10.1109/TIFS.2024.3402355 [sebagian].
- [13] Shokri, Gouert, Tsoutsos, "HElix: Genome similarity detection in the encrypted domain," IACR ePrint 2024/1088 (dicatat terbit di IEEE ICCD 2025) [abstrak].
- [14] R. Shokri, C. Gouert, and N. G. Tsoutsos, "MatcHEd: Privacy-Preserving Set Similarity based on MinHash," IACR ePrint 2024/1091 [abstrak; preprint].
- [15] V. N. Boddeti, "Secure face matching using fully homomorphic encryption," in *Proc. IEEE BTAS*, 2018, pp. 1–10, doi: 10.1109/BTAS.2018.8698601 (arXiv:1805.00577) [abstrak].
- [16] M. Kim and K. Lauter, "Private genome analysis through homomorphic encryption," *BMC Med. Inform. Decis. Mak.*, vol. 15, suppl. 5, S3, 2015, doi: 10.1186/1472-6947-15-S5-S3 [sebagian].

**Metrik kemiripan dan *matchmaking* penyakit langka**
- [17] D. Prokopenko et al., "Utilizing the Jaccard index to reveal population stratification in sequencing data: a simulation study and an application to the 1000 Genomes Project," *Bioinformatics*, vol. 32, no. 9, pp. 1366–1372, 2016, doi: 10.1093/bioinformatics/btv752 [abstrak].
- [18] G. Hahn et al., "locStra: Fast analysis of regional/global stratification in whole-genome sequencing studies," *Genet. Epidemiol.*, vol. 45, no. 1, pp. 82–98, 2021, doi: 10.1002/gepi.22356 [penuh].
- [19] R. Todeschini, V. Consonni, H. Xiang, J. Holliday, M. Buscema, and P. Willett, "Similarity coefficients for binary chemoinformatics data," *J. Chem. Inf. Model.*, vol. 52, no. 11, pp. 2884–2901, 2012, doi: 10.1021/ci300261r [abstrak].
- [20] A. A. Philippakis et al., "The Matchmaker Exchange: A platform for rare disease gene discovery," *Hum. Mutat.*, vol. 36, no. 10, pp. 915–921, 2015, doi: 10.1002/humu.22858 [abstrak].
- [21] O. J. Buske et al., "The Matchmaker Exchange API: automating patient matching through the exchange of phenotypic and genotypic profiles," *Hum. Mutat.*, vol. 36, no. 10, pp. 922–927, 2015, doi: 10.1002/humu.22850 [abstrak].
- [22] D. R. Azzariti and A. Hamosh, "Genomic data sharing for novel Mendelian disease gene discovery: The Matchmaker Exchange," *Annu. Rev. Genomics Hum. Genet.*, vol. 21, pp. 305–326, 2020, doi: 10.1146/annurev-genom-083118-014915 [metadata].
- [23] B. Oprisanu and E. De Cristofaro, "AnoniMME: bringing anonymity to the Matchmaker Exchange platform for rare disease gene discovery," *Bioinformatics*, vol. 34, no. 13, pp. i160–i168, 2018, doi: 10.1093/bioinformatics/bty269 [abstrak].
- [24] P. N. Robinson et al., "Interpretable clinical genomics with a likelihood ratio paradigm," *Am. J. Hum. Genet.*, vol. 107, no. 3, pp. 403–417, 2020, doi: 10.1016/j.ajhg.2020.06.021 [abstrak].
- [25] R. J. Pengelly et al., "Evaluating phenotype-driven approaches for genetic diagnoses from exomes in a clinical setting," *Sci. Rep.*, vol. 7, 13509, 2017, doi: 10.1038/s41598-017-13841-y [abstrak].
- [26] J. Yates et al., "Finding commonalities in rare diseases through the Undiagnosed Diseases Network," *J. Am. Med. Inform. Assoc.*, vol. 28, no. 8, pp. 1694–1702, 2021, doi: 10.1093/jamia/ocab050 [penuh].
- [27] P. N. Robinson et al., "Improved exome prioritization of disease genes through cross-species phenotype comparison," *Genome Res.*, vol. 24, no. 2, pp. 340–348, 2014, doi: 10.1101/gr.160325.113 [abstrak].
- [28] F. Huber and J. Pollmann, "Count your bits: fingerprint benchmarking to assess broad chemical space representation," bioRxiv, 2025, doi: 10.1101/2025.06.16.659994 [abstrak; preprint].

**Hybrid MHE/MPC**
- [29] C. Mouchet, J. Troncoso-Pastoriza, J.-P. Bossuat, and J.-P. Hubaux, "Multiparty homomorphic encryption from ring-learning-with-errors," *Proc. Priv. Enhancing Technol.*, vol. 2021, no. 4, pp. 291–311, 2021, doi: 10.2478/popets-2021-0071; IACR ePrint 2020/304 [penuh, §4.7].
- [30] H. Cho et al., "Secure and federated genome-wide association studies for biobank-scale datasets," *Nat. Genet.*, vol. 57, no. 4, pp. 809–814, 2025, doi: 10.1038/s41588-025-02109-1 [abstrak].
- [31] M. M. Hong, D. Froelicher, R. Magner, V. Popic, B. Berger, and H. Cho, "Secure discovery of genetic relatives across large-scale and distributed genomic data sets," *Genome Res.*, vol. 34, no. 9, pp. 1312–1323, 2024, doi: 10.1101/gr.279057.124 [abstrak].
- [32] C. Mouchet, S. Chatel, A. Pyrgelis, and C. Troncoso, "Helium: Scalable MPC among Lightweight Participants and under Churn," in *Proc. ACM CCS*, 2024, pp. 3038–3052, doi: 10.1145/3658644.3670346 (IACR ePrint 2024/194) [abstrak].
- [33] Z. Huang, W.-j. Lu, C. Hong, and J. Ding, "Cheetah: Lean and fast secure two-party deep neural network inference," in *Proc. USENIX Security*, 2022, pp. 809–826, IACR ePrint 2022/207 [abstrak].

**Keamanan threshold FHE**
- [34] J. H. Cheon, H. Choe, A. Passelègue, D. Stehlé, and E. Suvanto, "Attacks Against the IND-CPA^D Security of Exact FHE Schemes," in *Proc. ACM CCS*, 2024, pp. 2505–2519, doi: 10.1145/3658644.3690341 (IACR ePrint 2024/127) [abstrak].
- [35] M. Checri, R. Sirdey, A. Boudguiga, and J.-P. Bultel, "On the Practical CPA^D Security of 'exact' and Threshold FHE Schemes and Libraries," in *Proc. CRYPTO*, LNCS, 2024, pp. 3–33, doi: 10.1007/978-3-031-68382-4_1 (IACR ePrint 2024/116) [abstrak].
- [36] H. Choe, M. Kang, and D. Stehlé, "New IND-CPA-D Attacks on BFV and BGV," IACR ePrint 2026/2546 (ACM CCS 2026) [abstrak].
- [37] Z. Liu, Y. Wang, and B. Fisch, "IND-CPA-D of Relaxed Functional Bootstrapping: A New Attack, A General Fix, and A Stronger Model," in *Proc. ACM CCS*, 2025, IACR ePrint 2025/1627 [abstrak].

**Kebocoran dan privasi Beacon**
- [38] S. S. Shringarpure and C. D. Bustamante, "Privacy risks from genomic data-sharing beacons," *Am. J. Hum. Genet.*, vol. 97, no. 5, pp. 631–646, 2015, doi: 10.1016/j.ajhg.2015.09.010 [abstrak].
- [39] J. L. Raisaro et al., "Addressing Beacon re-identification attacks: quantification and mitigation of privacy risks," *J. Am. Med. Inform. Assoc.*, vol. 24, no. 4, pp. 799–805, 2017, doi: 10.1093/jamia/ocw167 [abstrak].
- [40] N. von Thenen, E. Ayday, and A. E. Çiçek, "Re-identification of individuals in genomic data-sharing beacons via allele inference," *Bioinformatics*, vol. 35, no. 3, pp. 365–371, 2019, doi: 10.1093/bioinformatics/bty643 [abstrak].
- [41] R. Venkatesaramani, Z. Wan, B. A. Malin, and Y. Vorobeychik, "Defending against membership inference attacks on Beacon services," *ACM Trans. Priv. Secur.*, vol. 26, no. 3, pp. 1–32, 2023, doi: 10.1145/3603627 (arXiv:2112.13301) [abstrak].
- [42] R. Venkatesaramani, Z. Wan, B. A. Malin, and Y. Vorobeychik, "Enabling trade-offs in privacy and utility in genomic data beacons and summary statistics," *Genome Res.*, vol. 33, no. 7, 2023, arXiv:2302.01763 [abstrak].
- [43] M. M. Al Aziz et al., "Aftermath of Bustamante attack on genomic beacon service," *BMC Med. Genomics*, 2017, doi: 10.1186/s12920-017-0278-x [abstrak].
- [44] H. Cho, S. Simmons, R. Kim, and B. Berger, "Privacy-preserving biomedical database queries with optimal privacy-utility trade-offs," RECOMB 2020, bioRxiv doi: 10.1101/2020.01.16.909010 [abstrak].
- [45] M. Lyu, D. Su, and N. Li, "Understanding the sparse vector technique for differential privacy," *Proc. VLDB Endow.*, vol. 10, no. 6, pp. 637–648, 2017, doi: 10.14778/3055330.3055331 [abstrak].
- [46] G. Smith, "On the foundations of quantitative information flow," in *Proc. FoSSaCS*, LNCS, 2009, doi: 10.1007/978-3-642-00596-1_21 [abstrak].
- [47] I. Wagner, "Evaluating the strength of genomic privacy metrics," *ACM Trans. Priv. Secur.*, vol. 20, no. 1, 2017, doi: 10.1145/3020003 [abstrak].
- [48] Y. Erlich and A. Narayanan, "Routes for breaching and protecting genetic privacy," *Nat. Rev. Genet.*, vol. 15, no. 6, pp. 409–421, 2014, doi: 10.1038/nrg3723 (arXiv:1310.3197) [abstrak].

### 3.1 Item yang gagal atau belum diverifikasi [PERLU VERIFIKASI]

Item berikut jangan dikutip sebelum dicek ke sumber primer.

- DOI Essex 2019 di IEEE Xplore terverifikasi: 10.1109/TIFS.2019.2903651.
- Paper "RLWE Dice untuk PPRL" yang dikutip Essex 2019; mungkin S. M. Randall et al., "Privacy preserving record linkage using homomorphic encryption," 2015.
- Iliashenko & Zucca, "Faster homomorphic comparison operations for BGV and BFV," PoPETs 2021: terverifikasi doi:10.2478/popets-2021-0046, pp. 246–264.
- Ghosh & Simkin, CRYPTO 2019 (threshold PSI, LNCS 11693, pp. 3–29, doi:10.1007/978-3-030-26951-7_1); Branco, Döttling, Pu, PKC 2021 (bab Springer 10.1007/978-3-030-75248-4_2, pp. 32–60; bukan _13 yang merupakan bab Badrinarayanan et al.).
- Rasi C. et al., PatientMatcher, Hum. Mutat. 43(6):708–716, 2022, doi:10.1002/humu.24358 (nama penulis pertama).
- Smedley & Robinson, Genome Med. 7:81, 2015, doi:10.1186/s13073-015-0199-2 (angka "97% top hit" hanya dari sumber sekunder).
- Legendre & Legendre, *Numerical Ecology* 3rd ed. (ISBN); Legendre & De Cáceres 2013 (DOI); Holliday et al. 2003 dan 2012 (DOI).
- Makalah IBS/SEEKIN (PMC5560808/PMC5636172/PMC6612710).
- Sequre (Genome Biology 2023): terverifikasi doi:10.1186/s13059-022-02841-5; Shechi (USENIX Security 2025): terverifikasi di laman USENIX. (Model kepercayaan MPC masih perlu dibaca dari teks penuh).
- Cramer–Damgård–Nielsen EUROCRYPT 2001; SPDZ CRYPTO 2012; Asharov et al. EUROCRYPT 2012; Boneh et al. CRYPTO 2018; Overdrive EUROCRYPT 2018; Gazelle, Delphi, Chameleon, ABY, Pegasus, Bumblebee, HELiKs, MHz2k.
- ePrint 2024/853 (penulis); arXiv:2503.11216 (penulis); pracetak Research Square rs-9566103; tesis TU Delft "Transieve" (literatur abu-abu).
- Microsoft US 10,296,709 (hanya potongan).
- EPISODE, ASIACCS 2019: penulis terverifikasi T. Schneider & O. Tkachenko, doi:10.1145/3321705.3329800; Cheng, Hou, Wang, ASIACCS 2018: terverifikasi doi:10.1145/3196494.3196535; "Towards secure computation of similar patient query on genomic data under multiple keys" (penulis/venue belum lengkap [PERLU VERIFIKASI]).
- Johnson & Shmatikov KDD 2013 (doi:10.1145/2487575.2487687); Humbert et al. CCS 2013 (doi:10.1145/2508859.2516707); Köpf & Basin CCS 2007 (doi:10.1145/1315245.1315282); Wan et al., BMC Med. Genomics 2017 (doi:10.1186/s12920-017-0282-1) [semua DOI terverifikasi di Crossref].
- Angka "250 kueri untuk N = 65 / ~5.000 untuk N = 1.000" (Shringarpure); pemisahan "QI-attack" (korelasi LD saja, 282 kueri pada penyembunyian MAF < 0,03) vs "GI-attack" (LD + Markov chain, 5 kueri pada penyembunyian MAF < 0,05) (von Thenen, terverifikasi audit §2(b)); heuristik "33 bit" (bukan dari Erlich & Narayanan); "Bu, Venkatesaramani et al. 2021" (tidak ditemukan); versi *Science Advances* Venkatesaramani (tidak ditemukan di Crossref; karya nyata terverifikasi adalah ACM TOPS 2023 [doi:10.1145/3603627] dan Genome Research 2023 [doi:10.1101/gr.277674.123]; jangan dikutip sebagai Science Advances).
- Detail model ancaman SecurED 2025; batas modulus HE standard untuk n = 8192 (sekitar 218 bit) dari sumber primer.
- Angka PSI Mouchet 2021 (8,6× vs 1029×).

---

## 4. Usulan perubahan (BELUM diterapkan; menunggu persetujuan @avip)

**U1. CLAUDE.md §3A / §2 — plaintext modulus t default.** Ganti "default t = 1032193" dengan rumusan berikut: *"t = 1032193 hanya untuk prototipe single-key C1. Untuk J1 (Enc2Share → perbandingan prime-field MP-SPDZ), t harus berupa prime NTT-friendly (t ≡ 1 mod 2n = 16384) berukuran sekitar 60 bit, karena perbandingan statistik butuh modulus ≥ bitlen(Z_i) + s (s = 40), yaitu sekitar 52 bit atau lebih untuk |Z_i| ≤ (a+b)·w_max. MP-SPDZ dijalankan dengan protokol prime-field (`semi`/`mascot`/`hemi`) dan `-P t`."* Alternatifnya adalah perbandingan dekomposisi bit eksak mod t, atau konversi share ke Z_{2^k}. Aturan ini harus diverifikasi ke `Compiler/comparison.py` atau §5 paper edaBits. Di C1, laporkan biaya untuk kedua nilai t agar hasil C1 bisa dipakai ulang di J1.

**U2. CLAUDE.md §3D / MASTER §5C Step 5 — konvensi σ_flood dan penamaan.**

- Nyatakan bahwa "σ_flood ≥ 2^40·σ_RLWE" adalah rasio **simpangan baku** (jarak statistik sekitar 2^−40). Mouchet 2021 memakai rasio **varians** σ²_smg = 2^λ·σ²_ct dengan λ = 128, setara rasio simpangan baku 2^64.
- Pilih satu konvensi, sertakan faktor agregasi N = 3 (‖e_CKS‖ ≤ B_smg·N), dan anggarkan sekitar 40–64 bit + log2(N·√n) di log q dalam tabel parameter.
- Ganti nama "Public Collective Key Switching / PCKS" untuk Step 5 menjadi **"Enc2Share (Mouchet et al. 2021 §4.7)"**, karena PCKS adalah *key switching* ke kunci publik, operasi yang berbeda. Cantumkan bahwa P_1 tidak membuka share dekripsinya.

**U3. CLAUDE.md §3D (model ancaman) — IND-CPA-D.** Tambahkan: *"Threshold BFV/BGV rentan IND-CPA-D bila kebenaran dekripsi longgar (Cheon et al. ePrint 2024/127; Checri et al. CRYPTO 2024; Choe, Kang, Stehlé ePrint 2026/2546). J1 wajib memakai NOISE_FLOODING_MULTIPARTY (bukan FIXED_NOISE), membuktikan probabilitas gagal dekripsi ≤ 2^−λ dari batas noise, dan memeriksa kebenaran bentuk / batas noise ciphertext klien."* Sebagian G6 berpindah ke J1.

**U4. SLR §4 / CLAUDE.md §2 — rumusan ulang G3.** Dari "absence of fair FHE vs MPC benchmarks" menjadi: *"Belum ada benchmark head-to-head MHE/hybrid vs MPC murni untuk pencarian kemiripan genomik pada 1000G dengan profil LAN/WAN terkalibrasi. Benchmark MHE vs MP-SPDZ untuk sirkuit generik sudah ada (Mouchet et al. 2021)."*

**U5. CLAUDE.md §4 butir 4 / SLR baris 3 — koreksi Namazi 2025.** Ganti "decentralized, independent keys per hospital, no single key" dengan: *"multi-key RLWE dengan Key Authority (KA) dan institusi tersertifikasi tepercaya (CI); penanya menggabungkan share dekripsi dan mengetahui hasil plaintext; inferensi kueri berulang di luar cakupan."* Angka lama di SLR ("~3,5 menit untuk 5 RS, ~180 MB") tidak ada di teks paper dan telah dihapus di SLR; ganti dengan parameter nyata teks penuh (ring $2^{14}$, $t = 2^{16}$, depth 2, ~13 s/perkalian, ~17–53 s pada ukuran 8000).

**U6. CLAUDE.md §3D / MASTER §5C Step 7 — Teorema 1.** Tambahkan paragraf keterbatasan:

- (a) Teorema 1 adalah *counting bound*; dengan penyerang adaptif, faktor H_2(α) gugur dan batasnya menjadi ≤ B.
- (b) h̄_LD belum diukur.
- (c) Dari sisi min-entropy (Smith 2009), B = 20 bit sudah cukup untuk mengidentifikasi satu rekam di antara N = 2.504 (≈ 11,3 bit).
- (d) Serangan oracle keanggotaan satu kueri di Mode A (q = x_target) dan serangan satu lokus di Mode B (q = e_j, τ ≤ 1/|x_i|). Keduanya analisis kami dan harus disimulasikan.
- (e) Kerabat.

Usulan mitigasinya: floor **w_min** pada |q| bersama **τ_min > 1/w_min**, *blacklist* lokus, kohort minimum, **DP-SVT di dalam MP-SPDZ** (noise + pencacah c sebagai *secret-share*; ikuti varian SVT yang benar, Lyu 2017), dan paket 5 metrik kebocoran (min-entropy, *membership advantage*, posterior per lokus ClinVar, F1 rekonstruksi LD, rasio Shannon sebagai sekunder). Jadikan "Residual Unrevealed Entropy" metrik sekunder, bukan jaminan formal utama. Kutip Raisaro 2017 sebagai preseden budget per genom dan von Thenen 2019 yang menyatakan budget tidak cukup terhadap penyerang LD.

**U7. MASTER §2.3, MASTER §5A, MODUL, README — klaim "inflasi 0-0".** Ganti "0-0 normal matches dominate ~99% of slots" dengan: *"Untuk vektor biner, Euclidean kuadrat = Hamming = |q| + |x_i| − 2⟨q, x_i⟩. Cacatnya adalah **bias ukuran**: rekam ber-|x_i| kecil tampak dekat meski irisannya 0. Kecocokan 0-0 hanya memampatkan SMC = 1 − d_H/L mendekati 1."* Sertakan contoh L = 8192, |q| = 59 di A.2 dengan label analisis kami.

**U8. MASTER §1 "Claimed Novelty".**

- Kalimat "We do not claim … algebraic cross-multiplication itself" diganti menjadi kutipan eksplisit: *"uji ambang linear untuk koefisien kemiripan himpunan mengikuti Essex (IEEE TIFS 2019) dan bentuk Tversky di BFV/BGV (US 11,750,364 B2)"*.
- Tambahkan Salem 2019 (bit + SVT) dan Raisaro 2017 (budget per genom).
- Butir 1 diubah menjadi "instansiasi jembatan MHE→Enc2Share→MPC (Mouchet et al. 2021) untuk Jaccard varian langka, di mana tidak ada pihak, termasuk penanya, yang melihat skor".
- Butir 3 ditambah: "Teorema 1 sebagai pelengkap DP-SVT, dievaluasi multi-metrik".
- Butir C1: kontribusi empiris (ROC metrik + τ terkalibrasi), dan pernyataan jujur bahwa prototipe single-key mendekripsi Z_i di pemegang kunci.

**U9. CLAUDE.md §4 — tambah sitasi terverifikasi.**

- Salem 2019 [penuh].
- Mouchet 2021 [penuh §4.7].
- Asharov 2018 (DOI 10.1515/popets-2018-0034, terverifikasi di PDF).
- Raisaro 2017.
- von Thenen 2019.
- Cheon et al. 2024 dan Checri et al. 2024.
- Prokopenko 2016.
- Essex 2019, setelah DOI dicek di IEEE Xplore.

Koreksi SF-Relate di SLR: penulis Hong, Froelicher, Magner, Popic, Berger, Cho; Genome Res. 34(9):1312; 97% kerabat derajat ≤ 3 pada 200 ribu individu dalam sekitar 15 jam. Ini menggantikan klaim ">99% recall derajat-2; <1 jam untuk 10^5" dan "34, 1–13".

**U10. CLAUDE.md §3C — rotasi 8192 slot.** Tambahkan catatan: *"Jalur 12 rotasi kolom + 1 row-swap dalam satu ciphertext n = 8192 belum terukur; TenSEAL menolak ('step count too large'). Ukur di OpenFHE/SEAL sebelum dilaporkan."*

**U11. CLAUDE.md §2 lingkup C1.** Tambahkan bahwa C1 = prototipe kebenaran, akurasi, dan biaya. Pemegang kunci single-key mengetahui Z_i, sehingga C1 tidak boleh mengklaim keunggulan privasi atas Essex 2019 atau Salem 2019.

---

## 5. Hal yang belum terjawab

1. **Ancaman terbesar bagi C1 yang belum dilacak:** paper "RLWE Dice untuk PPRL" yang dikutip Essex 2019. Daftar pustaka Essex harus dibuka. Juga belum dibaca: isi penuh paten Brainlab (apakah tanda dihitung homomorfik dan apakah ada parameter) dan apakah AMPPERE/BEDCrypt menerapkan ambang secara homomorfik.
2. **Angka biaya AHE yang dapat dikutip** (Paillier/DGK/OU 2048/3072 bit). Harus diukur sendiri, atau dicari paper benchmarknya. Latensi EvalRotate BFV n = 8192 di OpenFHE juga belum diukur.
3. **Aturan pasti ukuran field MP-SPDZ untuk LTZ berbasis edaBits** (apakah k + s wajib), dan apakah `EncToShare` Lattigo mengeluarkan share domain slot atau koefisien.
4. **Parameterisasi statistik OpenFHE NOISE_FLOODING_MULTIPARTY untuk BFV**, `SECURITY.md` Lattigo, dan apakah ada analisis CPA-D khusus untuk E2S/PCKS gaya MHE.
5. **Model kepercayaan Sequre/Shechi** (helper CP0?), dan apakah SF-Relate menghitung ambang di MPC dan hanya merilis derajat/bit.
6. **Apakah DP-SVT di dalam MPC/FHE untuk kueri genomik/medis sudah ada** (Böhler & Kerschbaum CCS 2021 dan lainnya), serta pencarian "committee threshold key + 1 bit" di literatur PSI/threshold-PSI generik.
7. **Teks penuh yang belum dibaca:** Jagadeesh 2017, SecurED 2025 (detail ancaman), Namazi (PMC terblokir), Raisaro 2017 (ukuran budget; PDF gagal HTTP 405), Shringarpure 2015 (jumlah kueri), Ayoz 2021, Venkatesaramani 2023, Cho 2020, dan Tabel 1 Pratapa & Essex (14 karya; ScienceDirect 403).
8. **Karya SPQ yang belum dicek** untuk desain komite + bit: SQUiD, Gong TDSC 2025, CASPER TCC 2023, Shimizu 2016, Sotiraki (PBWT), Ishimaki 2016/2017, entri iDASH 2015/2016, dan Cheng 2023.
9. **h̄_LD terukur dan definisi MAF final** pada Chr22 asli. Bergantung pada WP1 (VCF belum diunduh).
10. **Gap tanpa bukti di sesi ini:** teks APPI/GA4GH, normalisasi VCF, keadilan antar-leluhur pada definisi varian langka, FHE terverifikasi, status pasca-kuantum *preprocessing* MP-SPDZ, dan batas bawah *group testing* untuk rekonstruksi genom dari kueri ambang.
11. **Penggabungan dengan sapuan SLR Antigravity** (laporannya belum ada) dan **review independen oleh Codex** sesuai aturan orkestrasi (tidak ada agen yang mereview kerjanya sendiri).
