# REV12b — Cek Ulang Independen Usulan Fokus Ulang Security v2 (REFOCUS1 + Q30), 2026-11-27

> **Peran:** Thread review independen Antigravity (read-only di seluruh repo selain berkas ini; tidak ada commit/push).
> **Yang direview:** `research_management/reports/security_refocus_proposal_v2_2026-11-27.md` (penulis: thread Claude lain; v1 di `_archive/research_management/reports/security_refocus_proposal_v1_2026-11-27.md`).
> **Dasar tambahan:** `research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md` (keputusan `@avip` Q30) dan review sebelumnya `internal_review/reviews/review_REFOCUS1_security_refocus_v1_2026-11-27.md` (REV12).
> **Acuan proyek:** `CLAUDE.md` (§2–§4, §5D, §7), `research_management/WORKPLAN.md` v2, `research_management/STATUS.md`, `research_management/COORDINATOR_PLAYBOOK.md` v4, serta berkas di `experiments/results/`.

---

## Putusan: **TERIMA DENGAN REVISI**

**Ringkasan penilaian:**
`v2` merupakan perbaikan besar yang sangat solid dibanding `v1`. Delapan dari sepuluh temuan REV12 (**T1, T3, T4, T5, T6, T8, T9, T10**) telah **ditangani tuntas**; integrasi keputusan `@avip` **Q30** setia dan seluruh sembilan konflik **K1–K9** di §7.3 dinyatakan benar serta transparan; seluruh **8/8 DOI Crossref** dan tanggal `created`-nya terverifikasi nyata (0 DOI/PMCID karangan); seluruh **15/15 path** repo ada; dan disiplin sumber/novelty dipatuhi penuh.

Namun, **elemen baru yang masuk di v2** (terutama **cek biner acak Q30**, **komparasi Paillier/OU**, dan **jadwal *IEEE Access***) memunculkan **1 temuan kritis baru (R1)** dan **3 temuan mayor baru (R2–R4)** yang wajib ditambal terarah (cukup patch ringkas ke v3 sebelum dibawa ke Sensei atau menjadi WORKPLAN v3):
1. **R1 (Kritis — empat celah pada `cek biner acak` `⟦Σ r_j(q_j² − q_j)⟧`):**
   - Uji langsung kami di OpenFHE 1.6.1 membuktikan urutan harfiah `(q⊙q − q) · r` **gagal total 0/10 (*noise overflow*)** pada default proyek `t = 1.032.193, depth = 1, log2 q = 120`, padahal urutan alternatif **`(r ⊙ q) ⊙ (q − 1)` lolos 20/20** (bahkan untuk kueri jahat penuh acak di $\mathbb{F}_t^{8192}$).
   - Pada $L = 4096$ ($n = 8192$), menjumlahkan `|q|` lewat 12+1 rotasi sementara cek biner hanya memastikan `q_j ∈ {0,1}` di semua $n$ slot memungkinkan klinisi jahat mengisi **`1` di slot tak-terpakai `4096..8191`** sebagai dummy pasti-nol 100% bebas tabrakan.
   - Di J1 (§3c:154 vs 163), kelas lawan mencakup **`cloud + klinisi`**, sehingga **cloud tidak boleh memilih `r`** (wajib *public coin* komite RS atau Fiat–Shamir sesudah $\llbracket \mathbf{q} \rrbracket$ diterima).
   - Soundness $1/t$ ($2^{-16}$ pada $t=65537$, $\approx 2^{-20}$ pada $t=1032193$) tidak *negligible* bila kegagalan cek biner tidak menghabiskan budget $B$ / memicu blokir akun (atau perlu $k=2$ pengulangan di C1).
2. **R2 (Mayor — kebijakan resubmission *IEEE Access*):** Baris 321 keliru menulis *"Submit akhir Mar memberi ruang **dua kali** [resubmit]"*, padahal kebijakan resmi *IEEE Access* hanya mengizinkan **satu kali resubmission** (*"Authors are only permitted to resubmit their article once"*).
3. **R3 (Mayor — klaim hitung ulang `|q|` di HE aditif & definisi baseline T4b):** Baris 130 menyatakan HE aditif bisa menghitung ulang `|q|` lewat $\prod \llbracket q_j \rrbracket$, tetapi tanpa cek biner (baris 129), klinisi jahat tetap dapat menyisipkan nilai besar + negatif yang saling meniadakan ($\sum q_j = w_{\min}$) sehingga hitung ulang `|q|` di HE aditif tidak mengamankan dari serangan norma palsu; selain itu baseline T4b (dekripsi $Z_i$ vs residu kuadrat Pratapa & Essex dengan ambang tertanam di KeyGen) perlu ditegaskan.
4. **R4 (Mayor — konsistensi $Q = B(N+2)$ vs $B \cdot N$ dan makna $\lambda_s$ pada H2):** Menyelaraskan notasi total pemanggilan Enc2Share $Q = B(N+2)$ (atau $B(N+1+k)$) antara Ringkasan, §3c, dan Lampiran C, serta memperjelas apakah $\lambda_s$ di H2 (baris 169) target per pemanggilan atau target total union bound.

---

## 1. Verifikasi Tindak Lanjut T1–T10 (Mencocokkan Lampiran F v2)

| Temuan REV12 | Klaim Lampiran F v2 | Hasil Cek Aktual di `v2` | Status |
|---|---|---|---|
| **T1 (Kritis)** Padding positif dengan $w_{\min}/d$ salah; kendala $r \le v-1$ hilang | Diterima (B.3 ditulis ulang; titik buta utilitas; kesetaraan baru) | §3d:192–195 & B.3:395–410 memperbaiki rumus ke $T = \tau(u+v)/(1+\tau)$, $r^* = \lceil T \rceil - 1$, $0 \le r^* \le v-1$, $u \ge r^*+1$, syarat $v \ge \tau w_{\min}$, cabang $\tau v > w_{\min}$ tanpa dummy, dan titik buta utilitas $v < \tau w_{\min}$. (Kualifikasi minor klaim kesetaraan dicatat di R5.) | **TUNTAS** |
| **T2 (Kritis)** Urutan H0–H4 terbalik; CKG/kunci evaluasi & koalisi cloud+RS hilang; $\mathcal{F}_{\text{SPQ}}$ kontradiktif; reaktif | Diterima (§3c) | Urutan H1 MPC → H2 Enc2Share → H3 CKG + 13 kunci evaluasi (*circular security*) → H4 $\text{Enc}(0)$ benar; koalisi `cloud + klinisi + ≤ M−1 RS` ditambahkan; kolusi seluruh $M$ RS di luar model; pemeriksaan $\mathcal{F}_{\text{SPQ}}$ disyaratkan hanya bila ditegakkan di MPC; sifat reaktif & leakage indeks/RS/waktu dinyatakan. **Namun integrasi cek biner Q30 ke §3c:154 memunculkan celah baru R1(3)** (cloud memilih $r$ di bawah koalisi `cloud + klinisi`). | **SEBAGIAN (celah baru R1)** |
| **T3 (Kritis)** HybridPETs *out of scope*, jeda 1 hari, post-proceedings Okt | Diterima (HybridPETs dihapus; Crossref 22 Okt 2025 dicek) | §5:246–248 & Lampiran A:351 mencabut HybridPETs dari seluruh jalur dengan alasan resmi dan preseden Crossref terverifikasi (`10.1007/978-3-032-01799-4`, 22 Okt 2025). | **TUNTAS** |
| **T4 (Mayor)** Tanpa kontinjensi pasca-25 Mar; jadwal §5 vs D; AICT ≠ LNCS; hadir fisik | Diterima (satu garis waktu; pohon 3 jalur; G-t AICT & biaya hadir) | §5:238–274, §7.1 #3:300–304, Lampiran D:473: satu garis waktu tunggal, pohon 3 jalur jujur atas risiko keluar Tahun 1, pertanyaan AICT/ACM DL/SCITEPRESS & dana/visa hadir fisik masuk G-t. | **TUNTAS** |
| **T5 (Mayor)** AF vs carrier diploid; asimetri positif palsu; asumsi tersembunyi; abort D6 | Diterima (B.2, asumsi, Mode A/B, group testing, D6 publik) | §3d:189–199 & Lampiran B:371–393, 410, 419: rumus diploid $2\text{AF}-\text{AF}^2 \approx 2\text{AF}$, asimetri positif palsu & runtuhnya PPV, daftar asumsi eksplisit, Mode A vs B, *group testing*, dan pembatasan D6 ke referensi publik seluruhnya tepat. | **TUNTAS** |
| **T6 (Mayor)** Faktor $B \cdot N$, non-overflow, $t$ MPC vs $\log_2 q/n$, masking seluruh $\mathcal{R}_t$, malicious vs semi-honest | Diterima dengan catatan (§3c tabel kanal) | §3a:110–111, §3c:178–181, Lampiran E #4:490 mencakup $Q = B \cdot N$ (+2 per kueri), non-overflow $\le 2^{-\lambda_c}$, desain bersama $t/\log_2 q/n$, kewajiban masking seragam seluruh $\mathcal{R}_t$ di OpenFHE manual, pemisahan semi-honest vs malicious CPA^D, dan label sumber non-`experiments/results/` untuk `218`/`16384`. (Konsistensi notasi $Q$ & $\lambda_s$ dicatat di R4.) | **TUNTAS** |
| **T7 (Mayor)** J1 30 Apr mepet; IEEE Access bukan major revision; G-g/G-k hilang | Diterima (target ≤ 31 Mar / 15 Apr; situs resmi IEEE Access; G-g/G-k) | Target maju ke ≤ 31 Mar (maks 15 Apr), G-g (±18 Des) & G-k (±22 Jan) masuk Lampiran D, kutipan proses biner & 4–6 minggu akurat. **Namun baris 321 keliru menyatakan submit akhir Maret memberi ruang *dua kali* resubmit** (padahal *IEEE Access* membatasi hanya **1× resubmit**, lihat R2). | **SEBAGIAN (celah baru R2)** |
| **T8 (Mayor)** G-c vs ClinVar; prasyarat WP2; TPR+FPR; WP-LIT2 | Diterima (G-c dibuka; K1/K3/P4; TPR+FPR+ablation $k$; T0 gerbang) | §5:266–269, §7.1 #8:309, §7.3 K8:338, B.5:417–418, Lampiran D:447–448, 462: G-c tetap dibuka (maks 5 SNV/gen `ARSA` dicek), prasyarat WP2 K1/K3/P4 eksplisit di WP1b ringkas, TPR+FPR+ablation $k$ + split individu masuk B.5, T0 menjadi gerbang sebelum draf di semua skenario. | **TUNTAS** |
| **T9 (Minor)** ICCE-TW Xplore, CSF, AsiaCCS | Sebagian (ICCE-TW bersyarat sesuai koreksi koordinator; CSF dibaca; AsiaCCS dari REV12) | §5:232–236 & Lampiran A:353, 355, 357: kutipan bersyarat ICCE-TW (*"submitted for possible inclusion into IEEE Xplore ... bukan jaminan"*) sangat akurat dan tepat memperbaiki redaksi REV12; CSF 2027 dibaca langsung (13–17 Sep Tokyo, gugur); AsiaCCS posters TBA + ACM DL/APC OA tercatat dengan atribusi jelas. | **TUNTAS** |
| **T10 (Minor)** Notasi $s \to c$, kerabat $\approx 50\%$, JPT $L=4096$, legenda gap, G-q/G-r, label SYNTHETIC, path lengkap | Diterima | Seluruh 7 butir diperbaiki (B.3:408 `c`; B:374 `≈50%`; B.1:383 JPT $L=4096$; Lampiran C:424–429 legenda; Lampiran D:457 G-q/G-r; B.5:420 `..._SYNTHETIC_...`; path lengkap baris 94 & 381). | **TUNTAS** |

---

## 2. Kesetiaan pada Keputusan Q30 dan Verifikasi Konflik K1–K9 (§7.3)

1. **Kesetiaan terhadap `REFOCUS1_addendum_Q30_C1_design_comparison.md`:** **SETIA PENUH.**
   - Isi C1 v2 (Ringkasan #2, §2 RQ1a, §3a–§3b) memuat persis 4 pilar Q30: (i) BFV single-key depth 1 + kebijakan kueri yang ditegakkan sistem (`|q|` hitung ulang, cek biner acak, `w_min`, `τ_min > 1/w_min`, Query Budget `B`); (ii) komparasi BFV SIMD vs HE aditif (Paillier/OU, setting Pratapa & Essex 2024) pada data 1000G & fungsi identik (ms, KB, depth, siapa-melihat-apa; TEE kualitatif; **tanpa MP-SPDZ** agar >70% materi baru J1 terjaga; tabel kualitatif literatur pindah ke J3-A); (iii) serangan probe 1 bit diturunkan ke motivasi (1 paragraf + 1 angka E1); (iv) model ancaman C1 menjadikan klinisi penanya jahat sebagai musuh utama, cloud hanya melihat ciphertext, dan keterbatasan single-key (RS pemegang kunci melihat $Z_i$, slot $1..n-1$, dan `q`) ditulis jujur.
   - Rencana task T0, WP1b ringkas, T3 (E1/E2), T4 (E3), T4b (Paillier/OU), dua skenario venue (A security dulu vs B ICCE-TW dulu), dan gerbang baru venue J1 (`G-y`: IEEE Access vs JISA / Computers & Security) seluruhnya hadir.
2. **Audit konflik K1–K9 (§7.3, baris 327–339):** **SELURUH 9 KONFLIK DINYATAKAN BENAR DAN TRANSPARAN.**
   - **K1** (penegak di single-key adalah RS pemegang kunci, bukan cloud): **Benar.**
   - **K2** (cek biner hanya memvalidasi nilai plaintext `q`, bukan ciphertext malformed CPA^D): **Benar.**
   - **K3** ($\tau_{\min} > 1/w_{\min}$ menaikkan pengetahuan awal, tidak menutup kebocoran): **Benar** (dengan kualifikasi R5).
   - **K4** (komparasi BFV vs HE aditif = *trade-off*, HE aditif bisa lebih cepat pada vektor jarang `pt×ct` namun tak bisa cek biner & outsourcing dua sisi): **Benar** (diperkuat lagi oleh R3).
   - **K5** (benturan kriteria notifikasi ≤ Mar vs Skenario B ICCE-TW 1 Apr + preseden Xplore): **Benar.**
   - **K6** (beban jadwal J1 + pemangkasan DP-SVT/$N=10.000$ + G-g/G-k): **Benar** (dengan koreksi 1× resubmit *IEEE Access* di R2).
   - **K7** (serangan turun ke motivasi menurunkan risiko novelty): **Benar.**
   - **K8** (G-c tidak bisa ditutup meski addendum Q30 menduga bisa, karena data nyata `clinvar_chr22_PLP_REAL.md` hanya punya maks 5 SNV/gen di 1000G pada `ARSA`): **Benar & sangat tajam.**
   - **K9** (perubahan `CLAUDE.md` §3C dari klinisi mengirim `⟦|q|⟧` menjadi dihitung server harus lewat G-x): **Benar.**

---

## 3. Temuan Baru pada v2 (Kritis / Mayor / Minor)

### KRITIS

#### R1 — Empat celah teknis & keamanan pada `cek biner acak` (`⟦Σ r_j(q_j² − q_j)⟧`) di C1 dan J1
- **Tingkat:** Kritis
- **Lokasi:** `security_refocus_proposal_v2_2026-11-27.md`, baris 28–29 (Ringkasan), baris 102–103 & 113–114 (§3a), baris 152–155 & 163 (§3c), baris 491 (Lampiran E #5).
- **Bukti:**
  1. **Gagal *noise overflow* `0/10` di OpenFHE 1.6.1 pada urutan harfiah `(q² − q) · r`, teratasi oleh urutan `(r ⊙ q) ⊙ (q − 1)`:**
     - Baris 103 & 113–114 menulis cek `⟦Σ_j r_j(q_j² − q_j)⟧` sebagai depth 1 dan menandai `[PERLU VERIFIKASI di T4]` apakah perkalian dengan plaintext `r` menambah level.
     - **Verifikasi langsung kami di OpenFHE 1.6.1** (`HEStd_128_classic`, `n = 8192`, `depth = 1`, $\log_2 q = 120$):
       - Urutan harfiah `EvalMult(EvalSub(EvalMult(ct_q, ct_q), ct_q), pt_r)` + 12+1 rotasi: pada `t = 65537` lolos `10/10`, tetapi pada default **`t = 1.032.193` GAGAL TOTAL (`valid = 0/10`, `invalid = 0/10`)** akibat *noise overflow* (karena `INTT(r)` padat berkoefisien $\sim \pm t/2$ mengalikan noise besar pasca-`ct×ct`, sama seperti kegagalan `×e₀` di OFHE1 v2!). Baru lolos `10/10` pada `depth = 2` ($\log_2 q = 180$, ukuran ct +50%).
       - **Urutan alternatif yang menghemat depth:** **`EvalMult(EvalMult(ct_q, pt_r), EvalSub(ct_q, 1))`** (mengalikan ciphertext segar `ct_q` dengan `pt_r` *terlebih dahulu*, baru 1× `ct × ct` dengan `ct_q − 1`) **LOLOS `20/20`** pada `t = 1.032.193, depth = 1, log2 q = 120`, baik untuk kueri biner valid (`20/20`) maupun kueri jahat acak padat di $\mathbb{F}_t^{8192}$ (`20/20`)!
  2. **Serangan dummy bebas-tabrakan lewat slot tak-terpakai `4096..8191` pada $L = 4096$:**
     - Baris 102 menjumlahkan `⟦q⟧` dengan **12 rotasi + 1 automorfisme** (seluruh $n = 8192$ slot), sementara baris 103 hanya menguji $q_j \in \{0,1\}$ pada semua $n$ slot.
     - Pada $L = 4096$, vektor basis data $\mathbf{x}_i$ berisi `0` pada baris 2 (slot `4096..8191`). Klinisi jahat dapat mengisi `1` pada $w_{\min} - 1$ slot di `4096..8191` dan `1` pada 1 lokus target $j < 4096$: **lolos cek biner** ($1 \in \{0,1\}$), **lolos $w_{\min}$** (karena `|q|` ikut menjumlahkan baris 2), dan menghasilkan **dummy pasti-nol 100% bebas tabrakan** (melumpuhkan pertahanan *false positive* B.2)! Secara umum untuk sembarang $L < n$, slot padding $j \ge L$ wajib dipaksa $0$ (bukan sekadar $\{0,1\}$).
  3. **Pelanggaran model ancaman J1 saat `cloud + klinisi` berkolusi:**
     - Baris 103 (C1) menetapkan **cloud** memilih $r \in \mathbb{F}_t^n$ (ini pun mensyaratkan asumsi eksplisit di §3a bahwa cloud tidak berkolusi dengan klinisi jahat).
     - Di J1, baris 163 secara eksplisit memasukkan **`cloud + klinisi + ≤ M−1 RS`** ke dalam kelas lawan, namun baris 154 tetap menulis `⟦cek⟧` dihitung cloud tanpa mengubah sumber keacakan $r$! Jika cloud berkolusi dengan klinisi, mereka dapat memilih $r$ ortogonal terhadap $(q^2 - q)$ (atau $r = 0$) dan melewati cek biner dengan peluang 1.
  4. **Soundness $1/t$ ($2^{-16}$ / $\approx 2^{-20}$) tidak *negligible* tanpa pemotongan budget atau pengulangan:**
     - Secara aljabar, untuk $t$ prima dan $r \stackrel{\$}{\leftarrow} \mathbb{F}_t^n$ independen setelah $\mathbf{q}$ ditetapkan, peluang lolos tepat $= 1/t$ ($2^{-16}$ untuk $t=65537$, $\approx 2^{-19{,}98}$ untuk $t=1032193$) — **turunan baris 103 BENAR**.
     - Namun $2^{-16}$–$2^{-20}$ terlalu besar untuk keamanan kriptografis standar ($\le 2^{-40}$): bila kueri gagal tidak mengurangi budget $B$ (atau tidak mengunci akun), klinisi jahat dapat mencoba ulang hingga lolos.
- **Usulan perbaikan:**
  - (a) Tetapkan urutan evaluasi **`EvalMult(EvalMult(ct_q, pt_r), EvalSub(ct_q, 1))`** di spesifikasi §3a/T4 agar cek biner berjalan pada `depth = 1, log2 q = 120` di `t = 1.032.193` (tetap diverifikasi ulang di `experiments/results/` saat T4).
  - (b) Untuk $L = 4096$, hitung `|q|` dan cek biner hanya pada baris 1 (12 rotasi, tanpa *row-swap*), atau secara umum ($L < n$) gabungkan suku $\sum_{j=L}^{n-1} r_j q_j$ ke dalam cek linear agar slot $j \ge L$ wajib bernilai `0` (tetap 1 cek, soundness tetap $1/t$).
  - (c) Nyatakan eksplisit asumsi non-kolusi cloud–klinisi di C1 (§3a); di J1 (§3c), wajibkan $r$ dibangkitkan oleh komite RS secara kolektif ($r = \sum_{m=1}^M r^{(m)} \bmod t$) atau *public coin* Fiat–Shamir $H(\llbracket \mathbf{q} \rrbracket)$ sesudah $\llbracket \mathbf{q} \rrbracket$ diterima.
  - (d) Wajibkan kegagalan cek biner **menghabiskan budget $B$ / memicu blokir akun**, dan tawarkan opsi $k = 2$ cek acak independen di C1 ($t^{-2} \approx 2^{-40}$ pada $t=1.032.193$; di J1 prima $t \approx 60$ bit sudah memberi $2^{-60}$ dalam 1 cek).

---

### MAYOR

#### R2 — Kekeliruan kebijakan *IEEE Access* ("ruang dua kali resubmit") pada jadwal J1
- **Tingkat:** Mayor
- **Lokasi:** `security_refocus_proposal_v2_2026-11-27.md`, baris 320–321 (§7.2) dan baris 475–483 (Lampiran D).
- **Bukti:**
  1. Baris 317–319 mengutip akurat kebijakan *IEEE Access* (keputusan biner, rata-rata 4 minggu review, 4–6 minggu *submission-to-publication*, dan kategori *"Reject — Updates required before resubmission"*).
  2. Namun baris 320–321 menulis *"Satu resubmit masih muat; dua kali tidak. **Submit akhir Mar memberi ruang dua kali.**"* Berdasarkan pedoman resmi `ieeeaccess.ieee.org` (diverifikasi 2026-11-27), *IEEE Access* menerapkan **batas ketat satu kali resubmission**: *"Authors are only permitted to resubmit their article once"*—penolakan kedua bersifat permanen tanpa kesempatan resubmit lagi.
  3. Jadwal WP7 penuh pada Lampiran D baris 479–481 (25 Jan – 10 Mar untuk seluruh 3-RS MHE + Enc2Share + flooding + MP-SPDZ + LAN/WAN, lalu 15 hari untuk draf + review) sangat ketat; pemangkasan baris 483 (DP-SVT ke J2; $N=10.000$ opsional) sebaiknya dijadikan **baseline wajib J1**, bukan opsi darurat.
- **Usulan perbaikan:** Koreksi baris 320–321 bahwa *IEEE Access* hanya mengizinkan **1× resubmit**, sehingga keunggulan submit ≤ 31 Mar adalah penyangga terhadap varians review (6–8 minggu) dan waktu revisi 1× resubmit agar tetap online ≤ Sep 2027. Jadikan pemangkasan DP-SVT ke J2 sebagai keputusan lingkup J1 sejak awal.

---

#### R3 — Klaim "hitung ulang `|q|`" pada HE aditif (§3b:130) tidak mengamankan tanpa cek biner, dan definisi baseline T4b (Paillier/OU) perlu dipertegas
- **Tingkat:** Mayor
- **Lokasi:** `security_refocus_proposal_v2_2026-11-27.md`, baris 32 (Ringkasan), baris 123–133 & 141–146 (§3b).
- **Bukti:**
  1. Baris 130 mencatat untuk HE aditif: `|q| dihitung ulang: Bisa (perkalian semua ⟦q_j⟧)`. Meskipun $\prod_{j=1}^L \llbracket q_j \rrbracket = \llbracket \sum_j q_j \rrbracket$ benar secara aljabar, baris 129 baru menyatakan HE aditif **tidak bisa melakukan cek biner non-interaktif**. Tanpa bukti $q_j \in \{0,1\}$, klinisi jahat cukup mengirim $q_j = W \gg 1$ dan $q_{j'} = -(W - w_{\min}) \pmod{N_{\text{plain}}}$ sehingga jumlah $\sum_j q_j = w_{\min}$ **lolos cek `|q|`**, sementara $\langle \mathbf{q}, \mathbf{x}_i \rangle = W \cdot x_{i,j}$ tetap melanggar $\tau_{\min}$! Artinya, di HE aditif, hitung ulang `|q|` **tidak** menutup serangan norma palsu tanpa ZK/OR-proof biner per lokus ($\mathcal{O}(L)$ bukti & verifikasi).
  2. Pada baris 123 & 131, tabel menggabungkan *setting Pratapa & Essex 2024* (Okamoto–Uchiyama + residu kuadrat dengan ambang `t` tertanam di KeyGen, sehingga RS hanya melihat bit per rekam tetapi tidak mendukung $\tau$ waktu-kueri tanpa *re-keygen*) dengan perbandingan fungsi identik $Z_i$ (baris 118). Perlu ditegaskan di T4b apakah implementasi Paillier/OU: (a) hanya menghitung $\llbracket Z_i \rrbracket$ lalu didekripsi RS (setara model single-key BFV), atau (b) turut mengimplementasikan uji residu kuadrat Pratapa & Essex (dengan biaya *re-keygen* per $\tau$ berbeda).
- **Usulan perbaikan:** Koreksi sel baris 130 menjadi *"Secara aljabar bisa ($\prod \llbracket q_j \rrbracket$), tetapi **tidak aman** dari norma palsu/pembatalan tanpa bukti biner per lokus ($\mathcal{O}(L)$ ZK)"*—ini justru memperkuat keunggulan keamanan BFV di §3b. Tetapkan satu definisi baseline T4b yang tegas dan sebanding (*apples-to-apples*).

---

#### R4 — Inkonsistensi notasi $Q = B \cdot N$ vs $Q = B(N+2)$ dan ambiguitas $\lambda_s$ pada H2
- **Tingkat:** Mayor
- **Lokasi:** `security_refocus_proposal_v2_2026-11-27.md`, baris 37 (Ringkasan), baris 169 & 179 (§3c), baris 434 (Lampiran C).
- **Bukti:**
  1. Baris 179 menulis tepat `Q = B·N (+ 2 per kueri untuk cek kebijakan)`, yakni $Q = B(N+2)$ (atau $B(N+1+k)$ bila cek biner diulang $k$ kali), sementara baris 37 dan 434 hanya menulis `Q = B·N`.
  2. Baris 169 (H2) menulis *"Selisihnya statistik $\le Q \cdot 2^{-\lambda_s}$ melalui flooding"*, sedangkan baris 179 menulis *"union bound menambah $\log_2 Q$ bit"*. Jika $\lambda_s$ adalah target jarak statistik **total** atas $Q$ evaluasi (konvensi standar, misalnya $2^{-40}$ total), maka jarak per pemanggilan harus $\le 2^{-(\lambda_s + \log_2 Q)}$ sehingga totalnya $\le 2^{-\lambda_s}$ (bukan $Q \cdot 2^{-\lambda_s}$).
- **Usulan perbaikan:** Gunakan konsisten $Q = B(N+2)$ (atau $B(N+1+k)$) dan bedakan jelas simbol jarak per pemanggilan ($\lambda_{\text{per}} = \lambda_s + \log_2 Q$) vs jarak total ($\le 2^{-\lambda_s}$) di H2 dan tabel §3c.

---

### MINOR

#### R5 — Kualifikasi tepat pada klaim aljabar `"bisa ditemukan ⇔ bisa diprobe"`
- **Tingkat:** Minor
- **Lokasi:** `security_refocus_proposal_v2_2026-11-27.md`, baris 34–36 (Ringkasan), baris 192–195 (§3d), baris 333 (K3), dan baris 402–406 (Lampiran B.3).
- **Bukti:** Verifikasi menyeluruh independen kami (`w_min ∈ {1,5,10,20,50}`, `b ≤ 20`, `v ∈ [1,79]`, $L = 4096$, $w_{\max} = 500$) mengonfirmasi **0 ketidakcocokan** antara "dapat ditemukan", "dapat diprobe", dan $v \ge \tau w_{\min}$. Namun ada **3 kualifikasi eksak** yang perlu muncul konsisten di Ringkasan/K3 (bukan hanya di Lampiran B.3):
  1. Berlaku pada **$\tau$ yang sama** (jika klinisi memakai $\tau_{\text{clin}} > \tau_{\min}$ sementara penyerang memakai $\tau_{\min}$, rekam dengan $\tau_{\min} w_{\min} \le v < \tau_{\text{clin}} w_{\min}$ bisa diprobe pada $\tau_{\min}$ walau tak ditemukan pada $\tau_{\text{clin}}$);
  2. Membutuhkan ruang panel yang cukup untuk dummy saat $x_{i,j}=0$, yakni $w_{\min} + v - r^* \le L$ (selalu terpenuhi di rezim kita $w_{\max} = 500 \ll L = 4096$, tetapi secara umum gagal pada kasus ekstrem $w_{\min} = L$, terverifikasi dengan penyangkal $L = w_{\min} = 50, v = 20, \tau = 2/5$);
  3. Hanya berlaku untuk **penyerang K1 kuat** (mengetahui $v$ eksak + $r^*$ lokus positif eksak + dummy bersih).
- **Usulan perbaikan:** Tambahkan frasa kualifikasi singkat *"pada $\tau$ yang sama, untuk penyerang K1 dengan pengetahuan cukup"* di Ringkasan baris 36 dan K3 baris 333, serta catat syarat $w_{\min} + v - r^* \le L$ di B.3 baris 398.

---

#### R6 — Gerbang `G-i` dan `G-l` terlewat di tabel Lampiran D, dan pencampuran kode `T0–T5` vs `WP`
- **Tingkat:** Minor
- **Lokasi:** `security_refocus_proposal_v2_2026-11-27.md`, baris 266–270 (§5) dan baris 444–471 (Lampiran D).
- **Bukti:**
  1. Tabel Gerbang Lampiran D (baris 459–471) melewatkan **`G-i`** (izin commit — wajib per `COORDINATOR_PLAYBOOK.md` §7) dan **`G-l`** (split individu uji/tuning — padahal B.5 baris 418 masih mewajibkan pemisahan individu & `JPT ⊂ EAS`!).
  2. Pencampuran kode task addendum Q30 (`T0, T3, T4, T4b`) dengan kode WP (`WP1b, WP-SEC1, WP5–WP8`) membuat penamaan tidak seragam terhadap keputusan `@avip` Q15 ("nomor WP saja", `WORKPLAN.md` §5), dan kode `T1` di Q30 bertabrakan dengan kode temuan `T1` di REV12.
- **Usulan perbaikan:** Tambahkan baris `G-i` (tetap) dan `G-l` (tetap, disederhanakan ke split tuning/uji E2 & overlap JPT–EAS) di Lampiran D, serta petakan seluruh task T0–T5 ke kode WP tunggal saat menyusun WORKPLAN v3.

---

## 4. Tabel Cek Preseden Crossref, Venue Baru, dan Sumber (Akses 2026-11-27)

| Item yang Dicek di `v2` | Klaim di `v2` (Baris) | Hasil Verifikasi Langsung (2026-11-27) | Status |
|---|---|---|---|
| **ACNS 2025 main** (`10.1007/978-3-031-95761-1`) | `21 Jun 2025` (baris 226) | Crossref API: `type=book`, `created=[[2025, 6, 21]]` | **COCOK** |
| **ACNS 2026 main** (`10.1007/978-3-032-32560-0`) | `21 Jul 2026` (baris 226) | Crossref API: `type=book`, `created=[[2026, 7, 21]]` | **COCOK** |
| **ACNS Workshops 2025** (`10.1007/978-3-032-01799-4`) | `22 Okt 2025` (baris 227) | Crossref API: `type=book`, `created=[[2025, 10, 22]]` | **COCOK** |
| **IFIP SEC 2026** (`10.1007/978-3-032-27993-4`) | `2 Jun 2026` (baris 228) | Crossref API: `type=book`, `created=[[2026, 6, 2]]` | **COCOK** |
| **ICCE-Taiwan 2023** (`10.1109/icce-taiwan58799.2023`) | `31 Agu 2023` (baris 229–230) | Crossref API: `type=proceedings`, `created=[[2023, 8, 31]]` | **COCOK** |
| **ICCE-Taiwan 2024** (`10.1109/icce-taiwan62264.2024`) | `18 Sep 2024` (baris 229–230) | Crossref API: `type=proceedings`, `created=[[2024, 9, 18]]` (juga dicek koordinator) | **COCOK** |
| **ICCE-Taiwan 2025** (`10.1109/icce-taiwan66881.2025`) | `27 Okt 2025` (baris 229–230) | Crossref API: `type=proceedings`, `created=[[2025, 10, 27]]` | **COCOK** |
| **ICCE-Taiwan 2026** (`10.1109/icce-taiwan71481.2026`) | `24 Agu 2026` (baris 229–230) | Crossref API: `type=proceedings`, `created=[[2026, 8, 24]]` (juga dicek koordinator) | **COCOK** |
| **ICCE-TW 2027 Xplore** (`icce-tw.org/sguideline.html`) | *"submitted for possible inclusion..."* — bersyarat, bukan jaminan (baris 232–236, 355) | Sesuai kutipan resmi `sguideline.html` (diakses REV12) dan catatan koordinator | **COCOK** |
| **ESORICS 2027 / DBSec 2027** | `esorics2027.org` HTTP 522; `dbsec2027.github.io` 404 (baris 364) | Cek langsung: `esorics2027.org` timeout; `dbsec2027.github.io` HTTP 404 | **COCOK** |
| **IEEE Access proses review** (`ieeeaccess.ieee.org`) | Biner, rata-rata 4 minggu, 4–6 minggu *sub-to-pub*, *"Reject — Updates required"*, ruang **2× resubmit** (baris 316–321) | Akses langsung HTTP 403; indeks laman resmi `ieeeaccess.ieee.org` mengonfirmasi biner/4–6 mgg/kategori reject, **TETAPI membantah 2× resubmit** (*"only permitted to resubmit their article once"*) | **SELISIH (R2)** |
| **Pohon kontinjensi 3 jalur** (§5:238–261) | (a) ACNS 21 Jan → 25 Mar; (b) ICCE-TW 29 Jan → 1 Apr; (c) IFIP SEC 15 Des → 18 Feb (tak cocok Q30); HybridPETs dihapus; larangan submit ganda | Logika larangan submit ganda, ketiadaan cadangan terverifikasi pasca-25 Mar, dan alasan menolak jalur (c) untuk isi Q30 **konsisten dan akurat**. | **COCOK** |

---

## 5. Audit Disiplin Sumber (Butir 4 REV12b)

- **Eksistensi path:** **15/15** path berkas/direktori repo di v2 terverifikasi ada (`True`).
- **Disiplin angka:** Seluruh angka data berasal dari `experiments/results/` (WP1, ClinVar, OFHE1 v2) dan cocok persis. Angka di luar `experiments/results/` (cek aljabar 40.448 kasus di B.3:405–406; angka review `log2 q ≤ 218` dan `depth 4 → n=16384` di §3c:180 & Lampiran E #4) diberi penafian eksplisit *"bukan `experiments/results/`"*.
- **DOI/PMCID & sitasi:** **0 DOI/PMCID karangan** (seluruh 8 DOI Crossref di §5 terverifikasi valid; paten `US 11,750,364 B2` cocok `CLAUDE.md` §4 #10). Seluruh sitasi cocok dengan `CLAUDE.md` §4 atau diberi tanda `[PERLU VERIFIKASI]` (Lampiran E #2).
- **Larangan klaim kebaruan serangan:** Dipatuhi penuh (§3d:185–186, §7.2:313, Lampiran E #1).

---

## Perintah Verifikasi yang Dijalankan (Read-Only)

1. `git status --short -- research_management/ internal_review/ && wc -l research_management/reports/security_refocus_proposal_v2_2026-11-27.md` — memastikan berkas v2 (`513` baris) dan v1 terarsip di `_archive/`.
2. Uji langsung cek biner acak di OpenFHE 1.6.1 (`~/.venvs/doctoral-openfhe/bin/python -I`, `HEStd_128_classic`, `n = 8192`):
   - Urutan harfiah `(q⊙q − q) · r` + 12+1 rotasi: `t=65537 depth=1` (`10/10`), **`t=1032193 depth=1` (`valid 0/10, invalid 0/10` — GAGAL)**, `t=1032193 depth=2` (`10/10`).
   - Urutan alternatif `(r ⊙ q) ⊙ (q − 1)` + 12+1 rotasi: `t=65537 depth=1` (`10/10`), **`t=1032193 depth=1` (`valid 20/20, malicious_dense 20/20` — LOLOS)**.
3. Verifikasi aljabar menyeluruh Python (`fractions.Fraction`) atas klaim `"bisa diprobe ⇔ bisa ditemukan ⇔ v ≥ τ·w_min"` (`w_min ∈ {1,5,10,20,50}`, `b ≤ 20`, `v ∈ [1,79]`, $L=4096$, $w_{\max}=500$): **0 ketidakcocokan**, ditambah uji penyangkal batas $L = w_{\min} = 50, v = 20, \tau = 2/5$.
4. Pengecekan langsung `api.crossref.org` atas seluruh 8 DOI prosiding di v2 §5 (8/8 `OK` dan tanggal `created` cocok persis), pengecekan URL (`esorics2027.org`, `dbsec2027.github.io`, `ieeeaccess.ieee.org`), pencarian web kebijakan resmi resubmission *IEEE Access*, serta audit otomatis seluruh 15 path, pengidentifikasi DOI/PMCID, dan baris sitasi v2.
