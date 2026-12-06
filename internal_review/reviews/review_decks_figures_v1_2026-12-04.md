# Review Independen REV22 — Dua Gambar Akademik, Deck Bahasa Bayi, Deck PRISM v2, dan Cek Ulang Tambalan REV21

- **Tanggal review:** 2026-12-04
- **Reviewer:** Thread review Antigravity (independen, *read-only* di seluruh repositori kecuali berkas ini; bukan penulis gambar, deck, maupun naskah)
- **Brief acuan:** `research_management/task_specs/REV22_review_decks_figures_2026-12-02.md`
- **Bahan yang direview:**
  1. **Bahan 1 (Gambar FIG1):** `figures/PhD_Research_Positioning_Shimizu_PRISM_v1_2026-12-02.{png,svg}` & `figures/Two_Layer_Security_Architecture_v1_2026-12-02.{png,svg}` (generator `scripts/figures/generate_positioning_architecture_v1.py`; brief `FIG1_positioning_architecture_png.md`).
  2. **Bahan 2 (Deck Bahasa Bayi + Penjelasan, PRV3):** `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v1_2026-12-02.pptx` (31 slide + 31 notes + 2 chart native + 2 PNG tertanam; generator `presentations/generators/build_paper_review_shimizu_prism_bahasa_bayi.js`; Penjelasan `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md`; brief `PRV3_paper_review_deck_bahasa_bayi.md`).
  3. **Bahan 3 (Deck PRISM v2, PRV4):** `presentations/paper_review/Paper_Review_PRISM_v2_2026-12-02.pptx` (20 slide + 20 notes + 1 chart native + 2 PNG tertanam; generator `presentations/generators/build_paper_review_prism_v2.js`; brief `PRV4_paper_review_PRISM_only_v2.md`).
  4. **Bahan 4 (Cek ulang tambalan REV21 pada Deck Formal + Naskah):** `presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx` (22 slide + 22 notes + 4 chart native; generator `presentations/generators/build_paper_review_shimizu_prism.js`; naskah `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md`) terhadap `internal_review/reviews/review_paper_review_deck_v1_2026-12-02.md`.
- **Sumber kebenaran & verifikasi independen:**
  - `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md` (`SH v2`) dan `literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md` (`PR v2`)
  - `CLAUDE.md` (§3, §4, §7 terutama 2026-11-12, 2026-11-27, 2026-12-01, 2026-12-02)
  - `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (`v7` §3a–§3e)
  - Verifikasi **13/13 DOI** di ketiga deck langsung melalui **Crossref REST API** (2026-12-04)
  - Audit XML penuh semua `.pptx` (seluruh slide XML, notes XML, chart XML, `docProps/core.xml`, `docProps/app.xml`, slideMaster/slideLayout, `.xlsx` tertanam), metadata chunk PNG (`IHDR`, `pHYs`, `tEXt`), serta XML SVG
  - Verifikasi visual langsung di folder sementara di luar repo: kedua PNG 300 DPI + render PDF via `soffice --headless --convert-to pdf` → **73 PNG slide** (`22 + 31 + 20`, 150 DPI via `pdftoppm`), diperiksa slide demi slide

---

## 1. Ringkasan Putusan per Bahan

| # | Bahan | Putusan | Kritis | Mayor | Minor | Catatan Inti |
|---|---|---|---:|---:|---:|---|
| 1 | **Gambar FIG1** (`PhD_Research_Positioning…` & `Two_Layer_Security_Architecture…` `.{png,svg}`) | **`TERIMA DENGAN REVISI`** | 0 | 1 | 4 | Metadata & visual 300 DPI sangat bersih; 1 overstatement faktual pada kartu Shimizu di Gambar 1 (`"only the sign is released"` tanpa kualifikasi *dummy* heuristik). |
| 2 | **Deck Bahasa Bayi (31 slide) + Penjelasan** (`PRV3`) | **`TERIMA DENGAN REVISI`** | 0 | 4 | 5 | Visual 31/31 slide & larangan bersih; 4 isu mayor: `σ_flood ≥ 2⁴⁰·σ` usang (kontra v7 §3c & Gambar 2), salah terjemah `download` → `"unggahan"`, baris `De novo` Slide 19 kehilangan `6,4M/16` + salah pakai `≈`, propagasi klaim Shimizu di Slide 26. |
| 3 | **Deck PRISM v2 (20 slide)** (`PRV4`) | **`TERIMA DENGAN REVISI`** | 0 | 4 | 5 | Lulus 100% larangan ketat (**0** `"bayi"`, **0** `"bahasa sederhana"`, **0** kata terlarang di semua XML/notes/docProps); mewarisi 4 isu mayor PRISM/Gambar 1 yang sama dengan Bahan 2. |
| 4 | **Cek ulang tambalan REV21 — Deck Formal (22 slide) + Naskah** | **`TERIMA`** | 0 | 0 | 3 | **7/8 temuan REV21 `TERTUTUP`** (termasuk 3/3 Mayor: `M1`, `M2`, `M3`), **1 `SEBAGIAN`** (`m4` — hanya bagian opsional tersisa), **0 `TERBUKA`**; Slide 19 baru bersih dengan 2 catatan label minor. |
| | **Total** | — | **0** | **9** | **17** | *Catatan: 4 isu mayor pada Bahan 2 & 3 bersifat paralel (sumber bersama di `Penjelasan` + `Gambar 1`); perbaikan total ±15 menit.* |

---

## 2. Rekap Audit Silang Semua Bahan (Larangan, Metadata, DOI, Visual)

| Kriteria REV22 | Bahan 1 (FIG1) | Bahan 2 (Bahasa Bayi + Penjelasan) | Bahan 3 (PRISM v2) | Bahan 4 (Formal + Naskah) |
|---|---|---|---|---|
| **Metadata author & bersih AI/alat/REV/C1/J1/venue** | PNG `Author=avip`, `4000×2250`, 300 DPI; SVG 0 hit | `core.xml`: `avip`; 0 hit di 31 slide/notes/`Penjelasan` *(catatan `.xlsx`: `PptxGenJS`, `B1-m4`)* | `core.xml`: `avip`; 0 hit di 20 slide/notes *(catatan `.xlsx`: `PptxGenJS`, `P2-m4`)* | `core.xml`: `avip`; 0 hit di 22 slide/notes/`Naskah` *(catatan `.xlsx`: `PptxGenJS`, `m4`)* |
| **Larangan `"bayi"` & `"bahasa sederhana"` (PRISM v2)** | N/A | N/A (diizinkan untuk versi bahasa bayi) | **0 kemunculan** (`bayi`, `bahasa sederhana`, bahkan `sederhana`) di seluruh XML, notes, `docProps`, footer | N/A |
| **0 klaim `"pertama"` / overclaim** | 0 (`to our knowledge`, semua Tier 3 `PLANNED`) | 0 (hanya urutan/`"tidak saya klaim"`) | 0 (hanya urutan/`"tidak saya klaim"`) | 0 (hanya urutan/`"I must not claim"`) |
| **Kalimat baku riset & posisi PRISM vs `@avip`** | Posisi jelas; subjudul English ringkas (`F1-m3`) | Verbatim di Slide 1, 2, 23, 25, 28 + notes + `Penjelasan` | Verbatim di Slide 1, 2, 13, 14, 17 + notes | Verbatim di Slide 1, 2, 18, 19, 20 + `Naskah` |
| **13 DOI terverifikasi Crossref API** | N/A (sitasi nama+tahun) | **13/13 cocok** (`B1-m1`: tahun Akgün hilang) | **13/13 cocok** (`P2-m1`: tahun Akgün hilang) | **13/13 cocok** (termasuk tahun Akgün) |
| **Verifikasi visual (render PDF/PNG)** | 2/2 gambar bersih, 0 tumpang tindih/terpotong | 31/31 slide bersih, 0 tumpang tindih *(catatan skala PNG Slide 26–27, `B1-m3`)* | 20/20 slide bersih, 0 tumpang tindih *(catatan skala PNG Slide 15–16, `P2-m3`)* | 22/22 slide bersih, tumpang tindih Slide 7 REV21 hilang |

---

## 3. Bahan 1 — Dua Gambar Akademik FIG1

**Berkas:**
- `figures/PhD_Research_Positioning_Shimizu_PRISM_v1_2026-12-02.{png,svg}`
- `figures/Two_Layer_Security_Architecture_v1_2026-12-02.{png,svg}`
- `scripts/figures/generate_positioning_architecture_v1.py`

**PUTUSAN: `TERIMA DENGAN REVISI` *(0 Kritis, 1 Mayor, 4 Minor)*.**

### Kritis (0)
*(Tidak ada.)*

### Mayor (1)

#### F1-M1 — `[MAYOR]` Overstatement keluaran Shimizu 2015 pada Gambar 1 Tier 1 (`"only the sign is released"`)
- **Lokasi:** Gambar 1 Tier 1 kartu 1 (`scripts/figures/generate_positioning_architecture_v1.py:321`).
- **Bukti:** Kartu `Shimizu et al., BMC Bioinf. 2015` menulis `"Server recomputes |q|; only the sign is released"`. Pada protokol aktual Shimizu (`SH v2 §0, §2, §4, §8`), *user* pemegang kunci tetap mendekripsi seluruh nilai $\overline{TI}$ asli yang hanya disamarkan *dummy* heuristik (`"in our basic protocol, the value of TĪ(p,q) is fully obtained by the user"`), dan keluaran akhirnya adalah **jumlah** (*count*), bukan pelepasan tanda kriptografis. Brief `FIG1:34` juga tidak meminta frasa `"only the sign is released"`. Pernyataan datar ini bertentangan dengan kritik utama terhadap Shimizu pada review v2 dan ketiga deck.
- **Usulan perbaikan:** Ubah baris `:321` menjadi `"Server recomputes |q|; count-only goal via heuristic dummy padding (real TĪ values still decrypted)"` (atau versi ringkas `"Server recomputes |q|; sign/count goal via heuristic dummies (real TĪ decrypted)"`).

### Minor (4)

#### F1-m1 — `[MINOR]` Ketegangan internal model lawan klinisi pada Gambar 2
- **Lokasi:** Gambar 2 kotak `Querying clinician` (`generate_positioning_architecture_v1.py:419`) vs baris bawah (`:510`).
- **Bukti:** Kotak `Querying clinician` menulis `"Threat: may be malicious in its choice of q values (malformed ciphertexts: Years 2–3)"`, sedangkan baris bawah menulis `"Adversaries (semi-honest): the cloud, the clinician, up to 2 hospitals..."` tanpa menjelaskan relasi keduanya (semi-honest pada eksekusi protokol/ciphertext, tetapi klinisi boleh memilih nilai $q$ non-biner/adversarial yang disaring kebijakan dalam $F_{\text{SPQ}}$, sesuai `v7 §3a/§3c`).
- **Usulan perbaikan:** Ubah pembuka baris `:510` menjadi `"Adversaries (semi-honest protocol/ciphertexts; clinician may choose adversarial q values): ..."`.

#### F1-m2 — `[MINOR]` Pengelompokan `"BFV depth-1 circuit per record:"` pada Gambar 2 dan kualifikasi depth Stage 2
- **Lokasi:** Gambar 2 kotak `Untrusted cloud` (`generate_positioning_architecture_v1.py:425-429`).
- **Bukti:** `⟦|q|⟧` dan `⟦γ⟧` ditaruh sebagai butir sejajar di bawah `"BFV depth-1 circuit per record:"`, padahal hanya `⟦Z_i⟧` yang dihitung per rekam ($O(N)$), sedangkan `⟦|q|⟧` dan `⟦γ⟧` dihitung **sekali per kueri** ($O(1)$ terhadap $N$, `v7 §3a`). Selain itu, kedalaman penuh Stage 2 (dengan *masking* $R_t$ + *flooding* + $t$ MPC) belum diverifikasi tetap depth 1 (`PR v2 §7.2`, Formal Slide 18).
- **Usulan perbaikan:** Pisahkan `"Per record (depth 1): ⟦Z_i⟧ = … (⟦|x_i|⟧ broadcast offline)"` dan `"Per query: ⟦|q|⟧ recomputed; ⟦γ⟧ masked binary check (k checks, coins r from committee)"`, serta tulis `(full depth / n = 16384 not yet verified)` di Step ②.

#### F1-m3 — `[MINOR]` Simbol `v` tak terdefinisi pada Gambar 2 & batas peran kotak Layer 2
- **Lokasi:** Gambar 2 kotak `Repeated-query audit` (`generate_positioning_architecture_v1.py:470`) dan kontainer `LAYER 2` (`:458-473`).
- **Bukti:** Butir `"blind spot (v < τ·w_min)"` memakai simbol `v` tanpa definisi `v = |x_i|` (di Gambar 1 `:358` definisi tersebut dicantumkan). Selain itu, `LAYER 2` digambar sejajar sebagai kotak tahap ke-4 alur data dengan panah kembali ke klinisi, padahal `Controlled 1-bit release` dieksekusi komite di akhir MPC sementara `Repeated-query audit` adalah lapisan evaluasi/kebijakan luring. (Opsional: tambahkan `"genetically similar (shared rare variants)"` pada subjudul Gambar 1 agar 100% paralel dengan kalimat baku riset.)
- **Usulan perbaikan:** Ubah `:470` menjadi `"(v < τ·w_{min}, v = |x_{i}|)"` dan tambahkan keterangan tipis di bawah judul `LAYER 2`: `"MPC output gate & offline audit"`.

#### F1-m4 — `[MINOR]` Sinkronisasi catatan kaki Gambar 1 pasca-LIT3 & ketaksamaan ketat `τ_min`
- **Lokasi:** Gambar 1 Tier 2 kanan (`generate_positioning_architecture_v1.py:359`) dan catatan kaki (`:392`).
- **Bukti:** (1) Baris `:359` menulis `"τ_min blocks only probes sharing ≤ 1 locus"` tanpa menyebut syarat ketat `τ_min > 1/w_min` (`v7 §3a/§3d`; pada `τ = 1/w_min`, $v=1$ masih bocor). (2) Catatan kaki `:392` masih menulis `"a targeted search is pending"`. Pencarian `LIT3` (`same_case_search_v1_2026-12-02.md`, terbit setelah gambar dibuat) menemukan `PatDiscover 2025` dan `Jagadeesh 2019` yang wajib dikutip di naskah (`CLAUDE.md §7 2026-12-02`), meski tidak menutup celah Lapis 1 (PatDiscover memakai *single key manager*, atribut klinis, klien mendekripsi hasil).
- **Usulan perbaikan:** Tulis `τ_{min} (> 1/w_{min})` di `:359`; pada revisi berikutnya untuk naskah, perbarui catatan kaki dengan menyertakan `PatDiscover 2025` dan `Jagadeesh 2019`.

---

## 4. Bahan 2 — Deck Bahasa Bayi (31 Slide) + Penjelasan (`PRV3`)

**Berkas:**
- `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v1_2026-12-02.pptx`
- `presentations/generators/build_paper_review_shimizu_prism_bahasa_bayi.js`
- `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md`

**PUTUSAN: `TERIMA DENGAN REVISI` *(0 Kritis, 4 Mayor, 5 Minor)*.**

### Kritis (0)
*(Tidak ada. Seluruh 31 slide + 31 notes + `docProps` + `Penjelasan` bebas kata terlarang; 0 klaim "pertama"; seluruh analogi teknis di 31 slide tepat dan didampingi kualifikasi `"Sebenarnya lebih rumit"`.)*

### Mayor (4)

#### B1-M1 — `[MAYOR]` Syarat *noise flooding* usang `σ_flood ≥ 2⁴⁰·σ` pada catatan Slide 18 dan `Penjelasan` baris 394
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:662` (`notesSlide18.xml`); `Penjelasan_Bahasa_Bayi_...md:394`.
- **Bukti:** Kedua berkas menulis `"proyek saya memakai syarat σ_flood ≥ 2⁴⁰·σ"`. Proposal aktif `v7 §3c` baris 371 secara eksplisit membatalkan angka salinan tersebut: **`"σ_flood: Diturunkan, bukan disalin '2^40σ'. Jumlah pemanggilan Enc2Share Q = B(N+1+k) per klinisi ... Target total ≤ 2^−λ_s ⇒ per pemanggilan ≤ 2^−(λ_s + log2 Q)."`** Bahkan Slide 27 (Gambar 2 tertanam + catatan `:942`) di deck yang sama sudah memakai `Q = B(N+1+k)`, sehingga deck ini bertentangan secara internal.
- **Usulan perbaikan:** Ganti di `:662` dan `Penjelasan:394` menjadi `"besar derau harus diturunkan untuk total Q = B(N+1+k) pemanggilan Enc2Share per klinisi (bukan menyalin satu angka tetap 2⁴⁰·σ)"`.

#### B1-M2 — `[MAYOR]` Salah terjemah `"download time"` → `"unggahan lama"` (upload) pada Slide 21 dan `Penjelasan` baris 446
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:756, 770` (`slide21.xml`, `notesSlide21.xml`); `Penjelasan_Bahasa_Bayi_...md:446`.
- **Bukti:** Slide 21 (`Diakui penulis`) dan catatan menulis `"Hasil ADD-IN besar; unggahan lama untuk data besar"` (`Penjelasan:446`: `"unggahan makin lama"`). Sumber `PR v2 §6.2` baris 214 (dan deck formal Slide 16) menulis **`"Ciphertext ADD-IN besar, waktu unduh naik (§7)"`** (*download* time, bukan *upload*/unggahan — unggahan dilakukan sekali oleh RS, sedangkan hasil ADD-IN 201–805 MB memperbesar waktu **unduh** oleh peneliti).
- **Usulan perbaikan:** Ubah `"unggahan lama"` / `"unggahan makin lama"` menjadi `"waktu unduh makin lama"` pada Slide 21, catatan `:756`, dan `Penjelasan:446`.

#### B1-M3 — `[MAYOR]` Baris `De novo` pada tabel hasil Slide 19 kehilangan ukuran dataset (`6,4 juta varian, 16 sampel`), plus penyalahgunaan tanda `≈` pada angka eksak (Slide 15 & Slide 19)
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:578` (Slide 15), `:692, 702, 705` (Slide 19); `Penjelasan_Bahasa_Bayi_...md:297, 365, 770`.
- **Bukti:**
  1. Pada Slide 19, baris 1 tabel menulis `Resesif / dominan, 1,6 juta varian, 128 sampel` (`254 s` vs `15 s`), lalu baris 2 tepat di bawahnya hanya menulis `De novo` (`33 s` vs `1,5 s`) tanpa menyebut **`6,4 juta varian, 16 sampel`** (`PR v2 §0, §5`). Hal sama terjadi di catatan `:692` dan `Penjelasan:365, 770`. Ini menyesatkan karena pembaca mengira kedua baris memakai ukuran data yang sama.
  2. Baris 5 Slide 19 (`:705`) menulis `≈ 214–224 ms (tetap)` padahal `214 / 218 / 224 ms` adalah angka **eksak** Tabel 7 PRISM (`PR v2 §5`), bukan bacaan grafik dan bukan pembulatan; Slide 15 (`:578`) menulis `di PRISM ≈ 25.000 varian per kotak` padahal `25.000` adalah konstanta eksak kode publik `commit f67470a` (tidak disebut di teks paper). Kedua `≈` ini bertentangan dengan legenda footer deck sendiri (`"≈" = dibaca dari grafik`).
- **Usulan perbaikan:** Ubah baris 2 Slide 19 (+ catatan `:692` & `Penjelasan:365, 770`) menjadi `"De novo, 6,4 juta varian, 16 sampel"`; hapus `≈` pada Slide 19 baris 5 (`214–224 ms (hampir tetap)`) dan Slide 15 (`di kode PRISM: 25.000 varian per kotak`; tambahkan keterangan sumber kode di `Penjelasan:297`).

#### B1-M4 — `[MAYOR]` Propagasi klaim `"hanya tanda yang dirilis"` untuk Shimizu 2015 pada Slide 26 (gambar tertanam + catatan lisan)
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:909, 924` (`slide26.xml`, `notesSlide26.xml`).
- **Bukti:** Catatan Slide 26 (`:909`) berbunyi `"Shimizu 2015: rumus Z_i, server menghitung |q|, hanya tanda yang dirilis..."` menyalin Gambar 1 tertanam (`F1-M1`). Ini langsung bertentangan dengan Slide 7, 8, dan 12 di deck yang sama yang menekankan bahwa *user* tetap membuka nilai $\overline{TI}$ asli di antara *dummy* heuristik.
- **Usulan perbaikan:** Setelah `F1-M1` diperbaiki pada Gambar 1, bangun ulang deck agar PNG baru tertanam, dan ubah catatan `:909` menjadi `"...menargetkan rilis jumlah/tanda lewat dummy heuristik (nilai TĪ asli tetap terlihat)"`.

### Minor (5)

#### B1-m1 — `[MINOR]` Salah rujuk nomor bagian `review PRISM v2` di footer Slide 16–19 & tahun terbit Akgün dkk. hilang di Slide 31
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:619, 648, 684, 711, 1054`.
- **Bukti:** Di `paper_review_PRISM_Akkaya2025_v2_2026-12-01.md`, eksperimen dan Tabel 2/5/7 berada di **§5** (bukan §6 = Kelebihan dan kelemahan), alur protokol di **§3.3** (bukan §4, §5.2 yang merupakan nomor bagian paper PRISM), dan model ancaman di **§2.2–§2.3, §4** (bukan §4, §7). Pada Slide 31 (`:1054`), entri `Akgün dkk.` tidak mencantumkan tahun terbit `(daring 2020, cetak 2021)`.
- **Usulan perbaikan:** Koreksi nomor bagian review di footer Slide 16–19 dan tambahkan tahun `(daring 2020, cetak 2021)` pada Akgün dkk. di Slide 31.

#### B1-m2 — `[MINOR]` Lima detail ketepatan kecil pada Slide 5, 23, 25, 28, dan `Penjelasan`
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:266` (Slide 5), `:836–842` (Slide 23), `:893–894` (Slide 25), `:972, 979` (Slide 28); `Penjelasan:509–516, 670, 673`.
- **Bukti:** (1) Slide 5 (`:266`) melewatkan syarat `gcd(a,b) = 1` (ada di `Penjelasan:84`). (2) Slide 23 dan `Penjelasan §C.1` (`:509–516`) belum menyebut *mask* seragam seluruh $R_t$ per RS di dalam `Enc2Share` (baru muncul di Slide 27). (3) Slide 25 baris `Penyerang` (`:893`) belum memberi kualifikasi `(Stage 1)` pada `rumah sakit pemegang kunci` (ada di notes `:880`), dan baris `Pertahanan` (`:894`) belum berlabel `(RENCANA)`. (4) Slide 28 (`:972`) menulis `Stage 1 lebih lemah` tanpa menyebut pembandingnya (PRISM & Shimizu, ada di notes `:955`), dan (`:979`) menulis `“1024 core”` tanpa kualifikasi `sebagai pengukuran`. (5) `Penjelasan:670, 673` menyebut `"pesan ketiga"` dan `"pesan ketujuh"` (mencampur nomor langkah 3/7 dengan 2 pesan; sudah tepat di Slide 7 deck).
- **Usulan perbaikan:** Lengkapi label/kualifikasi ringkas tersebut dan perbaiki `"pesan ketiga/ketujuh"` → `"langkah ke-3 (pesan pertama)"` / `"langkah ke-7 (pesan kedua)"` di `Penjelasan:670, 673`.

#### B1-m3 — `[MINOR]` Ukuran efektif teks gambar tertanam (Slide 26–27) pada proyektor ruang besar
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:129–133` (Slide 26–27).
- **Bukti:** Kedua PNG 13,33×7,5 in (teks badan 10,0–10,3 pt) diskalakan ke `h = 5,72 in` (`×0,763`), sehingga teks badan efektif menjadi `≈ 7,6–7,9 pt` (subskrip `≈ 5,7 pt`). Bersih dan terbaca di layar dekat, tetapi agak rapat di proyektor jarak jauh.
- **Usulan perbaikan:** Pertimbangkan memperbesar tinggi area gambar (`h = 6,15–6,25 in` dengan judul 1 baris rapat) atau membuka berkas PNG asli layar penuh saat presentasi.

#### B1-m4 — `[MINOR]` Metadata `.xlsx` tertanam (`PptxGenJS`) & path lokal repositori pada footer
- **Lokasi:** `ppt/embeddings/Microsoft_Excel_Worksheet{1,2}.xlsx!docProps/core.xml`; footer `Sumber:` Slide 2–31.
- **Bukti:** Kedua workbook Excel chart tertanam memuat `<dc:creator>PptxGenJS</dc:creator>` (nama pustaka, bukan AI/agen; metadata utama `docProps/core.xml` sudah `avip`). Footer memuat path lokal repositori (`presentations/notes/...`, `literature/notes/...`).
- **Usulan perbaikan:** Opsional — bersihkan `core.xml` workbook tertanam di `apply_theme` dan ringkas footer ke sitasi bagian paper.

#### B1-m5 — `[MINOR]` Pemutakhiran catatan `"pencarian terarah belum selesai"` pasca-LIT3
- **Lokasi:** `build_paper_review_shimizu_prism_bahasa_bayi.js:170, 921`.
- **Bukti:** Setelah `LIT3` (2026-12-02), pencarian kasus sama sudah menemukan `PatDiscover 2025` dan `Jagadeesh 2019` (`CLAUDE.md §4 #10, §7`). Tidak ada pelanggaran "pertama", tetapi catatan status pencarian akan lebih mutakhir bila diperbarui pada revisi berikutnya.
- **Usulan perbaikan:** Selaraskan catatan pembicara Slide 2 & Slide 26 dengan temuan LIT3 bila deck direvisi.

---

## 5. Bahan 3 — Deck PRISM Only v2 (20 Slide, `PRV4`)

**Berkas:**
- `presentations/paper_review/Paper_Review_PRISM_v2_2026-12-02.pptx`
- `presentations/generators/build_paper_review_prism_v2.js`

**PUTUSAN: `TERIMA DENGAN REVISI` *(0 Kritis, 4 Mayor, 5 Minor)*.**

### Kritis (0)
*(Tidak ada. Audit XML penuh memverifikasi **0 kemunculan** kata `"bayi"`, `"bahasa sederhana"`, bahkan `"sederhana"`, serta 0 kata `"Claude"`/`"AI"`/agen/thread/REV/C1/J1/venue di seluruh 20 slide XML, 20 notes XML, `docProps/core.xml` [`avip`], `docProps/app.xml`, dan slide master. Footer `Sumber:` juga telah dibersihkan dari nama berkas `...Bahasa_Bayi...`.)*

### Mayor (4)

#### P2-M1 — `[MAYOR]` Syarat *noise flooding* usang `σ_flood ≥ 2⁴⁰·σ` pada catatan Slide 8
- **Lokasi:** `build_paper_review_prism_v2.js:354` (`notesSlide8.xml`).
- **Bukti:** Sama dengan `B1-M1` — menulis `"proyek saya memakai syarat σ_flood ≥ 2⁴⁰·σ"`, bertentangan dengan `v7 §3c` baris 371 (`Diturunkan, bukan disalin "2^40σ"`, ukuran $Q = B(N+1+k)$) dan Gambar 2 tertanam di Slide 16 deck ini sendiri.
- **Usulan perbaikan:** Ganti menjadi penurunan *noise flooding* untuk $Q = B(N+1+k)$ panggilan `Enc2Share` per klinisi.

#### P2-M2 — `[MAYOR]` Salah terjemah `"download time"` → `"unggahan lama"` (upload) pada Slide 11
- **Lokasi:** `build_paper_review_prism_v2.js:447, 461` (`slide11.xml`, `notesSlide11.xml`).
- **Bukti:** Sama dengan `B1-M2` — menulis `"Hasil ADD-IN besar; unggahan lama untuk data besar"`, padahal PRISM §7 / `PR v2 §6.2` menyatakan **waktu unduh** (*download time*) yang naik akibat ciphertext hasil ADD-IN 201–805 MB.
- **Usulan perbaikan:** Ubah `"unggahan lama"` menjadi `"waktu unduh makin lama"` pada slide dan catatan pembicara.

#### P2-M3 — `[MAYOR]` Baris `De novo` di tabel hasil Slide 9 kehilangan ukuran dataset (`6,4 juta varian, 16 sampel`), plus penyalahgunaan tanda `≈` pada angka eksak di Slide 5 & Slide 9
- **Lokasi:** `build_paper_review_prism_v2.js:270` (Slide 5), `:384, 394, 397` (Slide 9).
- **Bukti:** Sama dengan `B1-M3`: (1) Baris 2 Slide 9 (`De novo | 33 s | 1,5 s (hingga 22×)`) dan catatan `:384` tidak menyebut `6,4 juta varian, 16 sampel`, padahal tepat di bawah baris `1,6 juta varian, 128 sampel`; (2) Baris 5 Slide 9 (`≈ 214–224 ms`) memakai `≈` pada angka eksak Tabel 7, dan Slide 5 (`≈ 25.000 varian per kotak`) memakai `≈` pada konstanta eksak kode `commit f67470a`, bertentangan dengan legenda footer `"≈" = dibaca dari grafik`.
- **Usulan perbaikan:** Lengkapi baris 2 Slide 9 (+ catatan `:384`) dengan `6,4 juta varian, 16 sampel`; hapus `≈` di Slide 9 baris 5 dan Slide 5 (tulis `"di kode PRISM: 25.000 varian per kotak"`).

#### P2-M4 — `[MAYOR]` Propagasi klaim `"hanya tanda yang dirilis"` untuk Shimizu 2015 pada Slide 15 (gambar tertanam + catatan lisan)
- **Lokasi:** `build_paper_review_prism_v2.js:576, 591` (`slide15.xml`, `notesSlide15.xml`).
- **Bukti:** Sama dengan `B1-M4` — gambar tertanam (`F1-M1`) dan catatan `:576` menyatakan `"hanya tanda yang dirilis"` untuk Shimizu 2015. Di deck PRISM v2 dampaknya bahkan lebih besar daripada di Bahan 2 karena seluruh slide Shimizu dihapus, sehingga tidak ada slide mana pun yang mengklarifikasi bahwa *user* Shimizu tetap mendekripsi nilai $\overline{TI}$ asli di antara *dummy* heuristik.
- **Usulan perbaikan:** Perbaiki Gambar 1 (`F1-M1`), sematkan ulang, dan perbarui catatan `:576`.

### Minor (5)

#### P2-m1 — `[MINOR]` Salah rujuk nomor bagian `review PRISM v2` di footer Slide 6–9 & tahun terbit Akgün dkk. hilang di Slide 20
- **Lokasi:** `build_paper_review_prism_v2.js:311, 340, 376, 403, 720`.
- **Bukti:** Sama dengan `B1-m1` (`§6` → `§5`, `§4, §5.2` → `§3.3`, `§4, §7` → `§2.2–§2.3, §4`; entri `Akgün dkk.` di Slide 20 tanpa tahun terbit).
- **Usulan perbaikan:** Betulkan nomor bagian review di footer Slide 6–9 dan tambahkan `(daring 2020, cetak 2021)` di Slide 20.

#### P2-m2 — `[MINOR]` Rumus eksplisit $Z_i$ belum diperkenalkan sebelum Slide 13–14, plus label kecil pada Slide 13–14
- **Lokasi:** `build_paper_review_prism_v2.js:518, 521, 560–561`.
- **Bukti:** Karena slide Shimizu dihapus, Slide 13 langsung menyebut `"mirip bila Z_i ≥ 0"` dan `"Guard 2: Z_i tidak 'memutar'"` tanpa pernah menampilkan bentuk $Z_i = (a+b)\langle q, x_i \rangle - a(|q| + |x_i|)$ (rumus baru muncul sangat kecil di dalam Gambar 2 pada Slide 16). Selain itu, Slide 13 belum menyebut *mask* $R_t$ dalam `Enc2Share`; Slide 14 baris `Penyerang` belum memberi `(Stage 1)` pada `rumah sakit pemegang kunci`, dan baris `Pertahanan` tanpa `(RENCANA)`.
- **Usulan perbaikan:** Sisipkan 1 baris rumus $Z_i = (a+b)\langle q, x_i \rangle - a(|q|+|x_i|)$ di kartu `Rumus dan jawaban` Slide 13, plus label `(Stage 1)` dan `(RENCANA)` di Slide 14.

#### P2-m3 — `[MINOR]` Ukuran efektif teks gambar tertanam (Slide 15–16) pada proyektor jarak jauh
- **Lokasi:** `build_paper_review_prism_v2.js:130–134` (Slide 15–16).
- **Bukti:** Sama dengan `B1-m3` (`h = 5,72 in` → teks badan efektif `≈ 7,6–7,9 pt`).
- **Usulan perbaikan:** Sama dengan `B1-m3`.

#### P2-m4 — `[MINOR]` Metadata `.xlsx` tertanam (`PptxGenJS`) & path lokal di footer
- **Lokasi:** `ppt/embeddings/Microsoft_Excel_Worksheet1.xlsx!docProps/core.xml`; footer `Sumber:`.
- **Bukti:** Sama dengan `B1-m4` (workbook Excel tertanam memuat `PptxGenJS`; `docProps/core.xml` utama bersih `avip`).
- **Usulan perbaikan:** Sama dengan `B1-m4`.

#### P2-m5 — `[MINOR]` Pemutakhiran catatan `"pencarian terarah belum selesai"` pasca-LIT3
- **Lokasi:** `build_paper_review_prism_v2.js:169, 588`.
- **Bukti:** Sama dengan `B1-m5`.
- **Usulan perbaikan:** Selaraskan catatan Slide 2 & Slide 15 dengan LIT3 (`PatDiscover 2025`, `Jagadeesh 2019`) pada revisi berikutnya.

---

## 6. Bahan 4 — Cek Ulang Tambalan REV21 pada Deck Formal (22 Slide) + Naskah

**Berkas:**
- `presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx` (kini **22 slide** karena penambahan Slide 19 `"PRISM vs my research: same tools, different security problem"`, sehingga Slide 19–21 lama bergeser ke Slide 20–22)
- `presentations/generators/build_paper_review_shimizu_prism.js`
- `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md`
- Acuan temuan: `internal_review/reviews/review_paper_review_deck_v1_2026-12-02.md`

**PUTUSAN: `TERIMA` *(0 Kritis, 0 Mayor, 3 Minor)*.**

### 6.1 Tabel Status Setiap Temuan REV21

| ID REV21 | Tingkat | Ringkasan Temuan REV21 | Status | Bukti Verifikasi (2026-12-04) |
|---|---|---|---|---|
| **M1** | Mayor | Kelengkapan `"I must not claim"` & *trade-off* dua arah Shimizu vs Stage 1 (Slide 19→20), serta presisi baris `Scheme`, `Output`, `Threat model` (Slide 18) | **`TERTUTUP`** | Slide 20 (`:618`) menambahkan `Mouchet 2021`, `Raisaro 2017`, `Salem 2019`, `Woods 2023`, `"first for SNPs"`; (`:624`) menambahkan arah keunggulan BFV (`EdalatNejad 2023; SQUiD 2024`, bukan kebaruan); Slide 18 (`:576, 578, 580`) mengualifikasi depth/n Stage 2, indeks `i` Mode B, klinisi jahat pada nilai `q`, dan `dishonest-majority MPC`. `Naskah:111–113, 128–130` selaras. *(Catatan kecil: non-kolusi pemilih koin `r` di Stage 1 tidak disebut di Slide 18, tetapi seluruh usulan perbaikan M1 sudah diterapkan.)* |
| **M2** | Mayor | Kontradiksi `ℓ + 1` vs `166` (Slide 3 + `Naskah:26`); hilangnya `"up to"` pada `17×`/`22×` dan lingkup `MUL-IN` (Slide 11 + `Naskah:74`) | **`TERTUTUP`** | Slide 3 (`:179`) & `Naskah:26`: `ℓ + 1 queries (167 for MACCS 166 bit; the introduction says "about ℓ")`. Slide 11 (`:398, 402`) & `Naskah:73–74`: `"Recessive / dominant (Alg. 1): ... De novo (Alg. 3) differs"` dan `"up to 17× ... and up to 22×"`. |
| **M3** | Mayor | Tumpang tindih visual `0,07 in` pada 4 kartu angka Slide 7; referensi hilang di Slide 21→22 (`Cheon 2024`, `Checri 2024`, `Akgün 2021`, `Mouchet 2021`) | **`TERTUTUP`** | Slide 7 (`:281–289`): lebar `big` `2.35 → 2.24`, kolom kanan `x = 10.38 → 10.49`; diverifikasi visual pada render `formal/slide-07.png` (celah bersih `0,15 in`, rata kanan dengan kartu bawah). Slide 22 (`:656–658`): seluruh 13 DOI (`Cheon`, `Checri`, `Akgün`, `Mouchet`, `Raisaro`, `Woods`, `SQUiD`, dst.) tercantum dan lolos Crossref API 13/13. |
| **m1** | Minor | Slide 4 `(≈ ℓ ciphertexts)` + nomor langkah `3`/`7`; Slide 5 syarat `|q| ≥ 1`; `Naskah` Q2 tambah `padding positif` | **`TERTUTUP`** | Slide 4 (`:202–203`): `3  Enc(q_1 … q_ℓ) + NIZK per bit (ℓ ciphertexts + ℓ proofs)` dan `7  T = ...`; Slide 5 (`:217`): `(valid for |q| ≥ 1)`; `Naskah:151`: `"maupun padding positif (bila v ≥ τ·w_min)"`. |
| **m2** | Minor | Keterangan seri `3.2 M` & titik `32, 64` sampel pada grafik Slide 15 | **`TERTUTUP`** | Slide 15 (`:503`): ditambahkan `"3.2 M omitted for clarity (same crossover); 32 and 64 samples not read."` |
| **m3** | Minor | Ukuran font kartu Slide 10 & 17, label panah Slide 12, tag `MY ANALYSIS` Slide 7, tanggal `2026-12-01` footer Slide 19→20 | **`TERTUTUP`** | Slide 10 (`:360–375`) & Slide 17 (`:552–564`) naik ke `12–12,5 pt`; label panah Slide 12 (`:413–418`) naik ke `11 pt`; Slide 7 (`:266`) menambah `MY ANALYSIS`; footer Slide 20 (`:632`) memuat `2026-12-01`. Terkonfirmasi visual. |
| **m4** | Minor | Catatan Slide 21→22 (`semua DOI`); opsional: `PptxGenJS` di `.xlsx` tertanam & gaya path lokal di footer | **`SEBAGIAN`** | Catatan Slide 22 (`Naskah:139`) sudah diperbarui (`"Semua DOI di slide ini sudah dicek di Crossref..."`). Dua butir opsional (`Microsoft_Excel_Worksheet{1..4}.xlsx!docProps/core.xml` masih `PptxGenJS`, dan path lokal `literature/notes/...` di footer) belum diubah — tidak melanggar aturan brief. |
| **m5** | Minor | Kualifikasi status rencana pada Lesson 1 Slide 20→21 | **`TERTUTUP`** | Slide 21 (`:639`) & `Naskah:134`: ditambahkan `"(planned for Stage 2; each building block is cited)"`. |

**Rekap status REV21:** **7 `TERTUTUP`** (`M1`, `M2`, `M3`, `m1`, `m2`, `m3`, `m5`), **1 `SEBAGIAN`** (`m4`, hanya opsional), **0 `TERBUKA`**.

### 6.2 Catatan Minor Baru pada Deck Formal + Naskah (3 Minor, tidak menghambat `TERIMA`)

#### R21-n1 — `[MINOR]` Presisi label kecil pada Slide 19 baru (`PRISM vs my research`) dan redaksi `Naskah:33`
- **Lokasi:** `build_paper_review_shimizu_prism.js:597–598` (Slide 19); `Naskah_Paper_Review_Shimizu_PRISM_v1_2026-12-02.md:33`.
- **Bukti:** (1) Di Slide 19 baru, baris `Attacker on the output` (`:597`) menulis `and the key-holding hospital` tanpa kualifikasi `(Stage 1)` (kontras dengan `Honest notes` di bawahnya); baris `Defence` (`:598`) belum memberi label `(planned)` (pada `Naskah:122` sudah ditulis `"Rencana saya"`). (2) `Naskah:33` menulis `"Pesan ke-3 ... pesan ke-7"` (mencampur nomor langkah 3/7 dengan 2 pesan total).
- **Usulan perbaikan:** Tambahkan `(Stage 1)` di `:597`, `(planned)` di `:598`, dan ubah `Naskah:33` menjadi `"Langkah ke-3 (pesan 1) ... langkah ke-7 (pesan 2)"`.

#### R21-n2 — `[MINOR]` Kualifikasi ringkas klausa Shimizu pada Slide 2
- **Lokasi:** `build_paper_review_shimizu_prism.js:161` (Slide 2).
- **Bukti:** Bullet 3 kartu Shimizu menulis `"Releases only the threshold outcome, not the score"`. Meski segera diklarifikasi pada Slide 4 dan Slide 6 (bahwa *user* tetap melihat nilai $\overline{TI}$ asli di antara *dummy* heuristik), menambahkan `"(goal, via heuristic dummies)"` menjaga konsistensi penuh sejak slide pembuka.
- **Usulan perbaikan:** Ubah menjadi `"Targets threshold-only release (via heuristic dummies); server recomputes |q|; rejects non-binary queries."`

#### R21-n3 — `[MINOR]` Sisa opsional REV21 `m4` & sinkronisasi LIT3 untuk revisi mendatang
- **Lokasi:** `ppt/embeddings/Microsoft_Excel_Worksheet{1..4}.xlsx!docProps/core.xml`; Slide 20 & 22.
- **Bukti:** Sama dengan `m4` (opsional, bukan pelanggaran) dan catatan pasca-LIT3 (`PatDiscover 2025` & `Jagadeesh 2019` kini masuk `CLAUDE.md §4 #10` untuk dikutip pada naskah).
- **Usulan perbaikan:** Tidak perlu mengubah deck formal sekarang; masukkan `PatDiscover 2025` & `Jagadeesh 2019` saat menyusun naskah atau versi deck selanjutnya.

---

## 7. Lampiran Verifikasi Teknis

### 7.1 Verifikasi 13 DOI via Crossref REST API (2026-12-04)
Seluruh 13 DOI yang tercantum di ketiga deck cocok 100% dengan catatan Crossref:
1. `10.1186/1471-2105-16-S18-S6` — Shimizu dkk. (2015), *BMC Bioinformatics* ✓
2. `10.1093/bioinformatics/btaf468` — Akkaya, Erdoğmuş, Akgün (2025), *Bioinformatics* ✓
3. `10.1109/TIFS.2019.2903651` — Essex (2019), *IEEE TIFS* ✓
4. `10.2478/popets-2019-0004` — Salem dkk. (2019), *PoPETs* ✓
5. `10.1016/j.jisa.2024.103861` — Pratapa & Essex (2024), *JISA* ✓
6. `10.56553/popets-2023-0091` — EdalatNejad dkk. (2023), *PoPETs* ✓
7. `10.1186/s13059-024-03447-9` — Blindenbach dkk. / SQUiD (2024), *Genome Biology* ✓
8. `10.2478/popets-2021-0071` — Mouchet dkk. (2021), *PoPETs* ✓
9. `10.1093/jamia/ocw167` — Raisaro dkk. (2017), *JAMIA* ✓
10. `10.2196/44700` — Woods dkk. (2023), *JMIR Bioinformatics and Biotechnology* ✓
11. `10.1145/3658644.3690341` — Cheon dkk. (2024), *ACM CCS* ✓
12. `10.1007/978-3-031-68382-4_1` — Checri dkk. (2024), *CRYPTO / LNCS* ✓
13. `10.1093/bioinformatics/btaa641` — Akgün dkk. (2020/2021), *Bioinformatics* ✓

### 7.2 Urutan Tambalan Tercepat (untuk Penulis, ±15 menit)
1. **Perbaiki Gambar 1 (`F1-M1`) + minor Gambar 1–2 (`F1-m1..m3`)** di `scripts/figures/generate_positioning_architecture_v1.py`, lalu jalankan ulang generator agar kedua PNG & SVG terbarui.
2. **Perbaiki 3 isu mayor di `Penjelasan` (`B1-M1..M3`), generator `Bahasa Bayi` (`B1-M1..M4`), dan generator `PRISM v2` (`P2-M1..M4`)**:
   - Ganti `σ_flood ≥ 2⁴⁰·σ` → diturunkan untuk $Q = B(N+1+k)$ (`B1-M1` / `P2-M1`).
   - Ganti `"unggahan lama"` → `"waktu unduh makin lama"` (`B1-M2` / `P2-M2`).
   - Lengkapi `De novo` dengan `6,4 juta varian, 16 sampel` dan hapus `≈` pada `214–224 ms` & `25.000` (`B1-M3` / `P2-M3`).
   - Perbarui catatan Slide 26 (`Bahasa Bayi`) / Slide 15 (`PRISM v2`) agar selaras dengan Gambar 1 baru (`B1-M4` / `P2-M4`), plus perbaiki nomor bagian review & tahun Akgün (`B1-m1` / `P2-m1`).
3. **Bangun ulang kedua deck `.pptx`** agar PNG Gambar 1 yang sudah direvisi ikut tertanam, lalu verifikasi grep 0 kata terlarang (`bayi`, `bahasa sederhana`, nama alat/AI) pada XML akhir.
