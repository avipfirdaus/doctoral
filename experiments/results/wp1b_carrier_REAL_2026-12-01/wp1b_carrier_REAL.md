# WP1b — REAL background carrier matrices (no spike-in), 2026-12-01

**Label: REAL.** 1000G Phase 3 chr22 v5b. No signature is planted here; the pilot spike-in is in `spikein_SYNTHETIC_PILOT/`.

Script: `experiments/scripts/wp1b_carrier_matrix.py` (sha256 `5cd867898a552298…`). VCF MD5 `afdf383a32fcef939ca8a468bef23759`; ClinVar MD5 `a4971520f2c31e7b15cdffa06ec6c2ac` (##fileDate=2026-11-08); panel MD5 `7ee5675553088230530a7fe88c22f201`.

## 1. Validation of the VCF

| Check | Count |
|---|---|
| Records (all CHROM = 22) | 1103547 |
| Records with CHROM != 22 | 0 |
| Non-PASS records | 0 |
| Biallelic SNP records (ACGT, REF != ALT) | 1055454 |
| Multiallelic SNP records (comma ALT) | 4063 |
| Other records (indel / SV / symbolic) | 44030 |
| SNPs sharing POS with another biallelic SNP (split multiallelic) | 2 |
| SNPs sharing POS only with indel / multiallelic / other records | 965 |
| Bad or missing AF/EAS_AF | 0 |
| Loci dropped: missing GT / non-diploid / bad allele / bad FORMAT | 0 / 0 / 0 / 0 |

Header: `##reference=ftp://ftp.1000genomes.ebi.ac.uk//vol1/ftp/technical/reference/phase2_reference_assembly_sequence/hs37d5.fa.gz`; `##contig=<ID=22,assembly=b37,length=51304566>`.

## 2. Panel rule (G-b) and pools

- Filter (G-a): JPT/EAS A1 folded `EAS_AF`, ALL A2 folded `AF`, threshold 0.01, polymorphic in tier; carrier = minor allele by that frequency.
- Site policy `drop_any_shared`: SNPs whose POS has more than one VCF record are excluded from the pool.
- All chr22 ClinVar P/LP SNV keys (CHROM:POS:REF:ALT) are excluded from the background pool.
- Background = the L − R eligible loci with the smallest SHA-256 rank (salt `WP1b-panel-v1`), sorted by position; R = 64 reserved slots at the end, UNASSIGNED in the REAL output.

| Tier | eligible by INFO | eligible + polymorphic | dropped (shared POS) | excluded (ClinVar P/LP key) | pool | pool REF-minor |
|---|---|---|---|---|---|---|
| JPT | 949026 | 51673 | 60 | 1 | 51612 | 228 |
| EAS | 949026 | 198241 | 244 | 8 | 197989 | 1527 |
| ALL | 884505 | 880724 | 829 | 42 | 879853 | 525 |

## 3. |x_i| per tier × L (background columns; after Guard 1)

| Tier | L total | background cols | N before | N after | min | median | mean | max | empty dropped | > w_max (500) | REF-minor cols |
|---|---|---|---|---|---|---|---|---|---|---|---|
| JPT | 4096 | 4032 | 104 | 104 | 36 | 61.0 | 61.12 | 93 | 0 | 0 | 15 |
| JPT | 8192 | 8128 | 104 | 104 | 76 | 125.0 | 123.79 | 168 | 0 | 0 | 33 |
| EAS | 4096 | 4032 | 504 | 504 | 5 | 15.0 | 15.91 | 36 | 0 | 0 | 29 |
| EAS | 8192 | 8128 | 504 | 504 | 10 | 31.0 | 31.99 | 73 | 0 | 0 | 59 |
| ALL | 4096 | 4032 | 2504 | 2478 | 1 | 6.0 | 7.95 | 32 | 26 | 0 | 2 |
| ALL | 8192 | 8128 | 2504 | 2503 | 1 | 12.0 | 16.17 | 53 | 1 | 0 | 3 |

Guard 2 check (max |x_i| ≤ w_max = 500): JPT_L4096 OK, JPT_L8192 OK, EAS_L4096 OK, EAS_L8192 OK, ALL_L4096 OK, ALL_L8192 OK

## 4. Guard 1 (G-d): empty records removed

- JPT_L4096: 0 removed.
- JPT_L8192: 0 removed.
- EAS_L4096: 0 removed.
- EAS_L8192: 0 removed.
- **ALL_L4096**: 26 removed (N 2504 → 2478): HG00183 (FIN/EUR), HG00187 (FIN/EUR), HG00242 (GBR/EUR), HG00243 (GBR/EUR), HG00338 (FIN/EUR), HG00353 (FIN/EUR), HG01183 (PUR/AMR), HG01630 (IBS/EUR), HG01672 (IBS/EUR), HG02221 (IBS/EUR), HG02266 (PEL/AMR), HG02278 (PEL/AMR), HG02312 (PEL/AMR), HG02345 (PEL/AMR), HG02396 (CDX/EAS), HG02699 (PJL/SAS), HG03706 (PJL/SAS), HG03784 (ITU/SAS), NA12058 (CEU/EUR), NA12748 (CEU/EUR), NA12751 (CEU/EUR), NA12762 (CEU/EUR), NA12776 (CEU/EUR), NA12828 (CEU/EUR), NA19732 (MXL/AMR), NA21135 (GIH/SAS).
- **ALL_L8192**: 1 removed (N 2504 → 2503): HG02396 (CDX/EAS).
- ALL_L4096: H1/H2/H3 sizes [835, 835, 834] before → [826, 826, 826] if re-balanced after removal (no sample-to-hospital assignment exists yet; G-l).
- ALL_L8192: H1/H2/H3 sizes [835, 835, 834] before → [835, 834, 834] if re-balanced after removal (no sample-to-hospital assignment exists yet; G-l).

## 5. ClinVar P/LP SNVs (G-m data; decision not taken here)

- chr22 P/LP SNVs: 3620 (1226 with ≥ 2 stars); present in 1000G with same (POS, REF, ALT): 43 (32 with ≥ 2 stars); same POS but other allele in 1000G: 55.
- Loci that would enter the tier pool (eligible + polymorphic + site policy) if they were not excluded: JPT 1 (≥ 2 stars 0); EAS 8 (≥ 2 stars 4); ALL 42 (≥ 2 stars 32).
- Loci with ≥ 1 ALT carrier: JPT 1; EAS 8; ALL 42.
- Per locus: `experiments/results/wp1b_carrier_REAL_2026-12-01/clinvar_gm_loci_REAL.csv`; per gene: `experiments/results/wp1b_carrier_REAL_2026-12-01/clinvar_gm_per_gene_REAL.csv`.

### Per gene: maximum over genes and number of genes with ≥ 20 loci

| Count per gene | max over genes | genes with ≥ 20 | genes with ≥ 1 |
|---|---|---|---|
| snv_all | 353 | 41 | 116 |
| snv_2star | 211 | 14 | 67 |
| in1000G_all | 5 | 0 | 21 |
| in1000G_2star | 4 | 0 | 19 |
| pool_JPT_all | 1 | 0 | 1 |
| pool_EAS_all | 3 | 0 | 6 |
| pool_ALL_all | 5 | 0 | 21 |
| pool_ALL_2star | 4 | 0 | 19 |

### Top 15 genes by ≥ 2-star SNVs

| gene | snv_all | snv_2star | in1000G_all | in1000G_2star | pool_JPT_all | pool_EAS_all | pool_ALL_all | pool_ALL_2star |
|---|---|---|---|---|---|---|---|---|
| CHEK2 | 301 | 211 | 4 | 3 | 0 | 0 | 4 | 3 |
| LZTR1 | 353 | 204 | 3 | 2 | 1 | 1 | 3 | 2 |
| ARSA | 240 | 119 | 5 | 3 | 0 | 1 | 5 | 3 |
| PLA2G6 | 125 | 59 | 4 | 4 | 0 | 3 | 4 | 4 |
| DEPDC5 | 214 | 55 | 0 | 0 | 0 | 0 | 0 | 0 |
| NF2 | 163 | 49 | 0 | 0 | 0 | 0 | 0 | 0 |
| TRMU | 86 | 37 | 1 | 1 | 0 | 0 | 1 | 1 |
| TYMP | 116 | 34 | 1 | 1 | 0 | 0 | 1 | 1 |
| MLC1 | 81 | 34 | 0 | 0 | 0 | 0 | 0 | 0 |
| ADSL | 60 | 29 | 2 | 1 | 0 | 1 | 2 | 1 |
| SMARCB1 | 70 | 27 | 0 | 0 | 0 | 0 | 0 | 0 |
| MYH9 | 52 | 23 | 0 | 0 | 0 | 0 | 0 | 0 |
| ADA2 | 61 | 22 | 4 | 4 | 0 | 0 | 4 | 4 |
| TRIOBP | 59 | 22 | 1 | 1 | 0 | 0 | 1 | 1 |
| EP300 | 133 | 17 | 0 | 0 | 0 | 0 | 0 | 0 |

