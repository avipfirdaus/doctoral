# Review WP6c — Review ulang independen naskah induk C1 v3 (2026-12-07)

**Reviewer:** thread Claude Opus baru (bukan penulis naskah v3, yaitu thread Antigravity WP6b; bukan penulis generator v4, yaitu thread Claude WP6a; bukan reviewer WP6).
**Yang direview:** `papers/C1_master_2027/C1_master_v3_2026-12-07.tex` (171 baris), `references_v2_2026-12-07.bib` (19 entri), `README.md`; berkas yang di-`\input`/`\includegraphics`: `experiments/results/c1_tables_v4_2026-12-07/{T1..T4.tex, C1_figure_captions.tex}`, `figures/C1_*_v4_2026-12-07.{pdf,svg}`.
**Acuan:** WP6 (`review_WP6_C1_mock_review_v1_2026-12-07.md`, M1–M8, m1–m18), REV31 (`review_WP6a_baseline_generators_v4_v1_2026-12-07.md`, m1–m5), brief WP6b.
**Sumber angka:** `c1_tables_numbers.json` (kunci `T1`…`T4C`, `T2-baseline`, `BFV-headroom`), `c1_figures_numbers.json` (F1–F4), laporan baseline WP6a (`.md`/`.json`), serta laporan sumber yang tercantum di `provenance.inputs` bila angka tidak ada di JSON.
**Metode:** naskah dibaca penuh; setiap angka di teks ditelusuri ke sumber; `.bib` v2 di-diff terhadap v1 (yang sudah dicek Crossref di WP6), dan 19 kunci `\cite` dicocokkan dengan `.bib` dan `CLAUDE.md` §4; teks naskah, tabel, dan teks SVG F1 di-grep untuk kode internal dan kata terlarang. TeX tidak terpasang, jadi naskah tidak dikompilasi; panjang halaman hanya diperkirakan. Tidak ada berkas lain yang diubah.

---

## Putusan: **TERIMA DENGAN REVISI** (2 Mayor, 12 Minor; semua perbaikan berupa suntingan teks, ditambah 1 perbaikan generator F1)

- **Tanggapan atas review sebelumnya:**
  - Dari 8 Mayor WP6: 6 TUNTAS. M1 dan M7 SEBAGIAN; sisanya kotak Cloud di F1 dan kepadatan abstrak.
  - Dari 18 Minor WP6: 18 TUNTAS atau tidak perlu tindakan.
  - Dari 5 Minor REV31: 1 TUNTAS, 1 hanya bisa dicek saat kompilasi, 3 BELUM (F1, higiene JSON, gaya catatan tabel).
- **Angka:**
  - 57 butir angka di teks dicek. Semuanya ditemukan di sumber dan nilainya cocok.
  - Tidak ada angka karangan atau angka usang.
  - Ada 2 masalah konteks: satu rentang dikaitkan ke subset yang salah (m2), dan satu label "hospital share" kurang tepat (m10).
- **Aturan naskah lolos:**
  - Double-blind terjaga.
  - Tidak ada kode internal di teks tercetak.
  - Tidak ada klaim "first/novel"; semua primitif dikutip ke prior art.
  - Tidak ada frasa "threshold agreed by hospitals".
  - Label REAL/SYNTHETIC benar.
  - 19/19 sitasi ada di `.bib` dan di `CLAUDE.md` §4.
- **Dua Mayor baru:**
  - (A) Pembingkaian Jaccard terhadap aturan hitungan varian bersama yang dikalibrasi.
  - (B) Kebocoran ke KH tentang rekam rumah sakit lain disebut "unquantified", padahal secara analitis hampir pasti membuka c_i dan |x_i|.
  - Keduanya cukup diperbaiki dengan satu–dua kalimat, tanpa eksperimen baru.

---

## 1. Status temuan sebelumnya

### 1a. WP6 Mayor (M1–M8)

| # | Status | Baris v3 | Catatan |
|---|---|---|---|
| M1 model sistem / rekam RS lain | **SEBAGIAN** | 91, 158 | (a) Rekam dari M = 3 rumah sakit dienkripsi dengan pk KH, b. 91: ✓. Frasa "for a non-colluding semi-honest cloud (trusted by the other two)" ambigu, karena terbaca seolah cloud dipercaya, bukan bahwa kedua RS lain bergantung pada non-kolusi cloud–KH (m6). (b) Kebocoran (a+b)c_i − a\|x_i\| per rekam per kueri ke KH, b. 91/158: ✓, tetapi "unquantified" meremehkan (Mayor B). (c) Kotak Cloud di F1 masih "uploaded once by the KH" (`figures/C1_Architecture_Threat_Model_v4_2026-12-07.svg`), bertentangan dengan b. 91 (m1 = REV31 m3). |
| M2 "avoiding score exposure" | **TUNTAS** | 163 | "exposure of $Z_i$ to the clinician … BFV instead exposes $Z_i$ to the KH". |
| M3 Shimizu "without binary checks" | **TUNTAS** | 158 | "(unlike the NIZK of \cite{shimizu2015}) or Guard 1 (absent in \cite{shimizu2015})"; `salem2019` dihapus dari kalimat ini. |
| M4 headroom 9–10 bit | **TUNTAS** | 140 | "8–12 bits edge headroom, 13–16 bits spike-in" = `BFV-headroom` (t = 1032193). |
| M5 label "Paillier online" | **TUNTAS** | 55, 144 | "3.91 s online including clinician decryption"; "0.85–18.93 s/query online including decryption (hospital share 0.099–0.679 s …)" (lihat m10 untuk label "hospital share"). |
| M6 rezim c_i ≥ 1–2 + baseline | **TUNTAS** (dengan temuan baru Mayor A) | 140, 158 | Baseline c_i ≥ 1, ketidaksesuaian 0,8–1,9% / 14,5–28,0%, \|ΔAUC\| ≤ 0,010, dan mekanisme mode ketat sudah ditulis. Pembingkaian keunggulan Jaccard di JPT belum jujur terhadap aturan c_i ≥ k* yang dikalibrasi (Mayor A). |
| M7 kepadatan / keterbacaan | **SEBAGIAN** | 55, 66–71, 136–153 | ✓ 3 butir kontribusi; ✓ token kode (`both_rows`, `presolve`) hilang; ✓ kalimat *take-away* di awal tiap subbagian Evaluasi; ✓ keterangan F3 merujuk kondisi mesin di T3. Abstrak masih 132 kata dengan ±10 angka (dulu ±20; target brief ≤ ±5) (m7). |
| M8 "RS" → "KH" | **TUNTAS** | 70, 91, … | 0 kemunculan "RS" di `.tex` naskah, T1–T4, dan keterangan. |

### 1b. WP6 Minor (m1–m18)

| # | Status | Baris v3 |
|---|---|---|
| m1 plafon 5/6 | TUNTAS | 137 ("only 5/6 … in expectation"), 158 ("background overlap lifts TPR above the 5/6 planted expectation") |
| m2 234/234 | TUNTAS | 150 |
| m3 31.110/31.110 konteks | TUNTAS | 153 ("decrypted BFV $Z_i$ equal plaintext on …") |
| m4 "query zeros" | TUNTAS | 153 ("at loci polymorphic in the DB") |
| m5 mode ketat c ≥ 2 | TUNTAS | 118 |
| m6 depth PatDiscover | TUNTAS | 86 ("BFV depth 16–21 or CKKS depth 13–25") |
| m7 label SYNTHETIC | TUNTAS | 118, 121 (perlu kualifikasi tambahan di 121, lihat m3 baru) |
| m8 513,7 vs 257,0 KiB | TUNTAS | 143 |
| m9 label data di kesimpulan | TUNTAS | 163 |
| m10 abstrak "to the clinician", c_i | TUNTAS | 55 |
| m11 setara ±128-bit, sifat pengukuran | TUNTAS | 113, 121, 144, 158 |
| m12 Venkatesaramani | TUNTAS | 158 ("consistent with beacon privacy–utility trade-offs") |
| m13 Guard 2 t = 65537 | TUNTAS (nit sisa: m9 baru) | 110 |
| m14 notasi tebal / SlotSum | TUNTAS | Tabel v4 tebal (REV31); `SlotSum` hanya di pers. (2) |
| m15 "Table 3"/"(T3)" | TUNTAS | Tabel/keterangan v4 memakai `Table~\ref`; cetakan Romawi dicek saat kompilasi |
| m16 `.bib` note / preprint | TUNTAS | `.bib` v2: 5 `note = {[PERLU VERIFIKASI]}` dihapus; `jagadeesh2019` "bioRxiv preprint" + `note = {doi:…}` (cek duplikasi DOI saat kompilasi, m12) |
| m17 README kompilasi | TUNTAS | README "Compilation (Run Inside `papers/C1_master_2027/` Only)" |
| m18 pembulatan | Tidak perlu tindakan | — |

### 1c. REV31 Minor (m1–m5)

| # | Status | Catatan |
|---|---|---|
| m1 laju ketidaksesuaian bersyarat per kelas | TUNTAS | Naskah dan T2 hanya mengutip persen gabungan (0,8–1,9% / 14,5–28,0%), tidak mengutip persen per kelas. |
| m2 lebar T2 508,7 pt | TERBUKA (cek saat kompilasi) | Tidak bisa diverifikasi tanpa TeX. |
| m3 F1 "uploaded once by the KH" | **BELUM** | Teks SVG v4 masih "uploaded once by the KH;". Ini berkas Claude (generator F1 → v5); lihat m1 di bawah. |
| m4 kunci JSON "Paillier RS …", `/tmp/tmp*` | BELUM | Non-naskah; tidak tercetak. |
| m5 skalar *text mode* di catatan tabel, `n_P` 4,61 pt | BELUM | Kosmetik; generator v5 bila sempat. |

---

## 2. Cek angka (teks v3 → sumber)

Singkatan sumber: `T*` = sel di `c1_tables_numbers.json` (tabel / baris / kolom); `BL` = `T2-baseline` di JSON yang sama (dari WP6a); `HR` = `BFV-headroom`; `F4` = `c1_figures_numbers.json`; laporan = berkas sumber.

| # | Baris | Angka di teks | Sumber | Status |
|---|---|---|---|---|
| 1 | 55, 140 | AUC Jaccard 0,675–0,896 | T2 "AUC Jaccard" (JPT L8192 … ALL L4096) | cocok |
| 2 | 55, 140 | AUC Hamming 0,470–0,494 | T2 "AUC Hamming" | cocok |
| 3 | 55, 140, 163 | 0 / 292.440 BFV | T2 baris "All" | cocok |
| 4 | 55, 140, 163 | 0 / 264.880 Paillier | Catatan T2; JSON Paillier idle | cocok |
| 5 | 55 | 504 rekam, 8.192 lokus | T3B EAS L8192 N | cocok |
| 6 | 55 | BFV 12,45 s/kueri | T3B EAS L8192 "BFV + decryption" | cocok |
| 7 | 55 | Paillier 3,91 s termasuk dekripsi klinisi | T3B "Paillier + decryption" | cocok |
| 8 | 55 | 222,8 s prakomputasi | T3B "Paillier r^{n_P} single-use" | cocok |
| 9 | 55, 158 | hingga 76,7% alel kueri | F4 ALL L4096 1RS case 76,69 | cocok |
| 10 | 68, 113 | n = 8192, t = 1.032.193, log2 q = 120, `HEStd_128_classic`, depth 1 | Catatan T3; JSON BFV idle | cocok |
| 11 | 68, 113, 118 | k = 3 | F1 `args.k_checks` | cocok |
| 12 | 69, 121 | Paillier 3072-bit | Catatan T3 | cocok |
| 13 | 69, 137 | MAF < 1% pada EAS_AF/AF | T1 | cocok |
| 14 | 86 | PatDiscover 17 atribut; BFV depth 1 / 16–21; CKKS 13–25 | `literature/notes/same_case_search_v2_2026-12-04.md` b. 59 | cocok (sumber literatur) |
| 15 | 86 | ≤ 256 lokus (Pratapa & Essex) | `CLAUDE.md` §4 #9 | cocok |
| 16 | 91 | M = 3 | LEAK1 v2 b. 35 ("1 RS dari 3") | cocok |
| 17 | 110 | w = 500; t = 65.537 ⟹ τ ≥ 1/66, a ≤ 32; t = 1.032.193 ≡ 1 (mod 16.384) ⟹ τ ≥ 1/1.033, a ≤ 516, b − a ≤ 1.032 | Dihitung ulang: 32.768/1.000 → a ≤ 32; 32.768/500 → b − a ≤ 65; 516.096/1.000 → 516; 516.096/500 → 1.032; 1.032.192 = 63·16.384 | cocok (nit m9) |
| 18 | 113 | 2 × 4.096 slot, 12 rotasi, automorfisme 16.383 | `CLAUDE.md` §3C; OFHE1 v2 | cocok |
| 19 | 118 | 2^−48, 2^−59,9; k = 2: 2^−32, 2^−39,95 | Dihitung: 3·16,0; 3·19,977; 2·16; 2·19,977 | cocok |
| 20 | 118 | 20/20 vs 0–1/20 (SYNTHETIC) | `attack_algebra_check_SYNTHETIC_2026-11-27/…md` §3 (B2 20/20; A 0–1/20 pada t = 1032193, depth 1) | cocok |
| 21 | 118 | 1 ≤ \|q\| ≤ 500; w_min = ⌊b/a⌋ + 1 | Catatan T4 | cocok |
| 22 | 121 | 768 B | T3A "Reply per record" Paillier | cocok (konteks, m4) |
| 23 | 121 | 20/20 supp(x_i) tanpa r_i^{n_P} (SYNTHETIC) | `wp4b_paillier_…_2026-12-06/…_v2_2026-12-06.md` b. 88 (demo r_j = p_j, L = 200) | cocok (kualifikasi hilang, m3) |
| 24 | 137 | median \|x_i\| 6–125 | T1 | cocok |
| 25 | 137 | L ∈ {4.096, 8.192}, R = 64 | T1 | cocok |
| 26 | 137 | m = 2, M = 4, 2 bintang, 10 + 10 kasus, 20 seed, p = 1,0 | Catatan T1 | cocok |
| 27 | 137, 158 | 5/6 | Dihitung: 1 − 1/C(4,2) = 5/6 | cocok |
| 28 | 140 | norma saja 0,550–0,642 | T2 "AUC norm only" | cocok |
| 29 | 140 | TPR 0,69–0,80; FPR 0,03–0,41 | T2 "Test TPR"/"Test FPR" | cocok |
| 30 | 140 | t = 65.537: TPR rata-rata JPT L8192 0,703 → 0,148 | Laporan WP4a v2 `.md` b. 107–108 | cocok |
| 31 | 140 | 0 / 225.456.048 | Laporan WP4a v2 `.md` b. 191 | cocok |
| 32 | 140 | ketidaksesuaian 0,8–1,9% (EAS/ALL) | BL disagreement 0,84 / 1,60 / 1,12 / 1,86 | cocok |
| 33 | 140 | AUC c_i 0,669–0,888 | BL `AUC_c` semua tier | **cocok, konteks keliru (m2):** rentang itu mencakup JPT; EAS/ALL = 0,857–0,888 |
| 34 | 140 | \|ΔAUC\| ≤ 0,010 | Catatan T2; laporan WP6a (median ΔAUC −0,009 … 0,002) | cocok |
| 35 | 140 | 14,5–28,0% (JPT) | BL 14,50 / 28,00 | cocok |
| 36 | 140 | FPR 0,41 vs 0,72 (JPT L8192) | T2 Test FPR 0,41; BL `c_ge1_FPR` 0,718 | cocok |
| 37 | 140 | headroom 8–12 / 13–16 bit | HR t = 1032193 | cocok |
| 38 | 143 | 513,7 KiB; 256,8 KiB; 257,0 KiB | T3A | cocok |
| 39 | 143 | ≈ 1,36 GiB swap menganggur | Catatan T3 | cocok |
| 40 | 143 | enkripsi 4,56–4,58 ms | T3A | cocok |
| 41 | 143 | cek k = 3 77,0–77,2 ms | T3A | cocok |
| 42 | 143 | evaluasi 22,6–24,0 ms/rekam | T3A | cocok |
| 43 | 143 | dekripsi Z_i 0,62 ms; 2,4–2,7% | T3A; keterangan F3 | cocok |
| 44 | 143 | 2,53–61,33 s/kueri | T3B "BFV + decryption" | cocok |
| 45 | 144 | 0,85–18,93 s/kueri | T3B "Paillier + decryption" | cocok |
| 46 | 144 | "hospital share" 0,099–0,679 s | T3B "Paillier online" (termasuk enkripsi kueri online klinisi 2–5 ms) | **cocok, label kurang tepat (m10)** |
| 47 | 144 | dekripsi 7,25–7,31 ms/rekam | T3A | cocok |
| 48 | 144 | r^{n_P} 107,1–272,5 s; total 107,9–291,5 s | T3B | cocok |
| 49 | 150 | 234/234; 36/36; 18/18; 12/12 | T4A (6 × 36 + 18 = 234) | cocok |
| 50 | 150 | 26 dan 7 τ; 11/11; 960/960 | T4B | cocok |
| 51 | 150 | 10/10 di 10 dari 11 baris; 0,42 pada τ = 1/143 | T4C (baris itu: 5/10 ditolak) | cocok (kejelasan, m8) |
| 52 | 153 | 1.500 serangan; 31.110/31.110; 1.500/1.500 | F4; LEAK1 v2 `.md` b. 41 | cocok |
| 53 | 153 | 0% JPT; 0–1,4% EAS; 57,5–76,7% ALL (1 dari 3) | F4 `c_ilp__ones_proven_pct` 1RS | cocok |
| 54 | 153 | DB penuh EAS 1,7–21,7%, ALL 80,2–90,2% | F4 db = full | cocok |
| 55 | 153 | nol kueri 22,9–99,9% | F4 `zeros_poly_proven_pct` 1RS (min 22,86, maks 99,89) | cocok |
| 56 | 163 | 234 kueri tidak sah ditolak | T4A | cocok ("runs", nit m11) |
| 57 | 55–163 | Semua `\lat{}` | T3/F3 v4 (= nilai idle v3; REV31 memastikan 208 sel tidak berubah) | cocok |

**Angka yang tidak ditemukan: 0. Angka yang tidak cocok: 0.** Ada 2 masalah konteks/label (m2, m10).

---

## 3. Aturan naskah

- **Double-blind:**
  - `\author{Anonymous Authors}` dan `\pdfinfo /Author ()`.
  - PDF gambar v4 tanpa `/Author` (REV31).
  - Tidak ada nama venue, institusi, alat/agen AI, atau URL repo di teks tercetak.
  - Komentar sumber `% TODO @avip …` (b. 166) tidak tercetak, tetapi membuka handle bila sumber `.tex` ikut diunggah (m12).
  - **Lolos.**
- **Kode internal:**
  - 0 kemunculan WP/REV/PATCH/LEAK1/C1/J1/Q/RS di teks tercetak, T1–T4, dan keterangan.
  - "c1-" hanya ada di kunci `\label`; `LATENCY-V3` dan `FLOAT-PACKING` hanya di komentar.
  - **Lolos.**
- **Klaim terlarang:**
  - "new" hanya muncul dalam "Proposing no new primitive" (b. 55) dan "claim *no* new primitive" (b. 65).
  - Prior art dikutip untuk: offset (Shimizu, Essex), rilis 1 bit (Salem, Pratapa), hitung ulang |q| (Shimizu, EdalatNejad), cek biner acak (EdalatNejad, ZK Shimizu), serta BFV vs HE aditif (EdalatNejad, b. 86).
  - Tidak ada frasa "threshold agreed by hospitals". τ ditulis sebagai "query parameter" (b. 140).
  - **Lolos.**
- **Label REAL/SYNTHETIC:**
  - Abstrak, kontribusi, §V-1, Diskusi, dan Kesimpulan konsisten ("REAL 1000 Genomes chr22 background + SYNTHETIC ClinVar spike-in" / "controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors").
  - Kedua uji kecil diberi label "SYNTHETIC test".
  - **Lolos.**
- **Sitasi:**
  - 19 kunci `\cite` = 19 entri `.bib`; tidak ada yang hilang atau berlebih.
  - Diff `.bib` v1 → v2 hanya berisi: hapus 5 `note = {[PERLU VERIFIKASI]}`, ubah `jagadeesh2019` (journal "bioRxiv preprint" + `note`), dan komentar header. Metadata lainnya identik dengan v1, yang sudah dicek Crossref/ePrint di WP6.
  - Kelima pustaka dasar kini ada di `CLAUDE.md` §4 #10 ("Pustaka dasar C1"); 14 sisanya di §4 #1, #5, #9, #10.
  - Klaim tentang karya lain sama dengan v2 (sudah dicek WP6). Perubahan v3 (Shimizu NIZK, depth PatDiscover) sesuai catatan literatur.
  - **Lolos.**

---

## 4. Penilaian reviewer konferensi singkat (skala −2..+2)

**Skor v3 saat ini: 0 (borderline). Setelah Mayor A/B + m1 diperbaiki: +1 (weak accept)** untuk venue terapan (simposium security/privacy di konferensi IEEE umum, short paper 6 halaman). Untuk venue security selektif tetap ≤ 0, karena tidak ada definisi/bukti keamanan dan desainnya single-key; itu memang lingkup J1.

- **Kekuatan:**
  - Jujur terhadap prior art.
  - Kebenaran diuji sangat teliti (0 mismatch, uji tepi Guard 2, 234 kueri tidak sah ditolak).
  - Kebocoran ke KH dikuantifikasi dengan ILP eksak, bukan disembunyikan.
  - Baseline c_i ≥ 1 kini ditambahkan, dan mekanisme trade-off mode ketat dijelaskan.
  - Keterbacaan jauh lebih baik: ada daftar kontribusi, kalimat *take-away*, dan tanpa token kode.
- **Kelemahan yang masih akan diangkat reviewer:**
  - (i) Nilai tambah normalisasi Jaccard atas hitungan varian bersama c_i: AUC sama, dan aturan c_i ≥ k* yang dikalibrasi mencapai titik operasi yang sama (Mayor A).
  - (ii) KH melihat Z_i rekam RS lain. Tanpa analisis, reviewer kripto akan menunjukkan bahwa nilai itu membuka c_i dan |x_i| (Mayor B).
  - (iii) Tugas retrieval sintetis (satu gen, m = 2, p = 1,0).
  - (iv) Tidak ada pengukuran jaringan. Balasan BFV 257 KiB/rekam berarti ±628 MiB per kueri pada ALL, dan ini tidak disebut di Diskusi (lihat Saran).
  - (v) Abstrak masih padat.

**Panjang halaman (perkiraan, tanpa kompilasi):**
- **Teks:** badan ±1.070 kata dan abstrak 132 kata. Jumlahnya hampir sama dengan v2 (±1.080 + 132), tetapi kini ada daftar kontribusi `itemize`. Padat matematika, ±1,5 halaman.
- **Float:** delapan `figure*`/`table*` (F1 + T1 ±0,91 textheight, F2 + T2 ±0,7, F3 ±0,45, T3 + F4 ±0,96, T4 ±0,55) = ±3,5 halaman.
- **Lainnya:** referensi 19 entri ±0,45 halaman; blok judul ±0,2 halaman.
- **Kapasitas teks:** menurut susunan float di komentar preamble (hlm. 2: F1 + T1; hlm. 3: F2 + T2; hlm. 4: F3; hlm. 5: T3 + F4; hlm. 6: T4), kapasitas teks ±2,1 halaman, sedangkan kebutuhannya ±1,95 halaman (teks + referensi).
- **Kesimpulan:** **muat ≤ 6 halaman, tetapi sangat ketat (sisa ±0,1–0,2 halaman)**. Kalau satu float tergeser, naskah tumpah ke halaman 7. Ini wajib dicek saat kompilasi.

---

## 5. Temuan baru

### Mayor

**A — Pembingkaian Jaccard vs aturan hitungan varian bersama yang dikalibrasi (b. 55, 140, 163).**
- **Bukti:**
  - AUC c_i saja = AUC Jaccard ± 0,010 di **semua** tier, termasuk JPT (BL `AUC_c`: JPT 0,749/0,669 vs Jaccard 0,750/0,675).
  - Aturan c_i ≥ k* dengan k* dikalibrasi Youden pada split kalibrasi (BL `c_cal_Youden_*`, sudah ada di JSON) memberi:
    - JPT L8192: TPR 0,711 / FPR 0,429, vs Jaccard 0,69 / 0,41.
    - EAS/ALL: k* = 1 di 20/20 seed.
  - Jadi klaim "while curbing FPR on denser JPT" (b. 140) dan "while curbing JPT false positives" (b. 163) hanya benar terhadap aturan **tetap** c_i ≥ 1, bukan terhadap aturan hitungan yang dikalibrasi.
  - Abstrak hanya membandingkan dengan Hamming, baseline yang terlemah. Reviewer bioinformatika akan menyebut ini pemilihan pembanding.
- **Usulan (teks saja, angka dari BL):**
  - Di §V-2: "Union normalisation adds no ranking power over the shared-variant count $c_i$ on this benchmark ($|\Delta\text{AUC}| \le 0.010$ in every tier), and a count rule $c_i \ge k^*$ calibrated like $\tau$ reaches the same operating points ($k^* = 1$ on EAS/ALL in all seeds; JPT $L = 8{,}192$: TPR/FPR $0.71/0.43$ vs.\ $0.69/0.41$)". Lalu ganti "curbing FPR on denser JPT" menjadi "and, unlike the fixed rule $c_i \ge 1$, curbs FPR on denser JPT".
  - Di Kesimpulan: "nearly matched (and ranked like) the shared-variant count on sparse tiers".
  - Opsional di abstrak: "… vs.\ $0.470$–$0.494$ for Hamming (and on par with counting shared variants)".
  - Nilai Jaccard di C1 = satu parameter ambang yang ternormalisasi ukuran, bukan ranking yang lebih baik. Jaccard tingkat gen (J1) tetap menjadi argumen masa depan.

**B — Kebocoran Z_i rekam rumah sakit lain ke KH ditulis "unquantified", padahal secara analitis hampir membuka (c_i, |x_i|) (b. 91, 158). [ANALISIS, belum diuji]**
- **Bukti:**
  - KH mengetahui a, b, |q| (didekripsi pada langkah kebijakan), dan Z_i semua N rekam. Jadi KH mengetahui V_i = Z_i + a|q| = (a+b)c_i − a|x_i|.
  - Semua τ Youden di T4C berbentuk a = 1, τ = 1/b. Kandidat (c_i, |x_i|) yang konsisten dengan V_i berjarak (1, b + 1). Akibatnya |x_i| unik di jendela [1, b + 1).
  - Di **10 dari 11 baris T4C**, b + 1 melebihi \|x_i\| maksimum tier di T1: JPT L4096 125/126 > 93; JPT L8192 220 > 168; EAS 46/48 > 36 dan 86/88 > 73; ALL 34/33 > 32 dan 60 > 53. Satu-satunya pengecualian adalah JPT L8192 τ = 1/143 (144 < 168).
  - Dengan prior dari rekamnya sendiri (KH memegang sepertiga sampel tier yang sama), KH praktis memperoleh c_i **dan** |x_i| setiap pasien rumah sakit lain dalam satu kueri.
  - Dua kueri dengan q sama tetapi τ berbeda menentukan keduanya secara eksak, tanpa prior. Kueri dengan τ berbeda dihitung Query Budget per τ, tetapi itu kebijakan eksternal (b. 91).
  - Ini tidak mengubah angka F4 (yang mengukur kebocoran q). Yang berubah adalah makna kalimat "unquantified": kebocoran tentang **pasien basis data** RS lain (beban varian langka |x_i| dan irisan dengan kueri) jauh lebih jelas dari yang tersirat.
- **Usulan:** ganti "(unquantified here; …)" (b. 91) dan "unquantified $(a+b)c_i - a|\mathbf{x}_i|$" (b. 158) dengan:
  > "…which, since $a + b$ exceeds every $|\mathbf{x}_i|$ at 10 of the 11 calibrated $\tau$ (Tables I, IV), essentially reveals $c_i$ and $|\mathbf{x}_i|$ of the other hospitals' patients (analysis; not measured here)".

  Bila ingin angka terukur: hitung ulang dari matriks WP4/LEAK1 yang sudah ada (plaintext, ringan). Itu butuh "mulai" dari @avip. Jangan dikerjakan tanpa izin.

### Minor

- **m1 — F1 kotak Cloud "uploaded once by the KH"** (= REV31 m3, WP6 M1c). Teks b. 91 menyatakan bahwa ketiga rumah sakit mengenkripsi rekam dengan pk KH. Gambar arsitektur utama bertentangan dengan teks ini. Ini berkas Claude: generator F1 v5, "uploaded once by the hospitals (under the KH public key)". **Wajib sebelum submit.**
- **m2 — Rentang AUC c_i salah konteks (b. 140).** "c_i AUC 0.669–0.888" ditulis di dalam kurung "on sparse EAS/ALL", padahal 0,669 adalah JPT L8192. Ganti dengan "0.857–0.888" atau pindahkan ke luar kurung sebagai rentang semua tier.
- **m3 — Uji SYNTHETIC Paillier tanpa kualifikasi (b. 121).** 20/20 berasal dari demo dengan keacakan kueri terstruktur yang dipilih klinisi jahat (r_j = bilangan prima berbeda, L = 200; laporan WP4b v2 b. 88; `CLAUDE.md` §7 2026-12-01 "bila r_j terstruktur"). Usulan: "(SYNTHETIC test with structured clinician randomness $r_j$: omitting … leaked 20/20 …)".
- **m4 — "(768 B)" (b. 121)** terbaca sebagai ukuran total kueri. Tulis "768 B each; 3.0/6.0 MiB per query" (T3A).
- **m5 — "avoids overflow" (b. 118)** → "avoids noise overflow". Urutan harfiah butuh depth 2; laporan `attack_algebra` menunjukkan urutan itu lolos di depth 2 (log2 q = 180).
- **m6 — "for a non-colluding semi-honest cloud (trusted by the other two)" (b. 91)** ambigu. Usulan: "…for a semi-honest cloud; the other two hospitals rely on cloud–KH non-collusion".
- **m7 — Abstrak** masih 132 kata dengan ±10 angka. Usulan: ganti "292,440 BFV and 264,880 Paillier evaluations" dengan "zero mismatches in either scheme", dan "For 504 records (8,192 loci)" dengan "For 504 records". Sisakan 4–5 angka: AUC, 12,45 vs 3,91 + 222,8 s, 76,7%.
- **m8 — Kalimat mode ketat (b. 150):** "(0.42 on JPT L = 8,192, τ = 1/143)" → "(5/10 refused and TPR 0.42 on …)" agar pembaca tidak mengira 10/10 ditolak di baris itu.
- **m9 — Guard 2 t = 65.537 (b. 110):** "τ ≥ 1/66, a ≤ 32" adalah syarat perlu, bukan syarat cukup. Contohnya τ = 3/70 memenuhi keduanya tetapi gagal karena b − a = 67 > 65. Samakan dengan baris t = 1.032.193: "$a \le 32$, $b - a \le 65$".
- **m10 — "hospital share 0.099–0.679 s" (b. 144):** kolom T3B "Paillier online" juga memuat enkripsi kueri online klinisi (±2–5 ms). Tulis "(before decryption $0.099$–$0.679$~s)".
- **m11 — Nit kata:** "refused all 234 invalid queries" (b. 163) → "invalid query runs". "all disagreements have $c_i \ge 1, Z_i < 0$" (b. 140) benar menurut konstruksi (Guard 1); tulis "by Guard 1, every disagreement has …".
- **m12 — Higiene sumber dan daftar pustaka:**
  - `% TODO @avip …` (b. 166) membuka handle penulis bila `.tex` ikut diunggah. Ganti dengan `% TODO: AI-use disclosure`.
  - `jagadeesh2019` berisi `doi` sekaligus `note = {doi:…}`. Bila IEEEtran.bst ternyata mencetak `doi`, DOI tercetak dua kali. Cek saat kompilasi.

---

## 6. Hanya bisa dicek setelah kompilasi (TeX belum terpasang; jangan pasang tanpa izin)

1. Jumlah halaman ≤ 6 dan susunan float sesuai komentar preamble. Tidak boleh ada float yang tertunda ke halaman 7 (sisa ruang ±0,1–0,2 halaman).
2. Overfull hbox T2 (508,7 pt vs 515,52 pt; REV31 m2). Bila ada, tambahkan `@{}` di tepi tabel atau `\tabcolsep 2.5pt` di generator.
3. Cetakan "TABLE I–IV" dan `Fig.~\ref` di keterangan yang di-`\input` di preamble.
4. DOI `jagadeesh2019` tercetak sekali; `@misc` ePrint Fan–Vercauteren tercetak dengan URL.
5. `pdfinfo` PDF akhir: Author kosong, tanpa Creator/Producer yang membuka identitas.

---

## 7. Saran (tidak wajib)

- Satu klausa di Diskusi tentang volume balasan BFV: 257,0 KiB/rekam × N (T3A) ≈ 126 MiB (EAS, N = 504) / ≈ 628 MiB (ALL, N = 2.503) per kueri ke KH, tanpa waktu jaringan. Reviewer sistem akan menghitungnya sendiri. Angka ini turunan T3A × T3B N; label "derived".
- Bila Mayor B ingin diukur, tugasnya berupa analisis plaintext kecil di atas matriks yang sudah ada. Masukkan ke WP baru dan butuh "mulai" dari @avip.
