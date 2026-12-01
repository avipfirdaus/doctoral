# Review Independen REV8 — MAF2 Cek Referensi Eksternal gnomAD v2 (REAL)

> **Tanggal:** 25 November 2026
> **Peran:** Reviewer independen (Antigravity, read-only di seluruh repo selain berkas ini; tanpa commit).
> **Objek review:** `experiments/scripts/maf_external_reference_check_v2.py`, `experiments/scripts/maf_external_reference_v2_summary.py`, `experiments/results/maf_external_reference_v2_REAL_2026-11-25/` (`.md`, `.json`, `process_log/01`–`02`), PNG di `experiments/figures/process_log_2026-11-25/`, dan brief `research_management/task_specs/MAF2_external_reference_check_v2.md`.
> **Rujukan:** skrip/hasil v1 (`experiments/scripts/maf_external_reference_check.py`, `experiments/results/maf_external_reference_REAL_2026-11-24/` + addendum v1), `internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md`, `internal_review/reviews/review_PR2_v4_v1_2026-11-24.md`, `internal_review/reviews/review_math_code_v1_2026-11-25.md`, `experiments/scripts/maf_validation_check.py`, serta keputusan `@avip` (Q8, Q9/Q14, Q10, Q13).

---

## Ringkasan Eksekutif

**Verdict keseluruhan: LAYAK DIPAKAI untuk angka REAL chr22 v5b dengan revisi teks terarah (0 KRITIS, 4 PENTING, 6 MINOR).**

1. **Kemajuan besar dibanding v1:** Validasi keras `CHROM == "22"` dan header build GRCh37 (`##contig` panjang `51.304.566` + assembly + `##reference` 1000G) benar-benar gagal keras (`exit 2`), penanganan duplikat eksplisit, pemisahan 6 kategori status → `external_unknown` (keputusan Q14) konsisten antara kode, JSON, dan `.md`, analisis berpasangan `baseline` vs `drop` vs `pass_only` berhasil membatalkan klaim kausal prematur v1, serta semua kualifikasi non-kausal, `not_found ≠ AF 0`, overlap 1000G–gnomAD `[PERLU VERIFIKASI]`, dan lisensi CC0 `[PERLU VERIFIKASI]` diterapkan rapi.
2. **Keakuratan angka & replikasi 100% terverifikasi:** Seluruh angka di `maf_external_reference_v2_REAL.md` (termasuk >40 angka dari tabel status, tabel silang dua arah, jendela `[0,005; 0,02]`, kalibrasi bin MAF, bin AN, `|x_i|` `baseline`/`drop`/`pass_only`, dan maksimum `299`) cocok persis dengan `maf_external_reference_v2_REAL.json` (MD5 `4b74bc06756fc9986f7b2a15b12f9938`). Replikasi `12/12` vs v1 dan `60/60` vs WP1 **sungguh dihitung ulang** dari VCF mentah (`393,4 s`), dan diverifikasi independen langsung terhadap JSON v1 dan tiga JSON WP1.
3. **Temuan utama yang perlu diperbaiki (PENTING 1–4):**
   - **P1 (Interpretasi A2/global terlalu disamaratakan):** Klaim *"gnomAD sistematis lebih rendah dekat 1%"* untuk `ALL / global` mengabaikan bahwa **rerata selisih mendekati nol** (`−0,00019`, dan `−0,00003` pada bin `[0,005; 0,01)`), ekor kanan `q95 = +0,0117` lebih besar daripada `|q05| = 0,0085`, dan median `ALL / global` (`−0,00117`) identik dengan `EAS / EAS` (`−0,00118`) karena efek *regression to the mean* pada SFS miring. Pergeseran ke bawah yang besar pada `EAS / global` (`−0,00434`, `74,8%` negatif) dan `JPT / global` (`−0,00564`, `87,5%` negatif, absen dari Tabel 3a) mencerminkan pengondisian polimorfik EAS/JPT dikombinasikan dengan proporsi leluhur yang berbeda.
   - **P2 (Batas uji `rough_z_ALTAF` belum lengkap):** Selain aproksimasi normal pada hitungan kecil, uji z dua proporsi melanggar asumsi independensi sampel (overlap belum diketahui), HWE pada kohort terstratifikasi `ALL` (efek Wahlund menggelembungkan `|z| > 1,96`), independensi antar-lokus (LD), dan pembalikan tanda `z` (`ALT AF`) terhadap selisih MAF terlipat pada lokus REF-minor.
   - **P3 (Celah validasi input pada VCF lain/sintetis):** `pass1_v2` menghitung `non_acgt` tetapi tidak melewatinya (asimetris vs `parse_gnomad`); `duplicate_keys_in_file_biallelic_snp` meleset (`0`) jika file gnomAD tidak terurut; `mv.dosage()` yang diwarisi masih meloloskan `0X1` dan `pass1_v2` tidak mencatat `nonstandard_calls` maupun menyebut batas parser di `.md` §7; `0 <= AF <= 1` dan `FILTER == PASS` tidak dicek di sisi 1000G.
   - **P4 (Label `"REAL"` di-hardcode di skrip):** Akurat untuk run REAL ini, tetapi jika skrip dijalankan pada input sintetis untuk pengujian, skrip menulis `"label": "REAL"` dan nama berkas `maf_external_reference_v2_REAL.json`.

**Cakupan & metode verifikasi:** Pembacaan penuh kedua skrip v2, `maf_validation_check.py`, skrip v1, `.md`/addendum v1, `.md` v2, kedua transkrip `process_log/`, dan `README.md` data; inspeksi langsung header ketiga VCF mentah di `data/raw/`; eksekusi read-only `maf_external_reference_v2_summary.py`; skrip audit independen atas MD5 dan seluruh kunci JSON v2 terhadap JSON v1 dan tiga JSON WP1; serta 9 skenario uji sintetis *end-to-end* di direktori sementara `/tmp` (menguji `CHROM` salah, build GRCh38, `##reference` salah, duplikat 1000G, duplikat gnomAD tak-terurut, REF-minor, pembalikan orientasi, non-ACGT, `AF` di luar `[0,1]`, `0X1`, dan CWD non-repo). Pemindaian ulang penuh VCF REAL (±6,5 menit) tidak diulang karena tidak ada perubahan kode.

---

## Ringkasan Verdict Pertanyaan 1–5

| # | Pertanyaan | Verdict | Lokasi & Bukti Utama |
|---|---|---|---|
| 1 | KRITIS 1 & PENTING 1–5 review v1 tertangani? Validasi CHROM/build & duplikat gagal keras / eksplisit? | **YA pada data REAL (dengan celah input sintetis/lain — P3)** | `maf_external_reference_check_v2.py:100-183, 206-285`; `.md` §0, §3–§7. CHROM (`!= "22"`) dan build (`length != 51304566`, assembly, `##reference`) teruji gagal keras `exit 2` (uji sintetis Case 2–6). Duplikat 1000G/gnomAD ditangani eksplisit (`S_DUP1`/`S_DUPG`, Case 1). PENTING 1, 3, 4, 5 tertangani penuh; PENTING 2 tertangani secara alat ukur, namun perlu penajaman redaksi A2/global (P1) dan batas uji z (P2). Celah kode non-blocking untuk REAL chr22: asimetri `non-ACGT`, duplikat gnomAD tak-terurut, dan batas parser `mv.dosage` (P3). |
| 2 | Aturan status per lokus (`usable_PASS` … → `external_unknown`) benar dan konsisten antara kode, JSON, `.md`? | **BENAR & KONSISTEN** | `maf_external_reference_check_v2.py:75-77, 272-304`; `.json` `status_per_tier_pool`; `.md` §1 (baris 41–66). Keenam status saling lepas dan berjumlah tepat `n`; `external_unknown == n - usable_PASS` terverifikasi di seluruh 6 pool A1/A2 (genomes, exomes, gabungan). Catatan minor: `combine()` mengizinkan exomes `usable_PASS` menimpa genomes `found_nonPASS`/`found_AN0` (konsisten dengan aturan tertulis, perlu catatan dampak — M3). |
| 3 | Analisis dekat 1% & tabel silang dua arah: definisi, denominator, uji z, dan klaim "gnomAD sistematis lebih rendah dekat 1%"? | **DEFINISI/DENOMINATOR WAJAR; KLAIM "SISTEMATIS LEBIH RENDAH" PERLU KUALIFIKASI (P1, P2)** | `maf_external_reference_check_v2.py:81-88, 321-338, 436-494`; `.md` §2–§3 (baris 68–132). Tabel silang dua arah dan jendela `[0,005; 0,02]` terdefinisi jelas (penyebut = lokus usable di baris terkait). Namun: (i) untuk `ALL / global`, median negatif (`−0,00117`, `67,0%` neg, net `+3.664`) berkoeksistensi dengan rerata `−0,00019` (`−0,00003` di `[0,005; 0,01)`) dan `q95 = +0,0117 > |q05| = 0,0085` — bukan penurunan seragam; (ii) `rough_z_ALTAF` melanggar asumsi independensi/Wahlund/LD dan tanda `z` terbalik pada REF-minor (P2); (iii) `calibration_by_1000G_MAF_bin` menghilangkan `468.802` lokus `m1 = 0` di `ALL / eas` (M1). |
| 4 | Angka `.md` = JSON (≥10 sampel: status, dua arah, `|x_i|`, maks `299`)? Replikasi 12/12 & 60/60 sungguh dihitung? | **COCOK 100%; REPLIKASI SUNGGUH DIHITUNG** | Audit independen mencocokkan >40 angka `.md` vs `.json` (MD5 `4b74bc06756fc9986f7b2a15b12f9938`) dan output `v2_summary.py`: **0 ketidakcocokan** (lihat tabel bukti §Bukti Angka). Replikasi `12/12` vs v1 (`baris 417-432`) dan `60/60` vs WP1 (`baris 522-552`) benar-benar dihitung dari pemindaian ulang VCF (`pass1_v2` 103,9 s, `parse_gnomad` 211,6 s + 41,1 s, `mv.pass2` 32,9 s) dan diverifikasi ulang langsung ke JSON v1 & WP1. (Celah kecil rumus `found_any` saat ada duplikat 1000G — M2.) |
| 5 | Klaim terlalu kuat (kausal, independensi, CC0) atau label REAL/SYNTHETIC salah? Hal yang perlu diuji sintetis? | **TIDAK ADA KLAIM KAUSAL/INDEPENDENSI/CC0 BERLEBIHAN; LABEL HASIL REAL BENAR, TAPI SKRIP HARDCODE `"REAL"` (P4)** | `.md` §4 (baris 176–177), §6 (baris 200–206), §7 (baris 210–221): seluruh kualifikasi kausal, overlap 1000G–gnomAD `[PERLU VERIFIKASI]`, CC0 `[PERLU VERIFIKASI]`, dan batas Guard 2 ditulis disiplin. Hasil di folder `*_REAL_2026-11-25/` sah berlabel `REAL`. Namun skrip `maf_external_reference_check_v2.py:359,556` meng-hardcode `"label": "REAL"` dan nama berkas `*_REAL.json`, sehingga run sintetis otomatis salah label (P4). Daftar uji sintetis terinci di bagian akhir. |

---

## Pembahasan Rinci per Pertanyaan (1–5)

### 1. Tindak Lanjut Review v1 (KRITIS 1 & PENTING 1–5) dan Validasi Keras

| Temuan Review v1 | Status di v2 | Bukti di Kode / Hasil v2 |
|---|---|---|
| **KRITIS 1:** CHROM/build tidak dicek; duplikat diam-diam tertimpa; non-ACGT & multi-ALT | **Tertangani pada data REAL; celah kecil pada input lain (P3)** | `check_header()` (`baris 100-115`), `pass1_v2()` (`baris 135-138, 153-155, 180-181`), `parse_gnomad()` (`baris 211, 215-227, 242-244, 263-264`). Terverifikasi langsung pada header VCF mentah di `data/raw/`: 1000G `##contig=<ID=22,assembly=b37,length=51304566>` + `##reference=.../hs37d5.fa.gz`; gnomAD genomes & exomes `##contig=<ID=22,length=51304566,assembly=gnomAD_GRCh37>`. Uji sintetis membuktikan `exit 2` saat `CHROM=chr22` (1000G), `CHROM=21` (gnomAD), `length=50818468` (GRCh38), dan `##reference` GRCh38. Duplikat `(CHROM,POS,REF,ALT)` diberi status `ambiguous_duplicate_1000G` (semua salinan) / `ambiguous_duplicate_gnomAD` (tidak terpakai). Celah non-blocking untuk REAL: lihat P3. |
| **PENTING 1:** `not_found ≠ AF 0` / bukan panggilan palsu; hapus inferensi overlap dari singleton | **Tertangani penuh** | `.md` §6 baris 205 dan §7 baris 210–213 secara eksplisit menyatakan `not_found ≠ AF 0`, bukan bukti panggilan palsu, memaparkan penyebab jamak (tidak teramati, callability, QC, representasi, build, kesalahan salah satu sumber), dan tidak mengulang argumen singleton → non-overlap. |
| **PENTING 2:** Korelasi ≠ uji bias; butuh selisih MAF bertanda, kalibrasi dekat 1%, dua arah, bin AN | **Sebagian besar tertangani; interpretasi A2/global & batas z perlu ditajamkan (P1, P2)** | Semua analisis yang diminta kini dihitung (`baris 321-338, 436-494`) dan dilaporkan di `.md` §2–§3. Pernyataan korelasi/selisih kecil ≠ uji bias ditulis tegas (§3c baris 131, §6 baris 204, §7 baris 214). Namun kesimpulan *"gnomAD sistematis lebih rendah dekat 1%"* untuk A2/global perlu dikualifikasi (P1) dan batasan uji z perlu dilengkapi (P2). |
| **PENTING 3:** Beda `|x_i|` bukan kausal; butuh analisis berpasangan; maks bukan jaminan Guard 2 | **Tertangani penuh** | Ditambahkan varian `drop` (berpasangan per orang, orientasi 1000G tetap) di samping `baseline` dan `pass_only` (`baris 499-536`). `.md` §4 baris 172–177 & §6 baris 200 secara jujur merevisi hipotesis v1 ("tidak mendukung hipotesis singleton sebagai penjelasan utama kenaikan ±2× v1"), menegaskan perbandingan antar-panel tetap tidak kausal, dan membatasi maks `299` hanya untuk 180 panel yang diuji. |
| **PENTING 4:** Pisahkan `not_found` vs `external_unknown`; sebut denominator & arah perubahan | **Tertangani penuh** | `.md` §1–§2 memisahkan seluruh kategori status (`usable_PASS`, `found_nonPASS`, `AN0/missing AF`, `not_found`, `external_unknown`) beserta pembilang/penyebut eksplisit untuk kedua arah perubahan. |
| **PENTING 5:** Independensi gnomAD, ukuran kohort vs AN/2, lisensi CC0 `[PERLU VERIFIKASI]` | **Tertangani penuh di `.md` v2** | `.md` §7 baris 215–221 memberi `[PERLU VERIFIKASI]` pada overlap 1000G–gnomAD v2.1.1, versi syarat CC0 untuk berkas v2.1.1, dan sitasi gnomAD v2.1.1; menyebut ukuran `±780 genom` merujuk median `AN_eas 1.558/2`; tidak mengklaim `eas_jpn=71` sebagai total kohort atau ToMMo independen. *(Catatan minor: `data/raw/gnomad_v2.1.1_2026-11-24/README.md` historis masih menulis CC0 tanpa kualifikasi versi v2.1.1 — lihat M5.)* |

**Catatan tambahan (WP2 P5):** Berbeda dengan skrip v1 (`maf_external_reference_check.py:250`) yang meng-hardcode path relatif `"experiments/results/wp1_maf_REAL_2026-11-15"`, skrip v2 menerima `--wp1-dir` dan `--v1-json` (`baris 347-348`) dan memvalidasi keberadaan input di awal (`baris 355-357`). Terbukti lulus berjalan dari CWD `/tmp` (uji sintetis Case 1).

---

### 2. Konsistensi Aturan Status per Lokus

- **Kode (`maf_external_reference_check_v2.py:75-77, 272-304`):**
  - Enam status eksklusif (`0..5`): `usable_PASS` (`cnt==1`, `PASS`, `AF` non-NaN dalam `[0,1]`, `AN > 0`), `found_nonPASS` (`cnt==1`, `~PASS`), `found_AN0_or_missing_AF` (`cnt==1`, `PASS`, gagal syarat AF/AN), `not_found` (`cnt==0`), `ambiguous_duplicate_gnomAD` (`cnt > 1`), `ambiguous_duplicate_1000G` (`dup1`).
  - Precedence di `status()` (`baris 277-285`) benar: `dup1` menimpa paling akhir (dan memang dikecualikan dari `key2idx` sehingga `cnt == 0`), diikuti `cnt > 1` (`S_DUPG`), lalu `cnt == 1` dipecah ke `S_NONPASS` / `S_AN0` / `S_USE`, sisanya `S_NF`.
  - `external_unknown = n - usable_PASS` (`baris 301`), tepat sama dengan jumlah lima kategori non-usable (sesuai keputusan Q14).
- **Verifikasi JSON & `.md`:** Pada seluruh 6 kombinasi pool A1/A2 (genomes, exomes, gabungan), `sum(6 status) == n` dan `external_unknown == n - usable_PASS` lolos `assert` tanpa kecuali. Semua angka di Tabel §1 `.md` (baik genomes maupun gabungan) identik dengan JSON.
- **Catatan aturan `combine()` (`baris 288-294`):** Aturan tertulis di `.md` baris 56–57 ("pakai genomes bila usable; bila tidak, pakai exomes bila usable; bila tidak, status genomes bila genomes punya record, lalu status exomes, lalu `not_found`") **cocok 100%** dengan kode. Namun implikasinya patut disadari: situs yang `found_nonPASS` atau `found_AN0` di genomes tetapi `PASS` di exomes dipromosikan ke `usable_PASS` (terbukti di `ALL A1` di mana `AN0` turun `32 → 31`, dan di Case 1 sintetis di mana `POS 300` `RF` di genomes → `usable_PASS` di gabungan; lihat M3).

---

### 3. Analisis Dekat Ambang 1% dan Tabel Silang Dua Arah

- **Definisi & denominator:**
  - Tabel silang dua arah (`baris 479-494`) memakai semesta lokus polimorfik di tier (`poly`), baris dari `INFO/EAS_AF` atau `INFO/AF` dilipat `< 0,01` (konsisten dengan aturan pool A1/A2; `1000G_info_missing = 0`), kolom dari gnomAD genomes (`gnomAD_rare`, `gnomAD_not_rare`, `external_unknown`), dengan `r1["n"] == gR + gN + unk` dan `r0["n"] == gR + gN + unk` tepat di seluruh 6 pasangan `(tier, ref)`.
  - Persentase `rare_to_not_rare_frac_of_usable` dan `not_rare_to_rare_frac_of_usable` memakai penyebut lokus usable di baris masing-masing.
  - Catatan `.md` baris 82 bahwa baris `1000G_not_rare` identik pada `EAS/eas` dan `ALL/eas` (`102.832` usable; `106.428` total) **benar secara matematis** (lokus dengan `minor(EAS_AF) >= 0,01` pasti memiliki ≥10 salinan minor di EAS sehingga otomatis polimorfik di EAS dan di ALL).
- **Evaluasi klaim *"gnomAD sistematis lebih rendah dekat 1%"* (lihat temuan PENTING 1):**
  - Data mendukung bahwa **proporsi negatif (>50%), median, ekor z negatif, dan perubahan bersih ke kelas langka** memang mengarah ke bawah untuk referensi global (`ALL / global`: `67,0%` negatif, median `−0,00117`, `z < −1,96` `29,8%` vs `z > +1,96` `13,8%`, net `+3.664`).
  - **Namun** klaim unqualified *"gnomAD sistematis lebih rendah dekat 1%"* pada A2/global **tidak sepenuhnya didukung** bila dilihat seluruh ringkasan distribusi `ALL / global` di JSON:
    1. Rerata selisih `ALL / global` di jendela `[0,005; 0,02]` hanya **`−0,00019`** (kurang dari 2% ambang 1%), dan di bin `[0,005; 0,01)` hanya **`−0,00003`** (`mean 1000G = 0,00723` vs `mean gnomAD = 0,00720`), dengan **`q95 = +0,0117` melebihi `|q05| = 0,0085`** — menunjukkan sekitar sepertiga lokus (`33,0%`) justru lebih tinggi di gnomAD (sangat mungkin varian yang diperkaya di leluhur yang berproporsi lebih besar di gnomAD genomes).
    2. Median `ALL / global` (`−0,00117`) **hampir identik** dengan median `EAS / EAS` (`−0,00118`, `58,9%` negatif), padahal `.md` baris 119 membaca `EAS / EAS` sebagai *"hampir sama dengan 1000G"*. Sebagian besar median negatif di jendela 1000G `[0,005; 0,02]` adalah efek **regresi ke rata-rata (*regression to the mean*)** akibat pengondisian pada bin frekuensi 1000G di spektrum frekuensi alel (SFS) yang sangat miring ke kiri.
    3. Pergeseran ke bawah yang jauh lebih kuat muncul saat mengondisikan polimorfisme EAS/JPT lalu mengevaluasi AF global: `EAS / global` (`74,8%` neg, median `−0,00434`, rerata `−0,00233`, `[0,01; 0,02]` → `57,4%` jadi langka) dan `JPT / global` (di JSON/log, tidak masuk Tabel 3a: `87,5%` neg, median `−0,00564`, rerata `−0,00454`, `|z|>1,96 = 86,2%`, `[0,01; 0,02]` → `74,7%` jadi langka). Ini konsisten dengan efek pengondisian subpopulasi: varian yang ada di EAS/JPT diperkaya pada leluhur EAS yang proporsinya di gnomAD genomes (±780/~15.700 ≈ 5%) jauh lebih kecil daripada di 1000G ALL (504/2.504 ≈ 20%).
    4. Membandingkan `8,16%` vs `1,93%` lintas baris di §3c baris 128 melebih-lebihkan rasio ketidakseimbangan (`4,2×`) karena penyebut baris langka (`513.779`, didominasi `338.169` lokus di `(0; 0,001]` jauh dari ambang) 3× lebih besar daripada penyebut tidak langka (`166.270`). Secara jumlah absolut rasionya `13.573 / 9.909 = 1,37×`, dan tepat di dua bin sekitar ambang: `30,6%` (`[0,01; 0,02]`) menjadi langka vs `16,1%` (`[0,005; 0,01)`) menjadi tidak langka.
- **Evaluasi uji `rough_z_ALTAF` (lihat temuan PENTING 2):** Rumus z dua proporsi tergabung (`baris 327-329`) secara aljabar standar, tetapi mengabaikan empat hal penting di luar ukuran hitungan kecil: ketidakpastian overlap sampel, efek Wahlund (pelanggaran HWE pada `ALL` yang memperkecil SE semu), korelasi LD antar-lokus, dan pembalikan tanda `z` (`ALT AF`) terhadap folded MAF pada lokus REF-minor.

---

### 4. Audit Kecocokan Angka (`.md` vs `.json`) dan Verifikasi Replikasi

**Hasil audit MD5 & skrip ringkasan:**
- `maf_external_reference_v2_REAL.json` MD5 = `4b74bc06756fc9986f7b2a15b12f9938` (cocok 100% dengan `.md` baris 11 dan `process_log/02`).
- Eksekusi ulang `python3 -I experiments/scripts/maf_external_reference_v2_summary.py ...` menghasilkan keluaran identik baris demi baris dengan `process_log/02_maf_external_reference_v2_key_tables.txt`.
- Kedua berkas PNG proses (`01` = 1378×1872, `02` = 1207×652) ada dan valid di `experiments/figures/process_log_2026-11-25/`.

**Sampel pemeriksaan angka `.md` vs `.json` (20+ angka lintas semua tabel utama):**

| Pemeriksaan | Nilai di `.md` | Nilai di `.json` | Cocok? |
|---|---|---|---|
| Replikasi vs v1 / vs WP1 | `12/12` / `60/60` | `12/12` / `60/60` (diverifikasi ulang langsung ke JSON v1 & 3 JSON WP1) | **Ya** |
| Input 1000G: record / SNP biallelic / CHROM≠22 / non-ACGT / dup | `1.103.547` / `1.055.454` / `0` / `0` / `0` | `1103547` / `1055454` / `0` / `0` / `0` | **Ya** |
| gnomAD genomes: record / SNP / cocok / AF luar / AC/AN≠AF | `3.567.085` / `3.077.220` / `705.217` / `0` / `0` | `3567085` / `3077220` / `705217` / `0` / `0` | **Ya** |
| gnomAD exomes: record / SNP / cocok | `416.866` / `390.159` / `43.559` | `416866` / `390159` / `43559` | **Ya** |
| Status JPT A1 (n / usable / nonPASS / AN0 / NF / ext_unk) | `51.673` / `28.613 (55,4%)` / `1.638` / `1` / `21.421 (41,5%)` / `23.060 (44,6%)` | `51673` / `28613 (0.5537)` / `1638` / `1` / `21421 (0.4145)` / `23060 (0.4463)` | **Ya** |
| Status EAS A1 (n / usable / nonPASS / AN0 / NF / ext_unk) | `198.241` / `108.369 (54,7%)` / `5.624` / `4` / `84.244 (42,5%)` / `89.872 (45,3%)` | `198241` / `108369 (0.5467)` / `5624` / `4` / `84244 (0.4250)` / `89872 (0.4533)` | **Ya** |
| Status ALL A2 (n / usable / nonPASS / AN0 / NF / ext_unk) | `880.724` / `513.779 (58,3%)` / `19.783` / `0` / `347.162 (39,4%)` / `366.945 (41,7%)` | `880724` / `513779 (0.5834)` / `19783` / `0` / `347162 (0.3942)` / `366945 (0.4166)` | **Ya** |
| Gabungan JPT A1 / EAS A1 / ALL A2 (exomes / gab / tambah / unk) | `2.103 / 29.522 / 909 / 22.151 (42,9%)`; `8.359 / 112.175 / 3.806 / 86.066 (43,4%)`; `37.394 / 529.904 / 16.125 / 350.820 (39,8%)` | Identik hingga digit terakhir | **Ya** |
| Dua arah JPT / EAS | `2.747/28.613 (9,60%)`, `4.096/100.278 (4,08%)`, net `+1.349`, unk `23.060 / 3.524` | `2747/28613 (0.096)`, `4096/100278 (0.0408)`, `+1349`, `23060 / 3524` | **Ya** |
| Dua arah EAS / EAS | `5.025/108.369 (4,64%)`, `4.794/102.832 (4,66%)`, net `−231`, unk `89.872 / 3.596` | `5025/108369 (0.0464)`, `4794/102832 (0.0466)`, `-231`, `89872 / 3596` | **Ya** |
| Dua arah ALL / global | `9.909/513.779 (1,93%)`, `13.573/166.270 (8,16%)`, net `+3.664`, unk `366.945 / 4.679` | `9909/513779 (0.0193)`, `13573/166270 (0.0816)`, `+3664`, `366945 / 4679` | **Ya** |
| Jendela EAS / EAS | `n=25.487`, med `−0,00118`, mean `+0,00031`, q05..95 `−0,0091…+0,0116`, neg `58,9%`, `\|z\|>1,96` `21,4%` | `25487`, `-0.001175`, `+0.000314`, `[-0.00905,+0.01155]`, `0.5887`, `0.2145` (round-to-even `21.4%`) | **Ya** |
| Jendela ALL / global | `n=80.733`, med `−0,00117`, mean `−0,00019`, q05..95 `−0,0085…+0,0117`, neg `67,0%`, `\|z\|>1,96` `43,6%` | `80733`, `-0.001168`, `-0.000195`, `[-0.00848,+0.01166]`, `0.6698`, `0.4363` | **Ya** |
| Jendela EAS / global | `n=16.556`, med `−0,00434`, mean `−0,00233`, q05..95 `−0,0126…+0,0123`, neg `74,8%`, `\|z\|>1,96` `79,0%` | `16556`, `-0.004340`, `-0.002329`, `[-0.01260,+0.01229]`, `0.7476`, `0.7897` | **Ya** |
| Kalibrasi EAS/EAS `[0,005; 0,01)` & `[0,01; 0,02]` | `13.473`, `74,1%`, `22,7%`; `12.014`, `31,5%`, `20,0%` | `13473`, `0.7407`, `0.2270`; `12014`, `0.3148`, `0.2004` | **Ya** |
| Bin AN EAS (`<1000` & `1500–2000`) | `317`, `+0,0070`, `59%`; `24.296`, `−0,0012`, `20%` | `317`, `+0.006987`, `0.5868`; `24296`, `-0.001175`, `0.204` | **Ya** |
| `\|x_i\|` JPT A1 L=8192 (base / drop / pass_only) | `123–125/198/0` / `74–75/128/0` / `134–137/210/0` (unk `3.615–3.722`) | Identik (5 repeat) | **Ya** |
| `\|x_i\|` EAS A1 L=8192 (base / drop / pass_only) | `32/84/0` / `21–22/66/0` / `39–40/115/0` (unk `3.629–3.758`) | Identik (5 repeat) | **Ya** |
| `\|x_i\|` ALL A2 L=4096 (base / drop / pass_only) | `6–7/36/8–17` / `5/35/33–43` / `8–9/49/2–9` (emptied `16–28`) | Identik (5 repeat; `L'=2.380–2.412`) | **Ya** |
| Maks tertinggi seluruh 180 panel | `299 (JPT A2 pass_only L = 8192)` | `299` pada `('JPT', 'A2_globalAF<0.01', 'pass_only', 8192, 4)`; `gt_wmax = 0` di seluruh 180 baris | **Ya** |
| Berpasangan `baseline − drop` JPT A1 L=8192 | median `47,5–51 (maks 81)` | `47.5–51.0`, maks `81` | **Ya** |

**Apakah replikasi `12/12` dan `60/60` sungguh dihitung (bukan diasumsikan)?**
- **YA, sungguh dihitung.** `maf_external_reference_check_v2.py` melakukan pemindaian penuh `pass1_v2` (103,9 s), `parse_gnomad` genomes (211,6 s) & exomes (41,1 s), lalu membandingkan status hasil hitungannya terhadap berkas `v1-json` (`baris 417-432`: 3 tier × 4 filter = 12 baris). Selanjutnya `mv.pass2` (32,9 s) menghitung ulang `|x_i|` seluruh 180 panel dari VCF mentah, dan `baris 538-552` membandingkan ke-60 baris `baseline` (3 tier × 2 filter A1/A2 × 2 L × 5 repeat) terhadap 3 berkas JSON WP1 pada 7 metrik (`pool_size`, min, median, mean, max, empty, `gt_wmax`). Audit independen reviewer terhadap JSON v1 (termasuk kedua referensi `eas` & `glob` serta `found_exomes_any`) dan 3 JSON WP1 mengonfirmasi kecocokan `12/12` dan `60/60`.

---

### 5. Klaim Terlalu Kuat, Label `REAL`/`SYNTHETIC`, dan Pengujian Sintetis

- **Klaim kausal / independensi / CC0:**
  - **Kausalitas:** Bersih. `.md` §4 baris 176 & §6 baris 200 menegaskan perbandingan antar-panel tetap tidak kausal; §3c baris 129 melabeli perbedaan komposisi leluhur global sebagai *"Hipotesis (belum diuji)"*.
  - **Independensi gnomAD:** Bersih. `.md` §6 baris 206 & §7 baris 215 menandai overlap sampel 1000G–gnomAD v2.1.1 `[PERLU VERIFIKASI]` dan menyebut gnomAD *"referensi berbeda yang independensi sampelnya belum diketahui"*.
  - **Lisensi CC0 & sitasi:** Bersih di `.md` v2 (§7 baris 216 & 221: keduanya bertanda `[PERLU VERIFIKASI]`; larangan re-identifikasi disebut).
  - **Satu-satunya klaim yang masih terlalu kuat:** *"gnomAD sistematis lebih rendah dekat 1%"* pada A2/global (§3c baris 127, §5 baris 185, §6 baris 199) — dibahas di P1.
- **Label `REAL`/`SYNTHETIC`:**
  - Hasil di `experiments/results/maf_external_reference_v2_REAL_2026-11-25/` **tepat berlabel `REAL`** (100% data 1000G v5b & gnomAD v2.1.1 asli, tanpa spike-in).
  - Namun kode `maf_external_reference_check_v2.py:359,556` meng-hardcode `"label": "REAL"` dan nama berkas `maf_external_reference_v2_REAL.json` (P4).
- **Uji sintetis yang dijalankan reviewer & perlu dijadikan tes regresi permanen (`SYNTHETIC`):**
  Reviewer sudah menjalankan 9 uji sintetis di `/tmp` (tanpa mengubah repo) yang berhasil mengungkap P3, P4, dan M2. Jika skrip ini dipakai ulang di pipeline WP1b/C1/J1, tambahkan suite uji unit sintetis (berlabel `SYNTHETIC`) yang mencakup minimal:
  1. `CHROM` salah (`chr22`, `21`) di 1000G maupun gnomAD (pastikan `exit 2`);
  2. Header build salah (GRCh38 `length=50818468`, assembly salah, `##reference` salah, atau `#CHROM` hilang);
  3. Duplikat `(CHROM, POS, REF, ALT)` di 1000G (pastikan kedua salinan → `ambiguous_duplicate_1000G` dan tidak terhitung di `found_any`);
  4. Duplikat `(CHROM, POS, REF, ALT)` di gnomAD — baik bersebelahan **maupun tidak terurut** (pastikan keduanya terdeteksi di penghitung file maupun status `ambiguous_duplicate_gnomAD`);
  5. Situs *split multiallelic* (`POS` sama, `ALT` berbeda, seperti `22:43236421 G>A` dan `G>T`);
  6. Lokus **REF-minor** (`AF > 0,5`, mis. `0,995`): verifikasi carrier `0/0` & `0/1` → 1, `1/1` → 0 pada `baseline`/`drop`/`pass_only`, plus pembalikan orientasi lintas `0,5` (`1000G 0,51` vs `gnomAD 0,49`) dan tepat `AF = 0,5`;
  7. Status tepi gnomAD (`FILTER != PASS`, `AN = 0`, `AF = .`, `AF = 1,5`, `AC/AN ≠ AF`, serta kombinasi `nonPASS` genomes + `PASS` exomes);
  8. Non-ACGT (`N`, `*`) di 1000G maupun gnomAD, `AF` 1000G di luar `[0,1]`, serta `FORMAT` non-`GT` / separator rusak (`0X1`) dan situs *all-missing* (`AN = 0`).

---

## Daftar Temuan (KRITIS / PENTING / MINOR)

### KRITIS
*(Tidak ada temuan KRITIS yang membatalkan angka atau validitas run REAL chr22 v5b pada `experiments/results/maf_external_reference_v2_REAL_2026-11-25/`.)*

### PENTING

- **P1 — Klaim *"gnomAD sistematis lebih rendah dekat 1%"* untuk A2/global terlalu disamaratakan untuk `ALL / global`**
  - **Lokasi:** `experiments/results/maf_external_reference_v2_REAL_2026-11-25/maf_external_reference_v2_REAL.md` §3a (baris 93–98), §3c (baris 127–130), §5 (baris 185–187), §6 (baris 199); JSON `paired_genomes_usable.{ALL,EAS,JPT}.glob`.
  - **Bukti:** Pada `ALL / global` jendela `[0,005; 0,02]` (`n = 80.733`), median memang negatif (`−0,00117`, `67,0%` negatif, net `+3.664`), tetapi **rerata hampir nol (`−0,00019`; dan `−0,00003` pada bin `[0,005; 0,01)`)** serta `q95 = +0,0117 > |q05| = 0,0085`. Median `ALL / global` (`−0,00117`) sama persis dengan median `EAS / EAS` (`−0,00118`, `58,9%` negatif) akibat *regression to the mean* saat membin berdasarkan 1000G MAF. Pergeseran besar pada `EAS / global` (`−0,00434`, `74,8%` neg) dan `JPT / global` (`−0,00564`, `87,5%` neg, absen dari Tabel 3a) dipicu oleh pengondisian polimorfisme EAS/JPT pada AF global. Selain itu, menjejerkan `8,16%` vs `1,93%` (§3c baris 128) membandingkan dua penyebut berbeda 3× lipat (`166.270` vs `513.779`).
  - **Usulan:** Rumuskan dengan presisi: *"Pada `ALL / global` dekat 1%, mayoritas lokus usable (67%) bergeser turun (median `−0,00117`, net `+3.664`, `30,6%` di `[0,01; 0,02]` menjadi langka vs `16,1%` di `[0,005; 0,01)` menjadi tidak langka), tetapi rerata hampir nol (`−0,00019`) dan ~33% lokus justru lebih tinggi (`q95 = +0,0117`) — menandakan pergeseran heterogen lintas leluhur, bukan penurunan seragam; efek turun paling tajam saat dibatasi ke varian polimorfik EAS/JPT (`EAS/global` `74,8%` neg, `JPT/global` `87,5%` neg)."* Cantumkan juga `JPT / global` di Tabel 3a atau jelaskan eksplisit mengapa `EAS / global` dan `JPT / global` jauh lebih negatif daripada `ALL / global`.

- **P2 — Keterbatasan statistik `rough_z_ALTAF` di `.md` §3 belum lengkap**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check_v2.py:326-336`; `maf_external_reference_v2_REAL.md` §3 (baris 89, 122–126, 219).
  - **Bukti:** Selain aproksimasi normal pada hitungan kecil, uji z dua proporsi melanggar: (i) independensi sampel (overlap 1000G–gnomAD `[PERLU VERIFIKASI]`); (ii) asumsi HWE pada kohort terstratifikasi `ALL` (efek Wahlund memperbesar varians riil di atas varians binomial `p(1-p)/AN`, menggelembungkan `|z| > 1,96`); (iii) independensi antar-lokus (korelasi LD); dan (iv) orientasi tanda `z` memakai `ALT AF` (berlawanan tanda dengan selisih folded MAF pada lokus REF-minor, memengaruhi `mean(z)` dan `frac_z_gt/lt_1.96` di JSON). Selain itu, lokus ber-AN rendah (`AN_eas < 1.000`, `n=317`, `mean=+0,045`; `ALL AN < 20.000`, `n=910`, `mean=+0,021`) memperlihatkan bias naik di wilayah ber-callability rendah.
  - **Usulan:** Tambahkan keempat keterbatasan uji z tersebut secara ringkas di `.md` §3c dan §7, dan tegaskan bahwa `|z| > 1,96` tidak boleh ditafsirkan sebagai p-value sah maupun tingkat kesalahan tipe-I 5%.

- **P3 — Celah validasi input untuk VCF selain 1000G chr22 v5b (terbukti pada uji sintetis)**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check_v2.py:159-183, 225-237`; `experiments/scripts/maf_validation_check.py:102-121, 250-252`; `maf_external_reference_v2_REAL.md` §0, §7.
  - **Bukti:** Uji sintetis membuktikan empat celah: (a) `pass1_v2:159-163` menghitung `non_acgt` tetapi tidak melewatinya (`ALT='*'` masuk pool 1000G, sementara `parse_gnomad:225-227` melewatinya — bertentangan dengan docstring baris 17); (b) `parse_gnomad:229-237` hanya mendeteksi duplikat file-level pada `POS` berurutan (`duplicate_keys_in_file_biallelic_snp = 0` pada duplikat tak-terurut `POS 700` di Case 1) dan tidak gagal keras bila `unsorted_pos_steps > 0`; (c) `pass1_v2` mewarisi `mv.dosage()` yang meloloskan `0X1` secara diam-diam (Case 7) dan tidak melaporkan `nonstandard_calls` ke JSON maupun `.md` §7; (d) `mv.build_pools:251` meloloskan `1000G EAS_AF = 1.5` sebagai langka (Case 8) dan `FILTER == PASS` tidak dicek di sisi 1000G. *(Catatan: pada data REAL chr22 v5b, seluruh metrik cacat ini bernilai 0 — `non_acgt=0`, `unsorted_pos_steps=0`, `nonstandard_calls=0` per `maf_validation_check`, `PASS=100%` — sehingga tidak memengaruhi angka REAL v2.)*
  - **Usulan:** Cantumkan batas parser warisan `maf_validation_check.py` (sesuai Q10) di `.md` §7 agar transparan. Bila skrip v2 dipakai ulang pada VCF lain atau direvisi ke v3: lewati/tolak `non_acgt` di `pass1_v2`, gagal keras saat `unsorted_pos_steps > 0` (atau gunakan set global untuk duplikat), cek `0 <= AF <= 1` dan `FILTER == PASS` di 1000G, serta catat `nonstandard_calls`.

- **P4 — Hardcode `"label": "REAL"` dan nama berkas `*_REAL.json` di skrip v2**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check_v2.py:359, 556`.
  - **Bukti:** Menjalankan skrip v2 pada input sintetis menghasilkan `"label": "REAL"` dan menulis berkas `maf_external_reference_v2_REAL.json` (terbukti di Case 1), bertentangan dengan aturan label data `CLAUDE.md` §5D.4 jika skrip digunakan untuk uji sintetis. (Untuk folder hasil `maf_external_reference_v2_REAL_2026-11-25/`, label `REAL` sudah benar.)
  - **Usulan:** Bila skrip direvisi atau ditambah skrip uji sintetis, tambahkan argumen `--label {REAL,SYNTHETIC}` yang masuk ke JSON dan nama berkas keluaran.

### MINOR

- **M1 — `calibration_by_1000G_MAF_bin` menghilangkan `468.802` lokus `m1 == 0` pada `ALL / eas`**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check_v2.py:81, 458`.
  - **Bukti:** Bin pertama `(0, 0.001]` memakai `(m > 0) & (m <= 0.001)`, sehingga pada `ALL / eas` (`all_usable = 680.003`, `frac_zero = 0,6544`), jumlah lokus di 7 bin hanya `211.201` (`468.802` lokus polimorfik di non-EAS dengan `ac_EAS == 0` tidak masuk bin mana pun). Pada 5 pasangan `(tier, ref)` lain, jumlah 7 bin tepat sama dengan `all_usable`.
  - **Usulan:** Tambahkan bin eksplisit `m == 0` (atau catat bahwa tabel kalibrasi hanya mencakup `m1 > 0`).

- **M2 — Rumus `found_any` pada `replication_vs_v1` keliru jika ada duplikat 1000G, dan cek hanya 1 referensi per filter**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check_v2.py:423-429`.
  - **Bukti:** `found_any` dihitung `g["n"] - g["not_found"]` — di Case 1 sintetis dengan 2 salinan `ambiguous_duplicate_1000G`, nilai `found_any` menjadi `8` padahal lokus cocok hanya `6`. Selain itu, untuk A1/B/C hanya membandingkan `eas` (tidak `glob`). Pada data REAL, duplikat = 0 dan audit independen memverifikasi kedua referensi + exomes cocok `12/12`.
  - **Usulan:** Gunakan `g["n"] - g["not_found"] - g["ambiguous_duplicate_1000G"]` (bila kode diperbarui).

- **M3 — Transparansi efek `combine()` saat exomes `usable_PASS` menimpa genomes `found_nonPASS`/`found_AN0`**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check_v2.py:288-294`; `.md` §1 (baris 56–63).
  - **Bukti:** Aturan kode dan `.md` konsisten, namun perubahan jumlah status di JSON (`ALL A1`: `AN0` turun `32 → 31`; `JPT A1`: `not_found` turun `912`, `usable` naik `909`, `nonPASS` naik `3`) menunjukkan sebagian kecil situs `usable_from_exomes_only` adalah situs `nonPASS`/`AN0` di genomes yang lolos filter exomes (bukan hanya `not_found` di genomes).
  - **Usulan:** Tambahkan 1 kalimat penjelas di `.md` §1 bahwa "tambahan dari exomes saja" mencakup situs `not_found` maupun `nonPASS`/`AN0` di genomes yang `PASS` di exomes.

- **M4 — Ringkasan rasio `pass_only` (`1,1–1,3×`) dan rentang `L' = 2.181–4.851` di `.md` §4 hanya merujuk 6 kombinasi utama tabel**
  - **Lokasi:** `.md` §4 (baris 148, 170–171); JSON `panel_rows`.
  - **Bukti:** Pada 6 kombinasi lain di JSON (`EAS A2`, `ALL A1`), rasio `pass_only / baseline` mencapai `1,4–1,6×` bahkan di `L = 8192` (`54–59` vs `34–40`), dan rentang `L'` seluruh 12 kombinasi adalah `2.166–5.134`.
  - **Usulan:** Tambah kualifikasi "pada 6 kombinasi tabel di atas" agar tidak disalahbaca berlaku untuk semua 12 kombinasi di JSON.

- **M5 — Detail dokumentasi & konsistensi kecil**
  - **Lokasi:** `.md` baris 17, 95, 218; `maf_external_reference_v2_summary.py:30`; `maf_external_reference_check_v2.py:100-115, 412`.
  - **Bukti:** (a) `.md` baris 17 merujuk `data/raw/gnomad_v2.1.1_2026-11-24/README.md` (yang belum memuat `[PERLU VERIFIKASI]` pada CC0 untuk versi v2.1.1 — tambahkan penunjuk ke §7); (b) 1 situs *split multiallelic* nyata 1000G v5b (`22:43236421 G>A` & `G>T`, review WP2 K3) memiliki kunci 4-tupel berbeda (sehingga `duplicates_1000G = 0` tetap benar), tetapi baik dicatat di §7; (c) `v2_summary.py:30` tidak mencetak `EAS / global` dan `JPT / global`; (d) `mac_by_genomes_status` (`baris 412`) hanya meloop `range(4)` (melewatkan status duplikat bila non-nol); (e) jika baris `#CHROM` tidak ada, `check_header` tidak sempat dipanggil (`UnboundLocalError` alih-alih `exit 2`), dan `ref == alt` tidak dicek; (f) `0.2145 → 21,4%` di `.md` baris 95 adalah *round-half-to-even* Python (wajar, konsisten dengan `02_...txt`).

---

## Daftar Perbaikan Wajib

### Wajib pada `.md` hasil v2 (sebelum angka/kesimpulan MAF2 dikutip ke naskah atau pembaruan deck PR2)
1. **Revisi interpretasi A2/global (P1):** Perbaiki rumusan *"gnomAD sistematis lebih rendah dekat 1%"* di §3c, §5, dan §6 menjadi uraian yang memisahkan pergeseran median/mayoritas (`67%` neg, net `+3.664`) dari rerata mendekati nol (`−0,00019`, `q95 = +0,0117`), efek *regression to the mean* (sebanding dengan median `EAS/EAS`), efek pengondisian subpopulasi pada `EAS/global` (`74,8%` neg) & `JPT/global` (`87,5%` neg, tambahkan ke Tabel 3a), dan perbedaan penyebut pada perbandingan `8,16%` vs `1,93%`.
2. **Lengkapi batas uji z & batas parser (P2, P3):** Tambahkan di §3c dan §7 empat keterbatasan tambahan `rough_z_ALTAF` (overlap sampel belum diketahui, efek Wahlund/pelanggaran HWE pada `ALL`, korelasi LD antar-lokus, tanda `ALT AF` berlawanan pada REF-minor), serta catat batas parser warisan `maf_validation_check.py` (sesuai Q10) dan 1 situs *split multiallelic* 1000G chr22 v5b.
3. **Kualifikasi ringkasan minor (M3, M4, M5):** Jelaskan bahwa `usable_from_exomes_only` mencakup situs `nonPASS`/`AN0` genomes yang lolos di exomes, batasi rasio `1,1–1,3×` dan `L' = 2.181–4.851` pada 6 kombinasi utama tabel, serta beri rujukan `(syarat CC0 lihat §7)` saat menyebut `README.md` data.

### Wajib sebelum skrip v2 dipakai ulang pada VCF lain atau dijadikan bagian pipeline WP1b/C1/J1 (tidak memblokir hasil REAL chr22 saat ini)
4. **Tutup celah validasi input & label (P3, P4, M1, M2):** Tambahkan `--label {REAL,SYNTHETIC}`, lewati/tolak `non_acgt` secara simetris di `pass1_v2`, gagal keras bila `unsorted_pos_steps > 0` (atau deteksi duplikat global), validasi `0 <= AF <= 1` dan `FILTER == PASS` di 1000G, catat `nonstandard_calls`, tambah bin `m == 0` di kalibrasi, perbaiki `found_any` di `replication_vs_v1`, dan buat skrip uji unit sintetis (berlabel `SYNTHETIC`) yang mencakup 8 skenario uji di §5 di atas.

---

## Cek ulang addendum (`maf_external_reference_v2_REAL_addendum_v1_2026-11-25.md`)

> **Tanggal cek ulang:** 25 November 2026 (read-only; bagian review di atas tidak diubah).
> **Objek:** `experiments/results/maf_external_reference_v2_REAL_2026-11-25/maf_external_reference_v2_REAL_addendum_v1_2026-11-25.md` (diverifikasi terhadap `maf_external_reference_v2_REAL.json` MD5 `4b74bc06756fc9986f7b2a15b12f9938`, `maf_validation_REAL.json`, dan `maf_external_reference_REAL.json` v1).
> **Catatan koreksi administratif REV8:** Ringkasan atas menulis "6 MINOR" sementara daftar temuan memuat 5 butir berlabel M1–M5 (dengan M5a–f); addendum mencatat selisih hitungan ini dengan tepat.

### Verdict per item (P1–P4, M1–M5)

| Item REV8 | Status di Addendum v1 | Ringkasan Bukti |
|---|---|---|
| **P1** (klaim A2/global dekat 1%) | **Tertangani penuh** | §1 menarik rumusan lama ("sistematis lebih rendah"), menambahkan baris `JPT / global`, memisahkan median/proporsi negatif (`67,0%`, `−0,00117`, net `+3.664`) dari rerata mendekati nol (`−0,00019`; `−0,00003` di `[0,005; 0,01)`) dan `q95 = +0,0117 > |q05|`, menjelaskan regresi ke rerata & pengondisian subpopulasi sebagai hipotesis belum diuji (`[PERLU VERIFIKASI]`), serta meluruskan perbandingan `8,16%` vs `1,93%` ke rasio jumlah lokus `1,37×` dan bin ambang `30,6%` vs `16,1%`. |
| **P2** (batas uji `rough_z_ALTAF` + AN rendah) | **Tertangani penuh** | §2 menambahkan keempat asumsi yang dilanggar (overlap sampel, HWE/Wahlund, LD antar-lokus, tanda `ALT AF` vs folded MAF), melarang pembacaan `\|z\| > 1,96` sebagai p-value/patokan 5%, serta memuat tabel bin AN rendah lengkap (`EAS/EAS`, `JPT/EAS`, `ALL/global`) beserta rerata positif besarnya. |
| **P3** (batas parser & validasi 1000G) | **Tertangani (teks + daftar wajib kode §6.2–§6.5)** | §3 memaparkan jujur batas `mv.dosage()`, absennya cek `0 ≤ AF ≤ 1` dan `FILTER` 1000G, asimetri `non-ACGT`, deteksi duplikat gnomAD hanya pada `POS` berurutan, dan 1 situs *split multiallelic* (`22:43236421`). Ada 2 koreksi teks kecil (lihat temuan baru N1–N2). |
| **P4** (hardcode label `REAL`) | **Tertangani (daftar wajib kode §6.1)** | Kode memang tidak diubah sekarang; label `REAL` untuk hasil ini sah, dan `--label {REAL,SYNTHETIC}` dicatat wajib sebelum skrip dipakai ulang. |
| **M1** (`m1 == 0` di kalibrasi `ALL/eas`) | **Tertangani penuh** | §4.1 mencatat tepat `468.802 / 680.003` lokus `MAF EAS = 0` di luar 7 bin (`sum = 211.201`); perbaikan kode masuk §6.6. |
| **M2** (`found_any` & cakupan replikasi v1) | **Tertangani penuh** | §4.2 mencatat celah rumus saat ada duplikat 1000G dan cek 1 referensi per filter; perbaikan masuk §6.7. |
| **M3** (efek `combine()`) | **Tertangani penuh** | §4.3 menjelaskan promosi `nonPASS`/`AN0` genomes ke `usable_PASS` oleh exomes dan menyajikan tabel selisih bersih 4 pool utama (cocok 100% dengan JSON). |
| **M4** (rasio `pass_only` & rentang `L'` 12 kombinasi) | **Tertangani penuh** | §4.4 mengkualifikasi angka `.md` hanya untuk 6 kombinasi utama, menyajikan rasio per-repeat seluruh 12 kombinasi (`1,06–1,75×`) dan rentang `L' = 2.166–5.134`, serta mempersempit pembacaan hipotesis singleton (lihat catatan kecil N3). |
| **M5** (README CC0, summary, `range(4)`, `#CHROM`, pembulatan) | **Tertangani penuh** | §4.5 dan §6.8–§6.11 menutup seluruh sub-butir dokumentasi dan kode, termasuk daftar 8 skenario uji sintetis. |

### Verifikasi angka baru vs JSON

- **Seluruh angka baru cocok 100% dengan JSON** (`maf_external_reference_v2_REAL.json` dan `maf_validation_REAL.json`), termasuk:
  - `JPT / global` jendela `[0,005; 0,02]`: `n = 10.309`, median `−0,00564`, rerata `−0,00454`, `q05 = −0,0131`, `q95 = +0,0051`, negatif `87,5%`, positif `12,5%`, `z > +1,96 = 7,3%`, `z < −1,96 = 78,9%` *(JSON `0.7885`, pembulatan setengah-ke-atas `78,9%` vs round-to-even `78,8%` — wajar)*.
  - Bin kalibrasi sekitar 1%: `JPT / global` `[0,005; 0,01)` (`4.966`, `0,00721`, `0,00424`, `−0,00297`, `94,5%` tetap) dan `[0,01; 0,02]` (`5.343`, `0,01464`, `0,00863`, `−0,00601`, `74,7%` jadi langka); `EAS / global` `[0,01; 0,02]` (`8.489`, `0,01458`, `0,01177`, `−0,00281`, `57,4%`); `ALL / global` perkiraan `≈ 7.188` dan `≈ 10.990`.
  - Rasio jumlah lokus `13.573 / 9.909 = 1,3698` (`1,37×`) vs rasio persentase `0,0816 / 0,0193 = 4,228` (`4,2×`).
  - `ALL / global` rerata selisih ALT AF `−0,00034`, rentang `minor_allele_orientation_differs = 6–19` lintas 6 jendela (`JPT/glob 6`, `EAS/glob 8`, `ALL/glob 10`, `JPT/eas 15`, `EAS/eas 19`, `ALL/eas 19`).
  - Tabel bin AN rendah: `EAS/EAS AN_eas < 1.000` (`317`, `+0,0070`, `+0,0453`), `JPT/EAS AN_eas < 1.000` (`247`, `+0,0067`, `+0,0488`), `ALL/global AN < 20.000` (`910`, `+0,0038`, `+0,0212`).
  - Validasi `maf_validation_REAL.json`: `nonstandard_calls = 0`, `nonstandard_sites = 0`, `1.055.454/1.055.454`, `max_abs_diff = 4,98e-7` (`5,0 × 10⁻⁷`) untuk `AF` dan `4,92e-5` (`4,9 × 10⁻⁵`) untuk `EAS_AF`.
  - Tabel selisih bersih `combine()` (§4.3) dan seluruh 12 rentang rasio per-repeat `pass_only / baseline` (§4.4: `JPT A1 1,06–1,13 / 1,09–1,10` hingga `ALL A1 1,25–1,75 / 1,35–1,68`, `ALL A2 1,14–1,33 / 1,33`).

### Klaim kausal baru & temuan baru (semua MINOR, non-blocking)

- **Tidak ada klaim kausal baru.** Hipotesis komposisi leluhur (§1 butir 3) dan efek bin AN rendah (§2) ditandai eksplisit sebagai hipotesis belum diuji / penyebab tidak diisolasi.
- **Temuan baru (3 MINOR, opsional untuk kerapian bila teks dipakai di naskah):**
  - **N1 (MINOR — cakupan jalur `mv.dosage` di §3 baris 106):** Addendum menulis *"Jalur cepatnya hanya memeriksa karakter alel ke-1 dan ke-3..."*; sebenarnya **baik jalur cepat maupun jalur lambat** (`maf_validation_check.py:116`, `len(g) == 3 and g[0] in "01" and g[2] in "01"`) tidak memeriksa pemisah `g[1]`, sehingga `0X1` lolos di kedua jalur.
  - **N2 (MINOR — cakupan kutipan `FILTER = PASS` di §3 baris 114):** Addendum mengutip REV8 sebagai *"FILTER = PASS pada 100% record"*; secara presisi REV8 P3 (merujuk review WP2) melaporkan `0 non-PASS` pada **`1.055.454` SNP bialelik** (bukan seluruh `1.103.547` record termasuk indel/multialelik).
  - **N3 (MINOR — nuansa kecil pada §2 baris 100 & §4.4 baris 164):** (a) Baris 100 *"di situs ber-callability rendah"* lebih tepat dibaca *"di situs ber-AN rendah (konsisten dengan callability rendah)"* karena `AN` adalah proksi, bukan metrik callability langsung; (b) pada §4.4, verifikasi pembanding v1 menunjukkan untuk `ALL A1` secara khusus, rasio `pass_only/baseline` (`1,25–1,75` di L=4096; `1,35–1,68` di L=8192) hampir tumpang tindih dengan rasio `E1/A1` v1 (`1,35–2,12`; `1,52–1,80`), sedangkan pada 5 pool lainnya (`JPT A1/A2`, `EAS A1/A2`, `ALL A2`) `pass_only` memang jauh lebih rendah daripada E1/E2 v1.

**Kesimpulan cek ulang:** Paket hasil MAF2 (`maf_external_reference_v2_REAL.md` + `maf_external_reference_v2_REAL_addendum_v1_2026-11-25.md` + JSON) **siap dijadikan rujukan angka REAL chr22** untuk keputusan G-a, pembaruan deck PR2, dan naskah C1/J1; tidak diperlukan pemindaian ulang VCF. Daftar perbaikan kode di addendum §6 tetap wajib sebelum skrip v2 dipakai ulang pada VCF lain.
