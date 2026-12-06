# WP4b-A — Paillier baseline (clinician key) — SYNTHETIC_spikein_REAL_bg (v1, 2026-12-06)

**PROTOCOL-STEP LOWER BOUND** (not an implementation-time lower bound): Clinician-key Paillier evaluation of [[Z_i]] (WP4b-A) = protocol-step lower bound (not an implementation-time lower bound: phe/gmpy2 in Python, no CRT encryption, no packing). A 1-bit release needs an interactive comparison (Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004), not implemented or measured.

**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0) + SYNTHETIC control/edge vectors. Every test query is a SYNTHETIC spike-in case on the REAL background. Same pairs and τ as WP4 v4 (BFV). Controlled benchmark, not clinical data. **SMOKE SUBSET — not for any table.**

Script `experiments/scripts/wp4b_paillier_final.py` (sha256 `6cc286f2e7062a05bf4fcd43dc08012d76a5b3ee69d440b8688826687dcd775b`). Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, phe 1.5.0, gmpy2 2.3.2 (GMP 6.3.0), phe uses gmpy2: True. Wall 372.7 s. Arguments: `{"data_label": "SYNTHETIC_spikein_REAL_bg", "manifest": "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json", "tiers": ["JPT"], "L": [4096, 8192], "key_bits": 3072, "w_max": 500, "keygen_reps": 3, "warmup": 3, "warmup_query_cts": 256, "micro_reps": 50, "max_queries": 1, "max_pairs_per_query": 20, "smoke": true, "seed": 20261206, "out_dir": null}`.

Inputs (+ BFV v4 JSON) SHA-256 identical before/after: **True**.

## 1. Key and validity assumptions

Modulus 3072 bit (≈128-bit security); ciphertext 768 B. Key generation (phe, 3 reps after 1 warm-up): median 199.5212 ms, p95 398.698 ms. Key validity per configuration key: JPT_L4096: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}; JPT_L8192: {'gcd_N_phiN_eq_1': True, 'p_q_equal_bitlength': True, 'g_eq_N_plus_1': True}. gcd(N, φ(N)) = 1 is checked with the secret key (in deployment: assumption of a valid public key); gcd(C_j, N) = 1 for all j is checked by the RS with ONE gcd on [[|q|]] = ∏ C_j per query: JPT_L4096 True, JPT_L8192 True.

## 2. Correctness (Paillier vs plaintext Fraction and vs BFV v4 raw_pairs, same pairs and τ)

| tier | L | τ | BFV t | pairs | mismatch Z (plain) | mismatch bit (Fraction) | BFV rows matched | mismatch Z (BFV) | mismatch bit (BFV) | Z range | Paillier TP/FP/FN/TN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 1/124 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 129] | 1/7/2/10 |
| JPT | 4096 | 1/125 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 131] | 1/7/2/10 |
| JPT | 4096 | 1/110 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 101] | 1/3/2/14 |
| JPT | 4096 | 1/157 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 195] | 3/8/0/9 |
| JPT | 4096 | 516/1547 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-69660, -45925] | 0/0/3/17 |
| JPT | 4096 | 1/1033 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 1947] | 3/8/0/9 |
| JPT | 4096 | 1/64 | 65537 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 9] | 1/1/2/16 |
| JPT | 4096 | 32/97 | 65537 | 20 | 0 | 0 | 20 | 0 | 0 | [-4320, -2847] | 0/0/3/17 |
| JPT | 4096 | 1/66 | 65537 | 20 | 0 | 0 | 20 | 0 | 0 | [-135, 13] | 1/1/2/16 |
| JPT | 8192 | 1/219 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-270, 416] | 3/11/0/6 |
| JPT | 8192 | 1/143 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-270, 188] | 3/10/0/7 |
| JPT | 8192 | 1/138 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-270, 173] | 2/10/1/7 |
| JPT | 8192 | 2/297 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-540, 409] | 3/10/0/7 |
| JPT | 8192 | 516/1547 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-142418, -102169] | 0/0/3/17 |
| JPT | 8192 | 1/1033 | 1032193 | 20 | 0 | 0 | 20 | 0 | 0 | [-270, 2858] | 3/14/0/3 |
| JPT | 8192 | 1/56 | 65537 | 20 | 0 | 0 | 20 | 0 | 0 | [-270, -73] | 0/0/3/17 |
| JPT | 8192 | 32/97 | 65537 | 20 | 0 | 0 | 20 | 0 | 0 | [-8830, -6335] | 0/0/3/17 |
| JPT | 8192 | 1/66 | 65537 | 20 | 0 | 0 | 20 | 0 | 0 | [-270, -43] | 0/0/3/17 |

Total pair × τ evaluations: 360; BFV v4 rows matched 360 of 9180 in scope; Z/bit mismatches vs plain 0, vs BFV 0. Guard 2 is not relevant for Paillier (plaintext space Z_N, |Z| ≤ 142418 ≪ N/2).

## 3. SYNTHETIC controls

- split_encrypt_equals_phe_raw_encrypt: PASS
- rerandomise_keeps_plaintext_changes_ciphertext: PASS
- dropped_shared_position_changes_Z: PASS
- attack_without_rerandomisation_recovers_supp_x: PASS
- attack_with_rerandomisation_fails: PASS
- edge_vectors_exact_at_bfv_wrapping_taus: PASS
- REV16b attack demo (r_j = p_j, SYNTHETIC L = 200): {"L": 200, "q_weight": 30, "x_weight": 20, "tau": "2/9", "Z_plain": -12, "Z_without_rr": -12, "Z_with_rr": -12, "recovered_without_rr": "20/20 (exact: True)", "recovered_with_rr_exact": false}
- Edge vectors |q| = |x_i| = 500 (L = 1000, SYNTHETIC), τ that bound or wrap in BFV: 516/1547 disjoint_500_500 Z=-516000 (exact); 516/1547 identical_500 Z=515500 (exact); 1/1033 disjoint_500_500 Z=-1000 (exact); 1/1033 identical_500 Z=516000 (exact); 517/1549 disjoint_500_500 Z=-517000 (exact); 517/1549 identical_500 Z=516000 (exact); 1/1034 disjoint_500_500 Z=-1000 (exact); 1/1034 identical_500 Z=516500 (exact); 32/97 disjoint_500_500 Z=-32000 (exact); 32/97 identical_500 Z=32500 (exact); 1/66 disjoint_500_500 Z=-1000 (exact); 1/66 identical_500 Z=32500 (exact); 33/100 disjoint_500_500 Z=-33000 (exact); 33/100 identical_500 Z=33500 (exact); 1/67 disjoint_500_500 Z=-1000 (exact); 1/67 identical_500 Z=33000 (exact); 33/98 disjoint_500_500 Z=-33000 (exact); 33/98 identical_500 Z=32500 (exact)

## 4. Latency (ms; median / p95 / mean ± std (n); warm-up excluded, kept raw)

| tier | L | clin_query_encrypt_total_ms | clin_query_encrypt_offline_rN_ms | clin_query_encrypt_online_ms | rs_norm_sum_ms | rs_gcd_check_ms | rs_norm_invert_ms | rs_norm_pow_a_primary_ms | rs_inner_product_ms | rs_affine_Z_primary_ms | rs_eval_per_pair_ms | rs_rerand_offline_rN_ms | rs_rerand_online_mul_ms | rs_online_per_pair_ms | clin_decrypt_Z_ms |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 104266.2083 / 104266.2083 / 104266.2083 ± 0.0 (1) | 104262.977 / 104262.977 / 104262.977 ± 0.0 (1) | 3.2313 / 3.2313 / 3.2313 ± 0.0 (1) | 31.4695 / 31.4695 / 31.4695 ± 0.0 (1) | 0.0291 / 0.0291 / 0.0291 ± 0.0 (1) | 0.0645 / 0.0645 / 0.0645 ± 0.0 (1) | 0.0036 / 0.0036 / 0.0036 ± 0.0 (1) | 0.4995 / 0.6203 / 0.5016 ± 0.0941 (20) | 0.1249 / 0.1327 / 0.1254 ± 0.0031 (20) | 0.6232 / 0.7449 / 0.6271 ± 0.0937 (20) | 25.3821 / 25.7539 / 25.4483 ± 0.1639 (20) | 0.0119 / 0.013 / 0.0119 ± 0.0007 (20) | 0.6348 / 0.7567 / 0.639 ± 0.0936 (20) | 7.1715 / 7.2533 / 7.1763 ± 0.04 (20) |
| JPT | 8192 | 208717.4992 / 208717.4992 / 208717.4992 ± 0.0 (1) | 208710.8842 / 208710.8842 / 208710.8842 ± 0.0 (1) | 6.615 / 6.615 / 6.615 ± 0.0 (1) | 63.0665 / 63.0665 / 63.0665 ± 0.0 (1) | 0.0298 / 0.0298 / 0.0298 ± 0.0 (1) | 0.0648 / 0.0648 / 0.0648 ± 0.0 (1) | 0.0034 / 0.0034 / 0.0034 ± 0.0 (1) | 1.0096 / 1.2555 / 1.0346 ± 0.1569 (20) | 0.1102 / 0.1166 / 0.1113 ± 0.0028 (20) | 1.1187 / 1.3716 / 1.1459 ± 0.1576 (20) | 25.6956 / 25.9613 / 25.6484 ± 0.2228 (20) | 0.012 / 0.0132 / 0.0121 ± 0.0005 (20) | 1.1306 / 1.3836 / 1.1581 ± 0.1574 (20) | 7.1737 / 7.2866 / 7.1914 ± 0.0612 (20) |

Optional micro-benchmark (key holder only, NOT in the main tables): r^N standard 25.4623 ms vs CRT 14.0054 ms (n = 50; equal: True).

## 5. Paillier vs BFV v4 (per pair and per query, medians; BFV from the v4 JSON, primary τ at t = 1032193)

| tier | L | Paillier RS eval/pair | + rerand online | rerand offline r^N | clin decrypt Z | BFV server_eval_per_pair (t=1032193) | BFV decrypt Z |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 0.6232 (p95 0.7449) | 0.6348 (p95 0.7567) | 25.3821 | 7.1715 | 22.602 (p95 23.185) | 0.617 |
| JPT | 8192 | 1.1187 (p95 1.3716) | 1.1306 (p95 1.3836) | 25.6956 | 7.1737 | 23.912 (p95 24.496) | 0.617 |

Per query (same N as the BFV v4 formula). Paillier online = clinician online encryption + RS per-query steps + N × (inner product + affine + online re-randomisation); offline = clinician L × r^N + RS N × r^N. BFV online = query encryption + |q| recompute + k = 3 binary checks + key-holder policy decryption + N × server_eval_per_pair (v4; BFV has no offline r^N component; its DB encryption is offline and not counted).

| tier | L | N | Paillier online (ms) | + N × decrypt (ms) | offline clin + RS (ms) | no precomputation total (ms) | BFV online t=1032193 (ms) | + N × decrypt (ms) | BFV online t=65537 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 51 | 67.2 | 365.7 | 104263.0 + 1294.5 | 105624.7 | 1252.4 | 31.5 | 1252.9 |
| JPT | 4096 | 104 | 100.8 | 745.8 | 104263.0 + 2639.7 | 107003.5 | 2450.3 | 64.2 | 2451.9 |
| JPT | 8192 | 51 | 127.4 | 365.9 | 208710.9 + 1310.5 | 210148.8 | 1319.9 | 31.5 | 1319.5 |
| JPT | 8192 | 104 | 187.4 | 746.1 | 208710.9 + 2672.3 | 211570.6 | 2587.3 | 64.2 | 2586.5 |

## 6. Sizes

| tier | L | query (L ciphertexts) | response per record | RS storage per record | BFV query ct | BFV Z ct | BFV per patient |
|---|---|---|---|---|---|---|---|
| JPT | 4096 | 3072.0 KiB (4096 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |
| JPT | 8192 | 6144.0 KiB (8192 × 768 B) | 768 B | plaintext x_i | 256.8 KiB | 257.0 KiB | 513.7 KiB |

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

Machine at start: governor `powersave`, cur 3899978 kHz (max 4100000), RAM 31.2 GiB total, MemAvailable 20.0 GiB, swap 6.64 of 8.0 GiB free, loadavg ['2.00', '2.29', '2.04'].

| tier | L | wall (s) | CPU (s) | peak RSS (MiB) | loadavg1 start→end | MemAvailable start→end (GiB) | swap free start→end (GiB) | governor |
|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 113.0 | 112.9 | 41 | 2.43→2.56 | 19.7→20.2 | 6.64→6.64 | powersave |
| JPT | 8192 | 217.6 | 217.6 | 48 | 2.56→1.80 | 20.2→20.2 | 6.64→6.64 | powersave |

Raw data (gzip CSV, streamed during the run):

- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/smoke_subset/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_SMOKE_v1_2026-12-06_raw_timing.csv.gz`: 1116 rows, sha256 `14c411abf0be49bb5aa07052948541d682e4c659a70efb0294f5669fa40517f9`
- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/smoke_subset/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_SMOKE_v1_2026-12-06_raw_pairs.csv.gz`: 360 rows, sha256 `5ad57ef9b28d4c38707220bf223e97f396c426a8bf8ff452318612627968cddf`
- `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/smoke_subset/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_SMOKE_v1_2026-12-06_raw_synthetic.csv.gz`: 23 rows, sha256 `26af5562438c3074e178fc87b81eafef88e5f72d884537e0170bc772e02561d4`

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
- every_bfv_v4_row_matched_exactly_once: SKIPPED (smoke subset)
- all_pairs_evaluated: SKIPPED (smoke subset)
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
