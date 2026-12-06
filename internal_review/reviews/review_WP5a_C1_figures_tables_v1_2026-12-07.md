# Review Independen (REV29) — WP5a: Gambar F1–F4 dan Tabel T1–T4 Naskah C1

- **Tanggal review:** 2026-12-07
- **Reviewer:** Thread review Antigravity (Gemini 4 Neon XHigh, independen, *read-only* kecuali berkas laporan ini; penulis WP5a adalah thread Claude lain)
- **Brief acuan:** [`research_management/task_specs/REV29_review_WP5a.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/REV29_review_WP5a.md), [`research_management/task_specs/WP5a_C1_figures_tables.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/WP5a_C1_figures_tables.md), [`research_management/reports/C1_WP5_plan_v1_2026-12-06.md`](file:///home/vipkas/Documents/doctoral/research_management/reports/C1_WP5_plan_v1_2026-12-06.md)
- **Objek yang direview:**
  - Generator: [`scripts/figures/generate_c1_tables_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py) (SHA-256 `db54cf22e5ce1406…`), [`scripts/figures/generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py) (SHA-256 `4dc21d1ab938c5c4…`)
  - Gambar (SVG, PDF, PNG): [`figures/C1_Architecture_Threat_Model_v1_2026-12-06.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Architecture_Threat_Model_v1_2026-12-06.png), [`figures/C1_Retrieval_AUC_Youden_v1_2026-12-06.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Retrieval_AUC_Youden_v1_2026-12-06.png), [`figures/C1_Cost_per_Query_vs_N_v1_2026-12-06.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Cost_per_Query_vs_N_v1_2026-12-06.png), [`figures/C1_Keyholder_Leakage_v1_2026-12-06.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Keyholder_Leakage_v1_2026-12-06.png)
  - Tabel, caption, dan provenance: [`experiments/results/c1_tables_v1_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/) (`T1..T4.{md,tex}`, `c1_tables_numbers.json`, `c1_figures_numbers.json`, `C1_figure_captions.{md,tex}`, `process_log/26..31_*.txt`)
  - Log proses PNG: [`experiments/figures/process_log_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-06/) (`26..31_wp5a_c1_*.png`)
- **Sumber data terkunci (sudah diterima reviewer):** WP1b (`wp1b_carrier_REAL_2026-12-01`), WP4a v2 (`wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06`), WP4 v4 & strict (`wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06`), WP4b-A v2 (`wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06`), LEAK1 v2 (`leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06`).
- **Kepatuhan lingkungan & CPU:** Seluruh eksekusi ulang dan uji *tamper* dijalankan dengan `OMP_NUM_THREADS=1 nice -n 19` ke direktori sementara di luar repositori (`--out-dir`, `--fig-dir`, `--tables-dir`). Tidak ada berkas repo yang diubah selain laporan ini; tidak ada paket dipasang; tidak ada benchmark/commit/push.

---

## 1. Putusan

**PUTUSAN: `TERIMA DENGAN REVISI`** *(0 Kritis, 4 Mayor [`M1–M4`], 6 Minor [`m1–m6`])*

Ringkasan penilaian:
1. **Integritas data dan reprodusibilitas sangat kuat (0 Kritis):** Seluruh **239/239 sel** pada `c1_tables_numbers.json` dan **321/321 angka** pada `c1_figures_numbers.json` cocok eksak (`< 1e-12`) dengan berkas sumber JSON/CSV terkunci; seluruh **312/312** `mean_ms` pada CSV timing BFV cocok dengan JSON WP4 v4; geometri SVG (kurva F3, tinggi batang F4) cocok `< 0,005 pt`; seluruh 8 keterangan tabel/gambar memuat label **`REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in`**; tidak ada nama venue, nama alat/agen AI pada keluaran, klaim novelty terlarang, angka sintetis lama, maupun frasa *"threshold agreed by hospitals"*. Eksekusi ulang menghasilkan **23/24 berkas dengan SHA-256 identik byte-for-byte** (berkas ke-24 `c1_figures_numbers.json` identik 100% setelah menormalkan path `--fig-dir`).
2. **Alasan revisi sebelum dipakai di WP5b (4 Mayor):** Ditemukan 4 cacat nyata yang langsung memengaruhi kompilasi/cetak LaTeX `IEEEtran`, ketepatan model ancaman F1, serta kejujuran visual dan notasi F3/T3:
   - **`M1`:** `T4.tex` dibungkus `\begin{table}` (1 kolom, 3,5 in) dengan sel `l` tak terbungkus 229 karakter (baris 35) yang meluap jauh melewati margin halaman.
   - **`M2`:** Karakter literal `<` dan `>` berada di mode teks LaTeX pada `T1.tex` dan `T4.tex` (tercetak sebagai `¡` dan `¿` pada pengkodean OT1 default `IEEEtran`), disertai `c\_i` dan `$\llbracket$q$\rrbracket$` terpotong.
   - **`M3`:** F1 menyebut seluruh pihak `"semi-honest parties"` (bertentangan dengan cek biner terhadap klinisi jahat), menghilangkan `τ = a/b`, `⟦|q|⟧`, dan keputusan terima/tolak dari pandangan Cloud, serta menulis `∑_j ⟦q_j⟧` yang mengesankan enkripsi per lokus ala Paillier.
   - **`M4`:** Kolisi simbol `N` ganda pada F3 & T3 (jumlah rekam $N$ vs modulus Paillier $N$ pada $r^N$), garis F3 menyambung titik lintas tier tanpa label tier sehingga kurva `Paillier online` tampak turun saat $N$ naik ($104 \to 253$), serta legenda F3 menghilangkan kata `single-use`.
3. Seluruh perbaikan bersifat ringan pada kedua skrip generator (tidak memerlukan eksperimen atau benchmark baru).

---

## 2. Daftar Temuan

### Temuan Kritis
*(Tidak ada temuan kritis.)*

---

### Temuan Mayor (`M1–M4`)

#### **M1 [MAYOR] — `T4.tex` meluap parah pada tata letak 1 kolom IEEE (`\begin{table}`, sel `l` 229 karakter tak terbungkus)**
- **Lokasi:** [`experiments/results/c1_tables_v1_2026-12-06/T4.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T4.tex#L3-L58) (khususnya L3, L27, L35, L36, L41–L58); [`scripts/figures/generate_c1_tables_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py#L609-L613) dan [L735–L736](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py#L735-L736).
- **Bukti:**
  - `generate_c1_tables_v1.py:735` memilih `wide = any(len(p["cols"]) > 5 for p in parts)`, yang bernilai `False` untuk T4 (Part A = 4 kolom, Part B = 3 kolom, Part C = 5 kolom), sehingga menulis `\begin{table}[t]` (lebar 1 kolom IEEE = 3,5 in = 252 pt) dengan `\footnotesize` (8 pt).
  - Pada `T4.tex:35`, kolom pertama (`l`, tidak pernah mematahkan baris) berisi string **229 karakter** (`Negative controls (0/1 (t = 1032193), 0/1 (t = 65537), 1/1034 (t = 1032193), 1/67 (t = 65537), 2/4 (t = 1032193), 2/4 (t = 65537), 3/2 (t = 1032193), 3/2 (t = 65537), 33/100 (t = 65537), 33/98 (t = 65537), 517/1549 (t = 1032193))`; total baris 242 karakter ≈ 970 pt ≈ 13,5 in). Baris ini akan meluap ~4× lebar kolom dan bahkan melewati lebar kertas US Letter (8,5 in).
  - `T4.tex:36` (94 karakter) dan Part C (`llrrr`, 5 kolom berisi `1/59 (Youden seed 0; Youden median)` serta tajuk `Queries refused (strict)`, `Released TPR (strict)`) juga melebihi 3,5 in.
  - *(Catatan terkait pada `T2.tex:13–18`: 8 kolom dengan 158–160 karakter/baris di `\begin{table*}` pada `\scriptsize` sangat ketat terhadap lebar 7,16 in dan berisiko Overfull `\hbox` bila tajuk tidak dipatahkan 2 baris).*
- **Usulan perbaikan:** Pindahkan rincian 11 nilai $\tau$ kontrol negatif ke catatan kaki T4 (di sel cukup tulis `Negative controls (non-reduced, out-of-range, wrap-around)`), gunakan `\begin{table*}[t]` untuk `T4.tex` (atau kolom `p{...}` + tajuk 2 baris bila sengaja 1 kolom), serta persingkat/patahkan tajuk kolom `T2.tex` saat integrasi WP5b.

#### **M2 [MAYOR] — Karakter `<` dan `>` literal di mode teks LaTeX pada `T1.tex` dan `T4.tex` (tercetak `¡` / `¿` pada OT1 `IEEEtran`) serta token matematika terpotong**
- **Lokasi:** [`T1.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T1.tex#L13-L22) (L13–18, L22); [`T4.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T4.tex#L43-L61) (L43, L61); [`C1_figure_captions.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/C1_figure_captions.tex#L3-L9) (L3, L9); [`generate_c1_tables_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py#L696-L700).
- **Bukti:**
  - `T1.tex:13–18`: `EAS\_AF (folded) < 0.01`, `AF (folded) < 0.01`; `T1.tex:22`: `folded MAF < 0.01`.
  - `T4.tex:43, 61`: `a$\cdot w_{\min}$ > b`.
  - Pada kelas `IEEEtran` default (pengkodean font **OT1** tanpa `\usepackage[T1]{fontenc}`), karakter ASCII `<` dan `>` di luar mode matematika tercetak sebagai glif **`¡`** dan **`¿`** (`AF (folded) ¡ 0.01`, `a·w_min ¿ b`).
  - Selain itu, karena `c_i`, `w_max`, `⟦q⟧`, dan `⌊b/a⌋` tidak tercakup di `TEX_MATH`, keluaran memuat `c\_i` pada `C1_figure_captions.tex:3, 9`, `w\_max` pada `T1.tex:22`, serta pemotongan mode matematika `$\llbracket$q$\rrbracket$` dan `$\lfloor$b/a$\rfloor$` pada `T4.tex:61` (membuat huruf variabel tegak dan spasi rusak). Juga `T4.tex:17` memakai `\mathbb{Z}_t`, tetapi komentar tajuk `T4.tex:2` belum mencantumkan `\usepackage{amssymb}`.
- **Usulan perbaikan:** Lengkapi `TEX_MATH` pada `generate_c1_tables_v1.py` untuk `<`, `>`, `c_i`, `w_max`, `⟦q⟧`, dan ekspresi di dalam `⌊…⌋` (atau bungkus ekspresi matematika utuh); tambahkan `amssymb` pada komentar dependensi paket `T4.tex`.

#### **M3 [MAYOR] — Ketidaktepatan model ancaman dan alur SIMD pada F1 dibanding desain WP4 v4 dan LEAK1 v2**
- **Lokasi:** [`figures/C1_Architecture_Threat_Model_v1_2026-12-06.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Architecture_Threat_Model_v1_2026-12-06.png); [`scripts/figures/generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L364-L401); [`C1_figure_captions.md`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/C1_figure_captions.md#L5).
- **Bukti (sumber vs keluaran):**
  1. **Kontradiksi *"semi-honest parties"* vs klinisi jahat:** Judul kotak F1 tertulis `Who sees what (C1, semi-honest parties)` (dan caption F1: `what each semi-honest party sees`). Namun langkah (2)–(4) serta baris `Assumptions` (`the binary-check coins are drawn after ⟦q⟧ by a party that does not collude with the clinician`) secara khusus mempertahankan terhadap **klinisi jahat pada nilai `q`** (`WP4 v4` §6 & §10; `LEAK1 v2` §4:209: cloud & RS semi-honest, sedangkan nilai kueri klinisi diverifikasi terhadap $q_j \notin \{0,1\}$ dan $|q| \notin [1, 500]$, bukan bentuk ciphertext/IND-CPA$^D$).
  2. **Pandangan Cloud kurang lengkap:** F1 menulis `Cloud: ciphertexts only (⟦q⟧, ⟦x_i⟧, ⟦|x_i|⟧, ⟦γ⟧, ⟦Z_i⟧) and public parameters`. Sumber [`LEAK1 v2` §4 (L206)](file:///home/vipkas/Documents/doctoral/experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v2_2026-12-06.md#L206) dan [`WP4b-A v2` §7 (L170)](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06.md#L170) menyatakan Cloud juga melihat **`τ = a/b` dalam plaintext** (dikirim langsung di langkah 1 F1!), **`⟦|q|⟧`** (dihitung Cloud di langkah 2), $k = 3$ ciphertext **`⟦γ_1⟧..⟦γ_3⟧`** (bukan tunggal `⟦γ⟧` — `wp4_bfv_singlekey_openfhe_v4.py:457–465`), **keputusan terima/tolak kebijakan** (apakah langkah 5 dieksekusi), dan **jumlah kueri**.
  3. **Notasi SIMD langkah (2) dan cakupan `c_i` pada RS:** Langkah (2) menulis `⟦|q|⟧ = ∑_j ⟦q_j⟧`, yang secara notasi mengesankan $L$ ciphertext terpisah `⟦q_j⟧` (model Paillier), padahal di BFV `⟦q⟧` adalah **1 ciphertext SIMD terkemas** (256,8 KiB) dan `⟦|q|⟧` diperoleh via penjumlahan slot (12 rotasi + *row-swap*). Selain itu belum ada panah balik terima/tolak (dan visibilitas $\tau$ di RS) antara langkah (4) dan (5), dan baris `Key-holder RS:` (`Z_i for every record, hence c_i = ⟨q, x_i⟩ and |q| exactly`) perlu menegaskan bahwa di C1 `|q|` juga didekripsi langsung di langkah (4) dan `c_i` pulih eksak untuk rekam yang `|x_i|`-nya diketahui RS (rekam miliknya sendiri dalam skenario multi-RS Fig. 4).
- **Usulan perbaikan:** Ubah judul kotak menjadi `Who sees what (C1; semi-honest cloud & RS, clinician query values checked)`; lengkapi baris `Cloud:` dengan `⟦|q|⟧`, `⟦γ_1..k⟧`, per-query `τ = a/b`, keputusan terima/tolak, dan jumlah kueri; ganti `∑_j ⟦q_j⟧` menjadi `slot-sum(⟦q⟧)` serta tulis $k = 3$ ciphertext `⟦γ_1..k⟧`; tambahkan panah tipis `accept / refuse` dari RS ke Cloud antara (4) dan (5) dan perjelas cakupan `c_i` untuk rekam yang dimiliki RS.

#### **M4 [MAYOR] — Kolisi simbol `N` ganda ($N$ rekam vs $r^N$ Paillier), garis lintas tier yang tampak non-monoton di F3, dan absennya label "single-use" pada legenda F3**
- **Lokasi:** [`figures/C1_Cost_per_Query_vs_N_v1_2026-12-06.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Cost_per_Query_vs_N_v1_2026-12-06.png); [`scripts/figures/generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L481-L528); [`T3.md`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T3.md#L11-L35) (L11, L16, L22, L24, L35) & [`T3.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T3.tex#L17-L46); [`C1_figure_captions.md`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/C1_figure_captions.md#L9).
- **Bukti:**
  1. **Kolisi simbol `N` (`CLAUDE.md` §3A):** Di `F3`, sumbu-x berlabel `records scanned per query, N`, sedangkan legenda tepat di bawahnya menulis `Paillier online (r^N precomputed)`. Di `T3` Part B, tajuk berbunyi `N = all records of the tier (s, N × mean)`, kolom 2 bernama `N` (`104..2,503`), dan kolom 7 bernama `Paillier r^N single-use`. Simbol `N` dipakai sekaligus untuk jumlah rekam dan modulus RSA 3072-bit Paillier.
  2. **Kesan visual penurunan biaya terhadap $N$ pada F3:** Kurva `Paillier online` menyambung lurus `JPT` ($N=104$: `0,1001 s` / `0,1865 s`) ke `EAS` ($N=253$: `0,0942 s` / `0,1614 s`) sehingga garis **menurun** saat $N$ naik 2,4×, tanpa penanda/label tier (`JPT`, `EAS`, `ALL`) di dalam grafik. Penyebabnya adalah turunnya median $|x_i|$ antar tier (`61/125` $\to$ `15/31`), bukan perbaikan skalabilitas terhadap $N$. Meskipun caption menyebut *"lines join points of different tiers"*, menyambung titik lintas kohort tanpa penanda tier di grafik tetap menyesatkan secara visual.
  3. **Legenda F3 tanpa kata "single-use":** Legenda F3 hanya menulis `Paillier online (r^N precomputed)` (tanpa `single-use`), sehingga pembaca yang memindai figur dapat mengira faktor $r^N$ cukup diprakomputasi sekali untuk semua kueri.
- **Usulan perbaikan:** Bedakan simbol modulus Paillier menjadi $N_{\mathrm{P}}$ ($r^{N_{\mathrm{P}}}$) pada F3, T3, dan caption (definisikan di catatan); di F3, tambahkan label/pemisah vertikal tier (`JPT`, `EAS`, `ALL`) dan sambungkan garis Paillier hanya *di dalam* tier yang sama (pasangan `test → full`: `51→104`, `253→504`, `1245/1258→2478/2503`), tidak melintasi batas tier; ubah legenda F3 menjadi `Paillier online (single-use r^{N_P} precomputed)`.

---

### Temuan Minor (`m1–m6`)

#### **m1 [MINOR] — Inversi penyebut pada rentang persentase caption F3 (`2.4–2.7%` vs `2.3–2.7%`)**
- **Lokasi:** [`scripts/figures/generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L586-L607); [`C1_figure_captions.md`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/C1_figure_captions.md#L9).
- **Bukti:** Baris 587 menghitung `v["bfv_on_dec"] / v["bfv_on"] - 1` = `2,396%–2,726%` (`2.4–2.7%`), yakni tambahan biaya dekripsi **di atas** `BFV online`. Namun caption baris 606–607 menyatakan `BFV online alone is 2.4-2.7% below the BFV curve shown`, yang penyebut benarnya adalah `1 - v["bfv_on"] / v["bfv_on_dec"]` = `2,340%–2,653%` → **`2.3–2.7%`**.
- **Usulan perbaikan:** Ganti rumus menjadi `1 - v["bfv_on"] / v["bfv_on_dec"]` (`2.3–2.7%`) atau ubah frasa caption menjadi `Key-holder decryption adds 2.4–2.7% to BFV online time.`

#### **m2 [MINOR] — Keterbacaan hitam-putih penanda median Hamming di F2(a) dan penumpukan titik di F2(b)**
- **Lokasi:** [`figures/C1_Retrieval_AUC_Youden_v1_2026-12-06.png`](file:///home/vipkas/Documents/doctoral/figures/C1_Retrieval_AUC_Youden_v1_2026-12-06.png); [`generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L422-L431) & [L453–L461](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L453-L461).
- **Bukti:** Di F2(a), seri `Hamming (score −d_H)` menggambar kotak IQR berisian putih (`width = 4,4 pt`, `sw = 0,6`) lalu menumpuk penanda median kotak putih hampir selebar kotak IQR (`width = 4,5 pt`, `sw = 0,6`), sehingga penanda persegi menyatu dengan dinding kotak IQR dan hanya tampak seperti dua garis tipis horizontal. Di F2(b), 80 titik `EAS` dan `ALL` menumpuk padat pada `FPR ∈ [0,02, 0,15]`, sehingga `L=4096` vs `L=8192` sulit dibedakan per titik.
- **Usulan perbaikan:** Beri isian abu sangat muda (`#EAEAEA`) pada kotak IQR F2(a) atau gunakan penanda berbeda (mis. silang `×` / garis median tebal + persegi lebih jelas) untuk Hamming; untuk F2(b), pertimbangkan memperkecil radius penanda atau menambahkan penanda median+IQR per tier×L.

#### **m3 [MINOR] — Guard konsistensi BFV tidak mengecek `mean_ms` terhadap `bfv_json`, dan teks kondisi mesin F3 *hard-coded* untuk re-ukur *idle***
- **Lokasi:** [`generate_c1_tables_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py#L237-L243) & [L542–L548](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py#L542-L548); [`generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L609-L610); [`T3.md:36`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T3.md#L36) & [`T3.tex:46`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T3.tex#L46).
- **Bukti:**
  1. Uji tamper `G4` (§5): memanipulasi `server_eval_per_pair_ms.mean_ms` dari `22,672` menjadi `99,999` pada salinan CSV timing BFV (dengan `median_ms` tetap, *same run*) tetap lolos dengan `rc = 0` dan mencetak `"bfv_median_formula_vs_json": "checked"`, padahal seluruh angka BFV di T3/F3 memakai `mean_ms` dan `bfv_json` menyimpan `configs[*].timing_ms[op].mean` (312/312 cocok di repo saat ini).
  2. Caption F3 (`generate_c1_figures_v1.py:609–610`) menulis secara *hard-coded* `"separate runs ... powersave governor, with different swap and memory state ... to be re-measured"` tanpa membaca JSON, sehingga akan keliru jika generator dijalankan ulang dengan data re-ukur mesin *idle* (brief WP5a #5). Di `T3` note, daftar Python mentah `[0.0, 0.0]`, `[11.4, 11.5]`, `[0.79, 2.04]` juga tercetak apa adanya.
- **Usulan perbaikan:** Tambahkan validasi `mean_ms` CSV vs `bfv_json["configs"][*].timing_ms[op].mean` saat `same_run == True`; format rentang memori/swap secara rapi (`0.0→0.0`, `11.4–11.5`); buat kalimat kondisi mesin di F3/T3 dinamis membaca JSON kedua run (dan beri flag bila kedua run berasal dari sesi *idle* yang sama).

#### **m4 [MINOR] — Metadata PDF/PNG `Author: avip` berisiko melanggar anonimitas *double-blind***
- **Lokasi:** [`generate_c1_figures_v1.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L260) & [L284](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v1.py#L284); keempat berkas `figures/C1_*_v1_2026-12-06.{pdf,png}`.
- **Bukti:** `pdfinfo` pada keempat PDF menampilkan `Author: avip` (begitu pula metadata PNG). Kandidat venue 6 halaman (COMPSAC 2027, `CLAUDE.md §7 2026-12-06`) menerapkan **double-blind review**.
- **Usulan perbaikan:** Kosongkan field `Author` pada metadata PDF/PNG figur manuskrip (atau jadikan anonim sebagai *default* saat membuat figur naskah C1).

#### **m5 [MINOR] — Kerapian notasi minor (`log2 q`, `Youden J`, tanda hubung caption, provenans JSON, operasi mikro Paillier T3A)**
- **Lokasi:** [`T3.md:35`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T3.md#L35) (`log2 q = 120`); [`T2.md:17`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/T2.md#L17) (`objective Youden J` vs `J ≥ a/b`); [`C1_figure_captions.tex:3,5,7`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/C1_figure_captions.tex#L3-L7) (`Figs. 2-4`, `(-$d_H$)`, `N x the mean`, `2.4-2.7\%`); [`c1_tables_numbers.json`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/c1_tables_numbers.json) (entri `Test TPR`/`Test FPR` T2 menulis `key: "same filter; ..."` bukan filter lengkap); [`generate_c1_tables_v1.py:355`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v1.py#L355) (hanya mencetak `real_carriers` `L4096` tanpa `need()` persamaan dengan `L8192`, meski di data saat ini keduanya identik). Juga T3 Part A tidak mencantumkan 3 operasi kecil per kueri Paillier (`rs_gcd_check_ms` + `rs_norm_invert_ms` + `rs_norm_pow_a_primary_ms` = `0,100–0,102 ms` total) yang ikut masuk rumus Part B (tercatat di JSON, berdampak `0,1%` dari `100 ms`).
- **Usulan perbaikan:** Gunakan `log2 q_mod = 120` (`CLAUDE.md §3A`), tulis `Youden index` di T2 note, pakai en-dash `--` / minus matematika `$-d_H$` / `$\times$` di `C1_figure_captions.tex`, tulis filter mandiri pada `key` JSON T2, tambahkan `need()` untuk kesamaan `real_carriers` L4096/L8192, dan sebutkan singkat ~0,10 ms overhead per kueri RS pada catatan T3.

#### **m6 [MINOR] — Kebersihan log proses (`28`, `31`) dan penanggalan lintas tengah malam (`29–31`)**
- **Lokasi:** [`experiments/results/c1_tables_v1_2026-12-06/process_log/{28,31}_c1_rerun_hash_compare.txt`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v1_2026-12-06/process_log/31_c1_rerun_hash_compare.txt#L2); [`experiments/figures/process_log_2026-12-06/{28..31}_wp5a_*.png`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-06/31_wp5a_c1_rerun_hash_compare_v1_2026-12-07.png).
- **Bukti:** Baris perintah pada log/PNG `28` dan `31` memuat path sementara shell `/tmp/claude-1000/s/913363582417/scratchpad/c1_hash.sh` (bukan path repo maupun berkas naskah; serupa REV28b N3). Selain itu, PNG `29–31` bertanggal `2026-12-07` di dalam folder `process_log_2026-12-06/` karena sesi melewati tengah malam (23:59 → 00:02 JST), dan PNG `28` menyimpan run gagal pertama (`exit code 1`) sebelum perbaikan `FixedDatePDF`.
- **Usulan perbaikan:** Aman untuk arsip proses internal; jangan menyalin PNG `28`/`31` mentah ke materi eksternal/Sensei.

---

## 3. Audit Kecocokan Angka

### 3.1 Ringkasan Verifikasi Penuh & Pemeriksaan Khusus
Selain penarikan sampel acak, reviewer memverifikasi **100% seluruh angka** secara terprogram langsung dari berkas JSON/CSV sumber terkunci:
- **Provenance SHA-256:** 10/10 SHA-256 berkas masukan dan 2/2 SHA-256 skrip pada `c1_tables_numbers.json` dan `c1_figures_numbers.json` cocok 100% dengan berkas di repositori.
- **Tabel (`c1_tables_numbers.json`):** **239/239 sel** (T1: 46, T2: 44, T3A: 48, T3B: 42, T3 note: 1, T4A: 17, T4B: 8, T4C: 33) cocok eksak (`< 1e-12`) dengan sumber; **232/232** string tampilan di `T1..T4.md` cocok dengan JSON (`0` hilang). Metode kuartil `statistics.quantiles(..., method="inclusive")` cocok `0 diff` terhadap `numpy.percentile(..., [25, 50, 75])`.
- **Gambar (`c1_figures_numbers.json` + geometri SVG):** **321/321 angka** (F1: 2, F2a: 90, F2b: 120, F3: 60, F4: 49) cocok eksak (`< 1e-12`) dengan sumber. Koordinat polyline SVG F3 cocok hingga `0,0049 pt` dan koordinat puncak batang SVG F4 cocok hingga `0,0044 pt`.
- **Basis seragam `N × mean` (catatan N1 REV28b):** Terverifikasi pada T3 Part B dan F3. Baik BFV (dari `mean_ms` CSV timing WP4 v4; diverifikasi `312/312` identik dengan `bfv_json`) maupun Paillier (dari `timing_ms.*.mean` JSON WP4b-A v2; cocok dengan `v2_report.configs[*].per_query_v2[*].*_N_x_mean`) memakai satu basis `N × mean`. Penjumlahan tak dibulatkan `(Paillier + decryption) + (Paillier r^N single-use) == Paillier total` eksak pada 6/6 baris (mis. `ALL L=8192 N=2503`: `18,905 + 272,260 = 291,165 s` → `291,2 s`). *(Catatan: angka BFV T3B berbeda ~0,01–0,19 s dari angka `N × median` pada MD WP4 v4 / WP4b-A v2 justru karena T3B/F3 konsisten memakai `N × mean` untuk BFV dan Paillier).*
- **Mismatch BFV & Paillier:** BFV **`0 / 292,440`** (JPT 4096: `4,590`, JPT 8192: `4,590`, EAS 4096: `22,770`, EAS 8192: `22,770`, ALL 4096: `124,500`, ALL 8192: `113,220` — cocok dengan `raw_files.pairs.data_rows = 292,440`); Paillier **`0 / 264,880`** vs plaintext dan **`0`** vs BFV.
- **LEAK1 v2 (F4):** Seluruh 30 baris `_summary.csv` memiliki `c_ilp__ones_d0_proven == 0` (dijaga keras oleh `tables.need(...)` di `generate_c1_figures_v1.py:538`); `c_i` dan `|q|` pulih eksak pada `1,500 / 1,500` serangan; `DB 1 RS` (`1RS(H1,H2,H3)`) menjadi batang utama (abu solid: JPT `0%`, EAS `0%` non-kasus / `1,45%` kasus L=4096 / `0%` L=8192, ALL `68,24%` & `57,52%` non-kasus / `76,69%` & `58,82%` kasus) dan `DB penuh` (`full`) ditandai jelas sebagai `upper bound only` (arsir diagonal).
- **Mode ketat (T4 Part C):** Seluruh 11 baris `Youden seed 0` dan `Youden median` (`t = 1032193`) membaca `released_refusal_as_no_match.TP` dan `policy_queries[*].accepted_by_tau` langsung dari `…_v4_strict_2026-12-06.json` (`10/10` ditolak dan `Released TPR = 0.00` pada 10 baris; `JPT L=8192 τ=1/143` menolak `5/10` dengan `Released TPR = 38/90 = 0.42`).

### 3.2 Tabel Sampel Acak 30 Sel dari `c1_tables_numbers.json` (`seed = 20261207`, terstratifikasi T1–T4C)

| ID | Idx | Tabel & Baris | Kolom | Nilai Sumber Independen (JSON/CSV) | Nilai Keluaran JSON / Tampilan MD–TeX | Status |
|---|---:|---|---|---|---|---|
| **TC01** | 6 | T1 · JPT, L=4096 | Split calib / test (seed 0) | `wp4a.json`: `calib=52, test=52` | `[52, 52]` / `52 / 52` | Cocok |
| **TC02** | 9 | T1 · JPT, L=8192 | N kept / N | `wp1b.json`: `N_after=104, N_before=104` | `[104, 104]` / `104 / 104` | Cocok |
| **TC03** | 21 | T1 · EAS, L=8192 | Tier | `wp1b.json`: key `EAS` di `params.tier_rule` | `EAS` / `EAS` | Cocok |
| **TC04** | 41 | T1 · ALL, L=8192 | Split calib / test (seed 0) | `wp4a.json`: `calib=1244, test=1259` | `[1244, 1259]` / `1,244 / 1,259` | Cocok |
| **TC05** | 44 | T1 · note | seeds / cases | `wp4a.json`: `seeds=20, n_cases_per_split=10` | `[20, 10]` / `20 seeds, 10+10 cases` | Cocok |
| **TC06** | 47 | T2 · JPT, L=4096 | AUC Hamming | `wp4a_auc_runs.csv` (20 seed): med `0.473743`, Q1 `0.425688`, Q3 `0.522831` | `0.473743 [0.425688, 0.522831]` / `0.474 [0.426, 0.523]` | Cocok |
| **TC07** | 51 | T2 · JPT, L=4096 | Test FPR | `wp4a_tau_runs.csv` (20 seed): med `0.373810`, Q1 `0.252381`, Q3 `0.480357` | `0.373810 [0.252381, 0.480357]` / `0.37 [0.25, 0.48]` | Cocok |
| **TC08** | 65 | T2 · EAS, L=4096 | Test FPR | `wp4a_tau_runs.csv` (20 seed): med `0.073975`, Q1 `0.071824`, Q3 `0.078381` | `0.073975 [0.071824, 0.078381]` / `0.07 [0.07, 0.08]` | Cocok |
| **TC09** | 84 | T2 · ALL, L=8192 | τ Youden med [IQR] (range; distinct) | `wp4a_tau_runs.csv`: med `0.016949` [`0.014342, 0.020208`] (`0.0125–0.032258`; `18`) | sama eksak / `0.0169 [0.0143, 0.0202] (0.0125–0.0323; 18)` | Cocok |
| **TC10** | 87 | T2 · ALL, L=8192 | BFV mismatches / evals | `bfv_v4.json` (2 t, 9 τ × 12,580): `0 / 113,220` | `[0, 113220]` / `0 / 113,220` | Cocok |
| **TC11** | 89 | T2 · note | Paillier mismatches | `paillier_v2.json`: `mismatch_plain=0, mismatch_bfv=0, evals=264880` | `[0, 0, 264880]` / `0 / 264,880` | Cocok |
| **TC12** | 90 | T3A · Key generation | BFV L=4096 (ms) | `bfv_v4_timing.csv` (sum 4 keygen means): `[37.987, 37.815, 37.627]` | `[37.987, 37.815, 37.627]` / `37.6–38.0` | Cocok |
| **TC13** | 101 | T3A · Query r^N offline | Paillier L=8192 (s) | `paillier_v2.json` (`clin_query_encrypt_offline_rN_ms.mean/1000`): `[208.6807, 208.9576, 208.5330]` | sama eksak / `208.5–209.0` | Cocok |
| **TC14** | 106 | T3A · Binary check k=3 | BFV L=4096 (ms) | `bfv_v4_timing.csv` (`policy_binary_check_k_total_ms.mean_ms`): `[77.375, 77.03, 76.969]` | `[77.375, 77.03, 76.969]` / `77.0–77.4` | Cocok |
| **TC15** | 116 | T3A · Eval per record | Paillier L=4096 (ms) | `paillier_v2.json` (`rs_online_per_pair_ms.mean`): `[0.6335, 0.2396, 0.1616]` | `[0.6335, 0.2396, 0.1616]` / `0.16–0.63` | Cocok |
| **TC16** | 132 | T3A · Reply per record | Paillier L=4096 | `paillier_v2.json` (`sizes.response_bytes_per_record`): `768` | `768` / `768 B` | Cocok |
| **TC17** | 135 | T3A · Stored per record | BFV L=8192 | `bfv_v4.json` (`sizes.ct_per_patient_bytes`): `526,022 B` (`513.693 KiB`) | `526022` / `513.7 KiB` | Cocok |
| **TC18** | 146 | T3B · JPT, L=8192 (N=104) | BFV online (s) | `bfv_v4_timing.csv` (`N×mean`): `(100.653 + 104×23.985)/1000 = 2.595093 s` | `2.595093` / `2.60` | Cocok |
| **TC19** | 150 | T3B · JPT, L=8192 (N=104) | Paillier r^N single-use (s) | `paillier_v2.json` (`N×mean`): `(208680.6734 + 104×25.4936)/1000 = 211.332008 s` | `211.332008` / `211.3` | Cocok |
| **TC20** | 151 | T3B · JPT, L=8192 (N=104) | Paillier total, no precomp (s) | `paillier_v2.json` (`N×mean`): `0.186455 + 0.757640 + 211.332008 = 212.276103 s` | `212.276103` / `212.3` | Cocok |
| **TC21** | 163 | T3B · EAS, L=8192 (N=504) | Paillier + decryption (s) | `paillier_v2.json` (`N×mean`): `0.255264 + 3.668717 = 3.923981 s` | `3.923981` / `3.92` | Cocok |
| **TC22** | 165 | T3B · EAS, L=8192 (N=504) | Paillier total, no precomp (s) | `paillier_v2.json` (`N×mean`): `3.923981 + 221.808848 = 225.732829 s` | `225.732829` / `225.7` | Cocok |
| **TC23** | 187 | T4A · 1s unused reserved | refused | `bfv_v4.json` (12 config × 3 rep): `36 / 36` | `[36, 36]` / `36 / 36` | Cocok |
| **TC24** | 188 | T4A · 1s unused reserved | reason | `bfv_v4.json` (`binary_check_failed` in `reasons`): `36 / 36` | `[36, 36]` / `36 / 36` | Cocok |
| **TC25** | 197 | T4A · selftests | rejected | `bfv_v4.json` (`selftests[*].rejected`): `17 / 17` | `[17, 17]` / `17 / 17` | Cocok |
| **TC26** | 203 | T4B · negative controls | rejected | `bfv_v4.json` (`guard2_table[REJECT].ok==False`): `11` | `11` / `11 rejected` | Cocok |
| **TC27** | 205 | T4B · edge vectors | exact | `bfv_v4.json` (`boundary[*].Z_match, bit_match`): `[960, 960]` | `[960, 960]` / `Z exact 960, bit exact 960` | Cocok |
| **TC28** | 222 | T4C · EAS, L=4096, τ=1/47 | refused (strict) | `bfv_v4_strict.json` (`accepted_by_tau['1/47']==False`): `10 / 10` | `[10, 10]` / `10 / 10` | Cocok |
| **TC29** | 231 | T4C · ALL, L=4096, τ=1/33 | refused (strict) | `bfv_v4_strict.json` (`accepted_by_tau['1/33']==False`): `10 / 10` | `[10, 10]` / `10 / 10` | Cocok |
| **TC30** | 237 | T4C · ALL, L=8192, τ=1/59 | refused (strict) | `bfv_v4_strict.json` (`accepted_by_tau['1/59']==False`): `10 / 10` | `[10, 10]` / `10 / 10` | Cocok |

### 3.3 Tabel Sampel Acak 20 Titik dari `c1_figures_numbers.json` (`seed = 20261207`, terstratifikasi F1–F4)

| ID | Idx | Figur & Item | Nilai Sumber Independen (JSON/CSV) | Nilai di `c1_figures_numbers.json` | Status |
|---|---:|---|---|---|---|
| **FP01** | 0 | F1 · `k binary checks` | `bfv_v4.json` (`args.k_checks`): `3` | `3` | Cocok |
| **FP02** | 37 | F2a · `AUC neg_hamming EAS L=4096 median` | `wp4a_auc_runs.csv` (20 seed): `0.478788706740` | `0.478788706740` | Cocok |
| **FP03** | 39 | F2a · `AUC neg_hamming EAS L=4096 q3` | `wp4a_auc_runs.csv` (20 seed): `0.513506375228` | `0.513506375228` | Cocok |
| **FP04** | 81 | F2a · `AUC jaccard ALL L=8192 max` | `wp4a_auc_runs.csv` (20 seed): `0.949711111111` | `0.949711111111` | Cocok |
| **FP05** | 83 | F2a · `AUC neg_hamming ALL L=8192 q1` | `wp4a_auc_runs.csv` (20 seed): `0.464907695401` | `0.464907695401` | Cocok |
| **FP06** | 85 | F2a · `AUC neg_hamming ALL L=8192 min` | `wp4a_auc_runs.csv` (20 seed): `0.370571555556` | `0.370571555556` | Cocok |
| **FP07** | 98 | F2b · `Youden point JPT L=4096 seed 6` | `wp4a_tau_runs.csv` (`τ=1/115`): `[0.297619047619, 0.755555555556]` | `[0.297619047619, 0.755555555556]` | Cocok |
| **FP08** | 124 | F2b · `Youden point JPT L=8192 seed 12` | `wp4a_tau_runs.csv` (`τ=1/143`): `[0.414285714286, 0.688888888889]` | `[0.414285714286, 0.688888888889]` | Cocok |
| **FP09** | 175 | F2b · `Youden point ALL L=4096 seed 3` | `wp4a_tau_runs.csv` (`τ=1/42`): `[0.049676898223, 0.8]` | `[0.049676898223, 0.8]` | Cocok |
| **FP10** | 176 | F2b · `Youden point ALL L=4096 seed 4` | `wp4a_tau_runs.csv` (`τ=1/35`): `[0.043664245359, 0.888888888889]` | `[0.043664245359, 0.888888888889]` | Cocok |
| **FP11** | 218 | F3 · `bfv_on_dec JPT L=4096 N=104 (tier)` | `bfv_v4_timing.csv` (`N×mean`): `(99.704 + 104×(22.672+0.621))/1000 = 2.522176 s` | `2.522176` | Cocok |
| **FP12** | 252 | F3 · `bfv_on EAS L=8192 N=253 (test)` | `bfv_v4_timing.csv` (`N×mean`): `(100.634 + 253×23.896)/1000 = 6.146322 s` | `6.146322` | Cocok |
| **FP13** | 262 | F3 · `bfv_on ALL L=8192 N=1258 (test)` | `bfv_v4_timing.csv` (`N×mean`): `(100.979 + 1258×23.981)/1000 = 30.269077 s` | `30.269077` | Cocok |
| **FP14** | 265 | F3 · `pai_on_dec ALL L=8192 N=1258 (test)` | `paillier_v2.json` (`N×mean`): `0.371565 + 9.163524 = 9.535088 s` | `9.5350883` | Cocok |
| **FP15** | 271 | F3 · `pai_total ALL L=8192 N=2503 (tier)` | `paillier_v2.json` (`N×mean`): `0.672979 + 18.232353 + 272.259921 = 291.165253 s` | `291.1652527` | Cocok |
| **FP16** | 273 | F4 · `ones_proven_pct JPT L=4096 1RS noncase_REAL` | `leak1_v2_summary.csv`: `0.0%` (`d0=0`) | `0.0` | Cocok |
| **FP17** | 278 | F4 · `ones_proven_pct JPT L=8192 1RS case_SYNTHETIC` | `leak1_v2_summary.csv`: `0.0%` (`d0=0`) | `0.0` | Cocok |
| **FP18** | 282 | F4 · `ones_proven_pct EAS L=4096 1RS case_SYNTHETIC` | `leak1_v2_summary.csv`: `1.45%` (`d0=0`) | `1.45` | Cocok |
| **FP19** | 308 | F4 · `zeros_poly_proven_pct EAS L=4096 full case_SYNTHETIC` | `leak1_v2_summary.csv`: `96.19%` (`d0=0`) | `96.19` | Cocok |
| **FP20** | 311 | F4 · `zeros_poly_proven_pct EAS L=8192 full noncase_REAL` | `leak1_v2_summary.csv`: `90.85%` (`d0=0`) | `90.85` | Cocok |

---

## 4. Ringkasan Audit per Dimensi Pemeriksaan REV29

| # | Dimensi REV29 | Status | Ringkasan Bukti |
|---|---|---|---|
| **1** | Kecocokan angka + cek khusus | **LULUS** | 239/239 sel tabel + 321/321 angka figur cocok eksak (`< 1e-12`); satu basis `N × mean`; BFV mismatch `0/292.440`; LEAK1 `d = 0` = 0 pada 30/30 baris, `1 RS` utama vs `full` batas atas; mode ketat dari JSON strict. |
| **2** | Kejujuran penyajian | **PERLU REVISI (`M4`, `m1`)** | F2 jujur tanpa kurva ROC (`Per-threshold ROC curves were not stored, so curves are not drawn`); label `REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in` ada di semua 8 keterangan; kondisi mesin 2 run terpisah dan batas privasi Paillier dicatat di T3/F3. **Cacat:** F3 menyambung lintas tier tanpa label tier (menampakkan penurunan semu $N=104 \to 253$) dan legenda F3 tanpa `single-use` (`M4`); penyebut persentase `2.4–2.7%` di caption F3 terbalik (`m1`). |
| **3** | F1 model ancaman | **PERLU REVISI (`M3`)** | Nol klaim novelty (offset $Z_i$, rilis 1 bit, hitung ulang $|q|$, cek biner acak, BFV vs HE aditif); asumsi non-kolusi cloud–RS dan koin cek biner hadir. **Cacat:** label `"semi-honest parties"` bertentangan dengan klinisi jahat, Cloud menghilangkan `τ = a/b`, `⟦\|q\|⟧`, dan keputusan terima/tolak, serta notasi `∑_j ⟦q_j⟧` mengesankan enkripsi per lokus (`M3`). |
| **4** | Notasi `CLAUDE.md` §3 & larangan | **PERLU REVISI (`M4`, `m5`)** | 0 nama venue, 0 nama alat/agen AI di keluaran (hanya 1 komentar `CLAUDE.md` di skrip & path `/tmp/claude-1000/...` di log proses internal `28`/`31` [`m6`]), 0 frasa *"threshold agreed by hospitals"*, 0 angka sintetis lama. **Cacat:** kolisi simbol `N` vs `r^N` (`M4`), `log2 q` vs `q_mod` & `Youden J` vs Jaccard `J` (`m5`). |
| **5** | Reprodusibilitas & konsistensi | **LULUS (`m3`)** | 23/24 berkas identik SHA-256 byte-for-byte pada re-run ke scratch; `c1_figures_numbers.json` identik setelah normalisasi `--fig-dir`. 7/8 guard (`G1–G3, G5–G8`) menghentikan generator (`rc = 1`); `G4` menemukan celah `mean_ms` BFV belum dicek terhadap `bfv_json` (`m3`). |
| **6** | Kelayakan cetak | **PERLU REVISI (`M1`, `M2`, `m2`, `m4`)** | Seluruh 4 gambar tepat `7,160 in` (`515,52 pt`, `2148 px @ 300 dpi`), font dasar `8,00 pt` (`5,76 pt` sub/sup), 0 teks terpotong/tumpang tindih; struktur `booktabs` (`\toprule`/`\midrule`/`\bottomrule`) dan keseimbangan `$` & `{}` lulus. **Cacat:** luapan lebar parah `T4.tex` (`M1`), `<`/`>` mode teks OT1 pada `T1.tex`/`T4.tex` + `c\_i` (`M2`), penanda Hamming F2(a) menyatu dengan kotak IQR (`m2`), metadata PDF `Author: avip` (`m4`). |
| **7** | Nama berkas & folder `CLAUDE.md` §5D | **LULUS (`m6`)** | Penempatan folder (`scripts/figures/`, `figures/`, `experiments/results/c1_tables_v1_2026-12-06/`, `experiments/figures/process_log_2026-12-06/`) dan pola nama `<Topic>_v<N>_<YYYY-MM-DD>` sesuai brief WP5a dan `CLAUDE.md` §5B/§5D (catatan kecil penanggalan tengah malam `29–31` dan log `/tmp/claude-1000` di `m6`). |

---

## 5. Audit Reprodusibilitas & Uji Pemeriksaan Konsistensi

### 5.1 Eksekusi Ulang Deterministik (ke direktori sementara di luar repo)
Perintah dijalankan dengan `OMP_NUM_THREADS=1 nice -n 19`:
- `python3 -I scripts/figures/generate_c1_tables_v1.py --out-dir <scratch>/tables`
- `~/.venvs/doctoral-figures/bin/python -I scripts/figures/generate_c1_figures_v1.py --fig-dir <scratch>/figs --tables-dir <scratch>/tables`
- Diulang ke `<scratch>/tables2` dan `<scratch>/figs2`.

Hasil perbandingan SHA-256:
- **Run 1 vs Repo:** **23 / 24 berkas** (`T1..T4.{md,tex}`, `c1_tables_numbers.json`, `C1_figure_captions.{md,tex}`, dan 12 berkas `figures/C1_*_v1_2026-12-06.{svg,pdf,png}`) memiliki **SHA-256 identik 100%**, termasuk keempat PDF Cairo (`FixedDatePDF` dengan `SOURCE_DATE_EPOCH=1796515200`).
- **Berkas ke-24 (`c1_figures_numbers.json`):** Berbeda hanya pada 4 string path `figures.F{1..4}.files` karena argumen `--fig-dir` diarahkan ke folder sementara; setelah menormalkan 4 string path tersebut, objek JSON identik `True` (seluruh 321 angka, hash keluaran, dan caption identik 100%).
- **Run 1 vs Run 2:** Identik dengan pola yang sama (`23/24` SHA-256 sama persis; ke-24 hanya berbeda path `--fig-dir`).

### 5.2 Uji Pemeriksaan Konsistensi (Manipulasi Salinan Sementara)

| Kasus Uji | Manipulasi pada Salinan Sementara | Exit Code | Respons Generator | Penilaian |
|---|---|---:|---|---|
| **G1** | Ubah 1 nilai `AUC` di salinan `wp4a_auc_runs.csv` menjadi `0.999999` | **`1`** | `CHECK FAILED: AUC CSV vs JSON mean JPT 4096 jaccard` | Guard bekerja |
| **G2** | Tambah `+1` pada `configs[0].exactness["1/124"].pairs` di salinan `bfv_v4.json` | **`1`** | `CHECK FAILED: sum of pair x tau evaluations == raw_pairs rows` | Guard bekerja |
| **G3** | Ubah `server_eval_per_pair_ms.median_ms` menjadi `99.999` (folder & stem sama dengan salinan `bfv_v4.json`) | **`1`** | `CHECK FAILED: BFV median formula online JPT 4096 1032193 N=51` | Guard bekerja |
| **G4** | Ubah **hanya** `server_eval_per_pair_ms.mean_ms` menjadi `99.999` (`median_ms` utuh, *same run*) | **`0`** | Tetap selesai & mencetak `bfv_median_formula_vs_json: checked` | **Celah (`m3`)** |
| **G5** | Tambah `+5.0` pada `rs_online_per_pair_ms.mean` di salinan `paillier_v2.json` | **`1`** | `CHECK FAILED: Paillier N x mean JPT_L4096 N=51 online_ms` | Guard bekerja |
| **G6** | Ubah `c_ilp__ones_d0_proven` dari `0` menjadi `1` di salinan `leak1_v2_summary.csv` | **`1`** | `CHECK FAILED: LEAK1: a d = 0 allele counted as proven` | Guard bekerja |
| **G7** | Berikan path input di dalam `_archive/` (`--paillier-json _archive/...`) | **`1`** | `CHECK FAILED: input from _archive refused: ...` | Guard bekerja |
| **G8** | Tambah `+1` pada `exactness["1/124"].bfv.TP` di salinan `bfv_v4_strict.json` | **`1`** | `CHECK FAILED: strict and default BFV counts equal JPT 4096 1/124` | Guard bekerja |
| **G9** | Berikan `--bfv-timing` dari folder terpisah (simulasi re-ukur *idle*) | **`0`** | Jalan sukses; mencatat `bfv_median_formula_vs_json: skipped (timing CSV from another run)` | Opsi override bekerja *(lihat catatan `m3`)* |
