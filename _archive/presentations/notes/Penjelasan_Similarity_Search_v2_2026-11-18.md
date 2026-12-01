# Penjelasan Proses Similarity Search (Plaintext → Terenkripsi)

*Versi 2, 18 Nov 2026 (v2: tambah Bagian 1A — cara dokter klinis vs riset ini). Lanjutan dari WP1. Dokumen ini menjelaskan rencana; similarity search pada data asli BELUM dijalankan.*

> **Status label:** angka WP1 di bawah adalah **REAL** (hasil 15 Nov 2026). Angka contoh di Bagian 4 dan 5 adalah
> **ilustrasi hitungan tangan**, bukan hasil eksperimen. Hasil sebenarnya baru ada setelah WP4a dijalankan.

---

## 1. Gambaran besar dalam satu kalimat

Dokter punya satu pasien (kueri **q**). Kita ingin tahu pasien mana di database (**x₁, x₂, …**) yang punya
kelainan genetik langka yang mirip. Caranya:
**hitung dulu tanpa enkripsi (plaintext) untuk tahu jawaban yang benar dan memilih ambang, lalu hitung lagi
dengan enkripsi dan pastikan jawabannya sama persis.**

```
WP1 (selesai)        Siapkan data: varian mana yang "langka", berapa varian per orang
   ↓
Panel L + spike-in   Pilih L lokus dan buat "pasien sakit tiruan" dari ClinVar
   ↓
WP4a (berikutnya)    Similarity search PLAINTEXT → mana yang benar? ambang τ berapa?
   ↓
WP4                  Similarity search TERENKRIPSI (BFV) → harus identik dengan plaintext; ukur waktu & ukuran
   ↓
J1 (nanti)           Versi 3 rumah sakit + MPC, dibandingkan dengan MPC murni
```

---

## 1A. Cara dokter klinis vs cara riset ini, dan jembatannya

> Bagian ini memakai pengetahuan umum tentang praktik klinis. Nama jaringan, alat, dan paper
> (Matchmaker Exchange, GeneMatcher, Exomiser, Phenomizer, LIRICAL) masih **[PERLU VERIFIKASI]** sebelum dikutip.
> Catatan lengkap: `literature/notes/catatan_metode_similarity_klinis_v1_2026-11-18.md`.

### a. Bagaimana dokter biasanya mencari "pasien mirip" (penyakit langka)

Cara yang paling umum adalah **matchmaking gen + fenotipe**, misalnya lewat jaringan **Matchmaker Exchange (MME)**:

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

Ciri-cirinya:
- Yang dicocokkan adalah **gen** (bukan posisi varian yang persis sama) dan **gejala**.
- Data dikirim **tanpa enkripsi** ke jaringan (atas persetujuan pasien).
- Hasilnya **daftar kandidat berperingkat**, keputusan akhir oleh manusia.
- Pencocokan **varian yang persis sama** juga dipakai, tetapi lebih sebagai pelengkap.

### b. Bagaimana riset ini melakukannya

```
Vektor 0/1 varian langka pasien (q)  ──►  Jaccard tingkat VARIAN, dihitung TERENKRIPSI
                                           ──►  jawaban 1 BIT: mirip / tidak mirip
```

### c. Perbandingan

| Aspek | Praktik klinis (MME) | Riset ini (C1/J1) |
|---|---|---|
| Masukan | gen kandidat + gejala HPO | vektor 0/1 varian langka (tanpa gejala) |
| Satuan pencocokan | gen | posisi varian (C1); gen ditambahkan di J1 |
| Gejala/fenotipe | inti pencocokan | belum dipakai (ditunda ke Tahun 2–3) |
| Keluaran | daftar berperingkat + skor | 1 bit (Mode A: ada yang cocok? Mode B: pasien ini cocok?) |
| Privasi | profil dibuka ke jaringan | data tetap terenkripsi; skor tidak dibuka (J1) |
| Tujuan | menemukan pasien kedua untuk diagnosis / bukti gen baru | membuktikan pencarian kemiripan bisa dihitung terenkripsi dengan benar, murah, dan bocornya terbatas |

### d. Kenapa riset ini tidak langsung meniru cara dokter

1. **Fokus riset adalah kriptografi.** Yang ingin dibuktikan: kemiripan bisa dihitung **tanpa membuka data**.
   Jaccard varian adalah metrik paling sederhana yang cocok dengan enkripsi (depth 1, tanpa pembagian), jadi
   cocok sebagai langkah pertama.
2. **Data publik tidak punya gejala.** 1000 Genomes berisi orang sehat tanpa data fenotipe, jadi pencocokan HPO
   tidak bisa diuji dengan jujur sekarang.
3. **MME butuh gen kandidat yang sudah diinterpretasi dokter.** Pendekatan varian bekerja langsung dari data
   genotipe, sebelum interpretasi.

### e. Jembatan: bagaimana keduanya terhubung

1. **Operasi intinya sama.** "Gen kandidat sama?" adalah Jaccard di atas vektor **gen**: setiap slot = satu gen
   (`1` = pasien punya varian langka/patogenik di gen itu). Rumus Z dan protokol enkripsinya **tidak berubah**,
   hanya L lebih kecil. Artinya protokol kita bisa menjalankan pencocokan ala MME **dalam keadaan terenkripsi**.
2. **Dua skenario uji menutup kedua cara:**
   - **S1 (C1):** pasien kasus membawa varian yang **persis sama** → diuji dengan Jaccard tingkat varian.
   - **S2 (J1):** pasien kasus membawa varian **berbeda di gen yang sama** (seperti kenyataan klinis)
     → Jaccard varian akan gagal, Jaccard tingkat **gen** seharusnya berhasil. Ini menunjukkan kapan masing-masing
     cara tepat.
3. **Gejala HPO bisa menyusul dengan cara yang sama.** Kemiripan HPO pada dasarnya kemiripan himpunan istilah
   yang diberi bobot. Bobot bilangan bulat (Information Content) masih berupa penjumlahan berbobot, jadi
   berpotensi tetap depth 1 (Guard 2 harus dihitung ulang). Ini rencana Tahun 2–3 (kandidat G11).
4. **Keluaran 1 bit = saringan pertama yang aman.** Di MME, langkah terakhir adalah dokter saling menghubungi.
   Di sistem kita, jawaban "ya, ada pasien mirip di RS-2" (Mode A) menjadi **pemicu** langkah yang sama:
   dokter menghubungi RS-2 lewat jalur klinis biasa dengan izin pasien. Bedanya, sebelum ada kecocokan,
   **tidak ada profil pasien yang dibuka** ke siapa pun.
5. **Nilai tambahnya untuk klinik:** banyak rumah sakit atau pasien enggan membagikan profil genetik ke jaringan
   terbuka. Pencarian terenkripsi memungkinkan mereka ikut dalam pencarian tanpa membuka data lebih dulu.

### f. Cara menuliskannya di paper

- **C1 (satu kalimat keterbatasan):** "We evaluate variant-level Jaccard as a minimal encryption-friendly metric;
  clinical matchmaking typically matches at the gene and phenotype level, which our protocol supports by
  re-indexing slots to genes (evaluated in future work)."
- **J1:** tampilkan S1 vs S2 dan Jaccard varian vs gen sebagai hasil utama, lalu posisikan sistem sebagai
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

Dari WP1 (data asli) kita tahu ukuran "tas" tiap orang. Misalnya JPT, filter A1, L = 8192:
median **125 varian** per orang, maksimum di semua tier **238** (masih di bawah batas aman 500).

---

## 3. Langkah A: membuat "soal ujian" (spike-in)

Masalahnya: data 1000 Genomes berasal dari orang sehat. Di JPT hanya **1 orang** yang membawa varian penyakit
ClinVar. Jadi kita **membuat pasien kasus tiruan**:

1. Pilih **k = 20** lokus penyakit asli dari ClinVar (signature penyakit).
2. Ambil sebagian orang sebagai "kasus". Tempelkan signature itu ke vektor mereka, tapi tidak semuanya:
   tiap lokus hanya muncul dengan peluang **70–100% (penetrance)**, supaya mirip kenyataan.
3. Orang lain tetap "kontrol" (tanpa signature).
4. Sekarang setiap pasangan (q, xᵢ) punya **label benar**:
   - kasus–kasus = **seharusnya mirip** (positif),
   - kasus–kontrol = **seharusnya tidak mirip** (negatif).

Tanpa label ini kita tidak bisa mengukur benar atau salah. Di paper ditulis jujur:
*"benchmark terkontrol dengan spike-in sintetis"*, bukan diagnosis klinis.

**Syarat penting:** lokus signature harus **masuk ke panel L**. Karena hanya 43 lokus ClinVar yang ada di 1000G,
panel L harus menyisakan slot untuk lokus spike-in. Aturan pemilihan panel ditetapkan **sebelum** data dibagi.

---

## 4. Langkah B: menghitung kemiripan tanpa enkripsi (plaintext)

Untuk setiap pasangan (q, xᵢ) hitung tiga angka dasar:
- **⟨q, xᵢ⟩** = jumlah varian yang **sama-sama** dimiliki (irisan),
- **|q|** dan **|xᵢ|** = jumlah varian masing-masing.

Dari tiga angka itu, semua metrik bisa dihitung:

| Metrik | Rumus | Artinya |
|---|---|---|
| **Jaccard** (utama) | ⟨q,x⟩ / (|q| + |x| − ⟨q,x⟩) | bagian varian yang sama dari semua varian gabungan |
| Hamming | |q| + |x| − 2⟨q,x⟩ | jumlah posisi yang berbeda (makin kecil makin mirip) |
| Cosine | ⟨q,x⟩ / √(|q|·|x|) | pembanding (butuh depth 2 di FHE) |
| Jaccard tingkat gen | Jaccard, tapi tiap posisi = satu **gen** | mendekati cara klinik (Matchmaker Exchange) |

Pada contoh kecil di Bagian 2:
- q vs x₁: irisan = 3 → Jaccard = 3 / (4+3−3) = **0,75** → mirip
- q vs x₂: irisan = 0 → Jaccard = 0 / 7 = **0** → tidak mirip

### Contoh yang lebih realistis (ilustrasi, bukan hasil)

Ambil ukuran dari WP1 (JPT, A1, L = 8192, median 125 varian latar) dan signature k = 20 dengan penetrance 85%:

| | Isi vektor (perkiraan) | Irisan dengan q | Jaccard | Hamming |
|---|---|---|---|---|
| q (kasus) | 125 latar + 17 signature = 142 | — | — | — |
| x_A (kasus lain) | 142 | ≈ 14 (signature bersama) | 14/270 ≈ **0,052** | 256 |
| x_B (kontrol biasa) | 125 | ≈ 1 (kebetulan) | 1/266 ≈ **0,004** | 265 |
| x_C (kontrol dengan sedikit varian) | 60 | 0 | 0/202 = **0** | **202** |

Pelajaran dari tabel ini:
1. **Jaccard memisahkan kasus dan kontrol dengan jelas** (0,052 vs 0,004, sekitar 13×), walaupun angkanya kecil.
2. **Hamming tertipu ukuran tas.** x_C sama sekali tidak berbagi varian, tapi jarak Hamming-nya (202) **lebih kecil**
   dari pasien yang benar-benar mirip (256). Hamming menganggap orang dengan sedikit varian "mirip semua orang".
   Inilah alasan Jaccard dipakai (masalahnya **bias ukuran |x|**, bukan "inflasi 0-0").
3. **Ambang τ jauh dari 1/2.** Karena varian latar banyak, Jaccard kasus–kasus kecil. Ambang 1/2 di skrip uji
   hanya contoh aljabar; τ yang benar harus **dicari dari data** (Langkah C).

---

## 5. Langkah C: memilih ambang τ dan mengukur seberapa bagus

Sistem terenkripsi nanti hanya menjawab **ya/tidak** (Jaccard ≥ τ?). Jadi kita harus memilih τ.

1. **Bagi data** per individu dan per signature: **data kalibrasi** dan **data uji** (tidak boleh tercampur).
2. Di data kalibrasi, coba banyak τ dan gambar **kurva ROC** (benar-positif vs salah-positif) dan **PR**
   (presisi vs recall; lebih jujur untuk penyakit langka karena kasusnya sedikit).
3. Pilih τ, lalu ubah ke pecahan sederhana **τ = a/b** dengan penyebut kecil (mis. 1/20), supaya aman dari
   meluber modulus (Guard 2).
4. Di data uji, laporkan pada τ itu: **sensitivitas** (berapa kasus mirip yang ditemukan), **salah positif**,
   **PPV**, plus interval kepercayaan (bootstrap).
5. **Pecah hasilnya** per ukuran |xᵢ|, per tier (JPT / EAS), dan per penetrance — metode yang bagus rata-rata
   bisa gagal di kelompok tertentu.
6. Lakukan untuk Jaccard, Hamming, cosine, dan Jaccard tingkat gen, supaya perbandingannya adil.

Ingat aturan proyek: τ adalah **parameter kueri** yang dipilih dari data. Jangan pernah menulis
"ambang yang disepakati rumah sakit".

---

## 6. Langkah D: trik tanpa pembagian (Z_i)

Enkripsi BFV bisa menambah dan mengali, tapi **tidak bisa membagi**. Jaccard punya pembagian. Triknya,
kalikan silang:

```
⟨q,x⟩ / (|q|+|x|−⟨q,x⟩) ≥ a/b    ⇔    Z = (a+b)·⟨q,x⟩ − a·(|q|+|x|) ≥ 0
```

Contoh dengan τ = 1/20 (a = 1, b = 20) dari tabel ilustrasi:
- q vs x_A: Z = 21·14 − 1·(142+142) = 294 − 284 = **+10 → mirip (1)**
- q vs x_B: Z = 21·1 − 1·(142+125) = 21 − 267 = **−246 → tidak mirip (0)**

Dua pengaman:
- **Guard 1:** q dan xᵢ tidak boleh kosong. Kalau keduanya kosong, Z = 0 dan sistem salah bilang "mirip".
  WP1: tidak ada vektor kosong di JPT/EAS; di ALL ada sedikit (0–26 di L=4096, 0–2 di L=8192) → dibuang dari indeks.
- **Guard 2:** nilai Z harus muat di rentang modulus t. WP1: maks 238 varian < 500, jadi aman.

Trik ini **bukan klaim baru** (sudah ada di literatur); yang kita uji adalah penerapannya pada varian langka asli.

---

## 7. Langkah E: versi terenkripsi (C1, satu kunci)

1. Pasien database dan kueri dienkripsi BFV (n = 8192 slot, satu pasien = satu ciphertext).
2. Server mengali slot demi slot lalu menjumlahkan dengan rotasi → mendapat ⟦⟨q,x⟩⟧ (**depth 1**).
3. Server menghitung ⟦Z⟧ = (a+b)·⟦⟨q,x⟩⟧ − a·(⟦|q|⟧ + ⟦|x|⟧).
4. Pemegang kunci mendekripsi Z dan melihat tandanya.
5. **Cek ekuivalensi:** bit hasil enkripsi dibandingkan dengan bit plaintext untuk **setiap pasangan**.
   Target: **0 perbedaan**. Kalau berbeda → ada bug (modulus meluber, encoding salah, guard terlewat).
6. Ukur biaya: waktu enkripsi, waktu per pasien, ukuran ciphertext, dibandingkan dengan waktu plaintext.

Catatan jujur untuk C1: dengan satu kunci, pemegang kunci **melihat nilai Z** (bukan hanya 1 bit).
Jadi C1 **tidak mengklaim keunggulan privasi**; C1 membuktikan kebenaran + biaya.
Privasi 1 bit (tidak ada yang melihat Z) baru di **J1**: 3 rumah sakit memegang potongan kunci,
Z diubah jadi potongan rahasia (Enc2Share + noise flooding), lalu tanda Z dihitung di MPC (MP-SPDZ).

---

## 8. Kenapa plaintext wajib dilakukan dulu (ringkas)

| Alasan | Penjelasan |
|---|---|
| Kunci jawaban | Plaintext memberi jawaban benar; versi enkripsi harus sama persis |
| Mutu klinis | Sensitivitas, PPV, ROC dihitung di plaintext, tidak tercampur efek enkripsi |
| Memilih τ | Ambang hanya bisa dikalibrasi dengan melihat skor; di FHE skornya tersembunyi |
| Harga privasi | Waktu FHE − waktu plaintext = biaya yang dibayar untuk privasi |

---

## 9. Yang harus diputuskan sebelum Langkah A dimulai

1. **Definisi MAF** (gerbang a): usulan JPT/EAS → A1 `EAS_AF<0.01`, ALL → A2 `AF<0.01`.
2. **Aturan panel L**: berapa slot untuk lokus ClinVar, bagaimana sisanya dipilih.
3. **Signature**: satu gen (mis. LZTR1 / CHEK2) atau multi-gen.
4. **Jaccard tingkat gen** di C1: wajib atau opsional (lihat Bagian 1A-e).
5. Jumlah kasus dan proporsi data kalibrasi/uji.

Setelah lima hal ini diputuskan, langkah teknis pertama adalah membangun matriks carrier sekali
(`data/processed/*.npy`) supaya semua perhitungan plaintext cepat dan dapat diulang.
