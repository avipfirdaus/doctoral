# REV16 — Review Terarah Usulan v6: Baseline WP4b (`ρZ + s`) dan Analisis Kebocoran `c_i`

- **Tanggal:** 2026-12-01
- **Reviewer:** Thread review Antigravity (`gemini-4-neon-xhigh`, read-only; diminta `@avip`)
- **Dokumen yang direview (cakupan terarah):** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md` — khusus dua perubahan substantif:
  1. **Baseline WP4b baru** (§3b baris 226–288, Ringkasan #2 baris 77–78, K4 baris 562, Lampiran D baris 692, Lampiran E #14 baris 756);
  2. **Analisis kebocoran `c_i`** (§3a baris 155–183, khususnya baris 159–166 dan tabel baris 179; §3b baris 243, 259, 277).
- **Sumber referensi untuk kalibrasi parameter:** `experiments/results/wp1_maf_REAL_2026-11-15/vcf_{jpt,eas,all}_filter_measure.md` (statistik kohort REAL `N`, `L`, `|x_i|`); `research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md` (Q30); `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md`.
- **Label verifikasi numerik reviewer:** Seluruh simulasi verifikasi yang dijalankan reviewer di laporan ini berlabel **SYNTHETIC** (in-memory, tanpa menulis berkas ke repo, menggunakan parameter `N`, `L`, rerata `|x_i|` dari WP1 REAL sebagai kalibrasi).
- **Ruang lingkup:** Read-only; satu keluaran ini; tidak mengubah berkas lain; tidak commit/push.

---

## Putusan

### Putusan Keseluruhan (REV16): **TERIMA DENGAN REVISI** *(1 Kritis, 2 Mayor, 1 Minor)*

### Keputusan Eksplisit Gerbang WP4b (diminta `@avip`)
- **Skema randomisasi `ρ·Z_i + s` (`0 ≤ s < ρ`): TIDAK LAYAK (NO-GO) sebagai mekanisme rilis 1-bit aman di WP4b.**
  - **Alasan 1 (Kritis — jebol total terhadap musuh utama C1):** Di `v6` baris 257, musuh utama yang disamakan adalah **klinisi jahat**. Karena Paillier tanpa `O(L)` NIZK tidak memaksa `q_j ∈ {0,1}`, klinisi jahat cukup mengirim satu kueri berbobot *superincreasing* (`q_{j_r} = 2^{K r}`) untuk mengekstrak **`ρ` secara eksak**, `|x_i|`, dan banyak alel `x_{i, j_r}` sekaligus dalam **satu kueri** (diverifikasi eksak pada Paillier 3072-bit untuk `ρ` hingga `1000` bit).
  - **Alasan 2 (Kritis — kebocoran magnitudo non-negligible bahkan terhadap klinisi semi-honest):** Untuk `ρ` seragam pada `[1, R]`, kebocoran `|Z_i|` bersifat **invarian skala terhadap `R`** (`TV(Z=1, Z=20) = 90,6%`, `I(Z; Y) ≈ 0,76–0,82 bit` pada `W = 20`, berapa pun panjang bit `R`), membocorkan batas bawah deterministik `|Z_i|`, `c_i`, dan `|x_i|`, membocorkan `Z_i = 0` pasti saat `Y_i = 0`, dan konvergen ke `|Z_i|` eksak dalam `B = 20` kueri berulang. Bahkan dengan distribusi terbaik yang mungkin (**`ρ` log-seragam** pada pergeseran `2Z+1` memakai hampir seluruh kapasitas modulus 3072-bit, `K = 3050` bit), jarak statistik total tetap **`Δ_TV ≈ 0,655%`** (jauh di atas `2^−40`; mencapai `2^−40` butuh modulus `~2,2 × 10^{13}` bit).
- **Yang LAYAK untuk WP4b (dua alternatif bersih, pilih salah satu di G-z):**
  1. **Opsi WP4b-A (*LAYAK BERSYARAT — disarankan untuk tenggat C1 Jan 2027*):** Jadikan Paillier 3072-bit (klinisi pemegang kunci, pola Shimizu/Titus/Ruan) sebagai **baseline batas bawah komputasi & komunikasi evaluasi skor `⟦Z_i⟧`** (ukur `ms/kueri`, `ms/rekam`, `KiB` untuk `Σ_{j∈supp(x_i)} ⟦q_j⟧` + affine `Z_i`), **tanpa memakai `ρZ + s` dan tanpa mengklaim keluaran 1-bit aman**. Nyatakan eksplisit di teks dan Tabel §3b bahwa biaya tersebut adalah *batas bawah yang menguntungkan pihak Paillier*, karena menambahkan rilis 1-bit sungguhan membutuhkan protokol perbandingan interaktif multi-ronde (Salem 2019: Kerschbaum–Terzidis) dan menahan klinisi jahat membutuhkan `O(L)` NIZK per lokus (Shimizu 2015).
  2. **Opsi WP4b-B (*LAYAK untuk perbandingan semi-honest murni, biaya rekayasa lebih tinggi*):** Tambahkan **sub-protokol perbandingan interaktif 1-bit** sungguhan (mis. perbandingan terenkripsi DGK / Kerschbaum–Terzidis ala Salem 2019) di atas `⟦Z_i⟧` Paillier 3072-bit, dengan catatan eksplisit bahwa protokol tersebut tetap hanya **semi-honest** (belum menahan klinisi jahat tanpa `O(L)` NIZK).

---

## Temuan Bernomor

### K1 — [Kritis] Skema randomisasi `ρ·Z_i + s` di WP4b (§3b) tidak layak: jebol 1-kueri terhadap klinisi jahat dan membocorkan magnitudo `|Z_i|`, `c_i`, `|x_i|` secara non-negligible bahkan terhadap klinisi semi-honest

- **Lokasi:** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md:241-242, 245, 253, 257, 756`
- **Ringkasan masalah:** Baris 241 dan 253 mengusulkan RS mengacak `⟦Z_i⟧` dengan `Y_i = ρ·Z_i + s` (`0 ≤ s < ρ`, `ρ` acak) *"agar hanya tanda yang terbuka"*, dan baris 257 menyebut *"musuh utama (klinisi jahat), dan keluaran ideal untuk klinisi (1 bit per rekam)"* disamakan antara C1 BFV dan WP4b. Turunan matematis di bawah membuktikan skema `ρ·Z_i + s` gagal di kedua model ancaman (semi-honest maupun jahat).
- **Turunan lengkap (bagian 1 — klinisi semi-honest, `q ∈ {0,1}^L` jujur):**
  1. **Syarat tanda & perangkap `ρ` bersama:** Agar tidak terjadi *wrap-around* mod `N` (Paillier 3072-bit), syarat wajibnya adalah `ρ · (|Z_i| + 1) < N/2`, dan `ρ_i, s_i` **wajib independen per rekam `i`**. Bila satu `ρ` dipakai ulang lintas rekam, rasio `Y_i / Y_k ≈ Z_i / Z_k` langsung membocorkan rasio seluruh `N` skor dalam satu kueri. Namun **bahkan ketika `(ρ_i, s_i)` segar per rekam**, kebocoran sisa tetap besar:
  2. **Kasus A — `ρ_i ~ Uniform({1, ..., R})`, `s_i | ρ_i ~ Uniform({0, ..., ρ_i − 1})` (bacaan langsung `v6` baris 241):**
     - **Kebocoran pasti `Z_i = 0`:** Untuk `Z_i = 0`, `Y_i = s_i ∈ [0, ρ_i − 1]`, sehingga `P(Y_i = 0 | Z_i = 0) = H_R / R ≈ (ln R)/R > 0`, sedangkan untuk setiap `Z_i ≠ 0`, `P(Y_i = 0 | Z_i) = 0`. Jadi mengamati `Y_i = 0` membuktikan `Z_i = 0` dengan kepastian 100%, dan mengamati `Y_i ≥ R` membuktikan `Z_i ≥ 1` dengan kepastian 100%.
     - **Batas bawah deterministik pada `|Z_i|`, `c_i`, dan `|x_i|` dalam satu kueri (invarian skala terhadap `R`):**
       - Bila `Z_i ≥ 0`: `Y_i = ρ_i Z_i + s_i < ρ_i (Z_i + 1) ≤ R (Z_i + 1)`, sehingga dengan kepastian **100%**:
         $$Z_i \ge \left\lfloor \frac{Y_i}{R} \right\rfloor.$$
         Karena `Z_i = (a+b)c_i − a(|q| + |x_i|) ≤ b c_i − a|q|` (memakai `|x_i| ≥ c_i`), ini langsung memberi **batas bawah deterministik pada irisan `c_i`**:
         $$c_i \ge \left\lceil \frac{\lfloor Y_i / R \rfloor + a |\mathbf{q}|}{b} \right\rceil.$$
       - Bila `Z_i < 0` (padahal keluaran ideal 1-bit hanya `b_i = 0`!): `|Y_i| = |Z_i| ρ_i − s_i ≤ |Z_i| R`, sehingga dengan kepastian **100%**:
         $$|Z_i| \ge \left\lceil \frac{|Y_i|}{R} \right\rceil \implies |\mathbf{x}_i| \ge \left\lceil \frac{\lceil |Y_i| / R \rceil}{a} \right\rceil - |\mathbf{q}|,$$
         yang langsung membocorkan batas bawah beban varian langka `|x_i|` pasien yang **tidak cocok** sekalipun, serta jarak ke ambang (apakah `c_i ≈ 0` atau nyaris menyentuh ambang!).
     - **Distribusi & informasi timbal balik tidak mengecil saat `R → ∞`:** Tulis `U = ρ_i / R ~ Uniform(0, 1]` dan `V = s_i / ρ_i ~ Uniform[0, 1)`. Maka `Y_i / R = U(Z_i + V)` memiliki distribusi limit yang **sama sekali tidak bergantung pada `R`**! Untuk dua nilai positif `0 < z_1 < z_2`, jarak variasi total asimtotiknya adalah `TV(z_1, z_2) ≈ 1 − z_1 / z_2` (mis. `z_1 = 1` vs `z_2 = 20` memberi `TV ≈ 0,95`, bukan `0`!). Perhitungan eksak reviewer (SYNTHETIC, distribusi gabungan eksak):
       - `W = 20, R = 200`: `H(Z) = 4,392 bit`, `I(Z; Y) = 0,818 bit (18,6%)`, `TV(Z=1, Z=20) = 0,9089`, `P(Y=0|Z=0) = 0,0294`.
       - `W = 20, R = 1000`: `I(Z; Y) = 0,758 bit (17,3%)`, `TV(Z=1, Z=20) = 0,9056` (tidak turun ke 0 walau `R` naik `5×`).
       - `W = 50, R = 2000`: `I(Z; Y) = 0,808 bit`, `TV(Z=1, Z=50) = 0,9612`.
     - **Konvergensi ke `|Z_i|` eksak dalam Budget `B = 20`:** Mengulang kueri yang sama `M = 20` kali lalu mengambil `max_{m≤20} ⌊|Y_i^{(m)}| / R⌋` (simulasi reviewer, `R = 2^{128}`, 500 ulangan, SYNTHETIC):
       - `Z = 0` atau `Z = 1`: tepat eksak **100,0%**; `Z = −2`: tepat eksak **99,8%**;
       - `Z = −20`: tepat eksak **41,4%** (dalam ±10%: **93,2%**); `Z = −80`: rerata batas bawah `76,24` (dalam ±10%: **89,8%**); `Z = +200`: rerata `190,86` (dalam ±10%: **90,4%**).
       - Begitu `Z_i(q)` dan `Z_i(q ∪ {j})` terestimasi (bahkan saat `b_i = 0` di kedua kueri!), selisih `ΔZ_i = (a+b) x_{i,j} − a` membuka alel `x_{i,j}` di rezim di mana oracle 1-bit sejati membocorkan **0 bit**!
  3. **Kasus B — Perbaikan terbaik yang mungkin secara teoretis: pergeseran `Z'_i = 2 Z_i + 1` (menghapus `Z = 0`) + `ρ_i` log-seragam (`log_2 ρ_i ~ Uniform[0, K]`):**
     - Dengan `Z'_i = 2 Z_i + 1 ∈ [−2W+1, 2W+1] \ {0}`, maka `log_2 |Y_i| ≈ log_2 |Z'_i| + log_2 ρ_i`. Pergeseran aditif seragam selebar `K` bit menekan jarak variasi total antara `|Z'| = 1` dan `|Z'| = 2W + 1` menjadi:
       $$\Delta_{\text{TV}} \le \frac{\log_2(2W + 1)}{K}.$$
     - Pada `W = 516.000` (`t = 1032193`, `log_2(2W+1) ≈ 20` bit):
       - `K = 128` bit → `Δ_TV = 15,61%` (sangat bocor);
       - `K = 1024` bit → `Δ_TV = 1,95%`;
       - `K = 3050` bit (kapasitas maksimum Paillier 3072-bit) → **`Δ_TV = 0,655%`**.
     - **Batas keras fundamental:** `0,655%` tetap **tidak negligible** (terakumulasi cepat atas `Q = B·N ≈ 10^4` evaluasi); untuk mencapai `Δ_TV ≤ 2^{−40}` diperlukan `K ≥ 20 · 2^{40} ≈ 2,2 × 10^{13}` bit (modulus Paillier `~2,7` TB!), yang mustahil.
- **Turunan lengkap (bagian 2 — klinisi jahat tanpa `O(L)` NIZK: keruntuhan total dalam 1 kueri):**
  - Karena WP4b tidak menegakkan `q_j ∈ {0,1}`, klinisi jahat dapat mengirim satu kueri *superincreasing* dengan bobot `q_{j_r} = 2^{K_0 r}` (`r = 1, …, m`), di mana `K_0 > bitlen(ρ) + log_2(a+b) + 15` dan `m K_0 + bitlen(ρ) < 3071` (kapasitas Paillier 3072-bit).
  - Nilai yang dihitung RS adalah:
    $$Z_i = \sum_{r=1}^{m} \big((a+b) x_{i, j_r} - a\big) 2^{K_0 r} - a |\mathbf{x}_i|, \qquad Y_i = \rho_i Z_i + s_i.$$
  - Karena koefisien blok teratas `α_m = (a+b) x_{i, j_m} − a ∈ {−a, +b}` tak-nol dan seluruh blok di bawahnya berorde `≤ 2^{−15}` dari blok teratas:
    1. Tanda `Y_i` langsung memberi `x_{i, j_m}` (sehingga `α_m` diketahui pasti);
    2. `round(Y_i / (α_m · 2^{K_0 m}))` memulihkan **`ρ_i` secara eksak (galat = 0)**;
    3. Karena `0 ≤ s_i < ρ_i`, pembagian lantai `⌊Y_i / ρ_i⌋` memulihkan **`Z_i` secara eksak**, lalu pembacaan tiap blok `2^{K_0 r}` memulihkan **seluruh `m` alel `x_{i, j_1}, …, x_{i, j_m}` DAN `|x_i|`** sekaligus dalam **1 kueri**!
  - Verifikasi Python reviewer (aritmetika bilangan bulat eksak, SYNTHETIC, `a/b = 1/5`, Paillier 3072-bit):
    - `ρ` 256-bit, `K_0 = 280`, `m = 8` lokus (`2^2240 ≪ 2^3071`): `ρ` eksak (`diff = 0`), `8/8` alel eksak, `|x_i| = 47` eksak dalam 1 kueri.
    - Bahkan pada `ρ` 1000-bit (`K_0 = 1020`, `m = 2` lokus, total 3040 bit `< 3071`): `ρ` eksak, `2/2` alel eksak, `|x_i|` eksak dalam 1 kueri!
  - Sebaliknya, jika RS memperbesar `ρ` hingga `~2500–3000` bit untuk memblokir `m = 2`, klinisi jahat cukup mengirim satu lokus besar `q_j = 2^{1500}` untuk memicu *wrap-around* mod `N` yang melumpuhkan tanda atau mem-bypass `τ_min` dan `w_min` (`Z_i > 0 ⇔ x_{i,j} = 1` untuk **sembarang** `τ < 1`).
- **Usulan perbaikan:** Buang `ρ·Z_i + s` dari WP4b (termasuk Lampiran E #14). Pilih **Opsi WP4b-A** (ukur biaya komputasi/komunikasi `⟦Z_i⟧` Paillier 3072-bit sebagai batas bawah, dengan pernyataan eksplisit bahwa rilis 1-bit aman memerlukan perbandingan interaktif multi-ronde Salem 2019 dan pencegahan klinisi jahat memerlukan `O(L)` NIZK Shimizu 2015) atau **Opsi WP4b-B** (implementasikan perbandingan interaktif semi-honest).

---

### M1 — [Mayor] Evaluasi keadilan model kepercayaan dan tiga ketidaktepatan pada Tabel §3b ("siapa melihat apa")

- **Lokasi:** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md:233-259`
- **Bukti:**
  1. **Apakah model kepercayaan setara dan adil dibanding C1 BFV?** `v6` baris 255–259 sudah jujur menyatakan model kepercayaan *tidak identik* dan menyajikannya sebagai *trade-off* (bagus!). Secara prinsip, membandingkan C1 BFV (RS pegang `sk`, cloud menghitung) melawan Paillier pola Shimizu/Titus/Ruan (klinisi pegang `sk`, RS menghitung) adalah **komparasi yang adil hanya bila keempat dimensi asimetrinya dinyatakan lengkap**:
     - Dimensi 1 (*Privasi `q` terhadap RS*): **Paillier unggul** (`q` IND-CPA tanpa asumsi non-kolusi; BFV butuh `Cloud ⟂ RS` dan tetap membocorkan `c_i` ke RS).
     - Dimensi 2 (*Outsourcing komputasi*): **BFV unggul** (cloud menghitung di atas DB terenkripsi; Paillier tidak bisa).
     - Dimensi 3 (*Ketahanan terhadap klinisi jahat*): **BFV unggul** (cek biner SIMD + hitung ulang `|q|` + `w_min` non-interaktif; Paillier **tidak dapat** menahannya tanpa `O(L)` NIZK — baris 257 salah menempatkan *"musuh utama (klinisi jahat)"* di daftar *"Yang disamakan"* padahal baseline Paillier **runtuh** terhadap klinisi jahat!).
     - Dimensi 4 (*Privasi skor `Z_i` terhadap klinisi / Mode A*): **BFV unggul di C1** (RS hanya melepas bit `b_i` atau `B_OR` Mode A; Paillier dengan `ρZ+s` gagal 1-bit [K1], dan tanpa protokol interaktif hanya menghasilkan `⟦Z_i⟧` di sisi klinisi dalam Mode B saja — tidak mendukung Mode A `B_OR`!).
  2. **Tiga koreksi konkret pada Tabel §3b (baris 233–248) dan baris 257:**
     - **Baris 257 (`Yang disamakan`):** Hapus *"musuh utama (klinisi jahat), dan keluaran ideal untuk klinisi (1 bit per rekam)"* dari daftar hal yang disamakan jika WP4b memakai Opsi A (evaluasi skor) atau Opsi B (perbandingan interaktif semi-honest); pindahkan ke tabel perbedaan!
     - **Baris 241–242 (`Rilis 1 bit` & `Klinisi melihat`) dan baris 245 (`Asumsi non-kolusi`):** Hapus rujukan `ρ·Z_i + s` sebagai mekanisme penjaga tanda (K1). Di baris 245 kolom Paillier, perbaiki *"Kerahasiaan `x_i` bergantung pada randomisasi penjaga tanda"* menjadi: *"Kerahasiaan `x_i` bergantung pada (i) protokol perbandingan interaktif 1-bit (semi-honest, mis. Salem 2019) **dan** (ii) `O(L)` NIZK kebineran `q_j` bila klinisi jahat; tanpa keduanya `x_i` bocor."*
     - **Baris 243 (`RS melihat`):** Tambahkan `τ = a/b` (publik) dan identitas klinisi (untuk Budget `B`) pada kedua kolom agar tabel *"siapa melihat apa"* lengkap; pada kolom Paillier baris 242, catat bahwa tanpa sub-protokol OR terenkripsi, keluaran Paillier hanya Mode B (per rekam), bukan Mode A (`B_OR`).
- **Usulan perbaikan:** Perbarui baris 241–245 dan 257 sesuai Opsi WP4b-A (atau WP4b-B) sehingga tabel *"siapa melihat apa"* tidak lagi mengklaim kesetaraan model ancaman klinisi jahat atau keluaran 1-bit untuk `ρ·Z_i + s`.

---

### M2 — [Mayor] Analisis kebocoran `c_i` di §3a terlalu sempit (*"bila `N` rekam memberi rank cukup"*): meremehkan rekonstruksi biner-jarang pada `rank ≪ L`, belum mencatat ekstraksi `|q|` dari `{Z_i}` saja, dan belum memetakan mitigasi C1

- **Lokasi:** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md:161-166, 179`
- **Bukti & turunan mandiri reviewer:**
  1. **Apakah `c_i` tetap bocor dengan tata letak selaras C1 dan siaran offline `⟦|x_i|⟧`? YA — 100% tetap bocor.**
     - Siaran offline `⟦|x_i|⟧ = [|x_i|]·L + [0]·(n − L)` (dengan `both_rows = (L == 8192)` seragam) hanya menghapus salinan *ekstra* `(a+b) c_i` di slot `1..L−1` (kini seluruh slot `0..L−1` berisi `Z_i`).
     - Namun di C1 single-key, RS tetap mendekripsi `Z_i` (slot 0) untuk seluruh `i = 1, …, N` dan mendekripsi `|q|` untuk cek `w_min ≤ |q| ≤ w_max`. Karena RS memegang `|x_i|` dan tahu `(a, b)` publik (`a + b ≥ 2`), RS memulihkan **seluruh vektor `c = X q` secara eksak**:
       $$c_i = \frac{Z_i + a(|\mathbf{q}| + |\mathbf{x}_i|)}{a + b}, \qquad \forall i \in \{1, \dots, N\}.$$
     - **Temuan lebih kuat (bahkan tanpa mendekripsi `⟦|q|⟧`!):** Dari `Z_i = (a+b) c_i − a(|q| + |x_i|)` berlaku identitas:
       $$-\!\left(\frac{Z_i}{a} + |\mathbf{x}_i|\right) = |\mathbf{q}| - \frac{a+b}{a}\, c_i \le |\mathbf{q}|,$$
       dengan kesamaan **tepat bila `c_i = 0`**. Pada kohort varian langka (`MAF < 1%`), selalu ada pasien dengan `c_i = 0` (diverifikasi `10/10` pada seluruh 6 skenario simulasi di bawah!). Maka **bahkan seandainya RS tidak pernah mendekripsi `⟦|q|⟧`**, RS tetap memulihkan `|q| = max_{i=1..N}(−Z_i/a − |x_i|)` dan seluruh `c_i` dari `{Z_i}` slot 0 saja!
  2. **Kapan `q` terekstrak — mengapa argumen *"rank cukup"* di `v6` baris 162 menyesatkan:**
     - **Rezim A — Aljabar linear atas `ℝ` (`rank_ℝ(X)`):** Karena `rank_ℝ(X) ≤ min(N, L)`, pada semua tier 1000G dengan `L ∈ {4096, 8192}` berlaku `N < L` (`JPT`: `104/4096 = 2,5%`; `EAS`: `504/4096 = 12,3%`, `504/8192 = 6,2%`; `ALL 1-RS`: `835/4096 = 20,4%`; `ALL penuh`: `2504/4096 = 61%`). Jika hanya melihat rank linear atas `ℝ`, pembaca bisa keliru menyimpulkan `q` aman karena sistem *underdetermined* (`N ≪ L`).
     - **Rezim B — Non-negativitas & *binary peeling* / LP atas `q ∈ {0,1}^L` (kunci sebenarnya pada varian langka!):**
       - Karena `q_j ∈ {0,1}` dan `x_{i,j} ∈ {0,1}` non-negatif, **setiap rekam dengan `c_i = 0` langsung membuktikan `q_j = 0` untuk semua `j ∈ supp(x_i)`** (`Z_0 = ⋃_{i: c_i=0} supp(x_i)`).
       - Misalkan rerata frekuensi pembawa per lokus `p̄ = mean(|x_i|) / L` dan bobot kueri `u = |q|`. Fraksi rekam dengan `c_i = 0` adalah `p_0 ≈ (1 − p̄)^u ≈ e^{−u p̄}`.
       - Untuk suatu rekam `i` dengan `c_i ≥ 1`, satu lokus non-kueri (`q_j = 0`) berderajat `d_j` (jumlah pembawa di kohort) lolos dari eliminasi `Z_0` hanya bila ke-`(d_j − 1)` pembawa lainnya kebetulan juga memiliki `c_k ≥ 1`, yang terjadi dengan peluang **`(1 − p_0)^{d_j − 1}`**:
         - Lokus tak-terlihat (`d_j = 0`, kolom nol): **tidak pernah** dapat direkonstruksi dari `X q = c`.
         - *Singleton* (`d_j = 1`, unik milik satu pasien `i`): kolom-kolom singleton milik pasien yang sama identik, sehingga tidak terbedakan satu sama lain bila `m_i ≥ 2` singleton bertahan di `S_i = supp(x_i) \ Z_0` (tetapi langsung terbukti `0` bila `c_i = 0`, atau terbukti `1` bila `|S_i| = c_i`).
         - **Varian langka bersama (`d_j ≥ 2`) — termasuk varian patogenik penyebab kecocokan pasien serupa!:** Ketika `u·p̄ ≪ 1` (`p_0` dekat ke `1`), hampir seluruh lokus non-kueri bersama (`d_j ≥ 2`) terhapus oleh baris `c_k = 0`, sehingga himpunan kandidat `S_i = supp(x_i) \ Z_0` menyusut drastis menuju `c_i` dan irisan/LP biner langsung memulihkan `q_j = 1` secara **eksak** jauh sebelum `N` mendekati `L`!
     - **Verifikasi numerik reviewer (SYNTHETIC, spektrum frekuensi `1/k` dikalibrasi ke `N, L, mean |x_i|` dari `wp1_maf_REAL_2026-11-15`, 10 ulangan per skenario, `peeling` polinomial + cek keunikan LP HiGHS `0 ≤ q_j ≤ 1` pada 3 ulangan):**

       | Skenario (SYNTHETIC, kalibrasi WP1) | `N` | `L` | `\|q\|` | `rank_ℝ(X)/L` | `\|q\|` dari `{Z_i}` saja | Lokus polimorfik terbukti `0` (`Z_0`) | `q_j=1` eksak (*peeling*: semua / `d≥2` / `d=1`) | `q_j=1` eksak (LP: semua / `d≥2`) |
       |---|---|---|---|---|---|---|---|---|
       | JPT-like A1 (`mean \|x\|=62,6`) | 104 | 4096 | 60 | `104/4096` (2,5%) | 10/10 | 50,0% | 0,0% / 0,0% / 0,0% | 0,0% / 0,0% |
       | JPT-like A1 (`mean \|x\|=62,6`) | 104 | 4096 | 20 | `104/4096` (2,5%) | 10/10 | 80,4% | 0,0% / 0,0% / 0,0% | 0,0% / 0,0% |
       | **EAS-like A1 (`mean \|x\|=16,1`)** | 504 | 4096 | 20 | `504/4096` (**12,3%**) | 10/10 | **92,0%** | **55,5% / 61,7%** / 0,0% | **53,3% / 62,3%** |
       | EAS-like A1 (`mean \|x\|=32,4`) | 504 | 8192 | 32 | `504/8192` (6,2%) | 10/10 | 87,6% | 4,7% / 5,2% / 0,0% | 6,2% / 6,6% |
       | **ALL-1RS-like A2 (`mean \|x\|=8,4`)** | 835 | 4096 | 20 | `835/4096` (**20,4%**) | 10/10 | **95,4%** | **97,5% / 98,9%** / 57,5% | **98,3% / 100,0%** |
       | **ALL-penuh-like A2 (`mean \|x\|=8,4`)** | 2504 | 4096 | 20 | `1885/4096` (**46,0%**) | 10/10 | **98,2%** | **99,5% / 100,0%** / 20,0% | **98,3% / 100,0%** |

     - **Pelajaran kunci:** Pada kohort EAS `L = 4096` (yang memang **dipakai di C1!**), walau `rank_ℝ(X)` hanya **12,3%**, lebih dari **92%** lokus polimorfik langsung terbukti `0` dan **>55–62%** alel kueri bersama terekstrak eksak dari **1 kueri**! Pada kepadatan varian langka ala ALL 1-RS (`N = 835`, `rank_ℝ = 20,4%`), pemulihan mencapai **98–100%**! *(Angka pasti pada data 1000G REAL akan dipengaruhi LD dan proporsi singleton aktual, tetapi mekanisme `c_i = 0` + sparsitas tetap berlaku.)*
  3. **Evaluasi mitigasi realistis untuk C1 (BFV single-key depth 1):**
     - **Randomisasi `⟦ρ_i Z_i + s_i⟧` oleh cloud sebelum kirim ke RS — TIDAK LAYAK di C1:** Pada `t = 1032193`, Guard 2 sudah memakai hampir seluruh rentang `[−516096, +516096]` sehingga **tidak ada headroom perkalian** untuk `ρ_i`; bahkan untuk `τ = 1/5, w = 500` (`|Z_i| ≤ 2000`), `ρ_i ≤ 258` (hanya 8 bit!), sekaligus memicu *noise overflow* `pt×ct` pasca-`ct×ct` di depth 1 (pola kegagalan identik `×e₀` di OFHE1 v2 dan urutan harfiah di T2!).
     - **Perbandingan tanda homomorfik di dalam BFV (Iliashenko & Zucca 2021) — TIDAK LAYAK di C1:** Butuh depth perkalian `O(log t)` (`≥ 15–20`), menghancurkan sifat `depth = 1` C1 dan memaksa `n ≥ 32768`/bootstrapping.
     - **Mitigasi parsial nol-depth (opsional di C1, di bawah asumsi `Cloud ⟂ RS` yang sudah ada) — *Cloud Shuffle* `π`:** Cloud mengacak urutan `N` ciphertext `{⟦Z_{π(i)}⟧}_{i=1}^N` sebelum mengirim ke RS:
       - Di **Mode A**, RS cukup menghitung `B_OR = OR_k 1(Z_{π(k)} ≥ 0)` langsung tanpa pernah mengetahui `π`.
       - Di **Mode B**, RS mengenkripsi bit teracak `Enc_{pk_klin}(1(Z_{π(k)} ≥ 0))` (kriptografi kunci publik standar, mikrodetik) lalu cloud menerapkan `π^{−1}` dan meneruskannya ke klinisi (cloud tetap IND-CPA; kolusi cloud+klinisi hanya membuka `b_i`, yang memang keluaran resmi Mode B!).
       - **Biaya:** **0 depth FHE, 0 rotasi, 0 noise ekstra** (`< 1 ms`).
       - **Batas jujur (bukan privasi kriptografis penuh!):** Pengacakan `π` memutus penjajaran langsung baris `X q = c` (terutama di EAS `L = 4096` di mana `|x_i| ∈ [4, 41]` dibagi rata ke `~13` pasien per nilai bobot), tetapi RS masih melihat *multiset* `{Z_k}` dan kelas kongruensi `Z_k + a|q| ≡ −a|x_i| (mod a+b)` sehingga pasien dengan bobot `|x_i|` unik masih dapat dikaitkan saat `c_i = 0`.
     - **Penyelesaian formal sejati (utama, sesuai Q30 #4):** Akui kebocoran `c_i` + rekonstruksi biner-jarang secara jujur sebagai **keterbatasan bawaan C1 single-key** (karena pemegang `sk` mendekripsi `Z_i`), dan tegaskan bahwa **J1 (`3-of-3` + `Enc2Share` + MPC)** menutupnya secara penuh karena tidak ada pihak yang pernah mendekripsi `Z_i` maupun `|q|`.
- **Usulan perbaikan:** Revisi §3a baris 161–165 agar (i) mengganti *"bila `N` rekam memberi rank cukup"* menjadi penjelasan yang akurat bahwa pada `q ∈ {0,1}^L` biner-jarang, *zero-row peeling* (`c_i = 0`) + LP biner dapat memulihkan sebagian besar alel bersama `q` bahkan ketika `rank_ℝ(X) ≪ L` (terutama pada kohort besar/jarang seperti EAS `N = 504` dan ALL); (ii) menegaskan `c_i` (dan bahkan `|q|` lewat `max_i(−Z_i/a − |x_i|)`) tetap bocor dari slot 0 `{Z_i}` walau siaran offline `⟦|x_i|⟧` diterapkan; dan (iii) mencantumkan *Cloud Shuffle* `π` hanya sebagai mitigasi parsial nol-depth opsional sambil menjaga **J1** sebagai solusi formal.

---

### m1 — [Minor] Biaya eksponensiasi `ρ` tidak tercermin di baris biaya Tabel §3b dan asimetri Mode A vs Mode B belum ditegaskan

- **Lokasi:** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md:238, 242, 253`
- **Bukti:**
  1. Baris 238 menulis biaya per rekam Paillier = *"`|x_i|` penambahan homomorfik + pemangkatan skalar; `−a|x_i|` konstanta plaintext"*. Padahal pemangkatan oleh skalar kecil `a + b` (mis. `6`, hanya `~3` perkalian modular) sangat ringan, sedangkan jika RS memakai pemangkatan oleh pengacak `ρ` berpanjang 128–3050 bit (baris 253), satu pemangkatan `c^{ρ} mod N^2` justru menjadi operasi **paling mahal per rekam** (ratusan hingga ribuan perkalian 6144-bit) — jauh melebihi `|x_i|` perkalian penjumlahan! Jika `ρZ+s` dibuang (Opsi WP4b-A), pastikan baris 238 menyebut eksplisit `1` pemangkatan kecil `(a+b)` (plus `L − 1` perkalian untuk `Σ ⟦q_j⟧` sekali per kueri) dan menegaskan biaya pembanding interaktif / NIZK tidak termasuk.
  2. Baris 242 mencantumkan *"bit per rekam (Mode B) atau `B_OR`"* pada BFV, tetapi tidak menegaskan secara eksplisit bahwa baseline Paillier hanya menghasilkan Mode B (tidak mendukung Mode A `B_OR` tanpa lapisan OR/MPC tambahan).
- **Usulan perbaikan:** Selaraskan baris 238 dan 242 dengan Opsi WP4b yang dipilih (A atau B).

---

## Ringkasan Cek per Butir REV16

| Butir REV16 | Pertanyaan | Jawaban Ringkas | Temuan |
|---|---|---|---|
| **(1a) Kesetaraan & keadilan WP4b vs C1 BFV** | Apakah model kepercayaan setara dan adil? | Tidak setara secara struktural (sudah diakui di v6 §3b); adil sebagai *trade-off* **hanya bila** klinisi jahat & rilis 1-bit tidak diklaim "disamakan" di baris 257 (Paillier runtuh terhadap klinisi jahat tanpa `O(L)` NIZK dan tidak mendukung Mode A). | **M1, m1** |
| **(1b) Tabel "siapa melihat apa"** | Apakah tabel §3b benar? | Hampir tepat setelah revisi v6, tetapi baris 241–242 & 245 masih mengasumsikan `ρZ+s` melindungi `x_i`/tanda, dan `τ` + identitas klinisi + ketiadaan Mode A belum ditulis lengkap. | **M1, m1** |
| **(1c) Kebocoran sisa `ρZ + s` & kelayakan WP4b** | Berapa kebocoran sisa (`ρ`, `s`, `|Z_i|`, `c_i`) dan apakah layak dipakai di WP4b? | **TIDAK LAYAK (NO-GO).** Uniform `ρ`: `I(Z;Y) ≈ 0,76–0,82 bit`, `TV(1,20) = 90,6%` invarian skala terhadap `R`, batas bawah deterministik `|Z_i|`, `c_i`, `|x_i|`, bocor `Z=0` pasti di `Y=0`, pulih `|Z_i|` dalam `B=20`. Log-uniform optimal (`2Z+1`, `K=3050` bit): `Δ_TV ≈ 0,655%` (non-negligible). Klinisi jahat: jebol total dalam **1 kueri** via kueri *superincreasing* (memulihkan `ρ`, `|x_i|`, dan `m` alel eksak). Ganti ke **Opsi WP4b-A** (batas bawah evaluasi skor `⟦Z_i⟧` + catatan jujur biaya Salem/Shimizu) atau **Opsi WP4b-B** (perbandingan interaktif semi-honest). | **K1** |
| **(2a) Rank vs sparsitas varian langka** | Kapan rekonstruksi `q` dari `c_i` berhasil? | Over `ℝ` butuh `rank = L` (`N ≥ L`), tetapi untuk `q ∈ {0,1}^L` biner-jarang, *zero-row peeling* (`c_i = 0`) + LP memulihkan **55–62%** alel kueri bersama pada EAS-like (`N=504`, `rank=12,3%`) dan **98–100%** pada ALL-1RS-like (`N=835`, `rank=20,4%`) dari 1 kueri! JPT-like (`N=104`) masih membuktikan `50–80%` lokus `= 0` (0% eksak `q_j=1` karena `mean |x|=62,6` besar). | **M2** |
| **(2b) Pengaruh tata letak C1 & siaran offline `⟦\|x_i\|⟧`** | Apakah `c_i` tetap bocor? | **Ya, 100% tetap bocor.** Siaran offline hanya menghapus salinan *ekstra* `(a+b)c_i` di slot `1..L−1`; RS tetap menghitung `c_i` eksak dari `Z_i` slot 0 (bahkan dapat memulihkan `|q| = max_i(−Z_i/a − |x_i|)` tanpa mendekripsi `⟦|q|⟧`!). | **M2** |
| **(2c) Mitigasi realistis untuk C1** | Apa mitigasi yang realistis di C1? | Randomisasi `ρZ+s` di BFV depth-1 **tidak layak** (tanpa headroom `t` + noise overflow) dan perbandingan FHE butuh depth `O(log t)`. Yang realistis: (i) **akui jujur sebagai keterbatasan C1 single-key**, selesaikan formal di **J1** (`3-of-3` + `Enc2Share` + MPC); (ii) opsional **Cloud Shuffle `π`** (0 depth/noise FHE, memutus penjajaran baris `X q = c` di bawah `Cloud ⟂ RS` yang sudah ada, dengan sisa linkage histogram `|x_i|`). | **M2** |
