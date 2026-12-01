# Uji validitas definisi MAF — REAL (24 Nov 2026)

**Label: REAL.** Data: `data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz` (dibaca saja),
panel `data/reference/integrated_call_samples_v3.20130502.ALL.panel` (JPT 104, EAS 504, ALL 2.504).
Skrip: `experiments/scripts/maf_validation_check.py` (numpy, dua lintasan gzip; tidak menanam signature, tidak mengekspor matriks).
Data mesin: `maf_validation_REAL.json` (folder ini). Transkrip: `process_log/01_maf_validation_check.txt`;
PNG: `experiments/figures/process_log_2026-11-24/01_maf_validation_check_v1_2026-11-24.png`.
Waktu jalan (diukur `/usr/bin/time -v`): **2:19** (wall clock) untuk kedua lintasan dan ketiga tier; memori puncak ±788 MB.
Untuk tujuan gerbang **G-a** (definisi MAF). Lingkup: SNP biallelic saja (1.055.454 dari 1.103.547 record), sama seperti WP1.

## 0. Penjaga replikasi: pool dan panel WP1 dibangun ulang persis

Pool keempat filter dan panel acak WP1 (seed yang sama, `random.Random(f"{seed}-{key}-{L}-{r}")`) dibangun ulang dari
statistik per lokus, lalu |x_i| dihitung ulang dari genotipe pada lintasan kedua. Hasilnya dibandingkan dengan
`experiments/results/wp1_maf_REAL_2026-11-15/vcf_{jpt,eas,all}_filter_measure.json` pada kolom
pool_size, min, median, mean, max, empty, gt_wmax:

**120 / 120 baris identik** (3 tier × 4 filter × 2 L × 5 repeat). Jadi semua uji di bawah berlaku untuk pool yang
benar-benar dipakai WP1. Tidak ada genotipe nonstandar (0 panggilan selain `a|b` dengan a, b ∈ {0,1}).

## 1. INFO vs hitung ulang dari genotipe

| Uji | Lokus | Cocok | Selisih maks | Di luar pembulatan | Keputusan "langka" berbeda |
|---|---|---|---|---|---|
| INFO/AC vs AC ALT dihitung dari 2.504 sampel | 1.055.454 | 1.055.454 (persis) | 0 | 0 | — |
| INFO/AN vs 2 × 2.504 | 1.055.454 | 1.055.454 (persis) | 0 | 0 | — |
| INFO/AF vs AF dari 2.504 sampel (ALL) | 1.055.454 | semua | 4,98 × 10⁻⁷ | 0 | 0 |
| INFO/EAS_AF vs AF dari 504 sampel EAS | 1.055.454 | semua | 4,92 × 10⁻⁵ | 0 | 0 |

Toleransi = setengah satuan desimal terakhir yang dicetak (AF dicetak sampai 9 desimal, EAS_AF sampai 4 desimal).
**Kesimpulan:** `INFO/AF` dihitung dari 2.504 sampel 1000G yang sama dengan tier ALL, dan `INFO/EAS_AF` dari 504 sampel
EAS yang sama dengan tier EAS. Keduanya **bukan referensi eksternal independen**. Untuk JPT, EAS_AF memuat 104 sampel JPT
itu sendiri (JPT ⊂ EAS), jadi juga tidak independen; hanya lebih besar.

## 2. Identitas pool (daftar lokus, bukan hanya jumlah)

Kunci lokus = indeks record + POS:REF:ALT (0 kunci POS:REF:ALT ganda di antara SNP biallelic).

| Tier | Pembanding | \|A\| | \|B\| | \|A ∩ B\| | A \ B | B \ A | Himpunan identik? |
|---|---|---|---|---|---|---|---|
| JPT | A1 vs B | 51.673 | 51.056 | 44.445 | 7.228 | 6.611 | tidak |
| JPT | A2 vs B | 56.571 | 51.056 | 43.870 | 12.701 | 7.186 | tidak |
| JPT | A1 vs A2 | 51.673 | 56.571 | 46.851 | 4.822 | 9.720 | tidak |
| EAS | **A1 vs B** | 198.241 | 198.241 | 198.241 | 0 | 0 | **ya** |
| EAS | A2 vs B | 190.983 | 198.241 | 179.492 | 11.491 | 18.749 | tidak |
| EAS | A1 vs A2 | 198.241 | 190.983 | 179.492 | 18.749 | 11.491 | tidak |
| ALL | A1 vs B | 945.245 | 880.724 | 869.233 | 76.012 | 11.491 | tidak |
| ALL | **A2 vs B** | 880.724 | 880.724 | 880.724 | 0 | 0 | **ya** |
| ALL | A1 vs A2 | 945.245 | 880.724 | 869.233 | 76.012 | 11.491 | tidak |

Penyebab setiap selisih (dihitung, bukan diasumsikan):
- **JPT A1 \ B (7.228):** semuanya MAF dalam JPT ≥ 1% (langka di EAS, tetapi ≥ 3 salinan di 208 haplotipe JPT).
- **JPT B \ A1 (6.611):** semuanya EAS_AF ≥ 1% (1–2 salinan di JPT, tetapi tidak langka di EAS).
- Pola sama untuk JPT A2 vs B (12.701 / 7.186), EAS A2 vs B (11.491 / 18.749), ALL A1 vs B (76.012 / 11.491).

**Kesimpulan:** "A1 = B di EAS" dan "A2 = B di ALL" kini terbukti pada tingkat **daftar lokus**, bukan hanya jumlah
(menjawab REV3 PENTING 5). Penyebabnya adalah uji 1: frekuensi INFO dihitung dari sampel tier itu sendiri. Di JPT,
A1 dan B hanya beririsan 44.445 lokus (86% dari A1).

## 3. AF vs MAF (alel minor = REF)

SNP biallelic dengan INFO/AF > 0,5: **23.615** (AF = 0,5 tepat: 15); dengan EAS_AF > 0,5: **27.032** (= 0,5: 64).
WP1 menangani ini dengan benar: frekuensi alel minor = min(AF, 1 − AF), dan **carrier = pembawa alel minor**
(alel REF bila AF > 0,5). Lokus AF = 0,5 tepat tidak pernah lolos (min = 0,5 ≥ 0,01).

| Tier | Filter | Pool | Carrier = REF | Carrier = ALT | Carrier ≠ alel minor dalam tier |
|---|---|---|---|---|---|
| JPT | A1 | 51.673 | 228 | 51.445 | 0 |
| JPT | A2 | 56.571 | 54 | 56.517 | 0 |
| JPT | B | 51.056 | 467 | 50.589 | 0 |
| EAS | A1 | 198.241 | 1.527 | 196.714 | 0 |
| EAS | A2 | 190.983 | 108 | 190.875 | 0 |
| ALL | A1 | 945.245 | 2.556 | 942.689 | 2 |
| ALL | A2 | 880.724 | 525 | 880.199 | 0 |

(C: JPT 686, EAS 2.015, ALL 832 lokus carrier = REF.) Jadi ±0,06–1,1% lokus pool memakai REF sebagai alel carrier (terendah ALL A2 0,06%, tertinggi JPT C 1,1%).
Ini perlu ditulis di metode ("carrier = pembawa alel minor menurut frekuensi referensi"), karena "1 = 0/1 atau 1/1"
hanya benar bila alel minor = ALT. Pada lokus carrier = REF, `1` berarti genotipe 0/0 atau 0/1.

## 4. Resolusi: distribusi MAC lokus terpilih

MAC = jumlah salinan alel carrier di tier itu. Panel = panel WP1 repeat 0 (L = 8192); pool memberi angka hampir sama.

| Tier | Filter | MAC = 1 | MAC = 2 | 3–4 | 5–10 | 11–50 | > 50 |
|---|---|---|---|---|---|---|---|
| JPT | **A1** (panel 8192) | **69,8%** | **16,3%** | 10,1% | 3,9% | 0 | 0 |
| JPT | A2 (panel 8192) | 63,1% | 14,8% | 11,6% | 9,0% | 1,6% | 0 |
| JPT | B (panel 8192) | 77,5% | 22,6% | 0 | 0 | 0 | 0 |
| EAS | **A1** (panel 8192) | **65,3%** | **13,9%** | 10,8% | 10,0% | 0 | 0 |
| EAS | A2 (panel 8192) | 63,7% | 13,7% | 9,1% | 7,7% | 5,8% | 0 |
| ALL | A1 (panel 8192) | 48,7% | 12,6% | 9,5% | 10,2% | 11,6% | 7,5% |
| ALL | **A2** (panel 8192) | **51,6%** | **13,2%** | 11,1% | 10,5% | 13,6% | 0 |

Angka pool (seluruh pool, bukan panel): JPT A1 singleton 70,5% / doubleton 15,5%; EAS A1 65,4% / 14,2%;
ALL A2 51,5% / 13,8%. Rincian semua filter, L dan repeat: `maf_validation_REAL.json`, kunci `check4_mac_distribution`.

Arti untuk riset:
- **JPT dengan A1:** ±86% slot panel hanya dibawa oleh 1–2 orang JPT. Lokus singleton (±70%) **tidak pernah** menjadi
  varian bersama antara dua orang asli; ia hanya menambah |x_i|. Irisan latar antar-orang datang dari ±30% lokus sisanya.
  Ini sifat data varian langka, bukan bug, tetapi mempengaruhi seberapa sulit soal spike-in.
- **ALL dengan A1 tidak cocok:** 7,5% slot panel punya > 50 salinan di ALL (langka di EAS, umum di populasi lain).
  Ini mendukung usulan ALL → A2.
- JPT dengan B tidak bisa melihat resolusi di atas 2 salinan (maks 2 dari 208 haplotipe), sesuai `CLAUDE.md` §3B.

## 5. Keterbatasan dan usulan cek eksternal (TIDAK dijalankan)

Tidak ada unduhan baru. Cek eksternal yang diusulkan (butuh izin @avip):
- **gnomAD v2.1.1 (GRCh37) chr22**: AF populasi `eas` sebagai referensi independen dari 1000G. Berkas VCF exome dan genome
  per kromosom; perkiraan ukuran chr22 genome **±5–10 GB**, exome **±0,5–1 GB** [PERLU VERIFIKASI ukuran pasti sebelum unduh].
  Catatan: gnomAD v2 memuat sebagian sampel 1000G, jadi tidak sepenuhnya independen [PERLU VERIFIKASI].
- **ToMMo jMorp 54KJPN**: frekuensi alel Jepang (GRCh38; perlu liftover ke GRCh37 atau pemetaan rsID). Akses dan syarat
  unduh [PERLU VERIFIKASI]; perkiraan ukuran berkas frekuensi chr22 **±0,1–1 GB** [PERLU VERIFIKASI].
- Uji yang akan dijalankan dengan referensi eksternal: irisan pool A1 vs pool gnomAD-EAS/54KJPN < 1%, dan distribusi MAC yang sama.

Keterbatasan lain: hanya chr22; hanya SNP biallelic; panel acak (aturan panel L final belum ada); |q| belum diukur.

## 6. Kesimpulan untuk G-a

1. A1 dan A2 **dapat direplikasi persis** dan implementasinya benar (alel minor = REF ditangani).
2. A1/A2 **bukan referensi eksternal independen**: EAS_AF dan AF dihitung dari sampel 1000G yang sama (uji 1).
   Karena itu A1 ≡ B di EAS dan A2 ≡ B di ALL, kini terbukti per lokus (uji 2).
3. Untuk **JPT**, A1 tetap berbeda dari B (irisan 86%) dan memberi resolusi lebih baik (MAC 3–10 tersedia, 14% slot),
   karena frekuensinya diukur pada 1.008 haplotipe EAS, bukan 208 haplotipe JPT.
4. Usulan G-a **tetap dapat dipertahankan** (JPT/EAS → A1, ALL → A2) dengan rumusan jujur: "frekuensi alel pada
   populasi referensi 1000G yang bertumpang tindih (EAS 504 / global 2.504), dihitung dari sampel yang sama; bukan
   referensi independen". Bila reviewer menuntut referensi independen, jalankan cek eksternal §5.
