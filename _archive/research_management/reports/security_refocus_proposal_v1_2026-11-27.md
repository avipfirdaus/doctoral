# Usulan Fokus Ulang ke Security — Rencana 3 Tahun (v1, 2026-11-27)

> **Status:** USULAN untuk @avip, Sensei, dan asisten Sensei. Belum direview (reviewer berikutnya: thread Antigravity terpisah,
> `gemini-4-neon-xhigh`). Brief: `research_management/task_specs/REFOCUS1_security_refocus_proposal.md`. Tidak ada berkas lain yang diubah,
> tidak ada eksperimen yang dijalankan, tidak ada commit.
>
> **Cara membaca label:**
> - **[FAKTA]** = sudah terverifikasi, dengan sumber (path repo, CLAUDE.md §4, atau URL resmi + tanggal akses).
> - **[ANALISIS]** = turunan penulis usulan ini; **belum diuji** dan belum direview.
> - **[USULAN]** = rekomendasi yang perlu keputusan @avip/Sensei.
> - **[PERLU VERIFIKASI]** = belum dicek di sumber primer.
>
> **Pembaruan dalam sesi yang sama (koreksi @avip via koordinator, 2026-11-27):** (1) kriteria waktu C1 = submit dan sebisa mungkin ACCEPTED
> di semester 1 (notifikasi ≤ ±akhir Mar 2027), J1 di semester 2; (2) Q29: "published" = muncul di IEEE Xplore / SpringerLink / Scopus.
> §Ringkasan, §4, §5, §7, Lampiran A, C, D, dan E sudah disesuaikan; rekomendasi awal (SECRYPT) diganti.
>
> Bagian inti (§1–§7) sekitar 3 halaman. Rincian ada di lampiran: A (venue C1), B (aljabar serangan), C (peta 3 tahun),
> D (WP dan gerbang), E (daftar [PERLU VERIFIKASI]).

---

## Ringkasan (8 baris)

1. Objek riset tetap: **similar-patient search genomik untuk penyakit langka**. Kontribusi utama dipindah ke **security**: model ancaman,
   definisi keamanan, bukti, serangan, pertahanan, dan biaya keamanan.
2. Temuan kunci [ANALISIS]: **keluaran 1 bit tidak otomatis privat.** Kueri q = e_j dengan τ ≤ 1/|x_i| membuka satu alel pilihan penyerang
   per kueri, dan klaim "≥ 94,6% entropi tersembunyi" tidak mengukur risiko ini. Ini menjadi poros C1 dan J1.
3. **C1** = analisis serangan dan pertahanan pada oracle ambang Jaccard 1 bit, dengan sirkuit BFV depth 1 sebagai mekanisme dan latar
   REAL 1000G chr22. **J1** = protokol multi-RS dengan bukti simulasi semi-honest, parameter flooding yang memperhitungkan IND-CPA^D,
   dan pertahanan yang ditegakkan di dalam MPC.
4. **Venue C1 [USULAN; kriteria @avip 27 Nov: notifikasi ≤ akhir Mar 2027; "published" = muncul di IEEE Xplore / SpringerLink / Scopus]:**
   - Utama: **ACNS 2027 cycle 2** (submit 21 Jan 2027, notifikasi 25 Mar 2027, Springer LNCS).
   - Alternatif cepat: rantai **IFIP SEC 2027** (15 Des 2026 → notifikasi 18 Feb) lalu, bila ditolak, **HybridPETs @ ACNS 2027**
     (19 Feb → notifikasi 21 Mar).
   - Cadangan: **ICCE-TW 2027** (notifikasi 1 Apr: *meleset tipis*). Venue dengan tenggat Feb–Apr hanya cadangan.
   - **J1** pindah ke semester 2 (submit ≤ 30 Apr 2027).
5. Kerja yang **dibekukan**: ROC klinis Jaccard vs Hamming/cosine, Jaccard tingkat gen, HPO, LR3 (TEE/FPGA/packing).
   Data WP1, MAF, gnomAD, dan ClinVar **dipakai ulang** sebagai substrat serangan.
6. Paket kerja (WP) baru: WP-ATK1 (simulasi serangan), WP-DEF1 (pertahanan + utilitas), WP-SEC1 (model ancaman, bukti, parameter flooding).
   Gerbang baru: G-s sampai G-x.

---

## 1. Diagnosis: apa yang melebar, dan mengapa kontribusi harus security

**Apa yang melebar.** Sejak 10 Nov, sebagian besar tenaga habis untuk pekerjaan bioinformatika dan statistik klinis:
- definisi MAF dan tiga tier, uji INFO/AC, gnomAD, dan rencana jMorp (`experiments/results/wp1_maf_REAL_2026-11-15/`,
  `maf_validation_REAL_2026-11-24/`, `maf_external_reference_v2_REAL_2026-11-25/`);
- desain ROC/AUC dan kalibrasi τ untuk membandingkan Jaccard dengan Hamming/SMC/cosine (WP4a);
- Jaccard tingkat gen dan spike-in S2;
- fenotipe HPO (G11), LSH (C2), dan cabang LR3 (TEE, FPGA, packing sparse).

Semuanya berguna, tetapi tidak satu pun menjawab pertanyaan security. Lab dan Sensei berada di bidang information security.

**Mengapa kontribusi yang tersisa memang security.** [FAKTA, CLAUDE.md §7 2026-11-12 dan review `internal_review/reviews/review_LR1_LR2_novelty_v1_2026-11-15.md` F13]
Komponen dasarnya sudah ada di literatur, sehingga **tidak boleh** diklaim baru:
- offset Z_i tanpa pembagian (Essex, IEEE TIFS 2019; paten Brainlab US 11,750,364 B2);
- rilis 1 bit (Salem et al., PoPETs 2019; Pratapa & Essex, JISA 2024);
- Jaccard privat atas SNP (Woods et al., JMIR 2023);
- Enc2Share (Mouchet et al., PoPETs 2021 §4.7);
- benchmark MHE vs MP-SPDZ (Mouchet et al., 2021);
- Query Budget (Raisaro et al., JAMIA 2017; Salem et al., 2019 DP-SVT);
- "komite + 1 bit" dipersempit oleh threshold PSI (Ghosh & Simkin, CRYPTO 2019 / PKC 2023; Branco et al., PKC 2021).

Yang masih terbuka adalah pertanyaan security dari **komposisi dan keluarannya**:
- Apakah protokolnya benar-benar hanya membocorkan b_i atau B_OR (bukti)?
- Apa yang dibocorkan b_i atau B_OR itu sendiri kepada penanya yang adaptif (serangan)?
- Parameter apa yang menahannya (pertahanan)?
- Berapa biaya keamanannya (flooding, ukuran q, MPC)?

Review Codex sudah menandai celah ini: F05 (Teorema 1 hanya counting bound), F06 (Mode A ≈ oracle keanggotaan), dan F07 (IND-CPA^D belum dipetakan).

## 2. Framing baru

**Objek:** layanan *similar-patient query* (SPQ) atas vektor carrier varian langka q, x_i ∈ {0,1}^L di beberapa rumah sakit.
**Kontribusi:** keamanan layanan ini, dalam dua lapis yang selama ini tercampur [ANALISIS]:
- **Lapis 1 (keamanan protokol):** tidak ada pihak yang belajar lebih dari keluaran fungsionalitas ideal F_SPQ.
  Ini dibuktikan dengan simulasi.
- **Lapis 2 (privasi keluaran):** apa yang bisa disimpulkan dari keluaran F_SPQ di bawah kueri adaptif.
  Ini diukur dengan serangan dan dibatasi dengan pertahanan. Bukti Lapis 1 **tidak** menjamin Lapis 2.

**RQ yang dirumuskan ulang [USULAN]:**
- **RQ1 (Tahun 1; C1 + J1):** Apa yang dibocorkan oracle ambang Jaccard 1 bit atas vektor varian langka kepada penanya yang jujur-tapi-penasaran
  dan adaptif? Batas parameter apa (w_min, τ_min, B, DP-SVT) yang menahannya dengan biaya utilitas berapa?
  - *RQ1a (C1):* serangan dan pertahanan pada oracle, dengan mekanisme single-key BFV.
  - *RQ1b (J1):* protokol M rumah sakit yang mewujudkan F_SPQ (termasuk pertahanan RQ1a di dalam MPC) dengan bukti simulasi semi-honest
    terhadap cloud, ≤ M−1 rumah sakit, dan klinisi; parameter flooding yang tahan IND-CPA^D; serta biaya dibanding baseline MPC berfungsi identik.
- **RQ2 (Tahun 2; C2 + J2 / jalur IACR):** Fungsi kebocoran apa yang ditimbulkan pencarian sub-linier (pola akses LSH/blocking) dan threshold
  t-of-M dengan rumah sakit yang offline? Bagaimana membuktikan atau menyerangnya, dan berapa biayanya?
- **RQ3 (Tahun 3; J3):** Bagaimana bertahan terhadap klien jahat (kueri tidak biner, norma palsu) dan penanya adaptif lintas kerabat?
  Atau, sebagai alternatif: SoK privasi keluaran layanan kemiripan genomik terenkripsi.

## 3. Pilar security Tahun 1

### 3a. Model ancaman, fungsionalitas ideal, dan sketsa bukti

**Pertanyaan.** Apakah komposisi CKG → evaluasi ⟦Z_i⟧ → Enc2Share + flooding → MP-SPDZ mewujudkan F_SPQ, yang hanya mengeluarkan b_i atau B_OR?

**Yang sudah ada di repo:**
- tabel model ancaman di `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md` §B.1;
- persyaratan dari review Codex F01, F02, F07;
- bukti kebenaran sirkuit (SYNTHETIC: 0 mismatch, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`).

Belum ada definisi keamanan formal maupun bukti.

**Yang harus dikerjakan [USULAN]:**
1. **Definisi F_SPQ.**
   - Masukan: rumah sakit memberi x_i; klinisi memberi (q, τ = a/b).
   - F_SPQ memeriksa Guard 1/2, q biner, w_min ≤ |q| ≤ w_max, τ ≥ τ_min, dan pencacah budget.
   - Keluaran ke klinisi: b_i (Mode B) atau B_OR (Mode A).
   - Kebocoran yang diizinkan ke pihak lain: N_m, L, dan τ. τ ikut bocor karena cloud memakai a dan b dalam bentuk terbuka;
     pilihan ini harus dinyatakan, atau a dan b ikut dienkripsi.
2. **Kelas lawan:**
   - cloud;
   - ≤ M−1 = 2 rumah sakit;
   - klinisi;
   - klinisi + cloud;
   - klinisi + 2 rumah sakit.
   Semua semi-honest. Ciphertext klien yang malformed ada di luar model ini dan dicatat sebagai keterbatasan (lihat 3b).
3. **Sketsa bukti hibrida:**
   - H0 = eksekusi nyata.
   - H1: pesan Enc2Share dari pihak jujur diganti simulasi. Selisihnya statistik ≤ 2^−λ_s karena flooding.
   - H2: ciphertext pihak jujur diganti enkripsi 0. Ini berlaku karena RLWE/IND-CPA di bawah kunci bersama, dan s_m pihak jujur tidak diketahui lawan.
   - H3: transkrip MPC diganti simulator yang hanya diberi keluaran. Ini bergantung pada keamanan protokol MP-SPDZ yang dipilih;
     untuk 2 dari 3 berkolusi harus memakai protokol dishonest-majority (Codex F01).
   - H4 = dunia ideal.
   Titik yang wajib diisi: encoding share ke field MPC dan representasi bertanda (F02/F03), slot 1..n−1 (3b), perilaku abort, dan penurunan σ_flood.
4. **Keluaran:** satu bab model keamanan di J1 (teorema + bukti). Ringkasan model ancaman single-key (cloud dan klinisi) masuk C1.

### 3b. Kanal bocor implementasi

| Kanal | Fakta dari repo | Dampak dan pekerjaan |
|---|---|---|
| **Slot 1..n−1 dari ⟦Z_i⟧** | [FAKTA] Pada pasangan non-disjoint, slot 1..n−1 memuat (a+b)⟨q,x⟩: L=4096 → 4095/8191 slot; L=8192 → 8191/8191. Masking ×e₀ gagal (0/20) di t=1032193, depth 1, log2 q=120. Mask aditif lolos 20/20 (hanya uji noise). Depth 2 (log2 q=180) lolos, dengan ct 256,8 → 385,0 KiB. Sumber: `openfhe_feasibility_v2_SYNTHETIC_2026-11-25/..._notes_v2_2026-11-25.md` | [ANALISIS] **C1:** pemegang kunci yang mendekripsi penuh belajar ⟨q,x_i⟩ dan, dari Z_i, juga \|q\|+\|x_i\|. Artinya ia mengetahui skor Jaccard lengkap, bukan hanya margin. **J1:** dengan Enc2Share murni, slot lain tetap ter-share dan tidak terbuka. Kebocoran nyata hanya muncul bila ada dekripsi penuh, misalnya bila Mode B memakai threshold decryption biasa. Tetap dianjurkan dibersihkan, karena menyederhanakan bukti H1 dan menjadi pertahanan berlapis. Pilihan: hanya share slot 0, mask aditif per-share, t=65537 bila Guard 2 mengizinkan, atau depth 2. |
| **IND-CPA^D / noise flooding** | [FAKTA] Cheon et al. (ACM CCS 2024) dan Checri et al. (CRYPTO 2024) menunjukkan serangan CPA^D pada skema eksak dan threshold (CLAUDE.md §4 #10). OpenFHE tidak punya API E2S khusus (gap analysis v2 §B.4). | [ANALISIS] σ_flood harus diturunkan dari batas noise ciphertext hasil evaluasi, jumlah pihak, jumlah kueri, dan target jarak statistik 2^−λ_s, bukan disalin sebagai "2^40·σ" (Codex F07). Flooding menambah ±λ_s bit pada log2 q. Ini bisa memaksa q lebih besar, mungkin n = 16384 [PERLU VERIFIKASI: batas log q untuk 128 bit di n=8192]. Akibatnya ukuran ct dan latensi naik; ini **biaya keamanan** yang dilaporkan J1. **C1 juga terdampak:** klinisi mengirim ⟦q⟧ sendiri lalu menerima bit yang bergantung pada hasil dekripsi. Ciphertext dengan noise yang direkayasa bisa menjadi oracle kegagalan dekripsi. Perlu re-randomisasi atau flooding sebelum dekripsi, atau pembatasan noise ⟦q⟧ [PERLU VERIFIKASI: baca teks penuh Cheon/Checri]. |
| **Guard 2 (wrap-around)** | [FAKTA] Syarat max(2aw, (b−a)w) ≤ (t−1)/2 (CLAUDE.md §3A). Di t=65537, w=500, a=1: hanya b ≤ 66 yang lolos (cocok dengan τ=1/66 di OFHE1 v2). Di t=1032193: b−a ≤ 1032. | [ANALISIS] Guard 2 adalah syarat **kebenaran**, bukan pertahanan privasi. Di t=1032193, τ=1/500 lolos, sehingga probe satu lokus (3c) bekerja untuk semua \|x_i\| ≤ 500. Di t=65537, Guard 2 kebetulan memaksa τ ≥ 1/66, tetapi itu bisa dikalahkan dengan padding positif (Lampiran B.3). Wrap-around yang lolos akan membalik bit dan menjadi kanal bocor/kesalahan. |
| **Kueri tidak biner / norma palsu** | [FAKTA] Tercatat sebagai G6 (SLR). Review WP2 meminta validasi masukan. | [ANALISIS] Bila q_j = W ≫ 1 dan \|q\| dilaporkan 1, maka Z = (a+b)W·x_ij − a(1+\|x_i\|) ≥ 0 tepat ketika x_ij = 1, untuk **τ berapa pun**. Ini melewati τ_min. Mitigasi: cloud menghitung \|q\| sendiri dari ⟦q⟧ (penjumlahan slot, tanpa norma kiriman klinisi), dan biner-tidaknya q diuji dengan ZK-PoK (G6, Tahun 3) atau, di C1, oleh pemegang kunci. Uji Σq_j(q_j−1) ≡ 0 mod t di MPC perlu tetapi **tidak cukup**, karena suku-sukunya bisa saling meniadakan mod t. |

### 3c. Serangan dan pertahanan pada keluaran 1 bit — **analisis aljabar, BELUM DIUJI**

Derivasi lengkap ada di Lampiran B. Semua bagian ini adalah [ANALISIS] dan **[PERLU VERIFIKASI — cek literatur]** untuk kebaruannya.
Bentuknya sangat mirip serangan Beacon: keanggotaan oleh Shringarpure & Bustamante 2015 dan von Thenen et al. 2019 [keduanya PERLU VERIFIKASI,
belum di CLAUDE.md §4]; mitigasi oleh Raisaro et al. 2017 dan Venkatesaramani et al. 2023 (§4 #10). Pratapa & Essex 2024 serta Salem et al. 2019
membahas rilis bit; varian serangan probe-nya belum dicek. **Jangan diklaim baru** sebelum penelusuran (WP-LIT2, Lampiran D).

1. **Probe satu lokus (dicek ulang).** Ambil q = e_j, sehingga |q| = 1.
   - Bila x_ij = 1: ⟨q,x_i⟩ = 1, gabungan = 1 + |x_i| − 1 = |x_i|, jadi J = 1/|x_i|.
   - Bila x_ij = 0: J = 0/(1+|x_i|) = 0.
   - Dalam bentuk Z: Z = b − a|x_i| (bila x_ij = 1) atau −a(1+|x_i|) < 0 (bila x_ij = 0).
   - Dengan τ = a/b ≤ 1/|x_i|, berlaku b_i = x_ij tepat. Dengan τ ≤ 1/w_max (mis. 1/500), ini berlaku untuk semua rekam yang lolos Guard 1.
   - Kesimpulan: **satu kueri = satu alel pilihan penyerang.** Pada Mode B, satu kueri bahkan membuka **kolom j untuk seluruh N pasien** (N bit).
2. **Padding dengan lokus "pasti nol".** Bila sistem mewajibkan |q| ≥ w_min, penyerang menambah k−1 lokus langka yang hampir pasti tidak dibawa target.
   Lokus semacam ini bisa dipilih dari AF publik, misalnya gnomAD.
   - Hasilnya J = 1/(k + |x_i| − 1) bila x_ij = 1, dan 0 bila tidak.
   - Pertahanan τ_min hanya menahan bila τ_min > 1/(w_min + |x_i| − 1) untuk setiap rekam.
   - Karena Guard 1 mengizinkan |x_i| = 1, syarat yang aman secara seragam adalah **τ_min > 1/w_min**.
3. **Padding dengan lokus "pasti positif" mengalahkan τ_min.** Penyerang yang mengetahui r lokus yang dibawa target memakai q = {j} ∪ R, |R| = r.
   - Sumber pengetahuan ini bisa genom kerabat, data parsial publik, atau jawaban sebelumnya.
   - Bit yang keluar = x_ij tepat bila **τ|x_i| − 1 ≤ r < τ(|x_i| + 1)**. Rentang ini selalu memuat bilangan bulat, sehingga untuk **τ berapa pun**
     cukup r ≈ τ|x_i| lokus positif yang diketahui.
   - Contoh hitung (ilustrasi, bukan data): τ = 1/5, |x_i| = 60 → r ∈ {11, 12}.
   - |x_i| sendiri bisa dipelajari lewat kueri; itu juga memakan budget.
4. **Akibat untuk Teorema 1.** Counting bound I ≤ B tetap benar, tetapi **tidak mengukur risiko.** Ke-B bit bisa diarahkan ke lokus ClinVar paling sensitif.
   [FAKTA] Di chr22 ada 43 SNV P/LP yang juga ada di 1000G, dengan pembawa JPT/EAS/ALL = 1/8/42 (`experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md`).
   "94,6% entropi tersembunyi" dan "status pembawa varian patogenik terbuka" bisa benar **sekaligus**.
   **Ukuran privasi yang diusulkan:**
   - (i) *attribute advantage* per lokus sensitif, yaitu akurasi menebak x_ij setelah transkrip dikurangi tebakan dari prior AF;
   - (ii) *membership advantage* TPR − FPR pada permainan D0 vs D0 ∪ {target};
   - (iii) keberhasilan rekonstruksi (recall/F1 alel langka target) sebagai fungsi B;
   - (iv) jumlah kueri sampai pengungkapan sensitif pertama;
   - (v) rasio Shannon residual, hanya sebagai metrik **sekunder**.
5. **Mode A dan Mode B.**
   - Mode A dengan q = e_j dan τ ≤ 1/w_max: B_OR = OR_i x_ij. Ini persis kueri Beacon "apakah ada yang membawa alel j?".
   - Mode A dengan q = x_target: oracle keanggotaan berpotensi tinggi dengan satu kueri, tetapi bisa false positive dari kerabat atau profil serupa (Codex F06).
   - Mode B selalu membocorkan **indeks** rekam yang cocok dan volume Σb_i.
6. **Rencana eksperimen (C1, plaintext oracle; BFV untuk konfirmasi).** Rincian di Lampiran B.5.
   - Latar REAL: 1000G v5b chr22, tier JPT/EAS/ALL.
   - Kasus tanam diberi label SYNTHETIC.
   - Pengetahuan penyerang: K0 (panel + AF publik), K1 (+ r lokus positif), K2 (genom target).
   - Serangan A1–A6; pertahanan D1–D6: w_min, τ_min, B, batas Mode B / ukuran kohort minimum Mode A, DP-SVT (Salem 2019), dan audit kueri.
   - Utilitas diukur sebagai TPR pasangan bertanda tangan sama di bawah tiap pertahanan.

## 4. Peta 3 tahun yang security-dominan (ringkas; tabel lengkap di Lampiran C)

| Luaran | Judul kerja | Kontribusi security | Jadwal |
|---|---|---|---|
| **C1** (semester 1) | *"One Bit Is Not Enough: Probe Attacks and Parameter Floors for Encrypted Jaccard Similar-Patient Queries"* | Serangan A1–A4 + pertahanan τ_min/w_min/B pada oracle 1 bit; model ancaman single-key yang jujur (cloud dan klinisi; pemegang kunci melihat Z_i dan ⟨q,x_i⟩); sirkuit BFV depth 1 sebagai mekanisme; latar REAL | Submit 21 Jan 2027 (ACNS cycle 2) → notifikasi 25 Mar 2027 → online di SpringerLink ±Jun 2027 [PERLU VERIFIKASI] |
| **J1** (semester 2) | *"Bit-Only Multi-Hospital Similar-Patient Search: Simulation-Secure Hybrid FHE-to-MPC with Leakage-Bounded Outputs"* | F_SPQ + bukti simulasi; flooding yang memperhitungkan CPA^D; pertahanan di dalam MPC; evaluasi kebocoran 5 metrik di 3 tier; biaya vs baseline MPC identik LAN/WAN | Dikerjakan paralel Des–Apr; submit ≤ 30 Apr 2027 (IEEE Access) → online ≤ Sep 2027 **hanya bila** paling banyak satu putaran revisi (lihat §7) |
| **C2** | Kebocoran pola akses pada pencarian sub-linier (LSH/blocking): fungsi kebocoran + serangan *leakage-abuse* + padding | Definisi leakage + serangan + pertahanan | Submit bulan 15–17 |
| **J2** | t-of-M dengan dropout + DP-SVT di dalam MPC (G9) + kebocoran kerabat (G10) | Bukti + akuntansi DP adaptif | Submit bulan 21–22 |
| **J3** | J3-B: klien jahat (ZK-PoK well-formedness, norma dihitung server) atau J3-A: SoK privasi keluaran layanan kemiripan genomik | Malicious security / SoK | Submit bulan 26–28 |

Kaitan jalur IACR Tahun 2 (CLAUDE.md §7 2026-11-15) [USULAN]: kandidat paper IACR yang alami adalah definisi formal
"threshold set-similarity" beserta konstruksi dan bukti, ditambah serangan probe. Targetnya IACR CiC / ASIACRYPT 2028 / PKC 2029
[PERLU VERIFIKASI deadline]. Jalur TCHES (FPGA) tetap opsi bila Sensei menginginkannya.
Pemisahan C1/J1 tetap dijaga: C1 = analisis oracle + single-key; J1 = protokol multi-RS, bukti, CPA^D, dan pertahanan di MPC.
Perkiraan materi baru di J1 > 70%, karena serangan C1 di J1 hanya dirujuk dan diperluas ke Mode A/B multi-RS.

## 5. Venue C1 (tabel lengkap di Lampiran A)

**Kriteria (koreksi @avip 2026-11-27, menggantikan kriteria brief):**
- C1 harus sudah submit, dan sebisa mungkin sudah **ACCEPTED**, di semester 1 (Okt 2026–Mar 2027).
- Kriteria utama: **notifikasi ≤ ±akhir Mar 2027**, sehingga tenggat submit kira-kira Des 2026 sampai pertengahan Jan 2027.
- Notifikasi April = *meleset tipis*. Tenggat Feb–Apr = hanya cadangan.
- **"Published" (jawaban Q29):** paper dihitung terbit saat **muncul di IEEE Xplore, Springer LNCS (SpringerLink), atau Scopus**.
  Untuk tiap kandidat, Lampiran A memberi perkiraan tanggal online di perpustakaan digital penerbit. Bila indeks Scopus menyusul berbulan-bulan, itu dicatat sebagai risiko.
- Sisa waktu dihitung dari 27 Nov 2026.

**Rekomendasi [USULAN]:**
- **Utama: ACNS 2027, cycle 2** (konferensi utama).
  - Tenggat **21 Jan 2027**, sisa **±8 minggu**; notifikasi **25 Mar 2027** (✓ kriteria).
  - Springer LNCS, 20 halaman; perkiraan online di SpringerLink ±Jun 2027, sekitar konferensi 28 Jun–1 Jul [PERLU VERIFIKASI].
  - Isi security realistis siap: **ya, ketat.** Rinciannya: WP1b-ramping (±10 Des) → WP-ATK1 (±31 Des) → WP-DEF1 + konfirmasi BFV (±12 Jan) → draf + mock review (±19 Jan).
  - Risiko: venue kompetitif. Bila ditolak 25 Mar, tidak ada lagi venue dengan notifikasi ≤ Mar, jadi C1 bergeser ke cadangan di semester 2.
- **Alternatif 1 (dua kesempatan sebelum akhir Maret):** **IFIP SEC 2027** (tenggat **15 Des 2026**, sisa **±2,5 minggu**; notifikasi 18 Feb 2027 ✓).
  Bila ditolak, versi yang sudah diperbaiki dikirim ke **HybridPETs @ ACNS 2027** (tenggat 19 Feb, notifikasi **21 Mar** ✓).
  - IFIP SEC: Springer IFIP AICT, "indexed by DBLP and Scopus". Perkiraan online ±Jun 2027 [PERLU VERIFIKASI]. Maks 14 halaman, tidak anonim.
  - HybridPETs: LNCS post-proceedings gabungan workshop ACNS. Online **setelah** konferensi, kemungkinan Agu–Okt 2027 [PERLU VERIFIKASI].
    Ini risiko bagi syarat terbit ≤ Sep 2027.
  - Isi realistis untuk IFIP SEC: **hanya versi ramping.** Isinya: aljabar B.1–B.3 + simulasi oracle plaintext pada latar REAL JPT/EAS + konfirmasi BFV kecil.
    Syaratnya: G-a, G-b, G-d, G-s, dan G-t diputuskan paling lambat ±2 Des, dan review independen dipadatkan.
    Bila syarat itu tidak terpenuhi, pilih jalur Utama.
- **Alternatif 2:** **WISTP 2027** (LNCS menurut pihak ketiga). Tenggat 9 Des 2026 atau 2 Jan 2027 (sumber bertentangan); notifikasi 9 Feb 2027;
  konferensi 19–21 Mar 2027, Djerba (hibrida). Situs resmi tidak bisa diakses (ECONNREFUSED) → **seluruhnya [PERLU VERIFIKASI]**.
  Hanya layak bila tenggat 2 Jan terkonfirmasi (sisa ±5 minggu).
- **Cadangan (meleset tipis):** **IEEE ICCE-TW 2027.**
  - Tenggat 29 Jan 2027 (sisa ±9 minggu); notifikasi **1 Apr 2027**; 2 halaman.
  - Perkiraan online di IEEE Xplore ±Jul–Sep 2027, setelah konferensi 31 Mei–2 Jun [PERLU VERIFIKASI]. Pernyataan Xplore tidak tertulis di CFP.
  - Venue serupa yang juga meleset tipis: EMBC 2027 (notifikasi 16 Apr), IEEE CSF 2027 siklus winter (28 Jan → 5 Apr [PERLU VERIFIKASI]),
    dan COMPSAC 2027 Tokyo (±31 Jan → ±7 Apr, pihak ketiga [PERLU VERIFIKASI]).
- **Cadangan (tenggat Feb–Apr, notifikasi April–Mei):** SECRYPT 2027 dan ACISP 2027 [PERLU VERIFIKASI].
  SECRYPT diturunkan peringkatnya karena SCITEPRESS bukan Xplore/LNCS, sehingga baru dihitung "terbit" setelah terindeks Scopus,
  dan itu bisa menyusul berbulan-bulan setelah Jul 2027.
- **Larangan submit ganda:** isi yang sama tidak boleh dikirim ke dua venue sekaligus. Jadi:
  - Utama (ACNS, 21 Jan) dan Alternatif 1 (IFIP SEC, 15 Des) **saling meniadakan**, karena review IFIP SEC masih berjalan sampai 18 Feb.
  - ICCE-TW (29 Jan) hanya bisa dipakai bila jalur yang dipilih dibatalkan sebelum tenggatnya.
  - **Titik keputusan pertama: ±2 Des 2026** (IFIP SEC atau ACNS). **Titik keputusan kedua: ±15 Jan 2027** (ACNS atau mundur ke ICCE-TW).

**Isi C1 lama vs baru:**
- Lama: correctness + ROC Jaccard vs Hamming/cosine + biaya BFV. Tidak ada klaim security, dan pemegang kunci melihat Z_i (gap analysis v2 §A.3).
- Baru: serangan + pertahanan + model ancaman jujur, dengan BFV sebagai mekanisme. Sebagian besar sudah tercakup data REAL yang ada.

## 6. Yang dibekukan, ditunda, dan tetap (rinci di Lampiran D)

- **Tetap:**
  - WP1 (selesai), ClinVar (selesai) → menjadi substrat serangan.
  - WP1b versi ramping: carrier `.npy`, aturan panel, buang rekam kosong.
  - WP4 BFV single-key pada REAL, plus penanganan slot.
  - WP7 dan WP8, dengan isi diperluas ke bukti dan CPA^D.
  - WP2 dan WP3 (sudah selesai).
- **Diubah:**
  - WP4a menjadi "utilitas di bawah pertahanan". ROC klinis 4 metrik dan kalibrasi τ klinis dibekukan;
    rentang τ yang diizinkan ditentukan oleh τ_min security dan dicek utilitasnya.
  - WP5/WP6 mengikuti format venue baru.
- **Baru:** WP-ATK1, WP-DEF1, WP-SEC1, WP-LIT2 (cek kebaruan serangan).
- **Dibekukan/ditunda:**
  - Jaccard tingkat gen dan spike-in S2 (G-e) → ditunda.
  - HPO → Tahun 3, opsional.
  - LR3 (TEE/FPGA/packing) → setelah J1 / jalur IACR.
  - jMorp (Q8) → tetap ditunda.
  - Pengembangan MAF/gnomAD lebih lanjut → dibekukan; hasil yang ada dipakai sebagai prior penyerang.

## 7. Keputusan yang diminta dan risiko

**Keputusan (bernomor):**
1. Setujui framing dua lapis (keamanan protokol + privasi keluaran) dan RQ1–RQ3 baru (**G-s**).
2. Pilih jalur C1 paling lambat **±2 Des 2026**:
   - (a) ACNS 2027 cycle 2 (rekomendasi), atau
   - (b) rantai IFIP SEC → HybridPETs;
   - ICCE-TW sebagai cadangan.
   Konfirmasi juga ke Sensei bahwa workshop (HybridPETs) dihitung sebagai "konferensi internasional", dan apakah SpringerLink online
   cukup tanpa menunggu Scopus (**G-t**, menggantikan G-f).
3. Setujui isi C1 baru (serangan + pertahanan + mekanisme BFV) dan model ancaman single-key: pemegang kunci = kustodian tepercaya
   yang tidak berkolusi dengan klinisi (**G-u**).
4. Setujui paket ukuran privasi (i)–(v) dan batas etika: serangan hanya pada data publik, kasus tanam berlabel SYNTHETIC (**G-v**).
5. Pilih pertahanan yang diimplementasikan di C1: w_min + τ_min + B; DP-SVT di C1 hanya sebagai simulasi plaintext atau langsung ke J1 (**G-w**).
6. Setujui pembekuan/penundaan di §6 dan revisi WORKPLAN v3 + brief (**G-p**). Dokumen kanonik ditulis ulang oleh Antigravity
   setelah Sensei setuju (**G-x**).
7. Jawab gerbang lama yang masih dibutuhkan C1: G-a, G-b, G-d, G-m (G-c dan G-l disederhanakan).

**Risiko:**
- **Jadwal C1.**
  - ACNS (21 Jan) menyisakan ±8 minggu; IFIP SEC (15 Des) hanya ±2,5 minggu.
  - WP-ATK1/WP-DEF1 cukup memakai oracle plaintext (BFV eksak; 0 mismatch SYNTHETIC), sehingga jalur kritisnya adalah WP1b-ramping → WP-ATK1 → draf.
  - Jalur kritis itu bergantung pada jawaban G-a, G-b, G-d, G-s, dan G-t minggu ini.
  - Bila ACNS menolak (25 Mar), penerimaan C1 pasti bergeser ke semester 2.
- **Jadwal J1 (semester 2) dan syarat terbit ≤ Sep 2027.**
  - Submit ≤ 30 Apr 2027 menyisakan ±5 bulan untuk review, revisi, dan online sebelum akhir Sep.
  - Ini realistis hanya di jurnal dengan keputusan cepat. IEEE Access biasanya memberi keputusan pertama dalam hitungan minggu dan menerbitkan Early Access di Xplore
    [PERLU VERIFIKASI: lama review dan status Q1].
  - Satu kali *major revision* bisa melewati September. Jurnal cadangan (Bioinformatics, JBHI, CBM) hampir pasti lebih lambat.
  - J1 harus dikerjakan paralel sejak Des (WP-SEC1, WP7) agar tidak menunggu C1.
  - Bukti + MPC + CPA^D jauh lebih berat daripada rencana lama.
- **Kecocokan venue dan arti "published".**
  - HybridPETs: post-proceedings bisa online setelah September.
  - SECRYPT: baru dihitung setelah Scopus, yang bisa menyusul berbulan-bulan.
  - WISTP dan ACISP: tanggal belum resmi.
  - ICCE-TW: Xplore setelah konferensi.
  - Status "workshop" mungkin dinilai berbeda oleh komite kelulusan → tanya Sensei.
- **Novelty serangan.** Probe dan padding sangat mungkin sudah dikenal: Beacon, oracle keputusan biometrik, *query auditing*.
  Bila ternyata sudah ada, kontribusi C1 bergeser ke **instansiasi + pengukuran pada data REAL + batas parameter + biaya pertahanan**,
  yang masih sah untuk paper security terapan. WP-LIT2 wajib sebelum draf.
- **Kebocoran pada C1 single-key.** Pemegang kunci melihat q (karena terenkripsi di bawah kuncinya), Z_i, dan ⟨q,x_i⟩. C1 harus menyatakannya terbuka.

---

## Lampiran A — Opsi venue C1 (dicek 2026-11-27; kriteria diperbarui @avip 2026-11-27)

**Kriteria:**
- Notifikasi ≤ ±akhir Mar 2027 (utama). Notifikasi April = *meleset tipis*. Tenggat Feb–Apr = cadangan.
- "Published" = muncul di IEEE Xplore / SpringerLink (LNCS dan seri Springer) / Scopus (Q29).
- Kecuali ditandai, tanggal dibaca langsung dari situs resmi pada **2026-11-27**. Jam tenggat umumnya AoE.
- "Sisa" = minggu dari 27 Nov 2026 sampai tenggat.
- "Isi siap?" = penilaian apakah C1 versi security (aljabar + simulasi oracle plaintext di latar REAL + konfirmasi BFV) bisa siap tepat waktu.
- Perkiraan tanggal online adalah pola umum penerbit, **bukan** pernyataan CFP: semuanya [PERLU VERIFIKASI], kecuali bila CFP menyatakannya.

| Venue | Status kriteria | Penerbit / indeks | Batas hlm | Tenggat | Sisa | Notifikasi | Konferensi | Perkiraan online di perpustakaan digital | Isi siap? | Risiko | Sumber (akses 2026-11-27) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **ACNS 2027, cycle 2** | ✓ (notif 25 Mar) | Springer LNCS | 20 hlm tanpa referensi | **21 Jan 2027** | ±8 mgg | 25 Mar 2027 | 28 Jun–1 Jul 2027, Egham (UK) | SpringerLink ±Jun 2027 (sekitar konferensi) [PERLU VERIFIKASI]; Scopus menyusul | **Ya, ketat** | Kompetitif; bila ditolak tidak ada venue lain dengan notifikasi ≤ Mar | https://acns2027.isg.rhul.ac.uk/ ; /calls/papers |
| **IFIP SEC 2027** | ✓ (notif 18 Feb) | Springer IFIP AICT; "indexed by DBLP and Scopus" | ≤ 14 hlm termasuk referensi; tidak anonim | **15 Des 2026** | ±2,5 mgg | 18 Feb 2027 | 14–16 Jun 2027, Linköping | SpringerLink ±Jun 2027 [PERLU VERIFIKASI]; Scopus bisa menyusul berbulan-bulan | **Hanya versi ramping**, bila gerbang diputuskan ≤ ±2 Des | Waktu sangat sempit; review independen harus dipadatkan | https://www.ifipsec.org/ ; /cfp.html |
| **HybridPETs @ ACNS 2027** | Tenggat Feb (cadangan), tetapi notif 21 Mar ✓ | LNCS, post-proceedings gabungan workshop ACNS | ≤ 18 hlm tanpa referensi; ≤ 24 total | 19 Feb 2027 | ±12 mgg | 21 Mar 2027 | 28 Jun–1 Jul 2027 | Post-proceedings: setelah konferensi, ±Agu–Okt 2027 [PERLU VERIFIKASI] → **risiko** untuk ≤ Sep | Ya | Workshop edisi pertama; tanggal online | https://hybridpets.github.io ; https://acns2027.isg.rhul.ac.uk/workshops |
| **WISTP 2027** | ✓ bila benar (notif 9 Feb) | LNCS (pihak ketiga) | full 16 / short 8 (pihak ketiga) | 9 Des 2026 **atau** 2 Jan 2027 (bertentangan) | ±1,5 atau ±5 mgg | 9 Feb 2027 | 19–21 Mar 2027, Djerba (hibrida) | ±Mar–Apr 2027 [PERLU VERIFIKASI] | Hanya bila tenggat 2 Jan | **Situs resmi tidak bisa diakses (ECONNREFUSED)**; semua [PERLU VERIFIKASI] | https://www.myhuiban.com/conference/785 ; https://infosec-conferences.com/event/20270319-international-conference-on-information-security-theory-and-practice/ (pihak ketiga) |
| **ACM AsiaCCS 2027, cycle 2** | ✓ (notif 31 Mar) | ACM DL (tersirat dari template) | 12 + 10 hlm | **11 Des 2026** | ±2 mgg | 31 Mar 2027 | 12–16 Jul 2027, Makau | ACM DL ±Jul 2027 [PERLU VERIFIKASI]; bukan Xplore/LNCS, jadi dihitung saat Scopus → **risiko** | **Tidak** | Top-tier; waktu terlalu sempit | https://asiaccs2027.cityu.edu.mo/home/ ; /call-for-papers/ |
| **PoPETs 2027, Issue 3** | Tenggat 30 Nov 2026 | Jurnal PoPETs | 12 hlm badan | 30 Nov 2026 | 3 hari | 1 Feb 2027 | PETS 19–24 Jul 2027 | — | **Tidak** | — | https://petsymposium.org/cfp27.php |
| **IEEE ICCE-TW 2027** | *Meleset tipis* (notif 1 Apr) | IEEE (Xplore tidak tertulis di CFP) [PERLU VERIFIKASI] | 2 hlm | 29 Jan 2027 | ±9 mgg | 1 Apr 2027 | 31 Mei–2 Jun 2027, Penghu | Xplore ±Jul–Sep 2027 [PERLU VERIFIKASI] | Ya (versi 2 hlm) | Bukan venue security; Xplore setelah konferensi | https://www.icce-tw.org/ ; PDF CFP `icce-tw.org/files/2027ICCETW-CFP.pdf` |
| **IEEE EMBC 2027** (pembanding, bukan security) | *Meleset tipis* (notif 16 Apr) | IEEE Xplore + PubMed untuk full paper (tersirat; 1 hlm tidak terindeks) | 5 hlm (4 + 1 referensi) | 24 Jan 2027 | ±8 mgg | 16 Apr 2027 | 11–15 Jul 2027, Singapura | Xplore ±Agu–Sep 2027 [PERLU VERIFIKASI] | Ya | Bukan bidang lab | https://embc.embs.org/2027/important-dates/ ; /papers/ |
| **IEEE CSF 2027, siklus winter** | *Meleset tipis* (notif 5 Apr) | IEEE CS [PERLU VERIFIKASI] | — | 28 Jan 2027 [dari cuplikan pencarian halaman resmi; tidak dibuka] | ±9 mgg | 5 Apr 2027 | Tokyo (2027) [PERLU VERIFIKASI] | [PERLU VERIFIKASI] | Kurang cocok (CSF = teori formal) | Butuh bukti formal | https://www.ieee-security.org/TC/CSF2027/cfp.html (belum dibaca langsung) |
| **IEEE COMPSAC 2027** | *Meleset tipis* (notif ±7 Apr) | IEEE Xplore [PERLU VERIFIKASI] | — | ±31 Jan 2027 (pihak ketiga) | ±9 mgg | ±7 Apr 2027 | 13–16 Jul 2027, Tokyo | Xplore setelah konferensi [PERLU VERIFIKASI] | Ya | Halaman resmi 403; ada/tidaknya simposium security tidak diketahui | https://www.myhuiban.com/conference/179 (pihak ketiga) |
| **SECRYPT 2027** | Cadangan (tenggat Feb; notif 9 Apr) | SCITEPRESS; "submitted for indexation by SCOPUS" | full 12 / short 8 / position 8 | Tahap 1: 16 Feb 2027; tahap 2: 25 Mar 2027 | ±11 mgg | 9 Apr / 19 Mei 2027 | 20–22 Jul 2027, Roma | SCITEPRESS DL ±Jul 2027 [PERLU VERIFIKASI], tetapi bukan Xplore/LNCS → dihitung saat Scopus, yang bisa berbulan-bulan → **risiko** | Ya | Arti "published" menurut Q29 | https://secrypt.scitevents.org/ImportantDates.aspx ; /Guidelines.aspx |
| **ACISP 2027** | Cadangan (±1 Mar → ±16 Apr) [PERLU VERIFIKASI] | Springer LNCS (pola 2026) | 20 hlm (pola 2026) | ±1 Mar 2027 (pihak ketiga) | ±13 mgg | ±16 Apr 2027 | ±7 Jul 2027, Melbourne | SpringerLink ±Jul 2027 [PERLU VERIFIKASI] | Ya | Situs resmi 2027 tidak ada (404) | https://acisp-conference.github.io/acisp2026/cfp.html (pola 2026); https://www.myhuiban.com/conference/366 |
| **ACNS 2027 poster** | Cadangan (5 Apr → 19 Apr) | LNCS post-proceedings | ≤ 5 hlm | 5 Apr 2027 | ±18 mgg | 19 Apr 2027 | 28 Jun–1 Jul 2027 | Post-proceedings [PERLU VERIFIKASI] | Ya | Bobot poster untuk syarat lulus | https://acns2027.isg.rhul.ac.uk/calls/posters |
| **CyberBio @ IEEE SPW 2027** | Belum diketahui | IEEE Xplore (SPW) — pola 2026 | 2026: full 6–10 / short ≤ 5 | CFP 2027 belum ada | — | — | 20 Mei 2027, Montreal | Xplore setelah SPW [PERLU VERIFIKASI] | — | Topik cyberbiosecurity cocok; tanggal belum ada | https://sp2027.ieee-security.org/workshops.html ; pola 2026: https://www.cyberbio26.ieee-security.org/cfp.html |
| **ARES 2027** | Belum diketahui | [PERLU VERIFIKASI] | — | CFP "available soon" | — | — | 24–27 Agu 2027, Venesia | — | — | — | https://www.ares-conference.eu/ |
| **IEEE CSR 2027** | Belum diketahui | IEEE Xplore (pola) [PERLU VERIFIKASI] | — | pola 2026: 2 Feb (ext. 9 Mar) | — | pola: Mar–Apr | pola: awal Agu | — | — | — | https://www.ieee-csr.org/ (halaman 2026) |
| **ICICS 2027** | **Gugur** | Format LNCS | ≤ 18 hlm | 28 Feb 2027 | — | 30 Apr 2027 | 27–30 Okt 2027, Chengdu | Okt 2027 atau lebih lambat | — | Terbit setelah Sep | https://easychair.org/cfp/ICICS2027 |
| **EAI SecureComm 2027** | **Gugur** | Springer LNICST | 12–20 hlm | 1 Feb 2027 | — | — | 15–18 Okt 2027, Hefei | Setelah Okt | — | — | https://easychair.org/cfp/securecomm2027 |
| **IWSEC 2027** | **Gugur** | Springer LNCS (pola) | — | Situs "準備中" | — | — | pola Nov | Nov 2027 | — | — | https://www.iwsec.org/2027/index.html |
| **WISA 2027 / AsiaJCIS 2027 / GenoPri / TrustCom 2027** | Tidak terverifikasi | — | — | WISA 2026 = 26–28 Agu 2026 (tanggal tenggat tidak terbaca); AsiaJCIS: DNS gagal; GenoPri: tidak ditemukan; TrustCom: tidak dicek | — | — | — | — | — | — | https://wisa.or.kr/ |

**Logika rekomendasi.** Hanya ACNS cycle 2, IFIP SEC, (WISTP), dan AsiaCCS yang terverifikasi memenuhi notifikasi ≤ Mar dengan tenggat Des–Jan.
- AsiaCCS dan PoPETs: waktunya tidak cukup.
- WISTP: situs resminya tidak bisa diakses.
- Pilihan tersisa: **ACNS** (satu kesempatan, ±8 minggu, kualitas lebih baik) atau **IFIP SEC → HybridPETs** (dua kesempatan, keduanya bernotifikasi ≤ Mar,
  tetapi IFIP SEC hanya ±2,5 minggu dan HybridPETs berisiko online setelah September).

## Lampiran B — Aljabar serangan (ANALISIS, belum diuji)

Notasi CLAUDE.md §3: u = |q|, v = |x_i|, c = ⟨q,x_i⟩, τ = a/b tereduksi, J = c/(u+v−c), Z = (a+b)c − a(u+v), dan b_i = 1 ⇔ Z ≥ 0 ⇔ J ≥ τ.

**B.1 Probe satu lokus.** Ambil q = e_j, sehingga u = 1 dan c = x_ij.
- x_ij = 1 → Z = (a+b) − a(1+v) = b − av → b_i = 1 ⇔ v ≤ b/a ⇔ τ ≤ 1/v.
- x_ij = 0 → Z = −a(1+v) ≤ −a < 0 → b_i = 0 (Guard 1 menjamin v ≥ 1; sebenarnya cukup u = 1).
- Jadi b_i = x_ij bila τ ≤ 1/v. Dengan v ≤ w_max dan τ ≤ 1/w_max, ini berlaku untuk semua rekam.

Cek Guard 2 (τ = 1/500, w = 500):
- t = 1032193: max(1000, 249500) ≤ 516096 → **lolos**.
- t = 65537: 249500 > 32768 → ditolak. τ terkecil yang lolos adalah 1/66 (b−1 ≤ 32768/500).

**B.2 Padding nol (k−1 lokus dummy, target tidak membawa satu pun).** Ukuran kueri u = k, irisan c = x_ij.
- x_ij = 1 → J = 1/(k+v−1). x_ij = 0 → J = 0. Jadi bit = x_ij ⇔ τ ≤ 1/(k+v−1).
- Dengan kewajiban u ≥ w_min, penyerang memakai k = w_min, sehingga syarat menahan adalah τ_min > 1/(w_min + v − 1) untuk setiap rekam.
- Karena v bisa bernilai 1, syarat seragamnya adalah **τ_min > 1/w_min**.
- Bila dummy ternyata dibawa target (probabilitasnya kecil, kira-kira AF), bit bisa salah. Akurasi serangan ≈ 1 − Σ AF dummy.
  AF bisa diperkirakan dari gnomAD sebagai prior publik.

Ilustrasi dengan |x_i| dari WP1 (`experiments/results/wp1_maf_REAL_2026-11-15/*.md`; panel acak seed 42, **bukan** aturan panel final; tanpa pertahanan, k = 1):
- **t = 65537 (τ ≥ 1/66):**
  - JPT A1 L=8192 punya min |x_i| = 76 → probe polos selalu memberi 0 (tertahan kebetulan).
  - EAS A1 L=8192 (min 11, median 32, maks 77) → probe berhasil pada rekam dengan |x_i| ≤ 66, yaitu sebagian besar rekam.
  - ALL A2 L=8192 (maks 55) → probe berhasil pada semua rekam non-kosong.
- **t = 1032193:** tidak ada yang tertahan.

**B.3 Padding positif (penyerang tahu r lokus positif R).** Ambil q = {j} ∪ R, sehingga u = r+1 dan c = r + x_ij.
- x_ij = 1 → J = (r+1)/v ≥ τ ⇔ r + 1 ≥ τv.
- x_ij = 0 → J = r/(1+v) < τ ⇔ r < τ(1+v).
- Jadi bit = x_ij ⇔ **τv − 1 ≤ r < τ(v+1)**. Rentang ini panjangnya 1 + τ > 1, sehingga selalu memuat bilangan bulat.
- Untuk memenuhi w_min, tambahkan d dummy: J₁ = (r+1)/(d+v) dan J₀ = r/(1+d+v). Rentang r tetap ada.
- Contoh hitung: τ = 1/5, v = 60 → r ∈ {11, 12}. Cek dengan r = 11 (q = 12 lokus): Z = 6s − 72, sehingga Z ≥ 0 ⇔ s ≥ 12 ⇔ x_ij = 1 ✓.
- **Kesimpulan:** τ_min tidak menahan penyerang yang punya informasi samping. Butuh B, DP, atau audit kueri.
  Kerabat derajat 1 membagi sebagian besar alel langka [PERLU VERIFIKASI angka].

**B.4 Akibat untuk budget dan Teorema 1.**
- Setiap kueri memberi tepat 1 bit tentang x_ij yang **dipilih penyerang**. B = 20 berarti 20 status pembawa lokus pilihan.
- Pada Mode B, satu kueri membuka N bit, yaitu satu kolom penuh.
- I(X_i; b_{1:B}) ≤ B tetap benar, tetapi rasio "≥ 94,6%" bukan ukuran risiko. Gunakan metrik (i)–(iv) di §3c.
- Budget per klinisi dapat dilewati dengan klinisi yang berkolusi (Sybil) bila akun tidak diverifikasi (Raisaro 2017 mensyaratkan akun non-anonim).

**B.5 Rencana eksperimen (WP-ATK1/WP-DEF1).**
- **Data:**
  - Latar REAL: 1000G v5b chr22, tier JPT/EAS/ALL, panel menurut G-a/G-b.
  - Target sensitif: 43 SNV P/LP ClinVar yang ada di 1000G, ditambah lokus langka acak.
  - Kasus tanam (spike-in S1) berlabel SYNTHETIC, hanya untuk utilitas.
  - AF gnomAD v2.1.1 (`maf_external_reference_v2_REAL_2026-11-25/`) dipakai sebagai prior publik penyerang untuk memilih dummy.
- **Oracle:** fungsi plaintext b_i = 1(Z_i ≥ 0). Sampel kecil dijalankan ulang di OpenFHE BFV untuk konfirmasi bit identik.
- **Serangan:**
  - A1: probe e_j (Mode B);
  - A2: padding nol;
  - A3: padding positif (K1, r dari genom "kerabat" sintetis atau subset alel target);
  - A4: Mode A, Beacon-alel dan q = x_target, pada permainan D0 vs D0 ∪ {target};
  - A5: rekonstruksi adaptif berantai di bawah B;
  - A6: inferensi |x_i| lewat sapuan τ, dihitung sebagai kueri.
- **Pertahanan:** D1 w_min; D2 τ_min (B.2); D3 B per klinisi per target; D4 Mode A saja + ukuran kohort minimum;
  D5 DP-SVT plaintext (Salem 2019 sebagai pembanding); D6 penolakan kueri yang lokusnya terlalu jarang di kohort (audit; perlu desain oblivious di J1).
- **Metrik:** (i)–(v) di §3c, plus TPR/FPR utilitas pasangan tanam per pertahanan. CI bootstrap per individu.
- **Keluaran:** `experiments/results/attack_oracle_REAL_<tgl>/` (latar REAL; kasus tanam ditandai SYNTHETIC di dalamnya).

## Lampiran C — Peta 3 tahun (rinci)

| Luaran | Gap (baru) | Kontribusi security | Data | Venue (cek ulang) | Jadwal |
|---|---|---|---|---|---|
| C1 | G8 (1 bit ≠ privat) + G1 sebagai mekanisme | Serangan A1–A4, batas τ_min/w_min, B, biaya; model ancaman single-key | 1000G chr22 REAL (JPT, EAS); ClinVar target; spike-in SYNTHETIC | ACNS 2027 cycle 2 (utama) atau IFIP SEC → HybridPETs; cadangan ICCE-TW (meleset tipis) | Semester 1: submit 21 Jan 2027 → notifikasi 25 Mar → online di SpringerLink ±Jun 2027 [PERLU VERIFIKASI] |
| J1 | G2 + G7 (CPA^D) + G8/G13 (metrik) + G3 (biaya) | F_SPQ + bukti simulasi; flooding terturunkan; pertahanan di MPC (τ_min, budget rahasia, opsi DP-SVT); slot; evaluasi Mode A/B multi-RS; baseline MPC identik LAN/WAN | 3 tier + 3 RS (835/835/834) + N=10.000 resampling | IEEE Access; cadangan Bioinformatics, JBHI, CBM (Q1 [PERLU VERIFIKASI]) | Semester 2: dikerjakan paralel sejak Des; submit ≤ 30 Apr 2027 → online (Xplore Early Access) ≤ Sep 2027 hanya bila ≤ 1 putaran revisi; cadangan jurnal lebih lambat → risiko melewati Sep |
| C2 | G4 sebagai masalah leakage | Fungsi kebocoran pola akses LSH, serangan leakage-abuse, dummy padding + bukti | Biobank sintetis N=10⁴–10⁵ | Venue security yang prosidingnya di Xplore/LNCS (kriteria Q29) [PERLU VERIFIKASI] | Submit bulan 15–17; hitung tanggal online di perpustakaan digital, bukan tanggal konferensi |
| J2 | G5 + G9 + G10 | t-of-M dengan dropout (bedakan dari Helium CCS 2024), DP-SVT di MPC dengan akuntansi adaptif, kebocoran kerabat | Federasi M=5–10 | IEEE Access / TDSC (Q1 [PERLU VERIFIKASI]) | Submit bulan 21–22 |
| Jalur IACR (Tahun 2, paralel/pengganti C2) | Formal threshold set-similarity | Definisi + konstruksi + bukti, termasuk serangan probe sebagai motivasi | — | IACR CiC / ASIACRYPT 2028 / PKC 2029 / TCHES (FPGA) [PERLU VERIFIKASI] | Bulan 13–24 |
| J3-B / J3-A | G6 / sintesis | ZK-PoK well-formedness + norma dihitung server + budget LD-aware / SoK privasi keluaran | 1000G + ClinVar | IEEE TIFS / Access / PoPETs [PERLU VERIFIKASI] | Submit bulan 26–28 |

## Lampiran D — WP dan gerbang

**WP**

| WP | Status lama | Usulan | Alasan |
|---|---|---|---|
| WP1, WP1-val, MAF2, ClinVar | Selesai | **Tetap, dipakai ulang** | \|x_i\| menentukan keberhasilan probe; gnomAD = prior penyerang; ClinVar = target sensitif |
| WP1b | Menunggu G-a…G-m | **Ramping:** `.npy` + aturan panel (slot lokus ClinVar) + buang rekam kosong + spike-in S1 minimal | Dibutuhkan WP-ATK1 dan utilitas |
| WP4a | ROC 4 metrik + kalibrasi τ | **Diubah** menjadi "utilitas di bawah pertahanan"; ROC klinis dan Jaccard gen **dibekukan** | Bukan klaim security |
| **WP-ATK1 (baru)** | — | Simulasi serangan A1–A6 pada oracle plaintext, latar REAL | Inti C1 |
| **WP-DEF1 (baru)** | — | Pertahanan D1–D6 + kurva privasi–utilitas | Inti C1/J1 |
| **WP-LIT2 (baru)** | — | Cek kebaruan probe/padding (Beacon, oracle keputusan, query auditing, Pratapa & Essex, Salem) | Risiko novelty |
| WP4 | BFV single-key REAL | **Tetap, diperkecil:** mekanisme OpenFHE pada subset REAL + konfirmasi bit + biaya pertahanan; perbaikan REV9/WP2 | Mekanisme C1 |
| **WP-SEC1 (baru)** | — | F_SPQ, sketsa bukti, penurunan σ_flood, analisis CPA^D (termasuk ⟦q⟧ klinisi di C1) | J1 (+ paragraf C1) |
| WP5/WP6 | Draf ICCE-TW 2 hlm | **Diubah:** format venue G-t (ACNS 20 hlm LNCS; IFIP SEC 14 hlm; ICCE-TW 2 hlm sebagai cadangan) | Venue |
| WP7 | J1 hybrid | **Diperluas:** pertahanan di MPC + slot-0-only + flooding terturunkan + baseline identik | J1 |
| WP8 | Draf J1 | Tetap; bab keamanan baru | J1 |
| LR3 (TEE/FPGA/packing), HPO, jMorp | Kandidat | **Ditunda** | Di luar RQ1 |

**Gerbang**

| Gerbang | Usulan |
|---|---|
| G-a (MAF) | Tetap dibutuhkan (rekomendasi lama cukup) |
| G-b (panel L) | Tetap |
| G-c (signature) | Disederhanakan: satu gen cukup untuk utilitas |
| G-d (rekam kosong ALL) | Tetap |
| G-e (Jaccard gen) | **Tidak diperlukan** untuk C1; ditunda |
| G-f (venue C1) | **Diganti G-t** |
| G-g (library J1) | Tetap; tambah kriteria: dukungan E2S + flooding (Lattigo `mpbgv` vs OpenFHE manual) |
| G-h (revisi dokumen) | Digabung ke G-x |
| G-i (commit) | Tetap |
| G-j (submit C1) | Tetap |
| G-k (jalur MPC/field/t) | Tetap; t dipilih dengan Guard 2 + flooding + jalur perbandingan |
| G-l (ukuran kasus/split) | Disederhanakan (utilitas saja) |
| G-m (lokus P/LP) | Tetap; kini juga menentukan himpunan target serangan |
| G-n (RQ/gap) | **Diganti G-s** |
| G-o (LR3/IACR) | Ditinjau ulang: jalur IACR menjadi inti Tahun 2 |
| G-p (WORKPLAN) | Dibutuhkan: WORKPLAN v3 |
| **G-s** | Adopsi framing security + RQ baru (Sensei) |
| **G-t** | Venue C1 + konfirmasi syarat lulus |
| **G-u** | Model ancaman dan isi C1 |
| **G-v** | Paket metrik privasi + batas etika serangan |
| **G-w** | Pertahanan yang diimplementasikan di C1 vs J1 |
| **G-x** | Penulisan ulang dokumen kanonik (Antigravity) setelah G-s |

**Jadwal mundur C1 (usulan, jalur Utama ACNS cycle 2, 21 Jan 2027):**
1. Keputusan G-s/G-t (ACNS vs IFIP SEC) dan G-a/G-b/G-d paling lambat ±2 Des.
2. WP1b-ramping ±10 Des.
3. WP-LIT2 ±15 Des (paralel).
4. WP-ATK1 ±24 Des.
5. WP-DEF1 + utilitas ±5 Jan.
6. WP4 konfirmasi BFV ±8 Jan.
7. Draf ±12 Jan.
8. Review independen + mock review ±17 Jan. **Titik keputusan mundur ke ICCE-TW: ±15 Jan.**
9. G-j ±19 Jan.
10. Submit 21 Jan.

**Jalur Alternatif 1 (IFIP SEC 15 Des → HybridPETs 19 Feb):**
1. Gerbang ±2 Des.
2. WP1b-ramping + WP-ATK1 (A1–A3 saja) ±9 Des.
3. Draf ±11 Des.
4. Review dipadatkan ±13 Des.
5. Submit 15 Des.
6. Bila ditolak 18 Feb: revisi kilat, lalu kirim ke HybridPETs 19 Feb (draf revisi disiapkan sejak Jan).

**J1 (semester 2):**
1. WP-SEC1 + WP7 berjalan paralel sejak Des (tidak menunggu C1).
2. Bukti + implementasi MPC ±Mar.
3. Draf ±15 Apr.
4. Submit ≤ 30 Apr 2027.

## Lampiran E — Daftar [PERLU VERIFIKASI]

1. Kebaruan serangan probe satu lokus dan padding (B.1–B.3) terhadap literatur Beacon, oracle keputusan, dan *query auditing* (WP-LIT2).
2. Shringarpure & Bustamante (AJHG 2015) dan von Thenen et al. (Bioinformatics 2019): disebut di MASTER/SLR, tetapi belum ada di CLAUDE.md §4.
3. Detail serangan CPA^D (Cheon et al. CCS 2024; Checri et al. CRYPTO 2024) untuk kasus ⟦q⟧ yang dipilih klinisi pada C1 single-key. Sejauh ini hanya abstrak yang dibaca.
4. Batas log2 q untuk keamanan 128 bit di n = 8192, dan apakah flooding memaksa n = 16384.
5. Tanggal online di perpustakaan digital (SpringerLink / Xplore / ACM DL / SCITEPRESS) untuk ACNS, IFIP SEC, HybridPETs (post-proceedings), WISTP, ACISP, ICCE-TW, EMBC, SECRYPT; serta jeda sampai terindeks Scopus.
6. Status indeks Scopus SECRYPT (hanya "submitted for indexation"), IFIP AICT, dan ICCE-TW (Xplore tidak tertulis di CFP). WISTP 2027: tenggat 9 Des vs 2 Jan dan penerbit (situs resmi tidak bisa diakses). CSF 2027 dan COMPSAC 2027: tanggal belum dibaca dari halaman resmi.
7. ACISP 2027 (tanggal hanya dari pihak ketiga), ARES 2027, IEEE CSR 2027, WISA 2027, AsiaJCIS, GenoPri, TrustCom: tanggal resmi belum ada atau tidak terbaca.
8. Pengakuan "workshop" dan "poster" sebagai konferensi internasional untuk syarat lulus Okayama (tanya Sensei).
9. Angka berbagi alel langka antar-kerabat (B.3), serta Smith 2009 / Köpf & Basin / Humbert 2013 / Lyu 2017 (belum ada di §4).
10. Kuartil Scopus semua jurnal target (tetap [PERLU VERIFIKASI] sesuai dokumen kanonik).
11. Deadline jalur IACR 2028–2029.
12. Lama review IEEE Access dan apakah J1 yang disubmit ≤ 30 Apr 2027 bisa online ≤ Sep 2027.
