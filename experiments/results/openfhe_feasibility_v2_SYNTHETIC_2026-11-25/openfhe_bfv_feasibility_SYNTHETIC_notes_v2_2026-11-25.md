# OFHE1 v2 — interpretasi & usulan dokumen terkoreksi (SYNTHETIC, 2026-11-25)

Pelengkap `openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md` / `.json` (dibuat otomatis oleh
`experiments/scripts/openfhe_bfv_feasibility_v2.py`). Menjawab review REV9
(`internal_review/reviews/review_OFHE1_openfhe_feasibility_v1_2026-11-25.md`, P1–P5).
Hasil v1 tetap di `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/` dan tidak diubah; catatan v1
(`..._notes_v1_2026-11-25.md`) **digantikan** oleh berkas ini untuk bagian masking (§J1) dan usulan dokumen.
Data **SYNTHETIC**; bukan WP4. Lingkungan sama dengan v1 (openfhe-python 1.6.1.0, i5-9400, `OMP_NUM_THREADS=1`).
Transkrip: `process_log/05_*.txt`, `06_*.txt`; PNG `experiments/figures/process_log_2026-11-25/05_*`, `06_*`.

## Ringkasan run v2
- Kebenaran sama dengan v1: 1.904 evaluasi Z, 0 mismatch ⟨q,x⟩ / Z / bit (4 konfigurasi). Exit code 0.
  Exit code sekarang juga mencakup guard1_selftest, guard2_must_reject, row_swap_control, evalsum_crosscheck,
  slot 0 pada uji kebocoran, dan kontrol tanpa mask pada eksperimen masking (semua PASS).
- **P3 fail-fast:** `--taus 1/2 1/100 --plain-modulus 65537` berhenti sebelum enkripsi dengan
  `ValueError: --taus rejected by Guard 2 ... max(2aw,(b-a)w)=49500 > (t-1)/2=32768`, exit 1 (`process_log/06`).
  `--boundary-taus` tetap opsional dan disaring per t (tercatat di JSON `guard2_checks`). `assert` diganti `raise RuntimeError`;
  `--w-max < 1` ditolak; cache kunci dibersihkan di akhir tiap konfigurasi (M4).
- **P5 statistik waktu** (L = 8192, t = 1032193, ms): EvalMult median 6,81 / p95 7,07 / mean 6,83 ± 0,16 (n = 118);
  penjumlahan slot 16,14 / 16,72 / 16,16 ± 0,32; affine Z 0,32 / 0,37 / 0,32 ± 0,03 (n = 466);
  **online per pasangan** (enkripsi vektor + norma kueri + EvalMult + penjumlahan slot + affine 1 τ) 32,33 / 33,11 / 32,27 ± 0,48 (n = 466).
  Tabel lengkap per konfigurasi di `.md` v2. Catatan: "online per pasangan" mengasumsikan kueri dienkripsi ulang per pasangan
  (di produksi kueri dienkripsi sekali per kueri, jadi biaya per pasangan akan lebih kecil ±9 ms).

## P2 — kebocoran slot (pasangan non-disjoint, ⟨q,x⟩ = 50, τ = 1/2, nilai bocor (a+b)⟨q,x⟩ = 150)
| L | slot baris 1 (1..4095) = 150 | slot baris 2 (4096..8191) = 150 | baris 2 = 0 | total slot 1..n−1 = 150 |
|---|---|---|---|---|
| 4096 | 4095/4095 | 0/4096 | 4096/4096 | 4095/8191 |
| 8192 | 4095/4095 | 4096/4096 | 0/4096 | 8191/8191 |

Sama untuk t = 65537 dan 1032193. Mengonfirmasi REV9: angka v1 "8191/8191" untuk L = 4096 salah (uji v1 memakai pasangan disjoint, ⟨q,x⟩ = 0, jadi hampa).

## P1 — masking slot 1..n−1: verifikasi mandiri (sukses dekripsi dari 20 enkripsi segar per sel)
Sukses = slot 0 = Z_ref **dan** semua slot lain bernilai yang diharapkan (0 untuk varian e₀; r_j + nilai asli untuk mask aditif).
Pasangan non-disjoint c = 50, |q| = |x| = 80.

| L | t | depth | log2 q | ct | τ | tanpa mask | (ip×e₀) lalu affine | ip×((a+b)e₀) | Z×e₀ | Z + mask aditif (EvalAdd) |
|---|---|---|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 1 | 120 | 256,8 KiB | 1/2, 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 4096 | 1032193 | 1 | 120 | 256,8 KiB | 1/2 | 20/20 | **0/20** | **14/20** | **0/20** | 20/20 |
| 4096 | 1032193 | 1 | 120 | 256,8 KiB | 1/1033 | 20/20 | **0/20** | **16/20** | **0/20** | 20/20 |
| 4096 | 1032193 | 2 | 180 | 385,0 KiB | 1/2, 1/1033 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 65537 | 1 | 120 | 256,8 KiB | 1/2, 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 1032193 | 1 | 120 | 256,8 KiB | 1/2 | 20/20 | **0/20** | **12/20** | **0/20** | 20/20 |
| 8192 | 1032193 | 1 | 120 | 256,8 KiB | 1/1033 | 20/20 | **0/20** | **13/20** | **0/20** | 20/20 |
| 8192 | 1032193 | 2 | 180 | 385,0 KiB | 1/2, 1/1033 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |
| 8192 | 65537 | 2 | 180 | 385,0 KiB | 1/2, 1/66 | 20/20 | 20/20 | 20/20 | 20/20 | 20/20 |

Kesimpulan:
- **Klaim REV9 terkonfirmasi:** pada t = 1032193, depth 1 (log2 q = 120), `Z×e₀` dan `(ip×e₀)` lalu affine gagal 0/20; versi gabungan
  gagal stokastik (12–16/20; REV9 mendapat 11–12/20 — angka berbeda karena acak, sifatnya sama). Dengan depth 2 (log2 q = 180, ct +50 %,
  256,8 → 385,0 KiB) semua lolos 20/20.
- **Tambahan yang tidak ada di REV9:** pada **t = 65537 depth 1**, semua varian ×e₀ lolos 20/20. Penjelasan wajar: e₀ dikodekan sebagai
  polinomial padat dengan koefisien ±t/2, jadi noise naik ±log2 t bit; t = 65537 (17 bit) masih muat di 120 bit, t = 1032193 (20 bit) tidak.
  Ini hanya margin empiris 20 ulangan, bukan analisis noise.
- **Mask aditif acak** (`EvalAdd` plaintext [0, r₁, …, r_{n−1}], r_j seragam di Z_t) lolos 20/20 di semua konfigurasi termasuk depth 1,
  karena tidak ada perkalian. Ini hanya uji noise: siapa yang membangkitkan r, bagaimana r dibagi ke rumah sakit, dan interaksinya dengan
  noise flooding Enc2Share (≥ 2^40) **tidak didesain di sini** (di luar cakupan).
- Implikasi untuk J1 (dicatat saja): jangan sajikan ×e₀ sebagai gratis di depth 1 / log2 q = 120 dengan t = 1032193. Pilihan yang tersisa:
  mask aditif per-share saat Enc2Share, hanya mendekripsi-ke-share slot 0, t = 65537 bila Guard 2 mengizinkan τ yang dikalibrasi,
  atau depth 2 / q lebih besar. Anggaran noise flooding Enc2Share bisa memaksa q lebih besar (dan mungkin n = 16384) — perlu dihitung di J1.

## P4 — usulan perubahan dokumen (terkoreksi; perlu persetujuan @avip, Antigravity yang mengedit)
1. **Nama operasi rotasi** — ganti `EvalRotateRows` dengan `EvalRotate(+2^k, k = 0..11)` (12 kunci rotasi positif, bukan 24)
   + 1 row-swap `EvalAutomorphism(2n − 1 = 16383)`, dan tambahkan "terverifikasi di OpenFHE 1.6.1 (SYNTHETIC, OFHE1)". Lokasi `EvalRotateRows`:
   - `CLAUDE.md:68` (§3C)
   - `MASTER_RESEARCH_PLAN.md:137`
   - `.agents/skills/fhe-genomic-protocol/SKILL.md:29` **dan** `.claude/skills/fhe-genomic-protocol/SKILL.md:29` (edit identik)
   - `SLR_dan_Roadmap_PhD_3Tahun.md:59`
   - Tambahan yang tidak disebut REV9: `SLR_Research_Gap_Analysis.md:40` dan `MODUL_BELAJAR_FROM_SCRATCH.md:105`.
   - Catatan: prototipe TenSEAL lama (2 ct × 4096, 24 rotasi, tanpa row-swap) tetap dicatat sebagai riwayat, bukan dihapus.
2. **Ukuran ciphertext:**
   - `README.md:41` (deskripsi protokol aktif, "≈ 422 KB"): ganti menjadi "256,8 KiB per ciphertext (OpenFHE, C1 single-key, depth 1, log2 q = 120);
     513,7 KiB per pasien (vektor + norma)". Angka ini **hanya** untuk C1 single-key depth 1; J1 (multiparty, Enc2Share + noise flooding,
     masking) akan butuh q lebih besar sehingga ukurannya naik (mis. depth 2 → 385,0 KiB).
   - **Jangan ubah** `README.md:68` dan `MASTER_RESEARCH_PLAN.md:165`: itu catatan historis uji TenSEAL pra-repo (~422 KB); cukup tandai "(TenSEAL)" bila perlu.
3. **SKILL `fhe-genomic-protocol` (kedua salinan):** tambah aturan: slot 1..n−1 dari ⟦Z⟧ memuat (a+b)⟨q,x⟩ (baris 1 untuk L = 4096; kedua baris
   untuk L = 8192) dan harus disingkirkan sebelum Enc2Share; ×e₀ **gagal** di t = 1032193, depth 1, log2 q = 120 (OFHE1 v2) — pakai mask aditif
   per-share / slot-0-only, atau naikkan q/depth.

## Wajib sebelum WP4 (dari REV9, dicatat; belum dikerjakan)
1. Loader matriks `.npy` WP1b + verifikasi metadata lokus (CHROM, POS, REF, ALT, carrier_allele), `1 ≤ L ≤ 8192`, validasi biner, Guard 1 tanpa
   memutasi data — **belum bisa: loader/matriks WP1b belum ada**.
2. `--data-label {REAL, SYNTHETIC}` wajib (v2 masih memakai `DATA_LABEL = "SYNTHETIC"` tetap).
3. Guard 2 fail-fast untuk τ terkalibrasi WP4a — **selesai di v2**; exit code mencakup self-test — **selesai di v2**;
   tambah pemeriksaan hasil retrieval (TP/FP/FN/TN) terhadap plaintext WP4a — belum (butuh WP4a).
4. Uji kebocoran slot non-disjoint — **selesai di v2**.
5. median/p95/mean/std + online per kueri — **selesai di v2** (per pasangan; per kueri dengan N = 104/504 menunggu WP4);
   uji stres margin noise pada τ terkalibrasi WP4a — belum (butuh τ WP4a); pembersihan cache kunci — **selesai di v2**.
6. Koreksi dokumen kanonik (P4) — usulan di atas, menunggu @avip.

## Hal ragu
- Noise budget tetap tidak terukur langsung (API Python); bukti margin hanya empiris (20 ulangan per sel).
- Selisih sukses varian gabungan (12–16/20 vs REV9 11–12/20) wajar untuk kegagalan stokastik; tidak dipakai sebagai angka desain.
