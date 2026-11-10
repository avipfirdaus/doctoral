# Script Presentasi v2: Scope Riset PhD (deck yang sudah kamu update)

**Judul:** Encrypted Similar-Patient Search for Rare Disease
**File sumber:** `presentations/proposal/Proposal_Scope_10slides_v3_2026-10-28.pptx` (versi terbaru, 12 slide)
**Cara pakai:** tiap slide punya dua bagian.
- **Intinya (ID):** supaya kamu paham dan hafal alurnya.
- **Say (EN):** kalimat sederhana yang bisa dibaca atau diucapkan langsung.

## Struktur deck sekarang

Deck berisi **12 slide, 4 di antaranya hidden**. Saat presentasi, yang tampil hanya **8 slide**:

| Tampil | Hidden (cadangan, buka kalau ditanya) |
|---|---|
| 1 Judul, 2 Problem, 3 Tabel, 4 Gap, 6 Data, 7 Dataset 3-tier, 8 End-to-end, 11 Scope 3 tahun | 5 Jaccard tanpa pembagian, 9 Apa yang dienkripsi (VCF), 10 Protokol detail, 12 Rencana Tahun 1 + pertanyaan |

Alur yang tampil: **masalah → apa yang sudah ada → gap → data → cara kerja end-to-end → scope 3 tahun.**
Durasi slide yang tampil: sekitar 12–15 menit. Slide hidden hanya dipakai kalau Sensei bertanya, atau kalau kamu mau menampilkannya (di PowerPoint: klik kanan slide → Hide Slide untuk mematikan status hidden).

**Dua hal yang berubah dari script sebelumnya:** slide "Dari genom ke skor terenkripsi" (contoh hitungan) sudah tidak ada, dan sekarang ada tiga gambar (dataset, end-to-end, VCF → ciphertext). Rumus Jaccard dan contoh angka pindah ke slide 5 yang hidden.

---

## Slide 1. Judul (±30 detik)

**Intinya (ID):** Buka dengan satu kalimat tentang apa yang dibangun, lalu beri peta alur.

**Say (EN):**
"Good morning, Sensei. Today I will explain the scope of my PhD. The topic is how to search for similar rare-disease patients across hospitals, while the genomes stay encrypted. I will go in this order: the problem, what already exists, what is missing, the data, how the whole system works, and what I will do in Year 1, 2 and 3."

---

## Slide 2. Problem (±1,5 menit)

**Intinya (ID):** Tiga alasan masalah ini penting, lalu tujuan akhir.
1. Pasien penyakit langka tersebar. Satu rumah sakit hanya punya 0–2 kasus.
2. Genom tidak boleh dibagi. Genom yang bocor tidak bisa diganti seperti password, dan ikut membuka data keluarga.
3. Jawaban "ya/tidak" pun bocor kalau bisa ditanya berulang. Karena itu keluaran dibatasi 1 bit.

**Say (EN):**
"Rare diseases have very few patients. One hospital often has zero, one or two cases. That is not enough to confirm a diagnosis. So a doctor wants to ask other hospitals: do you have a patient with a similar mutation profile?

But genomes cannot be shared. A leaked genome can never be changed, like a password, and it also exposes family members.

Even a simple yes-or-no answer can leak, if an attacker can ask many times. Beacon attacks re-identified a person in about 250 queries in a group of 65. By using correlations between nearby variants, only 5 queries were needed.

So my goal is simple. The doctor asks one question and receives exactly one bit: similar, or not similar. Genomes, similarity scores and mutation counts never leave the encrypted domain."

---

## Slide 3. Tabel perbandingan (±2 menit)

**Intinya (ID):** Tabel ini adalah peta penelitian yang sudah ada. Fokus ke **dua kolom YES/NO di kanan** ("Multi-hospital, no dealer" dan "1-bit release"). Hanya baris **Proposed** yang YES di keduanya. Baca dalam tiga kelompok:
- **Kunci multi-rumah sakit, tugas lain:** PRISM, FAMHE, Geva.
- **Pencarian kemiripan, tapi bukan 1 bit atau bukan multi-RS tanpa dealer:** Gong, Zhu, Namazi.
- **Primitif atau pendekatan lain:** Al Aziz dan SecurED (jarak satu pasangan), SEDASGX (statistik, bukan pencarian).

**Say (EN):**
"This table compares the closest existing works. Please look at the last two columns. 'Multi-hospital, no dealer' means the hospitals hold the key together, with no trusted key holder. '1-bit release' means only one decision leaves the encrypted domain.

PRISM, FAMHE and Geva give us a good multi-hospital key setup, but they solve different tasks: Mendelian filtering, and cohort statistics.

Gong and Zhu do patient similarity search. But Gong uses a single key owner, and Zhu needs a trusted sequencing institution and returns records, not one bit. Namazi uses keys per hospital, but it releases the score itself.

Al Aziz and SecurED compute distances for one pair at a time, and release the distance. SEDASGX is about statistics, not search.

Only our design has both properties."

**Catatan untuk kamu:** baris Zhu, Al Aziz, SecurED, dan SEDASGX sudah dicek ke sumber primer. Baris Namazi, Gong, FAMHE, dan Geva belum dicek ulang di putaran verifikasi terakhir. Dua "YES" pada baris Proposed adalah **target desain**, belum hasil eksperimen.

---

## Slide 4. Gap dan posisi novelty (±1,5 menit)

**Intinya (ID):** Dari tabel keluar 6 gap. G1–G3 dikerjakan Tahun 1, G4–G5 Tahun 2, G6 Tahun 3. Novelty-mu adalah **penggabungan (co-design)**, bukan primitif kriptografi baru. Sebut itu jujur di depan supaya klaimmu tidak dikritik berlebihan.

**Say (EN):**
"From this comparison I see six gaps.

G1: integer encryption cannot divide, so Jaccard similarity is hard. G2: releasing scores or rankings lets an attacker reconstruct genomes. G3: nobody has fairly compared homomorphic encryption with pure MPC on genomic data. These three are Year 1.

G4 and G5 are Year 2. Search is usually a linear scan, or it leaks access patterns. And keys and ciphertexts must scale across many hospitals over a wide-area network.

G6 is Year 3: a malicious client can send badly formed queries.

Our novelty is the co-design of three parts: an exact division-free Jaccard test in integer encryption, a release of exactly one bit, and a measured cost against pure MPC with a leakage bound. We do not claim a new lattice primitive."

---

## Slide 5. Ide inti: Jaccard tanpa pembagian (HIDDEN, ±2 menit kalau dibuka)

**Intinya (ID):** Enkripsi bilangan bulat tidak bisa membagi. Solusinya **kali silang**. Analogi: untuk memeriksa apakah 2/4 ≥ 1/2, tidak perlu desimal, cukup bandingkan 2×2 dengan 1×4. Rumus:

> Jaccard ≥ a/b ⇔ **Z = (a+b)·⟨q,x⟩ − a·(|q|+|x|) ≥ 0**

Hanya tambah dan kali, jadi cukup satu perkalian ciphertext (depth 1). Alasan **bukan Hamming**: vektor varian langka ~99% nol, jadi Hamming menghitung semua kecocokan 0–0 dan dua pasien tidak mirip pun tampak >99% mirip. Dua pengaman: kedua vektor minimal punya 1 varian (kalau tidak, 0/0 salah dibaca "mirip"), dan plaintext modulus cukup besar (t = 1.032.193) agar Z tidak "berputar".

**Contoh angka (kalau diminta):** ambang 1/2. Query punya 3 mutasi, pasien punya 3, irisan 2. Z = 3·2 − 1·(3+3) = **0** → "0 atau lebih" → mirip. Cek: Jaccard = 2/4 = 0,5, tepat di ambang.

**Say (EN):**
"Here is the core idea. Jaccard similarity is the number of shared mutations, divided by the number of mutations in either patient. We want to know if it is at least a over b.

Exact integer encryption cannot divide. But we can cross-multiply. The test becomes: Z equals a-plus-b times the shared count, minus a times the sum of both counts. If Z is zero or more, the patients are similar. This needs only addition and multiplication, so one multiplication depth.

Why not Hamming distance? Rare-variant vectors are about 99 percent zeros. Hamming counts every zero-zero match, so two unrelated patients look more than 99 percent similar. Jaccard counts only shared mutations.

We also add two safety guards. Both vectors must have at least one variant, otherwise zero over zero would wrongly say 'similar'. And the plaintext modulus is large enough that Z never wraps around."

---

## Slide 6. Data (±1,5 menit)

**Intinya (ID):** Alur data: 1000 Genomes JPT (104 orang, Chr 22) → saring varian langka → vektor 0/1 → 3 rumah sakit simulasi. Karena orangnya sehat, **tanam sinyal 20 varian patogenik** pada pasien kasus. Poin teknis yang sebaiknya kamu sebut sendiri: dengan hanya 104 orang, "frekuensi < 1% di dalam sampel" berarti paling banyak 2 salinan alel, jadi "langka" didefinisikan lewat frekuensi populasi acuan (1000G EAS, jMorp 54KJPN), dan aturan finalnya ditetapkan setelah mengukur VCF asli. Data klinis asli (IRUD) hanya setelah izin etik.

**Say (EN):**
"For data, I start with public data: the 1000 Genomes Project, 104 Japanese individuals from Tokyo, chromosome 22. I keep rare biallelic variants with frequency below one percent, turn each person into a 0-or-1 vector of length 4096 or 8192, and split the people into three simulated hospitals, with some held-out queries.

One technical point. With only 104 people, a frequency below 1 percent inside the sample means at most two allele copies. So I define 'rare' using a reference population frequency, for example East Asian data from 1000 Genomes, and jMorp. The final rule will be fixed after I measure the real data.

These are healthy people, so I plant a signature of 20 pathogenic variants into case patients, at 70 to 100 percent penetrance, guided by ClinVar and MGeND. This tests cryptographic cost, exactness and retrieval power. It is not clinical discovery.

In Year 2 I scale up with simulation to 10,000 to 100,000 patients. Real data from IRUD will come only after ethics approval."

---

## Slide 7. Dataset: satu sumber, tiga tier (±1,5 menit)

**Intinya (ID):** Slide 6 menjelaskan alur data, slide ini menjelaskan **tingkatan dataset dan kapan dipakai**. Satu sumber publik (1000 Genomes Chr 22 + ClinVar), tiga tier:
- **Tier 1 (104 sampai 504 orang):** JPT lalu EAS, satu rumpun. Dipakai **Tahun 1 paling awal** untuk prototipe: apakah skor terenkripsi eksak, dan secepat apa.
- **Tier 2 (2.504 orang, 3 rumah sakit):** skala nyata multi-RS. Dipakai **Tahun 1 berikutnya** untuk protokol 3 rumah sakit dan perbandingan dengan MPC murni (LAN dan WAN).
- **Tier 3 (20 varian penyakit):** disuntikkan ke pasien kasus untuk mengukur akurasi (sejak Tahun 1), lalu diperbesar ke 10.000+ pasien di Tahun 2–3.
Bar bawah: tiap pasien jadi satu vektor 0/1 varian langka, panjang 4.096 atau 8.192, kebanyakan nol.

**Say (EN):**
"This slide shows how the data is organized. There is one public source: the 1000 Genomes Project, chromosome 22, plus disease variants from ClinVar. Everything is public, so no protected hospital data is needed.

Tier 1 is small and uniform: 104 Japanese people, then 504 East Asian people. We use it first, in Year 1, for the prototype: is the encrypted score exact, and how fast is it?

Tier 2 is the full cohort of 2,504 people, split across three hospitals. We use it next in Year 1, to test the three-hospital protocol and compare it with pure MPC.

Tier 3 adds the disease. We plant 20 disease variants into a few case patients, so we can measure accuracy. Later, in Years 2 and 3, we grow the cohort to more than 10,000 patients.

At the bottom: whatever the tier, each patient becomes one vector of zeros and ones, mostly zeros, with length 4,096 or 8,192."

**Catatan konsistensi (cek sebelum presentasi):** slide 6 menyebut N = 104 dibagi ke 3 rumah sakit, sedangkan slide 7 menempatkan pembagian 3 rumah sakit di Tier 2 (2.504 orang). Dua-duanya bisa benar (Tier 1 juga bisa dibagi 3 RS kecil untuk prototipe), tapi kalau Sensei bertanya "jadi 3 RS itu dari 104 atau 2.504 orang?", jawab: **"Tahun 1 mulai dari 104 lalu naik ke 2.504; tier-nya menunjukkan urutan skala."** Lebih baik kamu putuskan satu kalimat jawabannya sebelum presentasi.

---

## Slide 8. Cara kerja end-to-end (±2 menit)

**Intinya (ID):** Gambar tiga jalur (Clinician, Cloud, 3 Hospitals), enam langkah. Kuncinya: **cloud menghitung di data terenkripsi (FHE), dan tidak ada yang pernah melihat skornya.** Label oranye FHE dan biru MPC menunjukkan alat mana dipakai di langkah mana.
1. **Joint key:** 3 rumah sakit membuat satu kunci publik bersama; tiap RS menyimpan satu potongan kunci rahasia.
2. **Encrypt:** rumah sakit mengenkripsi pasien, dokter mengenkripsi query, dengan kunci publik yang sama.
3. **Compute on ciphertext (FHE):** cloud yang tidak tepercaya membandingkan query dengan tiap pasien. Hasilnya tetap terenkripsi.
4. **Split to shares:** skor terenkripsi diubah jadi potongan acak, tidak ada yang melihatnya.
5. **Tiny MPC:** rumah sakit bersama-sama menjawab satu pertanyaan ya/tidak: mirip atau tidak.
6. **One bit back:** dokter menerima 1 (ada pasien mirip) atau 0 (tidak ada).
**Query budget B** membatasi jumlah pertanyaan per dokter, supaya pertanyaan berulang tidak bisa digabung untuk merekonstruksi genom.

**Say (EN):**
"This is the whole system, from the question to the answer. There are three parties: the clinician, the cloud, and three hospitals.

Step 1: the three hospitals build one joint public key. Each keeps a share of the secret key. Step 2: the hospitals encrypt their patients, and the clinician encrypts the query, with the same public key.

Step 3: the cloud, which we do not trust, compares the encrypted query with every encrypted patient. This is homomorphic encryption: the math runs on locked data, and the result stays locked.

Step 4: the encrypted score is turned into random shares. Nobody sees it. Step 5: the hospitals run a small multi-party computation to answer one question only: similar or not?

Step 6: the clinician receives one bit. One means a similar patient exists. Zero means none.

A query budget limits how many questions each clinician can ask, so repeated queries cannot be combined to rebuild a genome. So the cloud sees only ciphertext, the hospitals never see another hospital's genomes or the scores, and the clinician sees one bit."

**Kalau ditanya kenapa perlu MPC kalau sudah ada FHE:** "FHE gives us the encrypted score, but someone must decide above or below the threshold without seeing the score. A small MPC does only that comparison, and releases only that bit."

---

## Slide 9. Apa yang dienkripsi: dari VCF ke ciphertext (HIDDEN, ±1,5 menit kalau dibuka)

**Intinya (ID):** Tiga langkah, dan dua kotak bawah adalah ringkasannya.
1. **Tabel VCF:** tiap baris satu varian, tiap kolom kanan satu orang. Kolom posisi, REF/ALT, dan frekuensi alel itu **publik**. Genotipe tiap orang itu **privat**.
2. **Jadi 0 dan 1:** 1 = membawa varian, 0 = tidak. Satu orang jadi satu baris angka, urutan kolom sama untuk semua.
3. **Enkripsi tiap baris:** satu baris menjadi satu ciphertext (104 orang = 104 ciphertext).
**Publik:** daftar posisi varian, frekuensi populasi, urutan kolom. **Terenkripsi:** siapa membawa varian apa, query dokter, dan hasil perbandingan sampai komite membuka satu bit.
**Batasan jujur:** isi genotipe disembunyikan, tapi **struktur data (pola akses dan ukuran) tidak disembunyikan.** Ini tertulis di threat model.

**Say (EN):**
"This figure shows what exactly we encrypt, from a VCF file to ciphertext.

Step one is a VCF table. Each row is a variant and each person is a column. The position, the letters and the allele frequency describe the variant, and they are public. The genotype of each person is private, and this is what we protect. The values here are illustrative.

Step two: we turn each genotype into zeros and ones. One means the person carries the variant. So each person becomes one row of numbers, with the same column order for everyone.

Step three: we encrypt each row. One row becomes one ciphertext, so 104 people become 104 ciphertexts, unreadable without the key.

What stays public is the list of variant positions, the population frequency, and the column order. What is encrypted is who carries which variant, the doctor's query, and the comparison result, until the committee opens a single bit.

One limitation: we hide the genotype content, but the data structure, such as access pattern and data size, is not hidden. This is stated in our threat model."

---

## Slide 10. Protokol detail (HIDDEN, ±2 menit kalau dibuka)

**Intinya (ID):** Versi detail dari slide 8, dengan istilah teknisnya. Lima langkah: joint key (3-of-3 additive, tanpa dealer) → enkripsi → skor Z di cloud pada depth 1 → decrypt-to-shares dengan noise flooding (tidak ada pihak yang tahu Z) → MPC 1-bit memakai edaBits di MP-SPDZ, hanya bit `b = [Z ≥ 0]` yang dibuka.

Dua mode rilis:
- **Mode A (cohort existence):** 1 bit per query, OR atas semua pasien. Menyembunyikan pasien mana yang cocok.
- **Mode B (per-patient flag):** 1 bit per kandidat. Menampakkan record mana yang cocok, tapi hanya 1 bit tentang tiap pasien.
**Query budget B:** batas pertanyaan per dokter. Dengan B = 20, batas analisis saat ini menyisakan ≥ 94,6% entropi varian langka seorang pasien tetap tersembunyi, bahkan pada kasus terburuk.

**Say (EN):**
"This is the detailed protocol. Step 1: the three hospitals build one public key, three-of-three additive, with no trusted dealer. Step 2: hospitals and clinician encrypt under this key. Step 3: the untrusted server computes Z for each patient at multiplication depth one.

Step 4: we convert Z to secret shares with noise flooding, so no party ever learns Z. Step 5: a small MPC in MP-SPDZ, using edaBits, computes whether Z is zero or more. Only this bit is opened.

There are two release modes. Mode A releases one bit per query: does anyone in the cohort match? It hides which patient matched. Mode B releases one bit per candidate. It reveals which record matched, but only one bit about each patient.

The query budget caps how many questions each clinician can ask. With a budget of 20, our current bound says at least 94.6 percent of a patient's rare-variant information stays hidden, even in the worst case."

**Kalau ditanya soal 94,6%:** ini batas dari analisis saat ini (rasio entropi yang tersisa), akan divalidasi lewat eksperimen kebocoran di Tahun 1. Jangan menyebutnya bukti final.

---

## Slide 11. Scope tiga tahun (±2 menit)

**Intinya (ID):** Satu kalimat per tahun.
- **Tahun 1 (RQ1):** apakah protokol bisa jalan, dan berapa biayanya dibanding MPC murni.
- **Tahun 2 (RQ2):** diperbesar: pencarian sub-linear untuk puluhan ribu pasien, lebih banyak rumah sakit, tahan jika ada yang offline.
- **Tahun 3 (RQ3):** diperkuat: bukti query valid, anggaran dinamis, data klinis nyata bila izin etik keluar.

**Say (EN):**
"Here is the three-year scope.

Year 1 answers RQ1: can the protocol work, and what does it cost? We build the exact Jaccard test with one key and measure exactness and latency. Then the three-hospital version without a trusted dealer, the one-bit release in Modes A and B, the query budget with a leakage bound, and a head-to-head comparison against pure three-party MPC on LAN and WAN.

Year 2 is about scale. Oblivious MinHash LSH with dummy buckets gives sub-linear search for 10,000 to 100,000 patients. Threshold keys, where only t out of M hospitals are needed, keep the system working when some hospitals are offline. We also test over a wide-area network across regions, and align different variant panels.

Year 3 is about hardening. A lattice zero-knowledge proof checks that a query is well formed: binary entries and a bounded number of mutations. The query budget becomes dynamic and aware of correlations between variants. Real clinical data through IRUD and Okayama University Hospital, if ethics approval is granted. Machine learning on encrypted data is only an optional extension. The rest is writing the dissertation."

---

## Slide 12. Rencana Tahun 1 dan pertanyaan untuk Sensei (HIDDEN, ±2 menit kalau dibuka)

**Intinya (ID):** Slide ini hidden. **Kalau kamu ingin menutup dengan meminta arahan Sensei, buka slide ini**, karena empat pertanyaannya ada di sini. Urutan kerja Tahun 1: data → single-key → 3 rumah sakit + MPC → benchmark → rapikan. Minta Sensei menjawab satu per satu.

**Say (EN):**
"This is the Year 1 plan.

October to November: measure the rare-variant filters on the real JPT data, fix the definition of 'rare', plant the signatures, and split three hospitals.

December to January: the exact Jaccard test with one key, compared with plaintext, with a latency table.

February to April: three-hospital multiparty encryption in OpenFHE, decryption to shares, and one-bit extraction in MP-SPDZ.

May to July: the LAN and WAN benchmark against pure MP-SPDZ, and leakage experiments under the query budget.

August to September: consolidate and write up Year 1, and design the Year 2 index.

I would like your guidance on four questions. First, is Jaccard similarity over shared rare variants the right clinical similarity for the first stage? Second, which release granularity should we use: one bit per cohort, per hospital, or per patient? Third, is a three-hospital semi-honest committee acceptable for Year 1? Fourth, what is the ethics path and timing for IRUD data at Okayama University Hospital?

Thank you very much."

---

## Persiapan tanya-jawab (jawaban singkat)

| Pertanyaan yang mungkin muncul | Jawaban singkat (EN) |
|---|---|
| Kenapa tidak pakai MPC murni untuk semuanya? | "Pure MPC over all variants for all patients needs a lot of communication, especially over WAN. Homomorphic encryption compresses all variant comparisons into one encrypted number, and MPC only does the final comparison. We will measure this difference in Year 1." |
| Kenapa BFV/BGV dan bukan CKKS? | "They work on exact integers. CKKS adds small approximation errors, which could flip a decision exactly at the threshold." |
| Kenapa Jaccard dan bukan Hamming? | "Rare-variant vectors are about 99 percent zeros. Hamming counts every zero-zero match, so unrelated patients look more than 99 percent similar. Jaccard counts only shared mutations." (slide 5) |
| Apakah Mode B membocorkan sesuatu? | "It reveals which record matched, but only one bit about each patient per query. The query budget limits repeated queries." |
| Kenapa 3-of-3 di Tahun 1? | "It is the simplest trust model and has no secret-sharing overhead. In Year 2 we move to t-of-M, so the system tolerates offline hospitals." |
| Apa yang disembunyikan dan apa yang tidak? | "We hide who carries which variant, the query and the score. The variant list, frequencies, data size and access pattern are not hidden. This is in our threat model." (slide 9) |
| Dataset: kenapa bertingkat? | "Tier 1 is small and uniform for fast, fair prototyping. Tier 2 is real scale across hospitals. Tier 3 adds a planted disease, so we can measure accuracy, and scales up to a biobank." (slide 7) |
| Apakah ini bisa dipakai klinis? | "Not yet. Year 1 uses public data and planted signals to test cost, exactness and retrieval. Real data comes only after ethics approval." |
