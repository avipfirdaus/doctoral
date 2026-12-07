# WP6a — Baseline "shares ≥ k rare variants" vs calibrated Jaccard (plaintext)

**Label:** `SYNTHETIC_spikein_REAL_bg` — controlled benchmark with a synthetic ClinVar spike-in on real 1000G carrier vectors (REAL 1000G chr22 background + SYNTHETIC PLA2G6/ARSA spike-in).  
**Date:** 2026-12-07. **Script:** `experiments/scripts/wp6a_shared_variant_baseline_v1.py` (sha256 `0833323e998bda1b70b423ca791d886cab5bfd5ab8d49a8aa92fec1a5fe5513e`), imports `experiments/scripts/wp4a_plaintext_similarity_v2.py` unchanged (sha256 `db3e8246c53ef9358cc86014c1b22fd2634f516ecbded5590dc412ecdedb8aa9`). Runtime 20.8 s, `OMP_NUM_THREADS=1`.

## Reproduction of the WP4a test pairs
- R0: case lists equal the WP4a cases CSV for every seed and tier.
- R1: 2,400 test AUC/AUPRC values (4 metrics × 5 configurations × 3 tiers × 2 L × 20 seeds) equal the WP4a `auc_runs` CSV (|diff| ≤ 1e-12).
- R2: 2,400 test confusion matrices (WP4a τ, Youden/F1 × both t) equal the WP4a `tau_runs` CSV exactly.
- R3: seed-0 primary test pairs equal the exported WP4 pair files (JPT_L4096: 510, JPT_L8192: 510, EAS_L4096: 2,530, EAS_L8192: 2,530, ALL_L4096: 12,450, ALL_L8192: 12,580 pairs).

## Primary configuration `PLA2G6_M4_m2_p100` — test split, 20 seeds, median [Q1, Q3]

Jaccard τ = WP4a Youden τ at t = 1032193 (the τ of the C1 retrieval table). c_i = ⟨q, x_i⟩ = number of shared rare variants (background + reserved slots).

| Tier, L | AUC Jaccard | AUC c_i | Jaccard@τ TPR | Jaccard@τ FPR | c≥1 TPR | c≥1 FPR | c≥2 TPR | c≥2 FPR | Disagree Z vs c≥1 (pooled %) | of which on positives / negatives (%) |
|---|---|---|---|---|---|---|---|---|---|---|
| JPT, L=4096 | 0.750 [0.722, 0.761] | 0.749 [0.722, 0.768] | 0.76 [0.58, 0.89] | 0.37 [0.25, 0.48] | 0.90 [0.89, 0.94] | 0.50 [0.48, 0.51] | 0.53 [0.51, 0.61] | 0.20 [0.19, 0.22] | 14.50 (1,479/10,200) | 16.67 / 14.04 |
| JPT, L=8192 | 0.675 [0.656, 0.703] | 0.669 [0.646, 0.710] | 0.69 [0.62, 0.77] | 0.41 [0.38, 0.49] | 0.96 [0.93, 0.98] | 0.72 [0.69, 0.73] | 0.71 [0.67, 0.78] | 0.43 [0.41, 0.44] | 28.00 (2,856/10,200) | 24.89 / 28.67 |
| EAS, L=4096 | 0.873 [0.856, 0.889] | 0.875 [0.856, 0.895] | 0.77 [0.74, 0.82] | 0.07 [0.07, 0.08] | 0.82 [0.78, 0.87] | 0.08 [0.07, 0.09] | 0.23 [0.18, 0.27] | 0.01 [0.01, 0.01] | 0.84 (426/50,600) | 6.89 / 0.62 |
| EAS, L=8192 | 0.857 [0.836, 0.867] | 0.857 [0.835, 0.870] | 0.80 [0.72, 0.83] | 0.13 [0.12, 0.14] | 0.83 [0.80, 0.87] | 0.14 [0.13, 0.15] | 0.28 [0.24, 0.31] | 0.03 [0.02, 0.03] | 1.60 (809/50,600) | 8.00 / 1.36 |
| ALL, L=4096 | 0.896 [0.886, 0.916] | 0.888 [0.880, 0.910] | 0.80 [0.77, 0.87] | 0.03 [0.03, 0.05] | 0.82 [0.80, 0.87] | 0.05 [0.04, 0.06] | 0.18 [0.16, 0.21] | 0.01 [0.01, 0.01] | 1.12 (2,784/249,060) | 2.78 / 1.11 |
| ALL, L=8192 | 0.885 [0.875, 0.905] | 0.875 [0.866, 0.897] | 0.80 [0.76, 0.84] | 0.06 [0.06, 0.08] | 0.84 [0.82, 0.87] | 0.09 [0.08, 0.10] | 0.20 [0.18, 0.23] | 0.02 [0.02, 0.03] | 1.86 (4,683/251,700) | 5.33 / 1.84 |

Disagreement = pairs where I(Z_i ≥ 0) ≠ I(c_i ≥ 1). Every disagreement is "c_i ≥ 1 but Z_i < 0" (Z_i ≥ 0 implies c_i ≥ 1 under Guard 1; checked: 0 pairs with Z_i ≥ 0 and c_i = 0).

### Calibrated integer rule c_i ≥ k* (k* chosen on the calibration split, Youden)

| Tier, L | k* counts over seeds | TPR | FPR | Disagree Z vs c≥2 (pooled %) |
|---|---|---|---|---|
| JPT, L=4096 | {'1': 14, '2': 6} | 0.89 [0.59, 0.93] | 0.49 [0.21, 0.51] | 17.17 |
| JPT, L=8192 | {'1': 2, '2': 16, '3': 2} | 0.71 [0.67, 0.78] | 0.43 [0.41, 0.44] | 7.04 |
| EAS, L=4096 | {'1': 20} | 0.82 [0.78, 0.87] | 0.08 [0.07, 0.09] | 7.89 |
| EAS, L=8192 | {'1': 20} | 0.83 [0.80, 0.87] | 0.14 [0.13, 0.15] | 11.66 |
| ALL, L=4096 | {'1': 20} | 0.82 [0.80, 0.87] | 0.05 [0.04, 0.06] | 3.44 |
| ALL, L=8192 | {'1': 20} | 0.84 [0.82, 0.87] | 0.09 [0.08, 0.10] | 5.12 |

## All configurations (test split, median over 20 seeds)

| Config | Tier, L | AUC Jaccard | AUC c_i | ΔAUC (c − J) median [Q1, Q3] | Disagree Z(Youden, t=1032193) vs c≥1 (%) |
|---|---|---|---|---|---|
| PLA2G6_M4_m2_p100 | JPT, L=4096 | 0.750 [0.722, 0.761] | 0.749 [0.722, 0.768] | 0.002 [-0.004, 0.009] | 14.50 |
| PLA2G6_M4_m2_p100 | JPT, L=8192 | 0.675 [0.656, 0.703] | 0.669 [0.646, 0.710] | 0.002 [-0.006, 0.008] | 28.00 |
| PLA2G6_M4_m2_p100 | EAS, L=4096 | 0.873 [0.856, 0.889] | 0.875 [0.856, 0.895] | 0.001 [-0.001, 0.003] | 0.84 |
| PLA2G6_M4_m2_p100 | EAS, L=8192 | 0.857 [0.836, 0.867] | 0.857 [0.835, 0.870] | 0.001 [-0.003, 0.005] | 1.60 |
| PLA2G6_M4_m2_p100 | ALL, L=4096 | 0.896 [0.886, 0.916] | 0.888 [0.880, 0.910] | -0.005 [-0.008, -0.005] | 1.12 |
| PLA2G6_M4_m2_p100 | ALL, L=8192 | 0.885 [0.875, 0.905] | 0.875 [0.866, 0.897] | -0.009 [-0.010, -0.007] | 1.86 |
| PLA2G6_M4_m2_p085 | JPT, L=4096 | 0.674 [0.633, 0.744] | 0.670 [0.648, 0.741] | 0.001 [-0.008, 0.011] | 12.27 |
| PLA2G6_M4_m2_p085 | JPT, L=8192 | 0.623 [0.587, 0.672] | 0.622 [0.595, 0.671] | -0.002 [-0.007, 0.009] | 23.48 |
| PLA2G6_M4_m2_p085 | EAS, L=4096 | 0.826 [0.754, 0.845] | 0.825 [0.753, 0.844] | 0.000 [-0.002, 0.003] | 1.18 |
| PLA2G6_M4_m2_p085 | EAS, L=8192 | 0.800 [0.743, 0.836] | 0.802 [0.742, 0.836] | 0.002 [-0.002, 0.004] | 1.75 |
| PLA2G6_M4_m2_p085 | ALL, L=4096 | 0.826 [0.802, 0.849] | 0.820 [0.795, 0.842] | -0.005 [-0.007, -0.003] | 1.21 |
| PLA2G6_M4_m2_p085 | ALL, L=8192 | 0.816 [0.784, 0.836] | 0.807 [0.776, 0.829] | -0.007 [-0.009, -0.004] | 1.83 |
| PLA2G6_M3_m2_p100 | JPT, L=4096 | 0.830 [0.816, 0.842] | 0.825 [0.806, 0.850] | -0.000 [-0.007, 0.010] | 17.66 |
| PLA2G6_M3_m2_p100 | JPT, L=8192 | 0.740 [0.720, 0.761] | 0.744 [0.710, 0.761] | -0.002 [-0.008, 0.005] | 29.48 |
| PLA2G6_M3_m2_p100 | EAS, L=4096 | 0.973 [0.965, 0.975] | 0.973 [0.968, 0.975] | 0.001 [-0.001, 0.004] | 0.70 |
| PLA2G6_M3_m2_p100 | EAS, L=8192 | 0.946 [0.940, 0.955] | 0.950 [0.941, 0.953] | 0.001 [-0.003, 0.006] | 1.47 |
| PLA2G6_M3_m2_p100 | ALL, L=4096 | 0.987 [0.983, 0.989] | 0.980 [0.976, 0.984] | -0.006 [-0.008, -0.004] | 1.11 |
| PLA2G6_M3_m2_p100 | ALL, L=8192 | 0.972 [0.965, 0.974] | 0.960 [0.957, 0.966] | -0.009 [-0.011, -0.006] | 1.89 |
| ARSA_M5_m2_p100 | JPT, L=4096 | 0.712 [0.689, 0.742] | 0.710 [0.680, 0.756] | -0.000 [-0.005, 0.012] | 11.14 |
| ARSA_M5_m2_p100 | JPT, L=8192 | 0.647 [0.613, 0.696] | 0.650 [0.616, 0.699] | 0.002 [-0.006, 0.011] | 28.51 |
| ARSA_M5_m2_p100 | EAS, L=4096 | 0.818 [0.808, 0.836] | 0.818 [0.806, 0.840] | 0.002 [-0.001, 0.003] | 0.83 |
| ARSA_M5_m2_p100 | EAS, L=8192 | 0.799 [0.786, 0.812] | 0.803 [0.788, 0.819] | 0.001 [-0.003, 0.006] | 1.56 |
| ARSA_M5_m2_p100 | ALL, L=4096 | 0.832 [0.823, 0.859] | 0.829 [0.817, 0.852] | -0.005 [-0.007, -0.004] | 1.12 |
| ARSA_M5_m2_p100 | ALL, L=8192 | 0.820 [0.804, 0.849] | 0.815 [0.796, 0.837] | -0.007 [-0.008, -0.004] | 1.79 |
| PLA2G6_M10_m2_p100 | JPT, L=4096 | 0.603 [0.558, 0.655] | 0.609 [0.555, 0.659] | 0.004 [-0.002, 0.014] | 12.89 |
| PLA2G6_M10_m2_p100 | JPT, L=8192 | 0.582 [0.526, 0.612] | 0.589 [0.525, 0.614] | 0.003 [-0.003, 0.012] | 22.71 |
| PLA2G6_M10_m2_p100 | EAS, L=4096 | 0.663 [0.641, 0.697] | 0.662 [0.641, 0.698] | 0.000 [-0.001, 0.001] | 0.81 |
| PLA2G6_M10_m2_p100 | EAS, L=8192 | 0.660 [0.639, 0.684] | 0.658 [0.637, 0.682] | 0.001 [-0.001, 0.002] | 1.65 |
| PLA2G6_M10_m2_p100 | ALL, L=4096 | 0.660 [0.648, 0.671] | 0.657 [0.644, 0.667] | -0.003 [-0.004, -0.002] | 1.08 |
| PLA2G6_M10_m2_p100 | ALL, L=8192 | 0.649 [0.640, 0.675] | 0.645 [0.636, 0.670] | -0.004 [-0.005, -0.003] | 1.71 |

## Reading

- This is a plaintext analysis on the same pairs as WP4a; no BFV or latency run. The numbers are a finding for the Discussion: if c_i ≥ 1 performs like Jaccard at the calibrated τ, the calibrated threshold sits in the "shares ≥ 1–2 rare variants" regime (the mechanism behind the strict-policy trade-off).
- c_i alone is the size-unnormalised inner product; the AUC comparison shows whether the union normalisation of Jaccard adds ranking power beyond counting shared variants.
- Inputs (sha256) and the full per-run table: see the JSON and CSV in this folder.
