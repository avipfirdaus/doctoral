# Addendum v1 untuk `maf_external_reference_v2_REAL.md` (25 Nov 2026)

**Label: REAL.** Addendum ini menindaklanjuti review independen REV8
(`internal_review/reviews/review_MAF2_external_reference_v2_v1_2026-11-25.md`: 0 KRITIS, 4 PENTING, 6 MINOR; angka REAL dikonfirmasi).
`maf_external_reference_v2_REAL.md`, JSON-nya, log proses, dan skrip **tidak diubah**. Bila `.md` asli dan addendum ini berbeda, **rumusan addendum yang berlaku**.

**Sumber angka baru:** semua dihitung ulang dari `maf_external_reference_v2_REAL.json` (MD5 `4b74bc06756fc9986f7b2a15b12f9938`) tanpa memindai ulang VCF.
Kunci JSON yang dipakai disebut di tiap tabel. Angka `nonstandard_calls` dan validasi INFO/AF berasal dari
`experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL.json` (`stats`, `check1_info_vs_recomputed`).
Angka yang dihitung dari pecahan berpembulatan 4 desimal ditandai "≈".

## 0. Peta tindak lanjut

| Temuan REV8 | Tindak lanjut | Bagian |
|---|---|---|
| P1: klaim "gnomAD sistematis lebih rendah dekat 1%" terlalu umum | Rumusan diganti; JPT/global ditambahkan; penyebut dibandingkan setara | §1 |
| P2: asumsi uji z belum lengkap | Empat asumsi tambahan + larangan membaca z sebagai p-value | §2 |
| P3: batas parser warisan; AF/FILTER 1000G tidak divalidasi | Batas teks dicatat; perbaikan kode masuk daftar wajib | §3, §6 |
| P4: label `REAL` di-hardcode | Hanya daftar wajib (kode tidak diubah) | §6 |
| M1: kalibrasi melewatkan lokus MAF 1000G = 0 | Interpretasi dibatasi; perbaikan kode di daftar wajib | §4.1, §6 |
| M2: rumus `found_any` bila ada duplikat 1000G | Dampak pada REAL dicatat; perbaikan kode di daftar wajib | §4.2, §6 |
| M3: efek `combine()` | Kalimat penjelas | §4.3 |
| M4: rasio pass_only dan rentang L' hanya untuk 6 kombinasi | Dikualifikasi; semua 12 kombinasi dilaporkan | §4.4 |
| M5: README data (CC0), situs split multiallelic, ringkasan, `range(4)`, `#CHROM` hilang, pembulatan | Teks dicatat; poin kode masuk daftar wajib | §4.5, §6 |
| Bin AN rendah (bukti P2; REV8 menyebut "6 MINOR" tetapi hanya menulis M1–M5, dengan M5 bersub-butir a–f) | Tabel rerata/median per bin AN | §2, §4.6 |

## 1. Referensi global dekat 1% (P1). Menggantikan `.md` §3c butir "Referensi global", §5 butir 3, dan baris "Dekat 1%" di §6

**Rumusan lama yang ditarik:** "gnomAD **sistematis lebih rendah** dekat 1%" dan "pergeseran sistematis ke bawah" untuk referensi global.

**Angka jendela MAF 1000G ∈ [0,005; 0,02], semua pasangan tier/referensi**
(JSON `paired_genomes_usable.<tier>.<ref>.window.signed_MAF_diff_gnomAD_minus_1000G` dan `.rough_z_ALTAF`):

| Tier / ref | n | Median | Rerata | q05 | q95 | Negatif | Positif | z < −1,96 | z > +1,96 |
|---|---|---|---|---|---|---|---|---|---|
| JPT / EAS | 17.834 | −0,00105 | +0,00051 | −0,0096 | +0,0115 | 58,0% | 42,0% | 14,6% | 6,6% |
| EAS / EAS | 25.487 | −0,00118 | +0,00031 | −0,0091 | +0,0116 | 58,9% | 41,1% | 15,0% | 6,5% |
| ALL / global | 80.733 | −0,00117 | **−0,00019** | −0,0085 | **+0,0117** | 67,0% | 33,0% | 29,8% | 13,8% |
| EAS / global | 16.556 | −0,00434 | −0,00233 | −0,0126 | +0,0123 | 74,8% | 25,2% | 62,9% | 16,1% |
| **JPT / global** (baru) | 10.309 | **−0,00564** | **−0,00454** | −0,0131 | +0,0051 | **87,5%** | 12,5% | 78,9% | 7,3% |

**Bin di sekitar ambang** (JSON `…calibration_by_1000G_MAF_bin`, baris `[0.005, 0.01)` dan `[0.01, 0.02]`):

| Tier / ref | Bin MAF 1000G | n | Rerata 1000G | Rerata gnomAD | Rerata selisih | Tetap/menjadi langka di gnomAD |
|---|---|---|---|---|---|---|
| ALL / global | [0,005; 0,01) | 44.758 | 0,00723 | 0,00720 | **−0,00003** | 83,9% tetap (≈ 7.188 lokus = 16,1% menjadi tidak langka) |
| ALL / global | [0,01; 0,02] | 35.975 | 0,01427 | 0,01387 | −0,00039 | 30,6% menjadi langka (≈ 10.990 lokus) |
| EAS / global | [0,01; 0,02] | 8.489 | 0,01458 | 0,01177 | −0,00281 | 57,4% menjadi langka |
| JPT / global | [0,005; 0,01) | 4.966 | 0,00721 | 0,00424 | −0,00297 | 94,5% tetap |
| JPT / global | [0,01; 0,02] | 5.343 | 0,01464 | 0,00863 | −0,00601 | **74,7% menjadi langka** |
| EAS / EAS | [0,01; 0,02] | 12.014 | 0,01467 | 0,01498 | +0,00031 | 31,5% menjadi langka |

**Rumusan pengganti:**

1. **ALL / global (dasar usulan A2 untuk ALL).** Dekat 1%, mayoritas lokus usable bergeser turun: 67,0% negatif, median −0,00117, selisih bersih +3.664 lokus ke kelas langka.
   - Rerata selisih hampir nol: −0,00019 di jendela dan −0,00003 di bin [0,005; 0,01).
   - Ekor kanan lebih panjang daripada ekor kiri (q95 = +0,0117 > |q05| = 0,0085). Sepertiga lokus (33,0%) justru lebih tinggi di gnomAD.
   - Jadi pergeserannya **heterogen**, bukan penurunan seragam. Pada data ini, "gnomAD lebih rendah" hanya benar untuk median dan mayoritas lokus, tidak untuk rerata.
2. **Median negatif sebagian besar adalah regresi ke rerata.** Jendela dan bin dipilih berdasarkan MAF 1000G. Spektrum frekuensi alel sangat miring ke frekuensi rendah.
   - Lokus yang kebetulan berestimasi tinggi di 1000G cenderung lebih rendah di sampel lain.
   - Median EAS/EAS (−0,00118), yang di `.md` §3c dibaca "hampir sama", praktis identik dengan median ALL/global (−0,00117).
   - Karena itu median ALL/global sendiri bukan bukti perbedaan referensi. Untuk memisahkannya diperlukan pengondisian simetris (bin berdasarkan MAF gnomAD juga) — **belum dihitung** (butuh scan ulang).
3. **Pergeseran turun yang kuat muncul bila lokus dibatasi ke polimorfisme EAS/JPT lalu dinilai dengan AF global:**
   - EAS/global: 74,8% negatif, rerata −0,00233.
   - JPT/global: 87,5% negatif, rerata −0,00454, dan 74,7% lokus bin [0,01; 0,02] menjadi langka.
   - Ini konsisten dengan efek pengondisian subpopulasi. Varian yang polimorfik di EAS/JPT cenderung lebih sering di leluhur EAS. Porsi EAS di gnomAD v2.1.1 genomes kira-kira 780 dari ±15.700 orang (±5%; dari median AN 31.374 dan AN_eas 1.558 di `experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL.md` §0; median AN/2, bukan total kohort), sedangkan di 1000G ALL 504 dari 2.504 (±20%). Hipotesis ini **belum diuji** [PERLU VERIFIKASI komposisi gnomAD].
   - Implikasinya untuk naskah: AF "global" bergantung pada komposisi referensi. Ini relevan bila tier JPT/EAS dinilai dengan A2, bukan untuk usulan G-a JPT/EAS → A1.
4. **Perbandingan 8,16% vs 1,93% di `.md` §2/§3c tidak setara.** Kedua persentase memakai penyebut berbeda: 166.270 lokus tidak langka vs 513.779 lokus langka.
   - Penyebut lokus langka didominasi 338.169 lokus di bin (0; 0,001], jauh dari ambang (JSON `paired_genomes_usable.ALL.glob.calibration_by_1000G_MAF_bin`).
   - Dalam jumlah lokus, rasionya 13.573 / 9.909 = **1,37×**, bukan 4,2×.
   - Di dua bin tepat sekitar ambang: 30,6% lokus [0,01; 0,02] menjadi langka vs 16,1% lokus [0,005; 0,01) menjadi tidak langka.
5. **Untuk G-a (menggantikan `.md` §5 butir 3):** Mengganti AF global 1000G dengan AF global gnomAD menambah lokus langka bersih (+3.664 pada ALL usable), tetapi perubahannya dua arah dan heterogen. Naskah sebaiknya melaporkan kedua arah dan jumlah lokusnya, bukan menulis "gnomAD lebih rendah".

## 2. Batas uji z kasar (P2). Menambah `.md` §3 (kalimat sebelum tabel 3a), §3c dan §7

`rough_z_ALTAF` adalah uji dua proporsi tergabung pada ALT AF, dengan SE = √(p̄(1−p̄)(1/AN_1000G + 1/AN_gnomAD)).
Selain aproksimasi normal pada hitungan alel kecil (sudah disebut di `.md`), uji ini melanggar empat asumsi:

1. **Independensi sampel.** Overlap individu 1000G–gnomAD v2.1.1 belum diketahui [PERLU VERIFIKASI]. Bila ada overlap, kedua estimasi berkorelasi dan SE salah.
2. **HWE / efek Wahlund.** Varians binomial p(1−p)/AN mengandaikan alel independen dalam satu populasi kawin acak. ALL (26 populasi) dan juga EAS (5 populasi) terstratifikasi.
   Varians sebenarnya antar-sampel bisa lebih besar karena perbedaan proporsi subpopulasi, sehingga |z| > 1,96 menggelembung. Ini paling berat pada ALL/global.
3. **Independensi antar-lokus.** Lokus dalam LD berkorelasi. Fraksi |z| > 1,96 bukan hitungan kejadian independen, sehingga tidak bisa dibaca sebagai "x% lokus berbeda secara bermakna".
4. **Tanda z.** z dihitung pada ALT AF, sedangkan selisih utama memakai MAF terlipat. Pada lokus REF-minor (ALT AF > 0,5) tandanya berlawanan.
   - Akibatnya `mean`, `frac_z_gt_1.96` dan `frac_z_lt_-1.96` di JSON tidak berorientasi sama dengan kolom "negatif" di tabel selisih MAF.
   - Contoh: rerata selisih ALT AF pada jendela ALL/global −0,00034 vs rerata selisih MAF terlipat −0,00019 (JSON `…window.signed_ALTAF_diff_gnomAD_minus_1000G`).
   - Jumlah lokus REF-minor di jendela tidak tersimpan di JSON. Jumlah lokus yang alel minornya berbeda antara kedua sumber kecil (6–19 per jendela; `minor_allele_orientation_differs`).

**Kesimpulan:** |z| > 1,96 **tidak boleh** dibaca sebagai p-value yang sah, sebagai tingkat galat tipe-I 5%, atau sebagai bukti bias.
Kalimat `.md` §3c "jauh di atas 5% yang diharapkan bila hanya ada variasi sampling binomial" dibaca: "di atas 5%, tetapi patokan 5% itu sendiri tidak berlaku karena asumsi 1–4 dilanggar".

**Lokus ber-AN rendah (bukti P2).** Pada bin AN gnomAD terendah, **rerata** selisih positif besar walaupun median kecil
(JSON `…window_by_gnomAD_AN_bin`):

| Tier / ref | Bin AN | n | Median | Rerata |
|---|---|---|---|---|
| EAS / EAS | AN_eas < 1.000 | 317 | +0,0070 | **+0,0453** |
| JPT / EAS | AN_eas < 1.000 | 247 | +0,0067 | +0,0488 |
| ALL / global | AN < 20.000 | 910 | +0,0038 | +0,0212 |

Ini menandakan estimasi gnomAD yang tidak stabil atau bias naik di situs ber-callability rendah, dengan penyebab tidak diisolasi.
Lokus seperti ini sebaiknya ditandai atau dikecualikan dari analisis sensitivitas (usulan; belum diterapkan).

## 3. Batas parser yang diwarisi dan validasi sisi 1000G (P3). Menambah `.md` §0 dan §7

- `pass1_v2` memakai `mv.dosage()` dari `maf_validation_check.py` (Q10: parser itu tidak dibuat v2).
  Jalur cepatnya hanya memeriksa karakter alel ke-1 dan ke-3 dari tiap blok GT 4-byte. Pemisah yang rusak (misalnya `0X1`) lolos diam-diam sebagai genotipe valid.
  - Pada data REAL, `maf_validation_check` mencatat `nonstandard_calls = 0` dan `nonstandard_sites = 0`.
  - Hitungan itu tidak menangkap pemisah rusak di jalur cepat, jadi angka 0 **bukan** bukti bahwa semua pemisah valid.
  - `pass1_v2` sendiri tidak melaporkan `nonstandard_calls` ke JSON v2.
- **AF 1000G tidak divalidasi ke [0, 1] oleh skrip v2.** Bukti tidak langsung pada data REAL:
  - INFO/AF dan INFO/EAS_AF ada di 1.055.454/1.055.454 SNP biallelic.
  - Selisih maksimum terhadap frekuensi hitung ulang adalah 5,0 × 10⁻⁷ (AF) dan 4,9 × 10⁻⁵ (EAS_AF), tanpa pelanggaran toleransi pembulatan (`maf_validation_REAL.json`, check1).
  - Jadi semua nilai berada di [0, 1] pada input ini. Untuk input lain, nilai di luar rentang bisa lolos sebagai "langka" (REV8, uji sintetis Case 8).
- **FILTER 1000G tidak dicek** oleh skrip v2 maupun WP1. REV8 melaporkan FILTER = PASS pada 100% record; laporan itu tidak saya verifikasi ulang [diambil dari REV8].
- **Alel non-ACGT di 1000G dihitung tetapi tidak dibuang** (asimetris dengan sisi gnomAD, yang membuangnya). Pada data REAL hitungannya 0 (`stats_1000G.biallelic_snps_non_ACGT`).
- **Duplikat di file gnomAD hanya dideteksi pada POS yang berurutan.** File yang tidak terurut tidak menyebabkan gagal keras. Pada data REAL, `unsorted_pos_steps = 0` di kedua file, jadi hitungan duplikat 0 berlaku.
- **Situs split multiallelic di 1000G.** Satu situs di 1000G v5b (`22:43236421` G>A dan G>T, dari review WP2 K3) muncul sebagai dua kunci (CHROM, POS, REF, ALT) berbeda.
  Karena itu tidak terhitung sebagai duplikat (`duplicates_1000G = 0` tetap benar). Situs ini lolos filter biallelic per record walaupun lokusnya multialelik. Dampaknya satu situs.
- Kesimpulan: pada input REAL chr22 v5b, celah di atas tidak mengubah angka v2. Celah ini membatasi pemakaian ulang skrip (§6).

## 4. Butir MINOR lain

### 4.1 Kalibrasi tanpa lokus MAF 1000G = 0 (M1)
Bin kalibrasi mulai dari MAF > 0. Untuk ALL/EAS (referensi EAS, tier ALL), 468.802 dari 680.003 lokus usable punya MAF EAS 1000G = 0 (polimorfik hanya di luar EAS).
Lokus itu tidak masuk bin mana pun; jumlah ketujuh bin = 211.201. Pada lima pasangan tier/referensi lain, jumlah bin = `all_usable`.
Jadi tabel kalibrasi ALL/EAS hanya mewakili lokus dengan MAF EAS 1000G > 0. Tabel 3b di `.md` (EAS/EAS) tidak terdampak.

### 4.2 `found_any` pada replikasi vs v1 (M2)
Rumus `found_any = n − not_found` salah bila ada lokus `ambiguous_duplicate_1000G` (lokus itu ikut terhitung "ditemukan").
Pada data REAL, duplikat 1000G = 0, jadi replikasi 12/12 tetap sah. Cek replikasi hanya membandingkan satu referensi per filter (EAS untuk A1/B/C, global untuk A2).
REV8 memverifikasi kedua referensi secara independen.

### 4.3 Efek aturan gabungan genomes+exomes (M3). Menambah `.md` §1
"Tambahan dari exomes saja" tidak hanya berasal dari lokus `not_found` di genomes. Lokus `found_nonPASS` atau `found_AN0_or_missing_AF` di genomes yang `PASS` di exomes juga dipromosikan ke `usable_PASS`.
Contoh: pada ALL A1, `found_AN0_or_missing_AF` turun 32 → 31 dari genomes ke gabungan.
Hitungan bersih per kategori (gabungan − genomes, JSON `status_per_tier_pool`):

| Pool | usable | nonPASS | AN0/missing | not_found |
|---|---|---|---|---|
| JPT A1 | +909 | +3 | 0 | −912 |
| EAS A1 | +3.806 | +13 | 0 | −3.819 |
| ALL A2 | +16.125 | +257 | 0 | −16.382 |
| ALL A1 | +16.145 | +233 | −1 | −16.377 |

Ini hitungan bersih. Pemecahan per lokus (berapa nonPASS genomes yang menjadi usable) tidak tersimpan di JSON.

### 4.4 Rasio pass_only dan rentang L' (M4). Menggantikan angka di `.md` §4 dan §6
Rasio "±1,1–1,3×" dan "L' = 2.181–4.851" di `.md` hanya berlaku untuk **6 kombinasi tabel** (JPT A1, EAS A1, ALL A2 × 2 L).
Rasio median pass_only/baseline per repeat (indeks repeat sama, panel berbeda; JSON `panel_rows`) untuk semua 12 kombinasi:

| Pool | L = 4096 | L = 8192 |
|---|---|---|
| JPT A1 | 1,06–1,13 | 1,09–1,10 |
| JPT A2 | 1,19–1,26 | 1,16–1,23 |
| EAS A1 | 1,19–1,33 | 1,22–1,25 |
| EAS A2 | 1,42–1,58 | 1,41–1,48 |
| ALL A1 | 1,25–1,75 | 1,35–1,68 |
| ALL A2 | 1,14–1,33 | 1,33 |

Pada 6 kombinasi tabel, rasionya 1,06–1,33. Pada semua 12 kombinasi, rasionya 1,06–1,75. Rentang L' panel drop di semua 12 kombinasi adalah 2.166–5.134 (pada 6 kombinasi tabel: 2.181–4.851).
Kesimpulan `.md` §6 tentang hipotesis singleton dibaca dengan kualifikasi ini.
- Untuk JPT A1 dan EAS A1, kenaikan pass_only jauh di bawah kenaikan E1 v1.
- Untuk EAS A2 dan ALL A1, kenaikannya sampai ±1,6–1,75×, mendekati batas bawah rentang v1 (1,6–2,6×).
- Klaim "bagian terbesar kenaikan v1 terjadi bersamaan dengan pergantian definisi frekuensi" hanya didukung untuk pool yang dibandingkan langsung dengan E1/E2 v1 (A1 ↔ E1 dan A2 ↔ E2, per tier). Pembandingnya tetap tidak berpasangan dan tidak kausal.

### 4.5 Dokumentasi (M5)
- `.md` baris "Input" merujuk `data/raw/gnomad_v2.1.1_2026-11-24/README.md`. README itu menulis CC0 tanpa kualifikasi versi.
  Status lisensi untuk berkas v2.1.1 tetap **[PERLU VERIFIKASI]** sesuai `.md` §7 dan addendum v1 hasil v1 §5.
- `maf_external_reference_v2_summary.py` tidak mencetak EAS/global dan JPT/global. Angkanya ada di §1 addendum ini.
- `mac_by_genomes_status` hanya mencakup empat status pertama. Status duplikat tidak dicetak; pada REAL jumlahnya 0.
- Persentase 21,4% (0,2145) memakai pembulatan *round-half-to-even* Python, sama seperti transkrip `02`.

### 4.6 Bin AN rendah
Lihat §2 (tabel bin AN). Ini melengkapi bacaan `.md` §3b, yang hanya menyebut median.

## 5. Yang tidak berubah
- Semua angka di `maf_external_reference_v2_REAL.md` dan JSON tetap benar (REV8: cocok 100%, replikasi 12/12 dan 60/60 sungguh dihitung).
- Usulan G-a tetap: JPT/EAS → A1, ALL → A2 (chr22), baseline dengan label `external_unknown`, gnomAD sebagai sensitivitas. Usulan ini menunggu @avip.
- Batas lain tetap berlaku:
  - Korelasi atau selisih kecil bukan uji bias. `not_found` ≠ AF 0.
  - Overlap 1000G–gnomAD dan CC0 [PERLU VERIFIKASI].
  - Perbedaan |x_i| antar panel tidak kausal.

## 6. Wajib sebelum skrip v2 dipakai ulang (WP1b memakai skrip baru; kode **tidak** diubah sekarang)

1. `--label {REAL,SYNTHETIC}` yang masuk ke JSON dan nama berkas keluaran (P4).
2. Buang atau tolak alel non-ACGT di `pass1_v2`, simetris dengan sisi gnomAD (P3a).
3. Gagal keras bila `unsorted_pos_steps > 0`, atau deteksi duplikat secara global (P3b).
4. Parser GT yang memvalidasi pemisah (`|` atau `/`) dan melaporkan `nonstandard_calls` ke JSON (P3c).
5. Validasi `0 ≤ AF ≤ 1` dan `FILTER == PASS`, atau laporkan FILTER, di sisi 1000G (P3d).
6. Bin kalibrasi eksplisit untuk MAF 1000G = 0 (M1).
7. `found_any = n − not_found − ambiguous_duplicate_1000G`, dan replikasi untuk kedua referensi (M2).
8. `mac_by_genomes_status` untuk semua status. Gagal keras (exit 2) bila baris `#CHROM` tidak ada. Cek `REF ≠ ALT` (M5).
9. Ringkasan mencetak semua pasangan tier/referensi. Jendela menyimpan jumlah lokus REF-minor dan z yang diorientasikan ke alel minor (P2, M5).
10. Opsional: pengondisian simetris (bin berdasarkan MAF gnomAD) untuk memisahkan regresi ke rerata dari perbedaan referensi (§1 butir 2).
11. Suite uji sintetis berlabel `SYNTHETIC` yang mencakup 8 skenario REV8 §5:
    - CHROM salah; header build salah;
    - duplikat 1000G; duplikat gnomAD terurut dan tidak terurut;
    - split multiallelic;
    - REF-minor, termasuk AF tepat 0,5 dan orientasi yang berbalik;
    - status tepi gnomAD;
    - non-ACGT, AF di luar rentang, `0X1`, situs all-missing.
