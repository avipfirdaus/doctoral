# Review Q23 — Penerapan usulan P4 OpenFHE ke dokumen kanonik (v1, 2026-11-25)

> **Reviewer:** thread Claude (Opus), read-only. Tidak ada berkas lain yang diubah dan tidak ada commit.
> **Penulis:** Antigravity `G4xgq` (laporan 2026-11-25 11:22, `ghostex read-session-chat S0h:P55ww:G4xgq --last 1`).
> **Acuan:**
> - `CLAUDE.md:68` (koreksi koordinator).
> - `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_notes_v2_2026-11-25.md` (P4 butir 1–3, bagian P1).
> - `…/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.json` (`configs[*].params/rotations/sizes`) dan `.md` v2 (385,0 KiB).
>
> **Berkas yang direview:** `MASTER_RESEARCH_PLAN.md:135`, `SLR_dan_Roadmap_PhD_3Tahun.md:59`, `SLR_Research_Gap_Analysis.md:40`, `MODUL_BELAJAR_FROM_SCRATCH.md:105`, `README.md:41–42`, `.claude/skills/fhe-genomic-protocol/SKILL.md:29–30` (= `.agents/`).

## Ringkasan

Semua angka yang dimasukkan cocok dengan JSON dan notes v2. `EvalRotateRows` sudah tidak dipakai sebagai nama operasi aktif. Catatan TenSEAL tidak diubah, skills identik, dan tidak ada DOI atau angka baru. Ada satu klaim penyebab yang tidak didukung notes ("due to insufficient noise margin", ditulis sebagai fakta) dan satu klaim baru yang tidak bersumber (`EvalRotateRows` disebut "obsolete/usang"). Ada juga beberapa penyederhanaan yang menghilangkan syarat dari notes.

**Verdict keseluruhan: SEBAGIAN** — 0 KRITIS, 2 PENTING, 4 MINOR. Semua perbaikannya hanya penyesuaian kata.

## Verdict per pertanyaan

### (1) Angka cocok dengan JSON/notes — **SETUJU**

| Angka di dokumen | Sumber | Cocok? |
|---|---|---|
| 12 kunci rotasi positif `EvalRotate(+2^k, k = 0..11)` | JSON `rotations.column_rotations = 12`, `column_rotation_offsets = 1, 2, 4, …`; notes P4-1 | ✔ |
| Row-swap `EvalAutomorphism(2n − 1 = 16383)` hanya untuk L = 8192 | JSON: `row_swap = True`, `row_swap_automorphism_index = 16383`, `n_automorphism_keys = 13` (L = 8192); `row_swap = False`, 12 kunci (L = 4096) | ✔ (n = 8192 → 2n − 1 = 16383) |
| 256,8 KiB per ciphertext | JSON `ct_vector_fresh_bytes = 263011` → 256,85 KiB (semua 4 konfigurasi depth 1) | ✔ |
| 513,7 KiB per pasien (vektor + norma) | 263011 + 263011 = 526022 B → 513,69 KiB | ✔ |
| 385,0 KiB (depth 2) | `.md` v2 dan notes P1 (depth 2, log2 q = 180) | ✔ |
| t = 1032193, depth 1, log2 q = 120 | JSON `params.plaintext_modulus_t`, `multiplicative_depth = 1`, `log2_q = 120.0` | ✔ |
| ×e₀ gagal pada t = 1032193 / depth 1 / log2 q = 120 | notes P1 (0/20 dan 12–16/20) | ✔ |
| Slot 1..n−1 memuat (a+b)⟨q,x⟩; baris 1 untuk L = 4096, kedua baris untuk L = 8192 | notes P2 | ✔ (SKILL:30) |

### (2) Klaim penyebab yang tidak didukung — **SEBAGIAN (2 temuan)**

- **PENTING-1:** `.claude/skills/fhe-genomic-protocol/SKILL.md:30` (= `.agents/`) menulis "fails … **due to insufficient noise margin** (OFHE1 v2)". Notes v2 hanya menyebut "Penjelasan wajar: … noise naik ±log2 t bit … **Ini hanya margin empiris 20 ulangan, bukan analisis noise**", dan di bagian "Hal ragu": "Noise budget tetap tidak terukur langsung". Penyebab itu baru dugaan, tetapi di skill ditulis sebagai fakta.
- **MINOR-1:** "replacing **obsolete** `EvalRotateRows`" (`MASTER_RESEARCH_PLAN.md:135`, `SLR_Research_Gap_Analysis.md:40`) dan "nama **usang**" (`MODUL_BELAJAR_FROM_SCRATCH.md:105`). Sumber hanya menyatakan bahwa operasi itu **tidak ada** di OpenFHE 1.6.1 (`CLAUDE.md:68`, notes P4-1). "Obsolete" mengesankan operasi itu pernah ada di OpenFHE lalu ditinggalkan, dan klaim itu tidak bersumber. `SLR_dan_Roadmap_PhD_3Tahun.md:59` ("menggantikan nama `EvalRotateRows`") dan SKILL:29 ("there is no `EvalRotateRows`") sudah netral.
- **PENTING-2:** `MASTER_RESEARCH_PLAN.md:135` menulis "×e₀ fails … (**requires** per-share additive masking or depth 2)". Notes menyebut empat opsi: mask aditif per-share, slot-0-only, t = 65537 bila Guard 2 mengizinkan τ terkalibrasi, atau depth 2 / q lebih besar. Notes juga menyatakan mask aditif **hanya diuji noise-nya**, sedangkan desainnya (siapa membangkitkan r, interaksi dengan flooding Enc2Share) "di luar cakupan". Kata "requires" dengan dua opsi mempersempit dan melebih-lebihkan hasil. SKILL:30 lebih dekat ke notes, tetapi juga menghilangkan opsi t = 65537 dan catatan "hanya uji noise".

### (3) `README.md:68` dan `MASTER_RESEARCH_PLAN.md:~163` (TenSEAL 422 KB) — **SETUJU**

`README.md:68` dan `MASTER_RESEARCH_PLAN.md:163` masih memuat "~422 KB" dalam konteks TenSEAL pra-repo, tanpa perubahan. Keduanya sudah menyebut TenSEAL, jadi tanda "(TenSEAL)" tidak diperlukan.

### (4) Skills identik — **SETUJU**

`diff -r .claude/skills .agents/skills` → tidak ada perbedaan.

### (5) Angka/DOI baru; Markdown/LaTeX — **SETUJU** (dengan catatan MINOR)

- Tidak ada DOI baru. Angka yang muncul hanya yang ada di notes dan JSON.
- Cek per baris (8 baris): jumlah `$` dan backtick genap; kurung `[]` dan `()` seimbang. `$256.8\text{ KiB}$` valid. Karakter "−" (U+2212) berada di dalam kode, jadi tidak mengganggu.
- **MINOR-2:** `MASTER_RESEARCH_PLAN.md:135` "slots 1..n−1 … retain (a+b)⟨q,x_i⟩" tanpa rincian baris. Untuk L = 4096, baris 2 (slot 4096..8191) bernilai 0 (notes P2: 4096/4096). SKILL:30 sudah memuat rincian ini; MASTER sebaiknya juga.
- **MINOR-3:** `README.md:41` mengutip 256,8 / 513,7 KiB tanpa syarat dari notes P4-2 bahwa angka itu **hanya** untuk C1 single-key depth 1, dan bahwa J1 (Enc2Share + flooding + masking) akan butuh q lebih besar (misal depth 2 → 385,0 KiB). SKILL:29–30 sudah memuat syarat itu.
- **MINOR-4:** frasa "verified in OpenFHE 1.6.1 (SYNTHETIC, OFHE1 v2)" tidak menyebut path hasil. `CLAUDE.md:68` menyebutnya (`experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`). Tambahkan path minimal di MASTER dan SKILL supaya bisa dilacak.

### Di luar cakupan (catatan)

- `presentations/notes/Penjelasan_Similarity_Search_v5_2026-11-24.md:188` masih menulis "`EvalRotateRows`". Ini naskah Claude dan tidak termasuk daftar Q23. Perlu versi baru (v6) bila naskah itu dipakai lagi.
- `CLAUDE.md` mtime 11:19 sesuai koreksi koordinator. `papers/` tidak tersentuh.

## Perbaikan wajib

1. **SKILL.md:30 (kedua salinan, identik):** ganti "due to insufficient noise margin (OFHE1 v2)" dengan "(OFHE1 v2: 0/20 pada 20 enkripsi segar; dugaan penyebab: kenaikan noise ±log2 t bit — margin empiris, bukan analisis noise)". Tambahkan opsi "t = 65537 bila Guard 2 mengizinkan τ terkalibrasi" dan catatan "mask aditif baru diuji noise-nya; desain pembangkitan/pembagian r dan interaksi dengan flooding Enc2Share belum dibuat".
2. **`MASTER_RESEARCH_PLAN.md:135`:** ganti "(requires per-share additive masking or depth 2)" dengan daftar opsi dari notes (mask aditif per-share [hanya uji noise], slot-0-only, t = 65537 bila Guard 2 mengizinkan, depth 2 / q lebih besar). Tambahkan rincian baris (L = 4096: baris 1; L = 8192: kedua baris).
3. **Hapus "obsolete"/"usang"** di `MASTER_RESEARCH_PLAN.md:135`, `SLR_Research_Gap_Analysis.md:40`, `MODUL_BELAJAR_FROM_SCRATCH.md:105`. Tulis "(`EvalRotateRows` tidak ada di OpenFHE 1.6.1)" sesuai `CLAUDE.md:68`.

Opsional (MINOR-3/4): beri syarat "C1 single-key depth 1 saja; J1 butuh q lebih besar" di `README.md:41`, dan tambahkan path hasil OFHE1 v2 pada frasa "verified".
