# Review Independen REV11 — Catatan PRISM (LIT1, karya Claude)

> **Reviewer:** Antigravity (Gemini 4 Neon, XHigh — peran independen *read-only*, WORKPLAN v2 §3).
> **Tanggal:** 2026-11-25 | **Brief:** `research_management/task_specs/REV11_review_LIT1_PRISM.md`.
> **Dokumen yang direview:** `literature/notes/review_PRISM_Akkaya2025_v1_2026-11-25.md` (365 baris; brief asal `research_management/task_specs/LIT1_PRISM_paper_code_review.md`).
> **Sumber kebenaran yang diperiksa langsung:**
> - Teks penuh HTML `PMC12512125` (*Bioinformatics* 41(10), `btaf468`, `doi:10.1093/bioinformatics/btaf468`, PMID `40848286`, CC BY 4.0) beserta keempat gambar aslinya (`btaf468f1.jpg`–`btaf468f4.jpg`).
> - Kode sumber `https://github.com/mdppml/PRISM` pada commit `f67470aee23dbd774b7cae92943e008a13f5f9ca` (29 Jul 2025, 57 commit, total 1.907 baris; di-clone ke `/tmp/rev11_prism` di luar repo, hanya dibaca — tanpa build/eksekusi/instalasi dependensi).
> - Dokumen kanonik & audit proyek: `CLAUDE.md` §3–§4, `MASTER_RESEARCH_PLAN.md` §3 & §5A, `SLR_Research_Gap_Analysis.md` §1(a) & §2, `SLR_dan_Roadmap_PhD_3Tahun.md` §1(a) & §2, `research_management/STATUS.md`, `internal_review/reviews/citation_audit_v1_2026-11-25.md`, dan `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md`.
> **Kepatuhan peran:** Tidak ada berkas lain di repo yang diubah, tidak ada kode PRISM yang disalin ke repo, dan tidak ada `git commit`/`push`.

---

## 1. Ringkasan Eksekutif

Secara keseluruhan, catatan LIT1 (`review_PRISM_Akkaya2025_v1_2026-11-25.md`) **sangat solid, jujur, dan teliti**: seluruh angka paper yang dikutip (22 kelompok angka lintas Abstrak, §4–§8, dan Tabel 1–7) cocok 100% dengan `PMC12512125`; hampir seluruh 25 rujukan `path:baris` ke commit `f67470a` akurat sampai nomor barisnya; keempat klaim ketidakcocokan paper vs kode terkonfirmasi benar (bukan berlebihan); dan tiga temuan koreksi terhadap dokumen kanonik kita di §7.5 (atribusi keliru `"Following PRISM"` untuk spike-in ClinVar, mitos singkatan `"TFHE"`, serta deskripsi ADD-IN yang terlalu sempit di `MASTER` §3) bernilai tinggi dan mencegah salah kutip serius di naskah C1/J1.

Namun, audit independen menemukan **1 temuan KRITIS**, **4 temuan PENTING**, dan **7 temuan MINOR** yang perlu diperbaiki sebelum catatan ini dijadikan rujukan belajar final atau dasar revisi dokumen kanonik:
1. **(KRITIS)** Analisis *wrap-around* untuk `t = 7.340.033` di baris 133 dan 298 keliru menganggap `t > 6.400.000` mencegah *wrap-around* pada MUL-IN dan menyamakannya dengan Guard 2 kita — padahal `GetPackedValue()` di OpenFHE bertanda dalam $[-(t-1)/2, +(t-1)/2] = [-3.670.016, +3.670.016]$ dan Guard 2 kita mewajibkan batas $\le (t-1)/2$.
2. **(PENTING)** Pengecekan Tabel 3–4 (baris 160, 169, 262) baru memeriksa 3 dari 8 rumus dan melabelinya "cocok", padahal 2 rumus penjumlahan MUL-IN di paper (`6s + v − 1` dan `2u + v`) mencampur operasi per-blok dengan `EvalAddMany` lintas-blok (`v − 1`).
3. **(PENTING)** K11 (baris 260) menyamaratakan "Sampel > 4 adalah salinan `sample_c`" padahal pada *de novo* (`readData.h:241-254`) sampel `5..s/2` (*affected*) mengulang `sample_1..4` secara siklik.
4. **(PENTING)** Pseudokode Algoritma 2 baris 9 di paper sendiri mengandung kesalahan matematis (`SUB(R, E(s))` alih-alih `E(2s)`), yang dikoreksi kode di `readData.h:130`, namun belum dijelaskan eksplisit pada §3.2 / K10.
5. **(PENTING)** Beberapa istilah genomik & FHE modern belum dijelaskan dengan "bahasa bayi" untuk mahasiswa S3 berlatar kriptografi klasik, dan 1 baris Markdown (baris 160) memiliki sintaks tebal bersarang yang rusak.

**Rekomendasi keseluruhan:** **TERIMA DENGAN REVISI TERARAH (v2)** — catatan sangat layak dipakai setelah 1 temuan kritis + 4 temuan penting (+ perbaikan Markdown baris 160) dirapikan.

---

## 2. Rekapitulasi Verdict Pertanyaan 1–6

| # | Aspek yang Direview | Verdict | Ringkasan Bukti |
|---|---|---|---|
| **1** | **Angka paper** (sampel ≥ 15) | **SETUJU** | 22/22 kelompok angka paper (17×/22×, 1,831/1,827 menit, 15 s / 4 menit 14 s, 1,5 s / 33 s, Tabel 1–7, dataset, mesin, setup 2PC) cocok 100% dengan `PMC12512125`. |
| **2** | **Klaim kode** (`path:baris`, sampel ≥ 10) | **SEBAGIAN** | 25 rujukan `path:baris` dan struktur API terverifikasi akurat pada commit `f67470a`, **tetapi** analisis `t > 6,4M` & Guard 2 (baris 133, 298) keliru secara matematis/OpenFHE (K-1), K11 tidak membedakan *de novo* (P-2), dan cek Tabel 3–4 (baris 169, 262) tidak lengkap (P-1). |
| **3** | **Klaim "paper vs kode tidak cocok"** | **SETUJU** | Keempat klaim (t-of-n vs N-of-N, §2.1 "single-key" vs §5, Tabel 2 MUL-IN lapor nama gen, "TFHE" absen di teks & gambar) seluruhnya **benar dan proporsional**; tidak berlebihan. |
| **4** | **Klaim tentang dokumen kanonik kita (§7.5)** | **SETUJU** | Ketiga koreksi substantif (`Following PRISM` ClinVar, `"TFHE"`, deskripsi ADD-IN) 100% benar pada `CLAUDE.md:55`, `MASTER_RESEARCH_PLAN.md:48,111`, `SLR-EN:38`, `SLR-ID:61`. Catatan minor: `"t-of-n"` di baris 342 tidak tertulis verbatim di dokumen kanonik kita (hanya `"Threshold BFV"`). |
| **5** | **Bahasa bayi & kejelasan** | **SEBAGIAN** | Analogi tepat dan contoh hitungan tangan (§3.2, §3.3) benar serta berlabel `(ilustrasi)`, **tetapi** masih ada ~12 istilah genomik/FHE modern tanpa penjelasan awam atau glosarium (P-4), dan `t − 37` muncul sebelum *t* dijelaskan. |
| **6** | **Sitasi/angka tak bersumber, PMCID/DOI, Markdown** | **SEBAGIAN** | Tidak ada sitasi/DOI/PMCID/PMID karangan. Namun terdapat 1 Markdown rusak (baris 160), 1 klaim melampaui/keliru (baris 133, 298), 1 klaim kecocokan terlalu luas (baris 262), dan minor ketidakkonsistenan rujukan. |

---

## 3. Verifikasi Rinci per Pertanyaan

### Pertanyaan 1 — Audit Angka Paper (22 Sampel Verifikasi) — Verdict: **SETUJU**

Seluruh angka berikut di `literature/notes/review_PRISM_Akkaya2025_v1_2026-11-25.md` dicocokkan langsung terhadap HTML `PMC12512125`:

| # | Klaim Angka di LIT1 (`berkas:baris`) | Nilai di `PMC12512125` + Lokasi | Status |
|---|---|---|---|
| 1 | Percepatan hingga `17×` (resesif/dominan) (`LIT1:18, 154`) | `up to a 17×` (Abstrak, §1, §7, §8) | Cocok |
| 2 | Percepatan hingga `22×` (*de novo*) (`LIT1:18, 154`) | `up to 22×` (Abstrak, §1, §7, §8) | Cocok |
| 3 | Anggota *Key Management Committee* `3–5` (`LIT1:41`) | `(e.g. 3–5 members)` (§5.1) | Cocok |
| 4 | Tabel 1 pengkodean `./.`→`00`, `0/0`→`00`, `x/0`→`01`, `x/x`→`10` (`LIT1:52-57`) | Persis 4 baris (§4.1 Tabel 1) | Cocok |
| 5 | Mesin Google Cloud: `360 vCPU`, `AMD Genoa`, `708 GB RAM` (`LIT1:123`) | `360 vCPUs, AMD Genoa, 708 GB RAM` (§6) | Cocok |
| 6 | Keamanan `128-bit` (`LIT1:125`) | `128-bit security level` (§4.2, §6) | Cocok |
| 7 | Multiplicative depth `2` (ADD-IN) dan `12` (MUL-IN) (`LIT1:126`) | `multiplicative depth 2 (ADD-IN) or 12 (MUL-IN)` (§6) | Cocok |
| 8 | Multithreading OpenMP `256 thread` (`LIT1:130`) | `multithreading (256 threads)` (§6, §7) | Cocok |
| 9 | Data nyata: eksom `6 pasien` *cerebrofaciothoracic dysplasia*, VEP `Ensembl 91`, `hg19`, `freq < 5%` (`LIT1:136`) | `six cerebrofaciothoracic dysplasia patients`, `VEP (Ensembl 91, hg19)`, `rare (freq < 5%)` (§6.1) | Cocok |
| 10 | Tabel 2 Trio 1: `860 / 967 / 1053` rare variants, `12` revealed, gen `TMCO1, MUC12, UBXN11`, `1,831 menit` (`LIT1:146`) | Persis cocok pada 3 baris Trio 1 (§6.1 Tabel 2; orang tua `N/R`) | Cocok |
| 11 | Tabel 2 Trio 2: `1062 / 906 / 1035` rare variants, `7` revealed, gen `TMCO1, MUC12`, `1,827 menit` (`LIT1:147`) | Persis cocok pada 3 baris Trio 2 (§6.1 Tabel 2; orang tua `N/R`) | Cocok |
| 12 | `1,6M varian / 128 sampel` (res/dom): ADD-IN `15 s` vs MUL-IN `4 menit 14 s` (`LIT1:155`) | `15 s versus 4 min 14 s` (§7; $254/15 \approx 16{,}93$) | Cocok |
| 13 | `6,4M varian / 16 sampel` (*de novo*): ADD-IN `1,5 s` vs MUL-IN `33 s` (`LIT1:156`) | `1.5 s versus 33 s` (§7; $33/1{,}5 = 22$) | Cocok |
| 14 | `1024 core`, `4096 sampel / 6,4M varian`: `7,05 menit` (res/dom), `1,65 menit` (*de novo*) (`LIT1:157`) | `7.05 min recessive/dominant, 1.65 min de novo` (§7) | Cocok |
| 15 | Setup 2PC (Akgün dkk. 2021): 2 server Google Cloud, `44 vCPU`, `176 GB RAM`, `127 ms`, `154 Mbps`; rentang uji `16–256` sampel (`LIT1:158`) | `44 vCPUs, 176GB RAM, 127 ms latency, 154 Mbps bandwidth`; Gbr. 3: `1.6M, 3.2M, 6.4M`, `16 to 256` (§6.2) | Cocok |
| 16 | Tabel 3 (Res/dom): Mult `4s − 1` / `2s + 1`; Add `6s + v − 1` / `8·s` (`LIT1:164-165`) | Persis cocok (§7 Tabel 3) | Cocok |
| 17 | Tabel 4 (*De novo*): Mult `2a + 2u − 2` / `2`; Add `2u + v` / `2a + 4u` (`LIT1:166-167`) | Persis cocok (§7 Tabel 4) | Cocok |
| 18 | Tabel 5 (4 anggota, Res/dom): 1,6M `10,5 MB / 222 ms` vs `201 MB / 372 ms`; 3,2M `10,5 MB / 218 ms` vs `403 MB / 698 ms`; 6,4M `10,5 MB / 216 ms` vs `805 MB / 1 s 258 ms` (`LIT1:175-177`) | Seluruh 12 sel cocok verbatim (§7 Tabel 5) | Cocok |
| 19 | Tabel 6 (4 anggota, *De novo*): 1,6M `10,5 MB / 218 ms` vs `201 MB / 359 ms`; 3,2M `10,5 MB / 220 ms` vs `403 MB / 665 ms`; 6,4M `10,5 MB / 219 ms` vs `805 MB / 1 s 289 ms` (`LIT1:178-180`) | Seluruh 12 sel cocok verbatim (§7 Tabel 6) | Cocok |
| 20 | Tabel 7 (3,2M, 2/4/8 anggota): MUL-IN `10,5 / 10,5 / 5,3 MB`, dekripsi `214 / 218 / 224 ms`; ADD-IN `403 / 3,2 / 1,6 MB`, dekripsi `508 / 698 / 979 ms` (`LIT1:186-187`) | Seluruh 6 baris cocok verbatim (§7 Tabel 7) | Cocok |
| 21 | Unggah satu kali `805 MB` untuk `6,4 juta` varian (`LIT1:189`) | `805 MB for 6.4M variants` (§7; catatan minor kata "sampai", lihat M-7) | Cocok |
| 22 | Parameter yang dinyatakan tidak ditemukan di paper (`n`, `t`, `q`, `noise flooding`/`smudging`, waktu/komunikasi DKG, pembagian `a/u`) (`LIT1:127-129, 193`) | Regex pada seluruh teks `PMC12512125`: 0 temuan | Cocok |

Cocok pula dengan `internal_review/reviews/citation_audit_v1_2026-11-25.md` baris 56 dan 242 (`LIT1:191`).

---

### Pertanyaan 2 — Audit Klaim Kode (`mdppml/PRISM` @ `f67470a`, 16 Sampel `path:baris`) — Verdict: **SEBAGIAN**

Commit `f67470aee23dbd774b7cae92943e008a13f5f9ca` (29 Jul 2025, `"Update saveData.h"`, 57 commit, total 1.907 baris pada 11 berkas non-`.git`) diperiksa langsung:

| # | Klaim Kode di LIT1 (`berkas:baris`) | Verifikasi di Repo PRISM (`path:baris`) | Status |
|---|---|---|---|
| 1 | `n = 65536`, `t = 7.340.033`, `CCParams<CryptoContextBFVRNS>`, `blockSize = 25000`, `numberOfParties = 4` (`LIT1:59, 124-131, 221`) | `saveData.h:17-21, 249-252, 325-328, 422-425`: cocok persis. | Cocok |
| 2 | `encryptVCFData`: 2 digit ke `_0` (hom) dan `_1` (het), `MakePackedPlaintext` per 25.000 (`LIT1:59, 223`) | `saveData.h:209-246`: `line[0]` (`_0`) = bit homozigot (`"10"`), `line[1]` (`_1`) = bit heterozigot (`"01"`). | Cocok |
| 3 | `multDepth = 12` hard-code di `encrypt.cpp`, README minta ubah ke 2 untuk ADD-IN (`LIT1:126`) | `encrypt.cpp:26` (`int multDepth = 12;`), `README.md:33`. | Cocok |
| 4 | Indikator kecocokan `(v−q)(q−v)+1` & `EvalMultMany` (`LIT1:65, 68`) | `recessive_dominant_mul-in.cpp:31-34, 40`. Catatan minor: `EvalAddMany` berada di baris 49 (bukan 172; baris 172 memanggil `sumFilteringResults`), `EvalSum` di baris 55 dipanggil di baris 175 (M-2). | Cocok (minor baris) |
| 5 | `getQuery` hard-code `{1,0, 1,0, 0,1, 0,0, ...}` (`LIT1:66, 227`) | `readData.h:157-186`: sampel 1=`10`, sampel 2=`10`, sampel 3=`01`, sisanya `00`. | Cocok |
| 6 | ADD-IN res/dom: `EvalAddMany`, `EvalSub(..., ciphertextNumSamples)`, `r ∈ [1,1000]` sekali, `std::shuffle` (`LIT1:70, 230, 253-254`) | `recessive_dominant_add-in.cpp:40-41, 137, 155, 162-164, 97-105`; `readData.h:124-138, 188-202`. | Cocok |
| 7 | *De novo* MUL-IN & ADD-IN (`LIT1:86-87, 231-232`) | `denovo_mul-in.cpp:21-62` (baris 46 `EvalSub`, 58 `EvalAdd`); `denovo_add-in.cpp:21-67, 168-181` (baris 171 digit×digit, 172 ×*r*, 181 `std::shuffle`). | Cocok |
| 8 | Alur DKG N-of-N aditif (bukan Shamir) + relin key + `EvalSum` key (`LIT1:236-241, 250`) | `saveData.h:350-389` (dan `276-299`, `449-498`): `KeyGen` → rantai `MultipartyKeyGen` → `KeySwitchGen`/`MultiKeySwitchGen`/`MultiAddEvalKeys`/`MultiMultEvalKey`/`MultiAddEvalMultKeys` → `EvalSumKeyGen`/`MultiEvalSumKeyGen`/`MultiAddEvalSumKeys`. Grep `Shamir`/`Share` = 0 hasil; `EvalRotate` langsung = 0 hasil. | Cocok |
| 9 | Dekripsi Lead/Main/Fusion dengan semua `numberOfParties` pihak (`LIT1:233, 241, 250`) | `recessive_dominant_mul-in.cpp:60-81, 204-208` (identik di 3 program lain). | Cocok |
| 10 | K3: DKG 1 proses, semua `sk_i` ke `/dev/shm`, tanpa timer (`LIT1:252`) | `saveData.h:393-401`, `encrypt.cpp:21-31` (tanpa `high_resolution_clock`). | Cocok |
| 11 | K4: Shuffle hanya blok ciphertext (bukan intra-blok) (`LIT1:253`) | `recessive_dominant_add-in.cpp:162-164`, `denovo_add-in.cpp:179-181`. Minor: "64 blok" hanya untuk default 1,6M varian (128/256 untuk 3,2M/6,4M) (M-3). | Cocok (minor) |
| 12 | K5: `randomCiphertext` dibuat sekali & dipakai ulang di semua blok (`r ∈ [1,1000]`) (`LIT1:254`) | `recessive_dominant_add-in.cpp:137, 155`; `denovo_add-in.cpp:154, 172`; `readData.h:188-202`. Analisis kelemahan masking secara kriptografis tepat (bahkan `gcd` lintas blok per slot $j$ memulihkan $r_j$ langsung). | Cocok |
| 13 | K6: *Data race* `push_back` di dalam `#pragma omp parallel for` (`LIT1:255`) | `recessive_dominant_mul-in.cpp:65-73, 88-91, 133-139` (juga baris `203-206`, serta keempat berkas `.cpp` lain). Perilaku tak terdefinisi di C++. | Cocok |
| 14 | K7, K8, K9, K12 (`LIT1:256-258, 261`) | `CMakeLists.txt:51-55` (nama file lama), `README.md:37-42` (`./*.cpp`), `recessive_dominant_mul-in.cpp:30` (I/O di dalam timer), `omp_set_num_threads(64)` vs 256 vs 1 (`README.md:25`), `SetSecurityLevel` dikomentari di `saveData.h:255, 428` (dan tidak ada sama sekali di `4P` baris `325-329`, lihat M-4). | Cocok (minor K12) |
| 15 | **K11:** "Sampel > 4 adalah salinan `sample_c` (semua 00)" (`LIT1:260`) | Benar di `readData.h:214-220` (resesif/dominan), **tetapi tidak akurat untuk *de novo*** (`readData.h:231-263`): sampel `5..s/2` (*affected*) mengulang `sample_1..4` secara siklik (`k % 4`), hanya `s/2+1..s` (*unaffected*) yang memakai `sample_5` (`sample_c`). Lihat **P-2**. | **Sebagian** |
| 16 | **Analisis `t = 7.340.033` & Guard 2** (`LIT1:133, 298`) + **Cek Tabel 3–4** (`LIT1:169, 262`) | `7.340.033` memang prima & $\equiv 1 \pmod{131072}$, **tetapi** dekode OpenFHE bertanda di $[-3.670.016, +3.670.016]$ (bukan sampai $6.400.000$) dan Guard 2 wajib $\le (t-1)/2$ (**K-1**). Cek Tabel 3–4 hanya memeriksa 3/8 rumus (**P-1**). | **Salah / Tidak lengkap** |

---

### Pertanyaan 3 — Klaim "Paper vs Kode Tidak Cocok" — Verdict: **SETUJU**

Keempat klaim yang ditanyakan di brief **semuanya benar dan disajikan secara proporsional (tidak berlebihan)**:

1. **t-of-n di paper vs N-of-N di kode (`LIT1:250`, K1) — BENAR.**
   - Paper §5.1 eksplisit menyebut `t-out-of-n cryptographic trust model` dengan kolusi $\le t-1$; §5.2 eksplisit menulis `sends the ciphertext to at least t members of the committee` dan `a quorum of committee members`.
   - Kode hanya memakai `KeyGen` + rantai `MultipartyKeyGen` (`saveData.h:352-355`, `277-278`, `450-453`) = pembagian aditif **N-of-N** ($s = \sum_{i=1}^N s_i$) tanpa API Shamir *secret sharing*, dan dekripsi memaksa seluruh `numberOfParties` kunci hadir (`recessive_dominant_mul-in.cpp:204-208`). Secara teknis $t = n$ tidak menyediakan toleransi kegagalan (*offline*) yang tersirat oleh "at least $t$ members".
2. **§2.1 "single-key" vs §5 Threshold FHE (`LIT1:251`, K2) — BENAR.**
   - Paper §2.1 secara verbatim menulis: `"unlike PRISM's single-key model ... within a practical single-key FHE framework"`, bertentangan langsung dengan Abstrak, §1 (`"directly addressing the limitations of a single-key setup"`), §5, dan §8.
   - Bukti tambahan dari audit independen: riwayat commit GitHub PRISM mengonfirmasi hipotesis LIT1 ("Kemungkinan sisa revisi") — sebelum `2025-07-29` (sehari sebelum tanggal revisi paper `Revised 2025 Jul 30`), repositori memang murni *single-key* (bahkan `recessive_dominant_add-in.cpp:186` masih menyisakan komentar `//PrivateKey<DCRTPoly> sk = readSecretKey("/key-private.txt");`).
3. **Tabel 2 MUL-IN melaporkan nama gen (`LIT1:151`) — BENAR & PROPORSIONAL.**
   - Paper §6.1 menyebut `"our secure recessive operation (MUL-IN method) on 6.4M variant vectors accurately identified the causal gene (see Table 2)"`, dan Tabel 2 menampilkan `TMCO1, MUC12, UBXN11` serta `#Revealed variants = 12 / 7`.
   - Padahal §4.3, Algoritma 1, dan §5.3 secara tegas menyatakan MUL-IN hanya mengembalikan **total hitungan** (`"only the total number of variants that passed the filter, not any information about specific variants"`). (Demikian pula §5.4.3 mengklaim penyaringan ClinVar atas daftar kandidat varian, tanpa menjelaskan bagaimana identitas lokus dipulihkan dari jumlah MUL-IN ataupun vektor teracak ADD-IN.) Formulasi LIT1 ("Tidak jelas di paper ... Paper tidak menjelaskan") sangat terukur dan tidak berlebihan.
4. **"TFHE" tidak ada di teks (`LIT1:340`) — BENAR.**
   - Pencarian regex `\bTFHE\b` di seluruh teks HTML `PMC12512125` menghasilkan **0 temuan**. Reviewer juga memeriksa langsung keempat gambar (`btaf468f1.jpg`–`btaf468f4.jpg`): **0 temuan** di semua gambar. Paper selalu menulis `Threshold FHE`, `threshold homomorphic encryption`, atau `Threshold HE`.

---

### Pertanyaan 4 — Klaim tentang Dokumen Kanonik Kita (§7.5) — Verdict: **SETUJU**

| Butir §7.5 LIT1 (`baris`) | Lokasi di Dokumen Kanonik Kita | Hasil Verifikasi |
|---|---|---|
| **1.** Atribusi `"Following PRISM"` untuk spike-in ClinVar $k=20$, penetransi 70–100% salah (`LIT1:339`) | `CLAUDE.md:55` (`Following **PRISM** (*Bioinformatics* 2025), k = 20 ... ClinVar ... 70%–100%`) dan `MASTER_RESEARCH_PLAN.md:111` (kalimat identik). | **BENAR 100%.** Kata `ClinVar` di paper PRISM hanya muncul **1 kali**, yaitu di §5.4.3 sebagai saringan temuan insidental pasca-dekripsi. PRISM tidak melakukan spike-in ClinVar. Wajib dihapus di revisi kanonik berikutnya. |
| **2.** Klaim PRISM menyingkat `"TFHE"` salah (`LIT1:340`) | `MASTER_RESEARCH_PLAN.md:48` (`abbreviated as "TFHE" ... in their text`), `SLR_Research_Gap_Analysis.md:38`, dan `SLR_dan_Roadmap_PhD_3Tahun.md:61`. | **BENAR 100%.** `"TFHE"` tidak ada di teks HTML maupun 4 gambar PRISM. Wajib dihapus dari ketiga berkas tersebut. |
| **3.** Deskripsi ADD-IN di `MASTER` §3 hanya menggambarkan *de novo* (`LIT1:341`) | `MASTER_RESEARCH_PLAN.md:48` (`ADD-IN (addition-intensive encoding summing variant values for affected samples and 1−val for unaffected samples)`). | **BENAR 100%.** Kalimat itu hanya Algoritma 4 (*de novo*); Algoritma 2 (resesif/dominan) menjumlahkan indikator kecocokan genotipe $(v-q)(q-v)+1$ per digit. |
| **4.** `"Threshold BFV … t-of-n"` perlu catatan kode = N-of-N (`LIT1:342`) | `CLAUDE.md:92`, `MASTER_RESEARCH_PLAN.md:48`, `SLR-EN:63`, `SLR-ID:85`, `README.md:25`. | **SUBSTANSI BENAR (nuansa minor M-5):** Dokumen kanonik kita menulis `"Threshold BFV"` / `"Threshold FHE"`, **tidak** menulis `"t-of-n"` secara harfiah (yang menulis `t-out-of-n` adalah paper PRISM §5.1). Menambahkan catatan `implementasi publik = N-of-N` tetap sangat berguna. |

---

### Pertanyaan 5 — Bahasa Bayi & Kejelasan — Verdict: **SEBAGIAN**

- **Yang sudah sangat baik:**
  - Struktur *analogi dulu → teknis singkat* pada §1, §2.1, §2.2, §3.2, §3.3 mudah diikuti mahasiswa S3 berlatar kriptografi klasik (analogi "kepingan puzzle", "buku resep DNA" 2 salinan, "gembok ajaib/kotak kaca", "kartu jawaban", "laci SIMD", "ukuran jam" modulo *t*).
  - **Contoh hitungan tangan** di §3.2 (`LIT1:72-80`, resesif trio $s=3$) dan §3.3 (`LIT1:89-96`, *de novo* $a=2, u=2$) **100% benar secara aljabar** (diverifikasi ulang secara independen dengan Python) dan keduanya **berlabel `(ilustrasi)`** secara eksplisit.
  - Catatan tajam di baris 98 tentang kelemahan pemeriksaan *de novo* per digit (orang tua *unaffected* heterozigot `01` tidak menggagalkan kandidat homozigot `10` pada *affected*) tepat secara aljabar dan bernilai edukatif tinggi.
- **Yang perlu diperbaiki agar benar-benar ramah untuk latar kriptografi klasik:**
  - **Istilah tanpa penjelasan awam** saat pertama dipakai (dan tidak ada di Glosarium §8): `VCF` (baris 32 — kepanjangan *Variant Call Format* tidak disebut), `alel` / `alel ALT` / `multialelik` (baris 32, 61), `proband` (baris 34, 146 — perlu disebut "anak/pasien indeks yang sakit"), `eksom` / `VEP` / `Ensembl 91` / `hg19` (baris 136), `kohort` (baris 38, 111), `MPC` (baris 26 — tanpa kepanjangan), `honest-but-curious` (baris 110), `relinearisasi` (baris 239 — sangat asing bagi latar kriptografi klasik), `noise flooding` / `smudging` dan `IND-CPA^D` (baris 193, 284, 330), `CRT` (baris 347 — singkatan tanpa kepanjangan di glosarium), serta `automorfisme 16383` (baris 308, 328).
  - **Urutan penjelasan simbol *t* & tanda di §3.2 (baris 77–80):** Simbol `t − 37` dan `t − 1500` dipakai di tabel ilustrasi §3.2 sebelum `t` (plaintext modulus) dijelaskan di §4.1/§8, dan tanpa keterangan bahwa di OpenFHE `GetPackedValue()` sebenarnya mengembalikan bilangan bertanda (`−37`, `−1500`), bukan `t − 37`.
  - **Keterangan singkat di §3.3 tabel (baris 91–95):** Di tabel *de novo* ADD-IN, kolom akhir berhenti pada `Hasil kali` (`0` dan `2`), belum menunjukkan kolom `× r` (berbeda dengan tabel §3.2), meski narasi baris 87 sudah menyebutkannya.

---

### Pertanyaan 6 — Sitasi/Angka Tak Bersumber, PMCID/DOI, Kalimat Melampaui Sumber, & Markdown — Verdict: **SEBAGIAN**

- **Sitasi, PMCID, DOI, PMID, rujukan internal:** **BERSIH (0 fabrikasi).**
  - `doi:10.1093/bioinformatics/btaf468`, `PMC12512125`, `PMID 40848286`, lisensi `CC BY 4.0`, commit `f67470aee23dbd774b7cae92943e008a13f5f9ca` (29 Jul 2025, 57 commit, 1.907 baris) seluruhnya terverifikasi di sumber primer.
  - Sitasi lain (`Bajard dkk.`, `Alanay dkk. 2014`, `Akgün dkk. 2021`) diberi konteks jelas berasal dari paper PRISM; `Cheon dkk. (CCS 2024)` dan `Checri dkk. (CRYPTO 2024)` (baris 284) serta `Mouchet dkk. (PoPETs 2021 §4.7)` (baris 330) seluruhnya ada di `CLAUDE.md §4 #10`.
  - Seluruh rujukan berkas internal (`CLAUDE.md`, `STATUS.md` Q17, `citation_audit_v1_2026-11-25.md` baris 56 & 242, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/` dengan CPU `i5-9400`) terverifikasi cocok.
- **Kalimat yang keliru / melampaui sumber:**
  - Baris 133 & 298: klaim `t = 7.340.033 > 6.400.000` mencegah *wrap-around* MUL-IN dan "sejalan dengan Guard 2 kita" (**K-1**).
  - Baris 262: klaim `"jumlah operasi (Tabel 3–4) ... cocok dengan paper"` terlalu luas karena hanya 3/8 rumus diperiksa di baris 169 dan 2 rumus penjumlahan MUL-IN mencampur satuan per-blok vs lintas-blok (**P-1**).
  - Baris 260 (K11): penyamarataan `"Sampel > 4 adalah salinan sample_c"` tanpa mengecualikan kelompok *affected* pada *de novo* (**P-2**).
- **Markdown rusak:**
  - **Baris 160** memiliki sintaks bold bersarang yang rusak (lihat **M-1**). Seluruh tabel Markdown lain valid (pipa ter-escape `\|` di baris 306 valid di GFM; semua backtick berpasangan).

---

## 4. Daftar Temuan (KRITIS / PENTING / MINOR)

### KRITIS (1)
- **K-1 — Kekeliruan batas *wrap-around* bertanda OpenFHE (`t = 7.340.033`) dan penyamaan keliru dengan Guard 2 (`review_PRISM_Akkaya2025_v1_2026-11-25.md:133, 298`)**
  - **Masalah:** Baris 133 menyatakan bahwa karena $t = 7.340.033 > 6.400.000$, jumlah varian lolos MUL-IN (maksimal 6,4 juta) tidak membungkus modulo $t$, lalu menyebut *"Pola ini sama dengan Guard 2 kita: pilih t lebih besar dari nilai maksimum keluaran"* (diulang di baris 298).
  - **Bukti:** Di OpenFHE BFV, `GetPackedValue()` mendekode secara **bertanda** pada $[-(t-1)/2,\; +(t-1)/2]$ (dikonfirmasi pada OpenFHE 1.6.1 lokal dan tercatat di `CLAUDE.md` §3A baris 42). Untuk $t = 7.340.033$, batas atas positifnya hanya $(t-1)/2 = 3.670.016 < 6.400.000$, sementara `recessive_dominant_mul-in.cpp:97` langsung mencetak `GetPackedValue()[0]` tanpa mengangkat nilai negatif ke $[0, t-1]$. Jadi secara eksak, jumlah lolos $>3.670.016$ tetap membungkus ke bilangan negatif (meski tidak bertabrakan dengan 0 secara tak-bertanda mod $t$, dan secara klinis jarang terjadi). Lebih penting lagi, **Guard 2 kita (`CLAUDE.md` §3A)** mewajibkan $\max(2aw, (b-a)w) \le (t-1)/2$ (bukan sekadar $t > \text{maks}$); penyamaan yang longgar ini berisiko mengulang salah paham Guard 2 yang pernah dikoreksi pasca-REV4.

### PENTING (4)
- **P-1 — Verifikasi Tabel 3–4 tidak lengkap dan klaim `"cocok"` terlalu luas (`review_PRISM_Akkaya2025_v1_2026-11-25.md:160, 169, 262`)**
  - **Masalah:** Baris 169 hanya memverifikasi 3 dari 8 rumus Tabel 3–4 (`4s−1`, `2s+1`, `2`), namun baris 262 menyimpulkan `"jumlah operasi (Tabel 3–4) ... cocok dengan paper"`.
  - **Bukti:** Pemeriksaan penuh terhadap kode menunjukkan 6 rumus cocok **per blok** (dengan `EvalSub` dihitung sebagai penjumlahan): `4s−1`, `2s+1`, `8s` (`6s + (2s−1) + 1`), `2a+2u−2` (`2(a+u−1)`), `2`, dan `2a+4u` (`2u + 2(a+u−1) + 2`). Namun 2 rumus penjumlahan MUL-IN (`6s + v − 1` di Tabel 3 dan `2u + v` di Tabel 4) **mencampur satuan**: `6s` dan `2u + 1` adalah jumlah `EvalAdd`/`EvalSub` **per blok**, sedangkan `v − 1` adalah `EvalAddMany` **lintas `v` blok** (`v = numberOfVariants / blockSize`), tanpa faktor pengali `v` pada operasi per-blok dan tanpa menghitung rotasi/penjumlahan internal `EvalSum`. (Catatan ini juga menjelaskan arti simbol `v` yang belum terdefinisi di paper.)
- **P-2 — K11 menyamaratakan perilaku sampel > 4 dan belum mencatat hard-code `a = u = s/2` pada *de novo* (`review_PRISM_Akkaya2025_v1_2026-11-25.md:260, 193`)**
  - **Masalah:** K11 menyatakan *"Sampel > 4 adalah salinan `sample_c` (semua 00)"* dengan rujukan `readData.h:214-220`.
  - **Bukti:** Pola itu hanya berlaku untuk resesif/dominan (`getSampleFilenames()`, `readData.h:204-229`). Pada *de novo* (`getSampleFilenamesDeNovo()`, `readData.h:231-263`), setengah pertama sampel (`1..numberOfSamples/2`, *affected*) mendaur ulang `sample_1..sample_4` secara siklik (`k % 4`, baris 243–250), dan setengah kedua (*unaffected*) semuanya memakai `sample_5` (`sample_c`). Selain itu, di kode *de novo* (`denovo_mul-in.cpp:34`, `denovo_add-in.cpp:34`, `readData.h:241`), pembagian `a = u = numberOfSamples / 2` di-hard-code (layak dicatat melengkapi baris 193 yang sudah benar menyebut pembagian `a/u` tidak ada di paper).
- **P-3 — Kesalahan matematis pada pseudokode Algoritma 2 baris 9 di paper belum disorot eksplisit (`review_PRISM_Akkaya2025_v1_2026-11-25.md:82, 226, 259`)**
  - **Masalah:** LIT1 menangkap ketidaksesuaian rentang `(-1, 1 − s)` di §4.3 vs `{-2s, ..., -1}` di kode (K10) dan mencatat `2s` vs `E(s)` di §5.2 baris 226, tetapi belum menegaskan bug di Algoritma 2 paper itu sendiri.
  - **Bukti:** Pada Algoritma 2 paper, baris 8 menjumlahkan kedua digit alel (`R ← ADD(R_alleles,first, R_alleles,second)`, rentang $[0, 2s]$), lalu baris 9 mengurangi `E(s)` (bukan `E(2s)`), yang membuat varian lolos bernilai $s$, bukan $0$. Kode (`readData.h:130`, `numberOfSamples * 2`) sebenarnya mengoreksi bug pseudokode paper tersebut.
- **P-4 — Celah kejelasan "bahasa bayi" untuk pembaca berlatar kriptografi klasik (`review_PRISM_Akkaya2025_v1_2026-11-25.md:26, 32, 34, 61, 77-80, 110, 136, 193, 239, 284, 308, 347`)**
  - **Masalah:** Sejumlah istilah genomik dan FHE modern belum diberi padanan awam saat pertama muncul ataupun di Glosarium §8 (`VCF`, `alel`/`REF`/`ALT`/`multialelik`, `proband`, `eksom`, `VEP`/`Ensembl`/`hg19`, `kohort`, `MPC`, `honest-but-curious`, `relinearisasi`, `noise flooding`/`smudging`, `IND-CPA^D`, kepanjangan `CRT` di baris 347, `automorfisme 16383`). Selain itu, baris 77–80 memakai `t − 37` sebelum `t` didefinisikan dan tanpa menjelaskan bahwa OpenFHE mengembalikan nilai bertanda `−37`.

### MINOR (7)
- **M-1 — Markdown rusak (bold bersarang) (`review_PRISM_Akkaya2025_v1_2026-11-25.md:160`):** `**Tabel 3–4 (...; **v tidak didefinisikan di paper**, ...):**` menyebabkan frasa `v tidak didefinisikan di paper` justru tidak tercetak tebal. Perbaiki tanda bold bersarang.
- **M-2 — Rujukan baris `EvalAddMany` kurang presisi (`review_PRISM_Akkaya2025_v1_2026-11-25.md:68`):** Menulis `EvalAddMany, baris 172` di `recessive_dominant_mul-in.cpp`; pemanggilan `EvalAddMany` sebenarnya di **baris 49** (dipanggil lewat `sumFilteringResults` pada baris 172).
- **M-3 — Angka "64 blok" pada K4 tidak menyebut asumsi default (`review_PRISM_Akkaya2025_v1_2026-11-25.md:253`):** 64 blok berlaku untuk default `numberOfVariants = 1.600.000` (untuk 3,2M = 128 blok; untuk 6,4M = 256 blok).
- **M-4 — Detail K12 pada fungsi aktif `4P` (`review_PRISM_Akkaya2025_v1_2026-11-25.md:125, 261`):** `SetSecurityLevel` dikomentari di `saveData.h:255` (`2P`) dan `:428` (`8P`), sedangkan di `generateCryptoContext4P` (`saveData.h:324-342`, fungsi yang aktif dipanggil `encrypt.cpp:29`) baris `SetSecurityLevel` **tidak ada sama sekali**. (Sebagai catatan tambahan, di OpenFHE 1.6.1 default-nya `HEStd_128_classic`, tetapi label `[PERLU VERIFIKASI]` tetap wajar karena versi OpenFHE PRISM tidak dipatok.)
- **M-5 — Kutipan `"t-of-n"` di §7.5 butir 4 (`review_PRISM_Akkaya2025_v1_2026-11-25.md:342`):** Dokumen kanonik kita (`CLAUDE.md:92`, `MASTER_RESEARCH_PLAN.md:48`, `SLR-EN:63`, `SLR-ID:85`) menulis `"Threshold BFV"` / `"Threshold FHE"`, bukan frasa `"t-of-n"` secara harfiah (`t-out-of-n` ada di paper PRISM §5.1). Hapus kutipan `"… t-of-n"` agar tidak terkesan mengutip verbatim dokumen kita.
- **M-6 — Typo perintah `cmake` dari README PRISM (`review_PRISM_Akkaya2025_v1_2026-11-25.md:244`):** `DWITH_NTL=ON` memang kurang `-` di `README.md:30` PRISM; tambahkan `[sic]` atau catat di K7.
- **M-7 — Konsistensi rujukan & nuansa kecil (`review_PRISM_Akkaya2025_v1_2026-11-25.md:189, 330, 340`):** Tambahkan `(CLAUDE.md §4 #10)` pada sitasi `Mouchet dkk. PoPETs 2021 §4.7` (baris 330); di baris 189 hapus kata `"sampai"` sebelum `805 MB` agar persis mengikuti §7 paper; dan di baris 340 dapat diperbarui bahwa `"TFHE"` juga terkonfirmasi tidak muncul di keempat gambar paper.

---

## 5. Daftar Perbaikan Wajib (untuk v2 `review_PRISM_Akkaya2025_v2_2026-11-25.md`)

1. **[Wajib — K-1]** Koreksi baris 133 dan 298: bedakan residu tak-bertanda mod $t$ vs dekode **bertanda** OpenFHE $[-(t-1)/2, +(t-1)/2] = [-3.670.016, +3.670.016]$ (yang tidak menampung hingga 6,4 juta tanpa membungkus negatif), dan tulis syarat **Guard 2 kita** dengan benar ($\max(2aw, (b-a)w) \le (t-1)/2$, bukan $t > \text{maks}$).
2. **[Wajib — P-1]** Perbaiki baris 160, 169, dan 262: lengkapi pengecekan seluruh 8 rumus Tabel 3–4 dan catat bahwa `6s + v − 1` serta `2u + v` di paper mencampur operasi per-blok dengan `EvalAddMany` lintas-blok (`v − 1`) serta mengabaikan `EvalSum`.
3. **[Wajib — P-2]** Perbaiki K11 (baris 260): bedakan pola pengulangan sampel pada resesif/dominan (`readData.h:214-220`) vs *de novo* (`readData.h:231-263`, siklus `sample_1..4` untuk *affected* dan `sample_c` untuk *unaffected*, dengan `a = u = s/2` hard-code).
4. **[Wajib — P-3]** Lengkapi §3.2 baris 82 dan K10 baris 259 dengan temuan bahwa Algoritma 2 baris 9 di paper mengurangi `E(s)` alih-alih `E(2s)` (dikoreksi di kode `readData.h:130`).
5. **[Wajib — P-4]** Tambahkan penjelasan awam singkat (di teks dan/atau Glosarium §8) untuk istilah tanpa penjelasan: `VCF`, `alel`/`REF`/`ALT`/`multialelik`, `proband`, `eksom`, `VEP`/`hg19`, `kohort`, `MPC`, `honest-but-curious`, `relinearisasi`, `noise flooding`/`smudging`, `IND-CPA^D`, kepanjangan `CRT`, dan jelaskan arti `t` serta dekode bertanda OpenFHE sebelum/pada contoh §3.2 baris 77–80.
6. **[Wajib — M-1]** Perbaiki sintaks Markdown bold bersarang di baris 160.
7. **[Disarankan — M-2 s.d. M-7]** Rapikan rujukan `EvalAddMany` (`baris 49, dipanggil di 172`), sebut `64/128/256 blok` di K4, catat ketiadaan `SetSecurityLevel` di `4P` (K12), perbaiki kutipan `"Threshold BFV"` di §7.5 butir 4, beri `[sic]` pada `DWITH_NTL=ON`, dan tambahkan `(CLAUDE.md §4 #10)` untuk Mouchet 2021.

*(Tindak lanjut terpisah setelah persetujuan `@avip`: ketiga koreksi kanonik pada §7.5 butir 1–3 — hapus `"Following PRISM"` di `CLAUDE.md:55` & `MASTER_RESEARCH_PLAN.md:111`, hapus klaim `"TFHE"` di `MASTER_RESEARCH_PLAN.md:48` & kedua SLR §1(a), dan perbaiki deskripsi ADD-IN di `MASTER_RESEARCH_PLAN.md:48` — terverifikasi valid dan direkomendasikan untuk dieksekusi oleh thread penulisan Antigravity.)*


---

## 6. Cek ulang v2 (2026-11-25)

> **Dokumen yang dicek ulang:** `literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md` (444 baris; `v1` terverifikasi diarsipkan di `_archive/literature/notes/review_PRISM_Akkaya2025_v1_2026-11-25.md`).
> **Metode:** Pembacaan penuh v2 + verifikasi sintaks Markdown (0 error), pengecekan silang terhadap kode PRISM commit `f67470a` (`/tmp/rev11_prism`, read-only) termasuk `git log -S MultipartyKeyGen` dan `git log -S MultipartyDecryptLead`, serta verifikasi aljabar Python untuk batas nilai ADD-IN *de novo*.

### 6.1 Verdict per Temuan v1 (`K-1`, `P-1..P-4`, `M-1..M-7`)

| ID | Ringkasan Temuan v1 | Lokasi Perbaikan di v2 | Verdict |
|---|---|---|---|
| **K-1** | Dekode bertanda OpenFHE (`±3.670.016`) & syarat Guard 2 (`≤ (t−1)/2`) | §2.2 (baris 54), §3.2 (baris 91, 95–99), §4.1 (baris 153–159, termasuk rujukan tepat `denovo_mul-in.cpp:114`), §7.1 (baris 338), §7.2 (baris 347), §7.3 (baris 369) | **SELESAI** |
| **P-1** | Cek penuh 8 rumus Tabel 3–4 & koreksi klaim K-✓ | §4.3 (baris 186, tabel 8 rumus baris 195–208; semua rujukan baris kode terverifikasi tepat), K-✓ (baris 303) | **SELESAI** |
| **P-2** | K11 per pola (res/dom vs *de novo*) & hard-code `a = u = s/2` | §3.3 (baris 107), §4.2 (baris 163), §5.2 (baris 269), K11 (baris 301; rujukan `readData.h:204-263` cocok) | **SELESAI** |
| **P-3** | Bug pseudokode Algoritma 2 baris 9 (`E(s)` vs `E(2s)`) | §3.2 (baris 89), K10 (baris 300), §6 (baris 328) | **SELESAI** |
| **P-4** | Bahasa bayi, glosarium istilah genomik/FHE modern, `t` sebelum contoh, kolom `× r` di tabel *de novo* | §2.1 (baris 35), §2.2 (baris 41–60), §3.2 (baris 91–99), §3.3 (baris 111–114), §6 (baris 325–326), §7.2 (baris 356), §8 (baris 391–412) | **SELESAI** |
| **M-1** | Markdown bold bersarang di judul Tabel 3–4 | §4.3 (baris 186); seluruh 444 baris v2 lolos uji Markdown (0 error) | **SELESAI** |
| **M-2** | Presisi baris `EvalAddMany` (49/172) & `EvalSum` (55/175) | §3.2 (baris 85) | **SELESAI** |
| **M-3** | Jumlah blok 64/128/256 di K4 | K4 (baris 294, ditambah rujukan `denovo_add-in.cpp:179-181`) | **SELESAI** |
| **M-4** | Ketiadaan `SetSecurityLevel` di fungsi aktif `4P` (K12) | §4.1 (baris 145), K12 (baris 302) | **SELESAI** |
| **M-5** | Kutipan `"Threshold BFV"` tanpa `"t-of-n"` di §7.5 butir 4 | §7.5 butir 4 (baris 386) | **SELESAI** |
| **M-6** | `[sic]` pada typo `DWITH_NTL=ON` di `README.md:30` | §5.4 (baris 285), K7 (baris 297) | **SELESAI** |
| **M-7** | `(CLAUDE.md §4 #10)` Mouchet, hapus `"sampai"`, catatan TFHE gambar | §4.3 (baris 228), §7.3 (baris 374), §7.5 butir 2 (baris 384) | **SELESAI** |

### 6.2 Verifikasi 3 Klaim Baru di v2

1. **Klaim (a) — ADD-IN *de novo* membungkus mod *t* (nilai s/d 65.536.000) dan uji `"= 0"` tetap benar karena *t* prima (`v2` baris 158): BENAR (dengan 1 nuansa minor non-blokir).**
   - Batas atas aljabar mentah $(a+u)^2 \cdot 1000 = 256^2 \cdot 1000 = 65.536.000 > t = 7.340.033$ benar secara hitungan.
   - **Nuansa minor (N-1):** Pada pengkodean genotipe valid PRISM (`00`, `01`, `10` — tanpa `11`), setiap sampel *unaffected* tidak dapat membuat $(1-y_0)$ dan $(1-y_1)$ keduanya 0 bersamaan, sehingga $|d_0|+|d_1| \le 2a+u$ dan maksimum ketat untuk kode PRISM ($a=u=128$) adalah $(128+64)^2 \cdot 1000 = 36.864.000$ (atau $255 \times 256 \times 1000 = 65.280.000$ untuk $a=255, u=1$). Meski batas ketat lebih kecil dari $65.536.000$, nilainya tetap $\approx 5t \gg t$, sehingga **pembungkusan mod *t* memang terjadi**.
   - Karena $t = 7.340.033$ adalah **prima**, $\mathbb{Z}_t$ tidak memiliki pembagi nol; selama tiap faktor tak-nol memenuhi $0 < |d_0|, |d_1| \le a+u < t$ dan $0 < r \le 1000 < t$ (dipenuhi jauh di bawah $t$ bahkan sampai $s = 4096$), hasil kali $d_0 \cdot d_1 \cdot r \not\equiv 0 \pmod t$, sehingga uji `GetPackedValue()[j] == 0` (`denovo_add-in.cpp:124`) **tetap 100% benar** walaupun nilainya membungkus.
2. **Klaim (b) — Tafsiran `v = jumlah blok` (`v2` baris 186, 200, 204, 427): BENAR & TERUKUR.**
   - Cocok persis terhadap `EvalAddMany(filteringResults)` di kode (`recessive_dominant_mul-in.cpp:49, 135, 172` dan `denovo_mul-in.cpp:67, 149, 172`) yang menghasilkan `v − 1` penjumlahan lintas blok, sehingga `6s + (v − 1) = 6s + v − 1` dan `(2u + 1) + (v − 1) = 2u + v`. Ditandai jujur sebagai tafsiran karena paper tidak mendefinisikan `v`.
3. **Klaim (c) — `git log -S MultipartyKeyGen` hanya menemukan `f67470a` (`2025-07-29`) (`v2` baris 11, 255, 292): BENAR 100%.**
   - Diverifikasi langsung di `/tmp/rev11_prism`: `git log -S MultipartyKeyGen` mengembalikan tepat satu commit, yaitu `f67470a 2025-07-29 Update saveData.h` (seluruh 4 berkas `.cpp` yang menambahkan `MultipartyDecryptLead` — `bc39847`, `598c4d7`, `e82f161`, `bbc6a25` — juga berasal dari tanggal yang sama `2025-07-29`, sehari sebelum `Revised 2025 Jul 30` pada metadata PMC12512125), dan komentar `recessive_dominant_add-in.cpp:186` cocok verbatim.

### 6.3 Temuan Baru & Keputusan Kelayakan v2

- **Temuan KRITIS / PENTING baru:** **0 (NIHIL).**
- **Temuan MINOR baru (non-blokir):** **1 (N-1)** — pada `v2` baris 158, angka `65.536.000` adalah batas atas longgar $(a+u)^2 \cdot 1000$ (pada genotipe valid dengan $a = u = 128$ di kode PRISM, maksimum ketat adalah $36.864.000$), dan syarat faktor tak-nol $< t$ bersifat implisit ($s \le 4096 \ll t$ dan $1000 \ll t$). Tidak memengaruhi kebenaran argumen utama dan tidak mengharuskan pembuatan v3.
- **Keputusan akhir:** **`review_PRISM_Akkaya2025_v2_2026-11-25.md` LAYAK DIBAGIKAN KE `@avip`** (seluruh 12 temuan v1 selesai, 3 klaim baru terverifikasi benar, 0 regresi, 0 error Markdown, v1 terarsip bersih).
