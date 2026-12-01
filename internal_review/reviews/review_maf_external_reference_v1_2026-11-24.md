# Review independen referensi eksternal MAF — 24 November 2026

## Ringkasan

**Hasil REAL berguna sebagai analisis sensitivitas awal, tetapi belum cukup untuk memutuskan G-a atau menyatakan kedua referensi bebas bias.** Angka yang ditanyakan umumnya cocok dengan JSON dan transkrip bila penyebut dan pool disebut dengan benar. Skrip memang menerapkan kecocokan literal POS/REF/ALT, PASS dan pelipatan frekuensi, tetapi tidak memeriksa CHROM/build secara programatis; efek pemilihan panel dan penyebab hilangnya lokus belum dipisahkan. Tidak ditemukan bukti bahwa 1000G yang tidak ditemukan adalah panggilan salah, atau bahwa semua hilangnya singleton membuktikan tidak ada overlap sampel.

Review ini membaca `experiments/scripts/maf_external_reference_check.py`, skrip impor `maf_validation_check.py`, JSON/Markdown/log REAL, README data, dan sumber primer gnomAD yang ditautkan di bawah. Tidak menjalankan ulang dua pemindaian VCF besar, tidak menghitung ulang checksum, dan tidak memverifikasi setiap baris tabel. Hasil angka berikut berasal dari `experiments/results/maf_external_reference_REAL_2026-11-24/` kecuali disebut lain. Sumber luar ini dipakai sebagai bukti review; bila akan menjadi sitasi manuskrip proyek, tambahkan ke daftar yang disetujui atau tandai [PERLU VERIFIKASI] sesuai aturan proyek.

## Verdict A–E

| Pertanyaan | Verdict | Bukti dan batas |
|---|---|---|
| A Kecocokan dan carrier | **Sebagian benar** | POS/REF/ALT literal, REF/ALT satu karakter, `FILTER == PASS`, AN positif dan `min(AF,1−AF)` dipakai pada E1/E2; carrier ALT jika AF<0,5 dan REF jika AF>0,5. Tetapi CHROM dan build tidak dicek; label "CHROM 22 lalu" dan klaim identitas biologi lebih luas tidak dibuktikan skrip. Kecocokan bergantung pada input satu kromosom, representasi dan metadata; lihat KRITIS 1. |
| B Angka | **Cocok dengan kualifikasi** | Pearson 0,9925 untuk 681.864 lokus terpakai, bukan semua SNP. Fraksi **tidak ditemukan** pada baris tabel terpilih 36,8–44,1%; 44,6%/45,3% pada JPT/EAS A1 mencakup juga non-PASS dan AN/AF tidak tersedia. Perubahan 9,6%, 4,6%, 1,9% memakai penyebut yang dapat dinilai; keseluruhan tabel juga 0,9–1,3%. Median E1/E2 lebih tinggi kira-kira 1,6–2,6× pada rentang repeat yang ditampilkan, bukan rasio universal. JPT E2 L8192 repeat 0 maksimum 422, terbesar dari lima repeat. |
| C Kesimpulan G-a | **Bersyarat, belum terbukti unggul** | A1/A2 sebagai baseline operasional dan E1/E2 sebagai sensitivitas adalah usulan masuk akal, bukan validasi klinis atau bukti tidak bias. Pearson tidak mengukur kesesuaian ambang langka dan data yang hilang tidak acak. Kompromi G-a dan analisis alternatif harus diputuskan sebelum panel dibuat. |
| D Ukuran, lisensi, overlap | **780 didukung; 71 hanya proksi lokal; CC0 perlu verifikasi; overlap belum ditetapkan** | Median AN 1.558/2=779 pada lokus cocok PASS, konsisten dengan [rilis gnomAD v2.1](https://gnomad.broadinstitute.org/news/2018-10-gnomad-v2-1/) yang melaporkan 780 genom EAS. Median AN jpn 142/2=71 adalah jumlah efektif per lokus pada lokus PASS cocok, bukan total kohort: rilis v2.1 menyebut 76 eksom jpn. Exact metadata v2.1.1 [PERLU VERIFIKASI]. [Syarat gnomAD resmi](https://raw.githubusercontent.com/broadinstitute/gnomad-browser/main/browser/about/policies/terms.md) yang dapat dibaca menyatakan data terbuka dan larangan reidentifikasi, tetapi pada versi yang diperiksa tidak menyatakan CC0: klaim lisensi spesifik **[PERLU VERIFIKASI]**, termasuk versi syarat untuk berkas. Apakah sampel 1000G masuk v2.1.1 genomes/exomes dan mana orangnya **[PERLU VERIFIKASI]**; dokumentasi [v3.1](https://gnomad.broadinstitute.org/news/2020-10-gnomad-v3-1-new-content-methods-annotations-and-data-availability/) menyatakan ada subset 1000G pada v3.1, tidak membuktikan komposisi v2.1.1. |
| E Lokus tidak ditemukan | **Jangan putuskan dengan biner naif** | Rekomendasi sementara: pertahankan di baseline A1/A2 dengan label `external_unknown`; jangan imputasi AF=0 atau menyebutnya langka tervalidasi/false positive. Jalankan sensitivitas PASS+AN>0 E1/E2 dan, bila mungkin, analisis common-locus berpasangan serta pemeriksaan callability. Pisahkan tidak cocok, non-PASS, AN=0/missing, dan PASS terukur. Final ditentukan oleh pemilik riset setelah trade-off dan aturan panel didokumentasikan. |

## Temuan

### KRITIS 1 — Klaim pencocokan CHROM tidak dilakukan oleh kode

**Lokasi:** `maf_external_reference_check.py` baris 55–93, 130; hasil Markdown pendahuluan dan §7. **Bukti:** kunci dibentuk dari POS:REF:ALT; `p[0]` CHROM tidak diperiksa, assembly/build tidak diuji dan input 1000G juga tidak menyimpan CHROM dalam kunci. Nama chr22 dan header yang dilaporkan README mendukung asumsi input, tetapi tidak memverifikasi setiap record kedua berkas. Kunci duplikat 1000G ditimpa oleh dictionary, sedangkan duplikat gnomAD pertama menang sebelum PASS: dengan input lain bisa menyesatkan hitungan atau memilih non-PASS. Nilai JSON `duplicate_matches_ignored=0` hanya untuk duplikat gnomAD yang berhasil dicocokkan; review sebelumnya mencatat 0 duplikat 1000G pada input yang sama. Satu-karakter tidak menjamin alfabet A/C/G/T, dan record ALT multialelik yang tidak sudah dipecah tidak akan dicocokkan. **Saran:** validasi CHROM dan assembly kedua input, kunci `(CHROM,POS,REF,ALT)` dengan cek duplikat eksplisit, alfabet dan metadata split; laporkan filter sebelum/sesudah split. Untuk SNP GRCh37 dengan alel identik pada orientasi sama, kecocokan eksak adalah aturan konservatif yang masuk akal; sebut hasil sebagai *exact-match*, bukan klaim semua varian biologis yang sama telah ditemukan.

### PENTING 1 — Tidak ditemukan bukan berarti tidak ada atau salah

**Lokasi:** hasil §1, §3, §5 dan §7; `parse_gnomad`, `g_eas_ok`/`g_glob_ok`. **Bukti:** VCF situs berisi varian yang dilaporkan, bukan matriks genotipe atau bukti cakupan pada tiap situs. Tidak ada exact match dapat timbul karena tidak teramati, kurang cakupan/callability, QC, representasi, build, atau kesalahan di salah satu sumber. Hasil §1 menyajikan dua kemungkinan seolah lengkap dan menyebut hilangnya singleton sebagai petunjuk kuat bahwa sampel 1000G tidak termasuk; joint-calling ulang, QC, overlap parsial dan perbedaan teknologi juga dapat mengubah panggilan. Bahkan jika orang yang sama termasuk, tidak semua varian lama wajib muncul pada callset lain. **Saran:** hapus inferensi kuat tersebut, jangan tetapkan AF=0, klasifikasikan status dan cek coverage/AN, referensi build dan metadata sampel bila tersedia.

### PENTING 2 — Pearson tinggi bukan bukti tidak bias pada ambang 1%

**Lokasi:** hasil §2 dan kesimpulan §5.1; `corr`, `rare_eas` baris 186–190. **Bukti:** 0,9925 dihitung dari ALT AF pada lokus PASS yang ada, dengan rentang frekuensi luas dan seleksi pada keberadaan; dapat tinggi meskipun ada kesalahan sistematis atau perbedaan pada 1%. Bahkan subset "langka" menggunakan AF ALT yang bisa mendekati 1 bila REF minor, sehingga 0,9972 tidak otomatis mengukur kesepakatan nilai MAF kecil. JPT A1 2.747/28.613 menjadi tidak langka (9,6%); ini tidak diatribusikan secara kausal ke sampling saja. **Saran:** laporkan distribusi selisih MAF bertanda, scatter/kalibrasi sekitar 1%, tabel kedua arah perubahan pada lokus sama dan ketidakpastian/bin AN; pertahankan data hilang sebagai kategori tersendiri. Korelasi adalah konsistensi deskriptif terbatas, bukan validasi tiadanya bias.

### PENTING 3 — Perubahan bobot bukan efek kausal tunggal referensi

**Lokasi:** hasil §4–5; kode baris 200–246 dan transkrip 03. **Bukti:** E1/E2 dan A1/A2 adalah pool berbeda, dengan seed key berbeda dan panel acak berbeda; sebagian lokus baru, sebagian terbuang, dan orientasi carrier bisa berbeda. Data menunjukkan perbedaan bobot pada panel-panel yang dibentuk, tetapi tidak mengisolasi penyebabnya atau membuktikan irisan latar dan ROC berubah. MAF EAS vs global, perubahan ukuran pool, perbedaan sampling dan pilihan PASS juga bercampur. Maks 422 tidak membuktikan kueri, panel lain atau data setelah spike-in di bawah 500. **Saran:** bandingkan pada lokus yang sama dan orientasi tetap, lalu ablasikan status hilang/PASS, definisi AF dan sampling; laporkan variasi repeat. Terapkan Guard 1 dan batas Guard 2 pada bobot kueri serta rekam aktual setelah spike-in dan setiap a/b.

### PENTING 4 — Perbedaan denominator dan status perlu ditulis konsisten

**Lokasi:** hasil tabel §1 dan §3 serta kesimpulan §5. **Bukti:** JPT A1 21.421/51.673=41,5% **tidak cocok sama sekali**, sedangkan 23.060/51.673=44,6% **tidak usable**, termasuk 1.638 non-PASS dan satu PASS tanpa AF/AN usable. EAS A1 tidak ditemukan 84.244/198.241=42,5%, tidak usable 89.872/198.241=45,3%; ALL A2 39,4% vs 41,7%. 2.747/28.613=9,6% memakai hanya usable, bukan seluruh pool; pembilang hanya arah rare→not rare, bukan keseluruhan perubahan. **Saran:** tampilkan pembilang, penyebut dan kategori terpisah; untuk A1/A2 bandingkan kedua arah pada semua lokus dengan frekuensi usable, dan jangan menamai seluruh 42–45% sebagai lokus "tidak ditemukan".

### PENTING 5 — Independensi, asal eksternal, dan lisensi belum dapat dipastikan

**Lokasi:** hasil §0, §1, §5; README data §Terms. **Bukti:** ukuran 780 genom EAS didukung rilis primer v2.1, dan median AN 142 menunjukkan sekitar 71 sampel efektif pada lokus terpilih; rilis yang sama melaporkan 76 eksom jpn, bukan total 71. Metadata komposisi v2.1.1 dan overlap orang 1000G tidak disediakan oleh analisis. README menyebut lisensi CC0, tetapi halaman source syarat resmi yang saat review dapat diakses tidak memuat kalimat CC0; data terbuka dan larangan reidentifikasi dinyatakan. Klaim ToMMo "benar-benar independen" juga belum didukung audit overlap. **Saran:** beri [PERLU VERIFIKASI] pada CC0 dan overlap v2.1.1 maupun independensi ToMMo; sebut gnomAD *referensi berbeda, independensi sampel belum diketahui*, dan bedakan total kohort dari AN/2 per lokus. Jangan menyimpulkan kewajiban lisensi dari sumber sekunder.

### MINOR — Presisi pelaporan dan validasi implementasi

**Lokasi:** hasil §0, §3–4; kode `parse_gnomad`, `minor`, `mv.pass1`. **Bukti:** 43.559/1.055.454 adalah SNP exact-match pada exomes pada semua FILTER, bukan cakupan genom yang dapat dipanggil. `min(AF,1−AF)` benar pada AF valid 0–1 untuk SNP bialelik; tidak ada validasi rentang AF, konsistensi AC/AN, dan asumsi FORMAT/GT diwariskan dari `maf_validation_check.py` sebagaimana review PR2c. Untuk referensi berbeda, alel carrier dapat berbalik; banding himpunan lokus saja tidak menguji kesamaan vektor. **Saran:** validasi header, nilai, GT, encoding dan orientasi pada kasus sintetis REF-minor, AF=0,5, missing, non-PASS, duplikat dan kromosom salah; labeli perbandingan himpunan dan carrier secara terpisah. Tambahkan provenance versi berkas, checksum yang diverifikasi ulang, dan batas exome "match", bukan cakupan.

## Bukti angka yang diperiksa

| Pemeriksaan | JSON/log | Interpretasi |
|---|---|---|
| Korelasi EAS | 681.864, Pearson 0,9925, Spearman 0,8873 | ALT AF, lokus exact-match PASS dengan AF dan AN EAS usable. |
| Status JPT A1 | 28.613 usable; 25.866 tetap; 2.747 tidak langka; 23.060 tidak usable | 9,6% = 2.747/28.613; tidak usable bukan semua tidak ditemukan. |
| Status EAS A1 | 108.369 usable; 5.025 tidak langka; 89.872 tidak usable | 4,6% = 5.025/108.369. |
| Status ALL A2 | 513.779 usable; 9.909 tidak langka; 366.945 tidak usable | 1,9% = 9.909/513.779. |
| JPT E2, L8192 | Median repeat 0 314, maksimum 422; lima median 311,5–326 dan maksimum tertinggi 422 | Dibanding WP1 A2 median repeat 0 166 dan maksimum 238; panel tidak berpasangan. |
| Waktu dan AN | Log 6:29, JSON median AN_eas 1.558, AN_eas_jpn 142 | Ukuran efektif bergantung lokus; bukan audit independen data mentah. |

## Saran keputusan dan perbaikan wajib

1. Pertahankan A1/A2 sebagai **usulan** baseline sambil melaporkan E1/E2; jangan menyimpulkan definisi optimal atau independen sampai desain dan pembanding memadai.
2. Pertahankan lokus 1000G tanpa exact match dalam baseline dengan status tidak diketahui, bukan dianggap AF=0 atau terbukti salah; pada sensitivitas batasi ke lokus PASS dengan AN/AF usable dan laporkan perubahan komposisi. Non-PASS dan AN missing jangan disamakan dengan tidak ditemukan.
3. Tetapkan aturan panel tanpa label, pencocokan alel, ukuran L dan pemilihan sebelum split; tambahkan analisis pada panel lokus bersama dan orientasi sama untuk mengisolasi sebab perubahan. Bandingkan hasil retrieval setelah eksperimen dilakukan.
4. Koreksi klaim CHROM/build dan tambahkan validasi format, AF, representasi serta tes kasus tepi; jangan memperluas temuan exact-match menjadi pernyataan universal tentang ketiadaan varian.
5. Koreksi klaim tidak bias, penyebab singleton, CC0 dan independensi; sebut sumber primer ukuran rilis, batas AN/2 dan semua denominator. Bila data/metadata belum diperiksa, tandai [PERLU VERIFIKASI].
