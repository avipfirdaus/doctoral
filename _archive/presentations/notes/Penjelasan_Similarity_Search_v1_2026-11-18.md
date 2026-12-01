# Penjelasan Proses Similarity Search (Plaintext → Terenkripsi)

*Versi 1, 18 Nov 2026. Lanjutan dari WP1. Dokumen ini menjelaskan rencana; similarity search pada data asli BELUM dijalankan.*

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
4. **Jaccard tingkat gen** di C1: wajib atau opsional.
5. Jumlah kasus dan proporsi data kalibrasi/uji.

Setelah lima hal ini diputuskan, langkah teknis pertama adalah membangun matriks carrier sekali
(`data/processed/*.npy`) supaya semua perhitungan plaintext cepat dan dapat diulang.
