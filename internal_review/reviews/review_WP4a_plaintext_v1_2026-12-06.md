# Review Independen REV24 — WP4a (Similarity Plaintext, ROC/PR, & Kalibrasi τ)

- **Tanggal review:** 2026-12-06
- **Reviewer:** Antigravity Review Thread (`Gemini 4 Neon (XHigh)`, independen, read-only kecuali berkas ini)
- **Brief acuan:** `research_management/task_specs/REV24_review_WP4a.md` dan `research_management/task_specs/WP4a_plaintext_similarity_roc_tau.md`
- **Objek yang direview:**
  - Skrip: `experiments/scripts/wp4a_plaintext_similarity.py` (SHA-256 terverifikasi: `8dfc608eaaad5e591e86e14e8d6a443db51107b2092980b581f0fdce99954ad3`)
  - Hasil: `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/` (`wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.{md,json}`, 6 berkas `.csv`, `process_log/01–03`)
  - Bahan WP4: `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (6 `X_*.npy`, 6 `rows_*.tsv`, 6 `reserved_cols_*.tsv`)
  - Grafik: `experiments/figures/wp4a_roc_primary_SYNTHETIC_v1_2026-12-06.png`
  - Pembanding integritas & aturan: `CLAUDE.md` (§3–§7), `data/processed/wp1b_carrier_REAL_2026-12-01/manifest_REAL.json`, `internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md` (REV17)

---

## 1. Putusan

**PUTUSAN: `TERIMA DENGAN REVISI` (0 `KRITIS`, 4 `MAYOR`, 5 `MINOR`).**

Ringkasan alasan putusan:
1. **Inti numerik, kebenaran algoritma, pelabelan, dan integritas data REAL bersih total:**
   - Seluruh 6 matriks latar `REAL` WP1b cocok SHA-256 dengan `manifest_REAL.json` (`6/6`), dan 3 matriks ClinVar-in-1000G tidak berubah (`3/3`). Sub-blok latar seluruh 6 matriks ekspor `X_*.npy` bit-identik dengan latar `REAL`, penanaman OR di 4 kolom `PLA2G6` cocok bit-per-bit, `60` kolom `UNUSED` bernilai `0` semua, dan `Guard 1` (`1 ≤ |x_i| ≤ 168 ≤ 500`) terpenuhi.
   - **Zero leakage:** `0` konflik split lintas-tier (`JPT ⊂ EAS ⊂ ALL`) pada seluruh `1.200` baris kasus lintas `20` seed dan seluruh `6` berkas `rows_*.tsv` seed 0; `0` sampel uji JPT masuk kalibrasi EAS/ALL; `0` sampel buangan `ALL_L4096` terpilih sebagai kasus; kalibrasi `τ` murni menggunakan split kalibrasi.
   - **Replikasi independen 100% eksak:** `--selftest` lulus (`exit 0`); re-implementasi independen reviewer (tanpa memakai kode WP4a) pada seed `0–2` cocok pada `576/576` nilai AUC/AUPRC (`galat maks 0,00e+00` / `1,11e-16`), `288/288` matriks konfusi uji `Z ≥ 0` vs `Fraction` (`0` mismatch), dan `24/24` keluaran `calibrate()` eksak berbasis `Fraction` pada seed 0; seluruh tabel §2–§6 Markdown cocok `0` mismatch terhadap JSON dan CSV.
2. **Alasan `TERIMA DENGAN REVISI` (bukan `TERIMA` langsung):**
   - **`M1` (`MAYOR`):** Bug cakupan kode pada verifikasi all-pairs seed 0 (`wp4a_plaintext_similarity.py:618-635`): karena dijalankan di dalam iterasi `seed == 0`, kode hanya memeriksa `16` nilai `τ` unik dari seed 0 (`13.193.184` pasangan), bukan seluruh `175` nilai `τ` unik lintas 20 seed (`180.140.182` pasangan) sebagaimana diklaim di Markdown baris `140`. *(Reviewer sudah memverifikasi independen seluruh `175` `τ` → `0` mismatch, sehingga kesetaraan matematis benar, tetapi bug kode/klaim wajib diperbaiki.)*
   - **`M2` (`MAYOR`):** Ketegangan keamanan–utilitas besar yang belum diungkap: seluruh `τ` terkalibrasi (`1/19` hingga `1/145`) secara matematis **bertentangan dengan kebijakan `a·w_min > b` (`τ_min > 1/w_min`)** di `CLAUDE.md` §7 (2026-11-27), karena memaksakan `a·w_min > b` akan menolak **75,3%–100,0% pasien REAL** di 1000G. Selain itu, FPR per-rekam WP4a (`0,022–0,434`) membuat Mode A OR per rumah sakit (J1) ber-FPR `≈ 100%`. Wajib disinkronkan sebelum WP4 & draf C1 agar tidak terjadi kontradiksi internal.
   - **`M3` (`MAYOR`):** Pengungkapan eksplisit di Markdown belum memadai untuk definisi asumsi `ASSUMED_HOMREF` (pada `PLA2G6_M10`), catatan `2/5` lokus `1★` pada `ARSA_M5`, serta ketidakstabilan `τ` (perlu median/IQR/rentang desimal `τ` dan tabel perbandingan `Youden` di Markdown).
   - **`M4` (`MAYOR`):** Folder ekspor WP4 (`data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/`) belum memuat `manifest_SYNTHETIC.json` mandiri, daftar kanonik `τ` uji WP4 (operasional + *stress-test* Guard 2), maupun spesifikasi penuh vektor masker `m_j` untuk seluruh `n = 8192` slot (termasuk `j ≥ L` saat `L = 4096`).

---

## 2. Daftar Temuan Bernomor

### M1 — `[MAYOR]` Bug cakupan verifikasi all-pairs §5: kode hanya memeriksa `τ` seed 0 (16 nilai), tetapi Markdown mengklaim seluruh `τ` lintas semua seed (175 nilai)
- **Lokasi:** `experiments/scripts/wp4a_plaintext_similarity.py:618-635, 880-881`; `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md:140-149`; `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.json` (`verify_all_pairs_primary_seed0`).
- **Bukti:**
  - Blok `if s["primary"] and seed == 0:` berada di dalam loop `for seed in range(a.seeds):`. Saat `seed == 0` berjalan, `tau_rows` baru berisi baris dari `seed == 0` saja, sehingga filter `taus = sorted({(r["a"], r["b"]) for r in tau_rows ...})` hanya mengumpulkan `2–4` nilai `τ` per `(tier, L)` (total `16` nilai `τ`), bukan seluruh `175` nilai `τ` yang terpilih lintas 20 seed.
  - Perintah verifikasi reviewer:
    ```bash
    python3 -I -c "
    import csv, json
    js = json.load(open('experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.json'))
    tau_csv = list(csv.DictReader(open('experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv')))
    for v in js['verify_all_pairs_primary_seed0']:
        tier, L = v['tag'].split('_L'); L = int(L)
        chk = {(x['a'], x['b']) for x in v['taus']}
        s0  = {(int(r['a']), int(r['b'])) for r in tau_csv if r['config']=='PLA2G6_M4_m2_p100' and r['tier']==tier and int(r['L'])==L and int(r['seed'])==0}
        sall = {(int(r['a']), int(r['b'])) for r in tau_csv if r['config']=='PLA2G6_M4_m2_p100' and r['tier']==tier and int(r['L'])==L}
        print(v['tag'], 'checked=', len(chk), 'seed0=', len(s0), 'eq=', chk==s0, 'all20=', len(sall), 'missing=', len(sall-chk))
    "
    ```
  - Keluaran:
    ```text
    JPT_L4096: checked=3, seed0_taus=3 (eq=True), all_20_seeds_taus=29 (MISSING 26 taus!)
    JPT_L8192: checked=3, seed0_taus=3 (eq=True), all_20_seeds_taus=44 (MISSING 41 taus!)
    EAS_L4096: checked=2, seed0_taus=2 (eq=True), all_20_seeds_taus=15 (MISSING 13 taus!)
    EAS_L8192: checked=4, seed0_taus=4 (eq=True), all_20_seeds_taus=31 (MISSING 27 taus!)
    ALL_L4096: checked=2, seed0_taus=2 (eq=True), all_20_seeds_taus=23 (MISSING 21 taus!)
    ALL_L8192: checked=2, seed0_taus=2 (eq=True), all_20_seeds_taus=33 (MISSING 31 taus!)
    ```
  - Verifikasi independen reviewer atas seluruh `175` nilai `τ` lintas 20 seed pada keenam matriks `seed 0` (`X_*.npy`):
    ```text
    JPT_L4096: all 29 distinct taus across 20 seeds x 5356 unordered pairs -> mismatches=0, Z in [-346, 1910]
    JPT_L8192: all 44 distinct taus across 20 seeds x 5356 unordered pairs -> mismatches=0, Z in [-1340, 8635]
    EAS_L4096: all 15 distinct taus across 20 seeds x 126756 unordered pairs -> mismatches=0, Z in [-71, 565]
    EAS_L8192: all 31 distinct taus across 20 seeds x 126756 unordered pairs -> mismatches=0, Z in [-266, 1459]
    ALL_L4096: all 23 distinct taus across 20 seeds x 3069003 unordered pairs -> mismatches=0, Z in [-118, 603]
    ALL_L8192: all 33 distinct taus across 20 seeds x 3131253 unordered pairs -> mismatches=0, Z in [-204, 2502]
    TOTAL across all 20-seed taus on seed 0 all-pairs: 0 mismatches / 180140182 pair-tau evaluations
    ```
- **Usulan perbaikan:** Pindahkan blok pengumpulan `taus` dan `verify_Z_vs_rational` all-pairs (atau cukup simpan pasangan unik `(inter, union)` dari `Gfull` seed 0) ke **setelah** loop `for seed in range(a.seeds):` agar klaim *"for every τ selected for that tier × L over all seeds"* benar secara faktual (`175` nilai `τ`, `180.140.182` evaluasi pasangan-τ, biaya waktu `< 1` detik jika menggunakan `(inter, union)` unik).

### M2 — `[MAYOR]` Kontradiksi kuantitatif antara `τ` terkalibrasi WP4a dengan kebijakan kueri `a·w_min > b` (`CLAUDE.md` §7 2026-11-27) serta implikasi FPR terhadap Mode A J1
- **Lokasi:** `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md:89-105`; `CLAUDE.md:402, 407`.
- **Bukti:**
  - Kebijakan `τ_min > 1/w_min` (`a·w_min > b`, hasil T2/WP10 di `CLAUDE.md` §7 2026-11-27) dirancang untuk memblokir kecocokan dengan irisan `c = 1`. Namun di bawah heterogenitas alel `PLA2G6 M = 4, m = 2`, **`4/6 = 66,7%`** pasangan kasus–kasus hanya berbagi `c = 1` lokus patogenik (`J = 1 / (|q| + |x| − 1) < 1 / |q|`), sehingga setiap `τ` yang mendeteksi pasangan `c = 1` **pasti memenuhi `τ < 1 / |q|`**.
  - Perhitungan reviewer atas `w_min` minimum yang dibutuhkan agar `a·w_min > b` terpenuhi pada median `τ` terkalibrasi (`t = 1032193`, `PLA2G6_M4_m2_p100`) terhadap distribusi bobot latar `REAL`:
    ```text
    JPT_L4096 F1    : med_tau=0.00955 -> req w_min=105, real frac(|x|<w_min)=100.0% | avg test FPR=0.2963 -> ModeA P(FP|N=104)=1.0000
    JPT_L4096 Youden: med_tau=0.00779 -> req w_min=129, real frac(|x|<w_min)=100.0% | avg test FPR=0.3617 -> ModeA P(FP|N=104)=1.0000
    JPT_L8192 F1    : med_tau=0.00722 -> req w_min=139, real frac(|x|<w_min)= 76.0% | avg test FPR=0.4135 -> ModeA P(FP|N=104)=1.0000
    JPT_L8192 Youden: med_tau=0.00689 -> req w_min=146, real frac(|x|<w_min)= 83.7% | avg test FPR=0.4336 -> ModeA P(FP|N=104)=1.0000
    EAS_L4096 F1    : med_tau=0.02247 -> req w_min= 45, real frac(|x|<w_min)=100.0% | avg test FPR=0.0698 -> ModeA P(FP|N=504)=1.0000
    EAS_L4096 Youden: med_tau=0.02105 -> req w_min= 48, real frac(|x|<w_min)=100.0% | avg test FPR=0.0732 -> ModeA P(FP|N=504)=1.0000
    EAS_L8192 F1    : med_tau=0.01466 -> req w_min= 69, real frac(|x|<w_min)= 99.8% | avg test FPR=0.0839 -> ModeA P(FP|N=504)=1.0000
    EAS_L8192 Youden: med_tau=0.01149 -> req w_min= 88, real frac(|x|<w_min)=100.0% | avg test FPR=0.1291 -> ModeA P(FP|N=504)=1.0000
    ALL_L4096 F1    : med_tau=0.05299 -> req w_min= 19, real frac(|x|<w_min)= 91.2% | avg test FPR=0.0219 -> ModeA P(FP|N=835)=1.0000
    ALL_L4096 Youden: med_tau=0.03078 -> req w_min= 33, real frac(|x|<w_min)=100.0% | avg test FPR=0.0382 -> ModeA P(FP|N=835)=1.0000
    ALL_L8192 F1    : med_tau=0.04350 -> req w_min= 23, real frac(|x|<w_min)= 75.3% | avg test FPR=0.0314 -> ModeA P(FP|N=835)=1.0000
    ALL_L8192 Youden: med_tau=0.01695 -> req w_min= 60, real frac(|x|<w_min)=100.0% | avg test FPR=0.0685 -> ModeA P(FP|N=835)=1.0000
    ```
  - Artinya, memaksakan `a·w_min > b` pada `τ` terkalibrasi menolak **75,3%–100,0% pasien REAL**; sebaliknya memaksakan `τ > 1/w_min` pada `w_min` realistis hanya akan menangkap kecocokan `c ≥ 2` (plafon TPR jatuh dari `5/6 = 83,3%` menjadi `1/6 = 16,7%`).
  - Selain itu (untuk J1), pada FPR per-rekam `0,022–0,434`, gerbang Mode A OR per rumah sakit (`N = 104 / 504 / 835`) akan memicu *false positive* rumah sakit dengan probabilitas `1 − (1 − FPR)^N ≈ 1,0000` (nyaris 100%).
- **Usulan perbaikan:**
  - Tambahkan bagian singkat "Implikasi untuk Kebijakan Kueri C1 (`w_min, τ_min`) & J1" di laporan WP4a dan sinkronkan ke spesifikasi C1/WP4: nyatakan jujur bahwa `a·w_min > b` **tidak kompatibel** dengan pendeteksian pasangan `c = 1` di bawah heterogenitas alel (ini justru **hasil empiris trade-off privasi–utilitas yang kuat** untuk C1/J1, bukan sesuatu yang disembunyikan!). Putuskan secara eksplisit sebelum WP4: di C1, `w_min` hanya menegakkan batas bawah bobot realistis (`Guard 1`, mis. `w_min ≥ 1` atau persentil bawah kohort) sementara pertahanan terhadap probe `c = 1` bertumpu pada Query Budget `B` (bukan `a·w_min > b`), dan di J1 perhitungkan motivasi Jaccard tingkat gen + ambang yang lebih ketat untuk Mode A.

### M3 — `[MAYOR]` Pengungkapan prosa di Markdown kurang lengkap untuk `ASSUMED_HOMREF`, `ARSA 1★`, ketidakstabilan `τ` (median/IQR), dan hasil `Youden`
- **Lokasi:** `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md:7-23, 89-107`; `experiments/scripts/wp4a_plaintext_similarity.py:808-873`.
- **Bukti:**
  1. `ASSUMED_HOMREF` hanya dijelaskan dalam docstring `wp4a_plaintext_similarity.py:15-16`. Di `.md`, hanya tertera teks singkat `(2★, ASSUMED 0/0)` di baris `22` tanpa penjelasan apa artinya (situs ClinVar P/LP absen dari daftar situs 1000G diasumsikan homozigot REF `0/0`, serta risiko *false negative* cakupan rendah ~7,4× 1000G), dan tanpa catatan eksplisit bahwa `2/5` lokus `ARSA_M5` (`51064081:G:T` dan `51064668:C:A`) hanya berstatus ClinVar `1★` (sedangkan `PLA2G6` seluruhnya `2★`).
  2. Tabel §4 `.md` hanya menampilkan objektif `F1` (`Youden` hanya ada di JSON/CSV), padahal `Youden` unggul dalam stabilitas dan bahkan menghasilkan `test F1` lebih tinggi pada `JPT`/`EAS` (lihat §4 di bawah).
  3. Kolom `τ chosen (count over seeds)` di §4 `.md` menampilkan 5 pecahan terbanyak (`1/78 ×2, 1/125 ×2, … (16 distinct)`) tanpa **median, IQR, atau rentang `[min, max]` nilai desimal `τ`**, sehingga skala variasi numerik `τ` (mis. ayunan `4,3×` di `ALL_L8192`: `[0,0167; 0,0714]`, `CV = 0,46`) tidak terbaca langsung dari laporan Markdown.
- **Usulan perbaikan:** Perbarui generator Markdown di `wp4a_plaintext_similarity.py:808-873` untuk: (a) menambahkan 2–3 kalimat eksplisit di §1 mengenai makna & keterbatasan `ASSUMED_HOMREF` pada `6/10` lokus `PLA2G6_M10` dan `2/5` lokus `1★` pada `ARSA_M5`; (b) menambahkan kolom `median τ [IQR]` (atau `[min, max]`) di §4; dan (c) menyertakan tabel `Youden` di §4 `.md` berdampingan dengan `F1`.

### M4 — `[MAYOR]` Bahan serah-terima WP4 (`data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/`) belum lengkap sebagai kontrak antarmuka WP4
- **Lokasi:** `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (berisi 18 berkas: 6 `X_*.npy`, 6 `rows_*.tsv`, 6 `reserved_cols_*.tsv`); `experiments/scripts/wp4a_plaintext_similarity.py:636-664`.
- **Bukti:**
  - Secara isi data, seluruh 6 matriks `X_*.npy` dan berkas TSV sudah bersih dan terverifikasi penuh (`6/6` SHA-256 cocok JSON, biner `{0,1}`, latar bit-identik `REAL`, `60` slot `UNUSED` bernilai `0` dengan `m_j = 0`, `4` slot `PLA2G6` dengan `m_j = 1`, `10` kasus calib + `10` kasus test konsisten lintas-tier).
  - Namun untuk menjalankan WP4 (BFV OpenFHE + uji 0-mismatch BFV vs plaintext) tanpa keputusan ad-hoc, masih kurang tiga elemen antarmuka:
    1. **Tidak ada `manifest_SYNTHETIC.json` di folder ekspor** (SHA-256 `X_*.npy` hanya ada di `experiments/results/.../wp4a_plaintext_*.json`), berbeda dari pola WP1b (`manifest_REAL.json`).
    2. **Tidak ada daftar `τ` uji WP4 yang dikunci:** terdapat `12–20` pecahan unik per `(tier, L)` lintas 20 seed; WP4 perlu penetapan eksplisit `τ` operasional per `(tier, L)` (untuk tabel utama C1) plus `τ` *stress-test* Guard 2 (mis. `b` terbesar seperti `2/297` atau pasangan uji `t = 1032193` vs `t = 65537`).
    3. **Definisi masker `m_j` di `reserved_cols_*.tsv` hanya mencantumkan 64 kolom `[L−64, L)`**, belum menuliskan secara eksplisit dalam manifest aturan lengkap untuk seluruh slot ring `0 ≤ j < n = 8192`: `m_j = 1` pada `[0, L−64)` (latar) dan `[L−64, L−64+M)` (`4` lokus aktif), serta **`m_j = 0` pada `[L−64+M, L)` (`60` slot `UNUSED`, REV17 M1) dan `[L, n)` (`4096` slot padding saat `L = 4096`)**.
- **Usulan perbaikan:** Tambahkan `manifest_SYNTHETIC.json` di `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (atau kunci seluruh poin di atas dalam brief WP4) mencakup SHA-256 6 `.npy`, aturan penuh masker `m_j` sepanjang `n = 8192`, daftar `(a, b)` uji WP4, dan acuan pasangan uji (`10` kueri `test` seed 0 × `N` rekam atau seluruh split `test`). Matriks `X_*.npy` sendiri **tidak perlu** diubah.

### m1 — `[MINOR]` `calibrate()` Youden tidak menyertakan ambang kosong (`τ > max J`), menghasilkan `cal_obj < 0` dan `test_precision = NaN` pada `JPT_L8192, t = 65537`
- **Lokasi:** `experiments/scripts/wp4a_plaintext_similarity.py:190-220`; `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`; `wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md:106`.
- **Bukti:**
  - Cek terhadap seluruh `2.400` baris `wp4a_tau_runs_*.csv` menemukan `3` baris dengan `cal_obj ≤ 0` dan `4` baris dengan `test_precision = nan` (semuanya pada `JPT_L8192`, `Youden`, `t = 65537`):
    ```text
    PLA2G6_M4_m2_p100  JPT_L8192 seed=8  Youden t=65537 a/b=1/17 cal_obj=-0.002381 cal_TPR=0.000 cal_FPR=0.002381 -> test TP=0, FP=0 (prec=nan)
    PLA2G6_M4_m2_p100  JPT_L8192 seed=18 Youden t=65537 a/b=4/69 cal_obj=+0.019841 cal_TPR=0.022 cal_FPR=0.002381 -> test TP=0, FP=0 (prec=nan)
    PLA2G6_M10_m2_p100 JPT_L8192 seed=8  Youden t=65537 a/b=1/17 cal_obj=-0.002381 -> test TP=0, FP=0 (prec=nan)
    PLA2G6_M10_m2_p100 JPT_L8192 seed=14 Youden t=65537 a/b=1/65 cal_obj=-0.001587
    ```
  - Penyebab: `Guard 2` untuk `t = 65537, w = 500` memaksa `b − a ≤ 65`, sehingga `τ ≥ 1/66 ≈ 0,01515`. Pada `JPT_L8192` (`median |x_bg| = 125`, `J` untuk `c = 1–2` sekitar `1/250–1/125`), batas `1/66` memotong habis daerah positif kurva ROC, dan karena `calibrate()` tidak menyertakan ambang kosong (`τ = 1/1`, Youden = `0`), fungsi memilih ambang dengan Youden negatif (`1/17`, `cal_TP = 0, cal_FP = 1`).
  - Catatan di `md:106` (*"Test precision is undefined for a seed with no predicted positive..."*) tidak pernah terpicu pada satu pun baris F1 (`0/1.200`), melainkan hanya pada `4/1.200` baris Youden (`t = 65537`) yang belum ditampilkan di Markdown.
- **Usulan perbaikan:** Saat revisi skrip untuk `M1`/`M3`, pertimbangkan menandai `cal_obj ≤ 0` (atau menyertakan kandidat kosong `1/1` dengan Youden `0`) dan laporkan jumlah seed `n_pred_pos = 0` di tabel `Youden` untuk `t = 65537` sebagai bukti tambahan bahwa `t = 65537` tidak layak untuk `JPT_L8192`.

### m2 — `[MINOR]` Ketidaktepatan redaksi kecil pada §1 Markdown & verifikasi biner matriks ClinVar
- **Lokasi:** `experiments/scripts/wp4a_plaintext_similarity.py:259-282, 665-666, 806-807, 823`; `wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md:5, 24`.
- **Bukti:**
  1. Baris `5` `.md` menulis *"SHA-256 of 9 files checked against the WP1b manifest before the run and unchanged after it."* Faktanya, `manifest_REAL.json` hanya memuat SHA-256 untuk **6** berkas `carrier_bg_*_REAL.npy`; **3** berkas `clinvar_plp_in1000G_*_REAL.npy` tidak ada di `manifest_REAL.json` (hanya di-hash sebelum dan sesudah run agar dipastikan tidak berubah).
  2. Baris `24` `.md` menulis *"REAL ALT carriers at the pool loci before planting (seed 0; per locus in pool order)"*; padahal jumlah karier REAL sebelum penanaman tidak bergantung pada `seed 0` (frasa muncul hanya karena dicatat di blok `if seed == 0:`).
  3. `load_real()` tidak memanggil cek biner `np.isin(cv_mat, (0, 1)).all()` pada 3 matriks ClinVar (meskipun telah diverifikasi biner oleh REV17 dan dicek ulang oleh reviewer).
- **Usulan perbaikan:** Koreksi redaksi menjadi *"6 background matrices checked against the WP1b manifest + 3 ClinVar-in-1000G matrices hashed before/after (all 9 unchanged)"*, hapus frasa `seed 0;` pada baris `24`, dan tambahkan cek `np.isin(..., (0, 1)).all()` di `load_real()`.

### m3 — `[MINOR]` Sisa populasi berukuran ganjil selalu masuk `test` di `global_split()` & kasus `n_planted = 0` pada ablasi `p = 0,85`
- **Lokasi:** `experiments/scripts/wp4a_plaintext_similarity.py:338-340, 357-365`; `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_planted_SYNTHETIC_spikein_REAL_bg.csv`.
- **Bukti:**
  1. Baris `338`: `half = len(ids) // 2` selalu mengalokasikan kelebihan `1` sampel dari setiap populasi berukuran ganjil ke `test` (sehingga setiap seed: `EAS` = `250 calib / 254 test`, `ALL_L8192` = `1244 calib / 1259 test`, `ALL_L4096` = `1232 calib / 1246 test`). Tidak ada kebocoran dan dampaknya sangat kecil (`~0,8–1,2%`), tetapi membuat ukuran split sedikit asimetris secara sistematis.
  2. Pada ablasi `PLA2G6_M4_m2_p085`, penarikan independen `p = 0,85` per lokus (`m = 2`) menghasilkan distribusi `n_planted = {0: 22, 1: 296, 2: 882}` dari `1.200` kasus (**`22` kasus atau `1,83%`** tidak ditanami satu pun varian patogenik — sesuai ekspektasi teoretis `0,15² = 2,25%` — tetapi tetap berlabel `is_case = 1`).
- **Usulan perbaikan:** Tidak perlu mengubah desain ablasi jika `p = 0,85` dimaksudkan sebagai sensitivitas deteksi independen per alel, **tetapi wajib catat eksplisit** di teks metode bahwa `22/1.200` kasus pada `p = 0,85` menerima `0` varian tanam (menguji efek *missed calls*), atau tambahkan catatan kecil bahwa populasi ganjil memberi `+1` sampel ke `test`.

### m4 — `[MINOR]` Kurva biru `Jaccard` hampir tertutup total oleh kurva hijau `cosine` pada grafik ROC
- **Lokasi:** `experiments/scripts/wp4a_plaintext_similarity.py:750-771`; `experiments/figures/wp4a_roc_primary_SYNTHETIC_v1_2026-12-06.png`.
- **Bukti:** Inspeksi visual langsung terhadap `wp4a_roc_primary_SYNTHETIC_v1_2026-12-06.png` menunjukkan karena `cosine` (hijau solid, `lw=1.6`) digambar tepat setelah `Jaccard` (biru solid, `lw=1.6`) dan kedua kurva nyaris berimpit (`AUC` identik hingga 3 desimal pada `JPT`/`EAS`, selisih `0,000–0,002` pada `ALL`), garis biru `Jaccard` nyaris tidak tampak di 6 panel (hanya sedikit terlihat di sudut lutut `ALL_L8192`).
- **Usulan perbaikan:** Untuk figur C1, gambar `Jaccard` lebih tebal (`lw=2.2`, `zorder=3`) dan `cosine` sebagai garis putus-putus (`ls="--"`, `lw=1.4`, `zorder=4`) agar kedua kurva terlihat jelas. Pastikan keterangan figur juga menjelaskan selisih `0,001` antara `pooled AUC` pada figur dengan `mean ± sd` lintas 20 seed pada tabel.

### m5 — `[MINOR]` *Simpson's paradox* & pergeseran tertil pada kontrol `norm-only` di `ALL_L4096` wajib dijelaskan saat penulisan makalah
- **Lokasi:** `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md:40, 181-188`.
- **Bukti:** Pada `ALL_L4096`, `norm-only AUC` agregat adalah `0,627 ± 0,068`, tetapi di dalam strata super-populasi non-AFR (yang memiliki latar belakang sangat jarang, median `|x_bg| = 4–5`, lihat REV17 `m3`), penambahan `+2` bit menaikkan `norm-only AUC` menjadi **`0,757` (EUR), `0,736` (EAS), `0,711` (SAS)** dan **`0,723` pada tertil rendah** (sebaliknya turun ke **`0,450 < 0,5`** pada tertil tinggi karena kasus yang terdorong keluar dari tertil menengah menumpuk di bagian bawah tertil tinggi `|x| = 9–10`, di bawah non-kasus AFR `|x| = 16–32`). Meski demikian, Jaccard tetap unggul jauh pada seluruh strata tersebut (`0,906–0,919`, margin `+0,15` sampai `+0,21`).
- **Usulan perbaikan:** Pada narasi C1/J1, jangan hanya mengutip angka agregat `0,627` sebagai bukti bahwa bias norma kecil di `ALL`; rujuk juga tabel stratifikasi §6 untuk menunjukkan bahwa bahkan di dalam sub-strata tersempit (`EUR`, `EAS`, tertil rendah), pencocokan lokus Jaccard tetap menyumbang kenaikan AUC sebesar `+0,15` hingga `+0,21` di atas kontrol norma saja.

---

## 3. Verifikasi Terperinci per Butir Brief REV24

### 3.1 Kepatuhan pada Keputusan Brief WP4a (§Keputusan)

| Persyaratan Brief WP4a | Status | Bukti Verifikasi Independen |
|---|---|---|
| `R = 64`, `drop_any_shared`, Guard 1 pada latar saja | **LULUS** | Memakai langsung 6 matriks `carrier_bg_*_REAL.npy` WP1b (`L_bg = 4032 / 8128`); `0` mutasi latar; `min \|x_i\| ≥ 1` di latar maupun pasca-penanaman. |
| Signature utama `PLA2G6 k = 4` (`≥2★` di 1000G), heterogenitas alel `M/m` | **LULUS** | Terverifikasi terhadap `clinvar_gm_loci_REAL.csv` dan `clinvar_plp_in1000G_{JPT,EAS,ALL}_REAL.tsv` (identik 43 baris lintas tier): tepat `4` lokus `PLA2G6` `2★` di 1000G (`38508566, 38516895, 38528924, 38541632`); `M = 4, m = 2, p = 1,0`. |
| Ablation (`k ∈ {3, 4, 5 (ARSA), 10}`, `p = 0,85`) | **LULUS** (catatan `M3`, `m3`) | 5 konfigurasi dijalankan penuh: `PLA2G6_M4_m2_p100` (utama), `PLA2G6_M4_m2_p085`, `PLA2G6_M3_m2_p100`, `ARSA_M5_m2_p100` (3 lokus `2★` + 2 lokus `1★`), `PLA2G6_M10_m2_p100` (4 di 1000G + 6 `≥2★` absen 1000G bersih, `ASSUMED_HOMREF`). Pengungkapan prosa `.md` kurang (`M3`). |
| `20` kasus/tier, split `50/50` per ID sampel, `≥ 10` seed | **LULUS** | `20` seed (`0..19`), `10 calib + 10 test = 20` kasus/tier/seed (`1.200` baris di `wp4a_cases_*.csv`, `0` duplikat, `0` dari `26` sampel buangan `ALL_L4096` terpilih, kasus identik untuk `L = 4096` dan `L = 8192`). |
| **Tidak ada sampel uji JPT di kalibrasi EAS/ALL** | **LULUS** | Dicek langsung dari `6` berkas `rows_*_seed0_*.tsv` (`0` konflik JPT/EAS/ALL; `0` sampel test JPT di calib EAS maupun ALL) dan dari seluruh `1.200` baris `wp4a_cases_*.csv` lintas 20 seed (`0` konflik split per `(seed, sample)`). |
| Jaccard tingkat varian saja (`G-e`) | **LULUS** | Tidak ada Jaccard tingkat gen di kode maupun laporan. Baseline = Hamming (`≡ SMC` pada `L` tetap), cosine, dan `norm_only`. |
| Matriks `REAL` tidak ditimpa | **LULUS** | `6/6` `carrier_bg_*_REAL.npy` cocok eksak SHA-256 dengan `manifest_REAL.json`; `3/3` `clinvar_plp_in1000G_*_REAL.npy` cocok sebelum/sesudah; `git status` pada `data/processed/wp1b_carrier_REAL_2026-12-01/` bersih. |

### 3.2 Kebenaran Kode & Replikasi Independen

- **`--selftest` dijalankan ulang** (`python3 -I experiments/scripts/wp4a_plaintext_similarity.py --data-label SYNTHETIC_selftest --selftest`):
  ```text
  SELFTEST OK: 50 AUC/AP cases vs scipy/brute force; simplest_feasible vs brute force (t in (1032193, 65537)); Z vs Fraction on 780 pairs x 6 tau.
  ```
- **Pembentukan pasangan & presisi numerik:**
  - Pasangan dibentuk hanya di dalam satu split (`sp_arr == sp`), berarah (`query case → record`), tanpa pasangan diri (`recs != qrow`).
  - Perkalian `Gbg = (Xf[case_rows_idx] @ Xf.T).astype(np.int64)` dengan `float32` bersifat **eksak secara bit** karena vektor biner `{0,1}` dengan `L ≤ 8192` menghasilkan hasil kali titik `≤ 8192 ≪ 2²⁴ = 16.777.216`.
  - Tidak ada pemakaian `assert` dalam skrip (`0` baris — mematuhi REV17 `m1`; seluruh pemeriksaan integritas memakai `die()` / `RuntimeError`).
- **Sifat matematis `simplest_feasible(lo, hi, t)`:**
  - Terbukti secara teoretis dan terverifikasi pada seluruh `2.400` baris `wp4a_tau_runs_*.csv`: (`0` non-koprima, `0` pelanggaran Guard 2 `max(2aw, (b−a)w) ≤ (t−1)/2` dengan `w = 500`, `0` nilai `Z` di luar `[−(t−1)/2, (t−1)/2]`). Bahkan ketika batas Guard 2 aktif (`a ≤ A`, `b − a ≤ D`), nilai `a_lo` pada `b` terkecil yang layak selalu unik (`a_lo == a_hi`) dan otomatis tereduksi (`gcd(a, b) = 1`), sebab jika `a_lo < a_hi` pada `b ≥ 2` maka `(a_lo, b − 1)` pasti sudah layak pada iterasi sebelumnya.
- **Re-implementasi independen reviewer (seed `0, 1, 2`, tanpa menyalin kode WP4a):**
  - Meliputi `4` konfigurasi (`PLA2G6_M4_m2_p100`, `PLA2G6_M4_m2_p085`, `ARSA_M5_m2_p100`, `PLA2G6_M10_m2_p100`) × `3` tier × `2` `L` × `2` split × `4` metrik = `576` skor AUC/AUPRC (`scipy.stats.mannwhitneyu` + exact step-wise AP loop), `288` matriks konfusi uji `Z ≥ 0` vs `Fraction(inter, union) >= Fraction(a, b)`, dan `24` uji `calibrate()` eksak berbasis `Fraction` (tanpa pengurutan `float64`) pada `seed 0`:
    ```text
    Independent re-run (seeds 0..2, 4 configs x 3 tiers x 2 L x 2 splits):
      checked_auc=576, max_auc_err=0.00e+00, max_ap_err=1.11e-16,
      checked_tau=288, tau_mismatches=0, z_mismatches=0
    Independent exact-Fraction calibrate() check on seed 0 primary:
      0 mismatches / 24 checks
    ```
- **Rekonsiliasi penuh MD ↔ JSON ↔ CSV:**
  - `JSON vs CSV`: `0` mismatch di seluruh `auc_test_summary` dan `tau_summary`.
  - `MD vs JSON/CSV`: `0` mismatch di seluruh tabel §2, §3, §4, §4b, §5 (total `49.528.000` dan `13.193.184` terverifikasi, dengan catatan bug cakupan `M1`), §6 (`40/40` strata), dan §1 (`real_carriers` terverifikasi langsung dari `clinvar_plp_in1000G_*_REAL.npy`).

### 3.3 Analisis Metodologi

1. **Plafon `TPR ≈ 0,83` (`5/6`) benar secara kombinatorik:**
   - Untuk `M = 4, m = 2, p = 1,0`, setiap kasus memilih seragam salah satu dari `C(4,2) = 6` subset. Untuk dua kasus independen:
     - `P(irisan lokus tanam = 0) = C(2,2)/C(4,2) = 1/6 ≈ 0,1667`
     - `P(irisan lokus tanam = 1) = C(2,1)·C(2,1)/C(4,2) = 4/6 ≈ 0,6667`
     - `P(irisan lokus tanam = 2) = 1/6 ≈ 0,1667`
   - Empiris pada `1.800` pasangan uji kasus–kasus per tier lintas 20 seed: `0`-shared = `17,22%` (JPT), `18,56%` (EAS), `16,22%` (ALL); `1`-shared = `67,11%`, `64,11%`, `66,78%`; `2`-shared = `15,67%`, `17,33%`, `17,00%`.
   - Karena latar belakang `EAS` dan `ALL` sangat jarang (`P(inter_bg = 0) = 92,60%` di `EAS_L4096` dan `95,21%` di `ALL_L4096`), hampir seluruh `1/6` pasangan kasus–kasus yang tidak berbagi lokus tanam jatuh tepat pada `J = 0` (berimpit dengan `> 92%` pasangan negatif), sehingga kurva ROC naik curam hingga lutut `TPR ≈ 5/6 = 0,833` lalu membentuk segmen garis lurus menuju `(1, 1)`. Ini sekaligus menetapkan **plafon teoretis AUC** sekitar `5/6 × 1 + 1/6 × 0,5 = 11/12 ≈ 0,917` (sangat dekat dengan `ALL_L4096 = 0,903`).
   - Pada `JPT` (`median |x_bg| = 61 / 125`), tumbukan latar tinggi (`P(inter_bg ≥ 1) = 50,78%` di `L = 4096`, `72,27%` di `L = 8192`) mendorong lutut `J = 0` naik ke `TPR ≈ 0,91–0,95` tetapi sekaligus menaikkan `J` pasangan negatif sehingga `AUC` turun ke `0,747 / 0,678`.
   - **Bonus penjelasan mengapa Hamming kalah telak (`AUC = 0,470–0,502`, hingga `0,425` di `M = 10`):** untuk setiap kasus yang mendapat `+2` bit, selisih skor `−Hamming` terhadap non-kasus berlatar sama adalah `Δ(−H) = 2c_planted − 2`. Pada `c = 1` (`4/6` pasangan kasus!), `Δ(−H) = 0` (**pembatalan total!**), sedangkan pada `c = 0` (`1/6` pasangan di `M = 4`, `28/45 = 62,2%` di `M = 10`), `Δ(−H) = −2` (aktif menghukum kasus!). Sebaliknya, Jaccard membedakan `c = 1` secara tajam dari `c = 0` (`J > 0` vs `J = 0`). Ini argumen matematis yang sangat kuat untuk C1.

2. **Validitas kontrol "norma saja" (`score = |x_i|`):**
   - **Valid secara matematis:** pada skema pasangan berarah (`c = 10` kueri kasus melawan `N_s − 1` rekam), setiap rekam kasus muncul `c − 1 = 9` kali sebagai positif dan setiap rekam non-kasus muncul `c = 10` kali sebagai negatif. Faktor `(c − 1)` dan `c` saling meniadakan tepat di dalam statistik Mann–Whitney, sehingga `AUC_pair(|x_i|) ≡ AUC_record(|x_i|)` hingga presisi mesin (terverifikasi pada 6/6 kondisi seed 0: mis. `JPT_L4096` `0,7393 == 0,7393`, `ALL_L4096` `0,7148 == 0,7148`).
   - Penggunaan `|x_i|` (bukan `|q| + |x_i|`) juga lebih ketat sebagai batas atas kebocoran bobot rekam basis data: untuk satu kueri tetap `q`, `|q|` konstan; dan pada pasangan gabungan seed 0, `AUC(|x_i|) > AUC(|q| + |x_i|)` pada 5/6 kondisi (`0,739 vs 0,684` di `JPT_L4096`; `0,715 vs 0,638` di `ALL_L4096`).
   - Kontrol ini berhasil menunjukkan perbaikan drastis atas pilot WP1b (REV17 `M2`): `AUC_norm_only` turun dari `0,970–0,972` (pilot `k = 20`) menjadi `0,546–0,644` (agregat, `M = 4, m = 2`), dengan catatan stratifikasi super-populasi di `ALL_L4096` (`m5`: `0,711–0,757` di EUR/EAS/SAS, tetap jauh di bawah Jaccard `0,906–0,919`).

3. **Ketidakstabilan `τ` antar seed & cara melaporkannya:**
   - Di bawah `F1`, jumlah pecahan unik lintas 20 seed mencapai `12–20`, dengan koefisien variasi `CV(τ) = 0,16–0,46` dan ayunan hingga `4,3×` (`ALL_L8192`: `[0,0167; 0,0714]`), memicu SD `test TPR` yang sangat lebar (`±0,233` di `EAS_L8192`, `±0,265` di `ALL_L4096`, `±0,301` di `ALL_L8192`).
   - Penyebab utamanya dua hal: (a) ukuran kalibrasi hanya `10` kasus (`45` pasangan positif tak-berarah yang saling berkorelasi berbagi simpul), dan (b) kurva `F1(τ)` berdataran datar di dekat puncak sehingga fluktuasi 1–2 pasangan positif palsu di kalibrasi memindahkan `argmax` antar pecahan diskrit `1/(|q| + |x| − 1)`. Sebagai konfirmasi diagnostik, ketika satu `τ` tetap (di sekitar median) diterapkan pada split uji, SD `test TPR` menyusut drastis (`ALL_L4096 Youden τ = 1/32`: `TPR = 0,810 ± 0,056`, `FPR = 0,0361 ± 0,0066`; `EAS_L4096 Youden τ = 1/47`: `TPR = 0,786 ± 0,068`, `FPR = 0,0752 ± 0,0084` — *catatan: angka fixed-median ini hanya diagnostik dekomposisi varians, bukan skor uji out-of-sample karena median dihitung lintas 20 split*).
   - **Cara pelaporan yang direkomendasikan di C1:** laporkan `median τ`, `IQR [Q1, Q3]`, rentang `[min, max]`, serta `max b` (untuk pembuktian Guard 2) — **bukan** sekadar menghitung frekuensi string pecahan seperti `1/77` vs `1/78` — dan nyatakan terang-terangan bahwa varians `τ` antar seed berasal dari kecilnya jumlah kasus kalibrasi (`10` kasus/split) dan bahwa `τ` adalah parameter kueri yang dipilih per rezim kepadatan kohort (bukan konstanta klinis universal).

4. **Kecukupan untuk acuan WP4 (termasuk REV17 `M1`):**
   - Keenam matriks `X_*.npy` dan `reserved_cols_*.tsv` sudah memenuhi REV17 `M1` secara data (`4` slot aktif `m_j = 1`, `60` slot `UNUSED` bernilai `0` dengan `m_j = 0`) dan valid sebagai masukan numerik BFV. Untuk mengeksekusi WP4 secara deterministik tanpa keputusan ad-hoc, lengkapi dulu item `M4` (manifest + daftar `τ` uji + spesifikasi lengkap `m_j` hingga `n = 8192`).

### 3.4 Disiplin Sumber & Pelabelan
- Setiap angka di `.md` terverifikasi bersumber dari `.json`/`.csv` (`0` angka karangan, `0` mismatch).
- Label `SYNTHETIC` (spike-in) vs `REAL` (latar) tegas dan konsisten di nama folder, nama berkas, header TSV, Markdown, JSON, dan grafik.
- Tidak ada klaim klinis maupun frasa "threshold agreed by hospitals"; frasa *"controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors"* dipakai konsisten.
- Kekurangan disiplin pengungkapan hanya pada `M3` (prosa `ASSUMED_HOMREF` dan `ARSA 1★` di `.md`) dan `M1` (klaim cakupan all-pairs "over all seeds").

---

## 4. Rekomendasi Objektif Kalibrasi Utama C1: `F1` vs `Youden`

Perbandingan langsung performa **out-of-sample (split uji, 20 seed)** pada konfigurasi utama `PLA2G6_M4_m2_p100` (`t = 1032193`, default C1/J1):

| Tier × L | Obj | Median `τ` | CV(`τ`) | `max b` | `test TPR` (mean ± sd) | `test FPR` (mean ± sd) | `test prec` | `test F1` (mean ± sd) | Rata-rata TP / FP per 10 kueri |
|---|---|---|---|---|---|---|---|---|---|
| `JPT_L4096` | F1 | `0,00955` (`≈1/105`) | `0,28` | `153` | `0,646 ± 0,178` | `0,2963 ± 0,1191` | `0,328` | `0,424 ± 0,041` | `58,1 / 124,5` |
| `JPT_L4096` | **Youden** | `0,00779` (`≈1/128`) | `0,29` | `157` | **`0,746 ± 0,172`** | `0,3617 ± 0,1248` | `0,316` | **`0,434 ± 0,034`** | `67,1 / 151,9` |
| `JPT_L8192` | F1 | `0,00722` (`≈1/138`) | `0,22` | `297` | `0,680 ± 0,127` | `0,4135 ± 0,0832` | `0,261` | `0,375 ± 0,036` | `61,2 / 173,7` |
| `JPT_L8192` | **Youden** | `0,00689` (`≈1/145`) | `0,26` | `295` | **`0,703 ± 0,119`** | `0,4336 ± 0,0972` | `0,261` | **`0,377 ± 0,028`** | `63,3 / 182,1` |
| `EAS_L4096` | F1 | `0,02247` (`≈1/44`) | `0,16` | `60` | `0,728 ± 0,155` | `0,0698 ± 0,0128` | `0,277` | `0,398 ± 0,064` | `65,5 / 170,4` |
| `EAS_L4096` | **Youden** | `0,02105` (`≈1/47`) | **`0,11`** | `60` | **`0,758 ± 0,101`** | `0,0732 ± 0,0090` | **`0,278`** | **`0,405 ± 0,050`** | `68,2 / 178,6` |
| `EAS_L8192` | F1 | `0,01466` (`≈1/68`) | `0,31` | `109` | `0,544 ± 0,233` | `0,0839 ± 0,0480` | `0,219` | `0,285 ± 0,037` | `49,0 / 204,8` |
| `EAS_L8192` | **Youden** | `0,01149` (`≈1/87`) | **`0,14`** | `110` | **`0,760 ± 0,109`** | `0,1291 ± 0,0173` | `0,179` | **`0,288 ± 0,027`** | `68,4 / 315,0` |
| `ALL_L4096` | F1 | `0,05299` (`≈1/19`) | `0,41` | `32` | `0,571 ± 0,265` | `0,0219 ± 0,0118` | `0,171` | `0,244 ± 0,062` | `51,4 / 270,6` |
| `ALL_L4096` | **Youden** | `0,03078` (`≈1/32`) | **`0,23`** | `45` | **`0,813 ± 0,068`** | `0,0382 ± 0,0123` | `0,144` | `0,242 ± 0,055` | `73,2 / 472,2` |
| `ALL_L8192` | F1 | `0,04350` (`≈1/23`) | `0,46` | `60` | `0,440 ± 0,301` | `0,0314 ± 0,0232` | `0,102` | `0,146 ± 0,034` | `39,6 / 392,0` |
| `ALL_L8192` | **Youden** | `0,01695` (`≈1/59`) | **`0,27`** | `80` | **`0,797 ± 0,076`** | `0,0685 ± 0,0150` | `0,080` | `0,144 ± 0,022` | `71,7 / 855,6` |

**Rekomendasi tegas reviewer: pilih `Youden's J` sebagai objektif kalibrasi utama di C1 (`t = 1032193`), dengan `F1` (dan perbandingan `t = 65537`) sebagai pelengkap.**

Empat alasan kuantitatif dan metodologis:
1. **Invarian terhadap prevalensi sintetis (`10 / N_split`):** F1 sangat bergantung pada prevalensi kelas (`17,65%` di JPT vs `3,56%` di EAS vs `0,72%` di ALL), padahal rasio `10 / N_split` adalah pilihan ukuran sampel benchmark, bukan prevalensi penyakit langka nyata (`10⁻⁴–10⁻⁵`). Mengoptimalkan F1 di kohort spike-in mencampuradukkan kualitas skor dengan prevalensi artifisial. Youden (`TPR − FPR`) sepenuhnya bebas dari prevalensi sintetis.
2. **Stabilitas jauh lebih baik (`2×–4×`):** Di `EAS` dan `ALL`, Youden konsisten mengunci lutut ROC tepat di bawah plafon `5/6` (`test TPR = 0,758–0,813`) dengan simpangan baku `test TPR` **1,5× hingga 4,0× lebih kecil** (`±0,068` vs `±0,265` di `ALL_L4096`; `±0,076` vs `±0,301` di `ALL_L8192`) dan `CV(τ)` sekitar separuh dari F1.
3. **Mendominasi bahkan pada `test F1` di seluruh cakupan C1 (`JPT` dan `EAS`):** Pada ruang lingkup C1 (`JPT` dan `EAS`, `t = 1032193`), kalibrasi Youden menghasilkan **`test F1` lebih tinggi** daripada kalibrasi F1 di keempat kombinasi (`0,434 vs 0,424`; `0,377 vs 0,375`; `0,405 vs 0,398`; `0,288 vs 0,285`), sekaligus `test F1` dengan SD lebih kecil!
4. **Tetap perlu pengungkapan jujur atas biaya FPR Youden:** Di `EAS_L8192` dan `ALL`, Youden menghasilkan FPR lebih tinggi (`12,9%` vs `8,4%` di `EAS_L8192`; `6,9%` vs `3,1%` di `ALL_L8192`, yakni `~86` positif palsu per kueri di `ALL_L8192` vs `~39` pada F1). Oleh karena itu, laporkan `F1` secara singkat (atau untuk J1 tambahkan titik operasi berbatas FPR seperti `TPR @ FPR ≤ 0,05` / `≤ 0,01`), dan perbaiki edge case `cal_obj ≤ 0` pada `t = 65537` (`m1`).

---

## 5. Daftar Wajib Sebelum WP4

1. **Perbaiki bug cakupan all-pairs (`M1`) dan perbarui laporan Markdown (`M3`, `m1`, `m2`, `m4`):**
   - Pindahkan all-pairs verification ke setelah loop 20 seed (menguji seluruh `175` `τ` unik → `180.140.182` pasangan, `0` mismatch), atau revisi kalimat klaim secara jujur.
   - Tambahkan pengungkapan prosa eksplisit di `.md` mengenai `ASSUMED_HOMREF` (`6/10` lokus `PLA2G6_M10`), `2/5` lokus `1★` (`ARSA_M5`), kasus `n_planted = 0` (`22/1.200` pada `p = 0,85`), tabel `Youden` + `median τ [IQR]` di §4, dan koreksi redaksi `6 + 3` berkas REAL (`m2`).
   - *(Opsional tapi disarankan untuk figur C1)*: buat kurva `cosine` putus-putus di atas `Jaccard` (`m4`).
2. **Kunci kontrak antarmuka WP4 (`M4`):**
   - Buat `manifest_SYNTHETIC.json` di `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (atau kunci dalam brief WP4) yang mencantumkan:
     - SHA-256 keenam matriks `X_*.npy`;
     - Aturan lengkap masker cek biner `m_j` pada seluruh `n = 8192` slot: `m_j = 1` untuk `0 ≤ j < L − 64` dan `L − 64 ≤ j < L − 60`, serta **`m_j = 0` untuk `L − 60 ≤ j < L` (`60` slot `UNUSED`, REV17 M1) dan `L ≤ j < 8192` (slot padding saat `L = 4096`)**;
     - Daftar eksplisit `(a, b)` yang wajib diuji BFV di WP4: (i) `τ` operasional representatif per `(tier, L)` (berdasarkan keputusan final `Youden` vs `F1`, mis. seed 0 Youden `1/124`, `1/219`, `1/45`, `1/85`, `1/33`, `1/59` atau median terkalibrasi), dan (ii) `τ` *stress-test* Guard 2 berpenyebut terbesar (mis. `2/297` pada `t = 1032193` dan `1/66` pada `t = 65537`), serta verifikasi `0` mismatch antara hasil dekripsi BFV `Z_i` dengan referensi plaintext `Z_i` untuk ke-10 kueri `test` seed 0.
3. **Putuskan & sinkronkan kebijakan `a·w_min > b` vs `τ` terkalibrasi (`M2`):**
   - Sebelum menulis draf C1 atau mengkodekan kebijakan kueri di WP4/WP7, pastikan ada keputusan eksplisit bahwa di bawah heterogenitas alel `PLA2G6 M = 4, m = 2`, `τ` operasional (`1/19–1/145`) **tidak** memenuhi `a·w_min > b` bagi pasien REAL; ubah narasi kebijakan C1 agar menyajikan ini sebagai *trade-off* empiris antara deteksi `c = 1` vs pemblokiran probe `c = 1` (bukan mengklaim keduanya terpenuhi bersamaan).
4. **Catat temuan penting `t = 1032193` vs `t = 65537` dari WP4a sebagai motivasi kuat parameter BFV di WP4/C1:**
   - Hasil WP4a membuktikan secara empiris bahwa pada `w = 500`, `t = 65537` hanya mengizinkan `τ ≥ 1/66` (`b − a ≤ 65`), yang **meruntuhkan `test TPR` `JPT_L8192` dari `0,703` menjadi `0,148` (Youden) / `0,680` menjadi `0,189` (F1)** dan `JPT_L4096` dari `0,746` menjadi `0,396`. Ini justifikasi kuantitatif nyata mengapa `t = 1032193` wajib dipakai sebagai default C1/WP4.
