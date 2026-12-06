# REV25 — Review Independen Ringkasan Posisi J1 untuk Sensei (v1, 2026-12-06)

> **Yang direview:** `research_management/reports/J1_positioning_for_Sensei_v1_2026-12-06.md` (77 baris; brief penulis: `research_management/task_specs/GN1_J1_positioning_for_Sensei.md`).
> **Brief review:** `research_management/task_specs/REV25_review_GN1_J1_positioning.md`.
> **Reviewer:** thread review independen Antigravity (Gemini 4 Neon, XHigh), read-only di seluruh repositori kecuali satu berkas review keluaran ini. Penulis dokumen adalah thread Claude terpisah; reviewer bukan penulisnya. Tidak ada commit/push.
> **Tanggal akses & verifikasi semua sumber primer:** **2026-12-06**:
> - Crossref REST API (`https://api.crossref.org/works/<DOI>`) untuk seluruh **8/8 DOI** di dokumen.
> - **Zhou dkk. (2026):** XML teks utama penuh `PMC13157224` (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC13157224&retmode=xml`) + PDF suplemen penuh 5 halaman `btag081_supplementary_data.pdf` (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13157224/supplementaryFiles?includeInlineImage=false`).
> - **MedCo (2019):** PDF penerbit IEEE penuh 14 halaman (`https://infoscience.epfl.ch/bitstreams/2b49c671-d9e6-45cb-9b5d-532503c95667/download`), termasuk inspeksi visual Fig. 5–7 (hlm. 1338–1339).
> - **PatDiscover (2025):** PDF penulis penuh 16 halaman (`https://johanneslohmoeller.de/publication/2025-healthsec/2025_pennekamp_patdiscover-privacy-preserving-discoverability.pdf`).
> - **Repositori lokal (read-only):** `CLAUDE.md` (commit `9a7bf87`), `research_management/reports/security_refocus_proposal_v7_2026-12-01.md`, `literature/notes/same_case_search_v2_2026-12-04.md`, `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md`, `internal_review/reviews/review_LIT3_same_case_v1_recheck_2026-12-04.md`, serta `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/` (laporan `.md` dan data mentah `wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`).

---

## Putusan: **TERIMA DENGAN REVISI**

**Ringkasan eksekutif:**
- **Kerangka strategis, kejujuran risiko, disiplin sitasi/DOI, dan kepatuhan aturan Sensei sudah sangat baik (0 temuan Kritis).** Tesis inti dokumen tepat dan selaras dengan `CLAUDE.md` §4 #10, §7 (`2026-12-04`, N1 & N3), dan `security_refocus_proposal_v7_2026-12-01.md` §3a–§3c: Zhou dkk. 2026 dan MedCo 2019 menutup klaim arsitektur hibrida HE+MPC generik, kunci kolektif multi-RS, dan anggaran kueri per peneliti, sehingga J1 hanya layak bila berdiri di atas pilar *security* formal lengkap + analisis kebocoran kueri berulang/LD + benchmark LAN/WAN. Seluruh **8/8 DOI** valid di Crossref dan tercatat di `CLAUDE.md` §4; tidak ada kata *"pertama"* sebagai klaim kebaruan; tidak ada kebocoran nama alat/agen/AI, nomor REV/PATCH, maupun pembahasan venue.
- **Alasan revisi sebelum diberikan ke Sensei (0 Kritis, 4 Mayor `M1–M4`, 6 Minor `m1–m6`):**
  1. **`M1` — Salah fakta berlabel `[FAKTA]` pada sel "Jaringan" MedCo 2019 (`baris 44`):** Menulis `3 situs, LAN + WAN`, padahal teks penuh MedCo §8.3 (hlm. 1337) & Fig. 7 (hlm. 1339) hanya mengevaluasi **klaster LAN 10 Gbps** (3 server dasar, skala hingga 9–10 SPU) dengan **0 eksperimen WAN**. *(Catatan hulu untuk koordinator: kekeliruan ini berasal dari tabel `REV23b` baris 153.)*
  2. **`M2` — Salah angka berlabel `[FAKTA]` dari WP4a v2 (`baris 28`):** Menulis rentang TPR uji Youden (`t = 1032193`) sebagai **`0,746–0,813`**, padahal di `wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md` §4 dan CSV mentahnya, **`JPT_L8192` = `0,703 ± 0,119`** (rerata exact `0,703333`). Rentang rerata yang benar adalah **`0,703–0,813`**.
  3. **`M3` — Atribusi `"rilis tanda"` pada Shimizu dkk. 2015 bertentangan dengan koreksi `CLAUDE.md` §4 #10 (`baris 48`):** `CLAUDE.md` §4 #10 (baris 129, koreksi REV22 2026-12-04) secara eksplisit mencoret `~~rilis tanda saja~~` karena klien Shimizu tetap mendekripsi nilai offset $\tilde{T}$ asli di antara *dummy* acak.
  4. **`M4` — Ringkasan bahasa Inggris untuk Sensei melewatkan Pertanyaan #3 (Jaccard tingkat gen), tenggat jadwal (`≤ Mar 2027`), dan nuansa Mode A vs Mode B (`baris 68–77`):** Versi Indonesia §5 mengajukan 3 pertanyaan ke Sensei, tetapi versi Inggris baris 77 hanya memuat 2 pertanyaan (menghilangkan pertanyaan Jaccard tingkat gen) serta tidak mencantumkan jadwal ketat `≤ Mar 2027`.
  5. **`m1` (penyelesaian langsung dari sumber primer):** Sel "Jaringan" PatDiscover 2025 yang bertanda `[PERLU VERIFIKASI]` (`baris 44`) kini terverifikasi di PDF §5.2 (hlm. 176): **satu server lokal** (`2× Intel Xeon Silver 4116, 196 GB RAM`), komunikasi lokal tak dibatasi (gRPC + TLS 1.3), **tanpa LAN lintas-mesin maupun WAN**. Artinya, **tidak satu pun** dari ketiga paper pembanding mengevaluasi WAN.

---

## A. Temuan Bernomor

### Kritis (0 temuan)
Tidak ada. Tesis strategis, seluruh DOI, label anti-*overclaim*, dan sanitasi dokumen Sensei valid.

---

### Mayor (4 temuan)

#### **M1 — Fakta keliru pada sel "Jaringan" MedCo 2019: MedCo hanya mengevaluasi LAN 10 Gbps, bukan LAN + WAN** (`baris 37, 44`)
- **Masalah:** Tabel §3 berlabel kolom `MedCo 2019 [FAKTA]` (baris 37) menulis pada baris `Jaringan` (baris 44): `3 situs, LAN + WAN`.
- **Bukti (diakses 2026-12-06 — PDF penuh MedCo 2019, `doi:10.1109/TCBB.2018.2854776`, `https://infoscience.epfl.ch/bitstreams/2b49c671-d9e6-45cb-9b5d-532503c95667/download`):**
  - §8.3 (*Experimental Setup*, hlm. 1337): *"The initial testing environment comprises 3 servers interconnected by **10 Gbps links** and featuring two Intel Xeon E5-2680 v3 CPUs @2.5 GHz that support 24 threads on 12 cores, and 256 GB RAM. ... In order to test MedCo’s scalability, we increase the number of servers up to 9"* (dan Fig. 7c hlm. 1339 memplot 3, 6, 9, 10 SPU; jaringan diatur lewat Docker).
  - Pencarian penuh seluruh 14 halaman PDF (teks dan inspeksi visual Fig. 5–7 hlm. 1338–1339) menghasilkan **0 kemunculan** `WAN`, `Mbps`, `latency`, `RTT`, atau `bandwidth`.
  - **Dampak:** Selain menyalahi fakta berlabel `[FAKTA]` di hadapan Sensei, kekeliruan ini menyamarkan fakta bahwa **tidak satu pun** dari tiga paper pembanding (Zhou 2026, MedCo 2019, PatDiscover 2025) mengevaluasi lingkungan WAN.
- **Usulan perbaikan:** Ubah sel `Jaringan` MedCo pada baris 44 menjadi: `LAN 10 Gbps (3 SPU dasar, hingga 9–10 SPU; tanpa WAN)`. *(Catatan untuk koordinator: kekeliruan ini berasal dari `internal_review/reviews/review_LIT3_same_case_v1_recheck_2026-12-04.md` baris 153; jangan salin klaim `LAN + WAN` untuk MedCo ke naskah J1.)*

#### **M2 — Angka TPR uji WP4a v2 tidak akurat (`0,746–0,813` melewatkan nilai terendah `JPT_L8192 = 0,703`)** (`baris 28–29`)
- **Masalah:** Baris 28–29 menulis: *"[FAKTA, SYNTHETIC spike-in di latar REAL] Pada desain PLA2G6 (4 lokus, 2 per kasus), TPR uji dengan τ Youden **0,746–0,813** lintas tier/L (t = 1032193). [ANALISIS] Plafonnya 5/6 ≈ 0,83 karena 1 dari 6 pasangan kasus tidak berbagi lokus; tingkat gen bisa menutup ini."*
- **Bukti (dicek 2026-12-06 pada `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md` §4 baris 105–116 dan `wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv` untuk `PLA2G6_M4_m2_p100`, `objective=Youden`, `t=1032193`, 20 seed):**
  - `JPT_L4096`: rerata `0,746 ± 0,172` (exact `0,745556`; rentang seed `[0,4222; 0,9556]`)
  - **`JPT_L8192`: rerata `0,703 ± 0,119` (exact `0,703333`; rentang seed `[0,4444; 0,9111]`)** ← batas bawah sebenarnya!
  - `EAS_L4096`: rerata `0,758 ± 0,101` (exact `0,757778`)
  - `EAS_L8192`: rerata `0,760 ± 0,109` (exact `0,760000`)
  - `ALL_L4096`: rerata `0,813 ± 0,068` (exact `0,813333`)
  - `ALL_L8192`: rerata `0,797 ± 0,076` (exact `0,796667`)
  - Selain itu, secara matematis $1 - \binom{4-2}{2}/\binom{4}{2} = 5/6 \approx 0{,}833$ adalah peluang dua kasus berbagi $\ge 1$ lokus tanam (plafon sinyal efektif pada FPR rendah), bukan plafon keras TPR per seed (pada JPT di mana FPR = 0,36–0,43, pasangan tanpa lokus tanam bersama masih bisa cocok lewat latar sehingga TPR beberapa seed melampaui 0,83).
- **Usulan perbaikan:** Koreksi baris 28–29 menjadi: *"Pada desain PLA2G6 (4 lokus, 2 per kasus), rerata TPR uji (20 seed) dengan $\tau$ Youden **0,703–0,813** lintas tier/L (`t = 1032193`, terendah `JPT_L8192` 0,703 dan tertinggi `ALL_L4096` 0,813). [ANALISIS] Hanya 5/6 ≈ 83% pasangan kasus berbagi ≥ 1 lokus tanam (1 dari 6 tidak berbagi lokus), membatasi TPR efektif pada FPR rendah; Jaccard tingkat gen dapat menutup celah ini."*

#### **M3 — Deskripsi `"rilis tanda"` untuk Shimizu dkk. 2015 bertentangan dengan koreksi eksplisit `CLAUDE.md` §4 #10** (`baris 48`)
- **Masalah:** Baris 48 menulis: *"Offset tanpa pembagian dan rilis tanda: Shimizu dkk., BMC Bioinformatics 2015, doi:10.1186/1471-2105-16-S18-S6"*.
- **Bukti (dicek 2026-12-06 pada `CLAUDE.md` §4 #10 baris 129 dan `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md` §0 baris 36–37, 54–56):**
  - `CLAUDE.md` §4 #10 baris 129 secara eksplisit mencoret `~~rilis tanda saja~~` dengan koreksi 2026-12-04: *klien tetap mendekripsi nilai $\tilde{T}$ asli di antara dummy acak; hanya tanda yang dimaksudkan bocor, dan itu bergantung pada distribusi dummy yang tidak bisa dibedakan*.
  - Penyebutan singkat `"rilis tanda"` tanpa kualifikasi ini tidak akurat terhadap protokol Shimizu (Alg. 1 langkah 6–9) dan berpotensi mengecoh Sensei mengenai pembeda kriptografis J1 (di mana tak ada pihak yang mendekripsi $Z_i$).
- **Usulan perbaikan:** Perbaiki baris 48 menjadi: *"Offset tanpa pembagian: Shimizu dkk., BMC Bioinformatics 2015, doi:10.1186/1471-2105-16-S18-S6 (klien tetap mendekripsi nilai offset asli di antara dummy acak; rilis 1 bit kriptografis: Salem dkk., PoPETs 2019, doi:10.2478/popets-2019-0004; Pratapa & Essex, JISA 2024, doi:10.1016/j.jisa.2024.103861); cek biner tanpa ZK di BFV: EdalatNejad dkk., PoPETs 2023, doi:10.56553/popets-2023-0091."* (Seluruh DOI tambahan tersebut sudah terverifikasi di `CLAUDE.md` §4 #9–#10.)

#### **M4 — Ringkasan bahasa Inggris untuk Sensei tidak mencakup Pertanyaan #3, tenggat jadwal `≤ Mar 2027`, dan perbedaan Mode A vs Mode B** (`baris 68–77`)
- **Masalah:** Ringkasan bahasa Inggris (163 kata) dimaksudkan sebagai ringkasan akurat isi Indonesia bagi Sensei, namun memiliki tiga kelalaian substantif terhadap versi Indonesia:
  1. **Pertanyaan #3 hilang sepenuhnya:** Versi Indonesia §5 (baris 59–64) mengajukan **3** pertanyaan keputusan (pilar security, prioritas bukti formal vs WAN, dan apakah Jaccard tingkat gen masuk J1 atau ditunda), sedangkan baris 77 hanya memuat **2** pertanyaan (*"Is the security pillar enough for J1, and should formal proof or WAN evaluation come first?"*) dan butir §2 #5 tidak disebut sama sekali.
  2. **Jadwal ketat hilang:** Baris 76 hanya menulis *"The main risk is schedule: the J1 protocol is not implemented yet"* tanpa menyebut tenggat `≤ Mar 2027` (~2 bulan setelah draf C1 `29 Jan 2027`, baris 55–56), yang justru menjadi konteks penentu Pertanyaan #2.
  3. **Mode A vs Mode B kabur:** Baris 73 menulis *"a 1-bit Jaccard threshold per patient"*, yang hanya mendeskripsikan Mode B dan menghilangkan Mode A (1-bit OR) maupun fakta jujur bahwa Mode B tetap membuka indeks pasien cocok (baris 31, 57).
- **Usulan perbaikan:** Perbarui baris 73–77 (tetap ringkas ±180 kata) agar mencakup: (i) Mode A (1-bit OR) vs Mode B (1 bit per candidate, revealing matched indices), (ii) tenggat `≤ Mar 2027` (~2 months after C1), dan (iii) ketiga pertanyaan untuk Sensei termasuk keputusan Jaccard tingkat gen (*"should gene-level Jaccard enter J1 or be deferred to keep focus on security?"*).

---

### Minor (6 temuan)

#### **m1 — Sel "Jaringan" PatDiscover 2025 kini terverifikasi langsung dari teks penuh §5.2 (`[PERLU VERIFIKASI]` dapat ditutup)** (`baris 44`)
- **Bukti (diakses 2026-12-06 — PDF penuh PatDiscover 2025, `doi:10.1109/ACSACW69556.2025.00022`, `https://johanneslohmoeller.de/publication/2025-healthsec/2025_pennekamp_patdiscover-privacy-preserving-discoverability.pdf`, §5.1–§5.2 hlm. 175–176):**
  - Kutipan langsung §5.2 (*Experimental Setup*, hlm. 176): ***"We deployed all entities on a single server (2x Intel Xeon Silver 4116 and 196 GB RAM). Hence, all communication was local and not artificially constrained."***
  - Jaringan menggunakan gRPC + protobuf + TLS 1.3 antar entitas pada satu mesin lokal; Fig. 5 mengukur volume data terkirim (mis. *eval keys* 554 MB presisi / 914 MB aproksimasi), **tanpa eksperimen LAN lintas-mesin maupun WAN**.
- **Usulan perbaikan:** Ganti `[PERLU VERIFIKASI]` di baris 44 kolom PatDiscover menjadi: `Satu server lokal (komunikasi lokal tak dibatasi; tanpa WAN)`.

#### **m2 — Presisi peran dan kelengkapan sel tabel MedCo 2019 (SPU vs situs, status bukti, istilah ACL, DP opsional) & PatDiscover 2025 (skema HE & status bukti)** (`baris 14–15, 32, 40–43`)
- **Bukti (diakses 2026-12-06 — PDF penuh MedCo 2019 & PatDiscover 2025):**
  1. **Peran SPU vs situs di MedCo (§4.1–§4.2, hlm. 1331):** MedCo mengasumsikan *clinical sites* adalah pihak *trusted* yang meng-*outsource* data ke **SPU** (*Storage and Processing Units*). Pihak yang *honest-but-curious*, menjalankan pencocokan deterministik lokal, dan diasumsikan tidak berkolusi dengan investigator adalah **SPU** (walaupun di §8 tiap situs memakai 1 SPU). Menulis `SPU/situs` lebih presisi daripada `situs` saja pada baris 15, 32, dan 42.
  2. **Status bukti kosong pada baris `Model ancaman / bukti` (baris 42):** Untuk MedCo, §6 (hlm. 1334–1336) memuat analisis entropi/*equivocation* untuk *dummy*, tetapi **tidak memuat bukti simulasi kriptografi sendiri** — §7 (hlm. 1336) merujuk analisis keamanan sub-protokol terdistribusi ke UnLynx [21]. Untuk PatDiscover, §5.4 (hlm. 179–181) adalah diskusi keamanan kualitatif **tanpa bukti formal**.
  3. **Istilah `ACL` & DP opsional MedCo (baris 41, 43):** `ACL` / *access control* tidak muncul di teks MedCo (`0` kemunculan); paper menyebut *authenticated/authorized investigator* dan *access privileges* (§5.4 hlm. 1333–1334), serta DP F1 bersifat opsional bergantung hak akses. Lebih tepat menulis `Otorisasi/hak akses + anggaran DP opsional (F1); tanpa cek well-formedness kueri`.
  4. **Skema HE PatDiscover di baris Kunci (baris 40):** Tambahkan `BFV/CKKS,` sebelum `satu key manager` agar paralel dengan tiga kolom lainnya.

#### **m3 — Nuansa Zhou dkk. 2026: Alg. 4 meta-analisis murni MPC (0 konversi `HE2MPC`) dan atribusi sumber suplemen di baris 12** (`baris 11–12`)
- **Bukti (diakses 2026-12-06 — `btag081_supplementary_data.pdf` hlm. 3–4; `literature/notes/same_case_search_v2_2026-12-04.md` baris 96 & 204):**
  - Konversi `HE2MPC` 2–4 skalar berlaku untuk **Alg. 1** (ANOVA, 2 skalar), **Alg. 2** (Welch t-test, 4 skalar), dan **Alg. 3** (SMD, 2 skalar); sedangkan **Alg. 4** (meta-analisis *fixed-effect*) **tidak memakai HE atau `HE2MPC` sama sekali** (murni MPC).
  - Baris 12 merujuk `(teks utama + suplemen Alg. 1–4; catatan literatur 2026-12-04)`, padahal `literature/notes/same_case_search_v2_2026-12-04.md` baris 96 & 204 secara eksplisit menyatakan *"Algoritma 1–2 di suplemen belum dibaca"*.
- **Usulan perbaikan:** Ubah baris 11–12 menjadi *"2–4 skalar agregat per uji pada Alg. 1–3 (Alg. 4 meta-analisis murni MPC)"* dan rujuk langsung `"(teks utama PMC13157224 + suplemen Alg. 1–4)"`.

#### **m4 — Klarifikasi model klinisi pada tabel J1 (baris 42 vs 43) dan catatan *trade-off* kebijakan $\tau \ge \tau_{\min}$ (Q47)** (`baris 25, 42–43`)
- **Bukti (`security_refocus_proposal_v7_2026-12-01.md` §3a/§3c/§7.3 K2; `CLAUDE.md` §7 2026-12-06 Q47; `wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md` §7):**
  - Di tabel §3, baris 42 menulis `Semi-honest...` sementara baris 43 menulis `Validitas kueri: Ditegakkan di MPC`. Bagi pembaca lab keamanan informasi, penting menjelaskan singkat bahwa RS/cloud/MPC dimodelkan *semi-honest*, sedangkan kebijakan kueri menahan **klinisi yang tidak tepercaya pada pemilihan nilai $\mathbf{q}$** (klien jahat terbatas pada nilai masukan, bukan ciphertext *malformed*).
  - Pada baris 25, mencantumkan `w_min ≤ |q| ≤ w_max, τ ≥ τ_min` tanpa menyebut konflik `a·w_min > b` vs $\tau$ terkalibrasi Youden (yang menolak 75–100% rekam REAL di WP4a §7; diputuskan sebagai *mode ketat opsional / trade-off privasi–utilitas* di Q47) dapat menimbulkan kesan bahwa kebijakan ketat tersebut kompatibel langsung dengan angka TPR di butir 5. Selain itu, $\tau$ bersifat publik di cloud sehingga $\tau \ge \tau_{\min}$ dan pencacah $B$ dicek pada masukan/status publik.
- **Usulan perbaikan:** Tambahkan klarifikasi singkat di baris 42 (`+ klinisi tak tepercaya pada nilai q`) dan tanda kurung di baris 25 (`τ ≥ τ_min sebagai mode ketat opsional sesuai trade-off privasi–utilitas`).

#### **m5 — Ketegangan redaksional antara `"Semua-atau-tidak"` (§4 baris 52) dan Pertanyaan #2 (§5 baris 63)** (`baris 52, 63`)
- **Masalah:** Baris 52 menyatakan tanpa bukti simulasi **dan** WAN, J1 menjadi *"lemah"*, sedangkan Pertanyaan #2 (baris 63) menanyakan mana yang didahulukan di antara keduanya jika waktu tidak cukup. Selain itu, Pertanyaan #2 tidak membedakan emulasi WAN (`tc netem`, relatif cepat bila LAN sudah berjalan) dari pengerahan lintas mesin nyata.
- **Usulan perbaikan:** Perjelas Pertanyaan #2 agar menawarkan pilihan yang konsisten dengan baris 52 (mis. mendahulukan bukti formal lengkap + emulasi WAN ringan, mendahulukan evaluasi WAN penuh dengan sketsa bukti dulu, atau menggeser jadwal bila keduanya wajib penuh).

#### **m6 — Deskripsi status eksperimen yang sudah ada sedikit selektif** (`baris 53–54`)
- **Masalah:** Baris 54 hanya menyebut *"uji kelayakan OpenFHE single-key (SYNTHETIC) dan evaluasi plaintext (SYNTHETIC spike-in di latar REAL)"*, melewatkan matriks pembawa 1000G REAL (`wp1b_carrier_REAL_2026-12-01/`), uji aljabar serangan & cek biner OpenFHE (`attack_algebra_check_SYNTHETIC_2026-11-27/`), serta uji kelayakan Paillier (`paillier_feasibility_SYNTHETIC_2026-12-01/`).
- **Usulan perbaikan:** Opsional tambahkan `"matriks pembawa 1000G REAL, uji cek biner OpenFHE (SYNTHETIC),"` agar gambaran kesiapan fondasi eksperimen lebih utuh bagi Sensei.

---

## B. Audit Sel demi Sel Tabel Perbandingan (§3, baris 37–44)

Semua sel pembanding diverifikasi langsung terhadap sumber primer pada **2026-12-06**.

| Baris | J1 `[USULAN]` | Zhou 2026 `[FAKTA]` | MedCo 2019 `[FAKTA]` | PatDiscover 2025 `[FAKTA]` |
|---|---|---|---|---|
| **Fungsi** (`baris 39`) | **COCOK** (`CLAUDE.md` §2, §3C–§3D) | **COCOK** (`PMC13157224` Methods: Welch t-test, ANOVA, SMD, meta-analisis) | **COCOK** (`medco2019.pdf` §4.3.1: F1 COUNT & F2 seleksi kohort AND/OR) | **COCOK** (`patdiscover2025.pdf` Tabel 1: 17 atribut klinis kedokteran nuklir, termasuk 3 penanda tumor Boolean) |
| **Kunci** (`baris 40`) | **COCOK** (`CLAUDE.md` §2, §3C: BFV 3-of-3 aditif) | **COCOK** (`PMC13157224` Primer + Experimental settings: OpenFHE MHE CKKS aditif, $N=32768$) | **COCOK** (`medco2019.pdf` §3.2.1, §5.2, §1: EC-ElGamal kolektif $K=\sum K_i$, Anytrust) | **COCOK** (`m2`: tambah `BFV/CKKS,` sebelum `satu key manager`; §4.1, Fig. 2) |
| **Keluaran** (`baris 41`) | **COCOK** (`CLAUDE.md` §3D: Mode A 1 bit / Mode B bit per kandidat) | **COCOK** (`btag081_supplementary_data.pdf` Alg. 1–4: `Reveal p`, `Reveal ν`, `Reveal g²`, `Reveal W, ĝ`) | **COCOK** (`m2`: DP F1 opsional per hak akses, §5.4 langkah 4; F2 pseudonim + flag *dummy*, langkah 3 & 7) | **COCOK** (`patdiscover2025.pdf` §4.4, Fig. 3: satu hasil per pasien per pohon ke klien, operator `AND`/`OR`/`SUM`) |
| **Model ancaman / bukti** (`baris 42`) | **COCOK DENGAN CATATAN** (`m4`: perjelas klinisi tak tepercaya pada nilai $\mathbf{q}$ agar sinkron dengan baris 43 & `v7` K2) | **COCOK** (`PMC13157224` Experimental settings: `SPDZ2K` semi-honest 40-bit; 0 definisi/bukti di teks utama + suplemen) | **KURANG PRESISI** (`m2`: HBC & non-kolusi berlaku pada **SPU**, situs klinis *trusted* §4.2; tidak menyebut status bukti — analisis *equivocation* §6, sub-protokol rujuk UnLynx [21] di §7, tanpa bukti simulasi sendiri) | **COCOK DENGAN CATATAN** (`m2`: tambahkan `tanpa bukti formal` secara eksplisit; §2.2 & §5.4 hanya diskusi kualitatif) |
| **Validitas kueri** (`baris 43`) | **COCOK** (`v7` §3c: cek $\gamma$, $\|\mathbf{q}\|$, $w_{\min}, w_{\max}$ di MPC; catatan `m4` soal $\tau_{\min}$ opsional Q47) | **COCOK** (0 cek validitas kueri di teks utama + suplemen) | **KURANG PRESISI** (`m2`: istilah `ACL` tak ada di paper; gunakan `otorisasi/hak akses + anggaran DP opsional (F1); tanpa cek well-formedness kueri`) | **COCOK** (`patdiscover2025.pdf` §5.4 & Lamp. C: klien jahat di luar $[0,1]$ membalik $\text{sgn}_{\text{approx}}$, tanpa cek *well-formedness*) |
| **Jaringan** (`baris 44`) | **COCOK** (`CLAUDE.md` §2, §4 #10: LAN + WAN vs MPC murni) | **COCOK** (`PMC13157224` Experimental settings: LAN 1 Gbps) | **SALAH FAKTA (`M1`)** — tertulis `3 situs, LAN + WAN`, faktanya **LAN 10 Gbps saja** (3 server dasar, hingga 9–10 SPU; 0 WAN, §8.3 hlm. 1337 & Fig. 7c) | **`[PERLU VERIFIKASI]` → TERVERIFIKASI (`m1`)** — **satu server lokal**, komunikasi lokal tak dibatasi (gRPC + TLS 1.3), tanpa LAN lintas-host/WAN (§5.1–§5.2 hlm. 175–176) |

---

## C. Verifikasi Seluruh Sitasi & DOI (8/8 DOI, Crossref 2026-12-06)

Seluruh **8 sitasi** di `J1_positioning_for_Sensei_v1_2026-12-06.md` ada di `CLAUDE.md` §4 (termasuk EdalatNejad 2023 di §4 #10 baris 134, commit `9a7bf87`) dan **8/8 DOI cocok 100%** dengan Crossref API (`https://api.crossref.org/works/<DOI>`, diakses **2026-12-06**):

| Baris | Sitasi di dokumen | DOI | Di `CLAUDE.md` §4? | Verifikasi Crossref (2026-12-06) | Catatan |
|---|---|---|---|---|---|
| 9 | Zhou dkk. 2026, *Bioinformatics* 42(5), `btag081` | `10.1093/bioinformatics/btag081` | Ya (§4 #10) | **COCOK** (2026, *Bioinformatics* 42(5), art. `btag081`, 22 penulis) | Nuansa Alg. 4 di `m3` |
| 13 | MedCo 2019 (Raisaro dkk.), *IEEE/ACM TCBB* 16(4):1328–1341 | `10.1109/TCBB.2018.2854776` | Ya (§4 #10) | **COCOK** (2019, *IEEE/ACM TCBB* 16(4):1328–1341, 9 penulis) | Salah sel jaringan di `M1`, detail di `m2` |
| 46 | Pennekamp dkk., PatDiscover, *2025 ACSAC Workshops*, pp. 169–184 | `10.1109/ACSACW69556.2025.00022` | Ya (§4 #10) | **COCOK** (2025, *2025 ACSAC Workshops*, pp. 169–184, 6 penulis) | Jaringan selesai dicek di `m1` |
| 46–47 | Mouchet dkk., *PoPETs* 2021(4) | `10.2478/popets-2021-0071` | Ya (§4 #10) | **COCOK** (2021, *PoPETs* 2021(4):291–311, 4 penulis) | — |
| 47 | Cheon dkk., *CCS* 2024 | `10.1145/3658644.3690341` | Ya (§4 #10) | **COCOK** (2024, *ACM CCS*, pp. 2505–2519, 5 penulis) | — |
| 47 | Checri dkk., *CRYPTO* 2024 | `10.1007/978-3-031-68382-4_1` | Ya (§4 #10) | **COCOK** (2024, *LNCS*, pp. 3–33, 4 penulis) | — |
| 48 | Shimizu dkk., *BMC Bioinformatics* 2015 | `10.1186/1471-2105-16-S18-S6` | Ya (§4 #10) | **COCOK** (2015, *BMC Bioinformatics* 16(S18):S6, 11 penulis) | Frasa `"rilis tanda"` keliru (`M3`) |
| 48 | EdalatNejad dkk., *PoPETs* 2023 | `10.56553/popets-2023-0091` | Ya (§4 #10) | **COCOK** (2023, *PoPETs* 2023(3):446–468, 4 penulis) | — |

---

## D. Pemeriksaan Kepatuhan Aturan Dokumen Sensei & Kegunaan

1. **Sudut pandang `@avip`:** **LULUS.** Ditulis dari sudut pandang `@avip` (*"Dokumen kerja @avip"*, *"penalaran saya"*, *"Saya tidak akan menulis kata 'pertama' di naskah"*).
2. **Bebas nama alat/agen/AI, nomor REV/PATCH, dan pembahasan venue:** **LULUS.** Pemindaian penuh 77 baris tidak menemukan nama alat/agen/AI (`Claude`, `Antigravity`, `Codex`, `GPT`, `Gemini`, `Ghostex`, `LLM`, `agen`, `koordinator`), tidak ada nomor `REV`/`PATCH`/`G-n`/`Qxx`/`LIT3`, dan tidak ada pembahasan venue target (`IEEE Access`, `ICCE-TW`, `ACNS`, `JISA`, `Scopus`, `Q1`). Rujukan sumber di baris 4 memakai frasa netral `"rencana proyek kanonik"` dan path bergaya riset sesuai `CLAUDE.md` §5D #7 (penyebutan kode `C1`/`J1` dan path `experiments/results/wp4a_...` diizinkan untuk dokumen kerja dan perlu untuk keterlacakan angka).
3. **Konsistensi pembeda J1 & anti-*overclaim*:** **LULUS.** Seluruh 4 pilar N1 (`CLAUDE.md` §7 `2026-12-04`) dan kontras N3 (Mode B vs MedCo F2) terwakili utuh; klaim *"pertama"* ditolak eksplisit; label `[FAKTA]`/`[ANALISIS]`/`[USULAN]`/`[PERLU VERIFIKASI]` diterapkan konsisten (hanya dua fakta di dalam label `[FAKTA]` yang keliru — `M1` dan `M2`).
4. **Akurasi ringkasan bahasa Inggris:** **PERLU REVISI (`M4`).** Ringkas dan akurat pada bagian Zhou/MedCo serta 4 pilar inti, tetapi menghilangkan Pertanyaan #3 (Jaccard tingkat gen), tenggat `≤ Mar 2027`, dan kontras Mode A vs Mode B.
5. **Kegunaan 3 pertanyaan & kejujuran risiko:** **BAIK (dengan catatan `M4`, `m5`).** Ketiga pertanyaan di §5 (baris 61–64) jelas dan langsung bisa dijawab Sensei; pengungkapan risiko di §4 (protokol J1 belum dimulai, pustaka/jalur MPC belum diputuskan, jadwal `≤ Mar 2027` sangat ketat, parameter `n = 16384` / `t MPC` masih `[PERLU VERIFIKASI]`, Mode B membuka indeks) sangat jujur dan transparan.
