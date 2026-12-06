# Cek Ulang (REV26b) — WP4 Single-Key BFV (C1) di OpenFHE (PATCH26 / v4 & v4_strict)

- **Tanggal:** 2026-12-06
- **Reviewer:** Antigravity (Review Thread, read-only kecuali berkas ini)
- **Review acuan:** [`internal_review/reviews/review_WP4_bfv_singlekey_v1_2026-12-06.md`](file:///home/vipkas/Documents/doctoral/internal_review/reviews/review_WP4_bfv_singlekey_v1_2026-12-06.md) (REV26, putusan awal: `TERIMA DENGAN REVISI` — 0 KRITIS, 4 MAYOR [M1–M4], 7 MINOR [m1–m7])
- **Brief perbaikan:** [`research_management/task_specs/PATCH26_apply_REV26_fixes.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/PATCH26_apply_REV26_fixes.md)
- **Objek cek ulang:**
  - Skrip aktif:
    - [`experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py) (1.589 baris, sha256 `10fb1464e989b913...`)
    - [`experiments/scripts/wp4_raw_data_verify_v2.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4_raw_data_verify_v2.py) (218 baris, sha256 `568db4d83c18a983...`)
    - [`experiments/scripts/terminal_capture_v2.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/terminal_capture_v2.py) (86 baris, sha256 `201a25616d24b496...`)
  - Hasil aktif di [`experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/):
    - Run utama `v4`: `wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06.{json,md,_exactness.csv,_timing.csv,_resources.csv,_raw_pairs.csv.gz,_raw_timing.csv.gz,_raw_synthetic.csv.gz}` (JSON sha256 `56c1de77962a3644...`)
    - Run mode ketat terpisah `v4_strict`: `wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_strict_2026-12-06.{json,md,_exactness.csv,_timing.csv,_resources.csv,_raw_pairs.csv.gz,_raw_timing.csv.gz,_raw_synthetic.csv.gz}` (JSON sha256 `654562f80f8c6df5...`)
  - Log proses & tangkapan PNG: `process_log/07..12_*.txt` dan [`experiments/figures/process_log_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-06/) (`07..12_*.png`)
  - Arsip v3: [`_archive/experiments/scripts/`](file:///home/vipkas/Documents/doctoral/_archive/experiments/scripts/) (`wp4_bfv_singlekey_openfhe.py`, `wp4_raw_data_verify.py`) dan [`_archive/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/`](file:///home/vipkas/Documents/doctoral/_archive/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/) (seluruh berkas v1 & v3 beserta `process_log` lama).

---

## 1. Putusan

**PUTUSAN: `TERIMA`**

- **Ringkasan temuan REV26:** **4/4 MAYOR (M1–M4) TERTUTUP PENUH**, **6/7 MINOR (m1–m5, m7) TERTUTUP PENUH**, dan **1/7 MINOR (m6 — skrip bantu WP2 lama di luar lingkup WP4) DICATAT JUJUR** sesuai brief PATCH26 (tetap terbuka sebagai pengingat sebelum rilis C1).
- **Temuan baru pada REV26b:** **0 KRITIS, 0 MAYOR, 3 MINOR non-pemblokir (N1–N3)**. Tidak ada satu pun yang memengaruhi keabsahan angka `v4` atau `v4_strict`, dan **tidak memerlukan eksekusi ulang WP4**.
- **Kelayakan lanjut:** Artefak `v4` dan `v4_strict` siap menjadi dasar numerik resmi bagian single-key BFV (C1) serta untuk disandingkan dengan hasil WP4b-A (Paillier) pada WP5, dengan tetap mencantumkan pengungkapan kondisi mesin (`powersave`, desktop bersama) seperti sudah tertulis jujur di §10 laporan.

---

## 2. Tabel Status Temuan REV26 (M1–M4, m1–m7)

| ID | Tingkat Awal | Status REV26b | Lokasi Kode / Artefak | Bukti Verifikasi Independen |
|---|---|---|---|---|
| **M1** | MAYOR | **TERTUTUP** | `v4.py:685,698,1063`; `v4.md:3,33–99,548`; `v4_strict.md:3,33–99,548` | Pencarian lintas `v4.py`, `v4.md`, `v4_strict.md`, `v4.json`, dan `v4_strict.json` menghasilkan **0 kemunculan** string `REAL test queries`, `REAL_pair`, `real_queries`, maupun `all_real_queries`. Diganti konsisten menjadi `test queries (REAL bg + SYNTHETIC spike-in)`, `Z_primary_tau_..._REAL_bg_SYNTHETIC_spikein_pair`, `test_queries_pass_policy_exactly`, dan kalimat eksplisit di tajuk (`v4.md:3`: *"Every test query is a SYNTHETIC spike-in case on the REAL background (not a real patient query)"*). |
| **M2** | MAYOR | **TERTUTUP** | `v4.py:1488–1504`; `v4.json`, `v4_strict.json` (`guard2_table`, `overall_checks.guard2_locked_taus_pass`) | Himpunan `locked` kini dibangun per `t` dan dideduplikasi per `(t, ab)`. Hasil verifikasi pada `v4` dan `v4_strict`: tepat **33 baris `pass (locked for this t)`** (**26** untuk `t = 1032193`, **7** untuk `t = 65537`), seluruh 33 cocok 1-ke-1 dengan himpunan $\tau$ evaluasi (`missing = ∅`, `extra = ∅`, `ok = True` 33/33); **11 baris `REJECT (negative control)`** (**5** untuk `t = 1032193`, **6** untuk `t = 65537`, termasuk `33/98`) ditolak 11/11 (`ok = False`); **25 baris `informational`** (cross-$t$: 3 untuk `1032193`, 22 untuk `65537`; total 69 baris tabel). Keempat $\tau$ yang dulu salah label (`1/45`, `1/33`, `1/59` di `t = 65537` dan `1/64` di `t = 1032193`) kini berstatus `pass (locked for this t)` dan terkunci di `overall_checks["guard2_locked_taus_pass"] = True`. |
| **M3** | MAYOR | **TERTUTUP** | `v4.py:373–392, 443–468`; `v4.json`, `v4_strict.json` (`timing_ms`) | Fungsi tervektorisasi `to_slot_list()` + `encrypt_timed()` dan sampling bertanda `rng.integers(-half, half + 1, RING_N)` memisahkan konversi Python dari operasi OpenFHE C++. Median lintas 12 konfigurasi `v4` (`v4_strict` dalam tanda kurung): `query_encrypt_ms` **`4,552–4,590 ms`** (`4,539–4,591 ms`, terpecah atas `encode 1,410–1,432 ms` + `Encrypt_only 3,132–3,166 ms`, dengan `query_python_convert_ms = 0,146–0,150 ms`); `db_encrypt_vector_ms` **`4,523–4,555 ms`** (`convert 0,138–0,141 ms`); `db_encrypt_norm_broadcast_ms` **`4,526–4,549 ms`** (`convert 0,360–0,364 ms`); `policy_binary_check_one_ms` **`25,548–25,716 ms`** (`25,456–25,689 ms`, dengan `policy_r_python_convert_one_ms = 0,192–0,264 ms`; total $k=3$: `76,516–77,436 ms`). **Cocok rapat dengan pengukuran independen REV26 (`4,538 ms` enkripsi, selisih 0,3–1,1%; `25,838 ms` satu cek biner, selisih 0,5–1,1%).** Sampling bertanda terverifikasi seragam penuh atas seluruh $t$ residu $\mathbb{Z}_t$ (untuk $t$ ganjil, `half = (t-1)//2`, rentang `[-half, +half]` berukuran tepat $t$). `server_eval_per_pair_ms` tetap konsisten (`22,566–23,931 ms` di `v4`, `22,504–23,861 ms` di `v4_strict`). |
| **M4** | MAYOR | **TERTUTUP** *(lihat catatan minor N1)* | `v4.py:674–690, 711–716, 799, 961–982, 1458–1464, 1577–1579`; `v4_strict.*` | **(a) Fail-safe konfigurasi kosong:** Uji langsung `--strict-policy --w-min 1` pada `/tmp` tidak lagi crash `IndexError`; menulis keluaran valid dengan `at_least_one_config_evaluated: False` dan `exit code 1`. **(b) Penegakan `w_min` pada `|q|` hasil dekripsi:** `v4.py:674` hanya memeriksa `guard1(wq, 1, w_max)` untuk validitas dataset; `w_min` ditegakkan pasca-dekripsi per $\tau$ (`policy_verdict`). Uji langsung `--w-min 70` (JPT `L=4096`, `t=1032193`) menerima tepat 7/10 kueri (`|q| ≥ 70`) dan menolak 3/10 kueri (`|q| ∈ {50, 55, 66}`) dengan `norm_out_of_range` (`test_queries_pass_policy_exactly = True`). **(c) Uji terenkripsi `|q| = 0` dan `|q| = 501`:** Ditambahkan `binary_empty_q_norm_0` dan `binary_overweight_q_norm_501` (`v4.py:962–966`); **72/72 baris** (2 kasus × 3 ulangan × 12 konfigurasi) pada `v4` maupun `v4_strict` lolos cek biner (`n_nonzero_gamma = 0`, `gamma_all_slots_exact = True`) dan ditolak oleh `norm_out_of_range` dengan `q_norm_decrypted ∈ {0, 501}` (`encrypted_norm_out_of_range_tested = True`). **(d) Run mode ketat terpisah (`v4_strict`):** Dijalankan bersih (`--strict-policy --w-min auto`), hasil terpisah dan terverifikasi konsisten (rincian di §3.3). |
| **m1** | MINOR | **TERTUTUP** | `terminal_capture_v2.py:38, 73`; `process_log/07..12_*.txt`; PNG `07..12` | `terminal_capture_v2.py:38` memecah `\n` sebelum `textwrap` dan menjalankan perintah di bawah `bash -o pipefail` (`L73`). Inspeksi visual langsung terhadap keenam PNG (`07..12`) memastikan seluruh teks tajam, terbaca jelas, tanpa tumpang tindih baris; PNG `08` menampilkan `rc=${PIPESTATUS[0]}` eksplisit pada 6 uji fail-fast v4. |
| **m2** | MINOR | **TERTUTUP** | `v4.py:506–515, 999–1048`; `v4.json`, `v4_strict.json` (`noise_headroom`) | `headroom_bits()` kini memeriksa langkah 0 terhadap vektor slot plaintext eksak (`noise_probe_step0_exact_and_positive = True`). `noise_probe` menjalankan 6 probe/konfigurasi termasuk `BOUNDARY[t][0]` (`Z_edge_disjoint_500_500_tau_516_1547`: headroom min **9 bit** di `t=1032193`; `tau_32_97`: min **16 bit** di `t=65537`) dan `gamma_binary_check_dense_random_malicious_query` (min **19–20 bit** di `t=1032193`, **23 bit** di `t=65537`). |
| **m3** | MINOR | **TERTUTUP** | `v4.py:892, 982, 995, 1465–1468`; PNG `08` | `n_nonzero_gamma` dihitung lewat `sum(g != 0 for g in g_dec)` (`L982, L995`); argumen mati `enforce_policy` dihapus dari `edge_tests` (`L892`); `--extra-taus` dengan `t` di luar `--plain-modulus` ditolak fail-fast (`L1465–1468`, terkonfirmasi di log & PNG `08`). |
| **m4** | MINOR | **TERTUTUP** | `wp4_raw_data_verify_v2.py:1–218`; `process_log/10, 12` | Verifier v2 memeriksa seluruh **292.440** baris `raw_pairs` langsung terhadap matriks `.npy`, seluruh 7 statistik waktu (`n/median/p95/mean/std/min/max`) pada **312 grup** (warm-up dikecualikan), serta seluruh baris `raw_synthetic` (`1.473` baris pada `v4`, `1.413` pada `v4_strict` karena tanpa `--force-wrap-demo`). Verifikasi mandiri pada `v4` & `v4_strict` → **`RESULT: ALL PASS`** (exit 0); **5/5 uji perusakan disengaja di `/tmp` tertangkap dengan `rc = 1`** (rincian di §3.4). |
| **m5** | MINOR | **TERTUTUP** | `v4.py:664–670, 720–724`; `v4.md:757, 789`; `v4_strict.md:694, 711, 726` | Warm-up (`--warmup 3`) ditambahkan untuk enkripsi kueri, jalur kebijakan, dan enkripsi basis data (tercatat di `_raw_timing.csv.gz` dengan `warmup=1`, dikecualikan dari ringkasan). Bagian §9b dan §10 secara eksplisit mengungkapkan kondisi mesin (`powersave`, swap bebas `0,00/8,0 GiB` terisi proses lain, `MemAvailable ~11,6–12,0 GiB`, `loadavg`, `majflt = 0` di `v4` / `11` di `v4_strict`, `CPU/wall = 2064,3/2065,9 s` & `2049,5/2051,3 s`) serta menyatakan perlunya re-ukur pada mesin idle ber-governor tetap untuk tabel akhir C1. |
| **m6** | MINOR | **DICATAT** *(di luar lingkup WP4)* | `v4.md:790`; `v4_strict.md:727` | Sesuai brief PATCH26, skrip WP2 lama (`scripts/sandbox/fhe_genomic_sandbox.py`, `experiments/scripts/jaccard_edge_and_range_check.py`) tidak diubah dalam PATCH26, dan keterbatasan ini dicatat eksplisit di §10 kedua laporan. Tetap perlu disinkronkan sebelum rilis publik kode C1. |
| **m7** | MINOR | **TERTUTUP** | `v4.py:468, 687, 703, 915, 981, 995` | Cek penuh **8.192 slot** vektor $\gamma$ (`dec(cc, sk, g, t, RING_N) == [e] * RING_N`) kini ditegakkan pada setiap kueri dan setiap uji jahat (`gamma_all_slots_exact = True` pada 100% kueri & uji jahat). Penamaan folder (`..._REAL_bg_SYNTHETIC_spikein_...`) vs berkas (`..._SYNTHETIC_spikein_REAL_bg_...`) tetap konsisten dengan direktori v3 (tidak dipecah). |

---

## 3. Verifikasi Khusus yang Diminta REV26b

### 3.1 Perbandingan Angka Enkripsi & Cek Biner v4 vs Pengukuran Independen REV26

| Operasi | REV26 Independen (OpenFHE) | `v4` (median lintas 12 konfig) | `v4_strict` (median lintas 12 konfig) | p95 `v4` | Overhead Python terpisah (`v4`) | Penilaian |
|---|---|---|---|---|---|---|
| Enkripsi kueri (`query_encrypt_ms`) | `4,538 ms` | **`4,552–4,590 ms`** | `4,539–4,591 ms` | `4,611–4,761 ms` | `0,146–0,150 ms` | **Cocok** (+0,3% s.d. +1,1%; pecahan `encode 1,410–1,432` + `Encrypt 3,132–3,166 ms`) |
| Enkripsi vektor DB (`db_encrypt_vector_ms`) | `~4,54 ms` | **`4,523–4,555 ms`** | `4,534–4,557 ms` | `4,604–4,726 ms` | `0,138–0,141 ms` | **Cocok** |
| Enkripsi norm DB (`db_encrypt_norm_broadcast_ms`) | `~4,54 ms` | **`4,526–4,549 ms`** | `4,531–4,566 ms` | `4,624–4,772 ms` | `0,360–0,364 ms` | **Cocok** |
| 1× cek biner (`policy_binary_check_one_ms`) | `25,838 ms` | **`25,548–25,716 ms`** | `25,456–25,689 ms` | `25,905–26,688 ms` | `0,192–0,264 ms` | **Cocok** (-0,5% s.d. -1,1%; total $k=3$: `76,516–77,436 ms`) |
| Evaluasi server/pasangan (`server_eval_per_pair_ms`) | `~22,5–24,0 ms` | **`22,566–23,931 ms`** | `22,504–23,861 ms` | `23,093–24,537 ms` | — | **Konsisten** dengan v3 |
| Dekripsi $Z$ uji (`decrypt_Z_test_only_ms`) | — | **`0,583–0,617 ms`** | `0,581–0,618 ms` | `0,618–0,662 ms` | — | **Konsisten** |

Penurunan dari artefak v3 (`~10,5 ms` enkripsi, `~46,8 ms` satu cek biner) ke v4 (`~4,55 ms` dan `~25,6 ms`) sepenuhnya menghilangkan artefak overhead Python yang ditemukan di M3.

### 3.2 Penguncian 33 $\tau$ Guard 2 & Uji Terenkripsi `|q| = 0` dan `|q| = 501`

- **Guard 2 (`guard2_table`):** 69 baris total pada `v4` dan `v4_strict`:
  - `pass (locked for this t)`: **26** baris untuk `t = 1032193` + **7** baris untuk `t = 65537` = **33 baris tepat**, seluruhnya `ok = True`, sama persis dengan gabungan $\tau$ yang dievaluasi pada kedua $t$.
  - `REJECT (negative control)`: **5** baris untuk `t = 1032193` + **6** baris untuk `t = 65537` = **11 baris**, seluruhnya `ok = False` (termasuk `33/98` pada `t = 65537` dan `517/1550` pada `t = 1032193`, plus `(2,4)`, `(3,2)`, `(0,1)`).
  - `informational`: **25** baris cross-$t$ (3 untuk `1032193`, 22 untuk `65537`).
- **Uji terenkripsi `|q| = 0` (`binary_empty_q_norm_0`) & `|q| = 501` (`binary_overweight_q_norm_501`):** Total **72 baris** (36 + 36) di `v4` dan **72 baris** di `v4_strict`. 72/72 lolos uji biner ($\gamma = [0, 0, 0]$ di seluruh 8.192 slot, `gamma_all_slots_exact = True`), menghasilkan `q_norm_decrypted` persis `0` atau `501`, dan ditolak tepat dengan `reasons = ["norm_out_of_range"]`.

### 3.3 Evaluasi Run Mode Ketat Terpisah (`v4_strict`, Q47)

Run `v4_strict` (`--strict-policy --w-min auto`, menegakkan $w_{\min}(\tau) = \lfloor b/a \rfloor + 1$ sehingga $a \cdot w_{\min} > b$) disimpan di berkas terpisah (`..._v4_strict_2026-12-06.*`, seluruh 22/22 `overall_checks = True`, `exit_code = 0`). Hasilnya terverifikasi eksak terhadap komputasi ulang independen:

- **Eksakness BFV tetap 100%:** `0` ketidaksesuaian pada seluruh `292.440` pasangan (55 grup).
- **Trade-off penolakan Q47 (masuk akal dan informatif untuk diskusi C1):**
  - Total penolakan lintas 55 grup: **`213.314 / 292.440` pasangan (72,94%)**, mencakup `3.294` pasangan positif ground-truth (`refused_positive_pairs`).
  - Agregat confusion matrix: mentah BFV `TP = 2.832, FP = 16.972, FN = 2.118` → dirilis (`released_refusal_as_no_match`) **`TP = 244, FP = 769, FN = 4.706`** (tepat `244 + 4.706 = 4.950 = 2.832 + 2.118`).
  - Rincian pola penolakan dari 55 grup:
    - **32 grup menolak 10/10 kueri:** termasuk seluruh $\tau$ kalibrasi Youden seed-0 pada `t = 1032193`, karena $w_{\min} = \lfloor b/a \rfloor + 1$ melampaui bobot seluruh kueri uji (mis. JPT `L=4096` `1/124` menuntut `w_min = 125` vs `|q| ∈ [50, 82]`; JPT `L=8192` `1/219` menuntut `w_min = 220` vs `|q| ∈ [111, 160]`).
    - **9 grup menolak sebagian kueri:** mis. JPT `L=8192` `t=1032193` Youden median `1/143` (`w_min=144`) menolak `5/10` kueri (`255/510` pasangan, `TP 74 → 38`, `FP 203 → 106`); JPT `L=4096` `t=65537` `1/64` (`w_min=65`) menolak `2/10` kueri (`102/510` pasangan, `TP 40 → 34`, `FP 59 → 48`); EAS `L=8192` `t=1032193` `2/81` (`w_min=41`, `|q| ∈ [17, 60]`) menolak `8/10` kueri (`TP 36 → 6`); ALL `L=4096` `1/16` (`w_min=17`, `|q| ∈ [5, 27]`) menolak `7/10` kueri (`TP 30 → 3`).
    - **14 grup menolak 0/10 kueri:** seluruh 12 grup batas tinggi (`516/1547` [`w_min=3`] dan `32/97` [`w_min=4`]), ditambah JPT `L=8192` `t=65537` pada `1/56` (`w_min=57`, `|q| ∈ [111, 160]`, `TP 16 → 16`) dan `1/66` (`w_min=67`, `TP 32 → 32`).
  - Hal ini mengonfirmasi secara kuantitatif bahwa penegakan ketat $a \cdot w_{\min} > b$ untuk mencegah *peeling* pada kueri jarang memutus sebagian besar utilitas pada $\tau$ kecil, sedangkan pada $\tau$ lebih tinggi (seperti `JPT L=8192 t=65537`) utilitas tetap terjaga — sangat relevan sebagai bahan diskusi desain C1/J1.

### 3.4 Uji Perusakan Disengaja (*Tamper Test*) pada Verifier v2

Selain menjalankan `wp4_raw_data_verify_v2.py` pada berkas asli `v4` dan `v4_strict` (keduanya **`RESULT: ALL PASS`**, `exit 0`), dilakukan **5 uji perusakan disengaja** pada salinan terisolasi di `/tmp/rev26b_tamper` (kemudian dihapus tuntas):

| Kasus Uji | Perusakan yang Disuntikkan | SHA-256 Diperbarui? | Exit Code | Kegagalan yang Ditangkap Verifier v2 |
|---|---|---|---|---|
| **T1** | Ubah 1 nilai `Z_decrypted` (+1) di `raw_pairs` | Tidak (usang) | **`1`** | `FAIL sha256 raw_pairs matches JSON` **dan** `FAIL raw_pairs Z_decrypted_vs_plain: 0 mismatches (1)` |
| **T2** | Palsukan `inter_plain` (+1) beserta `union_plain`, `ip_decrypted`, `Z_plain`, `Z_decrypted`, dan seluruh bit agar konsisten internal, tetapi menyimpang dari matriks `.npy` | **Ya** | **`1`** | `FAIL raw_pairs inter, |q|, |x_i| equal the input .npy matrices (every row) (292440 rows)` |
| **T3** | Tambah `+500 ms` pada 1 baris `server_eval_per_pair_ms` (`warmup=0`, `n=510`) sehingga `median` & `p95` **tidak berubah**, hanya `mean/std/max` bergeser | **Ya** | **`1`** | `FAIL raw_timing n / median / p95 / mean / std / min / max equal JSON summary (warm-up excluded) (312 groups)` |
| **T4** | Balikkan `policy_accepted = 1` dan kosongkan `policy_reasons` pada 1 baris `binary_empty_q_norm_0` di `raw_synthetic` | **Ya** | **`1`** | `FAIL raw_synthetic policy_reasons_recomputed: 0 mismatches (1)` **dan** `FAIL raw_synthetic malicious_expected_reason: 0 mismatches (1)` |
| **T5** | Geser 1 nilai `noise_headroom_bits` (+7) di `raw_synthetic` | **Ya** | **`1`** | `FAIL raw_synthetic rows per tier x L x t x test and headroom bits equal JSON (12 configs)` |

Verifier v2 terbukti **tidak sekadar formalitas**: bahkan manipulasi konsisten internal yang turut memperbarui SHA-256 pada `raw_pairs` (T2), `raw_timing` (T3), dan `raw_synthetic` (T4–T5) tetap tertangkap.

### 3.5 Kebersihan Arsip v3 & Log Proses / PNG 07–12

- **Arsip v3:** Skrip lama (`wp4_bfv_singlekey_openfhe.py`, `wp4_raw_data_verify.py`) serta seluruh berkas hasil v1 & v3 beserta log proses 01–06 sudah dipindahkan rapi ke `_archive/experiments/...`. Direktori aktif hanya berisi `v4` dan `v4_strict` + `process_log/07..12`.
- **Inspeksi visual PNG `07–12`:** Seluruh 6 gambar di `experiments/figures/process_log_2026-12-06/` dibuka dan diperiksa langsung; tidak ada lagi teks bertumpuk pada `07` (perbaikan `\n` di `terminal_capture_v2.py`), dan `08` menampilkan `pipefail` + `rc` eksplisit untuk keenam uji fail-fast v4.

---

## 4. Temuan Baru (Non-Pemblokir)

Tidak ditemukan temuan KRITIS maupun MAYOR baru. Ditemukan **3 catatan MINOR non-pemblokir** yang tidak memengaruhi angka `v4` ataupun `v4_strict` dan tidak perlu eksekusi ulang:

| ID | Tingkat | Lokasi | Uraian & Dampak | Saran Tindak Lanjut |
|---|---|---|---|---|
| **N1** | MINOR | [`wp4_bfv_singlekey_openfhe_v4.py:952, 984`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py#L952-L984) | Pada `malicious_tests()`, kontrol sah `valid_control_with_signature_columns` memakai bobot tetap `60 + 4 = 64`. Ketika skrip dipanggil dengan `--w-min` numerik tetap $> 64$ (diverifikasi langsung dengan `--w-min 70`), kontrol sah ini ikut ditolak oleh `norm_out_of_range`, sehingga cek `malicious_queries_refused_for_the_expected_reason_with_exact_gamma` menjadi `False` (`exit code 1`). **Tidak berdampak pada `v4` (`w_min = 1`) maupun `v4_strict` (`--w-min auto` memakai `args.w_min = 1` pada uji jahat independen-$\tau$).** | Bila skrip dipakai ulang nanti dengan `--w-min` tetap $> 64$, ubah `base[:max(60, args.w_min)] = 1` (dengan batas $\le w_{\max} - M$). |
| **N2** | MINOR | [`wp4_bfv_singlekey_openfhe_v4.py:1130–1139`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py#L1130-L1139) | Ringkasan `_exactness.csv` tidak menyertakan kolom hasil mode ketat (`released_TP/FP/FN/TN`, `refused_pairs`, `refused_positive_pairs`), sehingga berkas `..._v4_2026-12-06_exactness.csv` dan `..._v4_strict_2026-12-06_exactness.csv` identik byte-per-byte (`5.780 B`). Angka dirilis mode ketat sudah lengkap dan benar di `v4_strict.json`, `v4_strict.md` (§2), serta `v4_strict_raw_pairs.csv.gz` (dan terverifikasi oleh `wp4_raw_data_verify_v2.py`). | Saat menyusun tabel/plot WP5 untuk mode ketat, ambil kolom `released_refusal_as_no_match` dan `refused_pairs` dari `v4_strict.json` / `v4_strict.md` §2 (bukan dari `_exactness.csv`). |
| **N3** | MINOR (kosmetik/catatan) | [`v4.py:26, 374, 445`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py#L374); [`wp4_raw_data_verify_v2.py:5`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4_raw_data_verify_v2.py#L5); [`v4_strict.md:711, 726`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_strict_2026-12-06.md#L711-L726) | **(a)** Docstring `v4.py:374, 445` menulis interval setengah-terbuka `(-(t-1)/2, (t-1)/2]`, padahal untuk $t$ ganjil rentang aktualnya adalah interval tertutup `[-(t-1)/2, +(t-1)/2]` (implementasi kode sudah eksak). **(b)** Komentar `v4.py:26` dan `wp4_raw_data_verify_v2.py:5` masih menyebut lokasi v3/v1 di `experiments/scripts/` (kini di `_archive/experiments/scripts/`). **(c)** Run `v4_strict` mencatat `ru_majflt = 11` (vs `0` di `v4`), sudah dilaporkan jujur di §9b & §10, berdampak dapat diabaikan (`CPU/wall = 2049,5 / 2051,3 s = 99,91%`, median waktu cocok dengan `v4` dalam `< 0,5%`). **(d)** Di `v4_strict.md` §8 (`online_per_query_from_medians`), saat menulis prosa C1 perlu ditegaskan bahwa pada sistem nyata kueri yang ditolak berhenti setelah cek kebijakan (~`100 ms`) tanpa membayar $N \times \text{server\_eval\_per\_pair}$. | Tidak perlu ubah skrip sekarang; jadikan catatan penulisan WP5 dan pembersihan kosmetik bila skrip pernah direvisi lagi. |

---

## 5. Daftar Perintah Verifikasi Independen yang Dijalankan

| No | Verifikasi | Hasil |
|---|---|---|
| 1 | Inspeksi `git status`, struktur `_archive/`, SHA-256 skrip & artefak `v4` / `v4_strict` | Bersih; v1 & v3 terarsip rapi; hash cocok penuh dengan header `.md` & `.json` |
| 2 | `wp4_raw_data_verify_v2.py` pada `v4.json` dan `v4_strict.json` | **`RESULT: ALL PASS`** pada keduanya (`exit 0`; `292.440` baris `raw_pairs`, `312` grup waktu, `1.473`/`1.413` baris `raw_synthetic`, 42 hash masukan identik) |
| 3 | Audit Python independen terhadap `v4.json`, `v4_strict.json`, `v4.md`, `v4_strict.md`, `_exactness.csv` | 0 residu label M1; 33 locked $\tau$ (26+7) & 11 negatif (5+6); angka enkripsi & cek biner cocok REV26; 72/72 uji `|q|=0`/`501` valid; 55 grup `v4_strict` konsisten penuh |
| 4 | Uji CLI langsung: (A) `--strict-policy --w-min 1` (cek tidak crash `IndexError`), (B) `--w-min 70` pada JPT `L=4096` `t=1032193` (cek penegakan `w_min` pasca-dekripsi); direktori `/tmp` dihapus | (A) Tidak crash, `at_least_one_config_evaluated: False`, `exit 1`; (B) 7/10 diterima, 3/10 ditolak `norm_out_of_range`, `test_queries_pass_policy_exactly: True` (sekaligus menemukan N1) |
| 5 | 5 uji perusakan disengaja (*tamper test* T1–T5) terhadap `wp4_raw_data_verify_v2.py` pada salinan di `/tmp/rev26b_tamper`, lalu penghapusan `/tmp/rev26b_tamper` | **5/5 tertangkap (`rc = 1`)** dengan pesan kegagalan spesifik; `/tmp/rev26b_tamper` terhapus bersih |
| 6 | Inspeksi visual seluruh 6 PNG `07..12` di `experiments/figures/process_log_2026-12-06/` | 6/6 tajam, lengkap, bebas overprint; `08` menampilkan `pipefail` + `rc` eksplisit |

---

## 6. Catatan Ringkas Sebelum WP5 (Draf C1)

1. Angka benchmark C1 bagian BFV dari `v4` (`4,55 ms` enkripsi, `25,6 ms` per cek biner / `~77 ms` untuk $k=3$, `22,6–23,9 ms` evaluasi server per pasangan, `0` mismatch di seluruh `292.440` pasangan) serta hasil trade-off mode ketat dari `v4_strict` **sah digunakan**.
2. Dua butir lintas-paket yang tetap perlu dijadwalkan sebelum rilis akhir C1 (bukan pemblokir WP4): **(i)** sinkronisasi formula Guard 2 di skrip WP2 lama (`m6`), dan **(ii)** pengukuran ulang ringkas pada mesin idle ber-governor tetap bila ingin mempublikasikan tabel latensi final bebas kondisi `powersave`/swap desktop bersama (sesuai §10 laporan).
