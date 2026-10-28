# Single-key BFV division-free Jaccard — hasil uji (26 Okt 2026)

Dibuat oleh Claude. Skrip: `claude_workspace/scripts/jaccard_bfv_singlekey.py` (TenSEAL 0.3.18, Python 3.13, dijalankan di sandbox cloud Claude, **bukan** di PC Ubuntu lokal Sensei/@avip).

## Status data — baca dulu
- Data **SINTETIK**: 104 pasien, 15 kasus dengan 20 varian "signature" (penetrasi 85%), latar 5–40 varian acak per pasien. Bukan VCF JPT asli. Hasil ini hanya menguji **kebenaran eksak kriptografi dan latensi**, bukan biologi atau kekuatan retrieval.
- Pengukuran filter MAF pada VCF asli (`vcf_jpt_filter_measure.py`) masih belum dijalankan; `--npy` pada skrip ini siap dipakai begitu matriks biner rare-variant ada.
- Z **didekripsi hanya di harness uji** untuk membandingkan dengan plaintext. Protokol J1 tidak pernah mendekripsi Z_i.

## Hasil eksaktitas (3 ambang: 1/2, 1/3, 3/4; 5 query × 99 DB = 495 pasangan = 1.485 evaluasi skor per L)
| L | Ciphertext/vektor | Mismatch ⟨q,x⟩ | Mismatch Z | Mismatch bit vs `Fraction` | Pelanggaran Guard 2 | Rentang Z teramati | Batas ±(t−1)/2 |
|---|---|---|---|---|---|---|---|
| 4096 | 1 (422,4 KB) | 0 | 0 | 0 | 0 | [−279, 7] | ±516.096 |
| 8192 | 2 (844,6 KB) | 0 | 0 | 0 | 0 | [−279, 7] | ±516.096 |

Kasus tepi (terenkripsi): pasangan terkonstruksi |q|=3, |x|=3, irisan=2 → J = 1/2 tepat → Z = 0 → bit = 1, sesuai harapan. Plaintext: vektor kosong vs kosong tanpa Guard 1 → Z = 0 → bit 1 (bug yang dicegah Guard 1); disjoint → Z = −6 → 0; identik (w=5) → Z = 5 → 1.
Catatan: pada data acak ini tidak ada pasangan yang kebetulan jatuh tepat di Z = 0, jadi uji batas hanya dicakup oleh satu pasangan terkonstruksi.

## Latensi (median, ms; satu inti sandbox cloud, bukan hardware target)
| Operasi | L = 4096 | L = 8192 (2 ciphertext) |
|---|---|---|
| Keygen + Galois keys (s) | 0,73 | 0,27 |
| Enkripsi vektor pasien + norma | 11,1 | 9,2 |
| Enkripsi query + norma | 10,9 | 15,7 |
| `dot` ct×ct per pasangan | 48,6 | 97,3 |
| Hitung Z per ambang (affine) | 0,57 | 0,64 |
| Dekripsi (hanya uji) per pasangan | 4,0 | 4,1 |

Angka keygen berbeda antar run karena variasi sandbox; yang konsisten adalah `dot` ≈ 48 ms per 4096-slot.

## Temuan teknis penting
1. **TenSEAL tidak dapat menjumlahkan 8192 slot dalam satu ciphertext.** `dot()` pada vektor 8192 gagal dengan `ValueError: step count too large`. Untuk L = 8192, skrip memecah vektor menjadi **2 ciphertext × 4096 slot** dan menjumlahkan dua inner product; kedalaman perkalian tetap 1 dan hasilnya eksak. **Desain "1 ciphertext, 12 rotasi kolom + 1 row-swap" belum teruji** — itu memerlukan SEAL atau OpenFHE langsung (`rotate_columns`/`EvalRotate` + row swap). Dokumen yang menulis desain 8192-slot sebagai "sudah jalan" perlu diberi catatan ini.
2. Biaya L = 8192 via pemecahan ≈ 2× (ukuran ciphertext dan waktu `dot`), bukan nilai 1 ciphertext.
3. Pengurangan `ip*(a+b) − (|q|+|x|)*a` hanya memakai perkalian skalar plaintext, jadi kedalaman perkalian tetap 1 (hanya 1 perkalian ct×ct, di `dot`).

## Retrieval pada data sintetis (jangan ditafsirkan secara biologis)
Dengan latar 5–40 varian per pasien, irisan antar kasus kecil terhadap gabungan, sehingga J antar kasus rendah: ambang 1/2 dan 3/4 → recall 0/50 (semua kasus terlewat); ambang 1/3 → TP 5, FN 45; tidak ada false positive di semua ambang. Ini sifat generator sintetis, bukan bug kripto (bit identik dengan referensi `Fraction`). Ambang a/b untuk data asli harus dikalibrasi setelah matriks rare-variant JPT tersedia.

## Belum dikerjakan (urutan usulan berikutnya)
1. Jalankan `vcf_jpt_filter_measure.py` pada VCF JPT Chr22 asli → tetapkan definisi MAF < 1%.
2. Jalankan skrip ini dengan `--npy` pada matriks asli (+ varian signature tertanam, 3 RS).
3. Versi OpenFHE/SEAL untuk L = 8192 satu ciphertext (rotasi + row-swap) dan kunci bersama 3-of-3.
4. Baseline MP-SPDZ murni untuk perhitungan yang sama.

Output mentah JSON: `jaccard_bfv_singlekey_L4096.json`, `jaccard_bfv_singlekey_L8192.json` (folder yang sama).
