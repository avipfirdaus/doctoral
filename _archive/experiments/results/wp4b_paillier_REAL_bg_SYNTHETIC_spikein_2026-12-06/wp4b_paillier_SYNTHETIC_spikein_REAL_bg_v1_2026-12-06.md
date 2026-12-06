# WP4b-A — Paillier baseline (clinician key) — SYNTHETIC_spikein_REAL_bg (v1, 2026-12-06)

**PROTOCOL-STEP LOWER BOUND** (not an implementation-time lower bound): Clinician-key Paillier evaluation of [[Z_i]] (WP4b-A) = protocol-step lower bound (not an implementation-time lower bound: phe/gmpy2 in Python, no CRT encryption, no packing). A 1-bit release needs an interactive comparison (Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004), not implemented or measured.

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC control/edge vectors. Every test query is a SYNTHETIC spike-in case on the REAL background. Same pairs and τ as WP4 v4 (BFV). Controlled benchmark, not clinical data.

Script `experiments/scripts/wp4b_paillier_final.py` (sha256 `2d7f6018bfc14d9e5937811d0af985867424d01d393ea28328014e54e9f1fae5`). Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, phe 1.5.0, gmpy2 2.3.2 (GMP 6.3.0), phe uses gmpy2: True. Wall 12262.8 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT", "EAS", "ALL"], "L": [4096, 8192], "key_bits": 3072, "w_max": 500, "keygen_reps": 5, "warmup": 3, "warmup_query_cts": 256, "micro_reps": 200, "max_queries": 0, "max_pairs_per_query": 0, "smoke": false, "seed": 20261206, "out_dir": null}`.

Inputs (+ BFV v4 JSON) SHA-256 identical before/after: **True**.

## 1. Key and validity assumptions

Modulus 3072 bit (≈128-bit security); ciphertext 768 B. Key generation (phe, 5 reps after 1 warm-up): median 165.9747 ms, p95 227.9575 ms. Key validity per configuration key: JPT_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; JPT_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; EAS_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; EAS_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; ALL_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; ALL_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}. gcd(N, φ(N)) = 1 is checked with the secret key (in deployment: assumption of a valid public key); gcd(C_j, N) = 1 for all j is checked by the RS with ONE gcd on [[|q|]] = ∏ C_j per query: JPT_L4096 True, JPT_L8192 True, EAS_L4096 True, EAS_L8192 True, ALL_L4096 True, ALL_L8192 True.

## 2. Correctness (Paillier vs plaintext Fraction and vs BFV v4 raw_pairs, same pairs and τ)

| tier | L | τ | BFV t | pairs | mismatch Z (plain) | mismatch bit (Fraction) | BFV rows matched | mismatch Z (BFV) | mismatch bit (BFV) | Z range | Paillier TP/FP/FN/TN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1/124 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 867] | 62/130/28/290 |
| JPT | 4096 | 1/125 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 875] | 62/136/28/284 |
| JPT | 4096 | 1/110 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 755] | 60/109/30/311 |
| JPT | 4096 | 1/157 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 1131] | 84/233/6/187 |
| JPT | 4096 | 516/1547 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-88236, -44376] | 0/0/90/420 |
| JPT | 4096 | 1/1033 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 8139] | 84/236/6/184 |
| JPT | 4096 | 1/64 | 65537 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 387] | 40/59/50/361 |
| JPT | 4096 | 32/97 | 65537 | 510 | 0 | 0 | 510 | 0 | 0 | [-5472, -2752] | 0/0/90/420 |
| JPT | 4096 | 1/66 | 65537 | 510 | 0 | 0 | 510 | 0 | 0 | [-171, 403] | 40/64/50/356 |
| JPT | 8192 | 1/219 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-310, 3471] | 76/232/14/188 |
| JPT | 8192 | 1/143 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-310, 2179] | 74/203/16/217 |
| JPT | 8192 | 1/138 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-310, 2094] | 64/186/26/234 |
| JPT | 8192 | 2/297 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-620, 4545] | 74/211/16/209 |
| JPT | 8192 | 516/1547 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-167185, -97524] | 0/0/90/420 |
| JPT | 8192 | 1/1033 | 1032193 | 510 | 0 | 0 | 510 | 0 | 0 | [-310, 17309] | 90/334/0/86 |
| JPT | 8192 | 1/56 | 65537 | 510 | 0 | 0 | 510 | 0 | 0 | [-310, 700] | 16/44/74/376 |
| JPT | 8192 | 32/97 | 65537 | 510 | 0 | 0 | 510 | 0 | 0 | [-10367, -6048] | 0/0/90/420 |
| JPT | 8192 | 1/66 | 65537 | 510 | 0 | 0 | 510 | 0 | 0 | [-310, 870] | 32/62/58/358 |
| EAS | 4096 | 1/45 | 1032193,65537 | 2530 | 0 | 0 | 5060 | 0 | 0 | [-64, 183] | 80/180/10/2260 |
| EAS | 4096 | 1/47 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-64, 193] | 82/188/8/2252 |
| EAS | 4096 | 1/40 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-64, 158] | 72/158/18/2282 |
| EAS | 4096 | 1/60 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-64, 258] | 86/205/4/2235 |
| EAS | 4096 | 516/1547 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-33024, -7740] | 0/0/90/2440 |
| EAS | 4096 | 1/1033 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-64, 5123] | 86/206/4/2234 |
| EAS | 4096 | 32/97 | 65537 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-2048, -480] | 0/0/90/2440 |
| EAS | 4096 | 1/66 | 65537 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-64, 288] | 86/206/4/2234 |
| EAS | 8192 | 1/85 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-119, 678] | 80/317/10/2123 |
| EAS | 8192 | 1/87 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-119, 696] | 80/325/10/2115 |
| EAS | 8192 | 2/81 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-238, 555] | 36/63/54/2377 |
| EAS | 8192 | 1/64 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-119, 489] | 66/226/24/2214 |
| EAS | 8192 | 1/110 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-119, 903] | 84/371/6/2069 |
| EAS | 8192 | 516/1547 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-61404, -13932] | 0/0/90/2440 |
| EAS | 8192 | 1/1033 | 1032193 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-119, 9210] | 86/374/4/2066 |
| EAS | 8192 | 1/66 | 65537 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-119, 507] | 68/247/22/2193 |
| EAS | 8192 | 32/97 | 65537 | 2530 | 0 | 0 | 2530 | 0 | 0 | [-3808, -864] | 0/0/90/2440 |
| ALL | 4096 | 1/33 | 1032193,65537 | 12450 | 0 | 0 | 24900 | 0 | 0 | [-59, 273] | 66/654/24/11706 |
| ALL | 4096 | 1/32 | 1032193 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-59, 264] | 64/628/26/11732 |
| ALL | 4096 | 1/29 | 1032193 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-59, 237] | 58/555/32/11805 |
| ALL | 4096 | 1/16 | 1032193 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-59, 120] | 30/282/60/12078 |
| ALL | 4096 | 1/45 | 1032193 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-59, 381] | 74/886/16/11474 |
| ALL | 4096 | 516/1547 | 1032193 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-30444, 1539] | 0/1/90/12359 |
| ALL | 4096 | 1/1033 | 1032193 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-59, 9273] | 74/916/16/11444 |
| ALL | 4096 | 32/97 | 65537 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-1888, 105] | 0/1/90/12359 |
| ALL | 4096 | 1/66 | 65537 | 12450 | 0 | 0 | 12450 | 0 | 0 | [-59, 570] | 74/916/16/11444 |
| ALL | 8192 | 1/59 | 1032193,65537 | 12580 | 0 | 0 | 25160 | 0 | 0 | [-90, 1190] | 70/942/20/11548 |
| ALL | 8192 | 1/17 | 1032193 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-90, 308] | 16/116/74/12374 |
| ALL | 8192 | 2/45 | 1032193 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-180, 847] | 24/307/66/12183 |
| ALL | 8192 | 1/80 | 1032193 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-90, 1631] | 72/1294/18/11196 |
| ALL | 8192 | 516/1547 | 1032193 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-46441, 7203] | 0/1/90/12489 |
| ALL | 8192 | 1/1033 | 1032193 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-90, 21644] | 74/1340/16/11150 |
| ALL | 8192 | 32/97 | 65537 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-2880, 469] | 0/1/90/12489 |
| ALL | 8192 | 1/66 | 65537 | 12580 | 0 | 0 | 12580 | 0 | 0 | [-90, 1337] | 70/1051/20/11439 |

Total pair × τ evaluations: 264880; BFV v4 rows matched 292440 of 292440 in scope; Z/bit mismatches vs plain 0, vs BFV 0. Guard 2 is not relevant for Paillier (plaintext space Z_N, |Z| ≤ 167185 ≪ N/2).

## 3. SYNTHETIC controls

- split_encrypt_equals_phe_raw_encrypt: PASS
- rerandomise_keeps_plaintext_changes_ciphertext: PASS
- dropped_shared_position_changes_Z: PASS
- attack_without_rerandomisation_recovers_supp_x: PASS
- attack_with_rerandomisation_fails: PASS
- edge_vectors_exact_at_bfv_wrapping_taus: PASS
- REV16b attack demo (r_j = p_j, SYNTHETIC L = 200): {"L": 200, "q_weight": 30, "x_weight": 20, "tau": "2/5", "Z_plain": -44, "Z_without_rr": -44, "Z_with_rr": -44, "recovered_without_rr": "20/20 (exact: True)", "recovered_with_rr_exact": false}
- Edge vectors |q| = |x_i| = 500 (L = 1000, SYNTHETIC), τ that bound or wrap in BFV: 516/1547 disjoint_500_500 Z=-516000 (exact); 516/1547 identical_500 Z=515500 (exact); 1/1033 disjoint_500_500 Z=-1000 (exact); 1/1033 identical_500 Z=516000 (exact); 517/1549 disjoint_500_500 Z=-517000 (exact); 517/1549 identical_500 Z=516000 (exact); 1/1034 disjoint_500_500 Z=-1000 (exact); 1/1034 identical_500 Z=516500 (exact); 32/97 disjoint_500_500 Z=-32000 (exact); 32/97 identical_500 Z=32500 (exact); 1/66 disjoint_500_500 Z=-1000 (exact); 1/66 identical_500 Z=32500 (exact); 33/100 disjoint_500_500 Z=-33000 (exact); 33/100 identical_500 Z=33500 (exact); 1/67 disjoint_500_500 Z=-1000 (exact); 1/67 identical_500 Z=33000 (exact); 33/98 disjoint_500_500 Z=-33000 (exact); 33/98 identical_500 Z=32500 (exact)

## 4. Latency (ms; median / p95 / mean ± std (n); warm-up excluded, kept raw)

| tier | L | clin_query_encrypt_total_ms | clin_query_encrypt_offline_rN_ms | clin_query_encrypt_online_ms | rs_norm_sum_ms | rs_gcd_check_ms | rs_norm_invert_ms | rs_norm_pow_a_primary_ms | rs_inner_product_ms | rs_affine_Z_primary_ms | rs_eval_per_pair_ms | rs_rerand_offline_rN_ms | rs_rerand_online_mul_ms | rs_online_per_pair_ms | clin_decrypt_Z_ms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 104435.3385 / 105816.7577 / 104740.3299 ± 598.1986 (10) | 104432.9637 / 105814.3239 / 104737.883 ± 598.1868 (10) | 2.452 / 2.5514 / 2.4469 ± 0.0798 (10) | 31.5466 / 32.0193 / 31.6533 ± 0.2101 (10) | 0.0316 / 0.0326 / 0.0313 ± 0.0013 (10) | 0.0668 / 0.0709 / 0.0671 ± 0.0025 (10) | 0.0035 / 0.0044 / 0.0035 ± 0.0006 (10) | 0.4957 / 0.6343 / 0.4957 ± 0.0927 (510) | 0.1249 / 0.1318 / 0.1258 ± 0.0045 (510) | 0.6212 / 0.7622 / 0.6215 ± 0.0932 (510) | 25.4712 / 25.8325 / 25.534 ± 0.165 (510) | 0.0119 / 0.013 / 0.012 ± 0.0013 (510) | 0.6325 / 0.7738 / 0.6335 ± 0.0932 (510) | 7.231 / 7.3607 / 7.2341 ± 0.0794 (510) |
| JPT | 8192 | 208539.9221 / 209529.9306 / 208685.7054 ± 547.9471 (10) | 208535.2258 / 209525.2007 / 208680.6734 ± 548.0741 (10) | 4.8251 / 5.9962 / 5.032 ± 0.5286 (10) | 63.5523 / 64.8525 / 63.7296 ± 0.6698 (10) | 0.0314 / 0.0323 / 0.0311 ± 0.0013 (10) | 0.0662 / 0.0686 / 0.0662 ± 0.0017 (10) | 0.0037 / 0.0044 / 0.0037 ± 0.0005 (10) | 1.0075 / 1.2626 / 1.0075 ± 0.1601 (510) | 0.1098 / 0.1193 / 0.111 ± 0.0061 (510) | 1.1188 / 1.3753 / 1.1185 ± 0.1605 (510) | 25.4267 / 25.9448 / 25.4936 ± 0.2413 (510) | 0.012 / 0.0137 / 0.0122 ± 0.0013 (510) | 1.1306 / 1.387 / 1.1307 ± 0.1606 (510) | 7.2746 / 7.4463 / 7.285 ± 0.0964 (510) |
| EAS | 4096 | 104300.3541 / 105149.6969 / 104432.3413 ± 485.9877 (10) | 104298.1785 / 105147.5389 / 104430.1667 ± 486.0078 (10) | 2.1671 / 2.2355 / 2.1746 ± 0.0418 (10) | 31.2374 / 31.6877 / 31.3005 ± 0.2526 (10) | 0.031 / 0.032 / 0.0309 ± 0.0007 (10) | 0.0658 / 0.0668 / 0.0656 ± 0.0011 (10) | 0.0035 / 0.004 / 0.0035 ± 0.0004 (10) | 0.1236 / 0.1991 / 0.1265 ± 0.0427 (2530) | 0.1003 / 0.1065 / 0.1012 ± 0.0059 (2530) | 0.2239 / 0.302 / 0.2277 ± 0.0434 (2530) | 25.4307 / 25.9191 / 25.5117 ± 0.245 (2530) | 0.0117 / 0.0128 / 0.0119 ± 0.0016 (2530) | 0.2359 / 0.3135 / 0.2396 ± 0.0434 (2530) | 7.2419 / 7.3873 / 7.244 ± 0.0932 (2530) |
| EAS | 8192 | 208664.3968 / 210475.2487 / 208961.83 ± 1001.5374 (10) | 208660.0281 / 210471.0304 / 208957.5539 ± 1001.5616 (10) | 4.2373 / 4.4402 / 4.2761 ± 0.1154 (10) | 62.4583 / 62.9428 / 62.4923 ± 0.3052 (10) | 0.0315 / 0.0319 / 0.0312 ± 0.001 (10) | 0.0666 / 0.067 / 0.0659 ± 0.0014 (10) | 0.0033 / 0.0039 / 0.0033 ± 0.0006 (10) | 0.2473 / 0.3759 / 0.2531 ± 0.0713 (2530) | 0.1077 / 0.1145 / 0.1087 ± 0.0062 (2530) | 0.3563 / 0.4849 / 0.3618 ± 0.0717 (2530) | 25.4358 / 25.931 / 25.4986 ± 0.2537 (2530) | 0.0118 / 0.0132 / 0.0121 ± 0.0038 (2530) | 0.3683 / 0.4969 / 0.3738 ± 0.0717 (2530) | 7.2685 / 7.4423 / 7.2792 ± 0.1071 (2530) |
| ALL | 4096 | 104303.7597 / 105226.5527 / 104471.6999 ± 483.9906 (10) | 104301.5214 / 105224.2962 / 104469.4647 ± 483.9529 (10) | 2.2357 / 2.3313 / 2.2352 ± 0.0706 (10) | 31.6188 / 32.031 / 31.6473 ± 0.2409 (10) | 0.0312 / 0.0322 / 0.031 ± 0.0014 (10) | 0.0663 / 0.0692 / 0.0664 ± 0.002 (10) | 0.0034 / 0.0039 / 0.0034 ± 0.0003 (10) | 0.0477 / 0.1628 / 0.0639 ± 0.0485 (12450) | 0.0846 / 0.091 / 0.0856 ± 0.0058 (12450) | 0.1328 / 0.2488 / 0.1495 ± 0.0487 (12450) | 25.4451 / 25.9768 / 25.5433 ± 0.2663 (12450) | 0.0119 / 0.0132 / 0.0121 ± 0.0014 (12450) | 0.1449 / 0.2609 / 0.1616 ± 0.0487 (12450) | 7.226 / 7.3988 / 7.2323 ± 0.1045 (12450) |
| ALL | 8192 | 208396.9812 / 209226.0159 / 208537.2852 ± 431.7899 (10) | 208392.7186 / 209221.8337 / 208533.0403 ± 431.8323 (10) | 4.2518 / 4.3199 / 4.2449 ± 0.062 (10) | 62.5522 / 63.3967 / 62.6561 ± 0.409 (10) | 0.0318 / 0.0353 / 0.0323 ± 0.002 (10) | 0.0665 / 0.0673 / 0.0663 ± 0.0009 (10) | 0.0034 / 0.0039 / 0.0033 ± 0.0005 (10) | 0.0939 / 0.3128 / 0.1288 ± 0.0893 (12580) | 0.1004 / 0.1069 / 0.1014 ± 0.0071 (12580) | 0.1947 / 0.4153 / 0.2302 ± 0.0899 (12580) | 25.4015 / 25.851 / 25.4602 ± 0.2209 (12580) | 0.0118 / 0.0131 / 0.0119 ± 0.0014 (12580) | 0.2065 / 0.4276 / 0.2421 ± 0.0899 (12580) | 7.2712 / 7.4525 / 7.2842 ± 0.1007 (12580) |

Optional micro-benchmark (key holder only, NOT in the main tables): r^N standard 25.4176 ms vs CRT 14.0059 ms (n = 200; equal: True).

## 5. Paillier vs BFV v4 (per pair and per query, medians; BFV from the v4 JSON, primary τ at t = 1032193)

| tier | L | Paillier RS eval/pair | + rerand online | rerand offline r^N | clin decrypt Z | BFV server_eval_per_pair (t=1032193) | BFV decrypt Z |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 0.6212 (p95 0.7622) | 0.6325 (p95 0.7738) | 25.4712 | 7.231 | 22.602 (p95 23.185) | 0.617 |
| JPT | 8192 | 1.1188 (p95 1.3753) | 1.1306 (p95 1.387) | 25.4267 | 7.2746 | 23.912 (p95 24.496) | 0.617 |
| EAS | 4096 | 0.2239 (p95 0.302) | 0.2359 (p95 0.3135) | 25.4307 | 7.2419 | 22.635 (p95 23.214) | 0.616 |
| EAS | 8192 | 0.3563 (p95 0.4849) | 0.3683 (p95 0.4969) | 25.4358 | 7.2685 | 23.835 (p95 24.395) | 0.615 |
| ALL | 4096 | 0.1328 (p95 0.2488) | 0.1449 (p95 0.2609) | 25.4451 | 7.226 | 22.57 (p95 23.109) | 0.614 |
| ALL | 8192 | 0.1947 (p95 0.4153) | 0.2065 (p95 0.4276) | 25.4015 | 7.2712 | 23.908 (p95 24.511) | 0.617 |

Per query (same N as the BFV v4 formula). Paillier online = clinician online encryption + RS per-query steps + N × (inner product + affine + online re-randomisation); offline = clinician L × r^N + RS N × r^N. BFV online = query encryption + |q| recompute + k = 3 binary checks + key-holder policy decryption + N × server_eval_per_pair (v4; BFV has no offline r^N component; its DB encryption is offline and not counted).

| tier | L | N | Paillier online (ms) | + N × decrypt (ms) | offline clin + RS (ms) | no precomputation total (ms) | BFV online t=1032193 (ms) | + N × decrypt (ms) | BFV online t=65537 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 51 | 66.4 | 368.8 | 104433.0 + 1299.0 | 105798.4 | 1252.4 | 31.5 | 1252.9 |
| JPT | 4096 | 104 | 99.9 | 752.0 | 104433.0 + 2649.0 | 107181.9 | 2450.3 | 64.2 | 2451.9 |
| JPT | 8192 | 51 | 126.1 | 371.0 | 208535.2 + 1296.8 | 209958.1 | 1319.9 | 31.5 | 1319.5 |
| JPT | 8192 | 104 | 186.1 | 756.6 | 208535.2 + 2644.4 | 211365.7 | 2587.3 | 64.2 | 2586.5 |
| EAS | 4096 | 253 | 93.2 | 1832.2 | 104298.2 + 6434.0 | 110825.4 | 5825.9 | 155.8 | 5817.3 |
| EAS | 4096 | 504 | 152.4 | 3649.9 | 104298.2 + 12817.1 | 117267.7 | 11507.2 | 310.5 | 11490.4 |
| EAS | 8192 | 253 | 160.0 | 1838.9 | 208660.0 + 6435.3 | 215255.3 | 6130.6 | 155.6 | 6119.7 |
| EAS | 8192 | 504 | 252.4 | 3663.3 | 208660.0 + 12819.6 | 221732.0 | 12113.2 | 310.0 | 12092.0 |
| ALL | 4096 | 1245 | 214.4 | 8996.4 | 104301.5 + 31679.1 | 136195.0 | 28198.6 | 764.4 | 28193.4 |
| ALL | 4096 | 2478 | 393.0 | 17906.0 | 104301.5 + 63053.0 | 167747.5 | 56027.5 | 1521.5 | 56017.3 |
| ALL | 8192 | 1258 | 326.7 | 9147.2 | 208392.7 + 31955.1 | 240674.5 | 30177.1 | 776.2 | 30205.5 |
| ALL | 8192 | 2503 | 583.8 | 18199.8 | 208392.7 + 63580.0 | 272556.5 | 59942.6 | 1544.4 | 59999.6 |

## 6. Sizes

| tier | L | query (L ciphertexts) | response per record | RS storage per record | BFV query ct | BFV Z ct | BFV per patient |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| JPT | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| EAS | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| EAS | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| ALL | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| ALL | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |

Paillier sizes are raw fixed-width integers (no framing); BFV sizes are OpenFHE binary serialisation (v4).

## 7. Who sees what (no new claim; BFV vs additive HE was compared before: EdalatNejad et al., PoPETs 2023, doi:10.56553/popets-2023-0091, Fig. 8; Titus et al. 2018 [PERLU VERIFIKASI])

| party | Paillier WP4b-A (this run) | BFV C1 single key (WP4 v4) |
|---|---|---|
| clinician | holds the key; sees Z_i of EVERY record exactly (score, bounds on c_i and |x_i|, |x_i| mod (a+b); alleles via 2-query differentials); q_j ∈ {0,1} not enforced | sends [[q]]; sees only what the key holder releases |
| RS / cloud | holds x_i in plaintext; sees only ciphertexts of q (IND-CPA), learns nothing of q under semi-honest behaviour; must re-randomise every reply (else supp(x_i) leaks, §3) | cloud sees only ciphertexts |
| key holder ≠ clinician | n/a (clinician is the key holder) | hospital key holder decrypts |q|, γ and Z_i → learns c_i for all i and much of q (CLAUDE.md §7 2026-12-01); closed only in J1 |
| query validity | none (needs O(L) ZK proofs) | k = 3 random binary checks + |q| range (Q30) |
| output | exact Z_i (Mode B only; 1 bit would need an interactive comparison) | key holder releases the bit |

## 8. Resources and machine state (recorded automatically)

Machine at start: governor `powersave`, cur 3899471 kHz (max 4100000), RAM 31.2 GiB total, MemAvailable 20.3 GiB, swap 6.64 of 8.0 GiB free, loadavg ['0.73', '0.78', '1.11'].

| tier | L | wall (s) | CPU (s) | peak RSS (MiB) | loadavg1 start→end | MemAvailable start→end (GiB) | swap free start→end (GiB) | governor |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1102.0 | 1101.4 | 192 | 1.54→1.81 | 20.1→19.9 | 6.64→6.64 | powersave |
| JPT | 8192 | 2142.5 | 2141.3 | 202 | 1.81→1.84 | 19.9→20.1 | 6.64→6.64 | powersave |
| EAS | 4096 | 1267.0 | 1266.3 | 202 | 1.84→1.39 | 20.1→20.1 | 6.64→6.64 | powersave |
| EAS | 8192 | 2332.7 | 2331.3 | 203 | 1.39→1.80 | 20.1→20.1 | 6.64→6.64 | powersave |
| ALL | 4096 | 2201.8 | 2200.5 | 206 | 1.80→1.66 | 20.1→20.1 | 6.64→6.64 | powersave |
| ALL | 8192 | 3167.5 | 3165.1 | 207 | 1.66→1.78 | 20.1→20.1 | 6.64→6.64 | powersave |

Raw data (gzip CSV, streamed during the run):

- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06_raw_timing.csv.gz`: 686824 rows, sha256 `033ac1c794813e4b0eb52c36c8a20f2baab49c16859f185cf4df0d73fdfc63c1`
- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06_raw_pairs.csv.gz`: 264880 rows, sha256 `3f9dc02622f16e23a4ed315d9c2505a6b3dd9b3e31f65d2fe60906f48794ced4`
- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06_raw_synthetic.csv.gz`: 23 rows, sha256 `6320d03b064ddb13686b33b4664744c3e776d2974fcc45fdb0b384efc502e949`

## 9. Not covered (written, not claimed closed)

- 1-bit release (interactive comparison): not implemented; the clinician decrypts the exact Z_i of every record
- malicious clinician: q_j in {0,1} and |q| range are NOT checked (needs O(L) zero-knowledge proofs); no query budget
- CRT encryption by the key holder, packing / Damgard-Jurik, native code, multi-core: not used in the main tables
- network transfer and protocol framing: sizes are raw fixed-width ciphertext bytes only

## 10. Automatic checks (all feed the exit code)

- inputs_unchanged: PASS
- zero_mismatch_vs_plaintext_all_taus: PASS
- zero_mismatch_vs_bfv_v4_all_taus: PASS
- every_evaluated_pair_has_bfv_rows: PASS
- every_bfv_v4_row_matched_exactly_once: PASS
- all_pairs_evaluated: PASS
- tsv_reference_consistent: PASS
- gcd_Cj_N_all_1: PASS
- key_validity_gcd_N_phiN: PASS
- raw_pairs_rows_equal_pair_tau_evaluations: PASS
- raw_timing_one_eval_sample_per_pair: PASS
- micro_crt_equals_standard: PASS
- control_split_encrypt_equals_phe_raw_encrypt: PASS
- control_rerandomise_keeps_plaintext_changes_ciphertext: PASS
- control_dropped_shared_position_changes_Z: PASS
- control_attack_without_rerandomisation_recovers_supp_x: PASS
- control_attack_with_rerandomisation_fails: PASS
- control_edge_vectors_exact_at_bfv_wrapping_taus: PASS

Exit code: 0
