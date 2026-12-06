# Review Cek Ulang (`REV22b`) — Tambalan REV22 pada 2 Gambar & 3 Deck Paper Review

- **Tanggal review:** 2026-12-04
- **Peran:** Reviewer independen (read-only pada seluruh repo kecuali berkas review ini; tidak menyunting berkas sumber/deck/gambar dan tidak melakukan commit/push)
- **Acuan review sebelumnya:** `internal_review/reviews/review_decks_figures_v1_2026-12-04.md` (`REV22`, 26 temuan: 9 Mayor, 17 Minor)
- **Berkas yang dicek ulang:**
  1. **Bahan 1 (Gambar v2):** `figures/PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.{png,svg}`, `figures/Two_Layer_Security_Architecture_v2_2026-12-04.{png,svg}`, `scripts/figures/generate_positioning_architecture_v2.py`
  2. **Bahan 2 (Bahasa Bayi v2 + Penjelasan v2):** `presentations/paper_review/Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v2_2026-12-04.pptx`, `presentations/generators/build_paper_review_shimizu_prism_bahasa_bayi.js`, `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v2_2026-12-04.md`
  3. **Bahan 3 (PRISM v3):** `presentations/paper_review/Paper_Review_PRISM_v3_2026-12-04.pptx`, `presentations/generators/build_paper_review_prism_v2.js`
  4. **Bahan 4 (Formal v2 + Naskah v2):** `presentations/paper_review/Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx`, `presentations/generators/build_paper_review_shimizu_prism.js`, `presentations/notes/Naskah_Paper_Review_Shimizu_PRISM_v2_2026-12-04.md`
  5. **Utilitas pendukung tambalan:** `presentations/generators/scrub_embedded_metadata.js`

---

## 1. Ringkasan Putusan per Bahan

Seluruh **9/9 temuan Mayor** dari `REV22` sudah **`TERTUTUP`**. Kedua penolakan penulis (`B1-m3`/`P2-m3` dan path lokal repositori pada footer) dinilai **dapat diterima** (rincian di §2). Audit regresi penuh (konten, larangan kata/metadata termasuk `.xlsx` tertanam, keselarasan slide–catatan, dan render visual ulang via `soffice` di luar repo untuk 73 slide + 2 gambar) tidak menemukan regresi kritis maupun mayor; hanya ditemukan **2 observasi kosmetik minor** (`R22b-o1`, `R22b-o2`) yang tidak menghambat penerimaan.

| Bahan | Berkas Versi Baru | Status Temuan REV22 | Temuan Baru (`REV22b`) | Putusan |
|---|---|---|---|---|
| **Bahan 1 — Gambar v2 (`FIG1`)** | `PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.{png,svg}` & `Two_Layer_Security_Architecture_v2_2026-12-04.{png,svg}` | **5 `TERTUTUP`**, 0 `SEBAGIAN`, 0 `TERBUKA` | 0 Kritis, 0 Mayor, 0 Minor | **`TERIMA`** |
| **Bahan 2 — Bahasa Bayi v2 + Penjelasan v2** | `Paper_Review_Shimizu_PRISM_Bahasa_Bayi_v2_2026-12-04.pptx` (31 slide) & `Penjelasan_..._v2_2026-12-04.md` | **7 `TERTUTUP`** (4/4 Mayor), **1 `SEBAGIAN`** (`B1-m4`*), **1 `TERBUKA`** (`B1-m3`*) | 0 Kritis, 0 Mayor, 1 Minor kosmetik (`R22b-o2`) | **`TERIMA`** |
| **Bahan 3 — PRISM v3** | `Paper_Review_PRISM_v3_2026-12-04.pptx` (20 slide) | **7 `TERTUTUP`** (4/4 Mayor), **1 `SEBAGIAN`** (`P2-m4`*), **1 `TERBUKA`** (`P2-m3`*) | 0 Kritis, 0 Mayor, 1 Minor kosmetik (`R22b-o1`) | **`TERIMA`** |
| **Bahan 4 — Formal v2 + Naskah v2** | `Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx` (22 slide) & `Naskah_..._v2_2026-12-04.md` | **2 `TERTUTUP`**, **1 `SEBAGIAN`** (`R21-n3`*), 0 `TERBUKA` | 0 Kritis, 0 Mayor, 0 Minor | **`TERIMA`** |

*Rekap 26 temuan REV22:* **21 `TERTUTUP`**, **3 `SEBAGIAN`** (`B1-m4`, `P2-m4`, `R21-n3` — komponen `.xlsx` sudah `TERTUTUP`, path lokal footer disetujui tetap dipertahankan), **2 `TERBUKA`** (`B1-m3`, `P2-m3` — penolakan penulis disetujui).

---

## 2. Evaluasi Dua Penolakan Penulis

### 2.1 Penolakan `B1-m3` & `P2-m3` (Ukuran gambar tertanam; alasan penulis: tidak ada ruang)
- **Putusan atas penolakan:** **`DITERIMA`**.
- **Verifikasi geometris:** Pada `build_paper_review_shimizu_prism_bahasa_bayi.js:132–136` dan `build_paper_review_prism_v2.js:134–138`, kanvas slide berukuran `13,333 × 7,5 in`, judul berakhir sekitar `y = 1,05 in`, bingkai gambar berada di `y = 1,17..6,95 in` (`h = 5,72 in`, `w = 10,17 in`), dan garis pemisah footer di `y = 7,00 in`. Dengan rasio aspek gambar tetap `16:9` (`4000 × 2250 px`), penempatan gambar bersifat *height-constrained* dan sudah mengisi **98,6% tinggi area konten** di antara judul dan footer (sisa celah `0,05 in` ke garis footer). Memperbesar tinggi gambar ke `6,15–6,25 in` memang akan menabrak judul atau memaksa penghapusan footer khusus pada dua slide tersebut.
- **Verifikasi visual & mitigasi operasional:** Pada render `soffice` 150 DPI (`bayi_v2/slide-26.png`, `slide-27.png`; `prism_v3/slide-15.png`, `slide-16.png`), seluruh teks gambar v2 tajam dan bersih tanpa tumpang tindih. Untuk presentasi di ruang besar/proyektor jarak jauh, mitigasi operasional yang sudah disarankan di `REV22` tetap berlaku: buka berkas PNG 300 DPI mandiri layar penuh. Status pada tabel tetap ditulis **`TERBUKA` *(penolakan diterima)*** agar jejak review akurat.

### 2.2 Penolakan penghapusan path lokal repositori di footer `Sumber:`/`Source:` (bagian dari `B1-m4`, `P2-m4`, `R21-n3`; alasan penulis: opsional, jejak sumber)
- **Putusan atas penolakan:** **`DITERIMA`** (untuk konteks deck bimbingan internal).
- **Verifikasi teknis:**
  1. Separuh utama temuan — metadata `<dc:creator>PptxGenJS</dc:creator>` pada seluruh workbook `.xlsx` chart tertanam — **sudah ditutup 100%** oleh skrip baru `presentations/generators/scrub_embedded_metadata.js` (terverifikasi pada 7/7 workbook tertanam di 3 deck: `dc:creator = avip`, `cp:lastModifiedBy = avip`, 0 kemunculan `PptxGenJS`).
  2. Path yang dipertahankan adalah path **relatif repositori** (`literature/notes/...`, `presentations/notes/...`), bukan path absolut mesin (`C:\...` atau `/home/...`), dan tidak mengandung satu pun kata terlarang (pada `PRISM v3`, path sudah bebas kata `"Bayi"`/`"sederhana"` menjadi `catatan penjelasan v2 (presentations/notes, 2026-12-04)`).
  3. Secara visual pada render `soffice`, meskipun footer `Bahasa Bayi v2` terlipat ke 2 baris, celah antara kartu konten dan garis footer tetap bersih tanpa tabrakan pada seluruh 31 slide.
  4. Untuk rapat bimbingan dengan Sensei, jejak berkas sumber justru berguna saat pelacakan angka. (Bila deck suatu saat dipakai pada forum eksternal, path repositori cukup diringkas ke sitasi paper.)

---

## 3. Status Lengkap Seluruh 26 Temuan `REV22`

### 3.1 Bahan 1 — Gambar v2 (`FIG1`)

| ID REV22 | Tingkat | Ringkasan Temuan | Status | Bukti Verifikasi (2026-12-04) |
|---|---|---|---|---|
| **F1-M1** | Mayor | Overstatement keluaran Shimizu 2015 (`"only the sign is released"`) di Gambar 1 Tier 1 | **`TERTUTUP`** | `generate_positioning_architecture_v2.py:331`: diubah menjadi `"Server recomputes |q|; match count via heuristic dummies (the user still decrypts real TĪ values)"`. Terkonfirmasi visual pada `PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.png` (rapi, 0 overflow). |
| **F1-m1** | Minor | Ketegangan internal model lawan klinisi di Gambar 2 | **`TERTUTUP`** | `generate_positioning_architecture_v2.py:523–526`: baris bawah kini berbunyi `"Adversaries (semi-honest in running the protocol; the clinician may still choose adversarial q values, which the query policy filters): ..."`, selaras penuh dengan kotak `Querying clinician`. |
| **F1-m2** | Minor | Pengelompokan `"BFV depth-1 circuit per record:"` & kualifikasi depth Stage 2 di Gambar 2 | **`TERTUTUP`** | `generate_positioning_architecture_v2.py:432–440, 459`: kotak `Untrusted cloud` memisahkan `"Per record (BFV, depth 1): ⟦Z_i⟧..."` dari `"Once per query: ⟦|q|⟧..."` dan `"Once per query: ⟦γ⟧..."`; Step ② menambah `"(full depth and n not yet verified)"`. |
| **F1-m3** | Minor | Simbol `v` tak terdefinisi di Gambar 2, batas peran kotak Layer 2, dan subjudul Gambar 1 | **`TERTUTUP`** | `generate_positioning_architecture_v2.py:322, 468, 480`: kotak `Repeated-query audit` menulis `"(v < τ·w_{min}, v = |x_{i}|)"`; di bawah `LAYER 2` ditambahkan sublabel tipis `"MPC output gate + offline audit"`; subjudul Gambar 1 menjadi `"Encrypted search for genetically similar rare-disease patients (shared rare variants) across hospitals"`. |
| **F1-m4** | Minor | Ketaksamaan ketat `τ_min` & sinkronisasi catatan kaki Gambar 1 pasca-LIT3 | **`TERTUTUP`** | `generate_positioning_architecture_v2.py:372, 405–406`: Tier 2 menulis `τ_{min} (> 1/w_{min})`; catatan kaki mencantumkan `"closest same-case work, PatDiscover 2025 and Jagadeesh et al. 2019, matches clinical attributes or phenotypes"` (akurat terhadap `review_LIT3_same_case_v1_2026-12-04.md` karena Skenario 1 Jagadeesh 2019 mencocokkan fenotipe HPO). |

### 3.2 Bahan 2 — Deck Bahasa Bayi v2 (31 Slide) + Penjelasan v2

| ID REV22 | Tingkat | Ringkasan Temuan | Status | Bukti Verifikasi (2026-12-04) |
|---|---|---|---|---|
| **B1-M1** | Mayor | Syarat *noise flooding* usang `σ_flood ≥ 2⁴⁰·σ` (Slide 18 notes & `Penjelasan:394`) | **`TERTUTUP`** | `build_paper_review_shimizu_prism_bahasa_bayi.js:665` (`notesSlide18.xml`) & `Penjelasan v2:396`: diubah ke penurunan untuk `Q = B(N+1+k)` pemanggilan Enc2Share per klinisi dan secara eksplisit menolak penyalinan satu angka tetap `2⁴⁰·σ`. |
| **B1-M2** | Mayor | Salah terjemah `"download time"` → `"unggahan lama"` (Slide 21 & `Penjelasan:446`) | **`TERTUTUP`** | `build_paper_review_shimizu_prism_bahasa_bayi.js:759, 773` (`slide21.xml`, `notesSlide21.xml`) & `Penjelasan v2:448`: seluruhnya diubah menjadi `"waktu unduh makin lama"`. Kata `"unggah"` hanya tersisa pada konteks unggahan 1× RS (Slide 17, 19 notes). |
| **B1-M3** | Mayor | `De novo` tanpa ukuran data (Slide 19 & `Penjelasan`) + `≈` pada angka eksak (Slide 15, 19) | **`TERTUTUP`** | `build_paper_review_shimizu_prism_bahasa_bayi.js:581, 695, 697, 705, 708` & `Penjelasan v2:299, 367, 411, 772`: baris `De novo` kini mencantumkan `6,4 juta varian, 16 sampel`; `≈` dihapus dari `214–224 ms (hampir tetap)` dan `di kode PRISM: 25.000 varian per kotak` (`Penjelasan v2:299` menyebut `commit f67470a`). *(Lihat observasi kosmetik `R22b-o2` untuk `Penjelasan v2:774`.)* |
| **B1-M4** | Mayor | Propagasi `"hanya tanda yang dirilis"` Shimizu 2015 di Slide 26 (gambar + notes) | **`TERTUTUP`** | SHA-256 `ppt/media/image-26-1.png` (`3b11f53cf5caae7b`) identik byte-per-byte dengan Gambar 1 v2 (`F1-M1` tertutup); `build_paper_review_shimizu_prism_bahasa_bayi.js:912` (`notesSlide26.xml`) diperbarui menjadi `"keluaran berupa jumlah yang disamarkan dummy heuristik (user tetap membuka nilai TĪ asli)"`. |
| **B1-m1** | Minor | Salah nomor bagian `review PRISM v2` di footer Slide 16–19 & tahun Akgün dkk. di Slide 31 | **`TERTUTUP`** | Footer Slide 16 (`§5 (Table 5)`), Slide 17 (`§3.3 (paper §4, §5.2, Fig. 2)`), Slide 18 (`§2.2–§2.3, §4`), Slide 19 (`§5 (Tables 2, 5, 7)`) seluruhnya tepat; Slide 31 (`:1058`) menambah `daring 2020, cetak 2021` pada Akgün dkk. |
| **B1-m2** | Minor | Lima detail ketepatan kecil (Slide 5, 23, 25, 28, `Penjelasan:670, 673`) | **`TERTUTUP`** | (1) Slide 5 menambah `gcd(a, b) = 1`; (2) Slide 23 & `Penjelasan v2:518` menambah *mask* seragam atas seluruh $R_t$ dalam Enc2Share; (3) Slide 25 menambah `(Stage 1)` & `RENCANA:`; (4) Slide 28 menambah `dari PRISM dan Shimizu` & `sebagai pengukuran`; (5) `Penjelasan v2:672, 675` memperbaiki ke `langkah ke-3 (pesan ke-1)` dan `langkah ke-7 (pesan ke-2)`. |
| **B1-m3** | Minor | Ukuran efektif teks gambar tertanam (Slide 26–27) pada proyektor ruang besar | **`TERBUKA`** *(penolakan diterima)* | Tinggi gambar tetap `h = 5,72 in` (`w = 10,17 in`). Penolakan penulis diterima secara teknis (§2.1); mitigasi: tampilkan PNG 300 DPI layar penuh bila diperlukan. |
| **B1-m4** | Minor | Metadata `.xlsx` tertanam (`PptxGenJS`) & path lokal repositori di footer | **`SEBAGIAN`** *(sisa opsional diterima)* | Kedua workbook `Microsoft_Excel_Worksheet{1,2}.xlsx!docProps/core.xml` kini **`TERTUTUP`** (`dc:creator = avip`, `cp:lastModifiedBy = avip`, 0 hit `PptxGenJS`). Path lokal repositori di footer dipertahankan — penolakan diterima (§2.2). |
| **B1-m5** | Minor | Pemutakhiran catatan `"pencarian terarah belum selesai"` pasca-LIT3 | **`TERTUTUP`** | `build_paper_review_shimizu_prism_bahasa_bayi.js:173, 924` (`notesSlide2.xml`, `notesSlide26.xml`): diperbarui dengan temuan `PatDiscover 2025` dan `Jagadeesh dkk. 2019` (atribut klinis/fenotipe, bukan varian langka). |

### 3.3 Bahan 3 — Deck PRISM v3 (20 Slide)

| ID REV22 | Tingkat | Ringkasan Temuan | Status | Bukti Verifikasi (2026-12-04) |
|---|---|---|---|---|
| **P2-M1** | Mayor | Syarat *noise flooding* usang `σ_flood ≥ 2⁴⁰·σ` pada catatan Slide 8 | **`TERTUTUP`** | `build_paper_review_prism_v2.js:358` (`notesSlide8.xml`): diubah ke penurunan untuk `Q = B(N+1+k)` pemanggilan Enc2Share per klinisi, secara eksplisit menolak satu angka tetap `2⁴⁰·σ`. |
| **P2-M2** | Mayor | Salah terjemah `"download time"` → `"unggahan lama"` pada Slide 11 | **`TERTUTUP`** | `build_paper_review_prism_v2.js:451, 465` (`slide11.xml`, `notesSlide11.xml`): diubah menjadi `"waktu unduh makin lama"`. |
| **P2-M3** | Mayor | `De novo` tanpa ukuran data (Slide 9) + `≈` pada angka eksak (Slide 5, 9) | **`TERTUTUP`** | `build_paper_review_prism_v2.js:274, 388, 390, 398, 401`: baris `De novo` memuat `6,4 juta varian, 16 sampel`; `≈` dihapus dari `214–224 ms (hampir tetap)` (Slide 9) dan `di kode PRISM: 25.000 varian per kotak` (Slide 5). |
| **P2-M4** | Mayor | Propagasi `"hanya tanda yang dirilis"` Shimizu 2015 di Slide 15 (gambar + notes) | **`TERTUTUP`** | SHA-256 `ppt/media/image-15-1.png` (`3b11f53cf5caae7b`) identik dengan Gambar 1 v2 (dan `image-16-1.png` `60afb84acf43fb87` identik dengan Gambar 2 v2); `build_paper_review_prism_v2.js:580` (`notesSlide15.xml`) diperbarui ke `"keluaran berupa jumlah yang disamarkan dummy heuristik (user tetap membuka nilai TĪ asli)"`. |
| **P2-m1** | Minor | Salah nomor bagian `review PRISM v2` di footer Slide 6–9 & tahun Akgün dkk. di Slide 20 | **`TERTUTUP`** | Footer Slide 6 (`§5 (Table 5)`), Slide 7 (`§3.3 (paper §4, §5.2, Fig. 2)`), Slide 8 (`§2.2–§2.3, §4`), Slide 9 (`§5 (Tables 2, 5, 7)`) seluruhnya tepat; Slide 20 (`:727`) menambah `daring 2020, cetak 2021` pada Akgün dkk. |
| **P2-m2** | Minor | Rumus eksplisit $Z_i$ belum tampil sebelum Slide 13–14, plus label kecil Slide 13–14 | **`TERTUTUP`** | Slide 13 (`:524, 531`) kini memuat rumus eksplisit `Z_i = (a+b)·⟨q, x_i⟩ − a·(|q| + |x_i|)` pada kartu kiri dan *mask* seragam seluruh $R_t$ pada kartu kanan; Slide 14 (`:564–565`) menambahkan `(Stage 1)` dan `RENCANA:`; Slide 17 menambah `sebagai pengukuran`. Seluruh kartu dan tabel bersih pada render `prism_v3/slide-13.png`, `slide-14.png`, `slide-17.png`. |
| **P2-m3** | Minor | Ukuran efektif teks gambar tertanam (Slide 15–16) pada proyektor jarak jauh | **`TERBUKA`** *(penolakan diterima)* | Sama dengan `B1-m3` (`h = 5,72 in`; penolakan penulis diterima secara teknis, §2.1). |
| **P2-m4** | Minor | Metadata `.xlsx` tertanam (`PptxGenJS`) & path lokal di footer | **`SEBAGIAN`** *(sisa opsional diterima)* | `Microsoft_Excel_Worksheet1.xlsx!docProps/core.xml` kini **`TERTUTUP`** (`avip`, 0 hit `PptxGenJS`). Path lokal footer dipertahankan — penolakan diterima (§2.2). |
| **P2-m5** | Minor | Pemutakhiran catatan `"pencarian terarah belum selesai"` pasca-LIT3 | **`TERTUTUP`** | `build_paper_review_prism_v2.js:173, 592` (`notesSlide2.xml`, `notesSlide15.xml`): diperbarui dengan `PatDiscover 2025` dan `Jagadeesh dkk. 2019`. |

### 3.4 Bahan 4 — Deck Formal v2 (22 Slide) + Naskah v2

| ID REV22 | Tingkat | Ringkasan Temuan | Status | Bukti Verifikasi (2026-12-04) |
|---|---|---|---|---|
| **R21-n1** | Minor | Label `(Stage 1)` & `Planned:` pada Slide 19, dan redaksi nomor langkah/pesan `Naskah:33` | **`TERTUTUP`** | `build_paper_review_shimizu_prism.js:600–603` (Slide 19): menambah `(Stage 1)` pada `Attacker on the output` dan `Planned:` pada `Defence`, serta menyesuaikan `colW` (diverifikasi bersih di §4.2). `Naskah v2:35` diperbarui ke `"Langkah ke-3 (pesan 1) ... langkah ke-7 (pesan 2)"`, `Naskah v2:123` menambah `(Stage 1)`, dan bonus `Naskah v2:89–90` menambahkan `(6,4 juta varian, 16 sampel)` dan `214–224 ms`. |
| **R21-n2** | Minor | Kualifikasi ringkas klausa Shimizu pada Slide 2 (`"Releases only the threshold outcome"`) | **`TERTUTUP`** | `build_paper_review_shimizu_prism.js:161` (Slide 2): diubah menjadi `"Targets threshold-only release (via heuristic dummies)"`; `Naskah v2:22` selaras (`"menargetkan rilis hasil ambang saja (lewat dummy heuristik; user tetap melihat nilai TĪ asli)"`). |
| **R21-n3** | Minor | Sisa opsional REV21 `m4` (`.xlsx` & path footer) + sinkronisasi LIT3 untuk revisi mendatang | **`SEBAGIAN`** *(sisa opsional/tangguhan diterima)* | Seluruh 4 workbook `Microsoft_Excel_Worksheet{1..4}.xlsx!docProps/core.xml` kini **`TERTUTUP`** (`avip`, 0 hit `PptxGenJS`). Path lokal footer dipertahankan (penolakan diterima, §2.2); sinkronisasi LIT3 pada deck formal memang sudah ditangguhkan REV22 untuk naskah/revisi mendatang (`"Tidak perlu mengubah deck formal sekarang"`). |

---

## 4. Audit Regresi & Temuan Baru (`REV22b`)

### 4.1 Audit Kata Terlarang, Metadata, & Integritas Berkas
- **Larangan kata di seluruh 3 deck (73 slide XML + 73 notes XML + master/layout + `docProps`), 2 SVG, `Penjelasan v2`, `Naskah v2`:** **0 kemunculan** `Claude`, `AI`, `agen`/`agent`, `thread`, `REV*`, `C1`/`J1`, nama venue target, maupun `PptxGenJS`.
- **Larangan khusus `PRISM v3`:** **0 kemunculan** kata `"bayi"`, `"bahasa sederhana"`, dan `"sederhana"` di seluruh 20 slide, 20 notes, `docProps/core.xml` (`Paper review PRISM 2025`), `docProps/app.xml`, master, dan XML mentah. Selain itu, angka `(v2)` di judul dan footer `PRISM v2` lama sudah dibersihkan menjadi `Paper review PRISM 2025`.
- **Metadata `author = avip`:**
  - Kedua PNG v2: `4000×2250 px`, `300,0×300,0 DPI`, `Author = avip`.
  - Ketiga `.pptx`: `docProps/core.xml` (`dc:creator = avip`, `cp:lastModifiedBy = avip`) **dan** seluruh 7 workbook `.xlsx` tertanam (`dc:creator = avip`, `cp:lastModifiedBy = avip`) telah dibersihkan oleh `scrub_embedded_metadata.js`.
- **Kesesuaian PNG tertanam:** Kedua deck (`Bahasa Bayi v2` Slide 26–27 dan `PRISM v3` Slide 15–16) menanamkan PNG v2 yang identik byte-per-byte (`3b11f53cf5caae7b` dan `60afb84acf43fb87`).
- **Keselarasan slide–catatan & 13 DOI:** Seluruh 22/22 slide `Formal v2` (termasuk parser `Naskah v2` pasca-penambahan blok header `> Perubahan dari v1...`), 31/31 slide `Bahasa Bayi v2`, dan 20/20 slide `PRISM v3` terpasang 1-ke-1 dengan catatan pembicaranya. Seluruh 13 DOI identik dengan daftar 13 DOI terverifikasi Crossref pada `REV22`.

### 4.2 Pemeriksaan Khusus Tabel Slide 19 Deck Formal v2 (`colW` Diubah)
- **Perubahan kode (`build_paper_review_shimizu_prism.js:603`):** `colW: [2.2, 4.6, 5.33]` → `[2.2, 4.45, 5.48]` (lebar total tetap `12,13 in`; kolom kanan `My research` dilebarkan `+0,15 in`).
- **Hasil verifikasi visual (`soffice` render `formal_v2/slide-19.png`):** **0 regresi; tata letak justru lebih rapi daripada v1.**
  - Baris 1 `Function` kolom kanan menyusut rapi dari 3 baris (di v1) menjadi **2 baris**;
  - Baris 4 `Attacker on the output` dengan tambahan `(Stage 1)` dan baris 5 `Defence` dengan tambahan `Planned:` keduanya muat bersih dalam **2 baris**;
  - Kolom tengah `PRISM 2025` tidak mengalami terpotong/overflow akibat pengurangan `0,15 in`;
  - Ruang putih antara baris terakhir tabel (`Proof`) dan dua kartu bawah (`Key sentence`, `Honest notes`) bersih dan lega, tanpa tumpang tindih.

### 4.3 Audit Visual Render Ulang (`soffice` di folder sementara luar repo)
Seluruh 3 deck dirender ulang ke PDF lalu PNG 150 DPI di luar repo (22 + 31 + 20 = 73 PNG), dan seluruh slide yang diubah plus slide sampel kunci serta kedua PNG v2 diperiksa langsung secara visual:
- **FIG1 v2 (2/2):** Bersih, seimbang, 0 tumpang tindih, ukuran font SVG konsisten (`7,50–19,00 pt` dengan teks badan `≥ 10 pt`).
- **Formal v2:** Slide `1, 2, 18, 19, 20, 22` — seluruhnya bersih, 0 clipping/overlap.
- **PRISM v3:** Slide `1, 2, 5, 6, 7, 8, 9, 11, 13, 14, 15, 16, 17, 18, 19, 20` — seluruhnya bersih; tambahan rumus $Z_i$ dan *mask* $R_t$ pada Slide 13 muat nyaman dengan margin bawah longgar.
- **Bahasa Bayi v2:** Slide `1, 2, 5, 15, 16, 17, 18, 19, 21, 23, 24, 25, 26, 27, 28, 31` — seluruhnya bersih, 0 clipping/overlap.

### 4.4 Temuan Baru / Observasi Kosmetik (0 Kritis, 0 Mayor, 2 Minor Kosmetik)

Tidak ada temuan yang menghambat `TERIMA`. Dua inkonsistensi kosmetik kecil dicatat untuk kerapian bila ada revisi mendatang:

#### R22b-o1 — `[MINOR / KOSMETIK]` Tanggal lama `2026-12-02` tersisa di catatan pembicara Slide 19 `PRISM v3`
- **Lokasi:** `presentations/generators/build_paper_review_prism_v2.js:685` → `Paper_Review_PRISM_v3_2026-12-04.pptx` (`notesSlide19.xml`).
- **Bukti:** Footer seluruh slide `PRISM v3` sudah dimutakhirkan ke `catatan penjelasan v2 (presentations/notes, 2026-12-04)`, tetapi catatan pembicara Slide 19 (`Kamus kecil`) masih menulis `"kamus yang lebih lengkap ada di catatan penjelasan (presentations/notes, 2026-12-02)."`. Tidak tampil di slide dan tidak memengaruhi isi teknis.

#### R22b-o2 — `[MINOR / KOSMETIK]` Pembulatan lisan `"sekitar 220 milidetik"` tersisa di lembar ringkas `Penjelasan v2`
- **Lokasi:** `presentations/notes/Penjelasan_Bahasa_Bayi_Paper_Review_Shimizu_PRISM_v2_2026-12-04.md:774`.
- **Bukti:** Slide 19 deck (`214–224 ms (hampir tetap)`), catatan Slide 19 (`214 sampai 224 milidetik`), `Penjelasan v2:411` (`214–224 ms (Tabel 7)`), dan `Naskah v2:90` (`214–224 ms`) seluruhnya sudah seragam, tetapi satu butir pada ringkasan 1 halaman di akhir `Penjelasan v2` (baris `774`) masih berbunyi `"- MUL-IN tetap sekitar 220 milidetik."`. Karena tidak memakai tanda `≈` dan merupakan catatan lisan pribadi, tidak salah secara fakta dan tidak menghambat `TERIMA`.

*(Catatan informasional non-output: skrip generator `PRISM v3` masih bernama `presentations/generators/build_paper_review_prism_v2.js` dengan komentar header baris `5` menyebut `version 2` dan baris `10` menyebut `2026-12-02`; keluaran `.pptx` dan seluruh XML/footer sudah bersih dan akurat.)*
