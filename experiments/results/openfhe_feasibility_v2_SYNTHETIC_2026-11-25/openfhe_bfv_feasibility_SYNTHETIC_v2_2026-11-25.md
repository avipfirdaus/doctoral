# OpenFHE BFV feasibility — SYNTHETIC (OFHE1 v2, 2026-11-25)

Script: `experiments/scripts/openfhe_bfv_feasibility_v2.py` (v2; v1 results in `openfhe_feasibility_SYNTHETIC_2026-11-25/`). Data: **SYNTHETIC** deterministic vectors (seed 20261125); not WP4, no REAL data, no carrier matrix. Z decrypted only in this test harness.

Environment: Intel(R) Core(TM) i5-9400 CPU @ 2.90GHz, 6 logical CPUs, OMP_NUM_THREADS=1, Linux-7.0.0-43-generic-x86_64-with-glibc2.39, Python 3.12.3, openfhe-python 1.6.1.0, numpy 2.5.5.

## Parameters and rotations

| L | t | n | log2 q | security | column rotations | row-swap | automorphism keys | relin key | rot+swap keys |
|---|---|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 8192 | 120.0 | HEStd_128_classic | 12 | no | 12 | 513.1 KiB | 6.01 MiB |
| 4096 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 12 | no | 12 | 513.1 KiB | 6.01 MiB |
| 8192 | 65537 | 8192 | 120.0 | HEStd_128_classic | 12 | yes (aut. 16383) | 13 | 513.1 KiB | 6.51 MiB |
| 8192 | 1032193 | 8192 | 120.0 | HEStd_128_classic | 12 | yes (aut. 16383) | 13 | 513.1 KiB | 6.51 MiB |

## Exactness (encrypted vs plaintext set-operation reference)

| L | t | cases | Z evaluations | mismatch ⟨q,x⟩ | mismatch Z | mismatch bit | Z = 0 pairs | Z range | ±(t−1)/2 |
|---|---|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 119 | 461 | 0 | 0 | 0 | 8 | [-32000, 32500] | ±32768 |
| 4096 | 1032193 | 119 | 475 | 0 | 0 | 0 | 8 | [-516000, 516000] | ±516096 |
| 8192 | 65537 | 121 | 475 | 0 | 0 | 0 | 11 | [-32000, 32500] | ±32768 |
| 8192 | 1032193 | 121 | 493 | 0 | 0 | 0 | 11 | [-516000, 516000] | ±516096 |

## Guard 2 (proactive, before encryption; w = w_max)

- L=4096, t=65537: accepted ['1/2', '1/3', '1/5', '1/20', '1/1', '1/66', '32/33']; rejected ['1/1033', '516/517']; must-reject tests → 1/100: rejected, 1/67: rejected, 33/34: rejected, 2/4: rejected, 3/2: rejected, 0/1: rejected
- L=4096, t=1032193: accepted ['1/2', '1/3', '1/5', '1/20', '1/1', '1/66', '32/33', '1/1033', '516/517']; rejected []; must-reject tests → 1/1034: rejected, 517/518: rejected, 2/4: rejected, 3/2: rejected, 0/1: rejected
- L=8192, t=65537: accepted ['1/2', '1/3', '1/5', '1/20', '1/1', '1/66', '32/33']; rejected ['1/1033', '516/517']; must-reject tests → 1/100: rejected, 1/67: rejected, 33/34: rejected, 2/4: rejected, 3/2: rejected, 0/1: rejected
- L=8192, t=1032193: accepted ['1/2', '1/3', '1/5', '1/20', '1/1', '1/66', '32/33', '1/1033', '516/517']; rejected []; must-reject tests → 1/1034: rejected, 517/518: rejected, 2/4: rejected, 3/2: rejected, 0/1: rejected

## Timing (ms; separate timer per operation, after warmup) — median / p95 / mean ± std

| L | t | operation | n | median | p95 | mean | std |
|---|---|---|---|---|---|---|---|
| 4096 | 65537 | encrypt_vector | 232 | 4.508 | 4.71 | 4.515 | 0.118 |
| 4096 | 65537 | encrypt_norm | 232 | 4.464 | 4.64 | 4.459 | 0.101 |
| 4096 | 65537 | evalmult_ct_ct | 116 | 6.826 | 7.04 | 6.83 | 0.168 |
| 4096 | 65537 | slot_sum_manual | 116 | 14.993 | 15.447 | 14.989 | 0.293 |
| 4096 | 65537 | affine_Z_single_tau | 440 | 0.32 | 0.362 | 0.324 | 0.023 |
| 4096 | 65537 | decrypt_Z_test_only | 440 | 0.534 | 0.577 | 0.539 | 0.02 |
| 4096 | 65537 | online_per_pair | 440 | 31.152 | 31.996 | 31.124 | 0.482 |
| 4096 | 1032193 | encrypt_vector | 232 | 4.485 | 4.68 | 4.497 | 0.112 |
| 4096 | 1032193 | encrypt_norm | 232 | 4.444 | 4.61 | 4.441 | 0.102 |
| 4096 | 1032193 | evalmult_ct_ct | 116 | 6.839 | 7.087 | 6.83 | 0.135 |
| 4096 | 1032193 | slot_sum_manual | 116 | 14.846 | 15.248 | 14.9 | 0.238 |
| 4096 | 1032193 | affine_Z_single_tau | 448 | 0.318 | 0.37 | 0.324 | 0.026 |
| 4096 | 1032193 | decrypt_Z_test_only | 448 | 0.566 | 0.603 | 0.573 | 0.024 |
| 4096 | 1032193 | online_per_pair | 448 | 31.023 | 31.793 | 31.002 | 0.416 |
| 8192 | 65537 | encrypt_vector | 236 | 4.481 | 4.663 | 4.485 | 0.101 |
| 8192 | 65537 | encrypt_norm | 236 | 4.427 | 4.637 | 4.432 | 0.116 |
| 8192 | 65537 | evalmult_ct_ct | 118 | 6.831 | 7.155 | 6.825 | 0.161 |
| 8192 | 65537 | slot_sum_manual | 118 | 16.207 | 16.701 | 16.189 | 0.272 |
| 8192 | 65537 | affine_Z_single_tau | 454 | 0.32 | 0.362 | 0.323 | 0.022 |
| 8192 | 65537 | decrypt_Z_test_only | 454 | 0.534 | 0.576 | 0.54 | 0.023 |
| 8192 | 65537 | online_per_pair | 454 | 32.358 | 33.111 | 32.281 | 0.491 |
| 8192 | 1032193 | encrypt_vector | 236 | 4.478 | 4.731 | 4.498 | 0.115 |
| 8192 | 1032193 | encrypt_norm | 236 | 4.432 | 4.647 | 4.441 | 0.114 |
| 8192 | 1032193 | evalmult_ct_ct | 118 | 6.811 | 7.065 | 6.828 | 0.157 |
| 8192 | 1032193 | slot_sum_manual | 118 | 16.139 | 16.722 | 16.164 | 0.32 |
| 8192 | 1032193 | affine_Z_single_tau | 466 | 0.32 | 0.368 | 0.324 | 0.025 |
| 8192 | 1032193 | decrypt_Z_test_only | 466 | 0.561 | 0.609 | 0.569 | 0.025 |
| 8192 | 1032193 | online_per_pair | 466 | 32.33 | 33.109 | 32.27 | 0.478 |

Online per pair = encrypt query vector + query norm + EvalMult + slot sum + affine Z (one τ); DB encryption is offline; decryption is test-only.

| L | t | keygen pk/sk | relin key | 12 rot keys | row-swap key | EvalSum (built-in) |
|---|---|---|---|---|---|---|
| 4096 | 65537 | 1.766 | 2.566 | 30.342 | — | 11.541 |
| 4096 | 1032193 | 1.722 | 2.527 | 29.933 | — | 11.524 |
| 8192 | 65537 | 1.757 | 2.567 | 29.851 | 2.632 | 11.486 |
| 8192 | 1032193 | 1.748 | 2.543 | 30.31 | 2.525 | 11.65 |

(keygen: median of 5 repetitions)

## Sizes (binary serialisation)

| L | t | ct vector | ct norm | ct per patient (vector + norm) | ct Z | public key |
|---|---|---|---|---|---|---|
| 4096 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |
| 4096 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |
| 8192 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |
| 8192 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |

## Row-swap negative control (L = 8192)

- t=65537, row2_only_c20_u40_v40: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=0
- t=65537, overlap_split_both_rows_c20_u60_v60: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=10
- t=1032193, row2_only_c20_u40_v40: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=0
- t=1032193, overlap_split_both_rows_c20_u60_v60: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=10

## Slot leakage (P2: non-disjoint pair, τ = 1/2)

| L | t | ⟨q,x⟩ | leak value (a+b)⟨q,x⟩ | row 1 slots 1..4095 = leak | row 2 slots = leak | row 2 slots = 0 | slots 1..n−1 = leak |
|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 50 | 150 | 4095/4095 | 0/4096 | 4096/4096 | 4095/8191 |
| 4096 | 1032193 | 50 | 150 | 4095/4095 | 0/4096 | 4096/4096 | 4095/8191 |
| 8192 | 65537 | 50 | 150 | 4095/4095 | 4096/4096 | 0/4096 | 8191/8191 |
| 8192 | 1032193 | 50 | 150 | 4095/4095 | 4096/4096 | 0/4096 | 8191/8191 |

Rotate-and-add replicates <q,x> into every slot it sums over (row 1 only for L=4096, both rows after the row-swap for L=8192); norms sit only in slot 0, so those slots of [[Z]] hold (a+b)<q,x>. Must be masked/removed before Enc2Share in J1 (see masking_experiment). Recorded only.

## Masking experiment (P1; decrypt success out of reps, fresh encryption each rep; noise test only, not an Enc2Share design)

| L | t | depth | log2 q | ct fresh | τ | unmasked (control) | (ip×e₀) then affine | ip×((a+b)e₀) fused | Z×e₀ | Z + additive mask |
|---|---|---|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 1 | 120.0 | 256.8 KiB | 1/2 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 4096 | 65537 | 1 | 120.0 | 256.8 KiB | 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 4096 | 65537 | 2 | 180.0 | 385.0 KiB | 1/2 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 4096 | 65537 | 2 | 180.0 | 385.0 KiB | 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 4096 | 1032193 | 1 | 120.0 | 256.8 KiB | 1/2 | 20/20 | 0/20 | 14/20 | 0/20 | 20/20 |
| 4096 | 1032193 | 1 | 120.0 | 256.8 KiB | 1/1033 | 20/20 | 0/20 | 16/20 | 0/20 | 20/20 |
| 4096 | 1032193 | 2 | 180.0 | 385.0 KiB | 1/2 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 4096 | 1032193 | 2 | 180.0 | 385.0 KiB | 1/1033 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 65537 | 1 | 120.0 | 256.8 KiB | 1/2 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 65537 | 1 | 120.0 | 256.8 KiB | 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 65537 | 2 | 180.0 | 385.0 KiB | 1/2 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 65537 | 2 | 180.0 | 385.0 KiB | 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 1032193 | 1 | 120.0 | 256.8 KiB | 1/2 | 20/20 | 0/20 | 12/20 | 0/20 | 20/20 |
| 8192 | 1032193 | 1 | 120.0 | 256.8 KiB | 1/1033 | 20/20 | 0/20 | 13/20 | 0/20 | 20/20 |
| 8192 | 1032193 | 2 | 180.0 | 385.0 KiB | 1/2 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 1032193 | 2 | 180.0 | 385.0 KiB | 1/1033 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |

## EvalSum cross-check (OpenFHE built-in)

- L=4096, t=65537: match=True, 19 automorphism keys (9.51 MiB)
- L=4096, t=1032193: match=True, 19 automorphism keys (9.51 MiB)
- L=8192, t=65537: match=True, 19 automorphism keys (9.51 MiB)
- L=8192, t=1032193: match=True, 19 automorphism keys (9.51 MiB)

## Guard 1 / input self-tests

- empty_q: rejected
- overweight_q: rejected
- non_binary_q: rejected
- bad_t_65536: rejected
- bad_t_65539: rejected
- bad_t_12289: rejected

## Automatic checks (all feed the exit code)

- zero_mismatch_all_configs: PASS
- guard1_selftest_all_rejected: PASS
- guard2_must_reject_all_rejected: PASS
- row_swap_control_ok: PASS
- evalsum_crosscheck_ok: PASS
- slot_leak_slot0_ok: PASS
- masking_unmasked_control_all_ok: PASS

Exit code: 0
