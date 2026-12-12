# Matematika dasar untuk riset Encrypted Similar-Patient Search

> Ekspor Markdown dari Claude Docs (https://claude.ai/artifact/XeUrunjw3SXf66xKKJwZJb), 2026-12-12. Versi hidup di tautan itu; gambar di `figures/explainer_2026-12-11/`.

Dec 11, 2026 · @avip

## Cara memakai modul ini

Modul ini hanya memuat matematika yang dipakai di naskah dan kode riset, dari dasar sampai ke bagian yang paling teknis. Urutannya: himpunan dan vektor, pecahan dan kalikan silang, modulo, peluang, statistik, lalu informasi. Setiap bagian punya contoh dari data riset kita. Latihan dan kuncinya ada di bagian akhir.

## 1. Notasi dasar

| Simbol | Arti | Contoh di riset |
| --- | --- | --- |
| ∈ | anggota himpunan | posisi j ∈ {1, …, L} |
| ∑ | penjumlahan |  |
| ∧, ∨ | dan, atau | cek biner gagal bila ada yang tidak 0 |
| ⟺ | jika dan hanya jika | J ≥ a/b ⟺ Z ≥ 0 |
| ⌈x⌉ | pembulatan ke atas | ⌈L/n⌉ = 13 ciphertext untuk L = 100.000 |
| O(N) | kompleksitas, naik sebanding N | pencarian linear O(N) |
| ∈{0,1} | nilai hanya 0 atau 1 | vektor biner q ∈ {0,1}^L |

Untuk memahami naskah, cukup hafal simbol-simbol ini.

## 2. Himpunan: irisan, gabungan, selisih

Himpunan adalah kumpulan benda. Di riset ini, benda-bendanya adalah varian langka. Untuk dua pasien A dan B:

- **Irisan** A ∩ B: varian yang dimiliki keduanya.
- **Gabungan** A ∪ B: varian yang dimiliki salah satu atau keduanya.
- **Selisih** A \\ B: varian yang hanya dimiliki A.
- **Ukuran** |A|: jumlah anggota.

Contoh: A = {2, 5, 9}, B = {5, 9, 14, 20}. Maka A ∩ B = {5, 9} dengan ukuran 2, dan A ∪ B = {2, 5, 9, 14, 20} dengan ukuran 5.

Selalu berlaku |A ∪ B| = |A| + |B| − |A ∩ B|. Persamaan ini dipakai di naskah untuk menghitung gabungan tanpa mendaftar anggotanya.

## 3. Vektor biner dan hubungannya dengan himpunan

Vektor biner adalah deretan 0 dan 1 sepanjang L posisi. Setiap pasien x\_i dan kueri q adalah vektor seperti ini. Sebuah vektor biner sama dengan himpunan posisi yang bernilai 1.

- **Norm** |q|: jumlah angka 1 pada q, sama dengan ukuran himpunannya.
- **Hasil kali dalam** ⟨q, x\_i⟩: jumlah posisi j yang q\_j = 1 dan x\_ij = 1. Ini sama dengan irisan.

```latex
\langle q, x_i \rangle = \sum_{j=1}^{L} q_j \, x_{ij} = |A \cap B|
```

Contoh dari modul Anda: q = \[1,0,1,1,0\] dan x = \[1,1,0,1,0\]. Posisi yang keduanya 1 adalah j = 1 dan j = 4, jadi ⟨q, x⟩ = 2. Ukuran masing-masing 3, sehingga gabungannya 3 + 3 − 2 = 4.

Karena hanya 1 dan 1 yang menghasilkan 1 dalam perkalian, ⟨q, x⟩ bisa dihitung dengan satu perkalian per posisi lalu dijumlahkan. Inilah alasan vektor biner cocok untuk BFV.

## 4. Pecahan dan Jaccard

Pecahan a/b berarti a dibagi b. Dalam riset ini ada tiga aturan pecahan yang harus dipegang:

- **Penyebut tidak boleh nol.** Karena itu kueri dan rekam wajib punya minimal satu varian (Guard 1).
- **Pecahan dibuat tereduksi** dengan membagi a dan b oleh FPB (faktor persekutuan terbesar). Contoh: 2/4 ditulis 1/2, karena FPB(2,4) = 2.
- **Ambang τ = a/b** di dalam riset selalu dalam (0, 1\].

Jaccard dua himpunan adalah irisan dibagi gabungan:

```latex
J(q, x_i) = \frac{\langle q, x_i \rangle}{|q| + |x_i| - \langle q, x_i \rangle}
```

Contoh dari modul: J = 2/4 = 0,5. Pada tabel hasil, nilai AUC dan TPR juga pecahan atau persen, tetapi itu adalah bagian dari bagian 9 dan 10, bukan Jaccard itu sendiri.

## 5. Pertidaksamaan dan kalikan silang

BFV tidak bisa membagi. Solusinya adalah mengalikan kedua sisi pertidaksamaan dengan penyebut, dengan syarat penyebutnya positif. Aturannya sederhana: jika b > 0 dan c > 0, maka c/d ≥ a/b setara dengan b · c ≥ a · d.

Dari J ≥ a/b dengan penyebut positif dan a, b bilangan bulat positif:

```latex
\frac{c}{s - c} \ge \frac{a}{b} \iff b\,c \ge a\,(s - c) \iff (a+b)\,c - a\,s \ge 0
```

Dengan s = |q| + |x\_i|, inilah rumus Z\_i yang dipakai di naskah:

```latex
Z_i = (a+b)\,c_i - a\,(|q| + |x_i|)
```

Cek dengan contoh modul, a = 1, b = 2: c = 2, s = 6. Maka Z = 3 · 2 − 1 · 6 = 0, sehingga mirip (0 ≥ 0). Jaccard = 2/4 = 0,5 pas sama dengan ambang 1/2.

Satu catatan penting: tanda Z\_i saja yang diperlukan. Jadi enkripsi tidak perlu membagi, cukup menghitung bilangan dan melihat tandanya.

## 6. Bilangan bulat, modulo, dan batas Guard 2

Modulo t berarti sisa bagi oleh t. Angka dalam BFV hidup di lingkaran dengan t posisi, sehingga angka yang melewati batas akan berbalik. Untuk t = 1.032.193, separuh bawah (0 sampai 516.096) dibaca positif dan separuh atas dibaca negatif.

Agar Z tidak melewati batas, kita perlu batas atas untuk nilai ekstrem Z.

- Terkecil: c = 0, |q| = |x\_i| = w, sehingga Z = −a · 2w = −2aw.
- Terbesar: c = w (kedua vektor identik), sehingga Z = (a+b) w − a · 2w = (b − a) w.

Agar aman, keduanya harus berada dalam batas:

```latex
\max(2aw,\ (b-a)w) \le \frac{t-1}{2}
```

Dengan w = 500 dan t = 1.032.193, (t − 1)/2 = 516.096. Maka 2a · 500 ≤ 516.096 memberi a ≤ 516, dan (b − a) · 500 ≤ 516.096 memberi b − a ≤ 1.032.

Contoh: τ = 1/45 aman, karena 44 · 500 = 22.000 jauh di bawah 516.096. τ = 1/1034 gagal, karena 1033 · 500 = 516.500 melewati batas.

Catatan: untuk membuat pertidaksamaan ini, kita membutuhkan tiga langkah dasar: nilai ekstrem dari penjumlahan, batas dari modulo, dan memilih ambang yang memenuhinya.

## 7. Pangkat dua, bilangan prima, dan ring polinomial (intuisi)

Bagian ini cukup dipahami sebagai intuisi, tidak perlu pembuktian.

- **Pangkat dua.** n = 8.192 = 2^13. BFV memakai transformasi NTT yang membutuhkan ukuran pangkat dua, sehingga 8.192 slot dapat diproses sekaligus.
- **Bilangan prima dengan syarat khusus.** t = 1.032.193 adalah bilangan prima. Syarat yang dibutuhkan BFV adalah t ≡ 1 (mod 2n). Dengan 2n = 16.384, kita cek: 1.032.193 − 1 = 1.032.192 = 16.384 · 63. Jadi memenuhi syarat itu.
- **Ring polinomial.** Ciphertext adalah polinomial dengan derajat n, dengan koefisien modulo q. Ruangnya ditulis R = Z\_q\[X\]/(X^n + 1). Anda tidak perlu mengerjakan aljabar ini secara manual. Cukup tahu bahwa 8.192 nilai bisa dikemas dalam satu ciphertext (SIMD).

Pertanyaan yang sering muncul: kenapa tidak memakai bilangan prima apa saja? Karena syarat ≡ 1 (mod 2n) menjamin struktur NTT, dan sisanya dipilih supaya ambang yang dibutuhkan muat dalam batas Guard 2.

## 8. Peluang dasar dan asal angka 5/6

Peluang suatu kejadian adalah jumlah cara yang disukai dibagi jumlah semua cara yang mungkin. Peluang tidak terjadi adalah 1 dikurangi peluang terjadi.

Contoh di naskah: dua pasien kasus, masing-masing membawa 2 dari 4 varian patogen PLA2G6. Berapa peluang mereka berbagi minimal satu varian?

- Jumlah cara memilih 2 dari 4 varian untuk pasien pertama: C(4,2) = 6.
- Agar tidak berbagi sama sekali, pasien kedua harus memilih 2 varian yang tersisa, dan itu hanya 1 cara dari 6 kemungkinan.
- Peluang tidak berbagi = 1/6, sehingga peluang berbagi minimal satu = 1 − 1/6 = 5/6.

Angka 5/6 ini menjadi batas deteksi: sekitar 83% jika kita menghitung pasangan yang berbagi dalam rata-rata.

Rumus C(n,k) = n!/(k!(n−k)!) menghitung jumlah cara memilih k dari n. Cukup pahami artinya, tidak perlu menghafal turunannya.

## 9. Statistik: median, TPR, FPR, AUC, Youden

Klasifikasi biner menghasilkan empat kemungkinan: benar positif (TP), salah positif (FP), benar negatif (TN), dan salah negatif (FN).

- **TPR (sensitivitas)** = TP / (TP + FN): dari pasien yang memang mirip, berapa yang terdeteksi.
- **FPR** = FP / (FP + TN): dari pasien yang tidak mirip, berapa yang salah dianggap mirip.
- **Youden J** = TPR − FPR. Ambang τ dengan J terbesar dipilih sebagai titik operasi.
- **AUC** adalah luas di bawah kurva ROC, yaitu grafik TPR terhadap FPR untuk semua ambang. Secara intuitif, AUC adalah peluang bahwa kasus yang mirip mendapat skor lebih tinggi daripada kontrol yang acak. 0,5 berarti sama dengan menebak, 1,0 berarti sempurna.
- **Median** adalah nilai tengah. Di naskah, nilai dilaporkan sebagai median dari 20 seed, bukan rata-rata, karena lebih tahan terhadap satu seed yang ekstrem.
- **IQR** adalah rentang antara kuartil 1 dan kuartil 3, yaitu tengah 50% data.

Contoh: jika TPR = 0,80 dan FPR = 0,10, maka J = 0,70. Itu nilai yang baik untuk ambang tersebut.

## 10. Entropi, bit, dan batas informasi I ≤ B

Entropi mengukur seberapa banyak ketidakpastian. Satuannya bit. Untuk peluang p, entropi biner adalah:

```latex
H_2(p) = -p \log_2 p - (1-p) \log_2 (1-p)
```

- H\_2(0,5) = 1 bit, yaitu ketidakpastian maksimum untuk satu jawaban ya/tidak.
- H\_2(0,02) ≈ 0,14 bit, karena jawaban "tidak" hampir pasti.

Aturan utama: jika penyerang menerima B jawaban, dan setiap jawaban paling banyak 1 bit, maka informasi yang bocor tentang pasien paling banyak B bit. Ini ditulis I ≤ B.

Sisa ketidakpastian pasien:

```latex
\frac{H(X_i \mid b_{1:B})}{H(X_i)} \ge 1 - \frac{B}{H(X_i)}
```

Contoh: H(X\_i) = 655 bit dan B = 20 memberi 1 − 20/655 = 0,969, yaitu 96,9%. Dengan B = 500, hasilnya 1 − 500/655 = 0,237, yaitu 23,7%.

Hati-hati: ini batas hitung, bukan bukti keamanan. Batas ini hanya menghitung jumlah bit, tidak memodelkan bagaimana penyerang memanfaatkan korelasi antarvarian.

## 11. Program linear bilangan bulat (ILP), intuisi

Program linear mencari nilai variabel yang memaksimalkan atau meminimalkan fungsi tujuan, dengan kendala linier. Pada ILP, variabel harus bilangan bulat, misalnya 0 atau 1.

Di analisis kebocoran (LEAK1), variabel q\_j ∈ {0,1} adalah posisi kueri yang belum diketahui. Setiap rekam pasien memberi kendala linier, misalnya bahwa jumlah posisi yang sama harus sama dengan c\_i. Solver ILP kemudian memeriksa apakah suatu q\_j = 1 pasti benar untuk semua solusi yang mungkin. Jika ya, posisi itu terbukti.

Intuisi sederhana: jika hanya ada satu cara untuk memenuhi semua kendala dan dalam cara itu q\_j = 1, maka q\_j pasti 1.

Catatan dari naskah: solver dijalankan dengan presolve dimatikan, karena presolve memberi hasil yang keliru pada kasus ini.

## 12. Peta: matematika ke bagian riset

| Bagian riset | Matematika yang dipakai |
| --- | --- |
| Jaccard dan vektor 0/1 | Himpunan, norm, hasil kali dalam |
| Rumus Z\_i | Pecahan, pertidaksamaan, kalikan silang |
| Guard 2 dan t = 1.032.193 | Modulo, batas nilai ekstrem, bilangan prima |
| Ukuran 4.096 dan 8.192 | Pangkat dua, NTT, ring polinomial (intuisi) |
| Ambang τ dan Youden | Statistik, TPR, FPR, AUC |
| 5/6 dan batas deteksi 83% | Peluang, kombinasi C(n,k) |
| Batas 96,9% dan 23,7% | Entropi, bit, I ≤ B |
| Kebocoran ke KH (LEAK1) | ILP dan kendala linier |

Jika Anda hanya menguasai tiga hal, kuasai: irisan dan gabungan, kalikan silang, dan TPR/FPR/AUC.

## Latihan

1. A = {1, 3, 4, 8}, B = {3, 4, 6}. Hitung |A ∩ B|, |A ∪ B|, dan Jaccard.
2. Vektor q = \[1,1,0,0,1\] dan x = \[0,1,0,1,1\]. Hitung ⟨q, x⟩, |q|, |x|, dan Jaccard.
3. Dengan a = 1, b = 3, c = 2, |q| = 3, |x| = 3, hitung Z. Apakah dianggap mirip?
4. Dengan t = 1.032.193 dan w = 500, apakah τ = 1/800 aman menurut Guard 2? Jelaskan.
5. Dua pasien masing-masing punya 3 varian dari 6 varian patogen. Berapa peluang mereka berbagi minimal satu varian?

## Kunci jawaban

1. Irisan {3, 4}, ukuran 2. Gabungan {1, 3, 4, 6, 8}, ukuran 5. Jaccard = 2/5 = 0,4.
2. ⟨q,x⟩ = 2 (posisi 2 dan 5). |q| = 3, |x| = 3. Gabungan = 3 + 3 − 2 = 4. Jaccard = 2/4 = 0,5.
3. Z = (1+3) · 2 − 1 · (3+3) = 8 − 6 = 2. Karena 2 ≥ 0, dianggap mirip.
4. 1/800: b − a = 799, sehingga (b − a) · 500 = 399.500 ≤ 516.096. Dan 2a · 500 = 1.000 aman. Jadi aman.
5. C(6,3) = 20 cara memilih untuk pasien pertama. Pasien kedua harus memilih 3 dari 6 dan tidak boleh berbagi, sehingga hanya 1 cara, yaitu tiga varian yang tersisa, dari C(6,3) = 20. Peluang tidak berbagi = 1/20. Peluang berbagi minimal satu = 19/20 = 0,95.
