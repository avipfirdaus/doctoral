# WP4 — single-key BFV (C1) in OpenFHE — SYNTHETIC_spikein_REAL_bg (v4, 2026-12-07)

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC edge / boundary / malicious test vectors. Controlled benchmark, not clinical data. Z_i is decrypted only as a TEST of exactness; in C1 the key holder releases only the bit, in J1 Z_i is never decrypted. Every test query is a SYNTHETIC spike-in case on the REAL background (not a real patient query).

Script `experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py` (sha256 `10fb1464e989b9134f4f44e3e4bbf92a2e3b6ccf15de2c016ea3f2f13171523e`). Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, openfhe-python 1.6.1.0, numpy 2.5.5. Wall time 2058.2 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT", "EAS", "ALL"], "L": [4096, 8192], "plain_modulus": [1032193, 65537], "w_max": 500, "w_min": 1, "strict_policy": false, "k_checks": 3, "extra_taus": [], "force_wrap_demo": true, "keygen_reps": 5, "warmup": 3, "stress_reps": 20, "malicious_reps": 3, "check_ip": true, "seed": 20261206, "version": "v4", "out_dir": "experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07", "w_min_auto": false}`.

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
| JPT | 4096 | 1032193 | gamma_binary_check_dense_random_malicious_query | 21 |
| JPT | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| JPT | 4096 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 10 |
| JPT | 4096 | 65537 | fresh_record_vector | 92 |
| JPT | 4096 | 65537 | Z_primary_tau_1_64_REAL_bg_SYNTHETIC_spikein_pair | 17 |
| JPT | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| JPT | 4096 | 65537 | gamma_binary_check_dense_random_malicious_query | 26 |
| JPT | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| JPT | 4096 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 19 |
| JPT | 8192 | 1032193 | fresh_record_vector | 88 |
| JPT | 8192 | 1032193 | Z_primary_tau_1_219_REAL_bg_SYNTHETIC_spikein_pair | 13 |
| JPT | 8192 | 1032193 | gamma_binary_check_valid_query | 22 |
| JPT | 8192 | 1032193 | gamma_binary_check_dense_random_malicious_query | 22 |
| JPT | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| JPT | 8192 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 10 |
| JPT | 8192 | 65537 | fresh_record_vector | 92 |
| JPT | 8192 | 65537 | Z_primary_tau_1_56_REAL_bg_SYNTHETIC_spikein_pair | 19 |
| JPT | 8192 | 65537 | gamma_binary_check_valid_query | 26 |
| JPT | 8192 | 65537 | gamma_binary_check_dense_random_malicious_query | 23 |
| JPT | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| JPT | 8192 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |
| EAS | 4096 | 1032193 | fresh_record_vector | 88 |
| EAS | 4096 | 1032193 | Z_primary_tau_1_45_REAL_bg_SYNTHETIC_spikein_pair | 15 |
| EAS | 4096 | 1032193 | gamma_binary_check_valid_query | 19 |
| EAS | 4096 | 1032193 | gamma_binary_check_dense_random_malicious_query | 20 |
| EAS | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| EAS | 4096 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 10 |
| EAS | 4096 | 65537 | fresh_record_vector | 92 |
| EAS | 4096 | 65537 | Z_primary_tau_1_45_REAL_bg_SYNTHETIC_spikein_pair | 21 |
| EAS | 4096 | 65537 | gamma_binary_check_valid_query | 26 |
| EAS | 4096 | 65537 | gamma_binary_check_dense_random_malicious_query | 24 |
| EAS | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 19 |
| EAS | 4096 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |
| EAS | 8192 | 1032193 | fresh_record_vector | 88 |
| EAS | 8192 | 1032193 | Z_primary_tau_1_85_REAL_bg_SYNTHETIC_spikein_pair | 14 |
| EAS | 8192 | 1032193 | gamma_binary_check_valid_query | 21 |
| EAS | 8192 | 1032193 | gamma_binary_check_dense_random_malicious_query | 21 |
| EAS | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| EAS | 8192 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 11 |
| EAS | 8192 | 65537 | fresh_record_vector | 92 |
| EAS | 8192 | 65537 | Z_primary_tau_1_66_REAL_bg_SYNTHETIC_spikein_pair | 19 |
| EAS | 8192 | 65537 | gamma_binary_check_valid_query | 23 |
| EAS | 8192 | 65537 | gamma_binary_check_dense_random_malicious_query | 25 |
| EAS | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| EAS | 8192 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 17 |
| ALL | 4096 | 1032193 | fresh_record_vector | 88 |
| ALL | 4096 | 1032193 | Z_primary_tau_1_33_REAL_bg_SYNTHETIC_spikein_pair | 16 |
| ALL | 4096 | 1032193 | gamma_binary_check_valid_query | 22 |
| ALL | 4096 | 1032193 | gamma_binary_check_dense_random_malicious_query | 20 |
| ALL | 4096 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 11 |
| ALL | 4096 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 12 |
| ALL | 4096 | 65537 | fresh_record_vector | 92 |
| ALL | 4096 | 65537 | Z_primary_tau_1_33_REAL_bg_SYNTHETIC_spikein_pair | 19 |
| ALL | 4096 | 65537 | gamma_binary_check_valid_query | 24 |
| ALL | 4096 | 65537 | gamma_binary_check_dense_random_malicious_query | 24 |
| ALL | 4096 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| ALL | 4096 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 18 |
| ALL | 8192 | 1032193 | fresh_record_vector | 88 |
| ALL | 8192 | 1032193 | Z_primary_tau_1_59_REAL_bg_SYNTHETIC_spikein_pair | 13 |
| ALL | 8192 | 1032193 | gamma_binary_check_valid_query | 19 |
| ALL | 8192 | 1032193 | gamma_binary_check_dense_random_malicious_query | 19 |
| ALL | 8192 | 1032193 | Z_edge_identical_500_tau_1_1033_SYNTHETIC | 10 |
| ALL | 8192 | 1032193 | Z_edge_disjoint_500_500_tau_516_1547_SYNTHETIC | 8 |
| ALL | 8192 | 65537 | fresh_record_vector | 92 |
| ALL | 8192 | 65537 | Z_primary_tau_1_59_REAL_bg_SYNTHETIC_spikein_pair | 17 |
| ALL | 8192 | 65537 | gamma_binary_check_valid_query | 26 |
| ALL | 8192 | 65537 | gamma_binary_check_dense_random_malicious_query | 25 |
| ALL | 8192 | 65537 | Z_edge_identical_500_tau_1_66_SYNTHETIC | 18 |
| ALL | 8192 | 65537 | Z_edge_disjoint_500_500_tau_32_97_SYNTHETIC | 20 |

## 2. Exactness on all seed-0 test pairs (BFV bit vs plaintext I(Z ≥ 0) and vs Fraction J ≥ a/b)

| tier | L | t | τ = a/b | role | pairs | mismatch Z | mismatch bit (Z) | mismatch bit (Fraction) | Z range | BFV TP/FP/FN/TN | = plaintext | released TP/FP/FN/TN (refused = no answer) | refused pairs (positives) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1/124 | operational_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-171, 867] | 62/130/28/290 | True | 62/130/28/290 | 0 (0) |
| JPT | 4096 | 1032193 | 1/125 | representative_Youden_median_over_seeds | 510 | 0 | 0 | 0 | [-171, 875] | 62/136/28/284 | True | 62/136/28/284 | 0 (0) |
| JPT | 4096 | 1032193 | 1/110 | operational_F1_seed0_calibrated (extra); representative_F1_median_over_seeds (extra) | 510 | 0 | 0 | 0 | [-171, 755] | 60/109/30/311 | True | 60/109/30/311 | 0 (0) |
| JPT | 4096 | 1032193 | 1/157 | stress_largest_b_selected (extra) | 510 | 0 | 0 | 0 | [-171, 1131] | 84/233/6/187 | True | 84/233/6/187 | 0 (0) |
| JPT | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-88236, -44376] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-171, 8139] | 84/236/6/184 | True | 84/236/6/184 | 0 (0) |
| JPT | 4096 | 65537 | 1/64 | t65537_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-171, 387] | 40/59/50/361 | True | 40/59/50/361 | 0 (0) |
| JPT | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-5472, -2752] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-171, 403] | 40/64/50/356 | True | 40/64/50/356 | 0 (0) |
| JPT | 8192 | 1032193 | 1/219 | operational_Youden_seed0_calibrated; operational_F1_seed0_calibrated (extra) | 510 | 0 | 0 | 0 | [-310, 3471] | 76/232/14/188 | True | 76/232/14/188 | 0 (0) |
| JPT | 8192 | 1032193 | 1/143 | representative_Youden_median_over_seeds | 510 | 0 | 0 | 0 | [-310, 2179] | 74/203/16/217 | True | 74/203/16/217 | 0 (0) |
| JPT | 8192 | 1032193 | 1/138 | representative_F1_median_over_seeds (extra) | 510 | 0 | 0 | 0 | [-310, 2094] | 64/186/26/234 | True | 64/186/26/234 | 0 (0) |
| JPT | 8192 | 1032193 | 2/297 | stress_largest_b_selected (extra) | 510 | 0 | 0 | 0 | [-620, 4545] | 74/211/16/209 | True | 74/211/16/209 | 0 (0) |
| JPT | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-167185, -97524] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-310, 17309] | 90/334/0/86 | True | 90/334/0/86 | 0 (0) |
| JPT | 8192 | 65537 | 1/56 | t65537_Youden_seed0_calibrated | 510 | 0 | 0 | 0 | [-310, 700] | 16/44/74/376 | True | 16/44/74/376 | 0 (0) |
| JPT | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-10367, -6048] | 0/0/90/420 | True | 0/0/90/420 | 0 (0) |
| JPT | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 510 | 0 | 0 | 0 | [-310, 870] | 32/62/58/358 | True | 32/62/58/358 | 0 (0) |
| EAS | 4096 | 1032193 | 1/45 | operational_Youden_seed0_calibrated; representative_F1_median_over_seeds (extra) | 2530 | 0 | 0 | 0 | [-64, 183] | 80/180/10/2260 | True | 80/180/10/2260 | 0 (0) |
| EAS | 4096 | 1032193 | 1/47 | representative_Youden_median_over_seeds | 2530 | 0 | 0 | 0 | [-64, 193] | 82/188/8/2252 | True | 82/188/8/2252 | 0 (0) |
| EAS | 4096 | 1032193 | 1/40 | operational_F1_seed0_calibrated (extra) | 2530 | 0 | 0 | 0 | [-64, 158] | 72/158/18/2282 | True | 72/158/18/2282 | 0 (0) |
| EAS | 4096 | 1032193 | 1/60 | stress_largest_b_selected (extra) | 2530 | 0 | 0 | 0 | [-64, 258] | 86/205/4/2235 | True | 86/205/4/2235 | 0 (0) |
| EAS | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-33024, -7740] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| EAS | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-64, 5123] | 86/206/4/2234 | True | 86/206/4/2234 | 0 (0) |
| EAS | 4096 | 65537 | 1/45 | t65537_Youden_seed0_calibrated | 2530 | 0 | 0 | 0 | [-64, 183] | 80/180/10/2260 | True | 80/180/10/2260 | 0 (0) |
| EAS | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-2048, -480] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| EAS | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-64, 288] | 86/206/4/2234 | True | 86/206/4/2234 | 0 (0) |
| EAS | 8192 | 1032193 | 1/85 | operational_Youden_seed0_calibrated | 2530 | 0 | 0 | 0 | [-119, 678] | 80/317/10/2123 | True | 80/317/10/2123 | 0 (0) |
| EAS | 8192 | 1032193 | 1/87 | representative_Youden_median_over_seeds | 2530 | 0 | 0 | 0 | [-119, 696] | 80/325/10/2115 | True | 80/325/10/2115 | 0 (0) |
| EAS | 8192 | 1032193 | 2/81 | operational_F1_seed0_calibrated (extra) | 2530 | 0 | 0 | 0 | [-238, 555] | 36/63/54/2377 | True | 36/63/54/2377 | 0 (0) |
| EAS | 8192 | 1032193 | 1/64 | representative_F1_median_over_seeds (extra) | 2530 | 0 | 0 | 0 | [-119, 489] | 66/226/24/2214 | True | 66/226/24/2214 | 0 (0) |
| EAS | 8192 | 1032193 | 1/110 | stress_largest_b_selected (extra) | 2530 | 0 | 0 | 0 | [-119, 903] | 84/371/6/2069 | True | 84/371/6/2069 | 0 (0) |
| EAS | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-61404, -13932] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| EAS | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-119, 9210] | 86/374/4/2066 | True | 86/374/4/2066 | 0 (0) |
| EAS | 8192 | 65537 | 1/66 | t65537_Youden_seed0_calibrated; guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-119, 507] | 68/247/22/2193 | True | 68/247/22/2193 | 0 (0) |
| EAS | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 2530 | 0 | 0 | 0 | [-3808, -864] | 0/0/90/2440 | True | 0/0/90/2440 | 0 (0) |
| ALL | 4096 | 1032193 | 1/33 | operational_Youden_seed0_calibrated | 12450 | 0 | 0 | 0 | [-59, 273] | 66/654/24/11706 | True | 66/654/24/11706 | 0 (0) |
| ALL | 4096 | 1032193 | 1/32 | representative_Youden_median_over_seeds | 12450 | 0 | 0 | 0 | [-59, 264] | 64/628/26/11732 | True | 64/628/26/11732 | 0 (0) |
| ALL | 4096 | 1032193 | 1/29 | operational_F1_seed0_calibrated (extra) | 12450 | 0 | 0 | 0 | [-59, 237] | 58/555/32/11805 | True | 58/555/32/11805 | 0 (0) |
| ALL | 4096 | 1032193 | 1/16 | representative_F1_median_over_seeds (extra) | 12450 | 0 | 0 | 0 | [-59, 120] | 30/282/60/12078 | True | 30/282/60/12078 | 0 (0) |
| ALL | 4096 | 1032193 | 1/45 | stress_largest_b_selected (extra) | 12450 | 0 | 0 | 0 | [-59, 381] | 74/886/16/11474 | True | 74/886/16/11474 | 0 (0) |
| ALL | 4096 | 1032193 | 516/1547 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-30444, 1539] | 0/1/90/12359 | True | 0/1/90/12359 | 0 (0) |
| ALL | 4096 | 1032193 | 1/1033 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-59, 9273] | 74/916/16/11444 | True | 74/916/16/11444 | 0 (0) |
| ALL | 4096 | 65537 | 1/33 | t65537_Youden_seed0_calibrated | 12450 | 0 | 0 | 0 | [-59, 273] | 66/654/24/11706 | True | 66/654/24/11706 | 0 (0) |
| ALL | 4096 | 65537 | 32/97 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-1888, 105] | 0/1/90/12359 | True | 0/1/90/12359 | 0 (0) |
| ALL | 4096 | 65537 | 1/66 | guard2_boundary (must pass) | 12450 | 0 | 0 | 0 | [-59, 570] | 74/916/16/11444 | True | 74/916/16/11444 | 0 (0) |
| ALL | 8192 | 1032193 | 1/59 | operational_Youden_seed0_calibrated; representative_Youden_median_over_seeds | 12580 | 0 | 0 | 0 | [-90, 1190] | 70/942/20/11548 | True | 70/942/20/11548 | 0 (0) |
| ALL | 8192 | 1032193 | 1/17 | operational_F1_seed0_calibrated (extra) | 12580 | 0 | 0 | 0 | [-90, 308] | 16/116/74/12374 | True | 16/116/74/12374 | 0 (0) |
| ALL | 8192 | 1032193 | 2/45 | representative_F1_median_over_seeds (extra) | 12580 | 0 | 0 | 0 | [-180, 847] | 24/307/66/12183 | True | 24/307/66/12183 | 0 (0) |
| ALL | 8192 | 1032193 | 1/80 | stress_largest_b_selected (extra) | 12580 | 0 | 0 | 0 | [-90, 1631] | 72/1294/18/11196 | True | 72/1294/18/11196 | 0 (0) |
| ALL | 8192 | 1032193 | 516/1547 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-46441, 7203] | 0/1/90/12489 | True | 0/1/90/12489 | 0 (0) |
| ALL | 8192 | 1032193 | 1/1033 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-90, 21644] | 74/1340/16/11150 | True | 74/1340/16/11150 | 0 (0) |
| ALL | 8192 | 65537 | 1/59 | t65537_Youden_seed0_calibrated | 12580 | 0 | 0 | 0 | [-90, 1190] | 70/942/20/11548 | True | 70/942/20/11548 | 0 (0) |
| ALL | 8192 | 65537 | 32/97 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-2880, 469] | 0/1/90/12489 | True | 0/1/90/12489 | 0 (0) |
| ALL | 8192 | 65537 | 1/66 | guard2_boundary (must pass) | 12580 | 0 | 0 | 0 | [-90, 1337] | 70/1051/20/11439 | True | 70/1051/20/11439 | 0 (0) |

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

w_min = 1 (value not fixed by @avip; 1 = Guard 1 only), w_max = 500, strict mode a·w_min > b enforced: False. The decision uses the DECRYPTED |q| and γ only.

| tier | L | t | test queries (REAL bg + SYNTHETIC spike-in) | accepted per τ (this run's policy) | decisions = plaintext expectation | |q| exact | γ exact (slot 0 / all n slots) | if strict with w_min = ⌊b/a⌋+1: queries refused per τ |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 10 (|q| 50–82) | 1/124: 10/10; 1/125: 10/10; 1/110: 10/10; 1/157: 10/10; 516/1547: 10/10; 1/1033: 10/10 | True | True | True / True | 1/124: 10/10; 1/125: 10/10; 1/110: 10/10; 1/157: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| JPT | 4096 | 65537 | 10 (|q| 50–82) | 1/64: 10/10; 32/97: 10/10; 1/66: 10/10 | True | True | True / True | 1/64: 2/10; 32/97: 0/10; 1/66: 3/10 |
| JPT | 8192 | 1032193 | 10 (|q| 111–160) | 1/219: 10/10; 1/143: 10/10; 1/138: 10/10; 2/297: 10/10; 516/1547: 10/10; 1/1033: 10/10 | True | True | True / True | 1/219: 10/10; 1/143: 5/10; 1/138: 4/10; 2/297: 5/10; 516/1547: 0/10; 1/1033: 10/10 |
| JPT | 8192 | 65537 | 10 (|q| 111–160) | 1/56: 10/10; 32/97: 10/10; 1/66: 10/10 | True | True | True / True | 1/56: 0/10; 32/97: 0/10; 1/66: 0/10 |
| EAS | 4096 | 1032193 | 10 (|q| 10–31) | 1/45: 10/10; 1/47: 10/10; 1/40: 10/10; 1/60: 10/10; 516/1547: 10/10; 1/1033: 10/10 | True | True | True / True | 1/45: 10/10; 1/47: 10/10; 1/40: 10/10; 1/60: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| EAS | 4096 | 65537 | 10 (|q| 10–31) | 1/45: 10/10; 32/97: 10/10; 1/66: 10/10 | True | True | True / True | 1/45: 10/10; 32/97: 0/10; 1/66: 10/10 |
| EAS | 8192 | 1032193 | 10 (|q| 17–60) | 1/85: 10/10; 1/87: 10/10; 2/81: 10/10; 1/64: 10/10; 1/110: 10/10; 516/1547: 10/10; 1/1033: 10/10 | True | True | True / True | 1/85: 10/10; 1/87: 10/10; 2/81: 8/10; 1/64: 10/10; 1/110: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| EAS | 8192 | 65537 | 10 (|q| 17–60) | 1/66: 10/10; 32/97: 10/10 | True | True | True / True | 1/66: 10/10; 32/97: 0/10 |
| ALL | 4096 | 1032193 | 10 (|q| 5–27) | 1/33: 10/10; 1/32: 10/10; 1/29: 10/10; 1/16: 10/10; 1/45: 10/10; 516/1547: 10/10; 1/1033: 10/10 | True | True | True / True | 1/33: 10/10; 1/32: 10/10; 1/29: 10/10; 1/16: 7/10; 1/45: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| ALL | 4096 | 65537 | 10 (|q| 5–27) | 1/33: 10/10; 32/97: 10/10; 1/66: 10/10 | True | True | True / True | 1/33: 10/10; 32/97: 0/10; 1/66: 10/10 |
| ALL | 8192 | 1032193 | 10 (|q| 7–43) | 1/59: 10/10; 1/17: 10/10; 2/45: 10/10; 1/80: 10/10; 516/1547: 10/10; 1/1033: 10/10 | True | True | True / True | 1/59: 10/10; 1/17: 6/10; 2/45: 6/10; 1/80: 10/10; 516/1547: 0/10; 1/1033: 10/10 |
| ALL | 8192 | 65537 | 10 (|q| 7–43) | 1/59: 10/10; 32/97: 10/10; 1/66: 10/10 | True | True | True / True | 1/59: 10/10; 32/97: 0/10; 1/66: 10/10 |

Malicious query kinds (SYNTHETIC): non-binary queries must fail the binary check; binary queries with |q| = 0 or |q| = w_max + 1 pass the binary check (γ = 0) and must be refused on the decrypted |q| (`norm_out_of_range`). γ decrypted must equal the plaintext γ in slot 0 and in all n slots:

| tier | L | t | kind | refused | expected reason present | decrypted |q| | γ exact (slot 0 / all slots) | non-zero γ out of 3 (per rep) |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [34710] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| JPT | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [18052] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 4096 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| JPT | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [148738] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| JPT | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [-24745] | 3/3 / 3/3 | [3, 3, 3] |
| JPT | 8192 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| JPT | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [76224] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [-2444] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 4096 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [93524] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| EAS | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [30393] | 3/3 / 3/3 | [3, 3, 3] |
| EAS | 8192 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| EAS | 8192 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 4096 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [-190952] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 4096 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | ones_in_slots_ge_L | 3/3 | 3/3 | [60] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | dense_random_Zt | 3/3 | 3/3 | [-16545] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 4096 | 65537 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 65537 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 4096 | 65537 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 8192 | 1032193 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | dense_random_Zt | 3/3 | 3/3 | [-66247] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 1032193 | binary_empty_q_norm_0 | 3/3 | 3/3 | [0] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 8192 | 1032193 | binary_overweight_q_norm_501 | 3/3 | 3/3 | [501] | 3/3 / 3/3 | [0, 0, 0] |
| ALL | 8192 | 1032193 | valid_control_with_signature_columns | 0/1 | 1/1 | [64] | 1/1 / 1/1 | [0] |
| ALL | 8192 | 65537 | non_binary_value_2 | 3/3 | 3/3 | [61] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | negative_value_minus1 | 3/3 | 3/3 | [58] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | ones_in_UNUSED_reserved_slots | 3/3 | 3/3 | [79] | 3/3 / 3/3 | [3, 3, 3] |
| ALL | 8192 | 65537 | dense_random_Zt | 3/3 | 3/3 | [9423] | 3/3 / 3/3 | [3, 3, 3] |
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
| JPT | 4096 | 1032193 | 4.568 / 4.619 / 4.574 ± 0.029 (10) | 0.148 / 0.169 / 0.152 ± 0.01 (10) | 15.309 / 15.753 / 15.385 ± 0.232 (10) | 25.646 / 26.203 / 25.75 ± 0.29 (30) | 0.194 / 0.216 / 0.174 ± 0.037 (30) | 77.28 / 78.12 / 77.25 ± 0.56 (10) | 2.398 / 2.466 / 2.405 ± 0.041 (10) | 6.973 / 7.198 / 6.999 ± 0.131 (510) | 15.31 / 15.858 / 15.379 ± 0.25 (510) | 0.353 / 0.391 / 0.358 ± 0.027 (510) | 22.645 / 23.424 / 22.737 ± 0.354 (510) | 0.617 / 0.657 / 0.623 ± 0.018 (510) | 4.538 / 4.634 / 4.549 ± 0.046 (52) | 0.141 / 0.148 / 0.142 ± 0.003 (52) | 4.558 / 4.652 / 4.565 ± 0.052 (52) | 0.363 / 0.38 / 0.364 ± 0.007 (52) |
| JPT | 4096 | 65537 | 4.574 / 4.593 / 4.571 ± 0.022 (10) | 0.148 / 0.153 / 0.148 ± 0.003 (10) | 15.223 / 15.368 / 15.247 ± 0.072 (10) | 25.591 / 25.765 / 25.608 ± 0.134 (30) | 0.217 / 0.235 / 0.195 ± 0.039 (30) | 76.797 / 77.177 / 76.825 ± 0.23 (10) | 2.233 / 2.304 / 2.244 ± 0.036 (10) | 6.972 / 7.176 / 6.989 ± 0.092 (510) | 15.255 / 15.873 / 15.339 ± 0.247 (510) | 0.352 / 0.392 / 0.358 ± 0.02 (510) | 22.596 / 23.395 / 22.686 ± 0.31 (510) | 0.585 / 0.619 / 0.59 ± 0.017 (510) | 4.552 / 4.671 / 4.561 ± 0.057 (52) | 0.14 / 0.149 / 0.142 ± 0.004 (52) | 4.547 / 4.697 / 4.56 ± 0.066 (52) | 0.363 / 0.379 / 0.364 ± 0.007 (52) |
| JPT | 8192 | 1032193 | 4.579 / 4.632 / 4.578 ± 0.042 (10) | 0.15 / 0.167 / 0.153 ± 0.009 (10) | 16.569 / 16.795 / 16.603 ± 0.128 (10) | 25.639 / 25.838 / 25.658 ± 0.111 (30) | 0.228 / 0.249 / 0.208 ± 0.039 (30) | 76.954 / 77.223 / 76.974 ± 0.186 (10) | 2.377 / 2.49 / 2.394 ± 0.056 (10) | 6.96 / 7.19 / 6.984 ± 0.107 (510) | 16.583 / 17.335 / 16.695 ± 0.313 (510) | 0.356 / 0.398 / 0.361 ± 0.018 (510) | 23.901 / 24.853 / 24.04 ± 0.402 (510) | 0.616 / 0.65 / 0.621 ± 0.017 (510) | 4.54 / 4.713 / 4.582 ± 0.194 (52) | 0.141 / 0.151 / 0.143 ± 0.005 (52) | 4.556 / 4.696 / 4.566 ± 0.068 (52) | 0.365 / 0.376 / 0.365 ± 0.006 (52) |
| JPT | 8192 | 65537 | 4.547 / 4.687 / 4.578 ± 0.065 (10) | 0.149 / 0.153 / 0.15 ± 0.003 (10) | 16.53 / 16.986 / 16.606 ± 0.213 (10) | 25.675 / 26.199 / 25.73 ± 0.194 (30) | 0.238 / 0.257 / 0.216 ± 0.041 (30) | 77.045 / 78.026 / 77.191 ± 0.528 (10) | 2.238 / 2.35 / 2.258 ± 0.05 (10) | 6.94 / 7.088 / 6.957 ± 0.08 (510) | 16.536 / 16.875 / 16.583 ± 0.163 (510) | 0.355 / 0.389 / 0.359 ± 0.015 (510) | 23.843 / 24.328 / 23.898 ± 0.21 (510) | 0.585 / 0.613 / 0.588 ± 0.013 (510) | 4.538 / 4.595 / 4.541 ± 0.034 (52) | 0.141 / 0.147 / 0.142 ± 0.003 (52) | 4.537 / 4.603 / 4.543 ± 0.039 (52) | 0.363 / 0.375 / 0.363 ± 0.007 (52) |
| EAS | 4096 | 1032193 | 4.573 / 4.607 / 4.563 ± 0.039 (10) | 0.148 / 0.153 / 0.148 ± 0.003 (10) | 15.239 / 15.904 / 15.363 ± 0.298 (10) | 25.656 / 26.199 / 25.712 ± 0.21 (30) | 0.245 / 0.257 / 0.221 ± 0.04 (30) | 77.023 / 77.858 / 77.137 ± 0.435 (10) | 2.36 / 2.484 / 2.384 ± 0.055 (10) | 6.947 / 7.097 / 6.96 ± 0.077 (2530) | 15.277 / 15.636 / 15.327 ± 0.402 (2530) | 0.354 / 0.387 / 0.358 ± 0.016 (2530) | 22.584 / 23.051 / 22.645 ± 0.429 (2530) | 0.616 / 0.646 / 0.62 ± 0.017 (2530) | 4.538 / 4.634 / 4.547 ± 0.045 (254) | 0.139 / 0.145 / 0.14 ± 0.005 (254) | 4.541 / 4.652 / 4.553 ± 0.056 (254) | 0.362 / 0.375 / 0.364 ± 0.008 (254) |
| EAS | 4096 | 65537 | 4.558 / 4.642 / 4.572 ± 0.044 (10) | 0.148 / 0.154 / 0.149 ± 0.003 (10) | 15.244 / 15.378 / 15.252 ± 0.082 (10) | 25.613 / 25.98 / 25.646 ± 0.16 (30) | 0.258 / 0.277 / 0.235 ± 0.045 (30) | 76.911 / 77.327 / 76.938 ± 0.247 (10) | 2.24 / 2.346 / 2.254 ± 0.059 (10) | 6.95 / 7.101 / 6.962 ± 0.089 (2530) | 15.254 / 15.586 / 15.294 ± 0.169 (2530) | 0.353 / 0.383 / 0.356 ± 0.016 (2530) | 22.564 / 23.016 / 22.612 ± 0.218 (2530) | 0.584 / 0.613 / 0.587 ± 0.016 (2530) | 4.537 / 4.626 / 4.545 ± 0.046 (254) | 0.139 / 0.145 / 0.14 ± 0.004 (254) | 4.54 / 4.633 / 4.547 ± 0.048 (254) | 0.362 / 0.373 / 0.363 ± 0.006 (254) |
| EAS | 8192 | 1032193 | 4.566 / 4.605 / 4.562 ± 0.028 (10) | 0.148 / 0.154 / 0.149 ± 0.003 (10) | 16.506 / 16.658 / 16.517 ± 0.096 (10) | 25.598 / 26.318 / 25.671 ± 0.261 (30) | 0.265 / 0.283 / 0.242 ± 0.044 (30) | 76.934 / 77.695 / 77.013 ± 0.441 (10) | 2.366 / 2.459 / 2.383 ± 0.048 (10) | 6.946 / 7.076 / 6.956 ± 0.069 (2530) | 16.526 / 16.887 / 16.57 ± 0.171 (2530) | 0.354 / 0.384 / 0.357 ± 0.016 (2530) | 23.833 / 24.265 / 23.883 ± 0.207 (2530) | 0.616 / 0.646 / 0.619 ± 0.015 (2530) | 4.543 / 4.642 / 4.549 ± 0.045 (254) | 0.139 / 0.146 / 0.141 ± 0.011 (254) | 4.539 / 4.624 / 4.546 ± 0.047 (254) | 0.362 / 0.372 / 0.363 ± 0.012 (254) |
| EAS | 8192 | 65537 | 4.549 / 4.592 / 4.554 ± 0.026 (10) | 0.148 / 0.154 / 0.149 ± 0.003 (10) | 16.499 / 16.585 / 16.505 ± 0.06 (10) | 25.608 / 25.863 / 25.656 ± 0.259 (30) | 0.266 / 0.283 / 0.241 ± 0.045 (30) | 76.833 / 77.675 / 76.967 ± 0.446 (10) | 2.224 / 2.298 / 2.24 ± 0.035 (10) | 6.95 / 7.112 / 6.968 ± 0.113 (2530) | 16.507 / 16.966 / 16.582 ± 0.508 (2530) | 0.354 / 0.385 / 0.358 ± 0.044 (2530) | 23.818 / 24.4 / 23.907 ± 0.595 (2530) | 0.584 / 0.614 / 0.588 ± 0.028 (2530) | 4.539 / 4.652 / 4.567 ± 0.297 (254) | 0.139 / 0.146 / 0.14 ± 0.004 (254) | 4.534 / 4.656 / 4.551 ± 0.072 (254) | 0.361 / 0.374 / 0.364 ± 0.033 (254) |
| ALL | 4096 | 1032193 | 4.57 / 4.632 / 4.574 ± 0.036 (10) | 0.147 / 0.151 / 0.148 ± 0.002 (10) | 15.312 / 15.404 / 15.309 ± 0.092 (10) | 25.611 / 26.74 / 25.744 ± 0.383 (30) | 0.272 / 0.287 / 0.244 ± 0.047 (30) | 76.907 / 78.284 / 77.231 ± 0.671 (10) | 2.365 / 2.592 / 2.409 ± 0.098 (10) | 6.932 / 7.076 / 6.946 ± 0.075 (12450) | 15.214 / 15.561 / 15.256 ± 0.176 (12450) | 0.349 / 0.379 / 0.353 ± 0.016 (12450) | 22.503 / 22.935 / 22.555 ± 0.223 (12450) | 0.613 / 0.642 / 0.616 ± 0.014 (12450) | 4.531 / 4.62 / 4.54 ± 0.046 (1246) | 0.139 / 0.146 / 0.14 ± 0.006 (1246) | 4.529 / 4.636 / 4.54 ± 0.057 (1246) | 0.362 / 0.373 / 0.363 ± 0.007 (1246) |
| ALL | 4096 | 65537 | 4.542 / 4.602 / 4.548 ± 0.049 (10) | 0.15 / 0.158 / 0.151 ± 0.005 (10) | 15.164 / 15.487 / 15.22 ± 0.166 (10) | 25.529 / 25.965 / 25.602 ± 0.227 (30) | 0.257 / 0.285 / 0.239 ± 0.042 (30) | 76.656 / 77.581 / 76.807 ± 0.478 (10) | 2.246 / 2.316 / 2.253 ± 0.04 (10) | 6.944 / 7.176 / 6.966 ± 0.101 (12450) | 15.215 / 15.637 / 15.275 ± 0.2 (12450) | 0.349 / 0.38 / 0.353 ± 0.02 (12450) | 22.514 / 23.098 / 22.593 ± 0.267 (12450) | 0.583 / 0.616 / 0.587 ± 0.02 (12450) | 4.532 / 4.689 / 4.548 ± 0.066 (1246) | 0.138 / 0.146 / 0.139 ± 0.007 (1246) | 4.533 / 4.706 / 4.55 ± 0.072 (1246) | 0.362 / 0.374 / 0.363 ± 0.01 (1246) |
| ALL | 8192 | 1032193 | 4.55 / 4.601 / 4.556 ± 0.031 (10) | 0.149 / 0.152 / 0.149 ± 0.003 (10) | 16.572 / 16.689 / 16.56 ± 0.105 (10) | 25.616 / 25.984 / 25.658 ± 0.235 (30) | 0.264 / 0.281 / 0.24 ± 0.047 (30) | 76.877 / 77.775 / 76.974 ± 0.483 (10) | 2.386 / 2.424 / 2.386 ± 0.025 (10) | 6.934 / 7.074 / 6.946 ± 0.078 (12580) | 16.492 / 16.87 / 16.54 ± 0.186 (12580) | 0.353 / 0.384 / 0.357 ± 0.016 (12580) | 23.786 / 24.263 / 23.843 ± 0.235 (12580) | 0.615 / 0.644 / 0.618 ± 0.015 (12580) | 4.533 / 4.619 / 4.542 ± 0.045 (1259) | 0.139 / 0.146 / 0.14 ± 0.004 (1259) | 4.529 / 4.621 / 4.538 ± 0.049 (1259) | 0.362 / 0.374 / 0.363 ± 0.008 (1259) |
| ALL | 8192 | 65537 | 4.575 / 4.586 / 4.561 ± 0.026 (10) | 0.148 / 0.154 / 0.148 ± 0.003 (10) | 16.421 / 16.523 / 16.428 ± 0.058 (10) | 25.494 / 25.756 / 25.519 ± 0.142 (30) | 0.258 / 0.279 / 0.235 ± 0.047 (30) | 76.452 / 77.05 / 76.556 ± 0.317 (10) | 2.248 / 2.27 / 2.243 ± 0.024 (10) | 6.924 / 7.074 / 6.938 ± 0.084 (12580) | 16.445 / 16.83 / 16.491 ± 0.215 (12580) | 0.351 / 0.384 / 0.355 ± 0.017 (12580) | 23.729 / 24.213 / 23.784 ± 0.262 (12580) | 0.583 / 0.614 / 0.587 ± 0.017 (12580) | 4.528 / 4.63 / 4.54 ± 0.057 (1259) | 0.138 / 0.146 / 0.14 ± 0.008 (1259) | 4.527 / 4.627 / 4.537 ± 0.058 (1259) | 0.362 / 0.375 / 0.363 ± 0.009 (1259) |

Key generation (median over repetitions after one warm-up):

| tier | L | t | pk/sk | relin key | 12 rotation keys | row-swap key |
|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 1.791 | 2.597 | 30.688 | 2.625 |
| JPT | 4096 | 65537 | 1.804 | 2.622 | 30.957 | 2.763 |
| JPT | 8192 | 1032193 | 1.792 | 2.603 | 30.69 | 2.643 |
| JPT | 8192 | 65537 | 1.788 | 2.595 | 30.733 | 2.624 |
| EAS | 4096 | 1032193 | 1.789 | 2.59 | 30.787 | 2.624 |
| EAS | 4096 | 65537 | 1.788 | 2.592 | 30.714 | 2.628 |
| EAS | 8192 | 1032193 | 1.784 | 2.58 | 30.601 | 2.624 |
| EAS | 8192 | 65537 | 1.791 | 2.59 | 30.934 | 2.663 |
| ALL | 4096 | 1032193 | 1.785 | 2.586 | 30.779 | 2.628 |
| ALL | 4096 | 65537 | 1.787 | 2.59 | 30.696 | 2.615 |
| ALL | 8192 | 1032193 | 1.79 | 2.592 | 30.613 | 2.618 |
| ALL | 8192 | 65537 | 1.788 | 2.621 | 30.605 | 2.64 |

Online time per query from the medians = query encryption + |q| recompute + k binary checks + key-holder policy decryption + N × server_eval_per_pair (Z decryption by the key holder listed separately):

| tier | L | t | N | online (ms) | + N × decrypt Z (ms) |
|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 51 (N_test_records_per_query_median) | 1254.5 | 31.5 |
| JPT | 4096 | 1032193 | 104 (N_tier_rows) | 2454.6 | 64.2 |
| JPT | 4096 | 65537 | 51 (N_test_records_per_query_median) | 1251.2 | 29.8 |
| JPT | 4096 | 65537 | 104 (N_tier_rows) | 2448.8 | 60.8 |
| JPT | 8192 | 1032193 | 51 (N_test_records_per_query_median) | 1319.4 | 31.4 |
| JPT | 8192 | 1032193 | 104 (N_tier_rows) | 2586.2 | 64.1 |
| JPT | 8192 | 65537 | 51 (N_test_records_per_query_median) | 1316.4 | 29.8 |
| JPT | 8192 | 65537 | 104 (N_tier_rows) | 2580.0 | 60.8 |
| EAS | 4096 | 1032193 | 253 (N_test_records_per_query_median) | 5812.9 | 155.8 |
| EAS | 4096 | 1032193 | 504 (N_tier_rows) | 11481.5 | 310.5 |
| EAS | 4096 | 65537 | 253 (N_test_records_per_query_median) | 5807.6 | 147.8 |
| EAS | 4096 | 65537 | 504 (N_tier_rows) | 11471.2 | 294.3 |
| EAS | 8192 | 1032193 | 253 (N_test_records_per_query_median) | 6130.1 | 155.8 |
| EAS | 8192 | 1032193 | 504 (N_tier_rows) | 12112.2 | 310.5 |
| EAS | 8192 | 65537 | 253 (N_test_records_per_query_median) | 6126.1 | 147.8 |
| EAS | 8192 | 65537 | 504 (N_tier_rows) | 12104.4 | 294.3 |
| ALL | 4096 | 1032193 | 1245 (N_test_records_per_query_median) | 28115.4 | 763.2 |
| ALL | 4096 | 1032193 | 2478 (N_tier_rows) | 55861.6 | 1519.0 |
| ALL | 4096 | 65537 | 1245 (N_test_records_per_query_median) | 28128.5 | 725.8 |
| ALL | 4096 | 65537 | 2478 (N_tier_rows) | 55888.3 | 1444.7 |
| ALL | 8192 | 1032193 | 1258 (N_test_records_per_query_median) | 30023.2 | 773.7 |
| ALL | 8192 | 1032193 | 2503 (N_tier_rows) | 59636.7 | 1539.3 |
| ALL | 8192 | 65537 | 1258 (N_test_records_per_query_median) | 29950.8 | 733.4 |
| ALL | 8192 | 65537 | 2503 (N_tier_rows) | 59493.4 | 1459.2 |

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

Machine: Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs (affinity 6), governor powersave, max 4100000 kHz; RAM total 31.2 GiB, available at start 19.6 GiB; swap 8.0 GiB total, 6.64 GiB free at start; loadavg ['0.81', '0.80', '0.83']. Linux-7.0.0-43-generic-x86_64-with-glibc2.39; Python 3.12.3; openfhe-python 1.6.1.0; numpy 2.5.5; OMP_NUM_THREADS=1.

| tier | L | t | wall (s) | process CPU (s) | peak RSS this config (MiB) | swap free start→end (GiB) | MemAvailable start→end (GiB) | loadavg1 start→end |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1032193 | 34.9 | 34.9 | 479 | 6.64→6.64 | 19.6→19.6 | 0.81→1.24 |
| JPT | 4096 | 65537 | 33.0 | 33.0 | 479 | 6.64→6.64 | 19.6→19.6 | 1.24→1.58 |
| JPT | 8192 | 1032193 | 35.7 | 35.7 | 479 | 6.64→6.64 | 19.6→19.6 | 1.58→1.82 |
| JPT | 8192 | 65537 | 33.6 | 33.6 | 479 | 6.64→6.64 | 19.6→19.6 | 1.82→1.70 |
| EAS | 4096 | 1032193 | 95.8 | 95.8 | 479 | 6.64→6.64 | 19.6→19.6 | 1.70→2.01 |
| EAS | 4096 | 65537 | 87.3 | 87.2 | 479 | 6.64→6.64 | 19.6→19.6 | 2.01→1.76 |
| EAS | 8192 | 1032193 | 102.1 | 102.1 | 479 | 6.64→6.64 | 19.6→19.6 | 1.76→1.77 |
| EAS | 8192 | 65537 | 87.7 | 87.6 | 479 | 6.64→6.64 | 19.6→19.6 | 1.77→1.63 |
| ALL | 4096 | 1032193 | 405.9 | 405.8 | 479 | 6.64→6.64 | 19.6→19.7 | 1.63→1.73 |
| ALL | 4096 | 65537 | 354.0 | 353.3 | 479 | 6.64→6.64 | 19.7→19.7 | 1.73→2.38 |
| ALL | 8192 | 1032193 | 414.9 | 414.7 | 479 | 6.64→6.64 | 19.7→19.6 | 2.38→1.75 |
| ALL | 8192 | 65537 | 373.2 | 373.0 | 479 | 6.64→6.64 | 19.6→19.6 | 1.75→1.49 |

Whole run: wall 2058.2 s, process CPU 2056.6 s, ru_maxrss 479 MiB, major page faults 0, involuntary context switches 92088. All inputs are loaded before the first configuration, so the per-config peak RSS includes every tier's matrices.

Raw data (gzip CSV, streamed during the run; columns in the JSON `raw_files`):

- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07_raw_timing.csv.gz`: 824088 rows, 7254343 bytes, sha256 `7ea7eee0dc76f50080b8d3b8215c2c0e35d4d714826d59b3bcf874b1f13bd68f`
- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07_raw_pairs.csv.gz`: 292440 rows, 1753297 bytes, sha256 `9948ad07e04d9fa6eb535d80000626a908ed11e13b71a1b1e3de6fffc645b69c`
- `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07_raw_synthetic.csv.gz`: 1473 rows, 10521 bytes, sha256 `6d7dbcd9a7d99dfd2cdfc03787793b28c04a6b0ee7c93c4021e2faad06223679`

## 10. Limitations (written, not claimed closed)

- Single key (C1): the key holder decrypts Z_i for every record and |q|, so it learns c_i = (Z_i + a(|q| + |x_i|))/(a+b) for all i and |q| (also as max_i(−Z_i/a − |x_i|)); on binary, sparse queries zero-row peeling recovers much of q (CLAUDE.md §7 2026-12-01, SYNTHETIC reviewer numbers). Closed only in J1 (3-of-3 + Enc2Share + MPC).
- q stays hidden from the key holder only if the cloud does not forward [[q]] (cloud ⟂ key holder); the r of the binary check must be chosen after [[q]] by a party not colluding with the clinician. Here r comes from a seeded generator (reproducibility); a deployment needs fresh CSPRNG coins.
- No slot masking in C1 (all used slots of [[Z]] hold copies of Z). J1 must mask all of R_t before Enc2Share.
- The binary check validates the VALUES of q only, not the ciphertext form (IND-CPA^D, malformed noise: Cheon et al. CCS 2024, Checri et al. CRYPTO 2024) — not addressed.
- Query budget B and authentication are not implemented here (counter at the key holder; assumption).
- Machine conditions (recorded automatically, §9b): CPU governor `powersave` (frequency scaling not pinned), swap 6.64 of 8.0 GiB free at start (swap filled by OTHER processes), MemAvailable 19.6 GiB, loadavg ['0.81', '0.80', '0.83']; this process: major page faults 0, CPU/wall 2056.6/2058.2 s. Latencies are single-thread numbers on a shared desktop, not a dedicated benchmark machine; a final C1 table should be re-measured on an idle machine with a fixed governor.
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
- forced_negative_controls_wrap_exactly_when_out_of_range: PASS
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
