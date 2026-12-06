# Review Independen REV28 — WP4b-A (Pembanding Paillier untuk C1)

- **Tanggal review:** 2026-12-06
- **Reviewer:** Thread review Antigravity (Gemini 4 Neon XHigh, independen, *read-only* kecuali berkas keluaran ini)
- **Brief acuan:** [`research_management/task_specs/REV28_review_WP4b_A.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/REV28_review_WP4b_A.md) dan [`research_management/task_specs/WP4b_A_paillier_final.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/WP4b_A_paillier_final.md)
- **Objek yang direview:**
  - Skrip utama: [`experiments/scripts/wp4b_paillier_final.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_final.py) (1.078 baris, SHA-256 `2d7f6018bfc14d9e5937811d0af985867424d01d393ea28328014e54e9f1fae5`)
  - Verifier mentah: [`experiments/scripts/wp4b_paillier_raw_verify_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_raw_verify_v1.py) (232 baris, SHA-256 `936beceb6ea3e23580920762845d77f8ce1ad71ad3a665a2711056f15a164a7c`)
  - Hasil penuh: [`experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/) (`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.{md,json,_timing.csv,_exactness.csv,_resources.csv,_raw_pairs.csv.gz,_raw_timing.csv.gz,_raw_synthetic.csv.gz}`, `smoke_subset/`, `process_log/16..19_*.txt`)
  - Tangkapan PNG: [`experiments/figures/process_log_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-06/) (`16_wp4b_smoke_...png` s.d. `19_wp4b_raw_verify_...png`)
  - Pembanding: WP4 v4 BFV ([`wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06.{md,json,_raw_pairs.csv.gz}`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06.md), diterima di REV26b), PAIL1/REV18, dan REV16b.
- **Batas CPU dipatuhi:** Seluruh verifikasi dijalankan dengan `OMP_NUM_THREADS=1 nice -n 19`, 1 thread, tanpa menjalankan ulang benchmark penuh 3,4 jam (total CPU verifikasi ~2 menit).

---

## 1. Putusan

**PUTUSAN: `TERIMA DENGAN REVISI` *(0 Kritis, 2 Mayor, 6 Minor — TANPA perlu menjalankan ulang benchmark Paillier 3,4 jam)* **

Ringkasan alasan putusan:
1. **Kebenaran protokol Paillier dan ketepatan numerik 100% terverifikasi (0 bug kriptografi, 0 ketidaksesuaian):** Enkripsi per lokus, penjumlahan norma $\llbracket |\mathbf{q}| \rrbracket = \prod_{j=0}^{L-1} C_j \bmod N^2$ oleh RS, pemeriksaan koprimalitas tunggal $\gcd(\prod C_j \bmod N^2, N) = 1 \iff \forall j, \gcd(C_j, N) = 1$, invers modular & pangkat negatif $\llbracket |\mathbf{q}| \rrbracket^{-a}$, kombinasi afin $\llbracket Z_i \rrbracket$, re-randomisasi wajib $r_i^N \bmod N^2$ per rekam, prasyarat $\gcd(N, \varphi(N)) = 1$, serta pemetaan bertanda *center-lift* $\mathbb{Z}_N \leftrightarrow [-(N-1)/2, +(N-1)/2]$ seluruhnya tepat secara aljabar. Seluruh **264.880** evaluasi pasangan × $\tau$ memiliki **0 selisih** terhadap *oracle* rasional `Fraction` dan cocok 1-ke-1 terhadap **292.440 / 292.440** baris WP4 v4 BFV (`0` selisih), dikonfirmasi ulang baik oleh audit penuh data mentah maupun eksekusi *live* Paillier 3072-bit independen dari nol pada kueri nyata `JPT L=4096` (459/459 cocok).
2. **Higienitas pengukuran run Paillier sendiri baik:** `OMP_NUM_THREADS=1`, `Threads = 1`, `phe 1.5.0` + `gmpy2 2.3.2` (`GMP 6.3.0`), `process_cpu_s / wall_s = 12255,2 / 12262,8 s = 99,94%`, `ru_majflt = 0`, `SwapFree = 6,64 / 8,0 GiB`, `MemAvailable = 19,9–20,3 GiB`, `loadavg1 = 1,39–1,84` pada 6 *core* fisik, pemisahan *warm-up* bersih, dan SHA-256 seluruh 25 masukan identik sebelum/sesudah.
3. **Dua temuan MAYOR (M1, M2) murni berada pada pelaporan/pengungkapan dan rumus agregasi sekunder di laporan `.md`/`.json` — seluruh data mentah sudah sah sehingga tidak memerlukan eksekusi ulang 3,4 jam:**
   - **M1:** Laporan §5/§8/§9 **tidak mengungkapkan** bahwa angka pembanding BFV v4 berasal dari *run terpisah dengan kondisi mesin berbeda* (BFV v4 berjalan saat `swap 0,00 / 8,0 GiB` bebas, `MemAvailable 11,4–11,5 GiB`, `loadavg1 0,79–2,04`; Paillier saat `swap 6,64 / 8,0 GiB` bebas, `MemAvailable 19,9–20,3 GiB`, `loadavg1 0,73–1,84`; keduanya di governor `powersave` pada desktop bersama, bukan mesin *idle* berfrekuensi tetap).
   - **M2:** (a) Ekstrapolasi per kueri berbasis `N × median` pada Paillier **mengunderestimasi waktu pindai online aktual pada kohort `ALL` sebesar 9,6%–15,3%** (`214,4` vs aktual `235,0 ms` untuk `ALL L=4096 N=1245`; `326,7` vs aktual `371,6 ms` untuk `ALL L=8192 N=1258`; `393,0` vs `N × mean = 434,4 ms` untuk `N=2478`; `583,8` vs `N × mean = 673,0 ms` untuk `N=2503`), karena biaya produk dalam Paillier proporsional terhadap $|\mathbf{x}_i|$ yang berdistribusi sangat miring ke kanan di `ALL` (berbeda dari BFV yang konstan). (b) Tabel §5 tidak membedakan secara eksplisit bahwa *"offline"* Paillier (`104–209 s` klinisi + `1,3–63,6 s` RS) adalah **prahitung sekali pakai per kueri** (*per-query single-use masks*, tidak boleh dipakai ulang) berbeda dari enkripsi DB BFV yang **sekali saja**, serta tajuk kolom `no precomputation total (ms)` di `.md` menghilangkan kualifikasi `(excl. decrypt)`.

---

## 2. Daftar Temuan Bernomor

### Temuan KRITIS
*Tidak ada (0 temuan).*

---

### Temuan MAYOR

#### M1 — `[MAYOR]` Perbandingan silang dengan angka BFV v4 dari run berbeda di bawah kondisi mesin berbeda tidak diungkap di laporan
- **Lokasi:** [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L98-L125) (§5), [L149–161](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L149-L161) (§8), [L168–174](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L168-L174) (§9); [`wp4b_paillier_final.py:818-886`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_final.py#L818-L886).
- **Bukti:**
  - Bagian §5 menyandingkan angka Paillier dan BFV v4 dalam satu tabel (L100–125) hanya dengan keterangan `BFV from the v4 JSON, primary τ at t = 1032193`. Pencarian kata kunci di seluruh berkas `.md` memastikan **0 penyebutan** kondisi mesin BFV v4 maupun status run terpisah (`idle`, `different run`, `separate run` = 0 kemunculan; `swap` dan `powersave` hanya merujuk pada run Paillier sendiri).
  - Kondisi aktual kedua run berbeda nyata (keduanya pada i5-9400 6 *core*, `OMP_NUM_THREADS=1`, governor `powersave`, desktop bersama):
    - **BFV v4** (`15:52–16:26 JST`, [`wp4_bfv_..._v4_2026-12-06.md:757-789`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06.md#L757-L789)): `SwapFree = 0,00 / 8,0 GiB` (penuh oleh proses lain), `MemAvailable = 11,4–11,5 GiB`, `loadavg1 = 0,79 → 2,04`, `ru_majflt = 0`, `CPU/wall = 2064,3 / 2065,9 s (99,92%)`.
    - **Paillier WP4b-A** (`17:44–21:09 JST`): `SwapFree = 6,64 / 8,0 GiB` (sesi pemakan swap telah ditutup), `MemAvailable = 19,9–20,3 GiB`, `loadavg1 = 0,73 → 1,84`, `ru_majflt = 0`, `CPU/wall = 12255,2 / 12262,8 s (99,94%)`.
  - Selain itu, berbeda dari BFV v4 §9b/§10, §8 laporan Paillier belum mencetak ringkasan total `process_cpu_s` (`12255,2 s`), `ru_majflt` (`0`), dan `ru_nivcsw` (`678.773`) meskipun sudah terekam di JSON (`process_end`), dan §9 belum mencantumkan keterbatasan kondisi mesin (`powersave`, bukan mesin benchmark *idle*).
- **Usulan perbaikan:** Tambahkan catatan pengungkapan eksplisit di §5 dan §8/§9 (melalui *addendum* atau *re-render* laporan v2 dari JSON/data mentah yang sama — **tanpa menjalankan ulang benchmark 3,4 jam**) bahwa: (1) BFV v4 dan Paillier berasal dari dua run terpisah dengan status memori/swap berbeda pada desktop bersama ber-governor `powersave`; (2) kedua run sama-sama `ru_majflt = 0` dan `CPU/wall > 99,9%` dengan `load < 6` *core*, namun rasio antar-skema di C1 tetap harus diungkap sebagai pengukuran *single-thread* non-dedikasi (atau diukur ulang pada mesin *idle* ber-governor tetap jika tabel latensi final C1 menghendakinya).

#### M2 — `[MAYOR]` Bias rumus per kueri `N × median` pada kohort miring `ALL` (`−9,6%` s.d. `−15,3%`) dan kejelasan semantik *"offline"* / *"no precomputation total"* di tabel §5
- **Lokasi:** [`wp4b_paillier_final.py:729-755, 828-841`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_final.py#L729-L755); [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md:109-125`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L109-L125).
- **Bukti:**
  1. **Underestimasi `N × median` akibat distribusi $|\mathbf{x}_i|$ miring di `ALL`:** Pada BFV, biaya per pasangan tidak bergantung pada $|\mathbf{x}_i|$ (`median ≈ mean` dalam `0,3%`), sehingga `N × median` akurat. Sebaliknya pada Paillier, `rs_inner_product_ms` melakukan $|\mathbf{x}_i| - 1$ perkalian `mod N^2`, sehingga pindai penuh satu kueri atas $N$ rekam membutuhkan $\sum_{i=1}^N t_i = N \times \text{mean}$, bukan $N \times \text{median}$. Perhitungan ulang langsung dari `raw_timing.csv.gz` (jumlah aktual `rs_online_per_pair_ms` per kueri uji yang dipindai + overhead per kueri):

     | Tier & $L$ | $|\mathbf{x}_i|$ (med / mean / maks) | $N_{\text{uji}}$ | Rumus `N × med` (ms) | **Pindai Aktual Terukur (med / mean, ms)** | Selisih | $N_{\text{penuh}}$ | Rumus `N × med` (ms) | **`N × mean` (ms)** | Selisih |
     |---|---|---:|---:|---:|---:|---:|---:|---:|---:|
     | JPT 4096 | 62,0 / 62,43 / 93 | 51 | 66,4 | 66,5 / 66,5 | +0,1% | 104 | 99,9 | 100,1 | +0,2% |
     | JPT 8192 | 126,0 / 126,34 / 168 | 51 | 126,1 | 126,3 / 126,5 | +0,2% | 104 | 186,1 | 186,5 | +0,2% |
     | EAS 4096 | 15,0 / 15,96 / 35 | 253 | 93,2 | 94,1 / 94,2 | +1,0% | 504 | 152,4 | 154,3 | +1,3% |
     | EAS 8192 | 31,0 / 31,98 / 66 | 253 | 160,0 | 161,4 / 161,4 | +0,9% | 504 | 252,4 | 255,3 | +1,1% |
     | **ALL 4096** | **6,0 / 8,00 / 32** | **1245** | **214,4** | **235,0 / 235,1** | **+9,6%** | **2478** | **393,0** | **434,4** | **+10,5%** |
     | **ALL 8192** | **12,0 / 16,22 / 51** | **1258** | **326,7** | **371,6 / 371,6** | **+13,7%** | **2503** | **583,8** | **673,0** | **+15,3%** |

     Karena `ALL` adalah kohort multi-populasi (individu populasi Afrika memiliki $|\mathbf{x}_i|$ lebih tinggi daripada median global), rumus `N × median` meleset **9,6%–15,3%** lebih rendah daripada waktu pindai nyata Paillier.
  2. **Kejelasan semantik kolom `no precomputation total (ms)` dan sifat *"offline"*:**
     - Di JSON, kunci bernama `no_precomputation_total_excluding_Z_decrypt_ms`, tetapi pada tajuk tabel `.md` (L111) hanya tertulis `no precomputation total (ms)` tanpa `(excl. decrypt)`. Padahal `+ N × decrypt` Paillier mencapai **`18,2 s`** (`ALL L=8192 N=2503`), bukan angka kecil (`272,6 s` tanpa dekripsi vs `290,8 s` termasuk dekripsi klinisi).
     - Catatan §5 (L109) belum menyatakan secara tegas bahwa bagian *"offline"* Paillier (`104,3–208,7 s` klinisi + `1,3–63,6 s` RS) adalah **masker `r^N` sekali pakai per kueri** (*per-query single-use precomputation* yang habis dikonsumsi setiap kueri dan tidak boleh dipakai ulang), berbeda secara fundamental dari enkripsi DB BFV yang **sekali saja** (*one-time* untuk seluruh kueri berikutnya). Tanpa penegasan ini, angka `Paillier online (583,8 ms)` vs `BFV online (59.942,6 ms)` berisiko disalahbaca sebagai keunggulan berkelanjutan Paillier.
- **Usulan perbaikan:** Pada revisi laporan/C1 (dihitung langsung dari data mentah yang sudah ada, tanpa run ulang): (1) tampilkan estimasi berbasis `N × mean` (atau median jumlah pindai aktual per kueri) di samping `N × median` untuk `ALL` agar bebas bias kemiringan $|\mathbf{x}_i|$; (2) ubah tajuk kolom menjadi `no precomputation total, excl. decrypt (ms)` (dan/atau sertakan total *end-to-end* termasuk dekripsi); (3) tambahkan kalimat eksplisit bahwa prahitung `r^N` Paillier bersifat *per-query single-use* (membatasi laju kueri berkelanjutan 1 thread ke `105,7–272,0 s/kueri` sebelum dekripsi), sedangkan BFV memiliki `0 ms` prahitung per kueri.

---

### Temuan MINOR

#### m1 — `[MINOR]` Celah cakupan sebagian pada verifier `wp4b_paillier_raw_verify_v1.py` (terkonfirmasi uji `T7–T8`)
- **Lokasi:** [`experiments/scripts/wp4b_paillier_raw_verify_v1.py:159, 204-212`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_raw_verify_v1.py#L159).
- **Bukti:** Uji manipulasi disengaja pada salinan di `/tmp` membuktikan verifier berhasil menangkap **6/6** manipulasi inti (`T1–T6`: perubahan `Z_paillier`, pemalsuan konsisten `inter+1` lengkap dengan pembaruan SHA-256, pergeseran `rs_eval_per_pair_ms`, pergeseran konsisten `inner+eval+online`, pembalikan `raw_synthetic ok`, manipulasi `per_query online`). Namun dua uji celah (`T7–T8`) lolos `rc = 0`:
  - `T7`: mengubah `offline_clinician_rN_ms` dan `no_precomputation_total_excluding_Z_decrypt_ms` sebesar `+9999 ms` di JSON tidak ditangkap karena baris `204–212` hanya memeriksa 3 dari 7 field `per_query` (tidak mengecek `offline_clinician_rN_ms`, `no_precomputation_total_excluding_Z_decrypt_ms`, `clinician_query_encrypt_online_ms`, `rs_online_ms`, serta nilai `bfv_v4` tertanam).
  - `T8`: mengubah `keygen_ms` dan `micro_rN_crt_key_holder_ms` sebesar `+999 ms` di `raw_timing` (dengan SHA-256 diperbarui) tidak ditangkap karena baris `159` (`if r["tier"]:`) melewatkan seluruh baris tanpa `tier`; konsistensi `clin_query_encrypt_total_ms == offline + online` dan `is_positive_SYNTHETIC` terhadap TSV juga tidak dicek verifier.
  - *(Audit independen reviewer telah memverifikasi seluruh field yang terlewat tersebut pada hasil penuh WP4b-A dengan hasil **0 ketidaksesuaian**.)*
- **Usulan perbaikan:** Bila verifier diperbarui ke `v2`, lengkapi cek 7 field `per_query` (termasuk silang ke JSON BFV v4), cek `keygen_ms` / `micro_crt` dari `raw_timing`, cek `clin_query_encrypt_total == offline + online`, dan cek `is_positive_SYNTHETIC` terhadap TSV.

#### m2 — `[MINOR]` Transparansi `rerandomised = 0` untuk $\tau$ non-primer dan catatan $a = 1$ pada semua $\tau$ primer
- **Lokasi:** [`experiments/scripts/wp4b_paillier_final.py:682-691`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_final.py#L682-L691); [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md:15-72, 85-95`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L15-L72).
- **Bukti:**
  - Re-randomisasi $r_i^N$ dijalankan pada seluruh **31.110** pasangan $\tau$ primer (`rerandomised = 1`), 18 uji tepi, dan kontrol; sedangkan **233.770** baris $\tau$ non-primer dievaluasi tanpa re-randomisasi (`rerandomised = 0` di `_raw_pairs.csv.gz`) untuk menghemat ~1,65 jam tanpa memengaruhi ketepatan plaintext. Kolom mentahnya transparan dan dicek verifier, tetapi `.md` §2 belum menuliskannya.
  - Seluruh 6 $\tau$ primer kebetulan mempunyai $a = 1$ (`1/124, 1/219, 1/45, 1/85, 1/33, 1/59`), sehingga `rs_norm_pow_a_primary_ms` (`3,3–3,7 µs`) tidak melakukan perkalian modular. Pada `raw_timing`, $\tau$ ber-$a$ besar (mis. `516/1547`) menghasilkan `rs_norm_pow_a_other_tau_ms = 0,101–0,104 ms` dan `rs_affine_Z_other_tau_ms = 0,148–0,150 ms` (tetap kecil dibanding `31–63 ms` penjumlahan norma).
- **Usulan perbaikan:** Tambahkan 1 kalimat di §2/§4 laporan (dan catatan kecil di C1) bahwa re-randomisasi dilakukan pada seluruh 31.110 evaluasi $\tau$ primer (dan seluruh uji tepi/kontrol) sementara $\tau$ non-primer berbagi `ct_c` untuk cek ketepatan, serta catat `a = 1` pada $\tau$ primer (`516/1547`: `~0,10 ms` untuk `inv^a`, `~0,15 ms` untuk afin).

#### m3 — `[MINOR]` Risiko *silent skip* pada kontrol serangan REV16b bila seluruh 4 prima kandidat membagi $\varphi(N)$
- **Lokasi:** [`experiments/scripts/wp4b_paillier_final.py:476-480, 1062-1064`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_final.py#L476-L480).
- **Bukti:** Daftar `((1, 4), (2, 5), (1, 6), (2, 9), (1, 10), (4, 9))` hanya menghasilkan 4 nilai prima ganjil unik `a + b ∈ {5, 7, 11, 13}` (`(1, 6)` menduplikasi `7`, `(1, 10)` menduplikasi `11`). Bila `ab is None` (peluang $\approx 0{,}24\%$ untuk kunci acak), kedua boolean kontrol serangan tidak ditambahkan ke `res` sehingga `overall_checks` tetap `exit_code = 0` tanpa menjalankan uji serangan. *(Pada run aktual tidak terjadi: `tau = 2/5` terpilih dan `PASS` 20/20.)*
- **Usulan perbaikan:** Bila skrip direvisi, cari secara dinamis prima ganjil `k` terkecil dengan `gcd(k, phi) == 1` (ambil `(1, k - 1)`), atau gagal keras (`RuntimeError`) bila `ab is None`.

#### m4 — `[MINOR]` Pengayaan kecil pada tabel §7 (*Who sees what*) dan arah komunikasi di §6
- **Lokasi:** [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md:126-147`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L126-L147).
- **Bukti:** Tabel §7 sudah akurat dan jujur, namun tiga rincian akan memperkuat presisi C1:
  1. Baris `RS / cloud`: pada kedua protokol RS/cloud tetap melihat $\tau$ publik (dan identitas/jumlah kueri klinisi; REV16b M1), serta pada BFV C1 kerahasiaan $\mathbf{q}$ di cloud bergantung pada asumsi non-kolusi `cloud ⟂ key holder` (BFV v4 §10).
  2. Baris `query validity`: pada Paillier, selain `q_j ∈ {0,1}`, **Guard 1 (`1 ≤ |q| ≤ w_max`) juga tidak dapat ditegakkan RS** (klinisi jahat mengirim $\mathbf{q} = \mathbf{0}$ langsung mempelajari $|\mathbf{x}_i| = -Z_i/a$ untuk seluruh $N$ pasien dalam 1 kueri; atau $q_j = 2^j$ membuka ~3.050 lokus sekaligus dalam 1 kueri karena ruang plaintext 3072-bit), sementara RS tetap menegakkan keanggotaan grup `gcd(∏C_j, N) = 1` dan konsistensi `⟦|q|⟧`.
  3. Tabel §6 (*Sizes*): arah lalu lintas balasan berbeda secara arsitektural — di Paillier `N × 768 B` (`1,83 MiB` untuk `ALL N=2503`) dikirim RS → klinisi, sedangkan di BFV C1 `N × 257,0 KiB` (`628,3 MiB`) adalah lalu lintas cloud → RS pemegang kunci (klinisi hanya menerima bit).
- **Usulan perbaikan:** Masukkan ketiga catatan ini saat merapikan tabel §6/§7 untuk naskah C1.

#### m5 — `[MINOR]` Provenance SHA-256 `smoke_subset` berbeda dari versi final skrip
- **Lokasi:** [`smoke_subset/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_SMOKE_v1_2026-12-06.md:7`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/smoke_subset/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_SMOKE_v1_2026-12-06.md#L7) vs [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md:7`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L7).
- **Bukti:** `smoke_subset` (`17:18 JST`) merekam SHA-256 skrip `6cc286f2…`, lalu skrip dimodifikasi pada `17:24:45 JST` menjadi `2d7f6018…` sebelum run penuh (`17:44 JST`). Skrip aktif di repositori saat ini (`2d7f6018…`) cocok 100% dengan run penuh. Tidak ada dampak pada keabsahan hasil penuh (`smoke_subset` sendiri sudah berlabel `SMOKE SUBSET — not for any table`).
- **Usulan perbaikan:** Tidak perlu tindakan; dicatat saja sebagai catatan audit provenance.

#### m6 — `[MINOR]` Kosmetik kecil pada interval `signed()` dan pengulangan teks tajuk
- **Lokasi:** [`experiments/scripts/wp4b_paillier_final.py:22, 76, 764`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp4b_paillier_final.py#L22); [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md:3`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.md#L3).
- **Bukti:** (a) Komentar L22 menulis `(-(N-1)/2, (N-1)/2]`, padahal untuk $N$ ganjil fungsi `signed()` (L321–322) memetakan secara simetris ke interval tertutup `[-(N-1)/2, +(N-1)/2]`. (b) Baris 3 `.md` mengulang frasa `(not an implementation-time lower bound)` dua kali berturut-turut.
- **Usulan perbaikan:** Perbaiki saat menyentuh skrip/laporan nanti.

---

## 3. Ringkasan Verifikasi Independen (7 Aspek Brief REV28)

| # | Aspek Brief REV28 | Hasil Verifikasi Independen | Status |
|---|---|---|---|
| **1** | **Kebenaran protokol Paillier** | Audit kode `wp4b_paillier_final.py` + `phe 1.5.0` (`get_random_lt_n`, `raw_encrypt`, `raw_decrypt`). Pembuktian aljabar $\gcd(\prod C_j \bmod N^2, N) = 1 \iff \forall j, \gcd(C_j, N) = 1$ dan uji *live* 3072-bit pada 3 kasus racun (1 lokus kelipatan $p$, 2 lokus kelipatan $p$ & $q$, dan hasil kali $\equiv 0 \pmod{N^2}$): **3/3 tertangkap**. Uji 5 titik batas `signed()` `[-(N-1)/2, +(N-1)/2]`: **LULUS**. Uji CRT `r^N` vs standar (10/10) dan pemetaan `const = 1 + N((-a|x_i|) % N)`: **LULUS**. | **LULUS** |
| **2** | **Pemisahan waktu & keadilan vs BFV v4** | Pemisahan `r^N` offline vs online (klinisi & RS), *warm-up* (`warmup=1` dikecualikan), median/p95/mean/std/min/max (90 seri + `keygen_ms` + `micro_crt`), `clin_query_encrypt_total == offline + online` (60/60), serta kesamaan $N$ dengan BFV v4 (12/12 entri `per_query`): **0 ketidaksesuaian aritmetika**. Ditemukan **M1** (perbedaan kondisi mesin BFV v4 vs Paillier belum diungkap) dan **M2** (bias `N × median` sebesar `9,6%–15,3%` pada `ALL`, serta kejelasan *single-use* offline & `(excl. decrypt)`). | **REVISI (M1, M2)** |
| **3** | **Exactness (264.880 & 292.440 BFV v4)** | Audit independen seluruh **264.880** baris `_raw_pairs.csv.gz` terhadap `X_*.npy`, `pairs_test_seed0_*.tsv` (termasuk `is_positive_SYNTHETIC`), `_exactness.csv`, dan `BFV v4 _raw_pairs.csv.gz`: **0 selisih**, **292.440 / 292.440** baris BFV v4 cocok tepat sekali (`264.880` unik + `27.560` irisan 3 $\tau$ lintas-$t$). Uji *live* Paillier 3072-bit independen dari nol pada kueri nyata `JPT L=4096` baris 9 (`51 pasangan × 9 τ = 459` evaluasi): `bad_plain = 0`, `bad_wp4b = 0`, `bad_bfv = 0`. | **LULUS** |
| **4** | **Verifier & uji manipulasi `/tmp`** | `wp4b_paillier_raw_verify_v1.py` dijalankan langsung: **`VERIFY PASS`** pada run penuh dan `smoke_subset`. Uji manipulasi di `/tmp` (lalu dihapus bersih): **6/6** kasus inti (`T1–T6`) tertangkap (`rc = 1`); 2 uji celah (`T7–T8`) mengungkap cakupan parsial (**m1**). | **LULUS (catatan m1)** |
| **5** | **Kontrol SYNTHETIC (REV16b & tepi 500)** | Seluruh 23 baris `_raw_synthetic.csv.gz` cocok. Uji *live* 3072-bit independen: serangan `r_j = p_j` memulihkan `20/20` `supp(x_i)` eksak (`rem = 1`) tanpa re-randomisasi dan gagal total dengan `r^N`; serangan 1 lokus `r_{j*} = 2` terkonfirmasi bekerja bahkan untuk `a+b` genap (`a+b = 4`). Seluruh 18 kasus vektor tepi `|q|=|x_i|=500` (9 `EDGE_TAUS`, termasuk 5 kontrol *wrap* BFV) dan batas `Z ∈ {0, −1, +1}`: **0 selisih**. | **LULUS (catatan m3)** |
| **6** | **Klaim, sitasi, & tabel *who sees what*** | Label `PROTOCOL-STEP LOWER BOUND` jelas; 0 klaim "Paillier lebih cepat" atau klaim baru; sitasi & DOI `EdalatNejad et al. 2023 (doi:10.56553/popets-2023-0091, Fig. 8)` & `Salem et al. 2019 (doi:10.2478/popets-2019-0004)` cocok `CLAUDE.md` §4; `Titus et al. 2018` ditandai `[PERLU VERIFIKASI]` dengan tepat; asimetri model (klinisi melihat $Z_i$, tanpa cek biner) dinyatakan jelas di §7 & §9. | **LULUS (catatan m4)** |
| **7** | **Kondisi mesin, label, & PNG 16–19** | Label `REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in` konsisten di folder, nama berkas, teks `.md`, dan PNG `16–19`. Seluruh 4 PNG diperiksa langsung: tajam, bebas *overprint*, cocok dengan `process_log/16..19_*.txt`. Pengungkapan lintas-run kondisi mesin BFV v4 dicatat di **M1**. | **REVISI (M1)** |

---

## 4. Daftar Angka yang Aman Dikutip di C1

Seluruh angka berikut berasal langsung dari [`experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_2026-12-06/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v1_2026-12-06.json) (dan verifikasi mentah `_raw_*.csv.gz`), berlabel **REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in (PLA2G6, M=4, m=2, p=1,0, seed 0)**, serta wajib dikutip bersama kualifikasi: **(i) *protocol-step lower bound* (`phe 1.5.0` / `gmpy2 2.3.2`, Python, 1 thread, tanpa enkripsi CRT maupun *packing*)**, **(ii) tanpa pelepasan 1-bit (klinisi mendekripsi $Z_i$ eksak) dan tanpa cek biner/Guard 1 atas $\mathbf{q}$**, dan **(iii) pengukuran desktop bersama `powersave` (run terpisah dari BFV v4)**.

### A. Parameter, Ketepatan, & Kontrol (100% Aman — Independen dari Kondisi Mesin)
- **Parameter Paillier:** modulus 3072-bit ($\approx 128$-bit keamanan klasik), $g = 1 + N$, ukuran ciphertext tetap **768 B** (`384 B` kunci publik $N$).
- **Ukuran komunikasi & penyimpanan (tanpa *framing*):**
  - Unggahan kueri ($L$ ciphertext): **3.072,0 KiB (3,0 MiB)** untuk $L = 4096$ (`12,0×` BFV `256,8 KiB`); **6.144,0 KiB (6,0 MiB)** untuk $L = 8192$ (`23,9×` BFV `256,8 KiB`).
  - Balasan per rekam ($\llbracket Z_i \rrbracket$, RS → klinisi): **768 B** (vs BFV `257,0 KiB` cloud → RS pemegang kunci).
  - Penyimpanan RS per rekam: **plaintext $\mathbf{x}_i$** (vs BFV `513,7 KiB`/pasien terenkripsi di cloud).
- **Ketepatan & kesetaraan fungsi:** **0 ketidaksesuaian** pada seluruh **264.880** evaluasi pasangan × $\tau$ (52 kombinasi tier × $L$ × $\tau$) terhadap plaintext `Fraction`, dan **0 ketidaksesuaian** terhadap seluruh **292.440 / 292.440** baris BFV v4 (`|Z| ≤ 167.185 ≪ N/2`); seluruh 18 kasus vektor tepi sintetis $|\mathbf{q}| = |\mathbf{x}_i| = 500$ (termasuk 5 $\tau$ yang *wrap* di BFV) tepat `18/18`.
- **Kontrol keamanan re-randomisasi (SYNTHETIC, $L = 200$, $|\mathbf{x}_i| = 20$, $\tau = 2/5$):** tanpa $r_i^N$, serangan `r_j = p_j` (REV16b) memulihkan **20/20 (100%)** $\text{supp}(\mathbf{x}_i)$ dalam 1 kueri; dengan $r_i^N$, pemulihan gagal total sementara $Z_i = -44$ tetap eksak.

### B. Latensi per Operasi (Median / p95, `OMP_NUM_THREADS=1`, `i5-9400`, `powersave`, `ru_majflt = 0`)
- **Pembangkitan kunci (3072-bit, $n = 5$):** median **166,0 ms** (p95 `228,0 ms`).
- **Enkripsi kueri klinisi ($n = 10$ per konfig):**
  - *Offline* per kueri ($L \times r_j^N$, sekali pakai): **104,3–104,4 s** (`L = 4096`, p95 `105,1–105,8 s`); **208,4–208,7 s** (`L = 8192`, p95 `209,2–210,5 s`).
  - *Online* per kueri ($(1 + N q_j) r_j^N$): **2,17–2,45 ms** (`L = 4096`); **4,24–4,83 ms** (`L = 8192`).
  - *(Mikro-benchmark opsional pemegang kunci saja, $n = 200$, tidak masuk tabel utama: satu $r^N$ standar **25,42 ms** vs CRT **14,01 ms** [`~1,8×` lebih cepat].)*
- **Langkah RS sekali per kueri ($\llbracket |\mathbf{q}| \rrbracket = \prod C_j$ + `gcd` + `invert` + `inv^a`, $n = 10$, $a = 1$):** **31,3–31,7 ms** (`L = 4096`); **62,6–63,7 ms** (`L = 8192`) — didominasi penjumlahan norma (`31,2–31,6 ms` / `62,5–63,6 ms`); `gcd` `0,031 ms`, `invert` `0,066 ms`, `inv^a` `0,0035 ms` untuk $a = 1$ (`~0,10 ms` untuk $a = 516$).
- **Evaluasi RS per rekam (median / p95; bergantung pada $|\mathbf{x}_i|$):**
  - Evaluasi afin tanpa re-randomisasi (`rs_eval_per_pair_ms`): JPT **0,621 / 0,762 ms** (`L=4096`), **1,119 / 1,375 ms** (`L=8192`); EAS **0,224 / 0,302 ms**, **0,356 / 0,485 ms**; ALL **0,133 / 0,249 ms** (mean `0,150`), **0,195 / 0,415 ms** (mean `0,230`).
  - Re-randomisasi $r_i^N$ per rekam: **25,40–25,47 ms** *offline* (p95 `25,83–25,98 ms`; sekali pakai per rekam × kueri) + **0,012 ms** perkalian *online*.
  - Total RS *online* per rekam (`rs_online_per_pair_ms`): JPT **0,633 / 0,774 ms** (`L=4096`), **1,131 / 1,387 ms** (`L=8192`); EAS **0,236 / 0,314 ms**, **0,368 / 0,497 ms**; ALL **0,145 / 0,261 ms** (mean `0,162`), **0,207 / 0,428 ms** (mean `0,242`).
- **Dekripsi $Z_i$ oleh klinisi (CRT `phe`):** median **7,23–7,27 ms/rekam** (p95 `7,36–7,45 ms`).

### C. Ringkasan per Kueri untuk $N_{\text{penuh}}$ (Sertakan Pembedaan *Online* vs *Offline* Sekali-Pakai + Dekripsi)
Untuk `ALL`, kutip estimasi berbasis **`N × mean`** (bebas bias kemiringan $|\mathbf{x}_i|$, **M2**) — atau keduanya dengan penjelasan:

| Tier & $L$ | $N$ | Paillier *online* excl. dec (`N×med` / **`N×mean`**) | + $N \times$ dekripsi klinisi | *Offline* per kueri (klinisi + RS, sekali pakai) | Total tanpa prahitung (excl. dec / incl. dec) | BFV v4 *online* $t=1032193$ (+ dec) *(run terpisah, M1)* |
|---|---:|---:|---:|---:|---:|---:|
| JPT 4096 | 104 | 99,9 / **100,1 ms** | 752,0 ms | 104,4 s + 2,65 s = **107,1 s** | 107,2 s / **107,9 s** | 2,45 s (+ 0,064 s) |
| JPT 8192 | 104 | 186,1 / **186,5 ms** | 756,6 ms | 208,5 s + 2,64 s = **211,2 s** | 211,4 s / **212,1 s** | 2,59 s (+ 0,064 s) |
| EAS 4096 | 504 | 152,4 / **154,3 ms** | 3,65 s | 104,3 s + 12,82 s = **117,1 s** | 117,3 s / **120,9 s** | 11,51 s (+ 0,311 s) |
| EAS 8192 | 504 | 252,4 / **255,3 ms** | 3,66 s | 208,7 s + 12,82 s = **221,5 s** | 221,7 s / **225,4 s** | 12,11 s (+ 0,310 s) |
| ALL 4096 | 2478 | 393,0 / **434,4 ms** | 17,91 s | 104,3 s + 63,05 s = **167,4 s** | 167,8 s / **185,7 s** | 56,03 s (+ 1,522 s) |
| ALL 8192 | 2503 | 583,8 / **673,0 ms** | 18,20 s | 208,4 s + 63,58 s = **272,0 s** | 272,6 s / **290,8 s** | 59,94 s (+ 1,544 s) |

*Catatan penting untuk naskah C1:* Jangan pernah mengutip kolom `Paillier online (0,10–0,67 s)` secara terpisah tanpa menyertakan kolom dekripsi klinisi (`0,75–18,20 s`) dan prahitung sekali-pakai per kueri (`107,1–272,0 s`), serta keterbatasan privasi/keamanan (klinisi melihat $Z_i$, tanpa cek biner/Guard 1, DB plaintext di RS).
