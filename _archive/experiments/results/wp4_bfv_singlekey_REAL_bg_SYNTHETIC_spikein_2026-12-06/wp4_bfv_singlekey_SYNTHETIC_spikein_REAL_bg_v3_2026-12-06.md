# WP4 — single-key BFV (C1) in OpenFHE — SYNTHETIC_spikein_REAL_bg (v3, 2026-12-06)

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC edge / boundary / malicious test vectors. Controlled benchmark, not clinical data. Z_i is decrypted only as a TEST of exactness; in C1 the key holder releases only the bit, in J1 Z_i is never decrypted.

Script `experiments/scripts/wp4_bfv_singlekey_openfhe.py` (sha256 `8693cf1139576fbf54af71eda3607f8e543cdfc8814c889531abe54e74c4087b`). Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, openfhe-python 1.6.1.0, numpy 2.5.5. Wall time 2066.3 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT", "EAS", "ALL"], "L": [4096, 8192], "plain_modulus": [1032193, 65537], "w_max": 500, "w_min": 1, "strict_policy": false, "k_checks": 3, "extra_taus": [], "force_wrap_demo": true, "keygen_reps": 5, "warmup": 3, "stress_reps": 20, "malicious_reps": 3, "check_ip": true, "seed": 20261206, "version": "v3", "out_dir": null}`.

Inputs: SHA-256 of 42 input files identical to the manifests before and after the run: **True**. REAL background columns identical to WP1b (cells differing): JPT_L4096 0, JPT_L8192 0, EAS_L4096 0, EAS_L8192 0, ALL_L4096 0, ALL_L8192 0.

## 1. OpenFHE parameters (actual)

| tier | L | t | n | log2 q | security | depth | both_rows | rot keys + row swap | relin key | rot+swap keys | pk |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 1 | False | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| JPT | 4096 | 65537 | 8192 | 120.0 | HEStd_128_classic | 1 | False | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| JPT | 8192 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 1 | True | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| JPT | 8192 | 65537 | 8192 | 120.0 | HEStd_128_classic | 1 | True | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| EAS | 4096 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 1 | False | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| EAS | 4096 | 65537 | 8192 | 120.0 | HEStd_128_classic | 1 | False | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| EAS | 8192 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 1 | True | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| EAS | 8192 | 65537 | 8192 | 120.0 | HEStd_128_classic | 1 | True | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| ALL | 4096 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 1 | False | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| ALL | 4096 | 65537 | 8192 | 120.0 | HEStd_128_classic | 1 | False | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| ALL | 8192 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 1 | True | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |
| ALL | 8192 | 65537 | 8192 | 120.0 | HEStd_128_classic | 1 | True | 12 + 1 (13 keys) | 513.1 KiB | 6.51 MiB | 256.8 KiB |

Row-swap key is generated for every L because the binary check sums all n slots; the Z path uses it only when L = 8192.

**Noise headroom (empirical; openfhe-python exposes no BFV noise budget):** number of successive ×2 plaintext multiplications that still decrypt every slot exactly.

| tier | L | t | ciphertext | headroom (bits) |
|---|---|---|---|---|
| JPT | 4096 | 1032193 | fresh_record_vector | 88 |
| JPT | 4096 | 1032193 | Z_primary_tau_1_124_REAL_pair | 14 |
| JPT | 4096 | 1032193 | gamma_binary_check_valid_query | 19 |
| JPT | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| JPT | 4096 | 65537 | fresh_record_vector | 92 |
| JPT | 4096 | 65537 | Z_primary_tau_1_64_REAL_pair | 19 |
| JPT | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| JPT | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 20 |
| JPT | 8192 | 1032193 | fresh_record_vector | 88 |
| JPT | 8192 | 1032193 | Z_primary_tau_1_219_REAL_pair | 11 |
| JPT | 8192 | 1032193 | gamma_binary_check_valid_query | 20 |
| JPT | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| JPT | 8192 | 65537 | fresh_record_vector | 92 |
| JPT | 8192 | 65537 | Z_primary_tau_1_56_REAL_pair | 18 |
| JPT | 8192 | 65537 | gamma_binary_check_valid_query | 23 |
| JPT | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| EAS | 4096 | 1032193 | fresh_record_vector | 88 |
| EAS | 4096 | 1032193 | Z_primary_tau_1_45_REAL_pair | 14 |
| EAS | 4096 | 1032193 | gamma_binary_check_valid_query | 20 |
| EAS | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 12 |
| EAS | 4096 | 65537 | fresh_record_vector | 92 |
| EAS | 4096 | 65537 | Z_primary_tau_1_45_REAL_pair | 19 |
| EAS | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| EAS | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| EAS | 8192 | 1032193 | fresh_record_vector | 88 |
| EAS | 8192 | 1032193 | Z_primary_tau_1_85_REAL_pair | 16 |
| EAS | 8192 | 1032193 | gamma_binary_check_valid_query | 20 |
| EAS | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| EAS | 8192 | 65537 | fresh_record_vector | 92 |
| EAS | 8192 | 65537 | Z_primary_tau_1_66_REAL_pair | 20 |
| EAS | 8192 | 65537 | gamma_binary_check_valid_query | 24 |
| EAS | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 20 |
| ALL | 4096 | 1032193 | fresh_record_vector | 88 |
| ALL | 4096 | 1032193 | Z_primary_tau_1_33_REAL_pair | 16 |
| ALL | 4096 | 1032193 | gamma_binary_check_valid_query | 22 |
| ALL | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| ALL | 4096 | 65537 | fresh_record_vector | 92 |
| ALL | 4096 | 65537 | Z_primary_tau_1_33_REAL_pair | 21 |
| ALL | 4096 | 65537 | gamma_binary_check_valid_query | 26 |
| ALL | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| ALL | 8192 | 1032193 | fresh_record_vector | 88 |
| ALL | 8192 | 1032193 | Z_primary_tau_1_59_REAL_pair | 15 |
| ALL | 8192 | 1032193 | gamma_binary_check_valid_query | 19 |
| ALL | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| ALL | 8192 | 65537 | fresh_record_vector | 92 |
| ALL | 8192 | 65537 | Z_primary_tau_1_59_REAL_pair | 19 |
| ALL | 8192 | 65537 | gamma_binary_check_valid_query | 23 |
| ALL | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 17 |

## 2. Exactness on all seed-0 test pairs (BFV bit vs plaintext I(Z ≥ 0) and vs Fraction J ≥ a/b)

| tier | L | t | τ = a/b | role | pairs | mismatch Z | mismatch bit (Z) | mismatch bit (Fraction) | Z range | BFV TP/FP/FN/TN | = plaintext |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1/124 | operational_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-171, 867] | 62/130/28/290 | True |
| JPT | 4096 | 1032193 | 1/125 | representative_Youden_median_over_seeds | 510 | 0 | 0 | 0 | [-171, 875] | 62/136/28/284 | True |
| JPT | 4096 | 1032193 | 1/110 | operational_F1_seed0_calibrated (extra); representative_F1_median_over_seeds (extra) | 510 | 0 | 0 | 0 | [-171, 755] | 60/109/30/311 | True |
| JPT | 4096 | 1032193 | 1/157 | stress_largest_b_selected (extra) | 510 | 0 | 0 | 0 | [-171, 1131] | 84/233/6/187 | True |
| JPT | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-88236, -44376] | 0/0/90/420 | True |
| JPT | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-171, 8139] | 84/236/6/184 | True |
| JPT | 4096 | 65537 | 1/64 | t65537_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-171, 387] | 40/59/50/361 | True |
| JPT | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-5472, -2752] | 0/0/90/420 | True |
| JPT | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-171, 403] | 40/64/50/356 | True |
| JPT | 8192 | 1032193 | 1/219 | operational_Youden_seed0_calibrated; operational_F1_seed0_calibrated (extra) | 510 | 0 | 0 | 0 | [-310, 3471] | 76/232/14/188 | True |
| JPT | 8192 | 1032193 | 1/143 | representative_Youden_median_over_seeds | 510 | 0 | 0 | 0 | [-310, 2179] | 74/203/16/217 | True |
| JPT | 8192 | 1032193 | 1/138 | representative_F1_median_over_seeds (extra) | 510 | 0 | 0 | 0 | [-310, 2094] | 64/186/26/234 | True |
| JPT | 8192 | 1032193 | 2/297 | stress_largest_b_selected (extra) | 510 | 0 | 0 | 0 | [-620, 4545] | 74/211/16/209 | True |
| JPT | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-167185, -97524] | 0/0/90/420 | True |
| JPT | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-310, 17309] | 90/334/0/86 | True |
| JPT | 8192 | 65537 | 1/56 | t65537_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-310, 700] | 16/44/74/376 | True |
| JPT | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-10367, -6048] | 0/0/90/420 | True |
| JPT | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-310, 870] | 32/62/58/358 | True |
| EAS | 4096 | 1032193 | 1/45 | operational_Youden_seed0_calibrated; representative_F1_median_over_seeds (extra) | 2530 | 0 | 0 | 0 | [-64, 183] | 80/180/10/2260 | True |
| EAS | 4096 | 1032193 | 1/47 | representative_Youden_median_over_seeds | 2530 | 0 | 0 | 0 | [-64, 193] | 82/188/8/2252 | True |
| EAS | 4096 | 1032193 | 1/40 | operational_F1_seed0_calibrated (extra) | 2530 | 0 | 0 | 0 | [-64, 158] | 72/158/18/2282 | True |
| EAS | 4096 | 1032193 | 1/60 | stress_largest_b_selected (extra) | 2530 | 0 | 0 | 0 | [-64, 258] | 86/205/4/2235 | True |
| EAS | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-33024, -7740] | 0/0/90/2440 | True |
| EAS | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-64, 5123] | 86/206/4/2234 | True |
| EAS | 4096 | 65537 | 1/45 | t65537_Youden_seed0_calibrated | 2530 | 0 | 0 | 0 | [-64, 183] | 80/180/10/2260 | True |
| EAS | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-2048, -480] | 0/0/90/2440 | True |
| EAS | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-64, 288] | 86/206/4/2234 | True |
| EAS | 8192 | 1032193 | 1/85 | operational_Youden_seed0_calibrated | 2530 | 0 | 0 | 0 | [-119, 678] | 80/317/10/2123 | True |
| EAS | 8192 | 1032193 | 1/87 | representative_Youden_median_over_seeds | 2530 | 0 | 0 | 0 | [-119, 696] | 80/325/10/2115 | True |
| EAS | 8192 | 1032193 | 2/81 | operational_F1_seed0_calibrated (extra) | 2530 | 0 | 0 | 0 | [-238, 555] | 36/63/54/2377 | True |
| EAS | 8192 | 1032193 | 1/64 | representative_F1_median_over_seeds (extra) | 2530 | 0 | 0 | 0 | [-119, 489] | 66/226/24/2214 | True |
| EAS | 8192 | 1032193 | 1/110 | stress_largest_b_selected (extra) | 2530 | 0 | 0 | 0 | [-119, 903] | 84/371/6/2069 | True |
| EAS | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-61404, -13932] | 0/0/90/2440 | True |
| EAS | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-119, 9210] | 86/374/4/2066 | True |
| EAS | 8192 | 65537 | 1/66 | t65537_Youden_seed0_calibrated; guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-119, 507] | 68/247/22/2193 | True |
| EAS | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-3808, -864] | 0/0/90/2440 | True |
| ALL | 4096 | 1032193 | 1/33 | operational_Youden_seed0_calibrated | 12450 | 0 | 0 | 0 | [-59, 273] | 66/654/24/11706 | True |
| ALL | 4096 | 1032193 | 1/32 | representative_Youden_median_over_seeds | 12450 | 0 | 0 | 0 | [-59, 264] | 64/628/26/11732 | True |
| ALL | 4096 | 1032193 | 1/29 | operational_F1_seed0_calibrated (extra) | 12450 | 0 | 0 | 0 | [-59, 237] | 58/555/32/11805 | True |
| ALL | 4096 | 1032193 | 1/16 | representative_F1_median_over_seeds (extra) | 12450 | 0 | 0 | 0 | [-59, 120] | 30/282/60/12078 | True |
| ALL | 4096 | 1032193 | 1/45 | stress_largest_b_selected (extra) | 12450 | 0 | 0 | 0 | [-59, 381] | 74/886/16/11474 | True |
| ALL | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-30444, 1539] | 0/1/90/12359 | True |
| ALL | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-59, 9273] | 74/916/16/11444 | True |
| ALL | 4096 | 65537 | 1/33 | t65537_Youden_seed0_calibrated | 12450 | 0 | 0 | 0 | [-59, 273] | 66/654/24/11706 | True |
| ALL | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-1888, 105] | 0/1/90/12359 | True |
| ALL | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-59, 570] | 74/916/16/11444 | True |
| ALL | 8192 | 1032193 | 1/59 | operational_Youden_seed0_calibrated; representative_Youden_median_over_seeds | 12580 | 0 | 0 | 0 | [-90, 1190] | 70/942/20/11548 | True |
| ALL | 8192 | 1032193 | 1/17 | operational_F1_seed0_calibrated (extra) | 12580 | 0 | 0 | 0 | [-90, 308] | 16/116/74/12374 | True |
| ALL | 8192 | 1032193 | 2/45 | representative_F1_median_over_seeds (extra) | 12580 | 0 | 0 | 0 | [-180, 847] | 24/307/66/12183 | True |
| ALL | 8192 | 1032193 | 1/80 | stress_largest_b_selected (extra) | 12580 | 0 | 0 | 0 | [-90, 1631] | 72/1294/18/11196 | True |
| ALL | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-46441, 7203] | 0/1/90/12489 | True |
| ALL | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-90, 21644] | 74/1340/16/11150 | True |
| ALL | 8192 | 65537 | 1/59 | t65537_Youden_seed0_calibrated | 12580 | 0 | 0 | 0 | [-90, 1190] | 70/942/20/11548 | True |
| ALL | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-2880, 469] | 0/1/90/12489 | True |
| ALL | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-90, 1337] | 70/1051/20/11439 | True |

Total pair × τ evaluations: 292440; total Z + bit mismatches: 0. ⟨q,x_i⟩ decrypted and checked on every pair: True (mismatches: JPT_L4096/t=1032193: 0, JPT_L4096/t=65537: 0, JPT_L8192/t=1032193: 0, JPT_L8192/t=65537: 0, EAS_L4096/t=1032193: 0, EAS_L4096/t=65537: 0, EAS_L8192/t=1032193: 0, EAS_L8192/t=65537: 0, ALL_L4096/t=1032193: 0, ALL_L4096/t=65537: 0, ALL_L8192/t=1032193: 0, ALL_L8192/t=65537: 0).

Cross-check with WP4a (`experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`, seed-0 test TP/FP/FN/TN for the same t and a/b):

- JPT_L4096, t=1032193: F1 1/110: WP4a (60, 109, 30, 311) vs BFV (60, 109, 30, 311) → match; Youden 1/124: WP4a (62, 130, 28, 290) vs BFV (62, 130, 28, 290) → match
- JPT_L4096, t=65537: F1 1/64: WP4a (40, 59, 50, 361) vs BFV (40, 59, 50, 361) → match; Youden 1/64: WP4a (40, 59, 50, 361) vs BFV (40, 59, 50, 361) → match
- JPT_L8192, t=1032193: F1 1/219: WP4a (76, 232, 14, 188) vs BFV (76, 232, 14, 188) → match; Youden 1/219: WP4a (76, 232, 14, 188) vs BFV (76, 232, 14, 188) → match
- JPT_L8192, t=65537: Youden 1/56: WP4a (16, 44, 74, 376) vs BFV (16, 44, 74, 376) → match
- EAS_L4096, t=1032193: F1 1/40: WP4a (72, 158, 18, 2282) vs BFV (72, 158, 18, 2282) → match; Youden 1/45: WP4a (80, 180, 10, 2260) vs BFV (80, 180, 10, 2260) → match
- EAS_L4096, t=65537: Youden 1/45: WP4a (80, 180, 10, 2260) vs BFV (80, 180, 10, 2260) → match
- EAS_L8192, t=1032193: F1 2/81: WP4a (36, 63, 54, 2377) vs BFV (36, 63, 54, 2377) → match; Youden 1/85: WP4a (80, 317, 10, 2123) vs BFV (80, 317, 10, 2123) → match
- EAS_L8192, t=65537: Youden 1/66: WP4a (68, 247, 22, 2193) vs BFV (68, 247, 22, 2193) → match
- ALL_L4096, t=1032193: F1 1/29: WP4a (58, 555, 32, 11805) vs BFV (58, 555, 32, 11805) → match; Youden 1/33: WP4a (66, 654, 24, 11706) vs BFV (66, 654, 24, 11706) → match
- ALL_L4096, t=65537: Youden 1/33: WP4a (66, 654, 24, 11706) vs BFV (66, 654, 24, 11706) → match
- ALL_L8192, t=1032193: F1 1/17: WP4a (16, 116, 74, 12374) vs BFV (16, 116, 74, 12374) → match; Youden 1/59: WP4a (70, 942, 20, 11548) vs BFV (70, 942, 20, 11548) → match
- ALL_L8192, t=65537: Youden 1/59: WP4a (70, 942, 20, 11548) vs BFV (70, 942, 20, 11548) → match

## 3. Guard 2 (validated for every (L, t, τ) before any encryption)

| t | τ | expected | Guard 2 verdict | reason |
|---|---|---|---|---|
| 1032193 | 1/124 | pass (locked for this t) | accept | a/b=1/124, w=500: max(1000, 61500) <= (t-1)/2=516096 |
| 1032193 | 1/125 | pass (locked for this t) | accept | a/b=1/125, w=500: max(1000, 62000) <= (t-1)/2=516096 |
| 1032193 | 1/64 | informational | accept | a/b=1/64, w=500: max(1000, 31500) <= (t-1)/2=516096 |
| 1032193 | 1/110 | pass (locked for this t) | accept | a/b=1/110, w=500: max(1000, 54500) <= (t-1)/2=516096 |
| 1032193 | 1/157 | pass (locked for this t) | accept | a/b=1/157, w=500: max(1000, 78000) <= (t-1)/2=516096 |
| 1032193 | 1/219 | pass (locked for this t) | accept | a/b=1/219, w=500: max(1000, 109000) <= (t-1)/2=516096 |
| 1032193 | 1/143 | pass (locked for this t) | accept | a/b=1/143, w=500: max(1000, 71000) <= (t-1)/2=516096 |
| 1032193 | 1/56 | informational | accept | a/b=1/56, w=500: max(1000, 27500) <= (t-1)/2=516096 |
| 1032193 | 1/138 | pass (locked for this t) | accept | a/b=1/138, w=500: max(1000, 68500) <= (t-1)/2=516096 |
| 1032193 | 2/297 | pass (locked for this t) | accept | a/b=2/297, w=500: max(2000, 147500) <= (t-1)/2=516096 |
| 1032193 | 1/45 | pass (locked for this t) | accept | a/b=1/45, w=500: max(1000, 22000) <= (t-1)/2=516096 |
| 1032193 | 1/47 | pass (locked for this t) | accept | a/b=1/47, w=500: max(1000, 23000) <= (t-1)/2=516096 |
| 1032193 | 1/40 | pass (locked for this t) | accept | a/b=1/40, w=500: max(1000, 19500) <= (t-1)/2=516096 |
| 1032193 | 1/60 | pass (locked for this t) | accept | a/b=1/60, w=500: max(1000, 29500) <= (t-1)/2=516096 |
| 1032193 | 1/85 | pass (locked for this t) | accept | a/b=1/85, w=500: max(1000, 42000) <= (t-1)/2=516096 |
| 1032193 | 1/87 | pass (locked for this t) | accept | a/b=1/87, w=500: max(1000, 43000) <= (t-1)/2=516096 |
| 1032193 | 1/66 | informational | accept | a/b=1/66, w=500: max(1000, 32500) <= (t-1)/2=516096 |
| 1032193 | 2/81 | pass (locked for this t) | accept | a/b=2/81, w=500: max(2000, 39500) <= (t-1)/2=516096 |
| 1032193 | 1/33 | pass (locked for this t) | accept | a/b=1/33, w=500: max(1000, 16000) <= (t-1)/2=516096 |
| 1032193 | 1/32 | pass (locked for this t) | accept | a/b=1/32, w=500: max(1000, 15500) <= (t-1)/2=516096 |
| 1032193 | 1/29 | pass (locked for this t) | accept | a/b=1/29, w=500: max(1000, 14000) <= (t-1)/2=516096 |
| 1032193 | 1/16 | pass (locked for this t) | accept | a/b=1/16, w=500: max(1000, 7500) <= (t-1)/2=516096 |
| 1032193 | 1/59 | pass (locked for this t) | accept | a/b=1/59, w=500: max(1000, 29000) <= (t-1)/2=516096 |
| 1032193 | 1/17 | pass (locked for this t) | accept | a/b=1/17, w=500: max(1000, 8000) <= (t-1)/2=516096 |
| 1032193 | 2/45 | pass (locked for this t) | accept | a/b=2/45, w=500: max(2000, 21500) <= (t-1)/2=516096 |
| 1032193 | 1/80 | pass (locked for this t) | accept | a/b=1/80, w=500: max(1000, 39500) <= (t-1)/2=516096 |
| 1032193 | 516/1547 | pass (locked for this t) | accept | a/b=516/1547, w=500: max(516000, 515500) <= (t-1)/2=516096 |
| 1032193 | 1/1033 | pass (locked for this t) | accept | a/b=1/1033, w=500: max(1000, 516000) <= (t-1)/2=516096 |
| 1032193 | 32/97 | informational | accept | a/b=32/97, w=500: max(32000, 32500) <= (t-1)/2=516096 |
| 1032193 | 517/1549 | REJECT (negative control) | REJECT | a/b=517/1549, w=500: max(517000, 516000) > (t-1)/2=516096 (t=1032193), a-side (2aw) |
| 1032193 | 1/1034 | REJECT (negative control) | REJECT | a/b=1/1034, w=500: max(1000, 516500) > (t-1)/2=516096 (t=1032193), (b-a)w side |
| 1032193 | 2/4 | REJECT (negative control) | REJECT | a/b=2/4: not reduced (gcd=2) |
| 1032193 | 3/2 | REJECT (negative control) | REJECT | a/b=3/2: tau must lie in (0,1] |
| 1032193 | 0/1 | REJECT (negative control) | REJECT | a/b=0/1: a and b must be positive integers |
| 65537 | 1/124 | informational | REJECT | a/b=1/124, w=500: max(1000, 61500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/125 | informational | REJECT | a/b=1/125, w=500: max(1000, 62000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/64 | pass (locked for this t) | accept | a/b=1/64, w=500: max(1000, 31500) <= (t-1)/2=32768 |
| 65537 | 1/110 | informational | REJECT | a/b=1/110, w=500: max(1000, 54500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/157 | informational | REJECT | a/b=1/157, w=500: max(1000, 78000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/219 | informational | REJECT | a/b=1/219, w=500: max(1000, 109000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/143 | informational | REJECT | a/b=1/143, w=500: max(1000, 71000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/56 | pass (locked for this t) | accept | a/b=1/56, w=500: max(1000, 27500) <= (t-1)/2=32768 |
| 65537 | 1/138 | informational | REJECT | a/b=1/138, w=500: max(1000, 68500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 2/297 | informational | REJECT | a/b=2/297, w=500: max(2000, 147500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/45 | informational | accept | a/b=1/45, w=500: max(1000, 22000) <= (t-1)/2=32768 |
| 65537 | 1/47 | informational | accept | a/b=1/47, w=500: max(1000, 23000) <= (t-1)/2=32768 |
| 65537 | 1/40 | informational | accept | a/b=1/40, w=500: max(1000, 19500) <= (t-1)/2=32768 |
| 65537 | 1/60 | informational | accept | a/b=1/60, w=500: max(1000, 29500) <= (t-1)/2=32768 |
| 65537 | 1/85 | informational | REJECT | a/b=1/85, w=500: max(1000, 42000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/87 | informational | REJECT | a/b=1/87, w=500: max(1000, 43000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/66 | pass (locked for this t) | accept | a/b=1/66, w=500: max(1000, 32500) <= (t-1)/2=32768 |
| 65537 | 2/81 | informational | REJECT | a/b=2/81, w=500: max(2000, 39500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/33 | informational | accept | a/b=1/33, w=500: max(1000, 16000) <= (t-1)/2=32768 |
| 65537 | 1/32 | informational | accept | a/b=1/32, w=500: max(1000, 15500) <= (t-1)/2=32768 |
| 65537 | 1/29 | informational | accept | a/b=1/29, w=500: max(1000, 14000) <= (t-1)/2=32768 |
| 65537 | 1/16 | informational | accept | a/b=1/16, w=500: max(1000, 7500) <= (t-1)/2=32768 |
| 65537 | 1/59 | informational | accept | a/b=1/59, w=500: max(1000, 29000) <= (t-1)/2=32768 |
| 65537 | 1/17 | informational | accept | a/b=1/17, w=500: max(1000, 8000) <= (t-1)/2=32768 |
| 65537 | 2/45 | informational | accept | a/b=2/45, w=500: max(2000, 21500) <= (t-1)/2=32768 |
| 65537 | 1/80 | informational | REJECT | a/b=1/80, w=500: max(1000, 39500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 516/1547 | informational | REJECT | a/b=516/1547, w=500: max(516000, 515500) > (t-1)/2=32768 (t=65537), both sides |
| 65537 | 1/1033 | informational | REJECT | a/b=1/1033, w=500: max(1000, 516000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 32/97 | pass (locked for this t) | accept | a/b=32/97, w=500: max(32000, 32500) <= (t-1)/2=32768 |
| 65537 | 33/100 | REJECT (negative control) | REJECT | a/b=33/100, w=500: max(33000, 33500) > (t-1)/2=32768 (t=65537), both sides |
| 65537 | 1/67 | REJECT (negative control) | REJECT | a/b=1/67, w=500: max(1000, 33000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 33/98 | REJECT (negative control) | REJECT | a/b=33/98, w=500: max(33000, 32500) > (t-1)/2=32768 (t=65537), a-side (2aw) |
| 65537 | 2/4 | REJECT (negative control) | REJECT | a/b=2/4: not reduced (gcd=2) |
| 65537 | 3/2 | REJECT (negative control) | REJECT | a/b=3/2: tau must lie in (0,1] |
| 65537 | 0/1 | REJECT (negative control) | REJECT | a/b=0/1: a and b must be positive integers |

## 4. SYNTHETIC edge vectors |q| = |x_i| = 500 and forced negative controls

| tier | L | t | τ | pair | reps | Z_ref | Z exact | bit exact | policy accepted |
|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 516/1547 | disjoint_500_500 | 20 | -516000 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 1032193 | 516/1547 | identical_500 | 20 | 515500 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 1032193 | 1/1033 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 1032193 | 1/1033 | identical_500 | 20 | 516000 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 65537 | 32/97 | disjoint_500_500 | 20 | -32000 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 65537 | 32/97 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 65537 | 1/66 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| JPT | 4096 | 65537 | 1/66 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 1032193 | 516/1547 | disjoint_500_500 | 20 | -516000 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 1032193 | 516/1547 | identical_500 | 20 | 515500 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 1032193 | 1/1033 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 1032193 | 1/1033 | identical_500 | 20 | 516000 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 65537 | 32/97 | disjoint_500_500 | 20 | -32000 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 65537 | 32/97 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 65537 | 1/66 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| JPT | 8192 | 65537 | 1/66 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 1032193 | 516/1547 | disjoint_500_500 | 20 | -516000 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 1032193 | 516/1547 | identical_500 | 20 | 515500 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 1032193 | 1/1033 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 1032193 | 1/1033 | identical_500 | 20 | 516000 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 65537 | 32/97 | disjoint_500_500 | 20 | -32000 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 65537 | 32/97 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 65537 | 1/66 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| EAS | 4096 | 65537 | 1/66 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 1032193 | 516/1547 | disjoint_500_500 | 20 | -516000 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 1032193 | 516/1547 | identical_500 | 20 | 515500 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 1032193 | 1/1033 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 1032193 | 1/1033 | identical_500 | 20 | 516000 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 65537 | 32/97 | disjoint_500_500 | 20 | -32000 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 65537 | 32/97 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 65537 | 1/66 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| EAS | 8192 | 65537 | 1/66 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 1032193 | 516/1547 | disjoint_500_500 | 20 | -516000 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 1032193 | 516/1547 | identical_500 | 20 | 515500 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 1032193 | 1/1033 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 1032193 | 1/1033 | identical_500 | 20 | 516000 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 65537 | 32/97 | disjoint_500_500 | 20 | -32000 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 65537 | 32/97 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 65537 | 1/66 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| ALL | 4096 | 65537 | 1/66 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 1032193 | 516/1547 | disjoint_500_500 | 20 | -516000 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 1032193 | 516/1547 | identical_500 | 20 | 515500 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 1032193 | 1/1033 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 1032193 | 1/1033 | identical_500 | 20 | 516000 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 65537 | 32/97 | disjoint_500_500 | 20 | -32000 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 65537 | 32/97 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 65537 | 1/66 | disjoint_500_500 | 20 | -1000 | 20/20 | 20/20 | 20/20 |
| ALL | 8192 | 65537 | 1/66 | identical_500 | 20 | 32500 | 20/20 | 20/20 | 20/20 |

Forced negative controls (Guard 2 bypassed ON PURPOSE with `--force-wrap-demo`; in normal operation they are refused before encryption):

| tier | L | t | τ | pair | Guard 2 would reject | Z_ref | |Z_ref| > (t−1)/2 | Z_dec | wrapped | bit ref → dec |
|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 517/1549 | disjoint_500_500 | True | -517000 | True | 515193 | True | 0 → 1 |
| JPT | 4096 | 1032193 | 517/1549 | identical_500 | True | 516000 | False | 516000 | False | 1 → 1 |
| JPT | 4096 | 1032193 | 1/1034 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| JPT | 4096 | 1032193 | 1/1034 | identical_500 | True | 516500 | True | -515693 | True | 1 → 0 |
| JPT | 4096 | 65537 | 33/100 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| JPT | 4096 | 65537 | 33/100 | identical_500 | True | 33500 | True | -32037 | True | 1 → 0 |
| JPT | 4096 | 65537 | 1/67 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| JPT | 4096 | 65537 | 1/67 | identical_500 | True | 33000 | True | -32537 | True | 1 → 0 |
| JPT | 4096 | 65537 | 33/98 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| JPT | 4096 | 65537 | 33/98 | identical_500 | True | 32500 | False | 32500 | False | 1 → 1 |
| JPT | 8192 | 1032193 | 517/1549 | disjoint_500_500 | True | -517000 | True | 515193 | True | 0 → 1 |
| JPT | 8192 | 1032193 | 517/1549 | identical_500 | True | 516000 | False | 516000 | False | 1 → 1 |
| JPT | 8192 | 1032193 | 1/1034 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| JPT | 8192 | 1032193 | 1/1034 | identical_500 | True | 516500 | True | -515693 | True | 1 → 0 |
| JPT | 8192 | 65537 | 33/100 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| JPT | 8192 | 65537 | 33/100 | identical_500 | True | 33500 | True | -32037 | True | 1 → 0 |
| JPT | 8192 | 65537 | 1/67 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| JPT | 8192 | 65537 | 1/67 | identical_500 | True | 33000 | True | -32537 | True | 1 → 0 |
| JPT | 8192 | 65537 | 33/98 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| JPT | 8192 | 65537 | 33/98 | identical_500 | True | 32500 | False | 32500 | False | 1 → 1 |
| EAS | 4096 | 1032193 | 517/1549 | disjoint_500_500 | True | -517000 | True | 515193 | True | 0 → 1 |
| EAS | 4096 | 1032193 | 517/1549 | identical_500 | True | 516000 | False | 516000 | False | 1 → 1 |
| EAS | 4096 | 1032193 | 1/1034 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| EAS | 4096 | 1032193 | 1/1034 | identical_500 | True | 516500 | True | -515693 | True | 1 → 0 |
| EAS | 4096 | 65537 | 33/100 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| EAS | 4096 | 65537 | 33/100 | identical_500 | True | 33500 | True | -32037 | True | 1 → 0 |
| EAS | 4096 | 65537 | 1/67 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| EAS | 4096 | 65537 | 1/67 | identical_500 | True | 33000 | True | -32537 | True | 1 → 0 |
| EAS | 4096 | 65537 | 33/98 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| EAS | 4096 | 65537 | 33/98 | identical_500 | True | 32500 | False | 32500 | False | 1 → 1 |
| EAS | 8192 | 1032193 | 517/1549 | disjoint_500_500 | True | -517000 | True | 515193 | True | 0 → 1 |
| EAS | 8192 | 1032193 | 517/1549 | identical_500 | True | 516000 | False | 516000 | False | 1 → 1 |
| EAS | 8192 | 1032193 | 1/1034 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| EAS | 8192 | 1032193 | 1/1034 | identical_500 | True | 516500 | True | -515693 | True | 1 → 0 |
| EAS | 8192 | 65537 | 33/100 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| EAS | 8192 | 65537 | 33/100 | identical_500 | True | 33500 | True | -32037 | True | 1 → 0 |
| EAS | 8192 | 65537 | 1/67 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| EAS | 8192 | 65537 | 1/67 | identical_500 | True | 33000 | True | -32537 | True | 1 → 0 |
| EAS | 8192 | 65537 | 33/98 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| EAS | 8192 | 65537 | 33/98 | identical_500 | True | 32500 | False | 32500 | False | 1 → 1 |
| ALL | 4096 | 1032193 | 517/1549 | disjoint_500_500 | True | -517000 | True | 515193 | True | 0 → 1 |
| ALL | 4096 | 1032193 | 517/1549 | identical_500 | True | 516000 | False | 516000 | False | 1 → 1 |
| ALL | 4096 | 1032193 | 1/1034 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| ALL | 4096 | 1032193 | 1/1034 | identical_500 | True | 516500 | True | -515693 | True | 1 → 0 |
| ALL | 4096 | 65537 | 33/100 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| ALL | 4096 | 65537 | 33/100 | identical_500 | True | 33500 | True | -32037 | True | 1 → 0 |
| ALL | 4096 | 65537 | 1/67 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| ALL | 4096 | 65537 | 1/67 | identical_500 | True | 33000 | True | -32537 | True | 1 → 0 |
| ALL | 4096 | 65537 | 33/98 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| ALL | 4096 | 65537 | 33/98 | identical_500 | True | 32500 | False | 32500 | False | 1 → 1 |
| ALL | 8192 | 1032193 | 517/1549 | disjoint_500_500 | True | -517000 | True | 515193 | True | 0 → 1 |
| ALL | 8192 | 1032193 | 517/1549 | identical_500 | True | 516000 | False | 516000 | False | 1 → 1 |
| ALL | 8192 | 1032193 | 1/1034 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| ALL | 8192 | 1032193 | 1/1034 | identical_500 | True | 516500 | True | -515693 | True | 1 → 0 |
| ALL | 8192 | 65537 | 33/100 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| ALL | 8192 | 65537 | 33/100 | identical_500 | True | 33500 | True | -32037 | True | 1 → 0 |
| ALL | 8192 | 65537 | 1/67 | disjoint_500_500 | True | -1000 | False | -1000 | False | 0 → 0 |
| ALL | 8192 | 65537 | 1/67 | identical_500 | True | 33000 | True | -32537 | True | 1 → 0 |
| ALL | 8192 | 65537 | 33/98 | disjoint_500_500 | True | -33000 | True | 32537 | True | 0 → 1 |
| ALL | 8192 | 65537 | 33/98 | identical_500 | True | 32500 | False | 32500 | False | 1 → 1 |

## 5. Encrypted boundary tests Z = 0, −1, +1 (SYNTHETIC pairs; for L = 8192 they straddle rows 1/2)

| tier | L | t | τ | target Z | (c, u, v) | Z_dec | exact | bit (dec / Z / Fraction) |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1/124 | 0 | (1, 1, 124) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/124 | -1 | (1, 1, 125) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 1032193 | 1/124 | 1 | (1, 1, 123) | 1 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/125 | 0 | (1, 1, 125) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/125 | -1 | (1, 1, 126) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 1032193 | 1/125 | 1 | (1, 1, 124) | 1 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/110 | 0 | (1, 1, 110) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/110 | -1 | (1, 1, 111) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 1032193 | 1/110 | 1 | (1, 1, 109) | 1 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/157 | 0 | (1, 1, 157) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 1/157 | -1 | (1, 1, 158) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 1032193 | 1/157 | 1 | (1, 1, 156) | 1 | True | 1 / 1 / 1 |
| JPT | 4096 | 1032193 | 516/1547 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 4096 | 1032193 | 516/1547 | -1 | (1, 1, 3) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 1032193 | 516/1547 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 4096 | 1032193 | 1/1033 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 4096 | 1032193 | 1/1033 | -1 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 4096 | 1032193 | 1/1033 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 4096 | 65537 | 1/64 | 0 | (1, 1, 64) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 65537 | 1/64 | -1 | (1, 1, 65) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 65537 | 1/64 | 1 | (1, 1, 63) | 1 | True | 1 / 1 / 1 |
| JPT | 4096 | 65537 | 32/97 | 0 | (32, 32, 97) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 65537 | 32/97 | -1 | (31, 31, 94) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 65537 | 32/97 | 1 | (1, 1, 3) | 1 | True | 1 / 1 / 1 |
| JPT | 4096 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| JPT | 4096 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| JPT | 4096 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 1/219 | 0 | (1, 1, 219) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 1/219 | -1 | (1, 1, 220) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 1032193 | 1/219 | 1 | (1, 1, 218) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 1/143 | 0 | (1, 1, 143) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 1/143 | -1 | (1, 1, 144) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 1032193 | 1/143 | 1 | (1, 1, 142) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 1/138 | 0 | (1, 1, 138) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 1/138 | -1 | (1, 1, 139) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 1032193 | 1/138 | 1 | (1, 1, 137) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 2/297 | 0 | (2, 2, 297) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 2/297 | -1 | (1, 1, 149) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 1032193 | 2/297 | 1 | (1, 1, 148) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 1032193 | 516/1547 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 8192 | 1032193 | 516/1547 | -1 | (1, 1, 3) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 1032193 | 516/1547 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 8192 | 1032193 | 1/1033 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 8192 | 1032193 | 1/1033 | -1 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 8192 | 1032193 | 1/1033 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| JPT | 8192 | 65537 | 1/56 | 0 | (1, 1, 56) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 65537 | 1/56 | -1 | (1, 1, 57) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 65537 | 1/56 | 1 | (1, 1, 55) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 65537 | 32/97 | 0 | (32, 32, 97) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 65537 | 32/97 | -1 | (31, 31, 94) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 65537 | 32/97 | 1 | (1, 1, 3) | 1 | True | 1 / 1 / 1 |
| JPT | 8192 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| JPT | 8192 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| JPT | 8192 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/45 | 0 | (1, 1, 45) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/45 | -1 | (1, 1, 46) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 1032193 | 1/45 | 1 | (1, 1, 44) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/47 | 0 | (1, 1, 47) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/47 | -1 | (1, 1, 48) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 1032193 | 1/47 | 1 | (1, 1, 46) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/40 | 0 | (1, 1, 40) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/40 | -1 | (1, 1, 41) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 1032193 | 1/40 | 1 | (1, 1, 39) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/60 | 0 | (1, 1, 60) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 1/60 | -1 | (1, 1, 61) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 1032193 | 1/60 | 1 | (1, 1, 59) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 1032193 | 516/1547 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 4096 | 1032193 | 516/1547 | -1 | (1, 1, 3) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 1032193 | 516/1547 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 4096 | 1032193 | 1/1033 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 4096 | 1032193 | 1/1033 | -1 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 4096 | 1032193 | 1/1033 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 4096 | 65537 | 1/45 | 0 | (1, 1, 45) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 65537 | 1/45 | -1 | (1, 1, 46) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 65537 | 1/45 | 1 | (1, 1, 44) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 65537 | 32/97 | 0 | (32, 32, 97) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 65537 | 32/97 | -1 | (31, 31, 94) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 65537 | 32/97 | 1 | (1, 1, 3) | 1 | True | 1 / 1 / 1 |
| EAS | 4096 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| EAS | 4096 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| EAS | 4096 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/85 | 0 | (1, 1, 85) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/85 | -1 | (1, 1, 86) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 1032193 | 1/85 | 1 | (1, 1, 84) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/87 | 0 | (1, 1, 87) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/87 | -1 | (1, 1, 88) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 1032193 | 1/87 | 1 | (1, 1, 86) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 2/81 | 0 | (2, 2, 81) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 2/81 | -1 | (1, 1, 41) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 1032193 | 2/81 | 1 | (1, 1, 40) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/64 | 0 | (1, 1, 64) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/64 | -1 | (1, 1, 65) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 1032193 | 1/64 | 1 | (1, 1, 63) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/110 | 0 | (1, 1, 110) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 1/110 | -1 | (1, 1, 111) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 1032193 | 1/110 | 1 | (1, 1, 109) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 1032193 | 516/1547 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 8192 | 1032193 | 516/1547 | -1 | (1, 1, 3) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 1032193 | 516/1547 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 8192 | 1032193 | 1/1033 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 8192 | 1032193 | 1/1033 | -1 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 8192 | 1032193 | 1/1033 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| EAS | 8192 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |
| EAS | 8192 | 65537 | 32/97 | 0 | (32, 32, 97) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 65537 | 32/97 | -1 | (31, 31, 94) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 65537 | 32/97 | 1 | (1, 1, 3) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/33 | 0 | (1, 1, 33) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/33 | -1 | (1, 1, 34) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 1032193 | 1/33 | 1 | (1, 1, 32) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/32 | 0 | (1, 1, 32) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/32 | -1 | (1, 1, 33) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 1032193 | 1/32 | 1 | (1, 1, 31) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/29 | 0 | (1, 1, 29) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/29 | -1 | (1, 1, 30) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 1032193 | 1/29 | 1 | (1, 1, 28) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/16 | 0 | (1, 1, 16) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/16 | -1 | (1, 1, 17) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 1032193 | 1/16 | 1 | (1, 1, 15) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/45 | 0 | (1, 1, 45) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 1/45 | -1 | (1, 1, 46) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 1032193 | 1/45 | 1 | (1, 1, 44) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 1032193 | 516/1547 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 4096 | 1032193 | 516/1547 | -1 | (1, 1, 3) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 1032193 | 516/1547 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 4096 | 1032193 | 1/1033 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 4096 | 1032193 | 1/1033 | -1 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 4096 | 1032193 | 1/1033 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 4096 | 65537 | 1/33 | 0 | (1, 1, 33) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 65537 | 1/33 | -1 | (1, 1, 34) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 65537 | 1/33 | 1 | (1, 1, 32) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 65537 | 32/97 | 0 | (32, 32, 97) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 65537 | 32/97 | -1 | (31, 31, 94) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 65537 | 32/97 | 1 | (1, 1, 3) | 1 | True | 1 / 1 / 1 |
| ALL | 4096 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| ALL | 4096 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| ALL | 4096 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 1/59 | 0 | (1, 1, 59) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 1/59 | -1 | (1, 1, 60) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 1032193 | 1/59 | 1 | (1, 1, 58) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 1/17 | 0 | (1, 1, 17) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 1/17 | -1 | (1, 1, 18) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 1032193 | 1/17 | 1 | (1, 1, 16) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 2/45 | 0 | (2, 2, 45) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 2/45 | -1 | (1, 1, 23) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 1032193 | 2/45 | 1 | (1, 1, 22) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 1/80 | 0 | (1, 1, 80) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 1/80 | -1 | (1, 1, 81) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 1032193 | 1/80 | 1 | (1, 1, 79) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 1032193 | 516/1547 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 8192 | 1032193 | 516/1547 | -1 | (1, 1, 3) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 1032193 | 516/1547 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 8192 | 1032193 | 1/1033 | 0 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 8192 | 1032193 | 1/1033 | -1 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 8192 | 1032193 | 1/1033 | 1 | — | — | not reachable with |q|,|x| <= w_max | — |
| ALL | 8192 | 65537 | 1/59 | 0 | (1, 1, 59) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 65537 | 1/59 | -1 | (1, 1, 60) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 65537 | 1/59 | 1 | (1, 1, 58) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 65537 | 32/97 | 0 | (32, 32, 97) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 65537 | 32/97 | -1 | (31, 31, 94) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 65537 | 32/97 | 1 | (1, 1, 3) | 1 | True | 1 / 1 / 1 |
| ALL | 8192 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| ALL | 8192 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| ALL | 8192 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |

## 6. Query policy (Q30): |q| recomputed by the server, k = 3 random binary checks, w_min ≤ |q| ≤ w_max

w_min = 1 (value not fixed by @avip; 1 = Guard 1 only), w_max = 500, strict mode a·w_min > b enforced: False.

| tier | L | t | REAL test queries | accepted | |q| exact | γ exact (3 checks each) | strict mode: queries refused per τ (w_min = ⌊b/a⌋+1) |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 10 | 10 | True | True | 1/124: 10/10; 1/125: 10/10; 1/110: 10/10; 1/157: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| JPT | 4096 | 65537 | 10 | 10 | True | True | 1/64: 2/10; 32/97: 0/10; 1/66: 3/10 |
| JPT | 8192 | 1032193 | 10 | 10 | True | True | 1/219: 10/10; 1/143: 5/10; 1/138: 4/10; 2/297: 5/10; 516/1547: 0/10; 1/1033: 10/10 |
| JPT | 8192 | 65537 | 10 | 10 | True | True | 1/56: 0/10; 32/97: 0/10; 1/66: 0/10 |
| EAS | 4096 | 1032193 | 10 | 10 | True | True | 1/45: 10/10; 1/47: 10/10; 1/40: 10/10; 1/60: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| EAS | 4096 | 65537 | 10 | 10 | True | True | 1/45: 10/10; 32/97: 0/10; 1/66: 10/10 |
| EAS | 8192 | 1032193 | 10 | 10 | True | True | 1/85: 10/10; 1/87: 10/10; 2/81: 8/10; 1/64: 10/10; 1/110: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| EAS | 8192 | 65537 | 10 | 10 | True | True | 1/66: 10/10; 32/97: 0/10 |
| ALL | 4096 | 1032193 | 10 | 10 | True | True | 1/33: 10/10; 1/32: 10/10; 1/29: 10/10; 1/16: 7/10; 1/45: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| ALL | 4096 | 65537 | 10 | 10 | True | True | 1/33: 10/10; 32/97: 0/10; 1/66: 10/10 |
| ALL | 8192 | 1032193 | 10 | 10 | True | True | 1/59: 10/10; 1/17: 6/10; 2/45: 6/10; 1/80: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| ALL | 8192 | 65537 | 10 | 10 | True | True | 1/59: 10/10; 32/97: 0/10; 1/66: 10/10 |

Malicious query kinds (SYNTHETIC), each must be refused by the binary check; γ decrypted must equal the plaintext γ:

| tier | L | t | kind | refused | γ exact | non-zero γ out of 3 (per rep) |
|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| JPT | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| JPT | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| JPT | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| EAS | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| EAS | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| EAS | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| EAS | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| ALL | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| ALL | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| ALL | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |
| ALL | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [0] |

## 7. Layout and row-swap controls

- JPT_L4096, t=1032193: [[Z]] slots < L equal Z: 4096/4096; slots ≥ L equal 0: 4096/4096; control (row swap on |q| only): row-2 slots = −a|q| = -66: 4096/4096
- JPT_L4096, t=65537: [[Z]] slots < L equal Z: 4096/4096; slots ≥ L equal 0: 4096/4096; control (row swap on |q| only): row-2 slots = −a|q| = -66: 4096/4096
- JPT_L8192, t=1032193: [[Z]] slots < L equal Z: 8192/8192; slots ≥ L equal 0: 0/0; row-swap control (true c = 3, 2 in row 2): with swap 3, without 1
- JPT_L8192, t=65537: [[Z]] slots < L equal Z: 8192/8192; slots ≥ L equal 0: 0/0; row-swap control (true c = 3, 2 in row 2): with swap 3, without 1
- EAS_L4096, t=1032193: [[Z]] slots < L equal Z: 4096/4096; slots ≥ L equal 0: 4096/4096; control (row swap on |q| only): row-2 slots = −a|q| = -17: 4096/4096
- EAS_L4096, t=65537: [[Z]] slots < L equal Z: 4096/4096; slots ≥ L equal 0: 4096/4096; control (row swap on |q| only): row-2 slots = −a|q| = -17: 4096/4096
- EAS_L8192, t=1032193: [[Z]] slots < L equal Z: 8192/8192; slots ≥ L equal 0: 0/0; row-swap control (true c = 1, 1 in row 2): with swap 1, without 0
- EAS_L8192, t=65537: [[Z]] slots < L equal Z: 8192/8192; slots ≥ L equal 0: 0/0; row-swap control (true c = 1, 1 in row 2): with swap 1, without 0
- ALL_L4096, t=1032193: [[Z]] slots < L equal Z: 4096/4096; slots ≥ L equal 0: 4096/4096; control (row swap on |q| only): row-2 slots = −a|q| = -10: 4096/4096
- ALL_L4096, t=65537: [[Z]] slots < L equal Z: 4096/4096; slots ≥ L equal 0: 4096/4096; control (row swap on |q| only): row-2 slots = −a|q| = -10: 4096/4096
- ALL_L8192, t=1032193: [[Z]] slots < L equal Z: 8192/8192; slots ≥ L equal 0: 0/0; row-swap control (true c = 1, 1 in row 2): with swap 1, without 0
- ALL_L8192, t=65537: [[Z]] slots < L equal Z: 8192/8192; slots ≥ L equal 0: 0/0; row-swap control (true c = 1, 1 in row 2): with swap 1, without 0

## 8. Latency (ms; OMP_NUM_THREADS=1; separate timers; server_eval_per_pair = EvalMult + slot sum + affine Z for one τ, one sample per unique pair) — median / p95 / mean ± std (n)

| tier | L | t | query_encrypt | policy_norm_recompute | policy_binary_check_one | policy_binary_check_k_total | policy_decrypt_norm_and_gamma | evalmult_ct_ct | slot_sum | affine_Z_one_tau | server_eval_per_pair | decrypt_Z_test_only | db_encrypt_vector | db_encrypt_norm_broadcast |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 6.181 / 6.341 / 6.202 ± 0.081 (10) | 15.221 / 15.406 / 15.26 ± 0.094 (10) | 27.138 / 27.619 / 27.226 ± 0.294 (30) | 81.362 / 82.718 / 81.677 ± 0.604 (10) | 2.375 / 2.454 / 2.376 ± 0.048 (10) | 6.935 / 7.077 / 6.946 ± 0.078 (510) | 15.225 / 15.583 / 15.269 ± 0.195 (510) | 0.349 / 0.382 / 0.353 ± 0.016 (510) | 22.521 / 22.979 / 22.568 ± 0.249 (510) | 0.613 / 0.642 / 0.616 ± 0.015 (510) | 6.178 / 6.27 / 6.184 ± 0.064 (52) | 5.909 / 6.01 / 5.908 ± 0.068 (52) |
| JPT | 4096 | 65537 | 6.185 / 6.291 / 6.188 ± 0.068 (10) | 15.239 / 15.715 / 15.313 ± 0.257 (10) | 27.175 / 27.577 / 27.194 ± 0.175 (30) | 81.524 / 82.048 / 81.583 ± 0.273 (10) | 2.248 / 2.317 / 2.251 ± 0.046 (10) | 6.939 / 7.068 / 6.946 ± 0.062 (510) | 15.244 / 15.493 / 15.273 ± 0.119 (510) | 0.349 / 0.379 / 0.353 ± 0.016 (510) | 22.539 / 22.849 / 22.572 ± 0.148 (510) | 0.581 / 0.608 / 0.584 ± 0.014 (510) | 6.182 / 6.311 / 6.185 ± 0.069 (52) | 5.899 / 5.984 / 5.897 ± 0.058 (52) |
| JPT | 8192 | 1032193 | 6.199 / 6.252 / 6.196 ± 0.042 (10) | 16.502 / 16.756 / 16.549 ± 0.13 (10) | 27.214 / 27.654 / 27.266 ± 0.178 (30) | 81.668 / 82.357 / 81.798 ± 0.334 (10) | 2.373 / 2.628 / 2.409 ± 0.139 (10) | 6.944 / 7.101 / 6.956 ± 0.084 (510) | 16.518 / 16.86 / 16.564 ± 0.175 (510) | 0.35 / 0.381 / 0.354 ± 0.015 (510) | 23.824 / 24.246 / 23.875 ± 0.229 (510) | 0.614 / 0.646 / 0.619 ± 0.02 (510) | 6.196 / 6.288 / 6.2 ± 0.061 (52) | 5.895 / 6.012 / 5.909 ± 0.052 (52) |
| JPT | 8192 | 65537 | 6.176 / 6.23 / 6.177 ± 0.041 (10) | 16.602 / 16.742 / 16.605 ± 0.091 (10) | 27.371 / 27.635 / 27.343 ± 0.171 (30) | 81.908 / 82.55 / 82.03 ± 0.384 (10) | 2.225 / 2.273 / 2.23 ± 0.028 (10) | 6.945 / 7.1 / 6.962 ± 0.08 (510) | 16.526 / 16.97 / 16.587 ± 0.209 (510) | 0.351 / 0.381 / 0.355 ± 0.014 (510) | 23.84 / 24.337 / 23.904 ± 0.249 (510) | 0.582 / 0.61 / 0.586 ± 0.021 (510) | 6.192 / 6.345 / 6.21 ± 0.066 (52) | 5.924 / 6.015 / 5.916 ± 0.057 (52) |
| EAS | 4096 | 1032193 | 6.18 / 6.286 / 6.185 ± 0.065 (10) | 15.312 / 15.622 / 15.353 ± 0.172 (10) | 27.274 / 28.106 / 27.361 ± 0.419 (30) | 81.812 / 83.71 / 82.082 ± 1.044 (10) | 2.358 / 2.417 / 2.358 ± 0.042 (10) | 6.948 / 7.092 / 6.96 ± 0.08 (2530) | 15.253 / 15.579 / 15.291 ± 0.161 (2530) | 0.349 / 0.376 / 0.352 ± 0.014 (2530) | 22.557 / 22.989 / 22.603 ± 0.207 (2530) | 0.613 / 0.642 / 0.616 ± 0.016 (2530) | 6.204 / 6.322 / 6.21 ± 0.071 (254) | 5.913 / 6.016 / 5.919 ± 0.063 (254) |
| EAS | 4096 | 65537 | 6.184 / 6.232 / 6.177 ± 0.039 (10) | 15.238 / 15.342 / 15.25 ± 0.061 (10) | 27.267 / 27.494 / 27.261 ± 0.14 (30) | 81.712 / 82.227 / 81.784 ± 0.302 (10) | 2.221 / 2.261 / 2.224 ± 0.025 (10) | 6.944 / 7.091 / 6.957 ± 0.077 (2530) | 15.244 / 15.603 / 15.285 ± 0.166 (2530) | 0.35 / 0.379 / 0.353 ± 0.015 (2530) | 22.546 / 22.98 / 22.596 ± 0.208 (2530) | 0.581 / 0.61 / 0.585 ± 0.017 (2530) | 6.191 / 6.305 / 6.198 ± 0.062 (254) | 5.901 / 6.017 / 5.909 ± 0.062 (254) |
| EAS | 8192 | 1032193 | 6.245 / 6.317 / 6.243 ± 0.049 (10) | 16.512 / 16.715 / 16.537 ± 0.105 (10) | 27.36 / 27.72 / 27.376 ± 0.172 (30) | 82.042 / 82.563 / 82.128 ± 0.269 (10) | 2.363 / 2.385 / 2.361 ± 0.018 (10) | 6.943 / 7.09 / 6.955 ± 0.076 (2530) | 16.501 / 16.853 / 16.545 ± 0.178 (2530) | 0.353 / 0.384 / 0.357 ± 0.015 (2530) | 23.806 / 24.237 / 23.857 ± 0.218 (2530) | 0.616 / 0.648 / 0.62 ± 0.018 (2530) | 6.199 / 6.358 / 6.21 ± 0.078 (254) | 5.922 / 6.046 / 5.928 ± 0.067 (254) |
| EAS | 8192 | 65537 | 6.2 / 6.262 / 6.182 ± 0.069 (10) | 16.464 / 17.032 / 16.533 ± 0.303 (10) | 27.268 / 27.713 / 27.309 ± 0.236 (30) | 81.872 / 82.619 / 81.927 ± 0.452 (10) | 2.235 / 2.541 / 2.293 ± 0.158 (10) | 6.951 / 7.098 / 6.962 ± 0.084 (2530) | 16.532 / 16.912 / 16.575 ± 0.177 (2530) | 0.352 / 0.385 / 0.356 ± 0.017 (2530) | 23.84 / 24.329 / 23.894 ± 0.227 (2530) | 0.583 / 0.617 / 0.587 ± 0.018 (2530) | 6.189 / 6.33 / 6.2 ± 0.078 (254) | 5.915 / 6.032 / 5.927 ± 0.082 (254) |
| ALL | 4096 | 1032193 | 6.195 / 6.333 / 6.207 ± 0.071 (10) | 15.23 / 16.042 / 15.377 ± 0.396 (10) | 27.322 / 28.122 / 27.457 ± 0.472 (30) | 81.985 / 84.186 / 82.371 ± 1.216 (10) | 2.368 / 2.51 / 2.393 ± 0.066 (10) | 6.941 / 7.093 / 6.954 ± 0.081 (12450) | 15.268 / 15.606 / 15.307 ± 0.163 (12450) | 0.351 / 0.383 / 0.355 ± 0.016 (12450) | 22.567 / 22.996 / 22.616 ± 0.209 (12450) | 0.613 / 0.643 / 0.616 ± 0.016 (12450) | 6.202 / 6.33 / 6.209 ± 0.074 (1246) | 5.902 / 6.019 / 5.91 ± 0.066 (1246) |
| ALL | 4096 | 65537 | 6.185 / 6.252 / 6.187 ± 0.044 (10) | 15.266 / 15.545 / 15.323 ± 0.135 (10) | 27.349 / 28.714 / 27.488 ± 0.499 (30) | 82.098 / 84.641 / 82.464 ± 1.444 (10) | 2.224 / 2.301 / 2.229 ± 0.046 (10) | 6.948 / 7.114 / 6.962 ± 0.089 (12450) | 15.262 / 15.644 / 15.309 ± 0.189 (12450) | 0.351 / 0.385 / 0.355 ± 0.017 (12450) | 22.567 / 23.054 / 22.626 ± 0.243 (12450) | 0.581 / 0.614 / 0.585 ± 0.019 (12450) | 6.198 / 6.348 / 6.21 ± 0.079 (1246) | 5.909 / 6.039 / 5.916 ± 0.07 (1246) |
| ALL | 8192 | 1032193 | 6.18 / 6.257 / 6.185 ± 0.048 (10) | 16.565 / 16.832 / 16.606 ± 0.138 (10) | 27.338 / 27.69 / 27.349 ± 0.17 (30) | 82.052 / 82.464 / 82.048 ± 0.317 (10) | 2.365 / 2.461 / 2.379 ± 0.045 (10) | 6.968 / 7.135 / 6.983 ± 0.104 (12580) | 16.534 / 16.945 / 16.588 ± 0.208 (12580) | 0.352 / 0.388 / 0.356 ± 0.018 (12580) | 23.865 / 24.386 / 23.927 ± 0.273 (12580) | 0.615 / 0.651 / 0.619 ± 0.02 (12580) | 6.197 / 6.339 / 6.207 ± 0.075 (1259) | 5.914 / 6.068 / 5.928 ± 0.078 (1259) |
| ALL | 8192 | 65537 | 6.163 / 6.316 / 6.19 ± 0.073 (10) | 16.555 / 16.782 / 16.587 ± 0.134 (10) | 27.301 / 27.86 / 27.382 ± 0.32 (30) | 81.993 / 83.016 / 82.146 ± 0.52 (10) | 2.234 / 2.291 / 2.239 ± 0.03 (10) | 6.975 / 7.128 / 6.987 ± 0.085 (12580) | 16.568 / 16.921 / 16.609 ± 0.184 (12580) | 0.357 / 0.387 / 0.36 ± 0.017 (12580) | 23.907 / 24.358 / 23.956 ± 0.232 (12580) | 0.584 / 0.617 / 0.588 ± 0.017 (12580) | 6.198 / 6.328 / 6.209 ± 0.074 (1259) | 5.918 / 6.024 / 5.927 ± 0.07 (1259) |

Key generation (median over repetitions after one warm-up):

| tier | L | t | pk/sk | relin key | 12 rotation keys | row-swap key |
|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1.791 | 2.598 | 30.651 | 2.624 |
| JPT | 4096 | 65537 | 1.796 | 2.593 | 30.691 | 2.626 |
| JPT | 8192 | 1032193 | 1.788 | 2.578 | 30.657 | 2.624 |
| JPT | 8192 | 65537 | 1.803 | 2.573 | 30.838 | 2.629 |
| EAS | 4096 | 1032193 | 1.803 | 2.598 | 30.774 | 2.619 |
| EAS | 4096 | 65537 | 1.782 | 2.613 | 30.692 | 2.625 |
| EAS | 8192 | 1032193 | 1.79 | 2.584 | 30.708 | 2.63 |
| EAS | 8192 | 65537 | 1.789 | 2.578 | 30.632 | 2.624 |
| ALL | 4096 | 1032193 | 1.804 | 2.587 | 30.673 | 2.618 |
| ALL | 4096 | 65537 | 1.79 | 2.604 | 30.653 | 2.632 |
| ALL | 8192 | 1032193 | 1.798 | 2.593 | 30.685 | 2.631 |
| ALL | 8192 | 65537 | 1.795 | 2.564 | 30.987 | 2.624 |

Online time per query from the medians = query encryption + |q| recompute + k binary checks + key-holder policy decryption + N × server_eval_per_pair (Z decryption by the key holder listed separately):

| tier | L | t | N | online (ms) | + N × decrypt Z (ms) |
|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 51 (N_test_records_per_query_median) | 1253.7 | 31.3 |
| JPT | 4096 | 1032193 | 104 (N_tier_rows) | 2447.3 | 63.8 |
| JPT | 4096 | 65537 | 51 (N_test_records_per_query_median) | 1254.7 | 29.6 |
| JPT | 4096 | 65537 | 104 (N_tier_rows) | 2449.3 | 60.4 |
| JPT | 8192 | 1032193 | 51 (N_test_records_per_query_median) | 1321.8 | 31.3 |
| JPT | 8192 | 1032193 | 104 (N_tier_rows) | 2584.4 | 63.9 |
| JPT | 8192 | 65537 | 51 (N_test_records_per_query_median) | 1322.8 | 29.7 |
| JPT | 8192 | 65537 | 104 (N_tier_rows) | 2586.3 | 60.5 |
| EAS | 4096 | 1032193 | 253 (N_test_records_per_query_median) | 5812.6 | 155.1 |
| EAS | 4096 | 1032193 | 504 (N_tier_rows) | 11474.4 | 309.0 |
| EAS | 4096 | 65537 | 253 (N_test_records_per_query_median) | 5809.5 | 147.0 |
| EAS | 4096 | 65537 | 504 (N_tier_rows) | 11468.5 | 292.8 |
| EAS | 8192 | 1032193 | 253 (N_test_records_per_query_median) | 6130.1 | 155.8 |
| EAS | 8192 | 1032193 | 504 (N_tier_rows) | 12105.4 | 310.5 |
| EAS | 8192 | 65537 | 253 (N_test_records_per_query_median) | 6138.3 | 147.5 |
| EAS | 8192 | 65537 | 504 (N_tier_rows) | 12122.1 | 293.8 |
| ALL | 4096 | 1032193 | 1245 (N_test_records_per_query_median) | 28201.7 | 763.2 |
| ALL | 4096 | 1032193 | 2478 (N_tier_rows) | 56026.8 | 1519.0 |
| ALL | 4096 | 65537 | 1245 (N_test_records_per_query_median) | 28201.7 | 723.3 |
| ALL | 4096 | 65537 | 2478 (N_tier_rows) | 56026.8 | 1439.7 |
| ALL | 8192 | 1032193 | 1258 (N_test_records_per_query_median) | 30129.3 | 773.7 |
| ALL | 8192 | 1032193 | 2503 (N_tier_rows) | 59841.3 | 1539.3 |
| ALL | 8192 | 65537 | 1258 (N_test_records_per_query_median) | 30182.0 | 734.7 |
| ALL | 8192 | 65537 | 2503 (N_tier_rows) | 59946.2 | 1461.8 |

## 9. Sizes (binary serialisation)

| tier | L | t | record vector ct | record norm ct (broadcast) | per patient | query ct (vector only) | Z ct | γ ct |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| JPT | 4096 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| JPT | 8192 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| JPT | 8192 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| EAS | 4096 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| EAS | 4096 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| EAS | 8192 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| EAS | 8192 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| ALL | 4096 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| ALL | 4096 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| ALL | 8192 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |
| ALL | 8192 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 256.8 KiB | 257.0 KiB | 257.0 KiB |

## 9b. Resources and machine state (per tier × L × t)

Machine: Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs (affinity 6), governor powersave, max 4100000 kHz; RAM total 31.2 GiB, available at start 11.7 GiB; swap 8.0 GiB total, 0.00 GiB free at start; loadavg ['1.31', '1.58', '1.64']. Linux-7.0.0-43-generic-x86_64-with-glibc2.39; Python 3.12.3; openfhe-python 1.6.1.0; numpy 2.5.5; OMP_NUM_THREADS=1.

| tier | L | t | wall (s) | process CPU (s) | peak RSS this config (MiB) | swap free start→end (GiB) | MemAvailable start→end (GiB) | loadavg1 start→end |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 34.0 | 33.9 | 479 | 0.00→0.00 | 11.7→11.6 | 1.31→1.34 |
| JPT | 4096 | 65537 | 32.1 | 32.1 | 479 | 0.00→0.00 | 11.6→11.7 | 1.34→1.40 |
| JPT | 8192 | 1032193 | 34.7 | 34.7 | 479 | 0.00→0.00 | 11.7→11.7 | 1.40→1.40 |
| JPT | 8192 | 65537 | 32.8 | 32.8 | 479 | 0.00→0.00 | 11.7→11.6 | 1.40→1.54 |
| EAS | 4096 | 1032193 | 95.2 | 95.1 | 479 | 0.00→0.00 | 11.6→11.7 | 1.54→1.76 |
| EAS | 4096 | 65537 | 86.9 | 86.9 | 479 | 0.00→0.00 | 11.7→11.7 | 1.76→1.84 |
| EAS | 8192 | 1032193 | 101.8 | 101.7 | 479 | 0.00→0.00 | 11.7→11.7 | 1.84→1.85 |
| EAS | 8192 | 65537 | 87.5 | 87.4 | 479 | 0.00→0.00 | 11.7→11.7 | 1.85→1.62 |
| ALL | 4096 | 1032193 | 409.0 | 408.8 | 479 | 0.00→0.00 | 11.7→11.7 | 1.62→1.81 |
| ALL | 4096 | 65537 | 356.6 | 356.3 | 479 | 0.00→0.00 | 11.7→11.7 | 1.81→1.73 |
| ALL | 8192 | 1032193 | 418.0 | 417.7 | 479 | 0.00→0.00 | 11.7→11.7 | 1.73→1.59 |
| ALL | 8192 | 65537 | 377.8 | 377.6 | 479 | 0.00→0.00 | 11.7→11.7 | 1.59→1.66 |

Whole run: wall 2066.3 s, process CPU 2065.0 s, ru_maxrss 479 MiB, major page faults 0, involuntary context switches 106072. All inputs are loaded before the first configuration, so the per-config peak RSS includes every tier's matrices.

Raw data (gzip CSV, streamed during the run; columns in the JSON `raw_files`):

- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06_raw_timing.csv.gz`: 785208 rows, 6889430 bytes, sha256 `dbb0f2cf0d8ddb295acb0258db642ebc43d01d60f754c912549863834b7d308c`
- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06_raw_pairs.csv.gz`: 292440 rows, 1738047 bytes, sha256 `e36d6c7f11036105970cf35b72085336052afa7b4a4d77d2eb25e5466dcded21`
- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v3_2026-12-06_raw_synthetic.csv.gz`: 1377 rows, 9929 bytes, sha256 `c27ae6ff5681645139c7ae8b08b2b69bf87b679f49f41069f05a11dac7646dcc`

## 10. Limitations (written, not claimed closed)

- Single key (C1): the key holder decrypts Z_i for every record and |q|, so it learns c_i = (Z_i + a(|q| + |x_i|))/(a+b) for all i and |q| (also as max_i(−Z_i/a − |x_i|)); on binary, sparse queries zero-row peeling recovers much of q (CLAUDE.md §7 2026-12-01, SYNTHETIC reviewer numbers). Closed only in J1 (3-of-3 + Enc2Share + MPC).
- q stays hidden from the key holder only if the cloud does not forward [[q]] (cloud ⟂ key holder); the r of the binary check must be chosen after [[q]] by a party not colluding with the clinician. Here r comes from a seeded generator (reproducibility); a deployment needs fresh CSPRNG coins.
- No slot masking in C1 (all used slots of [[Z]] hold copies of Z). J1 must mask all of R_t before Enc2Share.
- The binary check validates the VALUES of q only, not the ciphertext form (IND-CPA^D, malformed noise: Cheon et al. CCS 2024, Checri et al. CRYPTO 2024) — not addressed.
- Query budget B and authentication are not implemented here (counter at the key holder; assumption).

## 11. Automatic checks (all feed the exit code)

- selftests_all_rejected: PASS
- guard2_negative_controls_rejected: PASS
- guard2_locked_taus_pass: PASS
- inputs_unchanged: PASS
- real_background_identical_to_wp1b: PASS
- raw_pairs_rows_equal_pair_x_tau_evaluations: PASS
- raw_timing_has_one_eval_sample_per_evaluated_pair: PASS
- zero_mismatch_Z_and_bit_all_taus: PASS
- all_pairs_evaluated: PASS
- retrieval_TP_FP_FN_TN_identical: PASS
- tsv_reference_consistent: PASS
- retrieval_matches_wp4a_seed0_csv: PASS
- ip_exact: PASS
- real_queries_pass_policy_exactly: PASS
- layout_ok: PASS
- row_swap_control_ok: PASS
- boundary_Z_tests_exact: PASS
- edge_boundary_all_reps_exact: PASS
- malicious_queries_refused_with_exact_gamma: PASS
- forced_negative_controls_wrap_exactly_when_out_of_range: PASS

Exit code: 0
