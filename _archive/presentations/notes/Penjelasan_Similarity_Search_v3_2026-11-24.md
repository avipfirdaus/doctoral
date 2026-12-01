# Penjelasan Proses Similarity Search (Plaintext → Terenkripsi)

*Versi 3, 24 Nov 2026. Lanjutan dari WP1. Dokumen ini menjelaskan rencana; similarity search pada data asli BELUM dijalankan.*

> **Perubahan v3 (dari v2, 18 Nov 2026):** menjawab tujuh anotasi @avip (24 Nov 2026) dan koreksi review Codex REV3
> (`internal_review/reviews/review_PR2_deck_v1_2026-11-24.md`). Yang baru atau berubah:
> §2 (kenapa L = 4096/8192 dan kenapa biner; "ukuran tas" WP1), §3 (spike-in: penanaman per lokus, kontrol, k = 20 bersyarat,
> satu signature vs split), §4 (alasan memilih Jaccard), §6 (syarat Guard 2 yang benar), §7 (kenapa BFV),
> §9 baru (definisi MAF dan uji validitasnya, hasil REAL 24 Nov 2026), §1A dan §8 (pemisahan C1 vs J1, klaim klinis dibatasi).
> Isi v2 yang masih benar dipertahankan. v2 diarsipkan di `_archive/presentations/notes/`.

> **Status label:** angka WP1 (§2) dan uji MAF (§9) adalah **REAL** (hasil 15 dan 24 Nov 2026). Angka contoh di §4 dan §6
> adalah **ilustrasi hitungan tangan**, bukan hasil eksperimen. Hasil similarity search sebenarnya baru ada setelah WP4a dijalankan.

---

## 1. Gambaran besar dalam satu kalimat

Dokter punya satu pasien (kueri **q**). Kita ingin tahu pasien mana di database (**x₁, x₂, …**) yang punya
kelainan genetik langka yang mirip. Caranya:
**hitung dulu tanpa enkripsi (plaintext) untuk tahu jawaban yang benar dan memilih ambang, lalu hitung lagi
dengan enkripsi dan pastikan jawabannya sama persis.**

```
WP1 (selesai)        Siapkan data: varian mana yang "langka", berapa varian per orang
   ↓
Uji MAF (selesai)    Apakah definisi "langka" itu sah? (§9, 24 Nov 2026)
   ↓
Panel L + spike-in   Pilih L lokus dan buat "pasien kasus tiruan" dari ClinVar
   ↓
WP4a (berikutnya)    Similarity search PLAINTEXT → mana yang benar? ambang τ berapa?
   ↓
WP4                  Similarity search TERENKRIPSI (BFV) → harus identik dengan plaintext; ukur waktu & ukuran
   ↓
J1 (nanti)           Versi 3 rumah sakit + MPC, dibandingkan dengan MPC murni
```

---

## 1A. Cara dokter klinis vs cara riset ini, dan jembatannya

> Bagian ini memakai pengetahuan umum tentang praktik klinis dan **skema alurnya ilustratif**, belum diverifikasi
> dari sumber primer. Nama jaringan, alat, dan paper (Matchmaker Exchange, GeneMatcher, PhenomeCentral, Exomiser,
> Phenomizer, LIRICAL, skor Resnik) masih **[PERLU VERIFIKASI]** sebelum dikutip.
> Catatan lengkap: `literature/notes/catatan_metode_similarity_klinis_v1_2026-11-18.md`.

### a. Bagaimana dokter biasanya mencari "pasien mirip" (penyakit langka) — skema ilustratif

Cara yang sering disebut adalah **matchmaking gen + fenotipe**, misalnya lewat jaringan **Matchmaker Exchange (MME)** [PERLU VERIFIKASI]:

```
Dokter sudah menganalisis genom pasien → punya GEN KANDIDAT + daftar GEJALA (istilah HPO)
   ↓
Kirim profil ke jaringan (GeneMatcher, PhenomeCentral, …)
   ↓
Cari pasien lain dengan GEN KANDIDAT YANG SAMA          (cocok / tidak cocok)
   ↓
Urutkan kandidat berdasarkan kemiripan GEJALA (HPO)     (skor semantik, mis. Resnik)
   ↓
Dokter membaca daftar, lalu MENGHUBUNGI dokter pengirim (email / telepon, dengan izin pasien)
   ↓
Konfirmasi di luar sistem (pemeriksaan klinis, lab)
```

Ciri-cirinya (menurut skema di atas):
- Yang dicocokkan adalah **gen** (bukan posisi varian yang persis sama) dan **gejala**.
- Profil dibagikan ke jaringan tanpa enkripsi (atas persetujuan pasien).
- Hasilnya **daftar kandidat berperingkat**, keputusan akhir oleh manusia.
- Pencocokan **varian yang persis sama** juga dipakai, tetapi lebih sebagai pelengkap.

*HPO = Human Phenotype Ontology, daftar istilah baku untuk gejala.*

### b. Bagaimana riset ini melakukannya

```
C1 (satu kunci):  vektor 0/1 varian langka (q) ──► Jaccard tingkat VARIAN dihitung TERENKRIPSI
                                                 ──► pemegang kunci mendekripsi Z (melihat angka Z) → tanda Z
J1 (target):      sama, tetapi Z tidak pernah dibuka: 3 rumah sakit memegang potongan kunci,
                  tanda Z dihitung di MPC ──► hanya 1 BIT dirilis: mirip / tidak mirip
```

### c. Perbandingan

| Aspek | Praktik klinis (MME, skema ilustratif) | C1 (Tahun 1, satu kunci) | J1 (Tahun 1, target) |
|---|---|---|---|
| Masukan | gen kandidat + gejala HPO | vektor 0/1 varian langka (tanpa gejala) | sama dengan C1 |
| Satuan pencocokan | gen | posisi varian | posisi varian + Jaccard tingkat gen |
| Gejala/fenotipe | inti pencocokan | belum dipakai | belum dipakai (ditunda ke Tahun 2–3) |
| Keluaran | daftar berperingkat + skor | pemegang kunci membaca **nilai Z**, lalu tandanya | **1 bit** (Mode A: ada yang cocok? Mode B: pasien ini cocok?) |
| Privasi | profil dibuka ke jaringan | **tidak ada klaim privasi** (pemegang kunci melihat Z) | target: tidak ada pihak yang melihat Z, dalam model semi-honest; kueri berulang tetap membocorkan sedikit (dibatasi Query Budget B) |
| Tujuan | menemukan pasien kedua untuk diagnosis / bukti gen baru | kebenaran (sama dengan plaintext) + biaya | pencarian terenkripsi multi-RS dengan kebocoran terbatas |

### d. Kenapa riset ini tidak langsung meniru cara dokter

1. **Fokus riset adalah kriptografi.** Yang ingin dibuktikan: kemiripan bisa dihitung **tanpa membuka data**.
   Jaccard varian adalah metrik sederhana yang cocok dengan enkripsi (depth 1, tanpa pembagian), jadi
   cocok sebagai langkah pertama.
2. **Data publik tidak punya gejala.** 1000 Genomes merilis genotipe tanpa data fenotipe atau diagnosis penyakit.
   Ini **tidak berarti** setiap donor dijamin sehat; artinya kita tidak tahu penyakitnya, sehingga pencocokan HPO
   tidak bisa diuji dengan jujur sekarang.
3. **MME butuh gen kandidat yang sudah diinterpretasi dokter.** Pendekatan varian bekerja langsung dari data
   genotipe, sebelum interpretasi.

### e. Jembatan: bagaimana keduanya terhubung

1. **Operasi intinya bisa dipakai ulang.** Kita bisa membuat vektor **gen**: setiap slot = satu gen
   (`1` = pasien punya varian langka/patogenik di gen itu). Rumus Z dan protokol enkripsinya **tidak berubah**,
   hanya L lebih kecil. **Tetapi** "punya gen kandidat yang sama" (irisan tidak kosong) **tidak sama** dengan
   "Jaccard gen ≥ τ": untuk pasien yang membawa varian di beberapa gen, keduanya bisa memberi keputusan berbeda.
   Jaccard tingkat gen adalah pendekatan **yang mirip**, bukan tiruan persis MME.
2. **Dua skenario uji (hipotesis, belum diuji):**
   - **S1 (C1):** pasien kasus membawa varian yang **persis sama** → diuji dengan Jaccard tingkat varian.
   - **S2 (J1):** pasien kasus membawa varian **berbeda di gen yang sama** (lebih dekat dengan kenyataan klinis).
     Dugaan: Jaccard varian akan lemah di S2 dan Jaccard gen lebih baik. Ini **hipotesis**: latar varian bisa
     tetap beririsan, jadi hasilnya harus diukur, bukan diasumsikan.
3. **Gejala HPO bisa menyusul dengan cara yang sama.** Kemiripan HPO pada dasarnya kemiripan himpunan istilah
   yang diberi bobot. Bobot bilangan bulat (Information Content) masih berupa penjumlahan berbobot, jadi
   berpotensi tetap depth 1 (Guard 2 harus dihitung ulang). Ini rencana Tahun 2–3 (kandidat G11).
4. **Keluaran 1 bit (target J1) sebagai saringan pertama.** Di MME, langkah terakhir adalah dokter saling menghubungi.
   Di J1, jawaban "ya, ada pasien mirip di RS-2" (Mode A) bisa menjadi **pemicu** langkah yang sama:
   dokter menghubungi RS-2 lewat jalur klinis biasa dengan izin pasien. Batasnya: 1 bit yang diulang-ulang tetap
   membocorkan informasi (karena itu ada Query Budget B), Mode B menunjukkan rekam mana yang cocok, dan metadata
   (siapa bertanya, kapan) tetap terlihat. Jadi "tidak ada profil dibuka" hanya berlaku untuk isi vektor, dalam model
   ancaman yang dijelaskan di J1. Di C1 tidak ada klaim ini.
5. **Nilai tambahnya untuk klinik (motivasi, belum diukur):** banyak rumah sakit atau pasien enggan membagikan profil
   genetik ke jaringan terbuka. Pencarian terenkripsi bisa memungkinkan mereka ikut tanpa membuka data lebih dulu.

### f. Cara menuliskannya di paper

- **C1 (satu kalimat keterbatasan):** "We evaluate variant-level Jaccard as a minimal encryption-friendly metric;
  clinical matchmaking typically matches at the gene and phenotype level, which our protocol can approximate by
  re-indexing slots to genes (evaluated in future work)."
- **J1:** tampilkan S1 vs S2 dan Jaccard varian vs gen sebagai hasil, lalu posisikan sistem sebagai
  *privacy-preserving pre-screening* sebelum kontak klinis, bukan pengganti penilaian dokter.

---

## 2. Bahan: vektor 0/1 tiap pasien (hasil WP1)

Setiap pasien diubah menjadi deret angka 0 dan 1 sepanjang **L** (4096 atau 8192):
- `1` = pasien membawa varian langka di posisi itu,
- `0` = tidak membawa.

Contoh kecil (L = 8):

```
posisi :  1  2  3  4  5  6  7  8
q      :  1  0  1  1  0  0  0  1     |q|  = 4 varian
x₁     :  1  0  1  0  0  0  0  1     |x₁| = 3 varian
x₂     :  0  1  0  0  1  1  0  0     |x₂| = 3 varian
```

### 2.1 Kenapa panjangnya L = 4096 atau 8192? (anotasi 1)

**Bahasa bayi.** Bayangkan enkripsi BFV sebagai **amplop bersegel** yang punya **8192 kotak kecil**. Setiap kotak
bisa diisi satu angka. Kalau satu pasien muat dalam satu amplop, server cukup mengolah satu amplop per pasien:
cepat dan rapi. Kalau daftar varian lebih panjang dari 8192, pasien itu butuh beberapa amplop, dan semua pekerjaan
jadi berlipat. Jadi kita memilih panjang daftar yang **pas dengan ukuran amplop**: setengah amplop (4096) atau
satu amplop penuh (8192).

**Versi teknis singkat** (`CLAUDE.md` §3A, §3C):
- BFV dengan derajat polinomial **n = 8192** punya 8192 slot SIMD. `BatchEncoder` menyusunnya sebagai matriks
  **2 × 4096** (dua baris, 4096 kolom).
- **L = 4096** mengisi satu baris. Setelah perkalian slot demi slot, jumlah seluruh slot didapat dengan
  log₂(4096) = **12 rotasi kolom**.
- **L = 8192** mengisi dua baris: 12 rotasi kolom **+ 1 rotasi tukar baris** (`EvalRotateRows`), supaya slot 0 memuat
  ⟨q, xᵢ⟩ lengkap. Perkalian tetap hanya satu kali (**depth 1**).
- **Satu pasien = satu ciphertext.** L = 100.000 (panel besar) butuh ⌈100.000 / 8192⌉ = **13 ciphertext** per pasien,
  sehingga biaya enkripsi, ukuran, dan rotasi kira-kira berlipat 13.
- Kenapa tidak n lebih besar? n lebih besar berarti ciphertext lebih besar dan lambat. Untuk depth 1, n = 8192 sudah
  cukup sebagai titik awal; pilihan parameter keamanan (q_mod, tingkat keamanan) tetap harus dicek terhadap standar
  parameter HE [PERLU VERIFIKASI] saat WP4.

### 2.2 Kenapa biner (0/1), bukan 0/1/2? (anotasi 1)

**Bahasa bayi.** Pertanyaannya hanya "apakah orang ini **membawa** stiker langka nomor sekian?" — ya (1) atau
tidak (0). Kita tidak menghitung apakah stikernya satu lembar atau dua lembar.

**Versi teknis singkat** (`CLAUDE.md` §3B):
- `0/0` (homozigot referensi) → `0`; `0/1` atau `1/1` (pembawa) → `1`.
- Jaccard adalah ukuran **himpunan** (varian mana yang dibawa), jadi yang dibutuhkan memang ada/tidak.
- Dengan 0/1, hasil kali slot juga 0/1, sehingga ⟨q, xᵢ⟩ = jumlah varian yang sama-sama dibawa dan batas Z sederhana (Guard 2).
- Untuk varian langka, `1/1` jauh lebih jarang daripada `0/1`, jadi informasi yang hilang sedikit. **Keterbatasan:**
  zigositas (satu atau dua salinan) penting untuk penyakit resesif; encoding biner tidak membedakannya.
- Catatan: "carrier" di WP1 berarti membawa **alel minor**. Untuk sebagian kecil lokus, alel minor adalah REF (lihat §9.4).

### 2.3 "Ukuran tas" dari WP1 (anotasi 2)

**Bahasa bayi.** Anggap setiap orang membawa **tas berisi kartu**, satu kartu untuk setiap varian langka yang ia bawa
di panel. Jumlah kartu di tas = |xᵢ|.
- **Median 125** (JPT, filter A1, L = 8192): orang yang "biasa" membawa sekitar 125 kartu. Separuh orang membawa
  lebih sedikit, separuh lebih banyak.
- **Maksimum 238**: tas paling penuh yang ditemukan di **semua** run WP1 (JPT, filter A2, L = 8192).
- **Batas 500 (w_max)**: daya tampung tas yang kita janjikan ke sistem enkripsi. Batas ini dipakai untuk memastikan
  angka Z tidak "meluap" dari wadah modulus (Guard 2, §6). Tas paling penuh (238) masih jauh di bawah 500 (sisa 262 kartu).
- Tas kosong (0 kartu) juga masalah: orang tanpa kartu tidak bisa dibandingkan (Guard 1, §6). Di JPT dan EAS tidak ada
  tas kosong; di ALL ada beberapa.

**Versi teknis** (REAL, `experiments/results/wp1_maf_REAL_2026-11-15/vcf_{jpt,eas,all}_filter_measure.md`, repeat 0):
- Median |xᵢ| JPT: **47–166** (tergantung filter dan L); semua tier: **6–166**; ALL: 6–35.
- Maksimum |xᵢ| di semua tier/filter/L/repeat: **238** < w_max = 500.
- Rekam kosong: JPT/EAS 0; ALL 0–26 (L = 4096) dan 0–2 (L = 8192) pada lima repeat.
- Batas: angka ini berlaku untuk **panel acak yang diuji di WP1**. Setelah panel L baru dan spike-in dipilih, bobot
  rekam dan bobot kueri |q| harus diukur ulang. |q| belum diukur.

---

## 3. Langkah A: membuat "soal ujian" (spike-in) (anotasi 3)

### 3.1 Bahasa bayi

Bayangkan kita ingin menguji alat pencari **"siapa yang punya koleksi stiker mirip?"**. Masalahnya, kita tidak tahu
siapa yang benar-benar mirip di data 1000 Genomes, karena data itu tidak mencatat penyakit siapa pun. Tanpa
**kunci jawaban**, kita tidak bisa menilai alat itu benar atau salah.

Jadi kita **membuat soal ujian sendiri**: kita pilih satu set "stiker penyakit" (lokus patogenik asli dari ClinVar),
lalu **menempelkannya** ke tas beberapa orang yang kita sebut "kasus". Sekarang kita tahu jawabannya: kasus–kasus
seharusnya ditemukan mirip, kasus–bukan-kasus seharusnya tidak. Supaya tidak terlalu gampang, tidak setiap stiker
ditempel: tiap stiker hanya ditempel dengan peluang tertentu.

### 3.2 Versi teknis (rencana, SYNTHETIC di atas latar REAL)

1. Pilih **k** lokus P/LP ClinVar sebagai **signature**. Usulan awal k = 20 — **bersyarat** (lihat 3.3).
2. Pilih sebagian individu sebagai **kasus**. Untuk setiap kasus dan setiap lokus signature, tanam alel dengan
   **peluang penanaman per lokus** p ∈ [0,70; 1,00]. Ini parameter simulasi, **bukan penetrans klinis** yang diukur.
3. Individu lain menjadi **kontrol = tidak ditanami signature**. Kontrol **bukan** "orang sehat": mereka donor 1000G
   tanpa fenotipe, dan sebagian sudah membawa varian P/LP di latar (42 lokus P/LP punya pembawa di ALL, §3.3).
4. Setiap pasangan (q, xᵢ) punya **label**:
   - kasus–kasus (signature sama) = **positif**,
   - kasus–kontrol dan kontrol–kontrol = **negatif**.
5. Di paper ditulis jujur: *"benchmark terkontrol dengan spike-in sintetis"*, bukan diagnosis klinis.
   Data hasil spike-in berlabel **SYNTHETIC** walaupun latarnya REAL (`research_management/COORDINATOR_PLAYBOOK.md`).

### 3.3 Syarat dan keputusan terbuka (gerbang G-c, G-m)

- **Lokus signature harus masuk ke panel L.** Aturan panel ditetapkan **sebelum** data dibagi.
- **Ketersediaan lokus (REAL,** `experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md`**):**
  ClinVar GRCh37 chr22 punya 3.620 SNV P/LP; hanya **43** yang juga ada di VCF 1000G (POS/REF/ALT sama),
  dengan ≥ 1 pembawa di JPT/EAS/ALL = **1 / 8 / 42 lokus**. Dari 43 itu, satu gen hanya punya beberapa lokus
  (mis. LZTR1 3, CHEK2 4), **bukan 20 per gen**.
- Jadi "k = 20, satu gen" belum terbukti layak. Pilihan yang perlu diputuskan (G-m):
  (a) signature multi-gen dari lokus yang ada di 1000G; (b) memakai lokus ClinVar yang **tidak ada** di 1000G
  sebagai kolom baru (latar semuanya 0, hanya kasus yang ditanami); (c) k lebih kecil. Masing-masing mengubah
  seberapa "mudah" soal ujiannya, dan harus dijelaskan di paper.
- **Satu signature vs split berdasarkan signature.** §5 meminta data kalibrasi dan uji dipisah **per signature**.
  Itu hanya mungkin bila ada **beberapa signature independen** (lokus berbeda). Dengan satu signature, split hanya
  bisa per individu, dan klaim generalisasi harus dibatasi pada signature itu. Ini juga keputusan (G-c / G-l).

---

## 4. Langkah B: menghitung kemiripan tanpa enkripsi (plaintext)

Untuk setiap pasangan (q, xᵢ) hitung tiga angka dasar:
- **⟨q, xᵢ⟩** = jumlah varian yang **sama-sama** dimiliki (irisan),
- **|q|** dan **|xᵢ|** = jumlah varian masing-masing.

Dari tiga angka itu, semua metrik bisa dihitung:

| Metrik | Rumus | Artinya | Biaya terenkripsi |
|---|---|---|---|
| **Jaccard** (utama) | ⟨q,x⟩ / (\|q\| + \|x\| − ⟨q,x⟩) | bagian varian yang sama dari semua varian gabungan | depth 1, tanpa pembagian lewat Z |
| Hamming | \|q\| + \|x\| − 2⟨q,x⟩ | jumlah posisi yang berbeda (makin kecil makin mirip) | depth 1 |
| SMC | 1 − Hamming / L | bagian posisi yang sama (termasuk 0-0) | sama dengan Hamming |
| Cosine | ⟨q,x⟩ / √(\|q\|·\|x\|) | pembanding | **baseline plaintext di C1**; versi terenkripsi belum ditetapkan |
| Jaccard tingkat gen | Jaccard, tapi tiap posisi = satu **gen** | mendekati pencocokan gen (§1A-e) | depth 1, L lebih kecil |

Pada contoh kecil di §2:
- q vs x₁: irisan = 3 → Jaccard = 3 / (4+3−3) = **0,75** → mirip
- q vs x₂: irisan = 0 → Jaccard = 0 / 7 = **0** → tidak mirip

### 4.1 Contoh yang lebih realistis — *Illustration (hand calculation), not a result*

Ambil ukuran dari WP1 (JPT, A1, L = 8192, median 125 varian latar) dan signature k = 20 dengan peluang penanaman 85%
(≈ 17 lokus tertanam). Semua angka di tabel adalah hitungan tangan, bukan pengamatan pasien.

| | Isi vektor (perkiraan) | Irisan dengan q | Jaccard | Hamming | SMC (L = 8192) | Cosine |
|---|---|---|---|---|---|---|
| q (kasus) | 125 latar + 17 signature = 142 | — | — | — | — | — |
| x_A (kasus lain) | 142 | ≈ 14 (signature bersama) | 14/270 ≈ **0,052** | 256 | 0,9688 | 14/142 ≈ 0,099 |
| x_B (kontrol biasa) | 125 | ≈ 1 (kebetulan) | 1/266 ≈ **0,004** | 265 | 0,9677 | 1/√(142·125) ≈ 0,0075 |
| x_C (kontrol dengan sedikit varian) | 60 | 0 | 0/202 = **0** | **202** | **0,9753** | 0 |

### 4.2 Pelajaran tabel → alasan memilih Jaccard sebagai metrik utama (anotasi 4)

**Bahasa bayi.** Hamming menghitung "berapa kartu yang berbeda". Orang dengan tas hampir kosong otomatis punya sedikit
kartu yang berbeda dengan siapa pun, jadi ia terlihat "mirip semua orang". Jaccard bertanya "dari semua kartu yang
dimiliki berdua, berapa bagian yang sama?", jadi ukuran tas tidak menipu.

**Versi teknis:**
1. **Hamming bias ukuran |x|.** Untuk vektor biner, Hamming = |q| + |x| − 2⟨q,x⟩. Pada irisan yang sama, Hamming naik
   bersama |x|. Di ilustrasi, x_C tidak berbagi apa pun, tapi Hamming-nya (202) **lebih kecil** dari pasangan kasus
   yang benar (256). Masalahnya **bias ukuran |x|**, **bukan** "inflasi 0-0" (`CLAUDE.md` §7, 2026-11-12).
2. **SMC ≡ Hamming pada L tetap.** SMC = 1 − Hamming/L, jadi urutannya sama persis; cukup **satu baseline**
   (Hamming) untuk keduanya. Di ilustrasi SMC juga menempatkan x_C paling "mirip" (0,9753).
3. **Jaccard memisahkan kasus dan kontrol** (0,052 vs 0,004, sekitar 13×) walaupun angkanya kecil, karena dinormalisasi
   oleh gabungan.
4. **Cosine juga dinormalisasi** dan di ilustrasi ini memisahkan dengan rasio serupa. Jadi contoh ini **tidak**
   membuktikan Jaccard lebih baik dari cosine. Alasan memilih Jaccard sebagai utama adalah **biaya enkripsi**:
   Jaccard ≥ a/b menjadi Z ≥ 0 dengan **satu** perkalian (depth 1). Cosine ≥ τ menjadi ⟨q,x⟩² ≥ τ²·|q|·|x|
   (untuk ⟨q,x⟩ ≥ 0), yang butuh mengkuadratkan ⟨q,x⟩ terenkripsi (perkalian kedua, depth 2), koefisien τ² yang
   membuat batas Guard 2 lebih besar, dan perlakuan akar/kuadrat yang belum dirancang. Cosine tetap dihitung sebagai
   **baseline plaintext di C1**; implementasi terenkripsinya belum ditetapkan.
5. **Ambang τ jauh dari 1/2.** Karena varian latar banyak, Jaccard kasus–kasus kecil. Ambang 1/2 di skrip uji
   hanya contoh aljabar; τ yang benar harus **dicari dari data** (§5).
6. **Pilihan akhir dibuktikan oleh data, bukan oleh tabel ini.** Tabel di atas berlabel *Illustration (hand
   calculation), not a result*. Keputusan metrik utama baru sah setelah **ROC/PR di WP4a (Tahap 1)** — belum dijalankan —
   membandingkan Jaccard, Hamming, cosine, dan Jaccard tingkat gen pada data spike-in yang sama.

---

## 5. Langkah C: memilih ambang τ dan mengukur seberapa bagus

Sistem terenkripsi nanti hanya menjawab **ya/tidak** (Jaccard ≥ τ?). Jadi kita harus memilih τ.

1. **Bagi data** menjadi **data kalibrasi** dan **data uji** (tidak boleh tercampur): per individu, dan per signature
   **bila ada beberapa signature** (§3.3).
2. Di data kalibrasi, coba banyak τ dan gambar **kurva ROC** (benar-positif vs salah-positif) dan **PR**
   (presisi vs recall; lebih jujur untuk penyakit langka karena kasusnya sedikit).
3. Pilih τ, lalu ubah ke pecahan sederhana **τ = a/b** (tereduksi, penyebut dibatasi), dan **cek Guard 2** untuk
   a, b itu (§6).
4. Di data uji, laporkan pada τ itu: **sensitivitas** (berapa kasus mirip yang ditemukan), **salah positif**,
   **PPV**, plus interval kepercayaan (bootstrap).
5. **Pecah hasilnya** per ukuran |xᵢ|, per tier (JPT / EAS), dan per peluang penanaman — metode yang bagus rata-rata
   bisa gagal di kelompok tertentu.
6. Lakukan untuk Jaccard, Hamming, cosine, dan Jaccard tingkat gen, supaya perbandingannya adil.

Ingat aturan proyek: τ adalah **parameter kueri** yang dipilih dari data. Jangan pernah menulis
"ambang yang disepakati rumah sakit". Setiap τ berbeda yang dipakai dihitung ke Query Budget B.

---

## 6. Langkah D: trik tanpa pembagian (Zᵢ) dan dua guard

Enkripsi BFV bisa menambah dan mengali, tapi **tidak bisa membagi**. Jaccard punya pembagian. Triknya,
kalikan silang:

```
⟨q,xᵢ⟩ / (|q|+|xᵢ|−⟨q,xᵢ⟩) ≥ a/b    ⇔    Zᵢ = (a+b)·⟨q,xᵢ⟩ − a·(|q|+|xᵢ|) ≥ 0
```

Contoh dengan τ = 1/20 (a = 1, b = 20) dari tabel ilustrasi (*hitungan tangan, bukan hasil*):
- q vs x_A: Z = 21·14 − 1·(142+142) = 294 − 284 = **+10 → mirip (1)**
- q vs x_B: Z = 21·1 − 1·(142+125) = 21 − 267 = **−246 → tidak mirip (0)**

Trik ini **bukan klaim baru** (sudah ada di literatur); yang kita uji adalah penerapannya pada varian langka asli.

### Guard 1 (vektor tidak kosong)

q dan rekam yang diindeks tidak boleh kosong: 1 ≤ |q| dan 1 ≤ |xᵢ|. Kalau keduanya kosong, Z = 0 dan sistem salah
bilang "mirip". Dengan |q| ≥ 1, pasangan tanpa irisan selalu memberi Z ≤ −a < 0.
WP1: tidak ada vektor kosong di JPT/EAS; di ALL ada sedikit (0–26 di L = 4096, 0–2 di L = 8192) → usulan:
**rekam kosong ALL dibuang dari indeks** (bukan seluruh ALL).

### Guard 2 (Z harus muat di modulus t) — dikoreksi di v3

**Bahasa bayi.** Wadah angka di BFV melingkar seperti jam: kalau angka melewati batas, ia "muncul" dari sisi lain dan
tanda + / − bisa terbalik. Jadi kita harus memastikan angka Z terbesar dan terkecil **yang mungkin** masih muat.
Itu tergantung **dua hal**: ukuran tas (|q|, |xᵢ|) dan **angka a, b di ambang**. Tas kecil saja tidak cukup.

**Syarat teknis yang benar** (koreksi REV3 KRITIS 1; v2 keliru menulis "maks 238 < 500, jadi aman"):
1. Batasi **kedua** bobot: |q| ≤ w dan |xᵢ| ≤ w (w = w_max, mis. 500). |q| harus dicek saat kueri masuk.
2. τ = a/b ditulis **tereduksi** (gcd(a,b) = 1) dengan **penyebut dibatasi**.
3. Karena 0 ≤ ⟨q,xᵢ⟩ ≤ min(|q|,|xᵢ|), maka **−2aw ≤ Zᵢ ≤ (b−a)w**
   (minimum: irisan 0 dan kedua bobot w; maksimum: dua vektor identik berbobot w).
4. Rentang bertanda modulus t adalah [−(t−1)/2, +(t−1)/2]. Syarat aman: **max(2aw, (b−a)w) ≤ (t−1)/2**.

Contoh (aritmetika, bukan hasil eksperimen):

| t | (t−1)/2 | τ = a/b | w | Rentang Z | Aman? |
|---|---|---|---|---|---|
| 65.537 | 32.768 | 1/20 | 500 | [−1.000; 9.500] | **ya** |
| 65.537 | 32.768 | 1/100 | 500 | [−1.000; 49.500] | **tidak** (49.500 > 32.768) |
| 1.032.193 | 516.096 | 1/100 | 500 | [−1.000; 49.500] | ya |
| 1.032.193 | 516.096 | 999/1000 | 500 | [−999.000; 500] | **tidak** (999.000 > 516.096) |

Jadi t default 1.032.193 juga **tidak** otomatis aman untuk semua a/b; syarat di atas harus dicek untuk setiap τ yang
dipakai (untuk w = 500: a ≤ 516 dan b − a ≤ 1.032). WP1 hanya memberi fakta bahwa bobot **rekam** di panel yang diuji
≤ 238; itu belum membuktikan syarat kueri atau panel baru setelah spike-in. Ulangi cek ini setelah panel dan spike-in dipilih.

---

## 7. Langkah E: versi terenkripsi (C1, satu kunci)

1. Pasien database dan kueri dienkripsi BFV (n = 8192 slot, satu pasien = satu ciphertext).
2. Server mengali slot demi slot lalu menjumlahkan dengan rotasi → mendapat ⟦⟨q,xᵢ⟩⟧ (**depth 1**).
3. Server menghitung ⟦Zᵢ⟧ = (a+b)·⟦⟨q,xᵢ⟩⟧ − a·(⟦|q|⟧ + ⟦|xᵢ|⟧).
4. Pemegang kunci mendekripsi Zᵢ dan melihat tandanya.
5. **Cek ekuivalensi:** bit hasil enkripsi dibandingkan dengan bit plaintext untuk **setiap pasangan**.
   **Target: 0 perbedaan** (belum diukur). Kalau berbeda → ada bug (modulus meluap, encoding salah, guard terlewat).
6. Ukur biaya: waktu enkripsi, waktu per pasien, ukuran ciphertext, dibandingkan dengan waktu plaintext.

### 7.1 Kenapa BFV, bukan skema lain? (anotasi 5)

**Bahasa bayi.** Kita butuh kalkulator rahasia yang (1) menghitung bilangan bulat **persis**, tanpa pembulatan,
karena keputusan akhirnya hanya "Z ≥ 0 atau tidak", dan (2) bisa mengerjakan **ribuan kotak sekaligus**. BFV punya
dua-duanya.

| Skema | Jenis hitungan | Cocok untuk kita? | Alasan |
|---|---|---|---|
| **BFV** | bilangan bulat **eksak** mod t, SIMD ribuan slot | **ya (dipilih)** | ⟨q,xᵢ⟩ dan Zᵢ adalah bilangan bulat; satu perkalian + rotasi; 8192 slot per ciphertext |
| BGV | bilangan bulat eksak mod t, SIMD | **setara** untuk depth 1 | beda utamanya cara mengelola noise; untuk kebutuhan kita fungsinya sama, jadi pilihan BFV vs BGV lebih ditentukan library yang dipakai |
| CKKS | bilangan real **aproksimasi** | tidak | menambah galat kecil pada hasil; tanda Z yang dekat 0 bisa terbalik (Z = 0 tepat di ambang harus dihitung "mirip"), padahal kita butuh tanda yang **eksak** |
| TFHE (Torus) | gerbang per bit dengan bootstrapping | tidak untuk tahap ini | bisa membandingkan langsung, tetapi tanpa SIMD ribuan slot; contoh: Al Aziz et al. 2024 (`doi:10.3390/info15010040`) butuh ±12 menit untuk Hamming/set-maximal pada vektor m = 128 bit |

Sumber: `CLAUDE.md` §3 dan §4 (butir 6), `SLR_Research_Gap_Analysis.md` §1(a). Untuk J1, multiparty/threshold BFV
sudah dipakai dalam literatur genomik dan klinis (PRISM, Akkaya et al. 2025, `doi:10.1093/bioinformatics/btaf468`,
OpenFHE; FAMHE, Froelicher et al. 2021, `doi:10.1038/s41467-021-25972-y`, Lattigo; Geva et al. 2023,
`doi:10.1073/pnas.2304415120`, OpenFHE), sehingga jalur C1 (single-key) → J1 (3 rumah sakit) tetap di skema yang sama.
Catatan: perbandingan tanda Z di J1 dilakukan di MPC, bukan di BFV, karena perbandingan murni di BFV butuh polinomial
derajat tinggi (`CLAUDE.md` §3D).

### 7.2 Catatan jujur untuk C1 (anotasi 6 — dipertahankan dari v2)

Catatan jujur untuk C1: dengan satu kunci, pemegang kunci **melihat nilai Z** (bukan hanya 1 bit).
Jadi C1 **tidak mengklaim keunggulan privasi**; C1 membuktikan kebenaran + biaya.
Privasi 1 bit (tidak ada yang melihat Z) baru di **J1**: 3 rumah sakit memegang potongan kunci,
Z diubah jadi potongan rahasia (Enc2Share + noise flooding), lalu tanda Z dihitung di MPC (MP-SPDZ).
*(Enc2Share = mengubah ciphertext menjadi potongan rahasia aditif yang dipegang tiap rumah sakit, tanpa ada yang
melihat nilai aslinya.)*

---

## 8. Kenapa plaintext wajib dilakukan dulu (ringkas)

| Alasan | Penjelasan |
|---|---|
| Kunci jawaban | Plaintext memberi jawaban benar; versi enkripsi harus sama persis |
| Mutu klinis | Sensitivitas, PPV, ROC dihitung di plaintext, tidak tercampur efek enkripsi |
| Memilih τ | Kalibrasi paling praktis dilakukan di plaintext pada data berlabel. Di C1 pemegang kunci memang melihat Z, dan di J1 Z sengaja tidak dibuka; jadi kalibrasi di plaintext adalah pilihan praktis, **bukan satu-satunya cara** |
| Harga privasi | Waktu FHE − waktu plaintext = biaya yang dibayar untuk privasi |

---

## 9. Definisi MAF: kenapa, bagaimana, dan bagaimana mengujinya (anotasi 7)

### 9.1 Kenapa perlu definisi MAF? (bahasa bayi)

Kita hanya mau memasukkan **stiker yang langka** ke tas, karena stiker yang dimiliki banyak orang tidak membantu mencari
"pasien mirip dengan penyakit langka". Tapi "langka" harus diukur terhadap **sesuatu**: langka di antara siapa?
Kalau kelasnya hanya 104 anak (JPT), satu stiker yang dimiliki 1 anak sudah terlihat "langka", padahal bisa saja
stiker itu umum di kota sebelah. Jadi kita butuh **aturan tertulis** tentang "langka menurut siapa", supaya semua
percobaan memakai aturan yang sama dan bisa diulang.

**Versi teknis:** MAF (*minor allele frequency*) = frekuensi alel yang lebih jarang di suatu populasi. "Langka" = MAF < 1%.
Pada JPT (208 haplotipe), MAF < 1% dalam sampel berarti paling banyak 2 salinan, jadi frekuensinya dapat dihitung
tetapi **resolusinya kasar** (`CLAUDE.md` §3B).

### 9.2 Bagaimana caranya: empat aturan yang diuji di WP1

| Kode | Aturan | Langka menurut siapa |
|---|---|---|
| **A1** | `INFO/EAS_AF` minor < 0,01 | frekuensi pada 504 orang Asia Timur 1000G |
| **A2** | `INFO/AF` minor < 0,01 | frekuensi pada 2.504 orang 1000G (global) |
| **B** | MAF dalam tier < 0,01 | frekuensi pada kohort yang diuji itu sendiri |
| **C** | MAF dalam tier ≤ 0,02 | sama dengan B, lebih longgar |

Semua: SNP biallelic yang polimorfik di tier; carrier = pembawa **alel minor**. Usulan (gerbang G-a): JPT dan EAS
memakai A1, ALL memakai A2.

### 9.3 Bagaimana menguji validitasnya (bahasa bayi)

Kita memeriksa aturan itu seperti memeriksa **timbangan**: (1) apakah angka "frekuensi referensi" di berkas memang
sama dengan yang kita hitung sendiri dari data? (2) apakah dua aturan yang jumlahnya sama juga memilih **stiker yang
sama persis**? (3) apakah aturan menangani kasus "alel jarang justru huruf referensi"? (4) seberapa halus hasilnya:
berapa banyak stiker yang hanya dimiliki satu orang?

### 9.4 Hasil uji (REAL, 24 Nov 2026)

Sumber: `experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL.md` (+ `.json`), skrip
`experiments/scripts/maf_validation_check.py`, PNG proses `experiments/figures/process_log_2026-11-24/01_maf_validation_check_v1_2026-11-24.png`.
Pool dan panel WP1 dibangun ulang persis: **120/120 baris** ringkasan |xᵢ| identik dengan WP1. Waktu jalan 2:19 (diukur).

1. **INFO = sampel yang sama.** INFO/AC cocok persis dengan hitungan ulang pada 2.504 sampel di **1.055.454 / 1.055.454**
   lokus; INFO/AF dan INFO/EAS_AF hanya berbeda karena pembulatan cetak (selisih maks 4,98 × 10⁻⁷ dan 4,92 × 10⁻⁵;
   0 lokus di luar pembulatan; 0 lokus yang keputusan "langka"-nya berubah).
   **Jadi EAS_AF dan AF dihitung dari sampel 1000G yang sama dengan tier EAS dan ALL — bukan referensi independen.**
   Untuk JPT, EAS_AF memuat 104 orang JPT itu sendiri.
2. **Identitas pool per lokus.** EAS: A1 dan B **identik** (198.241 lokus, selisih 0). ALL: A2 dan B **identik**
   (880.724, selisih 0). JPT: A1 dan B **berbeda** — irisan 44.445; 7.228 hanya di A1 (semuanya ≥ 3 salinan di JPT),
   6.611 hanya di B (semuanya tidak langka di EAS).
3. **AF > 0,5.** 23.615 SNP biallelic punya AF > 0,5 (27.032 untuk EAS_AF). Filter memakai min(AF, 1−AF) dan
   menandai pembawa **alel minor**, jadi pada 0,06–1,1% lokus pool alel carrier adalah REF (mis. JPT A1: 228 lokus).
   Di lokus itu `1` berarti 0/0 atau 0/1 — perlu ditulis di metode.
4. **Resolusi (MAC).** Panel JPT A1 (L = 8192): **69,8% singleton, 16,3% doubleton** (±86% lokus dibawa ≤ 2 orang).
   EAS A1: 65,3% / 13,9%. ALL A2: 51,6% / 13,2%. ALL A1: 7,5% lokus punya > 50 salinan di ALL (umum di populasi lain)
   → mendukung ALL memakai A2, bukan A1.

### 9.5 Artinya untuk gerbang G-a

- Usulan **JPT/EAS → A1, ALL → A2 tetap masuk akal**, tetapi alasannya ditulis jujur: frekuensi diambil dari
  **populasi referensi 1000G yang bertumpang tindih** (EAS 504 / global 2.504), dihitung dari sampel yang sama.
  Kalimat lama "filter memakai referensi populasi, sehingga tidak bergantung pada kohort uji" **tidak benar** untuk EAS
  dan ALL, dan hanya sebagian benar untuk JPT.
- Keuntungan nyata A1 untuk JPT: frekuensi diukur pada 1.008 haplotipe, sehingga varian dengan 3–10 salinan di JPT
  bisa tetap dihitung "langka di EAS" (14% slot panel).
- **Belum dijalankan:** cek terhadap referensi independen (gnomAD EAS, ToMMo jMorp 54KJPN) karena butuh unduhan baru;
  usulan dan perkiraan ukuran ada di berkas hasil §5 dan menunggu izin @avip.

---

## 10. Yang harus diputuskan sebelum Langkah A dimulai

1. **Definisi MAF** (gerbang G-a): usulan JPT/EAS → A1 `EAS_AF<0.01`, ALL → A2 `AF<0.01`; bukti di §9.
2. **Rekam kosong di ALL**: usulan dibuang dari indeks (Guard 1).
3. **Aturan panel L**: berapa slot untuk lokus ClinVar, bagaimana sisanya dipilih.
4. **Signature**: k, satu gen atau multi-gen, lokus yang ada di 1000G atau kolom baru (G-c, G-m; §3.3).
5. **Jaccard tingkat gen** di C1: wajib atau opsional (lihat §1A-e).
6. **Jumlah kasus dan split** kalibrasi/uji (per individu; per signature hanya bila ada beberapa signature) (G-l).

Setelah hal-hal ini diputuskan, langkah teknis pertama adalah membangun matriks carrier sekali
(`data/processed/*.npy`) supaya semua perhitungan plaintext cepat dan dapat diulang.
