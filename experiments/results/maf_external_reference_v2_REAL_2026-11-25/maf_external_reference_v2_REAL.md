# Cek MAF terhadap referensi eksternal, versi 2: REAL (25 Nov 2026)

**Label: REAL.** Brief MAF2 (koordinator, 2026-11-25). Keputusan @avip: Q13 = ya (skrip versi baru + run ulang);
Q14 = lokus tanpa frekuensi gnomAD usable **tetap di baseline dengan label `external_unknown`**, ditambah analisis
sensitivitas lokus PASS-usable. Hasil v1 (`experiments/results/maf_external_reference_REAL_2026-11-24/`, termasuk addendum v1)
dan skrip v1 tidak diubah.

- **Skrip**: `experiments/scripts/maf_external_reference_check_v2.py` (Python + numpy, `python3 -I`). Fungsi `maf_validation_check.py`
  dipakai ulang tanpa diubah; lintasan pertama 1000G disalin dengan pemeriksaan tambahan (lihat §0).
  Ringkasan tabel: `experiments/scripts/maf_external_reference_v2_summary.py` (hanya membaca JSON).
- **Data mesin**: `maf_external_reference_v2_REAL.json` (MD5 `4b74bc06756fc9986f7b2a15b12f9938`). Semua angka di bawah berasal dari berkas ini.
- **Transkrip**: `process_log/01_maf_external_reference_check_v2_run.txt` (run penuh + `/usr/bin/time -v`),
  `process_log/02_maf_external_reference_v2_key_tables.txt` (tabel kunci).
  **PNG**: `experiments/figures/process_log_2026-11-25/01_maf_external_reference_check_v2_run_v1_2026-11-25.png`,
  `02_maf_external_reference_v2_key_tables_v1_2026-11-25.png`.
- **Waktu jalan**: 6:33,6 wall clock, memori puncak 947.388 kB (±0,95 GB). Lintasan 1000G 103,9 s; gnomAD genomes 211,6 s; exomes 41,1 s.
- **Input** (dibaca saja): VCF 1000G v5b chr22, panel 1000G, gnomAD v2.1.1 chr22 genomes + exomes (`data/raw/gnomad_v2.1.1_2026-11-24/`, lihat README di sana).

## 0. Pemeriksaan input (KRITIS 1 review v1)

| Pemeriksaan (gagal keras = exit 2) | 1000G | gnomAD genomes | gnomAD exomes |
|---|---|---|---|
| Record dengan CHROM ≠ `22` | 0 dari 1.103.547 | 0 dari 3.567.085 | 0 dari 416.866 |
| `##contig` ID 22, panjang 51.304.566 (GRCh37) | ya, `assembly=b37` | ya, `assembly=gnomAD_GRCh37` | ya, `assembly=gnomAD_GRCh37` |
| `##reference` | `…/hs37d5.fa.gz` (GRCh37 + decoy) | tidak ada baris | tidak ada baris |
| SNP biallelic / record SNP | 1.055.454 | 3.077.220 | 390.159 |
| Alel non-ACGT | 0 | 0 | 0 |
| Kunci (CHROM, POS, REF, ALT) duplikat | 0 | 0 | 0 |
| Record multi-ALT (dilewati) | – | 0 | 0 |
| POS tidak terurut | – | 0 | 0 |
| AF di luar [0, 1] / AC/AN ≠ AF (lokus cocok) | – | 0 / 0 | 0 / 0 |
| Lokus 1000G yang cocok (tepat 1 record) | – | 705.217 | 43.559 |

Penanganan duplikat ditulis eksplisit di kode (status `ambiguous_duplicate_1000G` / `ambiguous_duplicate_gnomAD`, tidak pernah dipakai),
tetapi pada input ini tidak ada duplikat. Batas pemeriksaan build: hanya header (panjang contig + nama assembly) dan CHROM per record;
basa REF tidak dibandingkan dengan FASTA referensi.

**Replikasi**: 60/60 baris panel baseline identik dengan JSON WP1 (`pool_size`, min, median, mean, maks, kosong, > w_max);
12/12 baris hitungan status genomes identik dengan v1 (`per_tier_pool`). Jadi angka v1 tetap berlaku; v2 menambah validasi dan analisis.

## 1. Status per lokus pool (gnomAD genomes, frekuensi pasangan pool)

Definisi status (satu record dengan kunci sama): `usable_PASS` = FILTER PASS, AN > 0, AF ada dan di [0, 1];
`found_nonPASS`; `found_AN0_or_missing_AF` = PASS tetapi AN 0/kosong atau AF kosong; `not_found` = tidak ada record dengan kunci sama.
**`external_unknown` = semua selain `usable_PASS`.** A1 dinilai dengan `AF_eas`/`AN_eas`, A2 dengan `AF`/`AN`.

| Tier / pool | n | usable_PASS | found_nonPASS | AN0/missing AF | not_found | **external_unknown** |
|---|---|---|---|---|---|---|
| JPT A1 | 51.673 | 28.613 (55,4%) | 1.638 | 1 | 21.421 (41,5%) | **23.060 (44,6%)** |
| JPT A2 | 56.571 | 33.424 | 1.630 | 0 | 21.517 | 23.147 (40,9%) |
| EAS A1 | 198.241 | 108.369 (54,7%) | 5.624 | 4 | 84.244 (42,5%) | **89.872 (45,3%)** |
| EAS A2 | 190.983 | 101.288 | 5.437 | 0 | 84.258 | 89.695 (47,0%) |
| ALL A1 | 945.245 | 577.171 | 20.578 | 32 | 347.464 | 368.074 (38,9%) |
| ALL A2 | 880.724 | 513.779 (58,3%) | 19.783 | 0 | 347.162 (39,4%) | **366.945 (41,7%)** |

**Exomes dan gabungan.** Aturan gabungan (tertulis di skrip): pakai genomes bila usable; bila tidak, pakai exomes bila usable;
bila tidak, status genomes bila genomes punya record, lalu status exomes, lalu `not_found`. Pool dan panel tetap memakai **genomes saja** (sama dengan v1).

| Tier / pool | usable exomes | usable gabungan | tambahan dari exomes saja | external_unknown gabungan |
|---|---|---|---|---|
| JPT A1 | 2.103 | 29.522 | 909 | 22.151 (42,9%) |
| EAS A1 | 8.359 | 112.175 | 3.806 | 86.066 (43,4%) |
| ALL A2 | 37.394 | 529.904 | 16.125 | 350.820 (39,8%) |

Exomes hanya menilai ±4% lokus pool (exact match, bukan ukuran cakupan callable). Gabungan mengurangi `external_unknown` sekitar 2 poin persen.
Distribusi MAC per status ada di JSON (`status_per_tier_pool.*.mac_by_genomes_status`).

## 2. Tabel silang dua arah (lokus polimorfik di tier, gnomAD genomes usable)

Baris = status langka 1000G (INFO/EAS_AF atau INFO/AF dilipat < 0,01, aturan pool). Kolom = status langka gnomAD (`AF_eas` atau `AF` dilipat < 0,01).
Persentase memakai penyebut lokus usable di baris itu. Lokus `external_unknown` dihitung terpisah.

| Tier | Ref | 1000G langka → gnomAD tidak langka | 1000G tidak langka → gnomAD langka | Selisih bersih | external_unknown (langka / tidak langka) |
|---|---|---|---|---|---|
| JPT | EAS | 2.747 / 28.613 (**9,60%**) | 4.096 / 100.278 (4,08%) | +1.349 | 23.060 / 3.524 |
| EAS | EAS | 5.025 / 108.369 (**4,64%**) | 4.794 / 102.832 (**4,66%**) | −231 | 89.872 / 3.596 |
| ALL | EAS | 5.113 / 577.171 (0,89%) | 4.794 / 102.832 (4,66%) | −319 | 368.074 / 3.596 |
| JPT | global | 327 / 33.424 (0,98%) | 6.196 / 95.482 (6,49%) | +5.869 | 23.147 / 3.422 |
| EAS | global | 1.300 / 101.288 (1,28%) | 7.280 / 109.931 (6,62%) | +5.980 | 89.695 / 3.755 |
| ALL | global | 9.909 / 513.779 (**1,93%**) | 13.573 / 166.270 (**8,16%**) | +3.664 | 366.945 / 4.679 |

Catatan: baris "tidak langka" EAS dan ALL dengan referensi EAS sama (102.832 usable), karena lokus yang tidak langka di EAS pasti polimorfik di EAS dan di ALL.
"Selisih bersih" = (tidak langka → langka) − (langka → tidak langka): berapa lokus usable yang bertambah ke kelas langka bila definisi diganti ke gnomAD.

## 3. Analisis berpasangan dekat ambang 1% (lokus usable, gnomAD genomes)

Selisih = MAF gnomAD − MAF 1000G (keduanya dilipat). MAF 1000G untuk selisih dihitung ulang dari genotipe (ac/an EAS atau ALL);
INFO/EAS_AF dan INFO/AF cocok dengan hitung ulang tanpa satu pun perbedaan keputusan langka (`maf_validation_REAL_2026-11-24`, check1).
"|z| > 1,96" = uji dua proporsi kasar pada ALT AF. Ini aproksimasi normal; pada hitungan alel kecil hasilnya hanya indikatif.

### 3a. Jendela MAF 1000G ∈ [0,005; 0,02]

| Tier / ref | n | Median selisih | Rerata | q05 … q95 | Fraksi negatif | \|z\| > 1,96 |
|---|---|---|---|---|---|---|
| EAS / EAS | 25.487 | −0,00118 | +0,00031 | −0,0091 … +0,0116 | 58,9% | 21,4% |
| JPT / EAS | 17.834 | −0,00105 | +0,00051 | −0,0096 … +0,0115 | 58,0% | 21,2% |
| ALL / global | 80.733 | −0,00117 | −0,00019 | −0,0085 … +0,0117 | 67,0% | 43,6% |
| EAS / global | 16.556 | −0,00434 | −0,00233 | −0,0126 … +0,0123 | 74,8% | 79,0% |

### 3b. Kalibrasi per bin MAF 1000G (EAS tier, referensi EAS)

| Bin MAF 1000G EAS | n | Median 1000G | Median gnomAD | Rerata 1000G | Rerata gnomAD | Langka di gnomAD | \|z\| > 1,96 |
|---|---|---|---|---|---|---|---|
| (0; 0,001] | 55.158 | 0,00099 | 0,00064 | 0,00099 | 0,00102 | 99,7% | 1,4% |
| (0,001; 0,0025] | 18.654 | 0,00198 | 0,00128 | 0,00198 | 0,00209 | 98,8% | 2,5% |
| (0,0025; 0,005) | 21.084 | 0,00397 | 0,00256 | 0,00371 | 0,00377 | 94,6% | 14,0% |
| [0,005; 0,01) | 13.473 | 0,00694 | 0,00641 | 0,00761 | 0,00793 | **74,1%** | 22,7% |
| [0,01; 0,02] | 12.014 | 0,01389 | 0,01348 | 0,01467 | 0,01498 | **31,5%** | 20,0% |
| (0,02; 0,05] | 15.325 | 0,03175 | 0,03153 | 0,03305 | 0,03386 | 3,1% | 17,9% |
| (0,05; 0,5] | 75.493 | 0,22024 | 0,21484 | 0,24013 | 0,23555 | 0,7% | 19,6% |

Tabel yang sama untuk ALL / global (JSON `paired_genomes_usable.ALL.glob.calibration_by_1000G_MAF_bin`):
bin [0,005; 0,01) 83,9% tetap langka; bin [0,01; 0,02] 30,6% menjadi langka; \|z\| > 1,96 antara 20% dan 81% per bin.
Per bin AN gnomAD (jendela): pada AN_eas < 1.000 (317 lokus) median selisih +0,0070 dan \|z\| > 1,96 59%;
pada AN_eas 1.500–2.000 (24.296 lokus) −0,0012 dan 20%.

### 3c. Bacaan

- **Referensi EAS (A1):** dekat ambang, gnomAD rata-rata hampir sama dengan 1000G (rerata +0,0003; median −0,0012, 59% negatif).
  Perpindahan kelas langka terjadi **dua arah dalam jumlah hampir sama** (4,64% vs 4,66%, selisih bersih −231 pada EAS).
  Ukuran pool hampir tidak berubah, tetapi sekitar 9.800 lokus usable bertukar kelas.
- Fraksi \|z\| > 1,96 (±21%) jauh di atas 5% yang diharapkan bila hanya ada variasi sampling binomial.
  Jadi sebaran selisih lebih besar daripada yang dijelaskan model sampling kasar ini. Penyebabnya tidak diisolasi:
  - aproksimasi z yang buruk pada hitungan kecil;
  - perbedaan pemanggilan/QC atau komposisi subpopulasi EAS;
  - kesalahan di salah satu sumber.
- **Referensi global (A2):** gnomAD **sistematis lebih rendah** dekat 1%: 67% negatif pada ALL, 75% pada EAS.
  Perpindahan didominasi arah tidak langka → langka (8,16% vs 1,93% pada ALL; selisih bersih +3.664).
  Hipotesis (belum diuji): komposisi leluhur "global" 1000G (26 populasi) berbeda dari gnomAD v2.1.1 genomes [PERLU VERIFIKASI komposisi].
  Artinya, A2 bergantung pada populasi referensi mana yang disebut "global".
- **Ini bukan uji bias yang sah terhadap kebenaran.** Kedua sumber sama-sama estimasi. Tidak ada frekuensi "benar" yang menjadi pembanding,
  dan lokus `external_unknown` tidak masuk analisis ini.

## 4. Panel dan |x_i|: baseline vs drop vs PASS-only

**Aturan panel** sama dengan WP1/v1 dan **belum aturan final G-b**:
- Pilih L lokus secara acak dari pool dengan `random.Random(f"{seed}-{key}-{L}-{r}")`, seed 42, 5 repeat.
- Alel carrier = alel minor menurut 1000G (seperti A1/A2).
- Carrier = memiliki ≥ 1 salinan alel carrier.

Tiga varian:
- **baseline** = panel WP1 dari pool A1/A2. Lokus `external_unknown` tetap ada dan diberi label (keputusan Q14).
- **drop** = panel baseline yang sama, lokus `external_unknown`-nya dibuang. Analisis berpasangan per orang dengan orientasi sama; L' < L.
- **pass_only** = panel acak baru berukuran L dari pool yang dibatasi ke lokus `usable_PASS` (kunci seed `…_usable`).

Rentang median antar-repeat / maksimum dari semua repeat / rentang vektor kosong per repeat. w_max = 500; **tidak ada vektor > w_max** di panel mana pun.

| Tier / pool | L | Lokus external_unknown di baseline | baseline | drop (L' = 2.181–4.851) | pass_only |
|---|---|---|---|---|---|
| JPT A1 | 4096 | 1.784–1.865 (43,6–45,5%) | 60,5–63 / 93 / 0 | 35–38 / 66 / 0 | 67–69 / 117 / 0 |
| JPT A1 | 8192 | 3.615–3.722 (44,1–45,4%) | 123–125 / 198 / 0 | 74–75 / 128 / 0 | 134–137 / 210 / 0 |
| EAS A1 | 4096 | 1.790–1.915 (43,7–46,8%) | 15–16 / 42 / 0 | 10–11 / 38 / 0 | 19–20 / 57 / 0 |
| EAS A1 | 8192 | 3.629–3.758 (44,3–45,9%) | 32 / 84 / 0 | 21–22 / 66 / 0 | 39–40 / 115 / 0 |
| ALL A2 | 4096 | 1.684–1.716 (41,1–41,9%) | 6–7 / 36 / 8–17 | 5 / 35 / 33–43 | 8–9 / 49 / 2–9 |
| ALL A2 | 8192 | 3.341–3.424 (40,8–41,8%) | 12 / 68 / 0–1 | 10 / 64 / 0–3 | 16 / 91 / 0–1 |

Pasangan lain (JPT/EAS A2, ALL A1) ada di JSON `panel_rows`. Maksimum tertinggi di semua 180 panel: 299 (JPT A2 pass_only L = 8192).

**Berpasangan (baseline − drop = carrier `external_unknown` per orang), median per repeat:**
- JPT A1: L = 4096 → 23–25; L = 8192 → 47,5–51 (maks 81).
- EAS A1: L = 4096 → 4–5; L = 8192 → 9–10.
- ALL A2: L = 4096 → 1; L = 8192 → 2.

Jika dibandingkan dengan median baseline, lokus `external_unknown` menyumbang kira-kira 40% (JPT), 30% (EAS) dan 15–17% (ALL) |x_i| seorang.
Ini rasio dua median, bukan median rasio.
Membuang lokus itu membuat sebagian orang ALL menjadi vektor kosong: 16–28 orang per repeat untuk ALL A2 L = 4096, 0–3 untuk L = 8192.
Di JPT/EAS tidak ada.

**Bacaan:**
- **pass_only** (definisi langka dan orientasi tetap 1000G, hanya lokus usable) memberi median |x_i| sekitar 1,1–1,3× baseline.
  Pada ALL A2 L = 4096 rasionya sampai ±1,5×, karena median berupa bilangan bulat kecil.
- Kenaikan ini **jauh lebih kecil** daripada kenaikan ±1,6–2,6× pada panel E1/E2 v1, di mana definisi langka dan alel carrier ditentukan oleh gnomAD.
- Kepadatan carrier per lokus pada lokus `external_unknown` sedikit lebih rendah daripada lokus usable.
  Contoh JPT A1 L = 8192: ±49 carrier per orang pada ±3.670 lokus vs ±74 pada ±4.520 lokus.
- Ini konsisten dengan, tetapi tidak membuktikan, bahwa lokus `external_unknown` lebih banyak berisi salinan tunggal.
- Perbedaan |x_i| antar panel tetap **tidak kausal**. Panel pass_only memakai lokus lain dan seed lain. Hanya varian drop yang berpasangan.
- Untuk Guard 2: maksimum di atas adalah maksimum panel yang diuji, bukan batas untuk panel lain, kueri, atau data setelah spike-in.

## 5. Kesimpulan untuk G-a (usulan, menunggu @avip)

1. Usulan sementara tetap: **JPT/EAS → A1, ALL → A2 (chr22)**, baseline dengan label `external_unknown` (Q14), dan gnomAD sebagai sensitivitas.
   Hasil v2 tidak menunjukkan A1/A2 tidak bias atau optimal.
2. Untuk A1 (EAS) dekat 1%: tidak ada pergeseran bersih yang jelas, tetapi ±4,6% lokus usable bertukar kelas ke tiap arah,
   dengan sebaran lebih besar daripada model sampling kasar. Ambang 1% pada sampel ±1.000–1.560 alel tidak stabil per lokus.
3. Untuk A2 (global): gnomAD memberi frekuensi lebih rendah secara sistematis dekat 1%.
   Mengganti referensi global akan **menambah** lokus langka (bersih +3.664 pada ALL usable).
   Ini perlu disebut di naskah bila ALL → A2 dipakai.
4. Dalam baseline, ±41–45% lokus panel adalah `external_unknown`, dan lokus itu menyumbang ±15–40% |x_i| per orang (tergantung tier).
   Analisis sensitivitas PASS-only harus dilaporkan berdampingan. Guard 1 diperlukan untuk ALL bila lokus itu dibuang.

## 6. Perubahan dari v1 (dan addendum v1)

| Hal | v1 / addendum v1 | v2 |
|---|---|---|
| CHROM/build | Tidak dicek kode (KRITIS 1) | Dicek keras: 0 record CHROM ≠ 22, contig 22 = 51.304.566 bp, assembly b37 / gnomAD_GRCh37, 1000G hs37d5 |
| Duplikat | 1000G: yang terakhir menang; gnomAD: yang pertama | Dihitung dan diberi status sendiri; hasilnya 0 di kedua sisi, jadi tidak ada angka v1 yang berubah (12/12 baris status identik) |
| Kategori status | Addendum: tabel kategori untuk 3 pool | Semua tier × pool × (genomes, exomes, gabungan) × (EAS, global) di JSON |
| Arah perubahan status | Satu arah (langka → tidak langka) | Dua arah: tidak langka → langka 4,1–8,2% lokus usable; untuk referensi global arah ini dominan (bersih +), untuk EAS seimbang |
| Dekat 1% | Addendum: "belum dihitung"; korelasi ≠ uji bias | Dihitung (§3). EAS: median −0,0012, sebaran > model sampling. Global: pergeseran sistematis ke bawah |
| Penyebab |x_i| lebih besar | Addendum: hipotesis "lokus salinan tunggal dibuang", tidak terisolasi | Analisis berpasangan tidak mendukung hipotesis itu sebagai penjelasan utama kenaikan ±2× v1. Dengan orientasi 1000G, PASS-only hanya ±1,1–1,3×. Bagian terbesar kenaikan v1 terjadi bersamaan dengan pergantian definisi frekuensi/alel carrier (E1/E2). Tetap tidak kausal |
| Lokus tanpa frekuensi | Usulan `external_unknown` | Diterapkan (keputusan Q14); kontribusinya ke |x_i| diukur berpasangan |

Pernyataan addendum v1 tetap berlaku:
- Korelasi (Pearson 0,9925) adalah konsistensi deskriptif, bukan uji bias.
- `not_found` ≠ AF 0, bukan juga bukti panggilan palsu.
- Independensi sampel gnomAD–1000G belum diketahui.

## 7. Batas dan hal yang tidak diklaim

- **Tidak ditemukan ≠ AF 0.** VCF situs hanya memuat varian yang teramati. `not_found` bisa berasal dari banyak hal:
  - tidak teramati, cakupan/callability, QC;
  - representasi varian, build;
  - kesalahan di salah satu sumber.
- **Korelasi atau selisih kecil ≠ uji bias**; tidak ada standar emas.
- **Overlap sampel 1000G–gnomAD v2.1.1 [PERLU VERIFIKASI]**: gnomAD adalah referensi berbeda yang independensi sampelnya belum diketahui.
- **Lisensi CC0 [PERLU VERIFIKASI]** untuk versi syarat yang berlaku pada berkas v2.1.1 (lihat addendum v1 §5). Larangan re-identifikasi tetap berlaku.
- Ukuran gnomAD EAS ±780 genom (median AN_eas 1.558/2, addendum v1 §5).
- Hanya chr22, SNP biallelic, kecocokan tepat (CHROM, POS, REF, ALT) tanpa normalisasi. Basa REF tidak dicek terhadap FASTA.
- Uji z hanya aproksimasi. Bin AN gnomAD untuk EAS tidak punya lokus dengan AN ≥ 2.000.
- Aturan panel masih acak (bukan G-b). |q| dan spike-in belum diukur. Efek pada ROC belum diukur.
- Sitasi gnomAD v2.1.1 belum ada di `CLAUDE.md` §4 [PERLU VERIFIKASI].

## 8. Verifikasi ulang

```bash
# run penuh (±6,5 menit, ±1 GB RAM), dari root repo
python3 -I experiments/scripts/maf_external_reference_check_v2.py \
  --vcf data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz \
  --panel data/reference/integrated_call_samples_v3.20130502.ALL.panel \
  --gnomad-genomes data/raw/gnomad_v2.1.1_2026-11-24/gnomad.genomes.r2.1.1.sites.22.vcf.bgz \
  --gnomad-exomes  data/raw/gnomad_v2.1.1_2026-11-24/gnomad.exomes.r2.1.1.sites.22.vcf.bgz \
  --wp1-dir experiments/results/wp1_maf_REAL_2026-11-15 \
  --v1-json experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL.json \
  --outdir <folder baru>
# tabel kunci
python3 -I experiments/scripts/maf_external_reference_v2_summary.py <folder>/maf_external_reference_v2_REAL.json
```

Hasil yang diharapkan: `baseline panels vs WP1: 60/60` dan `replication vs v1 status counts: 12/12`.
