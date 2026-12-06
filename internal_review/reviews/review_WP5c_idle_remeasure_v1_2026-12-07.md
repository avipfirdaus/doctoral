# Review Independen (REV30) — WP5c: Ukur Ulang Latensi *Idle* (BFV + Paillier) dan Generator C1 v3

- **Tanggal review:** 2026-12-07
- **Reviewer:** Thread review independen Antigravity (Gemini 4 Neon XHigh, *read-only* di luar berkas ini; bukan penulis)
- **Penulis:** Thread Claude Opus (WP5c)
- **Brief acuan:** [`research_management/task_specs/WP5c_idle_latency_remeasure.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/WP5c_idle_latency_remeasure.md) (termasuk revisi syarat mesin 2026-12-07 dan aturan "tanpa kode internal") dan [`research_management/task_specs/REV30_review_WP5c.md`](file:///home/vipkas/Documents/doctoral/research_management/task_specs/REV30_review_WP5c.md)
- **Objek yang direview:**
  - Laporan & perbandingan WP5c: [`experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_idle_remeasure_report_v1_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_idle_remeasure_report_v1_2026-12-07.md), [`wp5c_latency_comparison_v1_2026-12-07.{csv,md}`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_latency_comparison_v1_2026-12-07.csv), `process_log/01..09_*.txt`
  - Hasil *idle* BFV & Paillier: [`experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07.json) dan [`experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.json) (termasuk `wp5c_wrapper_{run,report}.json` dan `process_log/machine_samples_during_*.tsv`)
  - Pembungkus & uji: [`experiments/scripts/wp5c_paillier_idle_wrapper_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_paillier_idle_wrapper_v1.py), [`experiments/scripts/wp5c_internal_code_tamper_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_internal_code_tamper_v1.py), [`experiments/scripts/wp5c_machine_state_sample_v1.sh`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_machine_state_sample_v1.sh), [`experiments/scripts/wp5c_compare_idle_vs_2026-12-06_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_compare_idle_vs_2026-12-06_v1.py)
  - Generator v3 (dibandingkan dengan v2 yang diterima di [`review_WP5a_C1_figures_tables_v1_recheck_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/internal_review/reviews/review_WP5a_C1_figures_tables_v1_recheck_2026-12-07.md)): [`scripts/figures/generate_c1_tables_v3.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v3.py), [`scripts/figures/generate_c1_figures_v3.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_figures_v3.py), keluaran [`experiments/results/c1_tables_v3_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/c1_tables_numbers.json), dan [`figures/C1_*_v3_2026-12-07.{svg,pdf,png}`](file:///home/vipkas/Documents/doctoral/figures/C1_Cost_per_Query_vs_N_v3_2026-12-07.png)
  - PNG proses 38–53 di [`experiments/figures/process_log_2026-12-07/`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-07/)
- **Pembanding:** Run 2026-12-06 (WP4 v4, WP4b-A v2) dan WP5a v2 (`2026-12-07`).
- **Kepatuhan batas CPU & *hygiene*:** Tidak ada benchmark ulang. Semua pemeriksaan dijalankan dengan `OMP_NUM_THREADS=1 nice -n 19`, seluruh keluaran uji diarahkan ke direktori sementara di luar repositori. Tidak memasang paket; tidak mengubah berkas lain; tidak commit/push.

---

## 1. Putusan

**PUTUSAN: `TERIMA`** *(0 `KRITIS`, 0 `MAYOR`, 5 `MINOR` non-pemblokir [`m1–m5`])*

Ringkasan eksekutif:
1. **Integritas eksperimen & skrip kanonik (100% utuh):** `git diff --stat` kosong (`0` berkas terlacak diubah). SHA-256 ketiga skrip kanonik (`wp4_bfv_singlekey_openfhe_v4.py`, `wp4b_paillier_final.py`, `wp4b_paillier_report_v2.py`) identik persis dengan run 2026-12-06; argumen identik selain `--out-dir`; pembungkus Paillier hanya mengganti konstanta path BFV (dan `note` pada laporan) tanpa menyentuh logika maupun pengukuran waktu.
2. **Kebenaran & verifikasi independen (0 *mismatch*):** Kedua verifier dijalankan ulang secara independen — BFV (`wp4_raw_data_verify_v2.py`): **`RESULT: ALL PASS`** (`0` *mismatch* pada `292.440` baris `raw_pairs` dan `1.473` baris `raw_synthetic`); Paillier (`wp4b_paillier_raw_verify_v2.py`): **`VERIFY PASS`** (`48/48` cek lulus; `0` *mismatch* terhadap plaintext pada `264.880` evaluasi dan `0` *mismatch* terhadap **run BFV *idle* 2026-12-07** pada `292.440/292.440` baris yang dicocokkan tepat satu kali).
3. **Kondisi mesin memenuhi brief revisi 2026-12-07:** Dalam `240` sampel per menit (`35` BFV + `205` Paillier), `MemAvailable` berada di `19,56–20,03 GiB` (`≥ 8 GiB`), `SwapUsed` statis di `1,3585–1,3587 GiB` (`Δ ≤ 196 KiB`), `vmstat si/so = 0/0` pada `239/240` sampel (`1` sampel BFV `si = 8 KiB/s, so = 0` oleh proses lain karena `ru_majflt = 0`), `CPU/wall = 99,92%` pada kedua run, dan governor tetap `powersave` (dicatat jujur tanpa `sudo`). Selisih latensi terhadap 2026-12-06 kecil (`|Δ mean|` median `0,35%`, seluruh 8 operasi utama dalam `−0,88%` s.d. `+0,85%`), mengonfirmasi kondisi *swap-full* BFV 12-06 tidak mendistorsi latensi *single-thread* secara terukur.
4. **Ketepatan angka v3, kontrol negatif, kebersihan kode internal, dan reprodusibilitas:**
   - Re-komputasi independen mengonfirmasi **`28/28` sel waktu T3A**, **`36/36` sel T3B**, dan **`60/60` titik F3** cocok eksak (`galat maks = 1,0e-7 s`) pada satu basis `N × mean`; **`175/175` sel non-T3** dan **`261/261` angka non-F3** identik `100%` dengan v2; seluruh `45/45` sampel audit (§4: `30` T3/F3 + `15` non-latensi) cocok eksak dengan berkas sumber mentah.
   - Kontrol negatif generator v3 dengan input 2026-12-06 menulis *"The machine was not idle during the BFV run (BFV: swap full); latencies are to be re-measured..."*, sedangkan keluaran v3 *idle* menghapus frasa *"to be re-measured"* di semua `.tex`/`.md`.
   - `0` kemunculan kode internal (`WP[0-9]|REV[0-9]|PATCH[0-9]|LEAK1|C1`) di seluruh `5` berkas `.tex`, `4` `.svg`, metadata `4` `.pdf` (tanpa `/Author` maupun `avip`), dan metadata `4` `.png`; uji *tamper* *end-to-end* pada `generate_c1_tables_v3.py` dan `generate_c1_figures_v3.py` keduanya gagal keras (`exit code 1`).
   - Dua eksekusi ulang independen (`runA`, `runB`) ke direktori sementara menghasilkan **`23/24` berkas identik byte-for-byte** (`runA == runB == repo`); berkas ke-24 (`c1_figures_numbers.json`) identik `100%` setelah normalisasi path `--fig-dir`.
5. **Kesiapan lanjut:** Hasil *idle* dan artefak generator **v3** (`experiments/results/c1_tables_v3_2026-12-07/` dan `figures/C1_*_v3_2026-12-07.*`) **diterima** dan siap dipakai langsung oleh naskah induk C1 (WP5b), serta berkas WP5a v2 sudah layak diusulkan ke `_archive/` saat disetujui `@avip`. Lima temuan `MINOR` (`m1–m5`) di §3 bersifat non-pemblokir dan tidak memerlukan benchmark ulang.

---

## 2. Ringkasan Audit 8 Butir Pemeriksaan

| # | Butir Pemeriksaan | Status | Bukti Utama Verifikasi Independen |
|---|---|---|---|
| **1** | Skrip kanonik tidak berubah (`sha256` & argumen) + isolasi pembungkus Paillier | **LULUS** | `git diff --stat` kosong. SHA-256 disk == JSON 12-06 == JSON 12-07: BFV `10fb1464e989b913…`, Paillier `2d7f6018bfc14d9e…`, Paillier report v2 `3561d90984296497…`. Argumen identik selain `out_dir`. Pembungkus [`wp5c_paillier_idle_wrapper_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_paillier_idle_wrapper_v1.py) (`5feb5cac…`) memuat modul via `importlib`, mengganti hanya `BFV_V4_JSON` (run) atau `BFV_TRANSCRIPT` + `machine_compare()["note"]` (report), lalu memanggil `mod.main()`; semua timer (`t_all`, `cpu_all`, `perf_counter`) mulai di dalam `main()`, tidak ada kode terukur di *import time*; 24 berkas input bersama identik, berkas ke-25 menunjuk JSON BFV *idle* 12-07. |
| **2** | Kondisi mesin (sampel per menit, `si/so`, `MemAvailable`, swap, `majflt`, `CPU/wall`) vs brief revisi | **LULUS** *(catatan `m1`, `m4`)* | BFV (`35` sampel, 01:11–01:45 JST): `MemAvailable` `19,56–19,67 GiB`, `SwapUsed` `1,3587 GiB` (`Δ = 8 KiB`), `si/so = 0/0` di `34/35` sampel (`1` sampel 01:43:30 `si = 8 KiB/s, so = 0`), `load1` median `1,82` / maks `2,95` (JSON `0,81–2,38`), `CPU/wall = 99,92%`, `ru_majflt = 0`, `powersave`. Paillier (`205` sampel, 01:46–05:11 JST): `MemAvailable` `19,81–20,03 GiB`, `SwapUsed` `1,3585–1,3587 GiB` (`Δ = 196 KiB`), `si/so = 0/0` di `205/205` sampel, `load1` median `1,60` / maks `3,14` (JSON `1,44–1,87`; satu baris log kueri 8/10 `JPT_L8192` mencatat `load 3,26` dengan `q_enc = 208,4 s` vs `208,1–208,3 s`), `CPU/wall = 99,92%`, `ru_majflt = 0`, `powersave`. Memenuhi syarat revisi brief (`si/so ≈ 0`, `MemAvailable ≥ 8 GiB`); bukan mesin laboratorium khusus (*shared desktop* dengan beban latar GUI/agen yang diungkap jujur). |
| **3** | Perubahan kriteria *idle* di generator v3 + kontrol negatif input 12-06 | **LULUS DENGAN CATATAN** (`m1`) | Kontrol negatif dengan input 2026-12-06 berjalan sukses dan mencetak di [`T3.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/T3.tex) & [`C1_figure_captions.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/C1_figure_captions.tex) versi uji: *"The machine was not idle during the BFV run (BFV: swap full); latencies are to be re-measured in one session on an idle machine."* Kriteria v3 selaras dengan brief revisi 2026-12-07 dan tidak menyembunyikan `powersave`, `1,36 GiB` swap, maupun rentang `loadavg1`, tetapi memiliki 4 celah *edge-case* logika & redaksi sedikit terlalu kuat pada frasa *"swap traffic or CPU contention"* (rincian di `m1`). |
| **4** | Verifier independen BFV & Paillier (dijalankan ulang) | **LULUS** | Dijalankan ulang (`OMP_NUM_THREADS=1 nice -n 19`): `wp4_raw_data_verify_v2.py` → `RESULT: ALL PASS` (`rc = 0`, `292.440` pasangan, `1.473` sintetis, `312` grup waktu, `42` input SHA-256 cocok); `wp4b_paillier_raw_verify_v2.py` → `VERIFY PASS` (`rc = 0`, `48/48` PASS, `264.880` pasangan vs plaintext, `292.440/292.440` baris BFV *idle* cocok tepat satu kali dari `js["bfv_v4_raw_pairs"]` tanpa hard-code `2026-12-06`, `686.824` baris waktu, `234` nilai v2, `25` input SHA-256 cocok). |
| **5** | Angka v3 vs sumber *idle* (`N × mean`) & identitas non-latensi vs v2 | **LULUS** | Semua `28` sel waktu T3A, `36` sel T3B, dan `60` titik F3 cocok eksak (`err ≤ 1,0e-7 s`); overhead dekripsi BFV `2,387%–2,726%` cocok dengan keterangan F3 (`2.4–2.7%`). `0` selisih nilai pada `175` sel non-T3 dan `261` angka non-F3 vs v2. Geometri SVG F3 memiliki `28` `<polyline>` (24 segmen 2-titik per-tier + 4 garis legenda, 0 garis lintas-tier); inspeksi visual 4 PNG v3 tajam tanpa tumpang tindih/potong. Tabel `45` sampel audit (`30` T3/F3 + `15` lain) di §4. |
| **6** | Bebas kode internal (`.tex`, keterangan, SVG/PDF/PNG metadata) + uji *tamper* + PNG proses 38–53 | **LULUS** *(catatan `m2`, `m5`)* | `0` hit regex `WP[0-9]|REV[0-9]|PATCH[0-9]|LEAK1|C1` dan `0` hit `"to be re-measured"`/`"not idle"` pada `5` `.tex`, `4` `.svg`, metadata `4` `.pdf` (`pdfinfo` + biner tanpa `/Author`/`avip`), dan metadata `4` `.png` (`text == {'Title': ...}`). Uji *tamper* [`wp5c_internal_code_tamper_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_internal_code_tamper_v1.py) menangkap `6/6` string berkode + `3/3` bersih + `9/9` berkas; uji *tamper* *end-to-end* independen (injeksi `WP4` di JSON BFV & `C1` di judul F1) menghentikan kedua generator dengan `exit code 1`. Ke-16 PNG `38–53` utuh dan terbaca; catatan `m2` (`/tmp/claude-1000` di log `06`/`08` & PNG `50`/`52`) dan `m5` (kode keluar skrip *tamper* & cakupan regex). |
| **7** | Reprodusibilitas generator v3 (2 run → SHA-256 identik) | **LULUS** | Eksekusi independen `runA` & `runB` ke folder sementara: **`23/24` berkas identik byte-for-byte** (`runA == runB == repo`, termasuk semua `.tex`, `.md`, `c1_tables_numbers.json`, dan `12` berkas SVG/PDF/PNG). Berkas ke-24 (`c1_figures_numbers.json`) berbeda hanya pada 4 path `--fig-dir` dan identik `100%` (`A == B == repo`) pascanormalisasi nama berkas. |
| **8** | Teks template sisa pada laporan Paillier v2 (§5, §9, §11) | **MINOR** (`m3`) | Kalimat tetap dari `wp4b_paillier_report_v2.py` (tidak diedit demi menjaga SHA-256 kanonik) di [`wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.md) §5/§9/§11 memang menyesatkan jika dibaca terpisah dari laporan WP5c §6, tetapi **tidak berdampak** ke JSON angka maupun tabel/gambar C1. |

---

## 3. Temuan Bernomor (`0` Kritis, `0` Mayor, `5` Minor Non-Pemblokir)

### m1 — [Minor] Celah *edge-case* pada logika `machine_conditions()` v3 dan redaksi sedikit terlalu kuat (*"swap traffic or CPU contention"*)

- **Lokasi:**
  - [`scripts/figures/generate_c1_tables_v3.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v3.py#L187-L231) (`machine_conditions()`)
  - [`experiments/results/c1_tables_v3_2026-12-07/T3.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/T3.tex#L48) dan [`experiments/results/c1_tables_v3_2026-12-07/C1_figure_captions.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/C1_figure_captions.tex#L4)
- **Bukti:**
  1. **4 *edge-case* logika yang diuji langsung pada salinan JSON di memori:**
     - **Edge A (`SwapTotal == 0`, mesin tanpa swap):** Ketika `SwapTotal_kib = SwapFree_kib = 0`, `r["swap_free_GiB_min_start_end"] = 0.0 < 1.0` sehingga generator keliru menandai `busy_runs = ['BFV']` dengan alasan `['swap full']` pada mesin yang justru menonaktifkan swap.
     - **Edge B (lonjakan swap di tengah run):** Baris 196 & 202 hanya memeriksa `env_start` dan `end_state`, tidak memeriksa `SwapFree_kib` per-konfigurasi (padahal tersedia di `configs[*].resources`). Simulasi mengisi swap hingga `SwapFree = 200 MiB` pada 4 konfigurasi tengah lalu kembali normal di akhir tetap lulus dengan `busy_runs = []`.
     - **Edge C (beban CPU paralel tinggi pada multi-core):** `loadavg1` tidak lagi diperiksa sama sekali dalam `not_idle_reasons`. Simulasi `loadavg1 = 5.5–5.8` (pada CPU 6-core) dengan `CPU/wall = 99.92%` tetap lulus `busy_runs = []` dan mencetak *"Neither run showed ... CPU contention"*, padahal beban paralel di core lain dapat menimbulkan kontensi cache L3, bus memori, dan penurunan frekuensi *Turbo Boost* tanpa menurunkan rasio penjadwalan *single-thread* `CPU/wall`.
     - **Edge D (starvasi pada satu konfigurasi pendek):** `cpu_over_wall_pct` hanya dihitung dari total keseluruhan run (`js["process_cpu_s"] / js["wall_s"]`), bukan minimum per konfigurasi. Menurunkan satu konfigurasi JPT menjadi `70%` CPU (`+15 s` *wall*) menghasilkan total run `99,20%` yang tetap lulus `busy_runs = []`.
  2. **Nuansa redaksi pada keluaran naskah:** Pada [`T3.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/T3.tex#L48) dan caption F3 ([`C1_figure_captions.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/C1_figure_captions.tex#L4)), kalimat *"Neither run showed memory pressure, swap traffic or CPU contention: ... swap in use changed by at most 0.05 GiB during each run (idle swap pages only), no major page faults, process CPU time / wall 99.92 / 99.92 %; the 1-min load average includes the benchmark itself"* muncul tepat setelah `governor powersave / powersave` dan `1-min load average 0.81–2.38 / 1.44–1.87`. Pada sampel per menit eksternal ([`machine_samples_during_bfv.tsv`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/process_log/machine_samples_during_bfv.tsv#L33)), terdapat 1 dari 35 sampel BFV dengan `si/so = 8/0` KiB/s (dari proses lain karena `ru_majflt = 0`) serta puncak `load1` `2,95` (BFV) / `3,14` (Paillier, dan `3,26` pada 1 baris log kueri) akibat aktivitas desktop latar (`ghostex+` dll.).
  3. **Mengapa tetap `MINOR` (bukan `MAYOR`):** Pada run *idle* 2026-12-07 yang sebenarnya, seluruh `18` konfigurasi memang memiliki `SwapFree` statis (`Δ ≤ 196 KiB`) dan `process_cpu_s / wall_s ≥ 99,80%`; `239/240` sampel per menit `si/so = 0/0`; stabilitas latensi terbukti sangat ketat (selisih `|Δ mean|` operasi utama `≤ 0,88%` vs 12-06, `std` `server_eval_per_pair_ms` ALL L=8192 justru membaik `0,386 → 0,235 ms`); dan fakta `powersave`, `1,36 GiB` swap, serta rentang `loadavg1` sudah diungkap secara transparan tepat di kalimat sebelumnya.
- **Usulan:**
  - Saat menyusun prosa bagian *Experimental Setup* di naskah C1 (WP5b), tulis secara akurat bahwa eksperimen dijalankan pada *shared desktop* (bukan *dedicated server*) tanpa beban paralel berat, dengan `powersave` dan *idle swap* `1,36 GiB` yang dicatat, tanpa *major page fault* maupun starvasi penjadwalan CPU (`CPU/wall = 99,92%`).
  - Bila generator suatu saat dinaikkan ke v4: (i) tambahkan syarat `r["swap_total_GiB"] > 0` sebelum cek `swap full`; (ii) hitung `SwapFree` min/max dan `CPU/wall` min di seluruh `configs[*]`; (iii) ubah frasa *"swap traffic or CPU contention"* menjadi *"process page faults or CPU scheduling starvation"* dan tambahkan catatan bahwa `1-min load` mencakup benchmark serta aktivitas latar desktop.

---

### m2 — [Minor] Nama alat (`/tmp/claude-1000`) muncul kembali di transkrip dan PNG proses *run 2* (pengulangan REV29 `m6`)

- **Lokasi:**
  - [`experiments/results/wp5c_idle_remeasure_2026-12-07/process_log/06_c1_v3_run2.txt`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/process_log/06_c1_v3_run2.txt#L2-L14) dan [`08_c1_v3_run2_final.txt`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/process_log/08_c1_v3_run2_final.txt#L2-L14)
  - [`experiments/figures/process_log_2026-12-07/50_wp5c_c1_v3_run2_v1_2026-12-07.png`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-07/50_wp5c_c1_v3_run2_v1_2026-12-07.png) dan [`52_wp5c_c1_v3_run2_final_v1_2026-12-07.png`](file:///home/vipkas/Documents/doctoral/experiments/figures/process_log_2026-12-07/52_wp5c_c1_v3_run2_final_v1_2026-12-07.png)
- **Bukti:** Inspeksi teks dan visual PNG `52` menunjukkan argumen `--out-dir /tmp/claude-1000/s/498031477380/scratchpad/run2/tables` dan `--fig-dir /tmp/claude-1000/s/498031477380/scratchpad/run2/fig` tercetak di 7 baris pada masing-masing transkrip (`06` dan `08`) serta di dalam tangkapan layar PNG `50` dan `52`. Hal ini mengulang temuan minor `m6` dari REV29 (`CLAUDE.md` §5D.7 tentang kebersihan path dari nama alat AI; pada PATCH29 sebelumnya sudah dihindari dengan `$(mktemp -d)`). *(Catatan: kemunculan `ghostex+`/`claude` pada baris keluaran `top` di `01_machine_state_before.txt` adalah telemetri OS nyata saat pengukuran, jadi wajar dan tidak dianggap pelanggaran.)*
- **Usulan:** Tidak memblokir penggunaan keluaran v3 karena hanya ada pada log proses internal (bukan pada `.tex`, `.svg`, `.pdf`, atau `.png` naskah). Sebelum berkas WP5c di-commit, pertimbangkan menjalankan ulang satu tangkapan log *run 2* ke `$(mktemp -d)` (atau biarkan bila dianggap log historis sesuai `CLAUDE.md` §5D.5, namun hindari `/tmp/claude-1000` pada tangkapan berikutnya).

---

### m3 — [Minor] Teks template sisa tahun/kondisi 2026-12-06 pada laporan Paillier v2 (§5, §9, §11)

- **Lokasi:** [`experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4b_paillier_SYNTHETIC_spikein_REAL_bg_v2_2026-12-07.md#L109) (§5 baris 109, §9 baris 209, §11 baris 237, §13 baris 246)
- **Bukti:** Karena `wp4b_paillier_report_v2.py` dijalankan tanpa diubah (sesuai mandat brief agar SHA-256 kanonik tetap `3561d909…`), keluaran `.md` memuat kalimat tetap dari 2026-12-06 yang bertentangan dengan data *idle* 2026-12-07 di berkas yang sama:
  - §5 baris 109 menulis tajuk tebal `**Separate runs, different machine state (REV28 M1).**` tepat sebelum angka swap identik `6.64→6.64` vs `6.64→6.64 GiB` dan catatan pengganti *wrapper* (`Two runs back to back in one session on 2026-12-07...`).
  - §9 baris 209 menulis `BFV v4 and Paillier are separate runs with different swap/memory state (§5, §8)`, bertentangan dengan tabel §8 baris 194–195 (`swap free 6.64→6.64` keduanya, `MemAvailable 19.6–19.7` vs `19.9–20.0 GiB`).
  - §11 baris 237 merujuk `The smoke subset (smoke_subset/, ... sha256 6cc286f2…)` padahal folder `smoke_subset/` tidak ada di direktori *idle* 2026-12-07.
- **Penilaian (butir 8 brief):** **Berpotensi menyesatkan hanya bila `.md` tersebut dibaca berdiri sendiri** tanpa membaca [`wp5c_idle_remeasure_report_v1_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_idle_remeasure_report_v1_2026-12-07.md#L106-L109) §6 atau [`wp5c_wrapper_report.json`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp5c_wrapper_report.json). **Nol dampak** terhadap angka JSON, verifier, maupun tabel/gambar C1 v3 (generator hanya membaca nilai numerik JSON, bukan teks Markdown tersebut).
- **Usulan:** Jangan mengedit skrip kanonik maupun `.md` terverifikasi; cukup tambahkan satu berkas pengantar singkat (mis. `README_wp5c_template_note.md`, 5 baris) di dalam folder `wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/` — atau catat di `STATUS.md` — yang menunjuk ke `wp5c_idle_remeasure_report_v1_2026-12-07.md` §6 untuk pembaca mandiri.

---

### m4 — [Minor] Ketidaktepatan statistik & redaksi kecil pada laporan WP5c §2 dan §4

- **Lokasi:** [`experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_idle_remeasure_report_v1_2026-12-07.md`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_idle_remeasure_report_v1_2026-12-07.md#L37-L63) (§2 baris 38, §4 baris 51–62)
- **Bukti:**
  1. **Median untuk `n` genap (`n = 12` dan `n = 6`):** Tabel §4 (baris 53–60) memakai elemen tengah-atas `sorted(vals)[len(vals)//2]` alih-alih median standar `statistics.median(vals)` (rerata dua elemen tengah). Akibatnya semua 8 nilai median bergeser kecil, dan untuk `Paillier RS eval per pair` tandanya terbalik:
     - `BFV server eval per pair`: tertulis `−0.14%`, median benar **`−0.19%`**;
     - `BFV query encrypt`: tertulis `−0.24%`, median benar **`−0.29%`**;
     - `BFV binary check k = 3`: tertulis `−0.12%`, median benar **`−0.14%`**;
     - `BFV decrypt Z`: tertulis `−0.16%`, median benar **`−0.24%`**;
     - `Paillier RS eval per pair`: tertulis `+0.08%`, median benar **`−0.10%`**;
     - `Paillier clin r^N offline`: tertulis `+0.07%`, median benar **`+0.01%`**;
     - `Paillier rerand r^N offline`: tertulis `+0.19%`, median benar **`+0.15%`**;
     - `Paillier clin decrypt Z`: tertulis `+0.26%`, median benar **`+0.24%`**.
     *(Pada `wp5c_compare_idle_vs_2026-12-06_v1.py:98`, shortcut `sorted(d)[len(d)//2]` kebetulan sama dengan median eksak `0,350%` untuk 402 baris.)*
  2. **Baris > ±5% & satuan (§4 baris 62):** Tertulis *"The only rows above ±5 % are sub-microsecond operations (`rs_norm_pow_a_primary_ms`, ≈ 0.0035 ms) and `rs_gcd_check_ms` (≈ 0.03 ms)"*. Secara akurat: `0,0035 ms = 3,5 µs` adalah skala **mikrodetik** (bukan *sub-microsecond* `< 0,001 ms`), dan `rs_gcd_check_ms` tidak memiliki satu pun baris `|diff_mean_pct| > 5%` maupun `|diff_median_pct| > 5%` (maks `|diff_mean_pct| = 4,02%` pada `ALL L=8192`). Keempat baris `|diff_mean_pct| > 5%` pada [`wp5c_latency_comparison_v1_2026-12-07.csv`](file:///home/vipkas/Documents/doctoral/experiments/results/wp5c_idle_remeasure_2026-12-07/wp5c_latency_comparison_v1_2026-12-07.csv) seluruhnya adalah `rs_norm_pow_a_primary_ms` (`+11,76%`, `+6,06%`, `+6,06%`, `−5,41%`).
  3. **Beban latar `ghostex+` & puncak `load` (§2 baris 38):** Tertulis `Ghostex desktop UI (~30–64 % of one core)`, sedangkan [`01_machine_state_before.txt`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/process_log/01_machine_state_before.txt#L18) sebelum Paillier mencatat `ghostex+` `72,7%` CPU, dan transkrip Paillier ([`02_wp4b_paillier_run_idle.txt`](file:///home/vipkas/Documents/doctoral/experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/process_log/02_wp4b_paillier_run_idle.txt)) mencatat satu titik `load 3,26` pada `JPT_L8192` kueri 8/10 (sedikit di atas maks sampler 1-menit `3,14`).
- **Usulan:** Catat sebagai ralat kecil bila laporan WP5c kelak direvisi ke v2 (tidak perlu membuat v2 hanya untuk ini; tidak ada angka di tabel/gambar C1 yang terdampak).

---

### m5 — [Minor] Kekokohan skrip uji *tamper* `wp5c_internal_code_tamper_v1.py`, cakupan regex `INTERNAL_CODE`, dan konsistensi minor `T2.tex`

- **Lokasi:**
  - [`experiments/scripts/wp5c_internal_code_tamper_v1.py`](file:///home/vipkas/Documents/doctoral/experiments/scripts/wp5c_internal_code_tamper_v1.py#L7-L17)
  - [`scripts/figures/generate_c1_tables_v3.py`](file:///home/vipkas/Documents/doctoral/scripts/figures/generate_c1_tables_v3.py#L111)
  - [`experiments/results/c1_tables_v3_2026-12-07/T2.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/T2.tex#L25)
- **Bukti:**
  1. Pada `wp5c_internal_code_tamper_v1.py:8–11`, jika sebuah string *tamper* gagal dihentikan, skrip hanya mencetak `NOT STOPPED:` dan tetap keluar dengan **`exit code 0`** (tanpa `assert` atau `sys.exit(1)`). Selain itu, skrip hanya memanggil fungsi `need_no_internal_codes()` secara langsung dan memindai `.tex`/`.svg`, tidak memindai metadata `.pdf`/`.png` maupun menguji generator secara *end-to-end*. *(Pada review ini, keduanya telah diverifikasi independen: `0` hit pada metadata `.pdf`/`.png`, serta uji end-to-end injeksi `WP4`/`C1` menghentikan kedua generator dengan `exit code 1`.)*
  2. Regex `INTERNAL_CODE = re.compile(r"WP[0-9]|REV[0-9]|PATCH[0-9]|LEAK1|C1")` bersifat *case-sensitive* dan belum mencakup `J1`, `C2`, `J2`, `J3`, `Q[0-9]{2}`, `OFHE[0-9]`, `PAIL[0-9]`, `LIT[0-9]`. *(Audit independen dengan regex luas *case-insensitive* mengonfirmasi `0` hit pada seluruh teks tampak `.tex`, `.svg`, `.pdf`, dan `.png` v3; `c1` huruf kecil hanya muncul pada elemen non-cetak LaTeX seperti `\label{tab:c1-t1..t4}`, komentar `% generated by ...generate_c1_tables_v3.py`, serta nama berkas gambar `C1_*_v3_2026-12-07.*` sesuai brief.)*
  3. Di [`T2.tex`](file:///home/vipkas/Documents/doctoral/experiments/results/c1_tables_v3_2026-12-07/T2.tex#L25), catatan kaki menulis `Paillier (T3)` alih-alih `Paillier (Table 3)` (sementara caption F3 sudah memakai `Table 3`).
- **Usulan:** Bila skrip *tamper* atau generator diperbarui di masa depan, buat skrip *tamper* gagal keras (`rc = 1`) bila `ok != expected`, perluas pola cek (termasuk `J1`/`Q\d\d`) untuk naskah, dan ganti `Paillier (T3)` → `Paillier (Table 3)` di catatan kaki T2 (atau saat menyunting naskah C1 bila `\input` tidak digunakan langsung).

---

## 4. Tabel Sampel Audit Angka Independen (`45` Item: `30` T3/F3 + `15` Non-Latensi)

Seluruh `45` nilai di bawah ini dihitung ulang secara mandiri langsung dari berkas sumber mentah (`wp4_bfv_..._v4_2026-12-07_timing.csv`, `wp4_bfv_..._v4_2026-12-07.json`, `wp4b_paillier_..._v2_2026-12-07.json`, `wp1b_carrier_REAL.json`, `wp4a_*_runs_*.csv`, `wp4_bfv_..._v4_strict_2026-12-06.json`, `leak1_*_summary.csv`), seluruhnya pada satu basis `N × mean` untuk T3/F3.

### 4.1 Sampel Latensi T3 & F3 (`S01–S30`, `30/30` Cocok Eksak)

| ID | Lokasi & Item (v3) | Nilai Sumber *Idle* (Hitung Ulang Independen) | Nilai Keluaran v3 | Status |
|---|---|---|---|---|
| **S01** | T3A · Key generation · BFV L=4096 | Jumlah 4 mean keygen JPT/EAS/ALL: `[37.713, 37.843, 37.826]` ms | `37.7–37.8` ms | Cocok |
| **S02** | T3A · Key generation · Paillier L=8192 | `pai_v2 keygen_ms.mean = 118.7071` ms | `119` ms | Cocok |
| **S03** | T3A · Query encryption · BFV L=8192 | `bfv_timing mean = [4.578, 4.562, 4.556]` ms | `4.56–4.58` ms | Cocok |
| **S04** | T3A · Query encryption · Paillier L=4096 | `pai_v2 mean = [2.4468, 2.1456, 2.2042]` ms | `2.15–2.45` ms | Cocok |
| **S05** | T3A · Query $r^{n_{\mathrm{P}}}$ offline · Paillier L=8192 | `pai_v2 mean/1000 = [208.226, 209.878, 208.671]` s | `208.2–209.9` s | Cocok |
| **S06** | T3A · $\|q\|$ recomputed · BFV L=8192 | `bfv_timing mean = [16.603, 16.517, 16.560]` ms | `16.5–16.6` ms | Cocok |
| **S07** | T3A · Binary check $k=3$ · BFV L=8192 | `bfv_timing mean = [76.974, 77.013, 76.974]` ms | `77.0` ms | Cocok |
| **S08** | T3A · Evaluation/record · BFV L=8192 | `bfv_timing mean = [24.040, 23.883, 23.843]` ms | `23.8–24.0` ms | Cocok |
| **S09** | T3A · Evaluation/record · Paillier L=8192 | `pai_v2 rs_online_per_pair_ms mean = [1.1274, 0.3740, 0.2441]` ms | `0.24–1.13` ms | Cocok |
| **S10** | T3A · Decrypt $Z_i$/record · Paillier L=4096 | `pai_v2 clin_decrypt_Z_ms mean = [7.2528, 7.3055, 7.2564]` ms | `7.25–7.31` ms | Cocok |
| **S11** | T3B · JPT L=4096 ($N=104$) · BFV online | `2.464262 s` (`N × mean`) | `2.46` s (`JSON 2.464262`) | Cocok |
| **S12** | T3B · JPT L=4096 ($N=104$) · Paillier total | `107.943397 s` (`N × mean`) | `107.9` s (`JSON 107.943397`) | Cocok |
| **S13** | T3B · JPT L=8192 ($N=104$) · BFV + dec | `2.665293 s` (`N × mean`) | `2.67` s (`JSON 2.665293`) | Cocok |
| **S14** | T3B · JPT L=8192 ($N=104$) · Paillier + dec | `0.945034 s` (`N × mean`) | `0.95` s (`JSON 0.945034`) | Cocok |
| **S15** | T3B · EAS L=4096 ($N=504$) · BFV online | `11.512527 s` (`N × mean`) | `11.51` s (`JSON 11.512527`) | Cocok |
| **S16** | T3B · EAS L=4096 ($N=504$) · Paillier online | `0.155402 s` (`N × mean`) | `0.155` s (`JSON 0.155402`) | Cocok |
| **S17** | T3B · EAS L=8192 ($N=504$) · BFV + dec | `12.449483 s` (`N × mean`) | `12.45` s (`JSON 12.449483`) | Cocok |
| **S18** | T3B · EAS L=8192 ($N=504$) · Paillier $r^{n_{\mathrm{P}}}$ | `222.773262 s` (`N × mean`) | `222.8` s (`JSON 222.773262`) | Cocok |
| **S19** | T3B · ALL L=4096 ($N=2478$) · BFV + dec | `57.517261 s` (`N × mean`) | `57.52` s (`JSON 57.517261`) | Cocok |
| **S20** | T3B · ALL L=4096 ($N=2478$) · Paillier online | `0.431545 s` (`N × mean`) | `0.432` s (`JSON 0.431545`) | Cocok |
| **S21** | T3B · ALL L=8192 ($N=2503$) · BFV online | `59.779505 s` (`N × mean`) | `59.78` s (`JSON 59.779505`) | Cocok |
| **S22** | T3B · ALL L=8192 ($N=2503$) · Paillier total | `291.468588 s` (`N × mean`) | `291.5` s (`JSON 291.468588`) | Cocok |
| **S23** | F3 · `bfv_on_dec` JPT L=4096 $N=51$ (test) | `1.290974 s` (`N × mean`) | `1.290974` s | Cocok |
| **S24** | F3 · `bfv_on_dec` EAS L=4096 $N=253$ (test) | `5.985492 s` (`N × mean`) | `5.985492` s | Cocok |
| **S25** | F3 · `bfv_on_dec` ALL L=4096 $N=1245$ (test) | `28.947418 s` (`N × mean`) | `28.947418` s | Cocok |
| **S26** | F3 · `bfv_on_dec` ALL L=8192 $N=1258$ (test) | `30.872414 s` (`N × mean`) | `30.872414` s | Cocok |
| **S27** | F3 · `pai_on` JPT L=8192 $N=51$ (test) | `0.125946 s` (`N × mean`) | `0.125946` s | Cocok |
| **S28** | F3 · `pai_on_dec` EAS L=8192 $N=253$ (test) | `1.996763 s` (`N × mean`) | `1.996763` s | Cocok |
| **S29** | F3 · `pai_on_dec` ALL L=8192 $N=2503$ (tier) | `18.931158 s` (`N × mean`) | `18.931158` s | Cocok |
| **S30** | F3 · `pai_total` ALL L=4096 $N=1245$ (test) | `145.477958 s` (`N × mean`) | `145.477958` s | Cocok |

### 4.2 Sampel Non-Latensi T1/T2/T4 & F1/F2/F4 (`N01–N15`, `15/15` Cocok Eksak & Identik dengan v2)

| ID | Lokasi & Item (v3) | Nilai Sumber Independen (JSON/CSV) | Nilai Keluaran v3 | Identik v2? |
|---|---|---|---|---|
| **N01** | T1 · ALL L=4096 · Empty dropped | `wp1b`: `26` | `26` | Ya |
| **N02** | T1 · EAS L=8192 · $\|x_i\|$ med [min, max] | `wp1b`: `31 [10, 73]` | `31 [10, 73]` | Ya |
| **N03** | T1 · ALL L=8192 · $N$ kept / $N$ | `wp1b`: `2503 / 2504` | `2,503 / 2,504` | Ya |
| **N04** | T2 · EAS L=4096 · AUC Jaccard | `wp4a_auc` ($n=20$): `0.873238 [0.855726, 0.889312]` | `0.873 [0.856, 0.889]` | Ya |
| **N05** | T2 · ALL L=8192 · AUC Hamming | `wp4a_auc` ($n=20$): `0.493231 [0.464908, 0.544921]` | `0.493 [0.465, 0.545]` | Ya |
| **N06** | T2 · ALL L=4096 · BFV mismatches/evals | `bfv_idle`: `0 / 124500` | `0 / 124,500` | Ya |
| **N07** | T2 · Total · BFV mismatches/evals | `bfv_idle`: `0 / 292440` | `0 / 292,440` | Ya |
| **N08** | T4A · one $q_j = -1$ · refused | `bfv_idle` ($12 \times 3$): `36 / 36` | `36 / 36` | Ya |
| **N09** | T4B · Edge vectors $\|q\|=\|x_i\|=500$ | `bfv_idle`: `960` reps, $Z=960$, bit $=960$ | `Z_i exact 960, bit exact 960` | Ya |
| **N10** | T4C · JPT L=8192 $\tau=1/143$ · released TPR | `bfv_strict`: `38 / 90 = 0.4222` | `0.42` | Ya |
| **N11** | F1 · `k binary checks` | `bfv_idle args.k_checks = 3` | `3` | Ya |
| **N12** | F2a · `AUC jaccard ALL L=4096 median` | `wp4a_auc`: `0.896313481962` | `0.896313481962` | Ya |
| **N13** | F2b · `Youden JPT L=4096 seed 0` ($\tau=1/124$) | `wp4a_tau`: `[0.309524, 0.688889]` | `[0.3095238, 0.6888889]` | Ya |
| **N14** | F4 · `ones_proven ALL L=4096 1RS REAL` | `leak1_summary`: `68.24%` | `68.24%` | Ya |
| **N15** | F4 · `zeros_poly EAS L=8192 1RS SYNTH` | `leak1_summary`: `86.67%` | `86.67%` | Ya |

---

## 5. Ringkasan Reprodusibilitas SHA-256 (Eksekusi Independen `runA` & `runB`)

Dua eksekusi penuh `generate_c1_tables_v3.py` dan `generate_c1_figures_v3.py` dengan input *idle* 2026-12-07 ke direktori sementara terpisah (`OMP_NUM_THREADS=1 nice -n 19`) mengonfirmasi kesamaan SHA-256 penuh terhadap berkas repositori:

| Berkas Keluaran v3 | SHA-256 (16 hex awal) | `runA == runB == repo` |
|---|---|---|
| `T1.tex` / `T1.md` | `25c5ceaa2413df8d` / `cb39b68b70c120a9` | **IDENTIK** |
| `T2.tex` / `T2.md` | `4e2174d7e82d8e4c` / `728e6fc031e3272d` | **IDENTIK** |
| `T3.tex` / `T3.md` | `28fb91f5a82a96cb` / `07e06f03a337004e` | **IDENTIK** |
| `T4.tex` / `T4.md` | `c53d034e5ad852ef` / `fcba2400bfff0a1c` | **IDENTIK** |
| `C1_figure_captions.tex` / `.md` | `976fc54f96086687` / `735d22963560ac02` | **IDENTIK** |
| `c1_tables_numbers.json` | `c08d5d5de039f60b` | **IDENTIK** |
| `c1_figures_numbers.json` | `71b875a601329fe8` (repo) | **IDENTIK 100%** pascanormalisasi 4 path `--fig-dir` |
| `C1_Architecture_Threat_Model_v3_2026-12-07.{svg,pdf,png}` | `16b8cb2b…` / `9ba8c69d…` / `f121f83d…` | **IDENTIK (3/3)** |
| `C1_Retrieval_AUC_Youden_v3_2026-12-07.{svg,pdf,png}` | `1ce9ea20…` / `cbb2830e…` / `f5c9cffc…` | **IDENTIK (3/3)** |
| `C1_Cost_per_Query_vs_N_v3_2026-12-07.{svg,pdf,png}` | `f202c683…` / `f3f0714c…` / `b0796bfa…` | **IDENTIK (3/3)** |
| `C1_Keyholder_Leakage_v3_2026-12-07.{svg,pdf,png}` | `37a42208…` / `c0070c32…` / `5b860c09…` | **IDENTIK (3/3)** |
