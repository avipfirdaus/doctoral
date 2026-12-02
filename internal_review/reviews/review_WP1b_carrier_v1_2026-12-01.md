# Review Independen REV17 — Hasil WP1b (Matriks Karier REAL, Panel Tetap, Kelayakan G-m, & Pilot Spike-in)

- **Tanggal review:** 2026-12-01
- **Reviewer:** Antigravity Review Thread (`gemini-4-neon-xhigh`, independen, read-only)
- **Brief acuan:** `research_management/task_specs/WP1b_carrier_matrix_panel.md`
- **Objek yang direview:**
  - Hasil: `experiments/results/wp1b_carrier_REAL_2026-12-01/` (`wp1b_carrier_REAL.md`, `wp1b_carrier_REAL.json`, `gm_feasibility_REAL.md`, `clinvar_gm_per_gene_REAL.csv`, `clinvar_gm_loci_REAL.csv`, `process_log/01–03`, dan `spikein_SYNTHETIC_PILOT/`)
  - Skrip: `experiments/scripts/wp1b_carrier_matrix.py`, `experiments/scripts/wp1b_spikein_pilot.py`, `experiments/scripts/wp1b_spotcheck.py`
  - Data terproses: `data/processed/wp1b_carrier_REAL_2026-12-01/` dan `data/processed/wp1b_spikein_SYNTHETIC_PILOT_2026-12-01/`
  - Pembanding kepatuhan: `internal_review/reviews/review_math_code_v1_2026-11-25.md` (K1, K3, P3, matriks audit 9 kriteria), `experiments/results/maf_external_reference_v2_REAL_2026-11-25/maf_external_reference_v2_REAL.md`, dan `experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md`

---

## 1. Putusan

**PUTUSAN: `TERIMA` untuk seluruh keluaran REAL WP1b dan data kelayakan G-m (tidak perlu regenerasi matriks REAL), dengan 2 temuan `MAYOR` yang wajib ditindaklanjuti pada keputusan G-c/G-m dan spesifikasi WP4/WP4a, serta 4 temuan `MINOR`.**

Ringkasan alasan putusan:
1. **Keluaran REAL WP1b bersih dan terverifikasi penuh:** Seluruh 6 matriks karier latar `REAL` (`JPT`/`EAS`/`ALL` × `L=4096`/`8192`), seluruh 3 matriks ClinVar-in-1000G `REAL`, aturan panel tetap berbasis SHA-256 bersarang (*nested*), pembuangan rekam kosong `ALL`, dan angka kelayakan G-m lolos verifikasi independen langsung terhadap VCF mentah `data/raw/` dengan **0 ketidakcocokan** (84 kolom penuh termasuk 25 kolom `REF`-minor, 43×3 = 129 kolom ClinVar, seluruh 26+1 sampel kosong yang dibuang, seluruh 1.103.547 baris VCF 1000G, dan seluruh 7.214 baris ClinVar P/LP chr22).
2. **Kepatuhan terhadap review WP2 dan keputusan G-a/G-b/G-d terpenuhi:** `K1`, `K3`, `P3`, dan seluruh 9 kriteria matriks audit parser GT terpenuhi tanpa cacat `kritis`; `--selftest` lulus 30/30 cek.
3. **Dua temuan `MAYOR` bersifat desain hilir (G-c/G-m & integrasi protokol C1/WP4), bukan cacat pada matriks REAL WP1b:**
   - **M1 (Mayor — Keamanan protokol C1/WP4):** Membiarkan `R - k_used` slot cadangan (`21` kolom `UNUSED_PILOT` di pilot, atau `64 - k` jika `k < 64`) sebagai kolom nol permanen di dalam rentang `[0, L)` **membuka kembali celah *dummy padding* `R1a`** (REV12b/T2/REV13) bila masker cek biner C1 masih memasang `m_j = 1` pada slot cadangan tak terpakai. Solusinya cukup menetapkan `m_j = 0` untuk seluruh slot `RESERVED_UNASSIGNED`/`UNUSED` di WP4 (matriks REAL WP1b tetap tidak perlu diubah).
   - **M2 (Mayor — Desain spike-in untuk G-c/WP4a):** Pilot `SYNTHETIC_PILOT` (`k = 20`, penetrasi `0,85`) berlabel sangat rapi dan tidak menyentuh berkas REAL (6/6 SHA-256 identik), **tetapi memang terlalu mudah dan terdistorsi oleh lonjakan bobot `|x_i|`**: pada `EAS_L4096` dan `ALL_L4096`, bobot vektor `|x_i|` **saja** (tanpa membandingkan lokus sama sekali!) sudah memberi `AUC_norm_only = 0,9695` dan `0,9715`, dengan celah pemisahan kosong `J_cc_min - J_cn_max = +0,1452` hingga `+0,2208`. Desain ini tidak boleh dikunci sebagai satu-satunya tolok ukur utilitas WP4a.

---

## 2. Daftar Temuan Bernomor

### M1 — `[MAYOR]` Slot cadangan tak terpakai (`UNUSED`) di dalam `[0, L)` membuka kembali celah *dummy padding* `R1a` di C1 bila `m_j = 1`
- **Lokasi:** `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md` (§3, §6); `experiments/scripts/wp1b_spikein_pilot.py:119-128`; `data/processed/wp1b_spikein_SYNTHETIC_PILOT_2026-12-01/reserved_cols_*_SYNTHETIC_PILOT.tsv` (kolom `L-21..L-1` berstatus `UNUSED_PILOT`).
- **Bukti:**
  - Di desain WP1b, `R = 64` kolom terakhir (`L-64..L-1`) dicadangkan untuk spike-in. Pada pilot (Opsi C, 43 lokus ClinVar dalam 1000G), **21 kolom** (`4075..4095` atau `8171..8191`) bernilai `0` untuk **seluruh** pasien di basis data (`sum == 0`, terverifikasi 6/6 matriks pilot). Bila Opsi D dengan `k = 20` dipilih, akan ada **44 kolom** nol permanen di dalam `[0, L)`.
  - Pada spesifikasi C1 (`security_refocus_proposal_v7_2026-12-01.md` §3a, tindak lanjut `R1a` dari REV12b/T2/REV13), cek biner memakai masker `m_j = 1` di slot panel dan `m_j = 0` di slot *padding* `j >= L` supaya klinisi jahat tidak dapat menaruh bit `1` di slot nol permanen untuk menggelembungkan `|q|` tanpa menaikkan `c_i` (untuk mengakali batas `w_min` dan menjatuhkan ambang `tau_min`).
  - Karena manifest panel (`panel_*_REAL.tsv` / `reserved_cols_*.tsv`) diketahui klinisi agar dapat menyandi kueri `q`, klinisi jahat langsung mengetahui indeks tepat ke-21 (atau ke-44) kolom `UNUSED` yang pasti `0` pada seluruh basis data. Jika protokol C1 memasang `m_j = 1` pada seluruh `0..L-1`, maka 21–44 slot `UNUSED` itu menjadi **21–44 *dummy slot* bebas tabrakan** — persis celah `R1a` yang baru saja ditutup!
- **Usulan perbaikan:**
  - **Tidak perlu mengubah matriks REAL WP1b.**
  - Wajib tetapkan aturan eksplisit di spesifikasi WP4/WP4a (dan tambahkan satu kalimat peringatan di `wp1b_carrier_REAL.md` saat revisi kecil berikutnya):
    1. **Opsi 1 (paling bersih, disarankan):** Masker cek biner C1 memasang `m_j = 1` **hanya** pada kolom aktif (latar + slot cadangan yang terisi lokus nyata) dan `m_j = 0` pada seluruh slot `RESERVED_UNASSIGNED` / `UNUSED` serta slot `j >= L`. Biaya depth BFV = 0 tambahan.
    2. **Opsi 2 (alternatif):** Setelah G-c/G-m dikunci dengan `k_used < 64` lokus, isi sisa `64 - k_used` slot dengan lokus latar peringkat SHA-256 berikutnya agar seluruh `L` slot aktif, atau rapatkan `L_active = L_bg + k_used` dan tandai sisanya `m_j = 0`.

### M2 — `[MAYOR]` Desain pilot `SYNTHETIC_PILOT` (`k = 20`, penetrasi `0,85`) terlalu mudah dan didominasi lonjakan bobot `|x_i|` — wajib dikalibrasi ulang pada G-c/WP4a
- **Lokasi:** `experiments/results/wp1b_carrier_REAL_2026-12-01/spikein_SYNTHETIC_PILOT/wp1b_spikein_SYNTHETIC_PILOT.md` (Tabel sanity check); `experiments/scripts/wp1b_spikein_pilot.py:34-40, 119-151`.
- **Bukti (verifikasi independen & ablasi in-memory `SYNTHETIC` oleh reviewer):**
  - Menanam `k = 20` varian pada penetrasi `0,85` menambah rata-rata `~17` bit aktif pada setiap kasus. Dibanding median bobot latar `REAL` yang sangat jarang (`EAS_L4096 = 15,0`; `ALL_L4096 = 6,0`; `ALL_L8192 = 12,0`), penanaman ini **menggandakan** `|x_i|` di EAS (`15 → 31`) dan **melipatempatkan** `|x_i|` di ALL (`6 → 24`).
  - Akibatnya, pengklasifikasi naif yang **hanya melihat norma `|x_i|`** (tanpa pernah menghitung irisan lokus atau Jaccard!) sudah memisahkan kasus vs non-kasus dengan AUC sangat tinggi pada matriks pilot yang tersimpan:
    - `ALL_L4096`: `AUC_J = 1,0000`, **`AUC_norm_only = 0,9715`**, celah kosong `J_cc_min (0,3250) − J_cn_max (0,1042) = +0,2208`.
    - `EAS_L4096`: `AUC_J = 1,0000`, **`AUC_norm_only = 0,9695`**, celah kosong `J_cc_min (0,2167) − J_cn_max (0,0714) = +0,1452`.
    - `EAS_L8192`: `AUC_J = 1,0000`, **`AUC_norm_only = 0,9351`**.
    - `JPT_L4096`: `AUC_J = 1,0000`, `AUC_norm_only = 0,8452`, celah kosong `J_cc_min (0,0929) − J_cn_max (0,0873) = +0,0056`.
  - Karena terdapat pita kosong lebar (`τ ∈ (0,11; 0,21)` di EAS_L4096 dan `τ ∈ (0,11; 0,32)` di ALL_L4096) yang seluruhnya memberi `TPR = 1,0, FPR = 0,0`, kurva ROC dan kalibrasi ambang `τ` (serta pertukaran utilitas–privasi `w_min, τ_min` di WP4a) menjadi **degeneratif (datar di 1,0)** — sangat rentan dikritik reviewer jurnal sebagai skenario sintetis yang tidak realistis secara biologis (pasien penyakit langka tidak membawa ~17 mutasi P/LP bersamaan di chr22).
  - Selain itu, `n_cases = 10` hanya membentuk `C(10, 2) = 45` pasangan kasus–kasus yang saling berkorelasi (berbagi simpul individu), dengan 1 seed saja (dapat diterima untuk pilot, tetapi tidak cukup untuk evaluasi WP4a).
- **Usulan perbaikan (untuk keputusan G-c/G-l/G-m dan protokol WP4a):**
  - Tetap pertahankan label `SYNTHETIC_PILOT` dan jangan pakai angka pilot di makalah (sudah dinyatakan jujur di berkas pilot).
  - Untuk desain final G-c/WP4a, pakai **tangga kesulitan terkalibrasi** (rincian numerik 10-seed di §3.5):
    1. **Model tanda bersama (*shared signature*):** variasikan `k ∈ {3, 5, 10}` dan penetrasi `p ∈ {0,60; 0,85}` — pada `L = 4096`, **`k = 3–5, p = 0,85`** saja sudah memberi `AUC_J = 0,990–0,999` di EAS/ALL (`0,905–0,971` di JPT) tanpa lonjakan `AUC_norm` ekstrem (`0,56–0,77`), dan **`k = 5, p = 0,60`** memberi rezim non-degeneratif (`AUC_J = 0,847–0,930`) tempat kalibrasi `τ` benar-benar diuji.
    2. **Model heterogenitas alelik (lebih realistis untuk penyakit langka):** kolam `M ∈ {4, 6, 10, 20}` varian P/LP dalam satu gen, setiap pasien kasus membawa `m ∈ {2, 3, 4}` alel — menghasilkan `AUC_J ∈ [0,66; 0,92]` dengan `AUC_norm ≤ 0,73`, sehingga pencocokan lokus Jaccard benar-benar menjadi pendorong utama, bukan norma `|x_i|`.
    3. Gunakan multi-seed (mis. `≥ 10` pengulangan/lipatan) dan pemisahan ketat train/kalibrasi vs test sesuai G-l.

### m1 — `[MINOR]` Pemakaian `assert` untuk pemeriksaan integritas (hilang pada `python3 -O`)
- **Lokasi:** `experiments/scripts/wp1b_carrier_matrix.py:459`; `experiments/scripts/wp1b_spikein_pilot.py:112, 116, 130, 154`.
- **Bukti:** Validasi bentuk/biner matriks (`assert X.shape == ... and np.isin(X, (0, 1)).all()`) dan pemeriksaan integritas SHA-256 berkas REAL sebelum/sesudah pilot (`assert h_after == h_before`) memakai `assert`, yang secara bawaan dihilangkan Python jika dijalankan dengan flag `-O`.
- **Usulan perbaikan:** Pada revisi skrip berikutnya (atau skrip spike-in final WP4a), ganti seluruh `assert` pengaman menjadi `if not ...: raise RuntimeError(...)`.

### m2 — `[MINOR]` Pengambilan gen pertama saja pada `GENEINFO` multi-gen ClinVar (`split(":")[0]`)
- **Lokasi:** `experiments/scripts/wp1b_carrier_matrix.py:263`; `experiments/results/wp1b_carrier_REAL_2026-12-01/gm_feasibility_REAL.md`.
- **Bukti:** Verifikasi independen atas 3.620 SNV P/LP chr22 menemukan **400 SNV** (`89` di antaranya `≥2★`) memiliki lebih dari satu gen dalam `GENEINFO` (dipisah `|`), termasuk `26` varian `TYMP:1890|SCO2:9997|LOC130067862:130067862` (dihitung hanya ke `TYMP`, bukan `SCO2`) dan `1` dari `43` lokus dalam 1000G (`22:37159019`, `IFT27:11020|CACNG2-DT:105373021`). Dicek ulang: jika seluruh gen dalam `GENEINFO` dihitung, `SCO2` naik dari `9` ke `15` (`≥2★`), `SEPT5-GP1BB` `0 → 17`, `POLR2F` `0 → 15`, sehingga **daftar 14 gen dengan `≥20` SNV `≥2★` tidak berubah**.
- **Usulan perbaikan:** Cantumkan catatan satu baris di `gm_feasibility_REAL.md` bahwa agregasi per gen memakai entri pertama `GENEINFO` (dan terverifikasi tidak mengubah 14 gen kandidat Opsi D).

### m3 — `[MINOR]` Perbedaan 25 sampel antara `ALL_L4096` vs `ALL_L8192` dan stratifikasi super-populasi 4× di `ALL`
- **Lokasi:** `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md` (§2, §4).
- **Bukti (verifikasi independen atas `samples_ALL_L4096_REAL.tsv`):**
  1. Karena Guard 1 bergantung pada `L_bg`, himpunan sampel tersimpan `ALL_L4096` (`N = 2478`) adalah subset sejati dari `ALL_L8192` (`N = 2503`), berbeda tepat **25 sampel**. Ini perlu diingat saat membandingkan metrik utilitas lintas `L` di J1.
  2. Seluruh **26 rekam kosong** yang dibuang pada `ALL_L4096` berasal dari super-populasi non-AFR (`15 EUR`, `6 AMR`, `4 SAS`, `1 EAS [HG02396]`, **`0 AFR`**), mencerminkan perbedaan bobot latar 4× antarsuper-populasi di `ALL_L4096`:
     - `AFR (n=661)`: median `|x_i| = 16,0` (rerata `16,43`, rentang `1–32`, 0 kosong)
     - `SAS (n=489)`: median `|x_i| = 5,0` (rerata `5,55`, rentang `0–15`, 4 kosong)
     - `EAS (n=504)`: median `|x_i| = 5,0` (rerata `4,97`, rentang `0–13`, 1 kosong)
     - `AMR (n=347)`: median `|x_i| = 4,0` (rerata `4,52`, rentang `0–15`, 6 kosong)
     - `EUR (n=503)`: median `|x_i| = 4,0` (rerata `4,11`, rentang `0–11`, 15 kosong)
  3. Konsekuensi bagi WP4a/J1: pada tier `ALL`, pasangan kasus `EUR–EUR` (`|x_bg| ≈ 4`) dan `AFR–AFR` (`|x_bg| ≈ 16`) dengan `k` sama akan memiliki nilai Jaccard berbeda drastis (~2–3×).
- **Usulan perbaikan:** Dokumentasikan selisih 25 sampel lintas-`L` dan stratifikasi bobot super-populasi ini agar protokol evaluasi WP4a/J1 memperhitungkan stratifikasi super-populasi saat memilih kasus atau melaporkan kinerja per super-populasi.

### m4 — `[MINOR]` Cakupan kecil pada `classify()` dan `drop_any_shared`
- **Lokasi:** `experiments/scripts/wp1b_carrier_matrix.py:191, 294`.
- **Bukti:**
  - Baris 191 (`classify`): cabang `multiallelic_snp` mengecek `all(len(x) == 1 for x in alt.split(b","))` tanpa mengecek `x in BASES` (sehingga simbol `*` dalam ALT berkoma secara teoretis tergolong `multiallelic_snp` alih-alih `other`; tidak memengaruhi `snp` maupun matriks karena keduanya dibuang).
  - Baris 294 (`drop_any_shared`): pengelompokan berbasis `POS` eksak menjamin tidak ada dua record VCF di koordinat `POS` sama, tetapi secara ketat tidak mendeteksi delesi di `POS' < POS` yang rentang `REF`-nya melintasi `POS`.
- **Usulan perbaikan:** Untuk keakuratan teks metode makalah, nyatakan cakupan `drop_any_shared` secara presisi sebagai "tidak berbagi `POS` eksak dengan record VCF lain" (tanpa mengklaim menyaring indel yang merentang dari `POS` sebelumnya).

---

## 3. Verifikasi Terperinci per Butir Brief REV17

### 3.1 Kepatuhan terhadap Review WP2 (`K1, K3, P3`, Matriks Audit 9 Kriteria) & G-a/G-b/G-d

| Kriteria | Status | Bukti Verifikasi |
|---|---|---|
| **WP2 K1** (jangan mutasi genotipe, jangan pakai `export_binary_matrix_npy`, catat manifest lokus & sampel) | **LULUS** | Skrip baru `wp1b_carrier_matrix.py` tidak memanggil `export_binary_matrix_npy`, tidak memutasi bit genotipe `REAL`; menghasilkan `panel_*_REAL.tsv` (14 kolom metadata termasuk `carrier_allele`, `freq_source`, `folded_freq`, `rank`), `samples_*_REAL.tsv` (memuat 26/1 sampel kosong yang dibuang), dan `manifest_REAL.json` (MD5 input + SHA-256 keluaran). |
| **WP2 K3** (cek build GRCh37/b37, `CHROM=22`, `PASS`, ACGT biallelic, kunci 4-tupel, tangani `22:43236421`) | **LULUS** | `check_1000g_header()` mengecek `hs37d5`/`b37` & panjang contig 22 `51.304.566`; `check_clinvar_header()` mengecek `##reference=GRCh37`; gagal keras jika `CHROM != 22`; `FILTER == PASS`; `REF, ALT ∈ {A,C,G,T}`, `REF != ALT`; kunci `(22, POS, REF, ALT)`; `22:43236421` (`G>A` & `G>T`) terdeteksi (`snp_shared_pos_with_snp = 2`) dan **0 kali muncul** di seluruh 6 panel. |
| **WP2 P3** (reprodusibilitas, label-free, pisah `REAL` vs `SYNTHETIC`, log proses) | **LULUS** | Peringkat SHA-256 deterministik (`salt = "WP1b-panel-v1"`), `--selftest` lulus 30/30 cek (dijalankan ulang oleh reviewer dengan `python3 -I`, exit 0), log proses `01–04` + PNG hadir, `.gitignore` baris 11 mengabaikan `data/processed/**/*.npy`. |
| **Matriks Audit 9 Kriteria (parser GT)** | **LULUS** | `gt_dosage_fast` + `gt_dosage_strict` (baris 131–185): cek `FORMAT` memuat `GT`, regex diploid ketat `([0-9]+|\.)([|/])([0-9]+|\.)`, menolak missing (`./.`, `0/.`), haploid/triploid, multi-digit/alel `>1`, karakter buruk, dan ketidakcocokan jumlah sampel; `parse_freq` menolak `<0`, `>1`, `NaN`, koma, kosong. Seluruhnya diuji eksplisit oleh `--selftest`. |
| **G-a** (MAF terlipat `< 0,01`; karier = alel minor berdasarkan frekuensi referensi) | **LULUS** | `JPT`/`EAS` memakai `min(EAS_AF, 1 - EAS_AF) < 0,01` (A1), `ALL` memakai `min(AF, 1 - AF) < 0,01` (A2); polimorfik di tier (`0 < AC < 2N`); orientasi `minor_is_alt = freq < 0.5` (`REF`-minor: `0/0, 0/1 → 1`, `1/1 → 0`), terverifikasi bit-per-bit pada 25 kolom `REF`-minor dari VCF mentah. |
| **G-b** (panel tetap tanpa label sebelum split; kunci ClinVar P/LP dikeluarkan dari latar) | **LULUS** | Peringkat hanya bergantung pada `(salt, 22, POS, REF, ALT)`, tanpa akses sampel/label; seluruh 3.620 kunci ClinVar P/LP SNV dikeluarkan dari pool latar (terverifikasi 0 irisan di seluruh 6 panel). |
| **G-d** (Guard 1: rekam kosong `ALL` dibuang & dilaporkan; Guard 2: `max \|x_i\| ≤ 500`) | **LULUS** | `JPT`/`EAS`: 0 kosong; `ALL_L4096`: 26 kosong dibuang (`2504 → 2478`, split `826/826/826`); `ALL_L8192`: 1 kosong dibuang (`HG02396`, `2504 → 2503`, split `835/834/834`). Seluruh ID tercatat di `samples_*_REAL.tsv` & JSON. `max |x_i| = 168 ≤ 500` (Guard 2 lulus). |

### 3.2 Verifikasi Independen Matriks REAL terhadap VCF Mentah (`data/raw/`)

Reviewer menjalankan skrip Python independen (`python3 -I`, tanpa menyalin kode dari `wp1b_carrier_matrix.py`) langsung terhadap `data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`, `data/reference/integrated_call_samples_v3.20130502.ALL.panel`, dan `data/raw/clinvar_GRCh37_2026-11-15/clinvar.vcf.gz`:

| Pemeriksaan Independen | Hasil Reviewer (`REAL`) | Dilaporkan WP1b | Status |
|---|---|---|---|
| MD5 3 berkas input mentah (`vcf`, `panel`, `clinvar`) | `afdf383a…`, `7ee56755…`, `a4971520…` | Identik di `manifest_REAL.json` | **COCOK** |
| SHA-256 6 matriks `carrier_bg_*_REAL.npy` | 6/6 cocok dengan `manifest_REAL.json` & `wp1b_carrier_REAL.json` | 6/6 (`REAL file unchanged = yes`) | **COCOK** |
| Total record VCF 1000G chr22 (`non_PASS`) | `1.103.547` (`0` non-PASS) | `1.103.547` (`0`) | **COCOK** |
| Klasifikasi record (`snp` / `multiallelic_snp` / `other`) | `1.055.454` / `4.063` / `44.030` | `1.055.454` / `4.063` / `44.030` | **COCOK** |
| SNP berbagi `POS` (`with_other_only` / `with_snp`) | `965` / `2` (`22:43236421 G>A, G>T`) | `965` / `2` | **COCOK** |
| Rekonsiliasi pool dengan `maf_external_reference_v2_REAL.md` | JPT `51.673 − 60 − 1 = 51.612`; EAS `198.241 − 244 − 8 = 197.989`; ALL `880.724 − 829 − 42 = 879.853` | `51.612` / `197.989` / `879.853` | **COCOK** |
| ClinVar chr22 P/LP (`records` / `SNV` / `≥2★` / unmapped `CLNREVSTAT`) | `7.214` / `3.620` / `1.226` / `0` | `7.214` / `3.620` / `1.226` / `0` | **COCOK** |
| Re-derivasi kolom latar acak + `REF`-minor langsung dari VCF mentah | **84 kolom penuh** (lintas 6 matriks, **termasuk 25 kolom `REF`-minor**): **0 mismatch** | — | **COCOK (0/84 error)** |
| Re-derivasi seluruh 43 lokus `clinvar_plp_in1000G_*_REAL.npy` dari VCF mentah | **43 × 3 tier = 129 kolom penuh**: **0 mismatch**; `max AF = 0,003195`, `max EAS_AF = 0,005000` (100% ALT-minor); `22:24896179 G>C (UPB1)` terkonfirmasi `AC = 0`; `0/43` berbagi `POS` | `43` lokus (`42` polimorfik ALL, `8` EAS, `1` JPT) | **COCOK (0/129 error)** |
| Re-derivasi 26 sampel kosong `ALL_L4096` & `HG02396` (`ALL_L8192`) langsung dari VCF mentah (seluruh 8.128 lokus) | **0 karier** di 4.032 lokus (`26` sampel) & 8.128 lokus (`HG02396`); **0 dari 26** sampel yang dibuang membawa salah satu dari 43 SNV ClinVar P/LP | `26` dibuang (`L=4096`), `1` dibuang (`L=8192`) | **COCOK** |
| Properti bersarang (`L4096_bg ⊂ L8192_bg`), urutan `(POS, REF, ALT)`, SHA-256 `rank`, distribusi `\|x_i\|` | Lulus 100% di JPT, EAS, ALL (`max rank_4096 < min rank_extra_8192`, sub-blok matriks bit-identik pada seluruh sampel tersimpan bersama) | — | **COCOK** |

Distribusi `|x_i|` yang diverifikasi identik untuk seluruh 6 matriks `REAL`:
- `JPT_L4096` `(104 × 4032)`: min `36`, median `61,0`, rerata `61,12`, maks `93` (`15` kolom REF-minor)
- `JPT_L8192` `(104 × 8128)`: min `76`, median `125,0`, rerata `123,79`, maks `168` (`33` kolom REF-minor)
- `EAS_L4096` `(504 × 4032)`: min `5`, median `15,0`, rerata `15,91`, maks `36` (`29` kolom REF-minor)
- `EAS_L8192` `(504 × 8128)`: min `10`, median `31,0`, rerata `31,99`, maks `73` (`59` kolom REF-minor)
- `ALL_L4096` `(2478 × 4032)`: min `1`, median `6,0`, rerata `7,95`, maks `32` (`2` kolom REF-minor; 26 kosong dibuang)
- `ALL_L8192` `(2503 × 8128)`: min `1`, median `12,0`, rerata `16,17`, maks `53` (`3` kolom REF-minor; 1 kosong dibuang)

### 3.3 Penilaian Kebijakan `drop_any_shared`, `R = 64`, dan Guard 1 Berbasis Kolom Latar

1. **`drop_any_shared` (membuang 60 JPT / 244 EAS / 829 ALL lokus):**
   - **Masuk akal dan aman.** Proporsi yang dibuang amat kecil (`0,12%` JPT, `0,12%` EAS, `0,094%` ALL dari pool polimorfik), menghilangkan penuh situs multialelik terpecah `22:43236421` dan tabrakan koordinat `POS` dengan indel/multialelik, serta **tidak membuang satu pun** dari 43 lokus ClinVar P/LP dalam 1000G. Satu-satunya catatan redaksional adalah `m4` (hanya menyaring `POS` eksak, bukan indel dari `POS' < POS` yang merentang).
2. **`R = 64` slot cadangan (`L_bg = 4032 / 8128`):**
   - **Masuk akal untuk desain matriks latar** (menyisakan `98,4%` dan `99,2%` slot untuk latar, menjaga properti bersarang `L4096_bg ⊂ L8192_bg`, dan menampung Opsi C = 43 maupun 1–3 tanda Opsi D), **dengan syarat mutlak `M1` dipatuhi di protokol C1/WP4**: seluruh slot cadangan yang tidak terisi (`UNUSED`) wajib diberi masker `m_j = 0` pada cek biner agar tidak menjadi *dummy slot* bebas tabrakan.
3. **Guard 1 dievaluasi hanya pada kolom latar (`L - R`):**
   - **Masuk akal dan sesuai G-b/G-d.** Evaluasi pada kolom latar menjaga pembuangan sampel bersifat 100% *label-free* dan invarian terhadap pilihan spike-in G-c/G-m nanti. Verifikasi independen membuktikan tidak ada satu pun dari 26 sampel `ALL_L4096` yang dibuang merupakan karier nyata dari 43 SNV ClinVar P/LP. Catatan penting bagi WP4a/J1 dirangkum pada `m3` (perbedaan 25 sampel lintas-`L` dan stratifikasi bobot super-populasi 4× di `ALL`).

### 3.4 Analisis Kelayakan G-m (Opsi C vs Opsi D vs Sintesis Hibrida)

Angka pada `gm_feasibility_REAL.md` terverifikasi penuh: `3.620` SNV P/LP (`1.226` `≥2★`), hanya `43` hadir di 1000G lintas `21` gen (`32` `≥2★` lintas `19` gen), maksimum `5` lokus/gen (`ARSA`; `4` `≥2★` di `PLA2G6` dan `ADA2`), dan hanya `1` polimorfik di JPT (`LZTR1`, 1★), `8` di EAS (`4` `≥2★`, 3 di antaranya di `PLA2G6`), `42` di ALL (`UPB1 22:24896179 G>C` memiliki `AC = 0`). Sementara itu, `14` gen memiliki `≥20` SNV `≥2★` di ClinVar chr22 (`CHEK2=211`, `LZTR1=204`, `ARSA=119`, `PLA2G6=59`, `DEPDC5=55`, `NF2=49`, dst.).

| Aspek | Opsi C (multi-gen dari 43 lokus 1000G) | Opsi D (1 gen ClinVar `≥2★`, absen di 1000G ⇒ asumsi `0/0`) | **Rekomendasi Hibrida (Opsi D berjangkar 1000G, `PLA2G6` / `ARSA`)** |
|---|---|---|---|
| Koherensi biologis penyakit langka | **Lemah:** menggabungkan 14–21 gen penyakit tak berkaitan (mis. `ADA2` + `ARSA` + `CHEK2` + `PLA2G6`) ke dalam satu tanda penyakit. | **Kuat:** satu gen penyakit monogenik nyata (mis. `ARSA` metachromatic leukodystrophy, `PLA2G6` NBIA2, `ADA2` DADA2). | **Kuat:** 100% dalam satu gen nyata (`PLA2G6` atau `ARSA`), dengan urutan lokus mendahulukan lokus yang hadir di 1000G. |
| Asumsi situs absen 1000G (`0/0`) | Tidak perlu asumsi di `ALL` (42/43 polimorfik), **tetapi** di JPT (1/43) dan EAS (8/43) `95%–80%` kolom tanda tetap seluruhnya nol di latar. | Memerlukan asumsi bahwa situs ClinVar P/LP yang absen dari VCF 1000G adalah homozigot REF (`0/0`). Secara epidemiologi sangat dekat dengan kenyataan (frekuensi karier P/LP umumnya `< 10^{-4}`, ekspektasi `< 0,1` karier pada `N = 504`), tetapi tetap mengandung risiko *false negative* cakupan rendah 1000G (~7,4×) dan **wajib diungkap eksplisit**. | **Terbaik dari keduanya:** pada `k = 4` (`PLA2G6`: 4/4 `≥2★` hadir di 1000G, **3 polimorfik di EAS**!) atau `k = 5` (`ARSA`: 5/5 hadir di 1000G), **0% asumsi situs hilang** sekaligus 1 gen nyata! Untuk ablasi `k = 10` atau `20`, perluasan tetap di gen yang sama dengan pengungkapan asumsi `0/0`. |
| Kesesuaian dengan kesulitan spike-in (§3.5) | Jika dipaksa `k = 20`, tetap terlalu mudah (`AUC = 1,0`, `AUC_norm = 0,97`). | Mendukung tangga `k ∈ {3, 5, 10, 20}` dan model heterogenitas alelik (`M = 10–20`, `m = 2–4`) di satu gen yang sama. | Mendukung penuh baik jangkar *zero-assumption* (`k = 4` `PLA2G6` / `k = 5` `ARSA`) maupun ablasi `k` lebih besar & heterogenitas alelik di gen yang sama. |

**Penilaian reviewer untuk keputusan `@avip` (G-m):** Opsi D (khususnya **varian hibrida berjangkar 1000G pada `PLA2G6` atau `ARSA`**) jauh lebih mudah dipertahankan di depan reviewer biomedis/IEEE daripada Opsi C (panel acak 14 gen tak berkaitan), **apalagi** setelah ablasi di bawah membuktikan bahwa `k = 3–5` sudah lebih dari cukup untuk sinyal Jaccard tinggi pada `EAS` dan `ALL` sehingga hambatan "maks 4–5 lokus 1000G per gen" sebenarnya hanya artefak dari asumsi lama `k = 20`!

### 3.5 Audit Pilot Spike-in (`SYNTHETIC_PILOT`) & Ablasi Kesulitan (In-Memory `SYNTHETIC`)

1. **Integritas & pelabelan pilot:** Lulus 100%. Seluruh berkas pilot terpisah di `data/processed/wp1b_spikein_SYNTHETIC_PILOT_2026-12-01/` dan `experiments/results/wp1b_carrier_REAL_2026-12-01/spikein_SYNTHETIC_PILOT/`, berlabel `SYNTHETIC_PILOT` di nama berkas, header TSV (`is_case_SYNTHETIC`), JSON, dan Markdown. Verifikasi independen mengonfirmasi:
   - Seluruh 6 SHA-256 berkas REAL tidak berubah;
   - Sub-blok latar `X_pilot[:, :L_bg]` bit-identik dengan `carrier_bg_*_REAL.npy` pada 6/6 matriks;
   - Baris non-kasus pada 43 kolom ClinVar bit-identik dengan `clinvar_plp_in1000G_*_REAL.npy` pada 6/6 matriks;
   - 21 kolom `UNUSED_PILOT` bernilai tepat `0` pada 6/6 matriks;
   - Nilai `AUC`, median `J_case_case`, dan maks `J_case_noncase` ter-replikasi hingga 4 angka desimal.

2. **Bukti kuantitatif bahwa pilot `k = 20, p = 0,85` terlalu mudah (`SYNTHETIC`, 10 seed × `n_cases = 10`, `L = 4096`, dihitung *in-memory* oleh reviewer tanpa menulis berkas):**

| Rezim (`L = 4096`, rata-rata 10 seed) | `JPT_L4096` (med `\|x_bg\|=61`) `AUC_J` / `AUC_norm` / `J_cc_med` | `EAS_L4096` (med `\|x_bg\|=15`) `AUC_J` / `AUC_norm` / `J_cc_med` | `ALL_L4096` (med `\|x_bg\|=6`) `AUC_J` / `AUC_norm` / `J_cc_med` | Catatan kesulitan |
|---|---|---|---|---|
| **Pilot (`k=20, p=0,85`)** | `1,0000` / `0,865` / `0,111` | `1,0000` / **`0,986`** / `0,293` | `1,0000` / **`0,975`** / `0,423` | **Terlalu mudah:** celah kosong `gap = +0,115..+0,138`; `\|x_i\|` saja hampir sempurna! |
| `k=10, p=0,85` | `0,9966` / `0,698` / `0,061` | `1,0000` / `0,884` / `0,177` | `1,0000` / `0,859` / `0,291` | Masih sangat mudah di EAS/ALL (`AUC_norm > 0,85`). |
| **`k=5, p=0,85`** | `0,9708` / `0,605` / `0,035` | `0,9986` / `0,737` / `0,102` | `0,9989` / `0,766` / `0,179` | **Sinyal kuat & proporsional** (cocok dengan 5 lokus `ARSA` di 1000G!). |
| **`k=5, p=0,60`** | `0,8469` / `0,577` / `0,020` | `0,9237` / `0,675` / `0,055` | `0,9296` / `0,713` / `0,098` | **Rezim kalibrasi ideal** (ROC non-degeneratif, sensitif terhadap `τ` dan `w_min`). |
| **`k=3, p=0,85`** | `0,9053` / `0,564` / `0,023` | `0,9895` / `0,654` / `0,063` | `0,9916` / `0,691` / `0,118` | **Sinyal kuat, `AUC_norm` rendah** (cocok dengan 3–4 lokus `PLA2G6` di 1000G!). |
| `k=3, p=0,60` | `0,7439` / `0,546` / `0,014` | `0,8606` / `0,614` / `0,034` | `0,8643` / `0,653` / `0,062` | Menantang; menguji batas bawah sensitivitas Jaccard. |
| **Heterogenitas alelik (`M=10, m=3/kasus`)** | `0,6872` / `0,588` / `0,010` | `0,8142` / `0,679` / `0,026` | `0,8264` / `0,678` / `0,046` | Realistis secara genetik; Jaccard unggul jelas atas norma. |
| **Heterogenitas alelik (`M=4, m=2/kasus`)** | `0,7499` / `0,563` / `0,013` | `0,9027` / `0,629` / `0,030` | `0,9166` / `0,618` / `0,065` | **Sangat realistis** (*compound-het* / alel berulang di 1 gen beranggotakan 4 lokus 1000G seperti `PLA2G6`!). |

---

## 4. Ringkasan Tindak Lanjut yang Disarankan

1. **Tidak perlu menjalankan ulang `wp1b_carrier_matrix.py`:** keenam matriks latar `REAL` dan data `clinvar_gm_*_REAL` siap dikunci sebagai masukan WP4/WP4a.
2. **Tutup `M1` di spesifikasi WP4/C1:** tetapkan `m_j = 0` pada cek biner C1 untuk seluruh slot `RESERVED_UNASSIGNED`/`UNUSED` (sehingga 0 *dummy slot* dapat dieksploitasi klinisi jahat).
3. **Gunakan `M2` dan sintesis §3.4–§3.5 untuk keputusan `@avip` (G-c & G-m):** pertimbangkan **Opsi D berjangkar 1000G** pada `PLA2G6` (4 lokus `≥2★` hadir di 1000G, 3 polimorfik di EAS) atau `ARSA` (5 lokus hadir di 1000G) dengan tangga kesulitan `k ∈ {3, 5, 10}` + `p ∈ {0,60; 0,85}` dan/atau skenario heterogenitas alelik (`M=4, m=2` dan `M=10, m=3`), sehingga tolok ukur WP4a tidak degeneratif di `AUC = 1,0` sekaligus meminimalkan asumsi situs hilang.
4. **Rapikan `m1`–`m4`** secara oportunistik pada skrip spike-in final WP4a dan dokumentasi metode (ganti `assert` ke `raise`, catat `GENEINFO` entri pertama, catat selisih 25 sampel lintas-`L` dan stratifikasi bobot 4× super-populasi `ALL`, dan nyatakan cakupan `drop_any_shared` pada `POS` eksak).
