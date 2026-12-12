# LEAK2 v1 — Kebocoran C1 ke rumah sakit pemegang kunci (KH) tentang pasien rumah sakit lain

**Label data:** latar **REAL** (vektor carrier 1000G chr22, WP1b) + spike-in **SYNTHETIC** (ClinVar PLA2G6, M = 4, m = 2, p = 1,0).
Benchmark terkontrol, bukan data klinis. Plaintext saja, tanpa enkripsi ulang, tanpa angka latensi.
**Brief:** `research_management/task_specs/LEAK2_keyholder_other_hospitals.md` (form Q62). **Pemicu:** review WP6c Mayor B
(`internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md`).
**Skrip:** `experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py` (selftest, run utama, `--crosscheck`).
**Berkas hasil (folder ini):** `…_v1_2026-12-07.json` (ringkasan + cek + SHA-256 input), `…_summary.csv`, `…_per_query.csv.gz`
(1 baris per seed × tier × L × DB × kueri), `…_alleles_ub.csv`, `process_log/66–68_*.txt`;
PNG `experiments/figures/process_log_2026-12-07/66–68_leak2_*_v1_2026-12-07.png`.

Ini **bukan klaim serangan baru**. Ini konsekuensi aljabar langsung dari model C1 single-key, ditulis sebagai keterbatasan C1 yang ditutup J1
(tidak ada pihak yang mendekripsi Z_i).

---

## 1. Model dan apa yang diketahui KH

- M = 3 rumah sakit mengenkripsi rekamnya dengan pk KH. KH mendekripsi slot 0 ⟦Z_i⟧ untuk **semua** rekam setiap kueri:
  Z_i = (a+b)c_i − a(|q| + |x_i|), c_i = ⟨q, x_i⟩.
- KH tahu a, b, dan |q|: |q| didekripsi pada langkah kebijakan; LEAK1 v2 juga memulihkannya dari DB KH sendiri pada 1.500/1.500 kueri.
- Untuk rekam rumah sakit lain, KH **tidak** tahu |x_i|. Jadi yang diketahui hanya **V_i = Z_i + a|q| = (a+b)c_i − a|x_i|**.
- Guard 2 berlaku untuk semua τ yang dipakai, sehingga nilai terdekripsi yang dipusatkan = Z_i bilangan bulat (dicek pada setiap pasangan).

**Himpunan solusi:** S_i = {(c, w) ∈ ℤ² : (a+b)c − a·w = V_i, 0 ≤ c ≤ min(|q|, w), 1 ≤ w ≤ w_max}. Tiga prior w_max:
- **w500**: w_max = 500, batas kebijakan Guard 1/2.
- **tiermax**: w_max = maks |x| panel tier sesudah penanaman, yaitu 93–95 / 168–170 (JPT), 36–38 / 73–75 (EAS), 32 / 53 (ALL) untuk L = 4096 / 8192.
  Ini prior kuat yang memakai maks seluruh tier.
- **khmax**: w_max = maks |x| rekam KH (H1) **di DB yang dievaluasi**. Ini lebih realistis daripada maks tier, tetapi bisa mengecualikan nilai sebenarnya.
  - **Cakupan (review LEAK2 m1):** pada DB = split uji (tabel utama), prior ini hanya memakai rekam H1 di split uji seed itu, bukan semua rekam milik KH.
  - KH pada deployment yang mengetahui semua rekamnya bisa punya maks ≥ nilai ini. Angka DB = seluruh panel tier (`…_summary.csv`) memakai semua rekam H1 di panel.

## 2. Bukti analitik singkat

**Proposisi 1 (satu τ).** Karena τ = a/b tereduksi, gcd(a, a+b) = gcd(a, b) = 1. Maka semua solusi bilangan bulat dari
(a+b)c − a·w = V_i berbentuk (c_i + a·k, |x_i| + (a+b)·k), k ∈ ℤ.
- Setiap batasan (0 ≤ c ≤ |q|, 1 ≤ w ≤ w_max, c ≤ w) linear dalam k. Jadi k yang layak membentuk satu interval bilangan bulat yang memuat 0.
- Akibatnya |S_i| = 1 **jika dan hanya jika** k = +1 dan k = −1 sama-sama tidak layak:
  - k = +1 tidak layak ⇔ c_i + a > |q| atau |x_i| + a + b > w_max.
  - k = −1 tidak layak ⇔ c_i < a atau |x_i| − a − b < 1 atau c_i > |x_i| − b.
- **Syarat cukup:** a + b ≥ w_max (langkah w lebih besar dari lebar jendela [1, w_max]). Untuk a = 1 ini sama dengan b + 1 ≥ w_max, yaitu argumen review Mayor B.
- Dengan w_max = 500 dan b ≤ 295 (semua τ Youden di sini), syarat cukup tidak pernah terpenuhi. Biasanya k = +1 layak, sehingga S_i tidak unik.

**Proposisi 2 (dua τ, q sama).** Dua persamaan (a₁+b₁)c − a₁w = V₁ dan (a₂+b₂)c − a₂w = V₂ mempunyai determinan
a₁b₂ − a₂b₁. Determinan ini ≠ 0 tepat ketika τ₁ ≠ τ₂. Dengan aturan Cramer, solusinya adalah c = (a₁V₂ − a₂V₁)/(a₁b₂ − a₂b₁)
dan w = ((a₁+b₁)V₂ − (a₂+b₂)V₁)/(a₁b₂ − a₂b₁). Hasilnya selalu unik, tanpa prior apa pun.

**Pengamatan.** |x_i| tidak bergantung pada q. Bila |x_i| sekali saja terbuka unik, c_i = (V_i + a|x_i|)/(a+b) langsung diperoleh pada
**setiap** kueri berikutnya, apa pun τ-nya.

## 3. Desain pengukuran

- **Seed 0–19**, tier JPT/EAS/ALL, L ∈ {4096, 8192}. Setiap seed dibangun ulang dari matriks REAL WP1b dengan fungsi
  `wp4a_plaintext_similarity_v2.py` **tanpa perubahan** (`global_split`, `choose_cases`, `plant_pattern`, `reserved_block`).
- **τ** = Youden per seed, dikalibrasi pada split kalibrasi seed itu (`wp4a_tau_runs_…csv`, t = 1032193). Semua τ berbentuk a/b dengan a ∈ {1, 2}.
  - b: JPT 72–157 / 106–295; EAS 37–60 / 66–110; ALL 18–45 / 31–80.
- **τ kedua** = setiap (a, b) lain yang berbeda dari daftar WP4 di manifest (t = 1032193, guard2_ok). Ada 5–7 pasangan per kueri.
- **Kueri** = 10 kasus SYNTHETIC split uji seed itu.
- **DB utama** = split uji seed itu (= DB WP4). DB sekunder = seluruh panel tier.
- **Partisi rumah sakit** = aturan LEAK1 v2 (permutasi seed 20261206 + 1000·indeks_tier + 1 atas sampel kept terurut; H1..H3).
  KH = H1, "lain" = H2 + H3.
- **Ukuran:** 1.200 kueri dan 415.412 pasangan (kueri × rekam rumah sakit lain) untuk DB = uji. Untuk DB = penuh: 825.592 pasangan.

## 4. Cek kebenaran (semua lulus)

| Cek | Hasil |
|---|---|
| Selftest acak: enumerasi = brute force; nilai sebenarnya ∈ S; Prop. 1 ⇔ \|S\| = 1; k membentuk interval; a+b ≥ w_max ⇒ unik; dua τ ⇒ unik dan = nilai sebenarnya | 2.735 instans OK (PNG 66) |
| Seed 0 hasil bangun ulang = matriks ekspor `X_*_seed0` (irisan 20 × N, bobot, sampel, split, kasus) | 6/6 tier × L |
| Untuk setiap seed, τ Youden yang diterapkan pada pasangan uji hasil bangun ulang menghasilkan TP/FP/FN/TN yang sama dengan WP4a | 120/120 |
| Solusi unik = nilai sebenarnya, prior w500 dan tiermax | **0 salah** |
| Dua τ: solusi unik = nilai sebenarnya; rumus tertutup Prop. 2 = nilai sebenarnya | **0 salah**; 100% kueri unik pada **semua** pasangan τ |
| Prop. 1 (rumus) = hasil enumerasi, pada setiap rekam dan prior | sama di semua pasangan |
| Cek silang independen: brute force Python murni dari `pairs_test_seed0_*.tsv` ekspor + partisi diturunkan ulang dari `rows_*.tsv`, seed 0, DB uji | 60 kueri / 21.136 pasangan; hitungan unik sama untuk ketiga prior (PNG 68) |
| SHA-256 input (24 berkas ekspor = manifest; tau_runs, skrip WP4a/LEAK1 tidak berubah selama run) | OK |

**Prior khmax:** solusi bisa unik tetapi salah, yaitu ketika |x_i| sebenarnya > maks |x| rekam KH di DB yang dievaluasi (DB uji: rekam H1 di split uji saja) sehingga nilai sebenarnya keluar dari prior.
- DB uji: 251 dari 415.412 pasangan (JPT 241, ALL 10, EAS 0); nilai sebenarnya keluar dari prior pada 2.653 pasangan.
- DB penuh: 477 dari 825.592 pasangan (semuanya JPT).
- Tidak pernah ada solusi unik yang salah bila nilai sebenarnya ada di dalam prior.
- Kolom `khmax_unique` di CSV hanya menghitung solusi unik **dan** benar.

## 5. Hasil utama (DB = split uji; median [min–maks] antar 20 seed; % pasangan kueri × rekam rumah sakit lain)

| Tier, L | b (τ = a/b) | Unik, w ≤ 500 | Unik, prior maks tier | Unik dan benar, prior maks KH (rekam H1 di split uji) | Tebakan "w terkecil" benar, w ≤ 500 | c_i ≥ 1 terbuka unik (% dari pasangan c_i ≥ 1), prior maks tier | Rekam yang \|x_i\|-nya terbuka di ≥ 1 dari 10 kueri | Dua τ, q sama: unik |
|---|---|---|---|---|---|---|---|---|
| JPT 4096 | 72–157 | 0 | 100 [91,9–100] | 94,5 [83,6–100] | 100 [91,9–100] | 100 [86,0–100] | 100 [96,7–100] | 100% |
| JPT 8192 | 106–295 | 0 | 100 [44,4–100] | 85,7 [39,5–94,7] | 100 [44,4–100] | 100 [21,7–100] | 100 [92,3–100] | 100% |
| EAS 4096 | 37–60 | 0 | 100 [100–100] | 98,8 [91,8–100] | 100 [100–100] | 100 [100–100] | 100 [100–100] | 100% |
| EAS 8192 | 66–110 | 0 | 100 [100–100] | 98,9 [92,8–100] | 100 [100–100] | 100 [100–100] | 100 [100–100] | 100% |
| ALL 4096 | 18–45 | 0 | 100 [19,2–100] | 100 [24,7–100] | 100 [98,7–100] | 100 [31,1–100] | 100 [20,4–100] | 100% |
| ALL 8192 | 31–80 | 0 | 100 [22,0–100] | 99,9 [22,0–100] | 100 [96,0–100] | 100 [27,7–100] | 100 [25,8–100] | 100% |

**Gabungan seluruh seed (prior maks tier, DB uji):** unik 99,4 / 89,6% (JPT), 100 / 100% (EAS), 91,2 / 90,8% (ALL).
Seed dengan 100% unik: JPT 18/20 dan 11/20, EAS 20/20 dan 20/20, ALL 15/20 dan 14/20 (L = 4096 / 8192).

**Seed 0 (τ operasional di manifest/T4C):** 100% unik dengan prior maks tier pada keenam tier × L. τ-nya 1/124, 1/219, 1/45, 1/85, 1/33, 1/59.
Hasil ini konsisten dengan Mayor B: b + 1 melebihi maks |x| di semua baris τ seed 0.

**Kapan tidak unik.** Seed bernilai rendah adalah seed yang τ Youden-nya kecil penyebutnya, sehingga a + b < maks |x|. Contoh:
- ALL 4096 seed 1: τ = 1/18, a+b = 19 < 32 → 19,2%.
- ALL 8192 seed 1: τ = 1/31 → 22,0%.
- JPT 8192 seed 16: τ = 1/106 → 44,4%.

Tepat seperti diprediksi Prop. 1 (rumus = enumerasi pada setiap rekam). Bahkan pada seed seperti ini:
- Tebakan "ambil w terkecil di S" dengan prior w ≤ 500 masih benar pada ≥ 96,0% pasangan di ALL dan ≥ 44,4% di JPT 8192. Ini **tebakan, bukan bukti**.
- Cukup satu kueri lain dengan τ penyebut besar, atau dua τ pada q yang sama, untuk membuka |x_i|. Sesudah itu c_i terbuka di semua kueri.

**Distribusi |S| (prior w ≤ 500, DB uji, gabungan seed):** |S| ∈ [3, 7] (JPT 4096), [2, 5] (JPT 8192), [7, 14] (EAS 4096), [4, 8] (EAS 8192),
[2, 22] (ALL 4096), [4, 16] (ALL 8192). Histogram per tier × L ada di JSON (`w500_size_hist_pct`).
- Dengan prior maks tier, |S| ∈ {1, 2}.
- Pasangan dengan |S| = 2: 0,6% (JPT 4096), 10,4% (JPT 8192), 0% (EAS), 8,8% (ALL 4096), 9,2% (ALL 8192).

**Pasien yang berbagi varian dengan kueri (c_i ≥ 1):** 51,9–66,0% / 71,0–84,4% pasangan (JPT), 7,0–14,0% / 13,7–21,1% (EAS),
3,7–7,9% / 6,8–11,9% (ALL). Median antar seed: 100% dari pasangan ini terbuka unik dengan prior maks tier (rentang lihat tabel).
Artinya KH tahu **berapa** varian langka yang dibagi pasien rumah sakit lain dengan kueri, bukan hanya bit cocok/tidak.

**DB = seluruh panel tier** memberi angka yang praktis sama: prior maks tier gabungan 99,4 / 89,0 / 100 / 100 / 91,2 / 90,8% (lihat `…_summary.csv`).

## 6. Dampak ke inferensi alel (tugas 4; murah, dikerjakan sebagian)

**Skenario terburuk untuk pengetahuan q:** KH mengetahui 10 kueri uji seed itu secara **eksak** (misalnya klinisi berkolusi dengan KH), serta c_i dan
|x_i| setiap rekam rumah sakit lain di DB uji (rekam kueri dikecualikan).
- Pemulihan alel memakai **iterated unit propagation** LEAK1 v2 (`Attack.propagate`, tanpa perubahan, kebijakan `external`). Tidak memakai ILP.
- Setiap nilai yang terbukti dicek terhadap nilai sebenarnya: **0 salah**.

**Hasil:**
- Alel carrier (x_{i,j} = 1) yang terbukti: median 0% di semua tier × L; maks 0,28% (ALL 4096).
- Rekam dengan ≥ 1 alel carrier terbukti: maks 2,3%.
- Rekam yang tertentu penuh: maks 0,12% (ALL 4096).
- Yang terbukti hampir hanya nol: alel x_{i,j} = 0 pada lokus pendukung kueri dengan c_i = 0 (`x_zeros_proven` di `…_alleles_ub.csv`).

**Tafsiran:** dengan 10 kueri, kebocoran ke KH tentang pasien rumah sakit lain berada pada tingkat **hitungan** (c_i, |x_i|), bukan tingkat alel.
Ini **bukan batas atas** kemampuan penyerang:
- ILP, inferensi LD/haplotipe, dan kueri yang dipilih adaptif (mis. q satu lokus, yang dicegah oleh w_min) **tidak diukur**.
- Angka ini adalah hasil metode propagasi pada set kueri realistis, bukan jaminan.

## 7. Kalimat yang aman dikutip di naskah (Inggris; bukan klaim serangan baru)

Mengganti "(unquantified here; …)" (b. 91) / "unquantified $(a+b)c_i - a|\mathbf{x}_i|$" (b. 158):

> "For a record of another hospital, the KH learns $V_i = (a+b)c_i - a|\mathbf{x}_i|$. Since $\gcd(a, a+b) = 1$, the solutions
> $(c, w)$ are spaced by $(a, a+b)$, so $(c_i, |\mathbf{x}_i|)$ is unique whenever $a + b \ge w_{\max}$ for a prior $1 \le |\mathbf{x}_i| \le w_{\max}$,
> and two queries with the same $\mathbf{q}$ at different $\tau$ always determine it. On our benchmark (REAL 1000G background,
> SYNTHETIC spike-in; 20 seeds, Youden $\tau$), a prior $|\mathbf{x}_i| \le \max$ tier weight makes $(c_i, |\mathbf{x}_i|)$
> unique for a median of 100\% of the other hospitals' records in every tier (seed minimum 19--44\% when $a+b$ is below that
> maximum), and every unique solution equals the truth. Since $|\mathbf{x}_i|$ does not depend on $\mathbf{q}$, once revealed it
> yields $c_i$ in every later query. J1 removes this leakage because no party decrypts $Z_i$."

Versi lebih pendek, bila ruang sempit:

> "…from which the KH recovers $c_i$ and $|\mathbf{x}_i|$ of the other hospitals' patients (median 100\% of records with a
> tier-maximum weight prior; always with two $\tau$ on the same $\mathbf{q}$; measured, REAL background with SYNTHETIC spike-in)."

**Yang tidak boleh ditulis:**
- Klaim serangan baru.
- "KH reconstructs the other hospitals' genomes". Itu tidak diukur, dan propagasi dengan 10 kueri hampir tidak membuktikan alel carrier.
- Angka di luar folder ini.

## 8. Keterbatasan

1. **Prior maks tier memakai maksimum seluruh tier (oracle).** Prior yang lebih realistis = maks rekam KH sendiri.
   - Pada DB uji, "rekam KH sendiri" = rekam H1 di split uji seed itu saja (review LEAK2 m1), bukan semua rekam KH.
   - Prior KH penuh untuk DB uji tidak dihitung ulang. Prior penuh bernilai ≥ prior ini: nilai sebenarnya lebih jarang keluar dari prior, tetapi |S| bisa sama atau lebih besar.
   - Prior ini memberi 85,7–100% (median) unik dan benar.
   - Prior ini juga mengecualikan nilai sebenarnya pada 0–16% pasangan per seed (JPT paling banyak) dan menghasilkan 251 solusi unik yang salah (DB uji).
   - Prior Bayes dari distribusi |x| rekam KH tidak diukur. Tebakan "w terkecil" dengan w ≤ 500 sudah mendekati batas itu.
2. **|q| dianggap diketahui KH.** Ini sesuai C1 (didekripsi pada langkah kebijakan; LEAK1 v2: 1.500/1.500 dari formula maks).
3. **Dua τ pada q yang sama** bergantung pada kebijakan Query Budget per τ, yang berada di luar protokol C1. Hasilnya analitik (Prop. 2) dan terverifikasi (0 salah).
4. **Inferensi alel** hanya diukur dengan unit propagation dan 10 kueri yang diketahui eksak. ILP, LD, dan kueri adaptif tidak diukur.
5. **Satu desain spike-in** (PLA2G6, m = 2, p = 1,0), satu aturan partisi (LEAK1), dan τ Youden per seed.
   - Uniknya solusi ditentukan oleh a + b relatif terhadap maks |x|. Jadi τ dengan penyebut lebih kecil (mis. objektif F1, b = 16–29 di ALL) memberi keunikan lebih rendah dengan satu kueri.
   - Dua τ tetap selalu unik.
6. **Seed 1–19 dibangun ulang dari WP1b** (bukan berkas ekspor). Kesetaraannya dicek lewat seed 0 (= ekspor) dan 120/120 matriks konfusi WP4a.

## 9. Reproduksi

```
OMP_NUM_THREADS=1 nice -n 19 python3 experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py --selftest
OMP_NUM_THREADS=1 nice -n 19 python3 experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py          # ±45 s
OMP_NUM_THREADS=1 nice -n 19 python3 experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py --crosscheck
```
Python 3.12.3, numpy 1.26.4, OMP_NUM_THREADS = 1. Pembacaan WP1b memerlukan `data/processed/wp1b_carrier_REAL_2026-12-01/`
(SHA-256 dicek oleh `load_real` WP4a).
