# Review Independen (REV31) — WP6a: Baseline Plaintext "$c_i \ge 1$" dan Generator Tabel/Gambar C1 v4

- **Tanggal review:** 2026-12-07
- **Reviewer:** Thread review independen Antigravity (Gemini 4 Neon XHigh, *read-only* di luar berkas ini; bukan penulis)
- **Penulis:** Thread Claude Opus (WP6a)
- **Brief acuan:** [`research_management/task_specs/WP6a_baseline_and_c1_generators_v4.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/WP6a_baseline_and_c1_generators_v4.md) dan [`research_management/task_specs/REV31_review_WP6a.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/REV31_review_WP6a.md), merujuk temuan M4/M6/M7/M8 pada [`review_WP6_C1_mock_review_v1_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md) dan m1–m5 pada [`review_WP5c_idle_remeasure_v1_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/internal_review/reviews/review_WP5c_idle_remeasure_v1_2026-12-07.md).
- **Objek yang direview:**
  - **Baseline WP6a:** [`experiments/scripts/wp6a_shared_variant_baseline_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_shared_variant_baseline_v1.py) dan hasil [`experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg.md) (`.json`, `.csv`, `.md`, `process_log/01..02_*.txt`).
  - **Generator C1 v4 (dibandingkan dengan v3):** [`scripts/figures/generate_c1_tables_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v4.py), [`scripts/figures/generate_c1_figures_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v4.py), keluaran [`experiments/results/c1_tables_v4_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/c1_tables_numbers.json) (`T1–T4.{tex,md}`, `C1_figure_captions.{tex,md}`, `c1_{tables,figures}_numbers.json`, `process_log/01..05_*.txt`), serta [`figures/C1_*_v4_2026-12-07.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Architecture_Threat_Model_v4_2026-12-07.png).
  - **Alat uji & bukti proses:** [`experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py), [`experiments/scripts/wp6a_internal_code_tamper_v2.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_internal_code_tamper_v2.py), dan PNG proses `54–60` di [`experiments/figures/process_log_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-07/56_c1_v4_run1_v1_2026-12-07.png).
- **Kepatuhan batas CPU & *hygiene*:** Semua eksekusi ulang dijalankan dengan `OMP_NUM_THREADS=1 nice -n 19`, seluruh keluaran sementara diarahkan ke direktori *scratch* di luar repositori (tidak menimpa berkas repo). Tidak memasang paket; tidak mengubah berkas lain; tidak commit/push.

---

## 1. Putusan

**PUTUSAN: `TERIMA`** *(0 `KRITIS`, 0 `MAYOR`, 5 `MINOR` non-pemblokir [`m1–m5`])*

Ringkasan eksekutif:
1. **Baseline "$c_i \ge 1$" benar, terverifikasi ulang, dan jujur:** `git diff --stat` kosong (`0` berkas terlacak diubah). Skrip [`wp4a_plaintext_similarity_v2.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4a_plaintext_similarity_v2.py) tidak disentuh (`sha256` disk == JSON WP4a == JSON WP6a: `db3e8246c53ef935…`). Eksekusi ulang penuh ke folder sementara mereproduksi CSV baseline **identik byte-for-byte** (`798e7d7112c9a42a…`) dan JSON identik 100% (kecuali `runtime_s`/`argv`/`outdir`). Seluruh cek reproduksi WP4a lolos (`R0`, `R1 = 2.400/2.400`, `R2 = 2.400/2.400`, `R3 = 6/6` berkas TSV *seed-0* cocok eksak), tanpa kebocoran uji→kalibrasi (`k*` dikalibrasi hanya pada `calib`) dan isolasi `JPT ⊂ EAS ⊂ ALL` terkonfirmasi (`0` kebocoran di `20` seed). Klaim *"setiap ketidaksesuaian = $c_i \ge 1$ tetapi $Z_i < 0$"* terbukti secara matematis (Guard 1: $|\mathbf{q}| \ge 1, |\mathbf{x}_i| \ge 1, c_i = 0 \implies Z_i = -a(|\mathbf{q}|+|\mathbf{x}_i|) \le -2a < 0$) maupun empiris (`0` pasangan `Z >= 0 & c = 0` di seluruh `600` baris CSV × 2 objektif × 2 modulus $t$). Hasil dilaporkan secara jujur: $c_i$ saja ber-AUC `0,669–0,888` (selisih maks `0,00957`, dalam `0,010` dari Jaccard) dan $I(c_i \ge 1)$ berbeda dengan $I(Z_i \ge 0)$ hanya pada `0,84%–1,86%` pasangan EAS/ALL (`14,50%–28,00%` pada JPT karena $|\mathbf{x}_i|$ lebih besar).
2. **Generator C1 v4 hanya memuat perubahan yang disengaja:** Diff independen kode (`v3` vs `v4`), berkas `.tex`/`.md`, dan JSON angka mengonfirmasi `208` sel tak berubah, `32` sel T3A hanya berganti label baris (nilai numerik identik), `1` catatan kondisi mesin T3 diperkuat sesuai REV30 `m1` (seluruh 4 *edge case* A–D & kontrol negatif 2026-12-06 lulus uji), `71` sel baru (`6` sel T2 `c_i ≥ 1` + `1` ringkasan baseline T2 + `54` sel JSON `T2-baseline` + `10` sel JSON `BFV-headroom` dari run *idle* 2026-12-07), serta **`321 / 321` titik gambar identik dengan v3**. Semua **`18/18` sampel baseline**, **`35/35` sel T1–T4/JSON**, dan **`20/20` titik gambar F1–F4** cocok eksak terhadap sumber mentah (§4). Pemisahan **KH** (pemegang kunci BFV) vs **hospital** (RS penyimpan/pengevaluasi plaintext pada Paillier dengan kunci di klinisi) di T3 konsisten penuh dengan model ancaman. Notasi vektor tebal (`\mathbf{q}`, `\mathbf{x}_i`, `36/36` di `.tex`, `0` vektor non-tebal tersisa di math mode maupun SVG) dan rujukan IEEE (`Table~\ref{tab:c1-t3}`, `Fig.~\ref{fig:c1-f2}`, `Fig.~\ref{fig:c1-f4}`, `Figs.~\ref{fig:c1-f2}--\ref{fig:c1-f4}`) diterapkan konsisten.
3. **Reprodusibilitas dan uji *tamper* terbukti keras:** Dua run independen (`runA`, `runB`) ke direktori sementara menghasilkan **`23 / 24` berkas identik byte-for-byte** (`runA == runB == repo`), sedangkan berkas ke-24 (`c1_figures_numbers.json`) identik `100%` pascanormalisasi `--fig-dir`. Skrip [`wp6a_internal_code_tamper_v2.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_internal_code_tamper_v2.py) lulus `40 / 40` cek (`exit 0`) dan diverifikasi **gagal (`exit 1`)** saat 1 berkas atau 1 string uji diubah pada salinan sementara; demikian pula [`generate_c1_tables_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v4.py), [`generate_c1_figures_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v4.py), dan [`wp6a_c1_numbers_diff_v3_v4_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py) semuanya gagal keras (`exit 1`) pada 7 skenario *tamper* nilai/teks input di salinan sementara (total `9/9` uji *tamper* independen di §5.2).
4. **Kelayakan cetak & kebersihan artefak:** Keempat PNG F1–F4 (`2148 px`, `300 dpi`, `7,16 in`) tajam tanpa teks terpotong maupun tumpang tindih; perbaikan posisi `<tspan>` + *supersampling* `4×` menuntaskan tabrakan `"n_P:"` pada catatan kaki F3 v3. Font dasar seluruh gambar `8,0 pt` (`≥ 8 pt`), skema abu-abu + penanda/garis/arsir terbaca hitam-putih, seluruh font PDF tertanam (`emb yes`), tanpa `/Author`. Lebar T2 (`508,7 pt` di Liberation Serif, `508,0 pt` di URW `NimbusRoman-Regular` setara `ptm` IEEEtran `≤ 515,52 pt`) masuk akal dengan margin ketat (`m2`). `0` kode internal, `"RS"`, `"Table 3"`, `"(T3)"`, nama venue, klaim baru, maupun nama alat/agen AI pada seluruh keluaran naskah dan PNG proses `54–60` (termasuk hilangnya `/tmp/claude-1000` dari REV30 `m2`).
5. **Kesiapan lanjut:** Hasil baseline WP6a dan seluruh tabel/gambar **v4** (`experiments/results/c1_tables_v4_2026-12-07/` dan `figures/C1_*_v4_2026-12-07.*`) **diterima** untuk langsung dipakai pada revisi naskah induk C1 (WP6b), dan artefak v3 layak diusulkan ke `_archive/` setelah persetujuan `@avip`.

---

## 2. Ringkasan Audit 5 Butir Pemeriksaan

| # | Butir Pemeriksaan | Status | Bukti Utama Verifikasi Independen |
|---|---|---|---|
| **1** | Baseline "$c_i \ge 1$" benar & jujur (WP4a utuh, reproduksi, ≥15 angka, Guard 1, tanpa kebocoran, `JPT ⊂ EAS`, label) | **LULUS** *(catatan `m1`)* | `git diff --stat` kosong. `wp4a_plaintext_similarity_v2.py` SHA-256 `db3e8246c53ef935…` cocok disk == WP4a JSON == WP6a JSON. Seluruh `11` input + `9` berkas REAL cocok SHA-256. Rerun independen menghasilkan CSV identik byte-for-byte (`798e7d7112c9a42a…`), `R1 = 2.400`, `R2 = 2.400`, `R3 = 6/6` TSV *seed-0* cocok eksak (diverifikasi ulang langsung via `scipy.stats.mannwhitneyu`). `0` kebocoran uji→kalibrasi (`calibrate_k` hanya memakai `Ic, Yc`) dan `0` kebocoran lintas-tier `JPT ⊂ EAS ⊂ ALL` di `20` seed. Guard 1 terbukti matematis & empiris (`0` pelanggaran `Z >= 0 & c = 0` di `600 × 2 × 2 = 2.400` kombinasi). `18/18` sampel baseline cocok eksak (§4.1). Label `SYNTHETIC_spikein_REAL_bg` / REAL background + SYNTHETIC spike-in konsisten. |
| **2** | Generator v4 (diff v3→v4, ≥25 sel tabel & ≥15 titik gambar, headroom idle 12-07, kolom T2, KH vs hospital T3, bold, `\ref`, bersih kode/RS/Table 3, REV30 m1–m5) | **LULUS** *(catatan `m3`, `m4`, `m5`)* | Diff kode + diff `.tex`/`.md` + diff JSON (`208` tak berubah, `32` rename baris T3A bernilai identik, `1` teks kondisi mesin T3, `71` sel baru, `321/321` titik gambar identik). **`35/35` sel tabel** & **`20/20` titik gambar** cocok eksak terhadap berkas mentah (§4.2–§4.3). `10/10` sel `BFV-headroom` cocok persis dengan JSON & laporan BFV *idle* `2026-12-07` (`t=1032193`: edge `8–12 bits`, min `8` di `ALL L=8192 tau=516/1547`; spike-in `13–16 bits`). Kolom T2 `c_i ≥ 1: TPR / FPR` dan catatan (`AUC c_i 0.669–0.888`, `|ΔAUC| ≤ 0.010`, `disagree 0.8–1.9%` EAS/ALL & `14.5–28.0%` JPT) akurat. T3 memisahkan `KH` (BFV) vs `hospital` (Paillier) secara tepat. `36/36` vektor tebal di `.tex`, `0` vektor tak tebal di math/SVG; semua rujukan memakai `Table~\ref{…}` / `Fig.~\ref{…}`. REV30 `m1` (4 *edge case* A/B/C/D + kontrol negatif 12-06) seluruhnya lulus; docstring `_v2` sudah diperbaiki ke `_v4`; `m3/m4` tidak menulis ulang laporan bertanggal. |
| **3** | Reprodusibilitas (2 run → SHA-256 sama) & uji *tamper* v2 benar gagal (`exit ≠ 0`) saat 1 nilai/input diubah | **LULUS** *(catatan `m4`)* | Dua run independen (`runA`, `runB`) ke folder *scratch*: **`23/24` berkas identik byte-for-byte** (`runA == runB == repo`, §5); `c1_figures_numbers.json` identik `100%` setelah normalisasi `--fig-dir`. `wp6a_internal_code_tamper_v2.py` lulus `40/40` (`rc = 0`). Pada salinan sementara: menyuntikkan `RS` ke `T2.tex` atau mengubah 1 string uji membuat `tamper_v2` gagal keras (`rc = 1`, `39/40`); mengubah 1 angka pada `wp6a_json`, `bfv_timing.csv`, `wp4a_auc.csv`, `paillier_json`, menyuntikkan `RS` ke JSON BFV / judul F1, serta mengubah 1 sel pada `c1_tables_numbers.json` untuk skrip diff — **semua 9/9 uji *tamper* gagal keras (`rc = 1`)** sebelum menulis berkas naskah (§5.2). |
| **4** | Kelayakan cetak (PNG F1–F4, perbaikan `<tspan>`, font ≥ 8 pt, hitam-putih, lebar T2 `508,7 pt ≤ 516 pt`, PNG proses 54–60) | **LULUS** *(catatan `m2`, `m5`)* | Inspeksi visual penuh F1–F4 + *zoom crop* F1 (langkah 1–9, kotak *Who sees what*) dan perbandingan F3 v3 vs v4: `0` teks terpotong/tumpang tindih; tabrakan `"n_P:"` di catatan kaki F3 v3 sepenuhnya teratasi oleh penghapusan `x` eksplisit `<tspan>` lanjutan + *supersampling* `4×`. Font dasar `8,0 pt` (`≥ 8 pt`; sub/sup `5,76 pt`, sub-dalam-sup `n_P` di F3 `4,61 pt`). Seluruh warna SVG murni skala abu-abu + penanda/garis/arsir (siap cetak B/W). PDF: `515,52 pt` (`7,16 in`), `0` font tak tertanam, `0` `/Author`. Lebar T2: `508,67 pt` (Liberation Serif) / `508,0 pt` (URW `NimbusRoman-Regular` setara `ptm`) `≤ 515,52 pt` — masuk akal namun margin tipis `6,85–7,5 pt` (`m2`). PNG proses `54–60` lengkap, tajam, dan bersih. |
| **5** | Bebas klaim baru, nama venue, dan nama alat/agen AI di seluruh keluaran | **LULUS** | Pemindaian regex luas (*case-insensitive*) pada `5` `.tex`, `4` `.svg`, metadata `4` `.pdf` & `4` `.png`, seluruh `.md` baseline & tabel v4, serta `7` transkrip `.txt` + `7` PNG proses `54–60`: **`0` temuan** nama venue (`ICCE`, `EMBC`, `COMPSAC`, `IEEE Access`, dll.), **`0` temuan** nama alat/agen AI (`claude`, `gemini`, `gpt`, `codex`, `antigravity`, `ghostex`, `/tmp/claude-1000`), **`0` temuan** identitas penulis (`avip`, `vipkas`, `okayama`, `/Author`), dan **`0` klaim kebaruan baru**. |

---

## 3. Temuan Bernomor (`0` Kritis, `0` Mayor, `5` Minor Non-Pemblokir)

### m1 — [Minor] Tajuk kolom `"of which on positives / negatives (%)"` di laporan Markdown baseline berpotensi salah tafsir sebagai komposisi 100%

- **Lokasi:** [`experiments/scripts/wp6a_shared_variant_baseline_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_shared_variant_baseline_v1.py#L439-L450) dan [`experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg.md#L16-L23).
- **Bukti:** Pada baris `JPT, L=4096`, tabel mencetak `Disagree Z vs c≥1 (pooled %) = 14.50 (1,479/10,200)` diikuti kolom `of which on positives / negatives (%) = 16.67 / 14.04`. Secara numerik di kode (baris 353–354), kedua persentase itu adalah **laju ketidaksesuaian bersyarat di dalam masing-masing kelas**: `n_disagree_pos / n_pos = 300 / 1.800 = 16,67%` dan `n_disagree_neg / n_neg = 1.179 / 8.400 = 14,04%` (rata-rata tertimbangnya = `14,50%`), bukan pecahan komposisi dari `1.479` ketidaksesuaian (`20,28% / 79,72%`). Kata *"of which"* dalam bahasa Inggris biasanya berarti pembagian dari jumlah sebelumnya. Angka di JSON (`pooled_pct_pos`, `pooled_pct_neg`), CSV, maupun T2 tidak terdampak.
- **Usulan:** Tidak perlu menjalankan ulang WP6a hanya untuk tajuk `.md`. Saat mengutip angka ini di teks naskah (atau bila skrip direvisi kelak), tulis secara eksplisit sebagai *"disagreement rate on positive / negative pairs (%)"*.

---

### m2 — [Minor] Margin lebar T2 terhadap `\textwidth` IEEEtran sangat tipis (`6,85 pt` / `1,33%`) sebelum kompilasi TeX

- **Lokasi:** [`scripts/figures/generate_c1_tables_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v4.py#L1091-L1120) dan [`experiments/results/c1_tables_v4_2026-12-07/T2.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/T2.tex#L4-L11).
- **Bukti:** Penjumlahan ulang per kolom pada `7,0 pt` (`\scriptsize` IEEEtran 10 pt) + `2 × 3,0 pt × 9 = 54,0 pt` `\tabcolsep` menghasilkan `508,67 pt` dengan `LiberationSerif-Regular.ttf` dan `508,0 pt` dengan `NimbusRoman-Regular.otf` (metrik Times `ptm` bawaan `IEEEtran.cls`). Terhadap lebar cetak dua kolom `7,16 in = 515,52 pt` (dicetak dibulatkan `<= 516`), sisa ruang hanya **`6,85–7,5 pt` (`1,3–1,5%`)**. Estimasi `est_width_pt()` mengukur string teks biasa (belum menghitung spasi relasi mode matematika pada `$c_i \ge 1$` maupun metrik `\tau` CM math), serta `\begin{tabular}{lcccccccr}` belum memakai `@{}` di tepi kiri/kanan (memakan `6,0 pt` ruang luar).
- **Usulan:** Estimasi `508,7 pt` masuk akal untuk font Times IEEEtran sehingga tidak memblokir penerimaan v4, namun **wajib diverifikasi saat kompilasi TeX akhir** (daftar cek WP6 §5 #2). Bila muncul *overfull hbox* beberapa pt, tambahkan `@{}` di kedua tepi (`@{}` menghemat `6,0 pt`) atau turunkan `\tabcolsep` khusus T2 menjadi `2.5pt` (menghemat `9,0 pt`).

---

### m3 — [Minor] Kotak *Cloud* F1 masih menulis *"uploaded once by the KH"* (belum diselaraskan dengan WP6 M1)

- **Lokasi:** [`scripts/figures/generate_c1_figures_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v4.py#L390) dan [`figures/C1_Architecture_Threat_Model_v4_2026-12-07.png`](file:///home/vipkas/Documents/doctoral/figures/C1_Architecture_Threat_Model_v4_2026-12-07.png).
- **Bukti:** Brief WP6a memang tidak memasukkan temuan WP6 M1 (hanya M4, M6, M7, M8 dan minor tabel/gambar), sehingga kotak *Cloud* di F1 hanya mengganti `"RS"` → `"KH"` menjadi *"Stores ⟦**x**_i⟧, ⟦|**x**_i|⟧ uploaded once by the KH; evaluates at depth 1"*. Sementara itu, kotak *Key-holder hospital (KH)* menulis *"Holds sk and its own records **x**_i"* dan F4 mengevaluasi skenario utama *"attacker DB = 1 hospital of 3"*. Dalam review WP6 M1(c), pengulas mengusulkan teks *"uploaded once by the hospitals (under the KH public key)"* apabila naskah menjelaskan rekam berasal dari $M = 3$ RS.
- **Usulan:** Bukan cacat terhadap brief WP6a (tidak memblokir `TERIMA`). Putuskan bersamaan dengan revisi naskah WP6b (penanganan M1) apakah kalimat kotak *Cloud* di F1 perlu disesuaikan pada pembaruan gambar berikutnya agar 100% sinkron dengan §III naskah.

---

### m4 — [Minor] Higiene internal non-naskah: kunci JSON `"Paillier RS per-query small steps"` dan direktori `/tmp/tmp*` sisa uji *tamper* v2

- **Lokasi:** [`scripts/figures/generate_c1_tables_v4.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v4.py#L783), [`experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py#L34), dan [`experiments/scripts/wp6a_internal_code_tamper_v2.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp6a_internal_code_tamper_v2.py#L94-L107).
- **Bukti:**
  1. Pada `c1_tables_numbers.json`, sel catatan T3 masih memakai kunci kolom `"Paillier RS per-query small steps"` (bukan teks naskah; berkas `T3.tex` dan `T3.md` sudah bersih dari `"RS"`).
  2. Pada `wp6a_internal_code_tamper_v2.py:94`, setiap eksekusi memanggil `tempfile.mkdtemp()` 3 kali untuk uji *end-to-end* tanpa menghapusnya pada blok `finally`, sehingga menyisakan 3 direktori kecil (`/tmp/tmp*/T1.md`) di `/tmp` setiap kali skrip dijalankan.
- **Usulan:** Non-pemblokir; ganti dengan `with tempfile.TemporaryDirectory() as out:` dan samakan kunci JSON ke `"Paillier hospital per-query small steps"` bila skrip diperbarui pada versi mendatang. *(Catatan: temuan REV30 `m3`/`m4` terkait laporan bertanggal WP5c/Paillier sudah dihormati dengan tidak menulis ulang berkas historis, sesuai brief WP6a butir B.6.)*

---

### m5 — [Minor] Beberapa variabel skalar tunggal tetap tegak (*text mode*) di catatan `.tex`, dan sub-superskrip `P` pada `r^{n_P}` di F3 berukuran `4,61 pt`

- **Lokasi:** [`experiments/results/c1_tables_v4_2026-12-07/T1.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/T1.tex#L24), [`T2.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/T2.tex#L25), [`T3.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/T3.tex#L48), [`T4.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/T4.tex#L63), [`C1_figure_captions.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v4_2026-12-07/C1_figure_captions.tex#L2-L4), dan [`figures/C1_Cost_per_Query_vs_N_v4_2026-12-07.svg`](file:///home/vipkas/Documents/doctoral/figures/C1_Cost_per_Query_vs_N_v4_2026-12-07.svg).
- **Bukti:**
  1. Seluruh `36/36` vektor (`\mathbf{q}`, `\mathbf{x}_i`) di `.tex` dan seluruh vektor di SVG F1 sudah tebal dengan benar (dan skalar $q_j, c_i, Z_i$ tetap tak tebal). Namun beberapa simbol skalar lepas di catatan `.tex` masih tercetak dalam *text mode* (warisan v3), misalnya `first M of the R = 64` (T1), `both t (1032193, 65537)` (T2), `at N = all records`, `N $\times$ mean`, `power a:` (T3), `2 L $\times$ 2 t`, `bad t`, `L out of range` (T4), serta `the k check values`, `panel length L`, `records N scanned` (captions).
  2. Pada F3 SVG, seluruh teks dasar adalah `8,0 pt` (`≥ 8 pt`), sub/superskrip tingkat-1 `5,76 pt`, dan subskrip-dalam-superskrip `P` pada `r^{n_P}` adalah `4,61 pt` (`0,72 × 0,8 × 8 pt`, wajar untuk indeks tingkat-2 namun paling kecil secara fisik; terbaca bersih pada PNG 300 dpi).
- **Usulan:** Kosmetik non-pemblokir; dapat dibiarkan untuk v4 dan diperhalus hanya bila generator dinaikkan ke v5.

---

## 4. Tabel Sampel Audit Angka Independen (`73` Item Terverifikasi Eksak)

### 4.1 Sampel Baseline WP6a (`B01–B18`, `18/18` Cocok Eksak ke CSV/JSON & TSV *Seed-0* Mentah)

Sumber verifikasi independen: [`wp6a_shared_variant_baseline_runs_SYNTHETIC_spikein_REAL_bg.csv`](file:///home/vipkas/Documents/doctoral/experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/wp6a_shared_variant_baseline_runs_SYNTHETIC_spikein_REAL_bg.csv), [`wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg.json`](file:///home/vipkas/Documents/doctoral/experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg.json), dan 6 berkas TSV pasangan *seed-0* di `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/`.

| ID | Konfigurasi, Tier, $L$ & Metrik | Hitung Ulang Independen (CSV / TSV Mentah) | Keluaran WP6a `.md` / JSON | Status |
|---|---|---|---|---|
| **B01** | Primary · JPT L=4096 · AUC $c_i$ (20 seed) | `0.749471 [0.722222, 0.768188]` | `0.749 [0.722, 0.768]` | Cocok |
| **B02** | Primary · JPT L=8192 · AUC $c_i$ (20 seed) | `0.668519 [0.646296, 0.710450]` | `0.669 [0.646, 0.710]` | Cocok |
| **B03** | Primary · EAS L=4096 · AUC $c_i$ (20 seed) | `0.875357 [0.855956, 0.895065]` | `0.875 [0.856, 0.895]` | Cocok |
| **B04** | Primary · ALL L=4096 · AUC $c_i$ (20 seed) | `0.888396 [0.880452, 0.910216]` | `0.888 [0.880, 0.910]` | Cocok |
| **B05** | Primary · ALL L=8192 · AUC $c_i$ (20 seed) | `0.875477 [0.865884, 0.896608]` | `0.875 [0.866, 0.897]` | Cocok |
| **B06** | Primary · JPT L=4096 · $c \ge 1$ TPR / FPR | `0.9000 [0.8889, 0.9389]` / `0.4952 [0.4810, 0.5143]` | `0.90 [0.89, 0.94]` / `0.50 [0.48, 0.51]` | Cocok |
| **B07** | Primary · JPT L=8192 · $c \ge 1$ TPR / FPR | `0.9556 [0.9333, 0.9778]` / `0.7179 [0.6946, 0.7310]` | `0.96 [0.93, 0.98]` / `0.72 [0.69, 0.73]` | Cocok |
| **B08** | Primary · EAS L=4096 · $c \ge 1$ TPR / FPR | `0.8222 [0.7778, 0.8667]` / `0.0787 [0.0734, 0.0914]` | `0.82 [0.78, 0.87]` / `0.08 [0.07, 0.09]` | Cocok |
| **B09** | Primary · ALL L=4096 · $c \ge 1$ TPR / FPR | `0.8222 [0.8000, 0.8667]` / `0.0517 [0.0442, 0.0581]` | `0.82 [0.80, 0.87]` / `0.05 [0.04, 0.06]` | Cocok |
| **B10** | Primary · JPT L=8192 · $c \ge 2$ TPR / FPR | `0.7111 [0.6667, 0.7778]` / `0.4286 [0.4095, 0.4435]` | `0.71 [0.67, 0.78]` / `0.43 [0.41, 0.44]` | Cocok |
| **B11** | Primary · ALL L=8192 · $c \ge 2$ TPR / FPR | `0.2000 [0.1778, 0.2278]` / `0.0236 [0.0203, 0.0260]` | `0.20 [0.18, 0.23]` / `0.02 [0.02, 0.03]` | Cocok |
| **B12** | Primary · JPT L=4096 · Disagree $Z$ vs $c \ge 1$ | `1,479 / 10,200 = 14.5000%` (`n_Z1_c0 = 0`; pos `300/1800 = 16.67%`, neg `1179/8400 = 14.04%`) | `14.50 (1,479/10,200)` · `16.67 / 14.04` | Cocok |
| **B13** | Primary · JPT L=8192 · Disagree $Z$ vs $c \ge 1$ | `2,856 / 10,200 = 28.0000%` (`n_Z1_c0 = 0`; pos `448/1800 = 24.89%`, neg `2408/8400 = 28.67%`) | `28.00 (2,856/10,200)` · `24.89 / 28.67` | Cocok |
| **B14** | Primary · EAS L=4096 · Disagree $Z$ vs $c \ge 1$ | `426 / 50,600 = 0.8419%` (`n_Z1_c0 = 0`; pos `124/1800 = 6.89%`, neg `302/48800 = 0.62%`) | `0.84 (426/50,600)` · `6.89 / 0.62` | Cocok |
| **B15** | Primary · ALL L=8192 · Disagree $Z$ vs $c \ge 1$ | `4,683 / 251,700 = 1.8605%` (`n_Z1_c0 = 0`; pos `96/1800 = 5.33%`, neg `4587/249900 = 1.84%`) | `1.86 (4,683/251,700)` · `5.33 / 1.84` | Cocok |
| **B16** | Primary · JPT L=4096 · *Seed-0* TSV mentah | `pairs=510, τ=1/124, AUC_c=0.764921, TP=84/90, FP=236/420, dis=128, Z1c0=0` | Baris CSV `seed=0` identik eksak | Cocok |
| **B17** | Primary · ALL L=8192 · *Seed-0* TSV mentah | `pairs=12580, τ=1/59, AUC_c=0.854805, TP=74/90, FP=1340/12490, dis=402, Z1c0=0` | Baris CSV `seed=0` identik eksak | Cocok |
| **B18** | Primary · ALL L=8192 · $\Delta\text{AUC}(c - J)$ | Per-seed median `-0.008728 [-0.010, -0.007]`; `|med_c - med_J| = 0.009570` (`0.010` dibulatkan) | `-0.009 [-0.010, -0.007]`; T2 `within 0.010` | Cocok |

### 4.2 Sampel Sel Tabel T1–T4, `T2-baseline`, dan `BFV-headroom` v4 (`T01–T35`, `35/35` Cocok Eksak)

Seluruh `35` sel dihitung ulang secara mandiri langsung dari sumber mentah (`wp1b_carrier_REAL.json`, `wp4a_{auc,tau}_runs_*.csv`, `wp6a_*_runs_*.csv`, `wp4_bfv_*_idle_2026-12-07/{.json,_timing.csv}`, `wp4_bfv_*_strict_2026-12-06.json`, `wp4b_paillier_*_idle_2026-12-07/*.json`).

| ID | Tabel · Baris · Kolom (v4) | Hitung Ulang Independen dari Sumber Mentah | Keluaran v4 | Status |
|---|---|---|---|---|
| **T01** | T1 · JPT, L=4096 · $\|\mathbf{x}_i\|$ median [min, max] | `wp1b`: `61 [36, 93]` | `61 [36, 93]` | Cocok |
| **T02** | T1 · EAS, L=8192 · N kept / N | `wp1b`: `504 / 504` | `504 / 504` | Cocok |
| **T03** | T1 · ALL, L=4096 · Empty records dropped | `wp1b`: `26` | `26` | Cocok |
| **T04** | T1 · ALL, L=8192 · $\|\mathbf{x}_i\|$ median [min, max] | `wp1b`: `12 [1, 53]` | `12 [1, 53]` | Cocok |
| **T05** | T1 · ALL, L=8192 · Split calib / test (seed 0) | `wp4a`: `1,244 / 1,259` | `1,244 / 1,259` | Cocok |
| **T06** | T2 · JPT, L=8192 · AUC Jaccard | `wp4a_auc`: `0.6747 [0.6561, 0.7031]` | `0.675 [0.656, 0.703]` | Cocok |
| **T07** | T2 · EAS, L=4096 · AUC Hamming | `wp4a_auc`: `0.4792 [0.4239, 0.5142]` | `0.479 [0.424, 0.514]` | Cocok |
| **T08** | T2 · ALL, L=4096 · AUC Norm only | `wp4a_auc`: `0.6311 [0.5681, 0.6798]` | `0.631 [0.568, 0.680]` | Cocok |
| **T09** | T2 · ALL, L=8192 · $\tau$ (Youden) | `wp4a_tau`: `0.0169 [0.0143, 0.0202] (0.0125–0.0323; 18)` | `0.0169 [0.0143, 0.0202] (0.0125–0.0323; 18)` | Cocok |
| **T10** | T2 · JPT, L=4096 · $c_i \ge 1$: TPR / FPR *(baru)* | `wp6a_csv`: `0.9000 / 0.4952` | `0.90 / 0.50` | Cocok |
| **T11** | T2 · JPT, L=8192 · $c_i \ge 1$: TPR / FPR *(baru)* | `wp6a_csv`: `0.9556 / 0.7179` | `0.96 / 0.72` | Cocok |
| **T12** | T2 · EAS, L=4096 · $c_i \ge 1$: TPR / FPR *(baru)* | `wp6a_csv`: `0.8222 / 0.0787` | `0.82 / 0.08` | Cocok |
| **T13** | T2 · EAS, L=8192 · $c_i \ge 1$: TPR / FPR *(baru)* | `wp6a_csv`: `0.8333 / 0.1400` | `0.83 / 0.14` | Cocok |
| **T14** | T2 · ALL, L=4096 · $c_i \ge 1$: TPR / FPR *(baru)* | `wp6a_csv`: `0.8222 / 0.0517` | `0.82 / 0.05` | Cocok |
| **T15** | T2 · ALL, L=8192 · $c_i \ge 1$: TPR / FPR *(baru)* | `wp6a_csv`: `0.8444 / 0.0866` | `0.84 / 0.09` | Cocok |
| **T16** | T2 · Total · BFV mismatches / evaluations | `bfv_idle`: `0 / 292,440` | `0 / 292,440` | Cocok |
| **T17** | `T2-baseline` · ALL, L=8192 · `AUC_c` *(baru)* | `wp6a_csv`: `0.8755 [0.8659, 0.8966]` | `0.875 [0.866, 0.897]` | Cocok |
| **T18** | `T2-baseline` · ALL, L=8192 · disagreement pooled % *(baru)* | `wp6a_csv`: `4,683 / 251,700 = 1.8605%` | `1.86%` | Cocok |
| **T19** | `BFV-headroom` · `t=1032193` · $Z_i$ edge 500 *(baru)* | `bfv_idle` (12 cek): min `8` (ALL L=8192 `516/1547`), max `12` | `8–12 bits` | Cocok |
| **T20** | `BFV-headroom` · `t=1032193` · $Z_i$ spike-in *(baru)* | `bfv_idle` (6 cek): min `13` (ALL L=8192 `1/59`), max `16` | `13–16 bits` | Cocok |
| **T21** | T3A · Binary check $k=3$ (cloud) · BFV L=4096 | `bfv_timing`: `[77.246, 77.110, 77.163]` ms | `77.1–77.2` ms | Cocok |
| **T22** | T3A · Eval/record (cloud / hospital) · BFV L=8192 | `bfv_timing`: `[24.040, 23.883, 23.843]` ms | `23.8–24.0` ms | Cocok |
| **T23** | T3A · Eval/record (cloud / hospital) · Paillier L=4096 | `pai_idle`: `[0.631, 0.251, 0.163]` ms | `0.16–0.63` ms | Cocok |
| **T24** | T3A · Query $r^{n_{\mathrm{P}}}$ offline · Paillier L=8192 | `pai_idle`: `[208.23, 209.88, 208.67]` s | `208.2–209.9` s | Cocok |
| **T25** | T3A · Stored/record (cloud / hospital) · BFV L=8192 | `bfv_idle`: `526,022 B / 1024 = 513.69 KiB` | `513.7 KiB` | Cocok |
| **T26** | T3B · JPT, L=4096 ($N=104$) · BFV + decryption | `2.5284 s` (`N × mean`) | `2.53` s | Cocok |
| **T27** | T3B · EAS, L=8192 ($N=504$) · BFV + decryption | `12.4495 s` (`N × mean`) | `12.45` s | Cocok |
| **T28** | T3B · ALL, L=8192 ($N=2503$) · BFV online | `59.7795 s` (`N × mean`) | `59.78` s | Cocok |
| **T29** | T3B · EAS, L=8192 ($N=504$) · Paillier online | `0.255757 s` (`N × mean`) | `0.256` s | Cocok |
| **T30** | T3B · ALL, L=8192 ($N=2503$) · Paillier total | `291.4686 s` (`N × mean`) | `291.5` s | Cocok |
| **T31** | T4A · 1s in slots $j \ge L$ ($L=4096$) · refused | `bfv_idle`: `18 / 18` | `18 / 18` | Cocok |
| **T32** | T4B · Locked $\tau$, $t=1032193$ · accepted | `bfv_idle guard2_table`: `26` | `26 accepted` | Cocok |
| **T33** | T4B · Edge vectors 500 · reps | `bfv_idle`: `960` | `960` | Cocok |
| **T34** | T4C · JPT, L=8192, $\tau=1/143$ · released TPR | `bfv_strict`: `38 / 90 = 0.4222` | `0.42` | Cocok |
| **T35** | T4C · EAS, L=4096, $\tau=1/47$ · Queries refused | `bfv_strict`: `10 / 10` | `10 / 10` | Cocok |

### 4.3 Sampel Titik Gambar F1–F4 v4 (`F01–F20`, `20/20` Cocok Eksak & Identik dengan v3)

| ID | Gambar & Titik (`c1_figures_numbers.json`) | Hitung Ulang Independen dari Sumber Mentah | Keluaran v4 | Status |
|---|---|---|---|---|
| **F01** | F1 · `k binary checks` | `bfv_idle args.k_checks = 3` | `3` | Cocok |
| **F02** | F1 · `w_max` | `bfv_idle args.w_max = 500` | `500` | Cocok |
| **F03** | F2a · `AUC jaccard JPT L=4096 median` | `wp4a_auc`: `0.749920635` | `0.749920635` | Cocok |
| **F04** | F2a · `AUC neg_hamming EAS L=8192 q1` | `wp4a_auc`: `0.430777550` | `0.430777550` | Cocok |
| **F05** | F2a · `AUC norm_only ALL L=4096 q3` | `wp4a_auc`: `0.679795635` | `0.679795635` | Cocok |
| **F06** | F2a · `AUC jaccard ALL L=8192 max` | `wp4a_auc`: `0.949711111` | `0.949711111` | Cocok |
| **F07** | F2b · `Youden point JPT L=4096 seed 0` | `wp4a_tau`: `[0.309523810, 0.688888889]` | `[0.309523810, 0.688888889]` | Cocok |
| **F08** | F2b · `Youden point EAS L=4096 seed 7` | `wp4a_tau`: `[0.077868852, 0.711111111]` | `[0.077868852, 0.711111111]` | Cocok |
| **F09** | F2b · `Youden point ALL L=8192 seed 19` | `wp4a_tau`: `[0.056845476, 0.844444444]` | `[0.056845476, 0.844444444]` | Cocok |
| **F10** | F3 · `bfv_on_dec JPT L=4096 N=51 (test)` | `bfv_timing`: `1.290974 s` | `1.290974 s` | Cocok |
| **F11** | F3 · `bfv_on_dec ALL L=8192 N=2503 (tier)` | `bfv_timing`: `61.326359 s` | `61.326359 s` | Cocok |
| **F12** | F3 · `pai_on EAS L=4096 N=253 (test)` | `pai_idle`: `0.094861 s` | `0.094861 s` | Cocok |
| **F13** | F3 · `pai_on_dec ALL L=4096 N=1245 (test)` | `pai_idle`: `9.267743 s` | `9.267743 s` | Cocok |
| **F14** | F3 · `pai_total JPT L=8192 N=104 (tier)` | `pai_idle`: `211.820635 s` | `211.820635 s` | Cocok |
| **F15** | F3 · `pai_total ALL L=8192 N=2503 (tier)` | `pai_idle`: `291.468588 s` | `291.468588 s` | Cocok |
| **F16** | F4 · `ones_proven JPT L=4096 1RS noncase_REAL` | `leak1_summary`: `0.0%` | `0.0` | Cocok |
| **F17** | F4 · `ones_proven EAS L=4096 1RS case_SYNTHETIC` | `leak1_summary`: `1.45%` | `1.45` | Cocok |
| **F18** | F4 · `ones_proven ALL L=4096 1RS case_SYNTHETIC` | `leak1_summary`: `76.69%` | `76.69` | Cocok |
| **F19** | F4 · `ones_proven ALL L=8192 full noncase_REAL` | `leak1_summary`: `80.22%` | `80.22` | Cocok |
| **F20** | F4 · `zeros_poly ALL L=4096 1RS noncase_REAL` | `leak1_summary`: `99.89%` | `99.89` | Cocok |

---

## 5. Ringkasan Reprodusibilitas SHA-256 & Uji *Tamper* Independen

### 5.1 Dua Run Independen (`runA` & `runB` ke Direktori *Scratch* vs Repo)

| Berkas Keluaran v4 | SHA-256 (16 hex awal) | `runA == runB == repo` |
|---|---|---|
| `T1.tex` / `T1.md` | `754257748520581a` / `22c814e4bad6b1a5` | **IDENTIK** |
| `T2.tex` / `T2.md` | `5e5dd03355b7a8c5` / `6a596250e8bbe8ee` | **IDENTIK** |
| `T3.tex` / `T3.md` | `dc14c55fb5d00896` / `5adce57959d62267` | **IDENTIK** |
| `T4.tex` / `T4.md` | `37b307a51bd6827b` / `838181194f1260b3` | **IDENTIK** |
| `C1_figure_captions.tex` / `.md` | `75fa6aeacaa75ede` / `e721d389c3f46328` | **IDENTIK** |
| `c1_tables_numbers.json` | `cfdc4eb4f7013caf` | **IDENTIK** |
| `c1_figures_numbers.json` | `3ae370b72114173b` (repo) | **IDENTIK 100%** pascanormalisasi 4 path `--fig-dir` |
| `C1_Architecture_Threat_Model_v4_2026-12-07.{svg,pdf,png}` | `1a1d1c99…` / `256042be…` / `5aa742f9…` | **IDENTIK (3/3)** |
| `C1_Retrieval_AUC_Youden_v4_2026-12-07.{svg,pdf,png}` | `4ad003fb…` / `9662b3fc…` / `36ebe008…` | **IDENTIK (3/3)** |
| `C1_Cost_per_Query_vs_N_v4_2026-12-07.{svg,pdf,png}` | `9a66eb7b…` / `54c78b93…` / `2c2c50ef…` | **IDENTIK (3/3)** |
| `C1_Keyholder_Leakage_v4_2026-12-07.{svg,pdf,png}` | `05aa3396…` / `9f690d19…` / `424204e7…` | **IDENTIK (3/3)** |

### 5.2 Matriks Uji *Tamper* Independen (Seluruhnya pada Salinan Sementara)

| Uji | Perubahan Tunggal pada Salinan Sementara | Skrip yang Diuji | Kode Keluar | Pesan Kegagalan |
|---|---|---|---|---|
| **A** | +`0.001` pada `AUC_jaccard.median` JPT L=4096 di `wp6a` JSON | `generate_c1_tables_v4.py` | **`1`** | `CHECK FAILED: WP6a Jaccard AUC JPT 4096` |
| **B** | +`1.0 ms` pada 1 sel `bfv_timing.csv` | `generate_c1_tables_v4.py` | **`1`** | `BFV timing CSV differs from the BFV JSON in 1 of 936 values` |
| **C** | +`0.01` pada 1 baris `wp4a_auc_runs.csv` | `generate_c1_tables_v4.py` | **`1`** | `CHECK FAILED: AUC CSV vs JSON mean JPT 4096 jaccard` |
| **D** | +`0.5 ms` pada `rs_online_per_pair_ms.mean` di `paillier` JSON | `generate_c1_tables_v4.py` | **`1`** | `CHECK FAILED: Paillier N x mean JPT_L4096 N=51 online_ms` |
| **E1** | Injeksi `% injected RS` pada salinan `T2.tex` | `wp6a_internal_code_tamper_v2.py` | **`1`** | `39 / 40 checks as expected` |
| **E2** | Ubah 1 string uji negatif (`"see WP4 v4"` → teks bersih) | `wp6a_internal_code_tamper_v2.py` | **`1`** | `39 / 40 checks as expected` |
| **F** | Injeksi `RS` pada field `environment.cpu` BFV JSON | `generate_c1_tables_v4.py` | **`1`** | `non-English abbreviation ['RS'] in manuscript text` |
| **G** | Injeksi `RS` pada judul F1 (memori) | `generate_c1_figures_v4.py` | **`1`** | `non-English abbreviation ['RS']` (`0` berkas ditulis) |
| **H** | Ubah `display` 1 sel pada salinan v4 `c1_tables_numbers.json` | `wp6a_c1_numbers_diff_v3_v4_v1.py` | **`1`** | `RESULT: 1 unexpected difference(s)` |
