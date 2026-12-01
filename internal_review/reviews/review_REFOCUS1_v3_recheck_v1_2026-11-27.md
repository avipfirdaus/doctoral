# REV12c — Cek Ulang Ke-2 Usulan Fokus Ulang Security v3 (Patch R1–R6), 2026-11-27

> **Peran:** Thread review independen Antigravity (read-only di seluruh repo selain berkas ini; tidak ada commit/push).
> **Yang direview:** `research_management/reports/security_refocus_proposal_v3_2026-11-27.md` (595 baris; v2 di `_archive/research_management/reports/security_refocus_proposal_v2_2026-11-27.md`).
> **Dasar cek ulang:** temuan R1–R6 di `internal_review/reviews/review_REFOCUS1_v2_recheck_v1_2026-11-27.md` (REV12b) dan Lampiran G v3.
> **Acuan proyek:** `CLAUDE.md` (§3–§4, §5D, §7), `research_management/WORKPLAN.md` v2, `research_management/STATUS.md`, `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md`, dan `experiments/results/gap_analysis_C1_J1_v1_2026-11-10_sources/j1_threat_model_table.md`.

---

## Putusan: **TERIMA DENGAN REVISI** *(0 Kritis; seluruh R1–R6 tertutup — hanya 1 koreksi faktual mayor terlokalisasi C1 + 4 minor ringan C2–C5)*

**Ringkasan penilaian:**
Patch v3 menangani **seluruh enam temuan REV12b (R1–R6)** secara tuntas, disiplin, dan matang:
- Desain ulang cek biner $\sum_j (r_j q_j)(q_j - m_j)$ benar secara aljabar (soundness eksak $1/t$ per cek, peluang lolos total $\le B \cdot t^{-k}$, tetap Multiplicative Depth = 1, dan menutup serangan slot tak terpakai $j \ge L$).
- Analisis tambahan penulis terhadap Fiat–Shamir $r = H(\llbracket \mathbf{q} \rrbracket)$ (serangan *offline grinding* via re-randomisasi ciphertext sehingga butuh $k \cdot \log_2 t \ge 128$, yakni $k \ge 7$ pada $t \approx 2^{20}$ dan $k \ge 3$ pada $t \approx 2^{60}$) **100% benar secara kriptografis** dan memperkuat pilihan koin publik interaktif komite di J1.
- Pemetaan `T0–T5 → WP` (Q15), penambahan `G-i`/`G-l`, penyelarasan $Q = B(N+2)$ & $\lambda_s$, koreksi batas 1× resubmit *IEEE Access*, serta disiplin sumber (angka REV12b dicatat jujur belum di `experiments/results/`, 0 DOI/PMCID karangan, 0 klaim kebaruan) seluruhnya **LULUS**.

Satu-satunya hal yang masih perlu ditambal sebelum naskah dibawa ke Sensei/asisten Sensei adalah **1 kontradiksi faktual mayor terlokalisasi (C1)** di paragraf baru baseline sekunder WP4b (§3b baris 180–182) yang membalik peran pemegang kunci pada Pratapa & Essex (2024) (bertentangan dengan `CLAUDE.md` §4 #9, catatan teks penuh di repo, dan baris 169 v3 sendiri), ditambah **4 perapian minor (C2–C5)**.

---

## 1. Verifikasi Penutupan R1–R6 (Cocokkan Lampiran G v3)

| Temuan REV12b | Klaim Lampiran G v3 | Verifikasi Aktual di `v3` | Status |
|---|---|---|---|
| **R1(1)** Urutan cek biner harfiah gagal noise di `t=1032193, depth=1` | Diterima sbg desain; angka REV12b belum fakta; diuji di WP10/WP4 | §3a:136–140, Lampiran E #5:559. Urutan `(r⊙q)⊙(q−m)` diadopsi; angka `0/10` vs `20/20` diberi atribusi eksplisit *"Menurut REV12b ... belum ada di `experiments/results/`"* dan dijadwalkan ulang di WP10/WP4. | **TERTUTUP** |
| **R1(2)** Slot tak terpakai (`j ≥ L`) sebagai dummy bebas tabrakan | Diterima (mask `m_j`: 1 di panel, 0 di luar panel) | Ringkasan:43, §3a:116–117, 130–135. Mask `m_j` memaksa $q_j = 0$ untuk $j \ge L$ dalam 1 cek yang sama (berlaku untuk sembarang $L < n$); alternatif baris-1-saja dicatat. | **TERTUTUP** |
| **R1(3)** Cloud tidak boleh memilih `r` di bawah koalisi `cloud + klinisi` | Diterima + analisis Fiat–Shamir | §3a:141–147, §3c:203. C1: RS pemegang kunci atau cloud dengan asumsi eksplisit non-kolusi; J1: koin publik komite (komitmen lalu buka sesudah `⟦q⟧` diterima), cloud dilarang memilih `r`; analisis *grinding* Fiat–Shamir tepat. | **TERTUTUP** |
| **R1(4)** Soundness `1/t` tidak *negligible* | Diterima (potong budget, kunci akun `f`, opsi `k=2`, batas `≤ B·t^−k`) | §3a:117, 120, 148–152. Semua mekanisme dan batas `≤ B·t^−k` (serta `±2^−52..2^−60` di J1) dicantumkan benar. | **TERTUTUP** |
| **R2** *IEEE Access* hanya 1× resubmit; DP-SVT ke J2 sbg baseline | Diterima (kutip resmi; baseline J1 tanpa DP-SVT) | §7.2:369–377, §7.3 K6:389, Lampiran D:511, 551. Kutipan resmi akurat; *"ruang dua kali"* dihapus; DP-SVT ke J2 & `N=10.000` opsional jadi baseline J1. *(1 sisa redaksi minor `J1/J2` di §7.1 #5:355, lihat C3.)* | **TERTUTUP** |
| **R3** Hitung ulang `|q|` di HE aditif tidak aman; definisi baseline WP4b | Diterima (koreksi tabel §3b + definisi baseline utama & sekunder) | §3b:168, 174–183. Sel tabel §3b dan baseline utama Paillier/OU sudah tegas dan benar. **Namun paragraf pembanding sekunder Pratapa & Essex (baris 180–182) membalik peran pemegang kunci (temuan baru C1) dan baris 177 mencampur notasi aditif/multiplikatif (C2).** | **TERTUTUP UNTUK BASELINE UTAMA (celah faktual baru C1 di sekunder)** |
| **R4** `Q = B·N` vs `B(N+2)`; ambiguitas `λ_s` | Diterima (`Q = B(N+2)` / `B(N+1+k)`; `λ_s` total) | Ringkasan:51, §3c:218, 228, §4:255, Lampiran C:490, Lampiran D:510. Seragam di seluruh bagian dan membedakan jelas jarak total $\le 2^{-\lambda_s}$ vs per pemanggilan $\le 2^{-(\lambda_s + \log_2 Q)}$. | **TERTUTUP** |
| **R5** Kualifikasi `"bisa diprobe ⇔ bisa ditemukan"` | Diterima (`τ` sama, K1 kuat, `u+v−r* ≤ L`, kasus `τ_klin > τ_min`) | Ringkasan:50, §3d:242, §7.3 K3:386, B.3:451–462. Kualifikasi konsisten dari Ringkasan sampai Lampiran B.3; penyangkal batas `L = w_min = 50` dicatat jujur. | **TERTUTUP** |
| **R6** `G-i`, `G-l` hilang; label `T0–T5` vs WP | Diterima (tabel pemetaan WP Q15, `G-i`/`G-l`, `REV12-Tn`) | Lampiran D:498–540. Seluruh 0 kebocoran label lama `T0–T5`/`WP-ATK..` di luar tabel pemetaan/riwayat; `G-i` & `G-l` hadir. *(4 perapian sinkronisasi minor di §5/§7.1/Lampiran D, lihat C3.)* | **TERTUTUP** |

---

## 2. Audit Poin (2)–(5) REV12c

### Poin (2) — Desain cek biner baru $\sum_j (r_j q_j)(q_j - m_j)$ (§3a:129–152)
- **Soundness $1/t$ per cek:** **BENAR.** Karena $t$ prima ($\mathbb{F}_t$ adalah lapangan tanpa pembagi nol maupun elemen nilpoten tak nol):
  - Untuk slot panel $j < L$ ($m_j = 1$): $q_j(q_j - 1) \equiv 0 \pmod t \iff q_j \in \{0, 1\} \pmod t$.
  - Untuk slot tak terpakai $j \ge L$ ($m_j = 0$): $q_j^2 \equiv 0 \pmod t \iff q_j \equiv 0 \pmod t$.
  - Bila ada minimal satu slot $j^*$ yang melanggar, $d_{j^*} = q_{j^*}(q_{j^*} - m_{j^*}) \not\equiv 0 \pmod t$. Untuk $r \stackrel{\$}{\leftarrow} \mathbb{F}_t^n$ independen yang dipilih setelah $\mathbf{q}$ ditetapkan, tepat 1 dari $t$ nilai $r_{j^*}$ membuat $\sum_j r_j d_j \equiv 0 \pmod t$, sehingga peluang lolos per cek **tepat $1/t$**.
- **Peluang lolos total $\le B \cdot t^{-k}$:** **BENAR** (union bound atas maksimal $B$ percobaan adaptif dengan $k$ cek independen per kueri, asalkan setiap kegagalan memotong budget $B$; dengan kunci akun setelah $f$ kegagalan pada baris 149, batas lebih ketatnya $\le \min(B, f) \cdot t^{-k}$). Aritmetika $t = 1.032.193, k=2 \implies \approx 2^{-40}$ ($2^{-39,95}$), $t = 65.537, k=2 \implies 2^{-32}$, dan $t \approx 2^{52}\text{–}2^{60}, k=1 \implies 2^{-52}\text{–}2^{-60}$ semuanya **tepat**.
- **Siapa memilih $r$ (C1 vs J1):** **TEPAT & KONSISTEN.** Di C1, RS pemegang kunci memilih $r$ (atau cloud di bawah asumsi eksplisit non-kolusi cloud–klinisi). Di J1, komite RS membangkitkan koin publik $r = \sum_m r^{(m)} \bmod t$ lewat komitmen lalu pembukaan setelah $\llbracket \mathbf{q} \rrbracket$ diterima (mencegah bias oleh $M-1$ RS korup sekaligus meniadakan kendali cloud yang boleh berkolusi dengan klinisi).
- **Multiplicative Depth = 1:** **BENAR secara sirkuit.** `pt×ct` (`r ⊙ q`, depth 0) + `ct − pt` (`q − m`, depth 0 — pengurangan plaintext tidak menambah kedalaman perkalian walau `m` bukan konstanta saat $L < n$) + 1× `ct×ct` (`(r⊙q) ⊙ (q − m)`, **depth 1**) + 12 rotasi + 1 automorfisme (depth 0), paralel/terpisah dari jalur `⟨q, x_i⟩`. Perilaku noise empiris dengan mask `m ≠ 1` dijadwalkan tepat di WP10/WP4 (tidak diuji ulang di sesi ini sesuai arahan).

### Poin (3) — Klaim Fiat–Shamir $r = H(\llbracket \mathbf{q} \rrbracket)$ (§3a:145–147)
- **VERDICT: BENAR SECARA KRIPTOGRAFIS & SANGAT TAJAM.**
- Klinisi jahat mengetahui vektor $\mathbf{q}$ (dan $d_j = q_j(q_j - m_j) \bmod t$) dalam plaintext serta memegang $pk$ publik, sehingga dapat mere-randomisasi $\llbracket \mathbf{q} \rrbracket$ secara *offline* (menambah $\text{Enc}_{pk}(0)$ segar atau mengenkripsi ulang dengan keacakan baru), menghitung $r = H(\llbracket \mathbf{q} \rrbracket)$, dan memeriksa lokal apakah $\sum_j r_j d_j \equiv 0 \pmod t$ tanpa berinteraksi dengan server.
- Ekspektasi jumlah percobaan *offline* adalah $t^k$: pada $k = 1$, $t \in \{65537, 1032193\}$ hanya butuh $2^{16}\text{–}2^{20}$ percobaan (seketika di CPU/GPU).
- Agar tahan *grinding* pada keamanan komputasional 128 bit, memang wajib $k \cdot \log_2 t \ge 128$:
  - $t = 1.032.193$ ($\log_2 t \approx 19{,}98$): $\lceil 128 / 19{,}98 \rceil = \mathbf{7}$ ($k \ge 7$ → $139{,}8$ bit; $k=6$ hanya $119{,}9$ bit). **COCOK.**
  - $t \approx 2^{60}$: $\lceil 128 / 60 \rceil = \mathbf{3}$ ($k \ge 3$ → $180$ bit; $k=2$ hanya $120$ bit). **COCOK.**
- Kesimpulan penulis bahwa koin publik interaktif jauh lebih hemat daripada Fiat–Shamir pada $t$ kecil–menengah **sepenuhnya tepat**.

### Poin (4) — Pemetaan `T0–T5 → WP` dan gerbang `G-i` / `G-l` (Lampiran D:496–552)
- Pemetaan `T0/WP-LIT2 → WP9`, `T1 → WP1b`, `T2 → WP10`, `T3/WP-ATK1/DEF1 → WP4a`, `T4/E3 → WP4`, `T4b → WP4b`, `T5 → WP5+WP6`, `WP-SEC1 → WP7a` selaras dengan keputusan `@avip` Q15 ("nomor WP saja") dan bersih dari kebocoran label lama di seluruh isi dokumen.
- `G-i` (izin commit) dan `G-l` (split tuning vs uji E1/E2 dengan `JPT ⊂ EAS`) sudah masuk ke tabel Gerbang Lampiran D.
- Terdapat 4 ketidakcocokan kecil sinkronisasi ketergantungan/daftar gerbang antar-bagian (dicatat pada Temuan Minor **C3**).

### Poin (5) — Disiplin sumber dan larangan klaim kebaruan
- **LULUS PENUH.** Seluruh 16 path penuh di v3 terverifikasi ada; tepat 8 DOI Crossref (sudah diverifikasi 8/8 di REV12b, 0 DOI/PMCID baru atau karangan); angka uji OpenFHE REV12b (`0/10` vs `20/20`) diberi atribusi jujur *"Menurut REV12b ... belum ada di `experiments/results/`"*; tidak ada angka eksperimen baru tanpa sumber; tidak ada klaim kebaruan serangan maupun cek biner acak (keduanya bertanda `[PERLU VERIFIKASI]` menunggu WP9 di Lampiran E #1).

---

## 3. Temuan Tersisa pada v3 (0 Kritis / 1 Mayor / 4 Minor)

### MAYOR

#### C1 — Kontradiksi faktual pemegang kunci pada pembanding sekunder Pratapa & Essex (2024)
- **Tingkat:** Mayor
- **Lokasi:** `security_refocus_proposal_v3_2026-11-27.md`, §3b baris 179–182 (bertentangan dengan baris 169 di dokumen yang sama).
- **Bukti:**
  - Baris 180–182 menulis untuk setting asli Pratapa & Essex (2024): *"Di sana **penanya memegang kunci**, pemilik DB menghitung di atas plaintext ... Akibatnya **penanya hanya mendapat bit** ... [ANALISIS] Di setting itu, **pemilik DB tidak bisa mendekripsi `⟦|q|⟧`**."*
  - Ini **bertentangan langsung** dengan tiga sumber primer repo yang dirujuk sendiri oleh v3 (serta baris 169 v3!):
    1. `CLAUDE.md` §4 #9 (baris 114): *"hospital decrypts and learns the bit per record"*.
    2. `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md` (baris 17, baca teks penuh §5.1): *"Rumah sakit mendekripsi nilai tersamar dan memperoleh bit per rekaman; pengguna dan rumah sakit sama-sama tahu rekaman mana yang cocok."*
    3. `experiments/results/gap_analysis_C1_J1_v1_2026-11-10_sources/j1_threat_model_table.md` (baris 18, 115): *"Okamoto–Uchiyama key (threshold t fixed at keygen); hospital decrypts blinded value | Hospital gets the per-record bit"* dan *"bit output with hospital key"*.
    4. Baris 169 v3 sendiri: *"Pratapa & Essex: residuositas kuadrat, t dimasukkan ke pembangkitan kunci; **RS mendapat bit per rekam**."*
  - Jika pernyataan baris 180–182 dibiarkan saat berdiskusi dengan Sensei/asisten Sensei, kontradiksi antara tabel baris 169 dan teks 11 baris di bawahnya akan langsung terlihat.
- **Usulan perbaikan:** Koreksi baris 180–182 agar konsisten dengan `CLAUDE.md` §4 #9 dan `pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md:17` (RS memegang kunci OU & mendekripsi nilai tersamar sehingga memperoleh bit per rekaman, dengan ambang $t$ tertanam saat KeyGen sehingga $\tau$ waktu-kueri butuh *re-keygen*; dan jika detail siapa mengenkripsi/menegakkan `|q|` di §5.1 Pratapa & Essex ingin dianalisis lebih jauh, tandai `[PERLU VERIFIKASI]` terhadap teks penuh saat WP9).

---

### MINOR

#### C2 — Campuran notasi aditif/multiplikatif pada rumus Paillier (baris 177), rincian biaya $k$ cek (baris 150), dan tabrakan simbol `c` (baris 130)
- **Tingkat:** Minor
- **Lokasi:** `security_refocus_proposal_v3_2026-11-27.md`, baris 130, 150, dan 177.
- **Bukti:**
  1. **Baris 177:** Menulis `⟦Z_i⟧ = (a+b)·Σ_{j∈supp(x_i)} ⟦q_j⟧ − a·(∏_j⟦q_j⟧ · Enc(|x_i|))`, mencampur notasi homomorfik aditif (`Σ`, `−`) dengan notasi multiplikatif ruang ciphertext Paillier (`∏`, `·`) dalam satu persamaan.
  2. **Baris 150:** Menulis opsi $k = 2$ cek independen *"dengan biaya $k$ `ct×ct`"*. Lebih tepatnya biayanya $k\times$ seluruh alur cek (`pt×ct` + `ct×ct` + 13 rotasi + 1 dekripsi/Enc2Share per kueri—tetap $\mathcal{O}(1)$ terhadap $N$).
  3. **Baris 130:** Memakai simbol `c` untuk hasil cek biner, yang bertabrakan dengan `c = ⟨q, x_i⟩` pada Lampiran B baris 421.
- **Usulan perbaikan:** Seragamkan baris 177 ke notasi aditif `⟦Z_i⟧ = (a+b)·Σ_{j∈supp(x_i)} ⟦q_j⟧ − a·(Σ_{j=1}^L ⟦q_j⟧ + ⟦|x_i|⟧)` (dengan catatan kurung bahwa penjumlahan ciphertext di Paillier adalah perkalian mod $N^2$); lengkapi catatan biaya $k$ cek di baris 150; dan ganti `c` di baris 130 menjadi `chk` atau `γ`.

---

#### C3 — Empat ketidakcocokan kecil sinkronisasi ketergantungan WP & daftar gerbang antar-bagian
- **Tingkat:** Minor
- **Lokasi:** `security_refocus_proposal_v3_2026-11-27.md`, baris 313, 317–318 (§5), baris 355 & 358 (§7.1), dan baris 507–509 & 534 (Lampiran D).
- **Bukti:**
  1. `G-l` ditetapkan jatuh **±2 Des** di Lampiran D baris 534, tetapi belum ikut tercantum pada daftar gerbang ±2 Des di §5 langkah 1 (baris 313) maupun §7.1 #8 (baris 358).
  2. §7.1 #5 (`G-w`, baris 355) masih menulis *"DP-SVT ke J1/J2"*, padahal §7.2:377, §7.3 K6:389, dan Lampiran D:511, 551 sudah memindahkan DP-SVT ke **J2** sebagai baseline lingkup J1.
  3. Lampiran D baris 508 (`WP4b`) hanya mencantumkan *Butuh: Izin pasang pustaka*, melewatkan **`WP1b`** (padahal §3b:156 mensyaratkan panel dan latar REAL yang sama); dan baris 509 (`WP5 + WP6`) melewatkan **`WP4a`** (sumber angka motivasi E1 & kurva E2).
  4. Lampiran D baris 507 menyatakan `WP4` membutuhkan `WP10`, namun §5 baris 317–318 menjadwalkan `WP10` paralel bersama `WP4` mulai 12 Des (seharusnya `WP10`—uji kecil SYNTHETIC—dijalankan pada **3–11 Des** paralel dengan `WP1b`/`WP9`, sebelum `WP4` dimulai 12 Des).
- **Usulan perbaikan:** Selaraskan keempat titik kecil tersebut (tambah `G-l` di baris 313 & 358; ganti `J1/J2` → `J2` di baris 355; tambah `WP1b` di `WP4b` & `WP4a` di `WP5+WP6`; majukan `WP10` ke 3–11 Des di §5 langkah 2).

---

#### C4 — Batas ketat `min(B, f)·t^−k` dan catatan efisiensi PRG untuk koin publik J1
- **Tingkat:** Minor
- **Lokasi:** `security_refocus_proposal_v3_2026-11-27.md`, baris 143 dan 149–151 (§3a).
- **Bukti:**
  1. Baris 151 menulis batas `≤ B·t^−k` (benar dan konservatif); dengan kunci akun setelah `f` kegagalan (baris 149), batas lebih ketatnya adalah `≤ min(B, f)·t^−k`.
  2. Di baris 143 (koin publik komite $r = \sum_m r^{(m)} \bmod t$), dalam implementasi WP7a/WP7 tiap RS cukup berkomitmen lalu membuka *seed* 128-bit dan mengekspansi $r = \text{PRG}(\bigoplus_m \text{seed}_m)$ sehingga komunikasi koin publik berorde byte (bukan $n = 8192$ elemen $\mathbb{F}_t$ per RS per kueri).
- **Usulan perbaikan:** Tambahkan satu anak kalimat untuk `min(B, f)·t^−k` dan ekspansi PRG dari *seed* di §3a (atau langsung bawa ke brief WP7a).

---

#### C5 — Tiga nama berkas tanpa prefix folder di baris 391 dan 434
- **Tingkat:** Minor
- **Lokasi:** `security_refocus_proposal_v3_2026-11-27.md`, baris 391 (`clinvar_chr22_PLP_REAL.md`) dan baris 434 (`vcf_eas_filter_measure.md`, `vcf_all_filter_measure.md`).
- **Bukti:** Path lengkapnya sudah ditulis di tempat lain/awal kalimat yang sama (baris 246 & awal baris 434), namun mencantumkan path relatif penuh dari akar repo menjaga konsistensi penuh terhadap aturan rujukan path.
- **Usulan perbaikan:** Opsional—tulis path relatif penuh bila ada revisi v4/patch singkat.

---

## Perintah Verifikasi yang Dijalankan (Read-Only)

1. `wc -lc research_management/reports/security_refocus_proposal_v3_2026-11-27.md && ls -la _archive/research_management/reports/security_refocus_proposal_v2_2026-11-27.md` — mengonfirmasi v3 (`595` baris, `60.371` B) dan v2 terarsip di `_archive/`.
2. Audit Python otomatis atas `security_refocus_proposal_v3_2026-11-27.md`:
   - Seluruh 8 DOI Crossref identik dengan yang sudah diverifikasi 8/8 di REV12b; `0` DOI baru, `0` PMCID.
   - Seluruh 16 path penuh terverifikasi ada (`OK`); 3 nama berkas pendek di baris 391/434 merujuk berkas yang sudah ada di folder penuhnya (C5).
   - `0` kebocoran label lama `T0–T5`/`WP-ATK..` di luar konteks pemetaan/riwayat.
3. Pembacaan langsung `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md` dan `experiments/results/gap_analysis_C1_J1_v1_2026-11-10_sources/j1_threat_model_table.md` untuk memverifikasi peran pemegang kunci pada Pratapa & Essex (2024) (temuan C1).
4. Verifikasi aljabar & aritmetika manual atas cek biner $\sum_j (r_j q_j)(q_j - m_j)$, batas union bound $B \cdot t^{-k}$, serta batas *offline grinding* Fiat–Shamir $k \cdot \log_2 t \ge 128$ ($\lceil 128/19{,}98 \rceil = 7$; $\lceil 128/60 \rceil = 3$).
