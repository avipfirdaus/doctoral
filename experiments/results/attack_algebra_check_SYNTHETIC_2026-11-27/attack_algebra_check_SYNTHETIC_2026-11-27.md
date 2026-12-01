# T2 — Verifikasi aljabar serangan probe, syarat τ_min, Guard 2, dan kebijakan kueri C1 (SYNTHETIC, 2026-11-27)

**Label: SYNTHETIC.** Tidak ada data REAL yang dibaca. Semua vektor dibuat dari enumerasi lengkap (L kecil) atau undian acak ber-seed 20261127.
Brief: `research_management/task_specs/T2_attack_algebra_check.md` + tambahan koordinator (REV12b R1 a–c; bentuk v3 Σ_j (r_j q_j)(q_j − m_j); Fiat–Shamir).
Penulis: thread Claude (bukan penulis REFOCUS1). Reviewer berikutnya: thread Antigravity terpisah.

## Berkas
- Skrip aljabar: `experiments/scripts/attack_algebra_check.py` (Python standar + `fractions.Fraction`).
- Skrip OpenFHE (uji kecil cek biner): `experiments/scripts/binary_check_order_openfhe.py` (venv `~/.venvs/doctoral-openfhe`, OpenFHE BFV, `HEStd_128_classic`, n = 8192).
- Keluaran: `attack_algebra_check_SYNTHETIC_2026-11-27.json`, `binary_check_order_openfhe_SYNTHETIC_2026-11-27.json` (folder ini).
- Transkrip: `process_log/T2_attack_algebra_check_transcript.txt`, `process_log/T2_binary_check_order_openfhe_transcript.txt`.
- PNG: `experiments/figures/process_log_2026-11-27/T2_attack_algebra_check_SYNTHETIC_v1_2026-11-27.png`,
  `experiments/figures/process_log_2026-11-27/T2_binary_check_order_openfhe_SYNTHETIC_v1_2026-11-27.png`.

Notasi (CLAUDE.md §3A): u = |q|, v = |x_i|, c = ⟨q, x_i⟩, τ = a/b tereduksi, 0 < τ ≤ 1, J = c/(u+v−c), Z = (a+b)c − a(u+v), bit = 1(Z ≥ 0) ⇔ J ≥ τ.

## 1. Turunan (dikerjakan dulu, lalu diuji)

**Lemma ambang (inti semua serangan).** Untuk (u, v, τ) tetap, bit = 1 ⇔ c ≥ c\* dengan c\* = ⌈τ(u+v)/(1+τ)⌉.
Bukti: Z ≥ 0 ⇔ (a+b)c ≥ a(u+v) ⇔ c ≥ τ(u+v)/(1+τ).
Akibatnya: kueri yang memuat lokus j mengembalikan bit = x_ij di kedua dunia **tepat bila** banyaknya lokus lain di q yang dibawa target sama dengan r = c\* − 1,
yaitu r < τ(u+v)/(1+τ) ≤ r + 1. Ini syarat informasi yang dibutuhkan penyerang, berlaku untuk bentuk kueri apa pun, bukan hanya padding.

1. **Probe q = e_j** (u = 1, c = x_ij): x_ij = 1 → J = 1/v, Z = b − av; x_ij = 0 → J = 0, Z = −a(1+v) < 0.
   bit = x_ij ⇔ τ ≤ 1/v; bila τ > 1/v bit selalu 0.
2. **Padding nol** q = {j} ∪ D, |q| = k, D ∩ supp(x_i) = ∅: J = 1/(k+v−1) atau 0, sehingga bit = x_ij ⇔ τ ≤ 1/(k+v−1).
   Setiap kueri dengan c ≤ 1 dan |q| ≥ w_min memberi J ≤ 1/(w_min + v − 1) ≤ 1/w_min, jadi **τ > 1/w_min (ketat) memblokir semua kueri c ≤ 1** untuk semua v ≥ 1.
   τ = 1/w_min tidak cukup (v = 1 lolos). Bila kebijakan juga menjamin v ≥ v_min, syarat melemah menjadi τ > 1/(w_min + v_min − 1).
   Dummy yang bertabrakan (|D ∩ supp| ≥ 1) dengan x_ij = 0 memberi J ≥ 1/(k+v−1), sehingga **positif palsu murni** (REV12 T5); x_ij = 1 tetap 1.
3. **Padding positif** q = {j} ∪ R ∪ D, R ⊆ supp(x_i) \ {j}, |R| = r, j ∉ R ∪ D, D ∩ supp = ∅, u ≥ w_min:
   - Dari lemma: r < τ(u+v)/(1+τ) ≤ r + 1, dengan 0 ≤ r ≤ v − 1, u ≥ r + 1.
   - Dengan u = w_min (d = w_min − r − 1 dummy, d fungsi dari r): tepat satu r\* = ⌈τ(w_min+v)/(1+τ)⌉ − 1 (lebar interval 1, bukan 1 + τ).
     Cabang ini berlaku bila τv ≤ w_min. Bila τv > w_min: tanpa dummy, r\* = ⌈τv⌉ − 1.
   - **Layak ⇔ v ≥ τ·w_min** (REV12 T1). Bila v < τ·w_min, J ≤ v/|q| ≤ v/w_min < τ untuk **semua** kueri sah, jadi rekam itu tidak pernah cocok (titik buta utilitas).
   - **Pengetahuan awal minimum** (jumlah alel positif target selain j yang harus diketahui, untuk satu kueri eksak):
     r_min(τ, w_min, v) = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1 bila v ≥ τ·w_min; tak layak bila v < τ·w_min.
     Penyerang juga harus tahu bahwa ke-(u − 1 − r) lokus lain di q tidak dibawa target.
   - Ketelitian v yang dibutuhkan: untuk (u, r) tetap serangan bekerja pada semua v ∈ ((1+τ)r/τ − u, (1+τ)(r+1)/τ − u], lebar 1 + 1/τ.
     Jadi penyerang cukup tahu v sampai ±1/τ.

Tabel r_min (dari skrip; bukan data):

| τ \ w_min, v | v=5 | v=12 | v=32 | v=60 | v=100 | v=238 | v=500 |
|---|---|---|---|---|---|---|---|
| 1/2, w_min=20 | tak layak | 10 | 17 | 29 | 49 | 118 | 249 |
| 1/5, w_min=20 | 4 | 5 | 8 | 13 | 19 | 47 | 99 |
| 1/10, w_min=20 | 2 | 2 | 4 | 7 | 10 | 23 | 49 |
| 1/20, w_min=20 | 1 | 1 | 2 | 3 | 5 | 12 | 24 |
| 1/10, w_min=100 | tak layak | 10 | 11 | 14 | 18 | 30 | 54 |
| 1/66, w_min=20 | 0 | 0 | 0 | 1 | 1 | 3 | 7 |

(Tabel lengkap τ ∈ {1/2, 1/5, 1/10, 1/20, 1/66}, w_min ∈ {1, 5, 10, 20, 50, 100} ada di transkrip dan JSON.)
Bacaan: τ_min tidak menutup kebocoran; ia menaikkan pengetahuan awal yang dibutuhkan kira-kira ke τ·(w_min + v)/(1+τ) alel, dan sekaligus membuat rekam v < τ·w_min tak pernah cocok.

4. **Guard 2** (w = w_max = 500, max(2aw, (b−a)w) ≤ (t−1)/2):
   - t = 65537: a ≤ 32, b − a ≤ 65; τ terkecil yang diizinkan = 1/66; τ = 1/500 ditolak. Probe polos hanya membuka rekam v ≤ 66.
     Guard 2 sendiri sudah memaksa τ ≥ 1/66 > 1/w_min bila w_min ≥ 67. τ = 1/(w_min − 1) diizinkan hanya bila w_min ≤ 67.
   - t = 1032193: a ≤ 516, b − a ≤ 1032; τ terkecil = 1/1033; τ = 1/500 diizinkan, jadi probe polos membuka semua rekam (v ≤ 500).
     Guard 2 tidak pernah memaksa τ > 1/w_min untuk w_min ≤ 500 → cek τ_min eksplisit wajib.
   - w_min = 1: tidak ada τ ≤ 1 dengan τ > 1/w_min, jadi pertahanan τ_min mensyaratkan w_min ≥ 2.
   - Rentang Z tepat [−2aw, (b−a)w] (dicek pada grid u, v ≤ 500).
5. **Kebijakan Q30.**
   - a. **Cek biner acak.** Untuk t prima, Z_t adalah field, jadi q(q − 1) ≡ 0 hanya untuk q ∈ {0, 1}: tidak ada nilai non-biner yang selalu lolos.
     Bila ada e_j = q_j² − q_j ≠ 0, maka Σ r_j e_j seragam di Z_t (r_j seragam, saling bebas), sehingga peluang lolos palsu = 1/t tepat (Schwartz–Zippel derajat 1).
     t komposit punya idempoten non-biner (mis. t = 6: q = 3, 4), jadi keprimaan penting.
     **r harus dipilih setelah ⟦q⟧ diterima dan tersembunyi dari klinisi:** bila klinisi tahu r lebih dulu, ia bisa menyusun q non-biner yang lolos dengan peluang 1 (dikonstruksi di skrip, t = 65537).
     Yang mendekripsi hasil cek adalah pemegang kunci (RS, single-key C1). Setelah jumlah-rotasi penuh semua slot memuat S yang sama, jadi ia hanya melihat S:
     0 = lolos, selain itu nilai seragam (bila r tersembunyi darinya) → efektif 1 bit lolos/gagal. Kegagalan tidak bergantung pada data rumah sakit (hanya q dan r), jadi tidak ada kanal *abort* bergantung-data.
     Di C1 pemegang kunci tetap melihat Z_i (keterbatasan single-key Q30 #4), jadi ia kemungkinan juga bisa menyimpulkan |q| dan ⟨q, x_i⟩ dari Z_i dan x_i miliknya sendiri [ANALISIS].
   - b. **|q| dihitung ulang server** = jumlah-rotasi ⟦q⟧ tanpa perkalian (depth 0); ⟦c⟧ depth 1; Z kombinasi linear → **tetap depth 1**. Cloud hanya melihat ciphertext (IND-CPA).
     Temuan tambahan (simulasi tata letak slot 2 × 4096, belum di OpenFHE): bila |q| **dan** |x_i| dihitung ulang dengan rotasi yang sama, semua slot terpakai memuat Z itu sendiri
     (baris 2 = 0 untuk L = 4096). Dengan norma di slot 0 saja, slot 1..n−1 memuat (a+b)c (kebocoran OFHE1 v2). Jadi hitung ulang kedua norma juga menghapus kebocoran slot 1..n−1
     (tetapi pemegang kunci tetap melihat Z). |q| hanya sama dengan jumlah lokus bila q biner, jadi butuh cek 5a.
   - c. **τ_min**: τ = a/b dipakai server sebagai konstanta plaintext, jadi cek a·w_min > b bisa dilakukan server di cleartext; yang bocor hanya τ (memang publik).
     **w_min ≤ |q| ≤ w_max**: |q| terenkripsi. Di single-key, cloud tidak bisa memeriksanya; pemegang kunci mendekripsi ⟦|q|⟧ (belajar |q|), atau ini dikerjakan di MPC (J1).
     Uji rentang di dalam BFV butuh polinomial perbandingan derajat tinggi, jadi tidak depth 1. Penolakan hanya bergantung pada q milik klinisi sendiri, jadi tidak membocorkan data.
   - d. **Query Budget B**: asumsi — klinisi terautentikasi dan non-anonim, satu identitas per orang, tidak ada sybil/kolusi antar-klinisi, penghitung budget dipegang pihak yang tidak berkolusi
     dengan klinisi, dan setiap τ berbeda dihitung. Tanpa asumsi ini B bisa dilewati (Raisaro 2017, CLAUDE.md §4 #10).
6. **Mode A / Mode B.** q = e_j dengan τ ≤ 1/max_i v_i: Mode A memberi B_OR = OR_i x_ij (kueri Beacon "ada yang membawa alel j?"); Mode B memberi kolom j penuh (N bit) dalam satu kueri.
   Dengan τ > 1/max_i v_i, Mode B hanya membuka rekam v_i ≤ 1/τ dan memberi 0 di rekam lain (kualifikasi REV12 T5).
   Padding positif pada Mode A tidak bersih: rekam lain bisa membuat B_OR = 1 (positif palsu pada 12/2000 kohort acak sintetis N = 60, |x| ∈ [5, 25]; angka bergantung LD/kerabat, bukan estimasi nyata).

## 2. Tambahan REV12b R1 dan v3

- **(a) Celah slot tak terpakai (L = 4096).** Benar. Simulasi slot: 1 di slot 4096..8191 lolos cek {0, 1} versi lama, ikut |q| ≥ w_min bila |q| dijumlah atas 8192 slot (12 rotasi + row-swap),
  dan menjadi dummy pasti-nol karena x_i = 0 di sana. Contoh: τ = 1/10 > 1/w_min = 1/20, v = 12, cukup r = r_min = 2 alel positif diketahui + 17 dummy di baris 2 → bit = x_ij di kedua dunia, tanpa risiko tabrakan dan tanpa prior AF.
  τ_min tetap memblokir c ≤ 1; yang hilang adalah galat/positif palsu dummy (B.2/B.3) dan kebutuhan prior AF.
  Perbaikan (keduanya lolos di simulasi):
  - **Fix A**: jumlahkan |q| hanya di baris 1 (12 rotasi, tanpa row-swap) → kueri ditolak oleh w_min. Hanya berlaku untuk L = 4096; untuk L < 4096 tetap ada slot sisa di baris 1.
  - **Fix B (= bentuk v3)**: cek Σ_j (r_j q_j)(q_j − m_j), m_j = 1 di slot panel, 0 di luar. Slot j ≥ L menyumbang r_j q_j², yang ≡ 0 (mod t prima) ⇔ q_j = 0.
    Soundness tetap 1/t (koefisien non-nol tetap invertibel). Berlaku untuk L sembarang < n. **Rekomendasi: Fix B**; Fix A boleh sebagai lapisan tambahan.
- **(b) Peluang lolos 1/t.** t = 65537: 2^−16; t = 1032193: 2^−19,98. Dengan k cek independen (r segar per cek) peluang ≤ t^−k:
  - k = 2: 2^−32 (t = 65537), 2^−39,95 (t = 1032193, tipis di bawah 40 bit).
  - **k untuk ≤ 2^−40 per kueri: k = 3 untuk kedua t** (2^−48 dan 2^−59,9). Atas B = 20 percobaan (union bound B·t^−k) juga k = 3 (2^−43,7 dan 2^−55,6).
  - Alternatif tanpa k besar: setiap cek gagal memakan budget B dan/atau mengunci akun, sehingga total peluang ≤ B/t per akun (B = 20: 2^−11,7 / 2^−15,7 — masih tidak negligible).
    Jadi kebijakan budget saja tidak cukup untuk 2^−40; perlu k = 3 (atau kunci akun setelah satu kegagalan + k = 2 di t = 1032193 bila 2^−39,95 diterima).
  - Biaya: setiap cek tambahan = 1 pt×ct + 1 ct×ct + 13 rotasi, paralel (depth tetap 1).
- **Fiat–Shamir r = H(⟦q⟧) (klaim v3 §3a butir 3).** **Benar.** Klinisi tahu q dan H, jadi ia bisa mengenkripsi ulang q non-biner yang sama dengan keacakan baru secara offline,
  menghitung r sendiri, dan hanya mengirim ciphertext yang lolos. Harapan percobaan = t^k. Demo mainan (t = 257, SHA-256, 20 ulangan): rerata 253,9 percobaan (k = 1, t = 257)
  dan 72.825,5 (k = 2, t² = 66.049). Jadi soundness Fiat–Shamir komputasional: k·log2 t ≥ 128 → **k = 8 untuk t = 65537 (128,0 bit), k = 7 untuk t = 1032193 (139,8 bit)**.
  Koin publik interaktif (dipilih setelah ⟦q⟧ diterima) cukup dengan k = 3 untuk 2^−40 statistik. Catatan: H harus memuat seluruh ⟦q⟧ dan indeks cek i (r_i = H(⟦q⟧, i)).
- **(c) Urutan perkalian di OpenFHE.** Lihat §3 (angka dari run ini sendiri).

## 3. Uji OpenFHE: urutan cek biner (SYNTHETIC, 20 ulangan per sel)

Sumber: `binary_check_order_openfhe_SYNTHETIC_2026-11-27.json` dan transkripnya. OpenFHE BFVrns, `HEStd_128_classic`, n = 8192, jumlah slot = 12 rotasi + row-swap (semua 8192 slot).
**Kriteria "benar":** slot 0 hasil dekripsi = S = Σ_j r_j q_j (q_j − m_j) mod t yang dihitung plaintext, **persis**. Jadi nilai non-nol akibat noise **tidak** dihitung sebagai penolakan yang benar.
Urutan: A = `EvalMult(EvalSub(EvalMult(ct_q, ct_q), ct_q), pt_r)` (harfiah); B1 = `EvalMult(EvalMult(ct_q, pt_r), EvalSub(ct_q, 1))` (REV12b);
B2 = `EvalMult(EvalMult(ct_q, pt_r), EvalSub(ct_q, pt_m))`, m = 1 di slot panel, 0 di luar (**bentuk v3**; untuk L = 8192, B2 ≡ B1).
Kueri: `binary_valid` (60 lokus), `one_slot_2` (satu slot bernilai 2), `unused_row_ones` (5 lokus + 19 angka 1 di slot 4096..4114; hanya L = 4096), `dense_random` (q acak padat di Z_t^8192). r seragam di Z_t^8192.

| L | t | depth | log2 q | kueri | A benar | B1 benar | B2 (v3) benar | lolos cek A / B1 / B2 | seharusnya lolos (A, B1 / B2) |
|---|---|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 1 | 120 | binary_valid | 20/20 | 20/20 | 20/20 | 20 / 20 / 20 | 20 / 20 |
| 4096 | 65537 | 1 | 120 | one_slot_2 | 20/20 | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 4096 | 65537 | 1 | 120 | unused_row_ones | 20/20 | 20/20 | 20/20 | **20 / 20** / 0 | 20 / 0 |
| 4096 | 65537 | 1 | 120 | dense_random | 20/20 | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 4096 | 1032193 | 1 | 120 | binary_valid | **1/20** | 20/20 | 20/20 | 1 / 20 / 20 | 20 / 20 |
| 4096 | 1032193 | 1 | 120 | one_slot_2 | **0/20** | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 4096 | 1032193 | 1 | 120 | unused_row_ones | **0/20** | 20/20 | 20/20 | 0 / **20** / 0 | 20 / 0 |
| 4096 | 1032193 | 1 | 120 | dense_random | **1/20** | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 8192 | 65537 | 1 | 120 | binary_valid | 20/20 | 20/20 | 20/20 | 20 / 20 / 20 | 20 / 20 |
| 8192 | 65537 | 1 | 120 | one_slot_2 | 20/20 | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 8192 | 65537 | 1 | 120 | dense_random | 20/20 | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 8192 | 1032193 | 1 | 120 | binary_valid | **1/20** | 20/20 | 20/20 | 1 / 20 / 20 | 20 / 20 |
| 8192 | 1032193 | 1 | 120 | one_slot_2 | **0/20** | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 8192 | 1032193 | 1 | 120 | dense_random | **0/20** | 20/20 | 20/20 | 0 / 0 / 0 | 0 / 0 |
| 4096 | 65537 | 2 | 180 | (4 jenis) | 20/20 tiap jenis | 20/20 | 20/20 | sesuai harapan | — |
| 4096 | 1032193 | 2 | 180 | (4 jenis) | 20/20 tiap jenis | 20/20 | 20/20 | sesuai harapan | — |

Bacaan:
- **Klaim REV12b R1(1) terkonfirmasi dengan angka kami sendiri:** urutan harfiah A gagal di t = 1032193, depth 1, log2 q = 120. Benar 1/20, 0/20, 0/20, 1/20 (L = 4096) dan 1/20, 0/20, 0/20 (L = 8192).
  REV12b melaporkan 0/10; kami mendapat 0–1/20. Akibat praktisnya: **19/20 kueri biner sah ditolak**, sementara kueri jahat tetap ditolak.
  A benar 20/20 di t = 65537 (depth 1) dan di depth 2 (log2 q = 180) untuk kedua t.
- **Urutan B1 dan bentuk v3 B2 benar 20/20 di semua sel**, termasuk t = 1032193, depth 1, log2 q = 120, L = 4096 dan 8192, dan q acak padat (cocok dengan 20/20 REV12b).
- **Celah slot tak terpakai (R1a) terkonfirmasi di OpenFHE:** dengan m = all-ones (A dan B1), kueri `unused_row_ones` lolos cek 20/20. Dengan m = 1_L (B2, v3) kueri itu ditolak 20/20, dan nilai S terdekripsi persis.
- Waktu (ms per evaluasi cek + jumlah slot) **tidak dilaporkan sebagai benchmark**. Run ini berjalan bersamaan dengan skrip aljabar di mesin yang sama, jadi angka ms di JSON tercampur beban (rentang 36–440 ms). Ukur ulang di T4/E3.
- Uji ini single-key, dekripsi hanya untuk pengujian, input SYNTHETIC. Ini bukan bukti batas noise umum, misalnya untuk k cek paralel atau gabungan dengan sirkuit Z.

## 4. Tabel klaim → PASS/GAGAL

Sumber: `attack_algebra_check_SYNTHETIC_2026-11-27.json` (skrip: 31/33 PASS; 2 FAIL yang disengaja = klaim yang terbukti salah/tidak lengkap) + tabel OpenFHE §3.

| ID skrip | Klaim | Hasil | Bukti / contoh tandingan |
|---|---|---|---|
| 0.identity | J ≥ τ ⇔ Z ≥ 0 (Guard 1) | PASS | 2.080.800 triple, L = 8 lengkap, b ≤ 10 |
| 1.probe | Probe e_j: J, Z, bit = x_ij ⇔ τ ≤ 1/v | PASS | 470.580, L = 10 lengkap |
| 2a.zero_pad | Padding nol: J = 1/(k+v−1), bit = x_ij ⇔ τ ≤ 1/(k+v−1) | PASS | 1.562.528, L = 8 lengkap |
| 2b.zero_pad_collision | Tabrakan dummy → positif palsu murni (REV12 T5) | PASS | 1.194.704 kasus (662.368 dengan x_ij = 0) |
| 2c | τ_min > 1/w_min memblokir semua kueri c ≤ 1 | PASS | 82.791.960 (w_min ≤ 40, b ≤ 40, u, v ≤ 60) |
| 2d | Klaim "τ_min = 1/w_min (tidak ketat) cukup" | **GAGAL** (skrip: PASS bahwa ia bocor) | v = 1, c = 1, \|q\| = w_min → bit 1, untuk w_min = 1..500 |
| 2e | Klaim "τ_min > 1/w_min menutup kebocoran" | **GAGAL** | w_min = 20, τ = 1/19, u = 20, v = 2, c = 2 → J = 1/10 ≥ τ (group testing) |
| 3a | Lemma ambang c ≥ ⌈τ(u+v)/(1+τ)⌉ | PASS | 50.117.840 (b ≤ 30, u, v ≤ 80) |
| 3b | r_min(τ, w_min, v) bentuk tertutup | PASS | 82.800 kasus vs brute force |
| 3c | Layak ⇔ v ≥ τ·w_min (REV12 T1) | PASS | 307.200 |
| 3d | r\* unik di u = w_min (lebar interval 1) | PASS | 175.120 |
| 3e | v1 tanpa w_min: τv − 1 ≤ r < τ(v+1) selalu layak | PASS | 5.880 |
| 3f | v1 "τ berapa pun cukup r ≈ τ\|x_i\|" dengan w_min | **GAGAL** | w_min = 20, τ = 1/2, v = 8: tak layak |
| 3g | Contoh v1 τ = 1/5, v = 60 → r ∈ {11, 12}; Z = 6c − 72 | PASS | eksak (notasi c, bukan s) |
| 3h | Titik buta utilitas v < τ·w_min | PASS | 15.982.634 |
| 3i | Toleransi v: lebar 1 + 1/τ | PASS | 40.546 |
| 3j | Padding positif tingkat vektor, v ≤ 500, Fraction | PASS | 5.854 evaluasi dunia; 73 undian tak layak dilewati |
| 4.guard2 | t = 65537 → τ ≥ 1/66; t = 1032193 → τ ≥ 1/1033; rentang Z eksak | PASS | aritmetika eksak + grid |
| 5a.i–iv | t prima: hanya 0, 1 idempoten; lolos palsu = 1/t tepat; MC t = 257: 0,00402 vs 0,00389 | PASS | 432 prima lengkap; t ≤ 13 lengkap; 200.000 percobaan |
| 5a.v | r harus rahasia dari klinisi | PASS | q non-biner yang lolos dikonstruksi (t = 65537) |
| 5a.vi | Setelah jumlah-rotasi, semua slot = S | PASS | simulasi n = 8192 |
| 5b | \|q\| dihitung ulang: depth 1; bila kedua norma dihitung ulang, slot 1..n−1 = Z (bukan (a+b)c) | PASS | simulasi plaintext (belum OpenFHE) |
| 6a–d | Mode A = OR Beacon; Mode B = kolom j (τ ≤ 1/max v); parsial bila τ lebih besar; padding positif tidak bersih di Mode A | PASS | 300 kohort; positif palsu 12/2000 |
| R1a | Celah slot tak terpakai L = 4096 (aljabar + OpenFHE) | PASS (celah nyata) | bit = x_ij dengan r = 2 + 17 dummy di baris 2; OpenFHE: lolos 20/20 dengan m = 1 |
| R1a.fixes | Perbaikan A (baris 1) dan B (m = 1_L, v3) | PASS | simulasi; OpenFHE B2 menolak 20/20 |
| R1b | k untuk 2^−40: k = 3 (kedua t); k = 2 di t = 1032193 = 2^−39,95 | PASS | log2 eksak |
| R1c | Fiat–Shamir butuh k·log2 t ≥ 128 (k = 8 / k = 7) | PASS | demo t = 257: rerata 253,9 dan 72.825,5 percobaan |
| OpenFHE | Urutan harfiah gagal di t = 1032193, depth 1; urutan pt×ct dulu (B1, v3) benar | PASS | §3: A 0–1/20; B1/B2 20/20 |

## 5. Koreksi yang perlu masuk usulan (v3/v4)
1. **§3c/B.2 (τ_min):** tulis τ_min **ketat** > 1/w_min, wajib w_min ≥ 2, dan bahwa τ_min hanya memblokir kueri c ≤ 1. Group testing c ≥ 2 tetap mungkin (contoh w_min = 20, τ = 1/19, v = 2).
2. **B.3:** rumus v3 r\* = ⌈τ(u+v)/(1+τ)⌉ − 1 sudah benar. Tambahkan:
   - Bentuk tunggal r_min = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1 (layak ⇔ v ≥ τ·w_min).
   - Lemma umum: bit = x_ij ⇔ tepat c\* − 1 lokus lain di q dibawa target.
   - Toleransi v sebesar 1 + 1/τ.
   - Framing: kebijakan menaikkan pengetahuan awal, bukan menutup kebocoran (sesuai Q30).
3. **Guard 2:** pada t = 65537 dan w = 500, Guard 2 sendiri memaksa τ ≥ 1/66, jadi τ > 1/w_min otomatis untuk w_min ≥ 67. Pada t = 1032193 cek τ_min eksplisit wajib (τ = 1/500 diizinkan).
4. **Cek biner (v3 §3a baris 9, tabel baris 117, butir baris 150, R1(4) baris 590):** "opsi k = 2 ≈ 2^−40" perlu dikoreksi.
   - k = 2 memberi 2^−32 (t = 65537) dan 2^−39,95 (t = 1032193).
   - **k = 3** memberi ≤ 2^−40 di kedua t, juga atas B = 20 percobaan.
   - Budget/kunci akun saja memberi ≤ B/t (2^−11,7 / 2^−15,7), tidak negligible.
5. **Fiat–Shamir (v3 butir 3):** klaim penulis benar. Angka: k = 8 (t = 65537, 128,0 bit) atau k = 7 (t = 1032193, 139,8 bit), dengan r_i = H(⟦q⟧, i). Koin publik interaktif cukup k = 3.
6. **Urutan cek:** angka "menurut REV12b" kini punya padanan di `experiments/results/`: urutan harfiah benar 0–1/20, urutan (r⊙q)⊙(q − m) benar 20/20 (t = 1032193, depth 1, log2 q = 120, L = 4096/8192).
   Bentuk v3 dengan mask m terkonfirmasi menutup celah slot tak terpakai.
7. **Desain C1 (usulan kecil):** bila kedua norma |q| dan |x_i| dihitung ulang dengan rotasi yang sama, semua slot ⟦Z⟧ berisi Z. Kebocoran (a+b)c di slot 1..n−1 hilang tanpa masking (simulasi; uji di T4).
8. **Mode A:** padding positif pada Mode A bisa positif palsu dari rekam lain. Mode B "N bit per kueri" hanya untuk τ ≤ 1/max_i v_i (sudah di v2/v3; pertahankan).
9. **Cek biner bukan kanal *abort* data:** hasil cek hanya bergantung pada q dan r, jadi penolakan tidak membocorkan data RS (berbeda dari D6).

## 6. Masih [PERLU VERIFIKASI]
- Novelty serangan probe/padding dan cek biner acak terhadap literatur (T0/WP-LIT2); Shringarpure & Bustamante 2015, von Thenen 2019 belum di CLAUDE.md §4 untuk konteks ini.
- Kebocoran slot 1..n−1 hilang bila kedua norma dihitung ulang: baru simulasi plaintext tata letak slot, belum diuji di OpenFHE (masuk T4/E3).
- Noise k cek paralel dan biaya waktunya pada L = 4096/8192 di mesin target (angka ms di §3 hanya dari uji kecil ini, bukan benchmark).
- Angka positif palsu Mode A (12/2000) hanya dari vektor acak independen; dengan LD/kerabat REAL bisa berbeda (T3/E1).
- Apakah pemegang kunci di C1 benar dapat merekonstruksi |q| dan ⟨q, x_i⟩ dari Z_i: analisis, belum diuji.
