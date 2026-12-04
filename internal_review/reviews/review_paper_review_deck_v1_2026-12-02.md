# Review Independen REV21 — Deck dan Naskah Paper Review Shimizu 2015 & PRISM 2025

- **Tanggal review:** 2026-12-02
- **Reviewer:** Thread review Antigravity (Gemini 4 Neon, XHigh — independen, *read-only* di seluruh repositori selain berkas ini; bukan penulis deck maupun naskah)
- **Brief acuan:** `research_management/task_specs/REV21_review_paper_review_deck.md` (brief penulisan: `research_management/task_specs/PRV2_paper_review_deck.md`)
- **Berkas yang direview:**
  - `presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx` (21 slide + 21 catatan pembicara + 4 grafik native; diverifikasi mutakhir terhadap generator via `mtime` dan ekstraksi XML seluruh slide, notes, chart, `docProps`, serta embedded `.xlsx`)
  - `presentations/generators/build_paper_review_shimizu_prism.js` (641 baris)
  - `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md` (167 baris)
- **Sumber kebenaran yang diverifikasi langsung oleh reviewer:**
  - `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md`
  - `literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md`
  - `CLAUDE.md` (§3, §4, §7 per 2026-11-12, 2026-11-15, 2026-11-27, 2026-12-01)
  - `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (§3a–§3e)
  - `presentations/generators/build_progress_report_3.js` (Slide 19–20 sebagai acuan posisi riset) dan `MODUL_BELAJAR_FROM_SCRATCH.md` (Bagian 2 untuk contoh kecil Slide 5)
  - Paper asli via Europe PMC JATS XML (`PMC12512125` untuk PRISM) dan **Crossref REST API** (seluruh 6 DOI pada Slide 21 + 4 DOI rujukan yang disebut di slide/naskah)
  - Verifikasi visual langsung: render PDF via `soffice --headless --convert-to pdf` → 21 PNG 150 DPI via `pdftoppm -png -r 150`, diperiksa slide demi slide (Slide 1–21)

---

## 1. Putusan

**PUTUSAN: `TERIMA DENGAN REVISI` *(0 Kritis, 3 Mayor, 5 Minor)*.**

### Ringkasan Alasan Putusan
1. **Integritas angka, aljabar, DOI, dan larangan brief sangat bersih (`0 Kritis`):**
   - **0 angka karangan:** Seluruh angka tabel/teks Shimizu (Tabel 2, 1.292.344 rekam, `167,19 s` / `172,37 s`, `265,33 MB` / `0,03 MB`, `36.900×` / `12.000×`) dan PRISM (Tabel 2, 5, 7, §7 `254 s` vs `15 s`, `33 s` vs `1,5 s`, `360 vCPU / 708 GB`) cocok 100% dengan review v2 dan teks asli. Seluruh angka bacaan grafik (PRISM Gbr. 3 pada Slide 15 dan Gbr. 4 pada Slide 17) ditandai eksplisit dengan `≈` dan label `≈ READ FROM FIGURE` / `Read from Fig. 4 (≈)`.
   - **Aljabar & grafik terverifikasi independen:** Identitas Slide 5 ($\overline{TI}_{\alpha=\beta=1,\theta=a/b} \equiv Z_i$ dengan $g=1$, cek silang $\theta=0{,}8 \to (9,4,4)$, rentang $[-664, 166]$, serta contoh $q=10110, x_i=11010, \tau=1/2$) tepat 100%. Grafik Slide 8 cocok dengan hitung ulang 80 digit Persamaan (S1) ($\ell=166, w=0{,}28$) pada seluruh 28 titik ($x=1\dots 10^6$, galat $\log_{10} \le 0{,}0034$), dan penurunan nilai $10^2\text{–}10^4$ dari pertumbuhan linear tepat dijelaskan secara eksplisit di keterangan grafik. Grafik Slide 14–15 jujur dan tidak menyesatkan.
   - **0 DOI karangan:** Seluruh **6 DOI** pada Slide 21 terverifikasi cocok karakter-demi-karakter lewat Crossref REST API (beserta paten US 11,750,364 B2 yang cocok dengan `CLAUDE.md` §4 #10).
   - **0 pelanggaran larangan mutlak brief (PRV2 / REV21 #4):** Pemindaian seluruh XML di dalam `.pptx` (21 slide, 21 catatan pembicara, 4 chart, `docProps/core.xml`, `docProps/app.xml`) dan `Naskah` menemukan **0 kemunculan** kata terlarang (nama alat/AI/agen/koordinator/kode `REV*`/nama venue/tenggat/kelulusan). Metadata utama `docProps/core.xml` sudah disetel `creator = avip` dan `lastModifiedBy = avip`. Sudut pandang konsisten orang pertama (`I read…`, `My analysis`, `What I noticed`, `saya`).
2. **Tiga temuan `MAYOR` layak ditambal cepat (estimasi ±10 menit) sebelum presentasi di depan Sensei:**
   - **M1 (Slide 18–19 vs `CLAUDE.md` §7 & review v2 §7):** Daftar `"I must not claim"` di Slide 19 belum mencakup komponen yang disinggung di Slide 18–19 (`Enc2Share` Mouchet 2021, `Query Budget` Raisaro 2017 / Salem 2019, `"first for SNPs"` / Jaccard SNP Woods 2023), serta belum menampilkan sisi kedua *trade-off* Shimizu vs Stage 1 BFV di slide (baru ada di `Naskah` Q3). Di Slide 18, kolom `My research` melewatkan model klinisi Stage 1, syarat *dishonest-majority MPC* Stage 2, kualifikasi depth Stage 2 (`depth 1` untuk $\llbracket Z_i \rrbracket$, parameter penuh Stage 2 mungkin depth 2 / $n=16384$), dan bocornya indeks $i$ pada Mode B.
   - **M2 (Ketepatan angka & klaim pada Slide 3 & Slide 11):** Slide 3 (+ catatan + `Naskah:26`) memuat kontradiksi aritmetika `ℓ + 1 queries (166 queries for MACCS 166 bit)` ($166+1 = 167 \neq 166$); Slide 11 (+ `Naskah:74`) menghilangkan kata **`up to`** pada rasio `17×` / `22×` PRISM dan mencampur rumus *recessive/dominant* sebagai deskripsi umum `MUL-IN`.
   - **M3 (Tumpang tindih visual Slide 7 & kelengkapan referensi Slide 21):** Pada Slide 7, empat kartu angka besar di kanan (`≈ 3 min` / `2 msgs` dan `36,900×` / `12,000×`) **tumpang tindih horizontal sebesar `0,07 in`** (`8,1 + 2,35 = 10,45 > 10,38`) sehingga batas tengahnya bertabrakan tanpa jarak. Pada Slide 21 (`References`), tiga karya yang disebut eksplisit pada slide isi — **`Cheon et al. 2024`** dan **`Checri et al. 2024`** (Slide 13), serta **`Akgün et al. 2021`** (Slide 15) — tidak tercantum (demikian pula `Mouchet dkk. 2021` di `Naskah:133`).

---

## 2. Rekapitulasi 6 Kriteria Brief REV21

| # | Kriteria REV21 | Status | Ringkasan Bukti |
|---|---|---|---|
| 1 | **Angka & klaim cocok review v2 / paper asli; bacaan grafik & interpolasi ditandai jelas** | **SEBAGIAN (`M2`, `m1`)** | Seluruh angka Tabel 2 Shimizu, Tabel 2/5/7 & §7 PRISM, bacaan Gbr. 3–4 PRISM (`≈`), dan catatan interpolasi Slide 8 ($x=10^2\text{–}10^4$) akurat dan ditandai jelas. **Temuan:** kontradiksi `ℓ + 1` vs `166` di Slide 3 / `Naskah:26`, hilangnya `"up to"` untuk `17×`/`22×` & deskripsi `MUL-IN` di Slide 11 (`M2`), serta `≈ ℓ ciphertexts` di Slide 4 (`m1`). |
| 2 | **Identitas $Z_i \leftrightarrow$ Tversky (Slide 5) benar secara aljabar; chart Fig. 3 (Slide 8) & PRISM (Slide 14–15) tidak menyesatkan** | **SETUJU (`m1`, `m2`)** | Aljabar Slide 5 ($g=1$, $\lambda_1=a+b, \lambda_2=\lambda_3=a$, cek $\theta=0{,}8$, contoh $q=10110, x_i=11010$) dan 28 titik grafik Slide 8 ($\lvert \Delta \log_{10} \rvert \le 0{,}0034$) terverifikasi 100% akurat. Grafik Slide 14–15 tidak menyesatkan (skala y dari 0; Slide 15 memperingatkan spasi kategori tidak berskala log–log dan rasio selang linier $112:128$ menjaga bentuk kemiringan & titik silang antara 128–256). Catatan minor: syarat $|q| \ge 1$ di Slide 5 (`m1`) dan penandaan seri `3.2 M` / titik `32, 64` yang tidak diplot di Slide 15 (`m2`). |
| 3 | **Tanpa *overclaim* kebaruan; konsisten `CLAUDE.md` §7 (2026-11-12/27, 2026-12-01); *trade-off* dua arah Shimizu vs C1; C1 lebih lemah dari PRISM terhadap pemegang kunci** | **SEBAGIAN (`M1`, `m5`)** | Posisi jujur utama sangat baik: C1/Stage 1 secara eksplisit dinyatakan lebih lemah dari PRISM terhadap pemegang kunci dan lebih lemah dari Shimizu untuk privasi kueri; $Z_i$, rilis ambang, hitung ulang $|q|$, tolak non-biner, dan threshold BFV penyakit langka secara eksplisit ditolak klaimnya. **Temuan (`M1`):** Slide 19 belum memasukkan `Enc2Share`, `Query Budget`, `"first for SNPs"` / Jaccard SNP ke `"I must not claim"`, serta belum memuat sisi keunggulan BFV pada *trade-off* dua arah Shimizu vs Stage 1; Slide 18 perlu melengkapi model ancaman & kualifikasi depth Stage 2 / indeks Mode B. |
| 4 | **Larangan brief: 0 nama alat/AI/agen di slide, catatan, metadata, naskah; sudut pandang `@avip`; tanpa venue** | **SETUJU (`m4`)** | 0 kemunculan nama AI/alat/agen/koordinator/`REV*`/venue/tenggat di seluruh 21 slide XML, 21 notes XML, `docProps/core.xml` (`creator=avip`), `docProps/app.xml`, dan `Naskah`. Sudut pandang orang pertama konsisten. Catatan teknis minor (`m4`): `core.xml` di 4 `.xlsx` chart tertanam masih memuat `PptxGenJS` (nama pustaka, bukan AI/agen). |
| 5 | **Sitasi/DOI cocok Crossref; 0 DOI karangan** | **SEBAGIAN (`M3`)** | **6/6 DOI** pada Slide 21 cocok 100% dengan Crossref API (dan paten US 11,750,364 B2 cocok `CLAUDE.md` §4 #10); 0 DOI karangan. **Temuan (`M3`):** 3 karya yang dikutip eksplisit di slide isi (`Cheon et al. 2024`, `Checri et al. 2024` di Slide 13; `Akgün et al. 2021` di Slide 15) dan `Mouchet et al. 2021` (`Naskah:133`) belum masuk Slide 21. |
| 6 | **Tampilan: render PDF (`soffice`) & cek tiap slide (terpotong, tumpang tindih, terbaca di proyektor)** | **SEBAGIAN (`M3`, `m3`)** | 20 dari 21 slide bersih total tanpa teks terpotong, meluap, atau label grafik bertumpuk. **Temuan (`M3`):** tumpang tindih horizontal `0,07 in` pada 4 kartu angka besar di kanan Slide 7. Catatan minor keterbacaan proyektor (`m3`): teks `11–11,5 pt` di Slide 10 & 17 (ruang kosong vertikal masih luas) dan label panah `10 pt` di Slide 12 dapat dibesarkan. |

---

## 3. Daftar Temuan Bernomor

### KRITIS (0)
*(Tidak ditemukan temuan kritis.)*

---

### MAYOR (3)

#### M1 — `[MAYOR]` Kelengkapan daftar *"I must not claim"* dan *trade-off* dua arah Shimizu vs Stage 1 (Slide 19), serta presisi baris riset kita pada tabel pembanding (Slide 18)
- **Lokasi:**
  - Deck Slide 18 (`presentations/generators/build_paper_review_shimizu_prism.js:570-578`)
  - Deck Slide 19 (`build_paper_review_shimizu_prism.js:588-605`)
  - `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md:108-118, 132-143`
- **Bukti (terhadap `CLAUDE.md` §7 [2026-11-12, 2026-11-27, 2026-12-01], `paper_review_PRISM_Akkaya2025_v2_2026-12-01.md` §7.1–§7.2, `paper_review_Shimizu2015_v2_2026-12-01.md` §7B & §7D Q3, serta `Progress_Report_3` Slide 19–20):**
  1. **Daftar `"I must not claim"` di Slide 19 (Kolom 1) belum mencakup primitif yang justru disebut di Slide 18–19 dan `CLAUDE.md` §7:**
     - Slide 19 Kolom 2 menyebut `"Stage 2 is meant to close this: no party decrypts Z_i (decryption-to-shares + MPC)"` dan Slide 18 menyebut `"query budget B"`, namun Kolom 1 tidak mencantumkan bahwa **`decryption-to-shares / Enc2Share`** (Mouchet et al., *PoPETs* 2021 §4.7) dan **`Query Budget`** (Raisaro et al., *JAMIA* 2017; Salem et al., *PoPETs* 2019) juga sudah terbit (`CLAUDE.md` §7 2026-11-12; `paper_review_PRISM_Akkaya2025_v2 §7.1`). Padahal `Naskah:133` (Q1) sudah menyebut Mouchet 2021.
     - Slide 19 Kolom 2 butir 1 menulis `"genomes, not compounds"`, namun Kolom 1 tidak mencantumkan larangan **`"first for SNPs"`** (`CLAUDE.md` §7 2026-12-01 — Shimizu Conclusion sudah menyebut pencarian SNP sebagai aplikasi lanjut, yang memang tercatat di Slide 2) dan **`private Jaccard on SNPs`** (`CLAUDE.md` §7 2026-11-12 — Woods et al., *JMIR* 2023 di MP-SPDZ). Tanpa kualifikasi itu, `"genomes, not compounds"` berisiko terbaca seolah-olah penerapan ke genom adalah klaim kebaruan.
  2. **Sisi kedua *trade-off* Shimizu (HE aditif) vs Stage 1 (BFV) tidak tampak pada Slide 19:**
     - Slide 19 Kolom 2 dengan jujur menampilkan keunggulan Shimizu atas Stage 1 (`weaker than Shimizu for query privacy`) dan keunggulan Stage 1 soal keluaran ke penanya (`decision bits only`), tetapi **belum menampilkan alasan rekayasa/keamanan mengapa tetap memakai BFV dibanding pola Shimizu** (cek biner non-interaktif tanpa $O(L)$ NIZK per lokus, 1 ciphertext per vektor bukan $L$, dan bisa di-*outsource* ke *cloud* dengan kedua sisi terenkripsi — semua sudah terbit di EdalatNejad 2023 / SQUiD 2024 / Kim & Lauter 2015 sehingga pembeda terhadap baseline, bukan kebaruan; `SH v2 §7D Q3`, `v7 §3b`). Sisi ini saat ini baru ada di `Naskah:141-142` (Q3).
  3. **Tiga ketidakpresisian di Slide 18 (Tabel pembanding 3 kolom, kolom `My research`):**
     - **Baris `Scheme` (`:572`):** `"BFV, depth 1; Stage 1 single key; Stage 2 3-of-3 joint key"` menyiratkan Stage 2 juga pasti depth 1. Padahal `PR v2 §7.2` (pasca-REV20 P-m2.4) dan `PR3` Slide 19 mencatat bahwa depth 1 hanya untuk evaluasi $\llbracket Z_i \rrbracket$, sedangkan parameter penuh Stage 2 (masking seluruh $R_t$ + *flooding* + prima $t$ MPC) kemungkinan menuntut depth 2 / $n = 16384$ (belum diverifikasi).
     - **Baris `Output to querier` (`:574`):** `"Mode B 1 bit per candidate"` belum menyertakan bahwa Mode B membuka indeks rekam $i$ (`CLAUDE.md` §7 2026-12-01; `PR3` Slide 19: `reveals record index i`).
     - **Baris `Threat model` (`:576`):** Stage 1 hanya menulis `"cloud and key holder do not collude"`, melewatkan model **klinisi** (*malicious on query values `q` only*, bukan *malformed ciphertexts* / `IND-CPA^D`) serta non-kolusi pemilih koin `r`; Stage 2 (`"semi-honest committee, tolerates 2 of 3 colluding"`) belum menyebutkan syarat **dishonest-majority MPC** (`CLAUDE.md` §7 2026-12-01; `PR3` Slide 19).
- **Usulan perbaikan:**
  - **Slide 19 Kolom 1 (`I must not claim`):** tambahkan 1 butir ringkas: `"Building blocks of Stage 2 or domain transfer: decryption-to-shares (Mouchet 2021), query budget (Raisaro 2017; Salem 2019), private SNP Jaccard (Woods 2023), or 'first for SNPs' (Shimizu names SNPs)."`
  - **Slide 19 Kolom 2 (`Honest difference`):** lengkapi butir *trade-off* Shimizu vs Stage 1 dengan 1 klausa: `"BFV gives 1 ciphertext per vector, binary check without O(L) NIZKs, and two-sided cloud outsourcing (published prior art, not novelty), while Shimizu's additive HE hides q from the hospital without non-collusion."`
  - **Slide 18 kolom `My research`:**
    - Baris `Scheme`: `"BFV (depth 1 for [[Z_i]]; Stage 2 full params unverified, may need depth 2 / n = 16384); Stage 1 single key; Stage 2 3-of-3 joint key"`.
    - Baris `Output to querier`: `"Decision bits only: Mode A 1 bit per query, Mode B 1 bit per candidate (reveals index i)"`.
    - Baris `Threat model`: `"Stage 1: cloud ⟂ key holder; clinician malicious on q-values only (not malformed ct). Stage 2: semi-honest, dishonest-majority MPC (tolerates 2 of 3 colluding)"`.

---

#### M2 — `[MAYOR]` Kontradiksi aritmetika `ℓ + 1` vs `166` pada Slide 3 (+ catatan & `Naskah:26`) serta hilangnya kualifikasi `"up to"` pada rasio `17×` / `22×` dan ruang lingkup `MUL-IN` di Slide 11
- **Lokasi:**
  - Deck Slide 3 (`build_paper_review_shimizu_prism.js:152, 160`) dan `Naskah:26`
  - Deck Slide 11 (`build_paper_review_shimizu_prism.js:386-387, 391`) dan `Naskah:74`
- **Bukti:**
  1. **Kontradiksi aritmetika Slide 3:** Teks kartu `Attack 1 — regression attack` (`:160`) menulis:
     > `"Full score: query 0, then e_i → reveals p_i; the whole record p is open after ℓ + 1 queries (166 queries for MACCS 166 bit)."`
     Untuk $\ell = 166$, nilai $\ell + 1$ adalah **`167`**, bukan `166`. Kesalahan yang sama terulang di catatan pembicara Slide 3 (`:152`: `"sekitar l+1 kueri, misalnya 166 kueri untuk MACCS 166 bit"`) dan `Naskah:26` (`"dalam ℓ + 1 kueri (166 kueri untuk MACCS 166 bit)"`). Penyebabnya adalah penggabungan dua bagian berbeda di Shimizu 2015: Introduction/Fig. 1 menyebut "kira-kira $\ell$ kueri, mis. 166 kueri untuk MACCS 166 bit", sedangkan *Security analyses* (`SH v2 §4` baris 173) memberikan konstruksi eksplisit $\mathbf{q} = \mathbf{0}$ lalu $\mathbf{e}_1,\dots,\mathbf{e}_\ell$ yang membutuhkan persis $\ell + 1 = 167$ kueri.
  2. **Penghilangan `"up to"` pada Slide 11 (`:391`) dan `Naskah:74`:** Slide 11 menulis `"ADD-IN is 17× (recessive / dominant) to 22× (de novo) faster"`, dan `Naskah:74` menulis `"ADD-IN 17–22× lebih cepat"`. Pada teks asli PRISM (`PMC12512125` Abstrak & §7; juga `PR v2 §0` baris 27), klaimnya adalah **`"up to 17×"`** (`hingga 17×`) dan **`"up to 22×"`** (`hingga 22×`) — rasio tersebut adalah puncak pada titik §7 (`254/15 ≈ 16,9×` pada 1,6 M / 128 sampel; `33/1,5 = 22×` pada 6,4 M / 16 sampel), bukan konstanta di semua titik (pada 6,4 M / 256 sampel resesif di Gbr. 3, `MUL-IN ≈ 20 min` vs `ADD-IN ≈ 1,7 min` hanya $\approx 11{,}8\times$).
  3. **Ketepatan deskripsi `MUL-IN` di Slide 11 (`:387`):** Kartu `MUL-IN` menulis `"Per digit: 1 − (v − q)² = 1 if equal. Multiply over all samples and both digits, then sum over variants."` Rumus itu persis **Alg. 1 (recessive / dominant)**, bukan *de novo* (Alg. 3 tidak memakai $q$ dan **menjumlahkan** hasil kedua digit, bukan mengalikannya; `PR v2 §3.4`).
- **Usulan perbaikan:**
  - **Slide 3 (`:160`, `:152`) & `Naskah:26`:** ubah `(166 queries for MACCS 166 bit)` menjadi **`(167 queries for MACCS 166 bit)`** (atau pisahkan: `about ℓ queries in Intro [166 for MACCS]; exact ℓ + 1 = 167 with q = 0 and e_1…e_ℓ`).
  - **Slide 11 (`:391`) & `Naskah:74`:** ubah menjadi `"ADD-IN is up to 17× (recessive / dominant) and up to 22× (de novo) faster..."` (`"hingga 17× ... dan 22×"` di `Naskah:74`).
  - **Slide 11 (`:387`):** tambahkan label `"(recessive / dominant, Alg. 1): "` di awal deskripsi `1 − (v − q)²` (dan serupa pada `ADD-IN` bila perlu).

---

#### M3 — `[MAYOR]` Tumpang tindih visual `0,07 in` pada kartu angka besar Slide 7 dan 3 karya dikutip di Slide 13 & 15 yang belum masuk Slide 21 (`References`)
- **Lokasi:**
  - Deck Slide 7 (`build_paper_review_shimizu_prism.js:266-274`; hasil render `slide-07.png`)
  - Deck Slide 21 (`build_paper_review_shimizu_prism.js:629-633`), dibanding Slide 13 (`:440`), Slide 15 (`:508`), dan `Naskah:133`
- **Bukti:**
  1. **Tumpang tindih bentuk pada Slide 7:** Fungsi `big(x, y, n, l, col)` memakai lebar tetap `w = 2.35`. Pemanggilan kolom kiri `big(8.1, ...)` menjangkau sampai `x = 8.1 + 2.35 = 10.45`, sedangkan kolom kanan dimulai pada `big(10.38, ...)`. Akibatnya pasangan kotak `≈ 3 min` vs `2 msgs` dan `36,900×` vs `12,000×` **saling tumpang tindih horizontal sebesar `0,07 in`**, menghasilkan garis pembatas ganda tanpa celah di tengah (terkonfirmasi langsung pada render PDF/PNG `slide-07.png`).
  2. **Referensi tidak lengkap di Slide 21:** Butir ketiga Slide 21 berjudul `"Other works named on the slides (already-published building blocks)"`, tetapi **tiga karya yang disebut eksplisit pada slide isi tidak tercantum**:
     - **`Cheon et al. 2024`** (disebut di Slide 13, `IND-CPA^D`) → *ACM CCS 2024*, pp. 2505–2519, `doi:10.1145/3658644.3690341` (terverifikasi Crossref API).
     - **`Checri et al. 2024`** (disebut di Slide 13, `IND-CPA^D`) → *CRYPTO 2024*, LNCS, pp. 3–33, `doi:10.1007/978-3-031-68382-4_1` (terverifikasi Crossref API).
     - **`Akgün et al. 2021`** (disebut di Slide 15 sebagai pembanding 2PC Gbr. 3 PRISM) → M. Akgün, A. B. Ünal, B. Ergüner, N. Pfeifer, O. Kohlbacher, *"Identifying disease-causing mutations with privacy protection"*, *Bioinformatics* 36(21):5205–5213 (daring Jul 2020, dikutip PRISM sebagai 2021), `doi:10.1093/bioinformatics/btaa641` (terverifikasi Crossref API dan daftar pustaka `PMC12512125`).
     - Ditambah **`Mouchet et al. 2021`** (*PoPETs* 2021(4):291–311, `doi:10.2478/popets-2021-0071`, terverifikasi Crossref API) yang sudah disebut di `Naskah:133` (Q1) dan sebaiknya masuk Slide 19 (lihat `M1`), serta `Raisaro et al. 2017` (`doi:10.1093/jamia/ocw167`) dan `Woods et al. 2023` (`doi:10.2196/44700`) bila ditambahkan di Slide 19 sesuai `M1`.
- **Usulan perbaikan:**
  - **Slide 7 (`:267-274`):** ubah lebar kotak `big` dari `2.35` menjadi **`2.24`** (beserta lebar teks `2.24` / `2.04`) dan geser kolom kanan dari `x = 10.38` ke **`x = 10.49`**. Hasilnya: kiri `8.10..10.34`, celah rapi `0.15 in`, kanan `10.49..12.73` (sejajar persis dengan tepi kanan kartu bawah `8.1 + 4.63 = 12.73`).
  - **Slide 21 (`:629-633`):** tambahkan butir keempat (atau perluas butir ketiga) dengan DOI terverifikasi Crossref di atas untuk `Cheon et al. 2024`, `Checri et al. 2024`, `Akgün et al. 2021`, serta `Mouchet et al. 2021` (dan `Raisaro 2017` / `Woods 2023` bila `M1` diterapkan). Ruang vertikal di Slide 21 masih sangat lega (~45% kosong di bawah).

---

### MINOR (5)

#### m1 — `[MINOR]` Tiga detail ketepatan matematis/notasi kecil pada Slide 4, Slide 5, dan `Naskah:138`
- **Lokasi:** Slide 4 (`:172-184`), Slide 5 (`:200`), `Naskah:138`.
- **Bukti:**
  1. **Slide 4 (`:184`):** Label panah atas menulis `Enc(q_1 … q_ℓ) + NIZK per bit (≈ ℓ ciphertexts)`. Enkripsi bit-per-bit mengirim **persis `ℓ` ciphertexts** (bukan `≈ ℓ`), ditambah `ℓ` bukti NIZK. Selain itu, nomor langkah di kotak melompat `1, 2 → 4, 5, 6 → 8, 9` karena langkah `3` dan `7` adalah pengiriman pesan di panah tetapi belum diberi label nomor `3` dan `7`.
  2. **Slide 5 (`:200`):** Kartu hijau menulis `J(q, x_i) ≥ a/b ⇔ Z_i ≥ 0` tanpa syarat non-kosong `(|q| ≥ 1)`, padahal Slide 10 #1 menyoroti bahwa pada `p = q = 0`, `J(0,0) = 0/0` tidak terdefinisi sementara `Z_i = 0 ≥ 0`.
  3. **`Naskah:138` (Q2):** Menyebut `τ_min` tidak menahan *group testing*, belum menambahkan `"maupun padding positif (bila v ≥ τ·w_min)"` sesuai `SH v2 §7D Q2` dan `CLAUDE.md` §7 (2026-11-27).
- **Usulan perbaikan:** Ubah `(≈ ℓ ciphertexts)` → `(ℓ ciphertexts + ℓ proofs)` dan beri awalan `③` / `⑦` pada kedua panah Slide 4; tambahkan `(for |q| ≥ 1)` di kartu hijau Slide 5; tambahkan `"maupun padding positif"` di `Naskah:138`.

#### m2 — `[MINOR]` Keterangan kelengkapan seri dan titik sampel pada grafik PRISM Fig. 3 (Slide 15)
- **Lokasi:** Slide 15 (`build_paper_review_shimizu_prism.js:485-504`).
- **Bukti:** Grafik Slide 15 jujur dan tidak menyesatkan: seluruh nilai cocok `PR v2 §5`, setiap titik bertanda `≈`, dan keterangan eksplisit mengingatkan `"Category spacing is not to scale (the paper uses a log–log plot)"`. Secara numerik, selang linier `16 → 128` ($\Delta = 112$) dan `128 → 256` ($\Delta = 128$) berbanding `0,875 : 1`, sehingga garis ADD-IN yang tampak lurus dan 2PC yang melandai dengan titik silang di antara 128–256 tidak mendistorsi kesimpulan paper. Namun tabel di sebelah kanan menulis `"Faster (all three sizes)"` sedangkan grafik hanya memplot `1.6 M` dan `6.4 M` (tanpa `3.2 M`), dan titik antara `32` & `64` sampel dari Fig. 3 tidak dibaca.
- **Usulan perbaikan:** Tambahkan 1 klausa pada keterangan miring di bawah grafik Slide 15: `"(3.2 M omitted for clarity — same crossover; 32 and 64 samples not read)."`

#### m3 — `[MINOR]` Keterbacaan proyektor (Slide 10, 12, 17) dan konsistensi tag/footer/istilah (Slide 7, 14, 19)
- **Lokasi:** Slide 7 (`:251`), Slide 10 (`:347-363`), Slide 12 (`:403-408`), Slide 14 (`:476`), Slide 17 (`:546-559`), Slide 19 (`:606`).
- **Bukti:**
  1. **Keterbacaan proyektor:** Pada `slide-10.png` dan `slide-17.png`, teks isi kartu menggunakan `11–11,5 pt` padahal ruang kosong vertikal di dalam kartu masih 30–45%. Pada `slide-12.png`, label panah (`ciphertexts`, `query`, `encrypted result`, `partial dec.`) berukuran `10 pt`.
  2. **Tag Slide 7 (`:251`):** Hanya menampilkan `FROM THE PAPER`, padahal kartu ungu `"How I read these numbers"` berisi analisis pembaca (konsisten dengan slide lain bila ditambah tag `MY ANALYSIS`).
  3. **Footer Slide 19 (`:606`):** Menulis `research plan notes §4, §7 (2026-11-12, 2026-11-27)` — tanggal `2026-12-01` (sumber catatan Shimizu `"pertama untuk SNP"` dan trade-off dua arah) terlewat.
  4. **Istilah Slide 14 (`:476`):** Kartu `Setup` menulis `"OpenMP with 256 workers"` (teks asli PRISM §6: `256 threads`). Dipahami ini disengaja untuk menghindari kata `"thread"` pada aturan grep PRV2; cukup menjadi catatan bagi pembicara agar lisan tetap menyebut `256 OpenMP threads` bila ditanya Sensei.
- **Usulan perbaikan:** Naikkan `bs` kartu Slide 10 & 17 ke `12,5–13 pt` dan label panah Slide 12 ke `11 pt`; tambah `"MY ANALYSIS"` pada `tags()` Slide 7; tambah `2026-12-01` di footer Slide 19.

#### m4 — `[MINOR]` Metadata `.xlsx` tertanam (`PptxGenJS`), catatan Slide 21, dan gaya footer sumber lokal
- **Lokasi:** `Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx` (`ppt/embeddings/Microsoft_Excel_Worksheet{1..4}.xlsx!docProps/core.xml`); Slide 10 (`:361`); Slide 21 notes (`:628`); footer `Source:` pada Slide 2–19 & 21.
- **Bukti:**
  1. Metadata utama deck (`docProps/core.xml`, `docProps/app.xml`) bersih 100% (`avip`, 0 nama AI/agen/venue). Namun keempat workbook Excel tertanam untuk chart native masih menyimpan `<dc:creator>PptxGenJS</dc:creator>` bawaan pustaka. Ini bukan nama AI/agen dan tidak melanggar larangan PRV2, tetapi dicatat agar transparan.
  2. Catatan pembicara Slide 21 (`:628`) menulis `"DOI kedua paper dicek di Crossref pada 1 Desember 2026"`, padahal judul slide mencakup seluruh 6 DOI yang ditampilkan.
  3. Keterangan Slide 10 (`kept outside experiments/results`) dan footer `Source:` memakai nama berkas lokal repositori (`literature/notes/...`, `MODUL_BELAJAR_FROM_SCRATCH.md`, `research plan notes`). Tidak melanggar larangan PRV2 (istilah `CLAUDE.md` sudah diganti rapi menjadi `research plan notes`), namun untuk rapat dengan Sensei penyebutan langsung bagian paper asli (mis. `Shimizu et al. 2015, Alg. 1`) akan tampak lebih alami.
- **Usulan perbaikan:** Perbarui catatan Slide 21 menjadi `"Seluruh DOI di slide ini sudah dicek di Crossref"`; opsional, bersihkan `core.xml` workbook tertanam di post-process `apply_theme` bila diinginkan.

#### m5 — `[MINOR]` Kualifikasi status rencana pada Lesson 1 di Slide 20
- **Lokasi:** Slide 20 (`build_paper_review_shimizu_prism.js:614`).
- **Bukti:** Lesson 1 berbunyi `"1  The core algebra is from 2015. My contribution has to be in security: the composition, its proof, and measured leakage — not the formula."` Kalimat ini sudah berupa arah tujuan (`has to be`), bukan klaim hasil selesai, namun menambahkan penanda ringkas bahwa itu masih target/rencana Stage 2 (komponennya dikutip) menyelaraskannya 100% dengan Slide 18 (`not done`) dan `Naskah:134` (`masih rencana dan belum terbukti baru`).
- **Usulan perbaikan:** Ubah akhir kalimat menjadi `"... — not the formula (planned for Stage 2; individual building blocks cited)."`

---

## 4. Lampiran Verifikasi Teknis Reviewer

### 4.1 Audit Aljabar (Slide 5) & Hitung Ulang Persamaan (S1) (Slide 8)
- **Slide 5:** Dengan $\alpha = \beta = 1$ ($\gamma = \mu_a = \mu_b = 1$) dan $\theta = a/b$ koprima ($\gcd(a,b)=1$), Definition 1 Shimizu menghasilkan $g = \gcd(b - a + 2a, a, a) = \gcd(a+b, a) = \gcd(a,b) = 1$, sehingga $\lambda_1 = a+b, \lambda_2 = \lambda_3 = a$ dan $\overline{TI}(x_i, q) = (a+b)\langle q, x_i \rangle - a(|q| + |x_i|) \equiv Z_i$. Untuk $\theta = 4/5$: $(\lambda_1, \lambda_2, \lambda_3) = (9, 4, 4)$, rentang $\ell = 166$: $[-664, 166]$. Contoh kecil ($q=10110, x_i=11010, \tau=1/2$): $|q|=|x_i|=3, \langle q,x_i\rangle = 2 \implies J = 2/4 = 0{,}50$ dan $Z_i = \overline{TI} = 3(2) - 1(6) = 0 \ge 0$ (cocok dengan `MODUL_BELAJAR_FROM_SCRATCH.md` Bagian 2).
- **Slide 8 (hitung ulang independen 80 digit, $\ell=166, w=0{,}28$, distribusi Hamming exact Poisson-binomial pada AF1 §5):**

| $\theta$ | Exact Eq. (S1) $x=1$ | $\log_{10}$ exact ($x=1$) | Chart Slide 8 ($x=1$) | Exact Eq. (S1) $x=10^6$ | Chart Slide 8 ($x=10^6$) | $|\Delta \log_{10}|$ maks ($x=1\dots 10^6$) |
|---|---:|---:|---:|---:|---:|---:|
| `0.7` | $1{,}1800 \times 10^{-18}$ | $-17{,}9281$ | `-17.93` | $1{,}1800 \times 10^{-12}$ | `-11.93` | `0.0019` |
| `0.8` | $2{,}3091 \times 10^{-26}$ | $-25{,}6366$ | `-25.64` | $2{,}3091 \times 10^{-20}$ | `-19.64` | `0.0034` |
| `0.9` | $4{,}9931 \times 10^{-33}$ | $-32{,}3016$ | `-32.30` | $4{,}9931 \times 10^{-27}$ | `-26.30` | `0.0016` |
| `1.0` | $6{,}1317 \times 10^{-38}$ | $-37{,}2124$ | `-37.21` | $6{,}1317 \times 10^{-32}$ | `-31.21` | `0.0024` |

  Bentuk linear $x \cdot \hat{f}$ dan bentuk eksak $1 - (1-\hat{f})^x$ identik hingga $>10$ angka bermakna di seluruh $x \in [1, 10^6]$ karena $x\hat{f} \le 1{,}18 \times 10^{-12} \ll 1$; seluruh 28 titik grafik Slide 8 (termasuk $10^2\text{–}10^4$) terverifikasi tepat.

### 4.2 Audit DOI via Crossref REST API (2026-12-02)
- **Terdaftar di Slide 21 (6/6 cocok 100%, 0 DOI karangan):**
  1. `10.1186/1471-2105-16-S18-S6` — Shimizu et al. (11 penulis), *BMC Bioinformatics* 16(S18):S6, 2015 ✓
  2. `10.1093/bioinformatics/btaf468` — Akkaya, Erdoğmuş, Akgün, *Bioinformatics* 41(10):btaf468, 2025, CC BY 4.0 ✓
  3. `10.1109/TIFS.2019.2903651` — Essex, *IEEE TIFS* 14(10):2623–2632, 2019 ✓
  4. `10.2478/popets-2019-0004` — Salem et al., *PoPETs* 2019(1):47–67 ✓
  5. `10.1016/j.jisa.2024.103861` — Pratapa & Essex, *JISA* 85:103861, 2024 ✓
  6. `10.56553/popets-2023-0091` — EdalatNejad et al., *PoPETs* 2023(3):446–468 ✓
  *(Plus US Patent 11,750,364 B2, Brainlab AG, 2023 — cocok `CLAUDE.md` §4 #10.)*
- **Disebut di slide/naskah tetapi belum di Slide 21 (terverifikasi Crossref untuk tambalan `M3`):**
  - `10.1145/3658644.3690341` — Cheon et al., *ACM CCS 2024*, pp. 2505–2519 (disebut Slide 13) ✓
  - `10.1007/978-3-031-68382-4_1` — Checri et al., *CRYPTO 2024*, LNCS, pp. 3–33 (disebut Slide 13) ✓
  - `10.1093/bioinformatics/btaa641` — Akgün et al., *Bioinformatics* 36:5205–5213 (disebut Slide 15 sebagai 2021, sesuai daftar pustaka PRISM) ✓
  - `10.2478/popets-2021-0071` — Mouchet et al., *PoPETs* 2021(4):291–311 (disebut `Naskah:133`) ✓

### 4.3 Daftar Tambalan Kilat (≤ 10 menit sebelum rapat 12.00 JST)
Bila waktu rapat mepet, empat perubahan paling berdampak adalah:
1. **Slide 7 (`M3`):** ubah lebar kotak `big` `2.35 → 2.24` dan `x = 10.38 → 10.49` (menghilangkan tumpang tindih visual).
2. **Slide 3 + `Naskah:26` (`M2`):** perbaiki `166` → `167` queries untuk `ℓ + 1` (dan tambah `"up to"` pada `17×`/`22×` di Slide 11 + `Naskah:74`).
3. **Slide 18–19 (`M1`):** tambah 1 butir `Enc2Share / Query Budget / SNP Jaccard / first for SNPs` ke `"I must not claim"` Slide 19, tambah 1 klausa keunggulan BFV pada *trade-off* Shimizu vs Stage 1 di Slide 19, serta rapikan baris `Scheme`, `Output`, dan `Threat model` di Slide 18.
4. **Slide 21 (`M3`):** tambahkan DOI `Cheon 2024`, `Checri 2024`, `Akgün 2021`, dan `Mouchet 2021` yang sudah terverifikasi Crossref di atas.
