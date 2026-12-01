# Validasi Novelty v1 (2026-11-10) — Claude

> Tujuan: menguji 5 klaim novelty di `MASTER_RESEARCH_PLAN.md` §1 terhadap pekerjaan lama terdekat.
> Status baca: **[penuh]** = teks penuh dibaca; **[abstrak]** = halaman abstrak/indeks saja; **[PERLU VERIFIKASI]** = metadata belum dikonfirmasi di situs penerbit.
> Pasangan: perluasan SLR oleh Antigravity → `research_management/reports/slr_expansion_v1_2026-11-10.md` (brief `research_management/task_specs/LR1_slr_expansion.md`).
> Belum direview Codex.

## 0. Ringkasan (paling penting)
1. **Klaim 2 (cross-multiplication tanpa pembagian untuk ambang kemiripan himpunan) BUKAN baru.**
   Essex (IEEE TIFS 2019) sudah menyusun ulang ambang **Dice** menjadi `|a∩b| − (t/2)(|a|+|b|) ≥ 0` dan mengevaluasinya
   di bawah enkripsi homomorfik aditif dengan keluaran **hanya 1 bit**. Paten Brainlab US11750364B2 (prioritas 2020)
   memakai bentuk linear Tversky `(q1+q2)·|A∩B| − q1·(…) ≥ 0` di atas BFV/BGV. Karena Jaccard dan Dice saling
   monoton (`J = D/(2−D)`), ambang Jaccard a/b setara ambang Dice `2a/(a+b)`. → Z_i kita adalah **instans** dari teknik yang sudah ada.
2. **Klaim 3 (rilis 1 bit) sudah diakui bukan baru** — dan sekarang lebih kuat: Salem et al. (PoPETs 2019) Setting 2
   dan Essex 2019 sama-sama hanya merilis bit di atas/di bawah ambang.
3. **Klaim 5 (Query Budget B) sebagian sudah ada:** Salem et al. 2019 §9.1 sudah membatasi total kueri `k` dan jumlah
   hasil positif `c` dengan *sparse vector technique* (differential privacy). Pembeda kita yang tersisa: batas
   **teori-informasi dengan LD** (Teorema 1) untuk vektor varian langka, bukan DP-SVT dengan ambang ber-noise.
4. **Klaim 4 (multiparty BFV + decryption-to-shares + bit di MPC) belum menemukan pesaing langsung** untuk pencarian
   pasien serupa. Primitifnya sudah ada (Mouchet et al. PoPETs 2021: multiparty BFV dan konversi ke share;
   CDN01: threshold HE untuk MPC), jadi novelty-nya **kombinasi/aplikasi**, bukan primitif.
5. **Klaim 1 (Jaccard privat atas varian genomik)** juga punya pendahulu: EsPRESSo (Jaccard via PSI-CA, aplikasi tes genetik),
   Woods et al. 2023 (Jaccard SNP dengan MPC, merilis skor), BEDCrypt 2026 (Jaccard interval di BFV, skor didekripsi klien).
   Yang belum ditemukan: **ambang Jaccard 1-bit, multi-RS, khusus varian langka**.

**Dampak terbesar: C1.** Lingkup C1 sekarang = "single-key BFV + Z_i + Guard". Bagian algoritmiknya sudah ada di Essex 2019.
C1 perlu diposisikan ulang (lihat §3). J1 masih punya pembeda yang jelas (klaim 4 + Teorema 1 + benchmark), asalkan
Essex 2019, Salem 2019, dan Mouchet 2021 dikutip dan dibedakan secara eksplisit.

## 1. Pekerjaan lama yang ditemukan / dibaca (belum ada di CLAUDE.md §4)
| # | Rujukan | DOI / URL | Baca | Primitif | Metrik | Output | Klaim terdampak | Ancaman |
|---|---|---|---|---|---|---|---|---|
| A | A. Essex, "Secure Approximate String Matching for Privacy-preserving Record Linkage," *IEEE TIFS* 14(10):2623–2632, 2019 | `10.1109/TIFS.2019.2903651` [DOI dari situs indeks; PERLU VERIFIKASI di IEEE Xplore, dok. 8662592] | [penuh] | AHE (DGK) + embedding fungsi ambang via residu kuadrat; 2 pihak semi-honest | **Threshold Dice** pada bigram | **1 bit** per pasangan | 2, 3 | **Tinggi** |
| B | Brainlab SE (inv. S. A. Thumparthy), "Fuzzy datamatching using homomorphic encryption," **US 11,750,364 B2**, prioritas 2020-03-17, terbit 2023-09-05 | patents.google.com/patent/US11750364B2 | [penuh sebagian, halaman Google Patents] | BFV/BGV/GSW (LWE, packing); Bloom filter | Tversky (Jaccard/Dice disebut sebagai alternatif) dalam bentuk linear bertanda | matriks hasil; tanda dicek **setelah dekripsi** | 2 | **Tinggi** (paten, bukan paper — tetap prior art) |
| C | A. Salem, P. Berrang, M. Humbert, M. Backes, "Privacy-Preserving Similar Patient Queries for Combined Biomedical Data," *PoPETs* 2019(1):47–67 | `10.2478/popets-2019-0004` | [penuh] | Paillier + perbandingan ciphertext (Kerschbaum & Terzidis); 1–2 ronde | Euclidean, Pearson; posisi berbobot | 3 setting; Setting 2 = **hanya bit** untuk kedua pihak | 3, 5 | **Tinggi** untuk 3 & 5 |
| D | C. Blundo, E. De Cristofaro, P. Gasti, "EsPRESSo: Efficient Privacy-Preserving Evaluation of Sample Set Similarity," *J. Computer Security* 22(3):355–381, 2014 (DPM 2012; arXiv 1111.5062) | `10.3233/JCS-130482` | [abstrak] | PSI-CA; varian MinHash | **Jaccard** | nilai Jaccard (bukan bit) | 1 | Sedang |
| E | A. Woods, S. T. Kramer, D. Xu, W. Jiang, "Secure Comparisons of Single Nucleotide Polymorphisms Using Secure Multiparty Computation: Method Development," *JMIR Bioinform. Biotech.* 4:e44700, 2023 | `10.2196/44700` | [abstrak via indeks] | MPC (semi-honest & malicious honest-majority) | **Jaccard** atas panel SNP 400k | skor | 1 | Sedang |
| F | K. A. Provatas, I. Georgakopoulos-Soares, "BEDCrypt: Privacy-preserving interval analytics with homomorphic encryption," arXiv:2602.21994, 2026 (preprint) | arXiv:2602.21994 | [abstrak + metode di PMC] | BFV (N=8192), satu klien | Jaccard interval genomik | skor didekripsi klien | 1 | Rendah–sedang |
| G | C. Mouchet, J. Troncoso-Pastoriza, J.-P. Bossuat, J.-P. Hubaux, "Multiparty Homomorphic Encryption from Ring-Learning-with-Errors," *PoPETs* 2021(4):291–311 | `10.2478/popets-2021-0071` | [abstrak] | Multiparty BFV (Lattigo) | — | — | 4 (primitif) | Rendah (wajib dikutip) |
| H | X. S. Wang et al., "Efficient Genome-Wide, Privacy-Preserving Similar Patient Query based on Private Edit Distance," *ACM CCS* 2015, 492–503 | `10.1145/2810103.2813725` | [abstrak] | GC + private set difference | edit distance | top-k | konteks SPQ | Rendah |
| I | G. Asharov, S. Halevi, Y. Lindell, T. Rabin, "Privacy-Preserving Search of Similar Patients in Genomic Data," *PoPETs* 2018(4) | popets-2018-0034 [DOI PERLU VERIFIKASI] | [abstrak] | 2PC + aproksimasi | edit distance | 5 rekam terdekat | konteks SPQ | Rendah |
| J | K. A. Jagadeesh, D. J. Wu, J. A. Birgmeier, D. Boneh, G. Bejerano, "Deriving genomic diagnoses without revealing patient genomes," *Science* 357(6352):692–695, 2017 | `10.1126/science.aam9710` | [abstrak] | Garbled circuits (MAX, SETDIFF, INTERSECTION) | gen/varian bersama pasien penyakit langka, 2 RS | gen kausal | konteks rare disease | Sedang (motivasi rare disease lintas RS sudah ada) |
| K | S. M. Randall et al., "Privacy preserving record linkage using homomorphic encryption," Population Informatics for Big Data, 2015 (dikutip Essex [19]) | [PERLU VERIFIKASI] | belum | RLWE FHE | Dice | pembagian & ambang **di plaintext** | 2 | Rendah |

Juga relevan (belum dibuka): Oprisanu & De Cristofaro (AnoniMME, privasi Matchmaker Exchange) [PERLU VERIFIKASI];
Cramer–Damgård–Nielsen, EUROCRYPT 2001 (MPC dari threshold HE); Hu et al. *IEEE TIFS* 2024 (threshold PSI berbasis FHE) [PERLU VERIFIKASI].

## 2. Status per klaim
| Klaim (MASTER §1) | Paling dekat | Masih membedakan kita | Verdikt |
|---|---|---|---|
| 1. Ambang Jaccard privat atas vektor varian langka | D, E, F (Jaccard tapi skor); A (ambang, tapi Dice pada nama) | ambang **Jaccard** + bit + vektor varian langka L∈{4096,8192} di SIMD BFV | **Sebagian** — klaim aplikasi, bukan teknik |
| 2. Cross-multiplication tanpa pembagian, depth 1 | **A**, **B** | packing SIMD BFV + rotasi 12+1 (A memakai AHE per elemen); Guard 1 (vektor kosong) & Guard 2 (wrap-around mod t) dibahas eksplisit | **Tidak baru sebagai teknik** |
| 3. Rilis hanya 1 bit | C (Setting 2), A, Pratapa & Essex 2024 | — | **Tidak baru** (sudah diakui) |
| 4. Multiparty BFV + decryption-to-shares + MSB di MPC | G (primitif), PRISM (threshold BFV, filter Mendel) | **belum ditemukan** untuk pencarian pasien serupa multi-RS; kunci tidak dipegang satu RS (berbeda dari A, C, Pratapa & Essex di mana pemegang kunci tahu bitnya/skor) | **Baru sebagai kombinasi** (perlu sapuan Antigravity untuk memastikan) |
| 5. Query Budget B + batas kebocoran | C §9.1 (DP sparse vector, batas k dan c) | batas teori-informasi **LD-aware** (Teorema 1), kalibrasi H(X_i) pada varian langka, evaluasi serangan rekonstruksi LD | **Sebagian** — wajib dibandingkan dengan Salem SVT |

## 3. Usulan reposisi (belum diterapkan ke dokumen kanonik — menunggu persetujuan @avip)
**C1 (ICCE-TW, 2 halaman).** Jangan klaim "formulasi baru". Opsi kalimat kontribusi yang masih aman:
- "Kami mengadaptasi uji ambang kemiripan himpunan tanpa pembagian (Essex 2019) ke Jaccard atas vektor varian langka
  dalam SIMD BFV, dan memberi evaluasi empiris pertama pada 1000G Chr22 JPT/EAS dengan Guard eksplisit untuk vektor
  kosong dan wrap-around mod t." — klaim "pertama" harus dicek dulu oleh sapuan SLR.
- Tambahkan nilai empiris yang belum ada di A/C: (i) perbandingan Jaccard vs Euclidean/Hamming pada vektor ultra-sparse
  (inflasi 0-0) dengan ROC pasangan *planted*; (ii) biaya SIMD (satu ciphertext per pasien) vs AHE per elemen.
- Pertimbangkan memasukkan sebagian klaim 4 ke C1 hanya bila @avip setuju (mengubah aturan "C1 single-key").

**J1.** Klaim utama tetap klaim 4 + Teorema 1 + benchmark vs MP-SPDZ. Wajib: tabel pembanding eksplisit dengan
Essex 2019, Salem 2019, Pratapa & Essex 2024, PRISM, Mouchet 2021 (siapa memegang kunci, siapa tahu skor/bit, budget).

**Dokumen kanonik.** Usulan: tambah A, B, C, D, E, G, J ke CLAUDE.md §4 setelah DOI diverifikasi; ubah MASTER §1
"We do not claim … algebraic cross-multiplication itself" agar menyebut Essex 2019 secara eksplisit.

## 4. Belum selesai
- Verifikasi DOI A dan I di situs penerbit; buka K, AnoniMME, Hu et al. 2024.
- Baca teks penuh D, E, G (khusus G: apakah "encryption-to-shares" ada di paper).
- Gabungkan dengan hasil sapuan Antigravity; lalu kirim keduanya ke Codex untuk review (tidak ada agen yang mereview kerjanya sendiri).

## Sumber yang dibuka
- https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf (teks penuh Essex 2019)
- https://patents.google.com/patent/US11750364B2/en
- https://crysp.petsymposium.org/popets/2019/popets-2019-0004.pdf (teks penuh Salem 2019)
- https://arxiv.org/abs/1111.5062 ; https://journals.sagepub.com/doi/10.3233/JCS-130482
- https://bioinform.jmir.org/2023/1/e44700
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12970353/
- https://petsymposium.org/popets/2021/popets-2021-0071.php
- https://dblp.org/rec/conf/ccs/WangHZTWB15
- https://petsymposium.org/popets/2018/popets-2018-0034.php
- https://crypto.stanford.edu/~dabo/abstracts/genome.html
