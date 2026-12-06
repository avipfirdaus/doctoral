# WP4 — single-key BFV (C1) in OpenFHE — SYNTHETIC_spikein_REAL_bg (v1, 2026-12-06)

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC edge / boundary / malicious test vectors. Controlled benchmark, not clinical data. Z_i is decrypted only as a TEST of exactness; in C1 the key holder releases only the bit, in J1 Z_i is never decrypted.

Script `experiments/scripts/wp4_bfv_singlekey_openfhe.py` (sha256 `8b531d66c169df2794dec5d47161aff722fb40d673b98a0bac116ae4e15c15c8`). Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, openfhe-python 1.6.1.0, numpy 2.5.5. Wall time 2044.2 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT", "EAS", "ALL"], "L": [4096, 8192], "plain_modulus": [1032193, 65537], "w_max": 500, "w_min": 1, "strict_policy": false, "k_checks": 3, "extra_taus": [], "force_wrap_demo": true, "keygen_reps": 5, "warmup": 3, "stress_reps": 20, "malicious_reps": 3, "check_ip": true, "seed": 20261206, "version": "v1", "out_dir": null}`.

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
| JPT | 4096 | 65537 | Z_primary_tau_1_64_REAL_pair | 18 |
| JPT | 4096 | 65537 | gamma_binary_check_valid_query | 25 |
| JPT | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| JPT | 8192 | 1032193 | fresh_record_vector | 88 |
| JPT | 8192 | 1032193 | Z_primary_tau_1_219_REAL_pair | 12 |
| JPT | 8192 | 1032193 | gamma_binary_check_valid_query | 19 |
| JPT | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| JPT | 8192 | 65537 | fresh_record_vector | 92 |
| JPT | 8192 | 65537 | Z_primary_tau_1_56_REAL_pair | 19 |
| JPT | 8192 | 65537 | gamma_binary_check_valid_query | 24 |
| JPT | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| EAS | 4096 | 1032193 | fresh_record_vector | 88 |
| EAS | 4096 | 1032193 | Z_primary_tau_1_45_REAL_pair | 16 |
| EAS | 4096 | 1032193 | gamma_binary_check_valid_query | 21 |
| EAS | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| EAS | 4096 | 65537 | fresh_record_vector | 92 |
| EAS | 4096 | 65537 | Z_primary_tau_1_45_REAL_pair | 22 |
| EAS | 4096 | 65537 | gamma_binary_check_valid_query | 26 |
| EAS | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| EAS | 8192 | 1032193 | fresh_record_vector | 88 |
| EAS | 8192 | 1032193 | Z_primary_tau_1_85_REAL_pair | 13 |
| EAS | 8192 | 1032193 | gamma_binary_check_valid_query | 19 |
| EAS | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| EAS | 8192 | 65537 | fresh_record_vector | 92 |
| EAS | 8192 | 65537 | Z_primary_tau_1_66_REAL_pair | 19 |
| EAS | 8192 | 65537 | gamma_binary_check_valid_query | 26 |
| EAS | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 17 |
| ALL | 4096 | 1032193 | fresh_record_vector | 88 |
| ALL | 4096 | 1032193 | Z_primary_tau_1_33_REAL_pair | 16 |
| ALL | 4096 | 1032193 | gamma_binary_check_valid_query | 19 |
| ALL | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| ALL | 4096 | 65537 | fresh_record_vector | 92 |
| ALL | 4096 | 65537 | Z_primary_tau_1_33_REAL_pair | 21 |
| ALL | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| ALL | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| ALL | 8192 | 1032193 | fresh_record_vector | 88 |
| ALL | 8192 | 1032193 | Z_primary_tau_1_59_REAL_pair | 15 |
| ALL | 8192 | 1032193 | gamma_binary_check_valid_query | 20 |
| ALL | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| ALL | 8192 | 65537 | fresh_record_vector | 92 |
| ALL | 8192 | 65537 | Z_primary_tau_1_59_REAL_pair | 18 |
| ALL | 8192 | 65537 | gamma_binary_check_valid_query | 24 |
| ALL | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |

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
| EAS | 8192 | 65537 | 1/66 | t65537_Youden_seed0_calibrated | 5060 | 0 | 0 | 0 | [-119, 507] | 136/494/44/4386 | True |
| EAS | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-3808, -864] | 0/0/90/2440 | True |
| EAS | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 5060 | 0 | 0 | 0 | [-119, 507] | 136/494/44/4386 | True |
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

Total pair × τ evaluations: 300030; total Z + bit mismatches: 0. ⟨q,x_i⟩ decrypted and checked on every pair: True (mismatches: JPT_L4096/t=1032193: 0, JPT_L4096/t=65537: 0, JPT_L8192/t=1032193: 0, JPT_L8192/t=65537: 0, EAS_L4096/t=1032193: 0, EAS_L4096/t=65537: 0, EAS_L8192/t=1032193: 0, EAS_L8192/t=65537: 0, ALL_L4096/t=1032193: 0, ALL_L4096/t=65537: 0, ALL_L8192/t=1032193: 0, ALL_L8192/t=65537: 0).

Cross-check with WP4a (`experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`, seed-0 test TP/FP/FN/TN for the same t and a/b):

- JPT_L4096, t=1032193: F1 1/110: WP4a (60, 109, 30, 311) vs BFV (60, 109, 30, 311) → match; Youden 1/124: WP4a (62, 130, 28, 290) vs BFV (62, 130, 28, 290) → match
- JPT_L4096, t=65537: F1 1/64: WP4a (40, 59, 50, 361) vs BFV (40, 59, 50, 361) → match; Youden 1/64: WP4a (40, 59, 50, 361) vs BFV (40, 59, 50, 361) → match
- JPT_L8192, t=1032193: F1 1/219: WP4a (76, 232, 14, 188) vs BFV (76, 232, 14, 188) → match; Youden 1/219: WP4a (76, 232, 14, 188) vs BFV (76, 232, 14, 188) → match
- JPT_L8192, t=65537: Youden 1/56: WP4a (16, 44, 74, 376) vs BFV (16, 44, 74, 376) → match
- EAS_L4096, t=1032193: F1 1/40: WP4a (72, 158, 18, 2282) vs BFV (72, 158, 18, 2282) → match; Youden 1/45: WP4a (80, 180, 10, 2260) vs BFV (80, 180, 10, 2260) → match
- EAS_L4096, t=65537: Youden 1/45: WP4a (80, 180, 10, 2260) vs BFV (80, 180, 10, 2260) → match
- EAS_L8192, t=1032193: F1 2/81: WP4a (36, 63, 54, 2377) vs BFV (36, 63, 54, 2377) → match; Youden 1/85: WP4a (80, 317, 10, 2123) vs BFV (80, 317, 10, 2123) → match
- EAS_L8192, t=65537: Youden 1/66: WP4a (68, 247, 22, 2193) vs BFV (136, 494, 44, 4386) → MISMATCH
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
| EAS | 8192 | 65537 | 1/66 | 0 | (1, 1, 66) | 0 | True | 1 / 1 / 1 |
| EAS | 8192 | 65537 | 1/66 | -1 | (1, 1, 67) | -1 | True | 0 / 0 / 0 |
| EAS | 8192 | 65537 | 1/66 | 1 | (1, 1, 65) | 1 | True | 1 / 1 / 1 |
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
| JPT | 4096 | 1032193 | 6.387 / 6.569 / 6.374 ± 0.16 (10) | 15.451 / 15.734 / 15.478 ± 0.181 (10) | 27.611 / 27.889 / 27.616 ± 0.181 (30) | 82.863 / 83.092 / 82.847 ± 0.189 (10) | 2.391 / 2.515 / 2.397 ± 0.075 (10) | 6.996 / 7.299 / 7.042 ± 0.147 (510) | 15.478 / 16.002 / 15.534 ± 0.257 (510) | 0.352 / 0.395 / 0.359 ± 0.03 (510) | 22.867 / 23.553 / 22.935 ± 0.337 (510) | 0.616 / 0.689 / 0.628 ± 0.04 (510) | 6.286 / 6.456 / 6.309 ± 0.102 (52) | 5.966 / 6.275 / 6.027 ± 0.14 (52) |
| JPT | 4096 | 65537 | 6.25 / 6.472 / 6.277 ± 0.114 (10) | 15.415 / 15.77 / 15.435 ± 0.228 (10) | 27.561 / 27.96 / 27.589 ± 0.21 (30) | 82.738 / 83.238 / 82.768 ± 0.313 (10) | 2.257 / 2.359 / 2.267 ± 0.06 (10) | 7.034 / 7.293 / 7.062 ± 0.142 (510) | 15.478 / 15.985 / 15.531 ± 0.27 (510) | 0.352 / 0.406 / 0.36 ± 0.031 (510) | 22.9 / 23.524 / 22.952 ± 0.34 (510) | 0.587 / 0.67 / 0.599 ± 0.042 (510) | 6.342 / 6.599 / 6.344 ± 0.15 (52) | 5.999 / 6.3 / 6.044 ± 0.146 (52) |
| JPT | 8192 | 1032193 | 6.226 / 6.368 / 6.253 ± 0.065 (10) | 16.664 / 16.922 / 16.689 ± 0.152 (10) | 27.507 / 28.167 / 27.524 ± 0.305 (30) | 82.592 / 83.42 / 82.571 ± 0.591 (10) | 2.358 / 2.557 / 2.394 ± 0.096 (10) | 6.961 / 7.158 / 6.982 ± 0.107 (510) | 16.602 / 17.389 / 16.716 ± 0.403 (510) | 0.356 / 0.403 / 0.362 ± 0.022 (510) | 23.922 / 24.874 / 24.059 ± 0.491 (510) | 0.618 / 0.666 / 0.624 ± 0.02 (510) | 6.243 / 6.383 / 6.248 ± 0.069 (52) | 5.952 / 6.13 / 5.962 ± 0.075 (52) |
| JPT | 8192 | 65537 | 6.241 / 6.354 / 6.239 ± 0.091 (10) | 16.597 / 17.081 / 16.689 ± 0.25 (10) | 27.325 / 28.485 / 27.477 ± 0.468 (30) | 82.092 / 84.665 / 82.432 ± 1.273 (10) | 2.244 / 2.397 / 2.266 ± 0.086 (10) | 6.971 / 7.186 / 6.991 ± 0.115 (510) | 16.529 / 16.985 / 16.594 ± 0.271 (510) | 0.355 / 0.389 / 0.36 ± 0.021 (510) | 23.857 / 24.455 / 23.945 ± 0.355 (510) | 0.585 / 0.62 / 0.589 ± 0.023 (510) | 6.213 / 6.358 / 6.224 ± 0.063 (52) | 5.959 / 6.064 / 5.959 ± 0.057 (52) |
| EAS | 4096 | 1032193 | 6.206 / 6.277 / 6.204 ± 0.052 (10) | 15.263 / 15.513 / 15.281 ± 0.148 (10) | 27.332 / 27.918 / 27.378 ± 0.247 (30) | 82.03 / 83.082 / 82.134 ± 0.572 (10) | 2.364 / 2.425 / 2.371 ± 0.037 (10) | 6.955 / 7.145 / 6.974 ± 0.102 (2530) | 15.282 / 15.806 / 15.351 ± 0.277 (2530) | 0.353 / 0.39 / 0.358 ± 0.02 (2530) | 22.596 / 23.265 / 22.683 ± 0.355 (2530) | 0.616 / 0.656 / 0.621 ± 0.024 (2530) | 6.207 / 6.361 / 6.216 ± 0.075 (254) | 5.919 / 6.069 / 5.93 ± 0.079 (254) |
| EAS | 4096 | 65537 | 6.18 / 6.23 / 6.178 ± 0.038 (10) | 15.258 / 15.411 / 15.268 ± 0.104 (10) | 27.232 / 27.975 / 27.334 ± 0.353 (30) | 81.941 / 82.763 / 82.001 ± 0.55 (10) | 2.232 / 2.326 / 2.247 ± 0.046 (10) | 6.942 / 7.114 / 6.97 ± 0.306 (2530) | 15.216 / 15.778 / 15.314 ± 0.578 (2530) | 0.352 / 0.389 / 0.36 ± 0.178 (2530) | 22.518 / 23.223 / 22.643 ± 0.876 (2530) | 0.583 / 0.615 / 0.587 ± 0.018 (2530) | 6.191 / 6.302 / 6.198 ± 0.061 (254) | 5.901 / 6.012 / 5.912 ± 0.075 (254) |
| EAS | 8192 | 1032193 | 6.192 / 6.299 / 6.221 ± 0.066 (10) | 16.639 / 17.028 / 16.715 ± 0.207 (10) | 27.355 / 27.91 / 27.412 ± 0.235 (30) | 81.982 / 83.441 / 82.237 ± 0.68 (10) | 2.366 / 2.48 / 2.39 ± 0.05 (10) | 6.934 / 7.077 / 6.946 ± 0.103 (2530) | 16.505 / 16.932 / 16.56 ± 0.222 (2530) | 0.353 / 0.389 / 0.357 ± 0.018 (2530) | 23.796 / 24.326 / 23.863 ± 0.287 (2530) | 0.615 / 0.648 / 0.619 ± 0.017 (2530) | 6.186 / 6.295 / 6.193 ± 0.075 (254) | 5.913 / 6.025 / 5.92 ± 0.061 (254) |
| EAS | 8192 | 65537 | 6.188 / 6.267 / 6.193 ± 0.045 (10) | 16.428 / 16.613 / 16.467 ± 0.094 (10) | 27.213 / 27.548 / 27.251 ± 0.169 (30) | 81.733 / 82.033 / 81.752 ± 0.217 (10) | 2.24 / 2.309 / 2.247 ± 0.041 (10) | 6.937 / 7.094 / 6.95 ± 0.081 (2530) | 16.421 / 16.769 / 16.462 ± 0.16 (2530) | 0.351 / 0.382 / 0.354 ± 0.015 (2530) | 23.72 / 24.152 / 23.766 ± 0.198 (2530) | 0.582 / 0.612 / 0.585 ± 0.016 (2530) | 6.192 / 6.315 / 6.196 ± 0.07 (254) | 5.9 / 6.02 / 5.908 ± 0.063 (254) |
| ALL | 4096 | 1032193 | 6.167 / 6.294 / 6.194 ± 0.065 (10) | 15.172 / 15.483 / 15.232 ± 0.146 (10) | 27.194 / 27.465 / 27.241 ± 0.161 (30) | 81.57 / 82.364 / 81.724 ± 0.343 (10) | 2.358 / 2.45 / 2.368 ± 0.052 (10) | 6.933 / 7.094 / 6.947 ± 0.091 (12450) | 15.226 / 15.578 / 15.262 ± 0.187 (12450) | 0.35 / 0.383 / 0.354 ± 0.017 (12450) | 22.514 / 22.975 / 22.563 ± 0.242 (12450) | 0.614 / 0.647 / 0.617 ± 0.018 (12450) | 6.19 / 6.339 / 6.205 ± 0.083 (1246) | 5.904 / 6.044 / 5.913 ± 0.078 (1246) |
| ALL | 4096 | 65537 | 6.178 / 6.304 / 6.195 ± 0.068 (10) | 15.285 / 15.428 / 15.302 ± 0.091 (10) | 27.269 / 27.538 / 27.296 ± 0.124 (30) | 81.88 / 82.256 / 81.889 ± 0.227 (10) | 2.252 / 2.304 / 2.252 ± 0.034 (10) | 6.946 / 7.113 / 6.96 ± 0.091 (12450) | 15.245 / 15.654 / 15.296 ± 0.201 (12450) | 0.356 / 0.39 / 0.359 ± 0.017 (12450) | 22.552 / 23.066 / 22.615 ± 0.254 (12450) | 0.585 / 0.619 / 0.589 ± 0.018 (12450) | 6.197 / 6.332 / 6.205 ± 0.076 (1246) | 5.907 / 6.048 / 5.918 ± 0.078 (1246) |
| ALL | 8192 | 1032193 | 6.192 / 6.756 / 6.289 ± 0.272 (10) | 16.46 / 17.217 / 16.594 ± 0.334 (10) | 27.23 / 27.607 / 27.279 ± 0.205 (30) | 81.806 / 82.376 / 81.836 ± 0.369 (10) | 2.365 / 2.51 / 2.389 ± 0.07 (10) | 6.934 / 7.104 / 6.948 ± 0.093 (12580) | 16.472 / 16.895 / 16.529 ± 0.221 (12580) | 0.351 / 0.387 / 0.355 ± 0.018 (12580) | 23.766 / 24.301 / 23.832 ± 0.279 (12580) | 0.614 / 0.649 / 0.618 ± 0.018 (12580) | 6.187 / 6.35 / 6.198 ± 0.082 (1259) | 5.914 / 6.06 / 5.925 ± 0.076 (1259) |
| ALL | 8192 | 65537 | 6.187 / 6.447 / 6.217 ± 0.138 (10) | 16.406 / 17.198 / 16.499 ± 0.464 (10) | 27.216 / 28.857 / 27.423 ± 0.553 (30) | 82.001 / 84.229 / 82.268 ± 1.132 (10) | 2.248 / 2.546 / 2.306 ± 0.155 (10) | 6.945 / 7.111 / 6.96 ± 0.093 (12580) | 16.491 / 16.871 / 16.535 ± 0.193 (12580) | 0.352 / 0.385 / 0.356 ± 0.017 (12580) | 23.797 / 24.277 / 23.851 ± 0.245 (12580) | 0.583 / 0.614 / 0.586 ± 0.017 (12580) | 6.182 / 6.307 / 6.193 ± 0.077 (1259) | 5.904 / 6.032 / 5.915 ± 0.073 (1259) |

Key generation (median over repetitions after one warm-up):

| tier | L | t | pk/sk | relin key | 12 rotation keys | row-swap key |
|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1.796 | 2.641 | 31.332 | 2.669 |
| JPT | 4096 | 65537 | 1.8 | 2.629 | 31.073 | 2.653 |
| JPT | 8192 | 1032193 | 1.812 | 2.629 | 30.834 | 2.633 |
| JPT | 8192 | 65537 | 1.823 | 2.628 | 31.007 | 2.651 |
| EAS | 4096 | 1032193 | 1.788 | 2.589 | 30.742 | 2.646 |
| EAS | 4096 | 65537 | 1.829 | 2.667 | 31.162 | 2.662 |
| EAS | 8192 | 1032193 | 1.797 | 2.592 | 30.721 | 2.627 |
| EAS | 8192 | 65537 | 1.819 | 2.621 | 30.799 | 2.642 |
| ALL | 4096 | 1032193 | 1.796 | 2.58 | 30.668 | 2.634 |
| ALL | 4096 | 65537 | 1.8 | 2.6 | 30.658 | 2.626 |
| ALL | 8192 | 1032193 | 1.794 | 2.582 | 30.619 | 2.622 |
| ALL | 8192 | 65537 | 1.81 | 2.614 | 30.568 | 2.649 |

Online time per query from the medians = query encryption + |q| recompute + k binary checks + key-holder policy decryption + N × server_eval_per_pair (Z decryption by the key holder listed separately):

| tier | L | t | N | online (ms) | + N × decrypt Z (ms) |
|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 51 (N_test_records_per_query_median) | 1273.3 | 31.4 |
| JPT | 4096 | 1032193 | 104 (N_tier_rows) | 2485.3 | 64.1 |
| JPT | 4096 | 65537 | 51 (N_test_records_per_query_median) | 1274.6 | 29.9 |
| JPT | 4096 | 65537 | 104 (N_tier_rows) | 2488.3 | 61.0 |
| JPT | 8192 | 1032193 | 51 (N_test_records_per_query_median) | 1327.9 | 31.5 |
| JPT | 8192 | 1032193 | 104 (N_tier_rows) | 2595.7 | 64.3 |
| JPT | 8192 | 65537 | 51 (N_test_records_per_query_median) | 1323.9 | 29.8 |
| JPT | 8192 | 65537 | 104 (N_tier_rows) | 2588.3 | 60.8 |
| EAS | 4096 | 1032193 | 253 (N_test_records_per_query_median) | 5822.7 | 155.8 |
| EAS | 4096 | 1032193 | 504 (N_tier_rows) | 11494.2 | 310.5 |
| EAS | 4096 | 65537 | 253 (N_test_records_per_query_median) | 5802.7 | 147.5 |
| EAS | 4096 | 65537 | 504 (N_tier_rows) | 11454.7 | 293.8 |
| EAS | 8192 | 1032193 | 253 (N_test_records_per_query_median) | 6127.6 | 155.6 |
| EAS | 8192 | 1032193 | 504 (N_tier_rows) | 12100.4 | 310.0 |
| EAS | 8192 | 65537 | 253 (N_test_records_per_query_median) | 6107.7 | 147.2 |
| EAS | 8192 | 65537 | 504 (N_tier_rows) | 12061.5 | 293.3 |
| ALL | 4096 | 1032193 | 1245 (N_test_records_per_query_median) | 28135.2 | 764.4 |
| ALL | 4096 | 1032193 | 2478 (N_tier_rows) | 55895.0 | 1521.5 |
| ALL | 4096 | 65537 | 1245 (N_test_records_per_query_median) | 28182.8 | 728.3 |
| ALL | 4096 | 65537 | 2478 (N_tier_rows) | 55989.5 | 1449.6 |
| ALL | 8192 | 1032193 | 1258 (N_test_records_per_query_median) | 30004.5 | 772.4 |
| ALL | 8192 | 1032193 | 2503 (N_tier_rows) | 59593.1 | 1536.8 |
| ALL | 8192 | 65537 | 1258 (N_test_records_per_query_median) | 30043.5 | 733.4 |
| ALL | 8192 | 65537 | 2503 (N_tier_rows) | 59670.7 | 1459.2 |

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
- zero_mismatch_Z_and_bit_all_taus: PASS
- all_pairs_evaluated: FAIL
- retrieval_TP_FP_FN_TN_identical: PASS
- tsv_reference_consistent: PASS
- retrieval_matches_wp4a_seed0_csv: FAIL
- ip_exact: PASS
- real_queries_pass_policy_exactly: PASS
- layout_ok: PASS
- row_swap_control_ok: PASS
- boundary_Z_tests_exact: PASS
- edge_boundary_all_reps_exact: PASS
- malicious_queries_refused_with_exact_gamma: PASS
- forced_negative_controls_wrap_exactly_when_out_of_range: PASS

Exit code: 1
