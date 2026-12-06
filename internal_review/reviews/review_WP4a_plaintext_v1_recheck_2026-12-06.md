# Review Ulang Independen REV24b — Verifikasi PATCH24 pada WP4a v2

- **Tanggal review ulang:** 2026-12-06
- **Reviewer:** Antigravity Review Thread (`Gemini 4 Neon (XHigh)`, independen, read-only kecuali berkas ini)
- **Acuan review sebelumnya & brief patch:** `internal_review/reviews/review_WP4a_plaintext_v1_2026-12-06.md` (REV24, `TERIMA DENGAN REVISI`) dan `research_management/task_specs/PATCH24_apply_REV24_fixes.md`
- **Objek yang direview ulang:**
  - Skrip v2: `experiments/scripts/wp4a_plaintext_similarity_v2.py` (SHA-256 terverifikasi: `db3e8246c53ef9358cc86014c1b22fd2634f516ecbded5590dc412ecdedb8aa9`)
  - Hasil v2: `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/` (`wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.{md,json}`, 7 berkas `.csv` termasuk `wp4a_policy_tradeoff_runs_*.csv`, `process_log/04–06`)
  - Bahan WP4: `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` (`manifest_SYNTHETIC.json`, 6 `pairs_test_seed0_*.tsv`, 6 `X_*.npy`, 6 `rows_*.tsv`, 6 `reserved_cols_*.tsv`)
  - Grafik v2: `experiments/figures/wp4a_roc_primary_SYNTHETIC_v2_2026-12-06.png`
  - Arsip v1: `_archive/experiments/{scripts,results,figures}/`

---

## 1. Putusan

**PUTUSAN: `TERIMA` (0 `KRITIS`, 0 `MAYOR`, 0 `MINOR` baru; seluruh temuan REV24 `M1`–`M4` dan `m1`–`m5` tertutup sesuai PATCH24; 2 observasi kosmetik non-blokir dicatat di §4).**

Ringkasan verifikasi independen:
1. **Integritas bit `REAL` dan ekspor `X_*.npy` 100% terjaga:** Seluruh `6/6` matriks latar `REAL` WP1b cocok SHA-256 dengan `manifest_REAL.json`, seluruh `3/3` matriks ClinVar-in-1000G identik dengan v1, seluruh `6/6` `X_*.npy` dan `12/12` TSV ekspor lama (`rows_*.tsv`, `reserved_cols_*.tsv`) **bit-identik dengan v1** (`unchanged (identical bytes)`), dan seluruh `24/24` hash berkas di `manifest_SYNTHETIC.json` cocok eksak dengan berkas di disk.
2. **Penutupan `M1` dan konsistensi v1 → v2 eksak:** Uji silang all-pairs kini dijalankan setelah loop 20 seed dan mencakup seluruh `175` nilai `τ` unik lintas 20 seed plus usulan §8 (`218` pasangan `(tier × L, τ)`, **`225.456.048` evaluasi pasangan-τ, `0` mismatch** — diverifikasi ulang secara independen oleh reviewer). Lima CSV non-`τ` 100% byte-identik dengan v1; di `wp4a_tau_runs_*.csv`, tepat hanya `3/2.400` baris yang berubah (ketiganya adalah baris `cal_obj < 0` di v1 yang kini menjadi `1/1`, `cal_obj = 0,0`, `cal_empty = True`, sesuai `m1`).
3. **Kontrak WP4 (`M4`) dan data trade-off `M2` (§7) terverifikasi penuh:** Seluruh `6/6` berkas `pairs_test_seed0_*.tsv` (`31.110` pasangan uji total), seluruh `6/6` definisi masker `m_j` di `[0, 8192)`, seluruh `44/44` entri usulan `(a, b)` + batas Guard 2 + kontrol negatif Guard 2 (`manifest_SYNTHETIC.json` & §8), serta seluruh `1.920` baris per-seed + `12` baris Tabel 7a + `96` baris Tabel 7b pada §7 trade-off `M2` cocok `0` galat terhadap re-komputasi independen reviewer. Bagian §7 murni menyajikan data tanpa rekomendasi kebijakan.
4. **WP4a v2 siap dikunci sebagai acuan WP4** setelah `@avip` memutuskan pilihan objektif (`Youden` vs `F1`), daftar `(a, b)` WP4, dan kebijakan kueri `a·w_min > b` (`M2`).

---

## 2. Tabel Penutupan Temuan REV24 (`M1`–`M4`, `m1`–`m5`)

| ID | Tingkat Awal | Status | Lokasi Perbaikan | Bukti Verifikasi Independen Reviewer |
|---|---|---|---|---|
| **M1** | Mayor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:680-683, 841-852`; `v2/.../wp4a_plaintext_*.md:188-202` | All-pairs verification dipindah ke setelah loop 20 seed; re-komputasi independen mengonfirmasi `sel = 175` (`29+44+15+31+23+33`), `chk = 218` (termasuk §8), **`225.456.048` evaluasi pasangan-τ**, **`0` mismatch**, dan seluruh nilai `Z min / Z max` di tabel §5 MD & JSON cocok eksak (`err = 0`). |
| **M2** | Mayor | **TERTUTUP** *(cakupan PATCH24: data saja; keputusan tetap di `@avip`)* | `wp4a_plaintext_similarity_v2.py:84, 655-668, 893-911, 1173-1198`; `v2/.../wp4a_plaintext_*.md:262-380`; `wp4a_policy_tradeoff_runs_*.csv` | Re-komputasi independen atas seluruh `1.920` baris (`6` tier×L × `20` seed × `2` objektif × `8` `w_min ∈ {2,3,5,10,20,50,100,200}`), `12` baris Tabel 7a (`w_min required` & `75,3%–100,0%` rekam REAL di bawahnya), dan `96` baris Tabel 7b menghasilkan **`0` galat**. Pemindaian teks §7 mengonfirmasi hanya data netral tanpa rekomendasi kebijakan apa pun (`"data for a decision by @avip, no recommendation"`). |
| **M3** | Mayor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:1027-1031, 1061-1075, 1101-1129`; `v2/.../wp4a_plaintext_*.md:26-30, 97-186` | §1 `### Disclosures` memuat prosa eksplisit `ASSUMED_HOMREF` (`6/10` lokus `PLA2G6_M10`, cakupan rendah 1000G, arah bias ke benchmark lebih mudah) dan `2/5` lokus ClinVar `1★` pada `ARSA_M5` (`51064081:G:T`, `51064668:C:A`). §4 menampilkan tabel lengkap **Youden** dan **F1** dengan format `median [Q1, Q3]; range min–max; N distinct` serta kolom `empty / no test pos.`; seluruh `24/24` baris primer dan `48/48` baris ablasi cocok `0` mismatch terhadap JSON. |
| **M4** | Mayor | **TERTUTUP** | `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json`, `pairs_test_seed0_*.tsv`; `wp4a_plaintext_similarity_v2.py:541-553, 684-739, 797-891`; `md:382-434` | `manifest_SYNTHETIC.json` hadir dengan SHA-256 `24/24` berkas ekspor (`100%` cocok disk) + `9/9` berkas REAL; `6/6` `X_*.npy` & `12/12` TSV lama bit-identik dengan v1 (`write_or_check` menolak overwrite); `6/6` aturan `m_j` mempartisi `[0, 8192)` tanpa celah/tumpang tindih (`4036/4156` untuk `L=4096`, `8132/60` untuk `L=8192`) dan cocok `reserved_cols_*.tsv`; `6/6` `pairs_test_seed0_*.tsv` (`31.110` baris total) cocok `100%` dari `X_*.npy` + `rows_*.tsv`; `44/44` entri `wp4_proposed_ab_PROPOSAL_ONLY` terverifikasi penuh (§3.2). |
| **m1** | Minor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:213-215, 232, 653, 790-792`; `wp4a_tau_runs_*.csv`; `md:16, 99, 108` | Kandidat prediksi kosong `(0.0, max(vals[0], 0), Fraction(1), 0, 0)` ditambahkan di `calibrate()`. Dari `2.400` baris `wp4a_tau_runs_*.csv`, tepat `3` baris berubah dibanding v1 (seluruh baris `cal_obj < 0` di v1 pada `JPT_L8192, Youden, t = 65537`: `PLA2G6_M4` seed 8, `PLA2G6_M10` seed 8 & 14) → seluruhnya menjadi `1/1`, `cal_obj = 0,0`, `cal_empty = True`. Jumlah baris `cal_obj < 0` di v2 = **`0`**. |
| **m2** | Minor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:283-284, 298-299, 1005-1009, 1039-1041, 1076`; `md:5, 32` | `load_real()` menambahkan cek biner `np.isin(..., (0, 1)).all()` pada seluruh `6` matriks latar dan `3` matriks ClinVar. `md:5` & JSON membedakan tepat `6` berkas latar (dicek vs `manifest_REAL.json`) + `3` berkas ClinVar (di-hash saat muat; semua `9` biner & tidak berubah). `md:32` menulis `independent of the seed` (frasa `seed 0` dihapus). |
| **m3** | Minor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:986-997, 1046-1047, 1072-1075`; `md:11, 30` | `md:11` menjelaskan aturan sisa populasi ganjil masuk `test` + mencantumkan ukuran `calib/test` seed 0 semua tier×L; `md:30` melaporkan histogram `n_planted` semua konfigurasi dan mengungkapkan eksplisit `22/1.200` kasus tanpa varian tanam pada `p = 0,85` (ekspektasi `0,15² = 2,25%`). |
| **m4** | Minor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:950-982`; `experiments/figures/wp4a_roc_primary_SYNTHETIC_v2_2026-12-06.png` | Inspeksi visual grafik v2 mengonfirmasi kurva biru solid `Jaccard` (`lw=2.6, zorder=3`) terlihat jelas di bawah kurva hijau putus-putus `cosine` (`lw=1.3, zorder=4`) pada seluruh 6 panel, dilengkapi catatan kaki tentang selisih desimal ke-3 antara `pooled AUC` legenda dan `mean ± sd` tabel. |
| **m5** | Minor | **TERTUTUP** | `wp4a_plaintext_similarity_v2.py:1160-1172`; `md:251-260` | §6 menambahkan ringkasan efek Simpson `norm-only` dalam strata untuk semua 6 tier × L (`ALL_L4096`: agregat `0,627`, maks strata `0,757` pada `group EUR`, margin terkecil `+0,151` dengan Jaccard `0,908`). Seluruh `6/6` butir terverifikasi eksak terhadap CSV/JSON. |

---

## 3. Ringkasan Bukti Verifikasi Tambahan (Syarat Khusus REV24b)

### 3.1 Keutuhan SHA-256 `X_*.npy`, Berkas Ekspor, & Arsip v1
- `--selftest` v2 lulus: `SELFTEST OK: 50 AUC/AP cases vs scipy/brute force; simplest_feasible vs brute force (t in (1032193, 65537)); Z vs Fraction on 780 pairs x 6 tau.` (`exit 0`, `0` pernyataan `assert` di seluruh skrip v2).
- `6/6` berkas `X_*.npy` di `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/` cocok SHA-256 bit-demi-bit antara disk, `manifest_SYNTHETIC.json`, JSON v2, dan JSON v1 yang diarsipkan:
  - `JPT_L4096`: `e137d88c…566fe7a` | `JPT_L8192`: `c77ea01e…50a6b0e`
  - `EAS_L4096`: `eede55c2…2ebffb2a` | `EAS_L8192`: `920fcbd5…3d39d32`
  - `ALL_L4096`: `bdc05c43…0a86a91` | `ALL_L8192`: `1060e786…ec8967a8`
- Seluruh `5` CSV selain `tau_runs` (`auc_runs`, `cases`, `planted`, `signature_loci`, `strata_test_pooled`) **100% byte-identik** antara arsip v1 dan hasil v2.
- Versi v1 terarsipkan bersih di `_archive/experiments/scripts/wp4a_plaintext_similarity.py`, `_archive/experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_2026-12-06/`, dan `_archive/experiments/figures/wp4a_roc_primary_SYNTHETIC_v1_2026-12-06.png`; tidak ada duplikat v1 yang tertinggal di folder aktif.

### 3.2 Verifikasi Aritmetika Daftar Usulan `(a, b)` WP4 & Kontrol Negatif Guard 2 (`44/44` entri)
Seluruh `36` entri per-tier×L (`operational_Youden_seed0`, `representative_Youden_median`, `t65537_Youden_seed0`, `operational_F1_seed0`, `representative_F1_median`, `stress_largest_b_selected` × `6` tier×L) cocok eksak dengan `wp4a_tau_runs_*.csv`, koprima (`gcd = 1`), memenuhi Guard 2, dan cocok `Zmin_seed0`/`Zmax_seed0` dengan `0` mismatch all-pairs.

Verifikasi aritmetika ke-8 entri batas & kontrol negatif global (`w = 500`, Guard 2: `max(2aw, (b − a)w) ≤ (t − 1)/2`):

| Peran (`every tier x L`) | `t` | `a/b` | `gcd(a,b)` | `2aw` | `(b − a)w` | `(t − 1)/2` | `guard2_ok` | Status |
|---|---|---|---|---|---|---|---|---|
| `stress_guard2_boundary_a` | `1032193` | `516/1547` | `1` | `516.000` | `515.500` | `516.096` | `True` (`OK`) | **BENAR** (batas ketat `a`) |
| `stress_guard2_boundary_b_minus_a` | `1032193` | `1/1033` | `1` | `1.000` | `516.000` | `516.096` | `True` (`OK`) | **BENAR** (batas ketat `b − a`) |
| `stress_guard2_boundary_a` | `65537` | `32/97` | `1` | `32.000` | `32.500` | `32.768` | `True` (`OK`) | **BENAR** (batas ketat `a` & `b − a`) |
| `stress_guard2_boundary_b_minus_a` | `65537` | `1/66` | `1` | `1.000` | `32.500` | `32.768` | `True` (`OK`) | **BENAR** (batas ketat `b − a`) |
| `negative_control_guard2_must_refuse` | `1032193` | `517/1549` | `1` | **`517.000`** | `516.000` | `516.096` | `False` (`REFUSE`) | **BENAR** (melanggar `a`) |
| `negative_control_guard2_must_refuse` | `1032193` | `1/1034` | `1` | `1.000` | **`516.500`** | `516.096` | `False` (`REFUSE`) | **BENAR** (melanggar `b − a`) |
| `negative_control_guard2_must_refuse` | `65537` | `33/100` | `1` | **`33.000`** | **`33.500`** | `32.768` | `False` (`REFUSE`) | **BENAR** (melanggar `a` & `b − a`, lihat §4) |
| `negative_control_guard2_must_refuse` | `65537` | `1/67` | `1` | `1.000` | **`33.000`** | `32.768` | `False` (`REFUSE`) | **BENAR** (melanggar `b − a`) |

Catatan `md:433` bahwa pengujian *wrap-around* nyata di WP4 memerlukan vektor sintetis tepi `|q| = |x_i| = 500` dengan `⟨q, x_i⟩ ∈ {0, 500}` juga benar secara aritmetika (mis. `517/1549` pada `⟨q, x_i⟩ = 0` memberi `Z = −517.000 < −516.096`; `1/1034` pada `⟨q, x_i⟩ = 500` memberi `Z = +516.500 > +516.096`).

---

## 4. Temuan Baru (Observasi Kosmetik Non-Blokir — Tidak Perlu v3)

Tidak ditemukan temuan `KRITIS`, `MAYOR`, maupun `MINOR` baru. Dua catatan kecil hanya sebagai referensi saat menyusun brief WP4:
1. **Isolasi satu sumbu pada kontrol negatif `t = 65537`:** Entri `33/100` (`manifest_SYNTHETIC.json:957-969`) sah 100% sebagai kontrol negatif Guard 2, tetapi melanggar kedua sumbu (`2aw = 33.000` dan `(b − a)w = 33.500`), berbeda dari tiga kontrol negatif lain yang masing-masing melanggar tepat satu sumbu. Bila WP4 ingin menguji penolakan khusus sumbu `a` pada `t = 65537`, pecahan `(33, 98)` (`gcd = 1`, `2aw = 33.000 > 32.768`, `(b − a)w = 32.500 ≤ 32.768`) dapat ditambahkan langsung di skrip uji WP4 tanpa perlu merevisi WP4a.
2. **Sisa redaksi kecil di docstring v2:** `experiments/scripts/wp4a_plaintext_similarity_v2.py:43` masih memuat frasa docstring v1 `"objective F1 (primary) and Youden J (secondary)"` (sementara seluruh isi MD §4 dan `manifest_SYNTHETIC.json` sudah netral tanpa mengunci pilihan objektif). Tidak memengaruhi kode maupun keluaran.
