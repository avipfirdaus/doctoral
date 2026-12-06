# LEAK1 — Kebocoran C1 single-key ke RS pemegang kunci, diukur pada data kita (2026-12-06)

**Label data:** latar = **REAL** (vektor pembawa 1000G chr22, WP1b); baris kasus spike-in ClinVar PLA2G6 = **SYNTHETIC**;
kueri dari individu non-kasus = **REAL**. Konfigurasi WP4a utama `PLA2G6_M4_m2_p100`, seed 0. Bukan data klinis.

**Status klaim:** serangan ini **sudah diketahui** (REV16-M2, `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`;
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3a). Ini **bukan klaim baru**. Di C1 ditulis sebagai
**keterbatasan C1 single-key**, yang ditutup di J1 (3-of-3 + Enc2Share + MPC, tidak ada pihak yang mendekripsi Z_i atau |q|).

- Skrip: `experiments/scripts/leak1_c1_keyholder_leakage.py` (sha256 `1b64e162d0253efe71ae6bbf2591439c5348717ad2a58a3ec61e3ae39f83de53`),
  cek integritas `experiments/scripts/leak1_integrity_check.py` (sha256 `7cec054110e9e93cba14854c727b2e4ab1dc20886c37bc25563320511ccc9bbb`).
- Lingkungan: Python 3.12.3, numpy 1.26.4, scipy 1.11.4 (`scipy.optimize.milp` = HiGHS, Python sistem; tidak ada paket baru yang dipasang).
  Satu thread, `nice -n 19`. Wall time 445,9 s. **Bukan benchmark latensi**; tidak ada waktu yang dilaporkan sebagai hasil.
- Data mentah: `…_per_query.csv.gz` (1.500 baris: satu baris per kueri × DB penyerang, semua hitungan per metode),
  `…_per_query_loci.jsonl.gz` (DB `full`, `H1`, `wp4_test_bfv`: supp(q), d_j tiap lokus q, lokus q_j = 1 yang pulih per metode,
  baris DB, dan vektor c lengkap), `…_summary.csv`, `….json` (metadata, SHA-256 input, rank, ringkasan).
- Proses: `experiments/figures/process_log_2026-12-06/13_leak1_selftest_SYNTHETIC_v1_2026-12-06.png`, `14_leak1_run_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.png`,
  `15_leak1_integrity_v1_2026-12-06.png` (transkrip `.txt` di `process_log/`).

## 1. Model penyerang dan metode

RS memegang sk dan basis datanya sendiri X_D, tahu τ = a/b (publik), dan mendekripsi slot 0 dari ⟦Z_i⟧ untuk **semua** rekam i dari **satu** kueri q.
Z_i = (a+b)·c_i − a(|q| + |x_i|), dengan c_i = ⟨q, x_i⟩. Individu kueri **tidak** ada di X_D (pasien klinisi di RS lain).

1. |q| = max_i(−Z_i/a − |x_i|) (sama persis bila ada rekam dengan c_i = 0). Kebijakan C1 juga mendekripsi |q| hasil hitung ulang.
2. c_i = (Z_i + a(|q| + |x_i|)) / (a+b), eksak untuk semua i.
3. Pemulihan q ∈ {0,1}^L dari X_D q = c dan Σq = |q|:
   - **(a) zero-row peeling:** rekam dengan c_i = 0 membuktikan q_j = 0 di supp(x_i); lalu satu putaran: rekam yang sisa kandidatnya tepat c_i membuktikan semuanya = 1.
   - **(b) peeling + irisan:** propagasi sampai titik tetap. Residu r_i = c_i − (#satu terbukti di supp(x_i)); r_i = 0 → kandidat sisa = 0; r_i = #kandidat → semua 1;
     ditambah kardinalitas global |q|.
   - **(c) ILP biner eksak** (HiGHS, `mip_rel_gap = 0`, batas 60 s per MILP): setelah (b), kolom dengan pola identik di X_D digabung (tidak terbedakan),
     plus satu agregat untuk kolom yang tidak ada di X_D. Lokus dihitung "terbukti" hanya bila nilainya sama di **setiap** solusi biner.
     MILP yang kena batas waktu tanpa bukti optimal membuat kelasnya "belum diputuskan" dan **tidak dihitung** (jadi angka (c) = batas bawah di sel bertanda timeout).
   - Slot cadangan UNUSED (m_j = 0) dianggap 0 karena cek biner (REV17 M1) dan dikeluarkan dari penyebut.
4. **Soundness** diperiksa untuk setiap kueri dan metode: setiap nilai yang "terbukti" harus sama dengan q_j sebenarnya (assert; tidak pernah gagal).
   Self-test SYNTHETIC: 200/200 instans kecil, himpunan lokus terbukti ILP = hasil brute force atas semua q biner yang konsisten.

**Kueri:** semua kasus uji seed 0 per tier (10, SYNTHETIC) dan 50 individu non-kasus REAL per tier (dipilih dengan `np.random.default_rng(20261206 + 1000·indeks tier)`
dari sampel yang ada di kedua L, jadi individu sama untuk L = 4096 dan 8192).
**DB penyerang:** `penuh` = semua baris tier kecuali kueri; `1 RS dari 3` = partisi tetap H1/H2/H3 menurut ID sampel (seed 20261206 + 1000·indeks tier + 1),
setiap RS diserang terpisah lalu dirata-ratakan; `split uji WP4` = baris uji seed 0 seperti WP4, dengan **Z hasil dekripsi BFV WP4 v4** (bukan plaintext).

**τ:** τ primer WP4 per tier × L (Youden, seed 0) untuk t = 1032193 dan t = 65537 (dari `manifest_SYNTHETIC.json`). Pemulihan c identik di kedua t (diperiksa per kueri),
jadi peeling/ILP dijalankan sekali. Guard 2 terpenuhi untuk semua Z yang dihitung.

## 2. Hasil

### 2a. Kebocoran yang tidak bergantung pada data
- **c_i pulih eksak untuk 100% rekam di 1.500/1.500 serangan**, di kedua t, termasuk 31.110 pasangan yang memakai Z hasil dekripsi BFV WP4 v4
  (Z dekripsi = Z plaintext pada 31.110/31.110 pasangan).
- **|q| pulih dari max_i(−Z_i/a − |x_i|) pada 1.500/1.500 serangan** (selalu ada rekam dengan c_i = 0, termasuk DB 1 RS JPT dengan N = 34).

### 2b. Pemulihan q per tier × L × DB × jenis kueri

Kolom persen adalah agregat (jumlah lokus terbukti / jumlah lokus) atas semua kueri di sel itu. "q_j = 1 pulih" = dari semua alel kueri, termasuk yang tidak ada
di DB penyerang (d = 0, tidak mungkin pulih). "q_j=1 di lokus polimorfik DB" = plafon untuk metode apa pun. d = jumlah pembawa lokus di DB penyerang.
"Signature" = 2 lokus PLA2G6 SYNTHETIC milik kueri kasus. "Pulih penuh: lokus polimorfik" = semua lokus yang polimorfik di DB terbukti; "semua" = seluruh panel aktif.
a / b / c = metode (a) zero-row, (b) peeling + irisan, (c) ILP.

| Tier | L | Kueri | DB penyerang | N_DB | #kueri | median \|q\| | \|q\| dari max | c_i eksak | q_j=1 di lokus polimorfik DB | Terbukti 0 (polimorfik DB) a / b / c | Terbukti 0 (semua lokus aktif) c | q_j=1 pulih a / b / c | q_j=1 pulih d≥2 (c) | q_j=1 pulih d=1 (c) | Signature pulih (c) | Kueri pulih penuh: lokus polimorfik / semua (c) | MILP timeout |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | case_SYNTHETIC | penuh (N tier) | 103,0 | 10 | 73,5 | 100,0% | ya | 56,6% | 49,0 / 49,0 / 49,0% | 49,0% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| JPT | 4096 | case_SYNTHETIC | 1 RS dari 3 (H1–H3) | 34,3 | 30 | 73,5 | 100,0% | ya | 33,8% | 43,9 / 43,9 / 43,9% | 18,8% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| JPT | 4096 | case_SYNTHETIC | split uji WP4, Z dekripsi BFV | 51,0 | 10 | 73,5 | 100,0% | ya | 44,4% | 42,3 / 42,3 / 42,3% | 25,1% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| JPT | 4096 | noncase_REAL | penuh (N tier) | 103,0 | 50 | 61,5 | 100,0% | ya | 53,9% | 59,3 / 59,3 / 59,3% | 59,3% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| JPT | 4096 | noncase_REAL | 1 RS dari 3 (H1–H3) | 34,3 | 150 | 61,5 | 100,0% | ya | 31,4% | 54,6 / 54,6 / 54,6% | 23,4% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| JPT | 8192 | case_SYNTHETIC | penuh (N tier) | 103,0 | 10 | 145,5 | 100,0% | ya | 55,4% | 27,2 / 27,2 / 27,2% | 27,2% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| JPT | 8192 | case_SYNTHETIC | 1 RS dari 3 (H1–H3) | 34,3 | 30 | 145,5 | 100,0% | ya | 33,0% | 22,9 / 22,9 / 22,9% | 9,8% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| JPT | 8192 | case_SYNTHETIC | split uji WP4, Z dekripsi BFV | 51,0 | 10 | 145,5 | 100,0% | ya | 44,0% | 19,7 / 19,7 / 19,7% | 11,8% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| JPT | 8192 | noncase_REAL | penuh (N tier) | 103,0 | 50 | 127,5 | 100,0% | ya | 55,0% | 36,1 / 36,1 / 36,1% | 36,1% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| JPT | 8192 | noncase_REAL | 1 RS dari 3 (H1–H3) | 34,3 | 150 | 127,5 | 100,0% | ya | 32,0% | 31,4 / 31,4 / 31,4% | 13,4% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| EAS | 4096 | case_SYNTHETIC | penuh (N tier) | 503,0 | 10 | 16,5 | 100,0% | ya | 70,7% | 92,4 / 93,7 / 96,2% | 96,2% | 6,5 / 6,5 / 21,7% | 38,1% | 0,0% | 80,0% | 0,0% / 0,0% | 1 |
| EAS | 4096 | case_SYNTHETIC | 1 RS dari 3 (H1–H3) | 167,7 | 30 | 16,5 | 100,0% | ya | 51,6% | 91,6 / 91,6 / 92,1% | 43,1% | 0,0 / 0,0 / 1,4% | 4,6% | 0,0% | 5,0% | 0,0% / 0,0% | 0 |
| EAS | 4096 | case_SYNTHETIC | split uji WP4, Z dekripsi BFV | 253,0 | 10 | 16,5 | 100,0% | ya | 65,2% | 91,6 / 93,1 / 94,2% | 63,1% | 5,4 / 5,4 / 10,3% | 23,5% | 0,0% | 65,0% | 0,0% / 0,0% | 0 |
| EAS | 4096 | noncase_REAL | penuh (N tier) | 503,0 | 50 | 15,0 | 100,0% | ya | 67,4% | 94,9 / 95,1 / 96,8% | 96,8% | 2,3 / 2,3 / 15,2% | 27,8% | 3,4% | n/a | 0,0% / 0,0% | 7 |
| EAS | 4096 | noncase_REAL | 1 RS dari 3 (H1–H3) | 167,7 | 150 | 15,0 | 100,0% | ya | 46,1% | 94,2 / 94,2 / 94,2% | 44,1% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| EAS | 8192 | case_SYNTHETIC | penuh (N tier) | 503,0 | 10 | 31,5 | 100,0% | ya | 68,4% | 88,0 / 88,0 / 90,0% | 90,0% | 0,0 / 0,0 / 7,0% | 12,7% | 0,0% | 35,0% | 0,0% / 0,0% | 0 |
| EAS | 8192 | case_SYNTHETIC | 1 RS dari 3 (H1–H3) | 167,7 | 30 | 31,5 | 100,0% | ya | 50,5% | 86,6 / 86,6 / 86,7% | 40,4% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% / 0,0% | 0 |
| EAS | 8192 | case_SYNTHETIC | split uji WP4, Z dekripsi BFV | 253,0 | 10 | 31,5 | 100,0% | ya | 60,8% | 86,2 / 86,2 / 86,9% | 54,6% | 0,0 / 0,0 / 1,2% | 2,7% | 0,0% | 10,0% | 0,0% / 0,0% | 0 |
| EAS | 8192 | noncase_REAL | penuh (N tier) | 503,0 | 50 | 32,5 | 100,0% | ya | 67,4% | 90,2 / 90,2 / 90,9% | 90,9% | 0,0 / 0,0 / 1,8% | 3,2% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| EAS | 8192 | noncase_REAL | 1 RS dari 3 (H1–H3) | 167,7 | 150 | 32,5 | 100,0% | ya | 47,4% | 89,0 / 89,0 / 89,0% | 41,5% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | n/a | 0,0% / 0,0% | 0 |
| ALL | 4096 | case_SYNTHETIC | penuh (N tier) | 2477,0 | 10 | 10,0 | 100,0% | ya | 92,7% | 95,2 / 100,0 / 100,0% | 100,0% | 88,6 / 95,1 / 97,6% | 100,0% | 0,0% | 100,0% | 70,0% / 70,0% | 0 |
| ALL | 4096 | case_SYNTHETIC | 1 RS dari 3 (H1–H3) | 825,7 | 30 | 10,0 | 100,0% | ya | 89,4% | 94,5 / 98,6 / 99,8% | 67,1% | 47,4 / 58,5 / 76,7% | 92,4% | 17,2% | 63,3% | 26,7% / 10,0% | 0 |
| ALL | 4096 | case_SYNTHETIC | split uji WP4, Z dekripsi BFV | 1245,0 | 10 | 10,0 | 100,0% | ya | 91,9% | 94,6 / 99,7 / 100,0% | 81,8% | 75,6 / 80,5 / 88,6% | 99,1% | 0,0% | 100,0% | 60,0% / 30,0% | 0 |
| ALL | 4096 | noncase_REAL | penuh (N tier) | 2477,0 | 50 | 5,0 | 100,0% | ya | 87,9% | 97,5 / 100,0 / 100,0% | 100,0% | 81,1 / 93,2 / 97,3% | 100,0% | 52,6% | n/a | 82,0% / 82,0% | 0 |
| ALL | 4096 | noncase_REAL | 1 RS dari 3 (H1–H3) | 825,7 | 150 | 5,0 | 100,0% | ya | 80,0% | 97,3 / 99,4 / 99,9% | 66,9% | 47,3 / 56,0 / 68,2% | 92,9% | 25,8% | n/a | 48,0% / 16,7% | 0 |
| ALL | 8192 | case_SYNTHETIC | penuh (N tier) | 2502,0 | 10 | 15,0 | 100,0% | ya | 91,0% | 92,4 / 99,4 / 100,0% | 100,0% | 54,8 / 79,2 / 91,9% | 97,4% | 33,3% | 100,0% | 40,0% / 40,0% | 0 |
| ALL | 8192 | case_SYNTHETIC | 1 RS dari 3 (H1–H3) | 834,0 | 30 | 15,0 | 100,0% | ya | 86,3% | 91,3 / 92,2 / 98,8% | 54,9% | 7,7 / 8,0 / 58,8% | 74,0% | 8,0% | 30,0% | 3,3% / 0,0% | 0 |
| ALL | 8192 | case_SYNTHETIC | split uji WP4, Z dekripsi BFV | 1258,0 | 10 | 15,0 | 100,0% | ya | 88,2% | 91,9 / 94,0 / 99,5% | 68,8% | 19,0 / 20,4 / 74,7% | 87,7% | 12,5% | 65,0% | 10,0% / 0,0% | 0 |
| ALL | 8192 | noncase_REAL | penuh (N tier) | 2502,0 | 50 | 10,5 | 100,0% | ya | 88,2% | 95,2 / 99,8 / 100,0% | 100,0% | 63,9 / 75,9 / 86,3% | 96,1% | 19,1% | n/a | 36,0% / 36,0% | 0 |
| ALL | 8192 | noncase_REAL | 1 RS dari 3 (H1–H3) | 834,0 | 150 | 10,5 | 100,0% | ya | 80,5% | 94,7 / 95,7 / 99,4% | 58,8% | 14,8 / 15,6 / 57,5% | 78,7% | 6,9% | n/a | 11,3% / 4,0% | 2 |

**Timeout MILP:** EAS L = 4096 non-kasus DB penuh 7 MILP (71 kelas belum diputuskan), ALL L = 8192 non-kasus 1 RS 2 MILP (14 kelas), EAS L = 4096 kasus DB penuh 1 MILP (1 kelas).
Angka (c) di sel itu adalah batas bawah.

### 2c. Rank DB penyerang atas ℝ (informasi; baris kueri belum dikeluarkan)

| Tier | L | DB | N_DB | rank_R(X_DB) | rank/L | rerata \|x_i\| |
|---|---|---|---|---|---|---|
| JPT | 4096 | full | 104 | 104 | 2,5% | 61,5 |
| JPT | 4096 | H1 | 35 | 35 | 0,9% | 61,9 |
| JPT | 4096 | H2 | 35 | 35 | 0,9% | 61,1 |
| JPT | 4096 | H3 | 34 | 34 | 0,8% | 61,5 |
| JPT | 4096 | wp4_test_bfv | 52 | 52 | 1,3% | 62,6 |
| JPT | 8192 | full | 104 | 104 | 1,3% | 124,2 |
| JPT | 8192 | H1 | 35 | 35 | 0,4% | 126,3 |
| JPT | 8192 | H2 | 35 | 35 | 0,4% | 123,1 |
| JPT | 8192 | H3 | 34 | 34 | 0,4% | 123,1 |
| JPT | 8192 | wp4_test_bfv | 52 | 52 | 0,6% | 126,6 |
| EAS | 4096 | full | 504 | 504 | 12,3% | 16,0 |
| EAS | 4096 | H1 | 168 | 168 | 4,1% | 15,3 |
| EAS | 4096 | H2 | 168 | 168 | 4,1% | 16,3 |
| EAS | 4096 | H3 | 168 | 168 | 4,1% | 16,4 |
| EAS | 4096 | wp4_test_bfv | 254 | 254 | 6,2% | 16,0 |
| EAS | 8192 | full | 504 | 504 | 6,2% | 32,1 |
| EAS | 8192 | H1 | 168 | 168 | 2,1% | 31,0 |
| EAS | 8192 | H2 | 168 | 168 | 2,1% | 32,3 |
| EAS | 8192 | H3 | 168 | 168 | 2,1% | 32,9 |
| EAS | 8192 | wp4_test_bfv | 254 | 254 | 3,1% | 32,0 |
| ALL | 4096 | full | 2478 | 2430 | 59,3% | 8,0 |
| ALL | 4096 | H1 | 824 | 824 | 20,1% | 7,8 |
| ALL | 4096 | H2 | 828 | 826 | 20,2% | 8,0 |
| ALL | 4096 | H3 | 826 | 825 | 20,1% | 8,1 |
| ALL | 4096 | wp4_test_bfv | 1246 | 1242 | 30,3% | 8,0 |
| ALL | 8192 | full | 2503 | 2503 | 30,6% | 16,2 |
| ALL | 8192 | H1 | 835 | 835 | 10,2% | 15,8 |
| ALL | 8192 | H2 | 834 | 834 | 10,2% | 16,4 |
| ALL | 8192 | H3 | 834 | 834 | 10,2% | 16,4 |
| ALL | 8192 | wp4_test_bfv | 1259 | 1259 | 15,4% | 16,2 |

### 2d. Bacaan
- **JPT (N = 104, tier utama C1):** tidak ada q_j = 1 yang pulih eksak (0,0% di semua metode, L, DB), tetapi 27–59% lokus q_j = 0 terbukti (DB penuh).
  Rekam JPT padat (rerata |x_i| 61,5 / 124,2): median rekam dengan c_i = 0 hanya 47,6% (L = 4096) / 24,8% (L = 8192) dari DB penuh,
  dibanding EAS 91,8% / 85,2% dan ALL 97,2% / 94,1% (dihitung dari `records_c0` di `…_per_query.csv.gz`).
  **c_i dan |q| tetap bocor 100%**, jadi RS tetap melihat irisan kueri dengan setiap pasiennya.
- **EAS (N = 504):** 90–97% lokus nol terbukti (DB penuh); q_j = 1 pulih 15,2–21,7% (L = 4096, ILP) dan 1,8–7,0% (L = 8192). Lokus signature kasus pulih 80% (L = 4096) / 35% (L = 8192)
  dengan DB penuh; dengan 1 RS dari 3 turun ke 5% / 0%.
- **ALL (N ≈ 2.500 atau 1 RS ≈ 830):** DB penuh: 86,3–97,6% alel kueri pulih eksak (ILP), 36–82% kueri pulih penuh, signature 100%. 1 RS dari 3: 57,5–76,7% alel, signature 30–63%.
- Metode (b) dan (c) jauh lebih kuat dari (a) hanya bila DB besar dan jarang (ALL; EAS L = 4096). ILP menambah paling banyak di EAS L = 4096 dan ALL L = 8192.
- Kueri kasus vs non-kasus REAL tidak berbeda pola (kasus sedikit lebih mudah di EAS karena lokus signature dibagi dengan kasus lain di DB).

## 3. Perbandingan dengan angka reviewer (REV16-M2, SYNTHETIC, spektrum 1/k)

Skenario tidak identik: reviewer memakai |q| tetap (20/32/60) dan vektor sintetis; kita memakai vektor REAL dengan |q| dari data
(median ALL 5–15, EAS 15–36, JPT 61,5–145,5). "LP" reviewer = cek keunikan relaksasi LP pada 3 ulangan; (c) kita = ILP biner eksak per lokus.

| Skenario reviewer (SYNTHETIC) | Reviewer: terbukti 0 (polimorfik) | Reviewer: q_j=1 peeling / LP | Reviewer: d≥2 peeling / LP | Sel kita (REAL non-kasus, DB terdekat) | Kita: terbukti 0 (polimorfik DB) b / c | Kita: q_j=1 b / c | Kita: d≥2 b / c |
|---|---|---|---|---|---|---|---|
| JPT-like, N 104, L 4096, \|q\| 60 | 50,0% | 0,0 / 0,0% | 0,0 / 0,0% | JPT L 4096 penuh (median \|q\| 61,5) | 59,3 / 59,3% | 0,0 / 0,0% | 0,0 / 0,0% |
| EAS-like, N 504, L 4096, \|q\| 20 | 92,0% | 55,5 / 53,3% | 61,7 / 62,3% | EAS L 4096 penuh (median \|q\| 15) | 95,1 / 96,8% | 2,3 / 15,2% | 3,7 / 27,8% |
| EAS-like, N 504, L 8192, \|q\| 32 | 87,6% | 4,7 / 6,2% | 5,2 / 6,6% | EAS L 8192 penuh (median \|q\| 32,5) | 90,2 / 90,9% | 0,0 / 1,8% | 0,0 / 3,2% |
| ALL-1RS-like, N 835, L 4096, \|q\| 20 | 95,4% | 97,5 / 98,3% | 98,9 / 100,0% | ALL L 4096 1 RS (median \|q\| 5) | 99,4 / 99,9% | 56,0 / 68,2% | 75,7 / 92,9% |
| ALL-penuh-like, N 2504, L 4096, \|q\| 20 | 98,2% | 99,5 / 98,3% | 100,0 / 100,0% | ALL L 4096 penuh (median \|q\| 5) | 100,0 / 100,0% | 93,2 / 97,3% | 97,5 / 100,0% |

- **Lokus nol terbukti:** angka kita sama atau sedikit lebih tinggi dari reviewer di semua skenario.
- **q_j = 1:** cocok untuk JPT (0%), EAS L = 8192 (rendah) dan ALL penuh (≈ 97–100%). **Lebih rendah dari reviewer di EAS L = 4096** (15,2% vs 53–56%;
  d ≥ 2: 27,8% vs 62%) dan **ALL 1 RS** (68,2% vs 98,3%).
- Satu faktor yang terukur: hanya 67,4% (EAS L = 4096, DB penuh) dan 80,0% (ALL L = 4096, 1 RS) alel kueri REAL berada di lokus yang polimorfik di DB penyerang;
  sisanya pribadi milik individu kueri (d = 0) dan tidak dapat dipulihkan dengan metode apa pun. Penyebab lain (struktur LD, spektrum frekuensi REAL vs 1/k,
  |q| yang berbeda) belum diuji terpisah; jangan ditulis sebagai penyebab.
- **Untuk naskah C1:** pakai angka REAL kita. Angka reviewer (53–62% EAS) **tidak** boleh dikutip sebagai hasil pada data 1000G; pada EAS L = 4096 ukurannya 15–22% alel
  (ILP), dengan c_i dan |q| tetap bocor 100%.

## 4. Siapa melihat apa: C1 BFV single-key vs WP4b-A Paillier [ANALISIS, tanpa run Paillier]

WP4b-A (`research_management/task_specs/WP4b_A_paillier_final.md`): klinisi memegang kunci Paillier, mengenkripsi q per lokus; RS menjumlahkan ⟦|q|⟧ = Σ_j⟦q_j⟧,
menghitung ⟦Z_i⟧ dan wajib re-randomisasi r^N per rekam; klinisi mendekripsi Z_i.

| Pihak | C1 BFV single-key (RS memegang sk) | WP4b-A Paillier (klinisi memegang sk) | J1 (3-of-3 + Enc2Share + MPC) |
|---|---|---|---|
| Cloud | Hanya ciphertext ⟦q⟧, ⟦x_i⟧, ⟦Z_i⟧ (IND-CPA RLWE) | Tidak ada cloud terpisah (RS menghitung) | Hanya ciphertext |
| RS / RS pemegang kunci | Z_i semua i → **c_i semua i (100%, terukur di atas)**, \|q\| (100%), sebagian q (tabel 2b); nilai cek biner | Hanya ciphertext Paillier q_j dan ⟦\|q\|⟧ (IND-CPA, asumsi DCR); tidak melihat Z_i, c_i, \|q\| | Hanya share aditif; tidak ada pihak yang mendekripsi Z_i atau \|q\| |
| Klinisi penanya | Bit keluaran (Mode A/B) saja, **asalkan** RS hanya merilis bit | **Z_i untuk semua rekam** (PAIL1, CLAUDE.md §7 2026-12-01). Klinisi tahu a, b, \|q\|, jadi melihat (a+b)c_i − a\|x_i\| per rekam; contoh a = 1, b ≥ max\|x_i\|: c_i dan \|x_i\| eksak [ANALISIS, belum diuji] | Bit keluaran saja |
| Penegakan kebijakan kueri | RS melihat \|q\| → w_min/w_max/B ditegakkan di RS | RS tidak melihat \|q\| → w_min/w_max tidak bisa dicek RS tanpa protokol tambahan [ANALISIS] | Di dalam MPC |

Bacaan: C1 BFV memindahkan kebocoran ke **RS pemegang kunci** (q kueri); Paillier WP4b-A memindahkan kebocoran ke **klinisi** (Z_i, jadi c_i/|x_i| pasien). Keduanya trade-off,
bukan satu yang lebih aman. Perbandingan BFV vs HE aditif sudah ada di literatur (EdalatNejad dkk. PoPETs 2023 Fig. 8, CLAUDE.md §4 #10), jadi ini bukan klaim baru.

## 5. Yang belum diuji
- Hanya seed 0 dan satu konfigurasi spike-in (PLA2G6 M = 4, m = 2, p = 1,0); belum multi-seed.
- Hanya satu kueri per serangan. Kebocoran lintas beberapa kueri (B > 1) atau kolusi antar-RS belum diukur.
- Cloud Shuffle π (mitigasi parsial v7 §3a) belum disimulasikan: angka di atas mengandaikan RS tahu urutan rekam.
- Pengaruh LD dan spektrum frekuensi REAL terhadap selisih dengan angka reviewer belum dipisahkan.
- Penyerang memakai DB miliknya saja; pengetahuan latar (mis. panel referensi publik untuk lokus d = 0) belum dimodelkan.
- 10 MILP kena batas waktu 60 s (lihat 2b); sel itu batas bawah.
- Tabel Paillier §4 = analisis; serangan klinisi pada Z_i belum dijalankan.
