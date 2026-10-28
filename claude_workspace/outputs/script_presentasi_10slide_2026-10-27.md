# Script Presentasi: 10 Slide (Scope Riset PhD)

**Judul:** Encrypted Similar-Patient Search for Rare Disease
**Durasi:** sekitar 15–18 menit (1,5–2 menit per slide), sisanya untuk diskusi.
**Cara pakai:** tiap slide punya dua bagian.
- **Intinya (ID):** supaya kamu paham dan hafal alurnya.
- **Say (EN):** kalimat sederhana yang bisa dibaca atau diucapkan langsung. Kalimatnya sengaja pendek.

Alur besar: **masalah → apa yang sudah ada → apa yang kurang → pendekatan kita → rencana 3 tahun.**

---

## Slide 1. Judul (±30 detik)

**Intinya (ID):** Buka dengan satu kalimat tentang apa yang dibangun, lalu beri peta alur supaya Sensei tahu arah presentasi.

**Say (EN):**
"Good morning, Sensei. Today I will explain the scope of my PhD. The topic is how to search for similar rare-disease patients across hospitals, while the genomes stay encrypted. I will go in this order: the problem, what already exists, what is missing, my approach, and what I will do in Year 1, 2 and 3."

---

## Slide 2. Problem (±1,5 menit)

**Intinya (ID):** Ada tiga alasan masalah ini penting, lalu tujuan akhirnya.
1. Pasien penyakit langka tersebar. Satu rumah sakit hanya punya 0–2 kasus, jadi butuh rumah sakit lain.
2. Genom tidak boleh dibagi. Genom yang bocor tidak bisa diganti seperti password, dan ikut membuka data keluarga.
3. Jawaban "ya/tidak" pun bocor kalau bisa ditanya berulang. Karena itu keluaran harus dibatasi 1 bit.

**Say (EN):**
"Rare diseases have very few patients. One hospital often has zero, one or two cases. That is not enough to confirm a diagnosis. So a doctor wants to ask other hospitals: do you have a patient with a similar mutation profile?

But genomes cannot be shared. A leaked genome can never be changed, like a password, and it also exposes family members.

Even a simple yes-or-no answer can leak, if an attacker can ask many times. Beacon attacks re-identified a person in about 250 queries in a group of 65. By using correlations between nearby variants, only 5 queries were needed.

So my goal is simple. The doctor asks one question and receives exactly one bit: similar, or not similar. Nothing else leaves the encrypted domain."

---

## Slide 3. Tabel perbandingan (±2 menit)

**Intinya (ID):** Tabel ini adalah peta penelitian yang sudah ada. Fokus ke **dua kolom YES/NO di kanan**, karena itu dua sifat yang desainmu butuhkan. Hanya baris **Proposed** yang YES di keduanya. Baca baris-barisnya dalam tiga kelompok:
- **Kunci multi-rumah sakit, tugas lain:** PRISM, FAMHE, Geva.
- **Pencarian kemiripan, tapi bukan 1 bit atau bukan multi-RS tanpa dealer:** Gong, Zhu, Namazi.
- **Primitif atau pendekatan lain:** Al Aziz dan SecurED (jarak satu pasangan), SEDASGX (statistik, bukan pencarian).

**Say (EN):**
"This table compares the closest existing works. Please look at the last two columns. 'Multi-hospital, no dealer' means the hospitals hold the key together, with no trusted key holder. '1-bit release' means only one decision leaves the encrypted domain.

PRISM, FAMHE and Geva give us a good multi-hospital key setup, but they solve different tasks: Mendelian filtering, and cohort statistics.

Gong and Zhu do patient similarity search. But Gong uses a single key owner, and Zhu needs a trusted sequencing institution and returns records, not one bit. Namazi uses keys per hospital, but it releases the score itself.

Al Aziz and SecurED compute distances for one pair at a time, and release the distance. SEDASGX is about statistics, not search.

Only our design has both properties."

**Catatan untuk kamu:** baris Zhu, Al Aziz, SecurED, dan SEDASGX sudah dicek ke sumber primer. Baris Namazi, Gong, FAMHE, dan Geva belum dicek ulang di putaran verifikasi terakhir.

---

## Slide 4. Gap dan posisi novelty (±1,5 menit)

**Intinya (ID):** Dari tabel tadi keluar 6 gap. G1–G3 dikerjakan Tahun 1, G4–G5 Tahun 2, G6 Tahun 3. Novelty-mu adalah **penggabungan (co-design)**, bukan primitif kriptografi baru. Sebut itu jujur di depan, supaya tidak dikritik berlebihan klaimnya.

**Say (EN):**
"From this comparison I see six gaps.

G1: integer encryption cannot divide, so Jaccard similarity is hard. G2: releasing scores or rankings lets an attacker reconstruct genomes. G3: nobody has fairly compared homomorphic encryption with pure MPC on genomic data. These three are Year 1.

G4 and G5 are Year 2. Search is usually a linear scan, or it leaks access patterns. And keys and ciphertexts must scale across many hospitals.

G6 is Year 3: a malicious client can send badly formed queries.

Our novelty is the co-design of these parts. We do not claim a new lattice primitive."

---

## Slide 5. Ide inti: Jaccard tanpa pembagian (±2 menit)

**Intinya (ID):** Enkripsi bilangan bulat tidak bisa membagi. Solusinya **kali silang**. Analogi: untuk memeriksa apakah 2/4 ≥ 1/2, kamu tidak perlu menghitung desimal, cukup bandingkan 2×2 dengan 1×4. Rumusnya:

> Jaccard ≥ a/b ⇔ **Z = (a+b)·⟨q,x⟩ − a·(|q|+|x|) ≥ 0**

Hanya perlu tambah dan kali, jadi cukup satu kali perkalian ciphertext (depth 1). Alasan **bukan Hamming**: vektor varian langka ~99% nol, jadi Hamming menghitung semua kecocokan 0–0 dan dua pasien tidak mirip pun tampak >99% mirip. Dua pengaman: kedua vektor harus punya minimal 1 varian (kalau tidak, 0/0 salah dibaca "mirip"), dan modulus plaintext cukup besar agar Z tidak "berputar".

**Say (EN):**
"Here is the core idea. Jaccard similarity is the number of shared mutations, divided by the number of mutations in either patient. We want to know if it is at least a over b.

Exact integer encryption cannot divide. But we can cross-multiply. The test becomes: Z equals a-plus-b times the shared count, minus a times the sum of both counts. If Z is zero or more, the patients are similar. This needs only addition and multiplication.

Why not Hamming distance? Rare-variant vectors are about 99 percent zeros. Hamming counts every zero-zero match, so two unrelated patients look more than 99 percent similar. Jaccard counts only shared mutations.

We also add two safety guards. Both vectors must have at least one variant, otherwise zero over zero would wrongly say 'similar'. And the plaintext modulus is large enough that Z never wraps around."

---

## Slide 6. Data (±1,5 menit)

**Intinya (ID):** Mulai dari data publik: 1000 Genomes JPT (104 orang Jepang, Chr 22) → saring varian langka → ubah jadi vektor 0/1 → bagi ke 3 rumah sakit simulasi. Karena orangnya sehat, **tanam sinyal 20 varian patogenik**. Poin teknis yang sebaiknya kamu sebut sendiri: dengan hanya 104 orang, "frekuensi < 1% di dalam sampel" berarti paling banyak 2 salinan alel, jadi "langka" didefinisikan lewat frekuensi populasi acuan, dan aturan finalnya ditetapkan setelah mengukur data asli.

**Say (EN):**
"For data, I start with public data: the 1000 Genomes Project, 104 Japanese individuals from Tokyo, chromosome 22. I keep rare biallelic variants, turn each person into a 0-or-1 vector of length 4096 or 8192, and split the people into three simulated hospitals.

One technical point. With only 104 people, a frequency below 1 percent inside the sample means at most two allele copies. So I define 'rare' using a reference population frequency, for example East Asian data from 1000 Genomes, and jMorp. The final rule will be fixed after I measure the real data.

These are healthy people, so I plant a signature of 20 pathogenic variants into some patients, guided by ClinVar or MGeND. This tests cryptographic cost, exactness and retrieval power. It is not clinical discovery.

In Year 2 I scale up with simulation. Real data from IRUD at Okayama University Hospital will come only after ethics approval."

---

## Slide 7. Dari genom ke skor terenkripsi (±2 menit)

**Intinya (ID):** Empat langkah, dan **contoh angka** di bagian bawah adalah bagian yang paling mudah dipahami Sensei, jadi baca perlahan.
1. Genom jadi vektor biner (1 = membawa varian langka).
2. SIMD packing: semua posisi satu pasien masuk satu ciphertext.
3. Cloud mengalikan slot demi slot (hanya posisi yang sama-sama bermutasi tetap 1), lalu menjumlahkan dengan rotasi sehingga jumlah irisan ada di slot pertama, **masih terenkripsi**.
4. Dari irisan dan dua jumlah mutasi, cloud menghitung Z.

**Contoh:** ambang 1/2. Query punya 3 mutasi, pasien punya 3, irisan 2. Z = 3·2 − 1·(3+3) = **0** → 0 atau lebih → mirip. Cek: Jaccard = 2/4 = 0,5, tepat di ambang.

**Say (EN):**
"Let me make it concrete. Step 1: each patient becomes a binary vector. One means the patient carries a rare variant.

Step 2: with SIMD packing, all positions of one patient go into a single ciphertext. We do not encrypt thousands of numbers one by one.

Step 3: the cloud multiplies the two ciphertexts slot by slot. Only positions where both patients have a mutation stay at one. Then it adds the slots using rotations, so the first slot holds the shared count, and it is still encrypted.

Step 4: from the shared count and the two mutation counts, the cloud computes Z.

Here is an example with threshold one half. The query has three mutations. The patient has three. They share two. Z equals 3 times 2, minus 1 times 6, which is zero. Zero or more, so the answer is 'similar'. Check: Jaccard is 2 over 4, exactly one half."

**Kalau ditanya detail rotasi:** untuk L = 4096 jumlah slot dilakukan dengan 12 rotasi. Untuk L = 8192 butuh satu rotasi tambahan (row swap). Implementasi single-ciphertext untuk 8192 direncanakan di OpenFHE atau SEAL.

---

## Slide 8. Protokol: tiga rumah sakit, satu bit keluar (±2 menit)

**Intinya (ID):** Lima langkah. Kuncinya: **nilai Z tidak pernah didekripsi.**
1. Tiga rumah sakit membuat satu kunci publik bersama, tanpa pihak tepercaya.
2. Rumah sakit dan dokter mengenkripsi dengan kunci itu.
3. Cloud (tidak tepercaya) menghitung Z.
4. Z diubah jadi *secret shares* dengan noise tambahan, sehingga tidak ada pihak yang tahu Z.
5. Tiga rumah sakit menjalankan MPC kecil (edaBits di MP-SPDZ) hanya untuk menentukan Z ≥ 0 atau tidak. Hanya bit itu yang dibuka.

Dua mode rilis: **Mode A** (1 bit per kueri: adakah yang cocok di kohort; menyembunyikan pasien mana) dan **Mode B** (1 bit per kandidat; menampakkan record mana yang cocok, tapi hanya 1 bit tentang tiap pasien). **Query budget B** membatasi jumlah pertanyaan per dokter.

**Say (EN):**
"Now the full protocol, with three hospitals. Step 1: the three hospitals build one joint public key. Each hospital holds only a share of the secret key. There is no trusted dealer.

Step 2: the hospitals and the clinician encrypt under this key. Step 3: the untrusted cloud computes Z for each patient.

Step 4 is important. We do not decrypt Z. Instead, the hospitals convert it into secret shares, with extra noise, so nobody ever learns Z.

Step 5: the three hospitals run a small MPC, using edaBits in MP-SPDZ, to compute only whether Z is zero or more. Only this one bit is opened.

There are two release modes. In Mode A, one bit per query: does anyone in the cohort match? It hides which patient matched. In Mode B, one bit per candidate. It reveals which record matched, but only one bit about each patient.

Finally, a query budget B limits how many questions each clinician can ask. With a budget of 20, our current bound says at least 94.6 percent of a patient's rare-variant information stays hidden, even in the worst case."

**Kalau ditanya soal angka 94,6%:** jawab bahwa ini batas dari analisis kami saat ini (rasio entropi yang tersisa), dan akan divalidasi lewat eksperimen kebocoran di Tahun 1. Jangan menyebutnya sebagai bukti final.

---

## Slide 9. Scope tiga tahun (±2 menit)

**Intinya (ID):** Satu kalimat per tahun.
- **Tahun 1 (RQ1):** apakah protokol bisa jalan, dan berapa biayanya dibanding MPC murni.
- **Tahun 2 (RQ2):** diperbesar: pencarian sub-linear untuk puluhan ribu pasien, dan lebih banyak rumah sakit yang tahan jika ada yang offline.
- **Tahun 3 (RQ3):** diperkuat: pembuktian query valid, anggaran dinamis, dan data klinis nyata bila izin etik keluar.

**Say (EN):**
"Here is the three-year scope.

Year 1 answers RQ1: can the protocol work, and what does it cost? We build the exact Jaccard test with one key, then the three-hospital version, the one-bit release, the query budget with a leakage bound, and a comparison against pure MPC on LAN and WAN.

Year 2 is about scale. Oblivious LSH with dummy buckets gives sub-linear search for 10,000 to 100,000 patients. Threshold keys, where only t out of M hospitals are needed, keep the system working when some hospitals are offline. We also test over WAN, and align different variant panels.

Year 3 is about hardening. A zero-knowledge proof checks that a query is well formed. The query budget becomes dynamic. Real clinical data through IRUD, if ethics approval is granted. Machine learning on encrypted data is only an optional extension. The rest is writing the dissertation."

---

## Slide 10. Rencana Tahun 1 dan pertanyaan untuk Sensei (±2 menit)

**Intinya (ID):** Urutan kerja Tahun 1 dari kiri ke kanan: data → single-key → tiga rumah sakit + MPC → benchmark → rapikan. Tutup dengan **4 pertanyaan** yang jawabannya menentukan arah kerjamu; minta Sensei menjawab satu per satu.

**Say (EN):**
"This is the Year 1 plan.

October to November: measure the rare-variant filters on the real data, fix the definition of 'rare', plant the signatures, and split three hospitals.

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
| Apakah Mode B membocorkan sesuatu? | "It reveals which record matched, but only one bit about each patient per query. The query budget limits repeated queries." |
| Kenapa 3-of-3 di Tahun 1? | "It is the simplest trust model and has no secret-sharing overhead. In Year 2 we move to t-of-M, so the system tolerates offline hospitals." |
| Apakah ini bisa dipakai klinis? | "Not yet. Year 1 uses public data and planted signals to test cost, exactness and retrieval. Real data comes only after ethics approval." |
