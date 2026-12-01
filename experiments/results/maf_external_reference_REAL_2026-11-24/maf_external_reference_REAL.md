# Cek MAF terhadap referensi eksternal: REAL (24 Nov 2026)

**Label: REAL.** Tugas lanjutan Q6 (disetujui @avip lewat koordinator, 2026-11-24). Lanjutan dari
`experiments/results/maf_validation_REAL_2026-11-24/` (berkas itu tidak diubah).

- **Data 1000G** (dibaca saja): `data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`, panel
  `data/reference/integrated_call_samples_v3.20130502.ALL.panel` (JPT 104, EAS 504, ALL 2.504).
- **Referensi eksternal** (dibaca saja): gnomAD v2.1.1 GRCh37 chr22 sites VCF, genomes dan exomes, di `data/raw/gnomad_v2.1.1_2026-11-24/`.
  URL, ukuran, MD5 dan syarat penggunaannya ada di `README.md` folder itu. Lisensinya CC0, tanpa login, dengan kewajiban tidak mencoba re-identifikasi.
- **jMorp 54KJPN tidak diunduh** (lihat §6).
- **Skrip**: `experiments/scripts/maf_external_reference_check.py`. Skrip ini memakai ulang fungsi `maf_validation_check.py` tanpa mengubahnya:
  pool A1/A2/B/C dibangun persis seperti WP1, panel acak memakai skema seed yang sama, tidak ada penanaman signature, dan tidak ada ekspor.
- **Data mesin**: `maf_external_reference_REAL.json`. **Transkrip**: `process_log/02_maf_external_reference_check.txt`.
  **PNG**: `experiments/figures/process_log_2026-11-24/02_maf_external_reference_check_v1_2026-11-24.png` (run) dan `03_maf_external_reference_impact_v1_2026-11-24.png` (tabel |x_i| + waktu; transkrip `process_log/03_maf_external_reference_impact.txt`).
- **Waktu jalan** (diukur `/usr/bin/time -v`): **6:29** wall clock, memori puncak ±1,0 GB.
  Rinciannya: lintasan 1000G 103 s, gnomAD genomes 204 s (3.567.085 record), exomes 44 s (416.866 record), lintasan |x_i|.
- **Pencocokan**: CHROM 22, lalu POS + REF + ALT persis, hanya SNP biallelic. Record multialelik gnomAD v2.1.1 sudah dipecah per alel, jadi 1 record = 1 ALT.
  Tidak ada pencocokan ganda.

## 0. Ukuran referensi eksternal (AN pada situs PASS yang cocok)

| Referensi | AN median (alel) | ≈ individu | Bandingkan dengan |
|---|---|---|---|
| gnomAD genomes, semua | 31.374 | ±15.700 | 1000G ALL: 5.008 haplotipe |
| gnomAD genomes, `AF_eas` | **1.558** | **±780** | 1000G EAS: 1.008 haplotipe |
| gnomAD exomes, `AF_eas` | 18.054 | ±9.000 | hanya wilayah eksom |
| gnomAD exomes, `AF_eas_jpn` | 142 | ±71 | 1000G JPT: 208 haplotipe |

Artinya: referensi EAS dari gnomAD genomes hanya ±1,5× lebih besar daripada 1000G EAS. Resolusinya untuk ambang 1% tidak jauh lebih baik.
Exomes jauh lebih besar, tetapi hanya mencakup 43.559 dari 1.055.454 SNP 1000G (4,1%), jadi tidak bisa menjadi referensi panel
genom-luas. Subpopulasi Jepang gnomAD (`eas_jpn`) lebih kecil daripada JPT sendiri.

## 1. Berapa lokus pool ditemukan di gnomAD genomes

| Tier | Pool | Ukuran | Ditemukan (semua FILTER) | PASS | Tidak ditemukan | Ditemukan di exomes |
|---|---|---|---|---|---|---|
| JPT | A1 EAS_AF<1% | 51.673 | 30.252 (58,5%) | 28.614 (55,4%) | 21.421 (41,5%) | 2.200 |
| JPT | A2 AF<1% | 56.571 | 35.054 (62,0%) | 33.424 (59,1%) | 21.517 (38,0%) | 2.416 |
| JPT | B in-sample<1% | 51.056 | 31.300 (61,3%) | 29.790 (58,3%) | 19.756 (38,7%) | 2.161 |
| EAS | A1 (= B) | 198.241 | 113.997 (57,5%) | 108.373 (54,7%) | 84.244 (42,5%) | 8.683 |
| EAS | A2 | 190.983 | 106.725 (55,9%) | 101.288 (53,0%) | 84.258 (44,1%) | 8.587 |
| ALL | A1 | 945.245 | 597.781 (63,2%) | 577.203 (61,1%) | 347.464 (36,8%) | 40.477 |
| ALL | A2 (= B) | 880.724 | 533.562 (60,6%) | 513.779 (58,3%) | 347.162 (39,4%) | 38.783 |

**Siapa yang tidak ditemukan?** Mayoritas singleton 1000G. Distribusi MAC dalam tier, dari kunci `mac_by_gnomadG_status` di JSON:

| Tier / filter | Status gnomAD | MAC = 1 | 2 | 3–4 | 5–10 | 11–50 |
|---|---|---|---|---|---|---|
| JPT A1 | PASS | 62,9% | 18,9% | 13,1% | 5,1% | 0 |
| JPT A1 | tidak ditemukan | **80,9%** | 10,9% | 5,8% | 2,3% | 0 |
| EAS A1 | PASS | 50,9% | 17,2% | 15,3% | 16,6% | 0 |
| EAS A1 | tidak ditemukan | **84,5%** | 10,0% | 4,2% | 1,3% | 0 |
| ALL A2 | PASS | 33,0% | 14,8% | 13,9% | 16,1% | 22,2% |
| ALL A2 | tidak ditemukan | **79,2%** | 12,2% | 5,2% | 2,5% | 0,9% |

Ada dua penjelasan, dan data ini **tidak bisa membedakannya**:

1. **Varian sangat langka memang tidak muncul di ±780 genom EAS gnomAD.** Singleton di 1.008 haplotipe kira-kira berfrekuensi 0,1%.
2. **Sebagian singleton 1000G adalah panggilan palsu** dari sekuensing low-coverage 1000G fase 3.

Bila sampel 1000G termasuk di gnomAD v2.1.1 genomes, semua alel singleton 1000G seharusnya muncul di gnomAD, sedangkan ±80% tidak muncul.
Ini petunjuk kuat bahwa sampel low-coverage 1000G fase 3 tidak menjadi bagian gnomAD v2.1.1 genomes. Namun itu belum bukti.
Situs gnomAD mencantumkan "1000 Genomes" di daftar *contributing projects* tanpa menyebut versi
(`browser/about/contributors/contributing-projects.md`) [PERLU VERIFIKASI: apakah sampel 1000G termasuk di v2.1.1 genomes/exomes].

## 2. Korelasi frekuensi

| Pasangan | Lokus | Pearson | Spearman |
|---|---|---|---|
| 1000G INFO/EAS_AF vs gnomAD genomes AF_eas, semua SNP yang cocok | 681.864 | **0,9925** | 0,8873 |
| idem, hanya SNP yang langka di 1000G EAS | 579.032 | 0,9972 | 0,7387 |
| 1000G INFO/AF vs gnomAD genomes AF (global) | 681.910 | 0,9855 | 0,8754 |
| 1000G EAS_AF vs gnomAD exomes AF_eas | 42.068 | 0,9916 | 0,8093 |
| 1000G JPT in-sample AF vs gnomAD exomes AF_eas_jpn | 41.908 | 0,9840 | 0,8679 |
| gnomAD genomes AF_eas vs gnomAD exomes AF_eas | 25.775 | 0,9960 | 0,8283 |

Per pool, pada lokus PASS: Pearson EAS_AF vs AF_eas = 0,98 (JPT A1), 0,995 (EAS A1) dan 0,997 (ALL A1).
Spearman per pool lebih rendah: 0,59 (EAS A1), 0,68 (JPT A1) dan 0,74 (ALL A1).
Pearson yang tinggi digerakkan oleh lokus yang lebih umum. Di dalam rentang langka, urutan frekuensi hanya sebagian konsisten.
Ini wajar untuk hitungan alel 1–10 di dua sampel kecil (±1.000–1.560 alel), karena variasi sampling besar.
Hasil ini tidak menunjukkan kesalahan sistematis.

## 3. Lokus yang berubah status langka bila definisi diganti ke gnomAD genomes (PASS, AN > 0)

| Tier / filter (1000G) | Referensi pengganti | Bisa dinilai | Tetap langka | **Menjadi tidak langka** | Tanpa referensi (tidak ditemukan / non-PASS) |
|---|---|---|---|---|---|
| JPT A1 | AF_eas | 28.613 | 25.866 | **2.747 (9,6%)** | 23.060 (44,6% pool) |
| JPT A2 | AF | 33.424 | 33.097 | 327 (1,0%) | 23.147 |
| EAS A1 | AF_eas | 108.369 | 103.344 | **5.025 (4,6%)** | 89.872 (45,3%) |
| EAS A2 | AF | 101.288 | 99.988 | 1.300 (1,3%) | 89.695 |
| ALL A1 | AF_eas | 577.171 | 572.058 | 5.113 (0,9%) | 368.074 |
| ALL A2 | AF | 513.779 | 503.870 | **9.909 (1,9%)** | 366.945 (41,7%) |

Pool eksternal dibentuk dengan aturan polimorfik di tier, lokus PASS di gnomAD genomes, dan minor AF gnomAD < 1%.
Alel carrier adalah alel minor menurut gnomAD. Hasil perbandingannya dengan pool WP1 per daftar lokus:

| Tier | E1 (AF_eas<1%) vs A1 | ∩ | hanya E1 | hanya A1 | Jaccard |
|---|---|---|---|---|---|
| JPT | 29.962 vs 51.673 | 25.866 | 4.096 | 25.807 | 0,46 |
| EAS | 108.138 vs 198.241 | 103.344 | 4.794 | 94.897 | 0,51 |
| ALL | 576.852 vs 945.245 | 572.058 | 4.794 | 373.187 | 0,60 |
| **Tier** | **E2 (AF<1%) vs A2** | | | | |
| JPT | 39.293 vs 56.571 | 33.097 | 6.196 | 23.474 | 0,53 |
| EAS | 107.268 vs 190.983 | 99.988 | 7.280 | 90.995 | 0,50 |
| ALL | 517.443 vs 880.724 | 503.870 | 13.573 | 376.854 | 0,56 |

"Hanya E1/E2" adalah lokus yang tidak langka menurut 1000G tetapi langka menurut gnomAD (±4–14 ribu lokus).
"Hanya A1/A2" didominasi oleh lokus yang tidak ada di gnomAD (§1).

Distribusi MAC pool eksternal: JPT E1 singleton 58,4%, doubleton 17,1%, 11–50 salinan 2,6%, > 50 salinan 0,9%.
EAS E1 50,9% / 17,0%. ALL E2 32,7% / 14,7%, dengan 20,3% lokus 11–50 salinan.
Bandingkan dengan pool A1 JPT: 70,5% singleton (laporan validasi §4).

## 4. Dampak pada |x_i| (panel acak L = 4096/8192, 5 repeat, skema seed WP1)

Rentang median antar-repeat, maksimum dari semua repeat, dan jumlah vektor kosong per repeat.
w_max = 500; tidak ada vektor di atas w_max pada filter mana pun.

| Tier | L | WP1 A1: median / maks / kosong | **E1 gnomAD AF_eas: median / maks / kosong** | WP1 A2 | **E2 gnomAD AF** |
|---|---|---|---|---|---|
| JPT | 4096 | 60,5–63 / 93 / 0 | **107–125 / 178 / 0** | 81,5–85 / 127 / 0 | **153–165 / 217 / 0** |
| JPT | 8192 | 123–125 / 198 / 0 | **229,5–240 / 333 / 0** | 165–174,5 / 238 / 0 | **311,5–326 / 422 / 0** |
| EAS | 4096 | 15–16 / 42 / 0 | 28–35 / 74 / 0 | 24 / 51 / 0 | 60–63 / 101 / 0 |
| EAS | 8192 | 32 / 84 / 0 | 59–68 / 149 / 0 | 47–49 / 88 / 0 | 117–122 / 188 / 0 |
| ALL | 4096 | 16–20 / 105 / 20–26 | 27–34 / 161 / 0–4 | 6–7 / 36 / 8–17 | 11–12 / 56 / 0–4 |
| ALL | 8192 | 34–40 / 194 / 1–2 | 61–68 / 304 / 0 | 12 / 68 / 0–1 | 21–24 / 99 / 0 |

Dengan referensi gnomAD, |x_i| kira-kira **2× lebih besar**. Penyebabnya, pool eksternal membuang terutama singleton (§1).
Dengan L tetap, panel berisi lebih banyak lokus yang dibawa 2–50 orang, sehingga setiap orang membawa lebih banyak lokus panel.
Akibatnya:
- **JPT E2 L=8192**: maks 422, mendekati w_max = 500. Batas Guard 2 untuk a/b harus dihitung dengan w ≥ 422 bila definisi ini dipakai.
- **Vektor kosong di ALL berkurang** (L=4096: 0–4 vs 8–26). Guard 1 tetap perlu.
- Latar lebih padat, jadi irisan latar antar-orang lebih besar. Soal spike-in menjadi lebih sulit (efek ke ROC belum diukur).

## 5. Kesimpulan untuk G-a

1. **Frekuensi 1000G konsisten dengan gnomAD** pada lokus yang ada di keduanya (Pearson 0,99). Jadi A1/A2 tidak bias secara
   sistematis. Perbedaan yang ada adalah variasi sampling pada hitungan kecil.
2. **Mengganti definisi ke gnomAD v2.1.1 genomes tidak memberi referensi yang jauh lebih kuat untuk EAS.** AF_eas gnomAD hanya
   ±780 individu, dibanding 504 di 1000G EAS. Penggantian membuang ±42–45% lokus pool, terutama singleton 1000G, dan mengubah status
   4,6% (EAS A1) hingga 9,6% (JPT A1) lokus yang bisa dinilai.
3. **Usulan G-a tidak perlu diganti.** JPT/EAS tetap A1 dan ALL tetap A2, dengan rumusan jujur dari laporan validasi
   (frekuensi 1000G dari sampel yang sama, bukan referensi independen). **Tambahkan** dua hal:
   - (a) gnomAD v2.1.1 genomes E1/E2 sebagai **analisis sensitivitas** (referensi eksternal), dilaporkan berdampingan;
   - (b) satu keputusan baru untuk @avip: apakah lokus 1000G yang **tidak ada di gnomAD** boleh masuk panel
     (risiko panggilan palsu vs kehilangan ±40% lokus dan |x_i| berlipat). Ini juga mempengaruhi aturan panel L dan Guard 2 (w).
4. Referensi yang benar-benar independen dan besar untuk JPT adalah **ToMMo 54KJPN** (±54.000 orang Jepang). Butuh keputusan @avip (§6).

## 6. ToMMo jMorp: dihentikan sesuai brief

Dicek lewat API GraphQL publik jMorp (`https://jmorp.megabank.tohoku.ac.jp/api/graphql`, hanya baca, tanpa login) dan bundel
JavaScript situsnya. Tidak ada login, registrasi, atau penerimaan syarat yang dilakukan.

- Dataset `tommo-54kjpn-20230626-af_snvindelall` (54KJPN AF, v20230626r3): `dtaRequired = false`.
  Berkasnya hanya satu VCF autosom utuh, tanpa berkas per kromosom:
  - GRCh38: 44.278.289.889 B;
  - **GRCh37 (liftover dari GRCh38): 45.013.508.244 B**, ditambah `.tbi` 2.640.549 B.
- Panel AF lain tanpa DTA: 8.3KJPN v20200831 (SNV autosom 3.670.609.158 B, GRCh37 asli [PERLU VERIFIKASI build]), 14KJPN, 38KJPN, 60KJPN, 61KJPN.
- **Conditions of Use** jMorp (`/help/conditions-of-use`) menyatakan penerima data "shall be deemed to have read and understood
  the contents ... and to have agreed the stated obligations". Kewajibannya:
  - larangan mengidentifikasi atau menghubungi donor;
  - izin untuk penggunaan komersial;
  - **notifikasi ke ToMMo bila data olahan diberikan ke pihak ketiga**;
  - sitasi makalah ToMMo (jMorp update report 2023, doi:10.1093/nar/gkad978).
- Login situs memakai ORCID.

Mengunduh berarti menerima Conditions of Use itu, dan menurut brief hal ini tidak boleh dilewati. Unduhan dihentikan.
**Yang harus @avip lakukan** bila ingin cek 54KJPN:
1. Baca Conditions of Use di https://jmorp.megabank.tohoku.ac.jp/help/conditions-of-use dan putuskan untuk menerimanya.
   Perhatikan kewajiban notifikasi bila data olahan dibagikan, misalnya ke Sensei atau ke repo bersama.
2. Pilih panel. 54KJPN GRCh37-lifted (±45 GB) cocok dengan koordinat 1000G tanpa liftover. Alternatif yang lebih kecil adalah 8.3KJPN (±3,7 GB SNV).
3. Unduh lewat halaman Downloads (dialog *Bulk Download*), atau beri izin agar saya mengunduh berkas yang dipilih. Ruang disk bebas sekarang: 167 GB (setelah unduhan gnomAD ±8,5 GB).

## 7. Keterbatasan

- Hanya chr22 dan SNP biallelic. Pencocokan memakai POS+REF+ALT persis, tanpa normalisasi. Untuk SNP biallelic ini memadai.
- Situs non-PASS gnomAD tidak dipakai sebagai referensi (1.638–20.578 lokus per pool).
- gnomAD exomes tidak dipakai untuk pool karena cakupannya hanya ±4% lokus.
- Panel tetap acak; aturan panel L final belum ada. |q| belum diukur.
- Sitasi gnomAD v2.1.1 belum ada di `CLAUDE.md` §4 [PERLU VERIFIKASI].
