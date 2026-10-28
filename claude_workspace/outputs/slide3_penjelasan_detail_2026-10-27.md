# Slide 3: Penjelasan Detail Tabel Perbandingan

Tujuan dokumen ini: kamu bisa menjawab "apa maksud sel ini?" untuk setiap baris dan kolom.
Format tiap baris: **apa paper itu → isi tiap kolom → kenapa YES/NO → jawaban singkat (EN) jika ditanya.**

---

## A. Satu kalimat untuk seluruh tabel

> "Each row is an existing work. The first columns describe *what it does*. The last two columns are the two properties my design needs. The table shows that no existing work has both together."

**Hal yang pasti ditanyakan:** "Dua kolom YES/NO itu kan memang dipilih supaya karyamu menang?" Jawab jujur dan terbuka:

> "Yes, these two columns are the properties my design targets. I chose them because they matter for hospitals: no trusted key holder, and almost no leakage. The other columns show that the existing works solve different tasks, so I do not claim they are bad. They were built for different goals."

---

## B. Arti tiap kolom

| Kolom | Artinya | Contoh isian |
|---|---|---|
| **Ref.** | Paper yang dibandingkan | PRISM 2025 |
| **Technique** | Alat kriptografi utama yang dipakai | Threshold BFV, SSE, TFHE, MPC, SGX |
| **Dataset** | Data yang dipakai paper itu | VCF trio, SNP, 1000 Genomes |
| **Task → output released** | Apa yang dihitung **dan** apa yang keluar sebagai hasil. Ini kolom terpenting: semakin banyak yang keluar, semakin besar kebocoran | "Inner product → decrypted score" |
| **Trust model** | Siapa yang harus dipercaya | Single key owner, semi-honest cloud, hardware vendor |
| **Multi-hospital, no dealer** | YES = beberapa rumah sakit memegang kunci bersama, tanpa satu pihak tepercaya yang membuat atau memegang kunci | |
| **1-bit release** | YES = hanya satu keputusan (mirip / tidak) yang keluar dari domain terenkripsi | |
| **Remarks** | Ringkasan kekurangan atau catatan | |

### Istilah yang perlu kamu hafal
- **Homomorphic encryption (HE):** menghitung langsung di data terenkripsi tanpa membukanya.
- **BFV / BGV:** HE untuk bilangan bulat eksak. **CKKS:** HE untuk bilangan desimal, hasilnya aproksimasi (ada galat kecil). **TFHE:** HE per gerbang bit, lambat per gerbang dan tidak bisa memuat ribuan nilai dalam satu ciphertext (tanpa SIMD packing).
- **Threshold / multiparty HE:** kunci rahasia dipecah ke beberapa pihak; mendekripsi butuh kerja sama mereka. **Multi-key HE:** tiap pihak punya kunci sendiri, ciphertext harus digabung lintas kunci.
- **SSE (searchable symmetric encryption):** server mencari di indeks terenkripsi memakai token. Kelemahan umum: server melihat *search pattern* (kueri yang sama diulang) dan *access pattern* (entri mana yang disentuh).
- **MPC:** beberapa pihak menghitung bersama tanpa saling membuka data. **Secret sharing / garbled circuits:** dua teknik MPC.
- **TEE / SGX:** komputasi di dalam area tepercaya pada CPU, jadi percaya pada pembuat CPU. **ORAM:** menyembunyikan pola akses memori.
- **Semi-honest:** pihak mengikuti protokol tetapi mencoba mengintip. **Dealer:** pihak tepercaya yang membuat atau membagi kunci.
- **Edit distance:** jumlah perubahan minimum antar dua string DNA. **Hamming:** jumlah posisi yang berbeda. **Cosine similarity:** kemiripan arah dua vektor.

---

## C. Penjelasan per baris

### 1. PRISM 2025 (Akkaya, Erdoğmuş, Akgün; *Bioinformatics*)
- **Technique:** Threshold BFV di OpenFHE, dengan pengkodean ADD-IN (mengganti perkalian dengan penjumlahan, 17–22× lebih cepat dari MUL-IN).
- **Dataset:** VCF keluarga (trio) dan kohort terdampak / tidak terdampak.
- **Task → output:** menyaring varian berdasarkan pola pewarisan Mendel (resesif, dominan, *de novo*) → keluar penanda atau jumlah varian kandidat.
- **Trust model:** threshold, tanpa dealer (kunci dibuat bersama lewat DKG).
- **Multi-hospital: YES.** Beberapa institusi memegang bagian kunci, tanpa dealer.
- **1-bit: NO.** Yang keluar adalah daftar atau jumlah kandidat varian, bukan satu keputusan.
- **Remarks:** PRISM memeriksa satu lokus yang sama persis pada banyak sampel. Ia tidak membandingkan pasien dengan pasien lewat banyak lokus sekaligus.
- **Kalau ditanya:** "PRISM is the closest in tools. We both use threshold BFV. But PRISM asks 'is this one variant shared by the affected family members?', while I ask 'how similar are two patients over thousands of rare variants?'"

### 2. FAMHE 2021 (Froelicher et al.; *Nature Communications*)
- **Technique:** multiparty HE (Lattigo), dengan pembuatan kunci bersama.
- **Dataset:** kohort klinis dan genomik (GWAS, survival).
- **Task → output:** statistik kohort (kurva survival, GWAS) → hasil agregat.
- **Trust model:** multi-institusi.
- **Multi-hospital: YES.** **1-bit: NO.**
- **Remarks:** fondasi pembuatan kunci bersama yang kita pakai, tetapi tugasnya statistik tingkat populasi, bukan pencarian pasien.
- **Kalau ditanya:** "FAMHE shows how hospitals can share a key safely. But it releases aggregate statistics, such as a survival curve. It does not search for an individual similar patient."

### 3. Geva 2023 (*PNAS*)
- **Technique:** multiparty CKKS (OpenFHE) dengan *noise flooding*.
- **Dataset:** data onkologi dari 3 pusat medis.
- **Task → output:** Kaplan-Meier dan regresi → kurva.
- **Trust model:** multi-institusi.
- **Multi-hospital: YES. 1-bit: NO.**
- **Remarks:** sumber parameter *smudging* (noise tambahan agar hasil dekripsi parsial tidak membocorkan kunci) yang kita pakai di langkah 4 protokol. Memakai CKKS (aproksimasi), dan tidak untuk kemiripan varian langka.
- **Kalau ditanya:** "I take the noise-flooding parameters from this line of work. The difference is the task and the exactness: CKKS is approximate, and I need an exact threshold decision."

### 4. Gong 2025, PGSSQ (*IEEE TDSC*)
- **Technique:** SSE ditambah indeks pohon GE-Tree.
- **Dataset:** sekuens DNA dan string varian.
- **Task → output:** edit distance aproksimasi → daftar ID kandidat pasien.
- **Trust model:** satu pemilik kunci simetris.
- **Multi-hospital: NO.** Satu pemilik data memegang satu kunci, tidak cocok untuk rumah sakit yang saling tidak percaya.
- **1-bit: NO.** Keluar ID kandidat.
- **Remarks:** sub-linear (cepat), tetapi bocor *search pattern*, *access pattern*, dan batas jarak.
- **Kalau ditanya:** "Gong is fast because of the tree index, and I respect that. But a tree index shows which branches are visited, and it assumes one key owner. This is the Year 2 problem for me: sub-linear search without leaking the access pattern."
- ⚠ Detail teknis dan kebocoran baris ini berasal dari SLR, belum dicek ulang ke paper.

### 5. Zhu 2022 (*IEEE TDSC*)
- **Technique:** indeks Bloom filter yang di-mask dengan PRF, pengklasteran hierarkis, AES, dan CP-ABE.
- **Dataset:** SNP dari VCF, dikodekan sebagai (ID, nilai 0/1/2) = jumlah alel minor.
- **Task → output:** kemiripan cosine ≥ ε dengan paling banyak k hasil → pseudonim pasien dan rekam medis terenkripsi.
- **Trust model:** cloud semi-honest, kunci per rumah sakit, plus institusi sekuensing tepercaya.
- **Multi-hospital: NO.** Memang banyak rumah sakit, tetapi sistem butuh institusi sekuensing tepercaya.
- **1-bit: NO.** Keluar pseudonim dan rekam medis terenkripsi.
- **Remarks:** tugasnya paling dekat dengan kita. Kemiripannya aproksimasi (cosine pada Bloom filter), bukan Jaccard eksak.
- **Kalau ditanya:** "Zhu is the closest task. They also search similar patients over SNPs across hospitals. The differences: they use an approximate similarity on Bloom filters, they need a trusted sequencing institution, and they return a list of matches with records. I return one bit with an exact threshold."
- ✔ Dicek ke sumber primer (arXiv 1912.02045 dan Crossref). Klaim kebocoran (search/access pattern) **tidak** dinyatakan paper itu dalam bentuk tersebut, jadi baris ini tidak memuat klaim kebocoran.

### 6. Namazi 2025 (*Bioinformatics*)
- **Technique:** multi-key HE (RLWE).
- **Dataset:** vektor SNP multi-lokus.
- **Task → output:** inner product atau Hamming → skor didekripsi.
- **Trust model:** kunci independen per rumah sakit.
- **Multi-hospital: YES.** Tiap rumah sakit punya kunci sendiri, tanpa dealer.
- **1-bit: NO.** Skor jarak dibuka ke pengueri.
- **Remarks:** ukuran ciphertext dan beban relinearization tumbuh seiring jumlah rumah sakit, dan skor yang dirilis bisa dipakai untuk serangan rekonstruksi.
- **Kalau ditanya:** "Namazi also has hospitals with their own keys. Two differences. With a joint key, my ciphertext size does not grow with the number of hospitals. And I never decrypt the score, because repeated scores allow reconstruction attacks."
- ⚠ Detail teknis berasal dari SLR. Metadata (volume dan DOI) hanya terverifikasi lewat pencarian web, belum dari PDF.

### 7. Al Aziz 2024 (*Information*, MDPI)
- **Technique:** TFHE paralel (CPU dan GPU).
- **Dataset:** vektor bit gen bialelik, panjang m ≤ 256.
- **Task → output:** Hamming, banded edit distance (aproksimasi), set-maximal match → jarak terdekripsi.
- **Trust model:** client-server; cloud hanya memegang kunci publik.
- **Multi-hospital: NO.** Satu klien memegang kunci. **1-bit: NO.** Jarak dirilis.
- **Remarks:** gerbang Boolean sekitar 20× lebih cepat, tetapi jarak tetap butuh menit sampai jam (mis. Hamming m = 128 sekitar 12 menit), dan tidak ada SIMD packing.
- **Kalau ditanya:** "Al Aziz makes each bit-level gate faster with GPUs. But bit-level encryption cannot pack thousands of variants into one ciphertext, so it stays slow at the scale we need. I use integer encryption with packing."
- ✔ Dicek ke MDPI dan Crossref. Angka 20× berlaku untuk gerbang 32-bit, bukan seluruh pencarian.

### 8. Gao 2025, SecurED (*PoPETs*)
- **Technique:** MPC di MP-SPDZ, garbled circuits atau secret sharing.
- **Dataset:** iDASH 2016 dan data PGP (sekuens nukleotida).
- **Task → output:** edit distance **eksak** → nilai jarak.
- **Trust model:** 2 pihak semi-honest, dengan opsi mendelegasikan ke N ≥ 2 server.
- **Multi-hospital: NO** (lihat catatan di bagian D). **1-bit: NO.** Jarak dikeluarkan.
- **Remarks:** untuk 1.000 basa: 0,70 s di LAN, 8,2 s di WAN, 255 MB komunikasi (garbled circuits). Ini primitif untuk **satu pasang** sekuens.
- **Kalau ditanya:** "SecurED is a very good MPC primitive for one pair of sequences, and it is exact. I use MPC only for the last step, one comparison, and I use MP-SPDZ as my baseline to compare against."
- ✔ Dicek ke situs PoPETs dan PDF. Namanya **SecurED**.

### 9. Li 2023, SEDASGX (*Electronics*, MDPI)
- **Technique:** Intel SGX ditambah Path-ORAM, dengan enkripsi berbasis identitas.
- **Dataset:** 1000 Genomes fase 3 (2.504 sampel).
- **Task → output:** uji statistik (χ², Fisher, regresi logistik) → statistik terenkripsi.
- **Trust model:** hardware (percaya pada SGX dan pembuat CPU).
- **Multi-hospital: NO. 1-bit: NO.**
- **Remarks:** ini analisis statistik, bukan pencarian kemiripan, sekitar 2,5× lebih cepat dari metode tanpa SGX. Dimasukkan hanya sebagai referensi pendekatan TEE.
- **Kalau ditanya:** "I include it only as the hardware-trust alternative. It does statistics, not patient search. My approach avoids trusting a chip vendor by using cryptography instead."
- ✔ Dicek ke MDPI dan Crossref. Angka "450 ms" **tidak dipakai** karena tidak ditemukan di sumber.

### 10. Proposed (karyamu)
- **Technique:** BFV/BGV ditambah MPC (edaBits).
- **Dataset:** 1000 Genomes JPT, varian langka, 3 rumah sakit.
- **Task → output:** Jaccard eksak ≥ a/b → **1 bit**.
- **Trust model:** 3-of-3 (Tahun 1) → t-of-M (Tahun 2).
- **Multi-hospital: YES. 1-bit: YES.**
- **Remarks:** skor depth-1 yang eksak, query budget B, dan biaya yang akan dibandingkan dengan MPC murni.
- **Kalau ditanya:** "These two YES are my design goals. They are not results yet. In Year 1 I will show that the exact score is correct, measure the cost against pure MPC, and quantify the leakage under the query budget."

---

## D. Hal-hal yang bisa dipertanyakan Sensei (jawab dengan jujur)

**1. "SecurED itu MPC antar-pihak tanpa dealer juga. Kenapa kolom 'Multi-hospital' NO?"**
Ini keputusan penilaian dan celah tabel yang paling mudah diserang. Kolom itu sebenarnya bermakna "komite rumah sakit memegang kunci bersama untuk database terenkripsi yang dicari oleh klien". Baris MPC dan SGX tidak memakai kunci seperti itu.
> "In my table, NO means 'not this architecture', not 'worse'. SecurED is two parties computing one pair of sequences. It is not a committee holding a key for an encrypted database that a clinician queries. If you prefer, I can mark the MPC and SGX rows as 'not applicable'."
Pertimbangkan mengganti sel SecurED dan SEDASGX di kolom itu menjadi "–" atau "N/A". Itu lebih jujur dan sulit diserang. Kabari kalau mau saya ubah.

**2. "Kenapa Namazi YES tetapi Zhu NO di kolom yang sama?"**
> "Namazi's hospitals hold independent keys and no trusted party is needed. Zhu's system needs a trusted sequencing institution in its model."

**3. "Kenapa hanya 9 paper? Bagaimana memilihnya?"**
> "I chose the closest work in each approach: homomorphic encryption among hospitals, searchable encryption, distance computation, MPC, and hardware enclaves. The full review has more entries."

**4. "Apakah YES/YES milikmu sudah terbukti?"**
> "Not yet. They are design goals, and Year 1 will test them."

**5. "Apa perbedaan terbesar dengan PRISM, yang paling mirip alatnya?"**
> "Same tools, different question. PRISM filters one variant at a time across family members. I compare two patients across thousands of variants, and release only one bit."

---

## E. Status verifikasi baris (jujur kalau ditanya "sumbernya dari mana?")

| Baris | Status |
|---|---|
| Zhu, Al Aziz, SecurED, SEDASGX | Dicek ke sumber primer (Oktober 2026) |
| PRISM | Metadata terverifikasi; klaim "pewarisan Mendel lokus demi lokus" dicatat terverifikasi dari teks OUP dan repositori |
| Namazi, Gong, FAMHE, Geva | Metadata terverifikasi lewat web; detail teknis dan kebocoran dari SLR, **belum dicek ulang ke PDF** |
| Proposed | Klaim desain, belum ada hasil pada data asli |
