# Posisi J1 setelah Zhou dkk. 2026 dan MedCo 2019 — ringkasan untuk Sensei (v2, 2026-12-06)

> Dokumen kerja @avip. Label: **[FAKTA]** = tertulis di paper/hasil yang dirujuk; **[ANALISIS]** = penalaran saya; **[USULAN]** = rencana yang belum dikerjakan.
> Sumber: rencana proyek kanonik §2, §3C–§3D, §4 #9–#10, §7 (2026-12-01 s/d 2026-12-06); `literature/notes/same_case_search_v2_2026-12-04.md` (§2c, §3a, §3c);
> `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (§2, §3c); `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`.
> v2 memperbaiki v1 (fakta jaringan MedCo/PatDiscover, rentang TPR, atribusi Shimizu, ringkasan Inggris, dan presisi tabel).

## 1. Apa yang berubah

- **[FAKTA] Zhou dkk. 2026** (*Bioinformatics* 42(5), btag081, doi:10.1093/bioinformatics/btag081) sudah memakai HE multi-pihak di OpenFHE (CKKS, kunci rahasia dibagi aditif)
  + MP-SPDZ, dengan konversi HE→MPC untuk langkah non-linear, pada data genomik multi-situs, dan membandingkannya dengan pendekatan MPC murni.
  Fungsinya statistik agregat (t-test, ANOVA, SMD, meta-analisis): hanya 2–4 skalar agregat per uji yang dikonversi pada Alg. 1–3 (Alg. 4, meta-analisis, murni MPC),
  evaluasi di LAN 1 Gbps, tanpa definisi keamanan formal, bukti simulasi, parameter *noise flooding*, atau cek validitas kueri (teks utama PMC13157224 + suplemen Alg. 1–4).
- **[FAKTA] MedCo 2019** (Raisaro dkk., IEEE/ACM TCBB 16(4):1328–1341, doi:10.1109/TCBB.2018.2854776) sudah punya kunci kolektif tanpa *key manager* tunggal
  (EC-ElGamal aditif, Anytrust di antara unit penyimpanan-dan-pemrosesan/SPU), DP dengan anggaran privasi per investigator, dan eksplorasi kohort klinis-genomik 3 situs.
  Keluarannya hitungan (F1, DP opsional sesuai hak akses) atau pseudonim pasien yang memenuhi kriteria (F2, tanpa DP); pencocokan deterministik di tiap SPU;
  investigator diasumsikan tidak berkolusi dengan SPU mana pun; situs klinis dianggap tepercaya.
- **[ANALISIS] Akibatnya**, klaim "arsitektur hibrida HE+MPC", "OpenFHE + MP-SPDZ", "hibrida vs MPC murni pada genomik", "kunci kolektif multi-RS",
  dan "anggaran kueri per peneliti" **tidak bisa** lagi menjadi kontribusi J1. Saya tidak akan menulis kata "pertama" di naskah.

## 2. Pembeda J1 yang tersisa [USULAN; sah hanya bila semuanya ada di naskah]

1. **Fungsi:** uji ambang Jaccard atas vektor pembawa varian langka (BFV eksak depth 1, ct×ct kueri × rekam), dengan N+1+k konversi HE→MPC per kueri
   (N skor, |q|, k cek biner), bukan 2–4 skalar agregat. Keluaran: **Mode A** = 1 bit OR untuk seluruh kohort (tidak membuka pasien atau RS mana yang cocok);
   **Mode B** = 1 bit per kandidat (membuka indeks pasien yang cocok).
2. **Pilar security formal (Lapis 1):** fungsionalitas ideal reaktif F_SPQ; bukti simulasi untuk koalisi terbesar *cloud + klinisi + ≤ M−1 RS*
   (MPC *dishonest-majority*); σ_flood diturunkan untuk Q = B(N+1+k) pemanggilan Enc2Share (bukan disalin "2^40σ"), dengan masking aditif seragam
   atas seluruh R_t; kebijakan kueri (hitung ulang |q|, cek biner dengan koin publik komite, w_min ≤ |q| ≤ w_max, anggaran B) **ditegakkan di MPC**.
   τ publik di cloud, jadi τ ≥ τ_min dan pencacah B dicek pada nilai publik. τ ≥ τ_min ketat (a·w_min > b) hanya **mode opsional**: pada τ terkalibrasi Youden,
   syarat ini membuat 79,8–100 % rekam REAL tidak bisa menjadi kueri [FAKTA, uji plaintext pada 1000 Genomes chr22 dengan spike-in sintetis], jadi ditulis sebagai trade-off privasi–utilitas.
3. **Privasi keluaran (Lapis 2):** analisis kebocoran kueri berulang (probe, padding, *group testing*) dan LD pada data 1000G REAL; bukti Lapis 1 tidak menjamin Lapis 2.
4. **Biaya:** benchmark LAN **dan WAN** melawan baseline MP-SPDZ dengan fungsi identik. [FAKTA] Tidak satu pun dari tiga pembanding di §3 mengevaluasi WAN.
5. **(Opsional) Jaccard tingkat gen.** [FAKTA, SYNTHETIC spike-in di latar REAL] Pada desain PLA2G6 (4 lokus, 2 per kasus), rerata TPR uji (20 seed) dengan τ Youden
   **0,703–0,813** lintas tier/L (t = 1032193; terendah JPT L=8192, tertinggi ALL L=4096). [ANALISIS] Hanya 5/6 ≈ 83 % pasangan kasus berbagi ≥ 1 lokus tanam
   (1 dari 6 tidak berbagi lokus), sehingga TPR efektif pada FPR rendah terbatas; Jaccard tingkat gen dapat menutup celah ini.

**Kontras dengan MedCo F2 [ANALISIS]:** kebocoran ke penanya sama (Mode B juga membuka indeks pasien cocok; hanya Mode A yang menyembunyikannya).
Bedanya ada di pihak lain: di MedCo SPU melihat pola cocok deterministik dan investigator diasumsikan tidak berkolusi dengan SPU;
di J1 cloud tidak melihat rekam mana yang cocok (IND-CPA) dan model ancaman mencakup kolusi klinisi dengan cloud dan ≤ M−1 RS.

## 3. Tabel perbandingan

| | **J1 [USULAN]** | Zhou 2026 [FAKTA] | MedCo 2019 [FAKTA] | PatDiscover 2025 [FAKTA] |
|---|---|---|---|---|
| Fungsi | Ambang Jaccard antar-pasien, varian langka genotipe | t-test, ANOVA, SMD, meta-analisis | Seleksi kohort (predikat AND/OR), hitungan | Pasien serupa, atribut klinis (termasuk 3 penanda tumor) |
| Kunci | BFV multi-pihak 3-of-3 aditif | CKKS multi-pihak aditif | EC-ElGamal kolektif (Anytrust antar-SPU) | BFV/CKKS, satu *key manager* |
| Keluaran | 1 bit OR (Mode A) / bit per kandidat, indeks terbuka (Mode B) | Statistik uji (beberapa nilai antara dibuka) | Hitungan, DP opsional (F1) / pseudonim (F2) | Hasil per pasien per pohon kueri ke klien (bisa integer `SUM`) |
| Model ancaman / bukti | RS, cloud, MPC semi-honest + klinisi tak tepercaya pada nilai q; koalisi cloud + klinisi + ≤ M−1 RS; bukti simulasi | Semi-honest; tanpa definisi/bukti formal | SPU *honest-but-curious* + investigator *malicious-but-covert*; non-kolusi investigator–SPU; situs tepercaya; tanpa bukti simulasi sendiri | Semi-honest tanpa kolusi; tanpa bukti formal; kueri berulang hanya kualitatif |
| Validitas kueri | Ditegakkan di MPC | Tidak ada | Otorisasi/hak akses + anggaran DP opsional (F1); tanpa cek *well-formedness* | Tidak ada cek *well-formedness* |
| Jaringan | LAN + WAN vs MPC murni | LAN 1 Gbps | LAN 10 Gbps (3 SPU dasar, hingga 9–10 SPU); tanpa WAN | Satu server lokal (komunikasi lokal tak dibatasi); tanpa WAN |

Rujukan: Pennekamp dkk., PatDiscover, 2025 ACSAC Workshops, pp. 169–184, doi:10.1109/ACSACW69556.2025.00022. Pola Enc2Share: Mouchet dkk.,
PoPETs 2021(4), doi:10.2478/popets-2021-0071. Ancaman IND-CPA^D: Cheon dkk., CCS 2024, doi:10.1145/3658644.3690341; Checri dkk., CRYPTO 2024, doi:10.1007/978-3-031-68382-4_1.
Offset tanpa pembagian: Shimizu dkk., BMC Bioinformatics 2015, doi:10.1186/1471-2105-16-S18-S6 (klien tetap mendekripsi nilai offset asli di antara *dummy* acak).
Rilis keputusan 1 bit: Salem dkk., PoPETs 2019(1), doi:10.2478/popets-2019-0004; Pratapa & Essex, JISA 85, 2024, doi:10.1016/j.jisa.2024.103861.
Cek biner tanpa ZK di BFV: EdalatNejad dkk., PoPETs 2023(3), doi:10.56553/popets-2023-0091.

## 4. Risiko dan syarat

- **[ANALISIS] Semua pilar harus ada:** tanpa bukti simulasi, derivasi σ_flood, kebijakan di MPC, dan evaluasi WAN, J1 tinggal "aplikasi pola Zhou 2026 ke fungsi lain" — lemah.
  Bila waktu tidak cukup, yang bisa dikurangi adalah kedalaman salah satunya (lihat pertanyaan 2), bukan menghapusnya.
- **[FAKTA] Status sekarang:** implementasi J1 (protokol hibrida 3 RS) belum dimulai; pilihan pustaka (OpenFHE vs Lattigo) dan jalur perbandingan/t MPC belum diputuskan.
  Yang sudah ada: matriks pembawa 1000G chr22 REAL, uji kelayakan OpenFHE single-key dan uji aljabar serangan + cek biner (SYNTHETIC),
  uji kelayakan Paillier (SYNTHETIC), dan evaluasi plaintext (SYNTHETIC spike-in di latar REAL).
- **[ANALISIS] Beban vs jadwal:** draf C1 ditargetkan 29 Jan 2027, submit J1 ≤ Mar 2027 (±2 bulan sesudahnya). Bukti formal + implementasi MPC dishonest-majority
  + benchmark WAN dalam waktu itu sangat ketat. Parameter (n kemungkinan 16384, log2 q, t MPC ±52–60 bit) masih [PERLU VERIFIKASI] lewat pengukuran.
- **[ANALISIS] Mode B** tetap membuka indeks pasien cocok; ini harus ditulis jujur sebagai kebocoran yang diizinkan.

## 5. Pertanyaan untuk Sensei

1. Di lab keamanan informasi, apakah pilar security (F_SPQ + bukti simulasi koalisi + σ_flood untuk Q + kebijakan kueri di MPC) cukup sebagai kontribusi utama J1,
   mengingat arsitektur hibridanya sendiri sudah terbit?
2. Bila waktu sampai Mar 2027 tidak cukup untuk semuanya penuh, mana yang dipilih:
   (a) bukti formal lengkap + WAN emulasi (latensi/bandwidth disimulasikan di atas LAN);
   (b) evaluasi WAN lintas mesin nyata + sketsa bukti dulu; atau
   (c) menggeser jadwal J1 agar keduanya penuh?
3. Apakah Jaccard tingkat gen sebaiknya masuk J1 (menambah kontribusi fungsi), atau ditunda agar fokus tetap pada security?

---

## English summary (for Sensei)

Two published works narrow the novelty of J1. Zhou et al. (Bioinformatics 2026) already combine multiparty HE (OpenFHE) with MP-SPDZ via
HE-to-MPC conversion on multi-site genomic data and compare against pure MPC, but only for aggregate statistics, on LAN, without a formal proof.
MedCo (IEEE/ACM TCBB 2019) already has a collective key and a per-investigator privacy budget. So J1 cannot claim the hybrid architecture,
collective keys or query budgets as new. What remains, if fully delivered: (1) a Jaccard threshold over rare-variant vectors, released as one OR bit
for the whole cohort (Mode A, hides who matched) or one bit per candidate (Mode B, reveals matched indices); (2) formal security: an ideal functionality,
a simulation proof against cloud + clinician + up to M−1 hospitals, noise flooding derived for all decryption-to-shares calls, and query checks enforced inside MPC;
(3) leakage analysis of repeated queries on real 1000G data; (4) LAN and WAN benchmarks against pure MPC — none of the compared works tested WAN.
The risk is schedule: J1 is due by March 2027, about two months after the C1 draft, and its protocol is not implemented yet.
My questions: Is the security pillar enough for J1? If time is short, should full proofs with emulated WAN, real WAN with a proof sketch, or a later J1 date come first?
Should gene-level Jaccard enter J1 or be deferred?
