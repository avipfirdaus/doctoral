# Review Independen Matematika & Kode (WP2 v2) — 25 November 2026

> **Peran:** Reviewer independen (Antigravity, read-only di seluruh repo selain berkas ini; tanpa commit).
> **Acuan:** `CLAUDE.md` §3 & §7 (termasuk koreksi 2026-11-12, 2026-11-15, 2026-11-24), `AGENTS.md`, `.agents/skills/fhe-genomic-protocol/SKILL.md`, `research_management/WORKPLAN.md` v2 §4.
> **Review sebelumnya yang dirujuk (tidak diulang rinci):** `internal_review/reviews/review_PR2c_v1_2026-11-24.md`, `internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md`, `internal_review/reviews/review_LR1_LR2_novelty_v1_2026-11-15.md`.

---

## Ringkasan Eksekutif

**Verdict keseluruhan: BELUM AMAN dipakai langsung untuk WP1b maupun WP4 tanpa perbaikan terarah.**

1. **Matematika inti ekuivalensi Jaccard $\iff Z_i \ge 0$** benar secara aljabar untuk vektor biner dengan $|\mathbf{q}| \ge 1$ dan $0 < a \le b$, dan hasil verifikasi plaintext/enkripsi pada data sintetis cocok dengan JSON di `experiments/results/`.
2. **Bloker WP4 (BFV single-key pada data REAL):**
   - `experiments/scripts/jaccard_bfv_singlekey.py` **belum menegakkan Guard 2 secara proaktif** ($\max(2aw, (b-a)w) \le (t-1)/2$), belum mendukung `--plain-modulus` (padahal WP4 mensyaratkan $t \in \{65537, 1032193\}$), tidak memvalidasi input `--npy` benar-benar biner $\{0,1\}$, lupa menerapkan *centered lift* pada uji batas terenkripsi (baris 246), dan **tidak mencatat parameter keamanan aktual ($q_{\text{mod}}$, bit-width, `sec_level`, sisa *noise budget*)** ke JSON.
   - **Pelaporan biaya & timer menyesatkan:** `ct_size_kb` tidak menghitung ciphertext norma (`ct_db_norm`, +422 KB per pasien — alias +100% di $L=4096$ dan +50% di $L=8192$); `decrypt_test_only_per_pair_ms` mengukur `1 + len(thresholds) = 4` dekripsi per pasangan bukan 1; `affine_Z_per_threshold_ms` mengamortisasi penjumlahan norma ke 3 ambang.
   - **Klaim "12 rotasi kolom + 1 row-swap" pada $L=8192$ TIDAK sesuai kode:** `jaccard_bfv_singlekey.py` memakai **2 ciphertext × 4096 slot** (24 rotasi kolom, 0 *row-swap*). Selain itu, `tenseal` belum terpasang di mesin Linux saat ini (`Python 3.12.3`).
   - **Label data salah untuk skenario spike-in:** saat `--npy` diberikan, skrip otomatis melabeli `"REAL matrix ..."` dan menulis `jaccard_bfv_singlekey_L{L}.json` tanpa tag `SYNTHETIC`/`REAL` maupun versi tanggal.
3. **Bloker WP1b (matriks carrier `.npy` + spike-in S1):**
   - `experiments/scripts/vcf_jpt_filter_measure.py` memiliki **bug integritas data kritis** di `export_binary_matrix_npy` (aktif secara default `--export-npy=True`!): secara diam-diam menanam signature sintetis ke berkas tanpa label `SYNTHETIC`, **menyuntikkan 1 mutasi palsu acak** pada vektor kosong (`|x_i| == 0`), **menghapus mutasi nyata secara acak** bila `|x_i| > w_max`, serta **tidak menyimpan metadata lokus (`CHROM, POS, REF, ALT, carrier_allele`)** padahal 228 lokus JPT A1 dan 525 lokus ALL A2 berorientasi REF-minor.
   - Pemindaian independen atas `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz` menemukan **1 situs multialelik terpecah (*split multiallelic*)** di antara 1.055.454 SNP bialelik (`22:43236421 G>A` dan `22:43236421 G>T`, keduanya `PASS`, `EAS_AF < 0.01`, `AF < 0.01`). Karena `vcf_jpt_filter_measure.py` hanya menyimpan `POS` (tanpa `REF`/`ALT`), kedua varian bertabrakan dan pencocokan ClinVar berbasis `POS` saja rawan salah alel.
   - Parser `vcf_jpt_filter_measure.py` tidak konsisten antar-fungsinya (`scan_vcf` vs `minor_carriers`) pada poliploid/alel multi-digit, tidak memvalidasi `CHROM`, build, `FILTER == PASS`, alfabet basa `{A,C,G,T}`, `FORMAT/GT`, maupun rentang `0 <= AF <= 1`.
   - `experiments/scripts/maf_external_reference_check.py:250` meng-hardcode path relatif `"experiments/results/wp1_maf_REAL_2026-11-15"` (gagal jika CWD bukan repo root, setelah >6 menit run).
4. **Matematika Guard 2 & `fano_bound_check.py`:**
   - Komentar/rumus lama yang keliru masih tertinggal di `scripts/sandbox/fhe_genomic_sandbox.py:76-77` ("guaranteed for t=1,032,193 across all L<=8,192, and for t=65,537 when <= w_max"), `experiments/scripts/jaccard_edge_and_range_check.py:38` (rumus `|Z| <= (p+q)w + 2pw` 2× terlalu longgar & notasi `p/q` lama), serta `.agents/skills/fhe-genomic-protocol/SKILL.md:22`.
   - `experiments/scripts/fano_bound_check.py` berjalan bersih (`exit 0`), tetapi masih memakai bentuk Fano *typical-set* lama `1-(K+1)/H`, mencampuradukkan MAF haplotipe (`1/208`) dengan probabilitas *carrier* diploid (`1/104`), dan angka $H \approx 370\text{–}655$ bit di dokumen tidak cocok dengan densitas empiris WP1 untuk EAS A1 (`305` bit sebelum LD) maupun ALL A2 (`174` bit sebelum LD).

**Lingkup & batas audit:** Seluruh 7 skrip target dibaca baris demi baris; hasil JSON/Markdown di `experiments/results/` dicocokkan dengan kode; skrip matematika/sandbox dijalankan read-only (`python3 -I`); metadata kolom VCF 1000G chr22 v5b (`CHROM`, `FILTER`, `FORMAT`, alfabet basa, duplikat `POS` dan kunci) dipindai langsung secara read-only; pengujian *edge-case* parser dijalankan in-memory. `jaccard_bfv_singlekey.py` tidak dijalankan ulang dalam mode BFV karena `tenseal` tidak terpasang di mesin Linux ini (generator sintetis & logika plaintext direproduksi dengan `numpy`/`fractions` dan cocok persis dengan kedua JSON).

---

## Ringkasan Verdict Pertanyaan 1–7

| # | Topik | Verdict | Ringkasan Bukti Utama |
|---|---|---|---|
| 1 | Ekuivalensi $J \ge a/b \iff Z \ge 0$ & kasus tepi | **Benar secara aljabar; implementasi SEBAGIAN** | Aljabar eksak untuk biner $\{0,1\}^L$ & $|\mathbf{q}| \ge 1$. Celah kode: `--npy` di `jaccard_bfv_singlekey.py:119` tidak cek biner $\{0,1\}$; `fhe_genomic_sandbox.py:64,88` memalsukan $J(0,0)=0$ dan $Z=-1$ serta tidak cek $0 < a \le b$ atau $\gcd(a,b)=1$; uji batas terenkripsi `jaccard_bfv_singlekey.py:246` tidak melakukan *centered lift* dan tidak menguji chunk ke-2 ($L=8192$). |
| 2 | Guard 2, komentar lama, & *centered lift* | **GAGAL (wajib perbaikan sebelum WP4)** | Tidak ada penegakan proaktif $\max(2aw,(b-a)w) \le (t-1)/2$ di skrip mana pun (`jaccard_bfv_singlekey.py:210` hanya hitung pelanggaran *post-hoc* per pasangan); `PLAIN_MODULUS` hardcoded (tidak ada opsi `65537`). Komentar lama salah di `fhe_genomic_sandbox.py:76-77` & `SKILL.md:22`; rumus batas salah di `jaccard_edge_and_range_check.py:38`. *Centered lift* di loop utama benar untuk $t$ ganjil, tetapi terlewat di baris 246; slot 1..4095 berisiko membawa irisan mentah untuk J1. |
| 3 | Rotasi/slot TenSEAL, row-swap, depth 1, & keamanan $\ge 128$ bit | **Depth 1 BENAR; klaim row-swap TIDAK SESUAI; keamanan $\ge 128$ bit IMPLISIT (belum tercatat)** | `jaccard_bfv_singlekey.py:40-52` memecah $L=8192$ menjadi **2 ciphertext × 4096 slot** (24 rotasi kolom, 0 *row-swap*), bukan 1 ciphertext (12+1). `t=1032193` & `65537` prima NTT ($\equiv 1 \pmod{16384}$); $q_{\text{mod}}$ mengandalkan default SEAL `BFVDefault(8192)` ($\le 218$ bit, `tc128`), tetapi **tidak ditetapkan eksplisit maupun dicatat** di JSON; `except Exception: pass` membungkam `generate_relin_keys()` (baris 139–142); *noise budget* tidak diukur. |
| 4 | Harness uji, perbandingan plaintext, & timer | **Pembandingan BENAR (dengan syarat biner); timer & ukuran BERMASALAH** | Dekripsi `Z` & `ip` diberi label `# TEST ONLY` (sah untuk C1 single-key). Perbandingan terhadap `ip_true`, `plain_Z`, dan `Fraction` independen (bukan self-check), tetapi akan sama-sama salah bila input non-biner. **Bug pelaporan:** `ct_size_kb` tidak menghitung ciphertext norma (+422 KB/pasien); `decrypt_test_only_per_pair_ms` mengukur 4 dekripsi (1 `ip` + 3 `Z`) per pasangan; `affine_Z_per_threshold_ms` mengamortisasi penjumlahan norma ke 3 ambang; tanpa *warmup* & info hardware. |
| 5 | Parser VCF & filter MAF (calon dasar WP1b) | **BELUM AMAN untuk WP1b (beberapa bug KRITIS)** | Pelipatan `min(f,1-f)`, monomorfik tier, dan orientasi REF-minor konsisten untuk 1000G v5b. **Bloker baru:** `export_binary_matrix_npy` (`default=True`) memutasi data REAL (suntik mutasi palsu di vektor kosong, hapus mutasi `>w_max`, tanam spike-in tanpa label `SYNTHETIC`, tidak ekspor `REF`/`ALT`/`carrier_allele`); ditemukan **1 duplikat `POS` nyata (`22:43236421 G>A` & `G>T`)** di 1000G v5b yang bertabrakan karena skrip hanya menyimpan `POS`; inkonsistensi parser `scan_vcf` vs `minor_carriers`; tidak ada validasi `CHROM`/build/`FILTER`/alfabet basa/rentang AF/missingness. (Celah `dosage` & `CHROM` gnomAD merujuk `review_PR2c` & `review_maf_external_reference`.) |
| 6 | `fano_bound_check.py`, Teorema 1, & asumsi Mode B | **Skrip berjalan; model USANG & tidak selaras data WP1** | Output `python3 -I` sesuai rumusnya, namun skrip memakai Fano *typical-set* lama `1-(K+1)/H` (bukan Teorema 1 `1-B·H2(α)/H`) dan mencampuradukkan MAF haplotipe (`1/208`) dengan probabilitas carrier diploid (`1/104`). Angka dokumen `370–655` bit lebih tinggi dari batas atas independen data WP1 untuk EAS A1 (`305` bit) dan ALL A2 (`174` bit). Mode B memerlukan 6 asumsi eksplisit (independensi antar-pasien/kerabat, adaptivitas vs $\alpha$, non-kolusi klinisi, bebas side-channel guard, koreksi LD+carrier, dan kualifikasi counting bound). |
| 7 | Bug lain, path hard-coded, label REAL/SYNTHETIC | **SEJUMLAH TEMUAN PENTING** | Path hard-coded `maf_external_reference_check.py:250`; output `jaccard_bfv_singlekey.py:282` tanpa label `SYNTHETIC`/`REAL` & otomatis menulis `"REAL matrix"` pada input spike-in (baris 121); key JSON `"polymorphic_in_jpt"` salah untuk EAS/ALL (`vcf_jpt_filter_measure.py:132`); `fhe_genomic_sandbox.py:175` mencetak `"100.0% Exact Equivalence"` tanpa mengecek `discrepancies`; `tenseal` belum terpasang di Linux. |

---

## Pembahasan Rinci per Pertanyaan (1–7)

### 1. Ekuivalensi $J(\mathbf{q}, \mathbf{x}_i) \ge a/b \iff Z_i \ge 0$ & Kasus Tepi

**Verifikasi aljabar:**
Untuk $\mathbf{q}, \mathbf{x}_i \in \{0,1\}^L$, misalkan $u = |\mathbf{q}|$, $v = |\mathbf{x}_i|$, $c = \langle \mathbf{q}, \mathbf{x}_i \rangle$, dan $U = |\mathbf{q} \cup \mathbf{x}_i| = u + v - c$. Karena biner, $0 \le c \le \min(u, v) \implies U \ge \max(u, v)$. Dengan $|\mathbf{q}| \ge 1$ dan $b \in \mathbb{Z}^+$, berlaku $bU \ge b \ge 1 > 0$, sehingga:
$$\frac{c}{U} \ge \frac{a}{b} \iff bc \ge a(u + v - c) \iff (a + b)c - a(u + v) \ge 0 \iff Z_i \ge 0.$$

**Verifikasi kasus tepi (teori vs kode):**
- **Kosong ($u = v = 0 \implies U = 0$):** $J(\mathbf{0},\mathbf{0}) = 0/0$ tak terdefinisi, sedangkan $Z_i = 0 \implies \mathbb{I}(Z_i \ge 0) = 1$ (positif palsu).
  - `jaccard_edge_and_range_check.py:6-26`: diverifikasi ulang via `python3 -I` pada $2^{12} = 4.096$ pasangan ($L=6$) $\times$ 4 ambang (`1/2, 3/4, 1/3, 1/1`): 0 ketidakcocokan untuk $U > 0$, dan 1 kasus $U = 0$ selalu menghasilkan `Z_bit = 1`.
  - `jaccard_bfv_singlekey.py:129-132, 162-163`: menolak `norms < 1` atau `> w_max` pada seluruh baris `X`. Namun **baris 119** (`X = np.load(args.npy).astype(np.int64)`) tidak memvalidasi bahwa entri `X` hanya $\{0,1\}$; nilai selain $\{0,1\}$ merusak identitas $U = u + v - c$ secara diam-diam.
  - `scripts/sandbox/fhe_genomic_sandbox.py:64-65, 87-88`: `exact_rational_jaccard` mengembalikan `Fraction(0, 1)` untuk $u=0$ atau $v=0$ (menyembunyikan ketidakdefinisian $0/0$), sedangkan `evaluate_division_free_offset` mengembalikan `(0, -1, 0)` (sentinal `Z_i = -1` palsu, padahal bila $u \ge 1, v = 0$, nilai sejatinya $Z_i = -au$).
- **Disjoint ($c = 0, u + v \ge 1$):** $J = 0 < a/b$ (karena $a > 0$) dan $Z_i = -a(u+v) \le -a < 0 \implies \text{bit } 0$. Hanya dicek plaintext di `jaccard_bfv_singlekey.py:238` (`-6`), belum dicek terenkripsi pada batas ekstrem negatif.
- **Identik ($\mathbf{q} = \mathbf{x}_i, u = v = c \ge 1$):** $J = 1 \ge a/b$ (untuk $0 < a \le b$) dan $Z_i = (b-a)u \ge 0 \implies \text{bit } 1$ (termasuk saat $a = b \implies Z_i = 0$). Hanya dicek plaintext di `jaccard_bfv_singlekey.py:239` untuk $a/b = 1/2$, belum dicek untuk $a/b = 1/1$ atau terenkripsi pada batas ekstrem positif.
- **$J$ tepat $= a/b$ ($Z_i = 0$):** $Z_i = 0 \implies \text{bit } 1$. Di `jaccard_bfv_singlekey.py:240-247`, pasangan terenkripsi `|q|=3, |x|=3, c=2, a/b=1/2` menghasilkan `Z=0`, tetapi: (i) baris 246 (`zb_dec = int(zb.decrypt()[0])`) **tidak menerapkan *centered lift*** (jika ditambahkan uji batas $Z = -1$, baris ini akan salah menghasilkan bit 1 karena `1032192 >= 0`!); (ii) semua bit `1` berada di indeks `0..3` (chunk 0 saja), sehingga pada $L = 8192$ tidak menguji penjumlahan lintas 2 ciphertext.
- **$a/b$ tidak tereduksi ($ka_0 / kb_0, k > 1$):** Tanda $Z_i$ tetap identik ($k Z_0 \ge 0 \iff Z_0 \ge 0$), tetapi $|Z_i|$ membesar $k\times$, memicu *wrap-around*. `jaccard_bfv_singlekey.py:55-65` menolak dengan benar (`Fraction(a, b).denominator != b` dan `0 < a <= b`). Sebaliknya, `scripts/sandbox/fhe_genomic_sandbox.py:71-105` **sama sekali tidak memeriksa** $a > 0$, $a \le b$, maupun $\gcd(a,b) = 1$ (jika `threshold_a=0`, $Z_i = b \cdot c \ge 0$ selalu bernilai 1!).

### 2. Guard 2, Komentar/Assert Lama, & *Centered Lift*

Syarat benar (`CLAUDE.md` §3A; diperiksa mandiri juga di `review_PR2c_v1_2026-11-24.md` §Guard 2): untuk $|\mathbf{q}|, |\mathbf{x}_i| \le w$, $0 < a \le b$ tereduksi, dan $t$ ganjil:
$$-a \min(2w, L) \le Z_i \le (b - a)\min(w, L) \implies \text{syarat cukup: } \max(2aw, (b-a)w) \le \frac{t-1}{2}.$$
Contoh penyangkal yang terverifikasi secara numerik:
- Untuk $t = 1.032.193$ ($(t-1)/2 = 516.096$) dan $w = 500$: $a/b = 1/1034 \implies Z_{\max} = 516.500 > 516.096$; $a/b = 517/518 \implies Z_{\min} = -517.000 < -516.096$. Pada vektor padat $L = 8192$: $a/b = 64/65 \implies Z_{\min} = -524.288 < -516.096$.
- Untuk $t = 65.537$ ($(t-1)/2 = 32.768$) dan $w = 500$: $a/b = 1/67 \implies Z_{\max} = 33.000 > 32.768$; $a/b = 33/34 \implies Z_{\min} = -33.000 < -32.768$.

**Audit kode terhadap Guard 2:**
1. **`experiments/scripts/jaccard_bfv_singlekey.py`:**
   - Menegakkan `w_max` (Guard 1, baris 129–132, 162–163), tetapi **TIDAK menegakkan Guard 2 proaktif** `max(2*a*w_max, (b-a)*w_max) <= t_half` sebelum enkripsi/evaluasi! Baris 210–211 hanya menghitung `guard2_violations` secara *post-hoc* pada `abs(z_true) > t_half` dari pasangan uji yang kebetulan muncul.
   - `PLAIN_MODULUS = 1032193` di-hardcode di baris 36 — belum ada CLI `--plain-modulus` untuk menguji $t = 65537$ sesuai WP4, dan tidak ada validasi $t$ ganjil prima NTT.
2. **`experiments/scripts/jaccard_edge_and_range_check.py`:**
   - **Baris 38 (rumus salah / terlalu longgar):** mencetak `|Z| <= (p+q)*50 + 2*p*50; contoh p/q=9/10 -> 1850`. Rumus naif `(3p+q)w` mengabaikan fakta bahwa kedua suku berlawanan tanda; batas ketat sebenarnya adalah $\max(2p, q-p)w = \max(18, 1)\cdot 50 = 900$ (tepat setengahnya).
   - **Baris 30–37:** menggunakan notasi `p/q` (melanggar `CLAUDE.md` §3A) dan hanya menguji 5 ambang kecil sehingga seluruh kolom `aman t=1032193` bernilai `True` (tidak menyertakan kasus batas gagal seperti `64/65` pada $L=8192$ atau `1/1034` pada $w=500$). Baris 36 memakai `t // 2` yang kebetulan sama dengan `(t-1)//2` hanya untuk $t$ ganjil.
3. **`scripts/sandbox/fhe_genomic_sandbox.py`:**
   - **Baris 76–77 (klaim lama yang sudah terbantahkan):** docstring masih menulis `"checks |Z_i| < plain_modulus // 2 (guaranteed for t = 1,032,193 across all L <= 8,192, and for t = 65,537 when |q|, |x_i| <= w_max)"`. Kedua klaim salah (lihat penyangkal di atas), dan tanda `<` di docstring bertentangan dengan `<=` di baris 100 (`assert -half_t <= Z_i <= half_t`). Selain itu, `assert` akan hilang jika dijalankan dengan `python3 -O`, dan tidak ada pengecekan proaktif terhadap `w_max`.
4. **Catatan sinkronisasi skill (di luar 7 skrip, dicatat sebagai rujukan):** `.agents/skills/fhe-genomic-protocol/SKILL.md:22` (dan salinannya di `.claude/skills/`) juga masih memuat klaim lama `t = 1032193 ... prevents modular wrap-around even on dense vectors ... whereas t = 65537 is safe only under w_max = 500`.
5. ***Centered lift* (decode bertanda):**
   - Di `jaccard_bfv_singlekey.py:133, 200-201, 207-208`: `t_half = (PLAIN_MODULUS - 1) // 2`; `if zd > t_half: zd -= PLAIN_MODULUS`. Untuk $t$ ganjil, rumus ini benar baik ketika TenSEAL mengembalikan residu tak bertanda $[0, t-1]$ maupun jika sudah bertanda $[-(t-1)/2, (t-1)/2]$ (dan di JSON `L4096`/`L8192`, `Z_range_observed = [-279, 7]` dengan `Z_mismatches = 0` mengonfirmasi hasil dekode negatif cocok). Namun: (a) baris 246 lupa menerapkannya; (b) lebih aman menuliskannya sebagai fungsi pembantu `center_lift(v, t)` dengan normalisasi `v = int(v) % t; return v - t if v > (t - 1) // 2 else v` dan menegaskan `t % 2 == 1`.

### 3. Rotasi/Slot TenSEAL, Row-Swap, Depth 1, & Parameter Keamanan

- **Mekanisme aktual di `jaccard_bfv_singlekey.py:40-52`:**
  - Dalam BFV `BatchEncoder` Microsoft SEAL dengan $n = 8192$, slot tersusun sebagai matriks $2 \times 4096$.
  - Untuk **$L = 4096$:** 1 ciphertext (`422,4 KB`), menempati baris pertama ($4096$ slot). `BFVVector.dot()` menjalankan 1 perkalian `ct × ct` + relinearisasi (depth 1) lalu pohon penjumlahan $\log_2(4096) = 12$ rotasi siklik di dalam baris (*SEAL `rotate_rows`* / rotasi kolom logis), tanpa *row-swap*.
  - Untuk **$L = 8192$:** `BFVVector.dot()` di TenSEAL **tidak mengimplementasikan *row-swap*** (`rotate_columns` di SEAL) dan gagal dengan `ValueError: step count too large` bila panjang vektor $> n/2 = 4096$. Oleh karena itu, `enc_vec` (baris 45) memecah vektor menjadi **2 ciphertext × 4096 slot** (`844,6 KB`), dan `dot_chunks` (baris 48–52) menjalankan **2 kali `dot()` terpisah** ($2 \times 12 = 24$ rotasi, $2$ perkalian `ct × ct`, **0 *row-swap***), lalu menjumlahkan hasilnya. Ini tercermin langsung di JSON: `L=4096` `dot` median `48,55 ms` vs `L=8192` `97,32 ms` ($\approx 2,00\times$).
  - *Catatan optimasi:* Bahkan dengan 2 chunk, melakukan perkalian elemen per chunk + penjumlahan dua ciphertext produk *sebelum* 1 kali reduksi `sum` hanya memerlukan **12 rotasi** (bukan 24), menghemat hampir separuh biaya komputasi $L=8192$ jika tetap memakai TenSEAL 2 ciphertext.
- **Kesesuaian klaim "12 rotasi kolom + 1 row-swap, depth 1":**
  - **Depth 1:** **SESUAI.** Hanya ada 1 perkalian `ct × ct` (di `dot`); baris 190 `ip_ct * (a + b) - norm_sum_ct * a` hanya perkalian skalar plaintext dan pengurangan ciphertext. (Meski depth tetap 1, perkalian skalar oleh $a+b$ tetap memperbesar *noise* secara linear terhadap $a+b$, sehingga *noise budget* harus diverifikasi terutama untuk $a,b$ besar dan $t = 1032193$ 20-bit.)
  - **12 rotasi kolom + 1 row-swap:** **TIDAK SESUAI dengan kode TenSEAL saat ini.** Skrip sendiri sudah jujur menuliskan `caveat` (baris 276–277) dan `jaccard_bfv_singlekey_results_2026-10-26.md:32`, tetapi dokumen kanonik (`CLAUDE.md` §3C:68, `SKILL.md:27`, `SLR_dan_Roadmap_PhD_3Tahun.md:161`) masih menuliskan desain 1-ciphertext 12+1 tanpa membedakan bahwa prototipe TenSEAL yang ada memakai 2 ciphertext. Sebelum WP4/C1: pilih tegas apakah C1 melaporkan 2 ciphertext di TenSEAL (jujur, tanpa klaim *row-swap*) **atau** mengimplementasikan 1 ciphertext + `rotate_columns` via `tenseal.sealapi` / SEAL / OpenFHE / Lattigo.
- **Catatan arsitektur slot untuk J1 (kebocoran slot non-nol):**
  - Pohon penjumlahan rotasi siklik menduplikasi $\langle \mathbf{q}, \mathbf{x}_i \rangle$ ke seluruh 4096 slot baris 0, sedangkan `ct_q_norm` dan `ct_db_norm` (baris 155, 166) dienkripsi sebagai vektor panjang 1 (hanya slot 0 terisi; slot 1..4095 nol). Maka pada ciphertext `Z_i`, slot 0 berisi $(a+b)\langle \mathbf{q},\mathbf{x}_i\rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$, sedangkan slot 1..4095 berpotensi masih berisi **$(a+b)\langle \mathbf{q},\mathbf{x}_i\rangle$ mentah**. Di C1 single-key ini tidak melampaui model ancaman (pemegang kunci memang melihat $Z_i$), tetapi di **J1 (Enc2Share)** wajib me-mask slot selain slot 0 atau melakukan `Enc2Share` hanya pada slot 0 agar irisan mentah tidak bocor!
- **Parameter keamanan $(n, q_{\text{mod}}, t) \ge 128$ bit:**
  - $n = 8192$; verifikasi langsung menunjukkan $t = 1032193$ (20 bit) dan $t = 65537$ (17 bit) keduanya prima dan memenuhi $t \equiv 1 \pmod{2n = 16384}$ (valid untuk NTT `BatchEncoder`).
  - `jaccard_bfv_singlekey.py:137` tidak mengoper `coeff_mod_bit_sizes`; secara bawaan TenSEAL mendelegasikan ke Microsoft SEAL `CoeffModulus::BFVDefault(8192)` dengan `sec_level_type::tc128` ($\log_2 q_{\text{mod}} \le 218$ bit sesuai standar HomomorphicEncryption.org 128-bit klasik).
  - **Celah verifikasi:** JSON hasil tidak mencatat `coeff_modulus` aktual, total $\log_2 q_{\text{mod}}$, `sec_level`, maupun `invariant_noise_budget` tersisa; dan baris 139–142 memakai `try: ctx.generate_relin_keys() except Exception: pass` yang berpotensi membungkam kegagalan kunci relinearisasi.

### 4. Harness Uji, Pembandingan Plaintext, & Timer (`jaccard_bfv_singlekey.py`)

- **Dekripsi khusus uji:** Baris 194–195 (`ip_ct.decrypt()[0]`, `z.decrypt()[0]`) dan 246 (`zb.decrypt()[0]`) jelas ditandai `# TEST ONLY` dan disertai `caveat` (baris 10–12, 275). Dalam lingkup C1 single-key, pemegang kunci memang melihat $Z_i$ (sah sepanjang C1 tidak mengklaim privasi output, sesuai `CLAUDE.md` §7 2026-11-12/15). Perhatikan bahwa harness juga mendekripsi `ip_ct` ($\langle \mathbf{q}, \mathbf{x}_i \rangle$) hanya untuk validasi perantara.
- **Kebenaran pembandingan plaintext:**
  - `ip_true` (baris 185), `z_true` (baris 209), dan `bit_ref` via `Fraction` (baris 216–217) dihitung dari array plaintext `X`, terpisah dari jalur ciphertext `ct_db`/`ct_q` — **bukan membandingkan dengan dirinya sendiri**.
  - Reproduksi independen atas `make_synthetic(104, L, 2026)` mengonfirmasi angka `active_variants_min_median_max = [5, 26, 55]` dan `Z_range_observed = [-279, 7]` pada kedua JSON (`L=4096` dan `L=8192`).
  - **Celah pembandingan:** (i) karena `jaccard_exact` menghitung `union = nq + nx - ip` (bukan operasi himpunan `q & x` / `q | x`) dan `X` tidak divalidasi biner $\{0,1\}$, input non-biner akan menghasilkan **0 mismatch palsu**; (ii) data uji sintetis tidak pernah menyentuh `Z = 0` (`pairs_with_Z_equal_0 = 0`) maupun nilai mendekati $\pm (t-1)/2$.
- **Audit pengukuran timer & ukuran (TEMUAN PENTING):**
  - `keygen_incl_galois_s` (baris 136–143): 1 kali pengukuran tanpa *warmup* (di JSON: `0,729 s` pada L4096 vs `0,267 s` pada L8192 — variasi $2,7\times$ akibat jitter sandbox cloud).
  - `encrypt_patient_vector+norm_ms` (baris 153–156) & `encrypt_query_vector+norm_ms` (baris 164–167): mengukur enkripsi `enc_vec` **plus** `ts.bfv_vector(ctx, [int(norms[i])])` (serta konversi `X[i].tolist()`), tidak termasuk `X.sum(axis=1)`. Anomali jitter terlihat jelas di JSON: median L8192 (3 ciphertext: `9,18 ms`) lebih cepat daripada L4096 (2 ciphertext: `11,13 ms`).
  - **`ciphertext_size_KB_per_vector` (baris 157) — UNDERCOUNTING SIGNIFIKAN:** hanya menjumlahkan `ct_db[db_idx[0]]` (`422,4 KB` untuk L4096; `844,6 KB` untuk L8192) dan **tidak menyertakan `ct_db_norm[i]`** yang juga merupakan 1 ciphertext penuh (~422 KB lagi per pasien dan per kueri!). Ukuran penyimpanan/transfer aktual per pasien di kode ini adalah `n_ct_per_vec + 1` ciphertext ($\approx 845$ KB untuk L4096, $\approx 1.267$ KB untuk L8192).
  - **`affine_Z_per_threshold_ms` (baris 186–191) — AMORTISASI SEMU:** `norm_sum_ct = ct_q_norm[qi] + ct_db_norm[i]` dihitung sekali lalu dibagi `len(thresholds) = 3`. Untuk kueri klinis nyata dengan 1 ambang $\tau$, waktu evaluasi $Z_i$ sedikit lebih tinggi daripada angka teramortisasi ini.
  - **`decrypt_test_only_per_pair_ms` (baris 193–196) — OVERCOUNTING $4\times$:** mengukur `1 × ip_ct.decrypt()` **plus** `3 × z.decrypt()` (4 dekripsi total) tanpa dibagi, namun dilaporkan dengan nama `"per_pair_ms"` (`3,98–4,09 ms`). Jika dikutip sebagai waktu dekripsi 1 ciphertext $Z_i$ per pasangan, angka itu meleset $\approx 4\times$.

### 5. Parser VCF & Filter MAF (Calon Dasar WP1b; Terkait Q10/Q13 @avip)

> Celah yang **sudah dilaporkan sebelumnya** dan dirujuk di sini tanpa mengulang panjang lebar:
> - `review_PR2c_v1_2026-11-24.md` (PENTING 3, KRITIS 1, PENTING 1): *fast/slow path* `dosage()` di `maf_validation_check.py` tidak memvalidasi `FORMAT`, separator `|`/`/`, maupun alfabet basa; pelipatan filter & orientasi REF-minor harus dinyatakan eksplisit.
> - `review_maf_external_reference_v1_2026-11-24.md` (KRITIS 1, MINOR): `maf_external_reference_check.py` tidak memvalidasi `CHROM`/build, penimpaan duplikat `POS:REF:ALT`, dan pewarisan `dosage()`.

**Matriks audit 9 kriteria lintas 3 skrip (`vcf_jpt_filter_measure.py` [VFM], `maf_validation_check.py` [MVC], `maf_external_reference_check.py` [MER]):**

| Kriteria | Status pada 1000G chr22 v5b (terverifikasi) | Status kode (VFM / MVC / MER) | Risiko jika dipakai di WP1b |
|---|---|---|---|
| **Biallelic SNP** | `1.055.454` SNP lolos; `0` non-ACGT; `0` non-PASS; `4.063` multialelik koma dibuang; **1 situs multialelik terpecah (2 baris) lolos** | VFM:149 & MVC:154 cek `len==1`, `alt!="."`, `"," not in alt`; MER:70 hanya `len==1`. **Tidak ada cek `{A,C,G,T}`, `ref!=alt`, maupun `FILTER==PASS` pada 1000G.** | Tinggi pada VCF selain 1000G v5b (spanning deletion `*`, `N`, non-PASS); situs *split multiallelic* lolos. |
| **Ploidi** | 1000G chr22: 100% diploid (`GT` saja) | **VFM:116 vs 155–156 inkonsisten:** `scan_vcf` pakai `.count("1")`, `minor_carriers` pakai `(g[0], g[2])` — pada poliploid `0/0/1`, `scan_vcf` memberi `alt_ac=1, an=3` sedangkan `minor_carriers` memberi `car=[], mac=0, an=2`! Alel multi-digit `10\|0` memberi carrier palsu. MVC:104–120 tandai non-diploid `bad=-1`. | Kritis jika menyentuh chrX/Y atau VCF non-diploid; parser VFM tidak boleh dipakai ulang untuk WP1b. |
| **Missing `.`** | 1000G chr22: `0` panggilan missing/nonstandar | **VFM vs MVC beda pada missing parsial (`0/.`, `./1`):** VFM hitung 1 alel (`an+=1`, carrier bila alel terpanggil = minor), MVC buang seluruh genotipe (`dos=-1`, `an+=0`). Tidak ada ambang *missingness/call-rate*; missing dikodekan `0`. | Sedang–Tinggi pada VCF ber-missing (distorsi Jaccard dan beda pool antara dua parser). |
| **Phased / unphased** | 1000G chr22: `0\|0`, `0\|1`, `1\|0`, `1\|1` | VFM:116 & MVC:106,116 menerima `\|` dan `/`, **tetapi juga menerima karakter tengah sembarang** (`0X1`, `0:0` lolos `bad=0` pada tes in-memory!). | Tinggi bila `FORMAT` bukan `GT` pertama atau data korup (Q10 @avip). |
| **Pelipatan `min(f,1-f)`** | Diterapkan konsisten di ketiganya | VFM:162,179; MVC:243,251; MER:107,157 benar untuk $f \in [0,1]$. **Tidak ada validasi $0 \le f \le 1$** (nilai korup $<0$ atau $>1$ lolos `<0.01`). Nama label A1/A2 di VFM:47–48 masih belum mencerminkan pelipatan. | Sedang (validasi rentang AF mudah ditambahkan). |
| **Monomorfik di tier** | Dibuang konsisten (`155.475` JPT, `304.669` EAS, `1.051.673` ALL) | VFM:157, MVC:241, MER:205 benar (`0 < ac < an`). | **Implikasi WP1b:** lokus ClinVar P/LP yang `ac=0` di JPT/EAS otomatis dibuang jika memakai filter ini mentah-mentah → panel $L$ harus menyisakan slot terdedikasi untuk lokus spike-in (G-b/G-m). |
| **Orientasi carrier (REF minor)** | Nyata di data: JPT A1 `228`, EAS A1 `1.527`, ALL A2 `525` lokus REF-minor (2 lokus ALL A1 berbeda dari minor tier) | VFM:161,180 & MVC:253,365 & MER:209 menangani dengan benar saat menghitung bobot. **VFM:266–271 TIDAK mengekspor `carrier_allele`/`REF`/`ALT` ke `.npy`!** | **KRITIS untuk WP1b/WP4:** tanpa tabel metadata `(CHROM, POS, REF, ALT, carrier_allele)` per kolom $j$, kueri baru tidak dapat dikodekan dengan orientasi sama pada lokus REF-minor! |
| **CHROM / build** | Header 1000G v5b: `b37`/`hs37d5`, seluruh `1.103.547` baris ber-`CHROM=22` (terverifikasi) | **Ketiganya tidak memvalidasi `CHROM` maupun build (`##reference`/`##contig`)** pada VCF 1000G (untuk gnomAD di MER, rujuk `review_maf_external_reference` KRITIS 1 / Q13). VFM:75–97 (`read_clinvar_pathogenic_positions`) tidak cek build ClinVar dan memakai filter substring terlalu longgar (`"Pathogenic" in info`). | **KRITIS untuk WP1b:** salah build GRCh37 vs GRCh38 saat menggabungkan 1000G + ClinVar tidak akan terdeteksi. |
| **Duplikat POS** | **Ditemukan 1 pasangan nyata di 1000G v5b:** `22:43236421 G>A` (`EAS_AF=0.001`) & `22:43236421 G>T` (`EAS_AF=0.002`); duplikat `CHROM:POS:REF:ALT = 0` | **VFM:170,183,225,231,268 hanya menyimpan `pos` (int)!** Kedua alel di `43236421` bertabrakan dan pencocokan ClinVar berbasis `POS` saja bisa salah alel. MVC:287 hanya mengecek duplikat `POS:REF:ALT` (tidak melaporkan duplikat `POS`). | **KRITIS untuk WP1b:** kunci varian wajib 4-tupel `(CHROM, POS, REF, ALT)` di seluruh pipeline, dan putuskan kebijakan situs *split multiallelic*. |

**Temuan KRITIS khusus `vcf_jpt_filter_measure.py:212-272, 330-332` (`export_binary_matrix_npy`):**
- Flag `--export-npy` bernilai **`default=True`**! Jika dijalankan tanpa `--no-export-npy`, fungsi ini:
  1. Menanam signature `k_sig=20` ke `n_cases=15` pasien dan menyimpannya sebagai `matrix_{pop}_{filter_key}_L{L}.npy` **tanpa label `SYNTHETIC`**;
  2. **Memalsukan data REAL** pada baris 254–263: untuk pasien kosong (`row_weights[i] == 0`), **menyuntikkan 1 mutasi acak `X[i, pick] = 1`** (bahkan bisa mengenai kolom padding `position = 0` bila `SHORTFALL`!), dan untuk pasien `> w_max`, **menghapus mutasi nyata secara acak `X[i, drop] = 0`** — bertentangan langsung dengan keputusan G-d / Guard 1 (buang rekam kosong, jangan palsukan genotipe!).

### 6. `fano_bound_check.py`, Pencocokan Teorema 1, & Asumsi Mode B

**Hasil eksekusi `python3 -I experiments/scripts/fano_bound_check.py`:** berjalan sukses (`exit 0`). Cuplikan kunci:
- $H_2(0.01) = 0.0808$, $H_2(1/208) = 0.0439$, $H_2(0.001) = 0.0114$.
- $L = 8192, K = 20$: $p = 0.01 \implies H = 661.9\text{ bit}$, `A = 96.8%`, `B = 7.8%`; $p = 1/208 \implies H = 360.0\text{ bit}$, `A = 94.2%`, `B = 4.1%`; $p = 0.001 \implies H = 93.5\text{ bit}$, `A = 77.5%`, `B = 0.9%`.
- $L = 100.000, h = 0.25, K = 500 \implies 1 - 501/25000 = 98.0\%$ (dan skrip sendiri mencatat $h = 0.25$ setara $p \approx 0.0415$, **bukan** $\text{MAF} < 1\%$).

**Pencocokan dengan Teorema 1 di `CLAUDE.md` §3D (baris 80–85) & `SLR_dan_Roadmap_PhD_3Tahun.md` §3.3 (baris 119–131):**
- Merujuk `review_LR1_LR2_novelty_v1_2026-11-15.md` F05 (tidak diulang): Teorema 1 hanya *counting bound* $I(\mathbf{X}_i; \mathbf{b}_{1:B}) \le B$ dan bukan jaminan anti-reidentifikasi atau kebal LD; angka `94,6%–99,2%` harus dihapus sebagai jaminan.
- **Ketidakcocokan antara skrip, dokumen, dan data REAL WP1:**
  1. **Rumus berbeda:** `fano_bound_check.py:23` menghitung Fano *typical-set* lama `A = 1 - (K+1)/H`, sedangkan dokumen menghitung `1 - B·H2(α)/H` (tanpa `+1`). Karena itu untuk $p = 0.01, L = 8192, K = 20$, `A = 96.83%`, sementara dokumen menghitung dari pembulatan $\bar{h} \in [0.045, 0.08] \implies H \in [370, 655]$ sehingga $1 - 20/370 = 94.59\%$ hingga $1 - 20/655 = 96.95\%$ (dan dengan $\alpha = 0.02, H_2(0.02) = 0.1414$: $1 - 20 \times 0.1414/370 = 99.24\%$).
  2. **Konflasi MAF haplotipe vs probabilitas *carrier* diploid (`fano_bound_check.py:15, 19`):** Vektor $\mathbf{X}_i \in \{0,1\}^L$ adalah status **carrier diploid** (`0/1` atau `1/1`). Untuk singleton di JPT ($N=104$ orang / $208$ haplotipe), probabilitas *carrier* adalah $1/104 \approx 0.0096$ ($H_2 = 0.0782$ bit, $H_{\text{ind}}(8192) = 640.9$ bit), **bukan** $1/208 \approx 0.0048$ ($H_2 = 0.0439$ bit, $H = 360.0$ bit). Secara umum di bawah HWE, $p_{\text{carrier}} = 2f - f^2 \approx 2f$.
  3. **Ketidakcocokan dengan densitas WP1 REAL ($L = 8192$, repeat 0):** Menggunakan rata-rata empiris $\hat{p}_{\text{carrier}} = \text{mean}(|\mathbf{x}_i|)/8192$ (masih *upper bound* karena mengabaikan LD dan variasi antar-lokus):
     - JPT A1 ($\text{mean} = 124.94$): $\hat{p} = 0.01525 \implies H_{\text{ind}} = 932.9$ bit ($1 - 20/H = 97.9\%$).
     - **EAS A1 ($\text{mean} = 32.39$):** $\hat{p} = 0.00395 \implies H_{\text{ind}} = 305.2$ bit (**lebih kecil dari `370` bit di dokumen**, sebelum pengurangan LD!).
     - **ALL A2 ($\text{mean} = 16.76$):** $\hat{p} = 0.00205 \implies H_{\text{ind}} = 173.9$ bit (**kurang dari setengah `370` bit di dokumen**, dan dengan LD akan lebih rendah lagi: $1 - 20/173.9 = 88.5\%$ sebelum LD!).
  4. **Rezim 2 ($L=100.000, \bar{h}_{\text{LD}}=0.25$):** seperti sudah ditunjukkan oleh `fano_bound_check.py:28`, $\bar{h} = 0.25$ bit/SNP bersesuaian dengan $p_{\text{carrier}} \approx 4.15\%$ (varian umum, bukan langka $\text{MAF} < 1\%$), padahal dokumen kanonik masih mempertahankannya sebagai "Rezim 2" tanpa menandai bahwa itu bukan rezim varian langka.

**Mode B — Asumsi independensi & syarat formal yang WAJIB dinyatakan eksplisit (untuk J1):**
Pada Mode B, $B$ kueri merilis matriks bit $\mathbf{B}_{1:B} \in \{0,1\}^{N \times B}$ ($N \cdot B$ bit total). Agar batas $I(\mathbf{X}_i; \mathcal{T}_{1:B} \mid S) \le B$ berlaku terhadap seluruh transkrip $\mathcal{T}_{1:B}$ yang diamati penyerang dengan pengetahuan samping $S$, **enam syarat berikut wajib dinyatakan eksplisit:**
1. **Independensi antar-pasien bersyarat pada $S$ ($\mathbf{X}_i \perp\!\!\!\perp \mathbf{X}_{-i} \mid S$):** Tidak ada kerabat biologis, kembar, atau struktur populasi tak-terkondisi di antara $N$ pasien dalam basis data. Bila ada kerabat $\mathbf{X}_j$, bit $\mathbf{b}_{j,1:B}$ membocorkan informasi tambahan tentang $\mathbf{X}_i$, sehingga batas $B$ bit gugur.
2. **Pembedaan kueri adaptif vs faktor $H_2(\alpha)$:** Batas $I(\mathbf{X}_i; \mathbf{b}_{i,1:B} \mid S) \le B$ (1 bit/kueri) tetap berlaku untuk kueri adaptif lewat aturan rantai (asalkan $\mathbf{X}_i \perp\!\!\!\perp \mathbf{X}_{-i} \mid S$ dan tidak ada bocoran luar), **tetapi** faktor ketat $B \cdot H_2(\alpha)$ dengan $\alpha \ll 0.5$ **tidak berlaku** terhadap penyerang adaptif/strategis yang dapat memilih kueri batas dengan $H(b_{i,k} \mid \text{hist}) \approx 1$ bit.
3. **Cakupan akuntansi budget (non-kolusi klinisi & per pasangan $(\mathbf{q}_k, \tau_k)$):** Mengubah $\tau = a/b$ pada $\mathbf{q}$ yang sama wajib menghabiskan 1 kuota budget; jika $C$ klinisi berkolusi, kebocoran efektifnya $C \cdot B$ bit kecuali budget ditegakkan secara global per pasien/basis data.
4. **Ketiadaan kebocoran guard/abort dan pemisahan metadata Mode B:** Penolakan Guard 1/2 tidak boleh bergantung pada $\mathbf{X}_i$; metadata indeks pasien $i$, rumah sakit $H_m$, volume hasil, dan *cross-query linkability* pada pasien $i$ berada **di luar** batas $B$ bit.
5. **Batas bawah entropi sejati (bukan jumlah entropi marginal):** Karena $H(\mathbf{X}_i \mid S) \le \sum_{j=1}^L H(X_{i,j} \mid S)$ (akibat LD dan pengetahuan samping $S$), penyebut yang diperoleh dengan menjumlahkan entropi marginal (terlebih dari MAF haplotipe) adalah *upper bound*, sehingga memakainya sebagai penyebut melebih-lebihkan rasio tersisa.
6. **Batas interpretasi *counting bound*:** Rasio entropi tersisa tinggi tidak mencegah kebocoran lokus tunggal tertentu (*targeted single-locus probe* bila tidak ada $w_{\min}, \tau_{\min}$).

### 7. Bug Lain, Asumsi Tersembunyi, Path Hard-Coded, & Label REAL/SYNTHETIC

Dirangkum langsung dalam daftar temuan berjenjang di bawah agar tidak berulang.

---

## Daftar Temuan (KRITIS / PENTING / MINOR)

### KRITIS

- **K1 — `export_binary_matrix_npy` di `vcf_jpt_filter_measure.py` memalsukan data REAL dan aktif secara default**
  - **Lokasi:** `experiments/scripts/vcf_jpt_filter_measure.py:212-272, 330-332`.
  - **Bukti:** `--export-npy` memiliki `default=True`. Fungsi tersebut menanam 15 kasus sintetis ($k=20$) ke dalam `matrix_{pop}_{filter_key}_L{L}.npy` tanpa label `SYNTHETIC`, menyuntikkan 1 mutasi palsu acak (`X[i, pick] = 1`, baris 254–258, bahkan dapat memilih indeks padding `position=0` saat `SHORTFALL`) untuk setiap vektor kosong, menghapus mutasi nyata secara acak bila `|x_i| > w_max` (baris 259–263), dan **tidak menyimpan `CHROM, POS, REF, ALT, carrier_allele`** (hanya `positions` integer).
  - **Usulan:** Jangan pakai `export_binary_matrix_npy` untuk WP1b. Buat skrip WP1b baru yang memisahkan ekstraksi matriks latar REAL murni (tanpa mutasi/spike-in, membuang rekam kosong secara eksplisit sesuai G-d dan mencatat ID pasien yang dibuang, menyimpan metadata lengkap `(CHROM, POS, REF, ALT, carrier_allele)` dalam TSV/JSON/NPZ) dari tahap spike-in S1 (berlabel `SYNTHETIC`).

- **K2 — Tidak ada penegakan Guard 2 proaktif dan tidak ada `--plain-modulus` di `jaccard_bfv_singlekey.py`**
  - **Lokasi:** `experiments/scripts/jaccard_bfv_singlekey.py:36, 117, 133, 210-211`.
  - **Bukti:** `PLAIN_MODULUS = 1032193` di-hardcode (WP4 mensyaratkan $t \in \{65537, 1032193\}$). Tidak ada validasi sebelum evaluasi bahwa setiap $(a,b)$ memenuhi $\max(2a w_{\max}, (b-a)w_{\max}) \le (t-1)/2$ (atau dengan $\min(2w_{\max}, L)$). Baris 210 hanya menghitung `guard2_violations` *post-hoc* dari pasangan uji yang kebetulan dievaluasi.
  - **Usulan:** Tambahkan `--plain-modulus` dengan validasi $t$ ganjil prima NTT ($t \equiv 1 \pmod{2n}$); tolak sejak awal (*fail-fast*) setiap $(a,b)$ yang melanggar $\max(a \min(2w_{\max}, L), (b-a)w_{\max}) \le (t-1)/2$.

- **K3 — Duplikat `POS` nyata di 1000G chr22 v5b (`22:43236421 G>A` & `G>T`) bertabrakan di `vcf_jpt_filter_measure.py` dan tidak ada validasi CHROM/build/REF/ALT**
  - **Lokasi:** `experiments/scripts/vcf_jpt_filter_measure.py:75-97, 146-184, 225, 231, 268`; `experiments/scripts/maf_validation_check.py:151-163, 287`; `experiments/scripts/maf_external_reference_check.py:55-93, 130` (rujuk `review_maf_external_reference` KRITIS 1).
  - **Bukti:** Pemindaian langsung VCF v5b menemukan 2 record bialelik pada `POS=43236421` (`G>A`, `EAS_AF=0.001` dan `G>T`, `EAS_AF=0.002`), keduanya `PASS` dan lolos filter EAS/ALL. `vcf_jpt_filter_measure.py` membuang `CHROM`, `REF`, `ALT` dan mencocokkan ClinVar hanya via `POS` + substring longgar `"Pathogenic" in info`. Tidak satu pun dari 3 skrip memvalidasi `CHROM` maupun build (`##reference`/`##contig`) pada VCF 1000G.
  - **Usulan:** Gunakan kunci 4-tupel `(CHROM, POS, REF, ALT)` di seluruh WP1b; validasi `CHROM`, header build/assembly (GRCh37/b37), `FILTER == PASS`, alfabet basa `{A,C,G,T}` (`ref != alt`); tetapkan kebijakan eksplisit atas situs *split multiallelic* (mis. buang semua `POS` yang memiliki $>1$ record ALT di VCF agar murni bialelik secara biologis, atau dokumentasikan bahwa 1 situs split dibuang/dipertahankan dengan kunci 4-tupel); pakai parser ClinVar ketat (`CLNSIG` istilah pertama + kecocokan `(CHROM, POS, REF, ALT)`).

- **K4 — Klaim "1 ciphertext, 12 rotasi kolom + 1 row-swap" pada $L=8192$ tidak sesuai implementasi TenSEAL, dan `tenseal` belum terpasang di Linux**
  - **Lokasi:** `experiments/scripts/jaccard_bfv_singlekey.py:40-52, 276-277`; `experiments/results/jaccard_bfv_singlekey_L8192.json:4,14,18`; `CLAUDE.md` §3C:68; `SKILL.md:27`.
  - **Bukti:** Di TenSEAL, $L=8192$ dipecah menjadi 2 ciphertext × 4096 slot (24 rotasi kolom, 0 *row-swap*, ukuran & waktu `dot` $2\times$ lipat). Di mesin Linux target, `import tenseal` gagal (`ModuleNotFoundError`).
  - **Usulan:** Sebelum WP4, putuskan tegas: (Opsi A) tetap TenSEAL 2 ciphertext di C1 — maka hapus/kualifikasi klaim "1 ciphertext, 12+1 row-swap" untuk C1 dan optimalkan `dot_chunks` agar menjumlahkan 2 produk sebelum 1 kali `sum` (12 rotasi, bukan 24); atau (Opsi B) implementasikan 1 ciphertext + `rotate_columns` lewat `tenseal.sealapi` / SEAL / OpenFHE / Lattigo. Siapkan lingkungan library FHE di Linux dan uji dulu.

### PENTING

- **P1 — Pelaporan biaya/timer tidak akurat di `jaccard_bfv_singlekey.py` (ukuran ciphertext norma terlewat, timer dekripsi $4\times$, amortisasi affine, tanpa warmup/hardware)**
  - **Lokasi:** `experiments/scripts/jaccard_bfv_singlekey.py:136-143, 153-167, 186-196, 266-272`.
  - **Bukti:** (a) `ct_size_kb` tidak menghitung `ct_db_norm[i]` (+~422 KB per pasien/kueri); (b) `decrypt_test_only_per_pair_ms` mengukur `1 + len(thresholds) = 4` dekripsi per pasangan tanpa dibagi; (c) `affine_Z_per_threshold_ms` membagi penjumlahan `norm_sum_ct` ke 3 ambang; (d) tidak ada *warmup* atau catatan CPU/OS/thread (di JSON, enkripsi 3 ct pada L8192 `9,18 ms` lebih cepat dari 2 ct pada L4096 `11,13 ms`, keygen `0,729 s` vs `0,267 s`).
  - **Usulan:** Pisahkan dan ukur bersih: `ct_vec_kb`, `ct_norm_kb`, `ct_total_per_patient_kb`; ukur `affine_single_threshold_ms` (tanpa amortisasi lintas ambang) dan `decrypt_single_Z_ms` (hanya 1 ciphertext `Z_i`); jalankan *warmup* + ulangi keygen + catat spesifikasi CPU/RAM/OS/versi library ke JSON.

- **P2 — Parameter keamanan $q_{\text{mod}}$ dan *noise budget* tidak diverifikasi/dicatat; `except Exception: pass` membungkam error `relin_keys`**
  - **Lokasi:** `experiments/scripts/jaccard_bfv_singlekey.py:137-142, 253-255`.
  - **Bukti:** `coeff_mod_bit_sizes` dibiarkan implisit default SEAL; JSON tidak mencatat daftar prima $q_{\text{mod}}$, $\sum \log_2 q_i$, `sec_level`, maupun `invariant_noise_budget` minimum setelah evaluasi $Z_i$. Baris 139–142 menelan semua `Exception` dari `generate_relin_keys()`.
  - **Usulan:** Catat parameter $q_{\text{mod}}$, bit-width, `sec_level`, dan sisa *noise budget* (bila API mengeksposnya, atau via `sealapi`/OpenFHE) pada pasangan terburuk; ganti `except Exception: pass` dengan pemeriksaan eksplisit apakah `relin_keys` sudah ada.

- **P3 — `jaccard_bfv_singlekey.py` tidak memvalidasi biner $\{0,1\}$, lupa *centered lift* di uji batas, dan melabeli data spike-in sebagai `"REAL"`**
  - **Lokasi:** `experiments/scripts/jaccard_bfv_singlekey.py:118-121, 146-148, 240-247, 282`.
  - **Bukti:** (a) Input `--npy` tidak dicek `np.isin(X, [0, 1]).all()`; bila non-biner, `ip_true` dan `jaccard_exact` sama-sama keliru sehingga memberi 0 mismatch palsu; (b) baris 246 tidak menerapkan *centered lift* dan tidak menguji pasangan batas negatif (`Z = -1`), ekstrem $\pm (t-1)/2$, atau lintas-chunk pada $L=8192$; (c) baris 121 otomatis menulis `"REAL matrix ..."` meski matriks berisi spike-in sintetis, dan baris 282 menulis `jaccard_bfv_singlekey_L{L}.json` tanpa tag `SYNTHETIC`/`REAL` maupun `_v<N>_<YYYY-MM-DD>` (melanggar `CLAUDE.md` §5D.4 & `WORKPLAN.md` §4.2).
  - **Usulan:** Tambah validasi biner ketat dan cek `jaccard_exact` berbasis operasi himpunan `(q & x).sum() / (q | x).sum()`; wajibkan argumen `--data-label {REAL,SYNTHETIC,REAL_BG_SYNTHETIC_SPIKEIN}` yang masuk ke nama berkas berversi; tambahkan uji terenkripsi untuk `Z = 0`, `Z = -1`, `Z` mendekati $-(t-1)/2$ dan $+(t-1)/2$ dengan bit aktif di semua chunk.

- **P4 — Inkonsistensi parser & absennya validasi GT/FORMAT/missing/AF pada `vcf_jpt_filter_measure.py` (dan beda perilaku vs `maf_validation_check.py`)**
  - **Lokasi:** `experiments/scripts/vcf_jpt_filter_measure.py:100-126, 149-184`; `experiments/scripts/maf_validation_check.py:102-121, 212, 267`.
  - **Bukti:** Tes in-memory membuktikan: pada `0/0/1`, `scan_vcf` menghitung `alt_ac=1, an=3` sedangkan `minor_carriers` menghitung `car=[], mac=0, an=2`; pada `0/.`, VFM menghitung `an=1` sedangkan MVC menganggap `dos=-1, an=0`; pada `0X0`/`0:0`, baik VFM maupun fast-path MVC meloloskannya tanpa error (`bad=0`); tidak ada pengecekan `FORMAT` memiliki `GT` di indeks `gt_idx`, tidak ada cek `0 <= af <= 1`, dan `an == 0` menyebabkan pembagian nol di `maf_validation_check.py:212,267` dan `maf_external_reference_check.py:161`. (Terkait Q10 @avip.)
  - **Usulan:** Untuk WP1b, tulis satu modul parser VCF teruji (atau gunakan `cyvcf2`/`pysam` jika diizinkan) dengan validasi eksplisit `FORMAT` → indeks `GT`, regex/cek separator `|` atau `/`, penolakan/pelaporan eksplisit non-diploid dan missing (termasuk ambang call-rate), cek `0 <= AF <= 1`, serta uji unit pada seluruh kasus tepi (`0|1`, `0/1`, `./.`, `0/.`, `1`, `0/0/1`, `0X1`, `FORMAT=DP:GT`, REF-minor, `AF=0.5`, duplikat `POS`).

- **P5 — Path hard-coded di `maf_external_reference_check.py:250` dapat menggagalkan run setelah >6 menit**
  - **Lokasi:** `experiments/scripts/maf_external_reference_check.py:250`.
  - **Bukti:** `open(os.path.join("experiments/results/wp1_maf_REAL_2026-11-15", ...))` di-hardcode relatif terhadap CWD dan dipanggil *sebelum* menyimpan JSON (baris 258). Tidak ada argumen `--wp1-dir` seperti pada `maf_validation_check.py:379`.
  - **Usulan:** Tambahkan argumen `--wp1-dir` (atau resolusi path berbasis `Path(__file__).resolve().parents[2]`) dan simpan/validasi input di awal `main()`.

- **P6 — Klaim Guard 2 lama yang salah dan rumus longgar masih ada di `fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`, dan `SKILL.md`**
  - **Lokasi:** `scripts/sandbox/fhe_genomic_sandbox.py:64-105`; `experiments/scripts/jaccard_edge_and_range_check.py:28-38`; `.agents/skills/fhe-genomic-protocol/SKILL.md:22` (dan `.claude/skills/`).
  - **Bukti:** `fhe_genomic_sandbox.py:76-77` mengklaim `t=1032193` aman untuk semua $L \le 8192$ dan `t=65537` aman asal $\le w_{\max}$ (keduanya salah); tidak memeriksa $0 < a \le b$ atau $\gcd(a,b)=1$; baris 175 mencetak `"(100.0% Exact Equivalence)"` secara statis meski `discrepancies > 0`. `jaccard_edge_and_range_check.py:38` menulis `|Z| <= (p+q)*50 + 2*p*50` (`1850`, seharusnya `900`) dan memakai notasi `p/q`.
  - **Usulan:** Selaraskan ketiganya dengan `CLAUDE.md` §3A (notasi $a/b$, syarat $\max(2aw,(b-a)w) \le (t-1)/2$, tambahkan kasus penyangkal `64/65` dan `1/1034`, ganti `assert` menjadi `ValueError`, dan perbaiki `fhe_genomic_sandbox.py:64,88,175`).

- **P7 — `fano_bound_check.py` dan Teorema 1 belum selaras dengan *carrier probability*, data WP1 REAL, dan revisi F05**
  - **Lokasi:** `experiments/scripts/fano_bound_check.py:1-28`; `CLAUDE.md` §3D:80-85; `SLR_dan_Roadmap_PhD_3Tahun.md:119-131`.
  - **Bukti:** Skrip menghitung `1-(K+1)/H` (bentuk lama) dan memakai $p = 1/208$ (MAF haplotipe) alih-alih $1/104$ (probabilitas carrier diploid). Di data REAL WP1 ($L=8192$), batas atas entropi independen EAS A1 (`305,2` bit) dan ALL A2 (`173,9` bit) jauh di bawah rentang `370–655` bit pada dokumen kanonik (dan akan lebih kecil lagi dengan LD).
  - **Usulan:** (Untuk J1/WP7–WP8; tidak memblokir C1) Perbarui skrip/analisis memakai probabilitas carrier aktual dari matriks WP1b + estimasi pengurangan LD empiris, turunkan posisi Teorema 1 menjadi lemma *counting bound* sekunder, dan nyatakan 6 asumsi Mode B secara eksplisit.

- **P8 — Potensi kebocoran irisan mentah di slot 1..4095 ciphertext `Z_i` (kritis untuk J1, catatan arsitektur untuk C1)**
  - **Lokasi:** `experiments/scripts/jaccard_bfv_singlekey.py:155, 166, 182, 190`.
  - **Bukti:** `dot()` mengisi slot 0..4095 baris 0 dengan $\langle \mathbf{q}, \mathbf{x}_i \rangle$, sementara `ct_db_norm`/`ct_q_norm` hanya mengisi slot 0 (slot 1..4095 bernilai 0). Pengurangan `ip_ct * (a+b) - norm_sum_ct * a` meninggalkan $(a+b)\langle \mathbf{q}, \mathbf{x}_i \rangle$ di slot 1..4095.
  - **Usulan:** Catat sebagai syarat desain wajib WP7 (J1): pastikan *masking*/ekstraksi slot 0 dilakukan sebelum `Enc2Share` (atau isi semua slot / kalikan mask `[1, 0, ..., 0]` di plaintext) agar slot 1..4095 tidak pernah dikonversi menjadi share irisan mentah.

### MINOR

- **M1 — Key JSON `"polymorphic_in_jpt"` salah nama untuk tier EAS dan ALL**
  - **Lokasi:** `experiments/scripts/vcf_jpt_filter_measure.py:132, 159, 348, 394` dan artefak `experiments/results/wp1_maf_REAL_2026-11-15/vcf_{eas,all}_filter_measure.json`.
  - **Usulan:** Ganti menjadi `"polymorphic_in_tier"` pada skrip baru (biarkan JSON historis WP1 utuh sesuai `CLAUDE.md` §5D.5).
- **M2 — Bug minor `vcf_jpt_filter_measure.py`:** `read_panel` (baris 70) *case-sensitive* untuk `JPT`/`EAS` namun *case-insensitive* untuk `ALL`; `scan_vcf` (baris 153, 184) melempar `UnboundLocalError` untuk `n` bila VCF 0 SNP bialelik; baris 395 tidak memakai `with open(...)`.
- **M3 — Referensi path/versi lama di docstring/file pendukung:** `jaccard_bfv_singlekey.py:24` (`--outdir ../outputs`), `vcf_jpt_filter_measure.py:32` (`v5a`), `.agents/skills/fhe-genomic-protocol/SKILL.md:9` (`v5a`); nama berkas hasil sintetik lama `experiments/results/jaccard_bfv_singlekey_L{4096,8192}.json` dan `jaccard_bfv_singlekey_results_2026-10-26.md` belum memuat tag `SYNTHETIC` di nama file (catatan historis; run WP4 wajib mengikuti `CLAUDE.md` §5D.4).
- **M4 — Ketahanan subprocess & minor `maf_validation_check.py` / `maf_external_reference_check.py`:** `vcf_lines` (`maf_validation_check.py:77-84`) memanggil `gzip -dc` (tidak portabel ke Windows dan tidak menutup proses anak saat *early exit*); `maf_external_reference_check.py:192-193` tidak mengecek `~np.isnan(X["AF_*"])` di `x_eas_ok`/`x_jpn_ok`; `open(...)` tanpa `with` di `maf_validation_check.py:424` dan `maf_external_reference_check.py:250,258`; `fano_bound_check.py:10-11` (`H2`) tidak menjaga `p in (0, 1)`.
- **M5 — `jaccard_bfv_singlekey.py:146-148` & `173`:** bila `--labels-npy` kosong atau `len(case_idx) < args.queries`, jumlah/jenis kueri berubah diam-diam tanpa peringatan; `z_min, z_max = 10**12, -10**12` sebaiknya diinisialisasi `None`.
- **M6 — `fhe_genomic_sandbox.py:29`:** `random.seed(42)` mengubah state RNG global Python dan pada parameter tertentu tidak menjamin $|x_i| \ge 1$.

---

## Wajib Diperbaiki Sebelum WP1b (Matriks Carrier + Spike-In S1)

1. **Tulis skrip pembuat matriks WP1b baru — JANGAN jalankan `vcf_jpt_filter_measure.py --export-npy` (K1):**
   - Pisahkan keluaran matriks latar **REAL murni** dari keluaran **spike-in S1 (`SYNTHETIC`)**.
   - Terapkan Guard 1 secara jujur sesuai G-d: **buang rekam kosong** (`|x_i| == 0`) dari indeks (catat daftar ID sampel yang dibuang) dan laporkan/tolak `|x_i| > w_max`; **jangan pernah menyuntikkan atau menghapus bit mutasi secara acak**.
2. **Perkuat parser VCF & validasi input — terkait Q10 & Q13 @avip (K3, P4, P5):**
   - Validasi `CHROM` dan header build/assembly (`GRCh37`/`b37`) pada 1000G, ClinVar, dan (bila skrip gnomAD v2 dibuat) gnomAD.
   - Validasi `FORMAT` (ambil indeks `GT` eksplisit), separator `|` atau `/`, ploidi diploid, alfabet `{A,C,G,T}` (`ref != alt`), `FILTER == PASS`, rentang `0 <= AF <= 1`, dan aturan tegas untuk missing `.` / parsial `0/.`.
   - Tambahkan uji unit otomatis atas kasus tepi parser (`0|1`, `0/1`, `./.`, `0/.`, `1`, `0/0/1`, `0X1`, `FORMAT=DP:GT`, REF-minor, `AF=0.5`, non-PASS, salah CHROM/build, duplikat `POS`).
3. **Kunci 4-tupel & ekspor orientasi carrier (K1, K3):**
   - Simpan metadata setiap kolom $j \in \{0,\dots,L-1\}$: `(CHROM, POS, REF, ALT, carrier_allele, filter_source, is_clinvar_spikein)` bersama matriks `.npy` agar kueri baru (`q`) selalu dikodekan dengan orientasi identik (khususnya pada lokus REF-minor).
   - Tetapkan dan dokumentasikan kebijakan atas situs *split multiallelic* (`22:43236421 G>A` & `G>T`).
   - Gunakan parser ClinVar ketat (`CLNSIG` istilah pertama + kecocokan `(CHROM, POS, REF, ALT)`, bukan substring + `POS` saja).
4. **Perbaiki path hard-coded `maf_external_reference_check.py:250` (P5)** bila skrip gnomAD v2 (Q13) dijalankan ulang.

---

## Wajib Diperbaiki Sebelum WP4 (BFV Single-Key C1 pada Data REAL)

1. **Penegakan Guard 2 proaktif & dukungan multi-$t$ (K2):**
   - Tambah `--plain-modulus` (uji $t \in \{65537, 1032193\}$) dengan validasi $t$ ganjil prima NTT ($t \equiv 1 \pmod{2n}$).
   - Tolak sejak awal setiap $(a,b)$ yang tidak tereduksi, di luar $(0,1]$, atau melanggar $\max(a \min(2w_{\max}, L), (b-a)w_{\max}) \le (t-1)/2$.
2. **Keputusan arsitektur $L=8192$ & pemasangan library FHE di Linux (K4):**
   - Pasang dan verifikasi library FHE di mesin Linux (`tenseal` saat ini belum terpasang).
   - Putuskan apakah C1 memakai 2 ciphertext × 4096 slot di TenSEAL (optimalkan menjadi 12 rotasi, dan **jangan klaim row-swap** di naskah C1) **atau** mengimplementasikan 1 ciphertext + *row-swap* (`rotate_columns`) via `sealapi`/SEAL/OpenFHE/Lattigo.
3. **Validasi input, uji batas terenkripsi, & label data (P3):**
   - Validasi `np.isin(X, [0, 1]).all()` dan hitung referensi `jaccard_exact` langsung dari bit himpunan (`&` / `|`).
   - Terapkan `center_lift(v, t)` pada seluruh jalur dekripsi termasuk uji batas terenkripsi; tambahkan uji batas terenkripsi untuk `Z = 0`, `Z = -1`, ekstrem mendekati $\pm (t-1)/2$, dan bit aktif di chunk ke-2 (untuk $L=8192$).
   - Wajibkan label data eksplisit (`REAL` vs `SYNTHETIC` untuk latar REAL + spike-in) dan masukkan label + `_v<N>_<YYYY-MM-DD>` ke nama berkas JSON keluaran.
4. **Perbaikan timer, ukuran ciphertext, & audit parameter keamanan (P1, P2):**
   - Laporkan ukuran ciphertext vektor **dan** ciphertext norma secara terpisah + total per pasien/kueri.
   - Ukur `affine` per ambang tunggal (tanpa amortisasi `norm_sum_ct`) dan `decrypt` untuk 1 ciphertext $Z_i$ (terpisah dari dekripsi `ip_ct`).
   - Tambahkan *warmup*, pengulangan keygen, metadata CPU/OS/thread, pencatatan eksplisit `coeff_modulus` ($\log_2 q_{\text{mod}}$, `sec_level` $\ge 128$ bit), pengecekan `relin_keys` tanpa `except Exception: pass`, serta pengukuran sisa *noise budget* minimum.
5. **Sinkronisasi skrip uji bantu & skill (P6):**
   - Koreksi docstring/rumus Guard 2 lama di `fhe_genomic_sandbox.py`, `jaccard_edge_and_range_check.py`, dan `.agents/skills/fhe-genomic-protocol/SKILL.md` (+ `.claude/skills/`).

---

## Perintah Verifikasi yang Dijalankan dan Hasilnya

Seluruh perintah bersifat **read-only** di `/home/vipkas/Documents/doctoral`:

| # | Perintah | Hasil |
|---|---|---|
| 1 | `python3 -I experiments/scripts/fano_bound_check.py` | Exit `0`. $H_2(0.01)=0.0808$, $H_2(1/208)=0.0439$, $H_2(0.001)=0.0114$; untuk $L=8192, K=20$: $p=0.01 \to H=661.9, A=96.8\%, B=7.8\%$; $p=1/208 \to H=360.0, A=94.2\%, B=4.1\%$; klaim $L=100.000, h=0.25, K=500 \to 98.0\%$ ($p \approx 0.0415$). |
| 2 | `python3 -I experiments/scripts/jaccard_edge_and_range_check.py` | Exit `0`. Brute-force $L=6$ ($4.096$ pasangan $\times 4$ ambang): 0 salah untuk $U>0$; 1 kasus $U=0 \to$ `Z_bit=1`. Baris 38 mencetak `1850` (terkonfirmasi salah vs batas ketat `900`). |
| 3 | `python3 -I scripts/sandbox/fhe_genomic_sandbox.py` | Exit `0`. 99 pasangan, 0 diskrepansi, TP 14/14, FP 0/85 (plaintext sintetik seed 42). |
| 4 | Cek modul Python (`numpy`, `scipy`, `tenseal`) | Python `3.12.3`, `numpy 1.26.4`, `scipy 1.11.4`, **`tenseal` tidak terpasang** (`No module named 'tenseal'`). |
| 5 | Reproduksi generator sintetis `jaccard_bfv_singlekey.py` + cek Guard 2 + hitung ulang Teorema 1 vs WP1 + cek JSON | Exit `0`. `norms=[5, 26, 55]` dan `Z=[-279, 7]` cocok persis dengan `jaccard_bfv_singlekey_L{4096,8192}.json`. Penyangkal Guard 2 terkonfirmasi (`1/1034` & `517/518` gagal di $t=1032193, w=500$; `64/65` gagal di $L=8192$). WP1 $H_{\text{ind}}(8192)$: JPT A1 `932.9`, EAS A1 `305.2`, ALL A2 `173.9` bit. |
| 6 | Cek prima NTT `65537` dan `1032193` | Exit `0`. Keduanya prima dan $(t-1) \bmod 16384 = 0$ (17-bit dan 20-bit). |
| 7 | Pemindaian metadata 1000G chr22 v5b (`gzip -dc ... \| python3 -I`) + ekstraksi `pos == 43236421` | Exit `0`. `1.103.547` record, seluruhnya `CHROM=22`, `FILTER=PASS`, `FORMAT=GT`; `1.055.454` SNP bialelik (`0` non-ACGT, `0` duplikat `CHROM:POS:REF:ALT`, **`1` duplikat `POS`: `22:43236421 G>A` & `G>T`**); `4.063` SNP multialelik koma dibuang. |
| 8 | Uji *edge-case* in-memory `vcf_jpt_filter_measure.py` & `maf_validation_check.py` + `grep` path hard-coded | Exit `0`. Terkonfirmasi: `0/0/1` inkonsisten antara `scan_vcf` vs `minor_carriers`; `0X0` & `0:0` lolos fast-path `dosage()` dengan `bad=0`; `0/.` diperlakukan berbeda antara VFM vs MVC; path hard-coded di `maf_external_reference_check.py:250`. |
