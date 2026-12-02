# PAIL1 — catatan uji kelayakan Paillier (SYNTHETIC, 2026-12-01)

Pelengkap `paillier_feasibility_SYNTHETIC_v2_2026-12-01.md` / `.json` (tabel lengkap, dibuat oleh
`experiments/scripts/paillier_feasibility.py`). Data **SYNTHETIC**; bukan WP4/WP4b. Belum direview independen
(reviewer: thread Antigravity terpisah).

## Cakupan baseline
**Evaluasi ⟦Z_i⟧ Paillier dengan kunci klinisi = batas bawah biaya; rilis 1 bit butuh perbandingan interaktif
(Salem 2019).** Sesuai REV16 opsi WP4b-A
(`internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`). ρZ + s dinyatakan tidak layak oleh REV16,
tidak diimplementasikan, dan tidak boleh dipakai.

- "Batas bawah" berlaku untuk **langkah protokol** (rilis 1 bit dan perlindungan klinisi jahat hanya menambah biaya).
  Itu **bukan** batas bawah waktu implementasi: angka di sini dari `phe` (Python) tanpa optimasi.
- Salem et al. 2019 (doi:10.2478/popets-2019-0004): di sana **RS** yang memegang kunci Paillier
  (`experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md`, baris 111). Penyesuaian ke setting kunci klinisi belum
  dirancang atau diuji.
- "Pola Shimizu 2015 / Titus 2018" = arah kunci dan komputasi. Benchmark Shimizu (doi:10.1186/1471-2105-16-S18-S6) sendiri
  memakai lifted ElGamal kurva eliptik, bukan Paillier (`literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` §3.1).

## Ringkasan angka (satu core; median, rentang min–maks)
Lingkungan: i5-9400, governor `powersave`, Python 3.12.3, `phe` 1.5.0, `gmpy2` 2.3.2 (GMP 6.3.0), backend gmpy2 aktif,
`OMP_NUM_THREADS=1`, 1 thread (phe/GMP memang tidak memakai OpenMP). Modulus 3072 bit.

| Operasi | L = 4096 | L = 8192 | n |
|---|---|---|---|
| Enkripsi kueri (L ciphertext), s | 104,65 (103,83–105,40) | 208,07 (207,87–210,66) | 5 per L |
| Ukuran kueri L + 1 ciphertext, byte | 3.146.496 (3,001 MiB) | 6.292.224 (6,001 MiB) | — |

| Operasi (tidak bergantung L) | Nilai | n |
|---|---|---|
| KeyGen, ms | 129,7 (46,3–397,0) | 20 |
| Enkripsi 1 bit, ms | 25,54 (25,33–27,70) | 100 |
| Dekripsi 1 Z_i (CRT + pemetaan bertanda), ms | 7,149 (7,105–7,249) | 100 |
| Ukuran ciphertext / balasan per rekam, byte | 768 | — |

Evaluasi per rekam di RS (rentang median atas L ∈ {4096, 8192} dan τ ∈ {1/5, 1/10}; 30 rekam per sel):

| \|x_i\| | Bagian homomorfik, ms | Re-randomisasi r^n, ms | Total, ms |
|---|---|---|---|
| 20 | 0,51–0,53 | 25,51–25,62 | 26,01–26,15 |
| 59 | 1,10–1,12 | 25,44–25,67 | 26,58–26,80 |
| 120 | 2,04–2,05 | 25,48–25,57 | 27,56–27,62 |
| 250 | 3,98–4,05 | 25,49–25,64 | 29,53–29,69 |

- Turunan: bagian homomorfik naik sekitar 15 µs per tambahan \|x_i\| (dari median \|x_i\| = 20 dan 250, L = 4096, τ = 1/5).
- Re-randomisasi mendominasi biaya per rekam. Tanpa itu, balasan adalah fungsi deterministik dari ciphertext kueri dan x_i,
  sehingga pemegang kunci mungkin bisa menggali informasi tentang x_i dari randomness ciphertext [ANALISIS, belum diuji].
  r^n bisa dihitung di muka (offline); itu tidak diukur.

## Kebenaran
240 pasang (60 per kombinasi L × τ; 5 kueri dengan |q| = 20, 59, 120, 180, 250): **0 mismatch** Z dan 0 mismatch bit terhadap
oracle plaintext berbasis operasi himpunan. Kasus: Z = −1, 0, +1, disjoint (|x_i| = 20 dan 250), identik, dan acak; kedua nilai bit
muncul; Z ∈ [−500, 2250]. Kontrol: membuang satu posisi bersama terdeteksi; re-randomisasi mengubah ciphertext tanpa mengubah
plaintext; Guard 1 menolak vektor kosong, kelebihan bobot, dan posisi ganda. Dicek ulang dari (|q|, |x_i|, ⟨q,x_i⟩) di JSON:
0 selisih (QA sendiri, bukan review). τ = 1/5 dan 1/10 hanya ilustratif.

## Angka BFV yang sudah ada (hanya dikutip, tanpa kesimpulan perbandingan)
Dari `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/` (OpenFHE C++, t = 1032193, SYNTHETIC; **kedua sisi
terenkripsi**, setting berbeda dari uji ini):

| | L = 4096 | L = 8192 |
|---|---|---|
| Enkripsi 1 vektor, median ms | 4,485 | 4,478 |
| "Online per pair", median ms (enkripsi vektor + norma kueri + EvalMult + jumlah slot + affine 1 τ) | 31,023 | 32,33 |
| Ciphertext per vektor | 256,8 KiB | 256,8 KiB |

Perbandingan yang adil = WP4b.

## Belum diuji / tidak tercakup
1. Rilis 1 bit (perbandingan interaktif): tidak diimplementasikan, biayanya tidak diukur.
2. Privasi output: **tidak ada**. Klinisi melihat Z_i eksak.
3. Klinisi jahat: q_j ∈ {0,1} tidak dibuktikan. REV16 menunjukkan kueri berbobot superincreasing mengekstrak banyak alel
   (diuji reviewer untuk ρZ + s; tanpa ρ, klinisi menerima Z_i langsung [ANALISIS, tidak diuji di PAIL1]).
4. ⟦|q|⟧ dikirim klinisi (sesuai brief PAIL1) dan tidak diverifikasi. Usulan v6 §3b menulis RS menjumlahkan sendiri Σ_j ⟦q_j⟧
   (sekitar L − 1 penjumlahan tambahan per kueri): **tidak diukur**. Brief WP4b perlu memilih salah satu.
5. Optimasi Paillier: r^n offline, enkripsi CRT oleh pemegang kunci, multi-core, pustaka native, packing/Damgård–Jurik.
6. Okamoto–Uchiyama (di luar lingkup), data REAL, jaringan, framing protokol, memori, N rekam penuh (104/504), Query Budget.
7. Pengulangan di mesin lain atau mesin yang dikosongkan. Thread lain aktif di mesin yang sama saat run (PNG WP1b bertanggal
   10:34–10:38 JST); load 1,40–3,19 pada awal tiap enkripsi. Rentang enkripsi kueri antar ulangan ≤ 1,5 % dari median.

## Provenance
- Run pengukuran: 2026-12-01 10:30:37 JST, 1.602 s, exit 0, memakai skrip sha256 `11f48b78…` (v1 keluaran).
- Setelah catatan koordinator (REV16), hanya teks cakupan, nama keluaran v2, dan mode `--rerender` yang diubah (skrip sha256
  `6f2fa9b4…`). Diff: `process_log/03_script_relabel_diff.txt` (patch -R menghasilkan kembali skrip as-run, sha256 cocok).
  v2 disalin dari JSON v1 tanpa pengukuran baru (16 field identik, `process_log/04_relabel_v2.txt`); v1 ada di
  `_archive/experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/`.
- Seed 20261201 hanya mengatur vektor sintetis; kunci dan randomness enkripsi dari `random.SystemRandom` (tidak di-seed).
- PNG: `experiments/figures/process_log_2026-12-01/PAIL1_01…03_*.png`; transkrip: `process_log/01,02,04_*.txt`.
- Venv: `~/.venvs/doctoral-paillier`, dibuat dengan `uv venv` (0.13.8) karena `python3 -m venv` gagal (`ensurepip` tidak ada);
  paket dipasang dengan `uv pip install` (cache unduhan `uv` ikut terisi). Venv OpenFHE dan Python sistem tidak diubah.

## Ulangi
```
OMP_NUM_THREADS=1 ~/.venvs/doctoral-paillier/bin/python -I experiments/scripts/paillier_feasibility.py --out-dir <folder baru>
```
Skrip menolak menimpa hasil yang sudah ada. Run penuh sekitar 27 menit di mesin ini.
