# Cek Ulang (REV29b) — WP5a: Gambar F1–F4 dan Tabel T1–T4 Naskah C1 (PATCH29 / v2)

- **Tanggal cek ulang:** 2026-12-07
- **Reviewer:** Thread review Antigravity (Gemini 4 Neon XHigh, independen, *read-only* kecuali berkas laporan ini)
- **Review acuan:** [`internal_review/reviews/review_WP5a_C1_figures_tables_v1_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/internal_review/reviews/review_WP5a_C1_figures_tables_v1_2026-12-07.md) (REV29, putusan awal: `TERIMA DENGAN REVISI` — 0 Kritis, 4 Mayor [`M1–M4`], 6 Minor [`m1–m6`])
- **Brief perbaikan:** [`research_management/task_specs/PATCH29_WP5a_fixes.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/PATCH29_WP5a_fixes.md)
- **Objek cek ulang (v2):**
  - Generator aktif: [`scripts/figures/generate_c1_tables_v2.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v2.py) (SHA-256 `0fe2b2a2a3258d9f…`), [`scripts/figures/generate_c1_figures_v2.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v2.py) (SHA-256 `0c9d07a4b53532e8…`)
  - Gambar v2 (SVG, PDF, PNG): [`figures/C1_Architecture_Threat_Model_v2_2026-12-07.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Architecture_Threat_Model_v2_2026-12-07.png), [`figures/C1_Retrieval_AUC_Youden_v2_2026-12-07.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Retrieval_AUC_Youden_v2_2026-12-07.png), [`figures/C1_Cost_per_Query_vs_N_v2_2026-12-07.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Cost_per_Query_vs_N_v2_2026-12-07.png), [`figures/C1_Keyholder_Leakage_v2_2026-12-07.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Keyholder_Leakage_v2_2026-12-07.png)
  - Tabel, caption, provenance, dan transkrip v2: [`experiments/results/c1_tables_v2_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/) (`T1..T4.{md,tex}`, `c1_tables_numbers.json`, `c1_figures_numbers.json`, `C1_figure_captions.{md,tex}`, `process_log/32..37_*.txt`, `hashes_run{1,2}.txt`)
  - PNG proses baru: [`experiments/figures/process_log_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-07/) (`32..37_patch29_*.png`)
  - Arsip v1 terverifikasi: [`_archive/scripts/figures/generate_c1_{tables,figures}_v1.py`](file:///home/vipkas/Documents/doctoral/_archive/scripts/figures/), [`_archive/figures/C1_*_v1_2026-12-06.*`](file:///home/vipkas/Documents/doctoral/_archive/figures/), [`_archive/experiments/results/c1_tables_v1_2026-12-06/`](file:///home/vipkas/Documents/doctoral/_archive/experiments/results/c1_tables_v1_2026-12-06/)
- **Kepatuhan CPU & hygiene:** Seluruh re-run dan uji tamper dijalankan dengan `OMP_NUM_THREADS=1 nice -n 19` ke folder sementara di luar repositori. Tidak mengubah berkas lain; tidak commit/push.

---

## 1. Putusan

**PUTUSAN: `TERIMA`** *(0 Kritis, 0 Mayor, 0 Minor pemblokir; 2 catatan kosmetik non-pemblokir [`N1–N2`])*

Ringkasan:
1. **Seluruh temuan REV29 tertutup secara memuaskan:** **4/4 MAYOR (`M1–M4`)** dan **4/6 MINOR (`m1, m3, m4, m5`)** terverifikasi **TERTUTUP PENUH**; **2/6 MINOR (`m2` sebagian pada F2b, `m6` pada log baru)** dinilai **DAPAT DITERIMA** dengan alasan metodologis dan aturan arsip (`CLAUDE.md` §5D.5) yang tepat.
2. **Nol regresi data, geometri, maupun kebersihan:** `321/321` angka figur dan `238/238` sel tabel umum identik 100% terhadap v1 (`3` entri provenans baru ditambahkan); **30/30 sampel acak baru** (`15` sel tabel `RT01–RT15` + `15` titik figur `RF01–RF15`, `seed = 202612072`) cocok eksak dengan berkas sumber JSON/CSV terkunci; geometri 24 segmen per-tier SVG F3 cocok hingga `≤ 0,0050 pt`; `0` pelanggaran LaTeX OT1/underscore/paket; `0` hit string terlarang (`r^N`, nama venue, nama agen AI, `avip`) pada seluruh 22 berkas v2 & log proses baru.
3. **Reprodusibilitas & guard terverifikasi independen:** Re-run ke direktori sementara menghasilkan **23/24 berkas dengan SHA-256 identik byte-for-byte** (`c1_figures_numbers.json` identik 100% pascanormalisasi `--fig-dir`). Uji tamper **`G4`** (`mean_ms` BFV), **`G4b`** (`keygen` `mean_ms`), dan **`G11`** (`real_carriers` antar-`L`) semuanya gagal keras (`exit code 1`), sedangkan uji simulasi mesin *idle* **`G10`** mengonfirmasi teks kondisi mesin T3/F3 berubah dinamis.
4. **Kesiapan lanjut:** Artefak WP5a **v2** siap digunakan langsung sebagai input terkunci untuk penyusunan naskah LaTeX C1 (WP5b).

---

## 2. Tabel Status Temuan REV29 (`M1–M4`, `m1–m6`)

| ID | Tingkat Awal | Status REV29b | Lokasi Perbaikan | Bukti Verifikasi Independen |
|---|---|---|---|---|
| **M1** | MAYOR | **TERTUTUP** | [`T4.tex:4–5, 37, 63`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T4.tex#L4-L63); [`T2.tex:4, 13–20`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T2.tex#L4-L20); [`generate_c1_tables_v2.py:696–760, 886–932`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v2.py#L886-L932) | `T4.tex` memakai `\begin{table*}[t]` (`516 pt`); 11 kontrol negatif dipindahkan ke catatan kaki (`L63`) dan sel `L37` dipersingkat (`Negative controls (non-reduced, wrap-around, out-of-range $\tau$)`). Tajuk kolom T1–T4 dan sel $\tau$ T2 dibungkus 2 baris via nested `tabular[b]`. Estimator lebar metrik `LiberationSerif` memeriksa seluruh bagian terhadap `516 pt`: `T1 = 337,2`, `T2 = 471,9`, `T3 = 377,6 / 298,5`, `T4 = 256,5 / 286,5 / 279,6 pt` (semua `≤ 516 pt`). |
| **M2** | MAYOR | **TERTUTUP** | [`T1.tex:3, 15–20, 24`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T1.tex#L3-L24); [`T4.tex:3, 45, 63`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T4.tex#L3-L63); [`C1_figure_captions.tex:3–9`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/C1_figure_captions.tex#L3-L9); [`generate_c1_tables_v2.py:786–883`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v2.py#L786-L883) | Konverter `TEX_PATTERNS` + guard keras `need(not re.search(r"[<>^]|\\_", plain))` menghilangkan seluruh `<`/`>` mode teks (`$< 0.01$`, `$a \cdot w_{\min} > b$`), mengubah `c\_i` → `$c_i$`, `w\_max` → `$w_{\max} = 500$`, serta menyatukan `$\llbracket q \rrbracket$` dan `$w_{\min} = \lfloor b/a \rfloor + 1$`. Keempat `.tex` mencantumkan `% requires in the preamble: \usepackage{booktabs} \usepackage{amssymb} \usepackage{stmaryrd}`. Audit terprogram atas 5 berkas `.tex`: **0 pelanggaran**. |
| **M3** | MAYOR | **TERTUTUP** | [`C1_Architecture_Threat_Model_v2_2026-12-07.png`](file:///home/vipkas/Documents/doctoral/figures/C1_Architecture_Threat_Model_v2_2026-12-07.png); [`generate_c1_figures_v2.py:355–450`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v2.py#L355-L450); [`C1_figure_captions.md:5`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/C1_figure_captions.md#L5) | Inspeksi visual PNG & kode mengonfirmasi: 3 kotak atas memisahkan model kepercayaan (`Clinician: may send an invalid q (checked)` vs `Cloud` & `RS: semi-honest; does not collude`); kueri ditulis `one packed ciphertext ⟦q⟧`; langkah (2) `slot sum of ⟦q⟧ (rotations)`; langkah (3)–(4) $k = 3$ ciphertext `⟦γ_1⟧, ..., ⟦γ_k⟧` dan `τ = a/b`; panah putus-putus langkah (6) `accept / refuse`; kotak `Who sees what` mencantumkan `⟦\|q\|⟧`, `⟦γ_1⟧..⟦γ_k⟧`, `τ = a/b`, keputusan terima/tolak, jumlah kueri di Cloud, cakupan `c_i` untuk rekam milik RS, serta batasan bahwa cek hanya memeriksa nilai `q`, bukan bentuk ciphertext. Nol klaim novelty. |
| **M4** | MAYOR | **TERTUTUP** | [`C1_Cost_per_Query_vs_N_v2_2026-12-07.png`](file:///home/vipkas/Documents/doctoral/figures/C1_Cost_per_Query_vs_N_v2_2026-12-07.png); [`T3.{md,tex}`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T3.md#L11-L35); [`generate_c1_figures_v2.py:518–574`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v2.py#L518-L574) | Modulus Paillier diganti seragam menjadi $n_{\mathrm{P}}$ ($r^{n_{\mathrm{P}}}$, $n_{\mathrm{P}} \ne N$) di T3, F3, dan caption (**0** kemunculan `r^N` pada seluruh 22 berkas v2). F3 menyambung garis **hanya di dalam satu tier** (terverifikasi 24 segmen 2-titik pada SVG, galat `≤ 0,0050 pt`), menghilangkan penurunan semu $104 \to 253$, memberi label `JPT`, `EAS`, `ALL` di atas setiap pasangan, menambahkan `single-use r^{n_P} precomputed` pada legenda, serta catatan langsung di bawah figur. |
| **m1** | MINOR | **TERTUTUP** | [`generate_c1_figures_v2.py:630–632, 654`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v2.py#L630-L654); [`C1_figure_captions.{md,tex}`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/C1_figure_captions.md#L9) | Kalimat caption F3 diubah menjadi `Key-holder decryption adds 2.4–2.7% to BFV online time`, tepat sesuai rumus `bfv_on_dec / bfv_on - 1 = 2,396%–2,726%`. |
| **m2** | MINOR | **TERTUTUP SEBAGIAN (DITERIMA)** | [`C1_Retrieval_AUC_Youden_v2_2026-12-07.png`](file:///home/vipkas/Documents/doctoral/figures/C1_Retrieval_AUC_Youden_v2_2026-12-07.png); [`generate_c1_figures_v2.py:470–499`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v2.py#L470-L499) | **F2(a) tertutup penuh:** kotak IQR diperlebar (`6,4 pt`) berisian `#EAEAEA` dengan penanda `r = 2,2`, sehingga persegi putih Hamming tampak kontras dan jelas pada cetak hitam-putih. **F2(b):** radius penanda dikecilkan (`1,9 → 1,6 pt`) tanpa menambah *jitter* sintetis agar posisi 120 titik seed tetap eksak. Alasan penulis dapat diterima: mempertahankan koordinat eksak menghindari distorsi data mentah, sementara ringkasan kuantitatif median [IQR] tiap tier×L telah disajikan lengkap pada T2. |
| **m3** | MINOR | **TERTUTUP** | [`generate_c1_tables_v2.py:134–200, 290–315`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v2.py#L134-L200); [`T3.md:36`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T3.md#L36); [`C1_figure_captions.md:9`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/C1_figure_captions.md#L9) | Guard `bfv_timing_csv_vs_json` memeriksa 936 nilai (`312` op × `{n, median_ms, mean_ms}`, termasuk `keygen:*`); uji tamper `G4` dan `G4b` berhenti dengan `rc = 1` (§4). `machine_conditions()` menghitung langsung dari kedua JSON input (`swap_used = 8 / 1,36 GiB` diverifikasi eksak dari `meminfo`: `7,9997 / 1,3614 GiB`), tanpa list Python mentah; uji simulasi *idle* `G10` membuktikan caption F3 berubah dinamis ke `performance / performance` dan menghapus *"to be re-measured"*. |
| **m4** | MINOR | **TERTUTUP** | [`generate_c1_figures_v2.py:264–302`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v2.py#L264-L302); keempat `figures/C1_*_v2_2026-12-07.{pdf,png,svg}` | `pdfinfo`, inspeksi biner PDF (`b"/Author"`, `b"avip"`), metadata PNG (`set(im.text) == {"Title"}`), dan SVG mengonfirmasi **nol** metadata `Author` atau nama orang (siap *double-blind*); diperkuat *self-check* otomatis pada `render()`. |
| **m5** | MINOR | **TERTUTUP** | [`T1–T3.{md,tex}`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/T3.tex#L48); [`C1_figure_captions.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/C1_figure_captions.tex#L3-L7); [`generate_c1_tables_v2.py:426–427, 468–470`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v2.py#L426-L427) | `log2 q_mod = 120`, `Youden index`, en-dash `--`, `$-d_H$`, `$\times$` di `C1_figure_captions.tex`, filter mandiri penuh pada `key` `Test TPR`/`Test FPR` T2 di `c1_tables_numbers.json`, catatan `0.10 ms per query` RS pada T3, dan guard `real_carriers` L4096==L8192 terverifikasi lewat uji tamper `G11` (`rc = 1`). |
| **m6** | MINOR | **TERTUTUP UNTUK LOG BARU (DITERIMA)** | [`experiments/results/c1_tables_v2_2026-12-07/process_log/32..37_*.txt`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v2_2026-12-07/process_log/36_c1_rerun_hash_compare.txt); [`experiments/figures/process_log_2026-12-07/32..37_*.png`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-07/36_patch29_c1_rerun_hash_compare_v1_2026-12-07.png) | Inspeksi teks & visual PNG `32–37`: seluruh 6 log baru tajam, bersih 100% dari `/tmp/claude-1000` maupun nama alat AI, memakai path relatif repo / `$(mktemp -d)`, dan bertanggal konsisten `2026-12-07`. Membiarkan log historis `26–31` utuh sesuai `CLAUDE.md` §5D.5. |

---

## 3. Verifikasi Regresi & Sampel Acak Baru (`30` Item, `seed = 202612072`)

### 3.1 Cek Penuh v2 vs v1 dan Sumber
- **Angka figur (`c1_figures_numbers.json`):** `321 / 321` identik persis dengan v1 (`0` regresi).
- **Sel tabel (`c1_tables_numbers.json`):** `238 / 238` sel umum identik persis dengan v1 (`0` perbedaan nilai); `3` sel provenans baru ditambahkan (`T3 note: machine conditions`, `T3 note: Paillier RS per-query small steps`, `T4B negative: list`) menggantikan `T3 note: machine` (`241` total sel).
- **Geometri & dimensi:** Semua 4 gambar tepat `7,160 in` (`515,52 pt`, `2148 px @ 300 dpi`), font teks normal `≥ 8,00 pt`, `0` teks tumpang tindih/terpotong; 24 segmen polyline per-tier F3 cocok hingga `≤ 0,0050 pt` terhadap JSON.
- **Arsip v1 (`CLAUDE.md` §5D.3):** Skrip, 12 berkas gambar, dan folder tabel v1 seluruhnya dipindahkan rapi ke `_archive/` tanpa penghapusan.

### 3.2 Tabel Sampel Acak Baru: 15 Sel Tabel (`RT01–RT15`) + 15 Titik Figur (`RF01–RF15`)

| ID | Sumber & Item (v2) | Nilai Sumber Independen (JSON/CSV) | Nilai Keluaran v2 | Status |
|---|---|---|---|---|
| **RT01** | T1 · JPT L=4096 · MAF filter | `wp1b.json`: `['A1', 'EAS_AF']` | `['A1', 'EAS_AF']` / `EAS_AF (folded) < 0.01` | Cocok |
| **RT02** | T1 · JPT L=8192 · Empty dropped | `wp1b.json`: `0` | `0` | Cocok |
| **RT03** | T2 · JPT L=4096 · AUC Jaccard | `wp4a_auc.csv`: `0.749921 [0.722341, 0.761098]` | `0.750 [0.722, 0.761]` | Cocok |
| **RT04** | T2 · JPT L=4096 · AUC norm only | `wp4a_auc.csv`: `0.595238 [0.528869, 0.665476]` | `0.595 [0.529, 0.665]` | Cocok |
| **RT05** | T2 · EAS L=8192 · BFV evals | `bfv_v4.json` (both `t`): `0 / 22,770` | `[0, 22770]` / `0 / 22,770` | Cocok |
| **RT06** | T3A · Binary check k=3 · BFV 4096 | `bfv_timing.csv`: `[77.375, 77.03, 76.969]` | `77.0–77.4` ms | Cocok |
| **RT07** | T3A · Decrypt Z_i · BFV 4096 | `bfv_timing.csv`: `[0.621, 0.622, 0.618]` | `0.62` ms | Cocok |
| **RT08** | T3A · Stored/record · BFV 8192 | `bfv_v4.json`: `526,022 B` | `513.7 KiB` | Cocok |
| **RT09** | T3B · JPT L=8192 · Paillier + dec | `pai_v2.json` (`N×mean`): `0.944095 s` | `0.94` s | Cocok |
| **RT10** | T3B · ALL L=4096 · Paillier total | `pai_v2.json` (`N×mean`): `186.121830 s` | `186.1` s | Cocok |
| **RT11** | T3B · ALL L=8192 · Paillier $r^{n_{\mathrm{P}}}$ | `pai_v2.json` (`N×mean`): `272.259921 s` | `272.3` s | Cocok |
| **RT12** | T4A · one `q_j = 2` · refused | `bfv_v4.json` (12×3): `36 / 36` | `[36, 36]` / `36 / 36` | Cocok |
| **RT13** | T4B · locked `t=1032193` · accepted | `bfv_v4.json`: `26` | `26 accepted` | Cocok |
| **RT14** | T4C · JPT L=8192 `τ=1/143` · refused | `bfv_strict.json`: `5 / 10` | `[5, 10]` / `5 / 10` | Cocok |
| **RT15** | T4C · ALL L=4096 `τ=1/32` · refused | `bfv_strict.json`: `10 / 10` | `[10, 10]` / `10 / 10` | Cocok |
| **RF01** | F1 · `k binary checks` | `bfv_v4.json`: `3` | `3` | Cocok |
| **RF02** | F2a · `AUC jaccard JPT L=8192 min` | `wp4a_auc.csv`: `0.621587301587` | `0.621587301587` | Cocok |
| **RF03** | F2a · `AUC neg_hamming JPT L=8192 min` | `wp4a_auc.csv`: `0.329523809524` | `0.329523809524` | Cocok |
| **RF04** | F2a · `AUC jaccard EAS L=8192 q1` | `wp4a_auc.csv`: `0.836174863388` | `0.836174863388` | Cocok |
| **RF05** | F2a · `AUC jaccard ALL L=8192 median` | `wp4a_auc.csv`: `0.885046365626` | `0.885046365626` | Cocok |
| **RF06** | F2b · `Youden EAS L=4096 seed 10` | `wp4a_tau.csv` (`1/47`): `[0.081557, 0.866667]` | `[0.081557, 0.866667]` | Cocok |
| **RF07** | F2b · `Youden EAS L=4096 seed 18` | `wp4a_tau.csv` (`1/49`): `[0.075410, 0.844444]` | `[0.075410, 0.844444]` | Cocok |
| **RF08** | F2b · `Youden EAS L=8192 seed 15` | `wp4a_tau.csv` (`1/72`): `[0.105328, 0.733333]` | `[0.105328, 0.733333]` | Cocok |
| **RF09** | F3 · `bfv_on_dec JPT L=4096 N=104` | `bfv_timing.csv`: `2.522176 s` | `2.522176` | Cocok |
| **RF10** | F3 · `bfv_on_dec ALL L=4096 N=1245` | `bfv_timing.csv`: `29.047850 s` | `29.047850` | Cocok |
| **RF11** | F3 · `bfv_on_dec JPT L=8192 N=104` | `bfv_timing.csv`: `2.659781 s` | `2.659781` | Cocok |
| **RF12** | F3 · `pai_on ALL L=8192 N=1258` | `pai_v2.json`: `0.371565 s` | `0.3715647` | Cocok |
| **RF13** | F4 · `ones_proven JPT L=8192 full REAL` | `leak1_summary.csv`: `0.0%` | `0.0` | Cocok |
| **RF14** | F4 · `zeros_poly ALL L=4096 full REAL` | `leak1_summary.csv`: `99.99%` | `99.99` | Cocok |
| **RF15** | F4 · `zeros_poly ALL L=8192 full SYNTH` | `leak1_summary.csv`: `99.95%` | `99.95` | Cocok |

---

## 4. Reprodusibilitas SHA-256 & Uji Tamper Independen (`G4`, `G4b`, `G10`, `G11`)

1. **Eksekusi ulang ke folder sementara** (`OMP_NUM_THREADS=1 nice -n 19` ke `<scratch>/rev29b_repro/{tables,figs}`):
   - **23 / 24 berkas** (`T1..T4.{md,tex}`, `c1_tables_numbers.json`, `C1_figure_captions.{md,tex}`, dan 12 berkas `figures/C1_*_v2_2026-12-07.{svg,pdf,png}`) memiliki **SHA-256 identik byte-for-byte** dengan berkas di repo.
   - Berkas ke-24 (`c1_figures_numbers.json`) berbeda hanya pada 4 string path `figures.F{1..4}.files` karena `--fig-dir` diarahkan ke folder sementara; identik `True` setelah normalisasi path tersebut.
2. **Uji tamper & perilaku dinamis (pada salinan sementara di luar repo):**

| Uji | Manipulasi | Exit Code | Respons Generator v2 | Hasil |
|---|---|---:|---|---|
| **G4-tables** | Ubah `server_eval_per_pair_ms.mean_ms` → `99.999` (`median_ms` utuh) | **`1`** | `CHECK FAILED: BFV timing CSV differs from the BFV JSON in 1 of 936 values (... CSV 99.999 vs JSON 22.672)` | **LULUS (tertangkap)** |
| **G4-figures** | Sama seperti `G4-tables`, lewat `generate_c1_figures_v2.py` | **`1`** | `CHECK FAILED: BFV timing CSV differs from the BFV JSON in 1 of 936 values (...)` | **LULUS (tertangkap)** |
| **G4b-keygen** | Ubah `keygen:rotation_keys_12_ms.mean_ms` → `123.456` | **`1`** | `CHECK FAILED: BFV timing CSV differs from the BFV JSON in 1 of 936 values (... CSV 123.456 vs JSON 30.69)` | **LULUS (tertangkap)** |
| **G4-override** | Sama seperti `G4-tables` dengan flag eksplisit `--bfv-timing-other-run` | **`0`** | Mencatat `DIFFERENT in 1 of 936 values; timing CSV used as given (--bfv-timing-other-run)` | **LULUS (tercatat jelas)** |
| **G10-idle** | Simulasi swap terpakai `0 GiB`, load `0,15 / 0,20`, governor `performance` pada salinan JSON BFV+Paillier | **`0`** | Caption F3 otomatis berganti ke `performance / performance; swap in use at start 0 / 0 GiB ... Neither run had swap in use above 0.5 GiB or a 1-min load above 1.0` (tanpa *"to be re-measured"*) | **LULUS (dinamis)** |
| **G11-carriers** | Ubah `real_carriers.JPT_L8192` ≠ `JPT_L4096` di salinan `wp4a.json` | **`1`** | `CHECK FAILED: REAL carriers at pool loci equal over L (JPT)` | **LULUS (tertangkap)** |

---

## 5. Catatan Kosmetik Non-Pemblokir (`N1–N2`)

Tidak ada temuan Kritis, Mayor, maupun Minor pemblokir baru. Hanya dua catatan kosmetik sangat ringan untuk referensi di masa depan:
- **`N1` (F3 subskrip tingkat-2):** Pada `C1_Cost_per_Query_vs_N_v2_2026-12-07.svg`, subskrip bersarang `P` di dalam `r^{n_P}` dirender pada `4,61 pt` (`0,72 × 0,80 × 8 pt`, konvensi tipografi sub-subskrip standar; semua teks dasar tetap `8,00 pt` dan tajam pada PNG 300 dpi).
- **`N2` (F1 indeks `γ_j`):** Langkah (5) F1 menulis `all γ_j = 0`, memakai huruf indeks `j` yang juga muncul pada `q_j` di kotak bawah (jelas dari konteks `γ_1, ..., γ_k` pada baris tepat di atasnya; opsional diubah ke `γ_ℓ` bila F1 kelak disunting lagi).
