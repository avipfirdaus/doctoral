# WP4a v2 — plaintext similarity, ROC/PR and τ calibration (SYNTHETIC_spikein_REAL_bg, 2026-12-06)

**Label: SYNTHETIC spike-in on REAL background.** Controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors (1000G Phase 3 chr22 v5b, WP1b matrices); not clinical patient data.

Script `experiments/scripts/wp4a_plaintext_similarity_v2.py` (sha256 `db3e8246c53ef9358cc86014c1b22fd2634f516ecbded5590dc412ecdedb8aa9`), Python 3.12.3, numpy 1.26.4, runtime 95.2 s. REAL inputs: the 6 background matrices were checked against the SHA-256 in the WP1b manifest; the 3 ClinVar-in-1000G matrices (not in that manifest) were hashed at load time; all 9 were binary and unchanged after the run.

v2 applies review REV24 (PATCH24). Sampling, seeds, splits, planting and metrics are the same as v1, so the AUC tables are unchanged; what changed is listed in §10.

## 1. Design

- Seeds: 20 (base 20261206); per seed an ID-level calib/test split, 50/50 per population, identical in JPT, EAS and ALL (a JPT test individual is test in every tier). In a population of odd size the extra sample goes to test (seed 0 sizes calib/test: JPT_L4096 52/52, JPT_L8192 52/52, EAS_L4096 250/254, EAS_L8192 250/254, ALL_L4096 1232/1246, ALL_L8192 1244/1259).
- Cases: 20 per tier (10 calib + 10 test); same individuals for L = 4096 and 8192.
- Pairs: ordered (query case → record), within one split, self excluded; positive = record is a case.
- Reserved slots: R = 64; the M signature loci take the first M reserved columns, the other 64 − M are UNUSED (all 0; WP4 sets m_j = 0 there, REV17 M1).
- Each case: uniform m-subset of the M pool loci; each drawn locus set to 1 (OR with the REAL bit) with probability p.
- τ = a/b chosen on the calibration split only (objectives F1 and Youden J), simplest fraction in the optimal interval that meets Guard 2 max(2aw, (b−a)w) ≤ (t−1)/2 with w = 500; the empty prediction (τ above every calibration J) is also a candidate (objective 0). τ is a query parameter, not a clinical standard.

| Configuration | gene | M | m | p | loci (POS:REF:ALT, stars, status) |
|---|---|---|---|---|---|
| PLA2G6_M4_m2_p100 (primary) | PLA2G6 | 4 | 2 | 1.0 | 38508566:G:A (2★); 38516895:C:T (2★); 38528924:C:A (2★); 38541632:C:T (2★) |
| PLA2G6_M4_m2_p085 | PLA2G6 | 4 | 2 | 0.85 | 38508566:G:A (2★); 38516895:C:T (2★); 38528924:C:A (2★); 38541632:C:T (2★) |
| PLA2G6_M3_m2_p100 | PLA2G6 | 3 | 2 | 1.0 | 38516895:C:T (2★); 38528924:C:A (2★); 38541632:C:T (2★) |
| ARSA_M5_m2_p100 | ARSA | 5 | 2 | 1.0 | 51064067:C:T (2★); 51064081:G:T (1★); 51064668:C:A (1★); 51065272:T:C (2★); 51065610:G:A (2★) |
| PLA2G6_M10_m2_p100 | PLA2G6 | 10 | 2 | 1.0 | 38508554:G:A (2★, ASSUMED 0/0); 38508566:G:A (2★); 38511675:C:T (2★, ASSUMED 0/0); 38512189:C:T (2★, ASSUMED 0/0); 38516895:C:T (2★); 38525530:C:G (2★, ASSUMED 0/0); 38528924:C:A (2★); 38536177:C:A (2★, ASSUMED 0/0); 38541572:G:A (2★, ASSUMED 0/0); 38541632:C:T (2★) |

### Disclosures

- **ASSUMED_HOMREF (PLA2G6_M10_m2_p100, 6/10 loci).** These ≥ 2★ ClinVar P/LP SNVs are not in the 1000G chr22 site list (and no other allele is called at their position). Their background column is set to 0 for every sample, i.e. every 1000G individual is assumed homozygous REF there. 1000G Phase 3 is low-coverage sequencing, so a rare carrier could have been missed; the assumption can only remove real background carriers (bias towards an easier benchmark for this configuration). The four loci present in 1000G keep their REAL genotypes.
- **ARSA_M5_m2_p100 includes 2/5 loci with ClinVar 1★** (single submitter): 51064081:G:T, 51064668:C:A. The other three ARSA loci and all PLA2G6 loci are 2★.
- **Planted counts per case:** PLA2G6_M4_m2_p100: {2: 1200}; PLA2G6_M4_m2_p085: {0: 22, 1: 296, 2: 882}; PLA2G6_M3_m2_p100: {2: 1200}; ARSA_M5_m2_p100: {2: 1200}; PLA2G6_M10_m2_p100: {2: 1200} (n_planted → number of cases, over 20 seeds × 3 tiers × 20 cases). With p = 0.85, 22/1200 cases carry no planted variant but stay labelled as cases (models missed calls; expected 0.15² = 2.25 %).

REAL ALT carriers at the pool loci before planting (per locus in pool order; independent of the seed):

- PLA2G6_M4_m2_p100: JPT_L4096 [0, 0, 0, 0], JPT_L8192 [0, 0, 0, 0], EAS_L4096 [1, 0, 1, 1], EAS_L8192 [1, 0, 1, 1], ALL_L4096 [1, 1, 1, 1], ALL_L8192 [1, 1, 1, 1]
- PLA2G6_M4_m2_p085: JPT_L4096 [0, 0, 0, 0], JPT_L8192 [0, 0, 0, 0], EAS_L4096 [1, 0, 1, 1], EAS_L8192 [1, 0, 1, 1], ALL_L4096 [1, 1, 1, 1], ALL_L8192 [1, 1, 1, 1]
- PLA2G6_M3_m2_p100: JPT_L4096 [0, 0, 0], JPT_L8192 [0, 0, 0], EAS_L4096 [0, 1, 1], EAS_L8192 [0, 1, 1], ALL_L4096 [1, 1, 1], ALL_L8192 [1, 1, 1]
- ARSA_M5_m2_p100: JPT_L4096 [0, 0, 0, 0, 0], JPT_L8192 [0, 0, 0, 0, 0], EAS_L4096 [0, 0, 1, 0, 0], EAS_L8192 [0, 0, 1, 0, 0], ALL_L4096 [1, 1, 1, 1, 1], ALL_L8192 [1, 1, 1, 1, 1]
- PLA2G6_M10_m2_p100: JPT_L4096 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], JPT_L8192 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], EAS_L4096 [0, 1, 0, 0, 0, 0, 1, 0, 0, 1], EAS_L8192 [0, 1, 0, 0, 0, 0, 1, 0, 0, 1], ALL_L4096 [0, 1, 0, 0, 1, 0, 1, 0, 0, 1], ALL_L8192 [0, 1, 0, 0, 1, 0, 1, 0, 0, 1]

## 2. AUC / AUPRC, test split, mean ± sd over 20 seeds — primary PLA2G6_M4_m2_p100

| Tier × L | prevalence | Jaccard AUC | cosine AUC | Hamming AUC | norm-only AUC | Jaccard AUPRC | cosine AUPRC | Hamming AUPRC | norm-only AUPRC |
|---|---|---|---|---|---|---|---|---|---|
| JPT_L4096 | 0.1765 | 0.747 ± 0.032 | 0.747 ± 0.033 | 0.470 ± 0.077 | 0.587 ± 0.098 | 0.343 ± 0.051 | 0.343 ± 0.051 | 0.170 ± 0.027 | 0.295 ± 0.079 |
| JPT_L8192 | 0.1765 | 0.678 ± 0.036 | 0.678 ± 0.036 | 0.482 ± 0.076 | 0.546 ± 0.103 | 0.277 ± 0.040 | 0.277 ± 0.040 | 0.177 ± 0.030 | 0.262 ± 0.086 |
| EAS_L4096 | 0.0356 | 0.878 ± 0.028 | 0.877 ± 0.028 | 0.473 ± 0.076 | 0.644 ± 0.094 | 0.309 ± 0.074 | 0.310 ± 0.076 | 0.036 ± 0.008 | 0.085 ± 0.052 |
| EAS_L8192 | 0.0356 | 0.856 ± 0.027 | 0.856 ± 0.028 | 0.472 ± 0.063 | 0.601 ± 0.084 | 0.202 ± 0.046 | 0.203 ± 0.048 | 0.035 ± 0.007 | 0.075 ± 0.049 |
| ALL_L4096 | 0.0072 | 0.903 ± 0.024 | 0.904 ± 0.025 | 0.502 ± 0.065 | 0.627 ± 0.068 | 0.194 ± 0.072 | 0.193 ± 0.074 | 0.011 ± 0.007 | 0.014 ± 0.005 |
| ALL_L8192 | 0.0072 | 0.890 ± 0.022 | 0.891 ± 0.022 | 0.501 ± 0.060 | 0.582 ± 0.069 | 0.098 ± 0.034 | 0.103 ± 0.035 | 0.008 ± 0.002 | 0.015 ± 0.009 |

Per-seed range of the Jaccard and norm-only AUC (primary, test):

| Tier × L | Jaccard AUC range | norm-only AUC range | Jaccard AUPRC range |
|---|---|---|---|
| JPT_L4096 | [0.696, 0.816] | [0.411, 0.758] | [0.274, 0.480] |
| JPT_L8192 | [0.622, 0.755] | [0.370, 0.742] | [0.225, 0.398] |
| EAS_L4096 | [0.845, 0.947] | [0.450, 0.806] | [0.208, 0.457] |
| EAS_L8192 | [0.818, 0.924] | [0.439, 0.774] | [0.137, 0.306] |
| ALL_L4096 | [0.875, 0.966] | [0.526, 0.758] | [0.096, 0.376] |
| ALL_L8192 | [0.865, 0.950] | [0.465, 0.739] | [0.050, 0.190] |

## 3. Ablations (test split, mean ± sd over seeds)

| Configuration | Tier × L | Jaccard AUC | cosine AUC | Hamming AUC | norm-only AUC | Jaccard AUPRC |
|---|---|---|---|---|---|---|
| PLA2G6_M4_m2_p100 | JPT_L4096 | 0.747 ± 0.032 | 0.747 ± 0.033 | 0.470 ± 0.077 | 0.587 ± 0.098 | 0.343 ± 0.051 |
| PLA2G6_M4_m2_p100 | JPT_L8192 | 0.678 ± 0.036 | 0.678 ± 0.036 | 0.482 ± 0.076 | 0.546 ± 0.103 | 0.277 ± 0.040 |
| PLA2G6_M4_m2_p100 | EAS_L4096 | 0.878 ± 0.028 | 0.877 ± 0.028 | 0.473 ± 0.076 | 0.644 ± 0.094 | 0.309 ± 0.074 |
| PLA2G6_M4_m2_p100 | EAS_L8192 | 0.856 ± 0.027 | 0.856 ± 0.028 | 0.472 ± 0.063 | 0.601 ± 0.084 | 0.202 ± 0.046 |
| PLA2G6_M4_m2_p100 | ALL_L4096 | 0.903 ± 0.024 | 0.904 ± 0.025 | 0.502 ± 0.065 | 0.627 ± 0.068 | 0.194 ± 0.072 |
| PLA2G6_M4_m2_p100 | ALL_L8192 | 0.890 ± 0.022 | 0.891 ± 0.022 | 0.501 ± 0.060 | 0.582 ± 0.069 | 0.098 ± 0.034 |
| PLA2G6_M4_m2_p085 | JPT_L4096 | 0.682 ± 0.065 | 0.682 ± 0.065 | 0.465 ± 0.077 | 0.580 ± 0.100 | 0.294 ± 0.060 |
| PLA2G6_M4_m2_p085 | JPT_L8192 | 0.631 ± 0.058 | 0.631 ± 0.058 | 0.479 ± 0.077 | 0.542 ± 0.103 | 0.250 ± 0.042 |
| PLA2G6_M4_m2_p085 | EAS_L4096 | 0.808 ± 0.061 | 0.808 ± 0.061 | 0.465 ± 0.075 | 0.629 ± 0.101 | 0.222 ± 0.076 |
| PLA2G6_M4_m2_p085 | EAS_L8192 | 0.789 ± 0.061 | 0.789 ± 0.061 | 0.467 ± 0.063 | 0.592 ± 0.086 | 0.149 ± 0.047 |
| PLA2G6_M4_m2_p085 | ALL_L4096 | 0.814 ± 0.062 | 0.815 ± 0.062 | 0.493 ± 0.063 | 0.609 ± 0.075 | 0.119 ± 0.045 |
| PLA2G6_M4_m2_p085 | ALL_L8192 | 0.803 ± 0.058 | 0.804 ± 0.058 | 0.494 ± 0.057 | 0.570 ± 0.073 | 0.061 ± 0.020 |
| PLA2G6_M3_m2_p100 | JPT_L4096 | 0.825 ± 0.029 | 0.825 ± 0.030 | 0.485 ± 0.077 | 0.587 ± 0.098 | 0.424 ± 0.058 |
| PLA2G6_M3_m2_p100 | JPT_L8192 | 0.740 ± 0.034 | 0.740 ± 0.035 | 0.490 ± 0.076 | 0.546 ± 0.103 | 0.322 ± 0.044 |
| PLA2G6_M3_m2_p100 | EAS_L4096 | 0.971 ± 0.009 | 0.970 ± 0.009 | 0.502 ± 0.076 | 0.644 ± 0.094 | 0.469 ± 0.091 |
| PLA2G6_M3_m2_p100 | EAS_L8192 | 0.946 ± 0.012 | 0.946 ± 0.012 | 0.490 ± 0.064 | 0.601 ± 0.084 | 0.308 ± 0.066 |
| PLA2G6_M3_m2_p100 | ALL_L4096 | 0.986 ± 0.004 | 0.987 ± 0.003 | 0.533 ± 0.069 | 0.627 ± 0.068 | 0.321 ± 0.094 |
| PLA2G6_M3_m2_p100 | ALL_L8192 | 0.970 ± 0.006 | 0.972 ± 0.006 | 0.519 ± 0.062 | 0.582 ± 0.069 | 0.175 ± 0.069 |
| ARSA_M5_m2_p100 | JPT_L4096 | 0.714 ± 0.049 | 0.713 ± 0.049 | 0.464 ± 0.076 | 0.587 ± 0.098 | 0.316 ± 0.058 |
| ARSA_M5_m2_p100 | JPT_L8192 | 0.652 ± 0.049 | 0.652 ± 0.049 | 0.479 ± 0.076 | 0.546 ± 0.103 | 0.261 ± 0.043 |
| ARSA_M5_m2_p100 | EAS_L4096 | 0.824 ± 0.026 | 0.824 ± 0.026 | 0.455 ± 0.071 | 0.645 ± 0.095 | 0.231 ± 0.051 |
| ARSA_M5_m2_p100 | EAS_L8192 | 0.802 ± 0.026 | 0.802 ± 0.026 | 0.462 ± 0.060 | 0.601 ± 0.084 | 0.153 ± 0.030 |
| ARSA_M5_m2_p100 | ALL_L4096 | 0.840 ± 0.030 | 0.841 ± 0.030 | 0.485 ± 0.063 | 0.627 ± 0.068 | 0.131 ± 0.051 |
| ARSA_M5_m2_p100 | ALL_L8192 | 0.824 ± 0.032 | 0.826 ± 0.032 | 0.489 ± 0.057 | 0.582 ± 0.069 | 0.069 ± 0.026 |
| PLA2G6_M10_m2_p100 | JPT_L4096 | 0.606 ± 0.053 | 0.606 ± 0.053 | 0.447 ± 0.076 | 0.587 ± 0.098 | 0.240 ± 0.042 |
| PLA2G6_M10_m2_p100 | JPT_L8192 | 0.573 ± 0.052 | 0.573 ± 0.052 | 0.470 ± 0.076 | 0.546 ± 0.103 | 0.219 ± 0.032 |
| PLA2G6_M10_m2_p100 | EAS_L4096 | 0.671 ± 0.042 | 0.671 ± 0.042 | 0.425 ± 0.069 | 0.644 ± 0.094 | 0.106 ± 0.030 |
| PLA2G6_M10_m2_p100 | EAS_L8192 | 0.664 ± 0.042 | 0.664 ± 0.042 | 0.444 ± 0.060 | 0.601 ± 0.084 | 0.080 ± 0.021 |
| PLA2G6_M10_m2_p100 | ALL_L4096 | 0.665 ± 0.027 | 0.665 ± 0.027 | 0.448 ± 0.057 | 0.627 ± 0.068 | 0.038 ± 0.016 |
| PLA2G6_M10_m2_p100 | ALL_L8192 | 0.659 ± 0.031 | 0.660 ± 0.031 | 0.467 ± 0.053 | 0.582 ± 0.069 | 0.022 ± 0.007 |

## 4. τ calibrated on the calibration split → test split — PLA2G6_M4_m2_p100

τ is given as median [Q1, Q3] over seeds, the decimal range and the number of distinct fractions. Test precision is averaged over seeds with at least one predicted positive; "empty" counts seeds where calibration chose the empty prediction, "no test pos." seeds with no predicted positive on the test split.

### Objective Youden

| Tier × L | t | τ median [IQR]; range; distinct | max b | cal objective | test TPR | test FPR | test precision | test F1 | empty / no test pos. | Guard 2 | Z vs rational mismatches / pairs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT_L4096 | 1032193 | 0.0078 [0.0067, 0.0092]; range 0.0064–0.0144; 18 distinct | 157 | 0.439 ± 0.056 | 0.746 ± 0.172 | 0.3617 ± 0.1248 | 0.316 ± 0.044 | 0.434 ± 0.034 | 0 / 0 | OK | 0 / 41200 |
| JPT_L4096 | 65537 | 0.0152 [0.0152, 0.0154]; range 0.0152–0.0196; 5 distinct | 66 | 0.276 ± 0.058 | 0.396 ± 0.074 | 0.1513 ± 0.0298 | 0.362 ± 0.060 | 0.376 ± 0.061 | 0 / 0 | OK | 0 / 41200 |
| JPT_L8192 | 1032193 | 0.0069 [0.0046, 0.0074]; range 0.0040–0.0094; 20 distinct | 295 | 0.324 ± 0.065 | 0.703 ± 0.119 | 0.4336 ± 0.0972 | 0.261 ± 0.024 | 0.377 ± 0.028 | 0 / 0 | OK | 0 / 41200 |
| JPT_L8192 | 65537 | 0.0164 [0.0154, 0.0197]; range 0.0152–1.0000; 14 distinct | 69 | 0.108 ± 0.074 | 0.148 ± 0.090 | 0.0850 ± 0.0415 | 0.265 ± 0.085 | 0.178 ± 0.099 | 1 / 2 | OK | 0 / 41200 |
| EAS_L4096 | 1032193 | 0.0211 [0.0196, 0.0227]; range 0.0167–0.0270; 14 distinct | 60 | 0.781 ± 0.053 | 0.758 ± 0.101 | 0.0732 ± 0.0090 | 0.278 ± 0.037 | 0.405 ± 0.050 | 0 / 0 | OK | 0 / 201200 |
| EAS_L4096 | 65537 | 0.0211 [0.0196, 0.0227]; range 0.0167–0.0270; 14 distinct | 60 | 0.781 ± 0.053 | 0.758 ± 0.101 | 0.0732 ± 0.0090 | 0.278 ± 0.037 | 0.405 ± 0.050 | 0 / 0 | OK | 0 / 201200 |
| EAS_L8192 | 1032193 | 0.0115 [0.0099, 0.0122]; range 0.0091–0.0152; 15 distinct | 110 | 0.732 ± 0.051 | 0.760 ± 0.109 | 0.1291 ± 0.0173 | 0.179 ± 0.016 | 0.288 ± 0.027 | 0 / 0 | OK | 0 / 201200 |
| EAS_L8192 | 65537 | 0.0154 [0.0152, 0.0156]; range 0.0152–0.0179; 5 distinct | 66 | 0.469 ± 0.109 | 0.511 ± 0.116 | 0.0776 ± 0.0128 | 0.196 ± 0.031 | 0.282 ± 0.044 | 0 / 0 | OK | 0 / 201200 |
| ALL_L4096 | 1032193 | 0.0308 [0.0274, 0.0328]; range 0.0222–0.0556; 13 distinct | 45 | 0.804 ± 0.060 | 0.813 ± 0.068 | 0.0382 ± 0.0123 | 0.144 ± 0.040 | 0.242 ± 0.055 | 0 / 0 | OK | 0 / 990800 |
| ALL_L4096 | 65537 | 0.0308 [0.0274, 0.0328]; range 0.0222–0.0556; 13 distinct | 45 | 0.804 ± 0.060 | 0.813 ± 0.068 | 0.0382 ± 0.0123 | 0.144 ± 0.040 | 0.242 ± 0.055 | 0 / 0 | OK | 0 / 990800 |
| ALL_L8192 | 1032193 | 0.0169 [0.0143, 0.0202]; range 0.0125–0.0323; 18 distinct | 80 | 0.779 ± 0.062 | 0.797 ± 0.076 | 0.0685 ± 0.0150 | 0.080 ± 0.014 | 0.144 ± 0.022 | 0 / 0 | OK | 0 / 1000800 |
| ALL_L8192 | 65537 | 0.0169 [0.0158, 0.0202]; range 0.0152–0.0323; 15 distinct | 66 | 0.769 ± 0.059 | 0.793 ± 0.075 | 0.0651 ± 0.0121 | 0.082 ± 0.013 | 0.149 ± 0.020 | 0 / 0 | OK | 0 / 1000800 |

### Objective F1

| Tier × L | t | τ median [IQR]; range; distinct | max b | cal objective | test TPR | test FPR | test precision | test F1 | empty / no test pos. | Guard 2 | Z vs rational mismatches / pairs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT_L4096 | 1032193 | 0.0095 [0.0076, 0.0130]; range 0.0065–0.0144; 16 distinct | 153 | 0.464 ± 0.037 | 0.646 ± 0.178 | 0.2963 ± 0.1191 | 0.328 ± 0.044 | 0.424 ± 0.041 | 0 / 0 | OK | 0 / 41200 |
| JPT_L4096 | 65537 | 0.0154 [0.0152, 0.0157]; range 0.0152–0.0196; 6 distinct | 66 | 0.397 ± 0.045 | 0.397 ± 0.076 | 0.1512 ± 0.0245 | 0.360 ± 0.059 | 0.376 ± 0.066 | 0 / 0 | OK | 0 / 41200 |
| JPT_L8192 | 1032193 | 0.0072 [0.0063, 0.0075]; range 0.0040–0.0085; 20 distinct | 297 | 0.401 ± 0.028 | 0.680 ± 0.127 | 0.4135 ± 0.0832 | 0.261 ± 0.023 | 0.375 ± 0.036 | 0 / 0 | OK | 0 / 41200 |
| JPT_L8192 | 65537 | 0.0157 [0.0154, 0.0164]; range 0.0152–0.0189; 9 distinct | 66 | 0.248 ± 0.075 | 0.189 ± 0.074 | 0.1073 ± 0.0234 | 0.272 ± 0.077 | 0.220 ± 0.073 | 0 / 0 | OK | 0 / 41200 |
| EAS_L4096 | 1032193 | 0.0225 [0.0199, 0.0229]; range 0.0167–0.0323; 12 distinct | 60 | 0.455 ± 0.031 | 0.728 ± 0.155 | 0.0698 ± 0.0128 | 0.277 ± 0.040 | 0.398 ± 0.064 | 0 / 0 | OK | 0 / 201200 |
| EAS_L4096 | 65537 | 0.0225 [0.0199, 0.0229]; range 0.0167–0.0323; 12 distinct | 60 | 0.455 ± 0.031 | 0.728 ± 0.155 | 0.0698 ± 0.0128 | 0.277 ± 0.040 | 0.398 ± 0.064 | 0 / 0 | OK | 0 / 201200 |
| EAS_L8192 | 1032193 | 0.0147 [0.0121, 0.0182]; range 0.0092–0.0267; 16 distinct | 109 | 0.338 ± 0.029 | 0.544 ± 0.233 | 0.0839 ± 0.0480 | 0.219 ± 0.072 | 0.285 ± 0.037 | 0 / 0 | OK | 0 / 201200 |
| EAS_L8192 | 65537 | 0.0171 [0.0156, 0.0184]; range 0.0152–0.0263; 11 distinct | 66 | 0.321 ± 0.043 | 0.399 ± 0.121 | 0.0563 ± 0.0238 | 0.224 ± 0.067 | 0.274 ± 0.048 | 0 / 0 | OK | 0 / 201200 |
| ALL_L4096 | 1032193 | 0.0530 [0.0370, 0.0777]; range 0.0312–0.1000; 14 distinct | 32 | 0.292 ± 0.053 | 0.571 ± 0.265 | 0.0219 ± 0.0118 | 0.171 ± 0.055 | 0.244 ± 0.062 | 0 / 0 | OK | 0 / 990800 |
| ALL_L4096 | 65537 | 0.0530 [0.0370, 0.0777]; range 0.0312–0.1000; 14 distinct | 32 | 0.292 ± 0.053 | 0.571 ± 0.265 | 0.0219 ± 0.0118 | 0.171 ± 0.055 | 0.244 ± 0.062 | 0 / 0 | OK | 0 / 990800 |
| ALL_L8192 | 1032193 | 0.0435 [0.0192, 0.0588]; range 0.0167–0.0714; 14 distinct | 60 | 0.183 ± 0.048 | 0.440 ± 0.301 | 0.0314 ± 0.0232 | 0.102 ± 0.032 | 0.146 ± 0.034 | 0 / 0 | OK | 0 / 1000800 |
| ALL_L8192 | 65537 | 0.0435 [0.0192, 0.0588]; range 0.0167–0.0714; 14 distinct | 60 | 0.183 ± 0.048 | 0.440 ± 0.301 | 0.0314 ± 0.0232 | 0.102 ± 0.032 | 0.146 ± 0.034 | 0 / 0 | OK | 0 / 1000800 |

### τ for the ablations (t = 1032193; test F1 mean ± sd)

| Configuration | Tier × L | objective | τ median [IQR]; range; distinct | test TPR | test FPR | test F1 |
|---|---|---|---|---|---|---|
| PLA2G6_M4_m2_p085 | JPT_L4096 | Youden | 0.0076 [0.0068, 0.0086]; range 0.0062–0.0139; 16 distinct | 0.663 ± 0.161 | 0.3842 ± 0.1024 | 0.382 ± 0.053 |
| PLA2G6_M4_m2_p085 | JPT_L4096 | F1 | 0.0080 [0.0070, 0.0101]; range 0.0062–0.0139; 17 distinct | 0.621 ± 0.172 | 0.3565 ± 0.1167 | 0.376 ± 0.058 |
| PLA2G6_M4_m2_p085 | JPT_L8192 | Youden | 0.0056 [0.0040, 0.0069]; range 0.0032–0.0130; 18 distinct | 0.663 ± 0.157 | 0.4832 ± 0.1571 | 0.339 ± 0.045 |
| PLA2G6_M4_m2_p085 | JPT_L8192 | F1 | 0.0044 [0.0037, 0.0069]; range 0.0030–0.0130; 18 distinct | 0.663 ± 0.196 | 0.4963 ± 0.1699 | 0.330 ± 0.043 |
| PLA2G6_M4_m2_p085 | EAS_L4096 | Youden | 0.0211 [0.0195, 0.0234]; range 0.0179–0.0333; 11 distinct | 0.594 ± 0.138 | 0.0701 ± 0.0121 | 0.338 ± 0.064 |
| PLA2G6_M4_m2_p085 | EAS_L4096 | F1 | 0.0225 [0.0205, 0.0245]; range 0.0189–0.0333; 15 distinct | 0.568 ± 0.146 | 0.0669 ± 0.0129 | 0.333 ± 0.067 |
| PLA2G6_M4_m2_p085 | EAS_L8192 | Youden | 0.0118 [0.0102, 0.0122]; range 0.0088–0.0175; 15 distinct | 0.623 ± 0.151 | 0.1274 ± 0.0213 | 0.243 ± 0.046 |
| PLA2G6_M4_m2_p085 | EAS_L8192 | F1 | 0.0132 [0.0114, 0.0156]; range 0.0088–0.0238; 19 distinct | 0.507 ± 0.195 | 0.1019 ± 0.0400 | 0.234 ± 0.046 |
| PLA2G6_M4_m2_p085 | ALL_L4096 | Youden | 0.0312 [0.0284, 0.0336]; range 0.0250–0.0556; 12 distinct | 0.629 ± 0.121 | 0.0372 ± 0.0100 | 0.193 ± 0.048 |
| PLA2G6_M4_m2_p085 | ALL_L4096 | F1 | 0.0563 [0.0400, 0.0785]; range 0.0345–0.1111; 11 distinct | 0.379 ± 0.229 | 0.0196 ± 0.0108 | 0.172 ± 0.067 |
| PLA2G6_M4_m2_p085 | ALL_L8192 | Youden | 0.0168 [0.0144, 0.0195]; range 0.0127–0.0323; 19 distinct | 0.622 ± 0.119 | 0.0687 ± 0.0159 | 0.114 ± 0.023 |
| PLA2G6_M4_m2_p085 | ALL_L8192 | F1 | 0.0396 [0.0194, 0.0526]; range 0.0169–0.0769; 19 distinct | 0.323 ± 0.220 | 0.0356 ± 0.0241 | 0.094 ± 0.035 |
| PLA2G6_M3_m2_p100 | JPT_L4096 | Youden | 0.0080 [0.0076, 0.0112]; range 0.0064–0.0147; 18 distinct | 0.810 ± 0.129 | 0.3283 ± 0.1092 | 0.488 ± 0.031 |
| PLA2G6_M3_m2_p100 | JPT_L4096 | F1 | 0.0129 [0.0089, 0.0137]; range 0.0067–0.0167; 19 distinct | 0.690 ± 0.145 | 0.2358 ± 0.0951 | 0.495 ± 0.048 |
| PLA2G6_M3_m2_p100 | JPT_L8192 | Youden | 0.0067 [0.0061, 0.0074]; range 0.0041–0.0087; 19 distinct | 0.776 ± 0.098 | 0.4104 ± 0.0700 | 0.420 ± 0.028 |
| PLA2G6_M3_m2_p100 | JPT_L8192 | F1 | 0.0072 [0.0067, 0.0084]; range 0.0041–0.0116; 17 distinct | 0.724 ± 0.125 | 0.3694 ± 0.0891 | 0.420 ± 0.031 |
| PLA2G6_M3_m2_p100 | EAS_L4096 | Youden | 0.0208 [0.0195, 0.0225]; range 0.0167–0.0256; 13 distinct | 0.951 ± 0.079 | 0.0733 ± 0.0093 | 0.484 ± 0.047 |
| PLA2G6_M3_m2_p100 | EAS_L4096 | F1 | 0.0357 [0.0242, 0.0406]; range 0.0189–0.0556; 17 distinct | 0.624 ± 0.277 | 0.0372 ± 0.0276 | 0.464 ± 0.084 |
| PLA2G6_M3_m2_p100 | EAS_L8192 | Youden | 0.0116 [0.0099, 0.0122]; range 0.0088–0.0152; 20 distinct | 0.934 ± 0.094 | 0.1293 ± 0.0158 | 0.344 ± 0.027 |
| PLA2G6_M3_m2_p100 | EAS_L8192 | F1 | 0.0229 [0.0213, 0.0242]; range 0.0088–0.0308; 17 distinct | 0.484 ± 0.210 | 0.0388 ± 0.0362 | 0.385 ± 0.073 |
| PLA2G6_M3_m2_p100 | ALL_L4096 | Youden | 0.0299 [0.0263, 0.0328]; range 0.0213–0.0556; 13 distinct | 0.960 ± 0.076 | 0.0383 ± 0.0118 | 0.277 ± 0.054 |
| PLA2G6_M3_m2_p100 | ALL_L4096 | F1 | 0.0863 [0.0708, 0.1028]; range 0.0370–0.1250; 14 distinct | 0.470 ± 0.228 | 0.0113 ± 0.0089 | 0.313 ± 0.068 |
| PLA2G6_M3_m2_p100 | ALL_L8192 | Youden | 0.0168 [0.0149, 0.0190]; range 0.0128–0.0323; 16 distinct | 0.944 ± 0.094 | 0.0681 ± 0.0150 | 0.169 ± 0.024 |
| PLA2G6_M3_m2_p100 | ALL_L8192 | F1 | 0.0588 [0.0412, 0.0870]; range 0.0179–0.0952; 14 distinct | 0.367 ± 0.311 | 0.0197 ± 0.0239 | 0.191 ± 0.066 |
| ARSA_M5_m2_p100 | JPT_L4096 | Youden | 0.0073 [0.0066, 0.0080]; range 0.0063–0.0130; 15 distinct | 0.726 ± 0.181 | 0.3980 ± 0.1106 | 0.401 ± 0.045 |
| ARSA_M5_m2_p100 | JPT_L4096 | F1 | 0.0082 [0.0073, 0.0126]; range 0.0064–0.0139; 18 distinct | 0.629 ± 0.178 | 0.3243 ± 0.1291 | 0.398 ± 0.053 |
| ARSA_M5_m2_p100 | JPT_L8192 | Youden | 0.0063 [0.0047, 0.0072]; range 0.0041–0.0085; 19 distinct | 0.653 ± 0.113 | 0.4331 ± 0.0782 | 0.355 ± 0.037 |
| ARSA_M5_m2_p100 | JPT_L8192 | F1 | 0.0064 [0.0048, 0.0075]; range 0.0041–0.0083; 19 distinct | 0.647 ± 0.109 | 0.4226 ± 0.0794 | 0.357 ± 0.040 |
| ARSA_M5_m2_p100 | EAS_L4096 | Youden | 0.0211 [0.0199, 0.0229]; range 0.0175–0.0270; 13 distinct | 0.659 ± 0.107 | 0.0709 ± 0.0094 | 0.367 ± 0.047 |
| ARSA_M5_m2_p100 | EAS_L4096 | F1 | 0.0215 [0.0199, 0.0233]; range 0.0175–0.0357; 12 distinct | 0.613 ± 0.163 | 0.0660 ± 0.0145 | 0.354 ± 0.066 |
| ARSA_M5_m2_p100 | EAS_L8192 | Youden | 0.0115 [0.0103, 0.0121]; range 0.0088–0.0152; 16 distinct | 0.666 ± 0.112 | 0.1271 ± 0.0179 | 0.259 ± 0.026 |
| ARSA_M5_m2_p100 | EAS_L8192 | F1 | 0.0126 [0.0116, 0.0162]; range 0.0088–0.0270; 19 distinct | 0.528 ± 0.213 | 0.1000 ± 0.0446 | 0.242 ± 0.034 |
| ARSA_M5_m2_p100 | ALL_L4096 | Youden | 0.0303 [0.0268, 0.0312]; range 0.0244–0.0556; 13 distinct | 0.671 ± 0.102 | 0.0384 ± 0.0114 | 0.201 ± 0.045 |
| ARSA_M5_m2_p100 | ALL_L4096 | F1 | 0.0400 [0.0367, 0.0611]; range 0.0312–0.1000; 15 distinct | 0.522 ± 0.195 | 0.0247 ± 0.0102 | 0.209 ± 0.052 |
| ARSA_M5_m2_p100 | ALL_L8192 | Youden | 0.0165 [0.0145, 0.0196]; range 0.0125–0.0323; 19 distinct | 0.656 ± 0.131 | 0.0694 ± 0.0155 | 0.118 ± 0.023 |
| ARSA_M5_m2_p100 | ALL_L8192 | F1 | 0.0196 [0.0184, 0.0408]; range 0.0167–0.0909; 16 distinct | 0.484 ± 0.259 | 0.0464 ± 0.0242 | 0.115 ± 0.034 |
| PLA2G6_M10_m2_p100 | JPT_L4096 | Youden | 0.0076 [0.0066, 0.0083]; range 0.0064–0.0149; 17 distinct | 0.544 ± 0.119 | 0.3786 ± 0.1153 | 0.328 ± 0.036 |
| PLA2G6_M10_m2_p100 | JPT_L4096 | F1 | 0.0073 [0.0066, 0.0083]; range 0.0064–0.0149; 17 distinct | 0.562 ± 0.119 | 0.3939 ± 0.1037 | 0.329 ± 0.037 |
| PLA2G6_M10_m2_p100 | JPT_L8192 | Youden | 0.0047 [0.0038, 0.0074]; range 0.0032–0.0091; 19 distinct | 0.602 ± 0.166 | 0.4943 ± 0.1461 | 0.305 ± 0.029 |
| PLA2G6_M10_m2_p100 | JPT_L8192 | F1 | 0.0040 [0.0036, 0.0065]; range 0.0032–0.0085; 19 distinct | 0.660 ± 0.168 | 0.5469 ± 0.1463 | 0.310 ± 0.030 |
| PLA2G6_M10_m2_p100 | EAS_L4096 | Youden | 0.0211 [0.0195, 0.0229]; range 0.0167–0.0270; 13 distinct | 0.378 ± 0.067 | 0.0706 ± 0.0089 | 0.229 ± 0.031 |
| PLA2G6_M10_m2_p100 | EAS_L4096 | F1 | 0.0211 [0.0195, 0.0237]; range 0.0167–0.0303; 16 distinct | 0.358 ± 0.095 | 0.0675 ± 0.0122 | 0.221 ± 0.042 |
| PLA2G6_M10_m2_p100 | EAS_L8192 | Youden | 0.0114 [0.0102, 0.0124]; range 0.0089–0.0169; 19 distinct | 0.413 ± 0.087 | 0.1258 ± 0.0204 | 0.171 ± 0.024 |
| PLA2G6_M10_m2_p100 | EAS_L8192 | F1 | 0.0117 [0.0109, 0.0133]; range 0.0089–0.0263; 19 distinct | 0.374 ± 0.121 | 0.1130 ± 0.0331 | 0.165 ± 0.031 |
| PLA2G6_M10_m2_p100 | ALL_L4096 | Youden | 0.0294 [0.0256, 0.0335]; range 0.0213–0.0625; 13 distinct | 0.336 ± 0.071 | 0.0381 ± 0.0135 | 0.107 ± 0.027 |
| PLA2G6_M10_m2_p100 | ALL_L4096 | F1 | 0.0385 [0.0370, 0.0595]; range 0.0312–0.0909; 11 distinct | 0.263 ± 0.113 | 0.0251 ± 0.0090 | 0.108 ± 0.038 |
| PLA2G6_M10_m2_p100 | ALL_L8192 | Youden | 0.0152 [0.0140, 0.0208]; range 0.0118–0.0357; 17 distinct | 0.350 ± 0.085 | 0.0694 ± 0.0179 | 0.065 ± 0.014 |
| PLA2G6_M10_m2_p100 | ALL_L8192 | F1 | 0.0220 [0.0188, 0.0460]; range 0.0141–0.0909; 16 distinct | 0.243 ± 0.155 | 0.0458 ± 0.0254 | 0.058 ± 0.024 |

## 5. Cross-check I(Z ≥ 0) vs exact rational J ≥ a/b

- Every selected τ (all configurations, seeds, objectives, both t) on every case-vs-record pair of its tier (both splits) of its own seed: **0 mismatches / 49528000 pair evaluations**.
- Primary configuration, seed-0 matrices, every unordered pair of distinct rows of each tier × L, for every τ selected for that tier × L in any of the 20 seeds (both objectives, both t) plus the proposed WP4 list of §8 (run after the seed loop): **0 mismatches / 225456048 pair evaluations** (218 (tier × L, τ) checks).

| Tier × L | N | unordered pairs | τ selected over all seeds | τ checked (incl. §8) | mismatches | Z min | Z max |
|---|---|---|---|---|---|---|---|
| JPT_L4096 | 104 | 5356 | 29 | 36 | 0 | -89441 | 13311 |
| JPT_L8192 | 104 | 5356 | 44 | 51 | 0 | -173195 | 31768 |
| EAS_L4096 | 504 | 126756 | 15 | 23 | 0 | -36707 | 10305 |
| EAS_L8192 | 504 | 126756 | 31 | 38 | 0 | -69797 | 14395 |
| ALL_L4096 | 2478 | 3069003 | 23 | 31 | 0 | -30503 | 14449 |
| ALL_L8192 | 2503 | 3131253 | 33 | 39 | 0 | -52734 | 33030 |

Z min / max include the Guard-2 negative controls of §8, whose Z may leave ±(t−1)/2 (that is why WP4 must refuse them).

## 6. Stratified AUC, test split pooled over seeds — PLA2G6_M4_m2_p100

Strata of the record: its observed weight |x_i| (after planting) binned at the tertiles of the REAL background weights of the tier × L (fixed, label-free cut points; bins are not equal-sized after planting), and group (super-population in ALL, population in JPT/EAS).

| Tier × L | stratum | n_pos | n_neg | Jaccard | cosine | Hamming | norm-only |
|---|---|---|---|---|---|---|---|
| JPT_L4096 | |x| tertile low (cuts 55.0, 66.0) | 468 | 3060 | 0.751 | 0.750 | 0.508 | 0.602 |
| JPT_L4096 | |x| tertile mid (cuts 55.0, 66.0) | 657 | 2780 | 0.746 | 0.746 | 0.546 | 0.563 |
| JPT_L4096 | |x| tertile high (cuts 55.0, 66.0) | 675 | 2560 | 0.742 | 0.743 | 0.494 | 0.612 |
| JPT_L4096 | group JPT | 1800 | 8400 | 0.748 | 0.748 | 0.474 | 0.589 |
| JPT_L8192 | |x| tertile low (cuts 115.0, 130.0) | 513 | 2940 | 0.685 | 0.684 | 0.517 | 0.502 |
| JPT_L8192 | |x| tertile mid (cuts 115.0, 130.0) | 531 | 2810 | 0.676 | 0.676 | 0.540 | 0.431 |
| JPT_L8192 | |x| tertile high (cuts 115.0, 130.0) | 756 | 2650 | 0.673 | 0.673 | 0.531 | 0.484 |
| JPT_L8192 | group JPT | 1800 | 8400 | 0.678 | 0.678 | 0.484 | 0.548 |
| EAS_L4096 | |x| tertile low (cuts 14.0, 18.0) | 405 | 20920 | 0.896 | 0.895 | 0.584 | 0.556 |
| EAS_L4096 | |x| tertile mid (cuts 14.0, 18.0) | 603 | 14360 | 0.879 | 0.879 | 0.597 | 0.549 |
| EAS_L4096 | |x| tertile high (cuts 14.0, 18.0) | 792 | 13520 | 0.865 | 0.865 | 0.529 | 0.618 |
| EAS_L4096 | group CDX | 414 | 8940 | 0.873 | 0.873 | 0.477 | 0.649 |
| EAS_L4096 | group CHB | 351 | 10010 | 0.885 | 0.885 | 0.483 | 0.642 |
| EAS_L4096 | group CHS | 351 | 10210 | 0.873 | 0.872 | 0.503 | 0.647 |
| EAS_L4096 | group JPT | 369 | 9990 | 0.878 | 0.878 | 0.457 | 0.661 |
| EAS_L4096 | group KHV | 315 | 9650 | 0.883 | 0.883 | 0.466 | 0.662 |
| EAS_L8192 | |x| tertile low (cuts 28.0, 35.0) | 450 | 17850 | 0.874 | 0.874 | 0.522 | 0.575 |
| EAS_L8192 | |x| tertile mid (cuts 28.0, 35.0) | 531 | 16020 | 0.861 | 0.861 | 0.567 | 0.519 |
| EAS_L8192 | |x| tertile high (cuts 28.0, 35.0) | 819 | 14930 | 0.842 | 0.842 | 0.527 | 0.547 |
| EAS_L8192 | group CDX | 414 | 8940 | 0.848 | 0.848 | 0.494 | 0.577 |
| EAS_L8192 | group CHB | 351 | 10010 | 0.861 | 0.862 | 0.458 | 0.610 |
| EAS_L8192 | group CHS | 351 | 10210 | 0.853 | 0.853 | 0.483 | 0.598 |
| EAS_L8192 | group JPT | 369 | 9990 | 0.853 | 0.853 | 0.444 | 0.666 |
| EAS_L8192 | group KHV | 315 | 9650 | 0.865 | 0.865 | 0.490 | 0.575 |
| ALL_L4096 | |x| tertile low (cuts 4.0, 8.0) | 243 | 86490 | 0.903 | 0.903 | 0.549 | 0.723 |
| ALL_L4096 | |x| tertile mid (cuts 4.0, 8.0) | 756 | 84440 | 0.904 | 0.905 | 0.621 | 0.534 |
| ALL_L4096 | |x| tertile high (cuts 4.0, 8.0) | 801 | 76330 | 0.895 | 0.898 | 0.594 | 0.450 |
| ALL_L4096 | group AFR | 486 | 66060 | 0.894 | 0.897 | 0.508 | 0.610 |
| ALL_L4096 | group AMR | 288 | 33890 | 0.881 | 0.880 | 0.517 | 0.673 |
| ALL_L4096 | group EAS | 270 | 50400 | 0.906 | 0.906 | 0.472 | 0.736 |
| ALL_L4096 | group EUR | 378 | 48780 | 0.908 | 0.908 | 0.526 | 0.757 |
| ALL_L4096 | group SAS | 378 | 48130 | 0.919 | 0.919 | 0.502 | 0.711 |
| ALL_L8192 | |x| tertile low (cuts 9.0, 15.0) | 387 | 86130 | 0.903 | 0.903 | 0.534 | 0.647 |
| ALL_L8192 | |x| tertile mid (cuts 9.0, 15.0) | 738 | 83960 | 0.896 | 0.897 | 0.563 | 0.556 |
| ALL_L8192 | |x| tertile high (cuts 9.0, 15.0) | 675 | 79810 | 0.864 | 0.869 | 0.542 | 0.505 |
| ALL_L8192 | group AFR | 486 | 66060 | 0.857 | 0.864 | 0.494 | 0.595 |
| ALL_L8192 | group AMR | 288 | 34480 | 0.872 | 0.872 | 0.519 | 0.590 |
| ALL_L8192 | group EAS | 270 | 50400 | 0.905 | 0.905 | 0.480 | 0.646 |
| ALL_L8192 | group EUR | 378 | 50380 | 0.900 | 0.901 | 0.520 | 0.669 |
| ALL_L8192 | group SAS | 378 | 48580 | 0.907 | 0.908 | 0.505 | 0.637 |

**Norm-only control within strata (REV24 m5).** The aggregate norm-only AUC hides larger values inside strata (Simpson-type effect: the +2 planted bits matter more where the background is sparse). Per tier × L, the largest norm-only AUC in any stratum and the smallest Jaccard − norm-only margin over strata:

- JPT_L4096: aggregate norm-only 0.587 ± 0.098; max in a stratum 0.612 (obs_weight_tertile 2); smallest margin +0.130 (obs_weight_tertile 2, Jaccard 0.742).
- JPT_L8192: aggregate norm-only 0.546 ± 0.103; max in a stratum 0.548 (group JPT); smallest margin +0.131 (group JPT, Jaccard 0.678).
- EAS_L4096: aggregate norm-only 0.644 ± 0.094; max in a stratum 0.662 (group KHV); smallest margin +0.217 (group JPT, Jaccard 0.878).
- EAS_L8192: aggregate norm-only 0.601 ± 0.084; max in a stratum 0.666 (group JPT); smallest margin +0.187 (group JPT, Jaccard 0.853).
- ALL_L4096: aggregate norm-only 0.627 ± 0.068; max in a stratum 0.757 (group EUR); smallest margin +0.151 (group EUR, Jaccard 0.908).
- ALL_L8192: aggregate norm-only 0.582 ± 0.069; max in a stratum 0.669 (group EUR); smallest margin +0.231 (group EUR, Jaccard 0.900).

Tertile labels 0/1/2 = low/mid/high.

## 7. Trade-off: calibrated τ vs the query policy a·w_min > b (REV24 M2 — data for a decision by @avip, no recommendation)

The policy of CLAUDE.md §7 (2026-11-27) requires |q| ≥ w_min and τ > 1/w_min (a·w_min > b). Below: (i) the smallest w_min that the representative calibrated τ of §8 would satisfy and the share of REAL background records (tier × L) whose |x_i| is below it, i.e. who could not be used as a query; (ii) for a grid of w_min, the share of REAL records below w_min and the test TPR / FPR (mean ± sd over seeds) when each seed's calibrated τ is combined with the policy (predict 1 iff Z ≥ 0, |q| ≥ w_min and J > 1/w_min). Primary configuration, t = 1032193.

| Tier × L | objective | representative τ | w_min required | REAL records below it |
|---|---|---|---|---|
| JPT_L4096 | Youden | 1/125 | 126 | 100.0 % |
| JPT_L4096 | F1 | 1/110 | 111 | 100.0 % |
| JPT_L8192 | Youden | 1/143 | 144 | 79.8 % |
| JPT_L8192 | F1 | 1/138 | 139 | 76.0 % |
| EAS_L4096 | Youden | 1/47 | 48 | 100.0 % |
| EAS_L4096 | F1 | 1/45 | 46 | 100.0 % |
| EAS_L8192 | Youden | 1/87 | 88 | 100.0 % |
| EAS_L8192 | F1 | 1/64 | 65 | 99.6 % |
| ALL_L4096 | Youden | 1/32 | 33 | 100.0 % |
| ALL_L4096 | F1 | 1/16 | 17 | 87.2 % |
| ALL_L8192 | Youden | 1/59 | 60 | 100.0 % |
| ALL_L8192 | F1 | 2/45 | 23 | 75.3 % |

| Tier × L | w_min | REAL records below w_min | objective | seeds whose τ meets a·w_min > b | test queries refused (of 10) | test TPR | test FPR |
|---|---|---|---|---|---|---|---|
| JPT_L4096 | 2 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 2 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 3 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 3 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 5 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 5 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 10 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0004 ± 0.0009 |
| JPT_L4096 | 10 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0004 ± 0.0009 |
| JPT_L4096 | 20 | 0.0 % | Youden | 0/20 | 0.00 | 0.011 ± 0.018 | 0.0079 ± 0.0044 |
| JPT_L4096 | 20 | 0.0 % | F1 | 0/20 | 0.00 | 0.011 ± 0.018 | 0.0079 ± 0.0044 |
| JPT_L4096 | 50 | 15.4 % | Youden | 0/20 | 0.70 | 0.212 ± 0.079 | 0.0768 ± 0.0212 |
| JPT_L4096 | 50 | 15.4 % | F1 | 0/20 | 0.70 | 0.212 ± 0.079 | 0.0768 ± 0.0212 |
| JPT_L4096 | 100 | 100.0 % | Youden | 4/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 100 | 100.0 % | F1 | 9/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 200 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L4096 | 200 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 2 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 2 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 3 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 3 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 5 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 5 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 10 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0001 ± 0.0005 |
| JPT_L8192 | 10 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0001 ± 0.0005 |
| JPT_L8192 | 20 | 0.0 % | Youden | 0/20 | 0.00 | 0.008 ± 0.015 | 0.0036 ± 0.0025 |
| JPT_L8192 | 20 | 0.0 % | F1 | 0/20 | 0.00 | 0.008 ± 0.015 | 0.0036 ± 0.0025 |
| JPT_L8192 | 50 | 0.0 % | Youden | 0/20 | 0.00 | 0.102 ± 0.046 | 0.0604 ± 0.0158 |
| JPT_L8192 | 50 | 0.0 % | F1 | 0/20 | 0.00 | 0.102 ± 0.046 | 0.0604 ± 0.0158 |
| JPT_L8192 | 100 | 14.4 % | Youden | 0/20 | 0.90 | 0.409 ± 0.107 | 0.2230 ± 0.0314 |
| JPT_L8192 | 100 | 14.4 % | F1 | 0/20 | 0.90 | 0.409 ± 0.107 | 0.2230 ± 0.0314 |
| JPT_L8192 | 200 | 100.0 % | Youden | 13/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| JPT_L8192 | 200 | 100.0 % | F1 | 15/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 2 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 2 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 3 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 3 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 5 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0001 ± 0.0002 |
| EAS_L4096 | 5 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0001 ± 0.0002 |
| EAS_L4096 | 10 | 9.1 % | Youden | 0/20 | 0.30 | 0.008 ± 0.014 | 0.0010 ± 0.0009 |
| EAS_L4096 | 10 | 9.1 % | F1 | 0/20 | 0.30 | 0.008 ± 0.014 | 0.0010 ± 0.0009 |
| EAS_L4096 | 20 | 76.4 % | Youden | 0/20 | 6.05 | 0.048 ± 0.026 | 0.0043 ± 0.0030 |
| EAS_L4096 | 20 | 76.4 % | F1 | 0/20 | 6.05 | 0.048 ± 0.026 | 0.0043 ± 0.0030 |
| EAS_L4096 | 50 | 100.0 % | Youden | 13/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 50 | 100.0 % | F1 | 13/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 100 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 100 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 200 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L4096 | 200 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 2 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 2 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 3 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 3 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 5 | 0.0 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0001 |
| EAS_L8192 | 5 | 0.0 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0001 |
| EAS_L8192 | 10 | 0.0 % | Youden | 0/20 | 0.00 | 0.002 ± 0.007 | 0.0007 ± 0.0010 |
| EAS_L8192 | 10 | 0.0 % | F1 | 0/20 | 0.00 | 0.002 ± 0.007 | 0.0007 ± 0.0010 |
| EAS_L8192 | 20 | 5.8 % | Youden | 0/20 | 0.40 | 0.017 ± 0.019 | 0.0045 ± 0.0020 |
| EAS_L8192 | 20 | 5.8 % | F1 | 0/20 | 0.40 | 0.017 ± 0.019 | 0.0045 ± 0.0020 |
| EAS_L8192 | 50 | 96.4 % | Youden | 0/20 | 9.30 | 0.021 ± 0.031 | 0.0030 ± 0.0049 |
| EAS_L8192 | 50 | 96.4 % | F1 | 4/20 | 9.30 | 0.019 ± 0.028 | 0.0027 ± 0.0046 |
| EAS_L8192 | 100 | 100.0 % | Youden | 14/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 100 | 100.0 % | F1 | 18/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 200 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| EAS_L8192 | 200 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 2 | 3.8 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 2 | 3.8 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 3 | 12.0 % | Youden | 0/20 | 0.00 | 0.002 ± 0.007 | 0.0000 ± 0.0000 |
| ALL_L4096 | 3 | 12.0 % | F1 | 0/20 | 0.00 | 0.002 ± 0.007 | 0.0000 ± 0.0000 |
| ALL_L4096 | 5 | 35.3 % | Youden | 0/20 | 1.35 | 0.022 ± 0.021 | 0.0001 ± 0.0001 |
| ALL_L4096 | 5 | 35.3 % | F1 | 0/20 | 1.35 | 0.022 ± 0.021 | 0.0001 ± 0.0001 |
| ALL_L4096 | 10 | 72.1 % | Youden | 0/20 | 6.30 | 0.019 ± 0.022 | 0.0007 ± 0.0005 |
| ALL_L4096 | 10 | 72.1 % | F1 | 0/20 | 6.30 | 0.019 ± 0.022 | 0.0007 ± 0.0005 |
| ALL_L4096 | 20 | 93.3 % | Youden | 1/20 | 8.90 | 0.029 ± 0.028 | 0.0027 ± 0.0025 |
| ALL_L4096 | 20 | 93.3 % | F1 | 10/20 | 8.90 | 0.016 ± 0.020 | 0.0016 ± 0.0020 |
| ALL_L4096 | 50 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 50 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 100 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 100 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 200 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L4096 | 200 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 2 | 0.1 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 2 | 0.1 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 3 | 0.5 % | Youden | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 3 | 0.5 % | F1 | 0/20 | 0.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 5 | 3.4 % | Youden | 0/20 | 0.05 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 5 | 3.4 % | F1 | 0/20 | 0.05 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 10 | 34.7 % | Youden | 0/20 | 2.15 | 0.020 ± 0.024 | 0.0008 ± 0.0006 |
| ALL_L8192 | 10 | 34.7 % | F1 | 0/20 | 2.15 | 0.020 ± 0.024 | 0.0008 ± 0.0006 |
| ALL_L8192 | 20 | 73.4 % | Youden | 0/20 | 7.10 | 0.014 ± 0.025 | 0.0030 ± 0.0015 |
| ALL_L8192 | 20 | 73.4 % | F1 | 7/20 | 7.10 | 0.009 ± 0.015 | 0.0024 ± 0.0013 |
| ALL_L8192 | 50 | 99.7 % | Youden | 5/20 | 9.90 | 0.004 ± 0.014 | 0.0011 ± 0.0033 |
| ALL_L8192 | 50 | 99.7 % | F1 | 14/20 | 9.90 | 0.001 ± 0.002 | 0.0002 ± 0.0005 |
| ALL_L8192 | 100 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 100 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 200 | 100.0 % | Youden | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |
| ALL_L8192 | 200 | 100.0 % | F1 | 20/20 | 10.00 | 0.000 ± 0.000 | 0.0000 ± 0.0000 |

Without the policy, the same seeds give the test TPR / FPR of §4 (t = 1032193). Per seed: `wp4a_policy_tradeoff_runs_SYNTHETIC_spikein_REAL_bg.csv`.

## 8. Proposed (a, b) list for WP4 — PROPOSAL ONLY (@avip locks it)

Operational candidates per tier × L (primary configuration): the τ calibrated on the seed-0 calibration split (the WP4 export is seed 0, so these are out-of-sample for its test pairs) and the selected fraction closest to the median over seeds; plus Guard 2 stress tests and negative controls. Z range = over every unordered pair of the seed-0 matrix.

| Tier × L | role | t | a/b | τ | Guard 2 | Z min / max (seed 0, all pairs) | within ±(t−1)/2 | mismatches |
|---|---|---|---|---|---|---|---|---|
| JPT_L4096 | operational_Youden_seed0_calibrated | 1032193 | 1/124 | 0.00806 | OK | -173 / 1481 | yes | 0 |
| JPT_L4096 | representative_Youden_median_over_seeds | 1032193 | 1/125 | 0.00800 | OK | -173 / 1494 | yes | 0 |
| JPT_L4096 | t65537_Youden_seed0_calibrated | 65537 | 1/64 | 0.01562 | OK | -173 / 701 | yes | 0 |
| JPT_L4096 | operational_F1_seed0_calibrated | 1032193 | 1/110 | 0.00909 | OK | -173 / 1299 | yes | 0 |
| JPT_L4096 | representative_F1_median_over_seeds | 1032193 | 1/110 | 0.00909 | OK | -173 / 1299 | yes | 0 |
| JPT_L4096 | stress_largest_b_selected | 1032193 | 1/157 | 0.00637 | OK | -173 / 1910 | yes | 0 |
| JPT_L8192 | operational_Youden_seed0_calibrated | 1032193 | 1/219 | 0.00457 | OK | -335 / 6503 | yes | 0 |
| JPT_L8192 | representative_Youden_median_over_seeds | 1032193 | 1/143 | 0.00699 | OK | -335 / 4147 | yes | 0 |
| JPT_L8192 | t65537_Youden_seed0_calibrated | 65537 | 1/56 | 0.01786 | OK | -335 / 1450 | yes | 0 |
| JPT_L8192 | operational_F1_seed0_calibrated | 1032193 | 1/219 | 0.00457 | OK | -335 / 6503 | yes | 0 |
| JPT_L8192 | representative_F1_median_over_seeds | 1032193 | 1/138 | 0.00725 | OK | -335 / 3992 | yes | 0 |
| JPT_L8192 | stress_largest_b_selected | 1032193 | 2/297 | 0.00673 | OK | -670 / 8635 | yes | 0 |
| EAS_L4096 | operational_Youden_seed0_calibrated | 1032193 | 1/45 | 0.02222 | OK | -71 / 415 | yes | 0 |
| EAS_L4096 | representative_Youden_median_over_seeds | 1032193 | 1/47 | 0.02128 | OK | -71 / 435 | yes | 0 |
| EAS_L4096 | t65537_Youden_seed0_calibrated | 65537 | 1/45 | 0.02222 | OK | -71 / 415 | yes | 0 |
| EAS_L4096 | operational_F1_seed0_calibrated | 1032193 | 1/40 | 0.02500 | OK | -71 / 365 | yes | 0 |
| EAS_L4096 | representative_F1_median_over_seeds | 1032193 | 1/45 | 0.02222 | OK | -71 / 415 | yes | 0 |
| EAS_L4096 | stress_largest_b_selected | 1032193 | 1/60 | 0.01667 | OK | -71 / 565 | yes | 0 |
| EAS_L8192 | operational_Youden_seed0_calibrated | 1032193 | 1/85 | 0.01176 | OK | -133 / 1109 | yes | 0 |
| EAS_L8192 | representative_Youden_median_over_seeds | 1032193 | 1/87 | 0.01149 | OK | -133 / 1137 | yes | 0 |
| EAS_L8192 | t65537_Youden_seed0_calibrated | 65537 | 1/66 | 0.01515 | OK | -133 / 843 | yes | 0 |
| EAS_L8192 | operational_F1_seed0_calibrated | 1032193 | 2/81 | 0.02469 | OK | -266 / 972 | yes | 0 |
| EAS_L8192 | representative_F1_median_over_seeds | 1032193 | 1/64 | 0.01562 | OK | -133 / 815 | yes | 0 |
| EAS_L8192 | stress_largest_b_selected | 1032193 | 1/110 | 0.00909 | OK | -133 / 1459 | yes | 0 |
| ALL_L4096 | operational_Youden_seed0_calibrated | 1032193 | 1/33 | 0.03030 | OK | -59 / 435 | yes | 0 |
| ALL_L4096 | representative_Youden_median_over_seeds | 1032193 | 1/32 | 0.03125 | OK | -59 / 421 | yes | 0 |
| ALL_L4096 | t65537_Youden_seed0_calibrated | 65537 | 1/33 | 0.03030 | OK | -59 / 435 | yes | 0 |
| ALL_L4096 | operational_F1_seed0_calibrated | 1032193 | 1/29 | 0.03448 | OK | -59 / 379 | yes | 0 |
| ALL_L4096 | representative_F1_median_over_seeds | 1032193 | 1/16 | 0.06250 | OK | -59 / 197 | yes | 0 |
| ALL_L4096 | stress_largest_b_selected | 1032193 | 1/45 | 0.02222 | OK | -59 / 603 | yes | 0 |
| ALL_L8192 | operational_Youden_seed0_calibrated | 1032193 | 1/59 | 0.01695 | OK | -102 / 1830 | yes | 0 |
| ALL_L8192 | representative_Youden_median_over_seeds | 1032193 | 1/59 | 0.01695 | OK | -102 / 1830 | yes | 0 |
| ALL_L8192 | t65537_Youden_seed0_calibrated | 65537 | 1/59 | 0.01695 | OK | -102 / 1830 | yes | 0 |
| ALL_L8192 | operational_F1_seed0_calibrated | 1032193 | 1/17 | 0.05882 | OK | -102 / 486 | yes | 0 |
| ALL_L8192 | representative_F1_median_over_seeds | 1032193 | 2/45 | 0.04444 | OK | -204 / 1324 | yes | 0 |
| ALL_L8192 | stress_largest_b_selected | 1032193 | 1/80 | 0.01250 | OK | -102 / 2502 | yes | 0 |
| every tier x L | stress_guard2_boundary_a | 1032193 | 516/1547 | 0.33355 | OK | -172860 / 25773 | yes | 0 |
| every tier x L | stress_guard2_boundary_b_minus_a | 1032193 | 1/1033 | 0.00097 | OK | -335 / 32998 | yes | 0 |
| every tier x L | stress_guard2_boundary_a | 65537 | 32/97 | 0.32990 | OK | -10720 / 1627 | yes | 0 |
| every tier x L | stress_guard2_boundary_b_minus_a | 65537 | 1/66 | 0.01515 | OK | -335 / 2054 | yes | 0 |
| every tier x L | negative_control_guard2_must_refuse | 1032193 | 517/1549 | 0.33376 | REFUSE | -173195 / 25796 | yes | 0 |
| every tier x L | negative_control_guard2_must_refuse | 1032193 | 1/1034 | 0.00097 | REFUSE | -335 / 33030 | yes | 0 |
| every tier x L | negative_control_guard2_must_refuse | 65537 | 33/100 | 0.33000 | REFUSE | -11055 / 1677 | yes | 0 |
| every tier x L | negative_control_guard2_must_refuse | 65537 | 1/67 | 0.01493 | REFUSE | -335 / 2086 | yes | 0 |

Guard 2 is a worst-case bound over |q|, |x_i| ≤ w = 500. The seed-0 matrices stay far below it (Z of every proposed fraction, including the negative controls, is inside ±(t−1)/2 on the real pairs), so a wrap-around test in WP4 needs extra synthetic edge vectors (e.g. |q| = |x_i| = 500 with ⟨q, x_i⟩ = 0 and = 500); the negative controls here only test that the Guard 2 check refuses them.

## 9. Files

- `wp4a_auc_runs_SYNTHETIC_spikein_REAL_bg.csv`, `wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv` (now with `cal_empty`, `test_n_pred_pos`), `wp4a_strata_test_pooled_SYNTHETIC_spikein_REAL_bg.csv`, `wp4a_cases_SYNTHETIC_spikein_REAL_bg.csv`, `wp4a_planted_SYNTHETIC_spikein_REAL_bg.csv`, `wp4a_signature_loci_SYNTHETIC_spikein_REAL_bg.csv`, `wp4a_policy_tradeoff_runs_SYNTHETIC_spikein_REAL_bg.csv`, `wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.json`.
- WP4 input (primary, seed 0; SYNTHETIC; .npy gitignored): `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` — X_*.npy, rows_*.tsv, reserved_cols_*.tsv (unchanged bytes, checked), new pairs_test_seed0_*.tsv and manifest_SYNTHETIC.json (SHA-256, m_j over n = 8192, proposed (a, b) list).
- ROC figure (primary, test split pooled): `experiments/figures/wp4a_roc_primary_SYNTHETIC_v2_2026-12-06.png`.

## 10. Changes from v1 (REV24)

- M1: the all-pairs cross-check now covers every τ selected over all seeds (v1 covered only the seed-0 τ while the text said all seeds).
- M3: disclosure paragraphs (§1), Youden table and τ median [IQR] + decimal range (§4).
- M4: manifest_SYNTHETIC.json, pairs_test_seed0_*.tsv, proposed (a, b) list (§8).
- m1: the empty prediction is a calibration candidate; this can change τ only where every non-empty candidate had objective ≤ 0 (seen in v1 for Youden, t = 65537, JPT_L8192).
- m2: wording of the hash checks, binary checks on all REAL inputs; carriers line no longer says "seed 0".
- m3, m5: notes on odd population sizes, uncarried cases at p = 0.85, norm-only within strata. m4: figure styles (v2 PNG).
- M2: trade-off table only (§7); the policy decision stays with @avip.
