# Review Independen REV18 — Uji Kelayakan Paillier (PAIL1)

- **Tanggal review:** 2026-12-01
- **Reviewer:** Antigravity Review Thread (`gemini-4-neon-xhigh`, independen, read-only)
- **Brief acuan:** `research_management/task_specs/PAIL1_paillier_feasibility.md`
- **Objek yang direview:**
  - Skrip: `experiments/scripts/paillier_feasibility.py`
  - Hasil aktif: `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/` (`paillier_feasibility_SYNTHETIC_notes_v1_2026-12-01.md`, `paillier_feasibility_SYNTHETIC_v2_2026-12-01.md`, `paillier_feasibility_SYNTHETIC_v2_2026-12-01.json`, `process_log/01–04`)
  - Arsip v1: `_archive/experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/` (`v1.json`, `v1.md`)
  - PNG proses: `experiments/figures/process_log_2026-12-01/PAIL1_01..03_*.png`
  - Pembanding & acuan: `internal_review/reviews/review_REFOCUS1_v7_recheck_v1_2026-12-01.md` (REV16b), `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md`, dan `CLAUDE.md` §4/§7

---

## 1. Putusan

**PUTUSAN: `TERIMA` *(0 Kritis, 0 Mayor, 5 Minor — PAIL1 selesai bersih tanpa perlu pengukuran ulang; kelima catatan minor menjadi masukan langsung untuk spesifikasi WP4b).* **

Ringkasan alasan putusan:
1. **Kebenaran 240 pasang & pemetaan bertanda `mod n` terverifikasi 100% eksak:** Seluruh 240 pasang di `v2.json` cocok dengan oracle rasional independen (`0/240` mismatch `z_dec`, `z_phe`, dan bit `1(Z_i ≥ 0)`), dan `signed(m, n)` membentuk bijeksi eksak `Z_n ↔ [−(n−1)/2, +(n−1)/2]` untuk modulus Paillier ganjil 3072-bit.
2. **Re-randomisasi `r^n` per rekam (`ct_z.obfuscate()`) benar dan cukup sesuai REV16b:** Audit kode sumber `phe 1.5.0` serta uji *live* 3072-bit terhadap `paillier_feasibility.rs_eval()` membuktikan bahwa tanpa `.obfuscate()` serangan `r_j = p_j` (REV16b) memulihkan **100% `supp(x_i)` dalam 1 kueri**, sedangkan `.obfuscate()` (`r ← Uniform({1,…,n−1})`, `r^n mod n^2`) menutup kebocoran tersebut secara sempurna (jarak statistik ke `Uniform(Z_n^*)` `< 2^{-1534}`) tanpa mengubah `Z_i`.
3. **Metodologi pengukuran layak untuk uji kelayakan `PAIL1`:** `OMP_NUM_THREADS=1` dan 1 thread proses terverifikasi, semua ulangan `n ≥ 5` (`5, 20, 30, 100`), sebaran antar ulangan enkripsi kueri sangat ketat (`≤ 1,50%` dari median), dan beban mesin yang tidak kosong (`load 1,40–3,19` pada 6 core fisik i5-9400 saat WP1b berjalan) diungkap secara transparan (untuk benchmark final WP4b tetap wajib di mesin kosong).
4. **Klaim "batas bawah langkah protokol" & label `SYNTHETIC` jujur:** `notes_v1.md` membedakan secara tepat antara batas bawah *langkah protokol* vs bukan batas bawah *waktu implementasi* (belum CRT-encrypt / offline `r^n` / C native), label `SYNTHETIC` konsisten di seluruh berkas, angka BFV kutipan cocok eksak dengan OFHE1 v2, dan DOI cocok dengan `CLAUDE.md`. *(Satu catatan `m1`: teks `BASELINE_SCOPE` di `v2.md`/`v2.json` sendiri sebaiknya kelak memuat kualifikasi "protocol-step" agar tidak terbaca berlebihan jika dibaca terpisah dari `notes_v1.md`.)*
5. **Pelabelan ulang `v1 → v2` tanpa pengukuran ulang 100% dapat diterima:** Seluruh 16 field pengukuran di `v2.json` terverifikasi **bit-identik** dengan `_archive/.../v1.json`, `patch -R` atas `03_script_relabel_diff.txt` mereproduksi persis SHA-256 skrip *as-run* (`11f48b78…`), dan `v2` mencantumkan provenance SHA-256 `v1` secara eksplisit.

---

## 2. Daftar Temuan Bernomor

### m1 — `[MINOR]` Teks `BASELINE_SCOPE` di `v2.md` / `v2.json` belum memuat kualifikasi *"protocol-step"* (berbeda dari `notes_v1.md`)
- **Lokasi:** `experiments/scripts/paillier_feasibility.py:51-52`; `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.md:4` dan `.json` (`baseline_scope`).
- **Bukti:** `notes_v1.md:13-14` sudah sangat akurat menyatakan: *"‘Batas bawah’ berlaku untuk **langkah protokol** … Itu **bukan** batas bawah waktu implementasi: angka di sini dari `phe` (Python) tanpa optimasi."* Namun `v2.md:4` dan `v2.json` hanya menulis `Clinician-key Paillier evaluation of [[Z_i]] = lower bound on cost`. Jika `v2.md` dibaca terpisah, ungkapan `lower bound on cost` dapat disalahpahami sebagai batas bawah waktu eksekusi, padahal:
  - Enkripsi kueri oleh klinisi pemegang kunci `sk = (p, q)` dapat dipercepat ~3–4× lewat enkripsi CRT (`~7 ms/bit` alih-alih `25,54 ms/bit`), sehingga `104,7 s` (`L=4096`) bukan batas bawah waktu implementasi;
  - Re-randomisasi `r^n mod n^2` di RS (`25,5 ms`, menyumbang `86%–98%` total `26,1–29,7 ms/rekam`) dapat diprahitung offline bila `pk` klinisi persisten, sehingga waktu online per rekam turun menjadi `~0,51–4,05 ms`.
- **Usulan perbaikan:** Tidak perlu merevisi PAIL1 `v2`; pada skrip WP4b nanti, tulis eksplisit `protocol-step lower bound (not an implementation-time lower bound; phe without CRT encryption or offline r^n)`.

### m2 — `[MINOR]` Pengukuran pada mesin tidak kosong (`load 1,40–3,19`) & metrik statistik untuk WP4b
- **Lokasi:** `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.md:7`; `process_log/02_paillier_run.txt:4, 7-16, 32`; `paillier_feasibility_SYNTHETIC_notes_v1_2026-12-01.md:79-80`.
- **Bukti:** Run PAIL1 berlangsung bersamaan dengan WP1b (`10:34–10:38 JST`) pada CPU i5-9400 (6 core fisik, governor `powersave`), menghasilkan `loadavg` `1,40–3,19` (masih `< 6` core sehingga tidak terjadi *core oversubscription*; sebaran 5 ulangan enkripsi kueri hanya `1,50%` di `L=4096` dan `1,34%` di `L=8192`, dan uji cepat reviewer `25,68 ms/bit` cocok dengan `25,54 ms/bit`). Hal ini sudah diungkap jujur di `notes_v1.md:79-80` dan dapat diterima untuk uji kelayakan `PAIL1`.
- **Usulan perbaikan:** Untuk benchmark makalah final **WP4b**, jalankan di mesin kosong (tanpa thread eksperimen pesaing), catat *governor*, tambahkan `p95` dan `mean ± std` agar sejajar dengan OFHE1 v2, serta putuskan secara eksplisit (sesuai `notes_v1.md:75-76`) apakah RS menjumlahkan `⟦|q|⟧ = Σ_j ⟦q_j⟧` sendiri (`L−1` penambahan ≈ `~62 ms` / `~124 ms` sekali per kueri, sesuai `v7` §3b) dan apakah `r^n` diukur terpisah online vs prahitung offline.

### m3 — `[MINOR]` Dua ketidaksinkronan redaksional kecil di `notes_v1.md` (status analisis `r^n` & rujukan `v6 → v7`)
- **Lokasi:** `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_notes_v1_2026-12-01.md:48, 75`.
- **Bukti:**
  - Baris 48 menulis `sehingga pemegang kunci mungkin bisa menggali informasi tentang x_i dari randomness ciphertext [ANALISIS, belum diuji]` — klaim ini kini sudah terbukti secara aljabar dan diuji di REV16b (serta diverifikasi *live* pada `rs_eval()` di §3.2 di bawah).
  - Baris 75 masih merujuk `Usulan v6 §3b`, padahal `v6` telah diarsipkan dan digantikan oleh `security_refocus_proposal_v7_2026-12-01.md` §3b.
- **Usulan perbaikan:** Perbarui rujukan saat drafting WP4b/C1 (tidak menghalangi penerimaan PAIL1).

### m4 — `[MINOR]` JSON `v2` belum menyertakan `script_sha256` secara mandiri
- **Lokasi:** `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.json` (kunci `"script"`).
- **Bukti:** Karena `paillier_feasibility.py` dimodifikasi in-place untuk menambahkan `--rerender` (`11f48b78… → 6f2fa9b4…`), field `"script"` di JSON hanya menyimpan path berkas tanpa hash skrip saat pengukuran. Saat ini rantai provenance tetap 100% utuh berkat `process_log/01_venv_backend.txt` dan `03_script_relabel_diff.txt`.
- **Usulan perbaikan:** Pada skrip WP4b nanti, simpan `"script_sha256"` langsung di dalam JSON keluaran (seperti pola WP1b) agar bukti reprodusibilitas *self-contained*.

### m5 — `[MINOR]` Ketiadaan *warm-up* eksplisit `enc_single`/`enc_query` & catatan koprimalitas `gcd(C_j, n) = 1`
- **Lokasi:** `experiments/scripts/paillier_feasibility.py:124-130, 251-255, 268-282`.
- **Bukti:**
  - `per_record_eval` (`:333`) dan `decrypt` (`:357`) memakai *warm-up*, sedangkan `enc_single` (`:252`, `n=100`) dan `enc_query` (`:268`, `n=5`) tidak (dampak terhadap median dapat diabaikan karena tiap `enc_query` mengeksekusi 4.096–8.192 pemangkatan).
  - Di `rs_eval()` (`:130`), `ct_norm_q * (-a)` secara implisit memicu `invert()` (yang menolak jika `gcd(ct_norm_q, n) > 1`), tetapi tidak memeriksa `gcd(ct_q[j], n) = 1` untuk lokus `j` lain. Dalam setting semi-honest ini tidak bermasalah; jika nanti dibahas terhadap klinisi jahat, prasyarat validitas kunci & ciphertext `gcd(n, φ(n)) = 1` dan `gcd(C_j, n) = 1` (REV16b §2b) wajib dinyatakan sebagai asumsi atau dicek.
- **Usulan perbaikan:** Terapkan catatan ini saat merancang WP4b.

---

## 3. Verifikasi Terperinci per Aspek Brief REV18

### 3.1 Kebenaran (240 Pasang & Pemetaan Bertanda `mod n`)

| Pemeriksaan Independen | Hasil Verifikasi Reviewer | Status |
|---|---|---|
| Re-derivasi 240 pasang di `v2.json["pairs"]` terhadap `z = (a+b)c − a(u+v)` dan `Fraction(c, u+v−c) >= Fraction(a, b)` | `240/240` cocok eksak: `bad_z = 0`, `bad_phe = 0`, `bad_bit = 0`; agregasi 4 baris tabel kebenaran (`60` pasang per `L × τ`, `bit1/bit0`, `Z=0`, `Z range [-500, 2250]`) cocok 100%. | **LULUS** |
| Uji batas bijeksi `signed(m, n)` pada modulus Paillier 3072-bit ganjil (`m ∈ {0, 1, (n−1)//2, (n+1)//2, n−1}`) | Memetakan `[0, (n−1)/2] → [0, +(n−1)/2]` dan `[(n+1)/2, n−1] → [−(n−1)/2, −1]` secara simetris dan eksak; konsisten 100% dengan `sk.decrypt()` `phe` (`|Z_i| ≤ 2250 << n/3`). | **LULUS** |
| Ukuran ciphertext `ct_bytes = (pk.nsquare.bit_length() + 7) // 8` | Untuk semua `n` 3072-bit (`2^{6142} ≤ n^2 < 2^{6144}`), `bit_length ∈ {6143, 6144}` sehingga `ct_bytes ≡ 768 B`; ukuran kueri `(L+1)×768 = 3.146.496 B` (`L=4096`) dan `6.292.224 B` (`L=8192`) eksak. | **LULUS** |
| Re-komputasi statistik (`median`, `min`, `max`, `mean`, `n`) dari sampel mentah JSON + kemiringan `homomorphic_ms` | 100% cocok dengan tabel `v2.md` & `notes_v1.md`; kemiringan `L=4096, τ=1/5` dari `|x_i|=20→250` adalah `15,11 µs` per lokus (intersep `206,1 µs`), cocok dengan klaim `~15 µs` di `notes_v1.md:46`. | **LULUS** |
| Verifikasi 7 kontrol otomatis & kode `rs_eval()` | Seluruh 7 kontrol (`zero_mismatch_all_configs`, `≥20 pairs`, `both_bits_and_Z0`, `decrypt_timing_values_correct`, `dropped_position_detected`, `rerandomise_keeps_plaintext`, `guard1`) non-hampa dan `PASS` (`exit_code = 0`). | **LULUS** |

### 3.2 Re-randomisasi `r^n` per Rekam (Audit `phe 1.5.0` + Uji *Live* REV16b)

Reviewer memeriksa langsung kode sumber `phe 1.5.0` di `~/.venvs/doctoral-paillier` dan menjalankan uji kriptografis 3072-bit langsung terhadap `paillier_feasibility.rs_eval()` dan `signed()`:
1. **Tanpa `.obfuscate()` (`rs_eval` saja):** Audit `_add_encoded` dan `_raw_add`/`_raw_mul` `phe` memastikan operasi homomorfik memakai `r_value = 1` dan **tidak** me-rerandomisasi. Uji *live* 3072-bit (`L = 100`, `|q| = 10`, `|x_i| = 10`, `τ = 1/5`) dengan keacakan kueri terstruktur `r_j = p_j` (prima kecil ke-`j`) dan `r_norm = 1` memulihkan **`10/10` (`100%`) indeks `supp(x_i)` secara eksak dalam 1 kueri** (`rem = 1`) sementara `Z_dec = -2 == Z_ref`.
2. **Dengan `.obfuscate()` (`paillier_feasibility.py:299, 339`):** `obfuscate()` memanggil `r = random.SystemRandom().randrange(1, n)` lalu mengalikan ciphertext dengan `powmod(r, n, n^2) mod n^2` via GMP (`gmpy2`) dan menyetel `__is_obfuscated = True` (sehingga `to_wire()` dengan `be_secure=True` tidak mengulang pemangkatan kedua kali).
3. **Kecukupan sesuai REV16b:** **Benar dan cukup.** Dengan prasyarat kunci dan ciphertext valid (`gcd(n, φ(n)) = 1`, `gcd(C_j, n) = 1`), `r ← Uniform({1,…,n−1})` berjarak statistik `< (p+q−1)/(n−1) < 2^{-1534}` dari `Uniform(Z_n^*)`, sehingga `R'_i = R_i · r_fresh mod n` menutup penuh tautan keacakan `supp(x_i)` (uji *live*: `Z_dec = -2 == Z_ref`, ciphertext berubah, `R'_i` 3071-bit dan tidak terfaktor ke prima kecil).

### 3.3 Metodologi Pengukuran, Kejujuran Klaim, & Disiplin Sumber

| Aspek | Evaluasi |
|---|---|
| **`OMP_NUM_THREADS=1` & isolasi venv** | Terverifikasi: skrip gagal keras bila `OMP_NUM_THREADS != "1"`, `/proc/self/status` mencatat `1` thread, `HAVE_GMP = True`, `phe 1.5.0`, `gmpy2 2.3.2` (`GMP 6.3.0`), `include-system-site-packages = false`, venv OpenFHE dan Python sistem tidak disentuh. |
| **Mesin tidak kosong & jumlah ulangan** | Memenuhi brief (`n = 5, 20, 30, 100 ≥ 5`, median & min–max). Beban `1,40–3,19` pada 6 core fisik tidak meng-oversubscribe CPU (sebaran `enc_query` `≤ 1,50%`) dan diungkap jujur di `notes_v1.md:79-80`; wajib mesin kosong untuk WP4b (`m2`). |
| **Klaim "batas bawah langkah protokol"** | Jujur dan tepat di `notes_v1.md:7-19, 70-77` (memisahkan batas bawah langkah protokol dari optimasi implementasi CRT/offline `r^n`, memisahkan arah kunci Salem 2019, dan mencatat lifted ElGamal Shimizu 2015). Tambahkan kualifikasi *"protocol-step"* ke `BASELINE_SCOPE` pada skrip WP4b (`m1`). |
| **Label `SYNTHETIC` & disiplin sumber** | Label `SYNTHETIC` konsisten di seluruh berkas dan PNG (`PAIL1_01..03`). Angka BFV kutipan di `notes_v1.md:64-66` (`4,485`, `4,478`, `31,023`, `32,33`, `256,8 KiB`) terverifikasi **cocok eksak** dengan `openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md`. DOI Salem (`10.2478/popets-2019-0004`) dan Shimizu (`10.1186/1471-2105-16-S18-S6`) cocok eksak dengan `CLAUDE.md` §4/§7. |

### 3.4 Audit Pelabelan Ulang `v1 → v2` Tanpa Pengukuran Ulang

| Bukti Audit | Hasil Verifikasi Independen |
|---|---|
| Perbandingan 16 field terukur `v1.json` vs `v2.json` | **0 perbedaan (`diffs = []`)**; hanya kunci teks (`todo_not_implemented` diganti `baseline_scope`, `not_covered`) dan provenance (`relabelled_from`) yang berubah. |
| SHA-256 `relabelled_from` di `v2.json` vs `_archive/.../v1.json` | Cocok eksak (`9fe7cf0b3b353cf9ae17b534b4bc4d4ddeaac3b483dd08c9e3c0bcb20efaf777`). |
| Reverse patch `03_script_relabel_diff.txt` di direktori sementara (`patch -R`) | Mereproduksi eksak SHA-256 skrip *as-run* `11f48b7895252d333bd8a763b54fcd68c56acddb4433c2ae67416bcbeed1c02b` (cocok dengan `01_venv_backend.txt:10`). Tidak ada 1 baris pun logika kriptografi atau pengukuran yang diubah. |
| Pengarsipan & transparansi | `v1.json` dan `v1.md` utuh di `_archive/experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/`; `v2.md:78` menyatakan eksplisit `scope text only; no new measurement`. |

**Kesimpulan pelabelan ulang:** **Dapat diterima sepenuhnya.** Tidak ada alasan ilmiah maupun integritas data untuk mengulang 27 menit pengukuran yang identik hanya demi mengganti teks cakupan pasca-REV16.
