# Paper review — Shimizu et al. 2015, "Privacy-preserving search for chemical compound databases" (v2, 2026-12-01)

**Brief:** `research_management/task_specs/PREV1_paper_reviews_Shimizu_PRISM.md` · **Status:** lengkap (Bagian 0–8), revisi setelah review independen REV20.

**Perubahan v1 → v2** (review `internal_review/reviews/review_PREV1_paper_reviews_v1_2026-12-01.md`, Bagian II; v1 di `_archive/literature/notes/`):
- **S-M1:** angka Fig. 3 dikoreksi dari hitung ulang Eq. (S1) sendiri (Bagian 4); pernyataan "titik θ = 0,7 pada x = 1 dan 10^6 tidak tampak" dihapus (titiknya ada, menempel di tepi sumbu).
- **S-M2:** Ringkasan, §7B, dan §7D Q1–Q3 diselaraskan dengan proposal v7 §3a/§3b/§3d/§3e: *prior art* lain (EdalatNejad 2023, SQUiD 2024, Kim & Lauter 2015, Mouchet 2021), gerbang G-z,
  kebocoran |q| dan sebagian besar q ke RS di C1 (REV16-M2), cloud + asumsi non-kolusi, batas τ_min (hanya memblokir c ≤ 1), dan *trade-off* dua arah WP4b.
- **S-m1:** syarat Alg. S1 dipersempit ke b − a = 1; kasus O habis, θ = 1, β = 0; penukaran indeks di **kedua** kasus bukti Teorema S1.
- **S-m2:** ditambah kasus tepi 0/0 (Guard 1), tabel dekripsi nilai ≥ 0 (AF1 §3), kaitan AF1 §2 dengan ρZ_i + s yang dicabut (REV16-K1), prior w_i^L di Eq. (5), dan [sic] untuk Pr(Y = p).
- **S-m3:** asal tiap baris metadata dipisah (Crossref vs PMC vs teks paper), tanggal daring Crossref, lisensi CC BY 4.0 dari PMC; label [FAKTA] di §6.
**Sumber yang dibaca:**
- Teks penuh PMC4704467 (BioC JSON + HTML PMC dengan MathML; lisensi CC BY) dan metadata Crossref.
- *Additional File 1* (`1471-2105-16-S18-S6-S1.pdf`, 10 hlm., dari paket suplemen Europe PMC): §1 NIZK, §2 *sign-preserving randomization*,
  §3 Tabel S1, §4 Teorema S1 + Alg. S1, §5 penurunan batas Fig. 3, §6 distribusi w.
- Gambar Fig. 3 dan Fig. 4 (JPEG dari paket yang sama).

Halaman BMC dan PDF artikel di PMC menolak unduhan otomatis (halaman *challenge*). Karena itu **lokasi teks utama ditulis per bagian/algoritma/tabel/gambar,
bukan per halaman**. Lokasi di *Additional File 1* ditulis per halaman ("AF1 hlm. n").

Konvensi: **[FAKTA]** = isi paper (dengan lokasi); **[ANALISIS]** = turunan atau penilaian saya.

---

## 0. Ringkasan 1 halaman (untuk rapat dengan Sensei)

**Masalah.** Pemilik kueri (senyawa kimia rahasia) ingin mencari senyawa serupa di basis data milik pihak lain tanpa memperlihatkan kueri;
pemilik basis data hanya mau mengeluarkan hasil pencarian, bukan isi basis data. Dua pihak: *user* dan *server* (Introduction; Model 1).

**Ide inti [FAKTA].**
- Ambang Tversky diubah menjadi bilangan bulat tanpa pembagian: TĪ = λ1|p∩q| − λ2|p| − λ3|q|, dan TI(p,q) ≥ θ ⟺ TĪ ≥ 0;
  λ1, λ2, λ3 dibuat bulat dengan pembagi GCD g (Method, Definition 1; Alg. 1 langkah 5a). Jaccard = Tversky dengan α = β = 1.
- Hanya HE aditif (*lifted* ElGamal kurva eliptik `secp192k1`); *user* memegang kunci, mengenkripsi kueri bit per bit Enc(q_k),
  dan melampirkan NIZK (Sakai et al.) bahwa tiap q_k ∈ {0,1} untuk menahan *illegal query attack* (Alg. 1 langkah 2–4).
- *Server* menghitung sendiri Enc(−|q|) dari Enc(q_k) (agar tidak perlu NIZK tambahan) dan Enc(|p∩q|) = ⊕ Enc(q_k) atas k dengan p_k = 1 (Alg. 1 langkah 5b–5c).
- Agar *user* hanya tahu tanda TĪ (bukan nilainya), *server* menyisipkan n nilai *dummy* acak terenkripsi, mengacak urutannya, dan mengirim s_d = jumlah *dummy* ≥ 0;
  *user* menghitung s_c nilai ≥ 0, hasil = s_c − s_d = jumlah senyawa serupa (Alg. 1 langkah 6–9). Dekomposisi bit (>30 ronde) sengaja ditolak.

**Hasil utama [FAKTA].**
- ChEMBL Full (1.292.344 *fingerprint* MACCS 166 bit), Jaccard θ = 0,8, 10.000 *dummy*: CPU *server* 167,19 s, *client* 172,37 s;
  komunikasi *server→client* 265,33 MB, *client→server* 0,03 MB (Tabel 2). Satu core Xeon 2,9 GHz, kedua pihak di mesin yang sama (tanpa latensi jaringan).
- Terhadap GP-MPC (Fairplay): 36.900× lebih cepat dan 12.000× lebih hemat komunikasi (Abstract); GP-MPC tidak selesai dalam 24 jam pada ChEMBL Full (Tabel 2).
- Keamanan: skor mentah membuka p dalam ℓ + 1 kueri; dengan ambang saja, "tidak ada serangan deterministik", tetapi ada algoritma linear yang membuka p
  dalam ≤ 2ℓ kueri **setelah** satu kueri *hit* (Security analyses; detail di Add. File 1 §4). Fig. 3: batas atas peluang mendapat ≥ 1 kueri *hit*
  dari x = 1…10^6 kueri untuk θ ∈ {0,7; 0,8; 0,9; 1,0} dinilai "cukup kecil" (hitung ulang saya untuk x = 10^6: ≈ 1,2·10⁻¹² sampai ≈ 6·10⁻³²; Bagian 4).

**3 kelebihan.**
1. [FAKTA] Formulasi ambang Tversky/Jaccard bulat tanpa pembagian sudah lengkap (dengan reduksi GCD) sejak 2015, empat tahun sebelum Essex 2019.
2. [FAKTA] Praktis: dua kali kirim data, HE aditif saja, skala 1,29 juta rekam dalam ±3 menit per pihak (Tabel 2).
3. [FAKTA] Membahas dua serangan yang juga relevan bagi kita (*regression attack* dan *illegal query attack*) dan memberi pertahanan konkret
   (keluaran ambang, NIZK kebineran, hitung ulang |q| oleh *server*).

**3 kelemahan [ANALISIS].**
1. *Dummy padding* bukan jaminan kriptografis: Theorem 1 bersyarat pada asumsi bahwa *user* tidak bisa membedakan *dummy* dari nilai asli, dan asumsi itu
   hanya diuji dengan simulasi "beberapa upaya alami" (Tabel 1, Fig. 4). *User* tetap mendekripsi nilai TĪ asli di antara *dummy*; keamanannya bergantung
   pada distribusi *dummy* yang dirahasiakan (penulis sendiri menyebut pembangkitan *dummy* sebagai pekerjaan lanjut).
2. Analisis kueri *hit* (Fig. 3) hanya untuk θ ≥ 0,7 dan *fingerprint* padat ℓ = 166 dengan prior dari ChEMBL. Pada ambang kecil dan vektor sangat jarang
   (rezim kita), kueri *hit* bisa jauh lebih mudah didapat; ini tidak dianalisis. Fig. 3 juga memakai model i.i.d. Bernoulli(0,28) dengan penyerang
   yang menebak acak (AF1 §5). Alg. S1 apa adanya hanya selalu benar bila b − a = 1 (Bagian 4).
3. Dua pihak saja, basis data plaintext di *server*, satu *user* pemegang kunci; tanpa *cloud*, tanpa multi-institusi, tanpa model kolusi.
   Kurva 192-bit setara ±96-bit keamanan (inferensi saya; paper hanya menulis "more secure than 1024-bit RSA"). Pembanding GP-MPC (Fairplay, tanpa Free-XOR/GRR) sudah tua dan diukur tanpa jaringan.

**Hubungannya dengan riset kita.**
Shimizu 2015 adalah *prior art* langsung untuk empat komponen C1: (i) offset Z_i — dengan α = β = 1, θ = a/b (a, b koprima) rumus mereka memberi
g = 1, λ1 = a + b, λ2 = λ3 = a, sehingga TĪ **identik** dengan Z_i = (a+b)⟨q,x_i⟩ − a(|q| + |x_i|) [ANALISIS; cocok dengan contoh paper θ = 0,8 → λ1 = 9, λ2 = λ3 = 4];
(ii) rilis ambang/1 bit sebagai pertahanan *regression attack*; (iii) *server* menghitung ulang |q|; (iv) validasi kebineran kueri.
Jadi keempatnya **tidak boleh** kita klaim baru dan Shimizu wajib dikutip.
Komponen lain juga sudah terbit (proposal v7 §3e tabel A): cek biner acak tanpa ZK dan hitung ulang |q| di BFV (EdalatNejad et al. 2023, Alg. 4–5),
kedua sisi terenkripsi HE lattice di *cloud* (SQUiD 2024 Fig. 4D; Kim & Lauter 2015), dan Enc2Share (Mouchet et al. 2021 §4.7).
Yang tersisa hanya kandidat sempit yang belum terbukti baru: rezim varian langka REAL 1000G dengan τ kecil (di mana kueri *hit* Shimizu mungkin mudah didapat; belum diukur, WP4a),
temuan implementasi BFV SIMD, dan evaluasi dengan kualifikasi. Posisi kebaruan C1 masih menunggu gerbang **G-z** (opsi 1/2/3, proposal v7 §3e).
Catatan keterbatasan: di C1 single-key, RS pemegang kunci belajar c_i, |q|, dan sebagian besar q (v7 §3a, REV16-M2); baru di J1 Z_i tidak dilihat siapa pun (Enc2Share + MPC).

---

## 1. Metadata

Asal tiap butir ditulis di labelnya (semua dicek 2026-12-01).
- **Judul [FAKTA, Crossref]:** Privacy-preserving search for chemical compound databases
- **Penulis (11) [FAKTA, Crossref]:** Kana Shimizu, Koji Nuida, Hiromi Arai, Shigeo Mitsunari, Nuttapong Attrapadung, Michiaki Hamada, Koji Tsuda,
  Takatsugu Hirokawa, Jun Sakuma, Goichiro Hanaoka, Kiyoshi Asai.
- **Venue [FAKTA, Crossref]:** *BMC Bioinformatics* 16 (issue S18), artikel S6; penerbit Springer Science and Business Media LLC;
  terbit daring **9 Desember 2015** (`published-online`), cetak Desember 2015.
- **Suplemen [FAKTA, teks paper, Declarations]:** *Joint 26th Genome Informatics Workshop and 14th International Conference on Bioinformatics* (GIW/InCoB 2015).
- **DOI [FAKTA, Crossref]:** `10.1186/1471-2105-16-S18-S6`.
- **PMID 26678650 · PMCID PMC4704467 [FAKTA, PMC ID Converter].**
- **Lisensi [FAKTA, PMC JATS XML `<permissions>`]:** CC BY 4.0 (© 2015 Shimizu et al.). Field `license` di JSON Crossref kosong.
- **Kode/data [FAKTA, teks paper]:** implementasi memakai pustaka C++ *lifted* ElGamal kurva eliptik yang juga memuat NIZK Sakai (Implementation; rujukan
  "C++ Library implementing elliptic curve ElGamal crypto system", URL di daftar pustaka: `github.com/aistcrypt/Lifted-ElGamal`, belum dibuka).
  Kode protokol SSCC dan pembanding Fairplay: tidak ditemukan. Data: ChEMBL (publik; "latest version" saat itu, nomor rilis tidak disebut).

---

## 2. Masalah, motivasi, dan model ancaman

**Masalah & motivasi [FAKTA, Introduction].**
- Pencarian senyawa serupa adalah langkah utama *in-silico drug screening*. Hasil eksperimen yang tidak dipublikasikan (termasuk hasil negatif) dan basis data
  industri bernilai, tetapi pemiliknya tidak mau membuka data penuh. Pemilik kueri juga tidak mau mengirim kueri, sehingga biasanya mengunduh seluruh basis data.
- Dua jenis privasi: *user privacy* (= *input privacy*, kueri tidak bocor ke server) dan *database privacy* (= *output privacy*, isi basis data tidak bocor
  kecuali hasil pencarian). PIR hanya melindungi kueri; protokol evaluasi kemiripan lama mengeluarkan skor, yang menjadi petunjuk isi basis data.
- Pendekatan dengan pihak ketiga tepercaya atau *proxy* tepercaya ditolak karena hanya aman bila pihak itu tidak berkolusi.
- Contoh pemakaian: inspeksi pra-pembelian pustaka senyawa, penyaringan senyawa berpaten, cek hasil negatif (Our Achievements, butir 1–3).

**Model ancaman [FAKTA].**
- **Pihak:** satu *user* (pemegang kueri dan kunci rahasia) dan satu *server* (pemegang basis data plaintext). Tidak ada *cloud*, tidak ada pihak ketiga (Alg. 1 langkah 1).
- **Fungsi ideal (Model 1):** *user* hanya tahu **jumlah** senyawa serupa; *server* tidak tahu apa pun tentang kueri (Our Achievements).
- **Model keamanan:** *semi-honest* dan *malicious* untuk komputasi dua pihak (Security analyses, pembuka). Keduanya dianalisis untuk *user privacy* dan *database privacy*.
- **Serangan yang dibahas:**
  - *Regression attack*: kueri berulang mempersempit ruang kandidat. Bila server mengembalikan jarak eksak, rekam terbuka dengan kira-kira sebanyak dimensinya,
    mis. 166 kueri untuk MACCS 166 bit (Introduction; Fig. 1).
  - *Illegal query attack*: kueri tak sah (mis. q_i ≫ 1) memicu keluaran yang membuka bit p_i (Introduction; "Database privacy in malicious model").
- **Yang dilindungi:** kueri q (dari server); isi p selain hasil (dari *user*).
- **Yang bocor (menurut desain) [FAKTA + ANALISIS]:**
  - Ke *user*: jumlah cocok s_c − s_d. Selain itu, karena *user* mendekripsi semua nilai, ia melihat **multiset nilai TĪ asli** yang hanya dicampur *dummy*
    (Alg. 1 langkah 8). Penulis menyebut ini dan mengujinya dengan simulasi (Tabel 1, Fig. 4). [ANALISIS] Jumlah rekam M juga terlihat dari |T| − n
    (n diketahui dari protokol? tidak disebut eksplisit → tidak ditemukan).
  - Ke *server*: tidak ada selain validitas kueri (NIZK) — dengan asumsi keamanan semantik (User privacy).
  - Tidak dibahas: kolusi, banyak *user* (sybil), kebocoran pola kueri lintas sesi, atau server yang curang terhadap *user* (mis. hasil palsu) → tidak ditemukan.

## 3. Metode

**Primitif [FAKTA].**
- HE aditif yang aman semantik; contoh Paillier atau *lifted* ElGamal; plaintext dianggap di rentang bilangan bulat [−N1, N2]
  (Cryptographic background). Implementasi: *lifted* ElGamal kurva eliptik `secp192k1` (Implementation).
- NIZK bahwa plaintext ∈ {0,1} dari Sakai et al. (IEICE Trans. 96-A(6), 2013; dirujuk AF1 §1, hlm. 1–2): bukti OR dua cabang ala Fiat–Shamir, berisi
  (s0, t0, s1, t1); verifikasi t0 + t1 = H(C1, C2, X1, X2, Y1, Y2). AF1 §1 hanya memberi **intuisi** *soundness* dan *zero-knowledge*, bukan bukti formal.

**Rumus inti [FAKTA, Method].**
- Tversky index: TI_{α,β}(p,q) = |p∩q| / (|p∩q| + α|p∖q| + β|q∖p|). Jaccard = TI_{1,1}; Dice = TI_{1/2,1/2}.
- Ambang θ ∈ (0,1]: skor θ⁻¹|p∩q| − (|p∩q| + α|p∖q| + β|q∖p|) ≥ 0 ⟺ TI ≥ θ (persamaan (1) di bagian *Basic idea*).
- Dengan |p∖q| = |p| − |p∩q|: skor sebanding dengan λ1|p∩q| − λ2|p| − λ3|q|, λ1 = c(θ⁻¹ − 1 + α + β), λ2 = cα, λ3 = cβ, c > 0.
- **Definition 1 (threshold Tversky index):** α = μa/γ, β = μb/γ, θ = θn/θd (semua bilangan bulat tak negatif),
  TĪ_{α,β,θ} := λ1|p∩q| − λ2|p| − λ3|q|, dengan λ1 = γθn g⁻¹(θ⁻¹ − 1 + α + β), λ2 = γθn g⁻¹ α, λ3 = γθn g⁻¹ β, dan
  g = gcd(γ(θd − θn) + θn(μa + μb), θn μa, θn μb). Maka TI ≥ θ ⟺ TĪ ≥ 0.
- **[ANALISIS] Pemetaan ke notasi kita:** α = β = 1 (γ = μa = μb = 1), θ = a/b dengan gcd(a,b) = 1 →
  g = gcd(b + a, a, a) = gcd(a, b) = 1, λ1 = a + b, λ2 = λ3 = a. Jadi TĪ(x_i, q) = (a+b)⟨q,x_i⟩ − a(|q| + |x_i|) = Z_i **persis**.
  Cek silang: θ = 0,8 → (a,b) = (4,5) → λ1 = 9, λ2 = λ3 = 4, sama dengan contoh paper (Parameter settings);
  rentang TĪ untuk ℓ = 166 adalah [−664, 166] = [−aℓ, (b−a)ℓ] (Parameter settings; AF1 Tabel S1 hlm. 3), sama dengan batas Z_min = −aL di CLAUDE.md §3A.

**Protokol SSCC, Algorithm 1 [FAKTA].** Masukan publik: ℓ, θ, α, β. Masukan privat: q (*user*), P = {p^(1), …, p^(M)} (*server*).
1. *User* membuat (pk, sk) dan mengirim pk.
2. *User* mengenkripsi q bit per bit: Enc(q_1), …, Enc(q_ℓ), plus bukti v_i per bit.
3. *User* mengirim vektor ciphertext dan bukti.
4. *Server* memverifikasi semua bukti; bila gagal, protokol berhenti.
5. Hitung TĪ terenkripsi:
   - (a) hitung g, λ1, λ2, λ3;
   - (b) Enc(−|q|) = (−1) ⊗ ⊕_i Enc(q_i) — **dihitung server**, bukan dikirim *user*, karena ciphertext tambahan dari *user* akan butuh NIZK lain
     ("Database security enhancement technique against illegal query attack");
   - (c) untuk tiap j: enkripsi −|p^(j)|, akumulasi c = ⊕_{k: p_k^(j) = 1} Enc(q_k) = Enc(|p^(j) ∩ q|), lalu t_j = λ1 ⊗ c ⊕ λ2 ⊗ Enc(−|p^(j)|) ⊕ λ3 ⊗ Enc(−|q|).
6. *Dummy*: bangkitkan φ1, …, φn, hitung s_d = #{φ_i ≥ 0}, enkripsi, lalu acak T = {t_1, …, t_M, Enc(φ_1), …, Enc(φ_n)}.
7. Kirim T dan s_d ke *user*.
8. *User* mendekripsi semua elemen T dan menghitung s_c = #{nilai ≥ 0}.
9. Hasil = s_c − s_d.

Catatan [FAKTA]: data hanya dikirim dua kali (Basic idea; Results). Dekomposisi bit untuk mengeluarkan bit tanda saja ditolak karena butuh >30 ronde
(Database security enhancement techniques against regression attack). Varian *sign-preserving randomization* r1·TĪ + r2 (0 ≤ r2 < r1) dijelaskan di AF1 §2 (hlm. 2)
tetapi **tidak diimplementasikan** karena batas rentang plaintext *lifted* ElGamal (Implementation) dan tidak dievaluasi kuantitatif (AF1 §2).

**Parameter [FAKTA].** Rentang TĪ harus kecil karena dekripsi *lifted* ElGamal = logaritma diskret (Parameter settings). AF1 Tabel S1 (hlm. 3) mendaftar
rentang untuk ℓ ∈ {166, 960}, (α,β) ∈ {(1,1), (0.5,0.5), (1,0)}, θ ∈ {0.7, 0.8, 0.9, 1.0}; mis. ℓ = 166, Jaccard, θ = 0.7 → (498, −1162).
(Judul kolom tabel tidak tercetak di PDF; urutan kolom saya baca sebagai ℓ, α, β, θ, (maks, min), jumlah nilai ≥ 0.)
AF1 §3 (hlm. 2) menjelaskan kolom terakhir: "it is sufficient to check whether or not the TĪ is positive value. Therefore, the range which is necessary to be verified is smaller"
— *user* jujur cukup mencari logaritma diskret di [0, maks] (mis. 167 dari 831 nilai pada θ = 0,8).
[ANALISIS] Ini optimasi untuk *user* jujur, bukan pembatas: *user* yang penasaran bisa membangun tabel penuh [−664, 166] dengan biaya kecil dan membaca semua nilai negatif TĪ.

## 4. Analisis keamanan

**User privacy [FAKTA, "User privacy"].** Satu paragraf: keamanan semantik skema enkripsi langsung berarti server tidak mendapat informasi tentang q,
baik *semi-honest* maupun *malicious*. Tidak ada definisi simulasi formal → tidak ditemukan. [ANALISIS] Argumen ini memadai untuk *semi-honest*;
untuk *malicious server* juga masuk akal karena server hanya menerima ciphertext dan bukti NIZK yang *zero-knowledge*.

**Thresholding vs skor penuh [FAKTA, "Thresholding largely improves database privacy"].**
- Bila server mengembalikan TĪ penuh: kueri 0 lalu e_i membuka p_i dari TĪ(p, e_i) − TĪ(p, 0); seluruh p terbuka dalam ℓ + 1 kueri.
- Dari tanda saja: "there is no deterministic attack", tetapi ada algoritma linear yang membuka p dalam ≤ 2ℓ kueri **setelah** kueri *hit* q̃ (TĪ(p, q̃) > 0).
- Ukuran keamanan: peluang mendapat ≥ 1 kueri *hit* dalam x kueri, persamaan (2): Σ_p Pr(X = p)·(1 − (1 − f_p)^x), dengan
  f_p = Σ_q Pr(Y = **p**) [sic; seharusnya Pr(Y = q)]·Pr(TĪ(p,Y) > 0 | Y = q). Teks utama memang tertulis Pr(Y = p); saya membacanya sebagai salah ketik.
- AF1 §5 (hlm. 4): syarat diganti dengan ((1−θ)/θ)·|p| > HD(p, q) (batas atas f̂_p ≥ f_p), aproksimasi (1 − f)^x ≈ 1 − x·f,
  dan **p maupun q dibangkitkan i.i.d. Bernoulli(w = 0,28)** (rata-rata frekuensi bit MACCS di ChEMBL). Penulis sendiri menyebut model ini "rather rough approximation".
- **Fig. 3 — dihitung ulang dari Eq. (S1) [ANALISIS, hitung ulang saya, bukan bacaan grafik].**
  Rumus AF1 hlm. 4, ℓ = 166, w = 0,28, presisi 60 digit (mpmath); f̂_p dijumlah sampai j = ⌊((1−θ)/θ)|p|⌋ seperti di paper.
  Dengan aproksimasi linear paper (x·f̂_p) maupun bentuk eksak 1 − (1 − f̂_p)^x hasilnya sama sampai 4 digit, karena x·f̂_p ≪ 1:

  | θ | x = 1 | x = 10 | x = 10^5 | x = 10^6 |
  |---|---:|---:|---:|---:|
  | 0,7 | 1,18·10⁻¹⁸ | 1,18·10⁻¹⁷ | 1,18·10⁻¹³ | **1,18·10⁻¹²** |
  | 0,8 | 2,31·10⁻²⁶ | 2,31·10⁻²⁵ | 2,31·10⁻²¹ | **2,31·10⁻²⁰** |
  | 0,9 | 4,99·10⁻³³ | 4,99·10⁻³² | 4,99·10⁻²⁸ | **4,99·10⁻²⁷** |
  | 1,0 | 6,13·10⁻³⁸ | 6,13·10⁻³⁷ | 6,13·10⁻³³ | **6,13·10⁻³²** |

  - Angka ini sama dengan hitungan reviewer REV20. Grafik Fig. 3 cocok: setelah saya perbesar, titik θ = 0,7 di x = 1 (≈ 10⁻¹⁸) dan x = 10^6 (≈ 10⁻¹²)
    ada, menempel di garis sumbu kiri dan kanan. Bacaan v1 (±10⁻²⁸ untuk θ = 0,9 dan "titik tidak tampak") salah.
  - Batas atas tumbuh tepat linear dalam x (satu dekade per dekade x), sesuai aproksimasi (1 − f)^x ≈ 1 − x·f.
  - Catatan kecil: batas jumlah ⌊·⌋ ikut menghitung kasus sama-dengan ((1−θ)/θ)|p| = HD, jadi efektif "≥", walau syarat yang ditulis "> 0".
    Bila kasus sama-dengan dibuang, nilai x = 1 menjadi 9,07·10⁻¹⁹ (θ = 0,7), 1,21·10⁻²⁶ (0,8), 3,37·10⁻³³ (0,9), dan 0 (θ = 1, karena TĪ ≤ 0 selalu). Orde besarannya tidak berubah kecuali θ = 1.

**Teorema S1 dan Algoritma S1 [FAKTA, AF1 §4 hlm. 2–5].**
- Teorema S1: bila TĪ(p, q̃) > 0 dan q adalah q̃ dengan bit ke-i dibalik, maka TĪ(p, q̃) ≥ TĪ(p, q) ⟺ q̃_i = p_i.
- Bukti: dua kasus (p_i = q̃_i = 1 → selisih λ1 − λ3 ≥ 0; p_i = q̃_i = 0 → selisih λ3 ≥ 0).
- Dari situ: balik bit kueri *hit* berturut-turut sampai TĪ turun di bawah nol ("detective query" q̂), lalu uji setiap bit dengan membalik satu bit dari q̂.
  Alg. S1 (AF1 hlm. 5): loop *while* TĪ > 0 membalik bit dari himpunan O; lalu untuk i = 1..ℓ, r_i = q̂_i bila TĪ(p, q̂ dengan bit i dibalik) < 0, selain itu r_i = Rev(q̂_i).
- **[ANALISIS] Catatan saya atas Teorema S1/Alg. S1:**
  1. Bukti hanya menulis arah "q̃_i = p_i ⇒ ≥"; arah sebaliknya (q̃_i ≠ p_i ⇒ <) tidak ditulis, walau mudah (selisihnya −λ3 atau −(λ1 − λ3)).
     Indeks tertukar di **kedua** kasus bukti (AF1 hlm. 3):
     kasus p_i = q̃_i = 1 tertulis "|p∩q̃| = |p∩q| − 1 and |q̃| = |q| − 1" (seharusnya |p∩q| = |p∩q̃| − 1 dan |q| = |q̃| − 1);
     kasus p_i = q̃_i = 0 tertulis "|q̃| = |q| + 1" (seharusnya |q| = |q̃| + 1). Selisih yang ditulis (λ1 − λ3 dan λ3) cocok dengan relasi yang benar, jadi kesimpulannya tetap benar.
     Untuk β = 0 (baris α = 1, β = 0 di Tabel S1), λ3 = 0, sehingga membalik bit dengan p_i = q̃_i = 0 tidak mengubah TĪ dan "jika dan hanya jika" tidak berlaku ketat.
     Untuk Jaccard (α = β = 1) ini tidak masalah.
  2. Teks (hlm. 3) mendefinisikan q̂ dengan TĪ(p, q̂) > 0, tetapi Alg. S1 menetapkan q̂ **setelah** loop berhenti, yaitu saat TĪ ≤ 0. Keduanya tidak sama.
  3. **Syarat kebenaran Alg. S1 apa adanya.** Untuk Jaccard, langkah naik/turun saat satu bit dibalik adalah λ1 − λ3 = b atau λ3 = a.
     Karena loop berhenti pada nilai pertama ≤ 0, TĪ(p, q̂) ∈ [−max(a,b) + 1, 0]. Bit yang cocok menurunkan nilai (tetap < 0, benar); bit yang tidak cocok
     menaikkan nilai sebesar a atau b dan harus mencapai ≥ 0. Itu dijamin untuk semua bit bila min(a,b) ≥ max(a,b) − 1, yaitu, untuk 0 < a < b, **b − a = 1**
     (mis. θ = 1/2, 2/3, 4/5). θ = 1 (a = b = 1) dikecualikan: di sana TĪ ≤ 0 selalu (Tabel S1: (0, −166)), jadi kueri *hit* "> 0" tidak pernah ada.
     v1 menulis "|b − a| ≤ 1"; itu terlalu longgar karena mencakup θ = 1 (koreksi S-m1 REV20, saya setuju).
     - Simulasi cepat saya (SYNTHETIC, skrip di scratchpad, **tidak** disimpan di `experiments/results/`; kueri *hit* awal q̃ = p): Alg. S1 harfiah benar 100% pada τ ∈ {1/2, 2/3, 4/5},
       tetapi salah pada sebagian rekam untuk τ ∈ {7/10, 1/5, 1/20}, paling parah pada τ kecil dengan vektor padat. Reviewer REV20 mendapat pola yang sama.
     - **Syarat kedua: loop harus melintasi 0 sebelum O habis.** Alg. S1 tidak menangani O = ∅. Dengan q̃ = p ini tidak pernah terjadi (membalik semua bit memberi
       TĪ(p, ¬p) = −aℓ < 0; di simulasi saya O tidak pernah habis). Tetapi dengan kueri *hit* lain bisa terjadi. Contoh aljabar saya: ℓ = 100, |p| = 40, τ = 1/20,
       q̃ = 3 bit dari supp(p): TĪ(p, q̃) = 21·3 − 40 − 3 = 20 > 0 (hit), dan setelah semua bit dibalik TĪ(p, ¬q̃) = 21·37 − 40 − 97 = 640 > 0, Hasilnya bergantung pada urutan (baris 12 Alg. S1, "i ∈ O", tidak menetapkannya):
       bila 37 bit p yang belum ada di q̃ dibalik dulu (masing-masing +20), lalu 60 bit di luar p (masing-masing −1), lalu 3 bit q̃ (masing-masing −20),
       nilainya 760 → 700 → 640 dan tidak pernah ≤ 0, jadi O habis. Bila 20 bit di luar p dibalik dulu, nilainya turun ke 0 dan loop berhenti normal. Saya setuju dengan temuan REV20; angka frekuensinya (291/500, 500/500) milik reviewer dan tidak saya ulang.
     - **Ini bukan bukti keamanan:** penyerang bisa memperbaiki algoritmanya (mis. memilih urutan balik bit, atau menguji di titik batas yang berbeda per bit).
       Artinya hanya: bila kita mengutip "≤ 2ℓ kueri" untuk τ kecil, kita harus menulis ulang serangannya sendiri, bukan mengutip Alg. S1 apa adanya.
  4. Oracle di Alg. S1 adalah "TĪ > 0" / "TĪ < 0", sedangkan protokol menghitung nilai **≥ 0**. Kasus TĪ = 0 tidak dibahas.

**Dummy padding [FAKTA, "Security analyses for padding dummies"].**
- Theorem 1 (teks utama): bila *user* tidak bisa membedakan, dalam waktu TIME, hasil dekripsi dari server asli vs server "fiktif" (yang mengganti TĪ dengan nilai acak
  bertanda sama), maka informasi yang bisa dihitung dalam waktu TIME dari keluaran asli setara dengan yang bisa dihitung dari **tanda TĪ saja** dalam waktu TIME′ ≈ TIME.
  Bukti berupa argumen reduksi informal (satu paragraf).
- [ANALISIS] Teorema ini memindahkan seluruh beban ke asumsinya (tak terbedakan), dan asumsi itu **tidak dibuktikan**: penulis hanya menguji "some natural attempts"
  lewat simulasi. Bukan bukti kriptografis; tidak ada parameter keamanan atau batas keuntungan penyerang.
- Uji satu kueri (Tabel 1): Jaccard θ = 0,8, k = 831 nilai mungkin, n = 831 × 10^0…10^4, 100.000 percobaan per sel. Contoh w_ChEMBL-177159:
  peluang tebak benar 0,03552 (n = 831) turun ke 0,00977 (n = 831 × 10^4), nilai ideal 0,00981.
  (Judul tabel di ekspor PMC menulis "n = 813"; isi tabel memakai 831.)
- Uji kueri berulang (Fig. 4; penyerang mengirim kueri sama L kali, L = 1…10^5; n ∈ {831×10, 831×50, 831×10²}; 10.000 percobaan; δ = deviasi distribusi *dummy*):
  dibaca dari grafik, untuk w_ChEMBL-177159, n = 8310, δ = 0 peluang berhasil naik ke ±0,6 pada L = 10^5 vs ideal ±0,01;
  dengan n = 83100 tetap ±0,02. Penulis menyimpulkan *dummy* membantu bila jumlahnya cukup dan distribusinya dirahasiakan, serta menyebut pembangkitan *dummy* efisien sebagai pekerjaan lanjut.
  (Label panel tengah tertulis n = 41550 di baris atas dan n = 41500 di baris lain.)
- [ANALISIS] Strategi penyerang di Fig. 4 memaksimalkan persamaan (5): Π_{j=1}^{L} a_i^(j)·w_i / Σ_h a_h^(j)·w_h (ekspor MathML menulis a_i^(j) di penyebut; saya baca sebagai a_h^(j)).
  Prior w_i ada **di dalam** perkalian, jadi efektif w_i^L, padahal posterior Bayes yang benar (nilai asli sama di semua L kueri, *dummy* independen) sebanding dengan w_i·Π_j a_i^(j).
  Pada L besar, penyerang simulasi terlalu condong ke modus prior, jadi ia suboptimal. Akibatnya, peluang berhasil di Fig. 4 adalah **batas bawah** keberhasilan penyerang optimal,
  dan kebocoran sebenarnya bisa lebih besar daripada yang digambar (temuan S-m2 REV20, saya setuju).
- [ANALISIS] Di eksperimen kinerja, n = 10.000 *dummy* untuk M = 1.292.344 rekam (Experimental setup). Analisis *dummy* di atas hanya untuk basis data **satu** rekam;
  dengan M ≫ n, *user* praktis melihat histogram TĪ seluruh basis data. Paper tidak membahas apa yang bocor dari histogram itu → tidak ditemukan.

**Malicious user [FAKTA, "Database privacy in malicious model"].** Satu-satunya perbedaan yang dibahas: q_i bukan bit. NIZK per bit menolak kueri seperti itu,
termasuk serangan "q_i sangat besar, sisanya nol". [ANALISIS] Tidak ada pembatasan |q| (w_min/w_max), τ_min, maupun anggaran kueri; NIZK tidak mencegah
kueri biner yang sah tetapi adversarial (probe e_j, *group testing*, Alg. S1).

**Kasus tepi 0/0 [ANALISIS].** Definition 1 dan Alg. 1 tidak melarang q = 0 atau p = 0 (NIZK hanya memeriksa q_i ∈ {0,1}); analisis keamanan malah memakai kueri q = 0
("Thresholding largely improves database privacy"). Bila p = q = 0, TI(0,0) = 0/0 tidak terdefinisi tetapi TĪ = 0 ≥ 0, sehingga terhitung cocok palsu.
Dengan q = 0 dan p ≠ 0, TĪ = −λ2|p| < 0 (aman). Ini sama dengan alasan Guard 1 kita (1 ≤ |q|, |x_i| ≥ 1; CLAUDE.md §3A) — pembeda kecil yang konkret.

## 5. Eksperimen

**[FAKTA, Implementation / Experimental setup / Results, Tabel 2]**
- **Data:** ChEMBL_1000 (1.000 *fingerprint* pertama ChEMBL) dan ChEMBL Full (1.292.344 *fingerprint*, "latest version" saat itu). *Fingerprint* MACCS 166 bit.
- **Parameter:** Jaccard, θ = 0,8; SSCC memakai 10.000 *dummy*; tanpa *sign-preserving randomization*.
- **Keamanan:** `secp192k1` (SECG), "more secure than 1024-bit RSA". Tingkat bit keamanan tidak disebut → tidak ditemukan. [ANALISIS] Kurva 192-bit ≈ 96-bit keamanan.
- **Mesin:** satu core Intel Xeon 2,9 GHz, 64 GB RAM; kedua pihak di mesin yang sama; tiap eksperimen diulang 5 kali, dirata-rata.
- **Pembanding:** GP-MPC dengan Fairplay; sirkuit menghitung tanda Tversky per rekam, diulang untuk semua rekam (linear dalam M).

**Angka utama (Tabel 2):**

| | ChEMBL_1000 | ChEMBL_Full |
|---|---|---|
| SSCC server, CPU (s) | 0,69 | 167,19 |
| SSCC client, CPU (s) | 1,53 | 172,37 |
| GP-MPC server, CPU (s) | 4.075,15 | — (tidak selesai dalam 24 jam) |
| GP-MPC client, CPU (s) | 4.366,18 | — |
| SSCC server→client (MB) | 2,24 | 265,33 |
| SSCC client→server (MB) | 0,03 | 0,03 |
| GP-MPC server→client (MB) | 42,50 | — |
| GP-MPC client→server (MB) | 2.128,00 | — |

- Estimasi penulis untuk GP-MPC pada ChEMBL Full: >1.600 jam per pihak dan ±3 GB *client→server* (Results). [ANALISIS] 2.128 MB × 1.292 ≈ 2,7 TB, bukan 3 GB;
  angka "3 Gbyte" di teks tampaknya salah satuan atau salah hitung. Perlu dicek sebelum dikutip.
- Rasio 36.900× (CPU) dan 12.000× (komunikasi) ada di Abstract dan Results; cara menghitungnya tidak dijelaskan → tidak ditemukan.
- Kompilasi: SSCC < 100 MB, GP-MPC > 16 GB (Results).
- Tidak ada pengukuran jaringan nyata (LAN/WAN), tidak ada paralelisasi (penulis menyebut paralelisasi data akan linear).

## 6. Kelebihan dan kelemahan

**Kelebihan [FAKTA kecuali ditandai].**
1. Formulasi ambang Tversky bulat dengan reduksi GCD (Definition 1) — umum untuk semua α, β, θ rasional, mencakup Jaccard dan Dice.
2. Dekomposisi masalah yang hemat: semua operasi linear, jadi cukup HE aditif; dua pesan; skala jutaan rekam (Tabel 2).
3. Sadar ancaman di luar *semi-honest*: *regression attack* (dengan analisis peluang kueri *hit*) dan *illegal query attack* (dengan NIZK).
4. [ANALISIS] Detail rekayasa yang baik: server menghitung ulang Enc(−|q|) dari ciphertext bit agar tidak perlu bukti tambahan.

**Kelemahan yang diakui penulis [FAKTA].**
- Pembangkitan *dummy* yang efisien masih pekerjaan lanjut; distribusi *dummy* harus dirahasiakan (Fig. 4, paragraf penutup).
- Model i.i.d. Bernoulli untuk Fig. 3 adalah aproksimasi kasar (AF1 §5).
- Efek *sign-preserving randomization* sulit dikuantifikasi (AF1 §2).
- Fairplay tanpa Free-XOR/GRR (Results).

**Kelemahan temuan saya [ANALISIS].**
1. *Output privacy* hanya heuristik: Theorem 1 bersyarat pada asumsi yang tidak dibuktikan; *user* tetap melihat nilai TĪ asli di antara *dummy*.
   Pada M ≫ n (setting eksperimen), *dummy* hampir tidak menyamarkan histogram TĪ.
2. Analisis kueri *hit* memakai penyerang yang menebak acak dari distribusi yang sama (i.i.d. Bernoulli 0,28). Penyerang yang punya prior (mis. struktur senyawa
   serupa, atau di genomik: genotipe kerabat, AF publik) tidak dimodelkan. Rezim θ kecil tidak dianalisis.
3. Alg. S1 tidak konsisten dengan teksnya (definisi q̂), hanya selalu benar untuk Jaccard bila b − a = 1, dan tidak menangani O habis (Bagian 4);
   bukti Teorema S1 hanya satu arah dengan indeks tertukar di kedua kasus.
7. Kasus tepi p = q = 0 memberi cocok palsu (TĪ = 0); tidak ada syarat non-kosong (Bagian 4).
4. Tanpa definisi keamanan formal berbasis simulasi; NIZK hanya diberi intuisi.
5. Keamanan ±96-bit; eksperimen tanpa jaringan; pembanding MPC kuno. Angka "3 GB" untuk estimasi GP-MPC tampak tidak konsisten dengan Tabel 2.
6. Kebocoran jumlah rekam M dan histogram TĪ tidak dibahas; tidak ada anggaran kueri atau pembatasan |q|.

## 7. Relevansi untuk riset kita

**A. Yang sudah mereka lakukan → tidak boleh kita klaim [FAKTA + pemetaan ANALISIS].**

| Komponen kita | Di Shimizu 2015 | Lokasi |
|---|---|---|
| Offset Jaccard tanpa pembagian Z_i = (a+b)⟨q,x_i⟩ − a(\|q\|+\|x_i\|) | Kasus khusus TĪ (α = β = 1, θ = a/b); identik, termasuk reduksi gcd | Method, Def. 1; Alg. 1 langkah 5a |
| Batas rentang Z ∈ [−aL, (b−a)L] (bagian dari Guard 2) | Rentang TĪ dihitung untuk memilih parameter | Parameter settings; AF1 Tabel S1 |
| Rilis tanda/ambang, bukan skor, sebagai pertahanan *regression attack* | Tujuan utama "ideal case" | Introduction (Fig. 1); Security analyses |
| Serangan skor mentah dalam ℓ + 1 kueri (q = 0 lalu e_i) | Sama dengan argumen 2 kueri di MASTER §2 / SLR §3.1 | "Thresholding largely improves database privacy" |
| Rekonstruksi dari oracle 1 bit setelah kueri *hit* (≤ 2ℓ kueri) | Teorema S1 + Alg. S1 | AF1 §4 |
| Server menghitung ulang \|q\| dari ciphertext | Enc(−\|q\|) dihitung server | Alg. 1 langkah 5b |
| Menolak kueri non-biner | NIZK per bit | Alg. 1 langkah 2–4; AF1 §1 |
| Mode A "jumlah/eksistensi" vs per-rekam | Keluaran = **jumlah** cocok (Model 1), bukan per rekam | Our Achievements; Alg. 1 langkah 9 |
| Komparasi biaya vs MPC generik | SSCC vs Fairplay | Tabel 2 |

**B. Bedanya secara konkret [ANALISIS].**

| Aspek | Shimizu 2015 | Riset kita |
|---|---|---|
| Objek data | *Fingerprint* kimia MACCS ℓ = 166, padat (frekuensi bit rata-rata 0,28, AF1 §5) | Vektor pembawa varian langka 1000G chr22 REAL, L ∈ {4096, 8192}, sangat jarang (maks \|x_i\| = 238 pada WP1, CLAUDE.md §7 2026-11-15) |
| Skema | HE aditif (*lifted* EC-ElGamal 192-bit), satu ciphertext per bit kueri | BFV/BGV SIMD (RLWE, pasca-kuantum), satu ciphertext per vektor, depth 1 |
| Ambang | θ ≥ 0,7 (Fig. 3), θ = 0,8 di eksperimen | τ waktu-kueri, dikalibrasi empiris dan diperkirakan kecil (contoh ilustratif J ≈ 20/98 ≈ 0,20 di MASTER §5B; belum diukur, WP4a) |
| Validasi kueri | NIZK per bit (karena HE aditif tidak bisa menghitung q_i²) | Cek biner acak di BFV tanpa ZK (prior art: EdalatNejad 2023, lit2 v2) + w_min ≤ \|q\| ≤ w_max, τ_min, anggaran B |
| Penyembunyian nilai | *Dummy padding* (heuristik, 1 ronde); nilai TĪ tetap terlihat oleh *user* pemegang kunci | C1: tidak ada. RS pemegang kunci mendekripsi Z_i, jadi belajar c_i untuk semua i, \|q\| (lewat rekam dengan c_i = 0), dan sebagian besar q biner-jarang lewat *zero-row peeling* (v7 §3a, REV16-M2; angka pemulihan hanya simulasi SYNTHETIC reviewer). Mitigasi parsial opsional: *Cloud Shuffle* π. Randomisasi ρZ_i + s di BFV tidak layak (v7 §3a). J1: Enc2Share + bit MP-SPDZ, tidak ada pihak yang mendekripsi Z_i atau \|q\| |
| Model ancaman | 2 pihak; *user* pegang kunci; DB plaintext di server; *semi-honest* dan *malicious user* (ditahan NIZK per bit) | C1 single-key: RS pemegang kunci + *cloud* yang hanya melihat ciphertext (IND-CPA RLWE) + klinisi sebagai musuh utama, terbatas pada pemilihan nilai q (K2: cek biner, hitung ulang \|q\|, w_min). Butuh asumsi non-kolusi cloud ⟂ RS (kalau tidak RS mendekripsi ⟦q⟧) dan pemilih r ⟂ klinisi (v7 §3a). J1: komite 3 RS + *cloud* tak tepercaya, *semi-honest*, tanpa *dealer* |
| Keluaran | Jumlah rekam cocok | Mode A (1 bit OR) / Mode B (1 bit per kandidat) |
| Analisis kebocoran | Peluang kueri *hit* (θ ≥ 0,7, i.i.d.) + simulasi *dummy* | Lantai (w_min, τ_min > 1/w_min) + B pada rezim τ kecil. Batas keras: τ_min **hanya memblokir kueri dengan c ≤ 1** (probe polos, padding nol); tidak menahan *group testing* c ≥ 2 maupun padding positif bila v ≥ τ·w_min (v7 §3d; T2, SYNTHETIC). Kurva pada data REAL belum diukur (WP4a) |

**C. Yang bisa kita pakai/kutip [ANALISIS].**
- Kutip Shimizu 2015 sebagai **asal formulasi** offset Tversky/Jaccard tanpa pembagian; tulis Z_i sebagai kasus khusus Definition 1.
  Ini lebih tua daripada Essex 2019 dan paten Brainlab yang selama ini kita sebut (CLAUDE.md §7, 2026-11-12).
- Kutip Introduction/Fig. 1 + "Thresholding…" untuk motivasi rilis ambang, dan AF1 Teorema S1 untuk serangan setelah kueri *hit*.
- Pakai Fig. 3 sebagai titik kontras: analisis mereka mengandaikan θ ≥ 0,7 dan vektor padat, sehingga kueri *hit* langka;
  pada varian langka dengan τ kecil, satu varian bersama mungkin sudah cukup untuk *hit* (cek aljabar T2, proposal v7 Lampiran B). Ini sejalan dengan kandidat 1 / opsi (3) proposal v7 §3e.
  Opsi (3) bertentangan dengan Q30 butir 3 (serangan hanya motivasi), jadi pemakaian ini menunggu G-z.
- AF1 §2 (*sign-preserving randomization* r1·TĪ + r2, 0 ≤ r2 < r1) adalah preseden langsung bagi randomisasi ρZ_i + s yang **dicabut** di proposal v7 §3b (REV16-K1:
  klinisi jahat memecahnya dalam satu kueri berbobot *superincreasing*). Shimizu sendiri tidak mengimplementasikan maupun mengkuantifikasinya (Implementation; AF1 §2).
  Jangan mengutip AF1 §2 sebagai pertahanan yang teruji.
- Pakai Alg. 1 sebagai referensi arsitektur baseline HE aditif WP4b (klien kirim ℓ ciphertext bit; server menjumlah atas support x_i) — sudah dicatat di lit2 v2.
- Jangan mengutip Alg. S1 sebagai "selalu ≤ 2ℓ kueri untuk sembarang τ" tanpa catatan (Bagian 4, catatan 3); jangan mengutip "3 GB" dari Results;
  jangan mengutip Fig. 4 sebagai batas atas kebocoran *dummy* (penyerangnya suboptimal, Bagian 4).

**D. Pertanyaan yang mungkin diajukan reviewer/Sensei, dengan jawaban singkat [ANALISIS].**
1. *"Z_i Anda sama dengan threshold Tversky index Shimizu 2015. Apa kontribusinya?"* —
   Benar, kami tidak mengklaimnya; Z_i adalah kasus α = β = 1 dari Definition 1 mereka. Komponen lain juga sudah terbit:
   cek biner tanpa ZK dan hitung ulang |q| di BFV (EdalatNejad 2023), kedua sisi terenkripsi HE lattice di *cloud* (SQUiD 2024; Kim & Lauter 2015),
   Enc2Share (Mouchet 2021 §4.7). Yang tersisa adalah kandidat sempit yang belum terbukti baru (proposal v7 §3e B): karakterisasi lantai (w_min, τ_min) pada rezim τ kecil
   untuk varian langka REAL, temuan implementasi BFV SIMD, dan evaluasi dengan kualifikasi (128-bit di kedua sisi, parameter lengkap).
   Posisi kebaruan C1 diputuskan di gerbang G-z (opsi 1/2/3). Di J1, rilis 1 bit tanpa ada pihak yang melihat Z_i memakai Enc2Share + MPC — komponennya juga terbit, jadi yang dibela adalah komposisi dan evaluasinya.
2. *"Shimizu sudah menunjukkan rilis ambang aman terhadap regression attack. Kenapa perlu analisis lagi?"* —
   Analisis mereka (Fig. 3) mengandaikan θ ≥ 0,7, vektor padat, dan penyerang acak i.i.d. Pada varian langka dengan τ terkalibrasi kecil, kueri *hit* bisa mudah didapat,
   dan Alg. S1 apa adanya hanya selalu benar bila b − a = 1. Kebijakan kami sendiri juga terbatas: τ_min > 1/w_min hanya memblokir kueri dengan c ≤ 1,
   tidak menahan *group testing* (c ≥ 2) maupun padding positif bila v ≥ τ·w_min (v7 §3d; T2 SYNTHETIC). Jadi kami tidak mengklaim kebijakan menutup kebocoran;
   rezimnya diukur sebagai analisis pendukung (belum diukur; WP4a). Serangan itu sendiri milik Shimizu dan literatur lain, dan di C1 hanya motivasi (Q30).
3. *"Kenapa tidak pakai HE aditif seperti Shimizu, yang sudah cepat?"* — Itu pembanding WP4b, dan hasilnya disajikan sebagai *trade-off*, bukan "BFV lebih cepat" (v7 §3b):
   - **Keunggulan pola Shimizu / WP4b-A (Paillier 3072-bit, klinisi pemegang kunci):** q tersembunyi dari RS **tanpa** asumsi non-kolusi. Di C1 BFV, RS belajar c_i, |q|,
     dan sebagian besar q (v7 §3a, REV16-M2). Biaya mentah HE aditif bisa lebih murah untuk vektor jarang.
   - **Keunggulan BFV:** cek biner non-interaktif (HE aditif butuh O(L) NIZK per lokus, seperti Shimizu), satu ciphertext per vektor, dan bisa di-*outsource* dengan kedua sisi terenkripsi.
     Keduanya sudah terbit (EdalatNejad 2023; SQUiD 2024, Kim & Lauter 2015), jadi pembeda terhadap baseline, bukan kebaruan.
   - **Batas pembandingan:** WP4b-A hanya mengukur evaluasi ⟦Z_i⟧, tanpa rilis 1 bit interaktif (WP4b-B) dan tanpa NIZK O(L), jadi angkanya batas bawah yang menguntungkan Paillier.
     Komparasi BFV vs HE aditif sendiri sudah pernah terbit (EdalatNejad 2023 Fig. 8; Titus 2018). Angka kami belum ada (WP4b).
4. *"Bagaimana Anda menyembunyikan Z_i dari pemegang kunci?"* —
   Di C1 tidak: RS pemegang kunci melihat Z_i, sehingga c_i, |q|, dan sebagian besar q (v7 §3a, REV16-M2). Itu keterbatasan utama C1 single-key yang ditulis eksplisit;
   *Cloud Shuffle* π hanya mitigasi parsial. Di J1, lewat Enc2Share dengan *noise flooding* + perbandingan di MP-SPDZ (komite 3 RS).
   Shimizu memakai *dummy*, yang hanya heuristik (Theorem 1 bersyarat, diuji simulasi).
5. *"Apakah 192-bit EC dan 128-bit BFV sebanding?"* — Tidak; `secp192k1` ±96-bit (inferensi kami). Perbandingan yang adil harus menyamakan tingkat keamanan (proposal v7 §3e kandidat 3).

## 8. Kutipan penting

- "only the sign of TĪ(p,q) should be known by the user. However, in our basic protocol, the value of TĪ(p,q) is fully obtained by the user"
  (Database security enhancement techniques against regression attack).
- "the protocol requires more than 30 rounds of communications … Therefore, here we propose the novel technique of using dummy replies" (bagian yang sama).
- "Hence our protocol requires the server to calculate Enc(−|q|) by itself." (Database security enhancement technique against illegal query attack).
- "there is no deterministic attack for revealing p from only the sign of TĪ … we know of a linear algorithm that fully reveals p in response to at most 2ℓ queries
  after making a 'hit' query" (Thresholding largely improves database privacy).
- "this simple assumption is a rather rough approximation to the real problem" (AF1 §5, hlm. 4).
- "Although an efficient method for dummy generation remains as a future task, … the user has to know it with high accuracy in order to steal extra information" (paragraf setelah Fig. 4).
- "the proposed method could be applied to a wide range of life science problems such as searching for similar single-nucleotide polymorphism (SNP) patterns
  in a personal genome database" (Conclusion) — penulis sendiri sudah menyebut penerapan ke SNP; ini memperkuat bahwa kita tidak bisa mengklaim "pertama menerapkan ke genom" berdasarkan ide saja.
