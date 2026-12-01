# OFHE1 — interpretasi & catatan (SYNTHETIC, 2026-11-25)

Pelengkap `openfhe_bfv_feasibility_SYNTHETIC_v1_2026-11-25.md` / `.json` (berkas itu dibuat ulang otomatis oleh skrip; catatan ini ditulis tangan).
Data **SYNTHETIC**; bukan WP4. Semua angka di bawah berasal dari JSON di folder ini kecuali yang ditandai "TenSEAL lama".

## Lingkungan & instalasi
- venv di luar repo: `~/.venvs/doctoral-openfhe` (Python 3.12.3). `python3 -m venv` gagal (paket `python3.12-venv`/ensurepip tidak ada; tidak boleh `sudo`),
  jadi venv dibuat dengan `uv venv --python /usr/bin/python3.12` (uv 0.13.8, sudah ada di `~/.local/bin`). Python sistem tidak disentuh.
- `uv pip install openfhe numpy pillow` → wheel PyPI `openfhe==1.6.1.0.24.4` (`openfhe.__version__` = 1.6.1.0), numpy 2.5.5. Waktu instal ±1 s (wheel siap pakai, tanpa build).
- Mesin: Intel i5-9400 (6 CPU logis), 31 GiB RAM, Linux 7.0.0-43; dijalankan dengan `OMP_NUM_THREADS=1`.

## Jawaban atas tujuan brief
1. **L = 8192 muat di 1 ciphertext BFV:** ya. OpenFHE memilih n = 8192, batch 8192, log2 q = 120 (HEStd_128_classic, depth 1;
   batas HE-standard untuk n = 8192 adalah log2 q ≤ 218). Sama untuk t = 65537 dan t = 1032193.
2. **Penjumlahan slot:** 12 `EvalRotate` (offset 1, 2, …, 2048; rotasi siklik di dalam baris 4096 slot) + **1 row-swap** =
   `EvalAutomorphism` indeks 2n − 1 = 16383. Untuk L = 4096 row-swap tidak diperlukan (baris 2 nol) → 12 rotasi saja.
   Kontrol negatif: tanpa row-swap, overlap yang seluruhnya di baris 2 memberi slot 0 = 0 (benar 20); overlap terbelah memberi 10 (benar 20).
   Jadi klaim dokumen "12 rotasi kolom + 1 row-swap" **benar untuk OpenFHE** (berbeda dengan prototipe TenSEAL lama: 2 ct × 4096, tanpa row-swap).
3. **Depth 1 & keidentikan:** 1 `EvalMult` ct×ct; affine Z hanya perkalian plaintext-konstan + tambah/kurang. 0 mismatch ⟨q,x⟩, 0 mismatch Z,
   0 mismatch bit pada 1.904 evaluasi Z (4 konfigurasi), termasuk Z = 0 (8–11 pasangan/konfigurasi), Z = −1 (5–6), Z = +1 (7–10), dan
   |Z| mendekati batas: [−32000, 32500] untuk t = 65537 (batas ±32768) dan [−516000, 516000] untuk t = 1032193 (batas ±516096).
   `GetPackedValue` OpenFHE sudah mengembalikan nilai bertanda; skrip tetap menerapkan centered lift sendiri.
4. **Guard 2 proaktif:** τ = 1/1034 (t = 1032193) dan τ = 1/100, 1/67, 33/34 (t = 65537) ditolak sebelum enkripsi; juga 2/4 (tidak tereduksi), 3/2, 0/1.
   τ batas yang masih lolos (1/1033, 516/517 di t = 1032193; 1/66, 32/33 di t = 65537) dipakai untuk mendorong Z ke dekat ±(t−1)/2, dan tetap eksak.

## Perbandingan singkat dengan harness TenSEAL lama (tidak dijalankan ulang)
| | TenSEAL lama (`jaccard_bfv_singlekey_results_2026-10-26.md`) | OpenFHE (run ini) |
|---|---|---|
| Ciphertext untuk L = 8192 | 2 × 4096 slot (844,6 KB) + ct norma ±422 KB tidak terhitung | 1 ct vektor 256,8 KiB + 1 ct norma 256,8 KiB = 513,7 KiB |
| Rotasi L = 8192 | 24 rotasi kolom, 0 row-swap | 12 rotasi + 1 row-swap |
| Waktu inner product L = 8192 | `dot` 97,3 ms (sandbox cloud, 1 inti) | EvalMult 6,8 ms + penjumlahan slot 16,1 ms ≈ 23 ms (i5-9400, 1 thread) |
| log2 q | default SEAL (≤ 218 bit, tidak tercatat) | 120 bit, tercatat |

Waktu **tidak sebanding langsung** (hardware berbeda, TenSEAL tidak tercatat thread-nya). Selisih ukuran ciphertext terutama karena log2 q
(120 vs ±218 bit). Satuan TenSEAL lama "KB" = `len(serialize())/1024` (`jaccard_bfv_singlekey.py:157`), jadi sama dengan KiB; format serialisasi berbeda.

## Hal yang ragu / belum diukur
- **Noise budget tidak diukur:** openfhe-python tidak mengekspos sisa noise budget BFV. Bukti yang ada hanya kebenaran dekripsi pada 1.904 evaluasi
  (termasuk |Z| maksimum). Untuk WP4 bisa ditambah uji margin (mis. tambah operasi sampai dekripsi gagal) bila reviewer meminta.
- **EvalSum bawaan** membuat 19 kunci automorfisme (9,51 MiB) vs 13 kunci (6,51 MiB) untuk jalur manual, tapi lebih cepat (11,8 vs 16,1 ms).
  Jumlah rotasi internal EvalSum tidak dapat dilihat dari Python; untuk naskah lebih aman memakai jalur manual (12 + 1, bisa dihitung persis).
- Ukuran kunci: relin 513 KiB; 12 kunci rotasi + 1 row-swap = 6,51 MiB (L = 8192); public key 256,8 KiB.
- Keamanan 128-bit bersandar pada validasi tabel HE-standard di OpenFHE (`HEStd_128_classic`); tidak dicek dengan lattice-estimator.
- Waktu hanya 1 mesin, 1 thread, median ≥ 5 (keygen 5 ulangan; operasi per pasangan ≥ 116 sampel setelah 3 warmup).

## Catatan untuk J1 (dicatat, tidak dikerjakan)
- Setelah rotate-and-add, **semua** slot memuat ⟨q,x⟩; norma hanya di slot 0. Akibatnya 8191/8191 slot 1..n−1 dari ⟦Z⟧ = (a+b)⟨q,x⟩
  (irisan mentah, diskalakan). Sebelum Enc2Share wajib masking: kalikan ⟦⟨q,x⟩⟧ dengan plaintext one-hot e₀ (menambah noise, tidak menambah
  level ct×ct) atau enkode norma tereplikasi di semua slot lalu tetap mask slot 1..n−1 dengan acak segar, atau Enc2Share hanya koefisien yang relevan.
  Ini perlu desain di J1.

## Usulan perubahan dokumen (perlu persetujuan @avip; Antigravity yang mengedit dokumen kanonik)
- CLAUDE.md §3C / SKILL / SLR: "12 rotasi kolom + 1 row-swap" kini **terverifikasi di OpenFHE 1.6.1 (SYNTHETIC)**; sebut implementasinya
  `EvalRotate` (±2^k) + `EvalAutomorphism(2n−1)`. Prototipe TenSEAL lama tetap dicatat sebagai 2 ct tanpa row-swap.
- README §3 / MASTER §6: "≈ 422 KB per ciphertext" adalah angka TenSEAL/SEAL default; dengan OpenFHE depth 1 (log2 q = 120) satu ciphertext 256,8 KiB,
  per pasien (vektor + norma) 513,7 KiB.
- SKILL `fhe-genomic-protocol`: tambah syarat masking slot 1..n−1 sebelum Enc2Share.
