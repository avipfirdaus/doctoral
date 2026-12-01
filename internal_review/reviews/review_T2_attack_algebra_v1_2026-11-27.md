# REV13 — Review Independen T2 (Aljabar Serangan + Uji Cek Biner OpenFHE)

- **Tanggal:** 2026-11-27
- **Reviewer:** Thread review Antigravity (`gemini-4-neon-xhigh`, read-only; terpisah dari penulis T2 maupun penulis REFOCUS1)
- **Brief review:** `research_management/task_specs/REV13_review_T2_attack_algebra.md`
- **Brief penulis:** `research_management/task_specs/T2_attack_algebra_check.md` (+ tambahan R1(a)–(c), bentuk cek v3, Fiat–Shamir)
- **Berkas yang direview:**
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` (199 baris)
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.json` (2.219 baris)
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/binary_check_order_openfhe_SYNTHETIC_2026-11-27.json` (545 baris)
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/process_log/T2_attack_algebra_check_transcript.txt` (110 baris)
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/process_log/T2_binary_check_order_openfhe_transcript.txt` (25 baris)
  - `experiments/scripts/attack_algebra_check.py` (864 baris)
  - `experiments/scripts/binary_check_order_openfhe.py` (154 baris)
  - `experiments/figures/process_log_2026-11-27/T2_attack_algebra_check_SYNTHETIC_v1_2026-11-27.png` (561.480 B)
  - `experiments/figures/process_log_2026-11-27/T2_binary_check_order_openfhe_SYNTHETIC_v1_2026-11-27.png` (184.914 B)
- **Label data:** **SYNTHETIC** penuh (tidak ada data REAL yang dibaca; semua hasil diuji ulang pada data sintetis).

---

## Putusan: **TERIMA DENGAN REVISI**

**Ringkasan eksekutif (0 Kritis, 1 Mayor, 4 Minor):**
- **Seluruh aljabar inti serangan, tabel 33 cek (`31 PASS, 2 FAIL` disengaja), Guard 2, analisis soundness cek biner (`k = 3` untuk `≤ 2^−40`), Fiat–Shamir (`k = 8` / `k = 7` untuk `128` bit), dan uji OpenFHE (`A_literal` 0–1/20 vs `B_allones`/`B_ones_L` 20/20 pada `t = 1032193, depth = 1`) terverifikasi benar dan tereproduksi penuh** lewat eksekusi ulang kedua skrip T2 serta uji red-team OpenFHE tambahan oleh reviewer.
- **Revisi wajib sebelum diadopsi ke desain T4/C1/J1 (1 Mayor — T1):** Klaim **5b** (menghitung ulang `|q|` dan `|x_i|` lewat rotasi penuh untuk menghapus kebocoran `(a+b)c` di slot `1..n−1`) memang jujur menandai statusnya sebagai simulasi plaintext, tetapi **tidak menyatakan biaya rotasi per pasien** (`+12/+13` rotasi per pasien jika online ≈ `+67–69%` latensi evaluasi server menurut `OFHE1 v2`), melewatkan **alternatif 0-rotasi** (*broadcast* offline `[|x_i|]*L + [0]*(n-L)` pada ciphertext norma yang sudah ada), melewatkan risiko kebocoran **`−a|q|`** di baris 2 `L = 4096` bila `|q|` memakai row-swap, dan merumuskan *"hilang tanpa masking"* kurang tegas terhadap J1 (`Enc2Share` tetap butuh masking karena `Z_i` sendiri rahasia).
- **Kepatuhan disiplin proyek (§5 REV13):** Label `SYNTHETIC` konsisten di seluruh berkas/JSON/PNG; angka `ms` tidak disajikan sebagai benchmark (disclaimer eksplisit di baris 137); tidak ada klaim kebaruan (`§6` menandai `[PERLU VERIFIKASI]` untuk T0/WP-LIT2); seluruh path dan kedua PNG proses ada, terbaca jelas, dan cocok dengan transkrip.

---

## Temuan Bernomor

### T1 — [Mayor] Klaim 5b tidak menyatakan biaya rotasi per pasien, melewatkan alternatif *offline broadcast* (0 rotasi), risiko mismatch row-swap, dan batas masking J1

- **Lokasi:**
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md:71-73, 167, 190`
  - `experiments/scripts/attack_algebra_check.py:576-615`
- **Bukti:**
  1. **Status simulasi dinyatakan jujur, tetapi biaya per pasien tidak disebut sama sekali.** MD baris 71 dan 167 jujur menyatakan bahwa Klaim 5b baru berupa simulasi tata letak slot plaintext (belum diuji di OpenFHE). Namun MD baris 71–73 dan 190 sama sekali tidak menyebutkan bahwa menghitung ulang `⟦|x_i|⟧` dengan rotasi penuh membutuhkan **12 rotasi per pasien (`L = 4096`) atau 13 rotasi termasuk row-swap per pasien (`L = 8192`)**.
     - Bila dilakukan *online* setiap kueri, ini **menggandakan** total rotasi server per pasien (`12 → 24` atau `13 → 26`). Merujuk angka terverifikasi `OFHE1 v2` (`experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md:45-47, 59-61`, SYNTHETIC, `OMP_NUM_THREADS=1`): pada `t = 1032193`, `slot_sum_manual` memakan median `14,846 ms` (`L = 4096`) dan `16,139 ms` (`L = 8192`) dari total evaluasi server per pasien (`evalmult + slot_sum + affine_Z` = `22,003 ms` / `23,270 ms`), yaitu **67,5%–69,4%** waktu komputasi server. Menghitung ulang `|x_i|` online menambah hampir **+70% latensi evaluasi server**.
     - Bila cloud mem-precompute `slot_sum(⟦x_i⟧)` sekali saat upload lalu menyimpannya, ia tetap menyimpan ciphertext kedua (`256,8 KiB/pasien`, `OFHE1 v2:80-83`) sekaligus menambah noise 12–13 rotasi pada `⟦|x_i|⟧`.
  2. **Alternatif 0-rotasi terlewat (diverifikasi reviewer di OpenFHE).** Karena RS sudah mengenkripsi ciphertext norma `⟦|x_i|⟧` secara offline (`256,8 KiB/pasien` di `OFHE1 v2`), RS cukup menyiarkan (*broadcast*) `|x_i|` ke seluruh `L` slot terpakai (`[|x_i|]*L + [0]*(n-L)`) saat enkripsi offline. Kami uji langsung di OpenFHE (`t ∈ {65537, 1032193}, L = 4096, depth = 1, a = 1, b = 3`, SYNTHETIC):
     - `5b_both_rot_12` (12 rotasi online pada `⟦x_i⟧`): `row1_unique = {Z_true}`, `row2_unique = {0}` (`Z_true = -91` untuk `t = 65537`, `-95` untuk `t = 1032193`).
     - `offline_bcast_vx_0rot` (`[|x_i|]*L + [0]*(n-L)`, **0 rotasi pada `⟦x_i⟧`**): `row1_unique = {Z_true}`, `row2_unique = {0}` — **tata letak slot identik dengan 0 rotasi ekstra per pasien, 0 ciphertext tambahan, dan noise lebih rendah** (sementara `⟦|q|⟧` tetap dihitung ulang server lewat 12/13 rotasi sekali per kueri, bukan per pasien).
  3. **Risiko kebocoran `−a|q|` di baris 2 pada `L = 4096` bila jumlah-rotasi `|q|` tidak selaras.** `attack_algebra_check.py:582` mematikan row-swap (`both = False`) untuk `L = 4096` sehingga baris 2 berisi `0`. Jika implementasi C1/T4 memakai 12 rotasi + row-swap untuk `⟦|q|⟧` (seperti `slot_sum` di `binary_check_order_openfhe.py:51-54`) sementara `⟦c⟧` dan `⟦|x_i|⟧` hanya dijumlah pada baris 1 (12 rotasi), uji OpenFHE kami mengonfirmasi baris 2 `⟦Z⟧` berisi **`−a|q|`** (`row2_unique = {-40}` saat `a = 1, |q| = 40`) — secara langsung membocorkan `|q|` ke baris 2.
  4. **Rumusan *"hilang tanpa masking"* di baris 190 berisiko disalahartikan untuk J1.** Di C1 single-key, mengganti `(a+b)c` dengan `Z_i` di slot `1..L−1` memang mencegah kebocoran kuantitas tambahan di luar `Z_i` (walau pemegang kunci di C1 tetap melihat `Z_i` dan memegang `sk`). Namun di **J1 (`Enc2Share`)**, `Z_i` sendiri **rahasia** (keluaran resmi hanya 1 bit dari MPC), sehingga mengisi slot `1..L−1` dengan `Z_i` **tidak** menghilangkan kebutuhan masking aditif per-share atau ekstraksi slot-0-only sebelum/saat `Enc2Share`.
- **Usulan perbaikan:**
  - Di `attack_algebra_check_SYNTHETIC_2026-11-27.md` (§1 #5b, §4 baris 167, §5 #7): (i) nyatakan eksplisit biaya `+12/+13` rotasi per pasien (≈ `+68–69%` evaluasi server) jika `|x_i|` dirotasi online; (ii) rekomendasikan **offline broadcast** `[|x_i|]*L + [0]*(n-L)` pada `⟦|x_i|⟧` (0 rotasi per pasien, hanya `⟦|q|⟧` yang dirotasi sekali per kueri); (iii) tegaskan konsistensi `both_rows = (L == 8192)` antara `⟦c⟧`, `⟦|q|⟧`, dan `⟦|x_i|⟧` agar baris 2 `L = 4096` tidak membocorkan `−a|q|`; dan (iv) batasi klaim *"tanpa masking"* khusus untuk **C1 single-key** (bukan J1 `Enc2Share`).

---

### T2 — [Minor] Kesalahan faktor 2 pada redaksi toleransi `v` (`±1/τ` vs `±(1 + 1/τ)/2`)

- **Lokasi:** `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md:38-39`
- **Bukti:**
  - Baris 38 benar membuktikan bahwa untuk `(u, r)` tetap, serangan bekerja untuk semua `v ∈ ((1+τ)r/τ − u, (1+τ)(r+1)/τ − u]`, yang memiliki **lebar total `1 + 1/τ`**.
  - Namun baris 39 menyimpulkan: *"Jadi penyerang cukup tahu `v` sampai `±1/τ`."* Notasi `±1/τ` berarti jendela total selebar `2/τ` (hampir dua kali lebar sebenarnya). Terhadap titik tengah interval, setengah lebar toleransi hanyalah `±(1 + 1/τ)/2 ≈ ±1/(2τ)`.
  - Verifikasi konkret (`τ = 1/5, u = 20, r = 12`): interval adalah `(52, 58]` → `v ∈ {53, 54, 55, 56, 57, 58}` (lebar total `6`, setengah lebar `±3`, bukan `±5`).
- **Usulan perbaikan:** Ubah baris 39 menjadi: *"Jadi penyerang cukup mengetahui `v` dalam rentang selebar `1 + 1/τ` (sekitar `±(1 + 1/τ)/2 ≈ ±1/(2τ)` dari titik tengah)."*

---

### T3 — [Minor] Dua asumsi implisit pada Lemma Ambang dan `r_min` perlu dinyatakan eksplisit (`u + v − r ≤ L` dan model dua-dunia bobot `v` tetap)

- **Lokasi:**
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md:19-22, 30-37`
  - `experiments/scripts/attack_algebra_check.py:62-80, 391-394`
- **Bukti:**
  1. **Asumsi kapasitas ruang panel (`u + v − r ≤ L`):** `r_min_closed` (`py:62-68`) dan MD §1 #3 hanya menyatakan syarat `v ≥ τ·w_min`. Untuk menempatkan `u − 1 − r` dummy non-karier di luar `supp(x_i) ∪ {j}` pada dunia `x_ij = 0` (dengan `|x_i| = v` tetap), dibutuhkan `u − 1 − r ≤ L − v − 1 ⇔ u + v − r ≤ L`. Contoh kecil: `L = 25, w_min = 20, v = 10, τ = 1/10` memenuhi `v ≥ τ·w_min = 2` (`r_min = 2, u = 20`), tetapi butuh `17` dummy padahal hanya tersedia `14` slot non-karier di luar `supp(x_i) ∪ {j}` (`28 > 25`). Untuk parameter proyek (`w_max = 500, L ≥ 4096`), `u + v − r ≤ 1000 ≪ 4096` selalu terpenuhi, dan `3j` (`py:392`) memang melompati `u + v + 2 > L`.
  2. **Asumsi model dua-dunia bobot `v` tetap:** Lemma (`md:21`) dan `r_min_bruteforce` (`py:71-72, 403`) membandingkan dua dunia dengan `|x^(1)| = |x^(0)| = v` sama (1 karier dipindahkan keluar `q` pada dunia `0`). Jika model dua-dunia adalah *toggle* satu bit saja (`x^(0) = x^(1) \ {j}`, sehingga `v_0 = v_1 − 1`), syarat `Z_1 ≥ 0 ∧ Z_0 < 0` menyusutkan lebar interval `r` pada `u` tetap menjadi `1/(1 + τ) < 1`, sehingga pada `u = w_min` bisa **tidak ada** bilangan bulat `r` yang memenuhi. Verifikasi konkret: `τ = 1/2, |x \ {j}| = 10, w_min = 20` → pada `u = 20` tidak ada `r` yang bekerja (`r = 9` memberi `bit = 0` di kedua dunia; `r = 10` memberi `bit = 1` di kedua dunia), sehingga penyerang harus memakai `u = 21, r = 10`.
- **Usulan perbaikan:** Tambahkan satu kalimat di MD §1 #3 bahwa syarat `v ≥ τ·w_min` dan bentuk tertutup `r_min` berlaku di bawah asumsi (a) kapasitas panel memadai (`u + v − r ≤ L`, selalu aman untuk `w_max = 500 ≪ L = 4096`) dan (b) model dua-dunia dengan bobot total `v` tetap (bila model *toggle* satu bit `v_0 = v_1 − 1`, penyerang mungkin perlu menggeser `u = w_min + 1`).

---

### T4 — [Minor] Kualifikasi *"bila `r` tersembunyi darinya"* pada dekripsi cek biner di C1 single-key

- **Lokasi:** `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md:67-68`
- **Bukti:**
  - Baris 67–68 menulis bahwa pemegang kunci (RS, C1 single-key) yang mendekripsi hasil cek hanya melihat `S`: *"0 = lolos, selain itu nilai seragam (bila `r` tersembunyi darinya) → efektif 1 bit lolos/gagal."*
  - Jika RS (pemegang `sk` di C1) sendiri yang memilih `r` (opsi C1 pada usulan), maka `r` **tidak** tersembunyi dari RS sehingga `S` non-nol tidak independen dari `q` di mata RS — walau pada C1 single-key RS memang sudah memegang `sk` dan dapat mendekripsi `⟦q⟧` langsung (sudah dicatat di baris 69 sebagai keterbatasan single-key Q30 #4). Sifat "tidak bocor ke dekriptor selain 1 bit" dari `r` tersembunyi terhadap pemegang kunci paling relevan ketika `r` dipilih cloud/koin publik dan dekripsi cek dilakukan terdistribusi (J1).
- **Usulan perbaikan:** Perjelas satu anak kalimat di baris 68 bahwa kondisi *"`r` tersembunyi dari pemegang kunci"* hanya bermakna bila pemilih `r` terpisah dari pemegang kunci (terutama di J1, atau jika cloud memilih `r` di C1 — dengan catatan RS single-key tetap memegang `sk`).

---

### T5 — [Minor] Higiene skrip (`exit code`, rentang `r` di `R1a`, cek slot-0 saja di OpenFHE) & nit redaksi kecil

- **Lokasi:**
  - `experiments/scripts/attack_algebra_check.py:724, 860`
  - `experiments/scripts/binary_check_order_openfhe.py:115-116`
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md:137, 142, 151, 197`
- **Bukti:**
  1. **`return 0` tanpa syarat (`attack_algebra_check.py:860`):** Skrip selalu keluar dengan kode `0`, sekalipun terjadi `FAIL` tak terduga di luar dua expected-FAIL (`2e.tau_min_not_block_c>=2`, `3f.v1_any_tau_with_wmin`).
  2. **Rentang sampel `r` di `check_unused_slot_gap` (`attack_algebra_check.py:724`):** Memakai `rng.randrange(1, t)` (mengecualikan `0`), berbeda dari `5a.iii` (`py:513`), `5a.vi` (`py:622`), dan `binary_check_order_openfhe.py:93` yang benar mengambil seragam di `Z_t` (`randrange(t)`). Tidak mengubah hasil (`1/t` tidak bergantung pada uji satu contoh `R1a`), tetapi kurang seragam.
  3. **OpenFHE hanya mengecek slot 0 (`binary_check_order_openfhe.py:115-116`):** `pt.SetLength(1)` hanya memeriksa slot 0, sehingga keseragaman seluruh `n = 8192` slot (`5a.vi`) belum dicek di OpenFHE oleh skrip T2. *(Diverifikasi reviewer secara terpisah di OpenFHE: `B_ones_L` menghasilkan `S` identik di semua 8.192 slot, `5/5` tepat untuk kedua `t`, serta `10/10` tepat pada input ekstrem `±(t−1)/2` dan `k = 3` cek paralel pada `ct_q` yang sama.)*
  4. **Nit redaksi kecil di MD:**
     - Baris 197 menyebut *"angka ms di §3 hanya dari uji kecil ini, bukan benchmark"* — padahal tabel §3 (baris 112–129) memang dengan tepat tidak menampilkan kolom `ms` (hanya narasi baris 137 menyebut rentang `36–440 ms` dan JSON/transkrip yang memuatnya). Lebih tepat tulis *"angka ms di JSON/transkrip §3"*. *(Catatan praktis untuk T4/E3: saat reviewer menjalankan ulang `binary_check_order_openfhe.py` dengan `OMP_NUM_THREADS=1`, waktu turun ke `~23,4–23,8 ms` — artinya lonjakan `36–440 ms` di T2 disebabkan kombinasi beban paralel **dan** default OpenMP oversubscription tanpa `OMP_NUM_THREADS=1`.)*
     - Baris 142 menulis *"31/33 PASS; 2 FAIL yang disengaja"*, sementara tabel §4 menampilkan **3** sel `**GAGAL**` (`2d` baris 151, `2e` baris 152, `3f` baris 158) karena `2d` membalik rumusan klaim ke bentuk negatif (sudah diberi anotasi jujur `skrip: PASS bahwa ia bocor`). Sudah transparan; cukup pertahankan anotasi atau catat *"3 klaim GAGAL di tabel ini (2d dicatat PASS di skrip karena skrip menguji kebocorannya)"*.
- **Usulan perbaikan:** Ganti `return 0` di `attack_algebra_check.py:860` menjadi `return 0 if unexpected_fails == [] else 1`; samakan `randrange(t)` di baris 724; pertimbangkan cek `pt.SetLength(N)` pada `T4/E3` dan selalu set `OMP_NUM_THREADS=1` saat benchmark; perbaiki nit redaksi baris 197.

---

## Verifikasi Eksekusi Ulang (Read-Only, `/tmp` Dibersihkan)

1. **`attack_algebra_check.py` (eksekusi ulang penuh ke `/tmp/rev13_t2`, dihapus setelah cek):**
   - Perintah: `python3 -I experiments/scripts/attack_algebra_check.py --out /tmp/rev13_t2`
   - Hasil: **100% cocok deterministik** terhadap `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.json` pada seluruh struktur JSON (semua 33 hasil cek `31 PASS / 2 FAIL`, `r_min_table`, `guard2`, `slot_simulation`, `R1a_unused_slot`, `R1b_soundness`, `fiat_shamir_toy`), kecuali `elapsed_s` (`268,5 s` vs `301,4 s`).
   - Seluruh angka tabel `r_min` di MD baris 45–50 dan tabel klaim §4 baris 146–173 cocok 100% terhadap JSON dan perhitungan independen.
2. **`binary_check_order_openfhe.py --reps 20` (eksekusi ulang penuh ke `/tmp/rev13_t2`, dihapus setelah cek):**
   - Perintah: `~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/binary_check_order_openfhe.py --out /tmp/rev13_t2 --reps 20`
   - Hasil: **100% cocok** pada seluruh sel `B_allones`, `B_ones_L`, dan `A_literal` non-gagal (`20/20` tepat; `unused_row_ones` lolos `20/20` pada `B_allones` dan ditolak `0/20` pada `B_ones_L`). Pada sel gagal-noise `A_literal` (`t = 1032193, depth = 1, log2 q = 120`), variasi stokastik PRNG enkripsi OpenFHE tetap di `0–1/20`:
     - `L = 4096`: `binary_valid` `0/20` (repo `1/20`), `one_slot_2` `0/20` (repo `0/20`), `unused_row_ones` `1/20` (repo `0/20`), `dense_random` `1/20` (repo `1/20`).
     - `L = 8192`: `binary_valid` `0/20` (repo `1/20`), `one_slot_2` `0/20` (repo `0/20`), `dense_random` `0/20` (repo `0/20`).
3. **Uji red-team OpenFHE tambahan oleh reviewer (in-memory, SYNTHETIC, `depth = 1, log2 q = 120, n = 8192, L = 4096`):**
   - Keseragaman seluruh 8.192 slot pada `B_ones_L`: `5/5` tepat (`t = 65537` dan `t = 1032193`).
   - Input adversarial ekstrem (`all_half`, `alt_half`, `one_slot_half` bernilai `±(t−1)/2`) dan `k = 3` cek paralel pada `ct_q` yang sama: **`10/10` tepat** di seluruh 10 kasus untuk kedua `t`.
   - Tata letak slot Klaim 5b di OpenFHE (`a = 1, b = 3`): `5b_both_rot_12` dan `offline_bcast_vx_0rot` identik (`row1 = {Z_true}`, `row2 = {0}`); `mismatch_u_rowswap` membocorkan `row2 = {-40} = -a|q|`.
4. **Berkas & PNG proses:** Seluruh 10 path yang dirujuk ada; kedua PNG (`T2_attack_algebra_check_SYNTHETIC_v1_2026-11-27.png` dan `T2_binary_check_order_openfhe_SYNTHETIC_v1_2026-11-27.png`) terbaca jelas, berlabel `SYNTHETIC`, dan cocok dengan transkrip `.txt`.

---

## Tabel Klaim → Cek Ulang Reviewer

| Butir REV13 / ID T2 | Klaim T2 | Status T2 | Cek Ulang Reviewer | Catatan / Rujukan Temuan |
|---|---|---|---|---|
| #1 / `0.identity` | `J ≥ τ ⇔ Z ≥ 0` (Guard 1, `L = 8, b ≤ 10`) | PASS | **Terkonfirmasi** | 2.080.800 triple cocok 100% saat run ulang |
| #1 / `1.probe` | `q = e_j`: `bit = x_ij ⇔ τ ≤ 1/v`, selain itu `0` | PASS | **Terkonfirmasi** | 470.580 kasus cocok 100% |
| #1 / `2a`–`2b` | Padding nol `J = 1/(k+v−1)`; tabrakan dummy → FP murni saat `x_ij = 0` | PASS | **Terkonfirmasi** | 1.562.528 + 1.194.704 kasus cocok 100% |
| #1 / `2c`–`2d` | `τ > 1/w_min` (ketat, `w_min ≥ 2`) memblokir `c ≤ 1`; `τ = 1/w_min` bocor di `v = 1`; relaksasi `v ≥ v_min` → `1/(w_min+v_min−1)` | PASS (`2d`: GAGAL di tabel §4) | **Terkonfirmasi** | 82.791.960 kasus + bukti monotonisitas; lihat T5(d) soal label `2d` |
| #1 / `2e` | Klaim *"τ_min > 1/w_min menutup kebocoran"* salah; contoh tandingan `w_min = 20, τ = 1/19, u = 20, v = 2, c = 2` → `J = 1/10 ≥ 1/19` | FAIL (disengaja) | **Terkonfirmasi** | Contoh tandingan eksak (`Z = 20·2 − 1·22 = 18 ≥ 0`) |
| #1 / `3a`–`3d`, `3h` | Lemma `bit = 1 ⇔ c ≥ ⌈τ(u+v)/(1+τ)⌉`; `r_min = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1`; layak `⇔ v ≥ τ·w_min`; titik buta `v < τ·w_min` | PASS | **Terkonfirmasi + catatan asumsi** | Aljabar & 100% sel tabel `r_min` eksak; lihat **T3** (asumsi `u+v−r ≤ L` & bobot `v` tetap) |
| #1 / `3e`–`3g`, `3j` | Klaim v1 tanpa `w_min` benar; klaim v1 *"τ sembarang cukup r ≈ τv"* dengan `w_min` salah (`w_min = 20, τ = 1/2, v = 8`); contoh `τ = 1/5, v = 60`; uji vektor `v ≤ 500` | PASS (`3f`: FAIL disengaja) | **Terkonfirmasi** | Cocok 100% saat run ulang (`5.854` evaluasi dunia) |
| #1 / `3i` | Toleransi `v` berlebar `1 + 1/τ` | PASS | **Perlu perbaikan redaksi** | Formula lebar `1 + 1/τ` benar, tetapi MD baris 39 salah menulis `±1/τ` (seharusnya `±(1+1/τ)/2`); lihat **T2** |
| #1 / `4.guard2` | `w = 500`: `t = 65537 → a ≤ 32, b−a ≤ 65, τ ≥ 1/66` (otomatis `> 1/w_min` untuk `w_min ≥ 67`; `τ = 1/(w_min−1)` sah hanya `w_min ≤ 67`); `t = 1032193 → a ≤ 516, b−a ≤ 1032, τ ≥ 1/1033` (`1/500` lolos); rentang `Z` tepat `[−2aw, (b−a)w]` | PASS | **Terkonfirmasi** | Dicek ulang eksak (`w_min = 66, 67, 68` dan eksursi `Z` pada `L ≥ 2w`) |
| #2 / `5a.i`–`5a.v` | `t` prima ⇒ hanya `{0,1}` memenuhi `q² ≡ q`; `t` komposit punya idempoten lain; lolos palsu `= 1/t` eksak; `r` wajib dipilih setelah `⟦q⟧` dan rahasia dari klinisi | PASS | **Terkonfirmasi + catatan** | 432 prima, eksak `t ≤ 13`, MC `200.000`, konstruksi `(2, 16122)` cocok 100%; lihat **T4** untuk C1 single-key |
| #2 / `5a.vi` | Semua `n = 8192` slot hasil cek berisi `S` sama | PASS (simulasi) | **Terkonfirmasi di OpenFHE** | Simulasi T2 benar; reviewer juga memverifikasi `5/5` pada semua 8.192 slot di OpenFHE (lihat **T5(c)**) |
| #2 / `R1b` | `k` untuk `≤ 2^−40`: **`k = 3`** untuk kedua `t` (`2^−48` dan `2^−59,93`; atas `B = 20`: `2^−43,68` dan `2^−55,61`); `k = 2` pada `t = 1032193` hanya `2^−39,95` (`1,032 × 2^−40`) | PASS | **Terkonfirmasi** | Verifikasi `log2` independen cocok sampai 4 desimal |
| #2 / `R1c` | Fiat–Shamir `r_i = H(⟦q⟧, i)` rentan *offline grinding* `~t^k` ⇒ perlu `k·log2 t ≥ 128`: **`k = 8`** (`t = 65537`, `128,00` bit) / **`k = 7`** (`t = 1032193`, `139,84` bit) | PASS | **Terkonfirmasi** | Demo SHA-256 `t = 257` (`253,9` vs `257`; `72.825,5` vs `66.049`) cocok 100% saat run ulang |
| #3 / `R1a` + OpenFHE | Celah slot tak terpakai `L = 4096` + Fix B (`m = 1_L`); definisi `exact` vs `check-pass` vs `expected-pass`; urutan harfiah `A` `0–1/20` vs `B1`/`B2` `20/20` pada `t = 1032193, depth = 1, log2 q = 120` | PASS | **Terkonfirmasi penuh** | Run ulang `--reps 20`: semua `B1`/`B2` & `A` non-gagal `20/20`; `A` gagal `0–1/20`; `B_ones_L` tolak `unused_row_ones` `20/20`; red-team ekstrem & `k = 3` `10/10` (lihat **T5(b)–(c)**) |
| #4 / `5b` | Hitung ulang `|q|` dan `|x_i|` dengan rotasi sama → depth 1, semua slot terpakai berisi `Z` (hilangkan `(a+b)c` di slot `1..n−1`) | PASS (simulasi plaintext) | **Benar secara aljabar, TETAPI biaya & batas belum lengkap (Mayor)** | Lihat **T1**: biaya `+12/+13` rotasi/pasien (`~+69%` latensi server) tidak disebut; alternatif 0-rotasi offline broadcast terlewat; risiko bocor `−a|q|` di `L = 4096` jika row-swap tak selaras; J1 `Enc2Share` tetap butuh masking |
| #1 / `6a`–`6d` | Mode A = Beacon OR; Mode B = kolom `j` (`τ ≤ 1/max v`), parsial bila `τ` lebih besar; padding positif Mode A tidak bersih (`12/2000` FP sintetis) | PASS | **Terkonfirmasi** | 300/2.000 kohort cocok 100%; jujur ditandai sintetis (LD/kerabat REAL bisa berbeda) |
| #5 / Disiplin | Label `SYNTHETIC`, `ms` bukan benchmark, tanpa klaim kebaruan, semua path & PNG proses ada | Terpenuhi | **Terkonfirmasi** | Semua path & kedua PNG ada dan terbaca; nit kecil MD baris 197 (lihat **T5(d)**) |
