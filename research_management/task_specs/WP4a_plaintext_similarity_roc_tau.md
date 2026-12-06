# WP4a — Similarity PLAINTEXT, ROC/PR, kalibrasi τ (C1), 2026-12-06

**Agen:** thread Claude (Opus). **Reviewer hasil:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip:** Q39 (2026-12-04) G-c = spike-in satu gen **PLA2G6 k = 4** (heterogenitas alel); Q40–Q45 (2026-12-06) di bawah; "mulai" WP4a.

## Baca dulu
- `CLAUDE.md` §3A (notasi, Guard 1/2, Z_i), §3B, §4 (catatan ambang 2026-11-10), §7 2026-11-15 (rencana data C1, saran review Codex §5),
  2026-11-18, 2026-12-01 (WP1b, aturan WP4/C1), 2026-12-04.
- WP1b: `experiments/results/wp1b_carrier_REAL_2026-12-01/` (`wp1b_carrier_REAL.md`, `gm_feasibility_REAL.md`, `clinvar_gm_loci_REAL.csv`,
  pilot `spikein_SYNTHETIC_PILOT/`), skrip `experiments/scripts/wp1b_carrier_matrix.py`, `wp1b_spikein_pilot.py`;
  matriks `data/processed/wp1b_carrier_REAL_2026-12-01/` (+ `manifest_REAL.json`, `panel_*_REAL.tsv`, `clinvar_plp_in1000G_*`).
- Review WP1b (REV17): `internal_review/reviews/` (cari `WP1b`), terutama §3.4–§3.5 (desain hibrida PLA2G6/ARSA, pilot terlalu mudah:
  AUC norma |x_i| saja ≈ 0,97) dan M1/M2.

## Keputusan yang berlaku
- R = 64 slot cadangan, `drop_any_shared`, Guard 1 dihitung pada kolom latar saja (sudah begitu di WP1b; jangan ubah matriks REAL).
- **Signature utama:** gen **PLA2G6**, k = 4 lokus P/LP ≥2★ yang ada di 1000G (lihat `clinvar_gm_loci_REAL.csv`), ditanam di slot cadangan;
  **heterogenitas alel** (tiap kasus membawa subset m dari M lokus, mis. M = 4, m = 2), penetrans dan aturan subset ditulis eksplisit.
  Ablation: k ∈ {3, 4, 5 (ARSA)}, dan bila perlu k = 10 di gen yang sama dengan asumsi 0/0 untuk situs absen 1000G **diungkap eksplisit**.
- **G-l:** 20 kasus per tier, split kalibrasi/uji 50/50 **per individu dan per signature**, **multi-seed (≥ 10 seed)**; laporkan mean ± sd
  dan rentang per seed. **Tidak boleh ada sampel uji JPT yang masuk kalibrasi EAS** (JPT ⊂ EAS): tetapkan split di level ID sampel lintas tier.
- **G-e:** Jaccard tingkat gen TIDAK di C1 (tetap J1). C1 = Jaccard tingkat varian.
- Baseline: Hamming (≡ SMC pada L tetap, cukup satu), cosine; plus baseline "norma |x_i| saja" sebagai kontrol kebocoran ukuran.
- Kalibrasi τ = a/b di data kalibrasi saja, penyebut dibatasi, Guard 2 `max(2aw,(b−a)w) ≤ (t−1)/2` dicek untuk t ∈ {65537, 1032193}, w = 500.
  τ adalah parameter kueri, bukan standar klinis; jangan tulis "threshold agreed by hospitals".
- Matriks REAL tidak boleh ditimpa; kasus tanam = salinan berlabel **SYNTHETIC** (latar REAL + spike-in SYNTHETIC).

## Tugas
1. Skrip baru `experiments/scripts/wp4a_plaintext_similarity.py` (numpy, seed tetap, loader `.npy` + manifest WP1b, `--data-label` wajib).
2. Per tier (JPT, EAS, ALL) × L ∈ {4096, 8192}: ROC/AUC + PR/AUPRC untuk Jaccard, Hamming, cosine, norma saja; stratifikasi per |x_i| dan per tier.
3. Kalibrasi τ (a/b) pada split kalibrasi → TPR/FPR/presisi di split uji; tabel τ terpilih + cek Guard 2.
4. Verifikasi silang: untuk τ terpilih, `I(Z_i ≥ 0)` integer = `J ≥ a/b` rasional pada semua pasangan (0 mismatch) — ini acuan untuk WP4 (BFV).
5. Hasil ke `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_<tanggal>/` (md + json + csv; sebut script sha256), PNG proses ke
   `experiments/figures/process_log_<tanggal>/` via `experiments/scripts/terminal_capture.py`. Grafik ROC opsional (matplotlib mungkin tidak terpasang;
   jangan pasang paket global tanpa izin).

## Aturan
- Tidak commit/push. Jangan ubah CLAUDE.md, dokumen kanonik, skrip lama, atau matriks REAL. Path relatif repo.
- Angka hanya dari run Anda. Tulis "controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors", bukan data pasien klinis.

## Laporan
Path; desain spike-in final (lokus, M/m, penetrans, seed); tabel AUC/AUPRC per metrik × tier × L (mean ± sd lintas seed); τ terpilih + Guard 2;
hasil cek 0-mismatch; apakah norma saja masih terlalu kuat; hal yang belum diuji; usulan masukan untuk brief WP4.
