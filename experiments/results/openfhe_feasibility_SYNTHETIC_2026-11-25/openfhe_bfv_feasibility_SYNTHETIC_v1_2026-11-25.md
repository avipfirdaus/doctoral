# OpenFHE BFV feasibility — SYNTHETIC (OFHE1, 2026-11-25)

Script: `experiments/scripts/openfhe_bfv_feasibility.py`. Data: **SYNTHETIC** deterministic vectors (seed 20261125); not WP4, no REAL data, no carrier matrix. Z decrypted only in this test harness.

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

## Timing (median, ms; separate timer per operation, after warmup)

| L | t | keygen pk/sk | relin key | 12 rot keys | row-swap key | encrypt_vector | encrypt_norm | evalmult_ct_ct | slot_sum_manual | affine_Z_single_tau | decrypt_Z_test_only | EvalSum (built-in) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 1.759 | 2.555 | 30.434 | — | 4.488 | 4.469 | 6.803 | 14.889 | 0.317 | 0.532 | 11.842 |
| 4096 | 1032193 | 1.773 | 2.571 | 30.375 | — | 4.495 | 4.41 | 6.765 | 14.907 | 0.317 | 0.565 | 11.845 |
| 8192 | 65537 | 1.755 | 2.549 | 30.263 | 2.524 | 4.475 | 4.446 | 6.775 | 16.027 | 0.317 | 0.532 | 11.843 |
| 8192 | 1032193 | 1.758 | 2.555 | 30.288 | 2.579 | 4.481 | 4.436 | 6.812 | 16.12 | 0.317 | 0.564 | 11.821 |

## Sizes (binary serialisation)

| L | t | ct vector | ct norm | ct per patient (vector + norm) | ct Z | public key |
|---|---|---|---|---|---|---|
| 4096 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |
| 4096 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |
| 8192 | 65537 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |
| 8192 | 1032193 | 256.8 KiB | 256.8 KiB | 513.7 KiB | 257.0 KiB | 256.8 KiB |

## EvalSum cross-check (OpenFHE built-in)

- L=4096, t=65537: match=True, 19 automorphism keys (9.51 MiB), indices [5, 25, 125, 625, 2641, 4097, 7425, 7937, 8193, 12161, 12225, 12289, 13313, 13793, 14337, 15361, 15873, 16193, 16383]
- L=4096, t=1032193: match=True, 19 automorphism keys (9.51 MiB), indices [5, 25, 125, 625, 2641, 4097, 7425, 7937, 8193, 12161, 12225, 12289, 13313, 13793, 14337, 15361, 15873, 16193, 16383]
- L=8192, t=65537: match=True, 19 automorphism keys (9.51 MiB), indices [5, 25, 125, 625, 2641, 4097, 7425, 7937, 8193, 12161, 12225, 12289, 13313, 13793, 14337, 15361, 15873, 16193, 16383]
- L=8192, t=1032193: match=True, 19 automorphism keys (9.51 MiB), indices [5, 25, 125, 625, 2641, 4097, 7425, 7937, 8193, 12161, 12225, 12289, 13313, 13793, 14337, 15361, 15873, 16193, 16383]

## Row-swap negative control (L = 8192)

- t=65537, row2_only_c20_u40_v40: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=0
- t=65537, overlap_split_both_rows_c20_u60_v60: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=10
- t=1032193, row2_only_c20_u40_v40: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=0
- t=1032193, overlap_split_both_rows_c20_u60_v60: true ⟨q,x⟩=20, slot 0 with row-swap=20, without=10

## Slot leakage note (J1)

- 8191/8191 of slots 1..n−1 of ⟦Z⟧ equal (a+b)⟨q,x⟩ (case disjoint_10_10, τ=1/2). After rotate-and-add every slot holds <q,x>; norms sit only in slot 0, so slots 1..n-1 of [[Z]] equal (a+b)<q,x> (raw intersection, scaled). Mask (e.g. multiply by e_0 or add fresh randomness) before Enc2Share in J1. Recorded only, not implemented here.

## Guard 1 / input self-tests

- empty_q: rejected
- overweight_q: rejected
- non_binary_q: rejected
- bad_t_65536: rejected
- bad_t_65539: rejected
- bad_t_12289: rejected
