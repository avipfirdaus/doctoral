# WP1b pilot spike-in — SYNTHETIC_PILOT (2026-12-01)

**Label: SYNTHETIC_PILOT.** Signature planted on a COPY of the REAL background (REAL file hashes checked before/after). Pilot only: G-c, G-l and G-m are not decided; these numbers are not results.

Parameters: k = 20, n_cases = 10 per tier, penetrance = 0.85, seed = 20261201, R = 64 reserved slots.

## Signature (same rule for every tier and L)

- Reserved slots filled with ClinVar P/LP SNVs present in 1000G: 43 of 64 (21 UNUSED_PILOT, value 0).
- k = 20 loci in 14 genes: ADA2, ADSL, ARSA, CHEK2, CYB5R3, IFT27, PLA2G6, RNU12, TANGO2, TMPRSS6, TRIOBP, TUBGCP6, TYMP, UPB1.
- Loci: 17669339:T>C (ADA2, 2*); 17684454:G>A (ADA2, 2*); 17687997:C>T (ADA2, 2*); 20030915:C>T (TANGO2, 2*); 24919586:G>A (UPB1, 2*); 29107895:A>G (CHEK2, 2*); 29121229:A>C (CHEK2, 2*); 37159019:G>A (IFT27, 2*); 37480815:G>T (TMPRSS6, 2*); 38134727:G>A (TRIOBP, 2*); 38516895:C>T (PLA2G6, 2*); 38528924:C>A (PLA2G6, 2*); 38541632:C>T (PLA2G6, 2*); 40754954:G>A (ADSL, 2*); 43011335:G>A (RNU12, 2*); 43023623:C>T (CYB5R3, 2*); 50678643:G>A (TUBGCP6, 2*); 50967024:C>T (TYMP, 2*); 51064067:C>T (ARSA, 2*); 51065272:T>C (ARSA, 2*).

## Sanity check (plaintext Jaccard; SYNTHETIC_PILOT)

| Tier × L | shape | new bits planted | REAL carriers at signature loci (non-cases) | |x| cases median | |x| non-cases median | J case–case median | J case–noncase median (max) | AUC | REAL file unchanged |
|---|---|---|---|---|---|---|---|---|---|
| JPT_L4096 | 104×4096 | 175 | 0 | 76.5 | 61.5 | 0.1203 | 0.0065 (0.0873) | 1.0 | yes |
| JPT_L8192 | 104×8192 | 160 | 0 | 125.5 | 125.0 | 0.0569 | 0.0044 (0.0789) | 0.9972 | yes |
| EAS_L4096 | 504×4096 | 167 | 7 | 31.0 | 15.0 | 0.2889 | 0.0 (0.0714) | 1.0 | yes |
| EAS_L8192 | 504×8192 | 178 | 7 | 54.5 | 31.0 | 0.1772 | 0.0 (0.1477) | 1.0 | yes |
| ALL_L4096 | 2478×4096 | 177 | 27 | 24.0 | 6.0 | 0.4571 | 0.0 (0.1042) | 1.0 | yes |
| ALL_L8192 | 2503×8192 | 173 | 28 | 28.5 | 12.0 | 0.3409 | 0.0 (0.12) | 1.0 | yes |

Not a result: the case count, penetrance, signature design and loci are placeholders until G-c, G-l and G-m are decided. JPT and EAS signature loci are almost all monomorphic in the tier, so their background column is 0.
