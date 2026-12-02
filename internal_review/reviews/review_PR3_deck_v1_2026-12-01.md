# Review Independen REV19 — Deck, Naskah, dan Panduan Progress Report 3

- **Tanggal review:** 2026-12-01
- **Reviewer:** Antigravity Review Thread (Gemini 4 Neon XHigh, independen, read-only di seluruh repo selain berkas ini)
- **Brief acuan:** `research_management/task_specs/REV19_review_PR3_deck.md`
- **Konteks:** Rapat `@avip` dengan Sensei besok, 2026-12-02 pukul 12.00 JST (tanpa pembahasan venue/tenggat/kelulusan).
- **Berkas yang direview:**
  - `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` (26 slide; generator `presentations/generators/build_progress_report_3.js`, diverifikasi mutakhir terhadap PPTX via `mtime` dan ekstraksi XML seluruh 26 slide + speaker notes)
  - `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md` (182 baris)
  - `presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md` (351 baris)
- **Sumber verifikasi primer:** `CLAUDE.md` (§3–§4, §7), `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (§1–§7, Lampiran B–D), `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`, `experiments/results/wp1b_carrier_REAL_2026-12-01/`, `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/`, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/`, `experiments/results/maf_validation_REAL_2026-11-24/`, `experiments/results/maf_external_reference_REAL_2026-11-24/`, `experiments/results/maf_external_reference_v2_REAL_2026-11-25/`, `experiments/results/clinvar_chr22_REAL_2026-11-15/`, serta `internal_review/reviews/` (REV9, REV13, REV16, REV16b, REV17, REV18).

---

## 1. Putusan

**PUTUSAN: `TERIMA DENGAN REVISI` *(0 Kritis, 5 Mayor, 8 Minor)*.**

### Ringkasan Alasan Putusan
1. **Fondasi integritas data, sitasi, dan aturan "tanpa venue" sangat kuat (`0 Kritis`):**
   - **0 angka karangan:** Seluruh angka pada slide 2, 7–12, dan 15 terverifikasi cocok dengan sumbernya di `experiments/results/` atau `internal_review/reviews/` (`REV16`, `REV16b`, `REV17`, `REV18`), dengan label `REAL` / `SYNTHETIC` / `SYNTHETIC (reviewer)` / `SYNTHETIC_PILOT` / `ANALYSIS` / `PLAN` yang jelas.
   - **0 DOI karangan:** Seluruh **18 DOI** di Lampiran C (Slide 24) cocok persis karakter-demi-karakter dengan `CLAUDE.md` §4 atau `lit2 v2` Bagian 6.
   - **0 pembahasan venue/tenggat/kelulusan:** Tidak ada satu pun penyebutan target venue (`ICCE-TW`, `ACNS`, `IEEE Access`, dll.), tenggat submit, atau aturan kelulusan pada deck, naskah, maupun panduan (hanya tersisa 2 label kode internal `(J1)` di Slide 6 dan Slide 22 — `m2`).
2. **Lima temuan `MAYOR` perlu ditambal sebelum presentasi besok di depan Sensei (profesor *information security*):**
   - **M1 (Teknis Slide 19 & Panduan §2.10/Q12):** Klaim bahwa sirkuit/cek biner/tata letak slot Stage 1 dipakai ulang *"persis seperti Stage 1 / tanpa diubah"* keliru pada 3 hal krusial (koin `r` wajib dari komite, bukan cloud; `n = 16384` mengubah matriks slot `2×4096 → 2×8192` dan rencana rotasi/automorfisme; masking `R_t` dilakukan per-RS *di dalam* `Enc2Share`, bukan "sebelum Enc2Share", dan `Penjelasan:216` salah menyebut slot lain memuat `(a+b)c_i`). Selain itu, syarat **MPC *dishonest-majority*** (untuk 2-dari-3 RS berkolusi), pemisahan sisi *malformed ciphertext* `IND-CPA^D`, dan jumlah bit Mode B (`1 bit per patient + index i`) perlu dipertegas di Slide 19.
   - **M2 (Kebaruan Slide 20 vs Slide 14):** Slide 20 baris 1 mengembalikan *"Combined design (offset + enforced query policy in one depth-1 circuit)"* sebagai kontribusi pertama — bertentangan langsung dengan Slide 14 dan `v7` §3e B / `REV14b N2` (*presentation frame, not a separate claim; only Z_i, |q|, γ are in the circuit*). Kolom `"Already known (cite)"` Slide 20 juga melewatkan prior art penting di `CLAUDE.md` §4/§7 (`PRISM 2025` / `FAMHE 2021` / `Geva 2023`, `edaBits`/`MP-SPDZ`, `Cheon/Checri 2024` untuk smudging/CPA^D, `von Thenen 2019` / `Shringarpure 2015` / `Venkatesaramani 2023` / `Shimizu 2015` untuk kebocoran 1-bit + LD + budget, dan `Woods 2023` untuk Jaccard di MP-SPDZ).
   - **M3 (Temuan keamanan `REV17 M1` terlewat):** Slide 15, 17, Naskah, dan Panduan melaporkan `REV17 M2` (pilot spike-in terlalu mudah), tetapi **melewatkan temuan keamanan Mayor `REV17 M1`**: 21–44 slot cadangan `UNUSED` yang bernilai 0 permanen di dalam `[0, L)` pada panel WP1b akan **membuka kembali celah *dummy padding* `R1a`** bila masker cek biner masih memasang `m_j = 1` pada seluruh `L` slot panel (Slide 6 & 9).
   - **M4 (Ketepatan matematis Appendix B Slide 23 & overclaim Q8 di Panduan):** Slide 23 masih membawa kesalahan `v7` yang sudah dicatat di `REV16b N2` (`Z_i in full (hence c_i and |x_i|)` — satu persamaan `Z_i` dengan dua peubah tak diketahui `(c_i, |x_i|)` tidak memberi keduanya secara eksak ke klinisi dalam 1 kueri). Di `Penjelasan:282` (Q8), jawaban siap pakai mengklaim BFV *"menahan dokter jahat lewat cek biner non-interaktif"* tanpa kualifikasi wajib *"hanya pada nilai `q` (bukan ciphertext malformed)"* dan ketergantungan koin `r`.
   - **M5 (Visual render PDF/PNG):** Di Slide 25 (Appendix D), kedua gambar terminal WP1b terdistorsi vertikal **2,57×** dan **4,18×** karena `pptxgenjs` memaksa kotak `5,9 × 5,2 in` meski `sizing: "contain"` disetel. Di Slide 8, label angka pada grafik garis `r_min vs v` bertumpuk di `v = 5, 12, 32, 60`.
3. **Prioritas revisi cepat (< 30 menit sebelum rapat besok):** Terapkan `M1–M5` dan `m1–m3` (terutama sinkronisasi `Naskah:175` dari `belum direview` → `diterima REV18`, penghapusan `(J1)` di Slide 6/22, dan koreksi tanggal rapat di `Penjelasan:3`).

---

## 2. Daftar Temuan Bernomor

### M1 — `[MAYOR]` Ketidaktepatan teknis Stage 1 → Stage 2 pada Slide 19 (dan Slide 22, Naskah, Panduan §2.10/Q12)
- **Lokasi:**
  - Deck Slide 19 (`presentations/generators/build_progress_report_3.js:550-553, 562, 566-567`), Slide 22 (`:623`)
  - `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md:132-137`
  - `presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md:210, 216, 292`
- **Bukti (terhadap `CLAUDE.md` §3C–§3D dan `security_refocus_proposal_v7_2026-12-01.md` §3a & §3c):**
  1. **Koin `r` untuk cek biner `[[γ]]` tidak bisa "persis seperti Stage 1":** Slide 19 langkah 2 menulis `Cloud computes [[Z_i]], [[|q|]], [[γ]] exactly as in Stage 1`, dan `Penjelasan:292` (Q12) menulis *"cek biner ... semuanya dipakai ulang tanpa diubah"*. Padahal menurut `v7` §3a (L252–255) & §3c (L346), di Stage 2 **cloud dilarang memilih `r`** karena koalisi `cloud + clinician + ≤ M−1 RS` termasuk dalam kelas lawan `F_SPQ`. Koin `r` wajib berasal dari **koin publik komite** (komitmen–pembukaan seed 128-bit setelah `[[q]]` diterima), `[[γ]]` di-Enc2Share lalu diuji `γ == 0` di MPC, dan bila `t` MPC ±52–60 bit (`G-k`), cukup `k = 1` cek (bukan `k = 3`, `v7` L266).
  2. **Tata letak slot & rencana rotasi tidak tetap jika `n = 16384`:** Slide 19 `"Carried over (reused)"` memasukkan `slot layout` (dan `Penjelasan:292` menyebut *"tata letak slot ... dipakai ulang tanpa diubah"*), padahal `"What changes"` di slide yang sama menyebut `likely n = 16384`. Pada `n = 16384`, matriks SIMD BFV berubah dari `2 × 4096` menjadi `2 × 8192`: `L = 8192` masuk ke baris 1 saja (`13` rotasi kolom `2^0..2^12`, tanpa *row-swap* untuk `[[c_i]]`/`[[|q|]]`), dan automorfisme konjugat untuk `[[γ]]` berubah dari `16383` menjadi `2n − 1 = 32767`. Yang dipakai ulang adalah **rumus aljabar sirkuit depth 1 dan prinsip mask `m`**, bukan konfigurasi rotasi/slotnya.
  3. **Masking `R_t` terjadi *per-RS di dalam* Enc2Share, dan `Penjelasan:216` keliru soal isi slot:** Slide 19 (`:566`) dan Slide 22 (`:623`) menulis `Masking over all slots (additive, all of R_t) before Enc2Share`. Jika mask ditambahkan oleh cloud "sebelum" Enc2Share, cloud (yang boleh berkolusi dengan RS) mengetahui masknya; mask seragam atas `R_t` wajib dibangkitkan **per-RS secara terbagi-rahasia di dalam langkah Enc2Share** (Mouchet 2021 §4.7; `OFHE1 v2 notes:60`). Lebih lanjut, `Penjelasan:216` menulis: *"di Stage 2 Z_i rahasia, sedangkan slot lain masih memuat salinan (a+b)c_i."* Dengan tata letak selaras Stage 1 (siaran offline `[[|x_i|]]`, Slide 6 & 9), slot `1..L−1` memuat salinan **`Z_i`** (bukan `(a+b)c_i`), dan `Z_i` sendiri rahasia di Stage 2 (`v7` §3a L214, §3c L370).
  4. **Tiga kualifikasi protokol Stage 2 yang perlu dipertegas di Slide 19:**
     - **MPC wajib *dishonest-majority*** (`v7` §3c L360, Codex F01): karena Slide 22 mengizinkan `M − 1 = 2` dari 3 RS berkolusi, protokol MPC 3-pihak *honest-majority* tidak memenuhi model ancaman.
     - **`IND-CPA^D` pada langkah 3:** teks Slide 19 hanya menulis `(flooding against leakage from decryption shares; IND-CPA^D)` tanpa memperjelas bahwa ini khusus sisi **RS semi-honest** — *malformed ciphertexts* dari klien jahat adalah ancaman terpisah (`Naskah:133` sudah membedakannya, Slide 19 belum).
     - **Granularitas Mode B pada langkah 5:** `Only 1 bit leaves: Mode A (OR over cohort) or Mode B (per patient)` dapat terbaca seolah Mode B hanya mengeluarkan 1 bit total; perjelas `Mode A (1 bit OR over cohort) or Mode B (1 bit per patient; reveals index i)`.
- **Usulan perbaikan:**
  - Slide 19 langkah 2: ubah menjadi `Cloud evaluates the same depth-1 formulas [[Z_i]], [[|q|]], [[γ]] (with committee public coins r, not cloud-chosen)`.
  - Slide 19 langkah 3: perjelas `Enc2Share + noise flooding (per-hospital additive mask over all of R_t) → shares; no party decrypts Z_i (semi-honest IND-CPA^D; malformed client ct separate)`.
  - Slide 19 langkah 4: tambah `dishonest-majority MPC (tolerates 2-of-3 collusion)`.
  - Slide 19 langkah 5: ubah menjadi `Output: Mode A (1 bit OR over cohort) or Mode B (1 bit per patient; reveals record index i)`.
  - Slide 19 `"Carried over"` & `Penjelasan:292` (Q12): ubah `"slot layout ... dipakai ulang tanpa diubah"` menjadi `"algebraic depth-1 circuit, mask-m principle, policy rules, REAL data, and 0-mismatch harness (rotations/r-coins adapted for Stage 2 & n = 16384)"`.
  - `Penjelasan:216`: ganti *"sedangkan slot lain masih memuat salinan (a+b)c_i"* menjadi *"karena bahkan dengan tata letak selaras Stage 1, slot lain memuat salinan Z_i (yang di Stage 2 juga rahasia); mask aditif seragam atas seluruh R_t diterapkan per-RS saat Enc2Share"*.

### M2 — `[MAYOR]` Kontradiksi posisi *"Combined design"* (Slide 20 vs Slide 14) dan ketidaklengkapan kolom `"Already known (cite)"` Slide 20
- **Lokasi:**
  - Deck Slide 20 (`build_progress_report_3.js:580-586`), dibanding Slide 14 (`:425-426`)
  - `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md:140-146`
  - `presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md:16, 225-230, 268, 290`
- **Bukti (terhadap `CLAUDE.md` §4, §7 [2026-11-12 & 2026-11-27], `lit2 v2` §5.1/§5.3, dan `v7` §3e B):**
  1. **Kontradiksi internal Slide 14 vs Slide 20:** Slide 14 (mengikuti `v7` §3e B L422–424 dan `REV14b N2`) menyatakan tegas: *"The combined design (offset + policies in one depth-1 circuit) is a **presentation frame, not a separate claim**: only Z_i, |q| and γ are in the circuit; the rest are plaintext checks at the key holder."* Namun **Slide 20 baris 1** menempatkan **`Combined design (offset + enforced query policy in one depth-1 circuit)`** sebagai butir pertama kolom **`Planned security contribution`** sekaligus menghapus pemisahan sirkuit vs cek plaintext! Kontradiksi yang sama muncul di `Penjelasan` Ringkasan 1 Menit (L16), tabel §2.10 (L225), dan Q1 (L268).
  2. **Kolom `"Already known (cite)"` Slide 20 belum lengkap terhadap daftar "jangan klaim" `CLAUDE.md` §4/§7 & `lit2 v2`:**
     - **Baris 2 (`Stage 2: F_SPQ + CKG → eval → Enc2Share → MPC`):** belum mencantumkan multiparty/threshold BFV di genomik & penyakit langka (**PRISM**, Akkaya et al. 2025 — `CLAUDE.md` §4 #1 melarang klaim pertama memakai threshold BFV OpenFHE untuk penyakit langka; FAMHE 2021; Geva 2023), jembatan dekripsi-ke-share lain (`Scooby/HEDS` 2022), `edaBits` / `MP-SPDZ` (Escudero et al. 2020; Keller 2020), dan multiparty tPSI (`Branco et al. 2021`; `Ghosh & Simkin 2023`).
     - **Baris 3 (`Flooding parameters derived for Q calls`):** hanya menyebut `Mouchet et al. 2021`; belum mencantumkan **Cheon et al. (CCS 2024)** dan **Checri et al. (CRYPTO 2024)** yang secara langsung menganalisis keamanan `IND-CPA^D` dan smudging/flooding untuk `Q` dekripsi pada FHE eksak & threshold.
     - **Baris 4 (`Leakage of 1-bit output under LD and budget B`):** hanya menyebut `Salem 2019`, `Pratapa & Essex 2024`, `Raisaro 2017`; belum mencantumkan prior art kunci yang **secara langsung mengukur kebocoran oracle 1-bit di bawah LD dan kegagalan query budget**, khususnya **von Thenen, Ayday & Cicek (2019)**, **Shringarpure & Bustamante (2015)**, **Venkatesaramani et al. (2023)**, dan **Shimizu et al. (2015)** (oracle 1-bit Jaccard).
     - **Baris 5 (`Fair benchmark vs pure MPC`):** hanya menyebut `Mouchet et al. 2021`; belum mencantumkan **Woods et al. (JMIR 2023)** (Jaccard privat atas SNP di **MP-SPDZ**, eksplisit pada daftar jangan klaim `CLAUDE.md` §7 2026-11-12).
- **Usulan perbaikan:**
  - Slide 20 baris 1: selaraskan dengan Slide 14 — ubah awalan menjadi `Framing: depth-1 circuit (Z_i, |q|, γ) + plaintext policy checks; candidates: (w_min, τ_min) floor on REAL rare variants; BFV SIMD lessons; controlled 128-bit evaluation incl. Paillier baseline`. Lakukan penyelarasan sama di `Naskah:140` dan `Penjelasan:16, 225, 268`.
  - Lengkapi kolom `"Already known (cite)"` Slide 20 (ringkas agar tetap muat):
    - Baris 2: tambah `Threshold BFV in rare disease: PRISM (Akkaya et al. 2025); edaBits / MP-SPDZ: Escudero et al. 2020, Keller 2020`.
    - Baris 3: tambah `; exact/threshold CPA^D smudging: Cheon et al. 2024, Checri et al. 2024`.
    - Baris 4: tambah `; LD & Beacon 1-bit leakage: Shringarpure & Bustamante 2015, von Thenen et al. 2019, Venkatesaramani et al. 2023`.
    - Baris 5: tambah `; private SNP Jaccard in MP-SPDZ: Woods et al. 2023`.
  - Sinkronkan juga `Penjelasan:225-230, 290` (Q11) dan tambahkan DOI terverifikasi dari `CLAUDE.md` §4 / `lit2 v2` ke Appendix C (`m4`).

### M3 — `[MAYOR]` Temuan keamanan Mayor `REV17 M1` (slot cadangan `UNUSED` di `[0, L)` membuka kembali celah *dummy padding* `R1a`) terlewat di deck, Naskah, dan Panduan
- **Lokasi:**
  - Deck Slide 6 (`:234`), Slide 7 (`:257`), Slide 9 (`:300`), Slide 15 (`:448, 452-455`), Slide 17 (`:486-490`)
  - `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md:107-112, 118-122`
  - `presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md:162-170, 175-183`
- **Bukti:**
  - `REV17` (`internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md:16, 21-23, 29-39`) menerima matriks REAL WP1b dengan **dua** temuan `MAYOR` untuk tahap hilir: `M2` (pilot spike-in terlalu mudah, `AUC_norm ≈ 0,97`) dan **`M1` (keamanan protokol C1/WP4)**.
  - Panel WP1b menyisakan `R = 64` slot cadangan **di dalam `[0, L)`** (`L−64..L−1`). Jika hanya `k < 64` slot dipakai (mis. `43` pada pilot → `21` kolom `UNUSED_PILOT` nol permanen; atau `20` pada Opsi D → `44` kolom nol permanen), maka memasang masker `m_j = 1` pada seluruh `L` slot panel (Slide 6: `m_j = 1 on panel slots, 0 elsewhere`; Slide 9: `m = 1 on the panel only`) memberi klinisi jahat **21–44 *dummy slot* bebas tabrakan** — membuka kembali tepat celah `R1a` yang baru saja ditutup!
  - Slide 15 & 17 sudah jujur melaporkan `M2`, tetapi tidak menyebut `M1` sama sekali. Bagi Sensei di bidang security, kontradiksi antara Slide 9 (menutup slot tak terpakai) dan Slide 15 (`64 reserved slots` di dalam `L`) sangat mudah tertangkap.
- **Usulan perbaikan:**
  - Tambahkan 1 frasa kunci di Slide 6 (`m_j = 1 on active panel slots only; 0 on unused/reserved slots`) dan 1 butir/klausa singkat di Slide 15 atau Slide 17 (`REV17 M1: set m_j = 0 on unassigned reserved slots inside [0, L) in WP4 so they cannot act as free dummy slots; depth +0`). Catat juga di `Naskah` dan `Penjelasan` §2.7.

### M4 — `[MAYOR]` Ketidaktepatan matematis Appendix B Slide 23 (`"Z_i in full (hence c_i and |x_i|)"`, `REV16b N2`) dan kualifikasi keamanan kurang lengkap pada jawaban siap pakai Q8 di Panduan
- **Lokasi:**
  - Deck Slide 23 / Appendix B (`build_progress_report_3.js:643`)
  - `presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md:282` (Q8)
- **Bukti:**
  1. **Slide 23 baris `Clinician sees`, kolom `Paillier (WP4b-A)`:** menulis `Z_i in full (hence c_i and |x_i|) unless interactive comparison is added`. Sesuai verifikasi `REV16b` (`internal_review/reviews/review_REFOCUS1_v7_recheck_v1_2026-12-01.md:72`, temuan **N2**), dari satu kueri saja `Z_i = (a+b) c_i − a(|q| + |x_i|)` adalah **1 persamaan dengan 2 peubah tak diketahui `(c_i, |x_i|)`** bagi klinisi (berbeda dari RS yang tahu `|x_i|`). Klinisi tidak otomatis mendapat `(c_i, |x_i|)` eksak dari satu `Z_i`; yang bocor adalah skor `Z_i` penuh, batas bawah `c_i` dan `|x_i|`, kelas kongruensi `|x_i| mod (a+b)`, serta alel individual via diferensial 2 kueri (`ΔZ_i`).
  2. **`Penjelasan:282` (Q8 siap pakai):** menulis *"BFV bisa menahan dokter jahat lewat cek biner non-interaktif, bisa di-outsource ke cloud dengan dua sisi terenkripsi, dan berbasis lattice sehingga pasca-kuantum."* Ini mengandung dua pelonggaran dibanding Q6 (`Penjelasan:278`) dan Slide 5/7/23:
     - Tidak menyebut kualifikasi **"hanya jahat pada nilai `q`" (*values-only malicious*; ciphertext malformed / `IND-CPA^D` tidak ditahan di Stage 1)** — berisiko terdengar *overclaim* bila Sensei menanyakan Q8 sebelum Q6.
     - Menyebut *"cek biner non-interaktif"* tanpa catatan bahwa `k = 3` memakai koin `r` interaktif/non-kolusi pasca-`[[q]]` (non-interaktif Fiat–Shamir butuh `k = 7–8`, Slide 7), dan menyebut *"pasca-kuantum"* tanpa catatan bahwa parameter saat ini memakai `HEStd_128_classic` (kandidat pasca-kuantum berbasis RLWE).
- **Usulan perbaikan:**
  - Slide 23 (`:643`): ubah menjadi `Z_i in full (bounds on c_i, |x_i|; alleles via 2-query ΔZ_i) unless interactive comparison is added`.
  - `Penjelasan:282` (Q8): perbaiki menjadi *"BFV bisa menahan dokter yang memanipulasi **nilai `q`** (bukan ciphertext malformed / IND-CPA^D) lewat cek biner tanpa ZK (dengan koin `r` segar, `k = 3`), bisa di-outsource ke cloud dengan dua sisi terenkripsi, dan berbasis RLWE (kandidat pasca-kuantum; uji saat ini pada `HEStd_128_classic`)."*

### M5 — `[MAYOR]` Cacat visual render PPTX: distorsi rasio aspek ekstrem di Slide 25 (2,6×–4,2× vertikal) dan label grafik bertumpuk di Slide 8
- **Lokasi:**
  - `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` Slide 25 (`build_progress_report_3.js:684-685`), Slide 26 (`:691-692`), dan Slide 8 (`:277-286`)
- **Bukti (hasil render `soffice --headless --convert-to pdf` → `pdftoppm -png -r 150` + audit OOXML `a:ext`):**
  1. **Slide 25 (Appendix D):** PNG `02_wp1b_carrier_matrix_REAL_v1_2026-12-01.png` berukuran asli `1378×472 px` (rasio `2,92:1`) dan `03_wp1b_spotcheck_REAL_v1_2026-12-01.png` berukuran asli `910×192 px` (rasio `4,74:1`). Namun XML `slide25.xml` menetapkan keduanya tepat `cx = 5,900 in, cy = 5,200 in` (rasio `1,135:1`), karena `pptxgenjs` tidak menimpa `w`/`h` atas oleh `sizing: { type: "contain" }`. Akibatnya gambar kiri melar **2,57× vertikal** dan gambar kanan melar **4,18× vertikal** sehingga teks log spot-check sangat gepeng dan sulit dibaca. *(Di **Slide 26 / Appendix E**, efek serupa terjadi lebih ringan: `1,18×` dan `1,39×` vertikal.)*
  2. **Slide 8 (Grafik garis `r_min vs v`):** `showValue: true` dengan `dataLabelPosition: "t"` aktif untuk ketiga seri (`τ = 1/5, 1/10, 1/20`) sekaligus, sehingga angka `4, 2, 1` (di `v = 5`), `5, 2, 1` (di `v = 12`), `4, 2` (di `v = 32`), dan `7, 3` (di `v = 60`) saling menumpuk di atas garis/titik dan tidak terbaca bersih.
- **Usulan perbaikan:**
  - Slide 25 & 26: hitung `h` proporsional dari dimensi piksel asli PNG (`h = w * pxH / pxW`) tanpa `sizing: "contain"`. Untuk Slide 25 yang berisi dua banner lebar, **tumpuk atas–bawah** jauh lebih terbaca: mis. `02_wp1b` pada `x = 0.6, y = 1.35, w = 9.2, h = 3.15` dan `03_wp1b` pada `x = 0.6, y = 4.65, w = 9.2, h = 1.94` (rasio 100% asli, teks besar dan tajam). Untuk Slide 26: `h = 4.39` (kiri) dan `h = 3.73` (kanan) pada `w = 5.9`.
  - Slide 8: matikan `showValue` pada kurva tengah/bawah atau tampilkan label hanya pada `v ≥ 100` (atau tambahkan catatan ringkas 1 baris untuk `v = 5, 12, 32, 60`) agar tidak ada angka bertumpuk.

---

### Temuan Minor (`m1–m8`)

#### m1 — `[MINOR]` Status review kedaluwarsa di tabel sumber `Naskah:175` (`SYNTHETIC (belum direview)`) dan 3 ketidaktepatan kecil status/path di Slide 16
- **Lokasi:** `Naskah_Progress_Report_3_v1_2026-12-01.md:175`; Deck Slide 16 (`build_progress_report_3.js:468, 472, 474`).
- **Bukti:**
  1. `Naskah:175` (baris Slide 12 tabel `"Sumber setiap angka"`) masih menulis **`SYNTHETIC (belum direview)`**, bertentangan dengan REV18 (`TERIMA`), Slide 12 (`ACCEPTED (REV18)`), Slide 16 (`accepted (REV18)`), dan `Naskah:9, 83, 116`.
  2. Slide 16 baris 3 (`gnomAD sensitivity check`) merujuk `maf_external_reference_REAL_2026-11-24/` (`Done, reviewed (24 Nov)`), padahal versi perbaikan yang menutup temuan `KRITIS 1` (validasi `CHROM`/build/duplikat) adalah **`maf_external_reference_v2_REAL_2026-11-25/`** yang lolos **REV8** (`review_MAF2_external_reference_v2_v1_2026-11-25.md`; angka `2.747/28.613` identik).
  3. Slide 16 baris 7 (`Attack algebra + binary-check order`) menulis `Done, reviewed (REV13)` bersama `(+ addendum)`, padahal `attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md:5` menyatakan *"Addendum ini belum direview"* (REV13 mereview laporan utama).
  4. Slide 16 baris 9 (`ρZ + s infeasible; Paillier needs re-randomisation`) hanya mencantumkan path `review_REFOCUS1_v7_recheck_v1_2026-12-01.md` (REV16b), padahal pembuktian `ρZ + s infeasible` (K1) berada di **REV16** (`review_REFOCUS1_v6_targeted_v1_2026-12-01.md`).
- **Usulan perbaikan:** Ubah `Naskah:175` menjadi `SYNTHETIC (diterima REV18)`; pada Slide 16 perbarui baris 3 ke `maf_external_reference_v2_REAL_2026-11-25/ (REV8)`, baris 7 menjadi `Reviewed (REV13); addendum unreviewed`, dan baris 9 sertakan `REV16 & REV16b`.

#### m2 — `[MINOR]` Dua sisa kode internal `(J1)` pada Slide 6 dan Slide 22
- **Lokasi:** Deck Slide 6 (`build_progress_report_3.js:235`: `Stage 2 direction (J1, plan only)`); Slide 22 (`:611`: `Appendix A: Stage 2 (J1) sketch — functionality and proof plan`).
- **Bukti:** Seluruh deck lain konsisten mengganti `C1`/`J1` menjadi `Stage 1`/`Stage 2` agar diskusi tidak melebar ke rencana publikasi/venue. Meninggalkan `(J1)` di dua judul ini dapat memicu pertanyaan tentang target jurnal yang sengaja ditunda.
- **Usulan perbaikan:** Hapus `(J1, ` → `Stage 2 direction (plan only)` di Slide 6 dan hapus `(J1)` di judul Slide 22.

#### m3 — `[MINOR]` Jadwal rapat kedaluwarsa di header `Penjelasan:3` dan jumlah pertanyaan di tajuk bagian 4 (`10 → 12`)
- **Lokasi:** `Penjelasan_Progress_Report_3_v1_2026-12-01.md:3, 265`.
- **Bukti:** Baris 3 menulis `rapat dengan Sensei, 1 Des 2026 pukul 13.00 JST` (rapat dipindah ke **2 Des 2026 pukul 12.00 JST** sesuai brief REV19). Baris 265 menulis `## 4. Perkiraan 10 pertanyaan Sensei + jawaban singkat`, padahal isinya **12** pertanyaan (`1..12`).
- **Usulan perbaikan:** Perbarui baris 3 ke `2 Des 2026 pukul 12.00 JST` dan baris 265 ke `12 pertanyaan`.

#### m4 — `[MINOR]` Kelengkapan daftar pustaka Appendix C (Slide 24) untuk karya yang disebut di deck & pasangan Venkatesaramani 2023
- **Lokasi:** Deck Slide 24 (`build_progress_report_3.js:657-675`), terkait Slide 13 (`:406`), Slide 14 (`:420`), Slide 19 (`:552`).
- **Bukti:** Seluruh **18 DOI** yang tercantum di Slide 24 valid 100% (0 DOI karangan). Namun:
  1. `edaBits` dan `MP-SPDZ` disebut eksplisit di Slide 19, belum ada entri `Escudero et al. 2020 (CRYPTO, doi:10.1007/978-3-030-56880-1_29)` dan `Keller 2020 (ACM CCS, doi:10.1145/3372297.3417872)` (keduanya terverifikasi di `CLAUDE.md` §4 #8).
  2. `Tracker` disebut di Slide 14 (`Shimizu + Tracker`), belum ada entri `Denning & Denning 1979 (ACM TODS, doi:10.1145/320064.320069)` (`lit2 v2:308`).
  3. Slide 13 mengutip `Venkatesaramani et al. 2023` untuk frasa `"Privacy–utility trade-off" as a claim` (`REV14 M3`), yang judul persisnya ada di *Genome Research* (`doi:10.1101/gr.277674.123`, `lit2 v2:304`), sementara Appendix C #7 hanya mencantumkan paper *ACM TOPS* (`doi:10.1145/3603627`).
- **Usulan perbaikan:** Tambahkan Escudero 2020, Keller 2020, Denning & Denning 1979, Venkatesaramani *Genome Research* 2023 (dan jika M2 diterapkan: PRISM 2025 `doi:10.1093/bioinformatics/btaf468`, Woods 2023 `doi:10.2196/44700`, von Thenen 2019 `doi:10.1093/bioinformatics/bty643`, Shringarpure & Bustamante 2015 `doi:10.1016/j.ajhg.2015.09.010`) — seluruh DOI sudah terverifikasi di `CLAUDE.md` §4 atau `lit2 v2` Bagian 6.

#### m5 — `[MINOR]` Inkonsistensi kecil `L + 1` vs `L` ciphertexts (Slide 12 vs Slide 23) dan frasa `"same function"` untuk WP4b-A (Slide 12 & 18)
- **Lokasi:** Deck Slide 12 (`:363, 369, 376`), Slide 18 (`:510`), Slide 23 (`:642`).
- **Bukti:** Slide 12 (PAIL1) memakai `L + 1` ciphertexts (`[[q_j]]` + `[[|q|]]`), sedangkan Slide 23 (mengikuti `v7` §3b) menulis `L ciphertexts` (RS menjumlahkan sendiri `Σ_j [[q_j]]`). Selain itu, Slide 12 (`:369`) dan Slide 18 (`:510`) menulis `same function, same data` untuk WP4b-A, padahal WP4b-A hanya mengevaluasi skor `Z_i`, bukan rilis 1-bit `b_i` maupun cek kebijakan (sejalan dengan `REV16b N1`).
- **Usulan perbaikan:** Tulis `L ciphertexts (L + 1 in PAIL1 if clinician sends [[|q|]])` di Slide 23, dan persempit `same function` menjadi `same Z_i score function (evaluation only) and REAL data` di Slide 12 & 18.

#### m6 — `[MINOR]` Cakupan `IND-CPA^D` di Slide 17 & catatan `Q = B(N+1+k)` lintas klinisi di Stage 2
- **Lokasi:** Deck Slide 17 (`:495`), Slide 22 (`:624`), `Penjelasan:207`.
- **Bukti:**
  1. Slide 17 menulis `Malformed ciphertexts (IND-CPA^D) not handled in Stage 1`, yang bisa terbaca seolah Stage 2 semi-honest menanganinya (padahal Slide 20 menaruh ZK klien jahat di `Later` dan `v7` §3c L373 menyatakan ancaman ini berlaku di C1 dan J1).
  2. Slide 22 (`:624`) dan `Penjelasan:207` menulis `Q = B(N+1+k)` *"per clinician"* (mengikuti `v7` §3c L371). Sebagai catatan keamanan penting untuk WP7a/diskusi Sensei: jika 2 RS semi-honest berkolusi di bawah satu kunci kolektif yang melayani `U` klinisi, mereka mengamati total `Q_total = U · B(N+1+k)` panggilan Enc2Share sepanjang umur kunci (kecuali kunci dirotasi).
- **Usulan perbaikan:** Ubah Slide 17 (`:495`) menjadi `Malformed ciphertexts (IND-CPA^D) not handled in Stage 1 or semi-honest Stage 2 (ZK well-formedness later)`. Catat soal `Q` sepanjang umur kunci kolektif sebagai pengingat di `Penjelasan:207` / persiapan WP7a.

#### m7 — `[MINOR]` Empat penyelarasan kecil angka/label antara Panduan dan Deck (Slide 7, 10, 11, 15)
- **Lokasi:** `Penjelasan:93, 115`; Deck Slide 7 (`:249`), Slide 15 (`:454`).
- **Bukti:**
  1. `Penjelasan:93` menulis *"sekitar 460–490 evaluasi Z per konfigurasi"*, padahal angka OFHE1 v2 adalah `461, 475, 475, 493` (total `1.904`, cocok Slide 10; `493 > 490`).
  2. `Penjelasan:115` menulis `EAS-like (N = 504, L = 4096, |q| = 20): ±53–62%` tanpa menyebut `EAS-like L = 8192 = 4,7%` yang tampil di grafik Slide 11 dan tanpa menjelaskan bahwa grafik Slide 11 menampilkan `55,5%` (peeling, semua lokus), sedangkan `61,7–62,3%` adalah khusus lokus `d ≥ 2`.
  3. Slide 15 (`:454`) menulis `the norm |x_i| alone already gives AUC ≈ 0.97 (REV17)` tanpa kualifikasi `(EAS/ALL, L = 4096)` (padahal `Penjelasan:168` sudah menyertakannya; pada `JPT_L4096` nilainya `0,845` dan `EAS_L8192` `0,935`).
  4. Slide 7 (`:249`) mengisi kolom `Already published in` untuk `w_min ≤ |q| ≤ w_max` dengan `—`, padahal pembatasan ukuran kueri minimum adalah kontrol klasik basis data statistik (`Denning & Denning 1979`, `lit2 v2` §1.1 #9).
- **Usulan perbaikan:** Selaraskan keempat angka/kualifikasi tersebut agar bacaan `@avip` dan isi slide 100% sinkron.

#### m8 — `[MINOR]` Opsi hibrida Q3 (Slide 21) & tipografi ringan (Slide 4, 15)
- **Lokasi:** Deck Slide 4 (`:181`), Slide 15 (`:445, 454`), Slide 21 (`:600`).
- **Bukti:**
  1. Pada Slide 21 Q3 (pilihan signature kasus tanam), `REV17` §3.4–§3.5 menunjukkan opsi hibrida yang kuat: **1 gen nyata berjangkar 1000G** (`PLA2G6` `k = 4`, 4/4 `≥2★` hadir di 1000G & 3 polimorfik di EAS; atau `ARSA` `k = 5`), yang memberi **0% asumsi `0/0`** sekaligus non-degeneratif — sangat baik untuk dibawa `@avip` sebagai bahan diskusi Q3 (bukan kesalahan deck).
  2. Tipografi ringan: Slide 4 tabel baris 3 kol 3 membungkus `−\n1` terpisah; Slide 15 membungkus `norm |\nx_i|` dan `= \n500.`. Tidak terpotong, cukup rapikan bila sempat.

---

## 3. Verifikasi Terperinci per Butir Brief REV19

### 3.1 Butir 1 — Kecocokan Angka, Label `REAL/SYNTHETIC`, & Status Review

| Slide | Angka / Klaim di Deck | Sumber Verifikasi (`experiments/results/` atau `reviews/`) | Label & Status | Hasil |
|---|---|---|---|---|
| **2** | `1,055,454` SNP; `104 / 504 / 2,504`; `INFO/AC` `1,055,454/1,055,454`; `69.8%` singleton; `2,747 / 28,613 (9.6%)`; `43` ClinVar | `maf_validation_REAL.md:4,9,25,86`; `maf_external_reference_v2_REAL.md:75`; `clinvar_chr22_PLP_REAL.md:13` | `REAL` | **COCOK** *(rujuk v2 di Slide 16 → `m1`)* |
| **7** | `2^-16`, `2^-19.98`; `k=1, B=20 → 2^-11.7 / 2^-15.7`; `k=3 → 2^-48 / 2^-59.9`; Fiat–Shamir `k=8 / k=7` | `attack_algebra_check_SYNTHETIC_2026-11-27.md:92-101` | `SYNTHETIC`, `LITERATURE` | **COCOK** |
| **8** | `82,791,960` kasus (0 pelanggaran); contoh `w_min=20, τ=1/19, u=20, v=2, c=2 → J=1/10`; `82,800` kasus `r_min`; 21 titik grafik `r_min`; `31/33 PASS, 2 FAIL` | `attack_algebra_check_SYNTHETIC_2026-11-27.md:46-48, 142, 150-154` | `SYNTHETIC` | **COCOK** *(visual label grafik → `M5`)* |
| **9** | `4095/8191`, `8191/8191`; `×e0` `0/20` vs `20/20`; `256.8 → 385.0 KiB`; urutan cek `0–1/20` vs `20/20`; slot `4096–4114` `20/20`; `EvalAutomorphism(16383)` | `openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md:13-14, 96-122`; `attack_algebra_check_SYNTHETIC_2026-11-27.md:110-136` | `SYNTHETIC` | **COCOK** *(tambahkan catatan `REV17 M1` → `M3`)* |
| **10** | `4.485 / 4.478`, `6.839 / 6.811`, `14.846 / 16.139`, `0.318 / 0.32`, `31.023 / 32.33` ms; `1,904` eval (`0` mismatch); `256.8 / 513.7 / 513.1 KiB`; `6.01 / 6.51 MiB`; `n=8192, log2 q=120`; `±9 ms` | `openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md:5, 11-14, 20-23, 43-63, 80-83`; `_notes_v2:23` | `SYNTHETIC` | **COCOK** *(`Penjelasan:93` → `m7`)* |
| **11** | `50.0/0.0`, `80.4/0.0`, `92.0/55.5`, `87.6/4.7`, `95.4/97.5`, `98.2/99.5%`; `10/10` ulangan; `ρ ≤ 258` (`τ=1/5, w=500`) | `review_REFOCUS1_v6_targeted_v1_2026-12-01.md:119-124, 128` (REV16 M2) | `SYNTHETIC (reviewer)`, `ANALYSIS` | **COCOK** *(`Penjelasan:115` → `m7`)* |
| **12** | `240/240` (`0` mismatch); `104.65 / 208.07 s`; `3.00 / 6.00 MiB` (`L+1`); `26.0–29.7 ms` (re-rand `≈ 25.5 ms`); `768 B`; BFV `4.485/4.478`, `31.02/32.33`, `256.8 KiB`; status `ACCEPTED (REV18)` | `paillier_feasibility_SYNTHETIC_v2_2026-12-01.md:17-51, 57-60`; `review_PAIL1_paillier_v1_2026-12-01.md:17` (REV18); `OFHE1 v2` | `SYNTHETIC`, `ACCEPTED (REV18)` | **COCOK di slide** *(`Naskah:175` masih `belum direview` → `m1`; `same function` → `m5`)* |
| **15** | Median `61/125`, `15/31`, `6/12`; maks `93/168`, `36/73`, `32/53`; `N=104 / 504 / 2,478–2,503`; `1,103,547` record (`0` non-PASS); `R=64`; drop `26 / 1`; spot-check `120 / 0`; ClinVar `3,620 / 43 / ≤5/gen`; pilot AUC `0.997–1.0`, norma `≈ 0.97`; `ACCEPTED (REV17)` | `wp1b_carrier_REAL.md:11-57, 63-74`; `gm_feasibility_REAL.md:17-34`; `03_spotcheck_REAL.txt:3`; `wp1b_spikein_SYNTHETIC_PILOT.md:17-22`; `review_WP1b_carrier_v1_2026-12-01.md:16, 46-47` (REV17) | `REAL`, `SYNTHETIC_PILOT` | **COCOK angkanya**, tetapi **`REV17 M1` terlewat (`M3`)** & kualifikasi `0.97` (`m7`) |
| **16** | Ringkasan 10 baris status & path | `research_management/STATUS.md` & `internal_review/reviews/` | `REAL/SYNTHETIC/ANALYSIS` | **SEBAGIAN** *(3 nit di baris 3, 7, 9 → `m1`)* |

### 3.2 Butir 2 — Klaim Kebaruan & Slide 20
- **Slide 13:** Seluruh 8 baris prior art jujur dan selaras dengan `CLAUDE.md` §7 (2026-11-12, 2026-11-27) serta `lit2 v2` §5.1. Tidak ada satu pun komponen terlarang yang diklaim baru.
- **Slide 14:** Sangat jujur — ketiga kandidat sempit disertai status dan risikonya, serta kotak `Framing` menegaskan *"combined design is a presentation frame, not a separate claim"*.
- **Slide 20:** **Belum sepenuhnya konsisten/lengkap (`M2`):** baris 1 bertentangan dengan Slide 14 soal *"Combined design"*, dan baris 2–5 kolom `"Already known (cite)"` masih melewati `PRISM 2025`, `edaBits`/`MP-SPDZ`, `Cheon/Checri 2024`, `von Thenen 2019`/`Shringarpure 2015`/`Venkatesaramani 2023`, dan `Woods 2023`.

### 3.3 Butir 3 — Kebenaran Teknis Slide 19 (vs `CLAUDE.md` §3C–§3D & `v7` §3c)
- **Benar:** `CKG 3-of-3` tanpa dealer (`s = s1 + s2 + s3`); memakai istilah **`Enc2Share`** (bukan `PCKS` lama di `CLAUDE.md` §3D); **`Q = B(N+1+k)`** (menolak penyalinan buta `"2^40 σ"`); MPC hanya untuk 1 perbandingan per rekam (`edaBits`, `MP-SPDZ`) + cek kebijakan; keterbatasan kolusi 3-of-3 RS; label `PLAN`.
- **Perlu perbaikan (`M1`, `m6`):** (i) langkah 2 `"exactly as in Stage 1"` tidak berlaku untuk koin `r` (wajib koin publik komite, bukan cloud); (ii) `slot layout` tidak identik bila `n = 16384` (`2 × 8192`, `13` rotasi, konjugat `32767`); (iii) masking `R_t` terjadi per-RS *di dalam* Enc2Share (bukan "sebelum Enc2Share"), dan `Penjelasan:216` keliru menyebut slot lain berisi `(a+b)c_i`; (iv) tambah syarat **MPC *dishonest-majority***; (v) pisahkan sisi *malformed client ciphertext* `IND-CPA^D` di teks Slide 19; (vi) perjelas Mode B = `1 bit per patient + index i`.

### 3.4 Butir 4 — Audit Sitasi, 18 DOI, & Kepatuhan "Tanpa Venue"
- **Audit 18 DOI Lampiran C (Slide 24):** **18/18 terverifikasi eksak** (`0` DOI karangan):
  - Cocok `CLAUDE.md` §4 + `lit2 v2`: Shimizu 2015 (`10.1186/1471-2105-16-S18-S6`), EdalatNejad 2023 (`10.56553/popets-2023-0091`), Essex 2019 (`10.1109/TIFS.2019.2903651`), Venkatesaramani 2023 TOPS (`10.1145/3603627`), Salem 2019 (`10.2478/popets-2019-0004`), Pratapa & Essex 2024 (`10.1016/j.jisa.2024.103861`), Mouchet 2021 (`10.2478/popets-2021-0071`), Raisaro 2017 (`10.1093/jamia/ocw167`), Ghosh & Simkin 2019 (`10.1007/978-3-030-26951-7_1`), Cheon 2024 (`10.1145/3658644.3690341`), Checri 2024 (`10.1007/978-3-031-68382-4_1`).
  - Cocok `CLAUDE.md` §4: Helium / Mouchet et al. 2024 (`10.1145/3658644.3670346`).
  - Cocok `lit2 v2` Bagian 6: SQUiD / Blindenbach 2024 (`10.1186/s13059-024-03447-9`), Kim & Lauter 2015 (`10.1186/1472-6947-15-S5-S3`), Titus 2018 (`10.1371/journal.pcbi.1006454`), Pagnin 2014 (`10.1007/978-3-319-13039-2_16`, jujur dilabeli `via third-party review`), Edge & Coop 2020 (`10.7554/eLife.51810`), Ney 2020 (`10.14722/ndss.2020.23049`).
  - Catatan kelengkapan: `m4` (Escudero 2020, Keller 2020, Denning & Denning 1979, Venkatesaramani *Genome Research* 2023).
- **Aturan "tanpa venue":** **LULUS** (0 penyebutan target venue/tenggat/kelulusan; hanya 2 kode internal `(J1)` di Slide 6 & 22 → `m2`).

### 3.5 Butir 5 — Audit Panduan Bahasa Mudah (`Penjelasan_Progress_Report_3_v1_2026-12-01.md`)
- **Peta 26 slide (§6):** **26/26 cocok** dengan PPTX aktual.
- **Analogi:**
  - Memasak di dapur orang lain (L28), tebak benda ya/tidak (L44), `5 × (jumlah sama) ≥ total gabungan` untuk `τ = 1/5` (L72 — terverifikasi tepat secara aljabar karena `|q∪x| = |q|+|x|−c`), kalkulator menyisakan coretan (L103), bahan bangunan di toko (L155), kotak terkunci & tiga penjaga Enc2Share (L205), pasir penutup sidik jari noise flooding (L207 — tambahkan catatan khusus semi-honest & `Q` lintas klinisi `m6`): **semuanya akurat, jernih, dan tidak menyesatkan.**
- **Daftar "Jangan diucapkan" (§5):** Sangat baik dan lengkap (mencakup larangan klaim "pertama", "aman sepenuhnya", "menutup serangan", angka pilot, "BFV lebih cepat", "AUC 1,0", "threshold disepakati RS", "94% entropi", dll.).
- **Yang perlu dibetulkan di Panduan:** `M1` (L216 alasan slot `(a+b)c_i`; L292 Q12 *"dipakai ulang tanpa diubah"*), `M2` (L16, L225, L268 *"desain gabungan"* sebagai kontribusi; L290 Q11 tambah prior art kunci), `M3` (tambah `REV17 M1` di §2.7), `M4` (L282 Q8 kualifikasi *"nilai `q` saja"* dan koin `r`), `m3` (L3 tanggal rapat; L265 `10 → 12`), dan `m7` (L93 `460–490`; L115 `53–62%` & `4,7%`).

### 3.6 Butir 6 — Audit Visual Render PDF/PNG (Seluruh 26 Slide)
- Perintah verifikasi: `soffice --headless --convert-to pdf` ke direktori scratchpad reviewer + `pdftoppm -png -r 150`, lalu seluruh 26 gambar slide diperiksa langsung.
- **23 dari 26 slide (Slide 1–7, 9–24): BERSIH** — tidak ada teks terpotong, meluap keluar kotak, atau tumpang tindih; kartu, tabel, grafik batang Slide 10/11/15, badge label data, dan footer sumber rapi dan terbaca jelas.
- **3 slide memerlukan perbaikan visual:**
  - **Slide 25 (Appendix D — `M5`, Mayor):** Distorsi vertikal **2,57×** (kiri) dan **4,18×** (kanan) karena kotak `5,9 × 5,2 in` mengabaikan rasio asli PNG pita lebar.
  - **Slide 8 (`M5`, Mayor):** Label angka `showValue` pada tiga kurva `r_min` saling menumpuk di `v = 5, 12, 32, 60`.
  - **Slide 26 (Appendix E — `m8`, Minor):** Distorsi vertikal ringan `1,18×` / `1,39×` (terbaca, tetapi sebaiknya diperbaiki bersamaan dengan Slide 25).
  - Tipografi kosmetik kecil pada Slide 4 (`−\n1`) dan Slide 15 (`norm |\nx_i|`, `= \n500.`) — tidak terpotong (`m8`).
