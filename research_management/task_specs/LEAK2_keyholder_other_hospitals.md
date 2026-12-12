# LEAK2 — Kebocoran ke key-holder hospital (KH) tentang pasien rumah sakit lain (C1)

> Pemilik riset: `@avip`. Dibuat 2026-12-07 oleh koordinator; disetujui @avip (form Q62: "Mulai pengukuran").
> Label: latar REAL 1000G chr22 + spike-in SYNTHETIC ClinVar → nama berkas/folder memuat `REAL_bg_SYNTHETIC_spikein`.

## Latar
Di C1, M = 3 rumah sakit mengenkripsi rekamnya di bawah pk milik KH; KH mendekripsi ⟦Z_i⟧ semua N rekam.
Z_i = (a+b)c_i − a(|q| + |x_i|), c_i = ⟨q, x_i⟩. LEAK1 v2 sudah mengukur kebocoran untuk rekam di DB KH sendiri
(`experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/…_v2_*`, skrip `experiments/scripts/leak1_c1_keyholder_leakage_v2.py`):
c_i dan |q| bocor 100%. Untuk rekam **rumah sakit lain**, KH tidak tahu |x_i|, sehingga ia hanya mengetahui
(a+b)c_i − a|x_i|. Review `internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md` (Mayor B) menganalisis bahwa bila a + b > |x_i| maks,
c_i dan |x_i| terbuka dalam satu kueri, dan dua τ pada q yang sama membukanya eksak. Ini belum diukur.

## Tugas
1. Pakai data yang sudah ada (split uji WP4a/WP4, panel L ∈ {4096, 8192}, tier JPT/EAS/ALL, 20 seed; manifest
   `data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/manifest_SYNTHETIC.json`; τ Youden per seed dari hasil WP4a/WP4 v4). Partisi rekam
   ke 3 rumah sakit dengan aturan yang sama seperti LEAK1 (cek skrip LEAK1); KH = rumah sakit 1, "lain" = rumah sakit 2–3.
2. Untuk tiap kueri uji dan tiap rekam rumah sakit lain, hitung himpunan solusi (c, w) yang konsisten dengan nilai yang diketahui KH:
   integer 0 ≤ c ≤ min(|q|, w), 1 ≤ w ≤ w_max (= 500; juga laporkan dengan w_max = maks |x_i| tier sebagai prior yang lebih kuat).
   Laporkan: fraksi rekam dengan (c_i, |x_i|) unik dari **satu** kueri pada τ Youden; dengan **dua** τ berbeda (pasangan τ dari daftar (a, b) WP4) pada q yang sama;
   distribusi ukuran himpunan solusi; berapa yang membuka c_i ≥ 1 (pasien berbagi varian dengan kueri).
3. Bukti analitik singkat (kapan unik) + cek empiris bahwa solusi unik = nilai sebenarnya (0 salah).
4. Kalau murah: dampak ke inferensi alel (mis. gabungan dengan peeling LEAK1 saat c_i diketahui); kalau tidak, tulis sebagai batas.

## Aturan
- Plaintext saja, tanpa enkripsi ulang; angka hanya dari data yang ada. `nice -n 19`, `OMP_NUM_THREADS=1`. Tanpa sudo, tanpa paket baru.
- Keluaran: skrip `experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py`, hasil `experiments/results/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/`
  (laporan `.md` + JSON + CSV + `process_log/`), PNG proses lewat `experiments/scripts/terminal_capture_v2.py` ke `experiments/figures/process_log_2026-12-07/` (nomor mulai 66).
- Tidak menyunting naskah, generator, atau berkas lain. Tidak commit.

## Laporan
Angka utama per tier × L (median [rentang] antar seed), cek kebenaran, kalimat yang aman dikutip di naskah (bukan klaim serangan baru), keterbatasan.
