# REV23b — Cek Ulang Revisi Pencarian Literatur Kasus Sama (LIT3 v2), 2026-12-04

> **Yang direview:** `literature/notes/same_case_search_v2_2026-12-04.md` (ditulis thread Claude `LIT3b`, 219 baris; merevisi `_archive/literature/notes/same_case_search_v1_2026-12-02.md`).
> **Review sebelumnya:** `internal_review/reviews/review_LIT3_same_case_v1_2026-12-04.md` (REV23: *TERIMA DENGAN REVISI*, 0 Kritis, 5 Mayor `M1–M5`, 6 Minor `m1–m6`).
> **Reviewer:** thread review independen Antigravity (`REV23b recheck LIT3 v2`), read-only di seluruh repositori kecuali satu berkas keluaran ini. Tidak ada commit/push.
> **Tanggal akses & verifikasi semua sumber:** **2026-12-04** via `https://api.crossref.org/works/<DOI>`, Europe PMC REST API (`https://www.ebi.ac.uk/europepmc/webservices/rest/...`), NCBI E-utilities PMC (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi`), Infoscience EPFL (PDF penerbit IEEE 14 hlm. untuk MedCo 2019), dan PDF penulis RWTH (PatDiscover 2025). Setiap DOI di bawah ini telah diverifikasi langsung via Crossref pada **2026-12-04**.

---

## Putusan: **TERIMA** *(dengan 1 catatan pembingkaian strategis J1 dan 3 catatan minor — tidak memblokir pemakaian, tidak mewajibkan iterasi v3)*

**Ringkasan eksekutif:**
- **Seluruh 11 temuan REV23 (`M1–M5`, `m1–m6`) berstatus `TERTUTUP`** (`0 SEBAGIAN`, `0 TERBUKA`). Revisi `LIT3b` dikerjakan sangat teliti, jujur dalam atribusi kedalaman baca, dan bahkan melampaui brief dengan membaca teks penuh **MedCo (2019)** serta teks utama **Zhou dkk. (2026)** sehingga menangkap tumpukan perangkat `OpenFHE MHE + MP-SPDZ + HE2MPC` milik Zhou 2026.
- **Kedua penolakan/koreksi penulis di §0 adalah BENAR (diterima):**
  - **(a)** Tipe `Boolean` PatDiscover memang **BFV depth 1** (Tabel 4 PDF penulis), sehingga kontras *"depth 1 vs depth 16–21"* hanya berlaku untuk tipe perbandingan/uji ambang (`Enum/Range/Distance`), bukan PatDiscover secara umum.
  - **(b)** Komparasi BFV vs HE aditif (Paillier/OU) memang dilarang diklaim baru oleh `CLAUDE.md` §7 (`2026-11-27`; EdalatNejad 2023 Fig. 8; Titus 2018), sehingga penempatannya sebagai **ruang lingkup** C1 (bukan pembeda kebaruan) lebih aman dan tepat.
- **Disiplin DOI sempurna:** 15 DOI sampel acak (`seed=20261204`) + 2 DOI sumber Jepang tambahan (**17/17 DOI §2c–§2e**) dan 2 DOI pembanding (`AnoniMME`, `EdalatNejad`) seluruhnya **COCOK 100%** dengan Crossref (ditambah konfirmasi volume/halaman `#48` di Europe PMC). Nol DOI rusak atau karangan.
- **Audit 7 baris baru §3a dan penilaian atas Zhou 2026 (poin inti):**
  - Seluruh **7 baris baru di §3a (baris 148–154)** **BENAR/TEPAT** sebagai pagar anti-*overclaim*, termasuk **baris 149** yang melarang klaim generik *"MHE OpenFHE + MP-SPDZ + konversi HE↔MPC + perbandingan vs MPC murni pada genomik"* karena memang ditutup oleh **Zhou dkk. (2026)**.
  - Namun kalimat di **§3c baris 199** (*"Pembeda J1 hanya fungsi (pencarian pasien dengan ambang, bukan statistik agregat) dan analisis kebocoran kueri berulang — bukan arsitektur hibrida itu sendiri"*) dinilai **SEDIKIT TERLALU KETAT** terhadap pilar *security* protokol J1 (`security_refocus_proposal_v7_2026-12-01.md` §3c). Pembacaan kami atas **teks utama DAN suplemen penuh Zhou 2026** (`btag081_supplementary_data.pdf`, 5 hlm., Algoritma 1–4) memastikan bahwa Zhou 2026 hanya memakai CKKS aproksimasi (`ct×pt` + `HSquare`), mengonversi hanya **2–4 skalar agregat** (tidak memakai `MPC2HE`, Alg. 4 murni MPC), dievaluasi di **LAN 1 Gbps saja**, dan memiliki **0 definisi keamanan formal, 0 bukti simulasi, 0 derivasi *noise flooding* IND-CPA$^D$, 0 penegakan kebijakan validitas kueri, serta 0 analisis koalisi `cloud + klinisi + ≤ M−1 RS`**.
- **Temuan baru REV23b:** 0 Kritis, 1 Pembingkaian Strategis (non-pemblokir, `N1`), 3 Minor (`N2–N4`), yang dapat langsung diterapkan saat pemutakhiran `CLAUDE.md` §4/#10 dan penulisan naskah C1/J1.

---

## A. Penilaian Dua Penolakan / Koreksi Penulis (§0)

| Butir | Pernyataan Penulis di §0 (`same_case_search_v2_2026-12-04.md`) | Putusan Reviewer | Bukti Primer (Dicek 2026-12-04) |
|---|---|---|---|
| **(a)** | Kontras *"C1 depth 1 vs PatDiscover depth 16–21"* tidak boleh ditulis umum, karena tipe **Boolean** PatDiscover juga BFV **depth 1** (baris 25). | **BENAR (diterima)** | Diverifikasi langsung pada PDF penuh PatDiscover (`2025_pennekamp_patdiscover-privacy-preserving-discoverability.pdf`, **Tabel 4**): baris `Boolean` (`BFV`) memiliki `2` perkalian `ct×ct` dan **`Multiplicative Depth = 1`**. Yang ber-depth dalam hanyalah `Enum Precise` (`depth 16`), `Range Precise` (`depth 21`, `551` mult), `Distance Precise` (`depth 21`, `278` mult), dan CKKS aproksimasi (`depth 13 / 18 / 25`). Kontras yang tepat adalah *"BFV depth 1 C1 (evaluasi offset $Z_i$ saja, tanpa uji tanda di HE) vs uji ambang/perbandingan homomorfik PatDiscover (BFV depth 16–21; CKKS depth 13–25)"*. |
| **(b)** | Komparasi empiris BFV vs Paillier/OU tidak dijadikan *pembeda* C1, karena `CLAUDE.md` §7 (`2026-11-27`) melarangnya diklaim baru; ditulis sebagai **ruang lingkup** C1 (baris 28, 192–193). | **BENAR (diterima)** *(dengan catatan cakupan empiris)* | Diverifikasi pada `CLAUDE.md` §7 (`2026-11-27`, baris 415) dan `security_refocus_proposal_v7_2026-12-01.md` §3e Tabel A (baris 415): EdalatNejad dkk. (*PoPETs* 2023 Fig. 8, `doi:10.56553/popets-2023-0091`) dan Titus dkk. (2018) sudah membandingkan BFV vs HE aditif. Menulisnya sebagai **ruang lingkup** C1 (sesuai Q30 / G-z Opsi 1) alih-alih pembeda kebaruan lebih tahan kritik reviewer. Catatan: kualifikasi empiris sempit (*keamanan 128-bit setara untuk ambang Jaccard tanpa pembagian pada 1000G*, REV14 M2) tetap dapat disebutkan sebagai cakupan evaluasi — sudah diakomodasi baik di baris 192–193. |

---

## B. Status Pelacakan Seluruh Temuan REV23 (`M1–M5`, `m1–m6`)

| ID REV23 | Ringkasan Temuan Awal | Status REV23b | Bukti Lokasi di `v2` & Catatan Verifikasi |
|---|---|---|---|
| **M1** | Fakta teknis PatDiscover (#1): CKKS tanpa *scheme switching*; CKKS→FHEW alternatif presisi yang dibuang; BFV Iliashenko–Zucca; `SUM` integer; 3 penanda tumor; data sintetis | **TERTUTUP** | Baris 25, 42, 59. Semua detail teknis tepat sesuai §4.2–§4.4, §5.2, Tabel 4, dan Lamp. B PatDiscover. Koreksi Boolean depth 1 valid (Bagian A). |
| **M2** | PatDiscover §5.4 + Lampiran C (*frequency attacks* + *rate-limiting* opsional, klien jahat di luar $[0,1]$, kolusi Server+Klien); tutup tugas baca §5.4 | **TERTUTUP** | Baris 26, 59, 197, 206. Ketiga poin masuk lengkap; tugas baca §5.4 ditutup eksplisit di baris 206. |
| **M3** | Paper kunci terlewat (MedCo 2019, Zhou 2026, Drynx, Yuan 2017, BLOOM, COLLAGENE, FedPSS, Shen 2026, sumber Jepang, MME) | **TERTUTUP** | Baris 27, 43–45, 91–134, 148–154. Semua 26 entri baru (`#25–#50`) ditambahkan + teks penuh MedCo & teks utama Zhou 2026 dibaca sendiri oleh `LIT3b`. |
| **M4** | Hapus `"PhenoPriv"`; kebocoran lengkap C1 ($c_i$, $\|\mathbf{q}\|$, *zero-row peeling*); sinkron Q30/G-z, EdalatNejad, Shimizu; Mode A vs B; MedCo di pembeda J1 | **TERTUTUP** | Baris 28, 46, 60, 159–161, 169–170, 191–201. `"PhenoPriv"` bersih (0 kemunculan); seluruh kebocoran C1 ditulis jujur; Mode A vs Mode B dipisah; larangan §7 disinkronkan; penolakan (b) diterima. *(Catatan minor terpisah di `N2`: EdalatNejad 2023 belum masuk baris 188 "Wajib dikutip C1".)* |
| **M5** | Koreksi teks penuh `#6` Akgün 2022, `#7` Lee 2018, `#9` Dervishi 2022, dan `#2` Jagadeesh 2019 | **TERTUTUP** | Baris 29, 60, 64, 65, 67. Kutipan §3.6 `#6`, jarak Hamming + CSP `#7`, non-HE/non-MPC + hlm. `395–404` `#9`, dan matriks $S_{\text{filtered}}$ $n\times n$ ($\tau=1/4, \rho=4, O(n^2)$) `#2` seluruhnya akurat. |
| **m1** | PRISM 2025 (FHE) di baris klaim MPC/TEE | **TERTUTUP** | Baris 30, 146 diubah menjadi `"Pertama memakai FHE, MPC, atau TEE..."`. |
| **m2** | Nuansa bioETH-Beacon `#15` (TFHE fhEVM, 4/13 jalur, bukan DP formal, KMS threshold) + MedCo/Raisaro 2018 di §3a | **TERTUTUP** | Baris 31, 73, 157 seluruhnya akurat. |
| **m3** | Metadata `#21` (`43(6):782–790`), `#3` (cetak 2021), `#16` (cetak 2026), HElix (`10.1109/iccd65941.2025.00008`) | **TERTUTUP** | Baris 32, 61, 74, 79, 88 seluruhnya terverifikasi dan lengkap. |
| **m4** | Pra-kueri EHR lokal pada `#4` Zhao 2019 | **TERTUTUP** | Baris 33, 62 ditambahkan dengan atribusi jujur `(abstrak Springer, menurut v1 dan REV23)`. |
| **m5** | Status baca `#24` Zhu 2021 (`tp arXiv v2`) | **TERTUTUP** | Baris 34, 82 diperbarui jujur menjadi `tp (oleh REV23, arXiv v2); LIT3b tidak membaca ulang`. |
| **m6** | Efek hilir `CLAUDE.md` §4 #10 | **TERTUTUP** | Baris 35: benar tidak mengubah `CLAUDE.md` (sesuai batas brief); diserahkan ke koordinator/`@avip`. |

---

## C. Verifikasi Acak DOI Paper Baru (§2c–§2e) via Crossref (2026-12-04)

Untuk memenuhi syarat pengecekan acak minimal 10 DOI dari `#25–#50`, kami menarik sampel acak **15 DOI** (`seed=20261204`, memastikan `#25` MedCo dan `#26` Zhou 2026 ikut tercakup), ditambah **2 DOI sumber Jepang** yang dibaca teks penuh (`#34`, `#42`) — total **17/26 DOI baru (65%)** diverifikasi langsung ke `https://api.crossref.org/works/<DOI>` pada **2026-12-04** (plus pengecekan Europe PMC untuk `#48`, serta Crossref untuk `AnoniMME` dan `EdalatNejad`).

| # | DOI di `LIT3 v2` | Sumber Cek (2026-12-04) | Metadata Terverifikasi (Tahun, Venue, Vol/Hlm, Jumlah Penulis, Judul Ringkas) | Hasil |
|---|---|---|---|---|
| **25** | `10.1109/tcbb.2018.2854776` | Crossref + PDF EPFL | 2019, *IEEE/ACM TCBB* 16(4):1328–1341, 9 penulis (Raisaro…Hubaux), *MedCo: Enabling Secure and Privacy-Preserving Exploration…* | **COCOK** |
| **26** | `10.1093/bioinformatics/btag081` | Crossref + PMC13157224 | 2026 (20 Feb), *Bioinformatics* 42(5):btag081, 22 penulis (Zhou…Aung), *Secure bioinformatics: privacy-preserving federated analytics…* | **COCOK** |
| **27** | `10.1109/tifs.2020.2976612` | Crossref | 2020, *IEEE TIFS* 15:3035–3050, 4 penulis (Froelicher…Hubaux), *Drynx: Decentralized, Secure, Verifiable System…* | **COCOK** |
| **28** | `10.1016/j.jbi.2016.12.008` | Crossref | 2017, *J. Biomed. Inform.* 66:42–51, 7 penulis (Yuan…Bian), *Towards a privacy preserving cohort discovery framework…* | **COCOK** |
| **30** | `10.1186/s13059-023-03039-z` | Crossref | 2023, *Genome Biology* 24(1):204, 6 penulis (Li…Harmanci), *COLLAGENE enables privacy-aware federated…* | **COCOK** |
| **31** | `10.1016/j.mlwa.2026.100935` | Crossref | 2026, *Mach. Learn. Appl.* 25:100935, 1 penulis (Tanhaei), *FedPSS: Privacy-governed federated patient-record similarity…* | **COCOK** |
| **33** | `10.1038/ejhg.2017.106` | Crossref | 2017, *Eur. J. Hum. Genet.* 25(9):1025–1028, 8 penulis (Adachi…Suematsu), *Japan’s initiative on rare and undiagnosed diseases (IRUD)…* | **COCOK** |
| **34** | `10.31662/jmaj.2021-0003` | Crossref + PMC8119020 | 2021, *JMA Journal* 4(2):112–118 (penulis kosong di Crossref; terkonfirmasi Takahashi & Mizusawa di PMC8119020), *Initiative on Rare and Undiagnosed Disease in Japan* | **COCOK** |
| **35** | `10.1038/s10038-022-01025-0` | Crossref + PMC9402437 | 2022, *J. Hum. Genet.* 67(9):505–513, 79 penulis (Takahashi…Mizusawa), *Six years’ accomplishment of the Initiative on Rare…* | **COCOK** |
| **36** | `10.1038/s41439-019-0084-4` | Crossref + PMC6897987 | 2019, *Hum. Genome Var.* 6(1):53, 11 penulis (Kamada…Okuno), *MGeND: an integrated database for Japanese clinical and genomic…* | **COCOK** |
| **40** | `10.1109/bigdata.2016.7841085` | Crossref | 2016, *2016 IEEE Int. Conf. Big Data*, pp. 3989–3991, 4 penulis (Ishimaki…Yamana), *Privacy-preserving string search for genome sequences…* | **COCOK** |
| **41** | `10.1109/tcbb.2018.2814039` | Crossref | 2019, *IEEE/ACM TCBB* 16(5):1675–1684, 4 penulis (Sudo…Shimizu), *Secure Wavelet Matrix: Alphabet-Friendly…* | **COCOK** |
| **42** | `10.1186/s13015-022-00211-1` | Crossref + PMC9040336 | 2022, *Algorithms Mol. Biol.* 17(1):9, 3 penulis (Nakagawa, Ohata, Shimizu), *Efficient privacy-preserving variable-length substring match…* | **COCOK** |
| **45** | `10.1038/s41746-024-01293-4` | Crossref | 2024, *npj Digital Medicine* 7(1):280, 14 penulis (Ballhausen…Marschner), *Privacy-friendly evaluation of patient data with secure multiparty…* | **COCOK** |
| **46** | `10.1016/j.jbi.2025.104920` | Crossref | 2025, *J. Biomed. Inform.* 171:104920, 4 penulis (Mağara…Akgün), *Accelerating probabilistic privacy-preserving medical record linkage…* | **COCOK** |
| **47** | `10.1038/s41467-025-66771-z` | Crossref | 2025, *Nature Communications* 16(1):11030, 5 penulis (Swaminathan…Akgün), *PP-GWAS: Privacy Preserving Multi-Site…* | **COCOK** |
| **48** | `10.1002/humu.24373` | Crossref + Europe PMC | 2022, *Human Mutation* **43(6):659–667** (vol/hlm terkonfirmasi di Europe PMC, `PMID 35537081`, `PMC9133175`; Crossref kosong), 4 penulis (Boycott…Rehm) | **COCOK** |
| *ref* | `10.1093/bioinformatics/bty269` | Crossref | 2018, *Bioinformatics* 34(13):i160–i168, 2 penulis (Oprisanu, De Cristofaro), *AnoniMME…* (baris 134) | **COCOK** |
| *ref* | `10.56553/popets-2023-0091` | Crossref | 2023, *PoPETs* 2023(3):446–468, 4 penulis (EdalatNejad…Troncoso), *Private Collection Matching Protocols* (baris 160) | **COCOK** |

---

## D. Audit Isi Teks Penuh: MedCo (2019), Zhou dkk. (2026), dan 4 Sumber Jepang

### D.1 MedCo — Raisaro dkk. (*IEEE/ACM TCBB* 2019, `doi:10.1109/tcbb.2018.2854776`)
- **Sumber yang dibaca:** PDF penerbit penuh 14 halaman (`08410926.pdf`, Infoscience EPFL, `https://infoscience.epfl.ch/bitstreams/2b49c671-d9e6-45cb-9b5d-532503c95667/download`, diakses 2026-12-04).
- **Kesesuaian dengan baris 95 `LIT3 v2`:** **Sangat akurat.** Setiap kolom di baris 95 terkonfirmasi langsung: EC-ElGamal aditif dengan kunci publik kolektif $K = \sum K_i$ (tanpa *key manager* tunggal), *Distributed Deterministic Re-Encryption* (DDR, §5.5), *Distributed Verifiable Shuffling* (DVS), *Distributed Key Switching* (DKS) ke kunci investigator $K_I$, derau Laplacian homomorfik ($\Delta f = 1$, skala $\Delta f/\epsilon_q$) dengan anggaran privasi $\epsilon_I - \epsilon_q > 0$ (§5.4 hlm. 1333–1334), data TCGA onkologi dalam skema bintang i2b2 (3 situs simulasi, 8.000 pasien + *dummy flattening* 3,6×), SPU *honest-but-curious* (Anytrust $\ge 1$ SPU jujur), investigator *malicious-but-covert*, dan asumsi **non-kolusi investigator–SPU** (§4.2 hlm. 1331).
- **Detail keamanan tambahan dari teks penuh (penting untuk kontras J1, lihat `N3`):**
  1. **Pola akses deterministik di SPU (§5.4 Langkah 3, hlm. 1333 & §7, hlm. 1336):** Setiap SPU menyaring pasien (nyata + *dummy*) secara lokal dalam SQL terhadap ciphertext konsep **deterministik**. Pada *base MedCo*, §7 mengakui SPU *honest-but-curious* dapat menautkan konsep ontologi antar-kueri dari waktu ke waktu (mitigasi `MedCo+` menuntut re-enkripsi seluruh tabel *fact* per kueri). Sebaliknya, pada J1, cloud yang menghitung `ct×ct` di BFV tidak pernah melihat pola baris yang cocok (IND-CPA).
  2. **F2 tidak ber-DP dan tanpa MPC:** Pada F2 (*Cohort Selection*, §5.4 hlm. 1333–1334), SPU mengembalikan daftar pseudonim yang lolos filter deterministik beserta flag biner *dummy* terenkripsi; setelah DKS, investigator mendekripsi flag dan membuang *dummy* (`flag = 0`). Anggaran DP $\epsilon_I$ hanya melindungi F1 (`COUNT`), bukan F2.
  3. **Batas kolusi lebih lemah daripada J1:** MedCo §4.2 secara eksplisit mensyaratkan **investigator tidak berkolusi dengan SPU mana pun**. Pada desain J1 (`security_refocus_proposal_v7_2026-12-01.md` §3c, baris 355), koalisi terbesar yang ditahan adalah **`cloud + klinisi + ≤ M−1 RS`** selama $\ge 1$ RS jujur.
  4. **Keterbatasan primitif:** EC-ElGamal aditif tidak dapat menghitung perkalian `ct×ct` untuk hasil kali dalam vektor pembawa varian langka $\langle \mathbf{q}, \mathbf{x}_i \rangle$ ($L \in \{4096, 8192\}$) maupun offset Jaccard tanpa pembagian.

### D.2 Zhou dkk. (*Bioinformatics* 2026, `doi:10.1093/bioinformatics/btag081`) — Teks Utama **dan** Suplemen Penuh
- **Sumber yang dibaca (diakses 2026-12-04):**
  1. XML teks utama penuh `PMC13157224` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC13157224&retmode=xml`);
  2. **PDF Suplemen penuh 5 halaman** `btag081_supplementary_data.pdf` (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13157224/supplementaryFiles?includeInlineImage=false`) — mencakup persamaan plaintext ANOVA/Welch, **Algoritma 1–4** (hlm. 3–4), dan **Tabel 1–2** akurasi ANOVA/t-test (hlm. 5).
- **Kesesuaian dengan baris 96 `LIT3 v2`:** Deskripsi teks utama di baris 96 **akurat** (OpenFHE MHE CKKS $N=32.768$, $\log Q=730$, $\log\Delta=40$, 128-bit; MP-SPDZ `SPDZ2K` semi-honest 40-bit statistik; `HE2MPC` merujuk Mouchet 2021; PSI; Welch t-test, ANOVA, SMD, meta-analisis pada SingHEART & ATTRaCT; perbandingan vs MPC murni di Fig. 7 pada 1000G PGS000192 $N \in \{1075, 1526, 3202\}$).
- **Temuan krusial baru dari pembacaan suplemen penuh (`btag081_supplementary_data.pdf`, menutup tugas terbuka baris 204 `LIT3 v2`):**
  1. **Jumlah algoritma:** Suplemen memuat **4 algoritma** — bukan hanya *"Algoritma 1–2"* seperti tertulis di baris 96 & 204 `LIT3 v2` — yakni **Alg. 1** (ANOVA), **Alg. 2** (Welch t-test), **Alg. 3** (SMD Hedges' *g*), dan **Alg. 4** (Meta-analisis *fixed-effect*).
  2. **Skala konversi `HE2MPC` hanya 2–4 skalar agregat (bukan $N$ skor pasien) dan `MPC2HE` tidak pernah dipanggil:**
     - Alg. 1 (ANOVA): hanya **2 skalar** ($\llbracket s^2_{\text{between}}\rrbracket, \llbracket s^2_{\text{within}}\rrbracket$) dikonversi via `HE2MPC` → 1 `MDiv` → `MLookup` → `Reveal p`.
     - Alg. 2 (Welch t-test): hanya **4 skalar** ($\llbracket t^2_{\text{nu}}\rrbracket, \llbracket t^2_{\text{de}}\rrbracket, \llbracket \nu_{\text{nu}}\rrbracket, \llbracket \nu_{\text{de}}\rrbracket$) → 2 `MDiv` → **`Reveal ν`** (derajat bebas dibuka plaintext sebelum `MLookup`) → `Reveal p`.
     - Alg. 3 (SMD): hanya **2 skalar** ($\llbracket d^2\rrbracket, \llbracket s^2\rrbracket$) → 1 `MDiv` → **`Reveal g²`** → Client 2 menghitung koreksi bias $g$ dan varians $s_g^2$ secara plaintext (baris 18–23).
     - Alg. 4 (Meta-analisis): **tidak memakai HE atau `HE2MPC` sama sekali** (murni penjumlahan/perkalian MPC atas skalar studi, lalu `Reveal W` dan `Reveal ĝ`).
  3. **Tidak ada `ct×ct` dua-sisi terenkripsi:** Pada Alg. 1–3, Client 1 mengenkripsi vektor fenotipe $\llbracket \mathbf{x} \rrbracket$, sedangkan indikator grup $c^{(k)}$ dan $n_k$ di Client 2 adalah **plaintext** (`HMult(⟦x⟧, c^(k)/n_k)` + `HSquare` berjenjang hingga pangkat 4 di Alg. 2 baris 14).
  4. **Ketiadaan penuh pilar keamanan formal (baik di teks utama maupun di seluruh 5 halaman suplemen):**
     - **0 definisi fungsionalitas ideal** dan **0 bukti simulasi** (hanya satu kalimat *"Conversion is done between the two forms of computation without loss of security"* di teks utama, tanpa merinci protokol `HE2MPC` atau asumsi kolusi).
     - **0 pembahasan atau derivasi *noise flooding* / smudging IND-CPA$^D$** (padahal CKKS MHE→MPC rentan terhadap serangan IND-CPA$^D$ bila derau dekripsi parsial tidak disamarkan secara ketat).
     - **0 cek validitas masukan / klien jahat** dan **0 analisis kebocoran kueri berulang / inferensi keanggotaan** (hanya satu paragraf Diskusi menolak DP karena menurunkan akurasi).
     - **0 eksperimen WAN:** Bagian *Experimental settings* menyatakan lingkungan uji adalah **LAN 1 Gbps** (dua CPU Xeon 8368Q 38-core, 512 GB RAM). Suplemen juga **tidak** memuat tabel angka runtime MPC murni maupun bagian model ancaman tambahan (perbandingan MPC murni hanya di Fig. 7 teks utama). *(Catatan kecil inkonsistensi internal paper Zhou 2026 sendiri: teks skalabilitas menyebut 3 pihak × 32.000 = 96.000 sampel di paragraf pertama lalu 6 × 32.000 = 192.000 sampel di paragraf kedua dan keterangan Fig. 8.)*

### D.3 Sumber Jepang (`#34` IRUD 2021, `#35` IRUD 2022, `#36` MGeND 2019, `#42` Nakagawa 2022)
- **Sumber yang dibaca (4 teks penuh XML PMC, diakses 2026-12-04):**
  1. **#34 Takahashi & Mizusawa (2021, `PMC8119020`, `doi:10.31662/jmaj.2021-0003`) & #35 Takahashi dkk. (2022, `PMC9402437`, `doi:10.1038/s10038-022-01025-0`):** Terkonfirmasi cocok dengan baris 111–112 `LIT3 v2`. IRUD-DC mengoperasikan **IRUD Exchange** (berbasis Patient Archive + HPO, terhubung ke Matchmaker Exchange) dengan pengamanan operasional murni (jaringan **VPN khusus**, persetujuan *Central Ethics Committee*, dan pseudonimisasi ID — **nol HE/MPC/TEE**). Angka nyata di `PMC9402437` sangat kuat sebagai motivasi klinis Jepang di J1: per Maret 2021 terdapat **6.301 silsilah (18.136 individu)** di IRUD dan **>5.300–5.600 silsilah** terdaftar di IRUD Exchange (termasuk **313 silsilah N-of-1** yang menunggu kecocokan gen kandidat), namun **hanya 62 silsilah** yang dibagikan secara internasional melalui MME.
  2. **#36 Kamada dkk. (2019, `PMC6897987`, `doi:10.1038/s41439-019-0084-4`):** Terkonfirmasi cocok dengan baris 113 `LIT3 v2`. MGeND menghimpun varian klinis Jepang pada 5 bidang penyakit, termasuk **2.711 varian penyakit langka/intractable** (1.920 terbit publik per Feb 2019), dalam repositori terpusat tanpa enkripsi komputasi.
  3. **#42 Nakagawa, Ohata & Shimizu (2022, `PMC9040336`, `doi:10.1186/s13015-022-00211-1`):** Terkonfirmasi cocok dengan baris 119 `LIT3 v2` (pencarian *variable-length substring* atas FM-index dengan *secret sharing*, bukan kemiripan Jaccard multi-RS). Tambahan dari teks penuh (§*Preliminaries*): model ancamannya adalah **semi-honest 2-party `(2,2)`-additive secret sharing** atas $\mathbb{Z}_{2^n}$ dengan **trusted initializer** untuk *Beaver triples* (lihat `N4`).

---

## E. Audit 7 Baris Baru §3a dan Dampak Zhou 2026 & MedCo terhadap Posisi J1

### E.1 Audit 7 Baris Baru Daftar Klaim Terlarang (§3a, baris 148–154)

| Baris `v2` | Ringkasan Klaim Terlarang | Pendahulu yang Dirujuk | Penilaian Reviewer |
|---|---|---|---|
| **148** | Kunci kolektif/terdistribusi tanpa KM tunggal untuk kohort klinis-genomik multi-RS | MedCo 2019, Drynx 2020, FAMHE 2021, PRISM 2025, Zhou 2026 | **BENAR (tepat)** — MedCo (2019) saja sudah menutup klaim ini secara definitif. |
| **149** | MHE + MPC (konversi HE↔MPC) untuk data genomik multi-situs; OpenFHE + MP-SPDZ; perbandingan HE+MPC vs MPC murni pada genomik | Zhou 2026, Mouchet 2021, COLLAGENE 2023, sfkit 2023 | **BENAR (tepat)** — Zhou 2026 menutup klaim generik ini secara definitif. *(Namun lihat E.2 mengenai baris 199 yang terlalu sempit.)* |
| **150** | Membatasi kueri berulang dengan anggaran privasi per peneliti pada sistem HE klinis-genomik | MedCo 2019, Raisaro 2017, Salem 2019 | **BENAR (tepat)** — MedCo §5.4 memang menerapkan anggaran $\epsilon_I$ per investigator pada hitungan HE. |
| **151** | Mengembalikan identitas/pseudonim pasien yang cocok dari kueri terenkripsi lintas RS (relevan Mode B) | MedCo 2019 F2, PatDiscover 2025 | **BENAR (tepat)** — dengan nuansa `N3`: pada MedCo F2, SPU melihat pola kecocokan lokal deterministik, sedangkan pada J1 Mode B cloud tidak melihat pasien yang cocok. |
| **152** | Memakai FHE untuk pencocokan varian genom di cloud | BLOOM 2017, Çetin 2017, HElix 2025, Kim & Lauter 2015 | **BENAR (tepat)**. |
| **153** | Mengusulkan protokol kriptografis untuk *matchmaking* penyakit langka (MME) | AnoniMME 2018 (`§2e`) | **BENAR secara isi**, tetapi penunjuk `§2e` keliru kecil (`N4`: AnoniMME ada di `§2b` baris 89 & paragraf setelah tabel `§2e` baris 134, bukan entri bernomor `#43–#50`). |
| **154** | Pencarian genomik privat oleh/di Jepang | Shimizu–Nuida–Rätsch 2016, Ishimaki 2016, Sudo 2019, Nakagawa 2022 | **BENAR (tepat)**. |

### E.2 Penilaian Atas Klaim Penulis tentang Zhou 2026: **Benar, Terlalu Ketat, atau Terlalu Longgar?**

Jawaban terbelah tegas menjadi dua bagian karena `LIT3 v2` memuat **dua pernyataan berbeda**:

1. **Pernyataan di §3a baris 149** (melarang klaim generik *"MHE + MP-SPDZ + konversi HE↔MPC + benchmark vs MPC murni pada data genomik"*): **BENAR (TEPAT).**
   - Zhou dkk. (2026) benar-benar sudah mempublikasikan pola *OpenFHE MHE + MP-SPDZ + `HE2MPC` + perbandingan vs MPC murni* pada data genomik nyata (1000G PGS000192 & SingHEART/ATTRaCT). Klaim kebaruan arsitektur hibrida secara generik **sudah tertutup** dan **wajib dihindari** di J1.
2. **Pernyataan di §3c baris 199** (*"Pembeda J1 hanya fungsi (pencarian pasien dengan ambang, bukan statistik agregat) dan analisis kebocoran kueri berulang — bukan arsitektur hibrida itu sendiri"*): **SEDIKIT TERLALU KETAT (terlalu menyempitkan pilar *security* J1).**
   - Bila kalimat baris 199 disalin mentah ke rencana atau naskah J1, ia secara keliru **menghapus kontribusi keamanan-protokol (Lapis 1)** yang justru menjadi inti fokus ulang Q26–Q28 (`security_refocus_proposal_v7_2026-12-01.md` §2 & §3c).
   - Tabel perbandingan berbasis teks penuh di bawah memperlihatkan secara konkret apa yang **ditutup** oleh MedCo 2019 & Zhou 2026 vs apa yang **tetap terbuka dan dapat dibela secara jujur** oleh J1:

| Dimensi Arsitektur & Keamanan | MedCo (Raisaro dkk., *TCBB* 2019) | Zhou dkk. (*Bioinformatics* 2026, Main + Supp.) | J1 Terencana (`security_refocus_proposal_v7` §3c) |
|---|---|---|---|
| **Kunci kolektif tanpa KM tunggal** | **Ada** (EC-ElGamal $K=\sum K_i$, Anytrust) | **Ada** (OpenFHE MHE CKKS, aditif) | **Ada** (OpenFHE MHE BFV 3-of-3) → **Bukan pembeda** |
| **Pola hibrida OpenFHE + MP-SPDZ (`HE→MPC`)** | Tidak ada (hanya HE + DDR/DVS/DKS) | **Ada** (CKKS + `SPDZ2K` + `HE2MPC`, merujuk Mouchet 2021) | **Ada** (BFV + MP-SPDZ prime-field + `Enc2Share`) → **Pola generik bukan pembeda** |
| **Komputasi terenkripsi dua-sisi (`ct×ct`) & akurasi** | Tidak ada (EC-ElGamal aditif; *equality matching* deterministik) | Tidak ada (`ct×pt` + `HSquare` CKKS aproksimasi, $\log Q=730$; $c^{(k)}$ plaintext di Client 2) | **BFV eksak depth-1** (`ct×ct` kueri × DB, Guard 1/2 bebas *wrap-around*, galat 0) |
| **Skala konversi `HE→MPC` & operasi MPC** | Tidak ada | **2–4 skalar agregat** per uji (`MDiv`, `MLookup`); Alg. 4 murni MPC; `MPC2HE` tidak dipakai | **$N+1+k$ nilai per kueri** ke $\mathbb{F}_p$ dengan **masking seragam penuh $R_t$**, uji tanda eksak 1-bit (`LTZ`/`edaBits`), dan pohon OR oblivius (Mode A) |
| **Kerahasiaan pola kecocokan terhadap Cloud/SPU** | **Tidak penuh** (SPU memfilter kecocokan deterministik lokal; base MedCo dapat menautkan antar-kueri, §7) | Tidak relevan (statistik agregat kohort, bukan pencarian pasien) | **Penuh (IND-CPA)** — cloud tidak melihat rekam mana yang cocok, baik Mode A maupun Mode B |
| **Koalisi lawan & model ancaman formal** | HBC SPU (Anytrust) + MBC investigator; **non-kolusi investigator–SPU** (§4.2) | Semi-honest `SPDZ2K`; **0 definisi ideal, 0 bukti simulasi** (Main + Supp.); membuka $\nu$, $g^2$, $W$ | **Fungsionalitas reaktif $\mathcal{F}_{\text{SPQ}}$ + bukti simulasi H0–H4** untuk koalisi terbesar **`cloud + klinisi + ≤ M−1 RS`** (*dishonest-majority* MPC) |
| **Pertahanan IND-CPA$^D$ (*noise flooding*)** | Tidak relevan (EC-ElGamal, bukan RLWE) | **0 pembahasan / 0 parameter flooding** (Main + Supp.) | **Derivasi $\sigma_{\text{flood}}$ eksplisit** untuk $Q = B(N+1+k)$ pemanggilan `Enc2Share` (target total $\le 2^{-\lambda_s}$) |
| **Penegakan kebijakan validitas kueri kriptografis** | Tidak ada (hanya ACL + anggaran DP $\epsilon_I$ untuk F1 `COUNT`) | **0 validasi masukan/kueri** | **Ditegakkan di dalam BFV+MPC:** hitung ulang $\|\mathbf{q}\|$, cek biner acak $\gamma$ (koin publik komite), $w_{\min} \le \|\mathbf{q}\| \le w_{\max}$, $\tau \ge \tau_{\min}$, anggaran $B$ |
| **Analisis kebocoran kueri berulang / LD (Lapis 2)** | DP Laplacian formal untuk F1 (`COUNT`, $\Delta f=1$); **F2 tanpa DP** | **0 analisis** (menolak DP di Diskusi) | **Kuantifikasi formal + empiris** serangan probe/padding, $r_{\min}$ vs titik buta utilitas, dan LD varian langka pada 1000G REAL |
| **Lingkungan evaluasi hibrida vs MPC murni** | LAN + WAN (3 situs; tanpa MPC murni) | **LAN 1 Gbps saja** (0 eksperimen WAN; t-test 1075–3202 sampel) | **LAN dan WAN** pada kueri pencarian pasien ($N$ konversi per kueri) melawan baseline MP-SPDZ berfungsi identik |

### E.3 Dampak Nyata Zhou 2026 dan MedCo ke Posisi J1 (Pendapat Reviewer)
1. **Kedua paper wajib dikutip secara menonjol di Pendahuluan dan Related Work J1** (bersama PatDiscover 2025, Mouchet 2021, Shimizu 2015, EdalatNejad 2023, Jagadeesh 2019, dan PRISM 2025). Mengabaikan salah satunya akan menjadi celah fatal pada review IEEE Access / JISA / *Computers & Security*.
2. **Zhou 2026 & MedCo TIDAK menggugurkan kelayakan terbit J1**, asalkan J1 membuang seluruh framing *"arsitektur MHE+MPC baru"* dan berdiri penuh di atas **pilar *security*** (`v7` §2–§3c):
   - Terhadap **Zhou 2026:** J1 menunjukkan bahwa membawa pola `MHE → MPC` dari analitik statistik agregat (2–4 skalar CKKS di LAN) ke **protokol kueri pencarian pasien berkeamanan formal** memunculkan 4 persoalan keamanan yang tidak disentuh Zhou 2026: (i) masking penuh $R_t$ & *noise flooding* IND-CPA$^D$ yang berskala dengan $Q = B(N+1+k)$ pemanggilan `Enc2Share`, (ii) penegakan kebijakan validitas kueri ($\gamma$, $|\mathbf{q}|$, lantai $w_{\min}, \tau_{\min}$) di dalam MPC, (iii) bukti simulasi reaktif $\mathcal{F}_{\text{SPQ}}$ di bawah *dishonest-majority* (`cloud + klinisi + ≤ M−1 RS`), dan (iv) evaluasi biaya hibrida vs MPC murni di **WAN** (bukan LAN saja).
   - Terhadap **MedCo 2019:** J1 melampaui MedCo pada dua sumbu keamanan-fungsi: (i) mengganti *equality matching* deterministik (yang membocorkan pola akses/keterkaitan antar-kueri ke SPU di *base MedCo*) dengan `ct×ct` BFV IND-CPA untuk kemiripan himpunan Jaccard pada ribuan lokus varian langka, dan (ii) meniadakan asumsi non-kolusi investigator–SPU sambil menyediakan **Mode A** (1 bit OR oblivius tanpa membuka pasien/RS mana yang cocok) serta analisis kebocoran Lapis 2 yang melampaui hitungan agregat F1.
3. **Peringatan risiko bagi J1:** Posisi di atas **hanya sah** bila seluruh pilar Lapis 1 (`v7` §3c: bukti simulasi H0–H4, $\sigma_{\text{flood}}$ terverifikasi untuk $Q$, penegakan kebijakan di MPC, dan benchmark LAN + **WAN**) benar-benar diimplementasikan dan dibuktikan di J1 — bukan sekadar klaim desain.

---

## F. Temuan Baru REV23b

### Kritis (0 temuan)
Tidak ada.

### Pembingkaian Strategis / Mayor Non-Pemblokir (1 temuan)

#### **N1 — Pembingkaian dampak Zhou 2026 di baris 199 terlalu sempit terhadap pilar *security* J1, dan rujukan suplemen Zhou 2026 di baris 96 & 204 belum lengkap** (`baris 96, 199, 204`)
- **Masalah:**
  1. Baris 199 menulis: *"Pembeda J1 hanya fungsi (pencarian pasien dengan ambang, bukan statistik agregat) dan analisis kebocoran kueri berulang — **bukan** arsitektur hibrida itu sendiri."* Kalimat ini tepat menolak klaim *"arsitektur hibrida pertama"*, tetapi terlalu ketat karena meniadakan pembeda keamanan-protokol Lapis 1 J1 (`v7` §3c).
  2. Baris 96 dan 204 menyebut *"Algoritma 1–2 di suplemen belum dibaca"* dan meminta pembacaannya untuk melihat *"model ancaman, angka perbandingan dengan MPC murni"*.
- **Bukti (diakses 2026-12-04: XML `PMC13157224` + PDF suplemen `btag081_supplementary_data.pdf` via Europe PMC `?includeInlineImage=false`):** Suplemen berisi **4 algoritma** (Alg. 1–4), hanya mengonversi 2–4 skalar agregat (`HE2MPC` saja, Alg. 4 murni MPC), berjalan pada **LAN 1 Gbps saja**, dan **tidak memuat** model ancaman formal, bukti simulasi, parameter *flooding* IND-CPA$^D$, cek validitas kueri, maupun tabel angka runtime MPC murni.
- **Usulan tindakan (saat menyusun draf J1 atau pemutakhiran `CLAUDE.md`, tanpa wajib `v3`):** Perluas rumusan pembeda terhadap Zhou 2026 di J1 mencakup: *(i) fungsi pencarian ambang 1-bit per pasien ($N+1+k$ konversi BFV eksak depth-1 dengan masking $R_t$, bukan 2–4 skalar CKKS aproksimasi), (ii) pilar keamanan formal ($\mathcal{F}_{\text{SPQ}}$ reaktif, bukti simulasi koalisi `cloud + klinisi + ≤ M−1 RS`, flooding IND-CPA$^D$ terkalibrasi ke $Q=B(N+1+k)$, penegakan kebijakan kueri di MPC), (iii) analisis kebocoran kueri berulang/LD, dan (iv) benchmark **LAN + WAN** vs MPC murni*. Tutup butir terbuka baris 204 (`Algoritma 1–4 suplemen Zhou 2026 sudah dibaca REV23b`).

### Minor (3 temuan)

#### **N2 — EdalatNejad dkk. (2023) terlewat di daftar *"Wajib dikutip C1"* baris 188** (`baris 160–161, 188`)
- **Masalah:** Baris 188 mencantumkan wajib kutip C1 hanya `PatDiscover 2025`, `Shimizu 2015`, dan opsional `Jagadeesh 2019` / `MedCo 2019`. Padahal C1 (Q30) memakai cek biner acak $\gamma$ di BFV dan komparasi BFV vs HE aditif yang di baris 160–161 catatan ini sendiri merujuk **EdalatNejad dkk. (*PoPETs* 2023, `doi:10.56553/popets-2023-0091`)** sebagai *prior art* wajib kutip (plus Titus 2018 bila WP4b masuk C1).
- **Usulan:** Masukkan **EdalatNejad dkk. 2023** ke daftar wajib kutip C1 saat penyusunan draf C1 agar tidak melanggar aturan `CLAUDE.md` §7 (`2026-11-27`).

#### **N3 — Nuansa perbedaan keamanan MedCo F2 vs J1 Mode B terhadap cloud/SPU dan model kolusi** (`baris 95, 151, 170, 198, 201`)
- **Masalah:** Baris 170 & 201 menulis Mode B *"membuka indeks i yang cocok, sama seperti MedCo F2/PatDiscover"*. Benar dari sisi penerima/klinisi, tetapi menyamarkan dua perbedaan keamanan krusial dari teks penuh MedCo (`08410926.pdf`, §4.2 hlm. 1331, §5.4 Langkah 3 hlm. 1333, §7 hlm. 1336): (i) pada MedCo F2, **SPU sendiri** menyaring baris cocok secara deterministik lokal (keterkaitan antar-kueri pada *base MedCo*), sedangkan di J1 Mode B **cloud tidak melihat pola kecocokan**; (ii) MedCo mengasumsikan **non-kolusi investigator–SPU**, sedangkan J1 menargetkan ketahanan terhadap koalisi **`cloud + klinisi + ≤ M−1 RS`**.
- **Usulan:** Saat mengontraskan Mode B dengan MedCo F2 di naskah J1, bedakan secara eksplisit *"kebocoran ke penanya (sama-sama membuka indeks/pseudonim cocok)"* dari *"kebocoran ke cloud/SPU & model kolusi (J1 lebih kuat)"*.

#### **N4 — Tiga koreksi editorial kecil** (`baris 119, 153, 195`)
1. **Baris 153:** Penunjuk `AnoniMME 2018 (§2e)` sebaiknya merujuk `§2b / paragraf penutup §2e` (baris 89 & 134), karena tabel `§2e` hanya berisi entri `#43–#50`.
2. **Baris 195:** Draf kalimat EN untuk C1 (*"...on real rare-variant carrier vectors"*) sebaiknya menjaga kualifikasi `CLAUDE.md` §7 (`2026-11-15`) saat dipakai di naskah C1 bila menyertakan evaluasi akurasi/utilitas (*controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors*), agar tidak terbaca sebagai kohort pasien penyakit langka klinis nyata.
3. **Baris 119 (`#42` Nakagawa dkk. 2022):** Kolom Model ancaman masih `"Tidak dirinci di abstrak"`, padahal teks penuh `PMC9040336` (§*Preliminaries*) secara eksplisit menetapkan **semi-honest 2-party `(2,2)`-additive SS + *trusted initializer* (Beaver triples)**.
