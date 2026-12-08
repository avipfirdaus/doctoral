# C1 — Penjelasan dari akar (gabungan v1 + riwayat pembahasan)

> Versi 2, 2026-12-08. Menggabungkan dua sumber:
> 1. **Bagian 1** = `C1_Penjelasan_Dari_Akar_v1_2026-12-07.md` (dokumen penjelasan utuh).
> 2. **Bagian 2** = seluruh pertanyaan dan jawaban tertulis dari sesi "Kontribusi Utama Dan Output C1" (handoff `kontribusi-utama-dan-output-c1-g54xn-20261208-100558`, sesi Antigravity 59253aad, 2026-12-07). Blok penalaran internal dan keluaran perintah shell yang terpotong tidak disalin; hanya pertanyaan dan jawaban yang dipertahankan.

---

# Bagian 1 — Penjelasan dari akar (dokumen v1)

# C1 dijelaskan dari akar: masalah, langkah, hasil, kontribusi

> Sumber: naskah [C1_master_v3_2026-12-07.tex](file:///home/vipkas/Documents/doctoral/papers/C1_master_2027/C1_master_v3_2026-12-07.tex), tabel `experiments/results/c1_tables_v4_2026-12-07/`, [CLAUDE.md](file:///home/vipkas/Documents/doctoral/CLAUDE.md), dan [MASTER_RESEARCH_PLAN.md](file:///home/vipkas/Documents/doctoral/MASTER_RESEARCH_PLAN.md). Posisi repo: commit `8701853` (WP6).

---

## 0. Peta besar dalam satu gambar

```mermaid
flowchart TD
    A["MASALAH: pasien penyakit langka tersebar di banyak RS, genom tidak boleh dibagikan"] --> B["JUDUL PhD: Encrypted Similar-Patient Search for Rare Disease"]
    B --> C1["C1 (tahun 1): versi 1 kunci, buktikan hitungannya benar, murah, dan ukur kebocorannya"]
    C1 -->|"kelemahan C1: RS pemegang kunci bisa mengintip"| J1["J1 (tahun 1): kunci dibagi 3 RS + MPC, hanya 1 bit yang dibuka"]
    J1 --> C2["C2 (tahun 2): pencarian lebih cepat dari O(N), pakai LSH"]
    C2 --> J2["J2 (tahun 2-3): t-of-M RS, tahan RS offline, WAN"]
    J2 --> J3["J3 (tahun 3): survei, atau pertahanan terhadap penanya jahat"]
```

**Inti alurnya:** C1 adalah batu pertama. C1 membuktikan **mesin hitungnya** (Jaccard terenkripsi) benar dan layak, lalu **jujur menunjukkan lubangnya**. Lubang itulah yang jadi alasan J1 ada.

---

## 1. Akar masalah (kenapa riset ini perlu)

1. **Penyakit langka itu langka.** Satu rumah sakit biasanya hanya punya 0–2 kasus. Untuk menemukan pasien yang mirip, dokter harus mencari di banyak rumah sakit.
2. **Data genom sangat sensitif.** Genom yang bocor tidak bisa "diganti" seperti password, dan ikut membuka data keluarga pasien. Jadi rumah sakit tidak boleh saling mengirim genom.
3. **Membuka skor saja pun berbahaya.** Penelitian serangan *beacon* (Shringarpure 2015, von Thenen 2019, Saleem 2025) menunjukkan bahwa jawaban berulang, bahkan yang hanya berupa angka atau ya/tidak, bisa dipakai untuk merekonstruksi genom.

**Pertanyaan dokter yang mau dijawab:**
> "Apakah ada pasien di RS lain yang **berbagi varian genetik langka** dengan pasien saya?" Pertanyaan ini harus dijawab **tanpa** ada pihak yang melihat genom siapa pun.

---

## 2. Istilah dasar (supaya tidak ada yang terlewat)

| Istilah | Arti sederhana | Kenapa penting di C1 |
|---|---|---|
| **VCF 1000 Genomes chr22** | File genotipe publik berisi 2.504 orang, dipakai hanya kromosom 22 | Data "latar" yang nyata (REAL) |
| **Tier JPT / EAS / ALL** | JPT = 104 orang Jepang, EAS = 504 orang Asia Timur, ALL = 2.504 orang semua populasi | Menguji 3 ukuran dan 3 tingkat kepadatan data |
| **Varian langka (MAF < 1%)** | Posisi DNA yang alel minornya dibawa < 1% populasi | Penyakit langka biasanya disebabkan varian langka |
| **Vektor 0/1** ($\mathbf{q}$, $\mathbf{x}_i$) | Satu pasien = deretan 4.096 atau 8.192 angka; 1 = membawa varian langka di posisi itu | Bentuk yang bisa dienkripsi dan dihitung |
| $\mathbf{q}$ | Pasien milik dokter (kueri) | |
| $\mathbf{x}_i$ | Pasien ke-$i$ di database RS | |
| $c_i = \langle \mathbf{q},\mathbf{x}_i\rangle$ | Jumlah varian langka yang **sama** | "Irisan" |
| $\lvert\mathbf{q}\rvert, \lvert\mathbf{x}_i\rvert$ | Jumlah varian langka masing-masing pasien | "Ukuran" |
| **Jaccard** | Irisan dibagi gabungan: $c_i / (\lvert\mathbf{q}\rvert+\lvert\mathbf{x}_i\rvert-c_i)$ | Ukuran kemiripan yang adil terhadap ukuran |
| **Hamming** | Jumlah posisi yang berbeda | Pembanding. Kelemahannya bias ukuran: pasien dengan sedikit varian terlihat "dekat" dengan semua orang |
| **Ambang $\tau = a/b$** | Batas "mirip". Contoh: $1/45$ berarti Jaccard ≥ 1/45 dianggap mirip | Parameter yang dipilih saat kueri |
| **Enkripsi homomorfik (HE)** | Enkripsi yang memungkinkan penjumlahan dan perkalian **tanpa membuka data** | Inti teknologinya |
| **BFV** | Jenis HE untuk bilangan bulat yang **eksak** (tidak ada pembulatan) | Skema utama C1 (pustaka OpenFHE) |
| **Paillier** | Jenis HE yang lebih lama, hanya bisa penjumlahan | Pembanding biaya dan privasi |
| **Kunci tunggal (single-key)** | Hanya 1 pihak (RS pemegang kunci, KH) yang bisa membuka sandi | Batasan C1 yang disengaja |
| **SYNTHETIC spike-in** | Kasus penyakit buatan: varian patogen ClinVar gen *PLA2G6* "ditanam" ke pasien nyata | Supaya ada "kunci jawaban" (siapa yang benar-benar mirip) |

---

## 3. Tiga hambatan teknis dan cara C1 mengatasinya

### Hambatan 1: HE tidak bisa membagi
Jaccard butuh pembagian, sedangkan BFV hanya bisa tambah dan kali.
**Solusi:** kalikan silang (*cross-multiply*), sehingga pembagian hilang:

$$J \ge \frac{a}{b} \iff Z_i = (a+b)\,c_i - a(\lvert\mathbf{q}\rvert+\lvert\mathbf{x}_i\rvert) \ge 0$$

Jadi cukup lihat **tanda** $Z_i$: positif atau nol berarti mirip, negatif berarti tidak. Hanya perlu **1 perkalian** ($\mathbf{q}\odot\mathbf{x}_i$), disebut *depth 1*, sehingga parameternya kecil dan hitungannya cepat.
*(Rumus ini bukan temuan C1, sudah ada di Shimizu 2015 dan Essex 2019.)*

### Hambatan 2: kasus tepi bisa menipu
- **Guard 1:** kalau $\mathbf{q}$ dan $\mathbf{x}_i$ sama-sama kosong, $Z_i = 0$ dan dianggap "mirip" padahal 0/0. Solusinya: wajib $1 \le \lvert\mathbf{q}\rvert, \lvert\mathbf{x}_i\rvert \le 500$.
- **Guard 2:** BFV menghitung "modulo $t$", jadi angka yang terlalu besar bisa meluap dan tandanya terbalik. Solusinya: pakai $t = 1.032.193$ dan hanya izinkan $a/b$ yang aman, yaitu $\max(2aw,(b-a)w) \le (t-1)/2$.

### Hambatan 3: dokter bisa mengirim kueri curang
Contohnya mengisi angka 2, −1, angka acak, atau mengaku $\lvert\mathbf{q}\rvert$ palsu, supaya bisa memancing informasi.
**Solusi:**
- $\lvert\mathbf{q}\rvert$ **dihitung ulang** dari $\mathbf{q}$ terenkripsi, bukan dipercaya dari pengakuan dokter.
- **Cek biner acak** sebanyak 3 kali: $\sum r_\ell \cdot q_j(q_j - m_j) = 0$ hanya bila semua $q_j$ bernilai 0/1 di tempat yang benar.
- Urutan perkaliannya diatur supaya tidak meluap. *(Idenya dari EdalatNejad 2023 dan Shimizu 2015.)*

---

## 4. Siapa saja yang terlibat dan alurnya (model sistem C1)

| Pihak | Pegang apa | Boleh tahu apa |
|---|---|---|
| **Dokter (clinician)** | $\mathbf{q}$ dan $\tau$ | Hanya bit jawaban (mirip/tidak) |
| **Cloud** | $\llbracket\mathbf{x}_i\rrbracket$ terenkripsi dari 3 RS | Tidak bisa membuka apa pun |
| **KH (RS pemegang kunci)** | Kunci rahasia $sk$ dan datanya sendiri | Membuka hasil cek dan $Z_i$ (di sinilah **lubangnya**) |
| **2 RS lain** | Data sendiri, sudah dititipkan ke cloud dalam keadaan terenkripsi | Harus percaya cloud dan KH tidak berkolusi |

```mermaid
sequenceDiagram
    participant D as Dokter
    participant C as Cloud
    participant K as RS pemegang kunci (KH)
    Note over C: 3 RS sudah menitipkan x_i terenkripsi
    D->>C: kirim q terenkripsi (256,8 KiB)
    C->>C: hitung |q| dan 3 cek biner (masih terenkripsi)
    C->>K: kirim |q| dan nilai cek terenkripsi
    K->>K: buka, terima hanya jika 1 ≤ |q| ≤ 500 dan semua cek = 0
    K-->>C: OK atau tolak
    C->>C: hitung Z_i untuk semua N pasien (depth 1)
    C->>K: kirim Z_i terenkripsi
    K->>K: buka Z_i, ambil tandanya
    K->>D: hanya bit b_i = [Z_i ≥ 0] (atau 1 bit OR)
```

> [!IMPORTANT]
> Dokter memang hanya menerima **bit**, tetapi **KH melihat nilai $Z_i$ utuh**. Ini kelemahan utama desain kunci tunggal, dan C1 sengaja mengukurnya (lihat §6 bagian 5).

---

## 5. Data uji (dari mana "kunci jawaban"-nya)

1. Ambil 1000G chr22 v5b, lalu pilih varian dengan MAF < 1% (EAS_AF untuk JPT/EAS, AF untuk ALL). Susun panel berisi 4.032 atau 8.128 posisi ditambah 64 slot cadangan, sehingga L = 4.096 atau 8.192.
2. Hasilnya cukup jarang (median jumlah varian per pasien): JPT 61/125, EAS 15/31, ALL 6/12. ALL paling jarang karena MAF dihitung global.
3. **Tanam penyakit buatan:** gen *PLA2G6* punya 4 varian patogen ClinVar. Tiap "kasus" diberi 2 dari 4 varian itu (10 kasus kalibrasi + 10 kasus uji per tier), lalu diulang dengan **20 seed acak**.
   - Dua kasus berbagi minimal 1 varian dengan peluang 5/6. Artinya plafon deteksinya sekitar 83%.
4. **Ambang $\tau$ tidak dikarang.** $\tau$ dipilih otomatis di data kalibrasi (indeks Youden = TPR − FPR maksimum), lalu diuji di data terpisah.

> [!NOTE]
> Tulis selalu: **"REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in"**. Ini benchmark terkontrol, bukan diagnosis klinis.

---

## 6. Lima hal yang diuji, beserta output dan angkanya

| # | Pertanyaan | Output di naskah | Hasil utama |
|---|---|---|---|
| 1 | Data seperti apa? | **Table I** | 3 tier × 2 panjang L. Rekaman kosong yang dibuang: ALL 26 (L=4096) dan 1 (L=8192) |
| 2 | Apakah Jaccard lebih baik dari Hamming? | **Fig. 2, Table II** | AUC Jaccard **0,675–0,896**, Hamming **0,470–0,494** (lebih buruk dari tebakan acak), ukuran saja 0,550–0,642 |
| 2b | Apakah hasil terenkripsi = hasil biasa? | Table II | BFV **0 salah / 292.440**, Paillier **0 / 264.880**, plaintext 0 / 225 juta |
| 3 | Berapa biayanya? | **Fig. 3, Table III** | Lihat tabel biaya di bawah |
| 4 | Apakah kueri curang ditolak? | **Table IV** | **234/234 ditolak**, 12/12 kueri valid diterima, Guard 2 960/960 eksak |
| 5 | Berapa yang bocor ke KH? | **Fig. 4** | $c_i$ dan $\lvert\mathbf{q}\rvert$ bocor **100%** (1.500/1.500). Varian kueri yang terbukti: JPT 0%, EAS 0–1,4%, **ALL 57,5–76,7%** |

### Biaya per kueri (Table III, N = seluruh pasien di tier)
| Tier, L | N | BFV (termasuk dekripsi) | Paillier online (termasuk dekripsi) | Paillier, persiapan sekali pakai |
|---|---|---|---|---|
| JPT, 8192 | 104 | 2,67 s | 0,95 s | 210,9 s |
| EAS, 8192 | 504 | **12,45 s** | **3,91 s** | **222,8 s** |
| ALL, 8192 | 2.503 | 61,33 s | 18,93 s | 272,5 s |

**Cara membaca tabel ini:** Paillier terlihat lebih cepat, **tetapi** (a) butuh persiapan ratusan detik untuk **setiap** kueri, (b) dokter melihat **skor $Z_i$ utuh**, dan (c) tidak ada cek kueri curang. BFV tidak butuh persiapan dan dokter hanya mendapat bit, tetapi **KH yang melihat $Z_i$**. Jadi ini **trade-off**, bukan soal siapa yang menang.

### Temuan jujur tambahan (penting saat ditanya reviewer)
- **Di tier jarang (EAS/ALL), Jaccard pada $\tau$ Youden hampir sama dengan aturan sederhana "berbagi ≥ 1 varian".** Perbedaan keputusannya hanya 0,8–1,9%. Jaccard baru unggul di JPT yang lebih padat (FPR 0,41 vs 0,72).
- **Mode ketat ($a \cdot w_{\min} > b$) melumpuhkan sensitivitas.** Mode ini memblokir kueri "pancingan" $c_i \le 1$, tetapi $\tau$ yang terkalibrasi justru berada di wilayah itu. Akibatnya TPR jatuh ke 0 di 10 dari 11 baris. Ini **trade-off privasi–utilitas**, jadi mode ketat hanya opsi.
- **Kenapa ALL paling bocor?** Pasiennya sangat jarang (sekitar 6–12 varian). Begitu KH tahu $c_i$ untuk pasien yang variannya sedikit, posisi mana yang dimiliki kueri hampir pasti ketahuan. Di JPT yang padat, terlalu banyak kombinasi yang mungkin, sehingga tidak ada yang bisa dibuktikan.
- Angka kebocoran ini **batas bawah**, karena serangan memakai *linkage disequilibrium* (LD) belum dimodelkan.

---

## 7. Kontribusi utama C1 (yang boleh diklaim)

**Yang TIDAK diklaim** (sudah ada sebelumnya, wajib dikutip):
- Rumus Jaccard tanpa pembagian: Shimizu 2015, Essex 2019.
- Rilis 1 bit, bukan skor: Salem 2019, Pratapa & Essex 2024.
- Menghitung ulang $\lvert\mathbf{q}\rvert$ dan cek biner acak di BFV: Shimizu 2015, EdalatNejad 2023.
- "Pertama" untuk pencarian pasien serupa dengan FHE: ada PatDiscover 2025 dan PRISM 2025.

**Yang diklaim (3 kontribusi):**
1. **Pipeline BFV depth-1 yang utuh** untuk pencocokan varian langka. Isinya Guard 1 + Guard 2 + norma yang dihitung ulang + 3 cek biner yang urutan perkaliannya aman, dengan parameter konkret ($n = 8192$, $t = 1.032.193$).
2. **Bukti mutu dan biaya di data nyata.** Jaccard jauh di atas Hamming, setara dengan aturan "≥1 varian" di data jarang, nol kesalahan enkripsi, plus perbandingan biaya dan privasi BFV vs Paillier yang adil.
3. **Analisis kebijakan dan kebocoran yang eksak.** Kebocoran ke KH dihitung dengan ILP, dan dampak mode ketat terhadap sensitivitas diukur.

**Satu kalimat untuk Sensei atau reviewer:**
> "C1 tidak menemukan primitif kripto baru. C1 merakit primitif yang sudah ada menjadi sistem pencarian pasien varian langka terenkripsi yang eksak, menolak kueri curang, dan murah, lalu **mengukur secara jujur** apa yang bocor ketika kunci dipegang satu rumah sakit."

---

## 8. Jembatan C1 ke J1 (supaya tidak putus)

| Kelemahan C1 | Solusi di J1 |
|---|---|
| Satu KH memegang kunci dan melihat $Z_i$ | Kunci dibagi **3 RS (3-of-3)**, tidak ada satu pihak pun yang bisa membuka sendiri |
| KH membuka $Z_i$ lalu mengambil tandanya | **Enc2Share + noise flooding**: $Z_i$ diubah jadi pecahan rahasia, lalu tandanya diambil di **MPC (MP-SPDZ, edaBits)**. Yang keluar hanya 1 bit |
| Cek kueri dan anggaran kueri ada di luar sistem | Kebijakan kueri ditegakkan di dalam MPC, plus **Query Budget $B$** |
| Kebocoran kueri berulang belum dibuktikan | Bukti formal (simulasi, batas entropi) |
| Hanya waktu komputasi, tanpa jaringan | Benchmark **LAN/WAN** dibanding MPC murni |

---

## 9. Jejak pekerjaan (urutan dari akar sampai naskah)

| Langkah | Apa yang dikerjakan | Folder hasil |
|---|---|---|
| Uji kelayakan OpenFHE | Rotasi, row-swap, depth 1 (SYNTHETIC) | [openfhe_feasibility_v2_SYNTHETIC_2026-11-25](file:///home/vipkas/Documents/doctoral/experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25) |
| WP1b | VCF → vektor carrier 0/1 nyata, panel, R = 64 | [wp1b_carrier_REAL_2026-12-01](file:///home/vipkas/Documents/doctoral/experiments/results/wp1b_carrier_REAL_2026-12-01) |
| WP4a | Jaccard vs Hamming tanpa enkripsi, spike-in PLA2G6, kalibrasi $\tau$ | [wp4a_plaintext_…_v2_2026-12-06](file:///home/vipkas/Documents/doctoral/experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06) |
| WP4 | BFV OpenFHE lengkap: guard, cek biner, 0 mismatch | [wp4_bfv_singlekey_…_2026-12-06](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06) |
| WP4b | Pembanding Paillier | [wp4b_paillier_…_2026-12-06](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06) |
| LEAK1 | Serangan ILP oleh KH | [leak1_c1_keyholder_…_2026-12-06](file:///home/vipkas/Documents/doctoral/experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06) |
| WP5c | Ukur ulang latensi di mesin idle (angka final) | [wp5c_idle_remeasure_2026-12-07](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07) |
| WP5a | Gambar F1–F4 dan tabel T1–T4 (v4) | [c1_tables_v4_2026-12-07](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07), `figures/C1_*_v4_2026-12-07.*` |
| WP5b/WP6 | Naskah 6 halaman + review independen | [C1_master_v3_2026-12-07.tex](file:///home/vipkas/Documents/doctoral/papers/C1_master_2027/C1_master_v3_2026-12-07.tex) |

---

## 10. Hal yang bisa bikin "salah sambung" (perlu kamu sadari)

> [!WARNING]
> **Dokumen kanonik belum sinkron dengan naskah C1 sekarang.**
> - [MASTER_RESEARCH_PLAN.md §4](file:///home/vipkas/Documents/doctoral/MASTER_RESEARCH_PLAN.md) dan CLAUDE.md §2 masih menulis C1 = **ICCE-TW 2 halaman, hanya G1, satu tabel latensi, tier JPT + EAS**.
> - Naskah yang ada sekarang = **naskah induk 6 halaman** (keputusan Q50–Q53, 6 Des). Isinya juga mencakup **tier ALL**, **pembanding Paillier**, **kebijakan kueri**, dan **analisis kebocoran ILP**. Versi 2 halaman baru akan diturunkan kalau venue akhirnya ICCE-TW. Kandidat lain: COMPSAC 2027, short paper 6 halaman, tenggat 31 Jan.
> - Perbandingan di C1 adalah **BFV vs Paillier, bukan FHE vs MPC**. Benchmark melawan MPC (G3) sepenuhnya ada di J1.

**Yang masih terbuka:**
- Venue final (menunggu Sensei). Ini menentukan versi 6 halaman atau 2 halaman.
- Teks pengungkapan penggunaan AI di acknowledgments (ikut aturan venue).
- Naskah `.tex` belum pernah dikompilasi di mesin Linux (TeX belum terpasang). Halaman ≤ 6 dan *overfull* T2 belum dicek.
- Temuan minor review (REV30 m1–m5) dijadwalkan masuk revisi berikutnya.

---

# Bagian 2 — Riwayat pembahasan sesi

## Q1 — Intinya apa kontribusi utama C1, output, dan apa yang dilakukan (bahasa sederhana)

Intinya apa yg menjadi kontribusi utama C1 ini dan output serta yg dilakukan ngapain sih deng bhs sderhnanya

### Jawaban (ringkas, sebelum penjelasan Bagian 1)


Maaf tadi berhenti di tengah jalan. Saya Antigravity, asisten AI di workspace ini (sekarang jalan di model Claude Opus 5.5). Saya sudah baca draf terbarunya, [C1_master_v3_2026-12-07.tex](file:///home/vipkas/Documents/doctoral/papers/C1_master_2027/C1_master_v3_2026-12-07.tex). Ini penjelasan sederhananya.

## Masalahnya apa?
Pasien penyakit langka tersebar di banyak rumah sakit. Dokter ingin tahu: **"Ada nggak pasien lain yang varian genetik langkanya mirip dengan pasien saya?"** Tapi data genom tidak boleh dibagikan. Membuka skor kemiripan mentah saja juga berbahaya, karena dari skor itu genom bisa direkonstruksi.

## Yang dilakukan C1
1. **Ubah genom jadi deretan 0/1.** Angka 1 berarti pasien membawa varian langka (MAF < 1%) di posisi itu. Datanya 1000 Genomes kromosom 22 (JPT, EAS, ALL), dengan 4.096 atau 8.192 posisi.
2. **Ukur kemiripan pakai Jaccard**, yaitu jumlah varian yang sama dibagi jumlah gabungan varian. Masalahnya, data terenkripsi tidak bisa dibagi. Jadi rumusnya diubah ke bentuk tanpa pembagian: cukup cek apakah $Z_i = (a+b)c_i - a(|\mathbf{q}|+|\mathbf{x}_i|) \ge 0$.
3. **Hitung semuanya dalam keadaan terenkripsi** (BFV di OpenFHE, cukup satu kali perkalian). Ditambah:
   - **Guard 1:** menolak vektor kosong, supaya tidak muncul hasil "cocok palsu".
   - **Guard 2:** menjaga angkanya tidak "meluap" (wrap-around).
   - **Cek kueri:** kueri yang tidak valid (bukan 0/1, atau ukurannya aneh) langsung ditolak.
4. **Bandingkan dengan Paillier**, metode enkripsi lain yang kuncinya dipegang dokter.
5. **Ukur kebocorannya secara jujur.** Rumah sakit pemegang kunci ternyata bisa mengintip sebagian isi kueri dokter.

## Kontribusi utama
Kami **tidak** mengklaim menemukan rumus atau teknik kripto baru, karena semuanya sudah pernah ada (Shimizu 2015, EdalatNejad 2023, dan lain-lain). Kontribusinya ada tiga:
1. **Merakit sistem BFV yang utuh dan aman dipakai** untuk pencocokan varian langka: Guard 1–2, cek kueri, kedalaman 1.
2. **Bukti di data nyata** bahwa Jaccard lebih baik daripada Hamming, sekaligus perbandingan biaya BFV dengan Paillier.
3. **Analisis jujur soal untung-rugi privasi**: apa yang bocor, ke siapa, dan seberapa banyak.

## Outputnya (angka utama)
| Hasil | Angka |
|---|---|
| Akurasi Jaccard (AUC) | 0,68–0,90, sedangkan Hamming cuma 0,47–0,49 (lebih buruk dari tebakan acak) |
| Ketepatan hasil terenkripsi | 0 salah dari 292.440 hitungan BFV, dan 0 dari 264.880 hitungan Paillier |
| Kecepatan (504 pasien, 8.192 posisi) | BFV ±12,5 detik per kueri. Paillier ±3,9 detik, tapi butuh persiapan ±223 detik yang hanya bisa dipakai sekali, dan dokter jadi melihat skor mentah |
| Penolakan kueri tidak valid | 234 dari 234 ditolak |
| Kebocoran | Rumah sakit pemegang kunci bisa tahu sampai 76,7% varian di kueri dokter (tier ALL) |

## Satu kalimat
**C1 menunjukkan bahwa pencarian pasien mirip berbasis varian langka bisa dijalankan terenkripsi dengan hasil tepat dan biaya wajar. Tapi kalau kuncinya dipegang satu rumah sakit, masih ada kebocoran. Kelemahan inilah yang jadi alasan J1 memakai kunci bersama 3 rumah sakit plus MPC yang hanya membuka jawaban 1 bit (mirip / tidak mirip).**

Tinggal satu hal yang masih harus kamu putuskan: teks pernyataan penggunaan AI di bagian acknowledgments. Teks itu disesuaikan dengan aturan venue, dan venue finalnya masih menunggu keputusan Sensei.

## Q2 — Minta penjelasan komprehensif dari akar, tanpa salah sambung

Intinya apa yg menjadi kontribusi utama C1 ini dan output serta yg dilakukan ngapain sih deng bhs sderhnanya dan komprehensif mulai root nya dari awal agar saya tidak ada miss linking conneting

### Jawaban

Saya tulis penjelasan lengkapnya dari akar di [C1_Penjelasan_Dari_Akar_v1_2026-12-07.md](file:///home/vipkas/.local/share/ghostex/exports/kontribusi-utama-dan-output-c1-g54xn-20261208-100558-files/C1_Penjelasan_Dari_Akar_v1_2026-12-07.md). Kamu bisa buka di sini dengan `/artifact`. Isinya: masalah awal, istilah dasar, alur sistem, data uji, lima eksperimen dengan Fig/Table dan angkanya, kontribusi, jembatan ke J1, dan link ke tiap folder hasil.

Benang merahnya begini:

**Masalah:** pasien penyakit langka tersebar di banyak rumah sakit, genomnya tidak boleh dibagikan, dan skor kemiripan pun bisa dipakai membongkar genom.
→ **Solusi C1:** genom diubah jadi deretan 0/1 varian langka, lalu kemiripannya dicek dengan Jaccard dalam keadaan terenkripsi. Enkripsi ini tidak bisa membagi, jadi rumusnya diubah ke bentuk tanpa pembagian (cek apakah $Z_i \ge 0$).
→ **Ditambah pengaman:** Guard 1 (tolak vektor kosong), Guard 2 (cegah angka meluap), dan cek kueri curang.
→ **Diuji di data nyata:** 1000 Genomes kromosom 22, dengan kasus penyakit buatan dari gen *PLA2G6*.
→ **Hasilnya:**
- hitungan terenkripsi tepat semua (0 salah);
- Jaccard jauh lebih baik dari Hamming;
- biaya ±12 detik per kueri untuk 504 pasien;
- semua kueri curang ditolak.
→ **Kelemahan yang ditemukan sendiri:** rumah sakit pemegang kunci bisa mengintip sampai 76,7% isi kueri.
→ **Inilah alasan J1:** kunci dibagi ke 3 rumah sakit, plus MPC yang hanya membuka jawaban 1 bit.

Dua hal yang perlu kamu tahu supaya tidak salah sambung (ada di §10 dokumen):
1. **Dokumen acuan belum ikut diperbarui.** MASTER_RESEARCH_PLAN dan CLAUDE.md masih menyebut C1 = ICCE-TW 2 halaman yang isinya cuma rumus Jaccard. Padahal naskah sekarang sudah 6 halaman, dan sudah memuat pembanding Paillier serta analisis kebocoran. Apakah perlu saya usulkan revisi bagian itu?
2. **Pembanding di C1 adalah Paillier, bukan MPC.** Perbandingan dengan MPC baru ada di J1.

## Q3 — Kenapa BFV vs Paillier?

Kenapa kok bfv vs pailler

### Jawaban

Singkatnya: **Paillier adalah lawan yang paling wajar dan paling murah.** Kalau C1 tidak membandingkan dengan Paillier, pertanyaan pertama reviewer hampir pasti: *"Kenapa harus pakai BFV yang berat? Bukankah Paillier sudah cukup?"*

## 1. Hitungan $Z_i$ itu sederhana, jadi Paillier pun sanggup
$Z_i = (a+b)c_i - a(|\mathbf{q}|+|\mathbf{x}_i|)$ hanya berisi penjumlahan dan perkalian dengan angka biasa. Kalau rumah sakit memegang data pasiennya dalam bentuk terbuka (tidak terenkripsi), maka $c_i$ cukup dihitung dengan menjumlahkan $q_j$ di posisi varian milik pasien itu. Itu bisa dikerjakan Paillier, enkripsi lama (1999) yang hanya bisa menjumlah. Jadi BFV harus membuktikan bahwa ia memberi sesuatu yang tidak bisa diberikan Paillier.

## 2. Hampir semua karya terdahulu di bidang ini pakai enkripsi "hanya jumlah" seperti Paillier
- **Shimizu 2015** (asal rumus offset): lifted-ElGamal
- **Pratapa & Essex 2024**: Okamoto–Uchiyama
- **Salem 2019**: HE aditif

Paillier mewakili cara lama ini. EdalatNejad 2023 juga membandingkan BFV dengan HE aditif. Jadi membandingkan dengan Paillier sama dengan membandingkan dengan cara yang dipakai para pendahulu.

## 3. Sebenarnya yang dibandingkan adalah "siapa yang memegang kunci"
| | **BFV (desain C1)** | **Paillier (pola Shimizu)** |
|---|---|---|
| Siapa memegang kunci | Rumah sakit pemegang kunci (KH) | Dokter |
| Data pasien disimpan | Terenkripsi di cloud | Terbuka di rumah sakitnya sendiri |
| Dokter melihat | **Hanya bit** mirip/tidak | **Skor $Z_i$ utuh** (lebih bocor) |
| Cek kueri curang | Ada (3 cek biner) | Tidak ada |
| Persiapan per kueri | 0 | ±107–273 detik, sekali pakai |
| Waktu online (EAS, 504 pasien) | 12,45 s | 3,91 s |
| Ukuran kueri | 257 KiB | 3–6 MiB |
| Kelemahan | KH melihat $Z_i$ dan bisa mengintip kueri | Dokter bisa mengintip data pasien lewat skor |

Hasilnya **trade-off dua arah**, bukan "BFV menang". Kesimpulan inilah yang dicatat di CLAUDE.md (2026-12-01): *"Shimizu vs C1 = trade-off dua arah."*

## 4. Kenapa bukan dibandingkan dengan MPC atau CKKS?
- **MPC (MP-SPDZ):** sengaja disimpan untuk **J1** (keputusan Q30, 27 Nov). C1 dibatasi satu kunci tanpa MPC, supaya lebih dari 70% isi J1 tetap baru. Lagi pula, membandingkan dengan MPC butuh 3 pihak dan jaringan, dan itu memang setting J1.
- **CKKS:** hasilnya **perkiraan**, bukan eksak, sehingga tanda $Z_i$ di dekat ambang bisa terbalik. Untuk keputusan ya/tidak, BFV yang eksak lebih cocok. CKKS juga tidak dibandingkan di C1; PatDiscover 2025, yang memakainya, hanya dibahas di related work.

## 5. Catatan jujur yang harus tetap ditulis
- Paillier di C1 ditulis dalam **Python yang belum dioptimasi** (`phe`/`gmpy2`), sedangkan BFV memakai OpenFHE C++. Jadi angka Paillier adalah biaya per langkah protokol, bukan performa terbaik Paillier.
- Kalau `r^n_P` (bagian acak Paillier) tidak diperbarui untuk tiap pasien, data pasien bocor 20 dari 20. Karena itu persiapan sekali pakai memang wajib, bukan pilihan.

**Kalimat untuk Sensei:** *"Paillier dipilih karena itulah alternatif paling murah dan paling banyak dipakai di karya terdahulu. Perbandingannya menunjukkan BFV tidak lebih cepat secara mutlak. BFV unggul karena dokter hanya menerima bit, ada cek kueri curang, dan tidak butuh persiapan per kueri. Bayarannya: rumah sakit pemegang kunci bisa mengintip. Celah itu yang ditutup di J1."*

## Q4 — Jelaskan dengan bahasa bayi, Hambatan 2: kasus tepi bisa menipu

Jelaskan decra rubtut bagisn Hambatan 2: kasus tepi bisa menipu

Guard 1: kalau $\mathbf{q}$ dan $\mathbf{x}_i$ sama-sama kosong, $Z_i = 0$ dan dianggap "mirip" padahal 0/0. Solusinya: wajib $1 \le \lvert\mathbf{q}\rvert, \lvert\mathbf{x}_i\rvert \le 500$.
Guard 2: BFV menghitung "modulo $t$", jadi angka yang terlalu besar bisa meluap dan tandanya terbalik. Solusinya: pakai $t = 1.032.193$ dan hanya izinkan $a/b$ yang aman, yaitu $\max(2aw,(b-a)w) \le (t-1)/2$.

Dengn bshasa bayi

### Jawaban

Kita pakai dua cerita: **keranjang** untuk Guard 1 dan **jam dinding** untuk Guard 2.

---

## Persiapan: rumus yang mau dijaga

Ingat lagi, cara mengecek "mirip atau tidak" adalah:

$$Z = (a+b)\cdot c \;-\; a\cdot(|\mathbf{q}| + |\mathbf{x}_i|)$$

- $c$ = jumlah varian langka yang **sama** di kedua pasien
- $|\mathbf{q}|$, $|\mathbf{x}_i|$ = jumlah varian langka **masing-masing** pasien
- Aturannya: kalau $Z \ge 0$, pasiennya **mirip**. Kalau $Z < 0$, **tidak mirip**.

Supaya gampang, pakai ambang $\tau = 1/2$, jadi $a = 1$ dan $b = 2$:

$$Z = 3c - (|\mathbf{q}| + |\mathbf{x}_i|)$$

---

## Guard 1: dua keranjang kosong

### Langkah 1: kasus normal, rumus bekerja
Bayangkan tiap pasien punya **keranjang berisi stiker**. Satu stiker = satu varian langka.

- **Mirip:** keranjang A berisi 4 stiker, B berisi 4 stiker, dan 3 stikernya sama.
  $Z = 3\cdot3 - (4+4) = 9 - 8 = 1$. Hasilnya ≥ 0, jadi **mirip** ✅
  (Cek dengan Jaccard: 3 ÷ 5 = 0,6, memang ≥ 0,5.)
- **Tidak mirip:** A berisi 4, B berisi 4, tidak ada yang sama.
  $Z = 0 - 8 = -8$. Hasilnya < 0, jadi **tidak mirip** ✅

### Langkah 2: kasus tepi, rumus tertipu
A **kosong** dan B juga **kosong**:

$Z = 3\cdot0 - (0+0) = 0$. Karena 0 ≥ 0, sistem bilang **mirip** ❌

Padahal dua keranjang kosong **tidak membuktikan apa-apa**. Jaccard-nya 0 ÷ 0, yang tidak punya arti. Ibaratnya dua anak sama-sama tidak membawa bekal, lalu kita bilang "selera makan kalian sama". Itu jelas salah.

### Langkah 3: solusinya, larang keranjang kosong
Aturannya: **setiap keranjang wajib berisi minimal 1 stiker** ($|\mathbf{q}| \ge 1$ dan $|\mathbf{x}_i| \ge 1$).

Dengan aturan ini, kalau tidak ada stiker yang sama ($c = 0$), maka
$Z = -a \times (\text{minimal } 1)$, sehingga **selalu negatif**. Jadi tidak mungkin lagi muncul "mirip palsu" ✅

### Langkah 4: kenapa ada batas atas 500?
- **Supaya angkanya tetap kecil.** Ini dibutuhkan Guard 2 (lihat di bawah).
- **Supaya dokter tidak curang** dengan mengisi keranjang penuh stiker untuk memancing informasi.
- **Tidak ada pasien asli yang terbuang.** Pasien terbanyak di data cuma punya 168 stiker (JPT, L = 8.192), jauh di bawah 500.
- Yang dibuang hanya rekaman kosong: 26 orang (ALL, L = 4.096) dan 1 orang (ALL, L = 8.192).
- Jumlah stiker kueri **dihitung sendiri oleh cloud** dari kueri terenkripsi, jadi dokter tidak bisa berbohong soal jumlahnya.

---

## Guard 2: jam dinding yang berputar balik

### Langkah 1: BFV menghitung seperti jam dinding
Di jam 12 jam, **jam 11 + 3 jam = jam 2**, bukan jam 14. Angkanya **berputar balik**.

BFV juga menghitung di "jam raksasa" dengan **$t = 1.032.193$ angka**.

### Langkah 2: angka negatif ada di separuh atas jam
Jam tidak punya tanda minus. Jadi dipakai kesepakatan:
- **Separuh bawah** (0 sampai 516.096) dibaca sebagai **positif**
- **Separuh atas** (516.097 sampai 1.032.192) dibaca sebagai **negatif** (−516.096 sampai −1)

Contohnya, −1 ditulis sebagai 1.032.192, yaitu satu langkah sebelum kembali ke 0.

### Langkah 3: bahayanya kalau Z terlalu besar
Misalkan $Z$ yang sebenarnya adalah **+600.000**. Angka ini melewati batas separuh (516.096), jadi jatuh di **wilayah negatif** dan terbaca sebagai **−432.193**.

Akibatnya tanda terbalik: "mirip" terbaca "tidak mirip" ❌. Kebalikannya juga bisa terjadi: $Z$ yang sangat negatif berputar ke wilayah positif dan terbaca **"mirip" palsu**. Ini yang lebih berbahaya.

**Jadi aturannya:** $Z$ asli harus **selalu** berada di antara −516.096 dan +516.096.

### Langkah 4: seberapa besar Z bisa jadi?
Pakai $w = 500$ (keranjang paling penuh, dari Guard 1):
- **Paling negatif:** dua keranjang penuh (500 dan 500), tidak ada yang sama.
  $Z = -a \times 1000 = -2aw$
- **Paling positif:** dua keranjang penuh dan isinya persis sama.
  $Z = (a+b)\cdot500 - a\cdot1000 = (b-a)w$

Supaya aman, **keduanya harus ≤ 516.096**:
$$\max(2aw,\ (b-a)w) \le \frac{t-1}{2} = 516.096$$

Artinya $a \le 516$ dan $b - a \le 1.032$.

### Langkah 5: contoh nyata
| Ambang | Hitungan | Hasil |
|---|---|---|
| $\tau = 1/45$ (dipakai di EAS) | $2\cdot1\cdot500 = 1.000$; $44\cdot500 = 22.000$ | jauh di bawah 516.096, **aman** ✅ |
| $\tau = 1/1034$ | $1033\cdot500 = 516.500$ | melewati 516.096, **ditolak** ❌ |

Selain itu, pecahan $a/b$ wajib **sudah disederhanakan** (misalnya 2/4 harus ditulis 1/2) dan $\tau \le 1$.

### Langkah 6: kenapa jamnya harus sebesar 1.032.193?
- **Jam kecil ($t = 65.537$):** separuhnya cuma 32.768, sehingga hanya ambang $\tau \ge 1/66$ yang boleh. Padahal ambang terbaik untuk JPT sekitar 1/124 sampai 1/219, jadi semuanya ditolak. Akibatnya kemampuan menemukan pasien mirip di JPT (L = 8.192) **jatuh dari 70% ke 15%**.
- **Jam yang terlalu besar:** hitungannya jadi lebih berat dan lebih lambat.
- **1.032.193 itu pas:**
  - cukup besar untuk semua ambang yang dibutuhkan;
  - merupakan bilangan prima jenis khusus yang bisa memproses 8.192 posisi sekaligus;
  - muat dalam 1 perkalian (depth 1).

---

## Buktinya di C1 (Table IV)
- **Guard 1:** kueri kosong ($|\mathbf{q}| = 0$) **36 dari 36 ditolak**, dan kueri dengan 501 stiker **36 dari 36 ditolak**.
- **Guard 2:**
  - 26 ambang (t besar) dan 7 ambang (t kecil) diterima;
  - 11 ambang berbahaya ditolak semua;
  - 960 uji dengan keranjang penuh (500 dan 500) memberi hasil **tepat semua**, tanpa satu pun yang berputar balik.

## Ringkasan
- **Guard 1:** keranjang tidak boleh kosong, supaya "kosong vs kosong" tidak dianggap mirip.
- **Guard 2:** angka tidak boleh melewati separuh jam, supaya tandanya tidak terbalik.

Kedua guard ini **saling terkait**: batas 500 dari Guard 1 adalah angka yang dipakai Guard 2 untuk menghitung batas amannya.

## Q5 — "Saved respon saya kemarin dimana kok gak ada di folder"

Catatan: transkrip tidak memuat jawaban tertulis untuk pertanyaan ini. Penelusuran menemukan berkas penjelasan di folder ekspor handoff dan di folder brain Antigravity (`~/.gemini/antigravity-cli/brain/59253aad-…/`); berkas itu sekarang disalin ke Bagian 1 di atas.

## Q6 — "Kok berhenti" / "Kamu siapa" (awal sesi)

Jawaban: permintaan maaf karena berhenti di tengah jalan, identitas asisten (Antigravity, model Claude Opus 5.5), lalu penjelasan ringkas pada Q1.
