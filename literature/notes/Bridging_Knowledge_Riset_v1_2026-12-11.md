# Bridging knowledge riset Encrypted Similar-Patient Search

> Ekspor Markdown dari Claude Docs (https://claude.ai/artifact/RmTHkfTM5R6TtrY6RW9rY9), 2026-12-12. Versi hidup di tautan itu; gambar di `figures/explainer_2026-12-11/`.

Dec 11, 2026 · @avip

## Cara memakai dokumen ini

Dokumen ini menjembatani pengetahuan dari dasar sampai detail riset, dalam lima lapis yang dibaca berurutan. Setiap lapis memakai lapis sebelumnya, jadi jangan lompat. Modul [Matematika dasar](https://claude.ai/artifact/XeUrunjw3SXf66xKKJwZJb) adalah pendamping: setiap kali muncul tanda (Mat §n), buka bagian n di modul itu.

| Lapis | Pertanyaan yang dijawab | Bagian di dokumen ini | Target waktu |
| --- | --- | --- | --- |
| 1 Data | Apa yang kita bandingkan? | Biologi dan data genomik; Dari VCF ke vektor biner | 2 hari |
| 2 Rumus | Bagaimana mengukur mirip? | Matematika inti | 1 hari |
| 3 Kriptografi | Bagaimana menghitung tanpa membuka data? | Kriptografi dasar; Menghitung Z\_i di dalam BFV | 4 hari |
| 4 Keamanan | Siapa melihat apa, dan apa yang bocor? | Keamanan; Tahap berikutnya | 3 hari |
| 5 Bukti | Apakah benar dan cukup cepat? | Evaluasi; Posisi terhadap literatur | 2 hari |

Cara belajar yang disarankan:

1. Baca satu bagian, lalu tutup dokumen dan jelaskan ulang dengan kata-kata sendiri dalam 3 kalimat.
2. Hitung ulang setiap contoh angka dengan tangan atau Python.
3. Kerjakan latihan di akhir dokumen, lalu centang daftar periksa penguasaan.
4. Bila satu istilah belum jelas, cek Glosarium dulu sebelum lanjut.

Singkatan di dokumen ini mengikuti repo: **C1** = makalah konferensi tahap pertama (kunci tunggal), **J1** = jurnal tahap berikutnya (multi-rumah sakit + MPC), **KH** = *key-holder hospital*, rumah sakit pemegang kunci di C1.

## Lapis 1: Biologi dan data genomik

Yang kita bandingkan antar pasien adalah daftar varian langka yang dibawa masing-masing, bukan seluruh DNA. Bagian ini menjelaskan dari mana daftar itu datang.

### 1.1 DNA, posisi, dan genom referensi

- DNA manusia adalah deretan huruf A, C, G, T sepanjang sekitar 3,1 miliar posisi per set kromosom. Setiap orang punya dua set: satu dari ayah, satu dari ibu.
- Para ilmuwan memakai **genom referensi** sebagai sistem koordinat. Riset ini memakai **GRCh37** (koordinat seperti `22:16050075` = kromosom 22, posisi 16.050.075).
- Sekitar 99,9% posisi sama pada semua orang. Yang berbeda disebut **varian**. Jenis yang kita pakai adalah **SNP** (*single nucleotide polymorphism*): satu huruf berbeda di satu posisi.

### 1.2 Alel, genotipe, dan biallelic

- **Alel** = huruf yang mungkin di satu posisi. **REF** = huruf di genom referensi, **ALT** = huruf alternatif.
- **Biallelic** = posisi yang hanya punya dua kemungkinan (satu REF, satu ALT). Riset ini hanya memakai SNP biallelic agar setiap posisi bisa dikodekan sederhana.
- **Genotipe** = pasangan alel seseorang di posisi itu: `0/0` (dua-duanya REF), `0/1` (satu REF satu ALT, heterozigot), `1/1` (dua-duanya ALT). Garis `|` (misalnya `0|1`) berarti sudah *phased*, urutan ayah/ibu diketahui; untuk riset ini artinya sama.

### 1.3 File VCF

VCF (*Variant Call Format*) adalah tabel teks: satu baris per varian, satu kolom per orang. Kolom pentingnya `CHROM`, `POS`, `REF`, `ALT`, `INFO` (berisi frekuensi seperti `AF`, `EAS_AF`), lalu genotipe setiap sampel. Contoh satu baris (disederhanakan):

```text
#CHROM POS      REF ALT INFO              NA18939 NA18940 NA18941
22     16050075 A   G   AF=0.0002;EAS_AF=0.001  0|0     0|1     0|0
```

Artinya: di kromosom 22 posisi 16.050.075, orang kedua membawa satu salinan alel G.

### 1.4 Frekuensi alel, MAF, dan "langka"

- **AF** = proporsi alel ALT di populasi (dihitung per haplotipe, jadi penyebutnya 2N).
- **MAF** (*minor allele frequency*) = frekuensi alel yang lebih jarang. Ditulis dilipat: MAF = min(f, 1 − f).
- **Varian langka** di riset ini: MAF < 0,01 (kurang dari 1%). Filter A1 memakai `EAS_AF` untuk tier JPT/EAS, filter A2 memakai `AF` untuk tier ALL (keputusan G-a/G-b, 1 Des 2026).
- Catatan penting: `EAS_AF` dan `AF` dihitung dari sampel 1000G yang sama (diuji pada 1.055.454 SNP), jadi **bukan referensi independen**. gnomAD v2.1.1 dipakai sebagai analisis sensitivitas.
- **Carrier = alel minor.** Biasanya ALT yang minor. Bila REF yang minor (f\_ALT > 0,5), orang dengan `0/0` atau `0/1` dihitung pembawa.

### 1.5 Dataset: 1000 Genomes Phase 3 kromosom 22

Satu file VCF publik (rilis **v5b**, 205.612.353 byte) berisi 2.504 orang tanpa hubungan keluarga. Dari file yang sama diambil tiga tier:

| Tier | Populasi | N orang | Haplotipe | Gunanya |
| --- | --- | --- | --- | --- |
| 1a JPT | Jepang (Tokyo) | 104 | 208 | Kohort homogen kecil |
| 1b EAS | Asia Timur (JPT, CHB, CHS, CDX, KHV) | 504 | 1.008 | Frekuensi < 1% masih terukur |
| 2 ALL | Semua populasi | 2.504 | 5.008 | Skala dan keragaman; nanti dibagi ke 3 rumah sakit |

JPT adalah bagian dari EAS, jadi ketiganya **bukan** kohort independen. Ketiganya adalah uji sensitivitas definisi "langka".

### 1.6 ClinVar dan pasien "sakit" sintetis

- **ClinVar** (NCBI) adalah basis data varian yang sudah dinilai klinis. Yang dipakai: label P/LP (*Pathogenic* / *Likely pathogenic*).
- Di chr22 ada 3.620 SNV P/LP, tetapi hanya 43 yang juga muncul di VCF 1000G, tersebar di 21 gen, maksimal 5 per gen.
- 1000G berisi orang sehat, jadi pasien penyakit langka **dibuat**: varian patogenik ditanam (*spike-in*) ke vektor orang sungguhan. Desain utama: gen **PLA2G6**, 4 lokus, setiap kasus diberi 2 dari 4 lokus. Latar vektornya REAL, kasusnya SYNTHETIC, dan label itu wajib ditulis di setiap hasil.

## Lapis 1b: Dari VCF ke vektor biner

Setiap pasien diubah menjadi satu vektor 0/1 sepanjang L posisi yang sama urutannya di semua rumah sakit. Angka 1 di posisi j berarti pasien membawa alel minor di lokus ke-j.

### 2.1 Langkah pemrosesan

1. Ambil hanya SNP biallelic di chr22.
2. Saring varian langka (MAF terlipat < 0,01, filter A1 atau A2).
3. Kodekan genotipe menjadi carrier 0/1 (alel minor, Lapis 1.4).
4. Pilih **panel** L lokus dengan aturan tetap yang tidak melihat label kasus, sebelum data dibagi. Salt panel: `WP1b-panel-v1`.
5. Sisakan **R = 64 slot cadangan** untuk lokus ClinVar yang akan ditanam.
6. Terapkan Guard 1, lalu tanam spike-in dan bagi data kalibrasi/uji.

### 2.2 Mengapa L = 4.096 atau 8.192

Satu ciphertext BFV dengan derajat n = 8.192 punya tepat 8.192 slot, tersusun sebagai 2 baris × 4.096 kolom. L = 4.096 mengisi satu baris, L = 8.192 mengisi dua baris. Jadi satu pasien = satu ciphertext, dan perkalian slot-per-slot dikerjakan sekaligus (Mat §7). Panel yang lebih panjang (misalnya L = 100.000) dibagi ke 13 ciphertext.

### 2.3 Guard 1: vektor tidak boleh kosong

Syaratnya 1 ≤ |q| ≤ w\_max dan |x\_i| ≥ 1, dengan w\_max = 500. Alasannya: bila q dan x\_i dua-duanya kosong, Jaccard = 0/0 tidak terdefinisi, tetapi rumus offset memberi Z = 0, sehingga sistem salah menjawab "mirip". Dengan |q| ≥ 1, vektor yang tidak beririsan selalu memberi Z ≤ −a < 0.

### 2.4 Hasil nyata pemrosesan (WP1b, data REAL)

| Tier | Median \|x\_i\| (L = 4.096) | Median \|x\_i\| (L = 8.192) | Rekam kosong dibuang |
| --- | --- | --- | --- |
| JPT | 61 | 125 | 0 |
| EAS | 15 | 31 | 0 |
| ALL | 6 | 12 | 26 (L = 4.096), 1 (L = 8.192) |

Maksimum |x\_i| di semua tier adalah 238, masih di bawah w\_max = 500. Perhatikan: |x\_i| sangat bergantung pada aturan pemilihan panel L di tiap tier, jadi selisih antar tier jangan dibaca sebagai sebab-akibat biologis.

### 2.5 Aturan wajib dari tahap ini

- Slot cadangan yang tidak terpakai dan slot j ≥ L diberi masker cek biner m\_j = 0 (REV17 M1).
- Opsi `drop_any_shared` dipertahankan (keputusan 6 Des 2026); definisinya ada di laporan WP1b.
- Guard 1 dihitung pada kolom latar saja.

## Lapis 2: Matematika inti yang dipakai

Seluruh perhitungan riset bermuara pada satu bilangan bulat Z\_i per pasangan (kueri, pasien), dan tandanya menjawab "mirip atau tidak". Bagian ini membangun Z\_i dari nol, dengan satu contoh angka yang dipakai terus.

Contoh berjalan: q = \[1, 0, 1, 1, 0\] dan x = \[1, 1, 0, 1, 0\].

### 3.1 Vektor sebagai himpunan (Mat §2–3)

Vektor 0/1 sama dengan himpunan posisi yang bernilai 1: q = {1, 3, 4}, x = {1, 2, 4}.

- |q| = jumlah angka 1 = 3, |x| = 3.
- Irisan c = ⟨q, x⟩ = Σ q\_j · x\_j = 1·1 + 0·1 + 1·0 + 1·1 + 0·0 = 2 (posisi 1 dan 4).
- Gabungan = |q| + |x| − c = 3 + 3 − 2 = 4.

Kunci yang perlu diingat: perkalian slot-per-slot lalu dijumlahkan (*inner product*) memberi ukuran irisan. Hanya pasangan 1–1 yang menyumbang.

### 3.2 Jaccard (Mat §4)

```latex
J(q,x) = \frac{|q \cap x|}{|q \cup x|} = \frac{c}{|q| + |x| - c}
```

Contoh: J = 2/4 = 0,5. Jaccard hanya menghitung posisi di mana minimal satu pihak membawa varian. Pasangan 0–0 (sangat banyak pada data langka) tidak ikut.

### 3.3 Mengapa bukan Hamming

Hamming = jumlah posisi yang berbeda. Untuk vektor biner, d\_H = |q| + |x| − 2c. Masalahnya bukan pasangan 0–0, melainkan **bias ukuran**: pasien dengan banyak varian (|x| besar) otomatis tampak jauh, walaupun berbagi varian penyakit yang sama. Contoh: q dan x berbagi 5 varian penyakit; bila |q| = |x| = 15, d\_H = 20; bila |x| = 40, d\_H = 45. Hasil evaluasi nanti menunjukkan AUC Hamming ≈ 0,47–0,50, sama dengan menebak.

### 3.4 Menghilangkan pembagian: kalikan silang (Mat §5)

Enkripsi BFV hanya bisa menjumlah dan mengalikan bilangan bulat, tidak bisa membagi. Ambang τ = a/b (a, b bilangan bulat positif, pecahan sudah disederhanakan). Karena penyebut |q| + |x| − c selalu positif (Guard 1), kedua ruas boleh dikali silang:

```latex
\frac{c}{|q|+|x|-c} \ge \frac{a}{b}
\iff b\,c \ge a(|q|+|x|-c)
\iff Z = (a+b)\,c - a(|q|+|x|) \ge 0
```

Contoh dengan τ = 1/2 (a = 1, b = 2): Z = 3·2 − 1·(3 + 3) = 0 ≥ 0, jadi "mirip" (tepat di ambang, cocok dengan J = 0,5).

Z hanya butuh satu perkalian antar data terenkripsi (q\_j · x\_j), sisanya penjumlahan dan perkalian dengan konstanta. Inilah arti **kedalaman perkalian 1** (*multiplicative depth* 1).

### 3.5 Modulo dan Guard 2 (Mat §6–7)

BFV menghitung modulo t. Riset ini memakai t = 1.032.193 (bilangan prima; t − 1 = 16.384 × 63). Bilangan negatif dibaca dalam rentang bertanda \[−516.096, +516.096\]. Bila Z keluar dari rentang itu, nilainya "berputar" (*wrap-around*) dan tandanya bisa salah.

Batas nilai Z untuk |q|, |x| ≤ w:

```latex
-2aw \le Z \le (b-a)w
\quad\Rightarrow\quad
\max(2aw,\,(b-a)w) \le \frac{t-1}{2}
```

Dengan w = 500 dan t = 1.032.193: syaratnya a ≤ 516 dan b − a ≤ 1.032. Jadi τ = 1/45 aman, τ = 1/1034 gagal (1.033 × 500 = 516.500 > 516.096). Dengan t = 65.537, τ terkecil yang aman sekitar 1/66, dan itu menurunkan TPR pada JPT, sehingga eksperimen memakai t = 1.032.193.

### 3.6 Ringkasan satu baris

Kemiripan Jaccard ≥ a/b ⇔ Z ≥ 0, dengan Z bilangan bulat yang dihitung dari c, |q|, |x| memakai satu perkalian, sah selama Guard 1 dan Guard 2 dipenuhi.

## Lapis 3: Kriptografi dasar

Enkripsi homomorfik (HE) membuat server bisa menghitung di atas data terenkripsi, lalu hasilnya, bila didekripsi, sama dengan hasil hitungan pada data asli. Bagian ini berangkat dari AES/RSA yang sudah Anda kuasai.

### 4.1 Dari AES/RSA ke enkripsi homomorfik

- **AES** (simetris) dan **RSA** (asimetris) melindungi data saat disimpan dan dikirim. Untuk menghitung, server harus mendekripsi dulu, jadi server melihat data.
- **HE** menambah sifat: Enc(m1) ⊕ Enc(m2) = Enc(m1 + m2), dan pada skema tertentu juga Enc(m1) ⊗ Enc(m2) = Enc(m1 × m2). Server memegang kunci publik saja.
- Sebenarnya RSA tanpa padding sudah homomorfik untuk perkalian (Enc(m1)·Enc(m2) = Enc(m1·m2)), tetapi tidak untuk penjumlahan dan tidak aman dipakai begitu saja.

### 4.2 Tiga keluarga yang perlu dikenal

| Keluarga | Contoh | Operasi | Dipakai di riset sebagai |
| --- | --- | --- | --- |
| HE aditif | Paillier (1999), Okamoto–Uchiyama | Tambah ciphertext, kali konstanta | Pembanding (*baseline*) WP4b |
| HE bilangan bulat eksak | BFV, BGV | Tambah dan kali, modulo t, banyak slot | Mesin utama |
| HE aproksimasi | CKKS | Bilangan riil, ada galat kecil | Tidak dipakai, karena keputusan 0/1 harus eksak |

### 4.3 Paillier secara intuitif

Paillier bekerja di bilangan bulat modulo n\_P², dengan n\_P hasil kali dua bilangan prima besar (3.072 bit di eksperimen). Sifatnya: mengalikan dua ciphertext = menjumlahkan plaintext; memangkatkan ciphertext dengan k = mengalikan plaintext dengan k. Ini cukup untuk Z, karena x\_j bisa dipakai sebagai konstanta oleh rumah sakit pemegang data. Kelemahannya: satu ciphertext hanya memuat satu angka (tanpa slot), dan setiap enkripsi butuh faktor acak r^{n\_P} yang mahal. Di eksperimen, faktor acak ini dihitung di muka sekali pakai: 104 s (L = 4.096) dan 208 s (L = 8.192) per kueri.

### 4.4 Lattice dan RLWE secara intuitif

BFV dibangun di atas masalah **RLWE** (*Ring Learning With Errors*). Intuisinya:

1. Ambil polinomial rahasia s. Publikasikan pasangan (a, b = a·s + e), dengan e polinomial kecil acak (*noise*).
2. Tanpa e, s mudah dicari dengan aljabar biasa. Dengan e, mencari s diyakini sulit, bahkan bagi komputer kuantum.
3. Pesan disembunyikan di bagian "atas" koefisien, noise di bagian "bawah". Dekripsi berhasil selama noise belum tumbuh melewati batas.

Semua hitungan terjadi di **ring polinomial** Z\_q\[X\]/(X^n + 1): polinomial berderajat < n, koefisien modulo q, dan X^n dianggap sama dengan −1. Untuk tujuan riset ini cukup memahami bahwa satu ciphertext adalah pasangan polinomial besar, bukan satu angka.

### 4.5 Parameter BFV yang dipakai

| Simbol | Nama | Nilai di eksperimen | Artinya |
| --- | --- | --- | --- |
| n | Derajat ring | 8.192 | Banyak slot; menentukan keamanan bersama q |
| t | Modulus plaintext | 1.032.193 | Data dihitung modulo t (Guard 2) |
| q (q\_mod) | Modulus ciphertext | log2 q ≈ 120 bit | Ruang untuk noise; makin besar, makin banyak operasi tapi ciphertext makin besar |
| depth | Kedalaman perkalian | 1 | Satu perkalian ciphertext × ciphertext |

Ukuran satu ciphertext sekitar 256,8 KiB. Pustaka: OpenFHE 1.6.1. Untuk memisahkan dari n jumlah slot dan N jumlah pasien, modulus Paillier ditulis n\_P.

### 4.6 Slot SIMD (batching)

Karena t ≡ 1 (mod 2n), yaitu 1.032.192 = 16.384 × 63, ring plaintext pecah menjadi n = 8.192 "slot" yang saling bebas. Satu ciphertext memuat 8.192 angka, dan satu perkalian ciphertext mengalikan semua slot sekaligus. Slot tersusun 2 baris × 4.096 kolom. Inilah alasan teknis L = 4.096 atau 8.192.

### 4.7 Rotasi dan automorfisme

Setelah perkalian, slot j berisi q\_j·x\_j. Untuk menjumlahkan semua slot ke slot 0, server memutar (rotasi) vektor slot dan menambahkannya ke dirinya sendiri, dengan langkah 1, 2, 4, …, 2.048: total 12 rotasi untuk satu baris (log2 4.096 = 12). Untuk L = 8.192 ditambah satu pertukaran baris memakai automorfisme Galois dengan indeks 2n − 1 = 16.383. Rotasi butuh kunci khusus (*rotation keys*) dan sedikit menambah noise, tetapi tidak menambah kedalaman perkalian.

### 4.8 Noise dan keamanan IND-CPA

- Setiap operasi menambah noise; perkalian menambahnya paling banyak. Parameter dipilih agar noise tetap di bawah batas setelah satu perkalian dan 13 rotasi.
- **IND-CPA** = penyerang tidak bisa membedakan ciphertext dua pesan pilihannya. BFV dan Paillier memenuhi ini.
- **IND-CPA-D** lebih kuat: penyerang juga melihat hasil dekripsi. Pada HE eksak (BFV/BGV) dan HE ambang, dekripsi bisa membocorkan informasi noise yang lalu membuka kunci (Cheon dkk., CCS 2024; Checri dkk., CRYPTO 2024). Karena itu tahap berikutnya wajib memakai *noise flooding*.

## Lapis 3b: Menghitung Z\_i di dalam BFV

Di tahap kunci tunggal (C1), tiga pihak bekerja: klinisi mengirim kueri terenkripsi, cloud menghitung ⟦Z\_i⟧ tanpa kunci rahasia, dan satu rumah sakit pemegang kunci (KH) mendekripsi lalu hanya meneruskan tandanya. Notasi ⟦·⟧ berarti "terenkripsi".

### 5.1 Persiapan (offline, sekali)

1. KH membangkitkan pasangan kunci BFV, kunci relinearisasi, dan 12 kunci rotasi (langkah +2^k, k = 0..11) ditambah kunci automorfisme 16.383 bila L = 8.192.
2. Setiap rumah sakit mengenkripsi vektor pasiennya ⟦x\_i⟧ dan normanya ⟦|x\_i|⟧ dengan kunci publik, lalu menyimpannya di cloud. Norma disiarkan ke semua slot sejak awal, karena merotasinya per pasien menambah sekitar 67–69% waktu evaluasi.

### 5.2 Per kueri (online)

1. **Klinisi** mengenkripsi ⟦q⟧ (sekitar 4,55 ms) dan mengirimnya. Klinisi tidak lagi mengirim |q|.
2. **Cek biner.** Cloud memeriksa bahwa setiap q\_j bernilai 0 atau 1, dan 0 di slot yang tidak dipakai, dengan k = 3 cek acak (lihat 5.3). Waktu sekitar 77 ms.
3. **Hitung |q| di server.** Cloud menjumlahkan slot ⟦q⟧ dengan rotasi yang sama, sehingga nilai |q| tidak bergantung pada pengakuan klinisi.
4. **Per pasien i:** cloud menghitung ⟦q⟧ ⊗ ⟦x\_i⟧ (satu perkalian, lalu relinearisasi), menjumlahkan slot dengan 12 rotasi (+1 automorfisme untuk L = 8.192), lalu menghitung kombinasi linier:

```latex
[\![Z_i]\!] = (a+b)\,[\![c_i]\!] - a\,\big([\![|q|]\!] + [\![|x_i|]\!]\big)
```

5. **KH** mendekripsi ⟦Z\_i⟧, membaca slot 0, dan meneruskan hanya b\_i = \[Z\_i ≥ 0\] kepada klinisi.

Waktu evaluasi per pasangan sekitar 22,6 ms (L = 4.096) dan 23,9 ms (L = 8.192), satu thread. Contoh: EAS, L = 8.192, 504 pasien ≈ 12,45 s per kueri; ALL, L = 8.192, waktu online ≈ 59,78 s.

### 5.3 Cek biner secara aljabar

Klinisi jahat bisa mengirim q\_j = 999 untuk "menyorot" satu lokus. Cek biner menangkapnya tanpa membuka q. Dengan m\_j = 1 pada slot yang boleh dipakai dan m\_j = 0 pada slot cadangan dan j ≥ L, serta r\_j acak:

```latex
\gamma = \sum_j (r_j\, q_j)\,(q_j - m_j)
```

- Bila semua q\_j ∈ {0, 1} di slot sah dan q\_j = 0 di slot lain, setiap suku nol, jadi γ = 0.
- Bila ada satu suku tidak nol, γ = 0 hanya dengan peluang sekitar 1/t per cek. Tiga cek independen memberi peluang lolos ≤ 2^−40 (dua cek baru 2^−39,95).
- Urutan perkalian penting: (r ⊙ q) ⊙ (q − m) lulus 20/20 uji; urutan lain gagal pada depth 1.

Cek biner acak tanpa ZK ini sudah ada di literatur (EdalatNejad dkk., PoPETs 2023), jadi bukan klaim kebaruan.

### 5.4 Kebijakan kueri

| Aturan | Isi | Tujuan |
| --- | --- | --- |
| Batas bobot | w\_min ≤ \|q\| ≤ w\_max | Menolak kueri kosong atau terlalu besar; kueri \|q\| = 0 dan \|q\| = 501 terbukti ditolak |
| Guard 2 | max(2aw, (b − a)w) ≤ (t − 1)/2 | Mencegah *wrap-around* |
| Query Budget B | Jumlah kueri per klinisi dibatasi, dihitung per τ berbeda | Membatasi informasi total yang keluar |
| Mode ketat (opsional) | a · w\_min > b | Kueri satu lokus tidak bisa memicu "mirip" |

Mode ketat bertabrakan dengan τ yang terkalibrasi: pada τ Youden hampir semua kueri EAS/ALL ditolak (TPR yang dirilis 0–0,07). Karena itu mode ketat ditulis sebagai trade-off privasi–utilitas, bukan dipakai bersamaan dengan τ terkalibrasi.

### 5.5 Kebenaran: hasil terenkripsi = hasil biasa

&#91;Z\_i ≥ 0\] dari BFV dibandingkan dengan J ≥ a/b yang dihitung biasa (plaintext). Hasilnya 0 ketidakcocokan pada 292.440 evaluasi pasangan × τ (WP4 v4). Di tingkat plaintext, kesetaraan rumus diuji pada 225.456.048 evaluasi, juga 0 ketidakcocokan.

![alur C1 · 4 pihak, 1 pemegang kunci](../../figures/explainer_2026-12-11/Bridging_Alur_Tahap1_KH_v1_2026-12-11.png)

Kotak yang disorot adalah titik lemah C1: satu rumah sakit melihat Z\_i untuk semua pasien. J1 mengganti kotak itu dengan komite tiga rumah sakit.

## Lapis 4: Keamanan, kebocoran, dan serangan

Enkripsi menyembunyikan data selama dihitung, tetapi siapa pun yang mendekripsi atau menerima jawaban tetap belajar sesuatu. Keamanan riset ini diukur dari apa yang dipelajari setiap pihak, bukan dari kuatnya enkripsi saja.

### 6.1 Model ancaman

- **Semi-honest** (*honest-but-curious*): pihak menjalankan protokol dengan benar, tetapi mencatat dan menganalisis semua yang dilihatnya. Ini asumsi dasar untuk cloud dan rumah sakit.
- **Klinisi bisa jahat dalam bentuk kueri**: mengirim nilai bukan 0/1 atau kueri buatan. Ditangani cek biner dan kebijakan kueri.
- **Tidak berkolusi**: di C1, cloud dan KH diasumsikan tidak bekerja sama. Bila mereka berkolusi, KH bisa mendekripsi ⟦q⟧ langsung.
- **Autentikasi dan anti-sybil** diasumsikan: satu klinisi tidak bisa membuat banyak identitas untuk melewati Query Budget.

### 6.2 Siapa melihat apa di C1

| Pihak | Yang dilihat | Yang tidak dilihat |
| --- | --- | --- |
| Klinisi | b\_i (1 bit per pasien) | x\_i, c\_i, Z\_i |
| Cloud | Hanya ciphertext; ukuran dan jumlah rekam | Semua nilai plaintext |
| KH | Z\_i lengkap untuk setiap i, sehingga juga c\_i dan \|q\| | x\_i milik rumah sakit lain (kecuali lewat c\_i) |
| Rumah sakit lain | Tidak ada | Semua |

Inilah keterbatasan utama C1: semua beban kepercayaan ada di satu KH.

### 6.3 Kebocoran ke KH (LEAK1)

KH melihat Z\_i untuk setiap pasien, lalu menurunkan:

- c\_i dari slot 0 (dan slot lain memuat (a+b)·c\_i, karena C1 tidak memakai masking).
- |q| = max\_i(−Z\_i/a − |x\_i|) untuk pasien yang tidak beririsan.
- Sebagian isi q, karena setiap c\_i = Σ\_j q\_j·x\_{i,j} adalah satu persamaan linier tentang q. Contoh termudah (*zero-row peeling*): bila c\_i = 0, semua lokus yang dibawa x\_i pasti bernilai 0 di q.

LEAK1 mengukur ini dengan ILP eksak (scipy milp, HiGHS, presolve = False): lokus q\_j = 1 dihitung "terbukti" hanya bila semua solusi yang konsisten setuju.

| Tier | c\_i dan \|q\| bocor | Alel q\_j = 1 terbukti (DB 1 dari 3 RS) |
| --- | --- | --- |
| JPT | 100% (1.500/1.500) | 0% |
| EAS | 100% | 0–1,4% |
| ALL | 100% | 57,5–76,7% |

Angka ini batas bawah, karena inferensi lewat LD belum diukur. Ini bukan klaim serangan baru; ditulis sebagai keterbatasan C1 yang ditutup di J1.

### 6.4 Serangan beacon dan rekonstruksi (2015–2026)

| Tahun | Karya | Pokoknya |
| --- | --- | --- |
| 2015 | Shringarpure & Bustamante, AJHG | Beacon hanya menjawab ya/tidak, tetapi uji rasio kemungkinan atas banyak kueri membuka keanggotaan: sekitar 250 kueri untuk N = 65 |
| 2017 | Raisaro dkk., JAMIA | Mengukur risiko dan mengusulkan mitigasi, termasuk anggaran kueri |
| 2019 | von Thenen dkk., Bioinformatics | LD mempercepat serangan: cukup 5 kueri pada skenario tertentu |
| 2021 | Ayoz, Ayday & Cicek, PoPETs | Rekonstruksi genom dari jawaban beacon |
| 2025 | Saleem, Cicek & Sav, Bioinformatics | Statistik ringkasan + LD merekonstruksi genom, F1 ≈ 0,70 |
| 2026 | Saleem & Sav, TJEECS | Versi optimasi gabungan, F1 ≈ 71,4% |

Pelajarannya untuk riset ini: jawaban sekecil 1 bit pun bocor bila kueri boleh diulang tanpa batas, dan LD membuat bit-bit itu saling memperkuat.

### 6.5 Serangan probe pada pencarian pasien

- **Bila skor dirilis**: dua kueri yang beda satu lokus (q dan q ⊕ e\_j) membuka x\_{i,j} langsung dari selisih c\_i.
- **Bila hanya bit dirilis**: setelah satu kueri "mirip", penyerang mengubah satu lokus dan melihat apakah bit berubah (Shimizu dkk. 2015, Thm S1).
- **Pertahanan sebagian**: τ\_min > 1/w\_min hanya memblokir kueri dengan irisan c ≤ 1. Itu tidak menahan *group testing* dengan c ≥ 2 atau kueri yang diberi padding positif.

### 6.6 Query Budget dan batas entropi

Satu bit jawaban membawa paling banyak 1 bit informasi. Dengan B kueri, informasi tentang pasien X\_i paling banyak B · H2(α) ≤ B bit, dengan α peluang jawaban "mirip" (Mat §10).

```latex
\frac{H(X_i \mid b_{1:B})}{H(X_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{H(X_i)}
```

Contoh: H(X\_i) ≈ 370–655 bit untuk L = 8.192. Dengan B = 20 kueri, sisa entropi ≥ 94,6–96,9%. Dengan 500 kueri, bisa turun ke 23,7%.

Batasan penting: ini hanya *counting bound*. Ia menghitung jumlah bit, bukan bit mana yang bocor. Penyerang yang cerdas memilih bit yang paling bernilai (misalnya lokus patogenik), jadi angka persen ini bukan jaminan privasi. Review independen (2026-11-15) meminta angka ini tidak ditulis sebagai jaminan.

## Lapis 4b: Tahap berikutnya (J1): tanpa satu pemegang kunci

J1 menghapus KH tunggal: kunci rahasia dibagi ke tiga rumah sakit, Z\_i diubah menjadi pecahan rahasia, dan hanya satu bit yang dibuka lewat MPC. Tidak ada pihak yang pernah melihat Z\_i.

![alur J1 · komite 3 rumah sakit menggantikan KH](../../figures/explainer_2026-12-11/Bridging_Alur_Tahap2_Komite_v1_2026-12-11.png)

Bandingkan dengan diagram C1 di Lapis 3b: kotak KH tunggal diganti komite, dan Z\_i hanya ada dalam bentuk terenkripsi atau terpecah.

### 7.1 Secret sharing aditif

Bilangan rahasia z dipecah menjadi tiga angka acak yang jumlahnya z (mod t):

```latex
z \equiv [z]_1 + [z]_2 + [z]_3 \pmod{t}
```

Satu atau dua pecahan saja terlihat seperti angka acak, jadi skema ini aman bila paling banyak 2 dari 3 pihak berkolusi (*dishonest majority*). Contoh dengan t = 11: z = 7 bisa dipecah menjadi 3 + 9 + 6 = 18 ≡ 7.

### 7.2 Kunci kolektif 3-of-3

Setiap rumah sakit H\_m memegang s\_m, dan kunci rahasia total s = s\_1 + s\_2 + s\_3. Kunci publik bersama pk dibangun bersama tanpa *trusted dealer* (Collective Key Generation, CKG). Dekripsi butuh ketiganya. Di tahun 2 rencananya ditingkatkan ke ambang t-of-M (Shamir), agar sistem tetap jalan walau beberapa rumah sakit *offline*.

### 7.3 Enc2Share dengan noise flooding

**Enc2Share** (Mouchet dkk., PoPETs 2021 §4.7) mengubah ciphertext ⟦Z\_i⟧ langsung menjadi pecahan \[Z\_i\]\_1, \[Z\_i\]\_2, \[Z\_i\]\_3 tanpa ada yang melihat Z\_i. Setiap rumah sakit memakai bagian kuncinya, menambah masker acak, dan menambah *noise* besar:

```latex
h_{i,m} = c_1 \cdot s_m + e_{\text{flood},m} - \Delta_t \cdot [Z_i]_m \pmod{q}
```

- **Noise flooding** (σ\_flood ≥ 2^40 · σ\_RLWE): noise besar menenggelamkan noise asli, sehingga pesan dekripsi parsial tidak membocorkan kunci. Ini jawaban atas serangan IND-CPA-D (Lapis 3, 4.8).
- Banyaknya pembukaan menentukan besar flooding: Q = B(N + 1 + k) per klinisi (N pasien, +1 untuk |q|, k cek biner).
- **Masking slot wajib**: slot selain slot 0 memuat (a+b)·c\_i dan harus dihapus atau ditutup masker sebelum Enc2Share. Perkalian dengan vektor e\_0 gagal pada t = 1.032.193, depth 1, log2 q = 120; pilihannya masker aditif per rumah sakit (R\_t) atau parameter q/depth lebih besar.

### 7.4 MPC 1 bit: edaBits di MP-SPDZ

Ketiga rumah sakit menjalankan perbandingan b\_i = \[Z\_i ≥ 0\] atas pecahan, di MP-SPDZ (Keller, CCS 2020), memakai **edaBits** (Escudero dkk., CRYPTO 2020): bit acak yang bisa berpindah antara dunia aritmetika (mod t) dan dunia biner, sehingga mengambil "bit tanda" menjadi murah. Isu teknis yang terbuka (gerbang G-k): perbandingan MP-SPDZ bekerja di field prima miliknya sendiri, jadi t dan representasi bilangan bertanda harus diselaraskan.

### 7.5 Dua mode keluaran

| Mode | Yang dibuka | Kebocoran | Kegunaan klinis |
| --- | --- | --- | --- |
| A (kohort) | B\_OR = OR semua b\_i: 1 bit per kueri (atau per rumah sakit) | ≤ 1 bit tentang seluruh kohort per kueri | Tahap penemuan: "ada pasien mirip di jaringan?" |
| B (per pasien) | b\_i untuk setiap kandidat | ≤ 1 bit tentang tiap pasien per kueri, tetapi indeks i yang cocok terbuka | Tahap tindak lanjut |

### 7.6 Yang membuat J1 layak dipublikasi

Arsitektur hibrida MHE + MPC untuk data genomik sudah ada (Zhou dkk. 2026, OpenFHE CKKS + MP-SPDZ). J1 hanya berbeda bila memuat pilar keamanan formal: bukti simulasi, derivasi σ\_flood untuk Q = B(N + 1 + k), kebijakan kueri yang ditegakkan di dalam MPC, analisis kueri berulang, dan benchmark LAN serta WAN melawan MPC murni dengan fungsi identik.

## Lapis 5: Evaluasi dan hasil kunci

Evaluasi menjawab tiga pertanyaan terpisah: apakah Jaccard menemukan pasien yang benar (WP4a, plaintext), apakah versi terenkripsi memberi jawaban yang persis sama dan berapa biayanya (WP4, WP4b), dan berapa yang bocor ke KH (LEAK1). Semua hasil memakai latar REAL 1000G dengan spike-in SYNTHETIC.

### 8.1 Desain eksperimen

- **Kasus**: 20 kasus per tier, masing-masing diberi 2 dari 4 lokus PLA2G6 (M = 4, m = 2, penetrans p = 1,0).
- **Pasangan positif**: dua kasus. **Pasangan negatif**: kasus dengan latar.
- **Plafon deteksi**: dua kasus bisa memilih pasangan lokus yang tidak beririsan. Peluang berbagi minimal satu lokus = 1 − 1/C(4,2) = 1 − 1/6 = 5/6 ≈ 0,83 (Mat §8). Jadi TPR maksimum sekitar 0,83 pada tingkat varian; inilah alasan Jaccard tingkat gen direncanakan di J1.
- **Split**: kalibrasi/uji 50/50, 20 seed acak. τ dipilih di data kalibrasi, dinilai di data uji. Sampel uji JPT tidak boleh bocor ke kalibrasi EAS, karena JPT ⊂ EAS.

### 8.2 Metrik (Mat §9)

- **TPR** (*sensitivity*) = bagian pasangan positif yang terdeteksi. **FPR** = bagian pasangan negatif yang salah dibilang mirip.
- **ROC** = kurva TPR terhadap FPR saat ambang digeser. **AUC** = luas di bawahnya: peluang skor pasangan positif lebih tinggi dari pasangan negatif acak. 0,5 = menebak, 1,0 = sempurna.
- **Youden J** = TPR − FPR; τ yang memaksimalkannya dipilih sebagai titik kerja utama. F1 dilaporkan juga.
- τ dilaporkan sebagai median \[IQR\] dan rentang, karena berubah antar seed.

### 8.3 Hasil kemiripan (WP4a, data uji)

| Skor | JPT | EAS | ALL |
| --- | --- | --- | --- |
| Jaccard | 0,68–0,75 | 0,86–0,88 | 0,89–0,90 |
| Norma \|x\_i\| saja | 0,55–0,64 (semua tier) |  |  |
| Hamming | ≈ 0,47–0,50 |  |  |

Artinya: Jaccard jauh di atas menebak, sedangkan Hamming setara menebak karena bias ukuran. Norma saja rendah, jadi desain spike-in tidak "terlalu mudah" (pilot awal yang terlalu mudah punya AUC norma ≈ 0,97 dan sudah diganti).

**Pembanding jujur (WP6a):** aturan "berbagi ≥ 1 varian langka" (c\_i ≥ 1) hampir setara Jaccard pada EAS/ALL (ketidaksesuaian 0,8–1,9%, |ΔAUC| ≤ 0,010), tetapi berbeda 14,5–28% pada JPT. Ini wajib dibahas terbuka di naskah.

### 8.4 Kebenaran dan biaya BFV (WP4 v4, ukur ulang idle)

- 0 ketidakcocokan pada 292.440 evaluasi pasangan × τ.
- Enkripsi kueri 4,55 ms; cek biner ±77 ms; evaluasi per pasangan 22,6 ms (L = 4.096) / 23,9 ms (L = 8.192).
- Ruang noise tersisa (*headroom*) 8–12 bit pada vektor tepi dan 13–16 bit pada data spike-in.
- Kondisi ukur: satu thread (OMP\_NUM\_THREADS = 1), mesin desktop tanpa swapping aktif; ukur ulang 7 Des berbeda median 0,35% dari run 6 Des.

### 8.5 Pembanding Paillier (WP4b-A)

| Ukuran (ALL, L = 8.192) | BFV | Paillier 3.072-bit |
| --- | --- | --- |
| Waktu per kueri | 59,78 s (online) | 291,5 s (total; rinciannya di T3 c1\_tables\_v4) |
| Ukuran kueri | 257 KiB | 6 MiB |
| Siapa melihat Z\_i | KH | Klinisi |
| Cek biner | Ada | Tidak ada |

0 selisih pada 264.880 evaluasi. Paillier di sini adalah batas bawah biaya langkah protokol, bukan implementasi teroptimasi. Biaya dikutip sebagai N × mean dengan satu basis per baris.

### 8.6 Kebocoran

Lihat tabel LEAK1 di Lapis 4 (6.3): c\_i dan |q| bocor 100% ke KH; alel kueri terbukti 0% (JPT) sampai 57,5–76,7% (ALL).

## Posisi terhadap literatur

Kontribusi riset ini adalah model ancaman, bukti, dan evaluasi serangan–pertahanan untuk pencarian pasien penyakit langka yang mirip secara genetik, bukan primitif kriptografi baru. Hampir setiap komponen sudah ada di literatur; yang belum ditemukan hanya kombinasinya. Tulis "belum ditemukan", jangan "pertama".

### 9.1 Yang tidak boleh diklaim baru

| Komponen | Sudah ada di |
| --- | --- |
| Offset Z tanpa pembagian (Tversky/Jaccard berambang) | Shimizu dkk. 2015 (BMC Bioinformatics); Essex 2019 (IEEE TIFS); paten Brainlab US 11,750,364 B2 |
| Rilis keputusan 1 bit, bukan skor | Salem dkk. 2019 (PoPETs); Pratapa & Essex 2024 (JISA) |
| Server menghitung ulang \|q\| | Shimizu 2015; EdalatNejad dkk. 2023 |
| Cek biner acak di BFV tanpa ZK | EdalatNejad dkk. 2023 (PoPETs), wajib dikutip di C1 |
| Perbandingan BFV vs HE aditif | EdalatNejad 2023 (Fig. 8) |
| Jaccard privat atas SNP | Woods dkk. 2023 (JMIR, MP-SPDZ) |
| Enc2Share / decryption-to-shares | Mouchet dkk. 2021 (PoPETs §4.7) |
| Query Budget, anggaran privasi per peneliti | Raisaro 2017; MedCo 2019 |
| Kunci kolektif multi-situs | MedCo 2019; FAMHE 2021 |
| MHE + MPC (OpenFHE + MP-SPDZ) pada genomik | Zhou dkk. 2026 (Bioinformatics) |
| Penemuan pasien serupa lintas institusi dengan FHE | PatDiscover 2025 (ACSAC Workshops) |

### 9.2 Pembanding terdekat

- **PRISM** (Akkaya dkk., Bioinformatics 2025): threshold BFV di OpenFHE untuk penyakit langka, tetapi **menyaring varian lokus demi lokus** menurut pola pewarisan (resesif, dominan, *de novo*). Riset ini **mencari pasien** lewat kemiripan multi-lokus. Domain dan alat sama, tugas berbeda. Kode publiknya memakai kunci aditif N-of-N dan keluaran plaintext untuk peneliti.
- **Shimizu dkk. 2015**: offset identik (Tversky α = β = 1) untuk senyawa kimia, klien mendekripsi nilai asli di antara *dummy* acak. Tidak punya Guard 1, sehingga 0/0 bisa menjadi cocok palsu. Trade-off dua arah dengan C1.
- **Pratapa & Essex 2024**: dua pihak, Okamoto–Uchiyama, jarak Euklides kuadrat (≤ 256 lokus), rumah sakit mendapat bit per rekam. Paling dekat untuk ide "rilis keputusan, bukan skor".
- **PatDiscover 2025**: penemuan pasien serupa dengan BFV/CKKS OpenFHE dan uji ambang di dalam HE, motivasi penyakit langka, tetapi atribut klinis (bukan genotipe), satu *key manager*, tanpa cek *well-formedness*.
- **Zhou dkk. 2026**: MHE CKKS + MP-SPDZ untuk 2–4 skalar agregat, LAN saja, tanpa definisi keamanan dan bukti. Pembeda J1 ada di pilar keamanan formal dan WAN.
- **MedCo 2019**: kunci kolektif EC-ElGamal, DP dengan anggaran per investigator, eksplorasi kohort; kebocoran ke penanya mirip Mode B, tetapi kebocoran ke server dan model kolusinya berbeda.

### 9.3 Kalimat posisi yang aman

> Kami mempelajari pencarian pasien penyakit langka yang mirip secara genetik di banyak rumah sakit, dengan kontribusi pada model ancaman, analisis kebocoran yang terukur pada data 1000G, dan perbandingan biaya yang adil, bukan pada primitif kriptografi baru.

Kualifikasi evaluasi yang wajib: *controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors*.

## Peta jalan 3 tahun dan materi yang dibutuhkan

Setiap tahap memakai lapis yang berbeda, jadi urutan belajar mengikuti urutan publikasi. Tahun 1 cukup menguasai Lapis 1–5 dokumen ini; tahun 2–3 menambah materi baru.

| Tahap | Waktu target | Isi | Materi yang harus dikuasai |
| --- | --- | --- | --- |
| C1 | Draf siap 29 Jan 2027 (venue menunggu Sensei) | BFV kunci tunggal, cek biner, pembanding Paillier, LEAK1 | Lapis 1–5 |
| J1 | Submit ≤ 31 Mar 2027 (paling lambat 15 Apr) | 3 rumah sakit, Enc2Share + flooding, edaBits, Mode A/B, bukti simulasi, LAN/WAN, Jaccard tingkat gen | Lapis 4b + dasar bukti simulasi (*real/ideal*), smudging lemma, MP-SPDZ |
| C2 | Bulan 15–17 | MinHash LSH oblivious dengan padding bucket, pencarian sub-linier | LSH, MinHash, oblivious data structure |
| J2 | Bulan 21–22 | Threshold t-of-M (Shamir), banyak rumah sakit di WAN, DP-SVT | Shamir secret sharing, interpolasi Lagrange, differential privacy |
| J3 (opsional) | Bulan 26–28 | Survei/SoK, atau ZK-PoK lattice untuk kueri | Zero-knowledge proof berbasis lattice |

Jalur IACR (permintaan Sensei, tambahan, tidak mengganti syarat lulus): tahun 2 menyiapkan topik berbentuk kriptografi, misalnya ZK-PoK *well-formedness* kueri atau protokol *threshold set-similarity* dengan bukti formal. Tenggat venue IACR belum diverifikasi.

## Glosarium

| Istilah | Arti singkat | Lapis |
| --- | --- | --- |
| Alel minor | Alel yang lebih jarang di suatu posisi; menentukan nilai carrier 1 | 1 |
| AUC | Luas di bawah kurva ROC; 0,5 = menebak | 5 |
| Automorfisme Galois | Permutasi slot; indeks 2n − 1 menukar dua baris | 3 |
| BFV | Skema HE bilangan bulat eksak berbasis RLWE (Fan–Vercauteren 2012) | 3 |
| c\_i = ⟨q, x\_i⟩ | Jumlah varian langka bersama (irisan) | 2 |
| Carrier | Pembawa alel minor; nilai 1 di vektor | 1 |
| CKG | *Collective Key Generation*, kunci publik bersama tanpa dealer | 4b |
| ClinVar P/LP | Varian berlabel *Pathogenic*/*Likely pathogenic* | 1 |
| Counting bound | I ≤ B · H2(α): batas jumlah bit, bukan jaminan privasi | 4 |
| Depth (kedalaman perkalian) | Banyaknya perkalian ciphertext berantai; Z butuh 1 | 2, 3 |
| edaBits | Bit acak dua dunia (aritmetika/biner) untuk perbandingan murah di MPC | 4b |
| Enc2Share | Ubah ciphertext menjadi pecahan rahasia tanpa dekripsi terbuka | 4b |
| Guard 1 | 1 ≤ \|q\| ≤ w\_max dan \|x\_i\| ≥ 1 | 1b |
| Guard 2 | max(2aw, (b − a)w) ≤ (t − 1)/2 | 2 |
| HE | Enkripsi homomorfik: hitung di atas ciphertext | 3 |
| ILP | *Integer linear programming*, dipakai LEAK1 untuk membuktikan alel | 4 |
| IND-CPA-D | Keamanan bila penyerang juga melihat hasil dekripsi | 3, 4b |
| KH | *Key-holder hospital*, pemegang kunci tunggal di C1 | 3b |
| LD | *Linkage disequilibrium*: varian berdekatan saling berkorelasi | 4 |
| MAF | *Minor allele frequency* = min(f, 1 − f) | 1 |
| Mode A / Mode B | Rilis 1 bit per kohort / 1 bit per pasien | 4b |
| MPC | *Multi-party computation*: beberapa pihak menghitung tanpa saling membuka input | 4b |
| Noise flooding | Menambah noise besar agar dekripsi parsial tidak membocorkan kunci | 4b |
| Paillier | HE aditif berbasis faktorisasi; pembanding di WP4b | 3 |
| Query Budget B | Batas jumlah kueri per klinisi, dihitung per τ | 4 |
| RLWE | Masalah lattice yang menjadi dasar keamanan BFV | 3 |
| Slot SIMD | Satu ciphertext memuat 8.192 angka independen | 3 |
| Spike-in | Menanam varian patogenik ke vektor orang sehat (SYNTHETIC) | 1 |
| t (plaintext modulus) | 1.032.193; semua angka dihitung modulo t | 2, 3 |
| τ = a/b | Ambang Jaccard, parameter saat kueri, dikalibrasi Youden | 2, 5 |
| Youden J | TPR − FPR; dipakai memilih τ | 5 |
| Z\_i | (a+b)c\_i − a(\|q\| + \|x\_i\|); Z\_i ≥ 0 berarti mirip | 2 |

## Latihan pemahaman

Kerjakan tanpa melihat jawaban. Soal 1–4 hitungan, 5–8 konsep, 9–10 menjelaskan seperti di depan Sensei.

1. q = \[1, 1, 0, 1, 0, 0, 1\], x = \[1, 0, 0, 1, 1, 0, 1\]. Hitung |q|, |x|, c, J, dan Z untuk τ = 1/2. Mirip atau tidak?
2. Dengan w = 500 dan t = 1.032.193, apakah τ = 3/700 aman menurut Guard 2?
3. Mengapa vektor kosong q = x = 0 harus ditolak? Hitung Z-nya untuk τ = 1/3.
4. Satu cek biner lolos palsu dengan peluang sekitar 1/t. Berapa kira-kira peluang untuk 2 cek dan 3 cek dalam pangkat dua? (log2 1.032.193 ≈ 19,98)
5. Mengapa BFV tidak bisa langsung menghitung J, tetapi bisa menghitung Z?
6. Sebutkan tiga hal yang dipelajari KH di C1 dari Z\_i, dan satu cara J1 menutupnya.
7. Apa beda IND-CPA dan IND-CPA-D, dan mengapa J1 butuh noise flooding?
8. Mengapa AUC Hamming ≈ 0,5 pada data ini, padahal Jaccard 0,68–0,90?
9. Jelaskan dalam 3 kalimat beda riset ini dengan PRISM.
10. Sensei bertanya: "Kalau jawabannya cuma 1 bit, kenapa masih ada kebocoran?" Jawab dalam 4 kalimat.

- Kunci jawaban
  1. |q| = 4, |x| = 4, c = 3 (posisi 1, 4, 7), gabungan = 5, J = 0,6. Z = 3·3 − 1·8 = 1 ≥ 0, mirip.
  2. a = 3, b = 700. 2aw = 3.000 ≤ 516.096; (b − a)w = 697 × 500 = 348.500 ≤ 516.096. Aman.
  3. J = 0/0 tidak terdefinisi, tetapi Z = (1+3)·0 − 1·(0 + 0) = 0 ≥ 0, sistem salah menjawab mirip.
  4. Dua cek ≈ 2^−39,95 (sedikit di atas 2^−40); tiga cek ≈ 2^−59,9, jadi ≤ 2^−40.
  5. BFV hanya punya tambah dan kali modulo t; tidak ada pembagian. Z didapat dengan kalikan silang, sehingga hanya butuh tambah dan satu perkalian.
  6. c\_i, |q|, dan sebagian isi q (lewat persamaan linier / ILP). J1 menutupnya dengan Enc2Share + MPC sehingga tidak ada pihak yang melihat Z\_i.
  7. IND-CPA: penyerang hanya melihat ciphertext. IND-CPA-D: penyerang juga melihat hasil dekripsi, yang pada HE eksak/ambang bisa membocorkan noise lalu kunci. Noise flooding menenggelamkan noise asli dalam dekripsi parsial.
  8. Hamming = |q| + |x| − 2c dikuasai ukuran |x|, bukan oleh varian bersama, sehingga urutannya hampir acak terhadap label kasus.
  9. PRISM menyaring varian lokus demi lokus menurut pola pewarisan dalam keluarga atau kohort. Riset ini mencari pasien lain yang berbagi beberapa varian langka sekaligus. Keduanya memakai BFV dan penyakit langka, tetapi tugas dan model ancamannya berbeda.
  10. Satu bit per kueri memang kecil, tetapi kueri bisa diulang dan dipilih secara adaptif. Penyerang bisa mengubah satu lokus lalu melihat apakah bit berubah. Serangan beacon membuktikan ratusan jawaban ya/tidak cukup untuk membuka keanggotaan, dan LD memperkuatnya. Karena itu riset ini membatasi kueri (Query Budget) dan mengukur kebocoran, bukan menganggap 1 bit aman.

## Daftar periksa penguasaan

Centang hanya bila Anda bisa menjelaskannya tanpa catatan dalam 1 menit.

**Lapis 1 Data**

- [ ] Menjelaskan SNP biallelic, genotipe 0/0, 0/1, 1/1, dan carrier alel minor
- [ ] Menjelaskan MAF terlipat dan mengapa EAS\_AF bukan referensi independen
- [ ] Menyebut tiga tier (104, 504, 2.504) dan mengapa ketiganya tidak independen
- [ ] Menjelaskan spike-in PLA2G6 dan label REAL vs SYNTHETIC

**Lapis 2 Rumus**

- [ ] Menurunkan Z dari Jaccard dengan kalikan silang
- [ ] Menjelaskan Guard 1 dan Guard 2 beserta contoh gagalnya
- [ ] Menjelaskan mengapa Hamming bias ukuran

**Lapis 3 Kriptografi**

- [ ] Membedakan Paillier, BFV, CKKS dan kapan dipakai
- [ ] Menjelaskan n, t, q, slot, rotasi, automorfisme, dan depth 1
- [ ] Menjelaskan cek biner dan mengapa butuh k = 3

**Lapis 4 Keamanan**

- [ ] Mengisi tabel "siapa melihat apa" di C1
- [ ] Menjelaskan hasil LEAK1 dan mengapa itu batas bawah
- [ ] Menceritakan serangan beacon 2015–2026 dan peran LD
- [ ] Menjelaskan Query Budget dan batas counting bound
- [ ] Menjelaskan Enc2Share, noise flooding, edaBits, Mode A/B

**Lapis 5 Bukti**

- [ ] Menjelaskan AUC, Youden, plafon 5/6, dan hasil per tier
- [ ] Menyebut angka biaya BFV vs Paillier dan batasan pengukurannya
- [ ] Menyebut lima karya yang membatasi klaim kebaruan, dan kalimat posisi yang aman
