# Threat Models of Privacy-Preserving Similar-Patient Query (SPQ) / Genomic Similarity Search — Comparison for J1 (IEEE Access)

Compiled 2026-11-10. Reading status per paper: **[full]** = full text read in this session (or in the earlier repo note for Pratapa & Essex), **[partial]** = publisher HTML / key sections read, **[abstract]** = abstract / metadata only, **[NEEDS VERIFICATION]** = from prior knowledge or secondary listing, not confirmed this session. "Inference" marks my own reading, not a statement of the paper.

## Q0. Per-paper threat-model extraction (comparison table + notes)

### Takeaway
Of 11 assigned works, every SPQ protocol except PRISM (not an SPQ) is two-party, or has one key holder who learns the bit, score or record IDs. None found pairs a threshold/multiparty key committee with a 1-bit SPQ output. Salem et al. 2019 already has a DP/query-cap mechanism (sparse vector technique). Mouchet et al. 2021 already defines the MHE-to-secret-share bridge that J1 Step 5 uses.

### Cited Findings

#### Comparison table

| # | Work (status) | Parties & roles | Who holds decryption key | Who learns what | Collusion / adversary | Output granularity | Query budget / DP | Metric | Primitive | Data & headline |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Essex, IEEE TIFS 14(10):2623–2632, 2019, doi:10.1109/TIFS.2019.2903651 [partial: preprint read] | 2 parties P_A, P_B (record holders) | Single key holder (DGK-style additively HE, key holder decrypts) | "For any d_ij = 1, P_A learns i" — matched record index | Semi-honest 2PC, no third party | Per-pair threshold bit → matched record indices | None found | Threshold Dice coefficient on bigram sets | DGK-variant additive HE + quadratic-residuosity threshold embedding | Patient-name DBs, tens of thousands of records, <2 h, ≈$2 cloud cost |
| 2 | Salem, Berrang, Humbert, Backes, PoPETs 2019(1):47–67, doi:10.2478/popets-2019-0004 [full] | 2: user (physician) and hospital; hospital publishes its encrypted data | Hospital holds Paillier private key | 3 settings: (i) both learn only the threshold bit; (ii) one learns the similarity value, the other the bit; (iii) the hospital learns nothing and the user learns the value | Semi-honest core; §9 defences vs malicious user (user profiling + DP) and malicious hospital (proof of decryption) | Bit or score per patient queried | **Yes: sparse vector technique (DP), cap c on positive outcomes and total query count k** (malicious-user defence) | (Weighted) Euclidean distance, Pearson correlation; weighted positions | Paillier (extended scheme), 1–2 rounds | 1000G-derived SNPs + methylation + miRNA; DNA SPQ <30 s for 1000 patients × 1000 positions, <5 s for 100 positions |
| 3 | Pratapa & Essex, JISA 85:103861, 2024, doi:10.1016/j.jisa.2024.103861 [full, earlier repo note] | 2: user and hospital, single round | Okamoto–Uchiyama key (threshold t fixed at keygen); hospital decrypts blinded value | Hospital gets the per-record bit; user and hospital both know which records match | Semi-honest; proof assumes 0 or 1 matching record | Boolean per record → list of similar records | None | Squared Euclidean distance on genotypes {0,1,2} | OU additive HE + quadratic residuosity threshold | 100k synthetic records from 1000G, ≤256 positions (Table 5: max 1359 at 256-bit), t = 0.50 |
| 4 | PRISM, Akkaya, Erdoğmuş, Akgün, Bioinformatics 41(10) btaf468, 2025 [partial: publisher HTML] | Hospitals (data owners), honest-but-curious cloud, researcher (querier), Key Management Committee (3–5 institutions) | **t-of-n threshold BFV, DKG; no member holds full key** | Researcher gathers ≥t partial decryptions and learns the result: MUL-IN = count of matching variants; ADD-IN = which variants match (shuffled) | Semi-honest; ≤ t−1 colluding committee members; no formal malicious proof | Variant counts / variant flags (not patient similarity) | **No DP, no formal budget**; governance: committee approves studies, single-variant/single-gene queries forbidden, ClinVar incidental-finding filter | Locus-wise Mendelian filters (recessive, dominant, de novo) | Threshold BFV (OpenFHE) | 6 CFTD exomes (TMCO1 recovered; 6.4M variants in ≈1.8 min); ADD-IN 17×–22× faster than MUL-IN; 1.6M variants × 128 samples in 15 s |
| 5 | Namazi, Farahpoor, Ayday, Pérez-González, Bioinformatics 41(3) btae754, 2025 [partial: publisher HTML] | Trusted certified institution (sequencing), key authority (KA), cloud SPU, data owners, queriers; N parties | Multi-key RLWE HE (Chen et al. 2019): each party has its own keys; distributed decryption, **querier combines shares** | Querier learns plaintext result Z | Semi-honest; users "might collude with the SPU" handled only informally; repeated-query inference out of scope | One result Z per query (granularity of DB search unclear) | None | Weighted SNP risk score, paternity, capped-distance SPQ min(|a_i−b_i|, c), Levenshtein record linkage | Multi-key HE | No real dataset named; ring 2^14, t = 2^16, depth 2; ~13 s per mult; ~17–53 s at input size 8000 |
| 6 | Zhu, Ayday, Vitenberg, Veeraragavan, IEEE TDSC 19(4):2771–2788, 2022, doi:10.1109/TDSC.2021.3074327 [partial: arXiv 1912.02045 threat model read] | Hospitals (each with its own key), single cloud (CSP), physician (client), trusted sequencing institution (CI) | Each hospital keeps its own keys; CP-ABE for record access | Client learns pseudonyms of patients above cosine threshold ε_c (max k_c results), then ASI (diagnosis/treatment) via authorisation | CI trusted; CSP semi-honest; **CSP + one hospital collusion enables brute force** (paper says) | Pseudonyms / records (threshold + result cap) | Result cap k_c only (not a privacy budget) | Cosine on Bloom-filter encodings | PRF-masked customised Bloom filter + hierarchical index, AES, CP-ABE | >60× faster than Wang et al., >95× faster than Asharov et al. |
| 7 | Asharov, Halevi, Lindell, Rabin, PoPETs 2018(4), **doi:10.1515/popets-2018-0034 (verified in PDF)** [full] | 2: client (doctor) and server (DB in clear) | No HE key; GC + OT | **Client learns indices/labels of k closest records; server learns nothing** | Semi-honest 2PC | Top-k record indices | None; server preprocessing reused for "an unlimited number of queries" | Approximate edit distance (block-wise vs reference) | Yao GC + OT extension (SCAPI) | iDASH: 500 seqs × ≈3500 length; ≈12 s one-time preprocessing, ≈1 s per top-5 query; exact top-k in 98% of queries |
| 8 | Wang, Huang, Zhao, Tang, Wang, Bu (GENSETS), ACM CCS 2015:492–503, doi:10.1145/2810103.2813725 [partial: full PDF grepped] | Querier (physician client) and each hospital (2PC per pair); two stages: cluster centres, then all patients of candidate hospitals | No HE key; garbled circuits | Client gets the thresholded edit-distance result; stage 1 shows which hospitals have a nearby cluster centre (inference: hospital-level leakage) | Semi-honest; relaxed ideal functionality (the sketch randomness r is revealed) | Threshold result per genome / hospital candidates | None | Approximate edit distance = size of the private set difference of VCF edits | GC + probabilistic set-difference-size thresholding | 1M patients across 250 hospitals in <200 min at 100 Mbps; thresholding <0.9 s per pair |
| 9 | Jagadeesh, Wu, Birgmeier, Boneh, Bejerano, Science 357(6352):692–695, 2017, doi:10.1126/science.aam9710 [abstract + secondary] | Patients/hospitals with 0/1 gene vectors; 2PC between data holders (e.g., two hospitals) | No HE; Yao GC | Parties learn only the output gene(s) (MAX, SETDIFF, INTERSECTION) | Semi-honest (inference; NEEDS VERIFICATION) | Causal gene / shared gene, no patient genome | None found | Set ops on gene-level damaging-variant vectors | Yao GC | Small cohorts, trios, two-hospital matching; "up to 99.7%" of the most sensitive genomic information kept private |
| 10 | SecurED, Gao, Palanikumar, Mouris, Nguyen, Trieu, PoPETs 2025(2):479–493, doi:10.56553/popets-2025-0072 [from repo SLR; NEEDS VERIFICATION of threat details] | 2PC (optional delegation to ≥2 servers) | MPC shares; no single key | Exact edit distance with band T′ revealed (per repo SLR) | Semi-honest 2PC; non-colluding servers when delegated | Exact distance / threshold | None known | Exact edit distance (Wagner–Fischer + Ukkonen band) | MP-SPDZ GC and SS | n = 1000 bp: GC 0.704 s LAN / 8.23 s WAN / 255.2 MB; SS 262.5 s / 9971 s / 404 MB |
| 11 | Mouchet, Troncoso-Pastoriza, Bossuat, Hubaux, PoPETs 2021(4):291–311, doi:10.2478/popets-2021-0071 [abstract verified; protocol details NEEDS VERIFICATION] | N parties, generic MPC primitive (not SPQ) | N-out-of-N secret key s = Σ s_i (collective KeyGen) | Defined by application | **Semi-honest, dishonest majority** (abstract); tolerates N−1 colluders (inference from N-out-of-N) | n/a | n/a | n/a | Multiparty BFV: CKG, relin-key gen, CKS/PCKS with smudging noise; encryption↔secret-share conversion bridging to LSSS-MPC (NEEDS VERIFICATION) | Lattigo; PIR among 8000 parties ≈1.31 MB/party, 61.7 s; PSI 8.6× faster, 39.3× less comm.; Beaver triples 20× more/s |

#### Per-paper notes (sources)
- Essex 2019: the functionality says "For any d_ij = 1, P_A learns i"; Definition 5 sets the semi-honest two-party model; the result is the threshold Dice coefficient on bigrams; the abstract says "tens of thousands of records" and the text says "under 2 hours at a cloud computing cost of around $2" — [preprint PDF](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf); venue/DOI 10.1109/tifs.2019.2903651, pp. 2623–2632 — [search metadata / Bohrium](https://www.bohrium.com/paper-details/secure-approximate-string-matching-for-privacy-preserving-record-linkage/812796454094503937-2443). The construction builds on DGK (Damgård et al.) with quadratic-residuosity threshold approximation — [preprint](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf).
- Salem et al. 2019: "three different settings of information released ... from both queried and querying parties learning only whether the similarity measure is below or above a predefined threshold (boolean outcome) to one of the two parties learning the final similarity measure and the other learning the boolean outcome"; Paillier; Fig. 1 inputs "Hospital: Private key and threshold", "Hospital: Decrypts res" — [PoPETs PDF](https://petsymposium.org/popets/2019/popets-2019-0004.pdf). §9.1 says that if the user knew the similarity value, "it would be quite easy for him to query specific SNPs ... to infer those of the hospital"; they therefore apply the sparse vector technique with a noised threshold and a bound c on positive-outcome queries out of k total ("further queries will not be answered"), and give an example with δ = 1e−10 → ε ≈ 11.64 — [PoPETs PDF](https://petsymposium.org/popets/2019/popets-2019-0004.pdf). §9.2 handles a malicious hospital with a proof of decryption — same source. Performance: "less than 30 seconds for 1000 users and 1000 positions, and less than 5 seconds for 100 positions" — same source.
- Pratapa & Essex 2024: details from the repo note `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md` (full text read 2026-11-10) — [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2214212624001637). Its Table 1 (14 works, Wang 2015 to Cheng 2023) could not be re-fetched this session (ScienceDirect 403, UWO repository link 404).
- PRISM 2025: Key Management Committee "e.g. 3–5 members", t-of-n DKG, collusion bound t−1, researcher combines ≥t partial decryptions; MUL-IN reveals a count, ADD-IN reveals which variants match; governance controls with no DP — [OUP Bioinformatics](https://academic.oup.com/bioinformatics/article/41/10/btaf468/8238621). The HTML has §4 sending filtered data to committee hospitals before decryption, which is not reconciled with the threat model (per the fetch summary) — same source.
- Namazi et al. 2025: roles CI (trusted), KA, SPU, data owners, queriers, all semi-honest; multi-key HE after Chen et al. 2019; querier combines partial decryptions; repeated-query inference out of scope; no DP — [OUP Bioinformatics](https://academic.oup.com/bioinformatics/article/41/3/btae754/7930213). The fetch summary reports inconsistent timing figures in the paper (17/35 s vs 17/34 s) — same source.
- Zhu et al. 2022: "We assume that the CI is a trusted party ... The CSP is assumed to be semi-honest ... if the CSP and one of the participating hospitals collude, the CSP may launch a brute-force attack"; client-set similarity threshold ε_c (cosine) and result cap k_c — [arXiv 1912.02045](https://arxiv.org/pdf/1912.02045); journal metadata — [dblp](https://dblp1.uni-trier.de/rec/journals/tdsc/ZhuAVV22.html).
- Asharov et al. 2018: "DOI 10.1515/popets-2018-0034"; "the client needs to learn the indices (or labels) of the k closest records"; the server has no output; semi-honest; ≈12 s preprocessing, ≈1 s per top-5 query on 500 × 3500; "exact closest records in 98% of the queries"; preprocessing reusable "to answer an unlimited number of queries" — [PoPETs PDF](https://petsymposium.org/popets/2018/popets-2018-0034.pdf).
- Wang et al. 2015 (GENSETS): the two-stage design (stage 1 against hospital cluster centres to find candidate hospitals; stage 2 scans all patients in those hospitals); a relaxed ideal-world definition in which the trusted party samples randomness r for the approximation; semi-honest GC; "less than 200 minutes to search through 1 million breast cancer patients (... 250 hospitals, each having 4000 patients)"; thresholding <0.9 s at 0.01% FP/FN — [author PDF](https://homes.luddy.indiana.edu/yh33/mypub/ped.pdf); authors and pages 492–503 — [dblp](https://dblp.org/rec/conf/ccs/WangHZTWB15).
- Jagadeesh et al. 2017: secure MPC (Yao) for genomic diagnosis; small cohorts, trios, two-hospital collaboration; "up to 99.7%" of the most sensitive information kept private; MAX / SETDIFF / INTERSECTION on 0/1 gene vectors — [Stanford abstract](https://crypto.stanford.edu/~dabo/abstracts/genome.html), [UT Austin project page](https://www.cs.utexas.edu/~dwu4/genomepriv.html).
- Mouchet et al. 2021: "semi-honest model with dishonest majority"; multiparty BFV; public transcript, compact offline phase, non-interactive evaluation; PIR among 8000 parties at 1.31 MB/party and 61.7 s; PSI 8.6× faster / 39.3× less communication; triples 20× more per second / 136× less communication; Lattigo — [IACR ePrint 2020/304](https://eprint.iacr.org/2020/304).

#### Additional SPQ / genomic-similarity works found (2018–2026, beyond the list)
- Cheng, Hou, Wang, "Secure Similar Sequence Query on Outsourced Genomic Data", ASIACCS 2018: hybrid secret sharing + GC + partial HE over outsourced (two-cloud) storage [abstract] — [Boise State repository](https://scholarworks.boisestate.edu/cgi/viewcontent.cgi?article=1162&context=cs_facpubs).
- EPISODE, "Efficient Privacy-PreservIng Similar Sequence Queries on Outsourced Genomic DatabasEs", ASIACCS 2019, doi:10.1145/3321705.3329800; reports >24,000× runtime speedup over the 2018 approach [abstract; authors NEEDS VERIFICATION] — [ACM DL](https://dl.acm.org/doi/10.1145/3321705.3329800).
- "Towards Secure Computation of Similar Patient Query on Genomic Data Under Multiple Keys" (multi-key HE SPQ over distributed EHR DBs) [title only; authors/venue NEEDS VERIFICATION] — [ResearchGate](https://www.researchgate.net/publication/338358837_Towards_Secure_Computation_of_Similar_Patient_Query_on_Genomic_Data_Under_Multiple_Keys).
- Survey: "Computing Blindfolded on Data Homomorphically Encrypted under Multiple Keys: An Extended Survey" (arXiv 2007.09270), useful for multi-key SPQ positioning [abstract] — [arXiv](https://arxiv.org/pdf/2007.09270).

### Inferences
- Single point of trust: in Essex 2019, Salem 2019 and Pratapa & Essex 2024, a single private-key holder (the hospital, or one of two parties) decrypts and learns the per-record bit or score. Asharov 2018, Wang 2015, Jagadeesh 2017 and SecurED are 2PC without an HE key, so the querying client learns the output directly.
- PRISM and Namazi split decryption (t-of-n DKG and multi-key partial decryption), but in both the querier recombines the shares and learns the full plaintext result (counts, variant flags or score). In J1 the committee never opens Z_i, which is a real difference.
- J1 Step 5 (noise-flooded decryption-to-shares) should be credited to Mouchet et al. 2021 / Lattigo as a primitive. It is not a J1 contribution. (The bridge primitive itself is NEEDS VERIFICATION in the full text.)

### Gaps
- Full texts not read this session: Jagadeesh 2017, SecurED 2025 (threat-model details come from the repo SLR), Mouchet 2021 (the Enc2Share/PCKS sections), Namazi (PMC blocked; the OUP HTML summary was used).
- Pratapa & Essex Table 1 (14 works, Wang 2015 to Cheng 2023) could not be retrieved, so its row list is still unknown.

## Q1. Which works let a single key holder learn the bit/score, and which split decryption?

### Takeaway
Single key holder or direct 2PC output: Essex 2019, Salem 2019, Pratapa & Essex 2024, Asharov 2018, Wang 2015, Jagadeesh 2017, SecurED 2025. Split decryption: PRISM (t-of-n), Namazi (multi-key), Mouchet (N-of-N primitive), but in PRISM and Namazi the querier still recombines and sees the plaintext.

### Cited Findings
- Salem: "Hospital: Private key and threshold ... Hospital: Decrypts res" — [PoPETs 2019](https://petsymposium.org/popets/2019/popets-2019-0004.pdf).
- Essex: two parties, semi-honest, "P_A learns i" — [preprint](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf).
- PRISM: the researcher combines ≥t partial decryptions from the committee — [OUP](https://academic.oup.com/bioinformatics/article/41/10/btaf468/8238621).
- Namazi: the querier combines the decryption shares, and other parties' partial decryptions "provide internal access control" — [OUP](https://academic.oup.com/bioinformatics/article/41/3/btae754/7930213).
- Zhu 2022: each hospital uses its own key; the physician gets records via CP-ABE authorisation — [arXiv](https://arxiv.org/pdf/1912.02045).

### Inferences
- J1 can claim to be the first we found where no single party (including the querier) sees a decrypted similarity score. This is positioning against the works examined, not proof of absolute novelty.

### Gaps
- Not checked: whether SQUiD (Blindenbach et al., Genome Biology 2024) or SF-Relate (Hong et al., Genome Research 2024) use a decryption committee that hides scores from the querier [NEEDS VERIFICATION].

## Q2. Which works release record indices vs aggregate existence?

### Takeaway
Most SPQ works release record indices or IDs (Essex, Pratapa & Essex, Asharov top-k, Zhu pseudonyms, Wang per-genome threshold). None found releases only a cohort-level existence bit, which is J1 Mode A. Salem's Boolean is per queried patient.

### Cited Findings
- Asharov: indices of the k closest records — [PoPETs 2018](https://petsymposium.org/popets/2018/popets-2018-0034.pdf).
- Zhu: pseudonyms above ε_c, capped at k_c — [arXiv](https://arxiv.org/pdf/1912.02045).
- Wang: stage 1 reveals which hospitals hold a close cluster centre — [CCS 2015 PDF](https://homes.luddy.indiana.edu/yh33/mypub/ped.pdf).
- PRISM: count (MUL-IN) or variant-match vector (ADD-IN) — [OUP](https://academic.oup.com/bioinformatics/article/41/10/btaf468/8238621).

### Inferences
- Wang's stage 1 is a hospital-level coarse existence signal. That is conceptually close to J1 Mode A "1 bit per hospital", so J1 should cite it. The difference: in Wang the signal is relative to cluster centres, it is not an oblivious OR over all patients, and it is followed by a per-patient scan.
- Beacon-style systems (Shringarpure & Bustamante 2015 and successors) already release a 1-bit existence answer, but for a single allele, not for a multi-locus similarity. J1 Mode A should be framed as a "similarity beacon" and cite the beacon-attack literature.

### Gaps
- Not verified: whether any genomic-beacon work computes multi-locus similarity existence under encryption.

## Q3. Which have any query budget or DP?

### Takeaway
Only Salem et al. 2019 has a formal mechanism: the sparse vector technique (DP) with a cap on positive outcomes and total queries. PRISM uses governance rules only. Zhu has a result-size cap. The others have none, and Asharov explicitly supports unlimited queries.

### Cited Findings
- Salem §9.1: sparse vector technique, noised threshold, bound c on positive outcomes, k total queries, ε ≈ 11.64 example — [PoPETs 2019](https://petsymposium.org/popets/2019/popets-2019-0004.pdf).
- PRISM: no DP or formal budget; committee approval, no single-variant/gene queries — [OUP](https://academic.oup.com/bioinformatics/article/41/10/btaf468/8238621).
- Namazi: repeated-query inference out of scope; no DP — [OUP](https://academic.oup.com/bioinformatics/article/41/3/btae754/7930213).
- Asharov: "unlimited number of queries" — [PoPETs 2018](https://petsymposium.org/popets/2018/popets-2018-0034.pdf).

### Inferences
- J1's "Query Budget B" is **not novel as a concept**: Salem 2019 already bounds queries, and with DP. J1 must cite Salem and position its contribution as an information-theoretic residual-entropy bound for multi-locus rare-variant vectors under LD, and possibly compare it with SVT. Salem also states the core attack rationale (a known score enables SNP inference), so J1 should cite it for that argument.

### Gaps
- Not checked: whether Pratapa & Essex Table 1 works (e.g., Cheng 2023) include rate limiting.

## Q4. Is there any SPQ work with a threshold-key committee AND a 1-bit output?

### Takeaway
None found among the 11 assigned works or the added ones. PRISM has the committee (t-of-n BFV) but outputs counts or variant vectors to the querier and does no similarity. Salem, Essex and Pratapa & Essex have the bit output but use a single key holder.

### Cited Findings
- PRISM committee + count/variant outputs — [OUP](https://academic.oup.com/bioinformatics/article/41/10/btaf468/8238621).
- Salem / Pratapa & Essex bit output with hospital key — [PoPETs 2019](https://petsymposium.org/popets/2019/popets-2019-0004.pdf); repo note on [JISA 2024](https://www.sciencedirect.com/science/article/pii/S2214212624001637).
- The MHE-to-MPC bridge comes from Mouchet et al. 2021 (dishonest-majority semi-honest MHE) — [ePrint 2020/304](https://eprint.iacr.org/2020/304).

### Inferences
- J1's defensible novelty is the combination: committee MHE (no single decryptor, querier included) + decryption-to-shares + MPC sign extraction + a 1-bit SPQ release (Mode A/B) for a set metric (Jaccard) on sparse rare variants + an LD-aware budget bound. Each part has a precursor (Mouchet: bridge; PRISM: threshold BFV in genomics; Salem/Pratapa-Essex: bit release; Salem: query cap/DP; Essex 2019: threshold set-similarity coefficient, Dice, via HE). The combination itself was not found.
- Essex 2019 already evaluates a **threshold set-similarity coefficient (Dice) homomorphically**. Dice and Jaccard are monotone-equivalent (J = D/(2−D)), so the "division-free Jaccard threshold" idea has a close precursor. J1/C1 must cite Essex 2019 and must not claim that a homomorphic threshold on a set-similarity ratio is new. What remains distinct: lattice BFV with SIMD at depth 1 on L = 4096/8192 sparse genomic vectors vs DGK/QR on 728-bigram sets.

### Gaps
- Not checked this session for committee + bit designs: SQUiD, SF-Relate, Gong et al. TDSC 2025, CASPER TCC 2023, Shimizu et al. Bioinformatics 2016, Sotiraki et al. (PBWT set-maximal matches), Ishimaki et al. 2016/2017, iDASH 2015/2016 secure-similarity entries, Cheng 2023 [all NEEDS VERIFICATION].
- Not covered: the generic MPC/PSI literature (threshold PSI, PSI-cardinality-threshold with distributed keys), which could hold a structurally similar "threshold-key + 1-bit" design outside genomics. A targeted search is recommended.
