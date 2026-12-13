# WP4a add-on: ALL-tier AUC stratified by super-population (SYNTHETIC spike-in on REAL 1000G background)

Script: `experiments/scripts/wp4a_superpop_auc_v1.py`; data: `.csv` in this folder. Controlled benchmark, not clinical data.

**Data limit.** Only seed 0 is stored for the ALL tier (pair files `pairs_test_seed0_ALL_L{4096,8192}_*`). WP4a used 20 seeds, but the
carrier matrices and the other seeds' pair files are not in the repo (raw VCF absent), so seeds 1-19 cannot be recomputed here.
Seed 0 test split: 10 cases (query side) vs 1,250 test records; 90 positive pairs (case-case), about 12.4k negatives.
Scores follow WP4a: Jaccard, Hamming (-(wq+wd-2*inter)), norm-only (|x_i| of record). AUC = Mann-Whitney, ties 1/2.
A stratum is reported only if it has >= 20 positives and >= 20 negatives.

| L | stratum | n_pos | n_neg | Jaccard | Hamming | norm-only |
|---|---|---|---|---|---|---|
| 4096 | overall | 90 | 12360 | 0.881 | 0.418 | 0.715 |
| 4096 | same super-pop (pooled) | 20 | 2783 | 0.905 | 0.428 | 0.672 |
| 4096 | cross super-pop | 70 | 9577 | 0.877 | 0.413 | 0.735 |
| 8192 | overall | 90 | 12490 | 0.866 | 0.435 | 0.653 |
| 8192 | same super-pop (pooled) | 20 | 2807 | 0.886 | 0.453 | 0.647 |
| 8192 | cross super-pop | 70 | 9683 | 0.871 | 0.428 | 0.662 |

Per super-population (same-pop pairs only), both L: AFR 12 pos / 1316 neg; EUR 6 / 735-753; SAS 2 / 480-486; AMR 0 / 0; EAS 0 / 252.
All are below the minimum, so **no per-super-population AUC is reported** (too small). Pooled same-super-pop has only 20 positives
from 9 distinct queries (wide uncertainty; no CI computed).

**Reading.** The full case set (20 cases, calib + test) is AFR 7, AMR 2, EAS 3, EUR 5, SAS 3; most positive pairs (70/90) are cross-super-population, and Jaccard AUC there (0.877 / 0.871) is about equal to the overall AUC. Within
same-super-pop pairs it is not lower (0.905 / 0.886). If AUC came from ancestry, it should collapse when positives and negatives are compared in the cross stratum; it does not. Hamming stays below 0.5 and norm-only stays 0.65-0.74.
Limits: seed 0 only; cases chosen irrespective of ancestry, so per-pop AUC cannot be estimated; same-pop pooled stratum has 20 positives.
