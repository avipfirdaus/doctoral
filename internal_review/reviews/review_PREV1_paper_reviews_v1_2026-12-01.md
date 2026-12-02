# Review Independen REV20 — Paper Review PRISM 2025 dan Shimizu 2015 (PREV1)

> **Reviewer:** Antigravity (Gemini 4 Neon, XHigh — peran independen *read-only*, WORKPLAN v2 §3).
> **Tanggal:** 2026-12-01 | **Brief review:** `research_management/task_specs/REV20_review_paper_reviews.md` | **Brief penulisan:** `research_management/task_specs/PREV1_paper_reviews_Shimizu_PRISM.md`.
> **Dokumen yang direview (ditulis dua thread Claude terpisah):**
> 1. `literature/notes/paper_review_PRISM_Akkaya2025_v1_2026-12-01.md` (260 baris).
> 2. `literature/notes/paper_review_Shimizu2015_v1_2026-12-01.md` (317 baris; lengkap Bagian 0–8 saat diaudit).
>
> **Sumber primer yang dibaca dan diverifikasi langsung oleh reviewer (2026-12-01):**
> - **PRISM (Akkaya, Erdoğmuş & Akgün 2025):**
>   - Crossref REST API (`https://api.crossref.org/works/10.1093/bioinformatics/btaf468`).
>   - Europe PMC REST API metadata (`hasSuppl: N`) dan JATS XML teks penuh `PMC12512125` (§1–§8, Algoritma 1–4, Tabel 1–7, Funding, Data availability, Referensi).
>   - PMC HTML `PMC12512125` (verifikasi tanggal Received/Revised/Accepted dan Associated Data).
>   - Keempat gambar asli dari CDN PMC (`btaf468f1.jpg`–`btaf468f4.jpg`: Fig. 1–4).
> - **Shimizu et al. (2015):**
>   - Crossref REST API (`https://api.crossref.org/works/10.1186/1471-2105-16-S18-S6`).
>   - Europe PMC REST API metadata (`hasSuppl: Y`) dan JATS XML teks penuh `PMC4704467` (teks utama lengkap, Alg. 1, Tabel 1–2, Referensi, Declarations, Permissions).
>   - *Additional File 1* (`1471-2105-16-S18-S6-S1.pdf`, 10 halaman penuh: §1–§6, Tabel S1, Teorema S1, Alg. S1, Eq. S1, distribusi $w$) diunduh lewat API resmi Europe PMC (`supplementaryFiles?includeInlineImage=false`). *(Catatan: tautan unduhan biner langsung PMC `/articles/instance/...` terhalang halaman tunggu anti-bot dan tidak dilewati; dokumen diambil melalui REST API resmi Europe PMC.)*
>   - Keempat gambar asli dari CDN PMC (`1471-2105-16-S18-S6-1.jpg`–`4.jpg`: Fig. 1–4).
> - **Dokumen proyek yang dijadikan acuan:** `CLAUDE.md` (§3, §4, §7 2026-11-12/15/27), `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (§3a–§3e, Lampiran B), `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`, `literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md`, `MASTER_RESEARCH_PLAN.md` §5B, dan `internal_review/reviews/review_LIT1_PRISM_notes_v1_2026-11-25.md`.
>
> **Kepatuhan peran:** Tidak ada berkas lain di repositori yang diubah; tidak ada `git commit`/`push`. Semua cek numerik/simulasi aljabar reviewer bersifat in-memory (**SYNTHETIC**, bukan hasil di `experiments/results/`).

---

## Ringkasan Putusan

| Paper Review | Putusan | Kritis | Mayor | Minor | Ringkasan Inti |
|---|---|---:|---:|---:|---|
| **1. PRISM 2025** (`paper_review_PRISM_Akkaya2025_v1_2026-12-01.md`) | **TERIMA DENGAN REVISI** | 0 | 2 | 2 | Seluruh angka tabel (Tabel 2, 5–7), 12/12 kutipan verbatim, algoritma, dan metadata Crossref/PMC akurat 100%, tanpa DOI karangan. Namun: (1) §7 masih menyisakan potensi *overclaim* kebaruan J1/C1 serta belum sinkron penuh dengan `CLAUDE.md` §7 (2026-11-12/15/27) & `v7` §3a/§3d/§3e; (2) analisis Fig. 3 (baris 154) keliru karena grafik tidak dilihat, asimetri perangkat keras/jaringan PRISM vs 2PC terlewat, dan angka 1024 core / 4096 sampel dikutip tanpa penanda ekstrapolasi. |
| **2. Shimizu 2015** (`paper_review_Shimizu2015_v1_2026-12-01.md`) | **TERIMA DENGAN REVISI** | 0 | 2 | 3 | Bacaan teks penuh + seluruh 10 halaman Additional File 1 sangat dalam; pemetaan $\overline{TI} \equiv Z_i$, temuan cacat Alg. S1 ($b - a > 1$), ketimpangan $M \gg n$, salah satuan `"3 Gbyte"`, dan seluruh 7/7 kutipan serta Tabel 1–2 terverifikasi akurat. Namun: (1) pembacaan Fig. 3 (baris 162–163) mengandung kesalahan nilai pada $\theta = 0{,}9$ ($\sim 50\times$) dan keliru menyatakan titik $\theta = 0{,}7$ pada $x = 1, 10^6$ tidak tampak; (2) §7 (Q1, Q3, Tabel 7B) perlu diselaraskan penuh dengan `v7` §3a/§3b/§3d/§3e dan `CLAUDE.md` §7 agar bebas *overclaim* halus dan menyajikan *trade-off* WP4b secara seimbang. |

---

# Bagian I — Audit Review PRISM 2025 (`paper_review_PRISM_Akkaya2025_v1_2026-12-01.md`)

**Putusan:** **TERIMA DENGAN REVISI** (0 Kritis, 2 Mayor, 2 Minor).

## I.1 Rekapitulasi 5 Kriteria Brief REV20

| # | Kriteria REV20 | Status | Bukti Singkat |
|---|---|---|---|
| 1 | **Ketepatan** (isi, lokasi, angka) | **SEBAGIAN** | Seluruh angka Tabel 2, 5, 6, 7, §6, §7, Alg. 1–4, dan 12/12 kutipan §8 cocok 100% dengan `PMC12512125` XML/HTML. **Tetapi** analisis Fig. 3 (`baris 154`) keliru/terbalik terhadap gambar asli `btaf468f3.jpg` (**P-M2a**), dan angka 1024 core / 4096 sampel (`baris 147`) dikutip tanpa menandai bahwa itu ekstrapolasi di luar mesin 360 vCPU §6 (**P-M2c**). |
| 2 | **Kelengkapan** (ancaman, asumsi, batasan) | **SEBAGIAN** | Model ancaman, inkonsistensi "single-key" (§2.1) vs t-of-n (§5) vs kode N-of-N (`[catatan lama v2]`), bug Alg. 2 baris 9, serta celah ClinVar/Tabel 2 vs MUL-IN tertangkap tajam. **Tetapi** melewatkan asimetri perangkat keras/jaringan masif PRISM vs 2PC (**P-M2b**), ketidakkonsistenan alur dekripsi §4/Fig. 2 vs §5.2, konflik ClinVar §5.4.3 vs klaim *unlinkability* ADD-IN §5.3, ketiadaan kueri $Q[i]$ di *de novo*, dan kemiringan log-log Fig. 4 (**P-m1**). |
| 3 | **Relevansi untuk riset kita** (§7 vs `CLAUDE.md` §3 & §7, `v7` §3e, `lit2 v2`) | **SEBAGIAN** | Bagian §7.1 jujur menolak klaim "pertama threshold BFV penyakit langka", "single-key", dan "lebih cepat dari PRISM", serta mengakui C1 lebih lemah secara kunci. **Tetapi** Q&A J1 (`baris 230`), Tabel 7.2 (`baris 211–213`), dan `baris 222, 229` belum menyertakan daftar "jangan klaim" primitif `CLAUDE.md` §7 & `v7 §3e`, masih menyebut *counting bound* $I \le B$ sebagai "Inti J1" (bertentangan dengan `CLAUDE.md` §7 2026-11-15 & `v7 §3d #4`), dan belum memuat bocornya $\lvert \mathbf{q} \rvert$ + pemulihan $\mathbf{q}$ di C1 (`v7 §3a`, REV16-M2) (**P-M1**). |
| 4 | **Metadata & sitasi** (Crossref, tanpa DOI karangan) | **SETUJU** | Crossref (`10.1093/bioinformatics/btaf468`), Europe PMC (`PMC12512125`, `PMID 40848286`, `hasSuppl: N`), tanggal riwayat (PMC HTML), lisensi CC BY 4.0, dan seluruh sitasi sekunder (`Bajard 2017`, `Akgün 2021`, `Alanay 2014`, `Cheon 2024`, `Checri 2024`) terverifikasi 100%. 0 DOI karangan. OUP 403 ditandai jujur `[PERLU VERIFIKASI]`. Satu catatan sangat minor pada pendanaan (**P-m2**). |
| 5 | **Pemisahan fakta vs analisis** | **SETUJU (minor)** | Pemisahan `[FAKTA]`, `[ANALISIS]`, dan `[catatan lama v2]` konsisten di hampir seluruh dokumen; hanya sedikit pelabelan yang kurang seragam di §3.4 dan §5 (**P-m2**). |

## I.2 Temuan Bernomor — PRISM 2025

### KRITIS (0)
*(Tidak ditemukan temuan kritis.)*

### MAYOR (2)

- **P-M1 — Potensi *overclaim* kebaruan J1/C1 dan ketidakselarasan dengan `CLAUDE.md` §7 (2026-11-12, 2026-11-15, 2026-11-27) serta `security_refocus_proposal_v7` §3a/§3d/§3e (`paper_review_PRISM_Akkaya2025_v1_2026-12-01.md:211-213, 222, 229-230`)**
  - **Masalah & Bukti:**
    1. **Risiko *overclaim* pada jawaban "Apa baru di J1?" (`baris 230`):** Penulis menjawab: *"Bukan kuncinya. J1 menambah Enc2Share dengan noise flooding ..., keluaran 1 bit lewat MP-SPDZ, dan analisis kebocoran kueri berulang dengan Query Budget B"*. Tanpa kualifikasi eksplisit, kalimat ini berisiko terbaca seolah-olah primitif `Enc2Share`, rilis 1 bit, dan *Query Budget* adalah hal baru milik kita — padahal `CLAUDE.md` §7 (2026-11-12) dan `v7 §1` secara tegas **melarang** mengklaim masing-masing komponen tersebut sebagai baru (`Enc2Share`: Mouchet dkk. *PoPETs* 2021 §4.7; rilis 1 bit: Salem dkk. *PoPETs* 2019 & Pratapa & Essex 2024; *Query Budget*: Raisaro dkk. *JAMIA* 2017 & Salem 2019). Rumusan yang jujur harus menyatakan bahwa primitif-primitif itu sendiri sudah terbit, dan yang menjadi kontribusi J1 adalah **komposisi *end-to-end* + bukti simulasi formal + analisis kebocoran LD/probe**.
    2. **Ketiadaan pengingat daftar "jangan klaim" C1 dari `v7 §3e` (`baris 212, 222, 229`):** Tabel 7.2 (`baris 212`), §7.3 (`baris 222`: *"kita menegakkan w_min/τ_min/B secara teknis"*), dan Q&A (`baris 229`: *"offset Z_i depth 1 + kebijakan kueri"*) membedakan C1 dari PRISM tanpa mengingatkan pembaca/Sensei bahwa komponen C1 tersebut juga sudah ada di prior art lain (`Shimizu 2015`: offset $Z_i$ dan hitung ulang $|\mathbf{q}|$; `EdalatNejad 2023`: cek biner acak tanpa ZK di BFV; `lit2 v2` & `CLAUDE.md` §7 2026-11-27), dan posisi kebaruan C1 saat ini sangat sempit serta menunggu gerbang G-z (`v7 §3e`).
    3. **Kontradiksi terhadap `CLAUDE.md` §7 (2026-11-15) & `v7 §3d #4` (`baris 213`):** Tabel 7.2 menulis *"Inti J1 (counting bound I ≤ B; serangan probe sebagai motivasi)"*. Padahal pasca-review Codex (`CLAUDE.md` §7 2026-11-15) dan di `v7 §3d #4`, *counting bound* $I \le B$ (Teorema 1) sudah diturunkan menjadi **lemma sekunder**, bukan inti ukuran risiko J1 (yang memakai *attribute advantage*, *membership advantage*, rekonstruksi vs $B$, dan kueri hingga pengungkapan pertama).
    4. **Keterbatasan C1 di Tabel 7.2 belum memuat REV16-M2 (`baris 211`):** Baris `Keluaran` hanya menyebut RS pemegang kunci C1 melihat `"Z_i/c_i"`. Sesuai `v7 §3a` (REV16-M2), keterbatasan C1 yang wajib ditulis adalah RS juga belajar $|\mathbf{q}|$ dan dapat memulihkan sebagian besar vektor kueri biner-jarang $\mathbf{q}$ (*zero-row peeling*) dari satu kueri. Selain itu, perbandingan `"lebih lemah dari PRISM"` lebih tepat dibedakan per pihak: terhadap **RS tunggal** C1 lebih lemah (kunci tunggal vs komite), sedangkan terhadap **peneliti/klinisi** C1 melepas 1 bit (bukan plaintext seperti PRISM).
  - **Saran perbaikan:** Perbarui `baris 211–213, 222, 229–230` (dan tambahkan 1 kalimat pengingat di §7.1/§7.2 yang merujuk `CLAUDE.md` §7 dan `v7 §3e`) agar bebas *overclaim* dan 100% sinkron dengan `v7`.

- **P-M2 — Kesalahan analisis Gambar 3 (`baris 154`), terlewatnya asimetri perangkat keras/jaringan PRISM vs 2PC, dan angka proyeksi 1024 core yang tidak ditandai sebagai ekstrapolasi (`paper_review_PRISM_Akkaya2025_v1_2026-12-01.md:137, 142, 147, 154, 177-188`)**
  - **Masalah & Bukti:**
    1. **Analisis Fig. 3 (`baris 154`) keliru terhadap gambar asli:** Penulis (yang tidak membaca isi Gambar 1–4) menulis: *`"Beyond 256 samples" padahal rentang uji di caption Gbr. 3 adalah 16–256; klaim itu ekstrapolasi atau berasal dari titik yang tidak ada di gambar.`* Pemeriksaan langsung pada `btaf468f3.jpg` (Fig. 3, sumbu-x $2^4 = 16$ s.d. $2^8 = 256$) menunjukkan **sebaliknya**: pada $2^7 = 128$ sampel, ADD-IN (oranye) masih di bawah 2PC (hijau), tetapi **di antara 128 dan 256 sampel kurva ADD-IN menyilang ke atas 2PC pada ketiga ukuran varian**, sehingga pada titik uji $2^8 = 256$ (yang ada di gambar) 2PC **sudah lebih cepat** daripada ADD-IN ($1{,}6\text{M}$: $\approx 0{,}37$ vs $0{,}5\text{ min}$; $3{,}2\text{M}$: $\approx 0{,}65$ vs $0{,}95\text{ min}$; $6{,}4\text{M}$: $\approx 1{,}25$ vs $1{,}7\text{ min}$) dengan kemiringan log-log yang lebih landai. Jadi frasa PRISM `"beyond 256 samples"` bukan berasal dari titik di luar gambar, melainkan justru sedikit menggeser ke kanan titik balik yang sebenarnya sudah terjadi sebelum/pada 256 sampel.
    2. **Asimetri perangkat keras dan jaringan vs 2PC terlewat di §5 `[ANALISIS]` dan §6.3:** Tabel §5 (`baris 137, 142`) sudah mencatat bahwa PRISM berjalan di **360 vCPU AMD Genoa, 708 GB RAM, 256 thread** (komputasi sisi server saja, tanpa latensi jaringan), sedangkan 2PC Akgün dkk. 2021 berjalan di **dua server 44 vCPU / 176 GB RAM** (total 88 vCPU — $\sim 3\text{–}4\times$ lebih kecil) melintasi **WAN 127 ms / 154 Mbps**. Namun ketimpangan eksperimen yang sangat menguntungkan PRISM ini tidak pernah diangkat sebagai kelemahan di §5 maupun §6.3 (padahal dengan keunggulan sumber daya sebesar itu pun, 2PC tetap melampaui ADD-IN pada 256 sampel).
    3. **Angka 1024 core / 4096 sampel (`baris 147`) tidak ditandai sebagai proyeksi:** Mesin uji PRISM hanya punya **360 vCPU** (§6). Angka §7 (`7,05 min` res/dom dan `1,65 min` *de novo* pada 1024 core / 4096 sampel) konsisten dengan proyeksi linier sederhana dari titik 256 sampel / 256 thread di Fig. 3–4 ($\times (4096/256) / (1024/256) = \times 4$: $\approx 1{,}75 \times 4 = 7{,}0\text{ min}$ dan $\approx 0{,}40 \times 4 = 1{,}60\text{ min}$), bukan pengukuran aktual. Mengutipnya di bawah subjudul *"Angka utama (persis dari paper)"* tanpa keterangan `[ANALISIS: proyeksi di luar mesin uji 360 vCPU]` berpotensi menyesatkan pembaca.
  - **Saran perbaikan:** Koreksi `baris 154` berdasarkan Fig. 3, beri catatan ekstrapolasi pada angka 1024 core (`baris 147`), dan tambahkan poin asimetri perangkat keras/jaringan PRISM vs 2PC ke §5 `[ANALISIS]` dan §6.3.

### MINOR (2)

- **P-m1 — Detail kelengkapan isi paper dan inkonsistensi internal PRISM yang belum dicatat (`paper_review_PRISM_Akkaya2025_v1_2026-12-01.md:84, 105, 107, 151`)**
  - **Bukti:**
    1. **Inkonsistensi alur pengiriman ciphertext hasil (§4/Fig. 2 vs §5.2):** §4 dan `btaf468f2.jpg` (Fig. 2) menunjukkan cloud mengirim ciphertext hasil langsung ke rumah sakit anggota panitia, lalu anggota panitia mengirim dekripsi parsial ke peneliti; sebaliknya, §5.2 menulis bahwa **peneliti** menerima ciphertext hasil dari cloud lalu mengirimkannya ke minimal $t$ anggota panitia. Review (`baris 107`) hanya merangkum alur §4/Fig. 2.
    2. **Konflik §5.4.3 (ClinVar) dengan §5.3 ADD-IN:** `baris 84` sudah tepat menyoroti konflik saringan ClinVar §5.4.3 dengan keluaran jumlah MUL-IN, tetapi konflik yang sama juga berlaku untuk ADD-IN karena §5.3 mengklaim vektor teracak ADD-IN `"does not link them to their original location"` (tanpa tautan lokasi/identitas varian, penyaringan otomatis terhadap ClinVar juga tidak dijelaskan mekanismenya).
    3. **Filter *de novo* tanpa vektor kueri $Q[i]$:** §3.3 langkah 3 (`baris 105`) menyebut peneliti mengirim kueri terenkripsi; di Alg. 3–4 (*de novo*), tidak ada vektor kueri $Q[i]$ (masukan hanya himpunan *affected* $V_a$ dan *unaffected* $V_u$).
    4. **Klaim "flatter growth" pada Fig. 4 (`baris 151`):** Pada plot log-log `btaf468f4.jpg` (Fig. 4), kurva ADD-IN dan MUL-IN memiliki kemiringan yang nyaris sejajar (keduanya $\Theta(s)$, cocok dengan Tabel 4: $2a+4u$ penjumlahan); ADD-IN hanya lebih landai pada skala linier karena faktor konstanta $\sim 20\times$ lebih kecil.

- **P-m2 — Kelengkapan kecil di Metadata, rentang `(−1, 1 − s)`, Depth J1, dan konsistensi tag `[FAKTA]`/`[ANALISIS]` (`paper_review_PRISM_Akkaya2025_v1_2026-12-01.md:53, 110-119, 145-151, 209`)**
  - **Bukti:**
    1. §1 Funding (`baris 53`) melewatkan `Open Access Publication Fund of the University of Tübingen` (tercantum di §Funding `PMC12512125` dan Crossref `funder`).
    2. §3.4 (`baris 110–119`) tidak mencantumkan tag `[FAKTA]` pada judul subbagian, dan `baris 119` menggabungkan fakta Tabel 3–4 dengan analisis tafsiran simbol $v$ dalam satu butir tanpa penanda `[ANALISIS]`; §5 daftar angka (`baris 145–151`) juga tidak memakai tag `[FAKTA]` secara eksplisit.
    3. Pada `baris 116`, catatan tentang rentang `"(−1, 1 − s)"` di §4.3 dapat diperjelas bahwa selain kurang faktor 2 (dua digit alel), ujung `1 − s` bahkan meleset 1 satuan untuk satu digit sekalipun (minimum 1 digit = `−s`, bukan `1 − s`) serta batas bawah/atas ditulis terbalik.
    4. Pada Tabel 7.2 (`baris 209`), baris `Depth = 1` tepat untuk C1/evaluasi inti, tetapi di J1 (`v7 §3c`) terdapat catatan kemungkinan depth 2 atau penyesuaian $\log_2 q$ / $n = 16384$ bila *masking* + *flooding* + $t$ MPC diterapkan.

---

# Bagian II — Audit Review Shimizu et al. 2015 (`paper_review_Shimizu2015_v1_2026-12-01.md`)

**Putusan:** **TERIMA DENGAN REVISI** (0 Kritis, 2 Mayor, 3 Minor).

## II.1 Rekapitulasi 5 Kriteria Brief REV20

| # | Kriteria REV20 | Status | Bukti Singkat |
|---|---|---|---|
| 1 | **Ketepatan** (isi, lokasi, angka) | **SEBAGIAN** | Definisi 1, pemetaan $\overline{TI} \equiv Z_i$, Alg. 1, Tabel 1–2, Tabel S1 (24 baris dicek), seluruh 7/7 kutipan verbatim §8, temuan salah satuan `"3 Gbyte"`, typo `n = 813` (Tabel 1), typo `n = 41550/41500` (Fig. 4), dan kegagalan Alg. S1 untuk $b - a > 1$ **terverifikasi akurat**. **Tetapi** pembacaan Fig. 3 (`baris 162–163`) meleset $\sim 50\times$ pada $\theta = 0{,}9$ dan keliru menyatakan titik $\theta = 0{,}7$ pada $x = 1, 10^6$ tidak tampak (**S-M1**). |
| 2 | **Kelengkapan** (ancaman, asumsi, batasan, AF1) | **SETUJU (minor)** | Seluruh 6 bagian *Additional File 1* (§1 NIZK, §2 *sign-preserving randomization*, §3 Tabel S1, §4 Teorema S1 + Alg. S1, §5 penurunan Fig. 3, §6 distribusi $w$) dibaca dan dianalisis mendalam. Hanya beberapa detail teknis tambahan yang memperkaya kelengkapan: batas $O = \emptyset$ dan $\theta = 1$ pada Alg. S1 (**S-m1**), kasus tepi $\mathbf{0}/\mathbf{0}$ (Guard 1), optimasi tabel dekripsi non-negatif AF1 §3, koneksi AF1 §2 dengan REV16-K1, dan cacat eksponen $w_i^L$ pada Eq. (5) Shimizu (**S-m2**). |
| 3 | **Relevansi untuk riset kita** (§7 vs `CLAUDE.md` §3 & §7, `v7` §3e, `lit2 v2`) | **SEBAGIAN** | §7A sangat jujur dan lengkap (9 komponen *prior art* termasuk kesimpulan SNP Shimizu). **Tetapi** Q1 (`baris 293–294`) & Ringkasan (`baris 59–61`) masih kurang kualifikasi *prior art* lain (`EdalatNejad 2023`, `SQUiD 2024`, `Mouchet 2021`), Q3 (`baris 298–300`) tidak menyajikan keunggulan privasi WP4b-A atas C1 BFV sesuai `v7 §3b`, dan Tabel 7B belum memuat REV16-M2 (bocornya $\lvert \mathbf{q} \rvert$ + pemulihan $\mathbf{q}$), cloud/K2 C1, maupun batas $\tau_{\min}$ hanya memblokir $c \le 1$ (**S-M2**). |
| 4 | **Metadata & sitasi** (Crossref, tanpa DOI karangan) | **SETUJU (minor)** | 11 penulis, judul, venue, DOI `10.1186/1471-2105-16-S18-S6`, PMID `26678650`, PMCID `PMC4704467`, lisensi CC BY 4.0, URL `github.com/aistcrypt/Lifted-ElGamal`, serta sitasi sekunder (`Sakai 2013`, `Essex 2019`, `EdalatNejad 2023`, paten Brainlab) seluruhnya terverifikasi. 0 DOI karangan. Catatan sangat minor pada asal kolom metadata Crossref vs PMC (**S-m3**). |
| 5 | **Pemisahan fakta vs analisis** | **SETUJU (minor)** | Konvensi `[FAKTA]` vs `[ANALISIS]` dijaga sangat disiplin, termasuk melabeli simulasi cepat Alg. S1 secara transparan sebagai `SYNTHETIC` di luar `experiments/results/`. Hanya beberapa tag kecil yang bisa dirapikan (**S-m3**). |

## II.2 Temuan Bernomor — Shimizu et al. 2015

### KRITIS (0)
*(Tidak ditemukan temuan kritis.)*

### MAYOR (2)

- **S-M1 — Pembacaan Fig. 3 meleset $\sim 50\times$ pada $\theta = 0{,}9$ dan keliru menyatakan titik $\theta = 0{,}7$ pada $x = 1, 10^6$ tidak tampak (`paper_review_Shimizu2015_v1_2026-12-01.md:162-163`)**
  - **Masalah:** `baris 162–163` menulis:
    > *`Fig. 3 (dibaca dari grafik, orde besaran): untuk x = 10^6, batas atas ±10⁻¹³ (θ = 0,7, titik x = 10^5), ±10⁻²⁰ (θ = 0,8), ±10⁻²⁸ (θ = 0,9), ±10⁻³¹ (θ = 1). Titik θ = 0,7 pada x = 1 dan x = 10^6 tidak tampak di grafik.`*
  - **Bukti (verifikasi visual pada `1471-2105-16-S18-S6-3.jpg` + evaluasi eksak persamaan (S1) AF1 §5 hlm. 4 dengan $\ell = 166, w = 0{,}28$):**

    | $\theta$ | Nilai eksak Eq. (S1) $x = 1$ | Nilai eksak Eq. (S1) $x = 10^5$ | Nilai eksak Eq. (S1) $x = 10^6$ | Pembacaan review (`baris 162–163`) | Status |
    |---|---:|---:|---:|---|---|
    | `0,7` | $1{,}18 \times 10^{-18}$ | $1{,}18 \times 10^{-13}$ | **$1{,}18 \times 10^{-12}$** | `±10⁻¹³ (titik x=10⁵)`; `x=1, 10⁶ tidak tampak` | **Keliru** — kedua titik `+` merah tampak tepat di tepi sumbu kiri ($10^{-18}$) dan kanan ($10^{-12}$), terpotong setengah oleh garis sumbu |
    | `0,8` | $2{,}31 \times 10^{-26}$ | $2{,}31 \times 10^{-21}$ | **$2{,}31 \times 10^{-20}$** | `±10⁻²⁰` | Cocok |
    | `0,9` | $4{,}99 \times 10^{-33}$ | $4{,}99 \times 10^{-28}$ | **$4{,}99 \times 10^{-27}$** | `±10⁻²⁸` | **Keliru ($\sim 50\times$ / 1,7 dekade)** — titik `*` biru di $x = 10^6$ jelas di antara $10^{-27}$ dan $10^{-26}$; $5 \times 10^{-28}$ adalah nilai pada $x = 10^5$ |
    | `1,0` | $6{,}13 \times 10^{-38}$ | $6{,}13 \times 10^{-33}$ | **$6{,}13 \times 10^{-32}$** | `±10⁻³¹` | Dekat pada skala log ($\log_{10} = -31{,}21$), namun lebih akurat ditulis `≈ 6 × 10⁻³²` (atau `10⁻³²–10⁻³¹`) |

  - **Saran perbaikan:** Perbaiki angka orde besaran Fig. 3 pada `baris 162–163` menjadi $\approx 10^{-12}$ ($\theta = 0{,}7$), $\approx 2 \times 10^{-20}$ ($\theta = 0{,}8$), $\approx 5 \times 10^{-27}$ ($\theta = 0{,}9$), dan $\approx 6 \times 10^{-32}$ ($\theta = 1{,}0$) untuk $x = 10^6$, serta hapus pernyataan keliru bahwa titik $\theta = 0{,}7$ pada $x = 1$ dan $x = 10^6$ tidak tampak (cukup catat menempel di tepi sumbu).

- **S-M2 — Ketidakselarasan dengan `security_refocus_proposal_v7` §3a/§3b/§3d/§3e dan *overclaim* halus pada §7 (`paper_review_Shimizu2015_v1_2026-12-01.md:59-61, 277-280, 293-294, 298-300`)**
  - **Masalah & Bukti:**
    1. **Kualifikasi *prior art* hilang pada Q1 (`baris 293–294`) dan Ringkasan (`baris 59–61`):** Q1 menjawab *"Kontribusi kami ada pada setting (varian langka REAL, τ kecil), skema (BFV SIMD depth 1, satu ciphertext per vektor), dan—di J1—penggantian dummy padding dengan Enc2Share + MPC"*. Kalimat ini menghilangkan kualifikasi wajib dari `CLAUDE.md` §7 (2026-11-12, 2026-11-27) dan `v7 §3e`:
       - Evaluasi Tversky/Jaccard + cek biner acak tanpa ZK + hitung ulang $|\mathbf{q}|$ di BFV sudah ada di **EdalatNejad dkk. (*PoPETs* 2023, Alg. 4–5)** (disebut di Tabel 7B `baris 276`, tetapi tidak muncul di Q1 maupun Ringkasan);
       - Kedua sisi terenkripsi HE lattice di cloud sudah ada di **SQUiD (2024, Fig. 4D)** dan **Kim & Lauter (2015)**;
       - `Enc2Share` sudah ada di **Mouchet dkk. (*PoPETs* 2021 §4.7)**;
       - Posisi kebaruan C1 sangat sempit dan masih menunggu keputusan gerbang **G-z** (`v7 §3e`, opsi 1/2/3).
    2. **Jawaban Q3 tentang WP4b (`baris 298–300`) tidak seimbang menurut `v7 §3b` (REV16-K1/M1/M2):** Q3 hanya memaparkan kelebihan BFV atas HE aditif (cek biner non-interaktif, SIMD *packing*), tanpa menyebutkan sisi sebaliknya yang diwajibkan `v7 §3b`: pada pola Shimizu / baseline **WP4b-A** (Paillier 3072-bit, klinisi memegang kunci), **kueri $\mathbf{q}$ tersembunyi dari RS tanpa asumsi non-kolusi**, sedangkan di C1 BFV single-key RS belajar $c_i, |\mathbf{q}|$, dan dapat memulihkan sebagian besar $\mathbf{q}$ biner-jarang (`v7 §3a`, REV16-M2). Perlu dicatat juga bahwa WP4b-A hanyalah batas bawah biaya evaluasi $\llbracket Z_i \rrbracket$ (tanpa perbandingan interaktif 1 bit maupun NIZK $O(L)$) dan bahwa komparasi BFV vs HE aditif sendiri sudah pernah terbit (EdalatNejad Fig. 8; Titus 2018; `v7 §3e`).
    3. **Ketidaklengkapan Tabel 7B dan Q2 terhadap `v7 §3a/§3d` (`baris 277–280, 295–297`):**
       - `baris 277`: hanya menyebut pemegang kunci C1 melihat `"Z_i / c_i"`, belum mencantumkan bocornya $|\mathbf{q}|$ dan pemulihan sebagian besar $\mathbf{q}$ (*zero-row peeling*, `v7 §3a` REV16-M2).
       - `baris 278`: menulis `"C1 single-key"` tanpa menyebut keberadaan cloud, asumsi non-kolusi cloud $\perp$ RS, serta model klinisi jahat terbatas pada nilai $\mathbf{q}$ (K2, `v7 §3a`); di kolom Shimizu belum ditulis bahwa model ancaman mereka mencakup *malicious user* (via NIZK).
       - `baris 280` & Q2 (`baris 295–297`): belum menyebut keterbatasan keras kebijakan kita (`CLAUDE.md` §7 2026-11-27, T2/WP10, `v7 §3d`): lantai $\tau_{\min} > 1/w_{\min}$ **hanya memblokir kueri $c \le 1$** (probe polos dan padding nol), **tidak** menahan *group testing* ($c \ge 2$) maupun padding positif ($v \ge \tau w_{\min}$).
  - **Saran perbaikan:** Tambahkan kualifikasi *prior art* (`EdalatNejad 2023`, `SQUiD 2024`, `Mouchet 2021`, gerbang G-z `v7 §3e`) di Ringkasan & Q1, lengkapi *trade-off* dua arah WP4b di Q3 sesuai `v7 §3b`, dan sinkronkan Tabel 7B (`baris 277–280`) + Q2 dengan `v7 §3a/§3d`.

### MINOR (3)

- **S-m1 — Penyempurnaan batas aljabar pada analisis Alg. S1 dan bukti Teorema S1 (`paper_review_Shimizu2015_v1_2026-12-01.md:51, 171-179`)**
  - **Bukti (verifikasi aljabar & uji in-memory SYNTHETIC reviewer):**
    1. Temuan utama penulis review bahwa Alg. S1 harfiah (dengan $\hat{q}$ pasca-loop, $\overline{TI}(p, \hat{q}) = -d \le 0$) gagal saat $b - a > 1$ dan benar 100% saat $b - a = 1$ **terkonfirmasi penuh** (uji SYNTHETIC kami: 200/200 benar untuk $\tau \in \{4/5, 1/2, 2/3\}$; gagal 18/200 pada $7/10$, 82/200 pada $1/5$, 151/200 pada $1/20$; dan versi pra-loop $\overline{TI} > 0$ gagal bahkan pada $4/5$ dan $1/2$).
    2. Namun syarat `|b − a| ≤ 1` (`baris 51, 174`) mencakup kasus $a = b = 1$ ($\theta = 1{,}0$), padahal pada $\theta = 1{,}0$ nilai $\overline{TI}(p, q) \le 0$ selalu (AF1 Tabel S1: `(0, −166)`) sehingga kueri *hit* $\overline{TI} > 0$ tidak pernah eksis; syarat tepatnya (untuk $0 < a < b$) adalah **$b - a = 1$**, disertai syarat bahwa loop `while` benar-benar melintasi 0 sebelum himpunan $O$ habis. (Pada $\theta < 0{,}5$ dan vektor cukup padat — melanggar asumsi AF1 hlm. 3 `"considering that θ > 0.5"` — loop `while` Alg. S1 sering mengosongkan $O$ tanpa pernah mencapai $\overline{TI} \le 0$: pada uji SYNTHETIC $\ell = 100$, kepadatan $0{,}4$, $O$ habis pada 291/500 percobaan di $\tau = 1/5$ dan 500/500 di $\tau = 1/20$.)
    3. Pada catatan 1 (`baris 172`), penukaran indeks di bukti Teorema S1 (AF1 hlm. 3) terjadi pada **kedua** kasus, bukan hanya kasus pertama: kasus kedua ($p_i = \tilde{q}_i = 0$) juga terbalik menulis $|\tilde{q}| = |q| + 1$ alih-alih $|q| = |\tilde{q}| + 1$. Selain itu, pada $\beta = 0$ (baris `α=1,0, β=0,0` di Tabel S1), $\lambda_3 = 0$ sehingga arah "jika dan hanya jika" Teorema S1 tidak ketat (aman untuk Jaccard karena $\alpha = \beta = 1 > 0$).

- **S-m2 — Detail teknis tambahan dari teks utama & AF1 yang layak dilengkapi (`paper_review_Shimizu2015_v1_2026-12-01.md:114-147, 159, 166-195, 269-290`)**
  - **Bukti:**
    1. **Kasus tepi $\mathbf{0}/\mathbf{0}$ (Guard 1):** Shimizu (Def. 1, Alg. 1) tidak melarang $p = \mathbf{0}$ atau $q = \mathbf{0}$ (NIZK hanya memeriksa $q_i \in \{0,1\}$; bagian *Security analyses* bahkan mengirim $q = \mathbf{0}$). Bila $p = q = \mathbf{0}$, $TI(\mathbf{0},\mathbf{0}) = 0/0$ tak terdefinisi namun $\overline{TI} = 0 \ge 0$ memicu hit palsu — pembeda konkret tambahan dengan Guard 1 kita (`CLAUDE.md` §3A).
    2. **Optimasi rentang dekripsi AF1 §3 (hlm. 2):** AF1 §3 menjelaskan alasan kolom terakhir Tabel S1 hanya mencacah nilai $\ge 0$ (`167` dari `831`): klien jujur cukup memeriksa tabel logaritma diskret *lifted* ElGamal atas nilai non-negatif $[0, \max]$ untuk mendeteksi tanda $\ge 0$, tetapi klien *curious* tetap dapat membangun tabel penuh $[-664, 166]$ untuk membaca seluruh nilai negatif $\overline{TI}$.
    3. **Koneksi AF1 §2 (`r1·TĪ + r2`) dengan `v7 §3b` (REV16-K1):** *Sign-preserving randomization* Shimizu di AF1 §2 ($r_1 \overline{TI} + r_2$, $0 \le r_2 < r_1$) adalah preseden langsung bagi randomisasi $\rho Z_i + s$ yang baru dicabut di `v7 §3b` (REV16-K1); layak dicatat di §7C bahwa Shimizu pun tidak mengimplementasikan maupun mengkuantifikasinya.
    4. **Catatan kecil pada persamaan Shimizu:** (i) Pada Eq. (5) Shimizu (kueri berulang $L$ kali), prior $w_i$ masuk ke dalam hasil kali $\prod_{j=1}^L$ (menjadi $w_i^L$, bukan $w_i$ sekali seperti posterior Bayes eksak), sehingga penyerang simulasi di Fig. 4 sebenarnya suboptimal pada $L$ besar; (ii) pada definisi $f_p$ di teks utama Shimizu tertulis typo `Pr(Y = p)` (review membetulkannya diam-diam ke `Pr(Y = q)` di `baris 159` — sebaiknya beri catatan `[sic]` singkat).

- **S-m3 — Provenance sumber di §1 Metadata dan kerapian kecil tag `[FAKTA]`/`[ANALISIS]` (`paper_review_Shimizu2015_v1_2026-12-01.md:67-76, 231-241`)**
  - **Bukti:**
    1. `baris 67` menulis `[FAKTA, Crossref 10.1186/1471-2105-16-S18-S6, dicek 2026-12-01]` di atas seluruh daftar §1, padahal `PMID/PMCID`, lisensi (**CC BY 4.0** dari PMC XML `<permissions>`; pada JSON Crossref field `license` bernilai `None`), keterangan suplemen GIW/InCoB 2015 (Declarations), dan `Kode/data` berasal dari PMC/paper, bukan Crossref. Tanggal daring Crossref (`9 Desember 2015`) juga layak ditambahkan.
    2. Di §6 (`baris 237–241`, *Kelemahan yang diakui penulis*), tidak ada tag `[FAKTA]` di judul subbagian (berbeda dengan `Kelebihan` di `baris 231` dan `Kelemahan temuan saya` di `baris 243`). Sangat minor.

---

## Ringkasan Pengecekan Crossref & Integritas Sitasi (Kedua Paper)

| Paper | DOI | Crossref API (2026-12-01) | Europe PMC / PMC | DOI Karangan |
|---|---|---|---|---|
| **PRISM (Akkaya, Erdoğmuş & Akgün 2025)** | `10.1093/bioinformatics/btaf468` | Cocok (*Bioinformatics* 41(10), `btaf468`, online 2025-08-23, print 2025-10-02, CC BY 4.0) | `PMC12512125`, `PMID 40848286`, `hasSuppl: N` | **0** |
| **Shimizu et al. (2015)** | `10.1186/1471-2105-16-S18-S6` | Cocok (*BMC Bioinformatics* 16(S18), `S6`, 11 penulis, online 2015-12-09) | `PMC4704467`, `PMID 26678650`, `hasSuppl: Y` (AF1 10 hlm.), CC BY 4.0 | **0** |

Seluruh sitasi eksternal di kedua review cocok dengan daftar referensi paper masing-masing, `CLAUDE.md` §4, atau `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`. Tidak ditemukan fabrikasi DOI, angka, maupun kutipan di kedua dokumen.
