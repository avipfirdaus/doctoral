# Review Independen Uji Kelayakan OpenFHE (OFHE1, SYNTHETIC) — 25 November 2026

> **Peran:** Reviewer independen (`REV9`, Antigravity, read-only di seluruh repo selain berkas ini; tanpa commit).
> **Pembuat:** Claude (thread `G8p1u`).
> **Yang direview:** `experiments/scripts/openfhe_bfv_feasibility.py`, `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/` (`.json`, `.md`, `_notes_v1_2026-11-25.md`, `process_log/`), dan brief `research_management/task_specs/OFHE1_openfhe_feasibility.md`.
> **Rujukan:** `CLAUDE.md` §3A/§3C/§5, `internal_review/reviews/review_math_code_v1_2026-11-25.md` (temuan WP2 "sebelum WP4"), `.agents/skills/fhe-genomic-protocol/SKILL.md`, dan harness TenSEAL lama `experiments/scripts/jaccard_bfv_singlekey.py` (+ JSON/MD hasilnya).

---

## Ringkasan Eksekutif

**Verdict keseluruhan: LAYAK DAN TERVERIFIKASI untuk kelayakan single-key BFV C1 (OFHE1, SYNTHETIC); PERLU PENGERASAN TERARAH sebelum dipakai sebagai dasar WP4 (data REAL) dan PERLU KOREKSI PENTING pada catatan masking J1 (`× e_0`).**

1. **Tujuan inti OFHE1 terbukti penuh dan 100% dapat direproduksi:** Satu vektor pasien $L = 8.192$ muat dalam **1 ciphertext BFV** di OpenFHE 1.6.1 (`n = 8192`, $\log_2 q = 120{,}0$, `HEStd_128_classic`, kedalaman perkalian = 1), penjumlahan slot lewat **12 `EvalRotate` ($+2^k$) + 1 `EvalAutomorphism(16383)`** menjumlahkan seluruh 8.192 slot ke slot 0, dan seluruh **1.904 evaluasi $Z$** (4 konfigurasi: $L \in \{4096, 8192\} \times t \in \{65537, 1032193\}$) memberi **0 mismatch** terhadap referensi plaintext independen berbasis operasi himpunan (`&`/`|`) + `Fraction`. Re-run independen ke `/tmp` mereproduksi tepat 1.904 rekaman identik dengan latensi dalam selisih $\le 1{,}5\%$.
2. **Temuan paling penting untuk desain J1 (P1 — KRITIS bagi J1, bukan bloker C1):** Usulan masking `× e_0` di `openfhe_bfv_feasibility.py:420` dan `_notes_:48-50` **tidak cukup hanya diberi catatan "menambah noise, tidak menambah level ct×ct"**. Pengujian empiris independen kami membuktikan bahwa pada parameter default proyek **$t = 1.032.193, \text{depth}=1, \log_2 q = 120$**, perkalian dengan `e_0` (`INTT(e_0)` berpolinomial padat derajat $n-1$ berkoefisien $\sim \pm t/2$) menyebabkan **noise overflow dan gagal dekripsi**: `Z * e_0` gagal **0/20**, `(ip * e_0) * (a+b)` gagal **0/20** (bahkan pada $\tau = 1/2$!), dan bahkan versi gabungan `ip * ((a+b)e_0)` gagal stokastik (**11/20** pada $\tau = 1/2$; **12/20** pada $\tau = 1/1033$). Agar `× e_0` stabil pada $t = 1.032.193$, OpenFHE membutuhkan `SetMultiplicativeDepth(2)` ($\log_2 q = 180$ bit, ukuran ct membengkak **+50%**: `256,8 → 385,0 KiB`), belum termasuk margin *noise flooding* `Enc2Share` ($\ge 2^{40}$). Masking aditif acak (`+ [0, r_1, ..., r_{n-1}]` per-share di `Enc2Share`) bebas noise perkalian dan bekerja pada $\text{depth}=1$.
3. **Bug uji kebocoran slot (P2):** `slot_leakage_check` (`baris 413-422`) hanya dieksekusi pada kasus pertama (`disjoint_10_10`) yang memiliki $\langle \mathbf{q}, \mathbf{x} \rangle = 0$, sehingga pengecekan `v == (a+b)*inter` (`v == 0`) lolos secara **hampa (*vacuously true*)** untuk 8.191/8.191 slot — termasuk pada `configs[0]` ($L = 4096$, tanpa *row-swap*) yang dicetak di `.md:66`. Pengujian independen kami pada pasangan non-disjoint (`inter = 50, τ = 1/2`) membuktikan: untuk **$L = 4096$**, hanya **4.095/8.191** slot (baris 1) yang berisi $(a+b)\langle \mathbf{q}, \mathbf{x} \rangle = 150$ sedangkan baris 2 berisi `0`; barulah pada **$L = 8192$** seluruh **8.191/8.191** slot berisi `150`.
4. **Kepatuhan temuan WP2:** Sebagian besar bloker WP2 (`review_math_code_v1_2026-11-25.md`) sudah dihindari dengan rapi (`--plain-modulus`, Guard 2 proaktif, validasi biner, `center_lift`, timer terpisah tanpa amortisasi, ukuran ct vektor + norma + kunci evaluasi, metadata CPU/OS/thread, tanpa `except Exception: pass`). Yang masih harus dikeraskan sebelum WP4: fail-fast Guard 2 untuk `--taus` ilegal (P3), exit code mencakup self-test (P3), loader `.npy` + metadata lokus WP1b + `--data-label` wajib, persentil `p95`/`mean`/`std`, serta uji stres margin noise.
5. **Usulan perubahan dokumen di `_notes_:52-57` (P4):** Arahnya tepat, tetapi perlu 3 koreksi presisi sebelum diterapkan Antigravity: tulis **`EvalRotate(+2^k, k=0..11)`** bukan `(±2^k)` (hanya 12 kunci positif, bukan 24); sertakan juga `MASTER_RESEARCH_PLAN.md:137` yang masih menyebut `EvalRotateRows`; dan pada pembaruan `422 KB → 256,8 KiB/ct (513,7 KiB/pasien)`, **jangan menimpa** catatan historis uji TenSEAL pra-repo (`README.md:68`, `MASTER_RESEARCH_PLAN.md:165`).

---

## Ringkasan Verdict Pertanyaan 1–7

| # | Pertanyaan | Verdict | Lokasi Kunci (`file:baris`) | Ringkasan Bukti |
|---|---|---|---|---|
| 1 | Kebenaran kriptografi (parameter, 12+1 rotasi, centered lift) | **LULUS (TERVERIFIKASI)** | `openfhe_bfv_feasibility.py:44-46, 98-100, 189-206, 239-256, 322-349` | `n=8192`, `log2 q=120.0` (2×60-bit RNS), `t∈{65537,1032193}`, `HEStd_128_classic`, depth 1. 12 `EvalRotate(+2^k)` + `EvalAutomorphism(16383)` diverifikasi pada 12 posisi unit-vektor lintas 2 baris (0 galat) & kontrol negatif. `center_lift` benar & idempoten. |
| 2 | Uji ketepatan (plaintext independen, kasus tepi, 1.904 evaluasi) | **LULUS (dengan catatan kecil exit code)** | `openfhe_bfv_feasibility.py:104-185, 389-436, 604-606`; JSON `pairs` | Referensi memakai `logical_and`/`logical_or` + `Fraction` (independen). Semua kasus tepi (`Z=0, ±1`, `w=500`, `|q|=1`, `row2_only`, `overlap_split`, ekstrem `±32500`/`±516000`) terverifikasi di JSON; `461+475+475+493 = 1.904` evaluasi, 0 mismatch (re-run `/tmp` identik). Catatan minor: `main()` belum memeriksa self-test di exit code. |
| 3 | Guard 1/2 proaktif & contoh $\tau$ ditolak | **LULUS untuk OFHE1; PERLU FAIL-FAST untuk WP4** | `openfhe_bfv_feasibility.py:59-95, 301-320, 364, 470-488` | Rumus `max(2aw,(b-a)w) <= (t-1)/2`, cek prima NTT $t \equiv 1 \pmod{2n}$, dan semua `must-reject` (`1/1034`, `517/518`, `1/100`, `1/67`, `33/34`, `2/4`, `3/2`, `0/1`) benar & dicek sebelum enkripsi. Bypass `1/1034` & `1/67` terkonfirmasi membalik bit `1→0`. Celah WP4: `--taus` ilegal disaring diam-diam (`baris 309`), bukan fail-fast. |
| 4 | Timer, ukuran, warmup/median, perbandingan TenSEAL | **LULUS (catatan minor statistik & `EvalSum`)** | `openfhe_bfv_feasibility.py:208-221, 253-266, 336-458`; `_notes_:26-35` | Timer per operasi terpisah bersih (tanpa amortisasi `affine_Z`, dekripsi `Z` tunggal); ukuran ct vektor (`256,8 KiB`), ct norma (`256,8 KiB`), total pasien (`513,7 KiB`), ct `Z` (`257,0 KiB`), & kunci evaluasi lengkap. Warmup 3 kasus + ≥116 sampel (keygen 5 ulangan) wajar. Perbandingan TenSEAL jujur dinyatakan tidak sebanding langsung. |
| 5 | Kebocoran slot `1..n−1` & kecukupan usulan masking `× e_0` | **SEBAGIAN GAGAL / TIDAK CUKUP (P1 & P2)** | `openfhe_bfv_feasibility.py:413-422, 548-550`; `.md:66`; `_notes_:46-50` | (1) Uji `slot_leakage_check` dilakukan pada `disjoint_10_10` (`ip=0`), sehingga `8191/8191` hampa & salah untuk $L=4096$ (non-disjoint sebenarnya `4095/8191`, hanya $L=8192$ yang `8191/8191`). (2) Usulan `× e_0` **gagal dekripsi** pada $t=1032193, \text{depth}=1, \log_2 q=120$ (`0/20` untuk `Z*e_0` dan `(ip*e_0)*(a+b)`, `11/20–12/20` untuk gabungan `(a+b)e_0`); wajib catatan noise/depth (`depth=2 → log2 q=180, ct +50%`) atau masking aditif per-share. |
| 6 | Penghindaran temuan WP2 & kesiapan dasar WP4 | **SEBAGIAN BESAR TERHINDARI; BELUM SIAP LANGSUNG WP4** | `openfhe_bfv_feasibility.py:15-21, 43, 309, 364, 457`; `review_math_code_v1:270-288` | Temuan WP2 K2/K4/P1/P2/P3 untuk uji sintetik sudah diatasi dengan baik (kecuali *noise budget* yang tak diekspos API Python). Untuk WP4 (data REAL) masih wajib: loader `.npy` + metadata WP1b, `--data-label` wajib, fail-fast Guard 2, exit code self-test, `p95`/`mean`/`std` + total waktu online per kueri, dan uji stres margin noise. |
| 7 | Ketepatan usulan perubahan dokumen di `_notes_` | **TEPAT DENGAN 3 KOREKSI PRESISI (P4)** | `_notes_:52-57`; `CLAUDE.md:68`; `SKILL.md:29`; `MASTER_RESEARCH_PLAN.md:137, 165`; `README.md:41, 68`; `SLR_dan_Roadmap_PhD_3Tahun.md:59` | Klaim 12+1 tetap (terverifikasi OpenFHE) & `256,8 KiB/ct` (`513,7 KiB/pasien`) tepat untuk protokol aktif, namun: (1) koreksi `(±2^k)` → `(+2^k, k=0..11)` (12 kunci, bukan 24); (2) ikut perbarui `MASTER_RESEARCH_PLAN.md:137` (`EvalRotateRows`) + kedua salinan `SKILL.md`; (3) pertahankan `~422 KB` pada catatan historis TenSEAL (`README.md:68`, `MASTER:165`) dan kualifikasi bahwa `256,8 KiB` khusus C1 `depth=1, log2 q=120`. |

---

## Pembahasan Rinci per Pertanyaan (1–7)

### 1. Kebenaran Kriptografi

- **Parameter aktual (`openfhe_bfv_feasibility.py:189-199, 322-333`; JSON `configs[*].params`):**
  - `make_context(t, depth=1)` menetapkan `SetPlaintextModulus(t)`, `SetMultiplicativeDepth(1)`, `SetBatchSize(8192)`, dan `SetSecurityLevel(HEStd_128_classic)`.
  - Pemeriksaan `params_string` di JSON dan re-inspeksi langsung di OpenFHE 1.6.1 (`GetRingDimension()`, `GetModulus()`) mengonfirmasi bahwa untuk kedua $t \in \{65537, 1032193\}$:
    - `scheme: BFVRNS`, `ring_dimension_n = 8192`, `batchSize = 8192`, `multiplicativeDepth = 1`, `scalingModSize = 60`, `log2_q = 120.0000` (tepat 120 bit = 2 prima RNS 60-bit), `secretKeyDist: UNIFORM_TERNARY`, `standardDeviation: 3.19`, `ksTech: BV`, `multiplicationTechnique: HPSPOVERQLEVELED`, `securityLevel: HEStd_128_classic`.
    - Pada $n = 8192$, standar `HEStd_128_classic` mengizinkan $\log_2 q \le 218$ bit; dengan $\log_2 q = 120$ bit, keamanan klasik berada jauh di atas ambang 128 bit (margin keamanan lebih konservatif daripada default Microsoft SEAL 218 bit). Catatan jujur di `_notes_:43` (bersandar pada tabel HE-standard OpenFHE, belum dicek dengan `lattice-estimator`) tepat.
    - Kedua $t$ telah diverifikasi prima ganjil dan memenuhi syarat NTT $t \equiv 1 \pmod{2n = 16384}$: $65537 = 4 \cdot 16384 + 1$, $1032193 = 63 \cdot 16384 + 1$.
    - OpenFHE menolak pengaturan simultan `multiplicativeDepth` dengan `evalAddCount`/`keySwitchCount` (`RuntimeError: Only one of them can be non-zero`), sehingga pola `SetMultiplicativeDepth(1)` di kode sudah sesuai API resmi OpenFHE.
- **Rotasi 12 × `EvalRotate` + 1 × `EvalAutomorphism(2n − 1)` (`baris 44-46, 202-206, 212-218, 239-246`):**
  - Dalam gelanggang siklotomik $\mathbb{Z}[X]/(X^{8192} + 1)$ ($m = 2n = 16384$), grup Galois $(\mathbb{Z}/16384\mathbb{Z})^\times \cong \langle 5 \rangle \times \langle -1 \rangle \cong C_{4096} \times C_2$ memetakan 8.192 slot menjadi matriks $2 \times 4096$.
  - `rotation_plan(L)` menghasilkan 12 offset kolom positif `col = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]`, dengan indeks automorfisme $5^{2^k} \bmod 16384 = [5, 25, 625, 13793, 12225, 12161, 7937, 15873, 15361, 14337, 12289, 8193]$ (tercatat di JSON `rotations.rotation_automorphism_indices`). Setelah 12 iterasi `acc = EvalAdd(acc, EvalRotate(acc, r))`, setiap slot di baris 1 berisi jumlah seluruh 4.096 slot baris 1, dan setiap slot di baris 2 berisi jumlah seluruh 4.096 slot baris 2.
  - Untuk $L = 8192$ (`L > 4096`), `EvalAutomorphism(acc, 16383, swap_map)` menerapkan automorfisme konjugat $X \mapsto X^{2n-1} = X^{16383}$ yang menukar baris 1 dan baris 2; penjumlahan `EvalAdd` menghasilkan jumlah total seluruh 8.192 slot di slot 0 (dan di seluruh slot lainnya). Untuk $L = 4096$, `swap = False` (baris 2 nol dari `encrypt_vec:229-230`), sehingga cukup 12 rotasi kolom.
  - **Verifikasi independen:** Uji unit-vektor pada 12 posisi kritis lintas kedua baris (`0, 1, 2, 2047, 2048, 4095, 4096, 4097, 6143, 6144, 8190, 8191`) untuk $t = 65537$ dan $t = 1032193$ menghasilkan `slot 0 == 1` (dan seluruh 8.192 slot `== 1`) dengan **0 galat**. Kontrol negatif di skrip (`baris 389-397`) dan JSON juga terverifikasi: tanpa *row-swap*, `row2_only` memberi `0` (benar `20`) dan `overlap_split_both_rows` memberi `10` (benar `20`).
- **Kedalaman perkalian = 1 & margin noise unmasked (`baris 249-256, 383`):**
  - Hanya ada 1 `EvalMult(cq, cx)` (ct × ct) di baris 383; `affine_z` (baris 253–256) hanya melakukan `EvalAdd`, `EvalSub`, dan `EvalMult(ct, const_pt(k))`. Karena `const_pt(k)` = `MakePackedPlaintext([k]*8192)` menghasilkan polinomial konstanta derajat-0 dengan norma $\ell_1 = k$, pertumbuhan noise sangat kecil.
  - **Verifikasi independen margin noise (unmasked):** Uji 20 ulangan pada kasus batas terburuk (`w=500, τ=1/66` untuk $t=65537$; `w=500, τ=1/1033` untuk $t=1032193$) lulus **20/20** untuk kedua $t$. Uji skalar batas (`EvalMult(ip_ct, const_pt(2^m))`) bertahan tanpa kegagalan hingga $2^{15} = 32768$ ($t=65537$) dan $2^{18} = 262144$ ($t=1032193$), yaitu seluruh rentang skalar relevan.
- ***Centered lift* (`baris 98-100`):**
  - `v %= t; return v - t if v > (t - 1) // 2 else v`. Karena `t` dipastikan ganjil prima di `validate_plain_modulus:59-63` dan operator `%` Python selalu mengembalikan residu di $[0, t-1]$, pemetaan ke $[-(t-1)/2, +(t-1)/2]$ tepat secara matematis baik untuk residu tak-bertanda maupun bertanda. Pengujian langsung kami mengonfirmasi `GetPackedValue()` OpenFHE memang sudah mengembalikan integer bertanda (mis. `-100`), dan `center_lift` tetap idempoten serta diterapkan konsisten pada seluruh jalur dekripsi (`baris 388, 394, 411, 414, 448`).

### 2. Uji Ketepatan

- **Independensi referensi plaintext (`openfhe_bfv_feasibility.py:104-113, 404-430`):**
  - `plain_reference(q, x, a, b)` menghitung `inter = int(np.logical_and(q, x).sum())` dan `union = int(np.logical_or(q, x).sum())` langsung dari vektor biner plaintext, terpisah dari jalur ciphertext FHE dan **tidak** menurunkan `union` dari `u + v - c` (mengatasi celah WP2 P3). Keputusan `bit_fraction = int(Fraction(inter, union) >= Fraction(a, b))` dicocokkan terhadap `bit_z = int(z >= 0)` (baris 112), lalu `ip_dec`, `z_dec`, dan `bit_dec` dari dekripsi BFV dicocokkan terhadap `inter`, `z_ref`, dan `bit_ref`. Ini sungguh pembandingan terhadap plaintext independen.
- **Cakupan kasus tepi (terverifikasi dari JSON `configs[*].pairs`):**
  - **$Z = 0$ ($J = a/b$ tepat):** 8 kasus per konfigurasi pada $L=4096$ dan 11 kasus pada $L=8192$ (mencakup konstruksi khusus `Z_eq_0_J_eq_tau` untuk $\tau \in \{1/2, 1/3, 1/5, 1/20\}$, kasus identik pada $\tau = 1/1$, dan pasangan acak).
  - **$Z = -1$ dan $Z = +1$:** Terverifikasi hadir di seluruh 4 konfigurasi: $Z = -1$ sebanyak `(5, 5, 6, 6)` dan $Z = +1$ sebanyak `(9, 10, 7, 8)` — persis cocok dengan catatan `_notes_:20` (`Z = −1 (5–6), Z = +1 (7–10)`).
  - **Bobot maksimum $w_{\max} = 500$ & rentang ekstrem $Z$:** `w_max_disjoint_500_500` dan `w_max_identical_500` tercakup di semua konfigurasi (14–18 evaluasi per konfigurasi), mendorong $Z$ hingga $[-32000, +32500]$ pada $t = 65537$ (batas $\pm 32768$; kelipatan 500/1000 paling rapat) dan $[-516000, +516000]$ pada $t = 1032193$ (batas $\pm 516096$; kelipatan 500/1000 paling rapat).
  - **Bobot minimum $|\mathbf{q}| = 1$:** 3 kasus eksplisit (`q_weight_1_in_x_weight_1`, `q_weight_1_in_x_weight_2`, `q_weight_1_disjoint_x_weight_7`).
  - **Bit hanya di baris 2 & lintas baris ($L = 8192$):** `row2_only_c20_u40_v40` (slot `4096..8191`) dan `overlap_split_both_rows_c20_u60_v60` (10 di baris 1 + 10 di baris 2), masing-masing dievaluasi pada semua ambang (14 evaluasi di $t=65537$; 18 evaluasi di $t=1032193$) lengkap dengan kontrol negatif tanpa *row-swap*.
- **Verifikasi hitungan 1.904 evaluasi dari JSON:**
  - `Cfg 0` ($L=4096, t=65537$): `7×7 + 12×1 + 100×4 = 461` (`len(pairs) = 461`).
  - `Cfg 1` ($L=4096, t=1032193$): `7×9 + 12×1 + 100×4 = 475` (`len(pairs) = 475`).
  - `Cfg 2` ($L=8192, t=65537$): `9×7 + 12×1 + 100×4 = 475` (`len(pairs) = 475`).
  - `Cfg 3` ($L=8192, t=1032193$): `9×9 + 12×1 + 100×4 = 493` (`len(pairs) = 493`).
  - **Total = `461 + 475 + 475 + 493 = 1.904` evaluasi $Z$**, tepat cocok dengan `_notes_:20`. Hitung ulang independen atas seluruh 1.904 rekaman JSON (`Z_ref`, `bit_ref` dari `(q_w, x_w, ip, tau)`, serta `ip_dec/Z_dec/bit_dec`) memberi **0 mismatch**. Re-run penuh ke `/tmp/rev9_ofhe1_out` menghasilkan 1.904 rekaman yang **identik** pada seluruh bidang deterministik.

### 3. Guard 1 & Guard 2 Proaktif (`CLAUDE.md` §3A)

- **Guard 1 & validasi input (`openfhe_bfv_feasibility.py:50-63, 82-95, 373-378, 470-488`):**
  - `validate_binary` mengecek bentuk `(L,)` dan keanggotaan `{0, 1}`; `guard1` menolak `|q| < 1` atau `|q| > w_max` (dan idem untuk `x_i`) dengan `ValueError`. `validate_plain_modulus` memvalidasi `t` ganjil prima dan `t % (2n) == 1`.
  - Self-test (`guard1_selftest`, JSON `guard1_selftest`) terverifikasi menolak seluruh 6 uji negatif: `empty_q`, `overweight_q` (`501`), `non_binary_q` (`2`), `bad_t_65536` (genap), `bad_t_65539` (prima $\equiv 3 \pmod{16384}$), dan `bad_t_12289` (prima $\equiv 12289 \pmod{16384}$).
- **Guard 2 proaktif (`baris 66-79, 303-320`):**
  - Dijalankan **sebelum `make_context(t)` dan sebelum enkripsi apa pun** (proaktif). Syarat yang diperiksa persis sesuai `CLAUDE.md` §3A: $a, b \in \mathbb{Z}^+$, $0 < a \le b$, $\gcd(a, b) = 1$, dan $\max(2aw, (b-a)w) \le (t-1)/2$.
  - Verifikasi contoh $\tau$ yang ditolak (pada $w = 500$):
    - $t = 1032193$, $(t-1)/2 = 516096$: `1/1034` ($\max(1000, 516500) = 516500 > 516096$) & `517/518` ($\max(517000, 500) = 517000 > 516096$) → **DITOLAK**. Batas aman terketat `1/1033` ($516000$) dan `516/517` ($516000$) → **DITERIMA**.
    - $t = 65537$, $(t-1)/2 = 32768$: `1/100` ($49500 > 32768$), `1/67` ($33000 > 32768$), `33/34` ($33000 > 32768$), serta `1/1033` & `516/517` dari `boundary_taus` → **DITOLAK**. Batas aman terketat `1/66` ($32500$) dan `32/33` ($32000$) → **DITERIMA**.
    - Umum (`@*`): `2/4` ($\gcd = 2$), `3/2` ($\tau > 1$), `0/1` ($a \le 0$) → semua **DITOLAK** dengan pesan eksplisit.
  - **Bukti empiris keharusan Guard 2:** Saat Guard 2 sengaja dilewati pada pengujian independen kami (`w=500`, pasangan identik): $t = 65537, \tau = 1/67$ menghasilkan $Z_{\text{asli}} = +33000$ (bit `1`) yang terdekripsi sebagai `-32537` (bit `0` — salah!); $t = 1032193, \tau = 1/1034$ menghasilkan $Z_{\text{asli}} = +516500$ (bit `1`) yang terdekripsi sebagai `-515693` (bit `0` — salah!).
- **Celah perilaku penolakan untuk WP4 (lihat Temuan P3):** Untuk argumen `--taus`, baris 309 menyaring $\tau$ terlarang diam-diam ke `taus_ok` alih-alih *fail-fast*, dan baris 364 masih mengoper `taus` tak-tersaring ke `build_cases`. Ini aman pada run OFHE1 default (semua `--taus` valid), tetapi wajib diubah menjadi *fail-fast* sebelum WP4.

### 4. Timer, Ukuran, Warmup/Median, & Perbandingan TenSEAL

- **Timer per operasi tanpa amortisasi tersembunyi (`openfhe_bfv_feasibility.py:208-221, 253-256, 336-343, 379-410`):**
  - `keygen_pk_sk_ms` (`1,76–1,77 ms`), `relin_key_ms` (`2,55–2,57 ms`), `rotation_keys_12_ms` (`30,26–30,43 ms`), dan `row_swap_key_ms` (`2,52–2,58 ms`) diukur terpisah (median 5 ulangan).
  - `encrypt_vector_ms` (`4,48–4,50 ms`, 232–236 sampel), `encrypt_norm_ms` (`4,41–4,47 ms`, 232–236 sampel), `evalmult_ct_ct_ms` (`6,77–6,81 ms`, 116–118 sampel), dan `slot_sum_manual_ms` (`14,89–14,91 ms` untuk $L=4096$; `16,03–16,12 ms` untuk $L=8192$, 116–118 sampel) seluruhnya terpisah.
  - `affine_Z_single_tau_ms` (`0,317 ms`, 440–466 sampel) memanggil `affine_z` per ambang tunggal dan menyertakan `EvalAdd(ct_qn, ct_xn)` di setiap pemanggilan — **tidak ada amortisasi lintas ambang** seperti di `jaccard_bfv_singlekey.py:187-191`. (Pra-enkode `const_pt(a)` dan `const_pt(a+b)` di baris 360–362 dilakukan sekali per kueri, wajar untuk pemindaian basis data.)
  - `decrypt_Z_test_only_ms` (`0,532–0,565 ms`, 440–466 sampel) hanya mengukur 1 dekripsi `zc` (`SetLength(1)`), terpisah dari dekripsi `ip_ct` di baris 388 dan tidak mencampur panggilan pertama `SetLength(RING_N)` (baris 409).
- **Ukuran serialisasi biner (`baris 265-266, 353-358, 386-387, 424`; JSON `sizes`):**
  - `ct_vector_fresh_bytes = 263.011 B` (`256,8 KiB`), `ct_norm_fresh_bytes = 263.011 B` (`256,8 KiB`), **total per pasien (vektor + norma) = `526.022 B` (`513,7 KiB`)**, `ct_ip_after_sum_bytes = ct_Z_bytes = 263.211 B` (`257,0 KiB`), `public_key = 262.967 B` (`256,8 KiB`), `relin_key = 525.405 B` (`513,1 KiB`), `rotation+rowswap keys = 6.297.201 B` (`6,01 MiB`, 12 kunci, $L=4096$) / `6.821.909 B` (`6,51 MiB`, 13 kunci, $L=8192$). Ukuran payload cocok persis dengan $2\text{ polinomial} \times 8192\text{ koef} \times 2\text{ limb RNS} \times 8\text{ B} = 262.144\text{ B} = 256{,}0\text{ KiB}$ ditambah `867 B` header serialisasi OpenFHE.
- **Warmup, median, & reproduktibilitas:**
  - Warmup 3 kasus + 116–466 sampel per operasi sangat wajar dan stabil (re-run independen kami di mesin yang sama cocok dalam $\le 1{,}5\%$, mis. `slot_sum_manual` $L=8192, t=1032193$: `16,120 ms` vs `16,102 ms`). Catatan minor: `keygen_reps` dan `EvalSum` belum memakai 1 langkah warmup (meski median dari 5 meredam outlier pertama), `EvalSum` diukur pada ciphertext *fresh* dan `batchSize = 8192` walau $L=4096$ (uji kami memastikan `EvalSum` fresh `11,81 ms` $\approx$ pasca-`EvalMult` `11,78 ms`), dan JSON baru melaporkan median (belum `p95`/`mean`/`std`).
- **Perbandingan dengan TenSEAL lama (`_notes_:26-35`):**
  - Secara jujur dan eksplisit dinyatakan **tidak sebanding langsung** (`_notes_:34-35`: hardware berbeda, thread TenSEAL tidak tercatat, $\log_2 q$ 120 vs $\le 218$ bit, format serialisasi berbeda, satuan "KB" TenSEAL lama = `len/1024` = KiB). Semua angka TenSEAL yang dikutip (`844,6 KB`, `±422 KB`, `24 rotasi`, `97,3 ms`) cocok dengan `experiments/results/jaccard_bfv_singlekey_L{4096,8192}.json` dan `jaccard_bfv_singlekey_results_2026-10-26.md`.

### 5. Kebocoran Slot `1..n−1` dari $\llbracket Z \rrbracket$ & Evaluasi Usulan Masking (`× e_0`)

Bagian ini menghasilkan **dua temuan utama (P1 dan P2)**:

1. **Pencatatan kebocoran & bug uji `slot_leakage_check` (P2):**
   - Secara konseptual, penjelasan di `openfhe_bfv_feasibility.py:419-421` dan `_notes_:47-48` **benar untuk $L = 8192$**: setelah 12 rotasi kolom + 1 *row-swap*, seluruh 8.192 slot memuat $\langle \mathbf{q}, \mathbf{x} \rangle$, sementara ciphertext norma hanya mengisi slot 0, sehingga slot `1..8191` dari $\llbracket Z \rrbracket$ berisi $(a+b)\langle \mathbf{q}, \mathbf{x} \rangle$ (irisan mentah terskala).
   - **Namun bukti pengujian di kode cacat:** `slot_leakage_check` (`baris 413-422`) hanya dijalankan saat `slot_leak is None`, yaitu pada kasus pertama (`idx = 0`, `disjoint_10_10`) yang memiliki $\langle \mathbf{q}, \mathbf{x} \rangle = 0$! Akibatnya `(a+b) * inter == 0`, sehingga syarat `v == (a+b) * inter` hanya menguji `v == 0` secara hampa (*vacuously true*)!
   - Lebih lanjut, `write_md:548` mengambil `js["configs"][0]["slot_leakage_check"]` (yaitu **$L = 4096$, tanpa *row-swap***!) dan mencetak di `.md:66`: `8191/8191 of slots 1..n−1 of ⟦Z⟧ equal (a+b)⟨q,x⟩ (case disjoint_10_10, τ=1/2)`.
   - **Verifikasi independen pada pasangan non-disjoint (`inter = 50, τ = 1/2`, nilai bocoran $= 150$):**
     - **$L = 4096$ (tanpa *row-swap*):** hanya **4.095/8.191** slot (baris 1: `1..4095`) yang berisi `150`, sedangkan seluruh baris 2 (`4096..8191`) berisi **`0`** (`0/4096` berisi `150`).
     - **$L = 8192$ (dengan *row-swap*):** seluruh **8.191/8.191** slot (`1..8191`) benar-benar berisi `150`.
   - Uji `slot_leakage_check` harus dijalankan pada kasus **non-disjoint** ($\langle \mathbf{q}, \mathbf{x} \rangle > 0$) dan dilaporkan terpisah untuk $L=4096$ vs $L=8192$.

2. **Usulan masking (`× e_0`) TIDAK cukup — gagal dekripsi pada $t = 1.032.193, \text{depth}=1, \log_2 q = 120$ (P1):**
   - `openfhe_bfv_feasibility.py:420` dan `_notes_:48` mengusulkan: *"kalikan ⟦⟨q,x⟩⟧ dengan plaintext one-hot e₀ (menambah noise, tidak menambah level ct×ct)"*.
   - **Mengapa catatan ini tidak memadai dan menyesatkan untuk J1:** Dalam SIMD BFV, `const_pt(a+b)` dikodekan menjadi polinomial konstanta derajat-0 dengan norma $\ell_1 = a+b$, sedangkan vektor *one-hot* $\mathbf{e}_0 = (1, 0, \dots, 0)$ dikodekan lewat $\text{INTT}(\mathbf{e}_0) \in \mathbb{Z}_t[X]/(X^n+1)$ menjadi **polinomial padat berderajat $n-1$** dengan koefisien seragam di $[-(t-1)/2, (t-1)/2]$ ($\|e_0\|_2 \approx \sqrt{n/12}\cdot t \approx 2{,}7 \times 10^7$ untuk $t = 1.032.193$). Mengalikan ciphertext kedalaman-1 dengannya menambahkan $\approx 25$ bit noise — hampir setara 1 level kedalaman perkalian tambahan!
   - **Bukti empiris independen di OpenFHE 1.6.1 (20 ulangan per konfigurasi, $n = 8192$, `HEStd_128_classic`):**

     | Konfigurasi ($L=8192$) | $\tau$ uji | `unmasked` | `ip * e_0` | Gabungan `ip * ((a+b)e_0)` | `(ip * e_0) * (a+b)` | `Z * e_0` | `Z + rmask` (`EvalAdd`) |
     |---|---|---|---|---|---|---|---|
     | $t=65537$, depth 1 ($\log_2 q=120$, ct `256,8 KiB`) | `1/66` | **20/20** | **ok** | **20/20** | — | **20/20** | **ok** |
     | $t=1032193$, depth 1 ($\log_2 q=120$, ct `256,8 KiB`) | `1/2` | **20/20** | **11/20** *(L=4096: 14/20)* | **11/20** | **0/20** | **0/20** | **ok** |
     | $t=1032193$, depth 1 ($\log_2 q=120$, ct `256,8 KiB`) | `1/1033` | **20/20** | gagal | **12/20** | gagal | **0/20** | **ok** |
     | $t=1032193$, depth 2 ($\log_2 q=180$, ct `385,0 KiB`) | `1/1033` | **20/20** | — | **20/20** | — | **20/20** | — |

   - **Implikasi arsitektur J1 yang wajib dicatat:**
     1. Jika J1 memakai masking `× e_0` dengan $t = 1.032.193$, parameter $\text{depth}=1, \log_2 q = 120$ **tidak dapat dipakai**; setidaknya diperlukan $\log_2 q = 180$ bit (`SetMultiplicativeDepth(2)` → ciphertext naik **+50%**, `256,8 → 385,0 KiB`).
     2. Bahkan tanpa `× e_0`, di J1 *noise flooding* `Enc2Share` ($\sigma_{\text{flood}} \ge 2^{40} \sigma_{\text{RLWE}}$) secara independen membutuhkan $\ge 40+$ bit ruang modulus $q$ tambahan — sehingga jika digabung dengan `× e_0`, $\log_2 q$ akan melampaui batas `218` bit untuk $n = 8192$ (`HEStd_128_classic`) dan berpotensi memaksa $n = 16384$ (menggandakan ukuran dan waktu).
     3. Alternatif yang jauh lebih efisien untuk J1 adalah **masking aditif acak** (`EvalAdd` dengan $[0, r_1, \dots, r_{n-1}] \pmod t$, 0 noise perkalian) yang ditambahkan oleh tiap rumah sakit $H_m$ pada share-nya saat `Enc2Share` (bukan hanya oleh cloud agar aman terhadap kolusi cloud + $M-1$ RS), atau merancang `Enc2Share` yang hanya mengekstrak/mengonversi slot 0.

### 6. Kepatuhan terhadap Temuan WP2 (`review_math_code_v1_2026-11-25.md`) & Kesiapan WP4

| Item "Wajib Sebelum WP4" (`review_math_code_v1_2026-11-25.md:270-288`) | Status di `openfhe_bfv_feasibility.py` | Sisa pekerjaan sebelum WP4 (data REAL) |
|---|---|---|
| 1. Guard 2 proaktif + `--plain-modulus` (`65537, 1032193`) + validasi $t$ prima NTT (K2) | **Sebagian besar terpenuhi** (`baris 59-79, 301-320, 559`) | Ubah `--taus` yang melanggar Guard 2 menjadi **fail-fast (`raise ValueError`)**, jangan disaring diam-diam (`baris 309, 364`). |
| 2. Arsitektur $L=8192$ (1 ct + 12+1) & pemasangan library FHE di Linux (K4) | **Terpenuhi penuh** (OpenFHE 1.6.1 di `~/.venvs/doctoral-openfhe`) | Pertahankan jalur manual 12+1 (`EvalRotate` + `EvalAutomorphism(16383)`). |
| 3. Validasi biner `{0,1}`, referensi `&`/`|`, `center_lift`, uji batas `Z=0, ±1`, ekstrem, baris 2, label data (P3) | **Terpenuhi untuk OFHE1** (`baris 91-113, 149-185, 388-430`) | Ganti `DATA_LABEL` hardcode (`baris 43`) dengan argumen wajib `--data-label {REAL, SYNTHETIC}`; tambah loader matriks `.npy` + metadata lokus `(CHROM, POS, REF, ALT, carrier_allele)` dari WP1b; pastikan exit code memeriksa self-test (`baris 604-606`). |
| 4. Timer terpisah tanpa amortisasi, ukuran ct vektor + norma + kunci, warmup, metadata hardware, `log2 q` & `sec_level`, tanpa `except Exception: pass`, sisa *noise budget* (P1, P2) | **Terpenuhi kecuali *noise budget*** (keterbatasan API `openfhe-python`, dicatat jujur di `_notes_:38-39`) | Tambah `p95`, `mean`, `std` (bukan median saja); pisahkan waktu *offline* (keygen, enkripsi DB) vs *online* per kueri ($N=104$ JPT, $N=504$ EAS); tambah uji stres margin noise multi-ulangan pada $\tau$ terkalibrasi WP4a; bersihkan cache kunci di akhir konfigurasi. |
| 5. Sinkronisasi `fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`, `SKILL.md` (P6) | Di luar cakupan OFHE1 (`SKILL.md` sudah disinkronkan 2026-11-25) | Tetap jadwalkan pembaruan dua skrip bantu lama sebelum submit C1 agar tidak kontradiktif di repo. |

### 7. Ketepatan Usulan Perubahan Dokumen di `_notes_` (Baris 52–57)

1. **Usulan 1 (`_notes_:53-54` — klaim 12 + 1 & nama fungsi):**
   - **Inti tepat**, karena OpenFHE 1.6.1 benar memverifikasi 12 rotasi kolom + 1 *row-swap* pada 1 ciphertext $L=8192$ (berbeda dari TenSEAL lama: 2 ct tanpa *row-swap*).
   - **Dua koreksi wajib sebelum diedit Antigravity:**
     - **Jangan tulis `EvalRotate (±2^k)`!** Kode (`baris 204`) hanya memakai **12 offset positif `+2^k`** ($k = 0, \dots, 11$, menghasilkan 12 kunci rotasi + 1 kunci automorfisme `2n-1` = 13 kunci total), bukan `±2^k` (24 kunci). Tulis **`EvalRotate(+2^k, k=0..11)` + `EvalAutomorphism(2n − 1)`**.
     - Selain `CLAUDE.md:68`, `SKILL.md:29` (kedua salinan: `.agents/skills/` dan `.claude/skills/`!), dan `SLR_dan_Roadmap_PhD_3Tahun.md:59`, ikut perbarui juga **`MASTER_RESEARCH_PLAN.md:137`** yang saat ini masih mencantumkan nama fungsi salah `EvalRotateRows`.
2. **Usulan 2 (`_notes_:55-56` — `422 KB` → `256,8 KiB/ct`, `513,7 KiB/pasien`):**
   - **Tepat untuk spesifikasi protokol aktif (`README.md:41`)**, karena `256,8 KiB` (263.011 B) adalah ukuran 1 ciphertext OpenFHE depth 1 ($\log_2 q = 120$) dan `513,7 KiB` (526.022 B) adalah total per pasien (vektor + norma).
   - **Dua kualifikasi wajib:**
     - **Jangan menimpa angka historis `~422 KB`** di `README.md:68` dan `MASTER_RESEARCH_PLAN.md:165` — kedua baris itu mencatat hasil uji eksplorasi TenSEAL pra-repo (`prep_jpt.py` + `demo_hamming_he.py`, $\log_2 q \le 218$), bukan konfigurasi OpenFHE saat ini.
     - Nyatakan eksplisit bahwa `256,8 KiB/ct` (`513,7 KiB/pasien`) berlaku untuk **C1 single-key OpenFHE `depth=1, log2 q=120` (SYNTHETIC OFHE1)**; di **J1** (3-of-3 + *noise flooding* `Enc2Share` dan/atau masking), $\log_2 q$ dan ukuran ciphertext akan lebih besar.
3. **Usulan 3 (`_notes_:57` — tambah syarat masking slot `1..n−1` di `SKILL.md`):**
   - **Tepat dan penting**, namun **wajib dilengkapi peringatan Temuan P1** (jangan menyarankan `× e_0` di `depth=1, log2 q=120` pada $t=1.032.193$; pilih masking aditif acak per-share saat `Enc2Share`, ekstraksi slot 0 saja, atau naikkan `q`/`depth` bila memakai `× e_0`), dan terapkan identik ke `.agents/skills/fhe-genomic-protocol/SKILL.md` dan `.claude/skills/fhe-genomic-protocol/SKILL.md`.

---

## Daftar Temuan (KRITIS / PENTING / MINOR)

### KRITIS
- **Tidak ada temuan KRITIS untuk cakupan uji kelayakan single-key C1 (OFHE1).** *(Catatan: Temuan **P1** di bawah bersifat **KRITIS bagi desain J1 / `Enc2Share`**, bukan bloker C1 single-key.)*

### PENTING

- **P1 — Usulan masking `× e_0` gagal dekripsi (*noise overflow*) pada $t = 1.032.193, \text{depth}=1, \log_2 q = 120$ (KRITIS bagi desain J1)**
  - **Lokasi:** `experiments/scripts/openfhe_bfv_feasibility.py:420`; `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_notes_v1_2026-11-25.md:48-50, 57`.
  - **Bukti:** Pada $t = 1.032.193, \text{depth}=1, \log_2 q = 120$, uji 20 ulangan di OpenFHE 1.6.1 menunjukkan `Z * e_0` gagal **0/20** dan `(ip * e_0) * (a+b)` gagal **0/20** bahkan pada $\tau = 1/2$; `ip * e_0` saja hanya lolos **11/20** ($L=8192$) / **14/20** ($L=4096$); gabungan `ip * ((a+b)e_0)` gagal stokastik (**11/20** di $\tau = 1/2$, **12/20** di $\tau = 1/1033$). Penyebabnya: $\text{INTT}(\mathbf{e}_0)$ adalah polinomial padat derajat $n-1$ dengan koefisien $\sim \pm t/2$ ($\approx 25$ bit tambahan noise). Pada `depth = 2` ($\log_2 q = 180$, ct `385,0 KiB`, +50%), `× e_0` lolos **20/20**. Masking aditif acak `Z + [0, r_1, ..., r_{n-1}]` (`EvalAdd`) bebas noise perkalian dan lolos pada `depth = 1`.
  - **Usulan:** Revisi catatan J1 di `_notes_` (atau versi berikutnya) dan saat memperbarui `SKILL.md`: jangan sajikan `× e_0` sebagai operasi gratis di `depth=1, log2 q=120`; rekomendasikan masking aditif per-share saat `Enc2Share` / ekstraksi slot-0 saja, atau hitung ulang `log2 q` (dan $n$) untuk J1 bersama *noise flooding* $\ge 2^{40}$.

- **P2 — Uji `slot_leakage_check` hampa (*vacuous-zero*) pada `disjoint_10_10` ($\langle \mathbf{q}, \mathbf{x} \rangle = 0$) dan salah angka untuk $L = 4096$**
  - **Lokasi:** `experiments/scripts/openfhe_bfv_feasibility.py:413-422, 548-550`; `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v1_2026-11-25.md:66`.
  - **Bukti:** `slot_leakage_check` dijalankan pada `cases[0]` (`disjoint_10_10`, `inter = 0`), sehingga `(a+b)*inter = 0` dan `v == 0` lolos hampa untuk 8.191/8.191 slot. `.md:66` mencetak `configs[0]` ($L = 4096$, tanpa *row-swap*) sebagai `8191/8191`, padahal pada pasangan non-disjoint (`inter = 50, τ = 1/2`, nilai `150`), pengujian independen kami menunjukkan $L = 4096$ hanya membocorkan **4.095/8.191** slot (baris 1: `1..4095`, baris 2 = `0`), sedangkan $L = 8192$ membocorkan seluruh **8.191/8.191** slot.
  - **Usulan:** Jalankan `slot_leakage_check` pada kasus dengan $\langle \mathbf{q}, \mathbf{x} \rangle > 0$ (mis. `identical_50` atau kasus non-disjoint pertama) dan cetak hasil per konfigurasi $L$ di laporan Markdown.

- **P3 — Guard 2 pada `--taus` menyaring diam-diam alih-alih *fail-fast*, dan exit code `main()` mengabaikan kegagalan self-test**
  - **Lokasi:** `experiments/scripts/openfhe_bfv_feasibility.py:309, 364, 402, 604-606`.
  - **Bukti:** Ambang ilegal di `--taus` tidak menimbulkan error melainkan disaring diam-diam ke `taus_ok`, sementara baris 364 tetap meneruskan `taus` tak-tersaring ke `build_cases` (tetap mengenkripsi pasangan `Z_eq_*` untuk ambang yang ditolak). Baris 604–606 hanya mengecek `mismatch_ip/Z/bit`, sehingga kegagalan `guard1_selftest`, `guard2_must_reject`, `row_swap_control`, atau `evalsum_crosscheck["match"]` tetap mengembalikan exit code `0`.
  - **Usulan:** Di skrip WP4, buat `--taus` gagal Guard 2 langsung `raise ValueError` (hanya `--boundary-taus` yang opsional disaring per $t$), dan sertakan seluruh self-test dalam penentuan exit code.

- **P4 — Tiga ketidakpresisian pada usulan pembaruan dokumen di `_notes_:52-57`**
  - **Lokasi:** `experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_notes_v1_2026-11-25.md:53-57`.
  - **Bukti:** (1) Menulis `EvalRotate (±2^k)` padahal implementasi memakai 12 offset positif `+2^k` (`baris 204`); (2) daftar dokumen melewatkan `MASTER_RESEARCH_PLAN.md:137` (`EvalRotateRows`); (3) pembaruan `422 KB → 256,8 KiB/ct` harus membedakan deskripsi protokol aktif (`README.md:41`) dari catatan historis TenSEAL (`README.md:68`, `MASTER_RESEARCH_PLAN.md:165`) dan mengualifikasi cakupan C1 `depth=1, log2 q=120`.
  - **Usulan:** Sampaikan ketiga koreksi ini kepada Antigravity sebelum pembaruan dokumen kanonik disetujui `@avip`.

- **P5 — Margin *noise budget* belum diukur otomatis & pelaporan statistik waktu baru median saja**
  - **Lokasi:** `experiments/scripts/openfhe_bfv_feasibility.py:457`; `_notes_:38-39`.
  - **Bukti:** `openfhe-python` tidak mengekspos sisa *noise budget* BFV; JSON hanya menyimpan median waktu (tanpa `p95`, `mean`, `std`).
  - **Usulan:** Untuk WP4, tambahkan uji stres multi-ulangan pada $\tau$ terkalibrasi WP4a & ekstrem sebagai bukti margin noise empiris, serta laporkan `median`, `p95`, `mean`, `std`, dan waktu total *online* per kueri.

### MINOR

- **M1 — Hardcode `DATA_LABEL = "SYNTHETIC"` dan `"date": "2026-11-25"`, serta tanpa validasi rentang `L` dan `w_max`** (`openfhe_bfv_feasibility.py:43, 66-79, 230, 580`): jika `--L > 8192` crash saat broadcast di `encrypt_vec:230`; `--w-max 0` tidak ditolak `guard2`.
- **M2 — `assert bit_fraction == bit_z` hilang bila `python -O`** (`baris 112`): ganti dengan `if bit_fraction != bit_z: raise RuntimeError(...)`.
- **M3 — Pengukuran `EvalSum` pada ciphertext *fresh* dan `batchSize = 8192` walau $L=4096$, serta tanpa warmup untuk keygen/`EvalSum`** (`baris 337, 444-447`): uji kami menunjukkan `EvalSum` fresh (`11,81 ms`) $\approx$ pasca-`EvalMult` (`11,78 ms`), tetapi sebaiknya tetap konsisten diukur pada `prod` dengan 1 warmup.
- **M4 — Cache kunci statis OpenFHE tidak dibersihkan di akhir `run_config` (setelah `cc2`)** (`baris 341, 439-440`): aman di OFHE1 karena serialisasi difilter via `tag`, namun sebaiknya dipanggil `ClearEvalMultKeys()` dan `ClearEvalAutomorphismKeys()` di akhir setiap konfigurasi agar hemat RAM di WP4.
- **M5 — Redaksi ringan `_notes_:31` vs `_notes_:34` & cakupan kecil self-test**: `_notes_:31` menyebut `"1 inti"` (klaim prosa laporan TenSEAL lama) sedangkan `_notes_:34` menyebut `"tidak tercatat thread-nya"` (benar untuk JSON); `guard1_selftest:470-488` belum menguji entri negatif (`-1`) dan `empty_x`; `find_counts_for_z:135` (`cmax=120`) dapat diam-diam mengembalikan `None` jika `a > 120`.

---

## Daftar Wajib Sebelum WP4 (BFV Single-Key OpenFHE pada Data REAL)

1. **Integrasi data REAL WP1b + label eksplisit:**
   - Tambahkan loader matriks `.npy` + verifikasi file metadata lokus `(CHROM, POS, REF, ALT, carrier_allele)` dari WP1b, validasi `1 <= L <= 8192`, `np.isin(X, (0, 1)).all()`, dan Guard 1 atas seluruh baris indeks & kueri (selaras G-d: buang/tolak vektor kosong, jangan memutasi data).
   - Wajibkan argumen `--data-label` (`REAL` untuk latar 1000G murni; `SYNTHETIC` bila ada spike-in ClinVar S1 sesuai playbook v2 & `CLAUDE.md` §5D.4), otomatis masuk ke nama folder/berkas berversi (`_v<N>_<YYYY-MM-DD>`) dan JSON, dengan tanggal dinamis.
2. **Pengerasan Guard 2 & verifikasi otomatis (P3, M2):**
   - Buat `--taus` (ambang terkalibrasi WP4a) yang melanggar Guard 2 **fail-fast (`raise ValueError`)** sebelum enkripsi; validasi `w_max >= 1`.
   - Jadikan exit code `main()` non-zero apabila ada kegagalan pada mismatch, `guard1_selftest`, `guard2_must_reject`, `row_swap_control`, maupun kecocokan hasil retrieval (TP/FP/FN/TN) terhadap plaintext WP4a; ganti `assert` baris 112 menjadi `raise RuntimeError`.
3. **Perbaikan uji kebocoran slot (P2):**
   - Uji `slot_leakage_check` pada pasangan dengan $\langle \mathbf{q}, \mathbf{x} \rangle > 0$ untuk tiap $L$ (melaporkan `4095/8191` di $L=4096$ dan `8191/8191` di $L=8192$), dan dokumentasikan temuan P1 untuk tim J1.
4. **Metrik benchmark siap makalah C1 & kebersihan memori (P5, M3, M4):**
   - Laporkan `median`, `p95`, `mean`, `std` untuk setiap operasi; tambahkan 1 warmup untuk keygen; pisahkan biaya *offline* (keygen, enkripsi basis data) vs *online* per kueri (enkripsi kueri + $N \times$ `EvalMult` + `slot_sum_manual` + `affine_Z`) untuk $N = 104$ (`JPT`) dan $N = 504$ (`EAS`) pada `OMP_NUM_THREADS=1` (dan opsional multi-thread terpisah bila dilaporkan).
   - Tambahkan uji stres margin noise multi-ulangan pada $\tau$ terkalibrasi WP4a & ekstrem, dan bersihkan cache kunci statis OpenFHE di akhir tiap konfigurasi.
5. **Koreksi prasyarat pembaruan dokumen kanonik (P4):**
   - Terapkan ketiga koreksi presisi (poin §7 di atas) saat Antigravity memperbarui `CLAUDE.md`, `SKILL.md` (`.agents/` & `.claude/`), `MASTER_RESEARCH_PLAN.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, dan `README.md`.

---

## Perintah Verifikasi yang Dijalankan dan Hasilnya

Seluruh perintah bersifat **read-only terhadap repositori** (keluaran uji sementara ditulis ke `/tmp/rev9_ofhe1_out` lalu dihapus):

| # | Perintah | Hasil |
|---|---|---|
| 1 | `ghostex agents whoami; git status --short; git log -1 --oneline; ls -laR experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/; ls -la internal_review/reviews/` | Exit `0`. Sesi `Review uji kelayakan OpenFHE` (`G64u3`), `HEAD = a388057`, seluruh artefak OFHE1 (`.json`, `.md`, `_notes_`, `process_log/03..04.txt`) hadir. |
| 2 | `ls -la experiments/figures/process_log_2026-11-25/; ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/openfhe_bfv_feasibility.py --help` | Exit `0`. PNG `03_openfhe_install` & `04_openfhe_bfv_feasibility_SYNTHETIC` ada; CLI help sesuai kode. |
| 3 | `grep -n -E "422\|row-swap\|EvalRotate\|EvalAutomorphism\|256\.8\|513\.7" README.md MASTER_RESEARCH_PLAN.md SLR_dan_Roadmap_PhD_3Tahun.md CLAUDE.md .agents/skills/fhe-genomic-protocol/SKILL.md` + audit penuh JSON `openfhe_bfv_feasibility_SYNTHETIC_v1_2026-11-25.json` | Exit `0`. `EvalRotateRows` ditemukan di `CLAUDE.md:68`, `SKILL.md:29`, `MASTER:137`, `SLR:59`; `422 KB` ditemukan di `README:41,68` dan `MASTER:165`. JSON terhitung `461+475+475+493 = 1.904` evaluasi, 0 mismatch (hitung ulang independen `ip`/`Z`/`bit`/`Fraction`), `Z=0: (8,8,11,11)`, `Z=-1: (5,5,6,6)`, `Z=+1: (9,10,7,8)`. Terdeteksi `slot_leakage_check` memakai `disjoint_10_10`. |
| 4 | `mkdir -p /tmp/rev9_ofhe1_out && OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/openfhe_bfv_feasibility.py --out-dir /tmp/rev9_ofhe1_out --tag rev9check` | Exit `0`. Re-run penuh 4 konfigurasi: `total mismatches = 0`; seluruh bidang deterministik (`params`, `rotations`, `sizes`, `exactness`, `guard2_*`, `row_swap_control`, `slot_leakage_check`, seluruh 1.904 `pairs`) **identik** dengan JSON repo; median waktu cocok dalam $\le 1{,}5\%$. |
| 5 | Audit kriptografi independen OpenFHE (`~/.venvs/doctoral-openfhe/bin/python -I`): inspeksi `params_string` & `log2 q` (depth 1 vs 2), uji 12 posisi unit-vektor lintas 2 baris, uji kebocoran non-disjoint $L=4096$ vs $L=8192$, uji masking `× e_0` & `+ rmask`, dan bypass Guard 2 (`1/67`, `1/1034`) | Exit `0`. Terkonfirmasi: `depth=1 → log2 q=120.0 (256,85 KiB)`, `depth=2 → log2 q=180.0 (384,97 KiB)`; 12 unit-vektor 0 galat; non-disjoint `L=4096` bocor `4095/8191` (baris 2 = `0`), `L=8192` bocor `8191/8191`; bypass Guard 2 membalik bit `1→0` (`+33000 → -32537`, `+516500 → -515693`); pada $t=1032193, \text{depth}=1$: `Z*e_0` dan `(ip*e_0)*(a+b)` gagal; `Z+rmask` lolos. |
| 6 | Uji stres margin noise (20 ulangan per konfigurasi, `t ∈ {65537, 1032193}`, `depth ∈ {1, 2}`), tebing skalar `2^m`, primality/NTT check, `EvalSum` fresh vs pasca-`EvalMult`, dan pembersihan `/tmp/rev9_ofhe1_out` | Exit `0`. Unmasked lolos **20/20** pada `1/66` & `1/1033` dan skalar hingga $2^{18}$; `t=65537` depth 1 `× e_0` lolos 20/20; `t=1032193` depth 1 gagal (`L=4096 ip*e_0: 14/20`, `L=8192 ip*e_0: 11/20`, `fused (a+b)e_0: 11/20` di `1/2` & `12/20` di `1/1033`, `(ip*e_0)*(a+b): 0/20`, `Z*e_0: 0/20`), baru lolos **20/20** di `depth=2` ($\log_2 q=180$). `EvalSum` fresh `11,81 ms` $\approx$ pasca-`EvalMult` `11,78 ms`. |

---

## Cek ulang v2 (25 November 2026)

> **Lingkup cek ulang (read-only):** `experiments/scripts/openfhe_bfv_feasibility_v2.py`, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/` (`.json`, `.md`, `_notes_v2_2026-11-25.md`, `process_log/05–06`), dan PNG `experiments/figures/process_log_2026-11-25/05–06`. Bagian review v1 di atas dipertahankan utuh tanpa perubahan.

### Verdict per Item (P1–P5, M4, & Klaim Baru)

| Item | Verdict | Lokasi Kunci (`file:baris`) | Bukti & Catatan Verifikasi |
|---|---|---|---|
| **P1** — Eksperimen masking `× e₀` vs aditif `EvalAdd` (depth 1 & 2, 20 ulangan) | **TUNTAS (TERVERIFIKASI)** | `openfhe_bfv_feasibility_v2.py:528-588`; `.md:103-122`; `_notes_v2:33-61` | Seluruh 16 sel (4 konfigurasi × 2 depth × 2 $\tau$) terverifikasi dan direproduksi ke `/tmp`: pada $t=1.032.193, \text{depth}=1$, `(ip×e₀)` lalu affine dan `Z×e₀` gagal `0/20`, gabungan gagal stokastik (`12–16/20` di repo; `10–15/20` di re-run), `Z + mask aditif` lolos `20/20`, dan `depth=2` ($\log_2 q=180$, ct `385,0 KiB`) lolos `20/20`. |
| **Klaim baru 1** — `× e₀` lolos `20/20` di $t=65537, \text{depth}=1$ | **TERVERIFIKASI (bahkan 100/100 hingga $w=500$; dengan kualifikasi J1)** | `openfhe_bfv_feasibility_v2.py:551-586`; `_notes_v2:39, 43, 53-55` | Uji stres independen **100 ulangan** pada $L=8192, t=65537, \text{depth}=1$ (`w=80, τ=1/66`; `w=500, τ=1/66`; `w=500, τ=32/33`) memberi **`100/100`** pada seluruh varian (`unmasked`, `(ip×e₀) lalu affine`, `fused`, `Z×e₀`). Catatan: keunggulan $t=65537$ atas $t=1.032.193$ berasal dari **~8 bit total** ($\approx 4$ bit norma $\text{INTT}(\mathbf{e}_0)$ + $\approx 4$ bit ruang dekripsi $\lfloor q/(2t) \rfloor$, bukan $\log_2 t$ saja), dan tetap **belum** menyertakan *noise flooding* `Enc2Share` ($\ge 2^{40}$) untuk J1. |
| **P2** — Uji kebocoran slot non-disjoint per konfigurasi & per baris | **TUNTAS (TERVERIFIKASI)** | `openfhe_bfv_feasibility_v2.py:488-511, 671-679`; `.md:92-101`; `_notes_v2:25-31` | Memakai pasangan non-disjoint (`ip=50, |q|=|x|=80, τ=1/2`, bocoran `150`) di seluruh 4 konfigurasi: $L=4096$ bocor `4095/8191` (baris 1 `4095/4095`, baris 2 `0/4096` dan `4096/4096 = 0`); $L=8192$ bocor `8191/8191` (baris 1 `4095/4095`, baris 2 `4096/4096`). Re-run identik 100%. |
| **P3** — Guard 2 fail-fast `--taus` + exit code mencakup seluruh self-test (+ M2) | **TUNTAS (catatan minor N2)** | `openfhe_bfv_feasibility_v2.py:122-123, 320-326, 514-524, 726-727, 762-780`; `process_log/06` | Diverifikasi langsung: `--taus 1/2 1/100 --plain-modulus 65537` berhenti sebelum enkripsi dengan `ValueError` (`exit=1`). `assert` diganti `raise RuntimeError`; `--w-max < 1` ditolak; `overall_checks` mencakup 7 cek dan mengendalikan `exit_code`. Catatan minor N2: fail-fast masih di dalam loop `for L / for t`. |
| **P4** — Koreksi usulan perubahan dokumen di `_notes_v2` | **TUNTAS (TERVERIFIKASI)** | `_notes_v2:63-79` | Koreksi `EvalRotate(+2^k, k=0..11)` + `EvalAutomorphism(2n−1=16383)`, pemisahan angka aktif `README.md:41` vs historis TenSEAL (`README.md:68`, `MASTER:165`), serta aturan `SKILL.md` (kedua salinan) tepat. Pembuat juga menemukan 2 lokasi `EvalRotateRows` tambahan (`SLR_Research_Gap_Analysis.md:40`, `MODUL_BELAJAR_FROM_SCRATCH.md:105`) — **keduanya terverifikasi nyata via `grep -rn`** (total 7 berkas). |
| **P5 & Klaim baru 2** — Statistik `median/p95/mean/std` + waktu online `32,33 ms/pasangan` (+ M4 cache) | **SEBAGIAN — TEMUAN BARU PENTING (N1) pada `32,33 ms/pasangan`** | `openfhe_bfv_feasibility_v2.py:418-429, 466, 477, 481-485, 587`; `.md:34-65`; `_notes_v2:19-23` | `median/p95/mean/std` dan pembersihan cache kunci M4 sudah baik. **Namun** angka `online_per_pair_ms = 32,33 ms` ($L=8192, t=1.032.193$) mengandung 2 distorsi (N1 di bawah): memasukkan enkripsi kueri `+8,91 ms` ke biaya *per pasangan* (+38% inflasi) dan mengalami *pseudo-replication* (`n=466` dari hanya `118` pasangan unik). |

### Temuan Baru pada v2

- **N1 (PENTING — Wajib diperbaiki sebelum dipakai di tabel makalah C1 / WP4): Distorsi definisi dan *pseudo-replication* pada `online_per_pair_ms = 32,33 ms`**
  - **Lokasi:** `experiments/scripts/openfhe_bfv_feasibility_v2.py:418-428`; `openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md:42, 49, 56, 63, 65`; `openfhe_bfv_feasibility_SYNTHETIC_notes_v2_2026-11-25.md:21-23`.
  - **Bukti:**
    1. **Inflasi konseptual +38% per pasangan:** Baris 428 menghitung `t_eq + t_nq + t_mul + t_sum + t_aff` (`4,48 + 4,43 + 6,81 + 16,14 + 0,32 ≈ 32,33 ms`). Padahal enkripsi kueri (`t_eq + t_nq ≈ 8,91 ms`) hanya terjadi **1 kali per kueri**, bukan per pasien basis data. Biaya evaluasi server per pasangan pasien yang sebenarnya adalah `EvalMult + slot_sum + affine_Z ≈ 23,27 ms/pasangan` ($L=8192, t=1.032.193$; `22,00 ms` untuk $L=4096$). Jika `32,33 ms/pasangan` dikalikan $N=504$ (EAS), totalnya `16,29 s` alih-alih `8,91 ms + 504 × 23,27 ms = 11,74 s` (+38,8%). Meski `_notes_v2:22-23` sudah memberi catatan kaki jujur, label `online_per_pair_ms = 32,33 ms` rawan disalahkutip.
    2. ***Pseudo-replication* sampel (`n = 466` dari `118` pasangan independen):** Baris 428 berada di dalam loop `for (a, b) in case_taus:`, sehingga `t_eq, t_nq, t_mul, t_sum` (99,0% dari total waktu) diulang 4× untuk kasus acak, 7–9× untuk kasus dasar/row2, dan 1× untuk kasus `Z_eq_*`. Akibatnya `n = 466` melebih-lebihkan ukuran sampel independen (`118`), membobot berlebih kasus dasar 9:1, dan mendistorsi `p95`/`std`.
  - **Usulan (untuk WP4):** Pisahkan menjadi dua metrik terpisah: `query_encrypt_ms = t_eq + t_nq` (1× per kueri, `≈ 8,91 ms`) dan `server_eval_per_pair_ms = t_mul + t_sum + t_aff` dicatat **1× per pasangan** (`n = 118`, `≈ 23,27 ms`), lalu laporkan total latensi kueri online $T_{\text{enc,q}} + N \cdot T_{\text{eval,pair}}$ untuk $N = 104$ dan $N = 504$.

- **N2 (MINOR): Penempatan fail-fast `--taus` di dalam loop `for L / for t`**
  - **Lokasi:** `experiments/scripts/openfhe_bfv_feasibility_v2.py:320-323, 735-738`.
  - **Bukti:** Bila dijalankan `--plain-modulus 1032193 65537 --taus 1/2 1/100`, skrip menyelesaikan seluruh konfigurasi `1032193` dulu baru gagal saat masuk `65537`. Di WP4, validasi semua kombinasi `(L, t, tau)` dan `1 <= L <= 8192` di awal `main()` sebelum loop enkripsi.

- **N3 (MINOR): Detail minor kode & transkrip v2**
  - **Lokasi:** `openfhe_bfv_feasibility_v2.py:34` (contoh perintah di docstring masih menyebut `openfhe_bfv_feasibility.py`, bukan `_v2.py`); `baris 552` (`guard2(a, b, t, 500)` meng-hardcode `500` alih-alih `args.w_max`); `process_log/06_guard2_failfast.txt:2` mencatat path scratchpad sementara `/tmp/claude-1000/...` (kosmetik).

- **N4 (MINOR): Redaksi ringan di `_notes_v2:53-54`**
  - **Lokasi:** `openfhe_bfv_feasibility_SYNTHETIC_notes_v2_2026-11-25.md:53-54`.
  - **Bukti:** Menyebut $t=65537, \text{depth}=1$ sebagai "tambahan yang tidak ada di REV9" kurang akurat karena tabel REV9 §5 sudah memuat `20/20` untuk `fused` & `Z×e₀` pada $t=65537, \text{depth}=1$ (tambahan baru v2 adalah sel `(ip×e₀) lalu affine` dan $L=4096$). Penjelasan noise di baris 54 juga baru menyebut faktor norma $\text{INTT}(\mathbf{e}_0)$ ($\approx 4$ bit), belum menyebut $\approx 4$ bit tambahan dari batas ruang dekripsi $\lfloor q/(2t) \rfloor$ (total $\approx 8$ bit).

### Status Akhir Setelah Cek Ulang v2
- **OFHE1 dinyatakan SELESAI DAN TERVERIFIKASI** (P1, P2, P3, P4, dan M4 tuntas; tidak perlu iterasi v3 hanya untuk data SYNTHETIC).
- **Yang dibawa ke skrip WP4 (data REAL):** butir "Wajib sebelum WP4" (loader `.npy` + metadata WP1b + `1 <= L <= 8192`, `--data-label` wajib, verifikasi retrieval vs plaintext WP4a, uji stres margin noise pada $\tau$ terkalibrasi) **ditambah** perbaikan **N1** (pisahkan `query_encrypt_ms` dari `server_eval_per_pair_ms`, tanpa *pseudo-replication*) dan **N2** (validasi upfront seluruh `(L, t, tau)` sebelum loop).

### Perintah Verifikasi Cek Ulang v2 (Read-Only terhadap Repo)
1. `ls -laR experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/ experiments/figures/process_log_2026-11-25/` → seluruh berkas v2 & PNG `05–06` terverifikasi ada.
2. `mkdir -p /tmp/rev9_ofhe1_v2 && OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/openfhe_bfv_feasibility_v2.py --out-dir /tmp/rev9_ofhe1_v2 --tag v2check` + perbandingan JSON terhadap repo (`exit 0`, seluruh bidang deterministik pada 4 konfigurasi & 1.904 `pairs` identik; `/tmp/rev9_ofhe1_v2` dihapus setelahnya).
3. `OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/openfhe_bfv_feasibility_v2.py --taus 1/2 1/100 --plain-modulus 65537 --L 4096 --n-random 1 --out-dir /tmp/rev9_ff` → `ValueError` sebelum enkripsi, `exit=1` (`/tmp/rev9_ff` dihapus).
4. `grep -rn "EvalRotateRows" README.md MASTER_RESEARCH_PLAN.md SLR_Research_Gap_Analysis.md SLR_dan_Roadmap_PhD_3Tahun.md MODUL_BELAJAR_FROM_SCRATCH.md CLAUDE.md .agents/skills/ .claude/skills/` → tepat 7 lokasi terverifikasi, cocok 100% dengan `_notes_v2:66-70`.
5. Uji stres independen 100 ulangan di OpenFHE 1.6.1 untuk $L=8192, t=65537, \text{depth}=1$ (`w=80, τ=1/66`; `w=500, τ=1/66`; `w=500, τ=32/33`) → seluruhnya **`100/100`** (`unmasked`, `ip_e0_then_aff`, `fused`, `Z_e0`).
