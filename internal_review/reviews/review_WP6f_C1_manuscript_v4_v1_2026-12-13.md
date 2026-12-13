# Review WP6f — Review Independen Naskah Induk C1 v4 (2026-12-13)

**Reviewer:** Thread review Antigravity independen (bukan penulis naskah v4 maupun pembuat generator tabel/gambar).
**Berkas direview (read-only):**
- `papers/C1_master_2027/C1_master_v4_2026-12-13.tex` (180 baris)
- `papers/C1_master_2027/references_v3_2026-12-13.bib` (210 baris; 19 entri + 1 `@IEEEtranBSTCTL`)
- `papers/C1_master_2027/README.md` (53 baris)
- Berkas ter-`\input`/ter-`\includegraphics`: `experiments/results/c1_tables_v5_2026-12-07/{T1..T4.tex, C1_figure_captions.tex}`, `figures/C1_Architecture_Threat_Model_v5_2026-12-07.{pdf,svg}`, `figures/C1_{Retrieval_AUC_Youden,Cost_per_Query_vs_N,Keyholder_Leakage}_v4_2026-12-07.{pdf,svg}`

**Pembanding & acuan:** `_archive/papers/C1_master_2027/{C1_master_v3_2026-12-07.tex, references_v2_2026-12-07.bib}`, `internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md`, `internal_review/reviews/review_WP6d_C1_manuscript_v3_patch_v1_2026-12-12.md`, `CLAUDE.md` (§3–§7), serta data sumber di `experiments/results/`.
**Batasan dipatuhi:** Hanya berkas laporan ini yang ditulis di dalam repositori; seluruh kompilasi uji dan render PNG dilakukan di `/tmp/wp6f_compile/` dan tidak ada commit/perubahan berkas lain.

---

## Vonis: **TERIMA DENGAN REVISI** (2 Mayor, 7 Minor)

Naskah C1 v4 berhasil menurunkan panjang kompilasi dari 7 menjadi **6 halaman** dengan **0 overfull box** dan **0 referensi/sitasi tak terselesaikan**, tanpa kehilangan satu pun angka hasil maupun batasan evaluasi dibanding v3. Semua aturan double-blind, larangan klaim kebaruan, larangan frasa ambang kesepakatan rumah sakit, dan pembaruan redaksi MAF §VI sesuai `CLAUDE.md` §3B lulus dengan baik.

Namun ada **2 temuan Mayor** yang wajib diperbaiki sebelum pengumpulan:
1. **Keterbacaan gambar pada `\figscale = 0.86` (M1):** penyusutan seluruh 4 gambar ke 86% menurunkan teks utama gambar ke **6,89 pt** (di bawah rekomendasi cetak IEEE 8 pt), 39 subskrip/superskrip ke **4,96 pt**, dan subskrip bersarang `P` pada `r^{n_P}` di legenda Fig. 3 ke **3,97 pt** (tidak layak cetak), sekaligus menarik Tabel III ke Halaman 4 sehingga tersisa hanya 3+2 baris teks (4 `Underfull \vbox` badness 10000).
2. **Kesalahan nama penulis utama `albadawi2022openfhe` pada daftar pustaka tercetak (M2):** `Ahmad Al Badawi` tanpa kurung kurawal `{Al Badawi}` di `references_v3_2026-12-13.bib` b. 180—digabung aturan baru `CTLnames_show_etal = "1"`—tercetak sebagai **`A. A. Badawi et al.`** di `[10]` Halaman 6 (seharusnya **`A. Al Badawi et al.`** per Crossref `10.1145/3560827.3563379`).

---

## Ringkasan 6 Butir Pemeriksaan

| # | Aspek | Hasil | Ringkasan |
|---|---|---|---|
| (1) | Diff angka hasil/batasan vs v3 & sumber `experiments/results/` | **LOLOS** | 0 angka hasil/batasan berubah atau hilang. Abstrak identik v3 (101 kata $\le 110$, 7 token angka / 6 ekspresi $\le 7$). Pengurangan token numerik di v4 hanya penghapusan pengulangan parameter yang sudah ada di §I/§III/§IV/§V. Seluruh angka utama cocok langsung dengan JSON/CSV di `experiments/results/`. |
| (2) | Aturan naskah (double-blind, venue, kode internal, klaim baru, ambang, label data) | **LOLOS** (catatan minor di b. 73) | Double-blind, tanpa venue, tanpa kode internal di teks tercetak, tanpa klaim `first`/`novel`, tanpa `"threshold agreed by hospitals"`. Label REAL/SYNTHETIC tetap jelas secara global (Abstrak, §IV, §V.1, §VI, §VII, T1–T4, F1–F4), tetapi penghapusan dari butir kontribusi 2 (b. 73) melemahkan kejelasan lokal dan menghilangkan tanda `:` (m2). |
| (3) | `(EAS_AF/AF)` $\to$ `MAF from the same 1000G samples` (b. 167) | **BENAR** | Sesuai `CLAUDE.md` §3B b. 58 & `experiments/results/maf_validation_REAL_2026-11-24/` (`INFO/AC` = hitung ulang pada 1.055.454/1.055.454 SNP; bukan referensi independen). Lebih informatif sebagai pernyataan keterbatasan di §VI; §V.1 (b. 146) dan Tabel I tetap mencantumkan `EAS_AF`/`AF`. |
| (4) | Sitasi `.bib` vs `CLAUDE.md` §4 & Crossref | **REVISI (M2, m3, m5)** | 19/19 kunci cocok, semua ada di `CLAUDE.md` §4, 18/18 DOI lolos verifikasi langsung Crossref API (0 sitasi karangan). Cacat cetak: `[10]` tercetak `A. A. Badawi et al.` (M2); `url` pada `fan2012bfv` dihapus diam-diam (m3); minor singkatan jurnal (m5). |
| (5) | Keterbacaan gambar (teks ~6,9 pt, superskrip ~4 pt) | **REVISI (M1)** | Di 86%: teks utama `6,89 pt` (< 8 pt IEEE, lebih kecil dari `\scriptsize` 7 pt tabel), subskrip `4,96 pt`, subskrip bersarang `P` di F3 `3,97 pt` (< 4 pt, tidak layak cetak). Juga merusak keseimbangan Halaman 4. |
| (6) | Kompilasi (`pdflatex`+`bibtex`, `TEXINPUTS=.:../../:`) | **LOLOS** (catatan m7) | Exit code 0 pada semua lintasan; **6 halaman** (US Letter `612×792 pt`); `Author` kosong; **0 Overfull** (pers. (1) dua baris & T2 `\tabcolsep=2.5pt` bersih); **0 undefined**; 4 `Underfull \vbox (badness 10000)` akibat penumpukan float. |

---

## Rincian Verifikasi per Aspek

### (1) Diff Angka & Batasan v3 $\to$ v4 dan Audit Sumber `experiments/results/`
Diff menyeluruh `_archive/papers/C1_master_2027/C1_master_v3_2026-12-07.tex` vs `papers/C1_master_2027/C1_master_v4_2026-12-13.tex` hanya memunculkan 6 perubahan token numerik di badan teks, seluruhnya berupa penghapusan **pengulangan** atau makro tata letak:
- `b. 73` (butir kontribusi 2): `1000 Genomes chr22` dihapus (tetap ada di Abstrak b. 59, §V.1 b. 146, Tabel I–IV, Gambar 1–4).
- `b. 74` (butir kontribusi 3): `($a \cdot w_{\min} > b$)` dihapus (tetap ada di §IV b. 127, §VI b. 167, Tabel IV).
- `b. 104` (§IV): `$\mathbf{q} \in \{0,1\}^L$` dan `$\tau = a/b \in (0,1]\cap\mathbb{Q}$` dihapus karena baru didefinisikan 6 baris sebelumnya di §III b. 98 (dan Guard 2 b. 119 mengulang $\gcd(a,b)=1, 0<a\le b$).
- `b. 167` (§VI): `chr22` dihapus dari `REAL 1000G vectors` (tetap ada di §V.1 b. 146, T1–T4, F1–F4).
- `b. 172` (§VII): `($t = 1{,}032{,}193$, Guards~1--2, $k = 3$ masked binary checks)` dihapus dari pengulangan Kesimpulan (tetap ada di §I b. 72, §IV b. 119/122/127, §V.2–V.3).
- Penambahan makro baru: `\figscale` = `0.86` (b. 35) dan `\tabcolsep` = `2.5pt` khusus T2 (b. 86).

Abstrak (b. 59) **identik** dengan v3: 101 token kata (di bawah batas 110 kata) dan 7 token numerik (`1000`, `0.675`, `0.896`, `12.45`, `3.91`, `222.8`, `76.7` — atau 6 ekspresi jika `0.675--0.896` dihitung satu rentang; $\le 7$).

Verifikasi silang langsung ke sumber `experiments/results/` (tidak sekadar mengandalkan review lama):
- `c1_tables_v5_2026-12-07/c1_tables_numbers.json` & `c1_figures_numbers.json`: seluruh sel T1–T4 dan F1–F4 cocok dengan angka di badan teks (AUC Jaccard `0.675--0.896`, Hamming `0.470--0.494`, norm-only `0.550--0.642`; BFV `0/292,440`, headroom `8--12`/`13--16` bit; Paillier `0/264,880`; biaya BFV `2.53--61.33 s`, Paillier online+dekripsi `0.85--18.93 s`, sebelum dekripsi `0.099--0.679 s`, $r^{n_{\mathrm{P}}}$ `107.1--272.5 s`, total `107.9--291.5 s`; volume balasan turunan `257.0 × 504 / 1024 = 126.5 ≈ 126 MiB` dan `257.0 × 2503 / 1024 = 628.2 ≈ 628 MiB`; T4 `234/234`, `12/12`, `26` & `7`, `11/11`, `960/960`, `10/10` di 10/11 baris dan `5/10` + TPR `0.42` pada JPT $L=8{,}192$, $\tau=1/143$).
- `wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md`: `0.703 -> 0.148` (b. 107–108), `0 / 225,456,048` (b. 191).
- `wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/*.json`: AUC $c_i$ `0.669--0.888`, $|\Delta\text{AUC}| \le 0.010$ (`-0.0087..+0.0024`), ketidaksesuaian EAS/ALL `0.84%--1.86%` (`0.8--1.9%`), JPT `14.50%--28.00%`, `n_Z1_c0 = 0`, $k^* = 1$ di 20/20 seed EAS/ALL, JPT $L=8{,}192$ terkalibrasi `0.711/0.429` (`0.71/0.43`) vs Jaccard `0.69/0.41`, tetap `c_i >= 1` FPR `0.718` (`0.72`).
- `leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/*v2*.json` + `_per_query.csv.gz`: `1,500` serangan (`1,500/1,500` eksak), `31,110/31,110` cek BFV=plaintext, 1RS `0%` JPT, `0--1.4%` EAS (nilai mentah `8/552 = 1.449275%` $\to$ `1.4%` pada 1 desimal), `57.5--76.7%` ALL (`57.52--76.69%`), batas atas penuh `1.7--21.7%` EAS (`1.69--21.74%`), `80.2--90.2%` ALL (`80.22--90.24%`), nol kueri polimorfik 1RS `22.9--99.9%` (`22.86--99.89%`).
- `leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/*v1*.json`: split uji median `100.00%` di semua 6 baris tier $\times L$, minimum per seed terendah `19.18%` (`19.2%`, ALL $L=4{,}096$), `0` jawaban unik-salah pada prior tier-maks, dua $\tau$ `100.0%` unik.

### (2) Aturan Naskah & Penilaian Penghapusan Label di Butir Kontribusi 2
- **Double-blind:** `\author{Anonymous Authors}` (b. 42–43); `/Author ()` di `\pdfinfo` (b. 25) terkonfirmasi kosong oleh `pdfinfo`; 4 PDF gambar tanpa metadata `Author`/`Creator`; 0 kemunculan nama/handle/institusi/URL repo/nama agen AI pada `.tex`, `.bib`, tabel, SVG, maupun teks PDF terkompilasi.
- **Nama venue & kode internal:** 0 kemunculan nama venue konferensi/jurnal target maupun kode internal (`WP`, `REV`, `PATCH`, `LEAK`, `C1`, `J1`, `RS`, `Q\d+`, `G-[a-z]`, `PERLU VERIFIKASI`) pada teks tercetak PDF, T1–T4, keterangan gambar, dan SVG. (`c1-` hanya di kunci `\label`; `LATENCY-V3` dan `FLOAT-PACKING` hanya di komentar `.tex`.)
- **Klaim kebaruan & ambang:** Eksplisit `Without new primitives` (b. 59) dan `claim \emph{no} new primitive` (b. 69); semua 5 butir prior art (`Z_i`, 1 bit, hitung ulang $|\mathbf{q}|$, cek biner acak, BFV vs HE aditif) dikutip dengan tepat; tidak ada frasa `"threshold agreed by hospitals"`.
- **Label REAL/SYNTHETIC (evaluasi penghapusan dari b. 73):** Label tetap tampil jelas di **10 lokasi teks utama** (Abstrak b. 59, uji mikro §IV b. 127 & 130, §V.1 b. 146, §VI b. 167, §VII b. 172) serta seluruh judul/catatan Tabel I–IV dan Gambar 1–4. Dengan demikian secara keseluruhan naskah tidak menyesatkan, tetapi menghapusnya dari butir kontribusi 2 (b. 73) mengurangi keterbacaan bagi pembaca yang memindai daftar kontribusi dan ikut menghilangkan titik dua konsistensi tipografi (lihat **m2**).

### (3) Validitas Perubahan Redaksi MAF di §VI (b. 167)
- v3 b. 158: `(\texttt{EAS\_AF}/\texttt{AF}, $\text{JPT} \subset \text{EAS}$)`
- v4 b. 167: `(MAF from the same 1000G samples; $\text{JPT} \subset \text{EAS}$)`
- **Penilaian: BENAR dan lebih tepat daripada v3.** Menurut `CLAUDE.md` §3B (b. 58) dan laporan validasi `experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL_addendum_v2_2026-11-24.md`, `INFO/AC` cocok dengan hitung ulang pada 1.055.454/1.055.454 SNP, `EAS A1 ≡ B` dan `ALL A2 ≡ B` identik per lokus, dan `JPT ⊂ EAS` — sehingga `EAS_AF`/`AF` berasal dari sampel 1000G yang sama dan bukan referensi eksternal independen. Redaksi baru menjelaskan alasan keterbatasan secara langsung, sementara definisi teknis kolom (`\texttt{EAS\_AF}/\texttt{AF}`) tetap dipertahankan di §V.1 (b. 146) dan Tabel I.

### (4) Audit Bibliografi (`references_v3_2026-12-13.bib`) vs `CLAUDE.md` §4 & Crossref
- Seluruh 19 entri tercakup dalam `CLAUDE.md` §4 (#1, #5, #9, #10); 19/19 kunci `\cite` terselesaikan; tidak ada entri baru atau karangan.
- Semua 18 DOI (`akkaya2025` .. `landrum2018clinvar`, termasuk `jagadeesh2019` di `note`) diverifikasi langsung via Crossref API (`https://api.crossref.org/works/<doi>`): 18/18 valid dengan jumlah penulis, judul, volume, halaman, dan tahun sesuai.
- `jagadeesh2019` (b. 65–71): penghapusan field `doi` dan penyimpanan `note = {doi:10.1101/746230}` menghilangkan duplikasi di `.bib` dan mencetak DOI tepat sekali pada `[1]` di `IEEEtran.bst` (yang memang mengabaikan field `doi`).
- Masalah yang ditemukan: **M2** (`Ahmad Al Badawi` tanpa `{Al Badawi}` tercetak `A. A. Badawi et al.`), **m3** (`url` `fan2012bfv` dihapus diam-diam), dan **m5** (minor singkatan `Bioinf.` vs `Bioinformatics` di `IEEEabrv.bib` dan `2025` ganda pada `pennekamp2025`).

### (5) Audit Keterbacaan Gambar pada `\figscale = 0.86`
Pengukuran langsung terhadap atribut `font-size` keempat SVG (`515,52 pt` lebar asli $\to 443,76\text{ pt}$ pada `0.86\textwidth`, skala `0,8608×`) dan inspeksi visual crop 300 DPI dari PDF terkompilasi:

| Gambar | Ukuran asli PDF (pt) | Font dasar SVG $\to$ cetak 86% | Subskrip/superskrip lv-1 | Subskrip bersarang | Kelayakan cetak |
|---|---|---|---|---|---|
| Fig. 1 (v5) | `515,52 × 358,00` | `8,00` $\to$ **`6,89 pt`** (212 run) | `5,76` $\to$ **`4,96 pt`** (33 run) | — | Batas bawah; kotak "Who sees what" sangat padat dan lebih kecil dari `\scriptsize` (7 pt) T1 |
| Fig. 2 (v4) | `515,52 × 222,00` | `8,00` $\to$ **`6,89 pt`** (50 run) | `5,76` $\to$ **`4,96 pt`** (1 run: `d_H`) | — | Terbaca di cetakan tajam, namun di bawah standar 8 pt IEEE |
| Fig. 3 (v4) | `515,52 × 236,00` | `8,00` $\to$ **`6,89 pt`** (40 run) | `5,76` $\to$ **`4,96 pt`** (4 run: `n, P`) | `4,61` $\to$ **`3,97 pt`** (2 run: `P` di `r^{n_P}`) | **Tidak layak cetak** pada `P` (`3,97 pt` < 4 pt, nyaris tak terbaca di cetakan 100%) |
| Fig. 4 (v4) | `515,52 × 206,00` | `8,00` $\to$ **`6,89 pt`** (44 run) | `5,76` $\to$ **`4,96 pt`** (1 run: `q_j`) | — | Terbaca di cetakan tajam, namun di bawah standar 8 pt IEEE |

### (6) Verifikasi Kompilasi (`pdflatex` + `bibtex` di `/tmp/wp6f_compile`)
- Perintah: `TEXINPUTS=.:../../: pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/wp6f_compile C1_master_v4_2026-12-13.tex` + `BIBINPUTS=<dir>: bibtex` (dari folder output) + 2× `pdflatex`. Semua keluar dengan kode 0.
- `pdfinfo`: **6 halaman**, `612 x 792 pts (letter)`, `Author:` kosong, `Title:` sesuai, `Creator: TeX`, `Producer: pdfTeX-1.40.25`.
- Log: **0 Overfull `\hbox`/`\vbox`**, **0 Undefined citation/reference**, **0 BibTeX warning**. Persamaan (1) (b. 105–111) dan Tabel II (`\tabcolsep = 2.5pt`, b. 86–88) rapi di dalam margin.
- Sisa peringatan: **4 `Underfull \vbox (badness 10000)`** saat output aktif (terlihat terutama pada Halaman 4, tempat F3 + T3 mengambil ~88% tinggi halaman sehingga menyisakan hanya 3 baris kolom kiri dan 2 baris kolom kanan). Halaman 6 menyisakan ~75 pt ruang kosong di kolom kanan.

---

## Temuan Mayor

### M1 — Keterbacaan gambar pada `\figscale = 0.86` dan penumpukan float Halaman 4 (`C1_master_v4_2026-12-13.tex` b. 35, 51, 80, 115, 137; F1–F4)
- **Masalah:** Menskalakan seluruh 4 gambar dua-kolom (yang dirancang dengan font dasar 8,00 pt pada 100% lebar) menjadi `0.86\textwidth` menurunkan seluruh label/teks gambar ke **6,89 pt** (lebih kecil daripada teks tabel `\scriptsize` 7 pt dan di bawah pedoman cetak IEEE $\ge 8\text{ pt}$), menurunkan 39 subskrip/superskrip ke **4,96 pt**, dan menurunkan subskrip bersarang `P` pada `r^{n_P}` di legenda Fig. 3 ke **3,97 pt** (< 4 pt — tidak layak cetak). Sebagai efek samping, F3 yang menyusut menarik Tabel III ke Halaman 4 sehingga tersisa hanya 3+2 baris teks yatim dan menimbulkan 4 peringatan `Underfull \vbox (badness 10000)`.
- **Bukti:** Pengukuran SVG + inspeksi visual PDF halaman penuh & crop 300 DPI (`/tmp/wp6f_compile/{page-2..5,F1_box_zoom,F3_legend_zoom}.png`). Uji sensitivitas di `/tmp`: `\figscale = 0.88` masih 6 halaman (`7,05 pt` / `4,06 pt`), `\figscale \ge 0.90` tumpah ke 7 halaman pada teks saat ini.
- **Usulan perbaikan:** Pilih salah satu (atau kombinasikan):
  1. *(Disarankan, bersih untuk cetak)* Perbarui generator gambar (versi baru v5/v6) untuk memperkecil tinggi vertikal kanvas F1–F4 (margin kosong atas/bawah & tinggi kotak F1 sedikit dipadatkan) dan naikkan `P` bersarang di F3 agar $\ge 6\text{ pt}$ (atau tulis `r^nP` / jelaskan notasi di keterangan), sehingga keempat gambar dapat dimuat pada skala **0,95–1,00** ($\approx 7{,}6$–$8{,}0\text{ pt}$ dasar, $\ge 5{,}5\text{ pt}$ subskrip) tetap dalam 6 halaman.
  2. *(Jika generator gambar tidak ingin disentuh sekarang)* Naikkan font dasar hanya lewat generator untuk F1/F3, atau setidaknya perbaiki F3 + sesuaikan penempatan float agar Halaman 4 tidak menyisakan 2–3 baris teks saja.

### M2 — Salah cetak nama belakang penulis utama `albadawi2022openfhe` (`references_v3_2026-12-13.bib` b. 180 $\to$ cetak `[10]` Halaman 6)
- **Masalah:** Pada `references_v3_2026-12-13.bib` b. 180, penulis pertama ditulis `Ahmad Al Badawi` tanpa kurung kurawal pada nama keluarga majemuk. Karena v3 mengaktifkan `CTLuse_forced_etal = "yes"`, `CTLmax_names_forced_etal = "6"`, `CTLnames_show_etal = "1"`, BibTeX menafsirkan `Al` sebagai nama tengah dan mencetak referensi `[10]` di Halaman 6 sebagai **`A. A. Badawi et al.`** alih-alih **`A. Al Badawi et al.`**
- **Bukti:** Crossref `10.1145/3560827.3563379` melaporkan `given: "Ahmad", family: "Al Badawi"`; `CLAUDE.md` §4 b. 141 menulis `Ahmad Al Badawi`; berkas `.bbl` hasil kompilasi mencetak `A.~A. Badawi \emph{et~al.}`.
- **Usulan perbaikan:** Ubah `Ahmad Al Badawi` menjadi `Ahmad {Al Badawi}` (atau `Al Badawi, Ahmad`) pada `references_v3_2026-12-13.bib` b. 180 (versi baru `references_v4`), lalu kompilasi ulang dan pastikan `[10]` tercetak `A. Al Badawi et al.`.

---

## Temuan Minor

- **m1 — `\textbf{$...$}` tidak menebalkan angka matematika (`C1_master_v4_2026-12-13.tex` b. 149, 162).** Pada PDF Halaman 3–5, `\textbf{$0 / 292{,}440$ mismatches}`, `\textbf{$0 / 264{,}880$}`, `\textbf{$1{,}500/1{,}500$ ($100\%$)}`, `\textbf{$0\%$}`, `\textbf{$0$--$1.4\%$}`, dan `\textbf{$57.5$--$76.7\%$}` hanya menebalkan kata `mismatches`, tanda kurung, dan tanda pisah `--`, sedangkan angkanya tetap reguler. Hapus `\textbf` (gaya IEEE standar tidak menebalkan angka di badan paragraf) atau gunakan `\bm{...}` secara konsisten.
- **m2 — Penghapusan label REAL/SYNTHETIC & tanda titik dua pada butir kontribusi 2 (`C1_master_v4_2026-12-13.tex` b. 73).** Meski label REAL/SYNTHETIC tetap jelas secara keseluruhan di Abstrak, §IV–§VII, dan seluruh tabel/gambar, frasa `on rare-variant panels` di butir kontribusi 2 sebaiknya memulihkan penanda singkat (mis. `on real-background/synthetic-spike-in panels`) sekaligus memulihkan titik dua setelah `\textbf{Retrieval and cost trade-offs:}` agar sejajar dengan butir 1 (`pipeline:`) dan butir 3 (`analysis:`).
- **m3 — Penghapusan `url` `fan2012bfv` tidak dicatat (`references_v3_2026-12-13.bib` b. 4, 161–166; `README.md` b. 5).** Field `url = {https://eprint.iacr.org/2012/144}` dari v2 (dan `CLAUDE.md` §4 b. 139) dihapus di v3 tanpa catatan, bertentangan dengan komentar `Bibliographic data unchanged`. Kembalikan `url` bila ruang Halaman 6 masih mencukupi (~75 pt tersisa) atau perbarui komentar changelog.
- **m4 — Komentar `FLOAT-PACKING` kedaluwarsa (`C1_master_v4_2026-12-13.tex` b. 14–16, 132).** Komentar masih menyatakan `T3 + F4` di Halaman 5, padahal pada kompilasi v4, T3 berada di Halaman 4 (bersama F3) dan F4 di Halaman 5. Perbarui komentar bila tata letak berubah.
- **m5 — Konsistensi kecil singkatan venue di `.bib` (`references_v3_2026-12-13.bib` b. 59, 99).** `raisaro2019medco` b. 99 memakai `IEEE/ACM Trans. Comput. Biol. Bioinf.` (resmi `IEEEabrv.bib`: `IEEE/ACM Trans. Comput. Biol. Bioinformatics`); `pennekamp2025` b. 59 (`2025 Annu. ... (ACSACW)`) mencetak `2025` dua kali bersama field `year` dan Crossref mencantumkan `(ACSAC Workshops)`.
- **m6 — Margin ruang untuk AI-use disclosure (`C1_master_v4_2026-12-13.tex` b. 175; `README.md` b. 52–53).** Sisa ~75 pt di kolom kanan Halaman 6 mencukupi untuk 2–4 baris pengungkapan AI bila diminta venue, tetapi kompilasi ulang wajib dilakukan setelah diisi (terutama bila M1 atau m3 menambah tinggi vertikal).
- **m7 — Sisa 4 peringatan `Underfull \vbox (badness 10000)` pada log kompilasi.** Tidak mematahkan build dan 0 overfull, namun mencerminkan distribusi ruang vertikal yang sangat ketat (Halaman 4); kemungkinan besar terselesaikan bersamaan dengan perbaikan M1.
