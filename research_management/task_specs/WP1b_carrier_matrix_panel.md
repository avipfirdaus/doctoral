# WP1b — Matriks carrier REAL, panel L tetap, cek kelayakan G-m, pilot spike-in, 2026-12-01

**Agen:** thread Claude (Opus). **Reviewer hasil:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip (2026-12-01):** G-a, G-b, G-d disetujui dengan koreksi wajib; "mulai" WP1b (Q35).

## Baca dulu
- `CLAUDE.md` §3B (MAF, carrier = alel minor), §3A (Guard 1/2), §7 2026-11-15/2026-11-18/2026-11-24/2026-11-27.
- Review WP2 (WAJIB dipatuhi): `internal_review/reviews/review_math_code_v1_2026-11-25.md`, terutama K1 (`export_binary_matrix_npy` di
  `vcf_jpt_filter_measure.py` diam-diam menanam signature — JANGAN dipakai), K3 (duplikat POS nyata `22:43236421 G>A` & `G>T`;
  validasi CHROM/build/REF/ALT), P3, dan matriks audit 9 kriteria (ploidi, FILTER, alfabet basa, monomorfik, orientasi REF-minor).
- Hasil WP1 dan MAF: `experiments/results/wp1_maf_REAL_2026-11-15/`, `experiments/results/maf_validation_REAL_2026-11-24/`.
- ClinVar: `experiments/results/clinvar_chr22_REAL_2026-11-15/`, `experiments/scripts/clinvar_chr22_availability.py`,
  data `data/raw/clinvar_GRCh37_2026-11-15/`. Definisi P/LP: istilah CLNSIG pertama ∈ {Pathogenic, Likely_pathogenic, Pathogenic/Likely_pathogenic}.

## Keputusan yang berlaku
- **G-a:** JPT dan EAS → filter A1 `INFO/EAS_AF`; ALL → A2 `INFO/AF`; **bentuk terlipat min(f, 1−f) < 0,01**; lokus polimorfik di tier;
  **carrier = alel minor** (bila REF minor: 0/0, 0/1 → 1; 1/1 → 0).
- **G-b:** aturan panel L tetap, ditentukan **tanpa label kasus/kontrol dan sebelum split**; L ∈ {4096, 8192}. Panel harus menyisakan slot
  untuk lokus spike-in (aturan dicatat eksplisit dan deterministik).
- **G-d:** rekam kosong (|x_i| = 0) di ALL dibuang dari indeks (Guard 1). **Wajib laporkan** jumlah per L dan dampaknya
  (N sebelum/sesudah, distribusi |x_i|, ID sampel yang dibuang, dan apakah pembagian H1/H2/H3 berubah).

## Tugas
1. Skrip baru `experiments/scripts/wp1b_carrier_matrix.py` (numpy; jangan pakai `export_binary_matrix_npy`). Validasi CHROM = 22, build b37,
   FILTER = PASS, SNP bialelik dengan alfabet {A,C,G,T}, GT diploid; tangani duplikat POS dengan kunci CHROM:POS:REF:ALT.
   Keluaran matriks latar **REAL murni (tanpa spike-in)** per tier (JPT, EAS, ALL) × L ke `data/processed/` (`*.npy` gitignored) +
   manifest kecil (daftar lokus, ID sampel, MD5 VCF, parameter) yang boleh di-commit. Laporkan min/median/mean/maks |x_i|, Guard 1 (kosong),
   Guard 2 (maks |x_i| ≤ w_max = 500).
2. **Cek kelayakan G-m:** berapa lokus ClinVar P/LP SNV chr22 (≥ 2 bintang dan semua) yang ada di 1000G, lolos filter MAF per tier, dan bisa
   masuk panel; dikelompokkan per gen. Jawab: apakah k = 20 lokus per signature mungkin untuk satu gen, multi-gen, atau tidak sama sekali.
   Keputusan G-c/G-l/G-m TIDAK diambil di sini; cukup data dan opsi.
3. **Pilot spike-in multi-gen** (skrip/keluaran terpisah, label `SYNTHETIC` + `PILOT` di nama berkas dan di dalam berkas): tanam signature pada
   salinan matriks latar, jangan pernah menimpa matriks REAL. Tandai sebagai pilot sampai G-c, G-l, G-m diputuskan. Ukuran kasus kecil, seed tetap.
4. Hasil ke `experiments/results/wp1b_carrier_REAL_2026-12-01/` (+ subfolder pilot berlabel SYNTHETIC_PILOT); PNG proses ke
   `experiments/figures/process_log_2026-12-01/` via `experiments/scripts/terminal_capture.py`.

## Aturan
- Tidak commit/push. Jangan ubah CLAUDE.md, dokumen kanonik, atau skrip lama (buat skrip baru). Path relatif repo.
- Angka hanya dari run Anda. Label REAL / SYNTHETIC tegas.

## Laporan
Path; tabel |x_i| per tier × L; rekam kosong yang dibuang + dampaknya; hasil G-m per gen dan opsi; status pilot; hal yang belum diuji.
