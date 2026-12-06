# REV25b — Cek Ulang Ringkasan Posisi J1 untuk Sensei (v2, 2026-12-06)

> **Yang direview:** `research_management/reports/J1_positioning_for_Sensei_v2_2026-12-06.md` (92 baris; merevisi `_archive/research_management/reports/J1_positioning_for_Sensei_v1_2026-12-06.md`).
> **Review sebelumnya:** `internal_review/reviews/review_J1_positioning_Sensei_v1_2026-12-06.md` (REV25: *TERIMA DENGAN REVISI*, 0 Kritis, 4 Mayor `M1–M4`, 6 Minor `m1–m6`).
> **Reviewer:** thread review independen Antigravity (Gemini 4 Neon, XHigh; sesi `REV25b recheck posisi J1 v2`), read-only di seluruh repositori kecuali satu berkas keluaran ini. Tidak ada commit/push.
> **Tanggal verifikasi:** **2026-12-06** terhadap `diff -u` v1 vs v2, `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md` (§4 & §7), `CLAUDE.md` §4 #9–#10 (commit `9a7bf87`), dan Crossref REST API (`https://api.crossref.org/works/<DOI>`) untuk 2 DOI tambahan.

---

## Putusan: **TERIMA** *(siap digunakan `@avip` untuk diskusi dengan Sensei; 2 catatan editorial non-pemblokir, tidak perlu iterasi v3)*

**Ringkasan eksekutif:**
- **Seluruh 10 temuan REV25 (`M1–M4`, `m1–m6`) berstatus `TERTUTUP`** (`0 SEBAGIAN`, `0 TERBUKA`).
- **Penilaian atas `m5` (Pertanyaan #2 menjadi 3 opsi `(a)/(b)/(c)`):** **CUKUP (TERTUTUP).** Penulis tidak hanya memecah Pertanyaan #2 menjadi tiga pilihan konkret (emulasi WAN + bukti penuh, WAN lintas-mesin nyata + sketsa bukti, atau menggeser jadwal J1), tetapi juga melunakkan baris 60–61 (*"Semua pilar harus ada ... yang bisa dikurangi adalah kedalaman salah satunya (lihat pertanyaan 2), bukan menghapusnya"*) sehingga tidak lagi bertentangan dengan Pertanyaan #2.
- **Angka baru `'79,8–100 % rekam REAL'` (`baris 30`):** **TERVERIFIKASI 100%** terhadap `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md` §7 (baris 266–279, `t = 1032193`, objektif Youden, desain utama PLA2G6).
- **Dua DOI baru (`baris 55`):** Salem dkk. 2019 (`10.2478/popets-2019-0004`) dan Pratapa & Essex 2024 (`10.1016/j.jisa.2024.103861`) keduanya **COCOK 100%** di Crossref dan tercatat di `CLAUDE.md` §4 #9–#10 (total **10/10 DOI** valid).
- **Ringkasan bahasa Inggris (`baris 81–92`, 228 kata):** **AKURAT** terhadap seluruh isi Indonesia, termasuk Mode A vs Mode B, fakta nol uji WAN pada ketiga pembanding, tenggat Maret 2027 (~2 bulan setelah C1), ketiga opsi Pertanyaan #2, dan Pertanyaan #3 (Jaccard tingkat gen). Panjang 228 kata melebihi panduan `±150 kata` di `GN1`, namun tetap 1 paragraf ringkas (~10 baris) dan dinilai non-pemblokir (`N1`).
- **Aturan dokumen Sensei:** **LULUS 100%** — sudut pandang `@avip`, nol nama alat/agen/AI, nol nomor REV/PATCH, nol pembahasan venue target, nol klaim `"pertama"`.

---

## A. Pelacakan Temuan REV25 (`M1–M4`, `m1–m6`)

| ID | Ringkasan Temuan REV25 | Status | Bukti di `v2` (`J1_positioning_for_Sensei_v2_2026-12-06.md`) & Verifikasi |
|---|---|---|---|
| **M1** | Sel "Jaringan" MedCo 2019 salah tulis `3 situs, LAN + WAN` (faktanya LAN 10 Gbps saja, 0 WAN) | **TERTUTUP** | Baris 50 kolom MedCo: `LAN 10 Gbps (3 SPU dasar, hingga 9–10 SPU); tanpa WAN`. Baris 32 & 89 menegaskan tidak satu pun dari tiga pembanding mengevaluasi WAN. |
| **M2** | Angka TPR uji WP4a v2 keliru (`0,746–0,813` melewatkan `JPT_L8192 = 0,703`) + presisi plafon `5/6` | **TERTUTUP** | Baris 33–35: `rerata TPR uji (20 seed) dengan τ Youden **0,703–0,813** lintas tier/L (t = 1032193; terendah JPT L=8192, tertinggi ALL L=4096)` dan `[ANALISIS] Hanya 5/6 ≈ 83 % pasangan kasus berbagi ≥ 1 lokus tanam (1 dari 6 tidak berbagi lokus), sehingga TPR efektif pada FPR rendah terbatas`. Cocok 100% dengan `wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv`. |
| **M3** | Frasa `"rilis tanda"` untuk Shimizu 2015 bertentangan dengan koreksi `CLAUDE.md` §4 #10 | **TERTUTUP** | Baris 54–55 memisahkan Shimizu 2015 (*"Offset tanpa pembagian ... klien tetap mendekripsi nilai offset asli di antara dummy acak"*) dari rilis keputusan 1 bit (`Salem dkk., PoPETs 2019(1), doi:10.2478/popets-2019-0004`; `Pratapa & Essex, JISA 85, 2024, doi:10.1016/j.jisa.2024.103861`). Sumber baris 4 diperbarui menjadi `§4 #9–#10`; kedua DOI baru terverifikasi di Crossref (`2026-12-06`). |
| **M4** | Ringkasan Inggris melewatkan Pertanyaan #3, tenggat `≤ Mar 2027`, dan Mode A vs Mode B | **TERTUTUP** | Baris 86–92 memuat Mode A (one OR bit, hides who matched) vs Mode B (one bit per candidate, reveals matched indices), tenggat `March 2027, about two months after the C1 draft`, opsi Pertanyaan #2, dan Pertanyaan #3 (`Should gene-level Jaccard enter J1 or be deferred?`). |
| **m1** | Penutupan `[PERLU VERIFIKASI]` sel "Jaringan" PatDiscover 2025 dari teks penuh §5.2 | **TERTUTUP** | Baris 50 kolom PatDiscover: `Satu server lokal (komunikasi lokal tak dibatasi); tanpa WAN` (cocok dengan PatDiscover §5.2 hlm. 176). Tidak tersisa `[PERLU VERIFIKASI]` pada tabel pembanding. |
| **m2** | Presisi MedCo (SPU vs situs, status bukti, istilah ACL, DP opsional) & PatDiscover (BFV/CKKS, tanpa bukti formal) | **TERTUTUP** | Baris 15–17, 38, 46–49: SPU vs situs klinis *trusted* dipisahkan konsisten; MedCo mencatat `DP opsional (F1)`, `Otorisasi/hak akses`, `tanpa cek well-formedness`, dan `tanpa bukti simulasi sendiri`; PatDiscover mencatat `BFV/CKKS, satu key manager` dan `tanpa bukti formal`. |
| **m3** | Nuansa Zhou 2026 (Alg. 4 murni MPC) dan hapus atribusi keliru ke `catatan literatur 2026-12-04` | **TERTUTUP** | Baris 12–13: `hanya 2–4 skalar agregat per uji yang dikonversi pada Alg. 1–3 (Alg. 4, meta-analisis, murni MPC)` dan `(teks utama PMC13157224 + suplemen Alg. 1–4)`. |
| **m4** | Klarifikasi klinisi tak tepercaya pada nilai `q` (baris 48) + kebijakan `τ ≥ τ_min` opsional (Q47) + `τ`/pencacah `B` publik | **TERTUTUP** | Baris 48: `RS, cloud, MPC semi-honest + klinisi tak tepercaya pada nilai q`. Baris 29–30 menjelaskan `τ` publik, `τ ≥ τ_min` ketat (`a·w_min > b`) hanya **mode opsional**, beserta angka `79,8–100 %` rekam REAL (terverifikasi di Bagian B). |
| **m5** | Ketegangan `"Semua-atau-tidak"` vs Pertanyaan #2 + kejelasan emulasi WAN vs WAN nyata | **TERTUTUP (CUKUP)** | Baris 60–61 diubah menjadi `"Semua pilar harus ada ... yang bisa dikurangi adalah kedalaman salah satunya (lihat pertanyaan 2), bukan menghapusnya"`, dan baris 73–76 memberi 3 opsi tegas: `(a)` bukti formal lengkap + WAN emulasi di atas LAN, `(b)` WAN lintas mesin nyata + sketsa bukti dulu, `(c)` menggeser jadwal J1 agar keduanya penuh. Cukup, koheren, dan langsung dapat dijawab Sensei. |
| **m6** | Daftar eksperimen yang sudah ada di baris 54 (kini 63–64) terlalu selektif | **TERTUTUP** | Baris 63–64 kini mencantumkan matriks pembawa 1000G chr22 REAL, uji kelayakan OpenFHE single-key, uji aljabar serangan + cek biner (SYNTHETIC), uji kelayakan Paillier (SYNTHETIC), dan evaluasi plaintext (SYNTHETIC spike-in di latar REAL). |

---

## B. Verifikasi Angka Baru, DOI Baru, Ringkasan Inggris, & Aturan Sensei

### 1. Angka baru `'79,8–100 % rekam REAL'` (`baris 29–30`)
- **Sumber dicek (`2026-12-06`):** `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.md` §7 (baris 266–279, konfigurasi utama PLA2G6, `t = 1032193`, objektif **Youden**, $\tau$ representatif §8):
  - `JPT_L4096`: $\tau = 1/125$, $w_{\min} = 126$ → **`100.0 %`** rekam REAL di bawah $w_{\min}$.
  - `JPT_L8192`: $\tau = 1/143$, $w_{\min} = 144$ → **`79.8 %`** rekam REAL di bawah $w_{\min}$.
  - `EAS_L4096`: $\tau = 1/47$, $w_{\min} = 48$ → **`100.0 %`**.
  - `EAS_L8192`: $\tau = 1/87$, $w_{\min} = 88$ → **`100.0 %`**.
  - `ALL_L4096`: $\tau = 1/32$, $w_{\min} = 33$ → **`100.0 %`**.
  - `ALL_L8192`: $\tau = 1/59$, $w_{\min} = 60$ → **`100.0 %`**.
- **Hasil:** **COCOK 100%.** (Catatan: untuk F1 rentangnya `75,3–100,0 %`, jadi kualifikasi `"pada τ terkalibrasi Youden"` pada baris 29–30 tepat.)

### 2. Verifikasi 2 DOI baru (`baris 55`, Crossref `2026-12-06`)
- `10.2478/popets-2019-0004` → **COCOK**: Ahmed Salem, Pascal Berrang, Mathias Humbert, Michael Backes, *PoPETs* `2019(1):47–67` (`CLAUDE.md` §4 #10 baris 118).
- `10.1016/j.jisa.2024.103861` → **COCOK**: Mounika Pratapa, Aleksander Essex, *Journal of Information Security and Applications* Vol. 85, art. `103861`, 2024 (`CLAUDE.md` §4 #9 baris 114).

### 3. Panjang & akurasi ringkasan bahasa Inggris (`baris 81–92`)
- **Panjang:** **228 kata** (10 baris, 1 paragraf). Lebih panjang sekitar +78 kata dari panduan `±150 kata` pada brief `GN1`, namun penambahan kata tersebut langsung berasal dari penutupan `M4` (Mode A/B, fakta 0 WAN pembanding, tenggat Maret 2027, 3 opsi Pertanyaan #2, Pertanyaan #3). Masih nyaman dibaca sekali pandang oleh Sensei; dinilai **dapat diterima tanpa revisi** (lihat `N1`).
- **Akurasi terhadap versi Indonesia:** **TINGGI.** Seluruh pesan utama §1–§5 terwakili setia tanpa distorsi angka, klaim, atau pertanyaan.

### 4. Kepatuhan aturan dokumen untuk Sensei
- Pemindaian penuh 92 baris (`2026-12-06`):
  - **Sudut pandang `@avip`:** **LULUS** (`baris 3, 19, 91`).
  - **Nama alat/agen/AI:** **LULUS** (`0` kemunculan).
  - **Nomor REV/PATCH/gerbang:** **LULUS** (`0` kemunculan).
  - **Pembahasan venue target:** **LULUS** (`0` kemunculan; `JISA 85, 2024` pada baris 55 murni sitasi bibliografi untuk Pratapa & Essex 2024).
  - **Klaim `"pertama"`:** **LULUS** (hanya muncul pada baris 19 sebagai larangan eksplisit *"Saya tidak akan menulis kata 'pertama' di naskah"*).

---

## C. Temuan Baru (0 Kritis, 0 Mayor, 2 Minor Editorial Non-Pemblokir)

1. **`N1` (Minor editorial, non-pemblokir — `baris 81–92`):** Panjang ringkasan bahasa Inggris adalah **228 kata** (vs panduan `±150 kata` di `GN1`). Tidak menghambat pemakaian karena tetap 1 paragraf padat dan lengkap mencakup ketiga pertanyaan; bila `@avip` ingin lebih ringkas saat mengirim email ke Sensei, frasa dapat dipadatkan ~35–45 kata tanpa menghapus satu pun pertanyaan atau angka.
2. **`N2` (Minor editorial, non-pemblokir — `baris 28–30`):**
   - Penanda sumber `[FAKTA, WP4a v2 §7]` di baris 30 tidak melanggar aturan Sensei (bukan nama AI/REV/PATCH/venue dan path `wp4a_plaintext_...` sudah ada di baris 5), tetapi bagi pembaca eksternal seperti Sensei, frasa `"evaluasi plaintext v2 §7"` lebih langsung dipahami daripada kode internal `WP4a` (serta perlu diingat bahwa $\tau$ Youden dikalibrasi pada *SYNTHETIC spike-in* sebelum proporsi `79,8–100 %` diukur pada rekam latar REAL).
   - Baris 28 mencantumkan `anggaran B` di dalam `ditegakkan di MPC` lalu baris 29 mengklarifikasi `pencacah B dicek pada nilai publik` — sedikit berulang, namun tetap jelas bahwa komite MPC/$\mathcal{F}_{\text{SPQ}}$ menegakkan pencacah $B$ atas metadata publik.
