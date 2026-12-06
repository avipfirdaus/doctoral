# Review Independen WP4 — BFV Single-Key C1 di OpenFHE (Latar REAL + Spike-In SYNTHETIC) — 6 Desember 2026

> **Peran:** Reviewer independen (`REV26`, thread review Antigravity, read-only di seluruh repositori selain berkas ini; tanpa commit/push).
> **Penulis artefak WP4:** Thread Claude lain (bukan penulis review ini).
> **Brief review:** `research_management/task_specs/REV26_review_WP4.md`.
> **Yang direview:**
> - Brief WP4: `research_management/task_specs/WP4_bfv_singlekey_openfhe_REAL.md`
> - Skrip aktif: `experiments/scripts/wp4_bfv_singlekey_openfhe.py` (v3, sha256 `8693cf1139576fbf54af71eda3607f8e543cdfc8814c889531abe54e74c4087b`) dan `experiments/scripts/wp4_raw_data_verify.py`
> - Hasil v3: `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (`.md`, `.json`, `_exactness.csv`, `_timing.csv`, `_resources.csv`, `_raw_pairs.csv.gz`, `_raw_timing.csv.gz`, `_raw_synthetic.csv.gz`, `process_log/07..10.txt`)
> - PNG proses: `experiments/figures/process_log_2026-12-06/07..10_*.png`
> - Arsip run sebelumnya: `_archive/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (v1 & log v2) dan `_archive/experiments/figures/process_log_2026-12-06/`
> - Rujukan acuan: `CLAUDE.md` §3–§7, `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json`, `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`, `internal_review/reviews/review_math_code_v1_2026-11-25.md`, `internal_review/reviews/review_OFHE1_openfhe_feasibility_v1_2026-11-25.md`, dan `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md`.

---

## Putusan

**PUTUSAN: `TERIMA DENGAN REVISI` (0 KRITIS · 4 MAYOR · 7 MINOR)**

**Ringkasan eksekutif:**
1. **Inti kriptografi, ketepatan, dan integritas data mentah TERVERIFIKASI PENUH (0 temuan KRITIS):**
   - Sirkuit OpenFHE BFV single-key kedalaman perkalian 1 (`n = 8192`, `log2 q = 120.0`, `HEStd_128_classic`, 12 rotasi kolom `+2^k` + 1 *row-swap* `EvalAutomorphism(16383)`, `both_rows = (L == 8192)` seragam + kontrol negatif `−a|q|`, `center_lift`) benar secara matematis dan terkonfirmasi secara empiris.
   - Seluruh **292.440 evaluasi `pair × τ`** lintas 12 konfigurasi (`JPT/EAS/ALL × L ∈ {4096, 8192} × t ∈ {1032193, 65537}`, 55 kelompok) menghasilkan **0 mismatch** terhadap $Z$ plaintext, bit $\mathbb{I}(Z \ge 0)$, bit `Fraction` $J \ge a/b$, dan $\langle \mathbf{q}, \mathbf{x}_i \rangle$, serta cocok **19/19** dengan `TP/FP/FN/TN` uji seed 0 WP4a.
   - Verifikasi independen kami meliputi: (a) menjalankan `wp4_raw_data_verify.py` (`RESULT: ALL PASS`), (b) memeriksa ulang **3.015 baris terstratifikasi** `_raw_pairs.csv.gz` langsung terhadap matriks `.npy` (`0` galat), (c) memeriksa penuh seluruh **1.377 baris** `_raw_synthetic.csv.gz` (`0` galat), (d) memeriksa seluruh **192 kelompok** `_raw_timing.csv.gz` atas `n/median/p95/mean/std/min/max` (`0` selisih), (e) menjalankan ulang penuh skrip WP4 di OpenFHE pada seluruh 4 konfigurasi JPT ke `/tmp` (`exit code 0`, 20/20 cek PASS), dan (f) menguji red-team independen OpenFHE atas skalar Guard 2 terberat `516/1547` ($a+b = 2063$, `30/30` exact di semua 8.192 slot, headroom `8–11` bit) serta serangan 1-slot UNUSED / $j \ge L$ / *sum-spoofing* (`3/3` tertolak, semua 8.192 slot exact).
2. **Alasan `TERIMA DENGAN REVISI` (bukan `TERIMA` langsung):** ditemukan **4 temuan MAYOR** yang tidak merusak ketepatan 292.440 evaluasi maupun `server_eval_per_pair_ms`, tetapi wajib dibersihkan/dikualifikasi sebelum angka dan tabel masuk ke WP5 (draf C1) atau dibandingkan dengan WP4b-A (Paillier):
   - **M1 (Pelabelan REAL vs SYNTHETIC):** Kolom §6 `.md` menyebut `"REAL test queries"`, tabel §1 menyebut `"Z_primary_tau_..._REAL_pair"`, dan JSON memakai `all_real_queries_accepted` / `real_queries_pass_policy_exactly`, padahal **10/10 kueri uji** memiliki `is_case_SYNTHETIC == 1` (latar 1000G REAL + 2 alel ClinVar SYNTHETIC).
   - **M2 (Bug tabel Guard 2 §3 & `overall_checks`):** 4 ambang terkunci — termasuk **3 dari 6 ambang Youden terkunci untuk `t = 65537`** (`EAS L=4096 1/45`, `ALL L=4096 1/33`, `ALL L=8192 1/59`) dan `EAS L=8192 t=1032193 1/64` — salah dilabeli `"informational"` di `guard2_table` akibat deduplikasi `seen` lintas `t` dan terlewat dari `overall["guard2_locked_taus_pass"]` (validasi fail-fast awal tetap berjalan benar).
   - **M3 (Overhead loop Python `pt_slots` di dalam timer enkripsi & cek biner):** `query_encrypt_ms` (`6,18 ms` vs `4,48 ms` di OFHE1 v2, **+38%**), `db_encrypt_*_ms` (**+33%–38%**), dan `policy_binary_check_one_ms` (`27,14–27,37 ms`, **+7%**) memasukkan `~1,5–1,9 ms` loop Python `[center_lift(int(v), t) for v in vals]` atas 8.192 elemen. `server_eval_per_pair_ms` (`22,52–23,91 ms`) **tidak terpengaruh**.
   - **M4 (Cacat jalur `--strict-policy` & `--w-min > 1`):** Menjalankan `--strict-policy` dengan default `--w-min 1` langsung crash `IndexError` di baris 1402 (`js["configs"][0]`), dan `--w-min > min(|q|)` gagal di `guard1` plaintext (baris 598) sebelum mencapai `policy_verdict` terenkripsi (baris 451); jalur penolakan norma terenkripsi (`|q| = 0` atau `|q| = 501`) tidak diuji di `malicious_tests`.
3. **Catatan efisiensi bagi koordinator:** Karena seluruh 292.440 evaluasi exactness, ukuran ciphertext/kunci, dan `server_eval_per_pair_ms` sudah 100% terverifikasi, perbaikan **M1, M2, M4** tidak mengubah angka inti; namun untuk **M3**, bila angka `query_encrypt_ms` / `db_encrypt_*` / `policy_binary_check` akan dikutip langsung ke tabel C1 dan dibandingkan terhadap WP4b-A (Paillier), sangat disarankan menambal `pt_slots` + M1–M4 lalu menjalankan ulang bersih (`v4`, ~35 menit, atau minimal re-benchmark terkontrol untuk operasi enkripsi/cek biner); jika tidak ingin mengulang run penuh, overhead Python `~1,5–1,9 ms` wajib dinyatakan eksplisit di teks C1.

---

## Ringkasan Verifikasi per Area Pemeriksaan (1–7)

| # | Area (`REV26_review_WP4.md`) | Status | Ringkasan Bukti |
|---|---|---|---|
| 1 | Kebenaran kriptografi & sirkuit (depth 1, 12+1 rotasi, `both_rows`, $Z_i$, `log2 q = 120`, `HEStd_128_classic`, `center_lift`) | **LULUS (TERVERIFIKASI)** | `BFVRNS`, `n = 8192`, `log2 q = 120.0`, `HEStd_128_classic`, depth 1, 13 kunci automorfisme terverifikasi persis $= \{5^{2^k} \bmod 16384\}_{k=0}^{11} \cup \{16383\}$. Tata letak `both_rows = (L == 8192)` exact di semua 12 konfigurasi (`4096/4096` + kontrol `−a|q|` di $L=4096$; `8192/8192` + kontrol *row-swap* di $L=8192$). Red-team `516/1547` ($a+b = 2063$): `30/30` exact di semua 8.192 slot, headroom `8–11` bit (lihat m2). |
| 2 | Kebijakan kueri C1 (`|q|` hitung ulang, `w_min ≤ |q| ≤ w_max`, cek biner `(r⊙q)⊙(q−m)` $k=3$, `m_j = 0` pada 60 slot UNUSED & $j \ge L$, kueri jahat, koin `r`) | **LULUS DENGAN CATATAN (M4, m3, m7)** | `|q|` dihitung ulang server (`ct_query_bytes = 263.011 B`, tanpa norma dari klien). `m_j` cocok 100% dengan `manifest_SYNTHETIC.json`, `reserved_cols_*.tsv`, dan `panel_*_REAL.tsv` (`4036/4156` di $L=4096$; `8132/60` di $L=8192$). $k=3$ memberi $t^{-3} \approx 2^{-59.93}$ ($t=1032193$) dan $2^{-48.00}$ ($t=65537$). Semua 5 jenis kueri jahat tertolak `3/3` + kontrol valid lolos `1/1`; uji red-team kami mengonfirmasi 1-slot UNUSED, 1-slot $j \ge L$, dan *sum-spoofing* tertolak `3/3` dengan semua 8.192 slot exact. Koin `r` = PRNG berseed (bukan CSPRNG), diungkap jujur di `.md:735`. Celah: M4 (`--strict-policy` crash & `w_min` terenkripsi tidak teruji), m3 (hardcode `n_nonzero_gamma: 0` di kontrol valid). |
| 3 | Guard 2 & daftar `(a, b)` terkunci (Youden + batas + kontrol negatif incl. `33/98`, fail-fast, wrap-around, vektor tepi `|q|=|x_i|=500`) | **LULUS DENGAN REVISI (M2)** | Seluruh ambang Q49 hadir (Youden seed 0 & median, F1/stress tambahan, batas `516/1547`, `1/1033`, `32/97`, `1/66`, kontrol negatif `517/1549`, `1/1034`, `33/100`, `1/67`, `33/98`). Fail-fast upfront N2 terverifikasi gagal sebelum enkripsi pada `33/98@65537`, `1/1034@1032193`, dan `2/4@1032193`. Uji tepi `|q|=|x_i|=500` lulus `20/20` di semua batas dan *wrap-around* paksa tepat saat $|Z| > (t-1)/2$ (termasuk `33/98`: `-33000 → +32537`, bit `0 → 1`). Bug laporan: **M2** (4 ambang terkunci salah label `"informational"` di tabel §3 `guard2_table`). |
| 4 | Exactness (0 mismatch $Z$/bit/`Fraction`, cocok WP4a seed 0, `wp4_raw_data_verify.py`, inspeksi independen `_raw_pairs.csv.gz`) | **LULUS (TERVERIFIKASI PENUH)** | `292.440` evaluasi, `0` mismatch ($Z$, bit vs $Z$, bit vs `Fraction`, `ip`), `19/19` cocok WP4a seed 0. `wp4_raw_data_verify.py` → `RESULT: ALL PASS`. Spot-check independen `3.015` baris `_raw_pairs.csv.gz` langsung vs `.npy` → `0` mismatch; audit penuh `1.377` baris `_raw_synthetic.csv.gz` → `0` galat; re-run independen JPT (4 konfigurasi) → `exit code 0`, 20/20 cek PASS. Riwayat arsip v1/v2 terverifikasi sesuai docstring. |
| 5 | Benchmark & data mentah (`OMP_NUM_THREADS=1`, warm-up, median/p95 vs `_raw_timing.csv.gz`, tanpa pseudo-replication, pemisahan timer, ukuran, kondisi mesin) | **LULUS DENGAN REVISI (M3, m4, m5)** | `OMP_NUM_THREADS=1`, warm-up dipisah (`warmup=1` di raw, dikeluarkan dari ringkasan), **192/192 kelompok** cocok penuh atas `n/median/p95/mean/std/min/max` (`0` selisih). Tanpa pseudo-replication (`n = pairs_evaluated`). `server_eval_per_pair_ms` (`22,52–23,91 ms`) bersih dan terpisah dari `query_encrypt_ms` & cek biner. Ukuran biner cocok byte demi byte (`256,8 KiB` ct segar, `513,7 KiB`/pasien, `257,0 KiB` `ct_Z`/`ct_gamma`, `6,51 MiB` 13 kunci automorfisme). Kondisi mesin (`swap 0,00 GiB free`, `governor powersave`, `loadavg 1,31–1,85`, `majflt = 0`) diungkap di §9b. Temuan: **M3** (overhead loop Python `pt_slots` `~1,5–1,9 ms` di timer enkripsi & cek biner), m5 (catatan kondisi mesin di §10). |
| 6 | Kepatuhan butir "wajib sebelum WP4" (`review_math_code_v1` & `review_OFHE1_openfhe_feasibility_v1` + REV9 N1/N2) | **SEBAGIAN BESAR TERPENUHI** | Hampir semua prasyarat WP2/OFHE1/REV9 (N1/N2) terpenuhi dengan rapi (lihat tabel rinci §Status Butir Wajib Sebelum WP4). Sisa: M1 (label `"REAL"` di kolom §6/JSON), M2 (`guard2_table`), M3 (overhead Python timer enkripsi), M4 (jalur `--strict-policy`/`--w-min`), dan butir lama di luar lingkup skrip WP4 (`P6`: `fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`). |
| 7 | Label REAL vs SYNTHETIC, keterbatasan C1, & larangan klaim baru (`CLAUDE.md` §7) | **LULUS DENGAN REVISI (M1)** | Header `.md:1,3` tegas membedakan latar REAL vs spike-in/tepi SYNTHETIC; §10 mengungkap jujur kebocoran C1 ke pemegang kunci (`c_i`, `|q|`, *zero-row peeling*), PRNG berseed, tanpa masking slot di C1, dan IND-CPA^D tidak ditutup. Grep penuh memastikan **0 klaim baru terlarang** (EdalatNejad 2023, Shimizu 2015, Pratapa & Essex 2024, PatDiscover 2025, dll.). Celah: **M1** (label `"REAL test queries"` dan `Z_primary_tau_..._REAL_pair` pada kueri/pasangan ber-spike-in SYNTHETIC). |

---

## Daftar Temuan Bernomor

### KRITIS
*Tidak ada temuan KRITIS.*

---

### MAYOR

#### M1 — Label `"REAL"` dipakai pada kueri uji dan pasangan uji yang mengandung spike-in `SYNTHETIC`
- **Lokasi:**
  - `experiments/scripts/wp4_bfv_singlekey_openfhe.py:615` (`"all_real_queries_accepted"`), `:903` (`f"Z_primary_tau_{a}_{b}_REAL_pair"`), `:942` (`"real_queries_pass_policy_exactly"`), `:1120` (`| tier | L | t | REAL test queries | ... |`)
  - `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06.md:33, 37, 41, 45, 49, 53, 57, 61, 65, 69, 73, 77, 524, 755`
  - `wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06.json` (`policy_ok`, `noise_headroom`, `checks`, `overall_checks`)
- **Bukti (perintah + keluaran):**
  Pemeriksaan `rows_*_seed0_*.tsv` terhadap `pairs_test_seed0_*.tsv` di seluruh 6 pasangan `tier × L`:
  ```text
  JPT_L4096: n_queries=10 (is_case_SYNTHETIC=10/10), n_records=52 (cases=10), pairs[0]=(9,0) cases=(1,0) is_pos=0
  JPT_L8192: n_queries=10 (is_case_SYNTHETIC=10/10), n_records=52 (cases=10), pairs[0]=(9,0) cases=(1,0) is_pos=0
  EAS_L4096: n_queries=10 (is_case_SYNTHETIC=10/10), n_records=254 (cases=10), pairs[0]=(18,0) cases=(1,0) is_pos=0
  EAS_L8192: n_queries=10 (is_case_SYNTHETIC=10/10), n_records=254 (cases=10), pairs[0]=(18,0) cases=(1,0) is_pos=0
  ALL_L4096: n_queries=10 (is_case_SYNTHETIC=10/10), n_records=1246 (cases=10), pairs[0]=(33,5) cases=(1,0) is_pos=0
  ALL_L8192: n_queries=10 (is_case_SYNTHETIC=10/10), n_records=1259 (cases=10), pairs[0]=(33,5) cases=(1,0) is_pos=0
  ```
  Seluruh 10/10 kueri uji adalah kasus `is_case_SYNTHETIC = 1` (latar 1000G REAL ditambah 2 alel ClinVar `PLA2G6` SYNTHETIC), dan `pairs[0]` pada `noise_probe` juga mengandung kueri ber-spike-in SYNTHETIC. Melabelinya `"REAL test queries"` dan `"REAL_pair"` bertentangan dengan disiplin pelabelan `CLAUDE.md` §5D.4 & §7 (2026-11-24: spike-in di latar REAL tetap berlabel SYNTHETIC / `REAL_bg+SYNTHETIC_spikein`).
- **Usulan perbaikan:**
  Ganti label di skrip (dan laporan/draf C1) menjadi `"test queries (REAL bg + SYNTHETIC spike-in)"`, `"Z_primary_tau_{a}_{b}_REAL_bg_SYNTHETIC_spikein_pair"`, `"all_test_queries_accepted"`, dan `"test_queries_pass_policy_exactly"`. Jangan pernah menulis `"REAL test queries"` di tabel C1.

---

#### M2 — Empat ambang terkunci (termasuk 3 ambang Youden `t = 65537`) salah dilabeli `"informational"` di `guard2_table` dan terlewat dari `overall["guard2_locked_taus_pass"]`
- **Lokasi:**
  - `experiments/scripts/wp4_bfv_singlekey_openfhe.py:1317-1326, 1395`
  - `wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06.md:164, 206, 214, 218`
- **Bukti (perintah + keluaran):**
  Pada baris 1317–1326, loop `for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]` menambahkan `ab = (e["a"], e["b"])` ke `seen` pada kemunculan **pertama** lintas semua `t`. Bila sebuah pasangan `(a, b)` muncul lebih dulu untuk `t = 1032193` (atau `t = 65537`) lalu muncul lagi sebagai ambang terkunci untuk `t` satunya, baris 1320 (`if ab in seen: continue`) melewatkan entri terkunci tersebut. Hasil audit otomatis atas JSON v3:
  ```text
  MISLABELED in guard2_table: EAS_L4096 t=65537 tau=1/45 roles=['t65537_Youden_seed0_calibrated'] -> guard2_table says 'informational'
  MISLABELED in guard2_table: EAS_L8192 t=1032193 tau=1/64 roles=['representative_F1_median_over_seeds (extra)'] -> guard2_table says 'informational'
  MISLABELED in guard2_table: ALL_L4096 t=65537 tau=1/33 roles=['t65537_Youden_seed0_calibrated'] -> guard2_table says 'informational'
  MISLABELED in guard2_table: ALL_L8192 t=65537 tau=1/59 roles=['t65537_Youden_seed0_calibrated'] -> guard2_table says 'informational'
  ```
  Karena `overall["guard2_locked_taus_pass"]` (baris 1395) hanya memfilter entri `guard2_table` dengan `expected.startswith("pass")`, keempat ambang terkunci tersebut tidak terhitung dalam pemeriksaan ringkasan itu. *(Catatan: validasi fail-fast sesungguhnya pada baris 1310–1316 melalui `tau_list` TETAP memverifikasi seluruh ambang terkunci sebelum enkripsi, sehingga tidak ada celah keamanan saat runtime.)*
- **Usulan perbaikan:**
  Hitung himpunan `locked_ab_for_t = {tt["ab"] for L in args.L for tier in args.tiers for tt in tau_list(manifest, f"{tier}_L{L}", t, L, args)}` terlebih dahulu, lalu tetapkan `exp = "pass (locked for this t)" if ab in locked_ab_for_t else "informational"` setelah deduplikasi `ab`.

---

#### M3 — Overhead loop Python murni di `pt_slots()` masuk ke dalam timer `query_encrypt_ms`, `db_encrypt_*_ms`, dan `policy_binary_check_one_ms` (+33%–38% pada enkripsi)
- **Lokasi:**
  - `experiments/scripts/wp4_bfv_singlekey_openfhe.py:359-364, 417, 600, 632-633`
  - `wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06.md:629-640`
- **Bukti (perintah + keluaran):**
  `encrypt_slots` (baris 363–364) memanggil `pt_slots(cc, vals, t)` yang menjalankan list comprehension Python `[center_lift(int(v), t) for v in vals]` atas 8.192 elemen (`np.int64` untuk vektor biner `{0, 1}`, atau `list[int]` untuk norma/koin `r`) **di dalam** blok `time.perf_counter()`. Akibatnya `query_encrypt_ms` di WP4 v3 adalah **`6,16–6,25 ms`** (vs **`4,48 ms`** di OFHE1 v2 pada mesin dan versi OpenFHE yang sama — inflasi **+38%**!), `db_encrypt_norm_broadcast_ms` adalah **`5,90–5,92 ms`** (vs `4,44 ms`, **+33%**), dan `policy_binary_check_one_ms` adalah **`27,14–27,37 ms`**. Pengukuran terisolasi independen (`OMP_NUM_THREADS=1`, 30 ulangan setelah 5 warm-up):
  ```text
  === 3. Python pt_slots overhead vs native MakePackedPlaintext+Encrypt ===
    encrypt_slots (WP4 with center_lift over np.ndarray): median=6.447 ms
    Encrypt(MakePackedPlaintext(list)) (no Python loop):  median=4.538 ms
    Pure Python [center_lift(int(v)) for v in qfull]:     median=1.901 ms
    binary_check (WP4 with center_lift loop):             median=27.804 ms
    binary_check (MakePackedPlaintext(signed r) direct):  median=25.838 ms
  ```
  - `server_eval_per_pair_ms` (`22,52–22,57 ms` pada $L=4096$; `23,81–23,91 ms` pada $L=8192$) **sama sekali tidak terpengaruh** karena murni C++ OpenFHE (`EvalMult + slot_sum + affine_Z`), dan mendominasi $>98\%$ waktu online EAS dan $>99{,}6\%$ waktu online ALL.
  - Namun untuk angka per-operasi `query_encrypt_ms`, `db_encrypt_*`, dan `policy_binary_check` (serta rasio komparasi terhadap WP4b-A Paillier di C1), selisih `+1,5–1,9 ms` tersebut adalah artefak wrapper Python yang tidak perlu (input biner `{0,1}` dan norma `0..500` sudah di dalam rentang bertanda, dan `r` dapat diundi langsung di `[-(t-1)//2, +(t-1)//2]` via NumPy `.tolist()`).
- **Usulan perbaikan:**
  1. Di skrip WP4: untuk vektor biner/norma gunakan `vals.tolist()` (atau `np.where(arr > half, arr - t, arr).tolist()` untuk nilai umum / `r = rng.integers(-half, half + 1, RING_N).tolist()`), memisahkan konversi NumPy/Python dari operasi kriptografi OpenFHE (atau catat terpisah).
  2. Sebelum WP5 (C1): jika tidak dilakukan re-run `v4`, **wajib** kualifikasi di catatan tabel C1 bahwa `query_encrypt_ms ≈ 6,2 ms`, `db_encrypt ≈ 5,9–6,2 ms`, dan `policy_binary_check ≈ 27,2 ms` (v3) menyertakan `~1,5–1,9 ms` overhead pra-pemrosesan Python (`MakePackedPlaintext + Encrypt` C++ OpenFHE murni `~4,5 ms`, dan 1 cek biner `~25,2–25,8 ms`).

---

#### M4 — Jalur opsi kebijakan ketat (`--strict-policy` dan `--w-min > 1`) crash dan jalur penolakan norma terenkripsi tidak teruji
- **Lokasi:**
  - `experiments/scripts/wp4_bfv_singlekey_openfhe.py:451, 598, 853-886, 1402`
- **Bukti (perintah + keluaran):**
  1. Menjalankan flag opsional `--strict-policy` dengan default `--w-min 1` (sehingga semua $\tau$ ditolak oleh $a \cdot w_{\min} > b$ dan seluruh konfigurasi masuk `skipped_configs`) langsung crash di baris 1402 (`for k in js["configs"][0]["checks"]:`):
     ```text
     $ OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/wp4_bfv_singlekey_openfhe.py \
         --data-label SYNTHETIC_spikein_REAL_bg --tiers JPT --L 4096 --plain-modulus 1032193 --strict-policy --w-min 1 --out-dir /tmp/rev26_ff4
     File ".../experiments/scripts/wp4_bfv_singlekey_openfhe.py", line 1402, in main
       for k in js["configs"][0]["checks"]:
     IndexError: list index out of range
     RC=1
     ```
  2. Pada baris 598, `guard1(int(qv.sum()), args.w_min, args.w_max, "q")` dipanggil dalam **plaintext** sebelum `ct_q` dienkripsi. Akibatnya jika pengguna menjalankan `--w-min 50` untuk mendemonstrasikan penolakan kueri berbobot rendah oleh kebijakan server (`policy_verdict` baris 451), skrip langsung berhenti dengan `ValueError` pada kueri pertama alih-alih menolak kueri tersebut di `policy_verdict`.
  3. Di `malicious_tests` (baris 853–886), hanya 5 jenis pelanggaran cek biner (`gamma != 0`) yang diuji; tidak ada uji kueri biner terenkripsi dengan `|q| = 0` atau `|q| = 501` melalui `run_policy` + `policy_verdict` (padahal `selftests` hanya menguji `guard1` plaintext). Uji independen kami memastikan jalur terenkripsi bekerja benar: `norm_zero_all0 → qn_dec = 0, nonzero_gamma = 0/3` dan `norm_over_501 → qn_dec = 501, nonzero_gamma = 0/3`, keduanya akan ditolak oleh syarat `w_min <= qn_dec <= w_max`.
- **Usulan perbaikan:**
  - Jaga baris 1402 dengan `if js["configs"]:` (bila kosong, catat status eksplisit semua konfigurasi dilewati oleh `--strict-policy`).
  - Di baris 598, cek hanya `1 <= int(qv.sum()) <= args.w_max` sebagai validitas input dataset (bukan `args.w_min`), agar `args.w_min > 1` benar-benar menguji penolakan di `policy_verdict` atas `qn_dec` terenkripsi.
  - Tambahkan 2 kasus uji di `malicious_tests`: `binary_empty_q_norm_0` (`|q| = 0`) dan `binary_overweight_q_norm_501` (`|q| = 501`), keduanya wajib lolos cek biner (`gamma == 0`) tetapi ditolak oleh `norm_out_of_range`.

---

### MINOR

#### m1 — Teks bertumpuk pada PNG `07` dan ketidaksinkronan nomor baris / exit code pada PNG `08`
- **Lokasi:**
  - `experiments/figures/process_log_2026-12-06/07_wp4_inputs_sha256_before_v1_2026-12-06.png`
  - `experiments/figures/process_log_2026-12-06/08_wp4_guard2_failfast_v1_2026-12-06.png`
  - `experiments/scripts/terminal_capture.py:35`
- **Bukti:** Inspeksi visual langsung atas PNG `07` menunjukkan baris 5–8 blok perintah hijau bertumpuk/tidak terbaca karena perintah bash multi-baris mengandung karakter `\n` sedangkan `terminal_capture.py:35` tidak memecah `\n` sebelum `textwrap.wrap` (akibatnya `PIL.ImageDraw.text` merender banyak baris visual namun `y` hanya bertambah `1 × lh`). Pada PNG `08`, traceback merujuk `line 1107` (versi v1 sebelum refaktor v3 ke `line 1316`) dan penggunaan `| tail -3` membuat header `terminal_capture.py` mencetak `exit code 0` walau skrip Python keluar dengan `exit code 1`. (Transkrip `.txt` `07` dan `08` utuh; PNG `09` dan `10` bersih dan terbaca jelas.)
- **Usulan perbaikan:** Pecah `text.splitlines()` sebelum `textwrap.wrap` di `terminal_capture.py` (untuk run mendatang), dan bila PNG `07`/`08` dirender ulang, gunakan `set -o pipefail` atau tangkap perintah satu baris agar `exit code` dan nomor baris v3/v4 selaras.

#### m2 — `noise_probe` tidak menguji batas skalar terbesar `516/1547` ($a+b = 2063$) maupun `gamma` kueri jahat padat, dan memakai hasil dekripsi sebagai referensi langkah 0
- **Lokasi:** `experiments/scripts/wp4_bfv_singlekey_openfhe.py:901, 910, 915, 925`.
- **Bukti:** Baris 915 hanya memilih `BOUNDARY[t][1]` (`1/1033`, $a+b = 1034$, `a = 1`, headroom `10–12` bit) dan tidak menguji `BOUNDARY[t][0]` (`516/1547`, $a+b = 2063$, `a = 516`). Uji independen kami (`task-72`) membuktikan `516/1547` mengonsumsi ~1–2 bit margin tambahan:
  ```text
  t=1032193 L=4096 tau=516/1547 (a+b=2063) disjoint_500 : Z=-516000 exact=30/30 (all 8192 slots) headroom_5reps=[9, 11, 10, 9, 9]
  t=1032193 L=8192 tau=516/1547 (a+b=2063) disjoint_500 : Z=-516000 exact=30/30 (all 8192 slots) headroom_5reps=[9, 8, 10, 9, 9]
  t=  65537 L=8192 tau=32/  97 (a+b= 129) disjoint_500 : Z= -32000 exact=30/30 (all 8192 slots) headroom_5reps=[16, 18, 17, 17, 16]
  GAMMA t=1032193 L=8192 dense_random_Zt : qn_dec=348950 nonzero=3/3 all8192_exact=True headroom=19
  ```
  Margin terendah tetap aman penuh (**8 bit** pada `516/1547` $L=8192, t=1032193$, `30/30` exact di semua 8.192 slot). Selain itu, baris 901/910/925 mengoper `dec(...)` sebagai argumen `expected` ke `headroom_bits` alih-alih nilai plaintext ekspektasi (sehingga kegagalan langkah 0 tidak terdeteksi langsung oleh `headroom_bits`, walau sudah dicek oleh `exactness`/`edge_tests`).
- **Usulan perbaikan:** Tambahkan `BOUNDARY[t][0]` (`516/1547` / `32/97`) dan `gamma_dense_random` ke `noise_probe`, dan bangun vektor `expected` dari nilai plaintext (cek `dec == expected` di langkah 0).

#### m3 — Hardcode `"n_nonzero_gamma": 0` di kontrol valid, parameter mati `enforce_policy=True`, dan `--extra-taus` bertarget `t` lain diabaikan diam-diam
- **Lokasi:** `experiments/scripts/wp4_bfv_singlekey_openfhe.py:499-502, 796, 885`.
- **Bukti:** Baris 885 menulis `"n_nonzero_gamma": 0` secara statis alih-alih `sum(g != 0 for g in g_dec)` (kontrol valid tetap teruji lewat `refused`, `binary_check_failed`, dan `gamma_exact`, dan audit `_raw_synthetic.csv.gz` mengonfirmasi `gamma_decrypted == "0;0;0"` di seluruh 12 konfigurasi). Baris 796 mendeklarasikan parameter `enforce_policy=True` yang tidak pernah dibaca di badan `eval_pair`. Baris 499–502 diam-diam mengabaikan `--extra-taus a/b@t2` apabila `t2` tidak ada dalam `--plain-modulus` (terbukti pada uji CLI `--plain-modulus 1032193 --extra-taus 33/98@65537`).
- **Usulan perbaikan:** Ganti baris 885 menjadi `sum(g != 0 for g in g_dec)`, hapus parameter mati `enforce_policy`, dan tolak `--extra-taus` dengan `t` di luar `--plain-modulus` di awal `main()`.

#### m4 — Cakupan verifikasi `wp4_raw_data_verify.py` belum memeriksa isi `_raw_synthetic.csv.gz` maupun `mean`/`std`/`min`/`max` timing
- **Lokasi:** `experiments/scripts/wp4_raw_data_verify.py:46-105`.
- **Bukti:** `wp4_raw_data_verify.py` memeriksa SHA-256 `raw_synthetic`, tetapi tidak memverifikasi jumlah baris (`1.377`) atau konsistensi isinya; untuk `raw_timing` hanya membandingkan `n`, `median`, dan `p95` (tidak mengecek `mean`, `std`, `min`, `max`); dan untuk `raw_pairs` menghitung ulang dari kolom `inter_plain/q_weight/x_weight` di CSV tanpa cross-check sampel terhadap `.npy`. Audit independen kami menutup ketiganya dengan **0 galat** (`1.377` baris `raw_synthetic`, `192` kelompok `raw_timing` lengkap 7 statistik, `3.015` baris `raw_pairs` langsung vs `.npy`).
- **Usulan perbaikan:** Tambahkan cek `mean`/`std`/`min`/`max` dan verifikasi dasar baris `raw_synthetic` ke `wp4_raw_data_verify.py` (opsional, untuk reprodusibilitas paket data publik).

#### m5 — Pengungkapan kondisi mesin di §10 & ketiadaan warm-up terpisah pada `query_encrypt` / `policy_*` / `db_encrypt`
- **Lokasi:** `wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06.md:705-739`; `wp4_bfv_singlekey_openfhe.py:596-603, 629-636`.
- **Bukti:** Kondisi mesin (`swap 8,0 GiB / 0,00 GiB free`, `MemAvailable 11,7 GiB`, `governor powersave`, `loadavg 1,31–1,85`, `major page faults = 0`, rasio CPU/wall `2065,0 / 2066,3 s = 99,94%`) sudah dicatat jujur di §9b, JSON, dan `_resources.csv`. Pemeriksaan `_raw_timing.csv.gz` menunjukkan tidak ada lonjakan *cold-start* bermakna pada sampel pertama (`JPT L=4096 t=1032193`: `query_encrypt` pertama `6,168 ms` vs median `6,181 ms`; `policy_norm_recompute` pertama `15,234 ms` vs median `15,221 ms`; `db_encrypt_vector` pertama `6,122 ms` vs median `6,178 ms`), dan `std/median < 1,2%` berkat `majflt = 0`.
- **Usulan perbaikan:** Tambahkan 1 kalimat di §10 (dan di bagian eksperimen C1) bahwa benchmark berjalan pada host desktop dengan `governor=powersave` dan swap terisi dari beban sistem lain, namun tanpa major page fault (`ru_majflt = 0`, utilisasi CPU `99,94%`); pastikan WP4b-A (Paillier) dijalankan pada kondisi mesin dan `OMP_NUM_THREADS=1` yang setara.

#### m6 — Skrip bantu lama `fhe_genomic_sandbox.py` dan `jaccard_edge_and_range_check.py` masih menyimpan klaim/rumus Guard 2 lama (`review_math_code_v1` P6)
- **Lokasi:** `scripts/sandbox/fhe_genomic_sandbox.py:77, 175`; `experiments/scripts/jaccard_edge_and_range_check.py:25-38`.
- **Bukti:** `grep` langsung mengonfirmasi `fhe_genomic_sandbox.py:77` masih menulis `"guaranteed for t = 1,032,193 across all L <= 8,192..."` dan `jaccard_edge_and_range_check.py:38` masih memakai notasi `p/q` serta batas longgar `1850`. Ini **bukan kesalahan WP4** (brief WP4 secara eksplisit melarang mengubah skrip lama), namun tetap perlu dicatat sebagai butir terbuka sebelum publikasi/rilis artefak C1.
- **Usulan perbaikan:** Arsipkan atau perbarui kedua skrip bantu lama dalam tugas higiene terpisah sebelum submit/rilis kode C1.

#### m7 — Cek semua 8.192 slot pada `gamma` belum dijalankan eksplisit di `run_policy`/`malicious_tests`, dan urutan label nama folder vs nama berkas berbeda ringan
- **Lokasi:** `experiments/scripts/wp4_bfv_singlekey_openfhe.py:432, 1346-1347`.
- **Bukti:** Addendum T2 §5 #3 menyarankan verifikasi `SetLength(N)` pada `gamma` dan `[[Z]]`; WP4 mengecek penuh 8.192 slot pada `[[Z]]` (`layout_check`), tetapi hanya slot 0 pada `gamma` (`baris 432`). Uji independen kami (`task-72`) telah mengonfirmasi seluruh **8.192/8.192 slot** `gamma` identik dengan `gamma_expected` pada seluruh 9 kasus uji lintas 4 konfigurasi `(t, L)`. Selain itu, folder keluaran bernama `..._REAL_bg_SYNTHETIC_spikein_...` sedangkan nama berkas di dalamnya `..._SYNTHETIC_spikein_REAL_bg_...` (keduanya jujur dan memuat kedua tag, hanya urutan berbeda).
- **Usulan perbaikan:** Tambahkan satu cek `SetLength(RING_N)` untuk `gamma` pada satu kueri valid dan satu kueri jahat di skrip WP4 bila diperbarui; seragamkan konvensi urutan tag di tugas berikutnya.

---

## Status Butir "Wajib Sebelum WP4" (`review_math_code_v1` & `review_OFHE1` + REV9 N1/N2)

| Sumber & Butir | Status Aktual di WP4 v3 | Bukti / Lokasi |
|---|---|---|
| **WP2 #1 (K2):** `--plain-modulus` (`65537`, `1032193`), validasi $t$ prima NTT, Guard 2 proaktif fail-fast + tolak $a/b$ tak tereduksi | **TERPENUHI (catatan M2)** | `wp4_bfv_singlekey_openfhe.py:182-203, 1302-1316`. Fail-fast teruji gagal sebelum enkripsi (`33/98@65537`, `1/1034@1032193`, `2/4@1032193`). Bug hanya di tabel pelaporan `guard2_table` (M2). |
| **WP2 #2 (K4):** 1 ciphertext $L=8192$, 12 rotasi `+2^k` + 1 *row-swap* `EvalAutomorphism(16383)` di OpenFHE Linux | **TERPENUHI PENUH** | `baris 338-383`; 13 kunci automorfisme terverifikasi, kontrol *row-swap* & `-a|q|` lulus di semua 12 konfigurasi. |
| **WP2 #3 (P3):** Loader `.npy` + metadata lokus WP1b `(CHROM, POS, REF, ALT, carrier_allele)`, validasi biner `{0,1}`, Guard 1 tanpa mutasi, referensi `&`/`|` + `Fraction`, `center_lift` di semua jalur, uji batas `Z = 0, ±1` & ekstrem lintas baris, `--data-label` wajib & nama berversi | **TERPENUHI SEBAGIAN BESAR (catatan M1)** | `baris 213-315, 778-850, 1272, 1307-1308`. Verifikasi SHA-256 42 berkas input sebelum & sesudah + `bg_diff_vs_wp1b = 0` di seluruh 6 pasangan `tier × L`. Sisa: label `"REAL test queries"` / `"REAL_pair"` (M1). |
| **WP2 #4 (P1, P2) & OFHE1 #4 (P5, M3, M4):** Timer terpisah tanpa amortisasi, ukuran ct vektor + norma + total + kunci, warm-up + keygen reps, `median/p95/mean/std`, `OMP_NUM_THREADS=1`, `log2 q` & `sec_level`, tanpa `except Exception: pass`, uji headroom noise, `clear_keys(cc)` | **TERPENUHI SEBAGIAN BESAR (catatan M3, m2, m5)** | `baris 341-356, 459-474, 560-591, 647-670, 756, 1228-1255`. `clear_keys` dipanggil tiap konfigurasi; `headroom_bits` mengukur batas empiris; tidak ada `except Exception: pass`. Sisa: overhead Python `pt_slots` di timer enkripsi/cek biner (M3) dan headroom `516/1547` (m2). |
| **WP2 #5 (P6):** Sinkronisasi `fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`, `SKILL.md` | **`SKILL.md` SUDAH; 2 skrip lama BELUM (di luar lingkup WP4)** | `SKILL.md` sudah disinkronkan 2026-11-25; 2 skrip bantu lama masih memuat klaim Guard 2 lama (m6), wajar karena brief WP4 melarang menyentuh skrip lama. |
| **OFHE1 #2 (P3, M2) & REV9 N2:** Fail-fast semua `(L, t, τ)` di awal `main()` sebelum loop enkripsi; `1 <= L <= 8192`; `w_max >= 1`; `assert` diganti `raise RuntimeError`; semua self-test masuk exit code | **TERPENUHI (catatan M4)** | `baris 226-227, 1296-1316, 1393-1405`. N2 terverifikasi gagal di `t=65537` sebelum `t=1032193` mulai. Exit code mencakup 20 cek keseluruhan. Celah hanya pada `--strict-policy` bila semua konfigurasi dilewati (M4). |
| **OFHE1 #3 (P2):** Uji kebocoran / tata letak slot pada pasangan non-disjoint (`c > 0`, dan `row2_overlap > 0` untuk `L = 8192`) | **TERPENUHI PENUH** | `baris 705-714, 760-775`; `.md:612-623`. Semua 12 konfigurasi memakai pasangan `c > 0` (dan `c_in_row2 > 0` untuk $L=8192$). |
| **REV9 N1:** Pisahkan `query_encrypt_ms` dari `server_eval_per_pair_ms`, 1 sampel per pasangan unik tanpa *pseudo-replication*, hitung total waktu online per kueri | **TERPENUHI PENUH (catatan M3)** | `baris 600, 657-668, 745-754`. `n(server_eval_per_pair_ms) == pairs_evaluated` (`510 / 2530 / 12450 / 12580`), `n(query_encrypt_ms) == 10`. Tidak ada pseudo-replication. |

---

## Perintah Verifikasi Independen yang Dijalankan dan Hasilnya

Seluruh perintah dijalankan **read-only terhadap repositori** (re-run sementara JPT ditulis ke `/tmp/rev26_wp4_jpt` lalu dihapus; `git status` terkonfirmasi bersih tanpa modifikasi berkas lain):

| # | Perintah | Hasil |
|---|---|---|
| 1 | `OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/wp4_raw_data_verify.py experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06.json` | Exit `0`, **`RESULT: ALL PASS`** (SHA-256 3 raw file cocok; `292.440` baris `raw_pairs` 0 mismatch; 55 grup & TP/FP/FN/TN cocok JSON; 192 grup `raw_timing` cocok; 42 berkas input SHA-256 tak berubah). |
| 2 | Audit Python independen atas JSON v3, `manifest_SYNTHETIC.json`, `rows_*.tsv`, `pairs_test_seed0_*.tsv`, `X_*.npy`, `_raw_pairs.csv.gz`, `_raw_timing.csv.gz`, `_raw_synthetic.csv.gz`, `_exactness.csv`, `_timing.csv`, `_resources.csv` | Exit `0`. `script` & `manifest` SHA-256 cocok; **10/10** kueri uji di semua 6 pasangan `tier × L` adalah `is_case_SYNTHETIC = 1` (**M1**); **3.015 baris** `raw_pairs` cocok langsung dengan `.npy` (`0` mismatch); **192/192** grup `raw_timing` cocok penuh pada `n/median/p95/mean/std/min/max` (`0` selisih); **1.377 baris** `raw_synthetic` `0` galat internal; **4 ambang terkunci** salah label `"informational"` di `guard2_table` (**M2**); CSV exactness (`55`), timing (`192`), resources (`12`) dan aritmetika `online_per_query_from_medians` cocok 100% dengan JSON. |
| 3 | Cross-check arsip v1 (`_archive/.../v1...json`), seluruh 24 baris seed 0 `wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`, dan konsistensi `m_j` di `manifest` vs `reserved_cols_*.tsv` vs `panel_*_REAL.tsv` | Exit `0`. Bug v1 terkonfirmasi tepat pada `EAS_L8192 t=65537` (`1/66` tercatat dua kali → `5060/2530`, `exit_code=1`), selesai di v2/v3. **19/19** baris WP4a yang masuk daftar terkunci WP4 cocok 100% (5 sisanya = F1 `t=65537` di luar daftar Youden Q49). `m_j` cocok 100% (`4032 bg + 4 sig = 4036` m=1, `60 unused + 4096 pad = 4156` m=0 untuk $L=4096$; `8128 + 4 = 8132` m=1, `60` m=0 untuk $L=8192$). |
| 4 | Uji CLI fail-fast N2 & edge-case (`33/98@65537` dengan `--plain-modulus 1032193 65537`; `2/4@1032193`; `--strict-policy --w-min 1`) | `33/98@65537` & `2/4@1032193` gagal `ValueError` **sebelum enkripsi** (`RC=1`). `--strict-policy --w-min 1` crash `IndexError: list index out of range` di baris 1402 (**M4**). `--extra-taus 33/98@65537` saat `--plain-modulus 1032193` diabaikan diam-diam (**m3**). |
| 5 | Re-run independen penuh OpenFHE pada JPT (`--tiers JPT --L 4096 8192 --plain-modulus 1032193 65537 --force-wrap-demo --out-dir /tmp/rev26_wp4_jpt`) | Exit `0` (durasi 2m 16s). Seluruh 4 konfigurasi JPT: `pairs=510/510`, `0/0` mismatch pada semua $\tau$, seluruh **20/20** `overall_checks = True`, latensi konsisten dalam `~1–3%` terhadap v3 (`eval/pair`: `22,75–24,07 ms`). `/tmp/rev26_wp4_jpt` dibersihkan. |
| 6 | Suite red-team kriptografi & timing OpenFHE independen (`OMP_NUM_THREADS=1`): indeks automorfisme, `30` ulangan `516/1547` & `32/97` (all 8.192 slots + headroom), `gamma` 9 jenis kueri termasuk 1-slot UNUSED / 1-slot $j \ge L$ / *sum-spoofing* / `|q|=0` / `|q|=501` (all 8.192 slots + headroom), dan dekomposisi overhead Python `pt_slots` | Exit `0`. 13 indeks automorfisme cocok exact; `516/1547` & `32/97` exact **`30/30`** di semua 8.192 slot (headroom `516/1547`: **`8–11` bit**, **m2**); semua 9 kasus `gamma` **`all8192_exact=True`** dengan semua serangan tertolak `3/3` (headroom `19–26` bit); `pt_slots` terbukti menambah **`1,901 ms`** pure-Python loop ke `encrypt_slots` (`6,447` vs `4,538 ms`) dan `~2,0 ms` per cek biner (`27,804` vs `25,838 ms`) (**M3**). |
| 7 | `grep` klaim terlarang & status skrip bantu lama (`fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`) + inspeksi visual PNG `07..10` | **0 klaim baru terlarang** di skrip/laporan WP4. Kedua skrip bantu lama masih memuat klaim Guard 2 lama (**m6**). PNG `07` bertumpuk teks di blok perintah & PNG `08` merekam baris v1 + `exit code 0` (**m1**); PNG `09` & `10` bersih. |

---

## Wajib Sebelum WP5 (Draf C1)

1. **Perbaiki disiplin label REAL vs SYNTHETIC (M1):** Pastikan seluruh teks, tabel, dan keterangan gambar C1 menyebut dengan tegas **"controlled benchmark: REAL 1000G chr22 carrier background + SYNTHETIC ClinVar `PLA2G6` spike-in (seed 0)"** — jangan pernah menyalin label `"REAL test queries"` atau `"REAL_pair"` dari tabel §1/§6 WP4 v3 ke naskah C1.
2. **Perbaiki bug `guard2_table` (M2) dan jalur `--strict-policy` / `--w-min` (M4) di `wp4_bfv_singlekey_openfhe.py`:** Minimal terapkan patch kode untuk M1, M2, M4 (dan m3) agar artefak skrip C1 tidak memiliki bug pelaporan/crash saat diuji ulang reviewer eksternal.
3. **Selesaikan atau kualifikasi overhead Python `pt_slots` sebelum tabel komparasi BFV vs Paillier WP4b-A (M3):**
   - **Disarankan:** hilangkan loop Python `center_lift` yang tidak perlu pada input biner/norma dan undian `r` bertanda, lalu jalankan ulang WP4 (`v4`) atau jalankan micro-benchmark terverifikasi yang konsisten sehingga `query_encrypt_ms` (`~4,5 ms`), `db_encrypt_*` (`~4,5 ms`), dan `policy_binary_check_one_ms` (`~25,2–25,8 ms`) mencerminkan biaya kriptografi OpenFHE murni (sebanding dengan OFHE1 v2 dan adil terhadap WP4b-A Paillier).
   - **Alternatif minimum (bila tidak re-run):** laporkan eksplisit di C1 bahwa angka enkripsi/cek biner v3 (`6,18 ms` / `27,2 ms`) mencakup `~1,5–1,9 ms` overhead konversi Python, sementara `server_eval_per_pair_ms` (`22,52–23,91 ms`) adalah C++ OpenFHE murni.
4. **Penyelarasan eksperimen WP4b-A (Paillier) agar adil di C1 (m5):** Jalankan WP4b-A pada mesin yang sama, `OMP_NUM_THREADS=1`, dengan pencatatan kondisi mesin identik (`governor`, `loadavg`, `MemAvailable`, `ru_majflt = 0`), dan pisahkan jelas antara enkripsi kueri, evaluasi per rekam (`r^N` online vs offline), dekripsi, serta profil kebocoran masing-masing pihak (jangan membandingkan apel dengan jeruk).
5. **Wajib kutip & batas klaim di C1 (`CLAUDE.md` §4 & §7):**
   - Wajib mengutip **EdalatNejad et al. (PoPETs 2023, `doi:10.56553/popets-2023-0091`)** untuk cek biner acak tanpa ZK di BFV, hitung ulang `|q|`, dan komparasi BFV vs HE aditif; **Shimizu et al. (BMC Bioinformatics 2015, `doi:10.1186/1471-2105-16-S18-S6`)** untuk offset Tversky/Jaccard tanpa pembagian dan hitung ulang `|q|`; **Pratapa & Essex (JISA 2024)**; **PatDiscover (ACSACW 2025)**; dan **Jagadeesh et al. (2019)**.
   - Tulis eksplisit di bagian *Threat Model / Limitations* C1: (a) RS pemegang kunci single-key belajar `c_i`, `|q|`, dan sebagian besar `q` via *zero-row peeling* (diselesaikan di J1); (b) `q` tersembunyi dari RS hanya di bawah non-kolusi cloud ⟂ RS; (c) koin `r` wajib dari CSPRNG pasca-penerimaan `[[q]]` oleh pihak non-kolusi klinisi; (d) cek biner hanya memvalidasi nilai `q`, bukan bentuk/noise ciphertext (IND-CPA^D: Cheon et al. CCS 2024; Checri et al. CRYPTO 2024); (e) konflik $\tau$ terkalibrasi Youden vs mode ketat $a \cdot w_{\min} > b$ disajikan jujur sebagai *privacy–utility trade-off* (Q47).
6. **Higiene pra-rilis artefak (m1, m6):** Sebelum membuka repositori/suplemen C1, perbaiki atau arsipkan `fhe_genomic_sandbox.py` dan `jaccard_edge_and_range_check.py` agar tidak bertentangan dengan Guard 2 `CLAUDE.md` §3A, serta perbaiki wrapping `\n` di `terminal_capture.py` (PNG `07`).
