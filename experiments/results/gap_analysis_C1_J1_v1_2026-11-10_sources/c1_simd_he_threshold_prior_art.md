# Prior art: homomorphically evaluated set-similarity THRESHOLDS in SIMD lattice HE (BFV/BGV/CKKS), and SIMD-HE vs per-element AHE cost (for C1)

Researcher notes, 2026-11-10 (Claude subagent). Reading depth tags: [full] = full text read; [partial] = full text extracted and searched by keyword, key sections read; [abstract] = abstract/landing page only; [NEEDS VERIFICATION] = metadata not confirmed in this session.
Budget note: ~19 tool calls. Coverage is broad but not exhaustive; see Gaps under each question.

## Q1. Does any paper (2015–2026) already evaluate a Jaccard/Dice/cosine THRESHOLD (output bit or comparison) homomorphically in SIMD BFV/BGV/CKKS?

### Takeaway
I found no paper that does the C1 construction: an exact threshold test J >= a/b turned into a division-free integer offset, computed at depth 1 in SIMD BFV/BGV and then compared. The closest items are (a) the Brainlab patent (a Tversky linear form over BFV/BGV, already known); (b) Yao et al. 2024 (CKKS, Jaccard-variant entity resolution on healthcare records, with a non-interactive CKKS comparison operator, but it returns encrypted SCORES that the parties decrypt jointly); (c) Hu et al. IEEE TIFS 2024 (an FHE intersection-cardinality threshold, |A∩B| >= T, built on TFHE programmable bootstrapping, not BFV SIMD); and (d) Boddeti BTAS 2018 (batched BFV/CKKS cosine matching of face templates, score decrypted). C1 does not need to shift. It must not claim "first encrypted Jaccard" or "first encrypted similarity threshold"; the defensible claim is narrower (see Inferences).

### Cited Findings
- **Brainlab patent US 11,750,364 B2, "Fuzzy datamatching using homomorphic encryption"** [abstract/claims snippet]. It describes a threshold similarity test based on the Tversky index (which generalises Jaccard): "a non-negative TI-measure indicates a match with similarity greater than or equal to q %, wherein a negative measure indicates a non-match". It names BFV, BGV and GSW as suitable schemes with ciphertext packing. This is the same sign-of-a-linear-offset idea as Z_i. As a patent it gives no concrete BFV parameters and no evaluation in the snippet — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11750364)
- **BEDCrypt (arXiv:2602.21994)** [abstract/snippet]. Uses BFV at N=8192 with a coefficient modulus of about 218 bits (SEAL BFVDefault). It includes a Jaccard query over genomic intervals, and total time ranges from 26.5 s (Depth) to 44.9 s (Jaccard). The snippet does not show an encrypted threshold; the caller's prior note says the score is decrypted — [arXiv PDF](https://arxiv.org/pdf/2602.21994)
- **Yao, Cecil, Angyan, Bahroos, Ravi, "Feasibility of Privacy-Preserving Entity Resolution on Confidential Healthcare Datasets Using Homomorphic Encryption", arXiv:2405.18430 (2024)** [partial]:
  - It uses CKKS in OpenFHE on top of the AMPPERE abstract machine. Records are tokenised and encrypted, and the pipeline "produces record pairs with scores in encrypted form. Finally, the data owners decrypt the results collectively." So the output is a score, decrypted by the data owners, not a bit.
  - It uses SIMD packing (many values per ciphertext, Sec. 4.3). The equality operator EEq is approximated in CKKS through an inverse (a−b)·(a−b+ξ)^−1. A "non-interactive comparison" (Comp, citing Cheon et al.'s numerical comparison method) needed multiplicative depth 12 plus bootstrapping. This non-interactive pipeline used about 16–17x more memory than the interactive one, in which the inverse is computed by a key holder on a masked value r·x.
  - Thresholds t on the match score are swept in the evaluation, apparently on decrypted scores.
  - Reported speedups: 24x over AMPPERE and 447x over the naive HE baseline.
  — [arXiv:2405.18430](https://arxiv.org/abs/2405.18430)
- **AMPPERE (Yao et al., CIKM 2021, arXiv:2108.09879)** [abstract/snippet]. An abstract machine for privacy-preserving entity resolution using "variants of Jaccard similarity", implemented on both Sharemind (MPC) and PALISADE (lattice HE), with MinHash-LSH blocking. This is a direct precedent for computing Jaccard-type matching inside lattice HE — [arXiv:2108.09879](https://arxiv.org/abs/2108.09879)
- **Hu, Zhao, Tan, Aung, Wang, "Enabling Threshold Functionality for Private Set Intersection Protocols in Cloud Computing", IEEE TIFS 19:6184–6196, 2024, DOI 10.1109/TIFS.2024.3402355** [partial, author version from A*STAR OAR]. The client's small set is encoded in an FHE-encrypted Bloom filter and the server tests membership homomorphically. Counting the hits gives Enc(|C∩S|), which is PSI-CA. A "SecretTokenGen" step produces a shared token only if the cardinality satisfies the threshold condition (below, above, or in-between), using programmable bootstrapping. The scheme used "is TFHE" (index terms list TFHE), and the authors note TFHE's limited precision for programmable bootstrapping (about 2^6–2^8). Motivating application: fingerprint matching ("returns positive if the number of matched features exceeds a predetermined threshold"). The threshold is on |A∩B|, not a ratio — [A*STAR OAR PDF](https://oar.a-star.edu.sg/storage/0/0r7y720jgv/tifs3402355.pdf); [record](https://oar.a-star.edu.sg/communities-collections/articles/20206)
- **Transieve (TU Delft thesis, 2026)** [snippet only]. Evaluates threshold PSI over encrypted Bloom filters on TFHE-Boolean, TFHE-shortint and BFV backends. The snippet says "BFV handles threshold evaluation more efficiently using SIMD packing" but faces scalability limits. Not peer-reviewed; scheme details unverified — [TU Delft repository](https://repository.tudelft.nl/record/uuid:22162d05-3808-4e57-a1b1-8fa185e1bcdb)
- **Boddeti, "Secure Face Matching Using Fully Homomorphic Encryption", BTAS 2018, arXiv:1805.00577** [abstract + GitHub README]. Batched FHE matching of a database of encrypted face templates: 16 KB template and 0.01 s per match pair for 512-dimensional SphereFace features. The unbatched prior approach is cited at 48.7 MB per template and 12.8 s per pair. The implementation uses SEAL BFV/CKKS on unit-normalised features, where the inner product equals cosine similarity. The encrypted score is decrypted, typically on the client; no homomorphic threshold — [arXiv](https://arxiv.org/abs/1805.00577); [GitHub](https://github.com/human-analysis/secure-face-matching)
- **Essex et al., "Secure Approximate String Matching for Privacy-Preserving Record Linkage", IEEE TIFS 2019** (already known; author PDF located) [abstract]. A threshold Dice test over Bloom-filter encodings with additive HE. Its related-work text states "a fully homomorphic solution for computing the Dice coefficient based on the ring learning with error problem has been proposed". That RLWE Dice paper is a lead I could not identify (see Gaps) — [whisperlab PDF](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf)
- **HElix (Shokri, Gouert, Tsoutsos), ePrint 2024/1088; listed as published at IEEE ICCD 2025** [abstract]. Despite the "Genome Similarity Detection" title, it is a private membership/existence check of a client DNA sequence against an FHE Bloom filter, built on TFHE circuit bootstrapping and CMUX. No Jaccard and no BFV — [ePrint 2024/1088](https://eprint.iacr.org/2024/1088)
- **MatcHEd (Shokri, Gouert, Tsoutsos), ePrint 2024/1091 (preprint)** [abstract]. Encrypted set similarity combining MinHash with Boolean CGGI (TFHE-family) FHE, plus an "FHE-friendly digest" in place of the Carter–Wegman modular hash. Applied to plagiarism detection on encrypted documents. Output type (score vs bit) and key holder are not stated on the abstract page — [ePrint 2024/1091](https://eprint.iacr.org/2024/1091)
- **EsPRESSo (Blundo, De Cristofaro, Gasti)** (already known). Jaccard index computed securely via PSI-CA, with MinHash approximation; not lattice SIMD — [Springer](https://link.springer.com/chapter/10.1007/978-3-642-35890-6_7)
- **Randall, Brown et al., "Privacy preserving record linkage using homomorphic encryption"** (already known). Adds a homomorphic step to Bloom-filter Dice PPRL to resist frequency attacks — [Semantic Scholar](https://www.semanticscholar.org/paper/Privacy-preserving-record-linkage-using-homomorphic-Randall-Brown/a108aeaaefee7dd99748514179839f73989cce74)

### Inferences
- **Prior art for the sign of a linear Tversky/Jaccard offset as the match test:** the Brainlab patent already describes this over BFV/BGV. C1 cannot claim the algebraic offset itself. CLAUDE.md already says "we do not claim to invent ... algebraic cross-multiplication itself", which is consistent.
- **Where each piece sits:**
  - Encrypted Jaccard-type scores in lattice HE exist: AMPPERE/PALISADE, Yao 2024 CKKS, BEDCrypt BFV.
  - Encrypted threshold decisions on similarity or cardinality exist in other schemes: Essex 2019 (AHE + quadratic residuosity), Pratapa & Essex 2024 (Okamoto–Uchiyama), Hu 2024 (TFHE), MatcHEd/HElix (TFHE).
  - Yao 2024 shows that a non-interactive comparison in CKKS costs depth 12 plus bootstrapping and much more memory. This is published evidence for C1's design choice: keep the FHE part at depth 1 and push the sign test out of FHE (to MPC in J1).
- **What I did not find:** a paper that combines (i) exact BFV/BGV, (ii) rare-variant genomic carrier vectors, (iii) Jaccard thresholding via the division-free offset at depth 1, and (iv) explicit handling of signed-offset wrap-around and the empty-set guard.
- **Recommended C1 claim wording:** "to our knowledge, the first evaluation of exact division-free Jaccard thresholding over encrypted rare-variant carrier vectors in SIMD BFV, with correctness guards", citing the patent, Yao 2024, BEDCrypt, Essex 2019 and Hu 2024 as adjacent work.

### Gaps
- Could not identify the "fully homomorphic RLWE Dice coefficient" PPRL paper cited in Essex 2019 related work. Its reference list should be checked; it may be the closest true precedent (RLWE Dice for PPRL).
- Not checked: the iDASH competition tracks on similarity (e.g., iDASH 2016 Track on edit distance / 2015 similarity), and Bloom-filter PPRL over BFV by Vatsalan/Christen or Schnell group. Search returned nothing specific.
- AMPPERE/PALISADE: not verified whether any threshold is applied homomorphically or only after decryption.
- Transieve thesis: scheme details and any BFV threshold-circuit specifics unverified.
- Brainlab patent full claims (parameters, whether the sign test is homomorphic or after decryption) not read in full.

## Q2. Packing many records per ciphertext for inner-product similarity in genomics; published BFV/BGV genomic benchmarks

### Takeaway
SIMD batching of genomic sites is standard since iDASH 2015 (Kim & Lauter: BGV/HElib with 630 slots, YASHE with 4096 slots, decrypted per-site results). Batching many database records or templates per ciphertext is established for face matching (Boddeti 2018). Neither does rotation-based slot summation with an encrypted threshold. C1's single-ciphertext-per-patient layout with rotate-and-sum is standard engineering and not novel by itself. Packing many patients per ciphertext (column layout: slot j = patient j, one ciphertext per locus or a diagonal layout) is a legitimate efficiency alternative that C1 should at least discuss.

### Cited Findings
- **Kim & Lauter, "Private Genome Analysis through Homomorphic Encryption", BMC Med. Inform. Decis. Mak. 15(Suppl 5):S3, 2015, DOI 10.1186/1472-6947-15-S5-S3 (ePrint 2015/965)** [partial, via PMC]:
  - Schemes: BGV in HElib (t=2, log q ≈ 132, n=8190, 630 slots, depth 7 for Hamming) and YASHE (n=8192, log q=384, 4096 slots).
  - Hamming distance (5K / 10K sites): BGV ciphertext 264 kB, eval 15.39 s / 29.39 s; YASHE ciphertext 384 kB, eval 68.31 s / 134.87 s.
  - Approximate edit distance: BGV eval 40.86 s / 76.08 s.
  - Per-site results are decrypted by the data owner and then aggregated; no rotations and no threshold.
  - Also reports YASHE analysing 400 people in about 2 s for a minor-allele-frequency / chi-square task.
  — [PMC4699052](https://pmc.ncbi.nlm.nih.gov/articles/PMC4699052); [Microsoft Research](https://www.microsoft.com/en-us/research/publication/private-genome-analysis-through-homomorphic-encryption/); [ePrint 2015/965](https://eprint.iacr.org/2015/965)
- **Boddeti 2018:** batching across feature dimensions and templates reduced cost from 48.7 MB / 12.8 s per pair (unbatched) to 16 KB / 0.01 s per pair — [arXiv:1805.00577](https://arxiv.org/abs/1805.00577)
- **Yao et al. 2024:** SIMD batching of record pairs in CKKS, combined with parallelisation, was the main source of the 24x speedup over AMPPERE — [arXiv:2405.18430](https://arxiv.org/abs/2405.18430)
- **Microsoft patents US 10,296,709 / US 2017/0357749 "Privacy-preserving genomic prediction":** batched encoding so that a prediction is a dot product between genomic data and model weights (linear model, not patient-patient similarity) [snippet] — [Justia](https://patents.justia.com/patent/10296709)
- **Internal measurement (this repo; SYNTHETIC data, TenSEAL 0.3.18 BFV, n=8192, t=1032193, single cloud-sandbox core):**
  - Ciphertext per 4096-slot vector: 422.4 KB.
  - `dot` ct×ct per pair: ≈ 48.6 ms (L=4096); 97.3 ms (L=8192, run as 2 × 4096 ciphertexts).
  - Affine Z per threshold: about 0.6 ms. Decrypt: about 4 ms.
  - 0 mismatches over 1,485 score evaluations.
  - TenSEAL could not sum 8192 slots in one ciphertext ("step count too large"), so the "12 column rotations + 1 row swap" design is still untested and needs SEAL/OpenFHE directly.
  — `experiments/results/jaccard_bfv_singlekey_results_2026-10-26.md`, `jaccard_bfv_singlekey_L8192.json` (local files; not a published source)

### Inferences
- **One patient per ciphertext (C1 now):** each pair costs 1 ct×ct multiply, 12–13 rotations and about 422 KB per patient. With N=504 that is about 25–50 s of single-core time per query.
- **Patient-major packing (alternative):** put 8192 patients in the slots, store one ciphertext per locus, and encrypt the query in the clear or as a scalar per locus. Then ⟨q, x_i⟩ for all patients needs |q| ciphertext additions (q binary and plaintext) or L plaintext×ciphertext multiplies, with no rotations. All Z_i come out packed in one ciphertext.
  - Because rare-variant query vectors are sparse (|q| ≈ 5–60), this "sum the |q| locus-ciphertexts selected by q" is likely orders of magnitude cheaper per patient when the query is held in the clear by the server. That does not fit the threat model, where q is secret.
  - With an encrypted q, it needs L ct×pt or ct×ct multiplies.
  - This trade-off should be stated in C1 as a design discussion. It is my analysis; I found no published genomic paper doing exactly this layout.
- **Paper-scope correction:** "12 column rotations + 1 row swap in a single n=8192 ciphertext" should not be presented in C1 as measured until it runs in SEAL/OpenFHE.

### Gaps
- Not retrieved: SQUiD (Genome Biology 2024) packing details; Cheon et al. edit-distance BGV; iDASH 2015–2017 similarity-track papers' packing layouts.
- No published genomic paper found that packs many patients per ciphertext for rare-variant Jaccard or inner-product search.

## Q3. Explicit treatment of the empty-vector edge case or plaintext-modulus wrap-around for signed comparison offsets in BFV

### Takeaway
I found no paper that explicitly discusses the J(0,0) empty-set false match or plaintext-modulus wrap-around for a signed similarity offset. The general BFV/BGV comparison literature handles sign by working over Z_t with a bounded input domain (e.g., Iliashenko & Zucca), which is implicitly the same as Guard 2. This is a small but real contribution point for a 2-page paper, not a headline novelty.

### Cited Findings
- **"Faster homomorphic comparison operations for BGV and BFV"** (Iliashenko & Zucca, PoPETs 2021). Title seen in search; content not read in this session [NEEDS VERIFICATION of DOI and content]. Known in the field for comparison of values from a bounded domain inside Z_t via interpolation polynomials. Relevant as the "pure-FHE sign" alternative (high depth) that C1/J1 avoid — [ResearchGate](https://www.researchgate.net/publication/351159408_Faster_homomorphic_comparison_operations_for_BGV_and_BFV)
- **Yao et al. 2024:** CKKS comparison needs a small offset ξ "to prevent dividing by zero" in its equality approximation. This is a different division-by-zero issue (in the approximation of equality, not an empty set in Jaccard) — [arXiv:2405.18430](https://arxiv.org/abs/2405.18430)
- **CKKS comparison precision:** a source on BGV/BFV vs CKKS comparison notes that, because CKKS noise cannot be reduced, "only a few consecutive comparisons are possible to perform correctly". This supports exact BFV/BGV for threshold tests [snippet] — [ResearchGate (same PoPETs 2021 item)](https://www.researchgate.net/publication/351159408_Faster_homomorphic_comparison_operations_for_BGV_and_BFV)

### Inferences
- **Guard 1 (|q| ≥ 1) and Guard 2 (|Z_i| < t/2)** can be presented as correctness conditions for a sign test over Z_t. To my knowledge from this search, nobody has spelled them out for similarity offsets. Phrase this as "we make explicit", not "first".

### Gaps
- Not confirmed whether the Brainlab patent or BEDCrypt discuss wrap-around or empty intervals; full texts not read.

## Q4. Threshold PSI (Ghosh & Simkin 2019; Hu et al. TIFS 2024; Branco et al.) as prior art for "|A∩B| >= threshold"

### Takeaway
Threshold PSI and PSI-cardinality testing are direct prior art for count-threshold tests. With unequal-size sets, Jaccard ≥ a/b is not a pure count threshold, but it is a linear test on (|A∩B|, |A|, |B|). Cite it as an adjacent line: tPSI tests |A∩B| ≥ T with communication-optimal protocols (FHE- or AHE-based), whereas C1 tests a normalised ratio with a depth-1 offset in an outsourced (cloud-holds-ciphertexts) setting.

### Cited Findings
- **Hu et al., IEEE TIFS 2024, DOI 10.1109/TIFS.2024.3402355:** FHE PSI-CA via an encrypted Bloom filter plus homomorphic membership tests. The threshold token is generated via TFHE programmable bootstrapping, with "below / above / in-between" threshold variants. Communication Ω(min(N, n)) for PSI-CA — [A*STAR OAR PDF](https://oar.a-star.edu.sg/storage/0/0r7y720jgv/tifs3402355.pdf)
- **Ghosh & Simkin (CRYPTO 2019)** [NEEDS VERIFICATION of DOI; summarised in a search snippet]. They proved an Ω(T) communication lower bound for two-party threshold PSI, gave a matching O(T) FHE protocol, and an AHE protocol with Õ(T²) communication. Testing whether the intersection is large enough, rather than computing its size, avoids the Ω(m) lower bound — [search snippet source: PKC 2021 archive](https://www.iacr.org/archive/pkc2021/127110154/127110154.pdf)
- **Branco, Döttling, Pu, "Multiparty Cardinality Testing for Threshold Private Set Intersection", PKC 2021** [NEEDS VERIFICATION: title/authors from memory; IACR PKC 2021 archive PDFs and Springer chapter 10.1007/978-3-030-75248-4_13 appeared in search but were not opened] — [Springer](https://rd.springer.com/chapter/10.1007/978-3-030-75248-4_13); [IACR archive](https://www.iacr.org/archive/pkc2021/127110215/127110215.pdf)

### Inferences
- **Relation to C1:** with weight bounds, Jaccard ≥ a/b is equivalent to (a+b)|A∩B| ≥ a(|A|+|B|), i.e., a tPSI-style threshold with a data-dependent T = a(|A|+|B|)/(a+b). C1 should cite Hu 2024 and Ghosh–Simkin as "cardinality-threshold" prior art and note that its T depends on the encrypted |x_i|.

### Gaps
- Ghosh & Simkin and Branco et al. DOIs not confirmed on the publisher page in this session.

## Q5. Cost numbers: BFV n=8192 vs per-element AHE (Paillier/DGK/OU)

### Takeaway
Published and measured numbers for BFV n=8192:
- Ciphertext ≈ 264–422 KB, holding 630–8192 values per ciphertext (Kim & Lauter 2015; TenSEAL measured 422 KB).
- 128-bit-security modulus Q ≈ 218 bits.
- ct×ct inner product ≈ 50 ms per 4096 slots on one core in TenSEAL (internal).

I did not find a citable Paillier/DGK benchmark in this session. A per-element AHE ciphertext at 2048-bit modulus is 4096 bits (512 B), so an L=8192 dense vector is ≈ 4 MB, about 10x the BFV ciphertext. This holds only when both vectors are encrypted.

### Cited Findings
- **BFV/BGV parameter sizes:** N=8192 with Q=218 bits at 128-bit security; N=16384 with Q=438 (OpenFHE forum citing the HE standard). SEAL BFVDefault at N=8192 ≈ 218-bit Q, also used in BEDCrypt — [OpenFHE forum](https://openfhe.discourse.group/t/parameter-settings-in-bfv-bgv-and-ckks/1283); [HE Standard](https://homomorphicencryption.org/wp-content/uploads/2018/08/HomomorphicEncryptionStandard2018-08-30.pdf); [BEDCrypt](https://arxiv.org/pdf/2602.21994)
- **OpenFHE timings:**
  - CKKS N=8192 EvalMultNoRelin ≈ 1.1 ms (forum report). OpenFHE BFV multiply without relinearisation ≈ 19.6 ms at N=32768.
  - Caution: these are forum anecdotes, library and RNS-dependent, and EvalMult includes key switching.
  - Cross-platform study arXiv:2503.11216: OpenFHE ran 20 BGV multiplications in ≈ 7 s on Linux, vs > 530 s for SEAL at depth 20 on Windows.
  — [OpenFHE forum BFV OpenFHE vs SEAL](https://openfhe.discourse.group/t/comparing-bfv-benchmarks-in-openfhe-with-hexl-and-seal-with-hexl/322); [arXiv:2503.11216](https://arxiv.org/pdf/2503.11216)
- **Kim & Lauter 2015 (BGV, n=8190):** ciphertext 264 kB; Hamming over 5K sites eval 15.39 s (2015 hardware, depth-7 binary circuit) — [PMC4699052](https://pmc.ncbi.nlm.nih.gov/articles/PMC4699052)
- **Genomic BFV vs CKKS (RNA-seq differential expression, Research Square preprint):** BFV had 3.5–7.5x lower total latency than CKKS, while CKKS ciphertexts were ≈ 2.66x smaller per sample at N=16384 [snippet; preprint] — [Research Square rs-9566103](https://www.researchsquare.com/article/rs-9566103/v1)
- **Internal TenSEAL BFV (SYNTHETIC):** 422.4 KB per 4096-slot ciphertext; dot ≈ 48.6 ms per pair; encrypt ≈ 9–11 ms per vector — local file `experiments/results/jaccard_bfv_singlekey_L8192.json`

### Inferences
- **Size comparison (arithmetic, not a measured source):**
  - Paillier n=2048: ciphertext ∈ Z_{n²}, 4096 bits = 512 B per element. L=4096 elements is 2 MB and L=8192 is 4 MB per encrypted vector, against 422 KB / 845 KB for BFV. That is ≈ 5x smaller for BFV.
  - Okamoto–Uchiyama with a 3072-bit modulus: 384 B per element.
- **Where AHE wins:** if only the query is encrypted and the database is plaintext at the hospital (as in Pratapa & Essex 2024), AHE needs just |x_i| homomorphic additions per patient (sparse rare variants: |x_i| ≈ 5–60). That is likely cheaper than one BFV ct×ct multiply plus rotations.
- **Where BFV SIMD wins:** in the outsourced setting where both q and x_i are ciphertexts on an untrusted cloud (C1/J1), AHE cannot multiply two ciphertexts at all without interaction. Depth-1 BFV is then structurally required.
- **C1 framing:** the cost argument should rest on the outsourced both-encrypted setting, not on raw per-operation speed.

### Gaps
- No published Paillier/DGK per-operation timings (encrypt, homomorphic add, scalar mult at 2048/3072 bits) were retrieved. A local benchmark (python-phe or gmpy2; neither is installed on this machine) or a citable benchmark paper is needed before quoting numbers.
- No reliable published SEAL/OpenFHE BFV N=8192 rotation (EvalRotate) latency found. Measuring it locally with OpenFHE is recommended (it also closes the untested 8192-slot rotation path).
