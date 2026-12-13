# Review WP6g — Review Independen Naskah Induk C1 v5 + Generator Gambar v6 (2026-12-13)

**Reviewer:** Thread review Antigravity independen (bukan penulis naskah v5 maupun penulis generator gambar v6).
**Berkas direview (read-only):**
- `papers/C1_master_2027/C1_master_v5_2026-12-13.tex` (176 baris)
- `papers/C1_master_2027/references_v4_2026-12-13.bib` (213 baris; 19 entri + 1 `@IEEEtranBSTCTL`)
- `papers/C1_master_2027/README.md` (49 baris)
- `scripts/figures/generate_c1_figures_v6.py`
- `figures/C1_{Architecture_Threat_Model,Retrieval_AUC_Youden,Cost_per_Query_vs_N,Keyholder_Leakage}_v6_2026-12-13.{svg,pdf,png}`
- `experiments/results/c1_figures_v6_2026-12-13/{C1_figure_captions.tex,C1_figure_captions.md,c1_figures_numbers.json}`
- Tabel ter-`\input` (tetap v5): `experiments/results/c1_tables_v5_2026-12-07/T1..T4.tex`

**Pembanding & acuan:** `_archive/papers/C1_master_2027/{C1_master_v4_2026-12-13.tex,references_v3_2026-12-13.bib}`, `scripts/figures/generate_c1_figures_v5.py`, `experiments/results/c1_tables_v5_2026-12-07/{C1_figure_captions.tex,c1_figures_numbers.json}`, `internal_review/reviews/review_WP6f_C1_manuscript_v4_v1_2026-12-13.md`, `CLAUDE.md` (§3–§7).
**Batasan dipatuhi:** Hanya berkas laporan ini yang ditulis di dalam repositori; seluruh kompilasi uji dan render inspeksi dilakukan di `/tmp/wp6g_compile/` dan dibersihkan setelah selesai; tidak ada berkas lain diubah dan tidak ada commit.

---

## Vonis: **TERIMA** (0 Mayor, 4 Minor opsional)

Seluruh temuan **WP6f** (M1, M2, dan m1–m7) telah dituntaskan dengan bersih. Naskah v5 + keempat gambar v6 terkompilasi dalam **6 halaman** dengan **0 overfull**, **0 undefined**, `Author` kosong, teks seluruh gambar tercetak pada **8,01 pt** ($\ge 8\text{ pt}$, tanpa subskrip 4 pt), seluruh **321 angka** identik 100% dengan v5 (`experiments/results/`), pernyataan AI anonim tanpa nama alat, dan kepatuhan penuh atas aturan double-blind, anti-klaim kebaruan, dan label REAL/SYNTHETIC.

---

## Ringkasan 6 Butir Pemeriksaan WP6g

| # | Aspek | Hasil | Ringkasan |
|---|---|---|---|
| (1) | Status temuan WP6f (M1, M2, m1–m7) | **TUNTAS** | M1, M2, m1–m6 tuntas seluruhnya; m7 (`Underfull \vbox`) kosmetik bawaan float ketat dengan 0 overfull. |
| (2) | Generator v6: 321 angka, koordinat/label, & keterangan F1/F3/F4 | **LOLOS** | 321/321 entri di `c1_figures_numbers.json` identik elemen-per-elemen vs v5 (0 selisih); inversi koordinat SVG F2/F3/F4 cocok hingga presisi pembulatan 2 desimal; tidak ada pergeseran makna maupun hilangnya label REAL/SYNTHETIC pada keterangan (2 nit minor opsional: m1–m2). |
| (3) | Ukuran teks gambar $\ge 8\text{ pt}$ di PDF | **LOLOS** | Keempat gambar v6 dimuat pada `width=\textwidth` (`1,0009×`): seluruh teks utama (163/50/35/43 run di F1–F4) = **8,01 pt**; subskrip lv-1 (F1/F2/F4) = **5,77 pt**; F3 = 0 subskrip (100% **8,01 pt**); 0 overlap di inspeksi visual 300 DPI. |
| (4) | Pernyataan AI di Acknowledgment tanpa nama alat | **LOLOS** | `\section*{Acknowledgment}` (b. 170–171): *"AI assistants were used for drafting support and code; the authors reviewed and take responsibility for the work."* Netral, anonim, 0 nama alat/vendor. |
| (5) | Aturan double-blind, tanpa klaim novel, tanpa kode internal | **LOLOS** | Double-blind terjaga (`.tex`, `.bib`, 4 PDF gambar, PDF akhir); 0 nama venue/kode internal pada teks tercetak & SVG; 0 klaim `first`/`novel`; 0 `"threshold agreed by hospitals"`; 0 perubahan angka badan teks v4 $\to$ v5; label REAL/SYNTHETIC lengkap termasuk butir kontribusi 2 (b. 69). |
| (6) | Kompilasi 6 halaman, 0 overfull/undefined, Author kosong | **LOLOS** | `TEXINPUTS=.:../../:` `pdflatex` + `bibtex` + 2× `pdflatex` sukses (RC 0); **6 halaman** (`612×792 pt`); `Author:` kosong; **0 Overfull**; **0 Undefined**; **0 BibTeX warning**; ~110 pt kosong di kolom kanan hlm. 6. |

---

## Rincian Verifikasi

### (1) Pelacakan Temuan WP6f (M1, M2, m1–m7)

| ID WP6f | Status | Bukti di C1 v5 / gambar v6 / `.bib` v4 |
|---|---|---|
| **M1** (skala 86%, teks 6,89 pt, `P` 3,97 pt, hlm. 4) | **TUNTAS** | `\figscale` dihapus; F1–F4 v6 dimuat pada `width=\textwidth` (`515,52 pt -> 516 pt`), teks dasar **8,01 pt**, subskrip lv-1 **5,77 pt**, legenda F3 (`factors precomputed`) tanpa subskrip 4 pt; hlm. 4 kini menyisakan 5+5 baris teks (vs 3+2 di v4). |
| **M2** (`albadawi2022openfhe` tercetak `A. A. Badawi`) | **TUNTAS** | `references_v4_2026-12-13.bib` b. 189 memakai `Ahmad {Al Badawi}`; `.bbl` dan PDF hlm. 6 `[10]` mencetak **`A. Al Badawi et al.`** |
| **m1** (`\textbf{$...$}` tidak menebalkan angka) | **TUNTAS** | Seluruh `\textbf{$...$}` pada b. 145 dan b. 158 dihapus; konsisten dengan gaya IEEE. |
| **m2** (label REAL/SYNTHETIC & `:` di butir kontribusi 2) | **TUNTAS** | `C1_master_v5_2026-12-13.tex` b. 69: `\textbf{Retrieval and cost trade-offs:} ... on \emph{REAL-background, SYNTHETIC-spike-in} rare-variant panels ($\text{MAF} < 1\%$);`. |
| **m3** (`url` `fan2012bfv` dihapus diam-diam) | **TUNTAS** | `url = {https://eprint.iacr.org/2012/144}` dipulihkan (`references_v4` b. 180), dicatat di header `.bib` & `README.md`, tercetak rapi pada `[9]` hlm. 6. |
| **m4** (komentar `FLOAT-PACKING` kedaluwarsa) | **TUNTAS** | Komentar b. 14, 108, 128, 151 cocok 100% dengan tata letak PDF terkompilasi (hlm. 2: F1+T1; hlm. 3: F2+T2; hlm. 4: F3+T3; hlm. 5: F4+T4; hlm. 6: §VI–§VII + Acknowledgment + References). |
| **m5** (singkatan venue `.bib`) | **TUNTAS** | `raisaro2019medco` b. 100: `IEEE/ACM Trans. Comput. Biol. Bioinformatics` (sesuai `IEEEabrv.bib`); `shimizu2015` b. 40: `BMC Bioinformatics`; `pennekamp2025` b. 61: `Annu. Comput. Secur. Appl. Conf. Workshops (ACSAC Workshops)` (tahun `2025` tidak lagi berulang di `[12]`). |
| **m6** (ruang untuk AI-use disclosure) | **TUNTAS** | `\section*{Acknowledgment}` (b. 170–171) masuk di hlm. 6 dengan sisa ~110 pt ruang kosong. |
| **m7** (`Underfull \vbox` badness 10000) | **Kosmetik** | 6 peringatan di log akibat 2 float lebar penuh per halaman pada hlm. 2–5 (hlm. 5 menyisakan 2+2 baris teks di bawah F4+T4); 0 overfull, tampilan visual bersih (lihat m4). |

### (2) Audit Generator v6 (`generate_c1_figures_v6.py`), 321 Angka, & Keterangan F1/F3/F4
- **Diff kode `generate_c1_figures_v5.py -> v6.py` (367 baris diff):** Seluruh perubahan terbatas pada dimensi kanvas (`F1`: 358 $\to$ 254 pt; `F2`: 222 $\to$ 190 pt; `F3`: 236 $\to$ 180 pt; `F4`: 206 $\to$ 167 pt), pemadatan teks kotak & penggabungan langkah `(2)`+`(3)` pada F1, penyederhanaan legenda F3 (`factors precomputed`), pemindahan catatan kaki SVG F3/F4 ke keterangan, dan pemendekan keterangan F1/F3/F4. Tidak ada perubahan logika pembacaan data, perhitungan statistik, maupun formula biaya.
- **321 angka (`c1_figures_numbers.json`):** Perbandingan langsung `c1_tables_v5_2026-12-07/c1_figures_numbers.json` vs `c1_figures_v6_2026-12-13/c1_figures_numbers.json`: `321 == 321`, **0 perbedaan** pada seluruh nilai, kunci, dan path sumber `experiments/results/`.
- **Verifikasi koordinat SVG tergambar (v4 vs v6):**
  - F2: jumlah elemen identik (`69 rect, 63 line, 50 circle, 48 polygon`); selisih maksimum koordinat ternormalisasi di 46 titik lingkaran plot = `0,000054`.
  - F3: jumlah segmen/titik data identik (`28 polyline, 13 circle, 26 polygon`); selisih maksimum koordinat log ternormalisasi di 24 segmen data = `0,000067`.
  - F4: jumlah batang & penanda identik (`24` batang, `25 polygon`); selisih maksimum nilai batang hasil inversi = `0,0063` poin persen (pembulatan 2 desimal SVG).
- **Evaluasi makna keterangan F1, F3, F4 yang dipendekkan:**
  - **Fig. 1 (`C1_figure_captions.tex` b. 2):** Batasan semi-honest/non-collusion, cek $k=3$, offset depth-1 $Z_i$, rilis bit saja, kebocoran $|\mathbf{q}|$, $c_i$ (pada rekam yang diketahui $|\mathbf{x}_i|$), dan sebagian $\mathbf{q}$ (Fig. 4), serta label `REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in` tetap utuh. Kotak di dalam F1 v6 juga tegas menyatakan `decrypts the policy values and Z_i` dan `Key holder (KH): |q|, γ_1, ..., γ_k, τ, every Z_i; hence c_i = <q, x_i> wherever it knows |x_i| (own records), and part of q (Fig. 4)`. (Lihat nit minor **m1**.)
  - **Fig. 3 (`C1_figure_captions.tex` b. 4):** Seluruh kualifikasi kunci (log–log, $N \times$ mean seperti Table III, biaya Paillier tumbuh dengan $|\mathbf{x}_i|$, +2,4–2,7% dekripsi KH, klinisi mendekripsi setiap $Z_i$, skor eksak, tanpa cek biner, faktor $r^{n_{\mathrm{P}}} \bmod n_{\mathrm{P}}^2$ sekali pakai dengan $n_{\mathrm{P}} \ne N$, label REAL/SYNTHETIC) tetap utuh. (Lihat nit minor **m2**.)
  - **Fig. 4 (`C1_figure_captions.tex` b. 5):** Tidak ada pergeseran makna; catatan `An allele carried by no record of the attacker DB is never counted as proven` kini terintegrasi di keterangan bersama 1.500/1.500 eksak, tanpa LD (batas bawah), dan label REAL/SYNTHETIC.

### (3)–(6) Teks Gambar, Pernyataan AI, Aturan, dan Kompilasi
- **Ukuran font cetak (di `width=\textwidth = 516 pt`):**
  - F1 (`515,52 × 254,00 pt`): 163 run **8,01 pt**, 27 subskrip/superskrip **5,77 pt**.
  - F2 (`515,52 × 190,00 pt`): 50 run **8,01 pt**, 1 subskrip **5,77 pt** (`d_H`).
  - F3 (`515,52 × 180,00 pt`): 35 run **8,01 pt** (0 subskrip).
  - F4 (`515,52 × 167,00 pt`): 43 run **8,01 pt**, 1 subskrip **5,77 pt** (`q_j`).
  - Seluruh 4 PDF gambar memiliki `Author` dan `Creator` kosong serta tanggal deterministik (`2026-12-13T00:00:00Z`). Inspeksi visual penuh 6 halaman + crop 300 DPI F1/F3 mengonfirmasi tidak ada tumpang tindih atau teks terpotong.
- **Pernyataan AI (`C1_master_v5_2026-12-13.tex` b. 170–171):** Bebas nama alat/vendor AI, anonim, konsisten dengan kebijakan double-blind.
- **Kepatuhan aturan & angka:** Diff angka badan teks v4 $\to$ v5 = **0 perubahan**. Grep atas `.tex`, `.bib`, keterangan `.tex`, 4 SVG v6, dan teks PDF hasil `pdftotext` memastikan 0 identitas/nama alat AI, 0 nama venue target, 0 kode internal tercetak, 0 klaim `first`/`novel`, dan 0 `"threshold agreed by hospitals"`.
- **Kompilasi (`/tmp/wp6g_compile`):** `TEXINPUTS=.:../../:` `pdflatex` + `bibtex` + 2× `pdflatex` keluar kode 0; `pdfinfo` menunjukkan `Pages: 6`, `Page size: 612 x 792 pts (letter)`, `Author:` kosong; log 0 `Overfull`, 0 `Undefined`, 0 `BibTeX` warning.

---

## Temuan Mayor
Tidak ada (**0 Mayor**).

---

## Temuan Minor (Opsional / Non-Pemblokir)

- **m1 — Kata kerja dekripsi $Z_i$ di teks keterangan Fig. 1 (`generate_c1_figures_v6.py` b. 661; `C1_figure_captions.tex` b. 2).** Pemendekan menghapus `decrypts and` pada `and the KH releases only the match bit(s)`. Karena kotak di dalam Fig. 1 tepat di atasnya sudah eksplisit menyebut `decrypts the policy values and Z_i` dan `every Z_i`, maknanya tetap terjaga; namun menambahkan `decrypts $Z_i$ and` (atau `every $Z_i$,` di kalimat berikutnya) akan membuat teks keterangan 100% mandiri bila suatu saat generator diperbarui.
- **m2 — `N` dalam mode teks pada keterangan Fig. 3 (`generate_c1_figures_v6.py` b. 676; `C1_figure_captions.tex` b. 4).** Frasa `against records scanned N (log--log)` mencetak `N` tegak (mode teks), sedangkan `$N \times$` dan `$N = 51...$` pada kalimat yang sama memakai mode matematika `$N$`. (Diperbaiki otomatis bila memakai `records $N$ scanned` atau pola regex `$N$` di fungsi penulisan `.tex`.)
- **m3 — Kebersihan berkas lama sebelum commit (`figures/`, `scripts/figures/`).** Berkas yang tergantikan (`figures/C1_*_v4_2026-12-07.*`, `figures/C1_Architecture_Threat_Model_v5_2026-12-07.*`, `scripts/figures/generate_c1_figures_v{4,5}.py`) masih berada di folder kerja; arsipkan ke `_archive/` saat finalisasi sesuai `CLAUDE.md` §5D.3 (dan catat `C1_figure_captions.md` b. 1 memakai `# C1 figure captions` — tidak tercetak ke PDF).
- **m4 — 6 peringatan `Underfull \vbox (badness 10000)` pada log kompilasi.** Kosmetik murni akibat penumpukan dua float `table*`/`figure*` pada hlm. 2–5 (hlm. 5 menyisakan 2+2 baris teks di bawah F4+T4); 0 overfull dan seluruh halaman rapi secara visual.
