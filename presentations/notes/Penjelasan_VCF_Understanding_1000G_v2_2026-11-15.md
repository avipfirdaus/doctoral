# Penjelasan Lengkap Presentasi: Understanding VCF Files (1000 Genomes chr22)

Nov 10, 2026 · @avip (diperbarui 15 Nov 2026: alasan filter tiga tier JPT/EAS/ALL, hasil WP1, koreksi argumen Hamming, dan rilis v5b)

## Gambaran besar dan alur cerita

Presentasi 20 slide ini menjawab satu pertanyaan: dari file VCF 1000 Genomes, data mana yang benar-benar perlu dikirim antar rumah sakit untuk mencari pasien penyakit langka yang mirip, dan mengapa hanya data itu, bukan seluruh isi file.

Alurnya tiga babak:

1. **Memahami VCF (slide 1-5).** Apa itu VCF, tiga bagian filenya, tampilan mentahnya, dan dataset 1000 Genomes yang kita pegang.
2. **Membaca data asli (slide 6-10).** Arti tiap kolom, cara membaca genotipe, mengapa mayoritas varian itu langka, dan dari mana label populasi JPT berasal.
3. **Dari VCF ke pencocokan terenkripsi (slide 11-18).** Gambar proses menyeluruh, vektor pasien, pemetaan CHROM/POS/REF/ALT ke slot, peran tiap field, alasan tidak mengirim seluruh VCF, kemiripan Jaccard, alur data, dan klasifikasi data.

Slide 19-20 menutup dengan aturan praktis, tool, dan ringkasan.

**Empat pesan inti yang harus tertinggal di audiens**

- VCF adalah daftar perbedaan terhadap genom referensi, bukan salinan genom utuh.
- Pada penyakit langka, sinyalnya ada di varian langka yang dimiliki bersama, bukan di posisi yang sama-sama normal.
- Dari sekian banyak kolom VCF, hanya posisi/alel (untuk menentukan slot) dan GT (untuk nilai bit) yang dipakai; semuanya diproses lokal.
- Yang meninggalkan rumah sakit hanya ciphertext, dan yang akhirnya dirilis hanya satu bit keputusan.

### Bullet ketiga diperjelas: kolom mana yang dipakai

Dari satu baris VCF, hanya empat kolom penentu lokasi (CHROM, POS, REF, ALT) dan kolom genotipe (GT) yang dipakai; semuanya dikerjakan di komputer rumah sakit. Baris di bawah adalah baris asli posisi 16050075, dengan peran tiap kolom ditulis di bawahnya.

|  | CHROM | POS | ID | REF | ALT | QUAL | FILTER | INFO | FORMAT | HG00096 | HG00097 | ... |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Isi baris asli** | 22 | 16050075 | . | A | G | 100 | PASS | AC=1;AF=0.000199681;AN=5008;... | GT | 0\|0 | 0\|0 | ... |
| **Peran** | LOCATE | LOCATE | tidak dipakai | LOCATE | LOCATE | QC (opsional) | QC (opsional) | opsional (memilih varian langka) | tidak dipakai | VALUE | VALUE | VALUE |
| **Dikirim keluar?** | tidak | tidak | tidak | tidak | tidak | tidak | tidak | tidak | tidak | hanya sebagai bit terenkripsi | hanya sebagai bit terenkripsi | ... |

Cara membacanya dari kiri ke kanan: **LOCATE** (kolom 1, 2, 4, 5) menjawab "varian yang mana?" dan dipakai untuk mencari nomor slot di panel; **VALUE** (kolom orang) menjawab "apakah pasien membawanya?" dan menjadi bit 0 atau 1. Dari 2.504 kolom orang, pengujian kita hanya memakai kolom yang dibandingkan (misalnya 104 orang JPT).

| Istilah | Arti sederhana | Pada baris di atas |
| --- | --- | --- |
| CHROM | Nomor kromosom, yaitu "bab" tempat varian berada | 22 |
| POS | Nomor huruf pada kromosom, yaitu alamat tepat varian | 16050075 |
| REF | Huruf pada genom referensi | A |
| ALT | Huruf yang berubah pada orang yang membawa varian | G |
| GT | Genotipe: kondisi dua salinan kromosom orang itu; 0 = sama dengan referensi, 1 = berubah | 0\|0 berarti kedua salinan normal |
| Panel | Daftar varian yang disepakati semua rumah sakit | misalnya varian ini ada di urutan pertama |
| Slot | Nomor kotak di dalam vektor; satu varian panel punya satu kotak | varian ini = slot 0 |
| Bit | Isi kotak: 1 jika pasien membawa varian, 0 jika tidak | 0\|0 menjadi bit 0 |
| Vektor | Deretan bit dari semua slot, satu vektor per pasien | (0, 0, 1, 0, ...) |
| Ciphertext | Vektor yang sudah dienkripsi; satu-satunya yang dikirim keluar | tidak bisa dibaca tanpa kunci |
| Diproses lokal | Dikerjakan di komputer rumah sakit, tanpa mengirim data mentah ke luar | seluruh langkah memetakan baris ke slot |

### Panel dan LOCATE: dibuat bagaimana, dikirim atau tidak, dan dipakai kapan

**Apakah panel harus dibuat sendiri?** Panel dibuat *sekali di awal* oleh konsorsium (tiga rumah sakit bersama Sensei), bukan per pasien dan bukan per pencarian. Isinya daftar L varian (4.096 atau 8.192) yang urutannya dikunci; urutan itulah yang menjadi nomor slot. Panel disusun dari pengetahuan publik, bukan dari data pasien tertentu, misalnya varian patogenik dari ClinVar dan MGeND (Jepang), ditambah varian langka (MAF < 1%) dari 1000 Genomes. Di pengujian kita: SNP biallelic langka JPT chr22 ditambah *planted* tanda patogenik pada rumah sakit simulasi H1-H3. Setelah disepakati, panel diberi nomor versi dan dipakai identik oleh semua rumah sakit pada build referensi yang sama (b37). Kriteria pemilihan persisnya (berdasarkan gen penyakit, berdasarkan frekuensi, atau campuran) adalah keputusan desain yang belum terkunci dan perlu disepakati dengan Sensei.

**Apakah LOCATE dienkripsi lalu dikirim?** Tidak: LOCATE milik pasien (CHROM, POS, REF, ALT) *tidak dikirim sama sekali*, baik terbuka maupun terenkripsi. Server tidak membutuhkannya karena posisi sudah tersirat pada nomor slot. Yang bersifat terbuka hanya *daftar panel* (koordinat dari L varian), yang dibagikan sekali di awal dan tidak terkait pasien mana pun. Jadi publik tahu varian apa yang dicari, tetapi tidak tahu varian mana yang dibawa pasien; itu hanya ada pada nilai bit yang terenkripsi. Alternatif mengenkripsi koordinat memerlukan pencarian terenkripsi yang jauh lebih berat dan tidak diperlukan pada desain ini.

**LOCATE dipakai kapan, di mana, dan untuk apa?**

| Tahap | Siapa dan di mana | Kapan | Fungsi LOCATE |
| --- | --- | --- | --- |
| 1. Menyusun panel | Konsorsium, secara offline | Sekali di awal proyek | Menjadi identitas tiap varian di daftar dan menetapkan urutan slot |
| 2. Membangun vektor pasien | Tiap rumah sakit, di komputernya sendiri | Setiap kali pasien baru diproses | Mencocokkan baris VCF pasien ke entri panel, sehingga GT ditulis di slot yang benar |
| 3. Pencocokan terenkripsi | Cloud dan komite | Saat ada pencarian | Tidak dipakai lagi; yang bekerja hanya nomor slot |

**Kaitannya dengan pencarian penyakit langka.** Dua pasien dengan penyakit langka yang sama cenderung membawa varian patogenik langka yang sama. Kemiripan dihitung dengan mengalikan slot i pasien A dengan slot i pasien B lalu menjumlahkannya (irisan ⟨q,x⟩); hasilnya hanya bermakna jika slot i berarti *varian yang sama* di semua rumah sakit. VCF tiap rumah sakit memuat baris yang berbeda dan urutan yang berbeda (pada VCF klinis satu pasien, hanya varian pasien itu yang muncul), sehingga baris tidak bisa disejajarkan berdasarkan nomor baris. LOCATE (CHROM+POS+REF+ALT) adalah satu-satunya cara memastikan "varian yang sama" jatuh di slot yang sama.

&#91;embedded content: LOCATE aligns two hospitals' vectors · 4 slots, 2 patients\]

Cara membaca gambar: panel menetapkan urutan slot; LOCATE mencocokkan tiap baris VCF (yang urutannya berbeda di tiap rumah sakit) ke slotnya, sehingga vektor A dan B sejajar dan dapat dikalikan slot demi slot.

Alignment dikerjakan di sisi pengirim, memakai panel yang sudah dibagikan di awal, jadi koordinat tidak perlu ikut dikirim saat pencocokan.

**Dua hal yang perlu dibedakan:**

- **Panel dibagikan.** Daftar “slot 0 = 22:16050075 A>G, slot 1 = 22:16050115 G>A, ...” dibagikan satu kali di awal ke semua rumah sakit, dan isinya identik di semuanya. Daftar ini tidak berisi data pasien mana pun.
- **LOCATE pasien tidak dikirim.** Baris VCF pasien, beserta CHROM/POS/REF/ALT-nya, tidak dikirim saat pencocokan.

**Urutan kerjanya:**

1. **Alignment di rumah sakit pengirim.** Rumah sakit A memegang panel dan VCF pasiennya. Untuk tiap entri panel, ia mencari apakah VCF pasien membawa varian itu. Jika ya, slot itu diisi 1, jika tidak diisi 0. Ini dikerjakan lokal, offline.
2. **Hanya vektor terenkripsi yang dikirim.** Vektornya sudah berurutan sesuai panel, dan hanya ciphertext-nya yang dikirim.
3. **Rumah sakit B melakukan hal yang sama.** Ia memakai panel yang sama, sehingga vektornya otomatis sejajar dengan milik A.
4. **Cloud mengalikan slot demi slot.** Cloud hanya berpegang pada kesepakatan “slot i = entri panel i”. Ia tidak perlu tahu varian apa yang ada di slot itu.

Analoginya: semua rumah sakit memegang kuesioner yang sama dengan pertanyaan bernomor. Tiap rumah sakit menjawab sendiri dan hanya mengirim jawaban berurutan nomor, tanpa teks pertanyaan. Karena nomornya disepakati, jawaban dari dua rumah sakit bisa dibandingkan.

**Risiko yang perlu dijaga.** Cloud tidak bisa memeriksa apakah rumah sakit memakai panel yang benar, karena ia hanya melihat ciphertext. Jika versi panel berbeda, slot bergeser dan hasilnya salah tanpa ada peringatan. Pengamannya: beri nomor versi dan hash publik pada panel, lalu sertakan nomor versi itu bersama ciphertext (bukan koordinat pasien) dan tolak vektor yang versinya tidak sama.

**Membaca gambar pertama langkah demi langkah**

1. **Kotak abu-abu paling atas** adalah panel: empat slot contoh dengan posisi asli dari file chr22 (slot 0 = 16050075 A>G, slot 1 = 16050115 G>A, slot 2 = 16050922 T>G, slot 3 = 16051075 G>A).
2. **Kotak Hospital A dan B** berisi baris VCF tiap pasien. Perhatikan bahwa urutan barisnya berbeda (A menulis 16050922 dulu, B menulis 16050075 dulu). Panah "LOCATE: row to slot" mencocokkan tiap baris ke slot lewat CHROM, POS, REF, ALT, bukan lewat urutan baris.
3. **Panah "GT to bit"** mengubah genotipe menjadi bit: `0|1` menjadi 1 dan `0|0` menjadi 0. Slot yang tidak punya baris di VCF diisi 0.
4. **Deretan kotak Vector A dan Vector B** adalah hasilnya: A = (0, 0, 1, 0) dan B = (1, 0, 1, 0). Kotak berwarna biru menandai slot yang bernilai 1 di *kedua* vektor (slot 2); kotak tebal tanpa warna (slot 0 milik B) bernilai 1 hanya di B.
5. **Kotak biru di bawah** menghitung kemiripan dari kedua vektor itu. Bagian berikut menjelaskan rumusnya per bagian.

Angka-angka di rumus itu berasal dari diagram yang sama. Rumusnya dibaca begini:

**J = I / (|q| + |x| − I), dengan I = ⟨q, x⟩**

Pada diagram, tanda “− 1” di rumus bukan konstanta. Itu nilai I (irisan) yang kebetulan 1.

| Simbol | Arti | Asal nilai di diagram |
| --- | --- | --- |
| q | Vektor bit pasien yang dicari (Rumah sakit A) | (0, 0, 1, 0) |
| x | Vektor bit pasien kandidat (Rumah sakit B) | (1, 0, 1, 0) |
| \|q\| | Jumlah bit 1 di q | A hanya punya slot 2, jadi 1 |
| \|x\| | Jumlah bit 1 di x | B punya slot 0 dan slot 2, jadi 2 |
| I = ⟨q, x⟩ | Irisan: berapa slot yang bernilai 1 di q dan di x | Hanya slot 2, jadi 1 |

**Dari mana tiap nilai didapat**

- **|q| dan |x|:** dihitung sekali oleh masing-masing rumah sakit saat membangun vektor (langkah “Count” di slide 12), lalu dienkripsi dan dikirim bersama vektornya.
- **I:** dihitung oleh server cloud di atas ciphertext. Vektor dikalikan slot demi slot (1×1 hanya di slot 2, sisanya 0), lalu hasilnya dijumlahkan. Server tidak melihat angka apa pun.

**Mengapa penyebutnya |q| + |x| − I.** Penyebut Jaccard adalah ukuran gabungan kedua himpunan varian. Varian yang dimiliki bersama terhitung dua kali bila |q| dan |x| dijumlahkan, jadi harus dikurangi satu kali, yaitu I. Di contoh: A membawa {slot 2} dan B membawa {slot 0, slot 2}. Gabungannya {slot 0, slot 2}, berukuran 2 = 1 + 2 − 1. Maka J = 1 / 2 = 0,5.

**Catatan penting.** Pipeline sebenarnya tidak pernah menghitung atau membuka J. Dengan ambang a/b = 1/2, yang dihitung adalah:

Z = (a + b)·I − a·(|q| + |x|) = 3×1 − 1×3 = 0, sehingga Z ≥ 0 dan hasilnya *match*.

Hanya tanda Z (1 bit) yang dirilis. J = 0,5 di diagram hanya untuk membantu pemahaman, dan ini perlu Anda katakan saat presentasi supaya tidak dikira skornya dibuka.

**Membaca rumus Jaccard di kotak hasil**

Langkah pertama adalah mengalikan kedua vektor slot demi slot dan menjumlahkan tiap kolom:

| Slot | Vector A | Vector B | A × B |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 |
| 3 | 0 | 0 | 0 |
| **Jumlah** | **1** | **2** | **1** |

Tiga jumlah di baris bawah itulah variabel rumusnya:

| Bagian rumus | Arti | Nilai di gambar | Dari mana |
| --- | --- | --- | --- |
| \|q\| | Jumlah bit 1 di vektor A (pasien yang dicari) | 1 | Jumlah kolom Vector A: 0+0+1+0 |
| \|x\| | Jumlah bit 1 di vektor B (pasien kandidat) | 2 | Jumlah kolom Vector B: 1+0+1+0 |
| I = ⟨q, x⟩ | Irisan: jumlah slot yang bernilai 1 di kedua vektor | 1 | Jumlah kolom A × B: 0+0+1+0 |
| \|q\| + \|x\| − I | Ukuran gabungan varian kedua pasien | 1 + 2 − 1 = 2 | Himpunan gabungan {slot 0, slot 2} |
| J | Irisan dibagi gabungan | 1 / 2 = 0,5 | Hasil akhir di kotak biru |

**Mengapa I dikurangkan di penyebut.** Varian yang dimiliki bersama (slot 2) terhitung dua kali jika |q| dan |x| hanya dijumlahkan: sekali di A dan sekali di B. Padahal di himpunan gabungan ia hanya satu. Karena itu I dikurangkan satu kali, sehingga penyebut = 2 (slot 0 dan slot 2), bukan 3.

**Cara menafsirkan J = 0,5.** Separuh dari seluruh varian langka yang dimiliki salah satu pasien juga dimiliki bersama oleh keduanya. J bernilai 0 jika tidak ada varian bersama dan 1 jika kedua pasien memiliki varian yang persis sama.

**Baris Z di kotak biru.** Pada pipeline sebenarnya J tidak pernah dihitung atau dibuka, karena pembagian tidak bisa dilakukan pada data terenkripsi dan skor kontinu tidak boleh didekripsi. Yang diuji adalah apakah J mencapai ambang a/b = 1/2 (a = 1, b = 2), dengan perkalian silang:

```latex
Z = (a+b)\,I - a\,(|q|+|x|) = (1+2)\cdot 1 - 1\cdot(1+2) = 0 \;\Rightarrow\; Z \ge 0 \;\Rightarrow\; \text{match}
```

Nilai Z = 0 berarti pasangan ini tepat berada di ambang (J = 0,5 = a/b). Sebagai pembanding, jika B tidak membawa slot 2 (x = (1, 0, 0, 0)), maka I = 0, |x| = 1, J = 0, dan Z = 3 × 0 − 1 × (1 + 1) = −2, sehingga hasilnya *no match*. Hanya tanda Z (satu bit) yang dirilis.

**Apa itu Z, untuk apa, dan mengapa J diuji terhadap ambang**

**Z adalah "skor selisih" yang tandanya langsung menjawab: mirip cukup atau tidak.** `Pertanyaan sistem sebenarnya hanya ya/tidak: "apakah pasien kandidat ini cukup mirip dengan pasien yang dicari?" Z dibuat agar jawaban itu terbaca dari tandanya saja: Z ≥ 0 berarti ya, Z < 0 berarti tidak.`

**Mengapa J diuji terhadap ambang, bukan dilaporkan nilainya?** Ada tiga alasan:

1. **Keputusan klinis butuh batas.** `Dokter tidak perlu tahu J = 0,4286 atau 0,4300. Ia perlu tahu "pasien ini layak ditinjau atau tidak". Ambang a/b (misalnya 1/2) adalah definisi "cukup mirip" yang disepakati antar rumah sakit.`
2. **Angka J itu sendiri berbahaya jika dibuka.** Skor kontinu dari banyak kueri bisa dipakai penyerang untuk menebak varian pasien lain (rekonstruksi lewat l`inkage disequilibrium`). Satu bit ya/tidak membocorkan jauh lebih sedikit.
3. **Enkripsi BFV/BGV tidak bisa membagi.** `J = I / (gabungan) butuh pembagian. Pengujian ambang bisa diubah menjadi perkalian dan penjumlahan saja, yang bisa dikerjakan di data terenkripsi.`

**Dari mana rumus Z berasal.** Mulai dari pertanyaan J ≥ a/b, lalu hilangkan pembagian dengan mengalikan kedua sisi dengan bilangan positif (penyebut gabungan dan b). Tanda ≥ tidak berubah karena keduanya positif:

```latex
\begin{aligned}
J \ge \tfrac{a}{b}
&\iff \frac{I}{|q|+|x|-I} \ge \frac{a}{b} \\
&\iff b\,I \ge a\,(|q|+|x|-I) \\
&\iff b\,I + a\,I - a\,(|q|+|x|) \ge 0 \\
&\iff \underbrace{(a+b)\,I - a\,(|q|+|x|)}_{Z} \ge 0
\end{aligned}
```

Baris kedua adalah silang-kali: sisi kiri dikalikan b dan penyebut gabungan, sisi kanan dikalikan a. Baris ketiga memindahkan semuanya ke satu sisi. Hasil akhirnya hanya berisi I, |q|, |x|, a, dan b, yaitu perkalian dengan konstanta lalu penjumlahan. Tidak ada pembagian, dan kedalaman perkalian antar-ciphertext hanya 1 (a dan b adalah bilangan publik).

**Mekanisme perbandingan, langkah demi langkah** (contoh ambang a/b = 1/2, jadi a + b = 3):

1. **Hitung I.** Kalikan vektor q dan x slot demi slot lalu jumlahkan, semuanya di data terenkripsi.
2. **Ambil |q| dan |x|.** Keduanya sudah dihitung sebelumnya dan ikut terenkripsi.
3. **Hitung dua suku.** Suku "untung" = 3 × I. Suku "batas" = 1 × (|q| + |x|).
4. **Kurangkan: Z = suku untung − suku batas.** Z masih terenkripsi.
5. **Dekripsi menjadi share, bukan angka.** Komite membuka Z hanya sebagai potongan rahasia (dengan noise flooding), sehingga tidak ada pihak yang melihat nilai Z.
6. **MPC mengambil tandanya.** MP-SPDZ memeriksa apakah Z ≥ 0 dan hanya mengeluarkan 1 bit: 1 = mirip, 0 = tidak.

**Cara membayangkan Z.** "Suku untung" adalah kecocokan yang kita kumpulkan (tiap varian bersama bernilai (a+b) = 3 poin), dan "suku batas" adalah anggaran yang diperbolehkan (tiap varian milik salah satu pasien memakai a = 1 poin). Jika poin kecocokan melebihi atau sama dengan anggaran, Z ≥ 0 dan pasien dianggap mirip.

Berikut beberapa contoh dengan ambang 1/2 (pertama tiga contoh dari gambar, lalu dua contoh yang lebih besar):

| \|q\| | \|x\| | I | J (alat bantu baca) | Z = 3·I − 1·(\|q\|+\|x\|) | Keputusan |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 1/2 = 0,50 | 3 − 3 = 0 | Match (tepat di ambang) |
| 1 | 1 | 1 | 1/1 = 1,00 | 3 − 2 = +1 | Match |
| 1 | 1 | 0 | 0/2 = 0,00 | 0 − 2 = −2 | No match |
| 4 | 6 | 3 | 3/7 ≈ 0,43 | 9 − 10 = −1 | No match (sedikit di bawah ambang) |
| 4 | 6 | 4 | 4/6 ≈ 0,67 | 12 − 10 = +2 | Match |

Perhatikan baris 4 dan 5: hanya dengan satu varian bersama tambahan (I dari 3 menjadi 4), tanda Z berbalik dari negatif ke positif. Tanda Z selalu setara dengan membandingkan J dan a/b, tetapi J sendiri tidak pernah dihitung pada data terenkripsi. Kolom J di tabel ini hanya alat bantu bagi pembaca.

&#91;embedded content: encryption mechanism · 5 stages, who sees what\]

Gambar kedua melanjutkan gambar pertama dengan vektor contoh yang sama: setelah vektor A dan B terbentuk, keduanya dienkripsi (tahap 1), dihitung di cloud tanpa dibuka (tahap 2), didekripsi bersama menjadi shares dengan noise (tahap 3), lalu MPC hanya mengambil tanda Z (tahap 4). Pada contoh, I = 1 dan Z = (1+2) × 1 - 1 × (1+2) = 0, sehingga b = 1 (tepat di ambang). Kolom kanan menunjukkan siapa yang melihat apa pada setiap tahap; hanya penanya yang menerima satu bit.

**Cara memakai dokumen ini.** Tiap slide dijelaskan dengan tiga bagian: *Yang tampil di slide*, *Penjelasan lengkap* (termasuk latar belakang yang tidak tertulis di slide), dan *Catatan penyaji* (cara menyampaikan, jebakan, dan pertanyaan yang mungkin muncul). Perkiraan durasi: 1,5-2 menit per slide, sekitar 30-40 menit total. Bagian yang saya beri tanda *(pengetahuan umum, verifikasi sebelum dikutip)* berasal dari pengetahuan saya, bukan dari file di folder Anda.

## Babak 1 - Memahami VCF (slide 1-5)

### Slide 1 - Judul

**Yang tampil.** "Understanding VCF Files", subjudul tentang penyimpanan, pembacaan, dan pemilihan data untuk pencocokan pasien terenkripsi, serta nama dan Student ID Anda.

**Penjelasan lengkap.** Slide ini menetapkan kontrak dengan audiens: Anda tidak akan mengajarkan genetika, melainkan cara membaca satu format file dan menarik keputusan desain darinya. Konteks yang mendasarinya: riset PhD Anda adalah *Encrypted Similar-Patient Search for Rare Disease* lintas rumah sakit, dan Step 0 pipeline-nya (preprocessing) dimulai dari VCF.

**Catatan penyaji.** Sebutkan tujuan dalam satu kalimat: "Hari ini saya jelaskan apa isi sebuah VCF, bagian mana yang kami pakai, dan bagian mana yang tidak pernah dikirim."

### Slide 2 - VCF hanya menyimpan perbedaan

**Yang tampil.** Empat kotak alur (Sequencer, Alignment, Variant calling, VCF), analogi buku dengan typo, dan contoh satu huruf yang berbeda (posisi 5, REF=T, ALT=C).

**Penjelasan lengkap.**

- Genom manusia sekitar 3 miliar huruf; dua orang berbeda pada kira-kira 0,1% posisi. Menyimpan seluruh genom per orang itu boros, sehingga yang disimpan hanya selisihnya terhadap *genom referensi*.
- Alurnya: sequencer membaca DNA sebagai fragmen pendek (file FASTQ); *alignment* menempatkan fragmen itu pada genom referensi (file BAM); *variant calling* mendeteksi posisi yang berbeda dari referensi; hasilnya ditulis ke VCF. Perangkat umumnya BWA untuk alignment dan GATK atau bcftools untuk variant calling *(pengetahuan umum, verifikasi sebelum dikutip)*.
- Penting: VCF *selalu relatif terhadap satu versi referensi*. File kita memakai build **b37/GRCh37** (`hs37d5.fa`). Posisi yang sama bisa berbeda koordinatnya di GRCh38, sehingga mencampur build adalah kesalahan klasik.
- Format ini dipelihara oleh GA4GH; file kita bertipe VCFv4.1.
- Perbedaan satu huruf seperti T menjadi C disebut **SNP** (single nucleotide polymorphism). Ada juga indel (sisipan/hapusan) dan varian struktural; baseline kita hanya memakai SNP.

**Catatan penyaji.** Analogi buku paling efektif untuk audiens non-medis. Kartu "Why it matters" di bawah mengaitkan ke riset: rumah sakit bertukar varian dalam format VCF.

### Slide 3 - Tiga bagian VCF

**Yang tampil.** Tiga kotak: baris meta (`##`), satu baris header (`#CHROM`), dan baris data, masing-masing dengan cuplikan asli.

**Penjelasan lengkap.**

- **Baris meta** berisi versi format, tanggal file, referensi, definisi tiap kunci INFO/FORMAT (misalnya AF, AC, GT), dan daftar kontig (kromosom). Ini kamus file: tanpa baris meta, kolom INFO tidak bisa ditafsirkan.
- **Baris header** satu baris yang diawali satu tanda `#`, berisi sembilan kolom tetap (CHROM, POS, ID, REF, ALT, QUAL, FILTER, INFO, FORMAT) lalu satu kolom per orang (ID sampel seperti HG00096).
- **Baris data**: satu baris per *varian* (bukan per orang). Tiap baris berisi lokasi, alel, statistik ringkas (INFO), dan genotipe setiap orang.
- Semua kolom dipisah karakter **tab**, bukan spasi. Itu sebabnya file ini mudah diproses skrip tetapi buruk dibaca manusia.

**Catatan penyaji.** Tekankan satu kalimat: *baris = varian, kolom = orang*. Ini membuka slide 6.

### Slide 4 - Tampilan mentah saat dibuka

**Yang tampil.** Panel teks seperti terminal dengan baris meta berwarna abu-abu, baris header tebal, dan tiga baris data asli (posisi 16050075, 16050115, 16051249), ditambah tiga angka: 252 + 1, 2.513, sekitar 10 KB.

**Penjelasan lengkap.** Semua isi panel dibaca langsung dari file `ALL.chr22...v5b.20130502.genotypes.vcf.gz` di folder Anda.

- Ada **252 baris meta** dan **1 baris header**. Menariknya, file chr22 tetap memuat deklarasi `##contig` untuk kromosom lain (barisnya dimulai dari kromosom 1), karena header berasal dari proyek yang sama untuk seluruh genom.
- Setiap baris data punya **2.513 kolom**: 9 kolom tetap + 2.504 sampel. Satu baris data sekitar 10 KB teks (2.504 genotipe kali kira-kira 4 karakter), sehingga satu baris saja bisa terlihat sebagai satu garis sangat panjang di editor teks.
- Ketiga baris data berstatus `QUAL=100` dan `FILTER=PASS`. Kolom ID berisi titik (`.`) karena tidak ada rsID di file ini.
- File berekstensi `.gz` adalah **bgzip** (gzip berblok), bukan gzip biasa; ini yang memungkinkan akses acak lewat indeks `.tbi`. Itu juga alasan file tidak bisa dibuka sebagai teks langsung.
- Temuan penting di file asli: baris ke-10 (posisi 16050654) bukan SNP, melainkan **varian struktural (CNV)** dengan ALT simbolik `<CN0>,<CN2>,<CN3>,<CN4>`. Baris multi-alel (misalnya `A C,G` di posisi 16051453) juga ada. Baseline kita membuang keduanya dan hanya mempertahankan SNP biallelic.

**Catatan penyaji.** Jika Sensei bertanya "Kenapa tidak dibuka saja di Excel?", jawabannya ada di sini: jutaan baris kali 2.513 kolom.

### Slide 5 - Dataset kita

**Yang tampil.** Empat angka (2.504 orang, 26 populasi, 5 super-populasi, 104 JPT) dan dua kartu: File 1 (VCF) dan File 2 (`.panel`).

**Penjelasan lengkap.**

- Dataset adalah **1000 Genomes Project Phase 3**, rilis `20130502`, kromosom 22. Proyek ini mensekuensing 2.504 orang sehat dari 26 populasi; totalnya sekitar 88 juta varian untuk seluruh genom *(pengetahuan umum, verifikasi sebelum dikutip)*.
- Lima super-populasi: AFR (Afrika), AMR (Amerika), EAS (Asia Timur), EUR (Eropa), SAS (Asia Selatan). EAS beranggotakan 504 orang: CHB 103, JPT 104, CHS 105, CDX 93, KHV 99. JPT = Japanese in Tokyo.
- Mengapa JPT: sasaran riset adalah konteks klinis Jepang (Okayama), sehingga populasi Jepang jadi dataset contoh. N=104 kecil, tetapi cukup untuk menguji preprocessing dan pipeline.
- Dua file berpasangan: VCF membawa genotipe tetapi **tidak** membawa label populasi; `integrated_call_samples_v3.20130502.ALL.panel` membawa ID sampel, populasi, super-populasi, dan jenis kelamin. Kode rilis `20130502` sama pada keduanya, dan satu panel dipakai untuk semua kromosom.
- 1000 Genomes adalah orang *sehat*, jadi tidak ada penyakit langka nyata di dalamnya. Itulah mengapa guardrail riset menambahkan *planted ClinVar/MGeND rare pathogenic signatures* pada tiga rumah sakit simulasi (H1, H2, H3).

**Catatan penyaji.** File yang dipakai adalah rilis **v5b** (`ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`, 205.612.353 byte, MD5 `afdf383a32fcef939ca8a468bef23759`), diunduh dari FTP resmi IGSR dan diverifikasi 11 Nov 2026. Beberapa dokumen proyek lama masih menyebut v5a dan sedang dikoreksi; selalu sebut v5b.

## Babak 2 - Membaca data asli (slide 6-10)

### Slide 6 - Membaca record asli

**Yang tampil.** Gambar beranotasi: potongan header, kolom bergrup warna (lokasi, alel, kualitas/INFO, genotipe), lima baris data, dan tiga kartu (Locus, Alleles, Genotypes).

**Penjelasan lengkap.**

- Gambar ini sengaja berwarna karena warnanya menandai kelompok kolom, bukan dekorasi: biru = lokasi (CHROM, POS, ID), hijau = alel (REF, ALT), kuning = QUAL/FILTER/INFO, ungu = FORMAT dan genotipe.
- Lima baris di gambar adalah **record asli dari file chr22, tetapi dipilih, bukan lima baris berurutan.** Baris ke-2 sebenarnya di file adalah posisi 16050115, bukan 16050568. Catatan pembicara sudah diperbaiki; jika ditanya, katakan "contoh terpilih dari bagian awal file".
- Pembacaan satu baris: kromosom 22, posisi 16.050.075, huruf referensi A, pada orang yang membawanya huruf itu berubah menjadi G.
- Kolom ID berisi `.` (kosong): varian ini belum punya nomor rsID di file ini.

**Catatan penyaji.** Mulai dari kiri ke kanan seperti membaca kalimat: *di mana* (CHROM, POS), *apa yang berubah* (REF, ALT), *seberapa umum* (INFO), *siapa yang membawa* (genotipe).

### Slide 7 - Kamus kolom dan INFO

**Yang tampil.** Kartu penjelasan tiap kolom dan tabel INFO yang sudah diterjemahkan untuk lima baris yang sama; tiga kartu: AC dan AN, AF, Rare variant.

**Penjelasan lengkap.**

- **POS** berbasis 1 (posisi pertama kromosom = 1) pada koordinat b37.
- **QUAL** adalah skor keyakinan variant calling (skala Phred); di file ini nilainya 100. **FILTER** = `PASS` berarti lolos semua filter kualitas.
- **INFO** adalah daftar `kunci=nilai` yang dipisah titik koma. Kunci yang benar-benar ada di file kita: `AC`, `AF`, `AN`, `NS`, `DP`, `EAS_AF`, `AMR_AF`, `AFR_AF`, `EUR_AF`, `SAS_AF`, `AA`, `VT`. Baris varian struktural punya kunci tambahan seperti `SVTYPE`, `END`, `CS`, dan bendera `MULTI_ALLELIC`.
- **AC** = jumlah salinan alel ALT yang teramati di seluruh orang; **AN** = total salinan alel yang diperiksa. AN = 5.008 karena 2.504 orang x 2 salinan kromosom. **AF = AC / AN**: misalnya AC=1 memberi AF = 1/5.008 = 0,000199681; AC=32 memberi 0,00638978; AC=563 memberi 0,11242. Semua angka ini cocok dengan baris asli file.
- `EAS_AF`, `EUR_AF`, dan seterusnya adalah frekuensi di tiap super-populasi (EAS dihitung dari 504 orang Asia Timur).
- **Varian langka** di riset Anda berarti MAF < 1% (AF < 0,01).

**Catatan penyaji.** Keputusan desain yang belum terkunci: frekuensi *mana* yang dipakai untuk menyaring langka (AF global, EAS\_AF, atau frekuensi JPT yang dihitung sendiri dari genotipe). Guardrail hanya menyebut MAF < 1%. Siapkan jawaban jika Sensei bertanya.

### Slide 8 - Membaca genotipe

**Yang tampil.** Empat kolom `0|0`, `0|1`, `1|0`, `1|1`, masing-masing dengan dua garis (salinan 1 dan 2) dan lingkaran terisi untuk alel alternatif, plus kartu "Two symbols" dan "For our research".

**Penjelasan lengkap.**

- Manusia diploid: dua salinan tiap kromosom, satu dari ayah, satu dari ibu. `0` = alel referensi, `1` = alel alternatif (ALT pertama).
- `|` berarti **phased** (diketahui salinan mana yang mana; 1000 Genomes Phase 3 sudah di-phasing dengan SHAPEIT2). `/` berarti unphased. `.` berarti data hilang.
- Pada varian **multi-alel** angkanya bisa lebih dari 1 (misalnya `2` untuk ALT kedua) dan pada baris CNV bisa muncul `3|0` atau `0|4`. Itu alasan lain baseline hanya memakai biallelic SNP.
- Untuk riset kita genotipe disederhanakan menjadi **satu bit carrier**: `0|0` jadi 0, sedangkan `0|1`, `1|0`, dan `1|1` jadi 1. Alternatif lain adalah dosis 0/1/2 (jumlah salinan ALT); dosis dipertimbangkan tetapi membuat komputasi terenkripsi lebih mahal dan tidak diperlukan untuk Jaccard berbasis himpunan.
- **Trade-off yang harus diakui:** bit carrier membuang perbedaan heterozigot vs homozigot. Pada penyakit resesif langka, status `1|1` bisa penting. Di JPT N=104, varian langka homozigot sangat jarang sehingga dampak pada baseline kecil. Untuk tahap lanjut ada opsi dua bit per varian (het dan hom) dengan harga L menjadi dua kali lipat.

**Catatan penyaji.** Dua garis dengan titik terisi di slide membuat konsep "dua salinan" langsung terlihat oleh non-medis; luangkan satu menit di sini.

### Slide 9 - Mayoritas varian itu langka

**Yang tampil.** Grafik batang lima kelas frekuensi alel dari 7.761 SNP biallelic, serta dua angka besar: 89,65% dan 43,77%.

**Penjelasan lengkap.**

- Data dihitung dari **8.000 record pertama chr22** (bukan seluruh kromosom). Dari situ ada 7.761 SNP biallelic. Kelasnya: AC=0 sebanyak 33; singleton (AC=1) 3.397; AF < 1% dengan AC >= 2 sebanyak 3.528; AF 1-5% sebanyak 351; AF >= 5% sebanyak 452.
- Tiga batang kiri berjumlah 6.958, yaitu 89,65% dari 7.761. Singleton 3.397 adalah 43,77%.
- Pola ini disebut *site frequency spectrum*: pada populasi manusia, sangat banyak varian yang hanya muncul di satu atau sedikit orang. Singleton artinya alel itu hanya terlihat pada satu dari 5.008 salinan kromosom.
- Hati-hati membaca: "banyak *varian* yang langka" tidak sama dengan "banyak varian per *orang* yang langka". Per orang, sebagian besar varian yang dibawa adalah varian umum; varian langka per orang jumlahnya jauh lebih sedikit. Itu justru alasan vektor pasien sangat jarang (sekitar 99% nol).
- Baris AC=0 (33 baris) adalah situs yang tercatat di file tetapi tidak ada alel ALT yang terpanggil; baseline membuangnya.

**Catatan penyaji.** Sebutkan "8.000 record pertama" secara eksplisit. Jika angkanya diklaim untuk seluruh chr22, itu tidak bisa dipertanggungjawabkan. Menghitung ulang untuk seluruh kromosom adalah langkah yang mudah jika diminta.

### Slide 10 - Label populasi berasal dari file `.panel`

**Yang tampil.** Gambar dua file yang digabung lewat sample ID, tiga langkah menurunkan frekuensi JPT, dan kartu "Key point".

**Penjelasan lengkap.**

- VCF hanya tahu ID sampel (HG00096, NA18939, dan seterusnya). Untuk mengetahui siapa yang JPT, ID itu dicocokkan dengan `.panel`, yang berbaris satu per orang dengan kolom `sample`, `pop`, `super_pop`, `gender` (2.504 baris; 104 baris dengan `pop=JPT`).
- Cara menurunkan frekuensi JPT: (1) filter `.panel` untuk `pop=JPT` dan ambil 104 ID; (2) ambil 104 kolom itu dari VCF; (3) hitung jumlah alel ALT pada 104 orang itu (AC\_JPT) lalu **AF\_JPT = AC\_JPT / 208** (104 orang x 2 salinan).
- AF\_JPT adalah angka baru yang *dihitung*, tidak tersimpan di VCF. `EAS_AF` di VCF mencampur lima populasi (504 orang), jadi `EAS_AF > 0` hanya berarti varian *mungkin* muncul pada JPT, bukan bahwa ia muncul.
- Kecocokan urutan sampel VCF dan panel sudah diperiksa di ujung awal dan akhir (HG00096 sampai NA21144).

**Catatan penyaji.** Slide ini mencegah salah paham yang tadinya muncul dalam diskusi kita: JPT bukan label di VCF. Ini juga alasan Anda perlu mengunduh dua file.

### Tambahan (15 Nov 2026) - Mengapa data difilter menjadi tiga tier: JPT, EAS, dan ALL

Slide 10 menjelaskan cara memilih orang JPT lewat `.panel`. Bagian ini menjawab pertanyaan lanjutannya: mengapa pengukuran varian langka (WP1) tidak hanya dijalankan pada JPT, tetapi juga pada EAS dan ALL. Intinya, "langka" bukan definisi tunggal. Hasilnya bergantung pada siapa dan berapa orang yang dihitung, dan WP1 mengukur seberapa besar perbedaan itu sebelum definisinya dipilih.

**1. Ukuran sampel menentukan arti "MAF < 1%".**

| Tier | Individu | Haplotipe | MAF < 1% di dalam sampel berarti |
| --- | --- | --- | --- |
| JPT | 104 | 208 | paling banyak 2 salinan alel, hampir semuanya singleton |
| EAS | 504 | 1.008 | 1-10 salinan |
| ALL | 2.504 | 5.008 | 1-50 salinan |

Pada JPT, frekuensi "< 1%" sangat kasar: varian yang kebetulan muncul sekali belum tentu langka pada populasi Jepang. Karena itu ada opsi memakai frekuensi dari populasi yang lebih besar, yaitu `EAS_AF` (A1) atau `AF` global (A2).

**2. Varian langka bergantung pada ancestry.** Varian yang langka secara global bisa umum di Asia Timur, dan sebaliknya. Memakai AF global untuk JPT bisa memasukkan varian yang sebenarnya umum pada orang Jepang. Memakai `EAS_AF` untuk ALL membuat hasilnya bias ke satu populasi.

**3. Setiap tier dipakai di paper yang berbeda.** JPT dan EAS dipakai di C1. ALL dipakai di J1, dibagi ke tiga rumah sakit simulasi (835/835/834) untuk kurva skala. Ketiganya diambil dari VCF yang sama, jadi lebih efisien diukur sekaligus.

**4. Hasil ukurnya menentukan parameter berikutnya.** Distribusi |x_i| (jumlah varian langka per orang: min, median, maks, jumlah vektor kosong) dipakai untuk:
- **Guard 1:** berapa orang yang vektornya kosong (|x_i| = 0) dan harus dibuang.
- **Guard 2 dan pilihan t:** t = 65537 aman bila |x_i| <= w_max = 500.
- **Bias ukuran:** perbedaan |x_i| antar-ancestry adalah alasan ROC dilaporkan per |x_i| dan per ancestry, dan merupakan argumen utama Jaccard dibanding Hamming.
- **Entropi per lokus** untuk analisis kebocoran di J1.

**Catatan penting.** JPT adalah bagian dari EAS, jadi keduanya tidak boleh disebut dua kohort independen yang saling mengonfirmasi. Ketiga tier adalah **uji sensitivitas**: apakah definisi "langka" dan kesimpulan kita stabil ketika ukuran sampel dan ancestry berubah.

**Hasil pengukuran WP1 (REAL, chr22 v5b, 15 Nov 2026).** Median |x_i| dengan panel L diambil acak dari pool kandidat (sumber: `experiments/results/wp1_maf_REAL_2026-11-15/vcf_{jpt,eas,all}_filter_measure.md`; tangkapan layar 05-07 di `experiments/figures/process_log_2026-11-15/`):

| Filter | JPT L=4096 / 8192 | EAS L=4096 / 8192 | ALL L=4096 / 8192 |
| --- | --- | --- | --- |
| A1 `EAS_AF` < 0,01 | 60,5 / 125 | 16 / 32 | 16 / 35 |
| A2 `AF` global < 0,01 | 85 / 166 | 24 / 47 | 6 / 12 |
| B in-sample < 1% | 47 / 97 | 16 / 31 | 6 / 13 |
| C in-sample <= 2% | 62,5 / 127 | 21 / 44 | 8 / 16 |

- Tidak ada vektor yang melewati w_max = 500 (maksimum 238), jadi syarat Guard 2 untuk t = 65537 terpenuhi di semua tier.
- Vektor kosong hanya muncul di ALL pada L = 4096 (1-26 orang). JPT dan EAS tidak punya vektor kosong.
- Pada EAS, A1 dan B memberi pool yang identik (198.241 varian), karena `EAS_AF` di VCF dihitung dari 504 orang yang sama. Pada ALL, A2 dan B identik dengan alasan yang sama. Jadi frekuensi "referensi" baru benar-benar eksternal untuk JPT; referensi yang sepenuhnya eksternal adalah jMorp (54KJPN) atau gnomAD.
- Pada ALL, filter A1 memberi rata-rata 26 dan maksimum 89, jauh di atas median 16: varian yang langka di Asia Timur bisa umum di populasi lain. A1 tidak cocok untuk ALL.
- |x_i| sangat bergantung pada cara memilih panel L. EAS lebih kecil dari JPT karena pool-nya sekitar empat kali lebih besar, sehingga aturan pemilihan panel adalah keputusan penting berikutnya.

Usulan (belum diputuskan): JPT dan EAS memakai A1 (`EAS_AF` < 0,01); ALL memakai A2 (`AF` < 0,01).

**Catatan penyaji.** Jika Sensei bertanya "Kenapa tidak JPT saja?", jawabannya: pada 104 orang, "langka" hanya berarti singleton, dan C1/J1 membutuhkan bukti bahwa definisi langka dan kesimpulannya tidak berubah ketika populasi diperluas.

## Babak 3a - Dari VCF ke vektor terenkripsi (slide 11-14)

### Slide 11 - Proses menyeluruh dalam satu gambar

**Yang tampil.** Diagram delapan langkah dalam tiga zona: di dalam rumah sakit (langkah 1-4), server cloud (langkah 5), dan komite rumah sakit (langkah 6-8), dengan tiga kotak ringkasan di bawah.

**Penjelasan lengkap.**

1. **Patient VCF.** Baris VCF pasien tetap di rumah sakit.
2. **Match to panel.** Tiap baris dicocokkan ke *panel bersama* (daftar L varian langka yang disepakati) lewat CHROM, POS, REF, ALT; hasilnya nomor slot.
3. **Bit vector.** GT diubah menjadi bit (0 atau 1) di slot itu, lalu jumlah bit satu |x| dihitung.
4. **Encrypt.** Vektor x dan |x| dienkripsi dengan kunci publik skema BFV/BGV. Hanya ciphertext yang keluar.
5. **Compute on ciphertext.** Server cloud menghitung irisan \<q,x> dan skor Z langsung di atas ciphertext (juga menerima Enc(q), Enc(|q|) dari rumah sakit penanya). Server tidak bisa membaca apa pun.
6. **Joint decryption.** Tiga rumah sakit (H1, H2, H3) masing-masing memegang satu bagian kunci (threshold 3-of-3). Mereka mendekripsi bersama menjadi *secret shares* dengan penambahan noise, sehingga skor asli tidak pernah muncul.
7. **MPC sign check.** Dalam protokol MPC (MP-SPDZ) hanya *tanda* Z yang diekstrak (Z >= 0?).
8. **Released.** Satu bit keputusan b = 1 (mirip) atau 0 (tidak mirip), dibatasi query budget B.

Konsep penting: ini arsitektur **hibrida FHE-ke-MPC**. FHE (enkripsi homomorfik) dipakai untuk menghitung di data terenkripsi di cloud; MPC dipakai untuk satu hal yang FHE kurang cocok, yaitu perbandingan/ekstraksi tanda secara aman.

**Catatan penyaji.** Slide ini adalah peta; jangan menjelaskan semuanya sekaligus. Katakan "langkah 1-4 di rumah sakit, 5 di cloud, 6-8 di komite" lalu tunjukkan bahwa slide berikutnya merincikan langkah 1-4 dahulu.

### Slide 12 - Dari VCF ke vektor pasien

**Yang tampil.** Empat langkah (Select variants, Match and read, Convert to bits, Count), contoh vektor 16 slot dengan |x| = 3, dan dua kartu: Ultra-sparse dan Result.

**Penjelasan lengkap.**

- **Select variants:** SNP biallelic dengan MAF < 1%, ditambah *planted ClinVar-style pathogenic signatures* pada tiga rumah sakit simulasi. ClinVar adalah basis data varian klinis publik; MGeND adalah basis data varian di Jepang. Karena 1000 Genomes tidak memuat penyakit langka nyata, varian patogenik disisipkan secara terkontrol untuk menguji pencarian.
- **Panjang vektor L** = 4.096 atau 8.192. Angka ini terkait skema BFV: satu ciphertext dengan derajat polinom N memuat N slot data sehingga satu operasi bekerja pada seluruh slot sekaligus (SIMD *batching*). L tidak sembarang; ia menyesuaikan kapasitas slot.
- **|x|** adalah jumlah bit satu pada vektor, dihitung sekali lokal. Contoh slide: tiga bit satu, sehingga |x| = 3.
- **Ultra-sparse:** sekitar 99% slot nol. Akibatnya, nilai kemiripan Hamming (1 - jarak/L) selalu mendekati 100% untuk siapa pun, sehingga angkanya sendiri tidak informatif. Namun alasan utama memakai Jaccard bukan angka 99% itu, melainkan **bias ukuran |x|** pada Hamming (lihat slide 16).

**Catatan penyaji.** Tekankan frasa "vektor inilah, bukan VCF, yang dienkripsi". Ini jembatan ke slide 13.

### Slide 13 - Contoh langkah demi langkah

**Yang tampil.** Tiga bagian: A (panel bersama: slot dan CHROM:POS, REF>ALT), B (baris VCF pasien dengan kolom Panel slot dan Bit), C (vektor x, lalu "Encrypt + send"), dan dua kartu: Locate dan Value.

**Penjelasan lengkap.**

- Posisi dan alel di panel adalah posisi **asli dari file chr22** (16050075 A>G, 16050115 G>A, 16050922 T>G, 16051075 G>A). **Genotipe pasien adalah contoh buatan** (hanya `0|1` pada slot 2) dan itu ditandai di judul tabel B.
- Pencocokan memakai empat field sekaligus (CHROM, POS, REF, ALT), bukan POS saja. Alasannya: satu posisi bisa punya beberapa alel berbeda, dan kita harus yakin perubahan yang sama dimaksudkan di semua rumah sakit.
- Setelah slot ditentukan, koordinat tidak diperlukan lagi. Maknanya tersimpan di *urutan panel* yang dibagikan sebelumnya. Ini menjawab kebingungan "wajib tetapi tidak dikirim": field itu *dipakai* secara lokal untuk mencari tempat, lalu *diganti* oleh nomor slot.
- Hanya GT yang membawa isi spesifik pasien, dan hanya sebagai bit terenkripsi.

**Catatan klinis yang tidak tertulis di slide.** Pada VCF multi-sampel hasil joint calling (seperti 1000 Genomes) setiap situs sudah diberi genotipe untuk semua orang, sehingga `0|0` berarti benar-benar referensi. Pada VCF klinis satu pasien, varian yang tidak muncul bisa berarti referensi *atau* tidak terbaca (cakupan rendah). Untuk implementasi nyata, perlu gVCF atau data cakupan agar bit 0 benar-benar bermakna.

**Catatan penyaji.** Jika Sensei bertanya "bagaimana jika varian pasien tidak ada di panel?", jawabannya: ia tidak terdeteksi (limitasi varian baru di luar panel).

### Slide 14 - Peran tiap field VCF

**Yang tampil.** Tabel dengan kolom VCF field, Role (LOCATE, VALUE, OPTIONAL, IGNORED), What happens to it (inside the hospital), dan What leaves.

**Penjelasan lengkap.**

- **LOCATE = CHROM + POS + REF + ALT.** Dicocokkan ke panel untuk mendapat nomor slot. Yang keluar: tidak ada teks koordinat; hanya posisi bit di dalam vektor.
- **VALUE = GT.** Diubah menjadi bit carrier. Keluar sebagai bit terenkripsi di dalam ciphertext.
- **OPTIONAL:** `INFO: AF/EAS_AF` dipakai pada waktu desain untuk memilih varian langka; `ID (rsID)` untuk anotasi (kosong di file ini); `QUAL/FILTER` untuk kontrol kualitas sebelum membangun vektor. Tidak ada yang dikirim.
- **IGNORED:** `DP`, `AA`, kunci INFO lain, informasi fase (`|` atau `/`), dan baris meta `##`. Tidak mengubah kemiripan.
- Kata "Nothing leaves" pada baris tanpa pengiriman berarti tidak ada kolom VCF yang dikirim sebagai teks; satu-satunya yang keluar rumah sakit adalah ciphertext.

**Catatan penyaji.** Slide ini adalah jawaban langsung atas pertanyaan "data mana yang penting, opsional, dan dikirim". Kalau waktu terbatas, cukup baca dua baris pertama dan kolom paling kanan.

## Babak 3b - Alasan, kemiripan, dan alur data (slide 15-18)

### Slide 15 - Mengapa tidak mengirim seluruh VCF

**Yang tampil.** Lima kartu alasan (Privacy, Rare variants identify, Common variants add no signal, Encrypted capacity is limited, Speed and cost) dan kotak prinsip "Share the minimum needed".

**Penjelasan lengkap.**

1. **Privasi.** Genom adalah pengenal unik seumur hidup dan membuka informasi tentang keluarga dan risiko penyakit. Studi klasik menunjukkan sekitar puluhan SNP sudah cukup untuk mengenali seseorang secara unik *(pengetahuan umum, verifikasi sebelum dikutip)*. Secara regulasi, data genom diperlakukan sebagai data pribadi sensitif (misalnya GDPR menyebut data genetik sebagai kategori khusus, dan undang-undang perlindungan data pribadi Jepang, APPI, memasukkan urutan genom yang cukup panjang ke dalam kode identifikasi individu) *(pengetahuan umum, verifikasi sebelum dikutip)*.
2. **Varian langka justru yang paling mengenali.** Varian langka hampir unik per orang atau keluarga. Selain itu varian yang berdekatan berkorelasi (*linkage disequilibrium*, LD): jika sebagian bit terungkap, penyerang dapat menyimpulkan bit tetangganya dari statistik populasi publik. Ini ancaman *rekonstruksi LD* yang menjadi alasan riset melarang membuka skor kontinu.
3. **Varian umum tidak informatif.** Hampir semua orang membawa varian umum sehingga tidak membedakan pasien dengan penyakit berbeda; menambahkannya hanya menambah ukuran data.
4. **Kapasitas ciphertext terbatas.** Satu ciphertext BFV memuat 4.096 atau 8.192 slot, sedangkan satu kromosom saja memiliki jutaan varian. Ukuran satu ciphertext sekitar ratusan kilobyte *(perkiraan; bergantung parameter)*, sehingga vektor harus pendek.
5. **Kecepatan dan biaya.** Lebih sedikit ciphertext berarti lalu lintas jaringan lebih kecil dan komputasi berdepth rendah.

**Catatan penyaji.** Satu kalimat penutup yang kuat: "Kami berbagi minimum yang dibutuhkan untuk menjawab satu pertanyaan: apakah pasien ini cukup mirip?"

### Slide 16 - Kemiripan Jaccard tanpa pembagian

**Yang tampil.** Rumus Jaccard, uji tanpa pembagian Z = (a+b)·\<q,x> - a·(|q|+|x|), tabel contoh Pasien A dan B (ambang a/b = 1/2), dan kartu "Consequence for what we send".

**Penjelasan lengkap.**

- **Jaccard** = irisan dibagi gabungan, dihitung hanya pada varian langka aktif (pasangan 1-1). Pasangan 0-0 diabaikan, jadi dua pasien tidak otomatis tampak mirip hanya karena sama-sama "tidak punya" hampir semua varian.
- **Mengapa bukan Hamming (atau jarak Euclidean) - versi yang sudah dikoreksi (12 Nov 2026):** argumen lama "inflasi 0-0" (*Zero-Inflation Trap*) **tidak tepat**. Untuk vektor biner, jarak Hamming = |q| + |x| - 2·⟨q,x⟩, sehingga pasangan 0-0 sama sekali tidak masuk ke jarak; kemiripan 1 - jarak/L hanya menggeser skala, dan urutan (ranking/ROC) Hamming sama persis dengan SMC. Cacat yang sebenarnya adalah **bias ukuran |x|**: jarak Hamming ikut membesar ketika pasien membawa banyak varian, walaupun banyak di antaranya sama dengan kueri.
  - Contoh: kueri q membawa 20 varian. Pasien A membawa 5 varian dan **tidak ada** yang sama dengan q: jarak = 20 + 5 - 0 = 25, Jaccard = 0. Pasien B membawa 60 varian dan **15** di antaranya sama dengan q: jarak = 20 + 60 - 30 = 50, Jaccard = 15/65 ≈ 0,23.
  - Hamming menilai A (tidak berbagi apa pun) lebih dekat daripada B (berbagi 15 varian). Jaccard menilai sebaliknya, sesuai intuisi klinis. Karena |x| berbeda antar-orang dan antar-ancestry (lihat hasil WP1), bias ini nyata pada data kita.
  - Jarak Euclidean pada vektor biner = akar dari Hamming, jadi bias ukurannya sama. Klaim keunggulan Jaccard di C1 tetap harus dibuktikan secara empiris (ROC Jaccard vs cosine vs Hamming per |x| dan per ancestry), bukan hanya dengan contoh ini.
- **Mengapa tanpa pembagian:** skema bilangan bulat BFV/BGV tidak dapat membagi; CKKS dapat mendekati pembagian tetapi hasilnya aproksimasi sehingga keputusan biner di dekat ambang bisa salah. Solusinya perkalian silang eksak.
- **Turunan (ambang a/b):**

```latex
\frac{I}{|q|+|x|-I} \ge \frac{a}{b} \;\Longleftrightarrow\; b\,I \ge a\,(|q|+|x|-I) \;\Longleftrightarrow\; (a+b)\,I - a\,(|q|+|x|) \ge 0, \quad I = \langle q, x\rangle
```

- Contoh slide: Pasien A: I=2, |q|=3, |x|=3, J = 2/4 = 0,5, Z = 3x2 - 1x6 = 0, jadi *match* (tepat di ambang). Pasien B: I=1, |q|=3, |x|=4, J = 1/6 = 0,17, Z = 3x1 - 1x7 = -4, jadi *no match*.
- **Kedalaman perkalian = 1:** satu perkalian ciphertext (q dikali x lalu dijumlahkan lewat rotasi) menghasilkan I; perkalian dengan konstanta (a+b) dan a adalah operasi plaintext-ciphertext yang murah. Itulah alasan |x| dan |q| harus dienkripsi juga: Z membutuhkannya.
- **Catatan notasi:** di slide ambang ditulis a/b agar tidak bentrok dengan q sebagai vektor query. Di dokumen proyek (guardrail) ambang itu ditulis p/q. Maknanya sama; ketahui itu jika membandingkan dengan `CLAUDE.md`.
- Makna ambang: a/b = 1/2 berarti paling sedikit separuh dari gabungan varian langka kedua pasien harus dimiliki bersama.

**Catatan penyaji.** Pertanyaan yang hampir pasti muncul: "Kenapa bukan cosine atau Dice?" Cosine butuh akar kuadrat (tidak ramah FHE). Dice (2I / (|q|+|x|)) secara teknis bisa diuji tanpa pembagian juga; Jaccard dipilih sebagai metrik utama proyek.

### Slide 17 - Apa yang bergerak ke mana

**Yang tampil.** Empat kotak alur (Hospitals H1-H3, Cloud server, Hospital committee, Querying hospital) dan tiga kartu: Never leaves a hospital, Never decrypted, Released.

**Penjelasan lengkap.**

- **Hospitals:** menyimpan VCF mentah; mengirim x dan |x| terenkripsi. Rumah sakit penanya mengirim Enc(q) dan Enc(|q|).
- **Cloud server:** hanya menghitung di ciphertext; tidak memegang kunci dekripsi, jadi tidak melihat teks asli.
- **Hospital committee:** kunci dekripsi dibagi tiga (threshold 3-of-3) sehingga tidak ada satu pihak pun yang bisa membuka sendirian. Dekripsi menghasilkan *shares* (potongan rahasia aditif), bukan angka utuh.
- **Noise flooding:** sebelum dekripsi ditambahkan noise acak yang jauh lebih besar dari noise alami skema (di proyek: sigma\_flood >= 2^40 x sigma\_RLWE) agar sisa noise tidak membocorkan informasi tentang kunci atau data. Itu syarat keamanan pada dekripsi parsial.
- **MP-SPDZ dan edaBits:** MPC mengubah shares aritmetika menjadi bit lalu mengekstrak tanda Z. *edaBits* adalah bit acak berbagi yang mempercepat konversi aritmetika ke biner.
- **Query budget B:** satu bit per query tampak tidak berbahaya, tetapi ribuan query adaptif dapat mengumpulkan informasi dan merekonstruksi vektor. B membatasi jumlah query (rencana proyek menyebut kisaran B di sekitar 20-50, dengan batas entropi berbasis Fano).
- Dua mode rilis di rencana: Mode A (cohort OR) dan Mode B (flag per pasien).

**Catatan yang perlu Anda ketahui.** Slide ini mengasumsikan model ancaman *semi-honest* (peserta mengikuti protokol tetapi ingin tahu). Ketahanan terhadap peserta jahat (malicious), misalnya lewat bukti nol-pengetahuan berbasis lattice, adalah bagian RQ3 tahun ke-3 dan sebaiknya disebut sebagai pekerjaan lanjutan, bukan sudah selesai.

### Slide 18 - Klasifikasi data

**Yang tampil.** Tabel Item, What it is, Status dengan delapan baris.

**Penjelasan lengkap.**

- **Raw VCF (CHROM, POS, REF, ALT, GT, ...):** *Local only*. Koordinat dipakai lokal menjadi nomor slot.
- **x\_i dan |x\_i|:** *Encrypted (BFV/BGV)*. Slot i = entri panel i.
- **q dan |q|:** *Encrypted*; vektor dan hitungan pasien query.
- **Panel (L varian, urutan slot):** *Agreed in advance, shared*. Tidak ada data pasien, tetapi daftar varian terlihat oleh semua pihak. Panel yang dibuat khusus per kasus dapat membocorkan minat klinis, sehingga sebaiknya satu panel umum yang stabil.
- **Ambang a/b dan parameter:** *Public*.
- **Secret key:** *Split among hospitals* (3-of-3).
- **\<q,x\_i> dan Z\_i:** *Never decrypted*; hanya ada sebagai ciphertext atau secret shares.
- **b\_i:** *Released (1 bit, within budget B)*.

**Catatan penyaji.** Slide ini sebaiknya ditutup dengan: "Dari kolom Status, yang benar-benar keluar rumah sakit hanya baris ciphertext, dan satu-satunya hasil yang dibuka adalah satu bit."

## Penutup, tanya jawab, dan glosarium (slide 19-20)

### Slide 19 - Aturan praktis dan tool

**Yang tampil.** Kartu Do dan Avoid, serta tabel tool: bcftools, PLINK, cyvcf2/pysam, VEP/GATK.

**Penjelasan lengkap.**

- **Do:** simpan file terkompresi (bgzip) bersama indeks `.tbi` (dibuat dengan `tabix -p vcf`); pakai tool yang membaca secara streaming; cocokkan ID sampel dengan panel; catat versi rilis (v5b).
- **Avoid:** membuka di Excel atau Word; mendekompres semuanya ke disk; mencampur build referensi (b37 vs b38).
- **bcftools** untuk memfilter, mengekstrak field, dan menggabungkan. Contoh yang relevan dengan riset (verifikasi sintaks pada instalasi Anda): `bcftools view -m2 -M2 -v snps -i 'INFO/AF<0.01' file.vcf.gz` untuk SNP biallelic langka, dan `bcftools query -f '%CHROM\t%POS\t%REF\t%ALT[\t%GT]\n'` untuk mengambil kolom yang dipakai. Opsi `-S samples.txt` membatasi ke 104 ID JPT.
- **PLINK** untuk frekuensi alel dan statistik populasi. **cyvcf2/pysam** untuk membaca VCF dari Python. **VEP dan GATK** ada di hulu (anotasi dan variant calling) dan tidak termasuk pipeline kita.

### Slide 20 - Ringkasan dan langkah berikutnya

**Yang tampil.** Empat poin bernomor dan kartu Next steps.

**Penjelasan lengkap.** Empat poin itu adalah *takeaway* yang sama dengan bagian gambaran besar dokumen ini. Next steps: bangun vektor langka JPT dari chr22; tentukan daftar varian (panel) yang dibagikan antar rumah sakit; benchmark inner product BFV terhadap MP-SPDZ (ini RQ1 tahun pertama).

**Catatan penyaji.** Tutup dengan keputusan yang Anda minta dari Sensei, misalnya persetujuan memakai panel tunggal dan kriteria frekuensi untuk memilih varian langka.

### Pertanyaan yang mungkin diajukan Sensei, dan jawabannya

- **Mengapa Jaccard dan bukan Hamming?** Bukan karena "inflasi 0-0" (pasangan 0-0 tidak masuk ke jarak Hamming), melainkan karena jarak Hamming = |q| + |x| - 2·⟨q,x⟩ bias terhadap ukuran |x|: pasien dengan sedikit varian yang tidak sama bisa tampak lebih dekat daripada pasien yang berbagi banyak varian. Jaccard menormalkan irisan dengan gabungan. Bukti empirisnya akan berupa ROC per |x| dan per ancestry (slide 12, 16).
- **Mengapa CHROM/POS "wajib" tetapi "tidak dikirim"?** Dipakai lokal untuk menentukan slot, lalu diganti nomor slot; yang dikirim hanya ciphertext (slide 13-14).
- **Apakah panel bersama membocorkan sesuatu?** Ia membuka *varian apa* yang dicari, bukan *siapa* yang membawanya. Pakai satu panel umum yang stabil, bukan panel per kasus (slide 18).
- **Apakah satu bit hasil masih bisa membocorkan?** Ya jika dikumpulkan banyak kali; karena itu ada query budget B (slide 17).
- **Apakah bit carrier cukup untuk penyakit resesif?** Tidak sepenuhnya; homozigot dan heterozigot digabung. Opsi dua bit per varian tersedia dengan L dua kali lipat (slide 8).
- **Bagaimana varian baru di luar panel?** Tidak terdeteksi; ini limitasi pendekatan fixed-position vector (slide 13).
- **Apakah angka 89,65% berlaku untuk seluruh genom?** Tidak. Itu dari 8.000 record pertama chr22 (slide 9).

### Batasan dan hal yang masih terbuka

- Frekuensi mana yang dipakai untuk memilih langka (AF global, EAS\_AF, atau AF JPT) belum dikunci.
- Genotipe pada contoh slide 13 adalah buatan; varian patogenik pada rumah sakit simulasi adalah *planted*, bukan data klinis nyata.
- Rilis yang dipakai adalah v5b (terverifikasi MD5); sebutan v5a di dokumen proyek lama belum seluruhnya dikoreksi.
- Model ancaman yang dipakai adalah semi-honest; ketahanan terhadap pihak jahat adalah RQ3.
- Notasi ambang: a/b di slide, p/q di dokumen proyek.
- Pernyataan bertanda *(pengetahuan umum, verifikasi sebelum dikutip)* belum diverifikasi dari sumber.

### Glosarium singkat

| Istilah | Arti sederhana |
| --- | --- |
| VCF | File teks berisi varian genetik dibandingkan genom referensi |
| SNP | Perbedaan satu huruf DNA |
| REF / ALT | Huruf referensi / huruf yang berubah |
| GT | Genotipe: dua salinan, misalnya 0\|1 |
| AC / AN / AF | Jumlah alel ALT / total alel diperiksa / frekuensi = AC dibagi AN |
| MAF | Frekuensi alel minor; langka berarti di bawah 1% |
| JPT | Japanese in Tokyo, 104 orang di 1000 Genomes |
| LD | Korelasi antar varian yang berdekatan |
| Panel | Daftar L varian yang disepakati; urutannya menentukan slot |
| Slot | Satu posisi data di dalam ciphertext |
| BFV/BGV | Skema enkripsi homomorfik bilangan bulat eksak |
| FHE | Enkripsi yang memungkinkan komputasi tanpa membuka data |
| MPC / MP-SPDZ | Komputasi bersama beberapa pihak tanpa membuka input; MP-SPDZ adalah kerangka kerjanya |
| Secret share | Potongan rahasia; satu potongan saja tidak membuka apa pun |
| Noise flooding | Penambahan noise besar agar dekripsi parsial tidak membocorkan informasi |
| Query budget B | Batas jumlah query untuk mencegah rekonstruksi |
