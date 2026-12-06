# WP4 — single-key BFV (C1) in OpenFHE — SYNTHETIC_spikein_REAL_bg (v4_strict, 2026-12-06)

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC edge / boundary / malicious test vectors. Controlled benchmark, not clinical data. Z_i is decrypted only as a TEST of exactness; in C1 the key holder releases only the bit, in J1 Z_i is never decrypted. Every test query is a SYNTHETIC spike-in case on the REAL background (not a real patient query).

**Strict mode (Q47 trade-off run, reported separately from the default run):** `--strict-policy --w-min auto`. A query refused for a τ gets no answer for that τ; all pairs are still evaluated as a TEST of exactness, and the released answers are counted separately (§2, §6).

Script `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py` (sha256 `10fb1464e989b9134f4f44e3e4bbf92a2e3b6ccf15de2c016ea3f2f13171523e`). Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, openfhe-python 1.6.1.0, numpy 2.5.5. Wall time 2051.3 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT", "EAS", "ALL"], "L": [4096, 8192], "plain_modulus": [1032193, 65537], "w_max": 500, "w_min": 1, "strict_policy": true, "k_checks": 3, "extra_taus": [], "force_wrap_demo": false, "keygen_reps": 5, "warmup": 3, "stress_reps": 20, "malicious_reps": 3, "check_ip": true, "seed": 20261206, "version": "v4_strict", "out_dir": null, "w_min_auto": true}`.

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
| JPT | 4096 | 1032193 | Z_primary_tau_1_124_REAL_bg_SYNTHETIC_spikein_pair | 14 |
| JPT | 4096 | 1032193 | gamma_binary_check_valid_query | 20 |
| JPT | 4096 | 1032193 | gamma_binary_check_dense_random_malicious_query | 22 |
| JPT | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| JPT | 4096 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 9 |
| JPT | 4096 | 65537 | fresh_record_vector | 92 |
| JPT | 4096 | 65537 | Z_primary_tau_1_64_REAL_bg_SYNTHETIC_spikein_pair | 19 |
| JPT | 4096 | 65537 | gamma_binary_check_valid_query | 23 |
| JPT | 4096 | 65537 | gamma_binary_check_dense_random_malicious_query | 24 |
| JPT | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 20 |
| JPT | 4096 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 17 |
| JPT | 8192 | 1032193 | fresh_record_vector | 88 |
| JPT | 8192 | 1032193 | Z_primary_tau_1_219_REAL_bg_SYNTHETIC_spikein_pair | 13 |
| JPT | 8192 | 1032193 | gamma_binary_check_valid_query | 21 |
| JPT | 8192 | 1032193 | gamma_binary_check_dense_random_malicious_query | 19 |
| JPT | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| JPT | 8192 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 10 |
| JPT | 8192 | 65537 | fresh_record_vector | 92 |
| JPT | 8192 | 65537 | Z_primary_tau_1_56_REAL_bg_SYNTHETIC_spikein_pair | 19 |
| JPT | 8192 | 65537 | gamma_binary_check_valid_query | 23 |
| JPT | 8192 | 65537 | gamma_binary_check_dense_random_malicious_query | 23 |
| JPT | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 20 |
| JPT | 8192 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 17 |
| EAS | 4096 | 1032193 | fresh_record_vector | 88 |
| EAS | 4096 | 1032193 | Z_primary_tau_1_45_REAL_bg_SYNTHETIC_spikein_pair | 14 |
| EAS | 4096 | 1032193 | gamma_binary_check_valid_query | 19 |
| EAS | 4096 | 1032193 | gamma_binary_check_dense_random_malicious_query | 20 |
| EAS | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| EAS | 4096 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 10 |
| EAS | 4096 | 65537 | fresh_record_vector | 92 |
| EAS | 4096 | 65537 | Z_primary_tau_1_45_REAL_bg_SYNTHETIC_spikein_pair | 19 |
| EAS | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| EAS | 4096 | 65537 | gamma_binary_check_dense_random_malicious_query | 24 |
| EAS | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 20 |
| EAS | 4096 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |
| EAS | 8192 | 1032193 | fresh_record_vector | 88 |
| EAS | 8192 | 1032193 | Z_primary_tau_1_85_REAL_bg_SYNTHETIC_spikein_pair | 13 |
| EAS | 8192 | 1032193 | gamma_binary_check_valid_query | 20 |
| EAS | 8192 | 1032193 | gamma_binary_check_dense_random_malicious_query | 21 |
| EAS | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 12 |
| EAS | 8192 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 10 |
| EAS | 8192 | 65537 | fresh_record_vector | 92 |
| EAS | 8192 | 65537 | Z_primary_tau_1_66_REAL_bg_SYNTHETIC_spikein_pair | 17 |
| EAS | 8192 | 65537 | gamma_binary_check_valid_query | 25 |
| EAS | 8192 | 65537 | gamma_binary_check_dense_random_malicious_query | 25 |
| EAS | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| EAS | 8192 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |
| ALL | 4096 | 1032193 | fresh_record_vector | 88 |
| ALL | 4096 | 1032193 | Z_primary_tau_1_33_REAL_bg_SYNTHETIC_spikein_pair | 16 |
| ALL | 4096 | 1032193 | gamma_binary_check_valid_query | 21 |
| ALL | 4096 | 1032193 | gamma_binary_check_dense_random_malicious_query | 21 |
| ALL | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 12 |
| ALL | 4096 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 12 |
| ALL | 4096 | 65537 | fresh_record_vector | 92 |
| ALL | 4096 | 65537 | Z_primary_tau_1_33_REAL_bg_SYNTHETIC_spikein_pair | 21 |
| ALL | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| ALL | 4096 | 65537 | gamma_binary_check_dense_random_malicious_query | 25 |
| ALL | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| ALL | 4096 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |
| ALL | 8192 | 1032193 | fresh_record_vector | 88 |
| ALL | 8192 | 1032193 | Z_primary_tau_1_59_REAL_bg_SYNTHETIC_spikein_pair | 14 |
| ALL | 8192 | 1032193 | gamma_binary_check_valid_query | 19 |
| ALL | 8192 | 1032193 | gamma_binary_check_dense_random_malicious_query | 21 |
| ALL | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| ALL | 8192 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 9 |
| ALL | 8192 | 65537 | fresh_record_vector | 92 |
| ALL | 8192 | 65537 | Z_primary_tau_1_59_REAL_bg_SYNTHETIC_spikein_pair | 17 |
| ALL | 8192 | 65537 | gamma_binary_check_valid_query | 26 |
| ALL | 8192 | 65537 | gamma_binary_check_dense_random_malicious_query | 23 |
| ALL | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| ALL | 8192 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |

## 2. Exactness on all seed-0 test pairs (BFV bit vs plaintext I(Z ≥ 0) and vs Fraction J ≥ a/b)

| tier | L | t | τ = a/b | role | pairs | mismatch Z | mismatch bit (Z) | mismatch bit (Fraction) | Z range | BFV TP/FP/FN/TN | = plaintext | released TP/FP/FN/TN (refused = no answer) | refused pairs (positives) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1/124 | operational_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-171, 867] | 62/130/28/290 | True | 0/0/90/420 | 510 (90) |
| JPT | 4096 | 1032193 | 1/125 | representative_Youden_median_over_seeds | 510 | 0 | 0 | 0 | [-171, 875] | 62/136/28/284 | True | 0/0/90/420 | 510 (90) |
| JPT | 4096 | 1032193 | 1/110 | operational_F1_seed0_calibrated (extra); representative_F1_median_over_seeds (extra) | 510 | 0 | 0 | 0 | [-171, 755] | 60/109/30/311 | True | 0/0/90/420 | 510 (90) |
| JPT | 4096 | 1032193 | 1/157 | stress_largest_b_selected (extra) | 510 | 0 | 0 | 0 | [-171, 1131] | 84/233/6/187 | True | 0/0/90/420 | 510 (90) |
| JPT | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-88236, -44376] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-171, 8139] | 84/236/6/184 | True | 0/0/90/420 | 510 (90) |
| JPT | 4096 | 65537 | 1/64 | t65537_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-171, 387] | 40/59/50/361 | True | 34/48/56/372 | 102 (18) |
| JPT | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-5472, -2752] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-171, 403] | 40/64/50/356 | True | 28/41/62/379 | 153 (27) |
| JPT | 8192 | 1032193 | 1/219 | operational_Youden_seed0_calibrated; operational_F1_seed0_calibrated (extra) | 510 | 0 | 0 | 0 | [-310, 3471] | 76/232/14/188 | True | 0/0/90/420 | 510 (90) |
| JPT | 8192 | 1032193 | 1/143 | representative_Youden_median_over_seeds | 510 | 0 | 0 | 0 | [-310, 2179] | 74/203/16/217 | True | 38/106/52/314 | 255 (45) |
| JPT | 8192 | 1032193 | 1/138 | representative_F1_median_over_seeds (extra) | 510 | 0 | 0 | 0 | [-310, 2094] | 64/186/26/234 | True | 40/107/50/313 | 204 (36) |
| JPT | 8192 | 1032193 | 2/297 | stress_largest_b_selected (extra) | 510 | 0 | 0 | 0 | [-620, 4545] | 74/211/16/209 | True | 38/112/52/308 | 255 (45) |
| JPT | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-167185, -97524] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-310, 17309] | 90/334/0/86 | True | 0/0/90/420 | 510 (90) |
| JPT | 8192 | 65537 | 1/56 | t65537_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-310, 700] | 16/44/74/376 | True | 16/44/74/376 | 0 (0) |
| JPT | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-10367, -6048] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-310, 870] | 32/62/58/358 | True | 32/62/58/358 | 0 (0) |
| EAS | 4096 | 1032193 | 1/45 | operational_Youden_seed0_calibrated; representative_F1_median_over_seeds (extra) | 2530 | 0 | 0 | 0 | [-64, 183] | 80/180/10/2260 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 4096 | 1032193 | 1/47 | representative_Youden_median_over_seeds | 2530 | 0 | 0 | 0 | [-64, 193] | 82/188/8/2252 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 4096 | 1032193 | 1/40 | operational_F1_seed0_calibrated (extra) | 2530 | 0 | 0 | 0 | [-64, 158] | 72/158/18/2282 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 4096 | 1032193 | 1/60 | stress_largest_b_selected (extra) | 2530 | 0 | 0 | 0 | [-64, 258] | 86/205/4/2235 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-33024, -7740] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| EAS | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-64, 5123] | 86/206/4/2234 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 4096 | 65537 | 1/45 | t65537_Youden_seed0_calibrated | 2530 | 0 | 0 | 0 | [-64, 183] | 80/180/10/2260 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-2048, -480] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| EAS | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-64, 288] | 86/206/4/2234 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 1032193 | 1/85 | operational_Youden_seed0_calibrated | 2530 | 0 | 0 | 0 | [-119, 678] | 80/317/10/2123 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 1032193 | 1/87 | representative_Youden_median_over_seeds | 2530 | 0 | 0 | 0 | [-119, 696] | 80/325/10/2115 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 1032193 | 2/81 | operational_F1_seed0_calibrated (extra) | 2530 | 0 | 0 | 0 | [-238, 555] | 36/63/54/2377 | True | 6/13/84/2427 | 2024 (72) |
| EAS | 8192 | 1032193 | 1/64 | representative_F1_median_over_seeds (extra) | 2530 | 0 | 0 | 0 | [-119, 489] | 66/226/24/2214 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 1032193 | 1/110 | stress_largest_b_selected (extra) | 2530 | 0 | 0 | 0 | [-119, 903] | 84/371/6/2069 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-61404, -13932] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| EAS | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-119, 9210] | 86/374/4/2066 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 65537 | 1/66 | t65537_Youden_seed0_calibrated; guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-119, 507] | 68/247/22/2193 | True | 0/0/90/2440 | 2530 (90) |
| EAS | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-3808, -864] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| ALL | 4096 | 1032193 | 1/33 | operational_Youden_seed0_calibrated | 12450 | 0 | 0 | 0 | [-59, 273] | 66/654/24/11706 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 4096 | 1032193 | 1/32 | representative_Youden_median_over_seeds | 12450 | 0 | 0 | 0 | [-59, 264] | 64/628/26/11732 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 4096 | 1032193 | 1/29 | operational_F1_seed0_calibrated (extra) | 12450 | 0 | 0 | 0 | [-59, 237] | 58/555/32/11805 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 4096 | 1032193 | 1/16 | representative_F1_median_over_seeds (extra) | 12450 | 0 | 0 | 0 | [-59, 120] | 30/282/60/12078 | True | 3/70/87/12290 | 8715 (63) |
| ALL | 4096 | 1032193 | 1/45 | stress_largest_b_selected (extra) | 12450 | 0 | 0 | 0 | [-59, 381] | 74/886/16/11474 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-30444, 1539] | 0/1/90/12359 | True | 0/1/90/12359 | 0 (0) |
| ALL | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-59, 9273] | 74/916/16/11444 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 4096 | 65537 | 1/33 | t65537_Youden_seed0_calibrated | 12450 | 0 | 0 | 0 | [-59, 273] | 66/654/24/11706 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-1888, 105] | 0/1/90/12359 | True | 0/1/90/12359 | 0 (0) |
| ALL | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-59, 570] | 74/916/16/11444 | True | 0/0/90/12360 | 12450 (90) |
| ALL | 8192 | 1032193 | 1/59 | operational_Youden_seed0_calibrated; representative_Youden_median_over_seeds | 12580 | 0 | 0 | 0 | [-90, 1190] | 70/942/20/11548 | True | 0/0/90/12490 | 12580 (90) |
| ALL | 8192 | 1032193 | 1/17 | operational_F1_seed0_calibrated (extra) | 12580 | 0 | 0 | 0 | [-90, 308] | 16/116/74/12374 | True | 4/45/86/12445 | 7548 (54) |
| ALL | 8192 | 1032193 | 2/45 | representative_F1_median_over_seeds (extra) | 12580 | 0 | 0 | 0 | [-180, 847] | 24/307/66/12183 | True | 5/117/85/12373 | 7548 (54) |
| ALL | 8192 | 1032193 | 1/80 | stress_largest_b_selected (extra) | 12580 | 0 | 0 | 0 | [-90, 1631] | 72/1294/18/11196 | True | 0/0/90/12490 | 12580 (90) |
| ALL | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-46441, 7203] | 0/1/90/12489 | True | 0/1/90/12489 | 0 (0) |
| ALL | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-90, 21644] | 74/1340/16/11150 | True | 0/0/90/12490 | 12580 (90) |
| ALL | 8192 | 65537 | 1/59 | t65537_Youden_seed0_calibrated | 12580 | 0 | 0 | 0 | [-90, 1190] | 70/942/20/11548 | True | 0/0/90/12490 | 12580 (90) |
| ALL | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-2880, 469] | 0/1/90/12489 | True | 0/1/90/12489 | 0 (0) |
| ALL | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-90, 1337] | 70/1051/20/11439 | True | 0/0/90/12490 | 12580 (90) |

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
| 1032193 | 1/16 | pass (locked for this t) | accept | a/b=1/16, w=500: max(1000, 7500) <= (t-1)/2=516096 |
| 1032193 | 1/17 | pass (locked for this t) | accept | a/b=1/17, w=500: max(1000, 8000) <= (t-1)/2=516096 |
| 1032193 | 1/29 | pass (locked for this t) | accept | a/b=1/29, w=500: max(1000, 14000) <= (t-1)/2=516096 |
| 1032193 | 1/32 | pass (locked for this t) | accept | a/b=1/32, w=500: max(1000, 15500) <= (t-1)/2=516096 |
| 1032193 | 1/33 | pass (locked for this t) | accept | a/b=1/33, w=500: max(1000, 16000) <= (t-1)/2=516096 |
| 1032193 | 1/40 | pass (locked for this t) | accept | a/b=1/40, w=500: max(1000, 19500) <= (t-1)/2=516096 |
| 1032193 | 1/45 | pass (locked for this t) | accept | a/b=1/45, w=500: max(1000, 22000) <= (t-1)/2=516096 |
| 1032193 | 1/47 | pass (locked for this t) | accept | a/b=1/47, w=500: max(1000, 23000) <= (t-1)/2=516096 |
| 1032193 | 1/59 | pass (locked for this t) | accept | a/b=1/59, w=500: max(1000, 29000) <= (t-1)/2=516096 |
| 1032193 | 1/60 | pass (locked for this t) | accept | a/b=1/60, w=500: max(1000, 29500) <= (t-1)/2=516096 |
| 1032193 | 1/64 | pass (locked for this t) | accept | a/b=1/64, w=500: max(1000, 31500) <= (t-1)/2=516096 |
| 1032193 | 1/80 | pass (locked for this t) | accept | a/b=1/80, w=500: max(1000, 39500) <= (t-1)/2=516096 |
| 1032193 | 1/85 | pass (locked for this t) | accept | a/b=1/85, w=500: max(1000, 42000) <= (t-1)/2=516096 |
| 1032193 | 1/87 | pass (locked for this t) | accept | a/b=1/87, w=500: max(1000, 43000) <= (t-1)/2=516096 |
| 1032193 | 1/110 | pass (locked for this t) | accept | a/b=1/110, w=500: max(1000, 54500) <= (t-1)/2=516096 |
| 1032193 | 1/124 | pass (locked for this t) | accept | a/b=1/124, w=500: max(1000, 61500) <= (t-1)/2=516096 |
| 1032193 | 1/125 | pass (locked for this t) | accept | a/b=1/125, w=500: max(1000, 62000) <= (t-1)/2=516096 |
| 1032193 | 1/138 | pass (locked for this t) | accept | a/b=1/138, w=500: max(1000, 68500) <= (t-1)/2=516096 |
| 1032193 | 1/143 | pass (locked for this t) | accept | a/b=1/143, w=500: max(1000, 71000) <= (t-1)/2=516096 |
| 1032193 | 1/157 | pass (locked for this t) | accept | a/b=1/157, w=500: max(1000, 78000) <= (t-1)/2=516096 |
| 1032193 | 1/219 | pass (locked for this t) | accept | a/b=1/219, w=500: max(1000, 109000) <= (t-1)/2=516096 |
| 1032193 | 1/1033 | pass (locked for this t) | accept | a/b=1/1033, w=500: max(1000, 516000) <= (t-1)/2=516096 |
| 1032193 | 2/45 | pass (locked for this t) | accept | a/b=2/45, w=500: max(2000, 21500) <= (t-1)/2=516096 |
| 1032193 | 2/81 | pass (locked for this t) | accept | a/b=2/81, w=500: max(2000, 39500) <= (t-1)/2=516096 |
| 1032193 | 2/297 | pass (locked for this t) | accept | a/b=2/297, w=500: max(2000, 147500) <= (t-1)/2=516096 |
| 1032193 | 516/1547 | pass (locked for this t) | accept | a/b=516/1547, w=500: max(516000, 515500) <= (t-1)/2=516096 |
| 1032193 | 1/56 | informational | accept | a/b=1/56, w=500: max(1000, 27500) <= (t-1)/2=516096 |
| 1032193 | 1/66 | informational | accept | a/b=1/66, w=500: max(1000, 32500) <= (t-1)/2=516096 |
| 1032193 | 32/97 | informational | accept | a/b=32/97, w=500: max(32000, 32500) <= (t-1)/2=516096 |
| 1032193 | 517/1549 | REJECT (negative control) | REJECT | a/b=517/1549, w=500: max(517000, 516000) > (t-1)/2=516096 (t=1032193), a-side (2aw) |
| 1032193 | 1/1034 | REJECT (negative control) | REJECT | a/b=1/1034, w=500: max(1000, 516500) > (t-1)/2=516096 (t=1032193), (b-a)w side |
| 1032193 | 2/4 | REJECT (negative control) | REJECT | a/b=2/4: not reduced (gcd=2) |
| 1032193 | 3/2 | REJECT (negative control) | REJECT | a/b=3/2: tau must lie in (0,1] |
| 1032193 | 0/1 | REJECT (negative control) | REJECT | a/b=0/1: a and b must be positive integers |
| 65537 | 1/33 | pass (locked for this t) | accept | a/b=1/33, w=500: max(1000, 16000) <= (t-1)/2=32768 |
| 65537 | 1/45 | pass (locked for this t) | accept | a/b=1/45, w=500: max(1000, 22000) <= (t-1)/2=32768 |
| 65537 | 1/56 | pass (locked for this t) | accept | a/b=1/56, w=500: max(1000, 27500) <= (t-1)/2=32768 |
| 65537 | 1/59 | pass (locked for this t) | accept | a/b=1/59, w=500: max(1000, 29000) <= (t-1)/2=32768 |
| 65537 | 1/64 | pass (locked for this t) | accept | a/b=1/64, w=500: max(1000, 31500) <= (t-1)/2=32768 |
| 65537 | 1/66 | pass (locked for this t) | accept | a/b=1/66, w=500: max(1000, 32500) <= (t-1)/2=32768 |
| 65537 | 32/97 | pass (locked for this t) | accept | a/b=32/97, w=500: max(32000, 32500) <= (t-1)/2=32768 |
| 65537 | 1/124 | informational | REJECT | a/b=1/124, w=500: max(1000, 61500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/125 | informational | REJECT | a/b=1/125, w=500: max(1000, 62000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/110 | informational | REJECT | a/b=1/110, w=500: max(1000, 54500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/157 | informational | REJECT | a/b=1/157, w=500: max(1000, 78000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/219 | informational | REJECT | a/b=1/219, w=500: max(1000, 109000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/143 | informational | REJECT | a/b=1/143, w=500: max(1000, 71000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/138 | informational | REJECT | a/b=1/138, w=500: max(1000, 68500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 2/297 | informational | REJECT | a/b=2/297, w=500: max(2000, 147500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/47 | informational | accept | a/b=1/47, w=500: max(1000, 23000) <= (t-1)/2=32768 |
| 65537 | 1/40 | informational | accept | a/b=1/40, w=500: max(1000, 19500) <= (t-1)/2=32768 |
| 65537 | 1/60 | informational | accept | a/b=1/60, w=500: max(1000, 29500) <= (t-1)/2=32768 |
| 65537 | 1/85 | informational | REJECT | a/b=1/85, w=500: max(1000, 42000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/87 | informational | REJECT | a/b=1/87, w=500: max(1000, 43000) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 2/81 | informational | REJECT | a/b=2/81, w=500: max(2000, 39500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 1/32 | informational | accept | a/b=1/32, w=500: max(1000, 15500) <= (t-1)/2=32768 |
| 65537 | 1/29 | informational | accept | a/b=1/29, w=500: max(1000, 14000) <= (t-1)/2=32768 |
| 65537 | 1/16 | informational | accept | a/b=1/16, w=500: max(1000, 7500) <= (t-1)/2=32768 |
| 65537 | 1/17 | informational | accept | a/b=1/17, w=500: max(1000, 8000) <= (t-1)/2=32768 |
| 65537 | 2/45 | informational | accept | a/b=2/45, w=500: max(2000, 21500) <= (t-1)/2=32768 |
| 65537 | 1/80 | informational | REJECT | a/b=1/80, w=500: max(1000, 39500) > (t-1)/2=32768 (t=65537), (b-a)w side |
| 65537 | 516/1547 | informational | REJECT | a/b=516/1547, w=500: max(516000, 515500) > (t-1)/2=32768 (t=65537), both sides |
| 65537 | 1/1033 | informational | REJECT | a/b=1/1033, w=500: max(1000, 516000) > (t-1)/2=32768 (t=65537), (b-a)w side |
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

w_min = auto (⌊b/a⌋+1 per τ) (value not fixed by @avip; 1 = Guard 1 only), w_max = 500, strict mode a·w_min > b enforced: True. The decision uses the DECRYPTED |q| and γ only.

| tier | L | t | test queries (REAL bg + SYNTHETIC spike-in) | accepted per τ (this run's policy) | decisions = plaintext expectation | |q| exact | γ exact (slot 0 / all n slots) | if strict with w_min = ⌊b/a⌋+1: queries refused per τ |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 10 (|q| 50–82) | 1/124: 0/10; 1/125: 0/10; 1/110: 0/10; 1/157: 0/10; 516/1547: 10/10; 1/1033: 0/10 | True | True | True / True | 1/124: 10/10; 1/125: 10/10; 1/110: 10/10; 1/157: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| JPT | 4096 | 65537 | 10 (|q| 50–82) | 1/64: 8/10; 32/97: 10/10; 1/66: 7/10 | True | True | True / True | 1/64: 2/10; 32/97: 0/10; 1/66: 3/10 |
| JPT | 8192 | 1032193 | 10 (|q| 111–160) | 1/219: 0/10; 1/143: 5/10; 1/138: 6/10; 2/297: 5/10; 516/1547: 10/10; 1/1033: 0/10 | True | True | True / True | 1/219: 10/10; 1/143: 5/10; 1/138: 4/10; 2/297: 5/10; 516/1547: 0/10; 1/1033: 10/10 |
| JPT | 8192 | 65537 | 10 (|q| 111–160) | 1/56: 10/10; 32/97: 10/10; 1/66: 10/10 | True | True | True / True | 1/56: 0/10; 32/97: 0/10; 1/66: 0/10 |
| EAS | 4096 | 1032193 | 10 (|q| 10–31) | 1/45: 0/10; 1/47: 0/10; 1/40: 0/10; 1/60: 0/10; 516/1547: 10/10; 1/1033: 0/10 | True | True | True / True | 1/45: 10/10; 1/47: 10/10; 1/40: 10/10; 1/60: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| EAS | 4096 | 65537 | 10 (|q| 10–31) | 1/45: 0/10; 32/97: 10/10; 1/66: 0/10 | True | True | True / True | 1/45: 10/10; 32/97: 0/10; 1/66: 10/10 |
| EAS | 8192 | 1032193 | 10 (|q| 17–60) | 1/85: 0/10; 1/87: 0/10; 2/81: 2/10; 1/64: 0/10; 1/110: 0/10; 516/1547: 10/10; 1/1033: 0/10 | True | True | True / True | 1/85: 10/10; 1/87: 10/10; 2/81: 8/10; 1/64: 10/10; 1/110: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| EAS | 8192 | 65537 | 10 (|q| 17–60) | 1/66: 0/10; 32/97: 10/10 | True | True | True / True | 1/66: 10/10; 32/97: 0/10 |
| ALL | 4096 | 1032193 | 10 (|q| 5–27) | 1/33: 0/10; 1/32: 0/10; 1/29: 0/10; 1/16: 3/10; 1/45: 0/10; 516/1547: 10/10; 1/1033: 0/10 | True | True | True / True | 1/33: 10/10; 1/32: 10/10; 1/29: 10/10; 1/16: 7/10; 1/45: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| ALL | 4096 | 65537 | 10 (|q| 5–27) | 1/33: 0/10; 32/97: 10/10; 1/66: 0/10 | True | True | True / True | 1/33: 10/10; 32/97: 0/10; 1/66: 10/10 |
| ALL | 8192 | 1032193 | 10 (|q| 7–43) | 1/59: 0/10; 1/17: 4/10; 2/45: 4/10; 1/80: 0/10; 516/1547: 10/10; 1/1033: 0/10 | True | True | True / True | 1/59: 10/10; 1/17: 6/10; 2/45: 6/10; 1/80: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| ALL | 8192 | 65537 | 10 (|q| 7–43) | 1/59: 0/10; 32/97: 10/10; 1/66: 0/10 | True | True | True / True | 1/59: 10/10; 32/97: 0/10; 1/66: 10/10 |

Malicious query kinds (SYNTHETIC): non-binary queries must fail the binary check; binary queries with |q| = 0 or |q| = w_max + 1 pass the binary check (γ = 0) and must be refused on the decrypted |q| (`norm_out_of_range`). γ decrypted must equal the plaintext γ in slot 0 and in all n slots:

| tier | L | t | kind | refused | expected reason present | decrypted |q| | γ exact (slot 0 / all slots) | non-zero γ out of 3 (per rep) |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [-309297] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| JPT | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [7108] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| JPT | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [-90756] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| JPT | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [10272] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [-400906] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [66] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [289752] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [10176] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [287166] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [5858] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [12226] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 8192 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [-9276] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 8192 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |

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

v4 (REV26 M3): `query_encrypt` and `db_encrypt_*` = library MakePackedPlaintext + Encrypt only (also split into `*_encode` and `*_Encrypt_only`); the Python conversion of the slot vector (centre lift + list) is timed apart in `*_python_convert`. `policy_binary_check_*` = library ops only (r drawn signed; its list conversion is `policy_r_python_convert_one`). Warm-up samples (3 per path) are excluded here and kept in the raw timing CSV.

| tier | L | t | query_encrypt | query_python_convert | policy_norm_recompute | policy_binary_check_one | policy_r_python_convert_one | policy_binary_check_k_total | policy_decrypt_norm_and_gamma | evalmult_ct_ct | slot_sum | affine_Z_one_tau | server_eval_per_pair | decrypt_Z_test_only | db_encrypt_vector | db_python_convert_vector | db_encrypt_norm_broadcast | db_python_convert_norm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 4.564 / 4.667 / 4.579 ± 0.058 (10) | 0.15 / 0.152 / 0.15 ± 0.002 (10) | 15.287 / 15.836 / 15.398 ± 0.244 (10) | 25.62 / 26.159 / 25.668 ± 0.247 (30) | 0.193 / 0.199 / 0.17 ± 0.036 (30) | 76.882 / 77.557 / 77.003 ± 0.324 (10) | 2.371 / 2.408 / 2.375 ± 0.026 (10) | 6.964 / 7.172 / 6.983 ± 0.1 (510) | 15.326 / 16.047 / 15.406 ± 0.273 (510) | 0.356 / 0.385 / 0.359 ± 0.016 (510) | 22.644 / 23.556 / 22.749 ± 0.337 (510) | 0.618 / 0.653 / 0.622 ± 0.019 (510) | 4.544 / 4.721 / 4.561 ± 0.075 (52) | 0.14 / 0.149 / 0.144 ± 0.023 (52) | 4.566 / 4.693 / 4.574 ± 0.063 (52) | 0.362 / 0.372 / 0.362 ± 0.008 (52) |
| JPT | 4096 | 65537 | 4.571 / 4.686 / 4.584 ± 0.061 (10) | 0.148 / 0.154 / 0.149 ± 0.003 (10) | 15.251 / 15.353 / 15.256 ± 0.083 (10) | 25.601 / 25.872 / 25.636 ± 0.122 (30) | 0.214 / 0.227 / 0.193 ± 0.037 (30) | 76.802 / 77.401 / 76.908 ± 0.285 (10) | 2.241 / 2.377 / 2.268 ± 0.067 (10) | 6.956 / 7.127 / 6.971 ± 0.089 (510) | 15.263 / 15.616 / 15.3 ± 0.172 (510) | 0.355 / 0.386 / 0.358 ± 0.016 (510) | 22.579 / 23.021 / 22.629 ± 0.224 (510) | 0.584 / 0.615 / 0.587 ± 0.018 (510) | 4.553 / 4.665 / 4.561 ± 0.056 (52) | 0.14 / 0.146 / 0.141 ± 0.007 (52) | 4.533 / 4.638 / 4.548 ± 0.076 (52) | 0.359 / 0.392 / 0.364 ± 0.015 (52) |
| JPT | 8192 | 1032193 | 4.582 / 4.672 / 4.591 ± 0.05 (10) | 0.149 / 0.155 / 0.15 ± 0.004 (10) | 16.509 / 16.653 / 16.518 ± 0.105 (10) | 25.625 / 26.437 / 25.723 ± 0.361 (30) | 0.228 / 0.245 / 0.207 ± 0.039 (30) | 76.993 / 78.208 / 77.168 ± 0.644 (10) | 2.394 / 2.459 / 2.393 ± 0.045 (10) | 6.951 / 7.123 / 6.967 ± 0.098 (510) | 16.541 / 16.961 / 16.59 ± 0.196 (510) | 0.355 / 0.391 / 0.359 ± 0.018 (510) | 23.85 / 24.381 / 23.915 ± 0.255 (510) | 0.614 / 0.654 / 0.619 ± 0.02 (510) | 4.538 / 4.59 / 4.545 ± 0.042 (52) | 0.14 / 0.148 / 0.141 ± 0.003 (52) | 4.545 / 4.692 / 4.564 ± 0.066 (52) | 0.363 / 0.377 / 0.362 ± 0.009 (52) |
| JPT | 8192 | 65537 | 4.575 / 4.686 / 4.597 ± 0.057 (10) | 0.15 / 0.156 / 0.151 ± 0.003 (10) | 16.564 / 17.082 / 16.643 ± 0.241 (10) | 25.616 / 26.098 / 25.675 ± 0.235 (30) | 0.235 / 0.267 / 0.215 ± 0.042 (30) | 76.767 / 78.055 / 77.025 ± 0.586 (10) | 2.243 / 2.453 / 2.282 ± 0.103 (10) | 6.95 / 7.104 / 6.968 ± 0.103 (510) | 16.523 / 16.974 / 16.583 ± 0.233 (510) | 0.356 / 0.4 / 0.361 ± 0.018 (510) | 23.835 / 24.432 / 23.912 ± 0.3 (510) | 0.584 / 0.625 / 0.589 ± 0.021 (510) | 4.557 / 4.752 / 4.565 ± 0.1 (52) | 0.141 / 0.148 / 0.141 ± 0.004 (52) | 4.54 / 4.631 / 4.544 ± 0.059 (52) | 0.36 / 0.38 / 0.362 ± 0.01 (52) |
| EAS | 4096 | 1032193 | 4.568 / 4.643 / 4.567 ± 0.05 (10) | 0.148 / 0.157 / 0.149 ± 0.005 (10) | 15.303 / 15.795 / 15.377 ± 0.228 (10) | 25.596 / 26.358 / 25.718 ± 0.378 (30) | 0.241 / 0.262 / 0.226 ± 0.043 (30) | 76.812 / 78.492 / 77.153 ± 0.711 (10) | 2.383 / 2.431 / 2.384 ± 0.04 (10) | 6.947 / 7.135 / 6.964 ± 0.102 (2530) | 15.272 / 15.677 / 15.324 ± 0.21 (2530) | 0.354 / 0.39 / 0.358 ± 0.017 (2530) | 22.581 / 23.136 / 22.646 ± 0.267 (2530) | 0.616 / 0.65 / 0.62 ± 0.02 (2530) | 4.541 / 4.643 / 4.548 ± 0.057 (254) | 0.139 / 0.147 / 0.14 ± 0.006 (254) | 4.54 / 4.659 / 4.552 ± 0.07 (254) | 0.361 / 0.374 / 0.362 ± 0.015 (254) |
| EAS | 4096 | 65537 | 4.562 / 4.662 / 4.567 ± 0.06 (10) | 0.147 / 0.165 / 0.15 ± 0.01 (10) | 15.249 / 15.485 / 15.259 ± 0.151 (10) | 25.606 / 26.072 / 25.684 ± 0.3 (30) | 0.255 / 0.303 / 0.232 ± 0.052 (30) | 76.841 / 78.134 / 77.052 ± 0.635 (10) | 2.255 / 2.281 / 2.249 ± 0.031 (10) | 6.953 / 7.155 / 6.971 ± 0.107 (2530) | 15.256 / 15.708 / 15.311 ± 0.214 (2530) | 0.354 / 0.392 / 0.358 ± 0.017 (2530) | 22.567 / 23.175 / 22.64 ± 0.276 (2530) | 0.584 / 0.621 / 0.588 ± 0.021 (2530) | 4.551 / 4.724 / 4.571 ± 0.087 (254) | 0.139 / 0.148 / 0.14 ± 0.007 (254) | 4.565 / 4.681 / 4.57 ± 0.062 (254) | 0.361 / 0.387 / 0.363 ± 0.016 (254) |
| EAS | 8192 | 1032193 | 4.591 / 4.732 / 4.596 ± 0.089 (10) | 0.147 / 0.151 / 0.148 ± 0.003 (10) | 16.591 / 17.644 / 16.78 ± 0.461 (10) | 25.689 / 26.35 / 25.739 ± 0.273 (30) | 0.265 / 0.294 / 0.241 ± 0.048 (30) | 77.164 / 77.871 / 77.217 ± 0.412 (10) | 2.38 / 2.431 / 2.383 ± 0.035 (10) | 6.96 / 7.14 / 6.976 ± 0.1 (2530) | 16.536 / 16.979 / 16.589 ± 0.21 (2530) | 0.354 / 0.389 / 0.358 ± 0.018 (2530) | 23.861 / 24.409 / 23.923 ± 0.263 (2530) | 0.615 / 0.652 / 0.619 ± 0.019 (2530) | 4.547 / 4.675 / 4.557 ± 0.068 (254) | 0.139 / 0.146 / 0.14 ± 0.013 (254) | 4.543 / 4.651 / 4.551 ± 0.066 (254) | 0.361 / 0.377 / 0.363 ± 0.016 (254) |
| EAS | 8192 | 65537 | 4.546 / 4.679 / 4.568 ± 0.061 (10) | 0.148 / 0.156 / 0.149 ± 0.004 (10) | 16.486 / 16.514 / 16.453 ± 0.089 (10) | 25.617 / 25.875 / 25.63 ± 0.147 (30) | 0.27 / 0.296 / 0.243 ± 0.049 (30) | 76.86 / 77.143 / 76.89 ± 0.181 (10) | 2.244 / 2.315 / 2.251 ± 0.039 (10) | 6.955 / 7.128 / 6.969 ± 0.094 (2530) | 16.487 / 16.933 / 16.539 ± 0.199 (2530) | 0.354 / 0.388 / 0.358 ± 0.017 (2530) | 23.806 / 24.337 / 23.866 ± 0.247 (2530) | 0.583 / 0.616 / 0.587 ± 0.019 (2530) | 4.541 / 4.666 / 4.552 ± 0.064 (254) | 0.139 / 0.147 / 0.14 ± 0.007 (254) | 4.543 / 4.67 / 4.551 ± 0.065 (254) | 0.36 / 0.376 / 0.362 ± 0.013 (254) |
| ALL | 4096 | 1032193 | 4.575 / 4.791 / 4.596 ± 0.131 (10) | 0.147 / 0.15 / 0.147 ± 0.002 (10) | 15.202 / 15.566 / 15.269 ± 0.215 (10) | 25.657 / 26.141 / 25.706 ± 0.207 (30) | 0.269 / 0.32 / 0.248 ± 0.051 (30) | 77.118 / 77.543 / 77.117 ± 0.302 (10) | 2.384 / 2.475 / 2.392 ± 0.056 (10) | 6.966 / 7.16 / 6.982 ± 0.106 (12450) | 15.268 / 15.714 / 15.323 ± 0.226 (12450) | 0.353 / 0.393 / 0.358 ± 0.02 (12450) | 22.595 / 23.154 / 22.662 ± 0.288 (12450) | 0.615 / 0.656 / 0.62 ± 0.022 (12450) | 4.553 / 4.692 / 4.564 ± 0.073 (1246) | 0.139 / 0.15 / 0.141 ± 0.007 (1246) | 4.554 / 4.716 / 4.569 ± 0.086 (1246) | 0.362 / 0.39 / 0.364 ± 0.016 (1246) |
| ALL | 4096 | 65537 | 4.571 / 4.799 / 4.612 ± 0.117 (10) | 0.148 / 0.157 / 0.149 ± 0.006 (10) | 15.204 / 15.943 / 15.295 ± 0.382 (10) | 25.602 / 26.321 / 25.701 ± 0.33 (30) | 0.261 / 0.285 / 0.238 ± 0.045 (30) | 76.847 / 78.159 / 77.102 ± 0.67 (10) | 2.261 / 2.309 / 2.252 ± 0.044 (10) | 6.931 / 7.105 / 6.946 ± 0.099 (12450) | 15.218 / 15.617 / 15.258 ± 0.191 (12450) | 0.352 / 0.388 / 0.355 ± 0.018 (12450) | 22.504 / 23.017 / 22.559 ± 0.248 (12450) | 0.581 / 0.616 / 0.585 ± 0.019 (12450) | 4.534 / 4.661 / 4.548 ± 0.067 (1246) | 0.139 / 0.147 / 0.14 ± 0.007 (1246) | 4.533 / 4.673 / 4.548 ± 0.073 (1246) | 0.361 / 0.379 / 0.362 ± 0.013 (1246) |
| ALL | 8192 | 1032193 | 4.552 / 4.727 / 4.58 ± 0.085 (10) | 0.148 / 0.171 / 0.152 ± 0.013 (10) | 16.537 / 16.656 / 16.515 ± 0.118 (10) | 25.492 / 26.154 / 25.571 ± 0.261 (30) | 0.261 / 0.281 / 0.237 ± 0.045 (30) | 76.538 / 77.539 / 76.714 ± 0.546 (10) | 2.365 / 2.574 / 2.417 ± 0.093 (10) | 6.94 / 7.127 / 6.959 ± 0.141 (12580) | 16.462 / 16.922 / 16.522 ± 0.305 (12580) | 0.35 / 0.386 / 0.354 ± 0.019 (12580) | 23.761 / 24.349 / 23.834 ± 0.406 (12580) | 0.613 / 0.648 / 0.617 ± 0.02 (12580) | 4.536 / 4.661 / 4.549 ± 0.069 (1259) | 0.139 / 0.149 / 0.14 ± 0.009 (1259) | 4.531 / 4.669 / 4.546 ± 0.073 (1259) | 0.36 / 0.382 / 0.362 ± 0.012 (1259) |
| ALL | 8192 | 65537 | 4.539 / 4.601 / 4.555 ± 0.035 (10) | 0.148 / 0.153 / 0.148 ± 0.003 (10) | 16.361 / 16.569 / 16.4 ± 0.102 (10) | 25.456 / 25.811 / 25.508 ± 0.167 (30) | 0.261 / 0.278 / 0.237 ± 0.045 (30) | 76.449 / 77.071 / 76.524 ± 0.375 (10) | 2.237 / 2.28 / 2.237 ± 0.027 (10) | 6.939 / 7.17 / 6.959 ± 0.115 (12580) | 16.473 / 16.935 / 16.531 ± 0.229 (12580) | 0.352 / 0.391 / 0.356 ± 0.02 (12580) | 23.773 / 24.387 / 23.846 ± 0.297 (12580) | 0.582 / 0.618 / 0.586 ± 0.022 (12580) | 4.537 / 4.702 / 4.554 ± 0.086 (1259) | 0.138 / 0.147 / 0.14 ± 0.009 (1259) | 4.534 / 4.714 / 4.552 ± 0.09 (1259) | 0.359 / 0.385 / 0.362 ± 0.014 (1259) |

Key generation (median over repetitions after one warm-up):

| tier | L | t | pk/sk | relin key | 12 rotation keys | row-swap key |
|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1.84 | 2.675 | 31.046 | 2.666 |
| JPT | 4096 | 65537 | 1.811 | 2.603 | 30.691 | 2.64 |
| JPT | 8192 | 1032193 | 1.816 | 2.585 | 30.589 | 2.602 |
| JPT | 8192 | 65537 | 1.816 | 2.594 | 30.738 | 2.637 |
| EAS | 4096 | 1032193 | 1.813 | 2.593 | 30.654 | 2.629 |
| EAS | 4096 | 65537 | 1.822 | 2.602 | 30.794 | 2.628 |
| EAS | 8192 | 1032193 | 1.822 | 2.596 | 30.768 | 2.661 |
| EAS | 8192 | 65537 | 1.813 | 2.591 | 30.582 | 2.632 |
| ALL | 4096 | 1032193 | 1.82 | 2.595 | 30.784 | 2.643 |
| ALL | 4096 | 65537 | 1.809 | 2.58 | 30.571 | 2.614 |
| ALL | 8192 | 1032193 | 1.769 | 2.589 | 30.515 | 2.614 |
| ALL | 8192 | 65537 | 1.81 | 2.566 | 30.658 | 2.601 |

Online time per query from the medians = query encryption + |q| recompute + k binary checks + key-holder policy decryption + N × server_eval_per_pair (Z decryption by the key holder listed separately):

| tier | L | t | N | online (ms) | + N × decrypt Z (ms) |
|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 51 (N_test_records_per_query_median) | 1253.9 | 31.5 |
| JPT | 4096 | 1032193 | 104 (N_tier_rows) | 2454.1 | 64.3 |
| JPT | 4096 | 65537 | 51 (N_test_records_per_query_median) | 1250.4 | 29.8 |
| JPT | 4096 | 65537 | 104 (N_tier_rows) | 2447.1 | 60.7 |
| JPT | 8192 | 1032193 | 51 (N_test_records_per_query_median) | 1316.8 | 31.3 |
| JPT | 8192 | 1032193 | 104 (N_tier_rows) | 2580.9 | 63.9 |
| JPT | 8192 | 65537 | 51 (N_test_records_per_query_median) | 1315.7 | 29.8 |
| JPT | 8192 | 65537 | 104 (N_tier_rows) | 2579.0 | 60.7 |
| EAS | 4096 | 1032193 | 253 (N_test_records_per_query_median) | 5812.1 | 155.8 |
| EAS | 4096 | 1032193 | 504 (N_tier_rows) | 11479.9 | 310.5 |
| EAS | 4096 | 65537 | 253 (N_test_records_per_query_median) | 5808.4 | 147.8 |
| EAS | 4096 | 65537 | 504 (N_tier_rows) | 11472.7 | 294.3 |
| EAS | 8192 | 1032193 | 253 (N_test_records_per_query_median) | 6137.6 | 155.6 |
| EAS | 8192 | 1032193 | 504 (N_tier_rows) | 12126.7 | 310.0 |
| EAS | 8192 | 65537 | 253 (N_test_records_per_query_median) | 6123.1 | 147.5 |
| EAS | 8192 | 65537 | 504 (N_tier_rows) | 12098.4 | 293.8 |
| ALL | 4096 | 1032193 | 1245 (N_test_records_per_query_median) | 28230.1 | 765.7 |
| ALL | 4096 | 1032193 | 2478 (N_tier_rows) | 56089.7 | 1524.0 |
| ALL | 4096 | 65537 | 1245 (N_test_records_per_query_median) | 28116.4 | 723.3 |
| ALL | 4096 | 65537 | 2478 (N_tier_rows) | 55863.8 | 1439.7 |
| ALL | 8192 | 1032193 | 1258 (N_test_records_per_query_median) | 29991.3 | 771.2 |
| ALL | 8192 | 1032193 | 2503 (N_tier_rows) | 59573.8 | 1534.3 |
| ALL | 8192 | 65537 | 1258 (N_test_records_per_query_median) | 30006.0 | 732.2 |
| ALL | 8192 | 65537 | 2503 (N_tier_rows) | 59603.4 | 1456.7 |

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

Machine: Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs (affinity 6), governor powersave, max 4100000 kHz; RAM total 31.2 GiB, available at start 11.6 GiB; swap 8.0 GiB total, 0.00 GiB free at start; loadavg ['1.79', '1.75', '1.66']. Linux-7.0.0-43-generic-x86_64-with-glibc2.39; Python 3.12.3; openfhe-python 1.6.1.0; numpy 2.5.5; OMP_NUM_THREADS=1.

| tier | L | t | wall (s) | process CPU (s) | peak RSS this config (MiB) | swap free start→end (GiB) | MemAvailable start→end (GiB) | loadavg1 start→end |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 34.3 | 34.3 | 479 | 0.00→0.00 | 11.6→11.6 | 1.79→1.76 |
| JPT | 4096 | 65537 | 32.0 | 32.0 | 479 | 0.00→0.00 | 11.6→11.7 | 1.76→1.74 |
| JPT | 8192 | 1032193 | 34.9 | 34.9 | 479 | 0.00→0.00 | 11.7→11.6 | 1.74→1.87 |
| JPT | 8192 | 65537 | 32.7 | 32.7 | 479 | 0.00→0.00 | 11.6→11.6 | 1.87→1.86 |
| EAS | 4096 | 1032193 | 95.1 | 95.1 | 479 | 0.00→0.00 | 11.6→11.6 | 1.86→1.69 |
| EAS | 4096 | 65537 | 86.5 | 86.5 | 479 | 0.00→0.00 | 11.6→11.6 | 1.69→1.91 |
| EAS | 8192 | 1032193 | 101.6 | 101.5 | 479 | 0.00→0.00 | 11.6→11.7 | 1.91→1.71 |
| EAS | 8192 | 65537 | 86.7 | 86.7 | 479 | 0.00→0.00 | 11.7→11.6 | 1.71→1.63 |
| ALL | 4096 | 1032193 | 407.7 | 407.3 | 479 | 0.00→0.00 | 11.6→11.6 | 1.63→1.73 |
| ALL | 4096 | 65537 | 352.7 | 352.5 | 479 | 0.00→0.00 | 11.6→11.6 | 1.73→1.57 |
| ALL | 8192 | 1032193 | 413.7 | 413.4 | 479 | 0.00→0.00 | 11.6→11.6 | 1.57→1.62 |
| ALL | 8192 | 65537 | 373.2 | 372.6 | 479 | 0.00→0.00 | 11.6→11.6 | 1.62→1.51 |

Whole run: wall 2051.3 s, process CPU 2049.5 s, ru_maxrss 478 MiB, major page faults 11, involuntary context switches 117025. All inputs are loaded before the first configuration, so the per-config peak RSS includes every tier's matrices.

Raw data (gzip CSV, streamed during the run; columns in the JSON `raw_files`):

- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_strict_2026-12-06_raw_timing.csv.gz`: 824088 rows, 7266887 bytes, sha256 `269f029274ec0c6af1346154427ddbd6ea2d2cdc64c665f1842ddfd9ef9a1c1e`
- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_strict_2026-12-06_raw_pairs.csv.gz`: 292440 rows, 1761719 bytes, sha256 `d40df21a18cc426abd0e4497424c15a7b4e104742cd8006ca20544aafb52db2b`
- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_strict_2026-12-06_raw_synthetic.csv.gz`: 1413 rows, 10027 bytes, sha256 `f08942005e5de1c15c8dbce1c16eaa64f0cf029e76f9fab62bfd06edd3662f96`

## 10. Limitations (written, not claimed closed)

- Single key (C1): the key holder decrypts Z_i for every record and |q|, so it learns c_i = (Z_i + a(|q| + |x_i|))/(a+b) for all i and |q| (also as max_i(−Z_i/a − |x_i|)); on binary, sparse queries zero-row peeling recovers much of q (CLAUDE.md §7 2026-12-01, SYNTHETIC reviewer numbers). Closed only in J1 (3-of-3 + Enc2Share + MPC).
- q stays hidden from the key holder only if the cloud does not forward [[q]] (cloud ⟂ key holder); the r of the binary check must be chosen after [[q]] by a party not colluding with the clinician. Here r comes from a seeded generator (reproducibility); a deployment needs fresh CSPRNG coins.
- No slot masking in C1 (all used slots of [[Z]] hold copies of Z). J1 must mask all of R_t before Enc2Share.
- The binary check validates the VALUES of q only, not the ciphertext form (IND-CPA^D, malformed noise: Cheon et al. CCS 2024, Checri et al. CRYPTO 2024) — not addressed.
- Query budget B and authentication are not implemented here (counter at the key holder; assumption).
- Machine conditions (recorded automatically, §9b): CPU governor `powersave` (frequency scaling not pinned), swap 0.00 of 8.0 GiB free at start (swap filled by OTHER processes), MemAvailable 11.6 GiB, loadavg ['1.79', '1.75', '1.66']; this process: major page faults 11, CPU/wall 2049.5/2051.3 s. Latencies are single-thread numbers on a shared desktop, not a dedicated benchmark machine; a final C1 table should be re-measured on an idle machine with a fixed governor.
- Out of scope, noted only: older WP2 P6 scripts (`scripts/sandbox/fhe_genomic_sandbox.py`, `experiments/scripts/jaccard_edge_and_range_check.py`) still hold the older Guard-2 claim/form (REV26 m6); they are not used by WP4.

## 11. Automatic checks (all feed the exit code)

- selftests_all_rejected: PASS
- guard2_negative_controls_rejected: PASS
- guard2_locked_taus_pass: PASS
- inputs_unchanged: PASS
- real_background_identical_to_wp1b: PASS
- raw_pairs_rows_equal_pair_x_tau_evaluations: PASS
- raw_timing_has_one_eval_sample_per_evaluated_pair: PASS
- at_least_one_config_evaluated: PASS
- all_pairs_evaluated: PASS
- boundary_Z_tests_exact: PASS
- edge_boundary_all_reps_exact: PASS
- encrypted_norm_out_of_range_tested: PASS
- ip_exact: PASS
- layout_ok: PASS
- malicious_queries_refused_for_the_expected_reason_with_exact_gamma: PASS
- noise_probe_step0_exact_and_positive: PASS
- retrieval_TP_FP_FN_TN_identical: PASS
- retrieval_matches_wp4a_seed0_csv: PASS
- row_swap_control_ok: PASS
- test_queries_pass_policy_exactly: PASS
- tsv_reference_consistent: PASS
- zero_mismatch_Z_and_bit_all_taus: PASS

Exit code: 0
