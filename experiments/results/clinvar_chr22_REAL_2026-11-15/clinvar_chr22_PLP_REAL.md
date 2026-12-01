# ClinVar GRCh37 chr22 P/LP availability (REAL, descriptive; no planting)

ClinVar file: `data/raw/clinvar_GRCh37_2026-11-15/clinvar.vcf.gz`; 1000G: `data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`; samples JPT=104, EAS=504, ALL=2504

P/LP = first CLNSIG term in {Pathogenic, Likely_pathogenic, Pathogenic/Likely_pathogenic}.

| Quantity | Count |
|---|---|
| chr22 P/LP records (all variant types) | 7214 |
| of which biallelic SNVs (REF/ALT single base) | 3620 |
| SNVs with review >= 1 star | 3319 |
| SNVs with review >= 2 stars | 1226 |
| SNVs present in 1000G chr22 (same POS/REF/ALT) | 43 |
| ... with 1000G global AF < 0.01 | 43 |
| ... with 1000G EAS_AF >= 0.01 (not rare in EAS) | 0 |
| ... with >= 1 carrier in JPT / EAS / ALL | 1 / 8 / 42 |
| distinct genes among >=1-star SNVs | 96 |

Top genes (>=1-star SNVs): LZTR1 (351), CHEK2 (299), ARSA (227), DEPDC5 (206), NF2 (159), PLA2G6 (121), EP300 (120), SOX10 (103), MYO18B (94), TYMP (94), TRMU (84), MLC1 (74), SMARCB1 (66), SHANK3 (66), TUBGCP6 (60)

## SNVs present in 1000G

| POS | REF>ALT | gene | CLNSIG | stars | AF | EAS_AF | carriers JPT/EAS/ALL |
|---|---|---|---|---|---|---|---|
| 17669238 | C>T | ADA2 | Pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 17669339 | T>C | ADA2 | Pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 17684454 | G>A | ADA2 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 17687997 | C>T | ADA2 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 20030915 | C>T | TANGO2 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 21336862 | T>A | LZTR1 | Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 21346593 | C>T | LZTR1 | Likely_pathogenic | 3 | 0.000199681 | 0 | 0/0/1 |
| 21350162 | G>C | LZTR1 | Likely_pathogenic | 1 | 0.000199681 | 0.001 | 1/1/1 |
| 24896179 | G>C | UPB1 | Likely_pathogenic | 1 | 0 | 0 | 0/0/0 |
| 24919586 | G>A | UPB1 | Pathogenic/Likely_pathogenic | 2 | 0.000399361 | 0 | 0/0/2 |
| 26219533 | C>A | MYO18B | Pathogenic | 1 | 0.000199681 | 0 | 0/0/1 |
| 26422979 | C>T | MYO18B | Likely_pathogenic | 1 | 0.000199681 | 0.001 | 0/1/1 |
| 29087719 | C>A | CHEK2 | Pathogenic | 1 | 0.000199681 | 0 | 0/0/1 |
| 29107895 | A>G | CHEK2 | Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 29121229 | A>C | CHEK2 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 29130652 | G>A | CHEK2 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 32889265 | C>T | FBXO7 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 37159019 | G>A | IFT27 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 37469593 | C>T | TMPRSS6 | Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 37480815 | G>T | TMPRSS6 | Likely_pathogenic | 2 | 0.000399361 | 0 | 0/0/2 |
| 38134727 | G>A | TRIOBP | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 38508566 | G>A | PLA2G6 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0.001 | 0/1/1 |
| 38516895 | C>T | PLA2G6 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 38528924 | C>A | PLA2G6 | Pathogenic | 2 | 0.000199681 | 0.001 | 0/1/1 |
| 38541632 | C>T | PLA2G6 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0.001 | 0/1/1 |
| 40754954 | G>A | ADSL | Pathogenic/Likely_pathogenic | 2 | 0.000998403 | 0.005 | 0/5/5 |
| 40755311 | G>A | ADSL | Pathogenic | 1 | 0.000199681 | 0 | 0/0/1 |
| 42141935 | T>A | MEI1 | Pathogenic | 0 | 0.000199681 | 0.001 | 0/1/1 |
| 42191844 | G>T | MEI1 | Likely_pathogenic | 2 | 0.00319489 | 0 | 0/0/16 |
| 43011334 | G>A | RNU12 | Likely_pathogenic | 1 | 0.000199681 | 0 | 0/0/1 |
| 43011335 | G>A | RNU12 | Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 43023369 | G>A | CYB5R3 | Pathogenic/Likely_pathogenic | 2 | 0.000399361 | 0 | 0/0/2 |
| 43023623 | C>T | CYB5R3 | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 44073970 | G>T | EFCAB6 | Likely_pathogenic | 1 | 0.000199681 | 0 | 0/0/1 |
| 46749726 | G>A | TRMU | Pathogenic | 2 | 0.000399361 | 0 | 0/0/2 |
| 50302891 | C>T | ALG12 | Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 50678643 | G>A | TUBGCP6 | Pathogenic/Likely_pathogenic | 2 | 0.000399361 | 0 | 0/0/2 |
| 50967024 | C>T | TYMP | Pathogenic/Likely_pathogenic | 2 | 0.000399361 | 0 | 0/0/2 |
| 51064067 | C>T | ARSA | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 51064081 | G>T | ARSA | Likely_pathogenic | 1 | 0.000199681 | 0 | 0/0/1 |
| 51064668 | C>A | ARSA | Pathogenic | 1 | 0.000199681 | 0.001 | 0/1/1 |
| 51065272 | T>C | ARSA | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |
| 51065610 | G>A | ARSA | Pathogenic/Likely_pathogenic | 2 | 0.000199681 | 0 | 0/0/1 |

## All chr22 CLNSIG first-term counts (context)

| CLNSIG | n |
|---|---|
| Uncertain_significance | 53552 |
| Likely_benign | 24667 |
|  | 4518 |
| Benign | 4442 |
| Pathogenic | 3946 |
| Conflicting_classifications_of_pathogenicity | 3311 |
| Likely_pathogenic | 2377 |
| Benign/Likely_benign | 1816 |
| Pathogenic/Likely_pathogenic | 891 |
| drug_response | 393 |
| not_provided | 62 |
| risk_factor | 14 |
| no_classification_for_the_single_variant | 11 |
| Affects | 9 |
| no_classifications_from_unflagged_records | 3 |
| other | 2 |
| Uncertain_significance/VUS-high | 1 |
