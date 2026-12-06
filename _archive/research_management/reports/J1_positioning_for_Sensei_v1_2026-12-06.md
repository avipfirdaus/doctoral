# Posisi J1 setelah Zhou dkk. 2026 dan MedCo 2019 — ringkasan untuk Sensei (v1, 2026-12-06)

> Dokumen kerja @avip. Label: **[FAKTA]** = tertulis di paper/hasil yang dirujuk; **[ANALISIS]** = penalaran saya; **[USULAN]** = rencana yang belum dikerjakan.
> Sumber: rencana proyek kanonik §2, §3C–§3D, §4 #10, §7 (2026-12-01 s/d 2026-12-06); `literature/notes/same_case_search_v2_2026-12-04.md` (§2c, §3a, §3c);
> `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (§2, §3c); `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/`.

## 1. Apa yang berubah

- **[FAKTA] Zhou dkk. 2026** (*Bioinformatics* 42(5), btag081, doi:10.1093/bioinformatics/btag081) sudah memakai HE multi-pihak di OpenFHE (CKKS, kunci rahasia dibagi aditif)
  + MP-SPDZ, dengan konversi HE→MPC untuk langkah non-linear, pada data genomik multi-situs, dan membandingkannya dengan pendekatan MPC murni.
  Fungsinya statistik agregat (t-test, ANOVA, SMD, meta-analisis): hanya 2–4 skalar agregat per uji yang dikonversi, evaluasi di LAN 1 Gbps,
  tanpa definisi keamanan formal, bukti simulasi, parameter *noise flooding*, atau cek validitas kueri (teks utama + suplemen Alg. 1–4; catatan literatur 2026-12-04).
- **[FAKTA] MedCo 2019** (Raisaro dkk., IEEE/ACM TCBB 16(4):1328–1341, doi:10.1109/TCBB.2018.2854776) sudah punya kunci kolektif tanpa *key manager* tunggal
  (EC-ElGamal aditif), DP dengan anggaran privasi per investigator, dan eksplorasi kohort klinis-genomik 3 situs. Keluarannya hitungan (F1, ber-DP)
  atau pseudonim pasien yang memenuhi kriteria (F2, tanpa DP); pencocokan deterministik di tiap situs; investigator diasumsikan tidak berkolusi dengan situs.
- **[ANALISIS] Akibatnya**, klaim "arsitektur hibrida HE+MPC", "OpenFHE + MP-SPDZ", "hibrida vs MPC murni pada genomik", "kunci kolektif multi-RS",
  dan "anggaran kueri per peneliti" **tidak bisa** lagi menjadi kontribusi J1. Saya tidak akan menulis kata "pertama" di naskah.

## 2. Pembeda J1 yang tersisa [USULAN; sah hanya bila semuanya ada di naskah]

1. **Fungsi:** uji ambang Jaccard 1 bit per pasien atas vektor pembawa varian langka (BFV eksak depth 1, ct×ct kueri × rekam),
   dengan N+1+k konversi HE→MPC per kueri (N skor, |q|, k cek biner), bukan 2–4 skalar agregat; keluaran Mode A (1 bit OR) atau Mode B (bit per kandidat).
2. **Pilar security formal (Lapis 1):** fungsionalitas ideal reaktif F_SPQ; bukti simulasi untuk koalisi terbesar *cloud + klinisi + ≤ M−1 RS*
   (MPC *dishonest-majority*); σ_flood diturunkan untuk Q = B(N+1+k) pemanggilan Enc2Share (bukan disalin "2^40σ"), dengan masking aditif seragam
   atas seluruh R_t; kebijakan kueri (hitung ulang |q|, cek biner dengan koin publik komite, w_min ≤ |q| ≤ w_max, τ ≥ τ_min, anggaran B) **ditegakkan di MPC**.
3. **Privasi keluaran (Lapis 2):** analisis kebocoran kueri berulang (probe, padding, *group testing*) dan LD pada data 1000G REAL; bukti Lapis 1 tidak menjamin Lapis 2.
4. **Biaya:** benchmark LAN **dan WAN** melawan baseline MP-SPDZ dengan fungsi identik.
5. **(Opsional) Jaccard tingkat gen.** [FAKTA, SYNTHETIC spike-in di latar REAL] Pada desain PLA2G6 (4 lokus, 2 per kasus), TPR uji dengan τ Youden
   0,746–0,813 lintas tier/L (t = 1032193). [ANALISIS] Plafonnya 5/6 ≈ 0,83 karena 1 dari 6 pasangan kasus tidak berbagi lokus; tingkat gen bisa menutup ini.

**Kontras dengan MedCo F2 [ANALISIS]:** kebocoran ke penanya sama (Mode B juga membuka indeks pasien cocok; hanya Mode A yang menyembunyikannya).
Bedanya ada di pihak lain: di MedCo situs melihat pola cocok deterministik dan investigator diasumsikan tidak berkolusi;
di J1 cloud tidak melihat rekam mana yang cocok (IND-CPA) dan model ancaman mencakup kolusi klinisi dengan cloud dan ≤ M−1 RS.

## 3. Tabel perbandingan

| | **J1 [USULAN]** | Zhou 2026 [FAKTA] | MedCo 2019 [FAKTA] | PatDiscover 2025 [FAKTA] |
|---|---|---|---|---|
| Fungsi | Ambang Jaccard antar-pasien, varian langka genotipe | t-test, ANOVA, SMD, meta-analisis | Seleksi kohort (predikat AND/OR), hitungan | Pasien serupa, atribut klinis (termasuk 3 penanda tumor) |
| Kunci | BFV multi-pihak 3-of-3 aditif | CKKS multi-pihak aditif | EC-ElGamal kolektif (Anytrust) | Satu *key manager* |
| Keluaran | 1 bit (Mode A) / bit per kandidat (Mode B) | Statistik uji (beberapa nilai antara dibuka) | Hitungan ber-DP (F1) / pseudonim (F2) | Hasil per pasien per pohon kueri ke klien (bisa integer `SUM`) |
| Model ancaman / bukti | Semi-honest, koalisi cloud + klinisi + ≤ M−1 RS; bukti simulasi | Semi-honest; tanpa definisi/bukti formal | HBC situs + investigator *malicious-but-covert*; non-kolusi investigator–situs | Semi-honest tanpa kolusi; kueri berulang hanya kualitatif |
| Validitas kueri | Ditegakkan di MPC | Tidak ada | ACL + anggaran DP (F1) | Tidak ada cek *well-formedness* |
| Jaringan | LAN + WAN vs MPC murni | LAN 1 Gbps | 3 situs, LAN + WAN | [PERLU VERIFIKASI] |

Rujukan: Pennekamp dkk., PatDiscover, 2025 ACSAC Workshops, pp. 169–184, doi:10.1109/ACSACW69556.2025.00022. Pola Enc2Share: Mouchet dkk.,
PoPETs 2021(4), doi:10.2478/popets-2021-0071. Ancaman IND-CPA^D: Cheon dkk., CCS 2024, doi:10.1145/3658644.3690341; Checri dkk., CRYPTO 2024, doi:10.1007/978-3-031-68382-4_1.
Offset tanpa pembagian dan rilis tanda: Shimizu dkk., BMC Bioinformatics 2015, doi:10.1186/1471-2105-16-S18-S6; cek biner tanpa ZK di BFV: EdalatNejad dkk., PoPETs 2023, doi:10.56553/popets-2023-0091.

## 4. Risiko dan syarat

- **[ANALISIS] Semua-atau-tidak:** tanpa bukti simulasi, derivasi σ_flood, kebijakan di MPC, dan WAN, J1 tinggal "aplikasi pola Zhou 2026 ke fungsi lain" — lemah.
- **[FAKTA] Status sekarang:** implementasi J1 (protokol hibrida 3 RS) belum dimulai; pilihan pustaka (OpenFHE vs Lattigo) dan jalur perbandingan/t MPC belum diputuskan.
  Yang sudah ada: uji kelayakan OpenFHE single-key (SYNTHETIC) dan evaluasi plaintext (SYNTHETIC spike-in di latar REAL).
- **[ANALISIS] Beban vs jadwal:** draf C1 ditargetkan 29 Jan 2027, submit J1 ≤ Mar 2027. Bukti formal + implementasi MPC dishonest-majority + benchmark WAN
  dalam ±2 bulan setelah C1 sangat ketat. Parameter (n kemungkinan 16384, log2 q, t MPC ±52–60 bit) masih [PERLU VERIFIKASI] lewat pengukuran.
- **[ANALISIS] Mode B** tetap membuka indeks pasien cocok; ini harus ditulis jujur sebagai kebocoran yang diizinkan.

## 5. Pertanyaan untuk Sensei

1. Di lab keamanan informasi, apakah pilar security (F_SPQ + bukti simulasi koalisi + σ_flood untuk Q + kebijakan kueri di MPC) cukup sebagai kontribusi utama J1,
   mengingat arsitektur hibridanya sendiri sudah terbit?
2. Bila waktu tidak cukup untuk semuanya, mana yang didahulukan: **bukti formal lengkap** atau **benchmark WAN** vs MPC murni?
3. Apakah Jaccard tingkat gen sebaiknya masuk J1 (menambah kontribusi fungsi), atau ditunda agar fokus tetap pada security?

---

## English summary (for Sensei)

Two published works narrow the novelty of J1. Zhou et al. (Bioinformatics 2026) already combine multiparty HE (OpenFHE) with MP-SPDZ via
HE-to-MPC conversion on multi-site genomic data and compare against pure MPC, but only for aggregate statistics, on LAN, without a formal proof.
MedCo (IEEE/ACM TCBB 2019) already has a collective key and a per-investigator privacy budget. So J1 cannot claim the hybrid architecture,
collective keys or query budgets as new. What remains, if fully delivered: (1) a 1-bit Jaccard threshold per patient over rare-variant vectors;
(2) formal security: an ideal functionality, a simulation proof against cloud + clinician + up to M−1 hospitals, noise flooding derived for
all decryption-to-shares calls, and query-policy checks enforced inside MPC; (3) leakage analysis of repeated queries on real 1000G data;
(4) LAN and WAN benchmarks against pure MPC. The main risk is schedule: the J1 protocol is not implemented yet.
Is the security pillar enough for J1, and should formal proof or WAN evaluation come first?
