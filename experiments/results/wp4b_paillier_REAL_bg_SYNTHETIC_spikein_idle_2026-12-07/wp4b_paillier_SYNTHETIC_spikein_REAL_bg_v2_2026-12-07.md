# WP4b-A — Paillier baseline (clinician key) — SYNTHETIC_spikein_REAL_bg (report v2, 2026-12-07)

**PROTOCOL-STEP LOWER BOUND.** Clinician-key Paillier evaluation of [[Z_i]] (WP4b-A) = protocol-step lower bound, not an implementation-time lower bound (phe/gmpy2 in Python, no CRT encryption, no packing). A 1-bit release needs an interactive comparison (Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004), not implemented or measured.

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC control/edge vectors. Every test query is a SYNTHETIC spike-in case on the REAL background. Same pairs and τ as WP4 v4 (BFV). Controlled benchmark, not clinical data.

**Report v2 = the v1 run re-rendered (PATCH28 / REV28), no Paillier rerun.** Data produced by `experiments/scripts/wp4b_paillier_final.py` (sha256 `2d7f6018bfc14d9e5937811d0af985867424d01d393ea28328014e54e9f1fae5`, unchanged). v2 numbers computed by `experiments/scripts/wp4b_paillier_report_v2.py` (sha256 `3561d90984296497d01196d483d9549675cb6c2ba8ffdc4e2724540456d14fc3`) from the v1 JSON `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-07.json` (sha256 `05c0d2b60078f2caad0b6616bf682a1d22fef05cd1cb026db24f64e0e651b8b7`) and the unchanged raw files (§8). Changes v1 → v2: §13.

Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, phe 1.5.0, gmpy2 2.3.2 (GMP 6.3.0), phe uses gmpy2: True. Run started 2026-12-07T01:46:43+09:00, wall 12273.6 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT", "EAS", "ALL"], "L": [4096, 8192], "key_bits": 3072, "w_max": 500, "keygen_reps": 5, "warmup": 3, "warmup_query_cts": 256, "micro_reps": 200, "max_queries": 0, "max_pairs_per_query": 0, "smoke": false, "seed": 20261206, "out_dir": "experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07"}`.

Inputs (+ BFV v4 JSON) SHA-256 identical before/after the run: **True**; identical again when v2 was rendered: **True**.

## 1. Key and validity assumptions

Modulus 3072 bit (≈128-bit security); ciphertext 768 B. Key generation (phe, 5 reps after 1 warm-up): median 112.3246 ms, p95 211.325 ms. Key validity per configuration key: JPT_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; JPT_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; EAS_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; EAS_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; ALL_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; ALL_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}. gcd(N, φ(N)) = 1 is checked with the secret key (in deployment: assumption of a valid public key); gcd(C_j, N) = 1 for all j is checked by the RS with ONE gcd on [[|q|]] = ∏ C_j per query: JPT_L4096 True, JPT_L8192 True, EAS_L4096 True, EAS_L8192 True, ALL_L4096 True, ALL_L8192 True. Decryption maps Z_N to the signed interval [-(N-1)/2, +(N-1)/2] (N odd).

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

Total pair × τ evaluations: 264880; BFV v4 rows matched 292440 of 292440 in scope (a Paillier (pair, τ) matches one BFV row per t at which v4 evaluated that τ); Z/bit mismatches vs plain 0, vs BFV 0. Guard 2 is not relevant for Paillier (plaintext space Z_N, |Z| ≤ 167185 ≪ N/2).

**Re-randomisation scope (REV28 m2).** Every reply at the primary τ (the τ that is timed) is re-randomised: 31110 rows `rerandomised = 1` (not re-randomised: 0). The other τ re-use the same [[c_i]] and are decrypted only to check exactness, without re-randomisation: 233770 rows `rerandomised = 0` (re-randomised: 0). The 18 edge-vector evaluations and the controls (§3) are re-randomised. Re-randomisation does not change the plaintext, so the exactness of the other τ is not affected; it only removes ~25.4 ms per (pair, τ) of timing that is not reported.

**a = 1 on every primary τ** (JPT_L4096 1/124, JPT_L8192 1/219, EAS_L4096 1/45, EAS_L8192 1/85, ALL_L4096 1/33, ALL_L8192 1/59), so `rs_norm_pow_a_primary_ms` (≈3–4 µs) performs no modular multiplication. Cost for a large a, from the raw timing of the non-primary τ: rs_affine_Z_other_tau_ms@516/1547: median 0.1482 ms (n = 31110); rs_norm_pow_a_other_tau_ms@516/1547: median 0.1018 ms (n = 60). Both stay far below the per-query norm sum (31–64 ms).

## 3. SYNTHETIC controls

- split_encrypt_equals_phe_raw_encrypt: PASS
- rerandomise_keeps_plaintext_changes_ciphertext: PASS
- dropped_shared_position_changes_Z: PASS
- attack_without_rerandomisation_recovers_supp_x: PASS
- attack_with_rerandomisation_fails: PASS
- edge_vectors_exact_at_bfv_wrapping_taus: PASS
- REV16b attack demo (r_j = p_j, SYNTHETIC L = 200): {"L": 200, "q_weight": 30, "x_weight": 20, "tau": "1/4", "Z_plain": -10, "Z_without_rr": -10, "Z_with_rr": -10, "recovered_without_rr": "20/20 (exact: True)", "recovered_with_rr_exact": false}
- Edge vectors |q| = |x_i| = 500 (L = 1000, SYNTHETIC), τ that bound or wrap in BFV: 516/1547 disjoint_500_500 Z=-516000 (exact); 516/1547 identical_500 Z=515500 (exact); 1/1033 disjoint_500_500 Z=-1000 (exact); 1/1033 identical_500 Z=516000 (exact); 517/1549 disjoint_500_500 Z=-517000 (exact); 517/1549 identical_500 Z=516000 (exact); 1/1034 disjoint_500_500 Z=-1000 (exact); 1/1034 identical_500 Z=516500 (exact); 32/97 disjoint_500_500 Z=-32000 (exact); 32/97 identical_500 Z=32500 (exact); 1/66 disjoint_500_500 Z=-1000 (exact); 1/66 identical_500 Z=32500 (exact); 33/100 disjoint_500_500 Z=-33000 (exact); 33/100 identical_500 Z=33500 (exact); 1/67 disjoint_500_500 Z=-1000 (exact); 1/67 identical_500 Z=33000 (exact); 33/98 disjoint_500_500 Z=-33000 (exact); 33/98 identical_500 Z=32500 (exact)
- **REV28 m3 (silent skip).** In the v1 script, if no candidate τ had gcd(a+b, φ(N)) = 1 the attack control was skipped without failing the exit code. The v1 run is NOT affected: τ = 1/4 was used and the raw synthetic file holds both attack rows (without_rerandomisation τ 1/4 ok = 1; with_rerandomisation τ 1/4 ok = 1). The run script v2 (`experiments/scripts/wp4b_paillier_final_v2.py`, not run on the benchmark) searches the smallest odd prime k ≥ 5 with gcd(k, φ(N)) = 1 (τ = 1/(k − 1)) and raises an error if none is found.

## 4. Latency (ms; median / p95 / mean ± std (n); warm-up excluded, kept raw)

| tier | L | clin_query_encrypt_total_ms | clin_query_encrypt_offline_rN_ms | clin_query_encrypt_online_ms | rs_norm_sum_ms | rs_gcd_check_ms | rs_norm_invert_ms | rs_norm_pow_a_primary_ms | rs_inner_product_ms | rs_affine_Z_primary_ms | rs_eval_per_pair_ms | rs_rerand_offline_rN_ms | rs_rerand_online_mul_ms | rs_online_per_pair_ms | clin_decrypt_Z_ms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 104398.3577 / 104558.5071 / 104433.8218 ± 74.6341 (10) | 104395.7988 / 104556.0846 / 104431.375 ± 74.6815 (10) | 2.4388 / 2.6078 / 2.4468 ± 0.1098 (10) | 31.1311 / 31.4508 / 31.0681 ± 0.3397 (10) | 0.0309 / 0.0322 / 0.031 ± 0.0009 (10) | 0.0661 / 0.0757 / 0.0675 ± 0.0048 (10) | 0.0035 / 0.004 / 0.0034 ± 0.0004 (10) | 0.4882 / 0.6378 / 0.4911 ± 0.094 (510) | 0.124 / 0.1326 / 0.1254 ± 0.0075 (510) | 0.6122 / 0.7641 / 0.6165 ± 0.0946 (510) | 25.4647 / 26.0666 / 25.5652 ± 0.2811 (510) | 0.0116 / 0.0128 / 0.0117 ± 0.001 (510) | 0.6237 / 0.7756 / 0.6282 ± 0.0946 (510) | 7.2562 / 7.4252 / 7.2528 ± 0.0963 (510) |
| JPT | 8192 | 208235.051 / 208374.9709 / 208231.0023 ± 99.6226 (10) | 208230.1906 / 208370.1476 / 208225.9622 ± 99.6084 (10) | 4.8394 / 6.0254 / 5.0401 ± 0.5387 (10) | 63.3356 / 63.5315 / 63.307 ± 0.1787 (10) | 0.032 / 0.0342 / 0.0321 ± 0.0014 (10) | 0.0663 / 0.0671 / 0.0663 ± 0.0006 (10) | 0.0035 / 0.0043 / 0.0035 ± 0.0006 (10) | 1.0042 / 1.2594 / 1.0046 ± 0.1612 (510) | 0.1098 / 0.1172 / 0.1109 ± 0.0066 (510) | 1.1139 / 1.3722 / 1.1155 ± 0.1622 (510) | 25.3894 / 25.9564 / 25.4773 ± 0.2684 (510) | 0.0118 / 0.013 / 0.0119 ± 0.0015 (510) | 1.1255 / 1.385 / 1.1274 ± 0.1623 (510) | 7.2883 / 7.4899 / 7.3013 ± 0.1068 (510) |
| EAS | 4096 | 104498.7088 / 105964.4382 / 104836.669 ± 631.8391 (10) | 104496.5794 / 105962.2816 / 104834.5234 ± 631.8277 (10) | 2.1408 / 2.2173 / 2.1456 ± 0.0497 (10) | 31.5702 / 32.107 / 31.5906 ± 0.3122 (10) | 0.0315 / 0.0321 / 0.0312 ± 0.0011 (10) | 0.066 / 0.0686 / 0.0661 ± 0.0017 (10) | 0.0033 / 0.0043 / 0.0036 ± 0.0006 (10) | 0.1242 / 0.201 / 0.1277 ± 0.0438 (2530) | 0.1002 / 0.1076 / 0.1016 ± 0.0075 (2530) | 0.2248 / 0.305 / 0.2293 ± 0.0448 (2530) | 25.4778 / 26.0425 / 25.56 ± 0.2697 (2530) | 0.0117 / 0.013 / 0.0119 ± 0.0016 (2530) | 0.2368 / 0.3169 / 0.2412 ± 0.0448 (2530) | 7.2839 / 7.5024 / 7.3055 ± 0.1171 (2530) |
| EAS | 8192 | 209109.8998 / 212058.1442 / 209882.0669 ± 1233.8721 (10) | 209105.5717 / 212053.9408 / 209877.8172 ± 1233.911 (10) | 4.2364 / 4.3894 / 4.2497 ± 0.0937 (10) | 62.5507 / 63.7923 / 62.7308 ± 0.6946 (10) | 0.0317 / 0.0326 / 0.0317 ± 0.0007 (10) | 0.0662 / 0.067 / 0.0661 ± 0.0008 (10) | 0.0035 / 0.0041 / 0.0035 ± 0.0005 (10) | 0.2484 / 0.3758 / 0.2533 ± 0.0715 (2530) | 0.1075 / 0.1153 / 0.1088 ± 0.0077 (2530) | 0.3574 / 0.4836 / 0.3621 ± 0.072 (2530) | 25.4971 / 26.075 / 25.5862 ± 0.2858 (2530) | 0.0117 / 0.0128 / 0.0119 ± 0.0018 (2530) | 0.3691 / 0.4952 / 0.374 ± 0.072 (2530) | 7.2519 / 7.45 / 7.2532 ± 0.1131 (2530) |
| ALL | 4096 | 104170.3708 / 105253.0205 / 104423.9585 ± 494.7776 (10) | 104168.1488 / 105250.8715 / 104421.7542 ± 494.8108 (10) | 2.2175 / 2.296 / 2.2042 ± 0.0749 (10) | 31.2576 / 31.4635 / 31.2729 ± 0.1217 (10) | 0.0314 / 0.0334 / 0.0311 ± 0.0022 (10) | 0.0667 / 0.068 / 0.0664 ± 0.0014 (10) | 0.0034 / 0.006 / 0.0038 ± 0.0014 (10) | 0.0469 / 0.1611 / 0.063 ± 0.0479 (12450) | 0.0845 / 0.0908 / 0.0855 ± 0.0068 (12450) | 0.132 / 0.2483 / 0.1485 ± 0.0483 (12450) | 25.434 / 25.978 / 25.5329 ± 0.2783 (12450) | 0.0118 / 0.0131 / 0.012 ± 0.0017 (12450) | 0.144 / 0.2602 / 0.1606 ± 0.0484 (12450) | 7.2568 / 7.4198 / 7.2564 ± 0.1024 (12450) |
| ALL | 8192 | 208435.8551 / 210030.5911 / 208674.8398 ± 895.7643 (10) | 208431.5561 / 210026.2931 / 208670.6312 ± 895.7273 (10) | 4.2573 / 4.391 / 4.2087 ± 0.1669 (10) | 63.2625 / 63.7779 / 63.2399 ± 0.3905 (10) | 0.031 / 0.0319 / 0.031 ± 0.0006 (10) | 0.0656 / 0.0687 / 0.066 ± 0.0017 (10) | 0.0035 / 0.004 / 0.0035 ± 0.0004 (10) | 0.0949 / 0.3176 / 0.1306 ± 0.0907 (12580) | 0.1002 / 0.1079 / 0.1016 ± 0.0079 (12580) | 0.1961 / 0.4195 / 0.2321 ± 0.0913 (12580) | 25.4319 / 26.0499 / 25.5161 ± 0.3032 (12580) | 0.0118 / 0.0131 / 0.012 ± 0.0019 (12580) | 0.2081 / 0.4314 / 0.2441 ± 0.0913 (12580) | 7.2733 / 7.4897 / 7.2923 ± 0.1171 (12580) |

The RS evaluation per record (`rs_inner_product_ms`, hence `rs_eval_per_pair_ms` and `rs_online_per_pair_ms`) does |x_i| − 1 multiplications mod N², so it grows with |x_i| (BFV: constant). |x_i| of the evaluated pairs (median / mean / max): JPT_L4096 62 / 62.43 / 93; JPT_L8192 126 / 126.34 / 168; EAS_L4096 15 / 15.96 / 35; EAS_L8192 31 / 31.98 / 66; ALL_L4096 6 / 8.0 / 32; ALL_L8192 12 / 16.22 / 51.

Optional micro-benchmark (key holder only, NOT in the main tables): r^N standard 25.3581 ms vs CRT 13.9851 ms (n = 200; equal: True).

## 5. Paillier vs BFV v4 (per pair and per query)

**Separate runs, different machine state (REV28 M1).** The BFV v4 numbers are copied from the v4 JSON: a separate run (started 2026-12-07 01:11:28 JST, wall 2058.2 s) on the same CPU/host (same CPU: True, same host hash: True) but with swap 6.64→6.64 of 8.0 GiB free, MemAvailable 19.6–19.7 GiB, loadavg1 0.81–2.38; the Paillier run had swap 6.64→6.64 GiB free, MemAvailable 19.9–20.0 GiB, loadavg1 1.44–1.87. Both: governor `powersave` / `powersave`, 1 thread, ru_majflt 0 / 0, CPU/wall 99.92 % / 99.92 %. Two runs back to back in one session on 2026-12-07 (BFV 01:11-01:45 JST, Paillier 01:46-05:11 JST) on the same shared desktop with no other benchmark running; governor powersave (frequency not fixed), 1 thread each. Swap in use stayed at 1.36 GiB of idle pages with no swap traffic (vmstat si/so = 0 in 239 of 240 one-minute samples; one BFV sample si = 8 KiB/s), MemAvailable >= 19.5 GiB; the 1-min load includes the benchmark itself (about 1.0) and other desktop sessions (process_log/machine_samples_during_*.tsv). Details: §8.

Per record (medians; Paillier p95 in brackets):

| tier | L | Paillier RS eval/pair | + rerand online | rerand r^N (offline, single-use) | clin decrypt Z | BFV server_eval_per_pair (t=1032193, separate run) | BFV decrypt Z |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 0.6122 (p95 0.7641) | 0.6237 (p95 0.7756) | 25.4647 | 7.2562 | 22.645 (p95 23.424) | 0.617 |
| JPT | 8192 | 1.1139 (p95 1.3722) | 1.1255 (p95 1.385) | 25.3894 | 7.2883 | 23.901 (p95 24.853) | 0.616 |
| EAS | 4096 | 0.2248 (p95 0.305) | 0.2368 (p95 0.3169) | 25.4778 | 7.2839 | 22.584 (p95 23.051) | 0.616 |
| EAS | 8192 | 0.3574 (p95 0.4836) | 0.3691 (p95 0.4952) | 25.4971 | 7.2519 | 23.833 (p95 24.265) | 0.616 |
| ALL | 4096 | 0.132 (p95 0.2483) | 0.144 (p95 0.2602) | 25.434 | 7.2568 | 22.503 (p95 22.935) | 0.613 |
| ALL | 8192 | 0.1961 (p95 0.4195) | 0.2081 (p95 0.4314) | 25.4319 | 7.2733 | 23.786 (p95 24.263) | 0.615 |

**Measured per-query scan (REV28 M2).** Sum over the actual test records of each query, from the raw data (10 queries per configuration): online = clinician online encryption + RS per-query steps + Σ (inner product + affine + online re-randomisation); offline single-use = clinician L × r^N + RS Σ r^N; decrypt = Σ clinician decryption. Median over the 10 queries [min, max]; N = test records of the query.

| tier | L | N (median [min, max]) | online excl. decrypt (ms) | clinician decrypt (ms) | offline single-use r^N (s) | total excl. decrypt (s) | total incl. decrypt (s) | Σ RS scan vs N × median |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 51 [51, 51] | 65.7 [64.9, 66.1] | 369.9 [368.7, 371.3] | 105.70 [105.66, 105.87] | 105.77 [105.73, 105.94] | 106.14 [106.10, 106.31] | +0.7 % |
| JPT | 8192 | 51 [51, 51] | 125.7 [125.2, 127.5] | 372.3 [371.6, 373.3] | 209.53 [209.40, 209.72] | 209.65 [209.52, 209.85] | 210.02 [209.89, 210.22] | +0.2 % |
| EAS | 4096 | 253 [253, 253] | 94.7 [94.4, 96.3] | 1847.8 [1844.3, 1851.8] | 110.96 [110.87, 112.43] | 111.06 [110.96, 112.52] | 112.90 [112.81, 114.37] | +1.9 % |
| EAS | 8192 | 253 [253, 253] | 161.3 [161.1, 163.6] | 1834.7 [1831.5, 1838.5] | 215.57 [215.48, 218.62] | 215.74 [215.65, 218.78] | 217.57 [217.48, 220.62] | +1.3 % |
| ALL | 4096 | 1245 [1245, 1245] | 233.1 [232.6, 235.7] | 9033.3 [9017.3, 9052.3] | 135.99 [135.88, 137.37] | 136.23 [136.11, 137.60] | 145.25 [145.14, 146.64] | +11.5 % |
| ALL | 8192 | 1258 [1258, 1258] | 374.8 [373.2, 376.4] | 9178.2 [9151.2, 9188.3] | 240.55 [240.13, 243.24] | 240.92 [240.51, 243.62] | 250.10 [249.66, 252.80] | +17.3 % |

**Per query at the same N as the BFV v4 formula.** Because the Paillier RS cost grows with |x_i| and |x_i| is skewed in ALL, N × median under-estimates the scan; N × mean (from the same raw samples) is reported next to it and is the value to quote (the measured sums above agree with N × mean). Totals are given excluding and including the clinician's decryption of the N replies. **The Paillier offline part is single-use per query**: L fresh r_j^N for the query ciphertexts and N fresh r_i^N for the re-randomised replies are consumed by every query and may not be reused; it therefore bounds the sustained single-thread query rate (≈ total excl. decrypt per query). The BFV database encryption is one-time for all later queries; BFV has **0 ms precomputation per query** (its online column is the whole per-query cost, from the separate v4 run).

| tier | L | N | Paillier online excl. dec. (N×median / **N×mean**) (ms) | Δ | + N × clinician decrypt (ms) | offline single-use per query: clin + RS (s) | total, no precomputation, excl. / incl. decrypt (s, N×mean) | BFV v4 online t=1032193 (s) | BFV + N × key-holder decrypt (s) | BFV precomputation per query |
|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 51 | 65.5 / **65.7** | +0.2 % | 369.9 | 104.4 + 1.30 | 105.8 / **106.2** | 1.25 | 0.032 | 0 ms |
| JPT | 4096 | 104 | 98.5 / **98.9** | +0.5 % | 754.3 | 104.4 + 2.65 | 107.2 / **107.9** | 2.45 | 0.064 | 0 ms |
| JPT | 8192 | 51 | 125.7 / **125.9** | +0.2 % | 372.4 | 208.2 + 1.29 | 209.7 / **210.0** | 1.32 | 0.031 | 0 ms |
| JPT | 8192 | 104 | 185.3 / **185.7** | +0.2 % | 759.3 | 208.2 + 2.64 | 211.1 / **211.8** | 2.59 | 0.064 | 0 ms |
| EAS | 4096 | 253 | 93.7 / **94.9** | +1.2 % | 1848.3 | 104.5 + 6.45 | 111.4 / **113.2** | 5.81 | 0.156 | 0 ms |
| EAS | 4096 | 504 | 153.2 / **155.4** | +1.4 % | 3682.0 | 104.5 + 12.84 | 117.9 / **121.6** | 11.48 | 0.310 | 0 ms |
| EAS | 8192 | 253 | 160.3 / **161.7** | +0.9 % | 1835.1 | 209.1 + 6.45 | 216.5 / **218.3** | 6.13 | 0.156 | 0 ms |
| EAS | 8192 | 504 | 252.9 / **255.6** | +1.1 % | 3655.6 | 209.1 + 12.85 | 223.0 / **226.7** | 12.11 | 0.310 | 0 ms |
| ALL | 4096 | 1245 | 212.9 / **233.5** | +9.7 % | 9034.2 | 104.2 + 31.67 | 136.4 / **145.5** | 28.12 | 0.763 | 0 ms |
| ALL | 4096 | 2478 | 390.4 / **431.5** | +10.5 % | 17981.4 | 104.2 + 63.03 | 168.1 / **186.1** | 55.86 | 1.519 | 0 ms |
| ALL | 8192 | 1258 | 329.4 / **374.6** | +13.7 % | 9173.7 | 208.4 + 31.99 | 241.1 / **250.3** | 30.02 | 0.774 | 0 ms |
| ALL | 8192 | 2503 | 588.5 / **678.5** | +15.3 % | 18252.6 | 208.4 + 63.66 | 273.2 / **291.5** | 59.64 | 1.539 | 0 ms |

The N × median values of report v1 are kept in the JSON (`per_query`, unchanged) and in the column above. Never quote the Paillier online column without the decryption column, the single-use offline precomputation, and the privacy limits of §7 (the clinician sees every Z_i; no binary check, no Guard 1; the RS holds x_i in plaintext).

## 6. Sizes and direction of traffic

| tier | L | query (L ciphertexts), clinician → RS | reply per record | RS storage per record | BFV query ct, clinician → cloud | BFV Z ct per record, cloud → key-holder RS | BFV per patient (cloud storage) |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B, RS → clinician | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| JPT | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B, RS → clinician | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| EAS | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B, RS → clinician | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| EAS | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B, RS → clinician | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| ALL | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B, RS → clinician | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| ALL | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B, RS → clinician | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |

Per query at the BFV N: JPT_L4096 N = 104: Paillier 0.08 MiB RS → clinician vs BFV 26.1 MiB cloud → key-holder RS (the BFV clinician receives only the bit); JPT_L8192 N = 104: Paillier 0.08 MiB RS → clinician vs BFV 26.1 MiB cloud → key-holder RS (the BFV clinician receives only the bit); EAS_L4096 N = 504: Paillier 0.37 MiB RS → clinician vs BFV 126.5 MiB cloud → key-holder RS (the BFV clinician receives only the bit); EAS_L8192 N = 504: Paillier 0.37 MiB RS → clinician vs BFV 126.5 MiB cloud → key-holder RS (the BFV clinician receives only the bit); ALL_L4096 N = 2478: Paillier 1.81 MiB RS → clinician vs BFV 622.0 MiB cloud → key-holder RS (the BFV clinician receives only the bit); ALL_L8192 N = 2503: Paillier 1.83 MiB RS → clinician vs BFV 628.3 MiB cloud → key-holder RS (the BFV clinician receives only the bit). Paillier sizes are raw fixed-width integers (no framing); BFV sizes are OpenFHE binary serialisation (v4).

## 7. Who sees what (no new claim; BFV vs additive HE was compared before: EdalatNejad et al., PoPETs 2023, doi:10.56553/popets-2023-0091, Fig. 8; Titus et al. 2018 [PERLU VERIFIKASI])

| party | Paillier WP4b-A (this run) | BFV C1 single key (WP4 v4) |
|---|---|---|
| clinician | holds the key; sees Z_i of EVERY record exactly (score, bounds on c_i and |x_i|, |x_i| mod (a+b); alleles via 2-query differentials) | sends [[q]]; sees only what the key holder releases |
| RS / cloud | holds x_i in plaintext; sees only ciphertexts of q (IND-CPA) and learns nothing of q under semi-honest behaviour, but sees the public τ = a/b and the clinician's identity and number of queries; must re-randomise every reply (else supp(x_i) leaks, §3) | cloud sees ciphertexts, the public τ and the query count; confidentiality of q against the cloud rests on non-collusion of cloud and key-holder RS (WP4 v4 §10) |
| key holder ≠ clinician | n/a (clinician is the key holder) | hospital key holder decrypts |q|, γ and Z_i → learns c_i for all i and much of q (CLAUDE.md §7 2026-12-01); closed only in J1 |
| query validity | none enforceable by the RS beyond group membership (one gcd on ∏C_j) and its own [[|q|]]: q_j ∈ {0,1} and Guard 1 (1 ≤ |q| ≤ w_max) are NOT enforced (q = 0 reveals |x_i| = −Z_i/a for all N records in one query; q_j = 2^j reveals ~3,050 loci per query in a 3072-bit plaintext; both are analysis from REV28 m4, NOT tested here); a fix needs O(L) ZK proofs | k = 3 random binary checks + |q| range (Q30) |
| output | exact Z_i (Mode B only; 1 bit would need an interactive comparison) | key holder releases the bit |

## 8. Resources and machine state (recorded automatically)

Machine at start: governor `powersave`, cur 3900011 kHz (max 4100000), RAM 31.2 GiB total, MemAvailable 20.1 GiB, swap 6.64 of 8.0 GiB free, loadavg ['1.43', '1.66', '1.76'].

**Whole run (REV28 M1):** process_cpu_s 12263.9 s of wall 12273.6 s (99.92 %), ru_majflt 0, ru_nivcsw 767995, Threads 1, VmHWM 204 MiB.

| tier | L | wall (s) | CPU (s) | peak RSS (MiB) | loadavg1 start→end | MemAvailable start→end (GiB) | swap free start→end (GiB) | governor |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1099.0 | 1098.2 | 189 | 1.57→1.44 | 19.9→20.0 | 6.64→6.64 | powersave |
| JPT | 8192 | 2137.9 | 2136.7 | 199 | 1.44→1.45 | 20.0→19.9 | 6.64→6.64 | powersave |
| EAS | 4096 | 1272.4 | 1271.0 | 199 | 1.45→1.87 | 19.9→20.0 | 6.64→6.64 | powersave |
| EAS | 8192 | 2341.4 | 2339.6 | 200 | 1.87→1.62 | 20.0→20.0 | 6.64→6.64 | powersave |
| ALL | 4096 | 2203.9 | 2202.3 | 202 | 1.62→1.75 | 20.0→20.0 | 6.64→6.64 | powersave |
| ALL | 8192 | 3170.4 | 3167.6 | 204 | 1.75→1.86 | 20.0→19.9 | 6.64→6.64 | powersave |

**Paillier run vs BFV v4 run** (both values from the two JSONs; loadavg1 and MemAvailable over the per-configuration start/end samples):

| | started | wall (s) | CPU (s) | CPU/wall | ru_majflt | ru_nivcsw | swap free start→end (GiB) | MemAvailable (GiB) | loadavg1 | governor |
|---|---|---|---|---|---|---|---|---|---|---|
| Paillier WP4b-A v1 | 2026-12-07T01:46:43+09:00 | 12273.6 | 12263.9 | 99.92 % | 0 | 767995 | 6.64→6.64 of 8.0 | 19.9–20.0 | 1.44–1.87 | powersave |
| BFV WP4 v4 | 2026-12-07 01:11:28 JST | 2058.2 | 2056.6 | 99.92 % | 0 | 92088 | 6.64→6.64 of 8.0 | 19.6–19.7 | 0.81–2.38 | powersave |

Raw data (gzip CSV, streamed during the v1 run; unchanged, re-hashed at render):

- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-07_raw_timing.csv.gz`: 686824 rows, sha256 `762c58d4b676cfe12f821975d27072a039f783ea2bed898406af0ed33ea0ebba` (same at render: True)
- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-07_raw_pairs.csv.gz`: 264880 rows, sha256 `b9ec4fde4cb88d168aae8b354750f7cb8284f39f3fb62a2cc6a4d0312b9d945f` (same at render: True)
- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-07_raw_synthetic.csv.gz`: 23 rows, sha256 `a0935b4d95b6d16a51a3cc547a97c7419394247c415f38ac6493de042f93157b` (same at render: True)

## 9. Not covered (written, not claimed closed)

- 1-bit release (interactive comparison): not implemented; the clinician decrypts the exact Z_i of every record
- malicious clinician: q_j in {0,1} and |q| range are NOT checked (needs O(L) zero-knowledge proofs); no query budget
- CRT encryption by the key holder, packing / Damgard-Jurik, native code, multi-core: not used in the main tables
- network transfer and protocol framing: sizes are raw fixed-width ciphertext bytes only
- machine: shared desktop, governor powersave (frequency not fixed), not a dedicated idle machine; BFV v4 and Paillier are separate runs with different swap/memory state (§5, §8)
- the per-record Paillier cost depends on |x_i|; per-query numbers are for these cohorts' |x_i| distributions (§4, §5)

## 10. Automatic checks of the v1 run (all fed the exit code)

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

Exit code of the v1 run: 0. Independent check of this v2 report and the raw data: `experiments/scripts/wp4b_paillier_raw_verify_v2.py`.

## 11. Provenance (REV28 m5)

- The smoke subset (`smoke_subset/`, labelled SMOKE, not for any table) was produced by the script with sha256 `6cc286f2…`; the script was then edited (output stem tagged with the tier subset for split runs only) and the full run used sha256 `2d7f6018bfc14d9e5937811d0af985867424d01d393ea28328014e54e9f1fae5`, which is the file in the repository now. The smoke numbers are not used anywhere.
- The data-producing script `experiments/scripts/wp4b_paillier_final.py` (v1) is unchanged. `experiments/scripts/wp4b_paillier_final_v2.py` carries the m3/m6 fixes for future runs and was not used for these data.

## 12. Scope note

Protocol-step lower bound for the clinician-key Paillier variant (WP4b-A): what the protocol steps cost in phe/gmpy2, not an optimised implementation and not a like-for-like security comparison with BFV C1 (§7).

## 13. Changes v1 → v2 (REV28)

- M1: §5 and §8 disclose that the BFV v4 numbers are from a separate run with different swap/MemAvailable/loadavg (quoted from both JSONs); whole-run process_cpu_s, ru_majflt, ru_nivcsw, Threads printed; §9 lists the machine limitation.
- M2: per-query scan measured from the raw data (sums over the actual test records) and N × mean next to N × median; totals excluding and including the clinician decryption; the Paillier offline r^N part is labelled single-use per query, BFV precomputation per query = 0 ms (one-time DB encryption).
- m1: verifier v2 (`wp4b_paillier_raw_verify_v2.py`) checks every per_query field (incl. the BFV v4 values against the v4 JSON), keygen and micro-benchmark rows, query encryption total = offline + online, is_positive against the TSV, and all v2 numbers.
- m2: re-randomisation scope (counts from raw_pairs) and a = 1 on every primary τ (with the large-a cost) written in §2.
- m3: v1 run shown unaffected from the raw data; the hard error is in the run script v2 only.
- m4: §6 traffic direction per query; §7 τ/query count visible to the RS, non-collusion assumption for BFV C1, Guard 1 not enforceable by the Paillier RS.
- m5: provenance note §11.
- m6: header no longer repeats the 'implementation-time' phrase; signed interval written [-(N-1)/2, +(N-1)/2].
