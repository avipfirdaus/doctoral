# LEAK1 v2 — Kebocoran C1 single-key ke RS pemegang kunci, revisi setelah REV27 (2026-12-06)

**Label data:** latar **REAL** (1000G Phase 3 chr22 v5b, panel WP1b `WP1b-panel-v1`), spike-in **SYNTHETIC** (PLA2G6, M = 4, m = 2, p = 1,0, seed 0;
`data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/`), kueri non-kasus **REAL** (50 per tier), kueri kasus **SYNTHETIC** (10 per tier).
**Brief:** `research_management/task_specs/LEAK1_c1_keyholder_leakage_REAL.md` + `research_management/task_specs/PATCH27_apply_REV27_fixes.md`
(review `internal_review/reviews/review_LEAK1_c1_keyholder_v1_2026-12-06.md`, REV27: TERIMA DENGAN REVISI).
**Skrip:** `experiments/scripts/leak1_c1_keyholder_leakage_v2.py` (sha256 `82069569…8eb69`), verifier
`experiments/scripts/leak1_integrity_check_v2.py` (sha256 `5ad231b9…d131`). Skrip v1 tidak diubah.
**Perintah:** `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 python3 -I experiments/scripts/leak1_c1_keyholder_leakage_v2.py --tiers JPT EAS ALL --L 4096 8192 --n-real 50`
(dijalankan setelah benchmark Paillier selesai; wall 946,9 s; verifikasi per lokus 595,7 s CPU).
**Berkas hasil (folder ini):** `…_v2_2026-12-06.json`, `_summary.csv` (30 baris), `_per_query.csv.gz` (1.500 serangan),
`_per_query_loci.jsonl.gz`, transkrip `process_log/20–22_*.txt`; PNG `experiments/figures/process_log_2026-12-06/20–22_leak1_v2_*.png`.
Hasil v1 dipindah ke `_archive/experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/`.

## 0. Status temuan REV27

| Temuan | Status | Bukti di v2 |
|---|---|---|
| K1 presolve HiGHS (klaim palsu + infeasible palsu) | **Diperbaiki** | `presolve=False`, `mip_rel_gap=0`. Status 2 dan status lain = error keras; status 1 = "belum diputuskan". Solusi dicek (integral, A x = b, batas). Setiap lokus yang ditambah ILP dicek ulang dengan MILP biner per kolom dan nilai dibalik. Hasil: 16.455 MILP, 0 status selain 0/1, 0 batas waktu; 159.764 lokus diverifikasi (52.009 MILP), **0 gagal, 0 belum diputuskan** |
| K2 artefak d = 0 di DB penuh | **Diperbaiki** | Kebijakan `external`: kolom yang tidak dibawa siapa pun di DB penyerang bisa terbukti 0, tidak pernah terbukti 1; aturan global "semua-satu" dimatikan. Assert + verifier: **0 alel d = 0 terbukti 1** di semua 1.500 serangan. DB penuh hanya batas atas (§2b) |
| M1 `q_true` di dalam `Attack.ilp()` | **Diperbaiki** | Penyerang mencari solusi layak awal sendiri (MILP kelayakan). Cek bahwa q asli layak dipindah ke `check_truth_feasible()` di luar penyerang (assert saja, tidak memengaruhi hasil) |
| M2 tabel §4 kurang lengkap | **Diperbaiki** | §4: cek biner / klinisi jahat, asumsi non-kolusi (termasuk batas < M di J1), Mode A/B, daftar parameter publik per pihak |
| m1 celah ALL 1 RS vs EAS L = 4096 | **Diperbaiki** | §2c; metode (b) diganti nama menjadi "propagasi unit berulang" |
| m2 median \|q\| EAS, IQR, full_poly vs full_active | **Diperbaiki** | Median \|q\| EAS 15,0–32,5; median [IQR] per kueri; definisi dua kolom "pulih penuh" (§2b) |
| m3 syarat gagal rumus max_i, a > 1, aritmetika eksak, kedua t | **Diperbaiki** | §2a: syarat lengkap; τ tambahan a = 2 (2/(2b₀+1)); integer eksak; t = 1032193 dan 65537 |
| m4 campuran kalibrasi/uji, verifier | **Diperbaiki** | §2a (campuran per tier); verifier v2: SHA WP4 raw pairs, t = 65537, a = 2, summary dihitung ulang dari data mentah, anti-K1, anti-K2 |

## 1. Model penyerang dan metode (yang berubah dari v1)

- **Penyerang:** RS pemegang kunci C1 (semi-honest). Ia mendekripsi Z_i untuk semua rekam di DB-nya, tahu a, b, |x_i| (datanya sendiri) dan panel L.
- **Metode (a) zero-row peeling:** rekam dengan c_i = 0 → semua kolom yang dibawanya q_j = 0.
- **Metode (b) propagasi unit berulang** (dulu "peel_intersect"): per rekam, sisa r_i = 0 → semua kolom tak diketahui = 0; r_i = jumlah kolom tak diketahui → semua = 1; diulang sampai stabil. Di kebijakan `external` aturan global |q| hanya dipakai bila tidak ada kolom tak teramati.
- **Metode (c) ILP eksak:** kolom identik digabung menjadi kelas (variabel bulat 0..ukuran kelas), kolom tak teramati menjadi satu variabel agregat. Untuk tiap kelas dicari nilai minimum dan maksimum yang layak; kelas "terbukti" bila min = maks. `scipy.optimize.milp` (HiGHS, scipy 1.11.4), batas waktu 60 s per MILP.
- **"Terbukti"** = nilai yang sama di semua solusi layak, dari solusi optimal terverifikasi, lalu dicek lagi per lokus dengan MILP terpisah (formulasi biner per kolom, nilai dibalik → harus infeasible). Verifikasi memakai solver yang sama dengan formulasi berbeda; ini bukan solver kedua yang independen (§6).
- **DB penyerang:** **1 RS dari 3** (H1–H3, partisi acak tetap; angka utama C1), **split uji WP4** (Z dari dekripsi BFV OpenFHE WP4 v4; angka utama jalur BFV), **penuh** (semua sampel tier kecuali kueri; **batas atas**).
  Catatan artefak panel: panel WP1b memilih lokus dengan MAC ≥ 1 di seluruh tier, termasuk sampel kueri. Di DB penuh, kolom d = 0 tepat sama dengan alel privat kueri; penyerang nyata tidak punya panel yang dibangun dari kueri. v1 memakai fakta itu untuk "membuktikan" alel tersebut (K2); v2 tidak.

## 2. Hasil

### 2a. Kebocoran yang tidak bergantung pada data
- **c_i = ⟨q, x_i⟩ eksak di 1.500/1.500 serangan × 3 ambang** (t = 1032193 τ primer; t = 65537 τ primer; t = 1032193 dengan a = 2, b = 2b₀ + 1). Z dari dekripsi BFV WP4 v4 sama dengan Z plaintext di **31.110/31.110 pasangan**.
- **|q| dari max_i(−Z_i − a|x_i|)/a, tanpa mendekripsi ⟦|q|⟧: 1.500/1.500** di ketiga ambang; c_i dari rumus ini saja juga eksak 1.500/1.500. Jumlah rekam dengan c_i = 0 per kueri paling sedikit 2 (JPT L = 8192, 1 RS); di ALL ≥ 627.
- **Syarat rumus max_i benar (m3) [ANALISIS + diuji di self-test]:** w_hat = max_i(−Z_i − a|x_i|)/a = |q| − ((a+b)/a)·c_min. Rumus memberi |q| eksak **hanya bila ada rekam yang disjoint dengan q** (c_min = 0). Rumus gagal bila:
  1. Tidak ada rekam disjoint (c_min ≥ 1): w_hat < |q| (bisa bukan bilangan bulat, atau bulat tapi salah). Self-test: 81 instans kecil tanpa rekam disjoint, rumus dilaporkan salah/None, penyerang memakai |q| hasil dekripsi kebijakan.
  2. DB kosong.
  3. Z membungkus modulo t (Guard 2 dilanggar), sehingga Z yang didekode bertanda salah.
  4. Kueri tidak biner / tidak valid (q_j ∉ {0,1}); di C1 ditolak cek biner sebelum Z dihitung.
  Di C1, penyerang tidak butuh rumus ini karena RS sudah mendekripsi |q| untuk cek kebijakan w_min ≤ |q| ≤ w_max; rumus ini menunjukkan |q| tetap bocor walaupun cek kebijakan dipindah.
  Semua aritmetika integer eksak (Python int), kedua t diperiksa.
- **Campuran kalibrasi/uji kueri non-kasus (m4):** kueri REAL diambil dari semua sampel non-kasus, tanpa melihat split WP4a seed 0: JPT 24 kalibrasi / 26 uji, EAS 27 / 23, ALL 21 / 29. Kueri kasus SYNTHETIC: 10/10 dari split uji. Kebocoran c_i dan |q| tidak bergantung pada τ terkalibrasi [ANALISIS], jadi campuran ini tidak mengubah angka kebocoran; dicatat untuk transparansi.

### 2b. Pemulihan q per tier × L × DB × jenis kueri

Kolom (rasio mikro, dijumlahkan atas semua kueri dalam sel; "c" = metode ILP):
- **alel q d = 0 / d = 1 / d ≥ 2:** sebaran alel kueri menurut jumlah pembawa d di DB penyerang. d = 0 tidak pernah bisa terbukti 1 (K2).
- **q_j = 1 pulih:** dari semua alel kueri (termasuk d = 0). **hanya d ≥ 1:** penyebut tanpa d = 0.
- **Pulih penuh (polimorfik / semua):** persentase kueri yang semua alelnya di lokus polimorfik DB (d ≥ 1) terbukti (full_poly), dan semua alelnya di seluruh panel aktif terbukti (full_active; d = 0 tidak bisa, jadi full_active hanya mungkin bila kueri tidak punya alel d = 0).
- **Per kueri:** median [Q1–Q3] persentase alel q_j = 1 yang terbukti.
- 1 RS dari 3: 3 DB × kueri (jumlah kueri dikali 3).

| Tier | L | DB | Kueri | N_DB | #kueri | median \|q\| | alel q: d=0 / d=1 / d≥2 | Nol terbukti (polimorfik DB) a / b / c | q_j=1 pulih a / b / c | q_j=1 pulih, hanya d≥1 (c) | d≥2 (c) | d=1 (c) | Signature (c) | Per kueri q_j=1 (c): median [IQR] | Pulih penuh (c): polimorfik / semua | MILP batas waktu | Lokus ILP diverifikasi (gagal) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1 RS dari 3 | kasus SYNTH | 34,3 | 30 | 73,5 | 66,2 / 20,4 / 13,4% | 43,9 / 43,9 / 43,9% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 4096 | 1 RS dari 3 | non-kasus REAL | 34,3 | 150 | 61,5 | 68,6 / 20,4 / 11,1% | 54,6 / 54,6 / 54,6% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 4096 | split uji WP4 (Z BFV) | kasus SYNTH | 51,0 | 10 | 73,5 | 55,6 / 21,7 / 22,7% | 42,3 / 42,3 / 42,3% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 4096 | penuh (batas atas) | kasus SYNTH | 103,0 | 10 | 73,5 | 43,4 / 19,5 / 37,1% | 49,0 / 49,0 / 49,0% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 4096 | penuh (batas atas) | non-kasus REAL | 103,0 | 50 | 61,5 | 46,1 / 19,4 / 34,5% | 59,3 / 59,3 / 59,3% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 8192 | 1 RS dari 3 | kasus SYNTH | 34,3 | 30 | 145,5 | 67,0 / 20,6 / 12,4% | 22,9 / 22,9 / 22,9% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 8192 | 1 RS dari 3 | non-kasus REAL | 34,3 | 150 | 127,5 | 68,0 / 20,7 / 11,4% | 31,4 / 31,4 / 31,4% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 8192 | split uji WP4 (Z BFV) | kasus SYNTH | 51,0 | 10 | 145,5 | 56,0 / 22,2 / 21,8% | 19,7 / 19,7 / 19,7% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 8192 | penuh (batas atas) | kasus SYNTH | 103,0 | 10 | 145,5 | 44,6 / 17,3 / 38,0% | 27,2 / 27,2 / 27,2% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| JPT | 8192 | penuh (batas atas) | non-kasus REAL | 103,0 | 50 | 127,5 | 45,0 / 19,8 / 35,2% | 36,1 / 36,1 / 36,1% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| EAS | 4096 | 1 RS dari 3 | kasus SYNTH | 167,7 | 30 | 16,5 | 48,4 / 19,9 / 31,7% | 91,6 / 91,6 / 92,1% | 0,0 / 0,0 / 1,4% | 2,8% | 4,6% | 0,0% | 5,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 293 (0) |
| EAS | 4096 | 1 RS dari 3 | non-kasus REAL | 167,7 | 150 | 15,0 | 53,9 / 22,4 / 23,8% | 94,2 / 94,2 / 94,2% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| EAS | 4096 | split uji WP4 (Z BFV) | kasus SYNTH | 253,0 | 10 | 16,5 | 34,8 / 21,2 / 44,0% | 91,6 / 93,1 / 94,2% | 5,4 / 5,4 / 10,3% | 15,8% | 23,5% | 0,0% | 65,0% | 6,7 [5,9–13,6]% | 0,0 / 0,0% | 0 | 1771 (0) |
| EAS | 4096 | penuh (batas atas) | kasus SYNTH | 503,0 | 10 | 16,5 | 29,4 / 13,6 / 57,1% | 92,4 / 93,7 / 96,2% | 6,5 / 6,5 / 21,7% | 30,8% | 38,1% | 0,0% | 80,0% | 16,9 [12,4–33,6]% | 0,0 / 0,0% | 0 | 1024 (0) |
| EAS | 4096 | penuh (batas atas) | non-kasus REAL | 503,0 | 50 | 15,0 | 32,6 / 14,5 / 52,9% | 94,9 / 95,1 / 96,9% | 2,3 / 2,3 / 16,1% | 23,9% | 29,5% | 3,4% | n/a | 12,9 [1,0–26,2]% | 0,0 / 0,0% | 0 | 3823 (0) |
| EAS | 8192 | 1 RS dari 3 | kasus SYNTH | 167,7 | 30 | 31,5 | 49,5 / 19,3 / 31,2% | 86,6 / 86,6 / 86,7% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 48 (0) |
| EAS | 8192 | 1 RS dari 3 | non-kasus REAL | 167,7 | 150 | 32,5 | 52,6 / 22,5 / 24,9% | 89,0 / 89,0 / 89,0% | 0,0 / 0,0 / 0,0% | 0,0% | 0,0% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 0 (0) |
| EAS | 8192 | split uji WP4 (Z BFV) | kasus SYNTH | 253,0 | 10 | 31,5 | 39,2 / 17,8 / 43,0% | 86,2 / 86,2 / 86,9% | 0,0 / 0,0 / 1,2% | 1,9% | 2,7% | 0,0% | 10,0% | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 360 (0) |
| EAS | 8192 | penuh (batas atas) | kasus SYNTH | 503,0 | 10 | 31,5 | 31,6 / 13,2 / 55,3% | 88,0 / 88,0 / 90,0% | 0,0 / 0,0 / 7,0% | 10,3% | 12,7% | 0,0% | 35,0% | 1,5 [0,0–3,8]% | 0,0 / 0,0% | 0 | 1649 (0) |
| EAS | 8192 | penuh (batas atas) | non-kasus REAL | 503,0 | 50 | 32,5 | 32,6 / 13,4 / 54,0% | 90,2 / 90,2 / 90,8% | 0,0 / 0,0 / 1,7% | 2,5% | 3,1% | 0,0% | n/a | 0,0 [0,0–0,0]% | 0,0 / 0,0% | 0 | 2430 (0) |
| ALL | 4096 | 1 RS dari 3 | kasus SYNTH | 825,7 | 30 | 10,0 | 10,6 / 7,9 / 81,6% | 94,5 / 98,6 / 99,8% | 47,4 / 58,5 / 76,7% | 85,8% | 92,4% | 17,2% | 63,3% | 70,7 [52,5–86,4]% | 26,7 / 10,0% | 0 | 15205 (0) |
| ALL | 4096 | 1 RS dari 3 | non-kasus REAL | 825,7 | 150 | 5,0 | 20,0 / 9,1 / 70,9% | 97,3 / 99,4 / 99,9% | 47,3 / 56,0 / 68,2% | 85,3% | 92,9% | 25,8% | n/a | 66,7 [50,0–83,3]% | 48,0 / 16,7% | 0 | 46742 (0) |
| ALL | 4096 | split uji WP4 (Z BFV) | kasus SYNTH | 1245,0 | 10 | 10,0 | 8,1 / 2,4 / 89,4% | 94,6 / 99,7 / 100,0% | 75,6 / 80,5 / 88,6% | 96,5% | 99,1% | 0,0% | 100,0% | 84,2 [80,0–96,4]% | 60,0 / 30,0% | 0 | 3760 (0) |
| ALL | 4096 | penuh (batas atas) | kasus SYNTH | 2477,0 | 10 | 10,0 | 7,3 / 2,4 / 90,2% | 95,2 / 100,0 / 100,0% | 88,6 / 90,2 / 90,2% | 97,4% | 100,0% | 0,0% | 100,0% | 85,4 [80,8–97,5]% | 70,0 / 30,0% | 0 | 0 (0) |
| ALL | 4096 | penuh (batas atas) | non-kasus REAL | 2477,0 | 50 | 5,0 | 12,1 / 5,6 / 82,3% | 97,5 / 100,0 / 100,0% | 81,1 / 83,2 / 85,2% | 97,0% | 100,0% | 52,6% | n/a | 85,7 [66,7–100,0]% | 82,0 / 34,0% | 0 | 34 (0) |
| ALL | 8192 | 1 RS dari 3 | kasus SYNTH | 834,0 | 30 | 15,0 | 13,7 / 7,5 / 78,7% | 91,3 / 92,2 / 98,8% | 7,7 / 8,0 / 58,8% | 68,2% | 74,0% | 8,0% | 30,0% | 53,6 [34,6–69,8]% | 3,3 / 0,0% | 0 | 9258 (0) |
| ALL | 8192 | 1 RS dari 3 | non-kasus REAL | 834,0 | 150 | 10,5 | 19,6 / 8,0 / 72,4% | 94,7 / 95,7 / 99,4% | 14,8 / 15,6 / 57,5% | 71,5% | 78,7% | 6,9% | n/a | 53,4 [33,9–74,8]% | 11,3 / 4,0% | 0 | 68924 (0) |
| ALL | 8192 | split uji WP4 (Z BFV) | kasus SYNTH | 1258,0 | 10 | 15,0 | 11,8 / 3,6 / 84,6% | 91,9 / 94,0 / 99,5% | 19,0 / 20,4 / 74,7% | 84,6% | 87,7% | 12,5% | 65,0% | 78,2 [52,1–82,5]% | 10,0 / 0,0% | 0 | 3220 (0) |
| ALL | 8192 | penuh (batas atas) | kasus SYNTH | 2502,0 | 10 | 15,0 | 9,1 / 2,7 / 88,2% | 92,4 / 99,4 / 100,0% | 54,8 / 76,9 / 86,9% | 95,5% | 97,4% | 33,3% | 100,0% | 83,6 [71,9–93,1]% | 40,0 / 0,0% | 0 | 471 (0) |
| ALL | 8192 | penuh (batas atas) | non-kasus REAL | 2502,0 | 50 | 10,5 | 11,8 / 5,8 / 82,3% | 95,2 / 99,8 / 100,0% | 63,9 / 74,7 / 80,2% | 91,0% | 96,1% | 19,1% | n/a | 80,0 [66,7–89,2]% | 36,0 / 14,0% | 0 | 752 (0) |

### 2c. Bacaan
- **JPT: 0% alel q_j = 1 terbukti di semua DB** (L = 4096 dan 8192). DB JPT kecil (34–103 rekam) dan rekam padat (rerata |x_i| 61–127), jadi rekam disjoint sedikit (minimal 2–34 per kueri), dan sistem sangat kurang tertentu (rank ≤ 2,5% dari L).
- **EAS:** 1 RS: 0% (non-kasus REAL) dan 1,4% (kasus, L = 4096) / 0% (L = 8192). Split uji WP4: 10,3% / 1,2% (kasus saja, 10 kueri). DB penuh (batas atas): 16,1% / 1,7% (non-kasus).
- **ALL:** 1 RS: **68,2% (L = 4096) / 57,5% (L = 8192)** alel q_j = 1 kueri non-kasus REAL terbukti; kasus SYNTHETIC 76,7% / 58,8%. Split uji WP4: 88,6% / 74,7% (kasus).
- **Mengapa ALL 1 RS jauh lebih bocor daripada EAS L = 4096 (m1) [ANALISIS atas angka di atas dan tabel 2d]:**
  - ALL: rekam jarang (rerata |x_i| 8,0 di L = 4096; 16,2 di L = 8192) dan kueri kecil (median |q| 5,0 / 10,5), sehingga ≥ 627 rekam per kueri disjoint (c_i = 0) dan zero-row peeling sudah membuktikan 97,3% / 94,7% nol polimorfik. Sisa sistem kecil.
  - ALL 1 RS: 70,9% alel kueri non-kasus (L = 4096) punya d ≥ 2 di DB penyerang, dan hanya 1,4% alel d ≥ 2 itu berada di kelas kolom identik (LD sempurna di DB). ILP membuktikan 92,9% alel d ≥ 2.
  - EAS L = 4096: rerata |x_i| 16,0; di DB penuh 64,7% kolom aktif hanya dibawa 1 rekam (d = 1), dan 8,6% alel d ≥ 2 kueri non-kasus berada di kelas kolom identik (yang hanya memberi jumlah, bukan lokus). Di 1 RS, 53,9% alel kueri punya d = 0 (tidak bisa terbukti 1) dan hanya 23,8% punya d ≥ 2.
  - Alel d = 1: hanya satu rekam yang membawanya, jadi lokus itu terbukti hanya bila semua kolom lain di rekam tersebut sudah terselesaikan. Itu sebabnya d = 1 lebih sulit (ALL 1 RS non-kasus L = 4096: 25,8% vs 92,9% untuk d ≥ 2).
- **Median |q| EAS (m2): 15,0–32,5** (per sel: 16,5 / 15,0 kasus/non-kasus L = 4096; 31,5 / 32,5 L = 8192). v1 menulis 15–36; itu salah.
- **Nol terbukti:** RS juga belajar banyak lokus q_j = 0 (metode c: EAS 1 RS 86,7–94,2%, ALL 1 RS 98,8–99,9% lokus polimorfik DB). Ini bocor walaupun q_j = 1 tidak pulih.

### 2d. DB penyerang (informasi)
Rank atas ℝ dan sebaran d kolom aktif dihitung pada DB tanpa pengecualian baris kueri (baris kueri dikeluarkan saat serangan).

| Tier | L | DB | N_DB | rank_R | rank/L | rerata \|x_i\| | kolom aktif d=0 / d=1 / d≥2 |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | full | 104 | 104 | 2,5% | 61,5 | 0,0 / 71,1 / 28,9% |
| JPT | 4096 | H1 | 35 | 35 | 0,9% | 61,9 | 56,6 / 36,0 / 7,4% |
| JPT | 4096 | H2 | 35 | 35 | 0,9% | 61,1 | 56,2 / 36,8 / 7,0% |
| JPT | 4096 | H3 | 34 | 34 | 0,8% | 61,5 | 58,1 / 34,5 / 7,3% |
| JPT | 4096 | wp4_test_bfv | 52 | 52 | 1,3% | 62,6 | 40,0 / 46,5 / 13,5% |
| JPT | 8192 | full | 104 | 104 | 1,3% | 124,2 | 0,0 / 70,6 / 29,4% |
| JPT | 8192 | H1 | 35 | 35 | 0,4% | 126,3 | 56,0 / 36,3 / 7,7% |
| JPT | 8192 | H2 | 35 | 35 | 0,4% | 123,1 | 56,3 / 36,7 / 7,0% |
| JPT | 8192 | H3 | 34 | 34 | 0,4% | 123,1 | 58,6 / 34,1 / 7,3% |
| JPT | 8192 | wp4_test_bfv | 52 | 52 | 0,6% | 126,6 | 39,6 / 47,0 / 13,3% |
| EAS | 4096 | full | 504 | 504 | 12,3% | 16,0 | 0,0 / 64,7 / 35,3% |
| EAS | 4096 | H1 | 168 | 168 | 4,1% | 15,3 | 55,2 / 33,6 / 11,2% |
| EAS | 4096 | H2 | 168 | 168 | 4,1% | 16,3 | 51,4 / 36,0 / 12,6% |
| EAS | 4096 | H3 | 168 | 168 | 4,1% | 16,4 | 52,6 / 34,8 / 12,5% |
| EAS | 4096 | wp4_test_bfv | 254 | 254 | 6,2% | 16,0 | 36,7 / 43,9 / 19,4% |
| EAS | 8192 | full | 504 | 504 | 6,2% | 32,1 | 0,0 / 65,2 / 34,8% |
| EAS | 8192 | H1 | 168 | 168 | 2,1% | 31,0 | 55,0 / 33,5 / 11,5% |
| EAS | 8192 | H2 | 168 | 168 | 2,1% | 32,3 | 52,3 / 35,7 / 12,0% |
| EAS | 8192 | H3 | 168 | 168 | 2,1% | 32,9 | 52,7 / 35,0 / 12,3% |
| EAS | 8192 | wp4_test_bfv | 254 | 254 | 3,1% | 32,0 | 37,0 / 44,2 / 18,7% |
| ALL | 4096 | full | 2478 | 2430 | 59,3% | 8,0 | 0,0 / 52,4 / 47,6% |
| ALL | 4096 | H1 | 824 | 824 | 20,1% | 7,8 | 44,5 / 31,1 / 24,4% |
| ALL | 4096 | H2 | 828 | 826 | 20,2% | 8,0 | 44,8 / 30,4 / 24,8% |
| ALL | 4096 | H3 | 826 | 825 | 20,1% | 8,1 | 44,4 / 30,1 / 25,5% |
| ALL | 4096 | wp4_test_bfv | 1246 | 1242 | 30,3% | 8,0 | 30,2 / 37,4 / 32,3% |
| ALL | 8192 | full | 2503 | 2503 | 30,6% | 16,2 | 0,0 / 52,0 / 48,0% |
| ALL | 8192 | H1 | 835 | 835 | 10,2% | 15,8 | 44,2 / 30,8 / 25,0% |
| ALL | 8192 | H2 | 834 | 834 | 10,2% | 16,4 | 44,5 / 30,1 / 25,5% |
| ALL | 8192 | H3 | 834 | 834 | 10,2% | 16,4 | 44,4 / 30,2 / 25,3% |
| ALL | 8192 | wp4_test_bfv | 1259 | 1259 | 15,4% | 16,2 | 30,7 / 36,7 / 32,5% |

## 3. v1 → v2

| Tier | L | DB | Kueri | q_j=1 pulih (c) v1 → v2 | d≥2 (c) v1 → v2 | Nol polimorfik (c) v1 → v2 | Pulih penuh semua (c) v1 → v2 | Penyebab utama |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1 RS dari 3 | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 43,9 → 43,9% | 0,0 → 0,0% | tidak berubah |
| JPT | 4096 | 1 RS dari 3 | non-kasus REAL | 0,0 → 0,0% | 0,0 → 0,0% | 54,6 → 54,6% | 0,0 → 0,0% | tidak berubah |
| JPT | 4096 | split uji WP4 (Z BFV) | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 42,3 → 42,3% | 0,0 → 0,0% | tidak berubah |
| JPT | 4096 | penuh (batas atas) | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 49,0 → 49,0% | 0,0 → 0,0% | tidak berubah |
| JPT | 4096 | penuh (batas atas) | non-kasus REAL | 0,0 → 0,0% | 0,0 → 0,0% | 59,3 → 59,3% | 0,0 → 0,0% | tidak berubah |
| JPT | 8192 | 1 RS dari 3 | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 22,9 → 22,9% | 0,0 → 0,0% | tidak berubah |
| JPT | 8192 | 1 RS dari 3 | non-kasus REAL | 0,0 → 0,0% | 0,0 → 0,0% | 31,4 → 31,4% | 0,0 → 0,0% | tidak berubah |
| JPT | 8192 | split uji WP4 (Z BFV) | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 19,7 → 19,7% | 0,0 → 0,0% | tidak berubah |
| JPT | 8192 | penuh (batas atas) | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 27,2 → 27,2% | 0,0 → 0,0% | tidak berubah |
| JPT | 8192 | penuh (batas atas) | non-kasus REAL | 0,0 → 0,0% | 0,0 → 0,0% | 36,1 → 36,1% | 0,0 → 0,0% | tidak berubah |
| EAS | 4096 | 1 RS dari 3 | kasus SYNTH | 1,4 → 1,4% | 4,6 → 4,6% | 92,1 → 92,1% | 0,0 → 0,0% | tidak berubah |
| EAS | 4096 | 1 RS dari 3 | non-kasus REAL | 0,0 → 0,0% | 0,0 → 0,0% | 94,2 → 94,2% | 0,0 → 0,0% | tidak berubah |
| EAS | 4096 | split uji WP4 (Z BFV) | kasus SYNTH | 10,3 → 10,3% | 23,5 → 23,5% | 94,2 → 94,2% | 0,0 → 0,0% | tidak berubah |
| EAS | 4096 | penuh (batas atas) | kasus SYNTH | 21,7 → 21,7% | 38,1 → 38,1% | 96,2 → 96,2% | 0,0 → 0,0% | tidak berubah |
| EAS | 4096 | penuh (batas atas) | non-kasus REAL | 15,2 → 16,1% | 27,8 → 29,5% | 96,8 → 96,9% | 0,0 → 0,0% | K1 |
| EAS | 8192 | 1 RS dari 3 | kasus SYNTH | 0,0 → 0,0% | 0,0 → 0,0% | 86,7 → 86,7% | 0,0 → 0,0% | tidak berubah |
| EAS | 8192 | 1 RS dari 3 | non-kasus REAL | 0,0 → 0,0% | 0,0 → 0,0% | 89,0 → 89,0% | 0,0 → 0,0% | tidak berubah |
| EAS | 8192 | split uji WP4 (Z BFV) | kasus SYNTH | 1,2 → 1,2% | 2,7 → 2,7% | 86,9 → 86,9% | 0,0 → 0,0% | tidak berubah |
| EAS | 8192 | penuh (batas atas) | kasus SYNTH | 7,0 → 7,0% | 12,7 → 12,7% | 90,0 → 90,0% | 0,0 → 0,0% | tidak berubah |
| EAS | 8192 | penuh (batas atas) | non-kasus REAL | 1,8 → 1,7% | 3,2 → 3,1% | 90,9 → 90,8% | 0,0 → 0,0% | K1 |
| ALL | 4096 | 1 RS dari 3 | kasus SYNTH | 76,7 → 76,7% | 92,4 → 92,4% | 99,8 → 99,8% | 10,0 → 10,0% | tidak berubah |
| ALL | 4096 | 1 RS dari 3 | non-kasus REAL | 68,2 → 68,2% | 92,9 → 92,9% | 99,9 → 99,9% | 16,7 → 16,7% | tidak berubah |
| ALL | 4096 | split uji WP4 (Z BFV) | kasus SYNTH | 88,6 → 88,6% | 99,1 → 99,1% | 100,0 → 100,0% | 30,0 → 30,0% | tidak berubah |
| ALL | 4096 | penuh (batas atas) | kasus SYNTH | 97,6 → 90,2% | 100,0 → 100,0% | 100,0 → 100,0% | 70,0 → 30,0% | K2 |
| ALL | 4096 | penuh (batas atas) | non-kasus REAL | 97,3 → 85,2% | 100,0 → 100,0% | 100,0 → 100,0% | 82,0 → 34,0% | K2 |
| ALL | 8192 | 1 RS dari 3 | kasus SYNTH | 58,8 → 58,8% | 74,0 → 74,0% | 98,8 → 98,8% | 0,0 → 0,0% | tidak berubah |
| ALL | 8192 | 1 RS dari 3 | non-kasus REAL | 57,5 → 57,5% | 78,7 → 78,7% | 99,4 → 99,4% | 4,0 → 4,0% | tidak berubah |
| ALL | 8192 | split uji WP4 (Z BFV) | kasus SYNTH | 74,7 → 74,7% | 87,7 → 87,7% | 99,5 → 99,5% | 0,0 → 0,0% | tidak berubah |
| ALL | 8192 | penuh (batas atas) | kasus SYNTH | 91,9 → 86,9% | 97,4 → 97,4% | 100,0 → 100,0% | 40,0 → 0,0% | K2 |
| ALL | 8192 | penuh (batas atas) | non-kasus REAL | 86,3 → 80,2% | 96,1 → 96,1% | 100,0 → 100,0% | 36,0 → 14,0% | K2 |

**Rincian per kueri yang berubah (selain DB penuh ALL):** 10 serangan, semuanya karena presolve (K1). Atribusi dicek: menjalankan ulang baris yang sama dengan
`--free-policy panel` (kebijakan v1) memberi hasil yang sama dengan `external`, jadi perbedaannya bukan K2.

| Tier | L | DB | Baris kueri | v1 → v2 | Arah |
|---|---|---|---|---|---|
| EAS | 4096 | penuh | 77 | 0 → 3 alel (2244, 2321, 3821); +98 nol | v1 kurang klaim (infeasible palsu) |
| EAS | 4096 | penuh | 152 | +1 alel (3294) | v1 kurang klaim |
| EAS | 4096 | penuh | 197 | +1 alel (1454); +39 nol | v1 kurang klaim |
| EAS | 4096 | penuh | 355 | 0 → 3 alel (875, 2164, 3442); +160 nol | v1 kurang klaim |
| EAS | 4096 | penuh | 205 | +1 nol | v1 kurang klaim |
| EAS | 4096 | penuh | 266 | alel 519 tidak terbukti; −4 nol | **v1 klaim tidak terbukti** |
| EAS | 8192 | penuh | 35 | alel 8054 tidak terbukti; −88 nol | **v1 klaim tidak terbukti** |
| EAS | 8192 | penuh | 355 | −1 nol | **v1 klaim tidak terbukti** |
| ALL | 8192 | H1 | 1645 | +2 nol | v1 kurang klaim |
| ALL | 8192 | H2 | 1645 | −40 nol (sel 1 RS) | **v1 klaim tidak terbukti** |

- Klaim v1 yang tidak terbukti kebetulan cocok dengan nilai asli (v1 punya assert kecocokan dengan q asli), tetapi penyerang tidak bisa membuktikannya. Itu sebabnya v1 tidak boleh dikutip.
- v1 mencatat "timeout" hanya di 6 serangan. Klaim tidak terbukti di baris 266, EAS 8192 baris 35, dan ALL 8192 H2 baris 1645 tidak tertandai, jadi pernyataan v1 "10 MILP timeout" tidak menggambarkan masalahnya.
- **K2:** di DB penuh ALL, 35 (L = 4096) + 29 (L = 8192) serangan berubah. q_j = 1 pulih (kasus / non-kasus) turun 97,6 → 90,2% / 97,3 → 85,2% (L = 4096) dan 91,9 → 86,9% / 86,3 → 80,2% (L = 8192). Kueri pulih penuh (semua) turun, mis. 82 → 34% (non-kasus L = 4096).
- **Sel 1 RS dan split WP4 untuk q_j = 1 tidak berubah** dari v1 ke v2; hanya jumlah nol di satu serangan ALL 8192 H2 bergeser (99,4% tetap 99,4% setelah pembulatan).

## 4. Siapa melihat apa: C1 BFV single-key vs WP4b-A Paillier vs J1 [ANALISIS, tanpa run Paillier di LEAK1]

WP4b-A (`research_management/task_specs/WP4b_A_paillier_final.md`): klinisi memegang kunci Paillier dan mengenkripsi q per lokus; RS menjumlahkan
⟦|q|⟧ = Σ_j ⟦q_j⟧, menghitung ⟦Z_i⟧, wajib re-randomisasi r^N per rekam; klinisi mendekripsi Z_i. Isi tabel diambil dari REV16/REV27 dan
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3a–§3b; tidak ada klaim baru.

| Aspek | C1 BFV single-key (RS memegang sk) | WP4b-A Paillier (klinisi memegang sk) | J1 (3-of-3 + Enc2Share + MPC) |
|---|---|---|---|
| Cloud melihat | Ciphertext ⟦q⟧, ⟦x_i⟧, ⟦\|x_i\|⟧ (siaran offline), ⟦\|q\|⟧ (dihitung cloud dari ⟦q⟧), ⟦γ⟧ cek biner, ⟦Z_i⟧ (IND-CPA RLWE); parameter publik a, b, L, n, t, N, m_j, kunci rotasi | Tidak ada cloud terpisah (RS menghitung) | Ciphertext saja; parameter publik sama dengan C1 |
| RS / RS pemegang kunci melihat | Z_i semua i → **c_i semua i (100%, §2a)**, \|q\| (100%), bit hasil cek biner, sebagian q (§2b: JPT 0%, EAS 0–1,4%, ALL 57,5–76,7% q_j = 1 di 1 RS) | Ciphertext Paillier q_j dan ⟦\|q\|⟧ (IND-CPA, asumsi DCR); τ = a/b, L, x_i miliknya, identitas klinisi (untuk Budget B). Tidak melihat Z_i, c_i, \|q\| | Share aditif saja; tidak ada satu pihak pun yang mendekripsi Z_i atau \|q\| |
| Klinisi penanya melihat | Bit keluaran (Mode A/B), **asalkan** RS hanya merilis bit | **Z_i semua rekam** (PAIL1, CLAUDE.md §7 2026-12-01). Dengan a = 1 dan b ≥ max\|x_i\|, c_i dan \|x_i\| eksak; 6/6 τ primer WP4a memenuhi syarat ini (REV27 M2) | Bit keluaran saja |
| Klinisi jahat (q_j ∉ {0,1}) | Ditahan cek biner acak non-interaktif di BFV (k = 3, WP4 v4: ±77 ms; urutan (r⊙q)⊙(q − m)); r dipilih RS atau cloud dengan asumsi cloud ⟂ klinisi. Cek biner acak tanpa ZK bukan klaim baru (EdalatNejad dkk. PoPETs 2023, CLAUDE.md §4 #10) | **Tidak ditahan** tanpa NIZK O(L) per lokus (Shimizu 2015, CLAUDE.md §4 #10): kueri berbobot *superincreasing* membuka banyak alel x_i dalam 1 kueri (REV16 K1) | Cek biner di BFV dengan koin publik komite RS (bukan cloud); kebijakan kueri ditegakkan di MPC (CLAUDE.md §7 2026-12-01, 2026-12-06) |
| Asumsi non-kolusi | **Cloud ⟂ RS** (bila berkolusi, RS mendekripsi ⟦q⟧ langsung → q bocor 100%); pemilih r ⟂ klinisi | Tidak perlu untuk kerahasiaan q terhadap RS; kerahasiaan x_i terhadap klinisi butuh perbandingan interaktif 1 bit (Salem 2019, CLAUDE.md §4 #10) **dan** NIZK O(L) | Semi-honest, tahan kolusi hingga **M − 1 = 2** dari 3 RS; kolusi 3-dari-3 membuka kunci |
| Mode keluaran | Mode A (OR) dan Mode B (per rekam), bila RS merilis bit | Mode B saja (skor per rekam); Mode A butuh lapisan OR/MPC tambahan | Mode A dan Mode B |
| Penegakan kebijakan kueri (w_min, w_max, B) | RS melihat \|q\| → ditegakkan di RS | RS tidak melihat \|q\| → tidak bisa dicek tanpa protokol tambahan | Di dalam MPC |

Bacaan: C1 BFV memindahkan kebocoran ke **RS pemegang kunci** (tentang kueri q), WP4b-A Paillier ke **klinisi** (tentang pasien x_i). Keduanya
trade-off. Perbandingan BFV vs HE aditif sudah ada di literatur (EdalatNejad dkk. PoPETs 2023 Fig. 8, CLAUDE.md §4 #10); bukan klaim baru.

## 5. Angka yang aman untuk C1 (dari folder ini, v2)

Semua: latar REAL + spike-in SYNTHETIC, 1 seed spike-in; kueri non-kasus REAL (50 per tier) dan kasus SYNTHETIC (10 per tier).
1. RS pemegang kunci memulihkan **c_i eksak untuk 100% rekam** (1.500/1.500 serangan; 31.110/31.110 pasangan dengan Z dari dekripsi BFV) dan **|q| eksak** (1.500/1.500), di t = 1032193 dan t = 65537, juga dengan a = 2.
2. **DB 1 RS dari 3 (utama):** alel q_j = 1 kueri yang terbukti: JPT 0%; EAS 0% (non-kasus) dan 1,4% / 0% (kasus, L = 4096 / 8192); ALL **68,2% / 57,5%** (non-kasus REAL; per kueri median 66,7% [50,0–83,3] / 53,4% [33,9–74,8]) dan 76,7% / 58,8% (kasus).
3. **Split uji WP4 (Z BFV):** JPT 0%; EAS 10,3% / 1,2%; ALL 88,6% / 74,7% (kasus saja, 10 kueri per sel; kecil).
4. **Nol terbukti** (lokus polimorfik DB, 1 RS, metode c): JPT 22,9–54,6%; EAS 86,7–94,2%; ALL 98,8–99,9%.
5. DB penuh hanya boleh dikutip sebagai **batas atas** dengan catatan artefak panel (§1).

Jangan dikutip: angka v1 (diarsipkan); DB penuh tanpa catatan batas atas; angka per sel dengan 10 kueri sebagai estimasi populasi.

## 6. Yang belum diuji
- Verifikasi per lokus memakai HiGHS yang sama (formulasi biner per kolom, presolve mati); tidak ada solver kedua yang independen. Pembanding brute force hanya di 240 instans kecil (self-test).
- Satu seed spike-in (seed 0); 50 kueri non-kasus REAL dan 10 kueri kasus per tier.
- Penyerang hanya menghitung lokus yang **terbukti**. Inferensi probabilistik (LD, frekuensi alel) di atas sisa ketidakpastian tidak diukur, jadi angka q_j = 1 di §2b adalah **batas bawah** kebocoran ke RS.
- Kolom Paillier dan J1 di §4 adalah analisis; LEAK1 tidak menjalankan Paillier maupun MPC.
- Partisi H1–H3 satu kali (acak tetap); variasi antar partisi tidak diukur.
