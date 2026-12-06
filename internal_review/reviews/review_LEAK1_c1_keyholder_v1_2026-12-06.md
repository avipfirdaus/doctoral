# REV27 — Review Independen LEAK1 (Kebocoran C1 ke RS Pemegang Kunci, Latar REAL)

- **Tanggal:** 2026-12-06
- **Reviewer:** Thread review independen Antigravity (`Gemini 4 Neon (XHigh)`, read-only kecuali berkas review ini; bukan penulis LEAK1)
- **Brief review:** `research_management/task_specs/REV27_review_LEAK1.md`
- **Objek yang direview:**
  - Brief tugas: `research_management/task_specs/LEAK1_c1_keyholder_leakage_REAL.md`
  - Skrip: `experiments/scripts/leak1_c1_keyholder_leakage.py` (`sha256: 1b64e162...3de53`), `experiments/scripts/leak1_integrity_check.py` (`sha256: 7cec0541...9bbb`)
  - Hasil: `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (`…v1_2026-12-06.{md,json}`, `_summary.csv`, `_per_query.csv.gz`, `_per_query_loci.jsonl.gz`, `process_log/13..15*.txt`)
  - Log proses visual: `experiments/figures/process_log_2026-12-06/{13_leak1_selftest_SYNTHETIC,14_leak1_run_REAL_bg_SYNTHETIC_spikein,15_leak1_integrity}_v1_2026-12-06.png`
  - Acuan pembanding: `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md` (REV16), `research_management/reports/security_refocus_proposal_v7_2026-12-01.md`, `research_management/task_specs/WP4b_A_paillier_final.md`, `CLAUDE.md` §4 & §7.
- **Kepatuhan batas CPU:** Seluruh pemeriksaan independen dijalankan read-only dengan `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19` (total waktu CPU < 20 s; tanpa menjalankan ulang LEAK1 penuh atau MILP besar). Tidak ada berkas lain yang diubah; tidak ada commit/push.

---

## Putusan

**Putusan keseluruhan (REV27): TERIMA DENGAN REVISI** *(2 Kritis, 2 Mayor, 4 Minor)*

**Ringkasan alasan putusan:**
- Inti eksperimen — model penyerang C1, integritas 27 berkas input + 31.110 pasangan $Z_i$ hasil dekripsi BFV WP4 v4, pemulihan eksak $c_i$ (1.500/1.500) dan $|q|$ dari $\max_i(-Z_i/a - |x_i|)$ (1.500/1.500), konsistensi antara data mentah/CSV/JSON/MD (0 selisih transkripsi tabel 2b & 2c), metode `(a)` *zero-row peeling*, metode `(b)` propagasi unit pada DB realistis, serta kesimpulan ilmiah utama (keterbatasan C1 single-key yang ditutup di J1, tanpa klaim serangan baru) — **sahih**.
- Namun ditemukan **dua cacat kritis** yang memengaruhi angka Tabel 2b dan harus diperbaiki sebelum angka terdampak dikutip di naskah C1:
  1. **K1 (Bug MIP presolve HiGHS pada SciPy 1.11.4):** Seluruh **10 "MILP timeout (60 s)"** sebenarnya **bukan timeout**, melainkan `res.status == 2` (*Infeasible* palsu dalam `0,017–0,052 s` pada ILP yang pasti layak). Lebih serius lagi, pada `EAS L=4096 full noncase_REAL qrow=266` (`res.status == 0`, 0 timeout), `presolve=True` **secara diam-diam mengeluarkan klaim "terbukti = 1" palsu** (kolom `519`) meskipun ada solusi biner tandingan eksplisit `q_alt` dengan $X_D q_{\text{alt}} = c$ dan $q_{\text{alt}}[519] = 0$.
  2. **K2 (Kebocoran konstruksi panel `MAC >= 1` pada `DB = penuh`):** Karena panel latar WP1b hanya memilih lokus polimorfik atas *seluruh tier termasuk kueri*, di `DB = penuh` ($X \setminus \{q\}$) terdapat **0 kolom `d = 0` bernilai `q_j = 0`** pada 360/360 serangan. Akibatnya kendala kardinalitas $\sum q = |q|$ "memulihkan" **50/50 (100%) alel pribadi `d = 0` di `ALL L=4096 full`** dan **55/105 (52,4%) di `ALL L=8192 full`**, melanggar plafon yang dinyatakan laporan sendiri (`97,6% > 92,7%`, `97,3% > 87,9%`, `91,9% > 91,0%`) dan menggelembungkan `full_active` secara artifisial (`82,0%` vs `34,0%`).
- **Rekomendasi run ulang penuh:** **YA, disarankan run ulang penuh sebagai LEAK1 `v2` setelah benchmark Paillier selesai**, dengan tiga tambalan inti: (i) `presolve=False` + pisahkan `res.status == 1` vs `2` (`AssertionError` pada `Infeasible`), (ii) hapus `q_true` dari `Attack.ilp()`, dan (iii) tangani artefak `d = 0` di `DB = penuh` (atau jadikan `1 RS` dan `wp4_test_bfv` sebagai angka utama C1).

---

## Temuan Bernomor

### K1 — [Kritis] Bug *MIP presolve* HiGHS (SciPy 1.11.4) merusak kesahihan `c_ilp`: 10 "MILP timeout" adalah *Infeasible* palsu dalam 17–52 ms, dan menghasilkan klaim "terbukti" PALSU secara diam-diam (`status = 0`)

- **Lokasi:**
  - `experiments/scripts/leak1_c1_keyholder_leakage.py:187-195` (`solve()`, `if not optimal: info["ilp_timeouts"] += 1`)
  - `experiments/scripts/leak1_c1_keyholder_leakage.py:240-245` (`score()`, hanya memeriksa `val == q_true`, tidak memeriksa keunikan)
  - `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:31-33, 72, 75, 91, 93-94, 136, 150, 156, 161, 185`
  - `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06_summary.csv:12, 15, 31`
  - `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06_per_query.csv.gz`
- **Bukti (verifikasi independen):**
  1. **Seluruh 10 "timeout 60 s" bukan timeout:** Di `_per_query.csv.gz`, 6 kueri yang menyumbang 10 `ilp_timeouts` semuanya selesai dalam **`0,017–0,052 s`** (jauh di bawah batas `60 s`):
     - `EAS L=4096 full case_SYNTHETIC qrow=205`: `ilp_seconds=0,052`, `to=1`, `undec=1`
     - `EAS L=4096 full noncase_REAL qrow=77`: `ilp_seconds=0,017`, `to=2`, `undec=22`
     - `EAS L=4096 full noncase_REAL qrow=152`: `ilp_seconds=0,024`, `to=1`, `undec=3`
     - `EAS L=4096 full noncase_REAL qrow=197`: `ilp_seconds=0,034`, `to=2`, `undec=12`
     - `EAS L=4096 full noncase_REAL qrow=355`: `ilp_seconds=0,020`, `to=2`, `undec=34`
     - `ALL L=8192 H1 noncase_REAL qrow=1645`: `ilp_seconds=0,017`, `to=2`, `undec=14`
  2. **Reproduksi langsung pada keenam kueri tersebut** membuktikan bahwa pada seluruh 10 panggilan MILP yang gagal, HiGHS (SciPy 1.11.4) mengembalikan **`res.status == 2` (`"The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is Basic)"`)** padahal `k_true` secara eksak memenuhi `A @ k_true == b`. Karena baris 191–193 menghitung setiap `res.status != 0` sebagai `ilp_timeouts`, kegagalan presolve ini salah dilaporkan sebagai timeout 60 s. Dengan **`presolve=False`**, seluruh 10/10 MILP tersebut selesai dalam `< 0,05 s` ke `res.status == 0` (*Optimal*), memulihkan **+8 alel `q_j = 1`** (`qrow=77`: `[2244, 2321, 3821]`; `152`: `[3294]`; `197`: `[1454]`; `355`: `[875, 2164, 3442]`) dan **+297 lokus nol** di `EAS L=4096 full noncase_REAL`, serta +1 lokus nol di `qrow=205`.
  3. **Kegagalan kesahihan diam-diam (`status == 0`, 0 timeout) — bukti tandingan eksplisit:** Pada **`EAS L=4096 full noncase_REAL qrow=266`**, LEAK1 (`presolve=True`) mengembalikan `res.status == 0`, `ilp_timeouts = 0`, dan melaporkan kolom **`519`** (`d = 7`, kelas ukuran 1) sebagai **`q_j = 1` terbukti** (`c_ilp_ones_proven: [519]`) serta `3.725` lokus nol terbukti (4 di antaranya tidak unik). Dengan `presolve=False`, kami mengonstruksi vektor biner tandingan eksplisit `q_alt` $\in \{0,1\}^{4096}$ dengan support `[133, 174, 238, 306, 473, 674, 729, 840, 875, 1045, 1135, 1189, 1431, 1676, 2203, 2306, 2346, 2485, 3305, 3453, 3566, 3670, 3902]` dan memverifikasi langsung dengan numpy murni:
     - `q_alt` biner `{0,1}` dan `q_alt[~active] == 0`: **True**;
     - `|q_alt| = 23 == |q_true|`: **True**;
     - `X_D @ q_alt == c` dan `Z_alt == Z_true` pada seluruh 503 rekam (`a=1, b=45`): **True**;
     - **`q_alt[519] = 0` sedangkan `q_true[519] = 1`** — membuktikan kolom `519` **tidak unik dan tidak terbukti `= 1`**!
     *Assertion* soundness di `score()` (baris 243: `det & (val != q)`) tidak menangkap cacat ini karena kolom yang salah diklaim unik itu kebetulan bernilai sama dengan `q_true`.
  4. **Diagnosis penyebab:** Pada `qrow=266` kelas kolom `519`, relaksasi LP (`integrality=0`) memberi `fun = 0,0` baik dengan `presolve=True` maupun `presolve=False`, menunjukkan bug ini berada pada **MIP presolve HiGHS bawaan SciPy 1.11.4** untuk kendala kesamaan dengan variabel integer berbobot kelas (`0 <= k_C <= |C|`, di sini `max |C| = 12`).
  5. **Cakupan audit cepat (330 kueri, `presolve=False`, tanpa `q_true`, 13,9 s CPU):**
     - `EAS L=4096 full noncase_REAL`: `q_j=1` pulih (c) bergeser dari **15,21%** (`124/815`) menjadi **16,07%** (`131/815`: −1 palsu + 8 terlewat).
     - `ALL L=4096 (full, H1, wp4_test_bfv)`, `ALL L=8192 (full, wp4_test_bfv)`, `EAS L=4096 (H1, wp4_test_bfv)` (total 270 kueri): **0 selisih (`FP=0, MISS=0, bad=0`)**.
     - `EAS L=8192`, `ALL L=8192 (H1–H3)`, dan `H2/H3` lainnya tidak diaudit penuh demi batas CPU REV27, sehingga kemungkinan klaim "terbukti" palsu dari MIP presolve di sel-sel tersebut **belum dapat disingkirkan**.
- **Usulan perbaikan:**
  1. Matikan presolve (`options={"presolve": False, ...}`) pada `milp(...)` (atau gunakan solver/HiGHS versi baru yang telah lolos uji regresi pada `qrow = 77, 152, 197, 205, 266, 355, 1645`).
  2. Pisahkan `res.status == 1` (timeout sungguhan) dari `res.status == 2` (*Infeasible* — wajib memicu `AssertionError`, karena `q_true` selalu layak!) dan simpan `status` tiap kegagalan di log mentah.
  3. Tambahkan `assert np.allclose(A @ x, b)` setiap kali incumbent `x` dipakai untuk memangkas `cz`/`co`.
  4. Jalankan ulang LEAK1 penuh (`v2`) setelah benchmark Paillier selesai, dan hapus klaim *"10 MILP kena batas waktu 60 s"*.

---

### K2 — [Kritis] Kebocoran konstruksi panel (`MAC >= 1` mencakup individu kueri) di `DB = penuh`: memulihkan alel pribadi `d = 0` secara artifisial dan melanggar plafon laporan sendiri

- **Lokasi:**
  - `experiments/scripts/leak1_c1_keyholder_leakage.py:132-139, 151, 179-184, 444, 467-470`
  - `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:55-57, 82, 85, 87, 90, 138, 153`
  - `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06_summary.csv:22, 25, 27, 30`
- **Bukti (verifikasi dari `_per_query.csv.gz`):**
  1. Panel latar WP1b dipilih dengan syarat polimorfik (`MAC >= 1`) atas **keseluruhan tier** $X$ — yang mencakup individu kueri `q`. Saat individu `q` dikeluarkan untuk membentuk `DB = penuh` ($X_D = X \setminus \{q\}$), **setiap kolom dengan `q_j = 0` pasti masih memiliki $d_j \ge 1$**: di `_per_query.csv.gz`, jumlah kolom `d = 0` bernilai `q_j = 0` tepat **0 pada 360/360 serangan `DB = penuh`** (di JPT, EAS, dan ALL).
  2. Akibatnya, himpunan kolom `free` (`d_j = 0` di $X_D$) pada `DB = penuh` **identik dengan himpunan *singleton* pribadi milik `q`**, tanpa satu pun kolom `d = 0` non-kueri. Ketika lokus polimorfik tereliminasi, kendala kardinalitas $\sum q = |q|$ mendapati `R == free.size` (`propagate` baris 137 dan `ilp` baris 184) sehingga **"membuktikan" alel `d = 0` bernilai `1`**:

     | Sel (`DB = penuh`) | Plafon polimorfik (`d >= 1`) | Dilaporkan `q_j=1` b / c | Polimorfik saja b / c | Alel `d = 0` "pulih" (c) | `full_active` dilaporkan vs tanpa `d = 0` |
     |---|---|---|---|---|---|
     | `ALL L=4096 case_SYNTHETIC` | **92,68%** | 95,12% / **97,56%** | 90,24% / 90,24% | **9 / 9 (100%)** | **70,0%** vs 30,0% |
     | `ALL L=4096 noncase_REAL` | **87,91%** | 93,22% / **97,35%** | 83,19% / 85,25% | **41 / 41 (100%)** | **82,0%** vs 34,0% |
     | `ALL L=8192 case_SYNTHETIC` | **90,95%** | 79,19% / **91,86%** | 76,92% / 86,88% | **11 / 20 (55%)** | **40,0%** vs 0,0% |
     | `ALL L=8192 noncase_REAL` | **88,16%** | 75,91% / **86,35%** | 74,65% / 80,22% | **44 / 85 (52%)** | **36,0%** vs 14,0% |

  3. **Kontradiksi internal laporan:** Baris 55–56 menyatakan *"(d = 0, tidak mungkin pulih). 'q_j=1 di lokus polimorfik DB' = plafon untuk metode apa pun"*, namun tiga baris Tabel 2b (baris 82, 85, 87) langsung **melampaui plafon tersebut** hingga +9,4 pp!
  4. **Bukti bahwa ini artefak kebocoran split/panel, bukan kebocoran protokol:** Pada seluruh DB realistis di mana kueri tidak menentukan keanggotaan polimorfik panel (`1 RS dari 3` dan `wp4_test_bfv`), terdapat ratusan hingga ribuan kolom `d = 0` non-kueri, dan **0 dari 1.018 alel `d = 0` (0,0%)** pernah pulih di metode (a), (b), maupun (c). Pada `DB = penuh`, bahkan tanpa melihat satu pun $Z_i$, penyerang yang tahu aturan `MAC >= 1` atas $X_D \cup \{q\}$ bisa langsung membaca semua singleton `q` dari kolom nol $X_D$ sebelum kueri dikirim.
  5. *(Dampak terbatas pada ALL `DB = penuh`)* Pada `JPT` dan `EAS` `DB = penuh`, `b_d0_proven = c_d0_proven = 0` di 100% kueri (karena sisa kolom polimorfik belum terpecahkan sehingga `R < U.size`), dan seluruh sel `1 RS` serta `wp4_test_bfv` bebas dari artefak ini.
- **Usulan perbaikan:**
  1. Di naskah C1, jadikan **`1 RS dari 3 (H1–H3)`** dan **`wp4_test_bfv`** sebagai skenario utama penyerang (bebas kebocoran konstruksi panel).
  2. Untuk `DB = penuh` pada ALL, jangan laporkan `q_j = 1` atau `full_active` yang mengikutsertakan pemulihan artifisial `d = 0`: laporkan pemulihan **hanya pada lokus polimorfik DB (`d >= 1`)** (atau jelaskan eksplisit mengapa `d = 0` tidak dapat dipulihkan pada pasien eksternal dan keluarkan `d = 0` dari `ones_proven` / `full_active` pada `DB = penuh`, mis. dengan mengasumsikan `free` memuat lokus luar-DB yang tak teramati sehingga `k_free` tidak pernah memaksa `q_j = 1` pada `d = 0`).

---

### M1 — [Mayor] `Attack.ilp()` memakai `q_true` untuk menginisialisasi himpunan kandidat `cz`/`co` (tidak didokumentasikan dan meloncati langkah kelayakan awal penyerang)

- **Lokasi:** `experiments/scripts/leak1_c1_keyholder_leakage.py:144, 164, 198-199, 507`; `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:31-33`
- **Bukti:**
  1. `Attack.ilp(self, c, w, val_b, q_true, time_limit)` menghitung `ktrue` dari `q_true` untuk membentuk `cz = [k : ktrue[k] == 0]` dan `co = [k : ktrue[k] == size[k]]`.
  2. Secara matematis (tanpa timeout/bug solver), himpunan variabel yang bernilai tetap di *semua* solusi biner adalah sifat intrinsik sistem $(X_D, c, w)$, sehingga pemangkasan dari `ktrue` ekuivalen dengan pemangkasan dari solusi layak awal $k_0$ mana pun yang ditemukan penyerang lewat satu MILP kelayakan (`solve(np.zeros(nv))`). Kami memverifikasi bahwa pada 270 kueri sehat yang diaudit, versi bebas-`q_true` dengan `presolve=False` memberi hasil identik 100%.
  3. Meski demikian, melewatkan `q_true` ke dalam kelas penyerang `Attack`: (i) tidak didokumentasikan di docstring maupun laporan §1; (ii) meloncati uji apakah solver penyerang mampu menemukan solusi layak awal tanpa ground truth; dan (iii) menjadi anti-pola yang berisiko menimbulkan kebocoran evaluasi (seperti yang memperumit perilaku ketika solver gagal di K1).
- **Usulan perbaikan:** Hapus parameter `q_true` dari `Attack.ilp(...)`; cari satu solusi layak awal `k0` lewat `solve(np.zeros(nv))` lalu bangun `cz`/`co` dari `k0`. Gunakan `q_true` hanya di luar `Attack` (pada `score()`).

---

### M2 — [Mayor] Tabel §4 ("siapa melihat apa" C1 BFV vs WP4b-A Paillier) melewatkan perbedaan model musuh klinisi jahat (`O(L)` NIZK), asumsi non-kolusi, dan asimetri Mode A vs Mode B

- **Lokasi:** `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:164-177`
- **Bukti:**
  1. **Yang sudah benar dan konsisten dengan `CLAUDE.md` §4/§7 & REV16:**
     - Tidak ada klaim serangan baru maupun klaim perbandingan BFV vs HE aditif sebagai kontribusi baru; merujuk `EdalatNejad dkk. PoPETs 2023 Fig. 8` (sesuai `CLAUDE.md` §4 #10). Tidak ada sitasi karangan atau sitasi tanpa tanda `[PERLU VERIFIKASI]`.
     - Contoh aljabar baris 173 (`a = 1, b >= max|x_i| => c_i dan |x_i| eksak` bagi klinisi di WP4b-A) **terverifikasi 100% benar**: $Z_i + |q| = (1+b)c_i - |x_i| \in [(1+b)c_i - b,\; (1+b)c_i - 1]$, sehingga interval antar-$c_i$ saling lepas sempurna (bahkan untuk $b \ge \max_i |x_i| - 1$ di bawah Guard 1 $|x_i| \ge 1$). Lebih jauh, kami memverifikasi pada `manifest_SYNTHETIC.json` bahwa **6/6 ambang primer WP4a (`t = 1032193`) memenuhi $a = 1$ dan $b \ge \max_i |x_i|$** (`JPT`: `124>=93`, `219>=168`; `EAS`: `45>=36`, `85>=73`; `ALL`: `33>=32`, `59>=53`).
     - Penyebutan *"asumsi DCR"* untuk IND-CPA Paillier tepat secara kriptografis.
  2. **Tiga celah dibanding REV16-M1 dan `security_refocus_proposal_v7_2026-12-01.md` §3b:**
     - **Klinisi jahat & cek biner tidak muncul di tabel:** Baris `Penegakan kebijakan kueri` (baris 174) hanya menyebut `w_min/w_max/B`, tanpa menegaskan bahwa WP4b-A **hanya semi-honest terhadap klinisi** (tidak dapat mengecek `q_j ∈ {0,1}` tanpa $O(L)$ NIZK; klinisi jahat dengan bobot *superincreasing* dapat mengekstrak banyak alel `x_i` dalam 1 kueri — REV16 K1/M1), sedangkan C1 BFV menegakkan cek biner non-interaktif (`k = 3`).
     - **Asumsi non-kolusi tidak dicantumkan di tabel:** C1 BFV membutuhkan **`Cloud ⟂ RS`** (bila berkolusi, RS langsung mendekripsi `⟦q⟧`) dan `pemilih r ⟂ klinisi`, sedangkan Paillier melindungi `q` dari RS tanpa asumsi non-kolusi. Pada kolom J1, *"tidak ada pihak yang mendekripsi Z_i atau |q|"* berlaku untuk semi-honest hingga $M - 1 = 2$ RS berkolusi (kolusi penuh 3-dari-3 RS tetap membuka kunci).
     - **Asimetri Mode A vs Mode B & kelengkapan pandangan:** WP4b-A hanya menghasilkan skor per rekam (Mode B; tidak mendukung Mode A `B_OR` tanpa lapisan OR/MPC tambahan). Selain itu, Cloud di C1 juga melihat `⟦|q|⟧`, `⟦|x_i|⟧`, `⟦γ⟧` serta `(a, b, L, N, m_j)`, dan RS di WP4b-A juga melihat `τ = a/b`, `L`, `x_i` miliknya, dan identitas klinisi (Budget `B`).
- **Usulan perbaikan:** Lengkapi Tabel §4 sebelum dibawa ke naskah C1 dengan baris: (i) musuh klinisi yang ditahan / cek biner (`k = 3` BFV vs $O(L)$ NIZK Paillier), (ii) asumsi non-kolusi (termasuk batas `< M` di J1), dan (iii) Mode keluaran (Mode A/B vs Mode B saja), serta daftar lengkap parameter publik yang dilihat Cloud/RS.

---

### m1 — [Minor] Penjelasan selisih terhadap REV16 SYNTHETIC (EAS L=4096 & ALL 1 RS) perlu membedakan peran `d = 0` vs kepadatan singleton `d = 1` & LD, serta ketepatan nama metode (b)

- **Lokasi:** `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:29-30, 144-162`; `experiments/scripts/leak1_c1_keyholder_leakage.py:104-141`
- **Bukti:**
  1. **Sikap kehati-hatian laporan sudah baik:** Baris 158–160 tidak mengklaim fraksi alel di lokus polimorfik (`67,4%` EAS / `80,0%` ALL 1 RS) sebagai penyebab tunggal; ia secara eksplisit menulis *"Satu faktor yang terukur ... Penyebab lain (struktur LD, spektrum frekuensi REAL vs 1/k, |q| yang berbeda) belum diuji terpisah; jangan ditulis sebagai penyebab."*
  2. **Dukungan data untuk kedua sel tersebut berbeda secara kuantitatif (penting bagi narasi C1):**
     - **ALL L=4096 1 RS (`noncase_REAL`):** Pemulihan pada lokus `d >= 2` sudah sangat tinggi (**92,9%** vs REV16 `98,9–100%`). Komposisi alel kueri: `d = 0` = **20,0%**, `d = 1` = **9,1%** (pulih 25,8%), `d >= 2` = **70,9%** (pulih 92,9%). Jadi fraksi `d = 0` memang menyumbang **~63%** (`20,0 / 31,8`) dari seluruh alel tak pulih — penjelasan utama di ALL 1 RS.
     - **EAS L=4096 full (`noncase_REAL`):** Komposisi alel kueri: `d = 0` = **32,6%**, `d = 1` = **14,5%** (pulih 3,4%), `d >= 2` = **52,9%**. Namun bahkan **di dalam `d >= 2` saja**, pemulihan kita hanya **27,8%** (~29,5% pasca-K1) dibanding REV16 **61,7–62,3%**, sehingga `d = 0` bukan penyebab dominan gap EAS. Pemeriksaan matriks REAL `EAS_L4096` memperlihatkan bahwa **64,7% kolom aktif (`2.610/4.036`) adalah singleton `d = 1`** (rata-rata ~5,2 singleton pribadi per pasien yang tidak pernah terhapus *zero-row peeling*) dan **8,6% (`37/431`) alel kueri `d >= 2`** berada dalam kelas kolom identik (LD sempurna), yang menahan propagasi maupun ILP.
  3. **Penamaan metode (b) *"peeling + irisan"*:** Kode `propagate()` (baris 104–141) murni menjalankan **propagasi unit per baris tunggal** (`r_i = 0` atau `r_i = n_unk`) + kardinalitas global hingga titik tetap — tidak ada eliminasi irisan/selisih antar-dua baris ($S_2 \subset S_1$ atau $S_1 \cap S_2$). Walau baris 29–30 sudah mendeskripsikan algoritmenya dengan jujur, label *"propagasi unit / peeling berulang"* lebih akurat daripada *"irisan"*.
- **Usulan perbaikan:** Tambahkan pembedaan ringkas antara ALL 1 RS (`d >= 2` sudah 92,9%; `d = 0` adalah kontributor terbesar) dan EAS L=4096 (`d >= 2` sendiri hanya ~28–30% vs 62%, sejalan dengan 64,7% kolom `d = 1` dan 8,6% kelas LD identik); ganti nama metode (b) menjadi *"peeling berulang / propagasi unit"*.

---

### m2 — [Minor] Salah ketik median `|q|` EAS (`15–36` seharusnya `15–32,5`), ambiguitas label `full_poly`, dan absennya median/IQR per kueri di `.md`

- **Lokasi:** `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:57, 145`; `experiments/scripts/leak1_c1_keyholder_leakage.py:267, 550`
- **Bukti:**
  1. **Salah ketik baris 145:** Tertulis `(median ALL 5–15, EAS 15–36, JPT 61,5–145,5)`. Di Tabel 2b dan `_per_query.csv.gz`, keempat median `|q|` EAS adalah `15,0`, `16,5`, `31,5`, dan `32,5` — jadi rentang median yang benar adalah **`15–32,5`** (`36` adalah `max |x_i|` EAS L=4096).
  2. **Interpretasi `full_poly` pada DB sebagian (`1 RS`, `wp4_test_bfv`):** Karena `full_poly` (baris 267) hanya mengecek kolom dengan `d > 0`, pada `ALL L=4096 1 RS noncase_REAL`, **47 dari 72 kueri** berstatus `full_poly = 1` (48,0%) sebenarnya belum memulihkan seluruh alel `q_j = 1`-nya (hanya 16,7% yang benar-benar `full_active = 1`). Definisi baris 57 sudah literal-jujur, tetapi di C1 jangan pernah mengutip `full_poly` sebagai *"kueri pulih penuh"* tanpa menempelkan `full_active`.
  3. **Agregasi micro-average vs per-kueri:** Tabel 2b hanya menampilkan micro-average (`sum(proven)/sum(total)`), padahal distribusi antar-kueri cukup lebar (mis. `EAS L=4096 full case_SYNTHETIC`: micro `21,7%`, median per kueri `16,9%` [IQR `12,4–33,6%`]; `ALL L=4096 1 RS noncase_REAL`: micro `68,2%`, median `66,7%` [IQR `50,0–83,3%`]).
- **Usulan perbaikan:** Koreksi `EAS 15–36` → `EAS 15–32,5` di baris 145; jelaskan pembedaan `full_poly` vs `full_active` secara mencolok; pertimbangkan melaporkan median [IQR] per kueri (kolom `ones_proven_per_query_median` sudah ada di `_summary.csv`).

---

### m3 — [Minor] Detail aljabar pemulihan `|q|` dan `c_i`: syarat kegagalan `max_i(-Z_i/a - |x_i|)` belum lengkap, `a = 1` di semua uji, dan pemakaian `w` ground-truth pada `num`

- **Lokasi:** `experiments/scripts/leak1_c1_keyholder_leakage.py:285, 488-496, 556`; `experiments/scripts/leak1_integrity_check.py:19`; `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:25, 51`
- **Bukti:**
  1. **Kapan `|q| = max_i(-Z_i/a - |x_i|)` gagal?** Laporan (baris 25) baru menyebut syarat kesamaan (`c_i = 0`). Secara lengkap, rumus ini gagal jika:
     - **(i) Tidak ada rekam disjoin ($\forall i,\; c_i \ge 1$, yaitu $c_{\min} \ge 1$):** memberi $|q| - \frac{a+b}{a} c_{\min} < |q|$ (underestimate; bahkan tidak bulat bila $a \nmid c_{\min}$). Pada data LEAK1, margin tersempit adalah **`records_c0 = 2`** (`JPT L=8192 case_SYNTHETIC H1`, $N_{DB}=34$), sehingga DB sedikit lebih kecil/padat atau $|q|$ mendekati $w_{\max}=500$ dapat memicu kegagalan. *(Catatan kriptografis: meski $c_{\min} \ge 1$, karena $\gcd(a, b)=1 \implies \gcd(a, a+b)=1$, kongruensi $Z_i + a|x_i| \equiv -a|q| \pmod{a+b}$ tetap menentukan $|q| \pmod{a+b}$ secara unik dari satu rekam saja; selain itu, di C1 RS tetap mendekripsi $\llbracket |q| \rrbracket$ langsung untuk cek $w_{\min} \le |q| \le w_{\max}$.)*
     - **(ii) Pelanggaran Guard 2 (*wrap-around* mod $t$):** identitas afin pecah.
     - **(iii) Kueri tidak valid dengan entri negatif ($q_j < 0 \implies c_i < 0$):** dapat menghasilkan overestimate (dicegah oleh cek biner $k = 3$).
     - **(iv) DB kosong ($N_{DB} = 0$).**
  2. Di skrip, baris 488–489 memakai pembagian floating-point `-Zd / a - wD` + `floor(... + 1e-9)`, dan baris 490 tetap memasukkan `w` (ground truth) ke `num = Zd + a * (w + wD)` alih-alih menguji `w_hat`. Seluruh 12 ambang primer dan `selftest()` baris 285 hanya menguji `a = 1`, sehingga cabang `a > 1` belum pernah dieksekusi. Selain itu, baris 556 (`agg`) dan `leak1_integrity_check.py` baris 19 hanya mengecek `w_from_max_ok_t1032193` (verifikasi kami memastikan `w_from_max_ok_t65537` juga `1.500/1.500`).
- **Usulan perbaikan:** Gunakan aritmetika integer eksak untuk `w_hat`, uji kasus `a > 1` ($\gcd(a,b)=1$) dan kasus $c_{\min} \ge 1$ di `selftest()`, cek kedua `t` di `agg()` dan skrip integritas, serta ringkas kondisi kegagalan `max_i` di §1 laporan.

---

### m4 — [Minor] Dokumentasi campuran split `calib`/`test` pada `noncase_REAL` & cakupan `leak1_integrity_check.py`

- **Lokasi:** `experiments/scripts/leak1_c1_keyholder_leakage.py:412-419, 441-447`; `experiments/scripts/leak1_integrity_check.py:1-20`; `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_v1_2026-12-06.md:38-42`
- **Bukti:**
  1. **Sampling & split:** 10 kueri `case_SYNTHETIC` per tier seluruhnya dari split `test` (`calib=0, test=10`); 50 kueri `noncase_REAL` per tier diambil dengan seed tetap dari *seluruh* non-kasus (`JPT: 24 calib / 26 test`, `EAS: 27/23`, `ALL: 21/29`; tumpang-tindih `JPT∩EAS = 3`, `JPT∩ALL = 3`, wajar karena `JPT ⊂ EAS ⊂ ALL`). Karena pemulihan `c_i` dan `q` tidak bergantung pada $\tau$, campuran `calib`/`test` tidak menyebabkan kebocoran kalibrasi $\tau$; namun fakta bahwa `noncase_REAL` dan DB `full`/`1 RS` mencakup baris `calib` + `test` (termasuk 19 kasus sintetis lain di `full`) sebaiknya ditulis eksplisit satu kalimat di §1.
  2. **Cakupan `leak1_integrity_check.py`:** Memeriksa 27 berkas input manifest (terverifikasi 27/27 cocok), namun belum mengecek SHA-256 `wp4_raw_pairs` (kami verifikasi manual cocok `a35feb5b...`), belum mengecek `w_from_max_ok_t65537`, belum merekomputasi `summary.csv` dari `_per_query.csv.gz` (kami verifikasi: 0 mismatch), serta tidak mendeteksi K1 maupun K2.
  3. **PNG proses (13–15):** Ketiga PNG di `experiments/figures/process_log_2026-12-06/` telah diperiksa visual: tajam, konsisten 100% dengan transkrip `.txt` di `process_log/`, label REAL/SYNTHETIC benar, dan tanpa nama alat/agen terlarang.
- **Usulan perbaikan:** Tambahkan kalimat klarifikasi split `calib`/`test` di §1 dan perluas `leak1_integrity_check.py` (SHA-256 `wp4_raw_pairs`, `t65537`, rekomputasi `summary.csv`, serta *assertion* anti-K1 dan anti-K2).

---

## Ringkasan Cek per Butir REV27

| Butir REV27 | Status | Ringkasan Verifikasi | Temuan |
|---|---|---|---|
| **1. Model penyerang** | **Sesuai** | RS pemegang `sk` melihat semua `Z_i` satu kueri, tahu $\tau$ dan $X_D$ miliknya (individu kueri dikeluarkan); mencakup DB penuh, 1 RS dari 3 (`H1`–`H3`), dan `wp4_test_bfv` (Z dekripsi BFV WP4 v4). | — |
| **2. Kebenaran aljabar & ILP** | **Perlu revisi** | Aljabar $c_i$, $|q|$, metode (a) & (b) sahih; namun **HiGHS `presolve=True` (SciPy 1.11.4)** cacat (10 *Infeasible* palsu + 1 klaim "terbukti" palsu berbukti tandingan `q_alt` di `EAS qrow=266`); `ilp()` juga menerima `q_true`; syarat kegagalan `max_i` & uji `a > 1` belum lengkap. | **K1, M1, m1, m3** |
| **3. Definisi metrik & timeout** | **Perlu revisi** | Tabel 2b/2c 100% konsisten dengan CSV/JSON/data mentah (0 selisih transkripsi). Namun 10 "MILP timeout" sebenarnya bukan timeout (**K1**), `DB = penuh` ALL memulihkan alel `d = 0` melebihi plafonnya sendiri (**K2**), dan `full_poly` di DB sebagian perlu disandingkan dengan `full_active`. | **K1, K2, m2** |
| **4. Label & sampel** | **Perlu revisi** | Label latar REAL / spike-in SYNTHETIC / non-kasus REAL tepat; seed tetap; 27/27 SHA-256 cocok; PNG 13–15 sesuai. Namun `DB = penuh` terkena **kebocoran konstruksi panel (`MAC >= 1` atas kohort termasuk kueri)** yang melanggar isolasi uji (**K2**); campuran `calib`/`test` pada `noncase_REAL` perlu dicatat. | **K2, m4** |
| **5. Perbandingan vs REV16 SYNTHETIC** | **Baik (perlu nuansa)** | Angka REV16 dikutip tepat; penjelasan `67–80%` alel di lokus polimorfik didukung data dan tidak diklaim sebagai penyebab tunggal. Di ALL 1 RS, `d = 0` memang dominan (~63% alel tak pulih; `d >= 2` sudah 92,9%); di EAS L=4096, bahkan `d >= 2` hanya ~28–30% vs 62% (sejalan dengan 64,7% kolom singleton `d = 1` dan 8,6% LD identik). Salah ketik `EAS 15–36` → `15–32,5`. | **m1, m2** |
| **6. Klaim & tabel Paillier §4** | **Perlu revisi** | Tidak ada klaim serangan baru; `EdalatNejad dkk. PoPETs 2023 Fig. 8` sesuai `CLAUDE.md` §4 #10; tidak ada sitasi tak terverifikasi; aljabar `a=1, b>=max|x|` benar dan terpenuhi di 6/6 $\tau$ primer. Namun Tabel §4 belum mencantumkan cek biner/klinisi jahat (`O(L)` NIZK), asumsi non-kolusi `Cloud ⟂ RS` / `< M` di J1, dan asimetri Mode A vs B. | **M2** |

---

## Daftar Angka yang Aman Dikutip di C1

### A. Aman dikutip di C1 sekarang (terverifikasi independen, bebas K1 dan K2)

1. **Kebocoran eksak tak bergantung data (semua tier, kedua $t \in \{65537, 1032193\}$):**
   - Pemulihan $c_i = \langle \mathbf{q}, \mathbf{x}_i \rangle$ eksak: **100% (1.500/1.500 serangan)**, termasuk **31.110/31.110 pasangan** menggunakan $Z_i$ hasil dekripsi BFV OpenFHE dari WP4 v4 ($Z_{\text{dec}} = Z_{\text{plain}}$ pada seluruh pasangan).
   - Pemulihan $|\mathbf{q}|$ dari $\max_i(-Z_i/a - |\mathbf{x}_i|)$ tanpa mendekripsi $\llbracket |\mathbf{q}| \rrbracket$: **100% (1.500/1.500 serangan)** pada kedua $t$ (minimum rekam $c_i = 0$ adalah `2` pada `JPT L=8192 case_SYNTHETIC H1`, $N_{DB}=34$).
2. **Rank atas $\mathbb{R}$ (Tabel 2c — menunjukkan sistem *underdetermined* namun tetap bocor):**
   - `JPT full`: `2,5%` (L=4096) / `1,3%` (L=8192); `EAS full`: `12,3%` / `6,2%`; `ALL 1 RS (H1–H3)`: `20,1–20,2%` / `10,2%`; `ALL full`: `59,3%` / `30,6%`.
3. **JPT ($N = 104$, tier utama C1; 0% pemulihan `q_j = 1`, 0 timeout, 0 gain ILP):**
   - `q_j = 1` pulih: **0,0%** pada semua L, DB, jenis kueri, dan metode (a/b/c).
   - Lokus nol polimorfik DB terbukti (DB penuh): **49,0%** (kasus SYNTHETIC) / **59,3%** (non-kasus REAL) pada L=4096; **27,2%** / **36,1%** pada L=8192. Pada 1 RS dari 3 ($N_{DB} \approx 34$): **43,9% / 54,6%** (L=4096) dan **22,9% / 31,4%** (L=8192).
   - Median proporsi rekam dengan $c_i = 0$ di DB penuh: **47,6%** (L=4096) / **24,8%** (L=8192), dibanding EAS **91,8% / 85,2%** dan ALL **97,2% / 94,1%**.
4. **Sel dengan `Z_i` dekripsi BFV WP4 v4 (`wp4_test_bfv`, kasus SYNTHETIC di latar REAL; terverifikasi 100% pada `presolve=False`, tanpa `q_true`, bebas K1 & K2):**
   - `JPT L=4096 / L=8192` ($N_{DB}=51$): nol polimorfik **42,3% / 19,7%**; `q_j = 1` **0,0% / 0,0%**.
   - `EAS L=4096` ($N_{DB}=253$): nol polimorfik **94,2%** (semua aktif **63,1%**); `q_j = 1` **10,3%** (`d >= 2`: **23,5%**); signature PLA2G6 **65,0%**.
   - `ALL L=4096` ($N_{DB}=1.245$): nol polimorfik **100,0%** (semua aktif **81,8%**); `q_j = 1` **88,6%** (`d >= 2`: **99,1%**); signature **100,0%**; kueri pulih penuh (semua aktif) **30,0%** (polimorfik DB **60,0%**).
   - `ALL L=8192` ($N_{DB}=1.258$): nol polimorfik **99,5%** (semua aktif **68,8%**); `q_j = 1` **74,7%** (`d >= 2`: **87,7%**); signature **65,0%**.
5. **Angka metode `(a)` *zero-row peeling* dan `(b)` propagasi unit pada seluruh sel `1 RS` dan `wp4_test_bfv` serta `EAS full`** (tidak memakai HiGHS dan bebas K2), misalnya:
   - `ALL L=4096 1 RS noncase_REAL`: nol polimorfik **97,3% (a) / 99,4% (b)**; `q_j = 1` **47,3% (a) / 56,0% (b)** (`d >= 2`: **63,7% (a) / 75,7% (b)**).
6. **Angka ILP `(c)` tambahan yang telah diverifikasi ulang oleh reviewer dengan `presolve=False` dan bebas K2:**
   - `EAS L=4096 full case_SYNTHETIC` ($N_{DB}=503$): `q_j = 1` **21,7%** (`d >= 2`: **38,1%**), signature **80,0%** (nol polimorfik: **96,2%**; `qrow=205` hanya +1 lokus nol setelah `presolve=False`, tidak mengubah persentase 1 desimal).
   - `ALL L=4096 full` **khusus pada alel polimorfik DB (`d >= 1`, tanpa artefak `d = 0` K2)**: `d >= 2` pulih **100,0%** (kasus & non-kasus), signature **100,0%**, `q_j = 1` polimorfik atas seluruh alel kueri **90,2%** (kasus) / **85,3%** (non-kasus).
   - `ALL L=8192 full` **khusus pada alel polimorfik DB (`d >= 1`, tanpa artefak `d = 0` K2)**: `d >= 2` pulih **97,4%** (kasus) / **96,1%** (non-kasus), signature **100,0%**, `q_j = 1` polimorfik atas seluruh alel kueri **86,9%** (kasus) / **80,2%** (non-kasus).

### B. JANGAN dikutip dari v1 sebelum revisi / run ulang `v2`

- **`EAS L=4096 full noncase_REAL` angka v1 (`15,2%` `q_j = 1`, `27,8%` `d >= 2`, `96,8%` nol, `7 MILP timeout`):** tercemar K1 (1 positif palsu + 8 alel & 297 nol terlewat akibat *Infeasible* palsu HiGHS; nilai terkoreksi `presolve=False` = **16,1%** `q_j = 1`, `131/815` — wajib dikonfirmasi lewat run resmi `v2`).
- **`ALL L=4096 full` & `ALL L=8192 full` angka `q_j = 1` total (`97,6%`, `97,3%`, `91,9%`, `86,3%`) dan `full_active` (`70%`, `82%`, `40%`, `36%`):** tergelembung oleh artefak kebocoran konstruksi panel `d = 0` (**K2**).
- **Angka ILP `(c)` pada sel yang belum sempat diaudit `presolve=False` karena batas CPU REV27:** `EAS L=8192 (full, 1 RS, wp4_test_bfv)`, `EAS L=4096 (1 RS agregat H1–H3)`, `ALL L=4096 (1 RS agregat H1–H3; H1 saja sudah terverifikasi 83,7% kasus / 67,9% non-kasus)`, dan `ALL L=8192 (1 RS H1–H3, di mana H1 qrow=1645 terbukti terkena K1)`.
- **Pernyataan *"10 MILP timeout (60 s)"*:** tidak akurat (0 timeout sungguhan); hapus seluruhnya setelah perbaikan K1.
- **Angka reviewer SYNTHETIC REV16 (`53–62%` EAS, `98%` ALL 1 RS):** tetap tidak boleh dikutip sebagai hasil data 1000G REAL (sudah benar dilarang di laporan §3 baris 161).
