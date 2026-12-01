Singkatnya: **Jaccard dan Hamming di atas varian bukan metode utama di praktik klinis penyakit langka.** Yang paling umum adalah pencocokan pasien per **gen kandidat yang sama**, digabung dengan **kemiripan fenotipe berbasis HPO** (Human Phenotype Ontology). Penjelasan di bawah saya tulis dari pengetahuan umum dan belum dicek ke sumber. Nama alat dan papernya perlu diverifikasi sebelum dikutip `[PERLU VERIFIKASI]`.

## 1. Cara yang paling umum di klinik penyakit langka

**a. Matchmaking per gen (Matchmaker Exchange / MME)**
- Jaringannya antara lain GeneMatcher, PhenomeCentral, DECIPHER, dan MyGene2, yang saling terhubung lewat MME (Philippakis et al., *Human Mutation* 2015).
- Cara kerjanya:
  1. Klinisi mengirim **gen kandidat** pasiennya beserta daftar fenotipe HPO.
  2. Sistem mencari pasien lain yang **gen kandidatnya sama persis**.
  3. Kandidat diurutkan berdasarkan kemiripan fenotipe.
- Tujuannya menemukan pasien kedua dan ketiga dengan gen yang sama, untuk membuktikan bahwa gen baru memang penyebab penyakit.
- Dari sisi genotipe, "kemiripan" di sini hanyalah **pencocokan eksak di tingkat gen**, bukan skor kemiripan himpunan varian.

**b. Kemiripan fenotipe berbasis ontologi HPO**
- Algoritmanya *semantic similarity*. Bobot tiap istilah dihitung dari Information Content: istilah yang makin jarang di ontologi, bobotnya makin besar.
- Metode yang dipakai: **Resnik**, Lin, Jiang–Conrath, simGIC, lalu digabung dengan *best-match average*.
- Alat yang umum: Phenomizer (Köhler et al. 2009), OWLSim/PhenoDigm, dan LIRICAL (berbasis likelihood ratio).

**c. Gabungan genotipe dan fenotipe (prioritisasi gen/varian)**
- **Exomiser**, yang dipakai antara lain di 100,000 Genomes Project, memberi skor per gen dari dua komponen: skor varian (frekuensi populasi dan prediksi patogenisitas seperti CADD/REVEL) dan skor fenotipe HPO.
- Prinsip yang sama dipakai dalam klasifikasi ACMG/AMP untuk menilai varian.

## 2. Patient similarity klinis secara umum (di luar penyakit langka)
Untuk data EHR, misalnya diagnosis, lab, dan obat, yang umum dipakai:
- **cosine**, Euclidean, atau Mahalanobis, sering bersama kNN;
- **embedding**: representasi pasien dari deep learning atau graph, lalu dibandingkan dengan cosine.

Rujukan ringkasannya: review sistematis Parimbelli et al., *J. Biomed. Inform.* 2018.

## 3. Posisi Jaccard dan Hamming
| Metode | Dipakai di mana |
|---|---|
| Hamming / SMC | Hampir hanya di paper privacy-preserving genomics, karena mudah dihitung terenkripsi. Bukan metode klinis. |
| Jaccard / Dice / Tanimoto | MinHash sketch untuk sekuens (Mash), kemiripan himpunan istilah fenotipe sederhana, dan beberapa paper PPRL/genomik privat (Woods 2023, HE-PPJoin). |
| Cosine | Bloom filter genomik (Zhu et al. TDSC 2022), CKKS fuzzy PSI (Son 2025), dan EHR. |
| IBS/IBD | Kekerabatan (KING, PLINK, SF-Relate). Ini bukan kemiripan penyakit. |

## 4. Implikasi untuk riset Anda
- **Kemungkinan pertanyaan reviewer:** "Mengapa memakai Jaccard di tingkat varian, padahal klinik mencocokkan gen dan HPO?" Jawaban yang bisa dipertahankan: varian dari pasien dengan penyakit yang sama tersebar di gen yang sama, tetapi jarang di posisi yang persis sama. Jaccard di tingkat varian bisa melewatkan pasangan seperti itu.
- **Usulan murah untuk C1:** tambahkan ablation **Jaccard tingkat gen**. Varian dikelompokkan per gen, sehingga vektornya menjadi {0,1}^(jumlah gen). Bentuk matematika dan bagian terenkripsinya tetap sama, hanya L lebih kecil. Ini mendekatkan metrik ke praktik MME tanpa mengubah protokol.
- **Usulan murah untuk J1:** **Jaccard berbobot**, misalnya diboboti skor patogenisitas atau IC. Bobot bilangan bulat masih bisa dihitung di BFV dengan depth 1, tetapi Guard 2 perlu dihitung ulang.
- **Kandidat Tahun 2–3:** genotipe digabung dengan HPO, yaitu G11 yang sudah tercatat. Sejauh yang saya tahu, versi MME yang privacy-preserving belum banyak diteliti, tetapi ini harus dicek dulu lewat literatur.

Mau saya jalankan penelusuran literatur yang terverifikasi untuk topik ini, sebagai cabang tambahan LR3? Topiknya: patient similarity di klinik penyakit langka, metrik gen dan HPO, dan matchmaking yang privacy-preserving. Hasilnya bisa langsung dipakai untuk menjawab reviewer di bagian Related Work C1/J1.