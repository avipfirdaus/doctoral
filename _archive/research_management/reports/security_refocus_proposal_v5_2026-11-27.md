# Usulan Fokus Ulang ke Security — Rencana 3 Tahun (v5, 2026-11-27)

> **Status:** USULAN untuk @avip, Sensei, dan asisten Sensei. v5 = patch atas v4 dari dua sumber baru yang sudah direview independen:
> (A) T2 = WP10, aljabar serangan + uji OpenFHE cek biner (SYNTHETIC; `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md`, review REV13 `internal_review/reviews/review_T2_attack_algebra_v1_2026-11-27.md`, addendum `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md`);
> (B) T0 = WP9, cek literatur (`literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md`, v2 sedang ditulis; review REV14 `internal_review/reviews/review_T0_lit2_v1_2026-11-27.md`).
> v4 dipindah ke `_archive/research_management/reports/security_refocus_proposal_v4_2026-11-27.md`. v5 belum direview ulang.
>
> **Perubahan v5 dari v4 (rinci di Lampiran H):**
> 1. Cek biner: **k = 3** untuk ≤ 2^−40 (bukan k = 2); Fiat–Shamir **k = 8** (t = 65537) / **k = 7** (t = 1032193). Angka urutan evaluasi kini angka kita sendiri (T2).
> 2. τ_min **ketat** (> 1/w_min, w_min ≥ 2) dan hanya memblokir kueri dengan c ≤ 1. Rumus tertutup r_min ditambahkan.
> 3. Tata letak ⟦Z⟧: siaran offline ⟦|x_i|⟧ sebagai default, `both_rows = (L == 8192)` seragam, kontrol negatif −a|q|. "Tanpa masking" hanya untuk C1. Daftar wajib WP4 (antara lain `OMP_NUM_THREADS=1`).
> 4. Setting Pratapa & Essex dipastikan (RS membangkitkan kunci dan mengenkripsi DB offline, pengguna menghitung); batas Tabel 5 = rentang nilai, bukan jumlah lokus. Tabel §3b diperbaiki.
> 5. Daftar "jangan klaim" diperluas dari T0, dan bagian baru **§3e Posisi kebaruan C1 setelah T0** (tiga opsi + rekomendasi; gerbang baru G-z).
>
> **Riwayat v4:** v4 = **patch kecil** atas v3 untuk temuan C1–C5 dari cek ulang REV12c
> (Antigravity, `internal_review/reviews/review_REFOCUS1_v3_recheck_v1_2026-11-27.md`, putusan *terima dengan revisi*, 0 kritis, R1–R6 tertutup). Bagian lain v3 tidak diubah.
> v3 dipindah ke `_archive/research_management/reports/security_refocus_proposal_v3_2026-11-27.md`. Rincian di Lampiran G (bagian REV12c).
>
> **Perubahan v4 dari v3:** (C1) setting Pratapa & Essex dikoreksi: rumah sakit yang mendekripsi dan mendapat bit per rekam; (C2) notasi Paillier aditif, biaya k cek,
> simbol cek γ; (C3) sinkron gerbang/ketergantungan WP; (C4) batas min(B, f)·t^−k dan koin publik dari seed; (C5) path lengkap.
>
> **Riwayat v3:** v3 = **patch terarah** atas v2 untuk temuan R1–R6 dari cek ulang REV12b
> (Antigravity, `internal_review/reviews/review_REFOCUS1_v2_recheck_v1_2026-11-27.md`, putusan *terima dengan revisi*). Bagian lain v2 tidak diubah.
> v2 dipindah ke `_archive/research_management/reports/security_refocus_proposal_v2_2026-11-27.md`. v3 belum direview ulang.
>
> **Perubahan v3 dari v2 (rinci di Lampiran G):**
> 1. **Cek biner acak didesain ulang (R1):** bentuk Σ_j (r_j q_j)(q_j − m_j) yang juga memaksa slot tak terpakai = 0; urutan evaluasi pt×ct dulu;
>    r dipilih setelah ⟦q⟧ oleh pihak yang tidak berkolusi dengan klinisi (C1: asumsi eksplisit; J1: koin publik komite); kegagalan memakan budget; opsi k = 2.
>    Angka uji OpenFHE (0/10 vs 20/20) adalah klaim REV12b dan **belum ada di `experiments/results/`**; akan diuji di WP10/WP4.
> 2. **IEEE Access hanya mengizinkan satu kali resubmit (R2)**, dicek sendiri di situs resmi. Lingkup J1 tanpa DP-SVT menjadi baseline.
> 3. **Hitung ulang |q| di HE aditif tidak aman tanpa bukti biner per lokus (R3);** baseline WP4b didefinisikan tegas.
> 4. **Notasi flooding diseragamkan (R4):** Q = B(N+2); target jarak total 2^−λ_s, per pemanggilan 2^−(λ_s + log2 Q).
> 5. **Kualifikasi "bisa diprobe ⇔ bisa ditemukan" (R5):** τ sama, penyerang K1 kuat, ruang dummy w_min + v − r* ≤ L.
> 6. **Gerbang G-i dan G-l ditambahkan; penomoran WP saja (Q15)** dengan tabel pemetaan T0–T5 → WP (R6). Temuan review REV12 ditulis "REV12-Tn".
>
> **Riwayat v2 (tetap berlaku):**
> - Dasar v2: review independen REV12 (Antigravity, `internal_review/reviews/review_REFOCUS1_security_refocus_v1_2026-11-27.md`, putusan *terima dengan revisi*),
>   pengecekan koordinator atas REV12-T1/REV12-T3/REV12-T9, dan keputusan @avip **Q30** (`research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md`).
> - v1 ada di `_archive/research_management/reports/security_refocus_proposal_v1_2026-11-27.md`.
> - Tidak ada berkas lain yang diubah, tidak ada eksperimen, tidak ada commit.
>
> **Perubahan v2 dari v1:**
> 1. **Isi C1 (Q30):** desain sistem BFV depth 1 + kebijakan kueri yang ditegakkan sistem + komparasi BFV SIMD vs HE aditif (Paillier/OU) dalam biaya
>    dan profil keamanan per pihak. Serangan probe turun menjadi motivasi saja. MP-SPDZ tidak masuk C1.
> 2. **Aljabar padding positif diperbaiki (REV12-T1):** syarat kelayakan v ≥ τ·w_min, dan titik buta utilitas untuk rekam dengan v < τ·w_min.
> 3. **Sketsa bukti J1 diperbaiki (REV12-T2):** urutan hibrida, simulasi CKG + kunci evaluasi, dan koalisi cloud + klinisi + ≤ M−1 RS.
> 4. **Venue C1 (REV12-T3/REV12-T4):** rantai IFIP SEC → HybridPETs dihapus (HybridPETs: "single PET in isolation" di luar cakupan).
>    Satu garis waktu dan pohon kontinjensi; tiga jalur dan dua skenario urutan.
> 5. **J1 (REV12-T7):** target submit ≤ akhir Mar, paling lambat 15 Apr 2027; tonggak G-g/G-k sebelum WP7 penuh; proses IEEE Access dicek di situs resmi.
> 6. Tabel "temuan REV12 → tindakan" ada di Lampiran F. Konflik Q30 dengan REV12 atau analisis saya ada di §7.3.
>
> **Label:** **[FAKTA]** terverifikasi dengan sumber · **[ANALISIS]** turunan saya, belum diuji · **[USULAN]** perlu keputusan · **[PERLU VERIFIKASI]** belum dicek di sumber primer.
> Inti §1–§7; rincian di Lampiran A (venue), B (aljabar), C (peta 3 tahun), D (WP, gerbang, jadwal), E ([PERLU VERIFIKASI]), F (REV12 → tindakan), G (REV12b/REV12c → tindakan), H (sumber baru v5 → tindakan).

---

## Ringkasan

1. Objek tetap: **similar-patient search genomik untuk penyakit langka**. Kontribusi dipindah ke **security**.
2. **C1 [USULAN sesuai Q30]:** BFV single-key depth 1 untuk Z_i, ditambah **kebijakan kueri yang ditegakkan sistem**:
   - |q| dihitung ulang dari ⟦q⟧;
   - cek biner acak ⟦Σ_j (r_j q_j)(q_j − m_j)⟧ (m_j = 1 di slot panel, 0 di slot tak terpakai), dengan r dipilih setelah ⟦q⟧ oleh pihak yang tidak berkolusi dengan klinisi;
   - w_min ≤ |q| ≤ w_max, τ_min > 1/w_min (ketat, w_min ≥ 2), dan Query Budget B.
   - **Semua komponen ini sudah terbit** (T0: Shimizu 2015, EdalatNejad 2023); C1 mengutipnya, tidak mengklaimnya (§3e).

   Lalu **komparasi dengan HE aditif** (baseline utama Paillier 3072-bit pola klien-kirim-L-ciphertext; Pratapa & Essex 2024 sebagai pembanding sekunder) untuk uji ambang yang sama di data 1000G yang sama:
   biaya (ms, KB, depth) dan siapa melihat apa. Serangan probe 1 bit hanya motivasi.
3. **Temuan aljabar [FAKTA, T2 `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md`, SYNTHETIC]:** τ_min > 1/w_min (ketat) memblokir **hanya** kueri dengan c ≤ 1 (probe polos dan padding nol); *group testing* c ≥ 2 tetap mungkin. Penyerang yang tahu r lokus positif target tetap bisa membaca satu alel
   tepat bila v ≥ τ·w_min. Rekam dengan v < τ·w_min memang aman dari serangan ini, tetapi juga **tidak pernah bisa cocok** dengan kueri sah.
   Jadi, pada τ yang sama dan untuk penyerang K1 kuat (tahu v dan r* lokus positif eksak, dengan ruang dummy w_min + v − r* ≤ L), "bisa ditemukan" ⇔ "bisa diprobe" (B.3). Kebijakan menaikkan pengetahuan awal yang dibutuhkan, tidak menutup kebocoran.
   Pengetahuan awal minimum punya bentuk tertutup r_min = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1 (B.3).
4. **J1:** protokol 3 RS dengan bukti simulasi semi-honest (urutan hibrida diperbaiki), flooding yang diturunkan untuk Q = B(N+2) pemanggilan Enc2Share,
   dan kebijakan kueri Q30 ditegakkan di MPC. Submit ≤ akhir Mar, paling lambat 15 Apr 2027. IEEE Access, dengan JISA / Computers & Security sebagai kandidat gerbang baru G-y.
5. **Venue C1, dua skenario [USULAN]; eksperimen sama, keputusan format paling lambat ±8 Jan 2027:**
   - **(A) security dulu:** ACNS 2027 cycle 2 (21 Jan → 25 Mar, LNCS). Bila ditolak, tidak ada cadangan terverifikasi yang terbit ≤ Sep 2027.
   - **(B) ICCE-TW dulu:** 29 Jan → 1 Apr, 2 halaman. Preseden Crossref: prosiding ICCE-TW muncul 24 Agu – 27 Okt → **mepet Sep 2027**.
   - Jalur (c) IFIP SEC 15 Des tidak cocok dengan isi Q30, karena implementasi Paillier/OU belum ada.
   - ICCE-TW **tidak bisa** menjadi cadangan setelah ACNS (larangan submit ganda).
6. Pertanyaan baru untuk Sensei: **tanggal pasti hitung syarat 1C+1J** (akhir Sep 2027 atau saat lain). Tanggal itu menentukan A vs B.
7. **Posisi kebaruan C1 setelah T0 (§3e, gerbang G-z):** komponen desain C1 dan komparasi BFV vs HE aditif sudah terbit. Tersisa tiga kandidat sempit, masing-masing berisiko.
   Rekomendasi saya: C1 sempit sebagai studi sistem/empiris dengan sitasi eksplisit, di skenario B (ICCE-TW); kandidat (w_min, τ_min) dipindah ke J1 bila tidak muat.

---

## 1. Diagnosis

Sejak 10 Nov, sebagian besar tenaga habis untuk bioinformatika dan statistik klinis:
- MAF/tiga tier, uji INFO/AC, gnomAD, dan rencana jMorp (`experiments/results/wp1_maf_REAL_2026-11-15/`, `experiments/results/maf_validation_REAL_2026-11-24/`,
  `experiments/results/maf_external_reference_v2_REAL_2026-11-25/`);
- ROC/AUC Jaccard vs Hamming/SMC/cosine (WP4a);
- Jaccard tingkat gen, HPO, LSH, dan LR3.

Semuanya berguna, tetapi tidak menjawab pertanyaan security, padahal lab dan Sensei ada di bidang itu.

Komponen dasarnya sudah ada di literatur sehingga **tidak boleh** diklaim baru [FAKTA, CLAUDE.md §7 2026-11-12; `internal_review/reviews/review_LR1_LR2_novelty_v1_2026-11-15.md`]:
- offset Z_i tanpa pembagian (Essex, IEEE TIFS 2019; paten Brainlab US 11,750,364 B2);
- rilis 1 bit (Salem et al., PoPETs 2019; Pratapa & Essex, JISA 2024);
- Jaccard privat atas SNP (Woods et al., JMIR 2023);
- Enc2Share (Mouchet et al., PoPETs 2021 §4.7);
- Query Budget (Raisaro et al., JAMIA 2017; Salem 2019 DP-SVT);
- threshold PSI (Ghosh & Simkin 2019/2023; Branco et al. 2021).

**Tambahan dari T0 (WP9) [FAKTA, `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` + REV14; rujukan ini belum di CLAUDE.md §4, pengenalnya ada di catatan lit2 dan dicek REV14]:**
- offset Tversky/Jaccard tanpa pembagian: Shimizu et al., BMC Bioinformatics 2015, Def. 1;
- cek biner acak tanpa ZK di BFV: EdalatNejad et al., PoPETs 2023, §6.3/Alg. 4;
- hitung ulang |q| oleh server: Shimizu 2015 Alg. 1 langkah 5b; EdalatNejad 2023 Alg. 5;
- serangan probe setelah kueri "hit": Shimizu 2015 Teorema S1/Alg. S1 (juga Edge & Coop 2020, Ney et al. 2020 §VII, Guo et al. 2022, Denning et al. 1979);
- kedua sisi terenkripsi di cloud: Kim & Lauter 2015, SQUiD (Blindenbach 2024), Namazi 2025;
- komparasi BFV vs HE aditif: EdalatNejad 2023 Fig. 8, Titus et al. 2018;
- trade-off privasi–utilitas: Venkatesaramani et al. 2023, Shimizu 2015 Fig. 3.
Rinciannya di §3e.

Yang masih terbuka adalah security dari **komposisi, kebijakan kueri, dan keluarannya** di setting multi-RS (J1). Untuk C1, sisanya sempit (§3e).

## 2. Framing baru dan RQ

Ada dua lapis yang selama ini tercampur [ANALISIS]:
- **Lapis 1, keamanan protokol:** tidak ada pihak yang belajar lebih dari keluaran fungsionalitas ideal F_SPQ. Dibuktikan dengan simulasi (J1).
- **Lapis 2, privasi keluaran:** apa yang bisa disimpulkan penanya adaptif dari keluaran F_SPQ. Dibatasi oleh kebijakan kueri dan diukur dengan serangan.
  Bukti Lapis 1 tidak menjamin Lapis 2.

**RQ [USULAN]:**
- **RQ1 (Tahun 1):** Bagaimana melayani kueri ambang Jaccard 1 bit atas vektor varian langka sehingga kebijakan kueri ditegakkan sistem, bukan bergantung pada kejujuran klien,
  dan berapa biaya serta profil keamanannya?
  - *RQ1a (C1):* desain single-key BFV + kebijakan kueri (|q| dihitung ulang, cek biner acak, w_min, τ_min, B), dibandingkan dengan HE aditif pada fungsi dan data yang sama.
  - *RQ1b (J1):* protokol M rumah sakit yang mewujudkan F_SPQ dengan kebijakan yang sama di dalam MPC. Disertai bukti simulasi semi-honest, flooding tahan IND-CPA^D,
    dan biaya terhadap baseline MPC berfungsi identik (G3, hanya di J1).
- **RQ2 (Tahun 2):** fungsi kebocoran pencarian sub-linier (LSH/blocking) dan threshold t-of-M dengan dropout.
- **RQ3 (Tahun 3):** klien jahat penuh (ZK-PoK well-formedness, ciphertext malformed) dan budget yang sadar kekerabatan, atau SoK privasi keluaran.

## 3. Pilar security Tahun 1

### 3a. C1: model ancaman dan kebijakan kueri yang ditegakkan (Q30)

**Peran [USULAN, Q30 butir 4]:**
- **RS pemegang kunci** (single-key) memegang DB dan kunci rahasia.
- **Cloud** hanya melihat ciphertext; aman karena IND-CPA RLWE.
- **Klinisi penanya** adalah musuh utama: boleh memilih q apa saja, termasuk tidak biner dan dengan norma palsu.
- **Keterbatasan yang ditulis jujur:** RS pemegang kunci melihat Z_i dan secara prinsip bisa mendekripsi q. Dengan tata letak lama (norma di slot 0), slot 1..n−1 juga memuat (a+b)⟨q,x_i⟩.
  [FAKTA] Slot bocor: L=4096 → 4095/8191 slot, L=8192 → 8191/8191; ×e₀ gagal 0/20 pada t=1032193, depth 1, log2 q=120
  (`experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_notes_v2_2026-11-25.md`).
  Keterbatasan ini diselesaikan di J1.
- **Tata letak ⟦Z⟧ untuk C1 (v5) [FAKTA, addendum T2 §1b–1d `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md`, SYNTHETIC, 3 ulangan pada satu pasang vektor per sel, jadi konfirmasi tata letak, bukan uji noise atau waktu]:**
  - **Default: siaran offline ⟦|x_i|⟧ = [|x_i|]·L + [0]·(n − L).** Tanpa rotasi tambahan per pasien dan tanpa ciphertext tambahan; ⟦|q|⟧ tetap dihitung ulang sekali per kueri.
    Hasilnya identik dengan versi "kedua norma dirotasi": slot terpakai hanya berisi Z, baris 2 = 0 untuk L = 4096.
  - Merotasi ⟦|x_i|⟧ online per pasien menambah +67,5% sampai +69,4% waktu evaluasi server (jumlah median per operasi dari OFHE1 v2, bukan pengukuran ujung ke ujung; addendum §1a).
  - **`both_rows = (L == 8192)` seragam** untuk ⟦c⟧, ⟦|q|⟧, dan ⟦|x_i|⟧. Bila ⟦|q|⟧ memakai *row-swap* sedangkan ⟦c⟧ tidak (L = 4096), baris 2 ⟦Z⟧ berisi **−a|q|** (terkonfirmasi; dipakai sebagai kontrol negatif di WP4).
    Cek biner tetap dijumlah atas semua 8192 slot, karena ia harus mencakup slot di luar panel.
  - **"Tanpa masking" hanya berlaku untuk C1:** dengan tata letak selaras, slot 1..n−1 tidak memuat besaran lain selain salinan Z (yang memang dilihat RS). Di J1, Z_i sendiri rahasia, jadi masking tetap wajib (§3c).

**Kebijakan dan titik penegakannya [ANALISIS]:**
"Ditegakkan server" pada single-key berarti **ditegakkan RS pemegang kunci**, karena cloud tidak bisa membandingkan nilai terenkripsi.

| Kebijakan | Cara | Depth / biaya | Yang dipelajari pemegang kunci | Catatan |
|---|---|---|---|---|
| \|q\| dihitung ulang | Cloud menjumlahkan slot ⟦q⟧ dengan rotasi yang sama dengan ⟨q,x_i⟩ (12 × `EvalRotate`, + 1 automorfisme hanya bila L = 8192; `both_rows` seragam); klinisi **tidak** mengirim \|q\| | Depth 0 tambahan; 12–13 rotasi per kueri, bukan per pasien | \|q\| (pada single-key ia memang bisa membaca q) | Sudah terbit: Shimizu 2015 Alg. 1 langkah 5b, EdalatNejad 2023 Alg. 5 (§3e). Menutup serangan norma palsu (v1 §3b), **asalkan** cek biner juga memaksa slot j ≥ L = 0 (desain di bawah). Bertentangan dengan CLAUDE.md §3C ("klinisi mengirim ⟦\|q\|⟧") → perlu revisi kanonik (G-x) |
| Cek biner acak (sudah terbit: EdalatNejad 2023 §6.3/Alg. 4) | r ∈ F_t^n dipilih **setelah** ⟦q⟧ diterima, oleh pihak yang tidak berkolusi dengan klinisi; hitung ⟦Σ_j (r_j q_j)(q_j − m_j)⟧; pemegang kunci menolak bila ≠ 0 | Satu pt×ct + satu ct×ct, depth 1 per kueri (urutan: lihat desain di bawah) | Nilai cek | **Soundness:** 1/t per percobaan (Schwartz–Zippel, t prima): t=65537 → 2^−16; t=1032193 → ≈2^−20. Tidak *negligible*. **k = 3 cek** memberi ≤ 2^−40 di kedua t (T2 R1b); kegagalan juga memakan budget |
| w_min ≤ \|q\| ≤ w_max | Pemegang kunci membandingkan \|q\| hasil hitung ulang | Plaintext | \|q\| | — |
| τ_min > 1/w_min (**ketat**, w_min ≥ 2) | τ = a/b publik → cek plaintext (a·w_min > b) | — | τ | Memblokir **hanya** kueri dengan c ≤ 1 (probe polos, padding nol); τ = 1/w_min tidak cukup (v = 1 lolos). Tidak menahan *group testing* c ≥ 2 (contoh T2 2e: w_min = 20, τ = 1/19, v = 2, c = 2) dan padding positif (B.3). t = 65537 + Guard 2 (w = 500) sudah memaksa τ ≥ 1/66; t = 1032193 butuh cek eksplisit |
| Query Budget B | Pencacah per klinisi di pemegang kunci | — | Identitas klinisi | Kegagalan cek biner memakan satu unit B (R1). Butuh autentikasi. Sybil = asumsi model ancaman (Raisaro 2017: akun non-anonim) |

**Celah yang tersisa (dicatat, tidak diselesaikan di C1) [ANALISIS]:**
- Cek biner hanya memvalidasi **nilai** q, bukan bentuk ciphertext.
- Ciphertext dengan noise yang direkayasa (IND-CPA^D; Cheon et al. CCS 2024, Checri et al. CRYPTO 2024, CLAUDE.md §4 #10) adalah perilaku **klien jahat**.
  Itu terpisah dari kebocoran dekripsi parsial semi-honest di J1 (REV12-T6.4).
- Mitigasi yang mungkin di C1: re-randomisasi + flooding oleh pemegang kunci sebelum dekripsi [PERLU VERIFIKASI: baca teks penuh Cheon/Checri]. Bila tidak dikerjakan, tulis sebagai keterbatasan.
- Kebisingan (noise) cek biner bergantung pada urutan evaluasi; lihat desain di bawah.
- Hasil cek hanya bergantung pada q dan r, bukan data RS, jadi penolakan bukan kanal *abort* bergantung-data (T2 §5 #9).

**Desain cek biner (v3, REV12b-R1) [USULAN + ANALISIS]:**
1. **Bentuk cek.** γ = Σ_j (r_j q_j)(q_j − m_j), dengan m_j = 1 untuk slot panel (j < L) dan m_j = 0 untuk slot tak terpakai (j ≥ L). Tolak bila γ ≠ 0 (simbol γ, bukan c, karena c = ⟨q,x_i⟩ di Lampiran B).
   - Di slot panel, suku r_j q_j(q_j − 1) = 0 ⇔ q_j ∈ {0,1}. Di slot tak terpakai, suku r_j q_j² = 0 ⇔ q_j = 0 (t prima).
     Satu cek memaksa keduanya; soundness tetap 1/t.
   - Ini menutup celah REV12b-R1(2): pada L = 4096 (n = 8192), x_i selalu 0 di baris 2 (slot 4096..8191). Tanpa m, klinisi jahat bisa mengisi 1 di slot baris 2.
     Slot itu lolos cek {0,1}, ikut menaikkan |q| ke w_min, dan menjadi dummy pasti-nol tanpa risiko tabrakan (melumpuhkan B.2).
   - Alternatif REV12b: hitung |q| dan cek hanya di baris 1 (12 rotasi tanpa *row-swap*). Mask m dipilih karena berlaku untuk L < n mana pun.
2. **Urutan evaluasi.** Kalikan ciphertext segar dengan plaintext dulu (⟦r⊙q⟧), lalu satu ct×ct dengan ⟦q − m⟧, lalu 12 rotasi + 1 automorfisme.
   - [FAKTA, T2 §3, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md`; JSON `binary_check_order_openfhe_SYNTHETIC_2026-11-27.json` di folder yang sama; SYNTHETIC, 20 ulangan per sel; direproduksi REV13]:
     urutan harfiah (q⊙q − q)⊙r benar hanya **0–1/20** pada t = 1032193, depth 1, log2 q = 120 (L = 4096 dan 8192), sehingga 19/20 kueri biner sah ditolak.
     Urutan (r⊙q)⊙(q − 1) dan bentuk v3 (r⊙q)⊙(q − m) benar **20/20 di semua sel**, termasuk q acak padat. Urutan harfiah benar 20/20 di t = 65537 dan di depth 2 (log2 q = 180).
   - Celah slot tak terpakai terkonfirmasi di OpenFHE: dengan m = semua-1, kueri berisi 1 di slot 4096..4114 lolos cek 20/20; dengan m = 1_L ditolak 20/20.
   - Waktu dari run ini bukan benchmark (beban paralel, tanpa `OMP_NUM_THREADS=1`); diukur ulang di WP4.
   - Polanya sama dengan kegagalan ×e₀ di OFHE1 v2: perkalian plaintext padat setelah ct×ct.
3. **Siapa memilih r.** r harus dipilih **setelah** ⟦q⟧ diterima, oleh pihak yang tidak berkolusi dengan klinisi.
   - **C1:** RS pemegang kunci memilih r (dalam model single-key ia sudah dipercaya dan bisa membaca q), atau cloud dengan **asumsi eksplisit bahwa cloud dan klinisi tidak berkolusi**.
     Sifat "pemegang kunci hanya belajar 1 bit lolos/gagal" hanya bermakna bila pemilih r terpisah dari pemegang kunci (addendum T2 §4). Di C1 ini tidak menambah kebocoran, karena RS sudah bisa mendekripsi ⟦q⟧.
   - **J1:** koin publik komite, r = Σ_m r^(m) mod t (komitmen lalu pembukaan setelah ⟦q⟧ diterima, atau dibangkitkan di MPC).
     Cloud tidak boleh memilih r, karena koalisi cloud + klinisi ada di kelas lawan (§3c).
     Implementasi (untuk brief WP7a): tiap RS berkomitmen pada *seed* 128-bit, membukanya setelah ⟦q⟧ diterima, lalu r = PRG(⊕_m seed_m) ∈ F_t^n.
     Komunikasi koin publik jadi berorde byte, bukan n = 8192 elemen F_t per RS per kueri (REV12c-C4).
   - **Fiat–Shamir r_i = H(⟦q⟧, i) hanya dengan pengulangan yang cukup** [FAKTA, T2 §2 R1c, terkonfirmasi REV13]. Klinisi tahu q, jadi ia bisa mengenkripsi ulang ⟦q⟧ secara offline
     dan menguji sendiri apakah r turunannya lolos; harapan percobaan = t^k (demo mainan t = 257: rerata 253,9 percobaan untuk k = 1 dan 72.825,5 untuk k = 2).
     Fiat–Shamir baru aman bila k·log2 t ≥ 128: **k = 8 untuk t = 65537 (128,0 bit), k = 7 untuk t = 1032193 (139,8 bit)**; k ≥ 3 pada t ≈ 2^52–2^60 [ANALISIS].
     H harus memuat seluruh ⟦q⟧ dan indeks cek i. Koin interaktif tidak bisa "digiling" offline dan cukup k = 3.
4. **Soundness dan percobaan ulang.** 1/t per percobaan interaktif bukan negligible. Usulan:
   - setiap kegagalan cek memakan satu unit budget B dan dicatat; akun dikunci setelah f kegagalan;
   - **k = 3 cek independen di C1** (r segar per cek) memberi ≤ 2^−40 per kueri di kedua t: 2^−48 (t = 65537) dan 2^−59,9 (t = 1032193); atas B = 20 percobaan 2^−43,7 dan 2^−55,6 [FAKTA, T2 §2 R1b].
     k = 2 hanya memberi 2^−32 (t = 65537) dan 2^−39,95 (t = 1032193, tipis di bawah 40 bit). Biayanya k × seluruh alur cek
     (pt×ct + ct×ct + 13 rotasi + 1 dekripsi, atau Enc2Share di J1) per kueri, paralel dengan depth tetap 1, dan tetap O(1) terhadap N;
   - peluang lolos total ≤ min(B, f)·t^−k (batas konservatif B·t^−k bila tidak ada penguncian). Budget/kunci akun saja (k = 1) memberi ≤ B/t = 2^−11,7 / 2^−15,7 untuk B = 20: tidak negligible;
   - di J1, bila t = prima MPC ±52–60 bit (G-k), satu cek sudah ±2^−52..2^−60.

### 3b. C1: komparasi BFV SIMD vs HE aditif (Paillier / OU) [USULAN + ANALISIS]

**Fungsi yang dibandingkan identik:** b_i = 1(Z_i ≥ 0), dengan Z_i = (a+b)⟨q,x_i⟩ − a(|q|+|x_i|), pada panel L ∈ {4096, 8192} dan latar REAL yang sama.
MP-SPDZ **tidak** masuk C1 (Q30; G3 milik J1).

**Profil per pihak (analisis awal; diisi ulang setelah WP4b):**

| Aspek | BFV SIMD (usulan C1) | HE aditif, baseline utama WP4b: Paillier 3072-bit, pola klien kirim L ciphertext (pola Shimizu 2015 / Titus 2018; lit2 §3.2 #1) |
|---|---|---|
| Operasi inti | ct×ct depth 1, sehingga **q dan x_i dua-duanya terenkripsi** dan bisa di-*outsource* ke cloud | pt×ct: ⟦⟨q,x_i⟩⟧ = Σ_{j ∈ supp(x_i)} ⟦q_j⟧. Pemilik data menghitung di atas **x_i plaintext miliknya** |
| Siapa memegang x_i plaintext | Hanya RS (cloud melihat ciphertext) | RS penghitung; tidak bisa di-*outsource* tanpa membuka x_i |
| Ukuran kueri | Satu ciphertext per vektor (L ≤ n) | L ciphertext (satu per lokus) |
| Biaya per rekam | Satu ct×ct + 13 rotasi | \|x_i\| penambahan homomorfik. Pada vektor langka yang jarang, ini **bisa lebih murah** [ANALISIS; angka hanya dari WP4b] |
| Cek biner kueri | Bisa (q_j² butuh perkalian) | **Tidak bisa** non-interaktif (HE aditif tidak mengalikan dua ciphertext) |
| \|q\| dihitung ulang | Bisa, dan **aman** karena cek biner memaksa q_j ∈ {0,1} (dan 0 di luar panel) | Secara aljabar bisa (∏⟦q_j⟧ = ⟦Σ q_j⟧), tetapi **tidak aman** tanpa bukti biner per lokus (O(L) bukti ZK/OR): q_j = W dan q_j' = −(W − w_min) lolos cek \|q\| sementara ⟨q,x_i⟩ = W·x_ij (REV12b-R3) |
| Uji ambang | Pemegang kunci mendekripsi Z_i (single-key) | RS mendekripsi Z_i (sama dengan BFV single-key). Setting Pratapa & Essex berbeda: lihat pembanding sekunder |
| Asumsi keamanan | RLWE, pasca-kuantum | Faktorisasi, tidak pasca-kuantum |
| Jalan ke multi-RS (J1) | MHE: CKG 3-of-3, ciphertext konstan terhadap M | Threshold Paillier ada (Fouque–Poupard–Stern; Damgård–Jurik; DKG dua pihak Hazay et al.; lit2 §3.3, **hanya abstrak**). Menurut analisis lit2, DKG Paillier tanpa dealer jauh lebih mahal daripada CKG RLWE; untuk OU-QR tidak ditemukan DKG |
| TEE | Hanya kualitatif (Q30) | — |

**Definisi baseline WP4b (v3, REV12b-R3) [USULAN]:**
- **Utama, model kepercayaan identik dengan C1 BFV:** Paillier 3072-bit single-key, pemegang kunci = RS pemilik DB. Pola ini milik Shimizu 2015 / Titus 2018 / Ruan 2019, **bukan** Pratapa & Essex (lit2 §3.2 #1).
  - Klinisi mengirim L ciphertext ⟦q_j⟧ di bawah kunci RS.
  - RS sendiri (tanpa cloud) menghitung ⟦Z_i⟧ = (a+b)·Σ_{j∈supp(x_i)} ⟦q_j⟧ − a·(Σ_{j=1}^L ⟦q_j⟧ + ⟦|x_i|⟧), mendekripsi Z_i, lalu melepas bit setelah cek kebijakan.
    (Notasi aditif; di Paillier/OU penjumlahan ciphertext = perkalian mod N², dan perkalian skalar = pemangkatan.)
  - Kebocoran ke RS sama dengan BFV single-key. Bedanya: tidak ada outsourcing, ukuran kueri L ciphertext, dan cek biner tidak tersedia (sehingga hitung ulang |q| tidak aman).
- **Pembanding sekunder (kualitatif, atau uji kecil bila waktu cukup):** setting asli Pratapa & Essex 2024 (CLAUDE.md §4 #9; catatan `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md`).
  - [FAKTA, CLAUDE.md §4 #9; catatan §B; arah protokol dari `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` §1.2 #2 dan §3.2, teks penuh §5.2–5.3/Alg. 1–3, dikonfirmasi REV14 #16]:
    - Dua pihak (pengguna P_U dan rumah sakit P_H), semi-honest, satu putaran; Okamoto–Uchiyama + uji residuositas kuadrat (QR).
    - **RS membangkitkan kunci** dan **mengenkripsi DB offline** (tabel lookup kuadrat selisih per genotipe), lalu mempublikasikannya. Ambang masuk ke pembangkitan prima p, jadi τ waktu-kueri butuh *re-keygen*.
    - **Pengguna yang menghitung**: memilih himpunan lokus rahasia, menggabungkan ciphertext DB terpilih, mengirim 1 ciphertext per rekam.
    - RS mendekripsi nilai tersamar, mengecek simbol Legendre, dan mendapat bit per rekam. Pengguna dan RS sama-sama tahu rekam mana yang cocok (§5.1 paper).
  - **Siapa bisa menegakkan kebijakan:** RS tidak pernah melihat q atau jumlah lokus yang dipilih pengguna. Jadi w_min, cek biner, dan hitung ulang |q| tidak bisa ditegakkan tanpa interaksi atau ZK tambahan (lit2 §1.2 #2, §3.2 #1). τ_min ditegakkan lewat pembangkitan kunci.
  - **Batas Tabel 5 = rentang nilai, bukan jumlah lokus** [FAKTA, REV14 M4, Tabel 5 hlm. 10]: kolomnya "maximum sum of squares" 742/1092/2712/5436 pada 112/128/192/256-bit (|p| = 1024/1530/3840/7680),
    yang untuk genotipe (0, 1, 2) setara 185/273/678/1359 posisi. |p| tumbuh dengan rentang nilai yang diuji QR.
    [ANALISIS, REV14 M4] Untuk adaptasi Jaccard, rentang yang relevan adalah Z_i ∈ [−2aw, (b−a)w], dengan lebar ≈ (a+b)w. Contoh a/b = 1/5, w = 500 → ≈ 3000, di atas baris 192-bit, jadi tidak praktis pada 128-bit.
    Angka pastinya dihitung dari τ hasil kalibrasi WP4a.
  - Kode publik `github.com/mounikapratapa/SecureSPQ_Code` tidak bisa dijalankan langsung sebagai baseline (lit2 §3.2 #4, REV14 m6).
- Tabel komparasi C1 memakai baseline utama; pembanding sekunder hanya sebagai baris profil keamanan.

**Konsekuensi untuk pesan C1 [ANALISIS]:**
- Komparasi harus disajikan sebagai **trade-off**, bukan sebagai "BFV lebih cepat".
- Keunggulan BFV yang paling jelas bersifat **keamanan**: penegakan cek biner non-interaktif dan outsourcing dengan dua sisi terenkripsi. Keduanya **sudah terbit** (EdalatNejad 2023; Kim & Lauter 2015, SQUiD, Namazi 2025), jadi ini pembeda terhadap baseline, bukan kebaruan (§3e).
- Komparasi BFV vs HE aditif sendiri sudah pernah dibuat (EdalatNejad 2023 Fig. 8 untuk PSI-CA |D| ∈ {256, 4096}, kurva Ruan dihitung bukan diukur, 80 vs 128-bit; Titus 2018 SEAL vs Paillier 3072-bit). C1 hanya mengulanginya dengan kualifikasi: 128-bit di kedua sisi, ambang Jaccard identik, varian langka 1000G REAL (REV14 M2).
- Dalam biaya mentah, HE aditif bisa menang untuk vektor jarang di setting pemilik-data-menghitung.

**Yang diukur (WP4/WP4b):**
- ms per kueri dan per rekam; ukuran kueri dan ciphertext (KiB); depth.
- Biaya tambahan tiap kebijakan: dasar → + hitung ulang |q| → + cek biner.
- 0 mismatch dengan oracle plaintext.
- Tabel siapa-melihat-apa.
- Pustaka Paillier/OU belum terpasang, jadi pemasangannya perlu izin. Menurut lit2 §3.4 (dicek REV14 #29): `phe` v1.5.0 (GPLv3, `DEFAULT_KEYSIZE = 3072`) tidak menyediakan OU; `gmpy2` v2.3.2 diperlukan agar Python tidak timpang terhadap OpenFHE C++.
- Daftar wajib run WP4 dari addendum T2 §5 berlaku juga untuk WP4b (`OMP_NUM_THREADS=1`, tanpa beban paralel lain).

### 3c. J1: F_SPQ, sketsa bukti, dan kanal bocor (diperbaiki sesuai REV12-T2 dan REV12-T6)

**F_SPQ (reaktif lintas kueri) [USULAN]:**
- **Masukan:** RS memberi x_i; klinisi memberi (q, τ = a/b).
- **Pemeriksaan:** F_SPQ memeriksa Guard 1/2, cek biner, w_min ≤ |q| ≤ w_max, dan τ ≥ τ_min, lalu memperbarui pencacah budget.
  Pemeriksaan ini **hanya boleh dicantumkan bila protokol benar-benar menegakkannya di MPC**:
  - Enc2Share atas ⟦|q|⟧ dan ⟦cek⟧, yang dihitung cloud dari ⟦q⟧ dengan r dari **koin publik komite** setelah ⟦q⟧ diterima (bukan dipilih cloud; REV12b-R1);
  - dua perbandingan dan satu uji kesamaan per kueri, bukan per pasien.
  Bila tidak, F_SPQ hanya berlaku untuk masukan jujur, dan itu harus ditulis.
- **Keluaran:** b_i (Mode B) atau B_OR (Mode A).
- **Kebocoran yang diizinkan:** N_m, L, τ (a dan b publik di cloud), jumlah dan waktu kueri.
  Pada Mode B juga indeks i, yang menunjuk RS pemilik rekam kecuali indeks diacak lintas RS. |q| tidak bocor bila diperiksa di MPC.
- **Budget:** pencacah membuat F_SPQ **reaktif**. Model komposisi (berurutan standalone vs UC) harus dipilih.

**Kelas lawan (semua semi-honest, ≥ 1 RS jujur):**
- cloud; ≤ M−1 RS; klinisi; klinisi + cloud; klinisi + ≤ M−1 RS; cloud + ≤ M−1 RS; **cloud + klinisi + ≤ M−1 RS** (koalisi terbesar).
- Kolusi **seluruh** M RS ada di luar model, karena mereka bisa mendekripsi q.

**Urutan hibrida (diperbaiki):**
- H0: eksekusi nyata.
- H1: transkrip MPC diganti simulator yang hanya diberi share pihak korup dan keluaran ideal. Untuk 2 dari 3 berkolusi, protokol MP-SPDZ harus dishonest-majority (Codex F01).
- H2: pesan Enc2Share pihak jujur disimulasikan melalui flooding. Target jarak statistik **total** ≤ 2^−λ_s; tiap pemanggilan disetel ke ≤ 2^−(λ_s + log2 Q) (union bound), dengan Q = B(N+2). Syaratnya: tidak ada *noise overflow* dan mask aditif seragam atas **seluruh R_t**.
- H3: CKG dan kunci evaluasi kolektif disimulasikan (relinearisasi + 12 kunci rotasi + 1 automorfisme), dengan asumsi RLWE + *circular security* seperti Mouchet et al. 2021.
- H4: ciphertext pihak jujur diganti Enc(0) (IND-CPA). Hasilnya = dunia ideal.
- Antarmuka MPC: share slot 0 → field F_p dengan p = t → [Z_i] = Σ[z_m] → `LTZ`. Representasi bertanda dan encoding mengikuti Codex F02/F03.

**Kanal bocor dan parameter [ANALISIS]:**

| Kanal | Pekerjaan |
|---|---|
| Slot 1..n−1 | Pada jalur OpenFHE manual (`MultipartyDecrypt` + mask), masking aditif seragam di **seluruh R_t** **wajib**. Bila hanya slot 0 yang di-mask, slot lain langsung membuka (a+b)⟨q,x_i⟩. Alternatif: slot-0-only, atau depth 2 (log2 q=180, ct 256,8 → 385,0 KiB; sumber OFHE1 v2 di atas). Tata letak selaras C1 (siaran offline ⟦\|x_i\|⟧) **tidak** menggantikan masking ini, karena Z_i rahasia di J1 (addendum T2 §1d). |
| σ_flood | Diturunkan, bukan disalin "2^40σ". Jumlah pemanggilan Enc2Share **Q = B(N+2)** per klinisi: N skor + ⟦|q|⟧ + ⟦cek⟧ per kueri, atau B(N+1+k) bila cek diulang k kali. Target total ≤ 2^−λ_s ⇒ per pemanggilan ≤ 2^−(λ_s + log2 Q). Probabilitas gagal dekripsi ≤ 2^−λ_c atas seluruh Q evaluasi. |
| log2 q, n, dan t MPC | Didesain **bersama** dengan G-k: t untuk jalur perbandingan prime-field MP-SPDZ (±52–60 bit menurut Codex F03) + flooding (λ_s + log2 Q) + noise depth 1. Menurut review OFHE1 dan REV12 (bukan `experiments/results/`), batas `HEStd_128_classic` di n=8192 adalah log2 q ≤ 218, dan depth 4 memaksa n=16384. Kemungkinan besar n=16384 [PERLU VERIFIKASI: ukur pada uji G-k (WP7), simpan di `experiments/results/`]. |
| CPA^D | Dua ancaman dipisah: (i) semi-honest M−1 RS yang menganalisis share/noise di J1; (ii) klien jahat dengan ciphertext malformed (C1 dan J1). |

### 3d. Serangan pada keluaran 1 bit — **motivasi saja (Q30); aljabar diuji T2 (SYNTHETIC); sudah terbit (T0)**

Aljabarnya kini diuji [FAKTA, T2 `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md`: 31/33 cek PASS, 2 FAIL disengaja = klaim lama yang terbukti salah; direproduksi REV13].
Kebaruannya **tidak ada** [FAKTA, T0 `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` §1.3 + REV14]: rekonstruksi dari oracle ambang 1 bit Jaccard/Tversky setelah kueri hit (Shimizu 2015 Teorema S1/Alg. S1),
probe berpadding pada pencocokan genomik (Edge & Coop 2020; Ney et al. 2020 §VII), serangan singleton (Guo et al. 2022), Tracker (Denning et al. 1979, hanya abstrak), dan Beacon
(Shringarpure & Bustamante 2015 teks penuh; von Thenen 2019 hanya abstrak). **Jangan diklaim baru.**
Di C1 cukup satu paragraf + satu angka dari E1. Rinciannya di Lampiran B.

1. **Probe e_j:** b_i = x_ij bila τ ≤ 1/v. Pada Mode B, satu kueri membuka kolom j untuk semua N pasien **hanya bila** τ ≤ 1/max_i v_i.
2. **Padding nol:** ditahan oleh τ_min > 1/w_min **ketat** (w_min ≥ 2); τ = 1/w_min bocor pada v = 1 (T2 2c–2d). τ_min hanya memblokir kueri dengan c ≤ 1, jadi tidak menahan *group testing* multi-lokus (c ≥ 2; contoh T2 2e).
   Bila dummy ternyata dibawa target, peluangnya per individu diploid ≈ 2AF − AF², bukan AF, dan galatnya hanya **positif palsu** sehingga PPV runtuh.
3. **Padding positif (diperbaiki, REV12-T1):** dengan u = |q| ≥ w_min, bit = x_ij tepat bila r < τ(u+v)/(1+τ) ≤ r+1, dengan 0 ≤ r ≤ v−1 dan u ≥ r+1.
   Pada u = w_min, ini **layak hanya bila v ≥ τ·w_min**, dengan syarat: τ yang sama, penyerang K1 kuat (tahu v dan r* lokus positif eksak), dan ruang dummy w_min + v − r* ≤ L (R5).
   Rekam dengan v < τ·w_min tidak bisa diprobe, tetapi juga tidak pernah cocok dengan kueri sah apa pun, karena J ≤ v/|q| ≤ v/w_min < τ.
   Ini titik buta utilitas yang harus dilaporkan di kurva privasi–utilitas. Pengetahuan awal minimum r_min punya bentuk tertutup (B.3; T2 3b PASS 82.800 kasus).
4. **Teorema 1** (counting bound I ≤ B) tetap benar tetapi bukan ukuran risiko: B bit bisa diarahkan ke lokus ClinVar paling sensitif.
   [FAKTA] Ada 43 SNV P/LP chr22 di 1000G, dengan pembawa JPT/EAS/ALL = 1/8/42 (`experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md`).
   Ukuran yang diusulkan untuk J1: attribute advantage, membership advantage, rekonstruksi vs B, kueri sampai pengungkapan pertama, dan rasio Shannon (sekunder).
5. **Mode A** dengan e_j = kueri Beacon alel. q = x_target = oracle keanggotaan. Padding positif tidak otomatis berlaku di Mode A karena v_i heterogen:
   positif palsu 12/2000 pada kohort acak sintetis N = 60 (T2 §1 #6; vektor independen, jadi bukan estimasi untuk data dengan LD/kerabat).

### 3e. Posisi kebaruan C1 setelah T0 (WP9) — **bagian baru v5**

Sumber: `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` (v1; v2 sedang ditulis) dan review REV14 `internal_review/reviews/review_T0_lit2_v1_2026-11-27.md` (*terima dengan revisi*; 62 pengenal sampel cocok; tidak ada temuan kritis).
Rujukan di bawah **belum** masuk CLAUDE.md §4. Pengenalnya (DOI/PMCID/arXiv) ada di catatan lit2 dan dicek REV14; tidak saya tulis ulang di sini.
Kolom "dibaca" mengikuti REV14 §F.

**A. Jangan klaim — sudah terbit [FAKTA]**

| Komponen C1 | Prior art (lokasi) | Dibaca | Catatan |
|---|---|---|---|
| Offset Tversky/Jaccard tanpa pembagian (dengan reduksi GCD) | Shimizu et al. 2015, BMC Bioinformatics, Def. 1, Alg. 1 langkah 5a; juga Essex 2019 dan paten Brainlab (CLAUDE.md §7) | Teks penuh (REV14 #8) | Shimizu 4 tahun lebih awal dari Essex 2019 |
| Cek biner acak Σ r_j(q_j² − q_j) di BFV tanpa ZK | EdalatNejad et al. 2023, PoPETs, §6.3, Alg. 2/Alg. 4 | Teks penuh (REV14 #1–3) | Di sana klien memegang kunci dan server **menambahkan** ⟦R⟧ ke jawaban, bukan menolak; pustaka Lattigo, tanpa *circuit privacy* (REV14 m1) |
| Server menghitung ulang \|q\| | Shimizu 2015 Alg. 1 langkah 5b; EdalatNejad 2023 Alg. 5 | Teks penuh (REV14 #5, #9) | Alasan Shimizu sama dengan kita: menghindari bukti untuk Enc(−\|q\|) |
| Rekonstruksi dari oracle ambang 1 bit setelah kueri hit | Shimizu 2015 Add. File 1 Teorema S1/Alg. S1 (algoritma linear, ≤ 2ℓ kueri) | Teks penuh (REV14 #10, m3) | Shimizu juga menulis: tanpa kueri hit tidak ada serangan deterministik dari tanda saja |
| Probe berpadding pada oracle kemiripan genomik | Edge & Coop 2020 (IBS probing/baiting); Ney et al. 2020 §VII; Guo et al. 2022 (serangan singleton) | Teks penuh (REV14 #13–15, m10) | Padding penembus batas ukuran: Denning et al. 1979 (Tracker), hanya abstrak |
| Kedua sisi terenkripsi di cloud dengan HE lattice | Kim & Lauter 2015 (hanya abstrak, REV14 M1); SQUiD (Blindenbach 2024), Namazi 2025 (CLAUDE.md §4 / matriks SLR) | Sebagian | Bukan pembeda |
| Komparasi BFV vs HE aditif | EdalatNejad 2023 App. D.1 + Fig. 8 (PSI-CA, \|D\| ∈ {256, 4096}); Titus et al. 2018 (SEAL vs Paillier 3072-bit) | Teks penuh (REV14 M2) | Kurva Ruan di Fig. 8 dihitung EdalatNejad, bukan diukur; 80 vs 128-bit (REV14 m4) |
| "Trade-off privasi–utilitas" sebagai frasa klaim | Venkatesaramani et al. 2023 (judul); Shimizu 2015 Fig. 3 (peluang hit vs θ) | Teks penuh (REV14 M3) | Jangan dipakai sebagai klaim lepas |

Ditambah daftar lama §1: rilis 1 bit, Jaccard privat atas SNP, Enc2Share, Query Budget, threshold PSI.

**B. Yang secara jujur tersisa — kandidat sempit, belum terbukti baru [ANALISIS]**

1. **Karakterisasi lantai (w_min, τ_min) untuk Jaccard dengan τ kecil pada vektor varian langka REAL 1000G.**
   - Dasar: T0 tidak menemukan karya SPQ berbasis HE yang menegakkan pasangan (w_min, τ_min > 1/w_min) sekaligus mengukur r_min vs titik buta utilitas (lit2 §2.3, putusan "sebagian").
     Aljabarnya sudah diuji di T2 (r_min tertutup; τ_min hanya memblokir c ≤ 1).
   - Rumusan aman (REV14 M3): perluasan analisis kueri hit Shimizu (yang mengasumsikan θ ≥ 0,7, sehingga hit langka) ke rezim τ kecil pada vektor sangat jarang, di mana hit mudah didapat.
   - Risiko: hasilnya negatif ("kebijakan tidak menutup kebocoran") dan turunannya pendek, jadi reviewer bisa menilainya sebagai penerapan langsung Shimizu + Tracker.
     Kurva pada data REAL (WP4a E2) belum ada. Pencarian T0 untuk "lantai gabungan" memakai kueri umum, bukan pencarian terarah.
2. **Temuan implementasi BFV SIMD (angka kita sendiri, SYNTHETIC):**
   - salinan (a+b)c di slot 1..n−1 bila norma di slot 0 (OFHE1 v2: 4095/8191 dan 8191/8191 slot);
   - urutan cek biner: harfiah benar 0–1/20 vs (r⊙q)⊙(q − m) 20/20 pada t = 1032193, depth 1, log2 q = 120 (T2 §3);
   - slot tak terpakai pada L = 4096 lolos cek tanpa mask 20/20 dan ditolak mask m 20/20 (T2 §3);
   - siaran offline ⟦|x_i|⟧ + `both_rows` seragam menghapus salinan (a+b)c, sedangkan ketidakselarasan membocorkan −a|q| (addendum T2 §1b–1c).
   - Risiko: T0 tidak mencari kebaruan temuan ini secara khusus [PERLU VERIFIKASI]. Kemungkinan dinilai "catatan rekayasa" yang dikenal praktisi; saya tidak punya sumber untuk atau melawan itu.
     Cocok sebagai bagian "pelajaran implementasi", bukan kontribusi utama.
3. **Evaluasi pada setting varian langka:** 1000G REAL, panel L ∈ {4096, 8192}, ambang Jaccard, keamanan 128-bit di kedua sisi pembanding.
   - Dasar: karya terdekat memakai sidik jari kimia ℓ = 166 (Shimizu), genotipe {0,1,2} ≤ 256 posisi pada rekam sintetis dari 1000G (Pratapa & Essex), ≤ 1.000 posisi PGP (Salem), sekuens mikroba (Titus), PSI-CA (EdalatNejad) (lit2 §3.1).
   - Risiko: T0 tidak mencari khusus "HE + Jaccard + varian langka", dan SQUiD serta Kim & Lauter memakai data genotipe. Klaim "pertama" dilarang tanpa pencarian terarah [PERLU VERIFIKASI].
     Kebaruannya hanya pada kualifikasi (REV14 M2).

**C. Tiga opsi posisi C1 (keputusan @avip + Sensei, gerbang baru G-z) [USULAN]**

| Opsi | Isi | Venue yang cocok | Untung | Risiko |
|---|---|---|---|---|
| **(1) C1 sempit: studi sistem/empiris dengan sitasi eksplisit** | Biaya dan batas kebijakan kueri untuk ambang Jaccard terenkripsi pada varian langka. Kontribusi = pengukuran kandidat 1–3. Semua komponen dikutip (Shimizu 2015, EdalatNejad 2023, Pratapa & Essex 2024, Salem 2019, Titus 2018) | ICCE-TW 2 hlm (skenario B) | Jujur, tidak bergantung pada klaim primitif; eksperimen yang direncanakan (WP4, WP4b, WP4a) tetap dipakai | Di ACNS kemungkinan dinilai inkremental. Di 2 hlm hampir tidak ada ruang untuk kandidat 2. ICCE-TW mepet Sep (§5) |
| **(2) Geser kontribusi ke tempat lain** | Kandidat 1 + metrik Lapis 2 → **J1** (bab privasi keluaran: attribute advantage vs B, kurva r_min pada data REAL). Kandidat 2 → **bagian implementasi J1** (jalur Enc2Share OpenFHE memang butuh masking seluruh R_t, §3c). Komparasi BFV vs HE aditif → **J3-A** (SoK) atau lampiran J1. C1 menjadi paper sistem pendek ICCE-TW: pipeline BFV depth 1 untuk ambang Jaccard pada 1000G REAL (latensi, 0 mismatch, kebijakan sebagai fitur yang dikutip) | ICCE-TW (C1); IEEE Access / JISA (J1) | J1 lebih kuat; C1 kecil tetapi aman untuk syarat lulus | C1 tipis; aturan >70% materi baru di J1 harus dijaga; WP4b mungkin tidak lagi dibutuhkan untuk C1 |
| **(3) Usulan saya: studi pengukuran yang menguji asumsi Shimizu** | Pada varian langka dengan τ terkalibrasi: seberapa mudah kueri hit didapat dari prior publik (gnomAD/AF), dan berapa fraksi rekam yang bisa direkonstruksi dengan Alg. S1 Shimizu, sebelum dan sesudah lantai (w_min, τ_min) + B, beserta biaya penegakannya di BFV. Serangan tetap dikutip sebagai milik Shimizu; yang diukur adalah rezim parameter | ACNS (A) atau ICCE-TW (B) | Menjawab pertanyaan security konkret dengan data REAL; memakai T2 dan WP4a E1/E2 | **Bertentangan dengan Q30 butir 3** (serangan hanya motivasi; K10). WP4a E1/E2 harus diperbesar (±1 minggu). Bisa tetap dinilai "aplikasi Shimizu". Kebaruan rezim belum dicek terarah [PERLU VERIFIKASI] |

**Rekomendasi saya [USULAN]:**
- Pilih **opsi (1) di skenario B (ICCE-TW)** sebagai jalur aman syarat lulus. Bila 2 halaman tidak muat, pindahkan kandidat 1 ke J1 sesuai opsi (2).
- Pakai opsi (3) hanya bila @avip/Sensei mencabut Q30 butir 3 **dan** hasil E1 ±5 Jan menunjukkan rezim varian langka memang berbeda tajam dari asumsi Shimizu.
- Alasan: setelah T0, semua komponen desain C1 dan komparasinya sudah terbit. Skenario A (ACNS) tidak lagi punya kontribusi utama yang bisa dibela tanpa opsi (3), sedangkan ICCE-TW tidak butuh klaim primitif.
- Sebelum draf: dua pencarian terarah singkat di WP9 v2, untuk kandidat 2 (temuan implementasi slot/urutan) dan kandidat 3 (HE + Jaccard + varian langka).

## 4. Peta 3 tahun (rinci di Lampiran C)

| Luaran | Isi security | Jadwal |
|---|---|---|
| **C1** | Desain BFV depth 1 + kebijakan kueri yang ditegakkan (\|q\| hitung ulang, cek biner acak, w_min, τ_min, B) + komparasi biaya dan profil keamanan vs Paillier/OU pada 1000G REAL; probe sebagai motivasi; keterbatasan single-key ditulis jujur. **Semua komponen sudah terbit; posisi C1 menunggu G-z (§3e)** | Skenario A: ACNS 21 Jan 2027 · Skenario B: ICCE-TW 29 Jan 2027 (§5) |
| **J1** | F_SPQ reaktif + bukti simulasi (urutan hibrida §3c) + kebijakan Q30 di MPC + flooding untuk Q = B(N+2) + slot + Mode A/B 3 RS + baseline MP-SPDZ fungsi identik LAN/WAN (G3) | Submit ≤ akhir Mar, paling lambat 15 Apr 2027. IEEE Access; kandidat JISA / Computers & Security (G-y) |
| **C2** | Fungsi kebocoran pola akses LSH/blocking + serangan leakage-abuse + padding | Submit bulan 15–17; prosiding Xplore/LNCS (Q29) |
| **J2** | t-of-M + dropout (bedakan dari Helium CCS 2024), DP-SVT di MPC, kebocoran kerabat | Submit bulan 21–22 |
| **J3** | J3-B klien jahat penuh (ZK-PoK well-formedness, CPA^D malicious) atau J3-A SoK. Tabel kualitatif literatur dari C1 pindah ke sini (Q30) | Submit bulan 26–28 |

**Pemisahan C1/J1:**
- C1 = single-key + kebijakan + komparasi HE aditif.
- J1 = multi-RS + bukti + Enc2Share/flooding + MPC + baseline MP-SPDZ + metrik kebocoran.
- Kebijakan Q30 muncul di keduanya; di J1 ia hanya dirujuk dan dipindah ke MPC. Perkiraan materi baru J1 > 70% [ANALISIS].
- Jalur IACR Tahun 2 tetap opsi (definisi formal threshold set-similarity) [PERLU VERIFIKASI deadline].

## 5. Venue C1: tiga jalur, dua skenario, satu garis waktu

**Kriteria:**
- @avip (27 Nov): notifikasi ≤ ±akhir Mar 2027.
- Q29: "published" = muncul di IEEE Xplore / SpringerLink (LNCS) / Scopus.
- Batas terbit Tahun 1 dianggap akhir Sep 2027 [PERLU VERIFIKASI: tanggal pasti dari Sensei].
- Larangan submit ganda: selama satu naskah sedang direview, isi yang sama tidak boleh dikirim ke venue lain.

**Preseden waktu online [FAKTA, Crossref API, akses 2026-11-27; tanggal `created` DOI volume prosiding]:**
- ACNS (LNCS): 2025 `10.1007/978-3-031-95761-1` → 21 Jun 2025; 2026 `10.1007/978-3-032-32560-0` → 21 Jul 2026.
- ACNS Workshops 2025 (LNCS) `10.1007/978-3-032-01799-4` → 22 Okt 2025.
- IFIP SEC 2026 (IFIP AICT) `10.1007/978-3-032-27993-4` → 2 Jun 2026.
- ICCE-Taiwan (IEEE): 2023 → 31 Agu 2023; 2024 → 18 Sep 2024; 2025 → 27 Okt 2025; 2026 → 24 Agu 2026.
  DOI: `10.1109/icce-taiwan58799.2023`, `10.1109/icce-taiwan62264.2024`, `10.1109/icce-taiwan66881.2025`, `10.1109/icce-taiwan71481.2026`.
  Tanggal konferensi tahun-tahun itu [PERLU VERIFIKASI]. ICCE-TW 2027 diadakan 31 Mei–2 Jun, mungkin lebih awal dari biasanya.
- ICCE-TW [FAKTA, `https://www.icce-tw.org/sguideline.html`, akses 2026-11-27]:
  - "Accepted papers will be submitted for possible inclusion into IEEE Xplore subject to meeting IEEE Xplore's scope and quality requirements."
  - IEEE berhak mengeluarkan paper yang tidak dipresentasikan *on site*.
  - Halaman yang sama juga menulis "All papers in ICCE-TW proceedings will be submitted to IEEE Xplore for indexing".
  - Keduanya **bukan jaminan** masuk Xplore.

**Tiga jalur (pohon kontinjensi):**

| Jalur | Submit | Notifikasi | Bila diterima: online | Bila ditolak: opsi yang masih terbuka | Isi Q30 siap? | Risiko terhadap terbit ≤ Sep 2027 |
|---|---|---|---|---|---|---|
| **(a) ACNS 2027 cycle 2** (LNCS, 20 hlm, double-blind, wajib hadir di Egham, UK) | 21 Jan | 25 Mar ✓ | Preseden Jun–Jul → **aman** | SECRYPT tahap 2 (tenggat 25 Mar = hari notifikasi; praktis tidak mungkin; SCITEPRESS → Scopus belakangan); ACNS poster (5 Apr → 19 Apr, ≤ 5 hlm, LNCS post-proceedings; preseden workshop Okt → **lewat**; bobot poster dipertanyakan). ICCE-TW **tidak** tersedia. → **C1 keluar dari Tahun 1** | Ya, ketat (±8 minggu; WP4b 1–2 minggu) | **Risiko penerimaan** (venue kompetitif; tingkat penerimaan [PERLU VERIFIKASI]) tanpa jaring pengaman. Biaya perjalanan/visa UK |
| **(b) ICCE-TW 2027** (IEEE, 2 hlm, single-blind, wajib hadir di Penghu; topik SPC tersedia) | 29 Jan | 1 Apr (meleset 1 hari dari kriteria) | Xplore setelah konferensi; preseden 24 Agu–27 Okt → **mepet** | ACNS poster 5 Apr (sama seperti di atas). SECRYPT tahap 2 sudah lewat. → **C1 keluar dari Tahun 1** | Ya (versi 2 hlm) | **Risiko waktu Xplore** + inklusi bersyarat. Bukan venue security. Risiko penerimaan diduga lebih rendah [PERLU VERIFIKASI] |
| **(c) IFIP SEC 2027** (IFIP AICT, ≤ 14 hlm termasuk referensi, tidak anonim, wajib hadir di Linköping, Springer AI guidance) | 15 Des | 18 Feb ✓ | Preseden 2 Jun → aman, **bila AICT diakui setara LNCS** (Q29 menyebut LNCS) | ACISP 2027 (±1 Mar → ±16 Apr; LNCS; hanya dari pihak ketiga, situs 2027 404 [PERLU VERIFIKASI]); SECRYPT tahap 2 (25 Mar → 19 Mei; SCITEPRESS, "submitted for indexation by SCOPUS" → Q29 berisiko). ICCE-TW **tidak** tersedia (review IFIP masih berjalan 29 Jan) | **Tidak untuk isi Q30.** Dalam ±2,5 minggu, Paillier/OU belum ada; hanya versi BFV + kebijakan + motivasi yang realistis, dengan review dipadatkan | Satu-satunya jalur dengan kesempatan kedua sebelum April, tetapi isinya bertentangan dengan Q30 dan statusnya bergantung pada pengakuan AICT |

HybridPETs @ ACNS 2027 **dihapus** dari semua jalur [FAKTA, `https://hybridpets.github.io/`, dicek koordinator 2026-11-27]:
- "work on a single PET in isolation" dinyatakan di luar cakupan;
- post-proceedings workshop ACNS mengikuti preseden Okt.

**Dua skenario urutan (Q30) [USULAN]:**
- **Skenario A — venue security dulu (jalur a).** C1 versi 20 halaman ke ACNS.
  - Bila ditolak 25 Mar, belum ada cadangan terverifikasi yang terbit ≤ Sep.
  - Satu-satunya harapan: venue dengan tenggat Apr–Mei yang prosidingnya online ≤ Sep. Belum ditemukan (ESORICS/DBSec/ACISP 2027: situs tidak bisa diakses atau 404) [PERLU VERIFIKASI].
- **Skenario B — ICCE-TW dulu (jalur b).** C1 versi 2 halaman (desain + tabel komparasi).
  - Venue security dipakai untuk paper lain: J1, C2, atau versi lengkap C1 di Tahun 2.
  - Apakah versi lengkap boleh menyusul setelah paper 2 halaman: [PERLU VERIFIKASI] kebijakan venue tujuan.
- **Rekomendasi saya:** keputusan bergantung pada satu fakta yang belum ada, yaitu **tanggal pasti hitung syarat lulus**.
  - Bila batasnya tegas akhir Sep 2027, kedua skenario berisiko. A berisiko pada penerimaan; B pada waktu Xplore (preseden 2025 = 27 Okt).
    Saya condong ke **A**, karena bila diterima, online Jun–Jul pasti di dalam batas, sedangkan risiko B tidak bisa dikendalikan kualitas naskah.
  - Bila batasnya lebih longgar (misalnya dihitung saat pengajuan disertasi), **B** lebih aman.
  - Jalur (c) tidak saya rekomendasikan karena bertentangan dengan isi Q30.

**Satu garis waktu mundur (dipakai juga di Lampiran D; berlaku untuk A dan B karena eksperimennya sama):**
1. **±2 Des 2026** — Gerbang G-s, G-u, G-v, G-w, G-a, G-b, G-d, G-l, G-m, G-y, serta izin memasang pustaka Paillier/OU dan kata "mulai".
   Bila jalur (c) dipilih, keputusan juga harus jatuh hari ini.
2. **3–11 Des** — WP9 v1 dan WP10 (T0/T2) **sudah selesai 27 Nov** dan direview (REV14, REV13). Sisa: WP9 v2 + dua pencarian terarah §3e. Ini **gerbang sebelum draf** di semua skenario.
   Paralel: WP1b ringkas dengan prasyarat WP2 K1/K3/P4 (Lampiran D), selesai ±11 Des. Keputusan G-z (posisi C1) sebaiknya jatuh di sini, sebelum WP4 dimulai.
3. **12–24 Des** — WP4 (E3): biaya kebijakan di OpenFHE, REAL, L ∈ {4096, 8192}, 0 mismatch.
   Paralel: WP4b Paillier/OU (14 Des–3 Jan) dan WP4a E1/E2 kecil (motivasi + kurva kecil privasi–utilitas, TPR **dan** FPR + ablation k).
4. **±5 Jan 2027** — Semua hasil di `experiments/results/`. Review independen hasil (Antigravity) ±8 Jan.
5. **±8 Jan — Titik keputusan format** (A: ACNS 20 hlm, atau B: ICCE-TW 2 hlm; G-t).
6. A: draf ±15 Jan → review ±18 Jan → G-j ±19 Jan → submit **21 Jan**.
   B: draf ±20 Jan → review ±25 Jan → G-j ±27 Jan → submit **29 Jan**.

## 6. Yang dibekukan, ditunda, dan tetap (rinci di Lampiran D)

- **Tetap:**
  - WP1, ClinVar, MAF (selesai) → substrat.
  - WP1b ringkas dengan prasyarat WP2.
  - WP4 → WP4 (E3) (biaya kebijakan).
  - WP7/WP8 diperluas (bukti, CPA^D, kebijakan di MPC).
- **Baru:**
  - WP9;
  - WP4b (Paillier/OU);
  - WP7a (F_SPQ, bukti, σ_flood);
  - WP4a diubah: E1/E2 kecil (motivasi) + kurva privasi–utilitas kecil (menggantikan WP-ATK1/WP-DEF1 v1);
  - WP10 (verifikasi aljabar kebijakan + uji kecil urutan cek biner, SYNTHETIC).
- **Dikeluarkan dari C1 (Q30):**
  - ROC antar-metrik sebagai kontribusi; Jaccard tingkat gen;
  - HPO; gnomAD/jMorp lanjutan;
  - MPC dan multi-RS;
  - tabel kualitatif literatur (pindah ke J3-A).
- **Ditunda:** LR3 (TEE/FPGA/packing), jMorp (Q8).

## 7. Keputusan, risiko, dan konflik

### 7.1 Keputusan yang diminta
1. **G-s:** framing dua lapis + RQ baru.
2. **G-u:** isi C1 menurut Q30 dan model ancaman (§3a), termasuk keterbatasan single-key dan asumsi autentikasi/Sybil.
3. **G-t:** skenario A atau B. Keputusan akhir ±8 Jan, tetapi arahnya perlu ±2 Des. Sekaligus tanyakan ke Sensei:
   - (i) tanggal pasti hitung 1C+1J;
   - (ii) apakah IFIP AICT, ACM DL, dan SCITEPRESS diakui;
   - (iii) apakah ICCE-TW yang masuk Xplore setelah Sep tetap dihitung;
   - (iv) dana dan visa untuk hadir fisik di UK (A) atau Taiwan (B).
4. **G-v:** paket metrik privasi + batas etika (data publik saja, kasus tanam SYNTHETIC).
5. **G-w:** kebijakan yang diimplementasikan di C1 (usulan: lima kebijakan Q30; DP-SVT ke J2).
6. **G-y (baru):** venue J1. IEEE Access atau JISA / Computers & Security (kuartil dan lama review [PERLU VERIFIKASI]).
7. **G-p / G-x:** WORKPLAN v3 + revisi kanonik oleh Antigravity, termasuk CLAUDE.md §3C (|q| dihitung server).
8. **Gerbang lama untuk C1:** G-a, G-b, G-d, G-l, G-m, dan **G-c** (tidak bisa ditutup; lihat konflik K8).
9. **Gerbang J1:** G-g ±18 Des, G-k ±22 Jan, sebelum WP7 penuh.
10. **G-z (baru, v5):** posisi kebaruan C1 setelah T0: opsi (1), (2), atau (3) di §3e. Rekomendasi saya: (1) di skenario B. Sebaiknya ±11 Des. Ini memengaruhi G-t (A vs B).

### 7.2 Risiko
- **C1:** risiko penerimaan (A) atau waktu Xplore (B); lihat tabel §5. Novelty [FAKTA, T0]: serangan, cek biner acak, hitung ulang |q|, offset tanpa pembagian, dan komparasi BFV vs HE aditif **sudah terbit**.
  Kontribusi C1 tinggal kandidat sempit §3e, masing-masing berisiko. Risiko terbesar ada di skenario A (ACNS).
  Ekspektasi bukti formal di lab security: sketsa saja untuk Tahun 1 (sepakati dengan Sensei).
- **J1 [FAKTA, `https://ieeeaccess.ieee.org/about/rapid-peer-review/` dan `/authors/stages-of-peer-review/`, akses 2026-11-27]:**
  - Proses IEEE Access: "binary decision process"; "On average, the IEEE Access peer review process takes 4 weeks from submission to an accept/reject decision notification".
    "Submission-to-publication time typically takes 4 to 6 weeks, depending on how long it takes the authors to submit final files after they receive the acceptance notification."
  - Tidak ada *major revision*. Keputusan "Reject — Updates required before resubmission" mewajibkan tanggapan poin per poin.
  - **Hanya satu kali resubmit** [FAKTA, `https://ieeeaccess.ieee.org/authors/stages-of-peer-review/`, akses 2026-11-27]:
    "Authors are only permitted to resubmit their article once. If all concerns and criticisms have not been properly addressed, or if substantive technical issues remain,
    the article will be rejected without the opportunity to revise and resubmit." Penolakan kedua bersifat final; J1 lalu harus pindah jurnal dan hampir pasti lewat Sep.
  - [ANALISIS] Submit 15 Apr → keputusan ±13 Mei → resubmit ±3 Jun → keputusan ±1 Jul → online ±Agu: satu resubmit masih muat.
    Submit akhir Mar **tidak** menambah jumlah resubmit; ia hanya memberi penyangga ±2 minggu terhadap review yang lebih lama dari rata-rata dan revisi yang lebih berat.
    Semua angka ini rata-rata, bukan jaminan.
  - JISA / Computers & Security: lama review [PERLU VERIFIKASI], kemungkinan lebih lambat → risiko terbit ≤ Sep.
  - APC IEEE Access [PERLU VERIFIKASI tarif 2027].
  - **Beban dan lingkup (REV12b-R2):** WP7 penuh hanya ±9–11 minggu setelah C1 submit. Karena itu DP-SVT ke J2 dan N = 10.000 opsional dijadikan **baseline lingkup J1 sejak awal**, bukan opsi darurat (diputuskan di G-p/G-y).
- **Kerja bersamaan:** C1 dan uji kelayakan J1 (G-g/G-k) jatuh pada Des–Jan yang sama.

### 7.3 Konflik Q30 dengan REV12 atau analisis saya (tidak dipilih diam-diam)

| # | Konflik | Posisi Q30 / REV12 | Analisis saya | Usulan penyelesaian |
|---|---|---|---|---|
| K1 | Siapa "server" yang menegakkan kebijakan | Q30: "ditegakkan server" | Pada single-key, cloud tidak bisa membandingkan; penegaknya RS pemegang kunci, yang dengan itu melihat \|q\| dan nilai cek | Tulis "ditegakkan oleh pemegang kunci" di C1; di J1, oleh komite di MPC |
| K2 | Klinisi jahat vs semi-honest | Q30: musuh utama klinisi jahat. REV12-T6.4: pisahkan malicious dan semi-honest | Cek biner hanya memvalidasi nilai, bukan ciphertext malformed (CPA^D) | Model C1 = "klien jahat terbatas pada pemilihan nilai q"; CPA^D malicious = keterbatasan (atau re-randomisasi + flooding bila sempat) |
| K3 | Daya τ_min > 1/w_min | Q30 menganggapnya pertahanan; addendum: menaikkan pengetahuan awal | B.3: untuk satu target, bisa diprobe ⇔ bisa ditemukan — pada τ yang sama, penyerang K1 kuat, dan ruang dummy w_min + v − r* ≤ L (R5) | Klaim C1 dibatasi: kebijakan menaikkan pengetahuan awal yang dibutuhkan (kurva pengetahuan awal vs peluang sukses), tidak menutup kebocoran |
| K4 | Komparasi BFV vs HE aditif | Q30: bandingkan biaya dan profil keamanan | HE aditif bisa lebih murah pada vektor jarang (pt×ct), tetapi tidak bisa cek biner dan tidak bisa outsourcing dua sisi | Sajikan sebagai trade-off; jangan berasumsi BFV menang |
| K5 | Venue | Kriteria @avip: notifikasi ≤ Mar. Q30: skenario B (ICCE-TW notifikasi 1 Apr) | B melanggar kriteria 1 hari, dan preseden Xplore-nya mepet/terlambat | Tanyakan ke Sensei tanggal hitung (§7.1 #3) |
| K6 | Jadwal J1 | Koordinator/REV12: submit ≤ Mar / 15 Apr | Beban WP7 + bukti + C1 sampai akhir Jan | Lingkup baseline J1 tanpa DP-SVT (ke J2), N=10.000 opsional; tonggak G-g/G-k; ingat IEEE Access hanya 1× resubmit |
| K7 | Peran serangan | v1 menjadikan serangan inti; Q30: motivasi saja | Setuju dengan Q30: risiko novelty turun | WP-ATK1 v1 dilebur ke WP4a |
| K8 | G-c | Addendum Q30: G-c dan G-e "kemungkinan bisa ditutup" | REV12-T8 benar. [FAKTA] Dari 43 SNV P/LP di 1000G, maksimum per gen = 5 (ARSA), lalu ADA2/CHEK2/PLA2G6 = 4 dan LZTR1 = 3 (`experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md`). k = 20 satu gen tidak tersedia di latar 1000G | G-e boleh ditutup untuk C1. **G-c tetap dibuka**: pilih multi-gen, lokus ac=0 dengan slot cadangan, atau k kecil |
| K9 | Dokumen kanonik | CLAUDE.md §3C: klinisi mengirim ⟦\|q\|⟧ | Q30 menghitungnya di server | Revisi kanonik lewat G-x (bukan oleh saya) |
| K10 (v5) | Kontribusi C1 | Q30: kontribusi C1 = desain kebijakan + komparasi; serangan hanya motivasi | T0: desain kebijakan dan komparasi sudah terbit; yang tersisa sempit. Opsi (3) saya justru menjadikan pengukuran serangan inti | Tidak dipilih diam-diam: opsi (1) mempertahankan Q30 dengan kontribusi empiris; opsi (3) butuh pencabutan Q30 butir 3 oleh @avip (G-z) |

---

## Lampiran A — Opsi venue C1 (dicek 2026-11-27)

"Sisa" = minggu dari 27 Nov 2026. Tanggal dari situs resmi kecuali ditandai. Status: ✓ = notifikasi ≤ Mar; ~ = meleset tipis; C = cadangan; ✗ = gugur.

| Venue | Status | Penerbit | Batas hlm | Tenggat | Sisa | Notifikasi | Konferensi | Online (preseden/perkiraan) | Isi Q30 siap? | Catatan / sumber (akses 2026-11-27) |
|---|---|---|---|---|---|---|---|---|---|---|
| ACNS 2027 cycle 2 | ✓ | Springer LNCS | 20 hlm tanpa ref (camera-ready ≤ 30 termasuk ref, menurut REV12) | 21 Jan 2027 AoE | ±8 | 25 Mar | 28 Jun–1 Jul, Egham | Preseden Crossref: Jun–Jul | Ya, ketat | Wajib hadir fisik + registrasi non-student (REV12). `https://acns2027.isg.rhul.ac.uk/calls/papers` |
| IFIP SEC 2027 | ✓ | Springer IFIP AICT ("indexed by DBLP and Scopus") | ≤ 14 termasuk ref; tidak anonim | 15 Des 2026 | ±2,5 | 18 Feb | 14–16 Jun, Linköping | Preseden 2026: 2 Jun | Tidak untuk isi Q30 | AICT ≠ LNCS (tanya Sensei). `https://www.ifipsec.org/cfp.html` |
| HybridPETs @ ACNS 2027 | ✗ | LNCS post-proceedings | ≤ 18 | 19 Feb | — | 21 Mar | — | Preseden workshop: Okt | — | Single PET di luar cakupan. `https://hybridpets.github.io/` |
| WISTP 2027 | ? | LNCS (pihak ketiga) | 16/8 | 9 Des atau 2 Jan (bertentangan) | — | 9 Feb | 19–21 Mar, Djerba | [PERLU VERIFIKASI] | Hanya bila 2 Jan | Situs resmi ECONNREFUSED |
| ACM AsiaCCS 2027 cycle 2 | ✓ | ACM DL (eksplisit + APC OA 2027, menurut REV12; tidak dicek ulang) | 12 + 10 | 11 Des 2026 | ±2 | 31 Mar | 12–16 Jul, Makau | ACM DL ±Jul; Q29 → Scopus belakangan | Tidak | Call for posters: TBA. `https://asiaccs2027.cityu.edu.mo/call-for-papers/` |
| PoPETs 2027 Issue 3 / 4 | ✗ / C | PoPETs | 12 | 30 Nov / 28 Feb | — | 1 Feb / 1 Mei | PETS 19–24 Jul | — | Tidak / — | `https://petsymposium.org/cfp27.php` |
| IEEE ICCE-TW 2027 | ~ | IEEE; "submitted for possible inclusion into IEEE Xplore" (bersyarat) | 2 | 29 Jan 2027 | ±9 | 1 Apr | 31 Mei–2 Jun, Penghu | Preseden Crossref: 31 Agu / 18 Sep / 27 Okt / 24 Agu → mepet | Ya | Topik SPC ada di PDF CFP; wajib hadir. `https://www.icce-tw.org/sguideline.html` |
| IEEE EMBC 2027 | ~ | IEEE Xplore (tersirat) | 4 + 1 | 24 Jan | ±8 | 16 Apr | 11–15 Jul, Singapura | Setelah Jul [PERLU VERIFIKASI] | Ya | Bukan bidang lab. `https://embc.embs.org/2027/important-dates/` |
| IEEE CSF 2027 winter | ✗ | IEEE CS Press | ≤ 12 | 28 Jan | — | 5 Apr | **13–17 Sep 2027, Tokyo** | Saat simposium → hampir pasti lewat Sep | Kurang cocok | Dibaca langsung: `https://www.ieee-security.org/TC/CSF2027/cfp.html` |
| IEEE COMPSAC 2027 | ~ | IEEE Xplore [PERLU VERIFIKASI] | — | ±31 Jan (pihak ketiga) | ±9 | ±7 Apr | 13–16 Jul, Tokyo | Setelah Jul | Ya | Halaman resmi 403 |
| SECRYPT 2027 | C | SCITEPRESS; "submitted for indexation by SCOPUS" | 12/8 | 16 Feb / 25 Mar | ±11 | 9 Apr / 19 Mei | 20–22 Jul, Roma | Q29 → saat Scopus (berbulan-bulan) | Ya | Kontinjensi jalur (c). `https://secrypt.scitevents.org/ImportantDates.aspx` |
| ACISP 2027 | C | LNCS (pola 2026) | 20 | ±1 Mar (pihak ketiga) | ±13 | ±16 Apr | ±Jul, Melbourne | ±Jul [PERLU VERIFIKASI] | Ya | Situs 2027 404; kontinjensi jalur (c) |
| ACNS 2027 poster | C | LNCS post-proceedings | ≤ 5 | 5 Apr | — | 19 Apr | — | Preseden workshop: Okt | Ya | Satu-satunya opsi setelah 25 Mar/1 Apr. `https://acns2027.isg.rhul.ac.uk/calls/posters` |
| CyberBio @ SPW 2027 / ARES / IEEE CSR | ? | IEEE / — | — | CFP belum ada | — | — | SPW 20 Mei; ARES 24–27 Agu | — | — | `https://sp2027.ieee-security.org/workshops.html`; `https://www.ares-conference.eu/` |
| ICICS / SecureComm / IWSEC 2027 | ✗ | LNCS / LNICST / LNCS | — | 28 Feb / 1 Feb / — | — | — | Okt / Okt / Nov | Setelah Sep | — | `https://easychair.org/cfp/ICICS2027`; `https://easychair.org/cfp/securecomm2027`; `https://www.iwsec.org/2027/index.html` |
| ESORICS / DBSec 2027 | ? | — | — | — | — | — | — | — | — | `esorics2027.org` HTTP 522; `dbsec2027.github.io` 404 [PERLU VERIFIKASI] |

## Lampiran B — Aljabar serangan (ANALISIS; aljabar diuji T2 SYNTHETIC 27 Nov, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/`; diperbaiki sesuai REV12-T1, REV12-T5, REV12-T10)

Notasi CLAUDE.md §3: u = |q|, v = |x_i|, c = ⟨q,x_i⟩, τ = a/b tereduksi, J = c/(u+v−c), Z = (a+b)c − a(u+v), dan b_i = 1 ⇔ J ≥ τ.
Batas umum: J ≤ min(u,v)/max(u,v), sehingga J ≤ v/u.

**Asumsi penyerang (eksplisit, REV12-T5):**
- Penyerang bebas memilih τ pada waktu kueri, selama lolos Guard 2 dan τ_min.
- Himpunan lokus yang dipakai sesuai panel.
- Untuk B.3, v diketahui cukup presisi, dan R ⊆ supp(x_i) eksak. Bila R diambil dari genom kerabat, kerabat derajat 1 rata-rata hanya berbagi ≈ 50% alel langka heterozigot (pewarisan Mendel), jadi R tidak eksak.
- j ∉ R ∪ D.

**B.1 Probe satu lokus.** q = e_j.
- Bila x_ij = 1: Z = b − av, sehingga b_i = 1 ⇔ τ ≤ 1/v. Bila x_ij = 0: Z = −a(1+v) < 0.
- Pada Mode B, satu kueri membuka kolom j untuk semua pasien hanya bila τ ≤ 1/max_i v_i.
- Guard 2 (w = 500): t = 1032193 → τ terkecil 1/1033; t = 65537 → 1/66 [FAKTA, T2 4.guard2]. Pada t = 65537, Guard 2 sendiri sudah memaksa τ > 1/w_min bila w_min ≥ 67; pada t = 1032193, cek τ_min eksplisit wajib (τ = 1/500 diizinkan).
- Ilustrasi WP1 (panel acak seed 42, bukan panel final; `experiments/results/wp1_maf_REAL_2026-11-15/vcf_jpt_filter_measure.md`, `experiments/results/wp1_maf_REAL_2026-11-15/vcf_eas_filter_measure.md`, `experiments/results/wp1_maf_REAL_2026-11-15/vcf_all_filter_measure.md`), pada t=65537 (τ ≥ 1/66):
  - JPT A1 L=8192 (min 76) → tertahan;
  - **JPT A1 L=4096 (min 40, median 60,5, maks 92) → berhasil pada mayoritas rekam**;
  - EAS A1 L=8192 (min 11, median 32, maks 77) → sebagian besar;
  - ALL A2 L=8192 (maks 55) → semua rekam non-kosong.

**B.2 Padding nol.** q = {j} ∪ D, |D| = k−1, D ∩ supp(x_i) = ∅.
- Bila x_ij = 1, J = 1/(k+v−1); bila x_ij = 0, J = 0. Ditahan oleh τ_min > 1/w_min **ketat**, karena setiap kueri dengan c ≤ 1 dan |q| ≥ w_min memberi J ≤ 1/(w_min+v−1) ≤ 1/w_min.
  [FAKTA, T2 2c–2d] τ > 1/w_min memblokir semua kueri c ≤ 1 (82.791.960 kasus); τ = 1/w_min bocor pada v = 1; jadi w_min ≥ 2 wajib. Bila v ≥ v_min dijamin, syarat melemah menjadi τ > 1/(w_min + v_min − 1).
- Bila c_D = |D ∩ supp(x_i)| ≥ 1:
  - x_ij = 1 tetap memberi 1;
  - x_ij = 0 memberi J = c_D/(k+v−c_D) ≥ 1/(k+v−1), sehingga keluarannya **1 palsu**.
- Peluang ≤ Σ_{m∈D}(2AF_m − AF_m²) ≈ 2ΣAF_m, di bawah HWE dan mengabaikan LD. Karena P(x_ij = 1) ≪ 1, **PPV** runtuh walaupun akurasi tampak tinggi.
- τ_min > 1/w_min tidak menahan *group testing* (c ≥ 2). Contoh T2 2e: w_min = 20, τ = 1/19, u = 20, v = 2, c = 2 → J = 1/10 ≥ τ.

**B.3 Padding positif (diperbaiki, REV12-T1).** q = {j} ∪ R ∪ D, |R| = r, R ⊆ supp(x_i), D ∩ supp(x_i) = ∅, u = r+1+|D|.
- Bila x_ij = 1: J₁ = (r+1)/(u+v−r−1) ≥ τ ⇔ r+1 ≥ T. Bila x_ij = 0: J₀ = r/(u+v−r) < τ ⇔ r < T. Di sini **T = τ(u+v)/(1+τ)**.
- Jadi bit = x_ij ⇔ r < T ≤ r+1. Untuk u tetap, tepat satu r memenuhi: r* = ⌈T⌉ − 1.
- Kelayakan: 0 ≤ r* ≤ v−1, u ≥ r*+1, dan ruang dummy cukup. Dummy harus di luar supp(x_i) ∪ {j}, jadi |D| = u − r* − 1 ≤ L − v − 1 ⇔ **u + v − r* ≤ L** (R5).
  Di rezim proyek (w_max = 500 ≪ L = 4096) syarat ini selalu terpenuhi. Dengan cek biner v3, dummy hanya bisa diambil dari slot panel (slot j ≥ L dipaksa 0).
  - **Tanpa w_min** (D = ∅, u = r+1): syaratnya τv − 1 ≤ r < τ(v+1), yang selalu memuat bilangan bulat di [0, v−1] (diverifikasi REV12).
  - **Dengan w_min** (u = w_min adalah pilihan terbaik penyerang, karena T naik bila u naik): r* ≤ v−1 ⇔ T ≤ v ⇔ **v ≥ τ·w_min**.
    Bila τv > w_min, penyerang cukup memakai u = r+1 > w_min tanpa dummy.
- **Titik buta utilitas:** bila v < τ·w_min, untuk kueri apa pun dengan |q| ≥ w_min berlaku J ≤ v/w_min < τ, sehingga rekam tidak pernah cocok.
- Sebaliknya, bila v ≥ τ·w_min, kueri q = supp(x_i) ∪ D (|D| = w_min − v bila perlu) memberi J = v/max(v, w_min) ≥ τ, sehingga rekam bisa ditemukan.
- **Jadi, untuk satu target, pada τ yang sama, dan untuk penyerang K1 kuat (v dan r* lokus positif eksak, dummy bersih, ruang dummy cukup): bisa diprobe ⇔ bisa ditemukan.**
  Bila klinisi sah memakai τ_klin > τ_min sedangkan penyerang memakai τ_min, rekam dengan τ_min·w_min ≤ v < τ_klin·w_min bisa diprobe tetapi tidak ditemukan pada τ_klin (R5).
  Ini dicek menyeluruh dengan pecahan eksak (w_min ∈ {5, 10, 20, 50}, b ≤ 20, v < 80; 40.448 kasus): 0 ketidakcocokan antara "bisa diprobe", "bisa ditemukan", dan v ≥ τ·w_min.
  Pengecekan ini hanya aljabar di sesi v2, tanpa batas L, bukan eksperimen data, dan tidak disimpan di `experiments/results/`.
  REV12b mengulangnya dengan L = 4096 (0 ketidakcocokan) dan menemukan penyangkal saat ruang dummy habis: L = w_min = 50, v = 20, τ = 2/5 (r* = 19, butuh 30 dummy, hanya 29 tersedia).
  Kebijakan (w_min, τ_min) hanya menggeser **berapa banyak lokus positif yang harus diketahui** (r* ≈ τ(w_min+v)/(1+τ)). Itulah kurva yang diukur.
- **Bentuk tertutup r_min (v5) [FAKTA, T2 3a–3b, SYNTHETIC]:** lemma ambang: bit = 1 ⇔ c ≥ c* = ⌈τ(u+v)/(1+τ)⌉, jadi bit = x_ij tepat bila c* − 1 lokus lain di q dibawa target.
  r_min(τ, w_min, v) = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1 bila v ≥ τ·w_min; tak layak bila v < τ·w_min (82.800 kasus vs brute force).
  Contoh dari tabel T2 (bukan data): τ = 1/10, w_min = 20 → v = 12: 2; v = 60: 7; v = 238: 23. τ = 1/66, w_min = 20 → v = 60: 1.
- **Toleransi v [FAKTA, addendum T2 §2]:** untuk (u, r) tetap serangan bekerja pada v ∈ ((1+τ)r/τ − u, (1+τ)(r+1)/τ − u], lebar 1 + 1/τ, jadi ±(1 + 1/τ)/2 dari titik tengah (bukan ±1/τ).
- **Asumsi r_min [FAKTA, addendum T2 §3]:** (i) kapasitas panel u + v − r ≤ L (selalu aman untuk w_max = 500, L ≥ 4096); (ii) model dua dunia dengan v tetap.
  Pada model *toggle* satu bit (v₀ = v₁ − 1), intervalnya selebar 1/(1+τ) < 1, jadi pada u tertentu bisa tidak ada r bulat dan penyerang menggeser u (contoh: τ = 1/2, w = 10, w_min = 20 → u = 20 tidak ada r; u = 21: r = 10). Bentuk tertutup untuk model toggle belum diturunkan.
- Contoh (ilustrasi): τ = 1/5, v = 60, tanpa w_min → r ∈ {11, 12}. Dengan r = 11 (u = 12): Z = 6c − 72, sehingga Z ≥ 0 ⇔ c ≥ 12 ⇔ x_ij = 1 ✓.
  Dengan w_min = 20: T = (80/5)/(6/5) = 13,33 → r* = 13 ≤ 59 ✓.
- Pada Mode A, B.3 tidak otomatis bersih: v_i heterogen dan pasien lain bisa memberi positif palsu.

**B.4 Budget.** Tiap kueri memberi satu bit tentang lokus pilihan penyerang. I ≤ B tetap benar tetapi bukan ukuran risiko. Sybil melewati budget per klinisi bila akun tidak diverifikasi.

**B.5 Eksperimen motivasi (WP4a, diperkecil).**
- **Data:** latar REAL 1000G v5b chr22, satu panel tetap (G-a/G-b). Target: 43 SNV P/LP + lokus langka acak. Prior penyerang: gnomAD v2.1.1.
- **E1:** probe dan padding pada oracle plaintext; satu angka untuk paragraf motivasi.
- **E2:** kurva kecil pengetahuan awal r vs peluang sukses, di bawah (w_min, τ_min). Utilitas: TPR **dan** FPR pasangan tanam + ablation k minimal.
- **Pemisahan data:** individu untuk menyetel parameter ≠ individu uji. Perhatikan JPT ⊂ EAS.
- **Pertahanan D6** (penolakan lokus jarang) hanya boleh memakai frekuensi **referensi publik**. Penolakan berdasarkan frekuensi kohort privat membocorkan isi kohort (REV12-T5).
- **Keluaran:** `experiments/results/attack_oracle_REAL_<tgl>/` untuk latar REAL. Berkas utilitas kasus tanam diberi nama `..._SYNTHETIC_...` di dalamnya (§5D.4).

## Lampiran C — Peta 3 tahun (rinci)

Legenda gap (dari `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md` §2C; dokumen kanonik hanya memakai G1–G6):
- G7 = threshold BFV tahan CPA^D;
- G8 = 1 bit ≠ privat;
- G9 = DP-SVT di FHE→MPC;
- G10 = kebocoran kerabat;
- G13 = evaluasi kebocoran multi-metrik.

| Luaran | Gap | Kontribusi | Data | Venue | Jadwal |
|---|---|---|---|---|---|
| C1 | G1 sebagai mekanisme + G6 (validasi kueri, versi single-key) + G8 (motivasi) | Desain BFV + kebijakan Q30 + komparasi Paillier/OU | 1000G chr22 REAL (JPT/EAS); ClinVar target; spike-in SYNTHETIC | Skenario A: ACNS; B: ICCE-TW | Submit 21 atau 29 Jan 2027 |
| J1 | G2 + G3 + G7 + G13 | F_SPQ + bukti + kebijakan di MPC + flooding Q = B(N+2) + baseline MP-SPDZ LAN/WAN | 3 tier + 3 RS (835/835/834); N = 10.000 opsional | IEEE Access / JISA / Computers & Security (G-y) | Submit ≤ akhir Mar, paling lambat 15 Apr 2027 |
| C2 | G4 sebagai leakage | Fungsi kebocoran LSH + serangan + padding | Biobank sintetis | Xplore/LNCS (Q29) | Bulan 15–17 |
| J2 | G5 + G9 + G10 | t-of-M dropout, DP-SVT di MPC, kerabat | M = 5–10 | IEEE Access / TDSC | Bulan 21–22 |
| IACR | Threshold set-similarity formal | Definisi + konstruksi + bukti | — | CiC / ASIACRYPT / PKC / TCHES [PERLU VERIFIKASI] | Bulan 13–24 |
| J3 | G6 penuh / SoK | ZK-PoK + CPA^D malicious / SoK + tabel kualitatif | — | TIFS / Access / PoPETs | Bulan 26–28 |

## Lampiran D — WP, gerbang, dan jadwal

**Pemetaan label task → nomor WP (Q15: nomor WP saja; REV12b-R6).** Label T0–T5 dari addendum Q30 dan label WP v1/v2 tidak dipakai lagi.
Kode "T1…T10" di dokumen ini kini hanya merujuk temuan review REV12 (ditulis "REV12-Tn").

| Label lama (Q30 / v1–v2) | Nomor WP (v3) | Isi | Butuh |
|---|---|---|---|
| T0; WP-LIT2 | **WP9** | Cek literatur: novelty probe/padding, cek biner acak, angka Paillier/OU terbit, threshold Paillier. Gerbang sebelum draf di semua skenario. **v1 selesai 27 Nov** (`literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md`; REV14); v2 + dua pencarian terarah §3e tersisa | — |
| T1 | **WP1b** (ringkas) | `.npy` carrier + satu panel tetap (slot lokus ClinVar) + buang rekam kosong ALL + spike-in S1 minimal | G-a, G-b, G-c, G-d, G-l, G-m + "mulai"; prasyarat WP2 |
| T2 | **WP10** (baru) | Verifikasi aljabar serangan dan kebijakan (τ_min, w_min, B.3 dengan batas L) + uji kecil urutan cek biner di OpenFHE (SYNTHETIC). **Selesai 27 Nov** (`experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` + addendum; REV13) | — |
| T3; WP-ATK1/WP-DEF1 | **WP4a** (diubah) | E1/E2 kecil: motivasi + kurva pengetahuan awal vs peluang sukses + utilitas TPR **dan** FPR + ablation k | WP1b, G-l |
| T4; E3 | **WP4** (diubah) | Biaya kebijakan di OpenFHE (dasar → + \|q\| hitung ulang → + cek biner, termasuk **k = 3**), REAL, L ∈ {4096, 8192}, 0 mismatch dengan plaintext. **Wajib (addendum T2 §5):** `OMP_NUM_THREADS=1` tanpa beban paralel; dekripsi `SetLength(N)` dan cek semua 8192 slot; kode keluar ≠ 0 bila ada FAIL tak terduga; r seragam `randrange(t)`; `both_rows = (L == 8192)` seragam + kontrol negatif −a\|q\|; siaran offline ⟦\|x_i\|⟧ sebagai default dengan pembanding norma di slot 0 | WP1b, WP10 ✓, WP2, G-z |
| T4b | **WP4b** (baru) | Paillier/OU untuk uji ambang yang sama (baseline utama §3b) + tabel siapa-melihat-apa | Izin pasang pustaka, WP1b (panel dan latar REAL yang sama) |
| T5 | **WP5** + **WP6** | Draf C1 (format G-t) + mock review | WP4, WP4a, WP4b, WP9, G-t |
| WP-SEC1 | **WP7a** (baru) | F_SPQ reaktif, urutan hibrida §3c, koin publik r, σ_flood untuk Q = B(N+2), anggaran log2 q/n/t bersama G-k | — |
| — | **WP7** / **WP8** | Implementasi J1 / draf J1 (lingkup tanpa DP-SVT; N = 10.000 opsional) | G-g, G-k / WP7 |

**WP lain:**
- WP1, WP1-val, MAF2, ClinVar: tetap, dipakai ulang.
- **Prasyarat WP2 untuk WP1b** (`internal_review/reviews/review_math_code_v1_2026-11-25.md`):
  - K1: jangan pakai `vcf_jpt_filter_measure.py --export-npy`; tulis skrip baru.
  - K3: kunci 4-tupel (CHROM, POS, REF, ALT); ada duplikat POS nyata `22:43236421`.
  - P4: validasi CHROM/build/FORMAT/GT/missing.
  - Ekspor `carrier_allele`.
- LR3, HPO, jMorp, ROC antar-metrik, Jaccard gen: ditunda atau dikeluarkan dari C1.

**Gerbang** (status lama menurut `research_management/STATUS.md`)

| Gerbang | Usulan v3 | Kapan |
|---|---|---|
| G-a, G-b, G-d, G-m | Tetap | ±2 Des |
| G-c | **Tetap dibuka** (K8) | ±2 Des |
| G-e | Ditutup untuk C1 | — |
| G-f | Diganti G-t | — |
| G-g | Uji kecil Lattigo `mpbgv` vs OpenFHE manual: Enc2Share + flooding + masking seluruh R_t | ±18 Des |
| **G-i** | Tetap: izin commit dari @avip (COORDINATOR_PLAYBOOK §7); tidak ada commit tanpa ini | Kapan pun |
| G-j | Submit C1 | 19 atau 27 Jan |
| G-k | Jalur perbandingan MP-SPDZ, t, flooding, log2 q, n (bersama) | ±22 Jan |
| **G-l** | Tetap, disederhanakan: split individu tuning vs uji untuk E1/E2 (WP4a), dengan JPT ⊂ EAS diperhitungkan | ±2 Des |
| G-p / G-x | WORKPLAN v3 (dengan nomor WP di atas) / revisi kanonik (termasuk CLAUDE.md §3C) | Setelah G-s |
| G-q / G-r | Selesai (G-q v1 terpasang, v2 perlu dipasang ulang; G-r = ya) | — |
| G-s, G-u, G-v, G-w | Baru (§7.1) | ±2 Des |
| G-t | Skenario A/B + pertanyaan Sensei | Arah ±2 Des; final ±8 Jan |
| G-y | Venue J1 + lingkup baseline J1 | ±Jan |
| **G-z** | Posisi kebaruan C1 setelah T0: opsi (1)/(2)/(3), §3e | ±11 Des, sebelum WP4 |

**Jadwal C1:** sama persis dengan garis waktu §5 (langkah 1–6), dengan label WP.

**Jadwal J1:**
1. G-g ±18 Des.
2. WP7a (F_SPQ, sketsa bukti) Des–Jan, paralel.
3. G-k ±22 Jan.
4. WP7 penuh 25 Jan–±10 Mar.
5. WP8 draf + review independen ±10–25 Mar.
6. Submit **≤ 31 Mar** (paling lambat 15 Apr).

Lingkup baseline: DP-SVT ke J2; N = 10.000 opsional. IEEE Access hanya memberi satu kali resubmit.

## Lampiran E — Daftar [PERLU VERIFIKASI]

1. ~~Novelty probe/padding dan cek biner acak (WP9).~~ **Terjawab v5:** sudah terbit (T0 + REV14; §3e). Tersisa: pencarian terarah untuk kandidat 2 dan 3 §3e.
2. Shringarpure & Bustamante 2015 (teks penuh di T0), von Thenen 2019 (hanya abstrak), Smith 2009, Köpf & Basin, Humbert 2013, Lyu 2017: belum di CLAUDE.md §4. Rujukan baru T0 (Shimizu 2015, EdalatNejad 2023, Edge & Coop 2020, Ney 2020, Guo 2022, Titus 2018, Kim & Lauter 2015, Venkatesaramani 2023, Denning 1979) juga belum di CLAUDE.md §4 (usulan §7 di laporan).
3. Teks penuh Cheon/Checri untuk ciphertext klien malformed dan mitigasi re-randomisasi/flooding di C1.
4. Anggaran log2 q, n, dan t untuk J1. Angka 218 bit (n=8192) dan "depth 4 → n=16384" berasal dari review, belum dari `experiments/results/`.
5. ~~Urutan dan noise cek biner (klaim REV12b).~~ **Terjawab v5:** T2 §3 (SYNTHETIC). Tersisa: noise k = 3 cek paralel digabung sirkuit Z dan waktunya di mesin target (WP4); angka REV13 (10/10 untuk k = 3 dan ±(t−1)/2) belum di `experiments/results/`.
6. Tanggal pasti hitung syarat 1C+1J (Sensei). Pengakuan IFIP AICT, ACM DL, SCITEPRESS, dan workshop/poster.
7. Tanggal konferensi ICCE-TW 2023–2026, untuk menghitung jeda ke Xplore. Tingkat penerimaan ICCE-TW dan ACNS.
8. WISTP 2027, ACISP 2027, COMPSAC 2027, ESORICS 2027, DBSec 2027: tanggal resmi. Apakah ada venue dengan tenggat Apr–Mei yang online ≤ Sep 2027.
9. Kebijakan venue security terhadap versi lengkap setelah paper 2 halaman ICCE-TW (skenario B).
10. Kuartil Scopus dan lama review JISA, Computers & Security, dan IEEE Access; APC IEEE Access 2027.
11. Threshold Paillier: **ada** (lit2 §3.3), tetapi hanya dari abstrak. Biaya DKG tanpa dealer dibanding CKG RLWE masih analisis.
13. (v5) Kebocoran slot 1..n−1 hilang dengan tata letak selaras: baru 3 ulangan pada satu pasang vektor (addendum T2 §1b); uji penuh di WP4.
14. (v5) Pagnin 2014 (CSA) dan karya tPSI (Ghosh–Simkin, Branco, Badrinarayanan): hanya pihak ketiga/abstrak (lit2 Bagian 4).
12. Deadline jalur IACR 2028–2029.

## Lampiran F — Temuan REV12 → tindakan

| Temuan | Tingkat | Putusan | Tindakan di v2 / alasan |
|---|---|---|---|
| REV12-T1 Padding positif dengan w_min/d salah; kendala r ≤ v−1 hilang | Kritis | **Diterima** | B.3 ditulis ulang: T = τ(u+v)/(1+τ), satu r*, syarat v ≥ τ·w_min. Ditambah titik buta utilitas dan kesetaraan "bisa diprobe ⇔ bisa ditemukan" (analisis baru); §3d #3 |
| REV12-T2 Urutan hibrida, CKG/kunci evaluasi, koalisi cloud+RS, F_SPQ kontradiktif, reaktif/leakage | Kritis | **Diterima** | §3c: urutan H1 MPC → H2 Enc2Share → H3 CKG + kunci evaluasi → H4 Enc(0); koalisi cloud + klinisi + ≤ M−1 RS; kolusi M RS di luar model; pemeriksaan F_SPQ hanya bila ditegakkan di MPC; reaktif; leakage indeks/RS/jumlah kueri |
| REV12-T3 HybridPETs di luar cakupan, jeda 1 hari, post-proceedings Okt | Kritis | **Diterima** | HybridPETs dihapus; preseden Crossref Workshops 22 Okt 2025 dicek sendiri |
| REV12-T4 Tanpa kontinjensi setelah 25 Mar; jadwal §5 vs D; AICT ≠ LNCS; hadir fisik | Mayor | **Diterima** | Satu garis waktu (§5 = Lampiran D); pohon kontinjensi tiga jalur; pertanyaan AICT dan biaya hadir di G-t |
| REV12-T5 AF vs carrier diploid; asimetri positif palsu; asumsi tersembunyi; abort D6 | Mayor | **Diterima** | B.2 (2AF − AF², PPV), daftar asumsi, Mode A vs B, group testing, D6 hanya frekuensi publik |
| REV12-T6 Faktor B·N, non-overflow, t MPC vs log2 q/n, masking seluruh R_t, malicious vs semi-honest | Mayor | **Diterima**, dengan catatan | §3c tabel kanal. Angka 218/16384 diberi label "dari review, belum di `experiments/results/`" karena aturan angka |
| REV12-T7 J1 30 Apr terlalu mepet; IEEE Access bukan major revision; G-g/G-k hilang | Mayor | **Diterima** | Target ≤ 31 Mar / 15 Apr; proses IEEE Access dikutip dari situs resmi; G-g ±18 Des, G-k ±22 Jan |
| REV12-T8 G-c vs data ClinVar; prasyarat WP2; utilitas TPR+FPR; WP-LIT2 | Mayor | **Diterima** | G-c tetap dibuka (fakta maks 5 SNV/gen dicek sendiri); prasyarat K1/K3/P4 di WP1b; TPR+FPR+ablation k; WP9 jadi gerbang di semua skenario |
| REV12-T9 ICCE-TW Xplore, CSF, AsiaCCS | Minor | **Sebagian** | ICCE-TW: dikutip sesuai koreksi koordinator ("submitted for possible inclusion", bersyarat), bukan "explicitly states" seperti di REV12. CSF dibaca langsung (13–17 Sep 2027 Tokyo). AsiaCCS ACM DL/APC dikutip sebagai "menurut REV12" (tidak dicek ulang) |
| REV12-T10 Notasi s→c, kerabat ≈50%, JPT L=4096, legenda gap, G-q/G-r, label SYNTHETIC, path lengkap | Minor | **Diterima** | Semua diperbaiki (B.3, B.1, Lampiran C/D, B.5; path lengkap) |

## Lampiran G — Temuan REV12b dan REV12c → tindakan

**REV12b (v2 → v3):**

| Temuan | Tingkat | Putusan | Tindakan di v3 / alasan |
|---|---|---|---|
| R1(1) Urutan cek biner harfiah gagal noise di t = 1032193, depth 1 | Kritis | **Diterima sebagai desain; angka belum fakta** | §3a "Desain cek biner" butir 2: urutan (r⊙q)⊙(q − m). Angka 0/10 vs 20/20 ditulis "menurut REV12b", karena belum ada di `experiments/results/`. Diuji di WP10/WP4 |
| R1(2) Slot tak terpakai (L = 4096, baris 2) sebagai dummy bebas tabrakan | Kritis | **Diterima** | Mask m_j memaksa slot j ≥ L = 0 dalam cek yang sama (soundness tetap 1/t). Alternatif REV12b (baris 1 saja) dicatat |
| R1(3) Cloud tidak boleh memilih r bila cloud + klinisi berkolusi | Kritis | **Diterima, dengan tambahan** | C1: RS pemegang kunci memilih r, atau cloud dengan asumsi eksplisit tidak berkolusi dengan klinisi. J1: koin publik komite. **Tambahan:** Fiat–Shamir H(⟦q⟧) rentan "penggilingan" offline (±t percobaan), jadi hanya aman dengan k·log2 t ≥ 128 |
| R1(4) Soundness 1/t tidak negligible | Kritis | **Diterima** | Kegagalan memakan budget dan dicatat, akun dikunci setelah f kegagalan, opsi k = 2 di C1, batas lolos ≤ B·t^−k |
| R2 IEEE Access hanya 1× resubmit; pemangkasan sebagai baseline | Mayor | **Diterima** | Dicek sendiri di `https://ieeeaccess.ieee.org/authors/stages-of-peer-review/` (kutipan di §7.2). Teks "ruang dua kali" dihapus; DP-SVT ke J2 dan N = 10.000 opsional menjadi baseline lingkup |
| R3 Hitung ulang \|q\| di HE aditif tidak aman; definisi baseline WP4b | Mayor | **Diterima** | Sel tabel §3b dikoreksi. Baseline utama = Paillier/OU dengan model kepercayaan identik C1; setting Pratapa & Essex = pembanding sekunder (τ tertanam di KeyGen) |
| R4 Q = B·N vs B(N+2); makna λ_s | Mayor | **Diterima** | Q = B(N+2) (atau B(N+1+k)) di Ringkasan, §3c, §4, Lampiran C/D; λ_s = target total, per pemanggilan 2^−(λ_s + log2 Q) |
| R5 Kualifikasi "bisa diprobe ⇔ bisa ditemukan" | Minor | **Diterima** | Ringkasan, §3d, K3, B.3: τ sama, K1 kuat, ruang dummy u + v − r* ≤ L. Kasus τ_klin > τ_min ditambahkan. Pengecekan v2 dicatat "tanpa batas L" |
| R6 G-i, G-l hilang; label T0–T5 vs WP | Minor | **Diterima** | Lampiran D: tabel pemetaan T0–T5 → WP (Q15), baris G-i dan G-l. Kode temuan REV12 diubah menjadi "REV12-Tn" |

**REV12c (v3 → v4):**

| Temuan | Tingkat | Putusan | Tindakan di v4 / alasan |
|---|---|---|---|
| C1 Pratapa & Essex: v3 menulis "penanya memegang kunci" dan "penanya hanya mendapat bit" | Mayor | **Diterima** (dicek koordinator) | §3b pembanding sekunder ditulis ulang. Rumah sakit mendekripsi nilai tersamar dan mendapat bit per rekam; pengguna dan rumah sakit sama-sama tahu rekam yang cocok. Alur kunci/enkripsi ditandai [PERLU VERIFIKASI — teks penuh §5.1]. Analisis penegakan kebijakan dibuat bersyarat pada alur itu |
| C2 Notasi Paillier campur; biaya k cek; simbol c bertabrakan | Minor | **Diterima** | Rumus WP4b notasi aditif + catatan mod N²; biaya = k × alur cek, O(1) terhadap N; simbol cek γ |
| C3 Sinkron gerbang dan ketergantungan WP | Minor | **Diterima** | G-l ditambahkan di §5 langkah 1 dan §7.1 #8; G-w: DP-SVT ke J2; WP4b butuh WP1b; WP5+WP6 butuh WP4a; WP10 dimajukan ke 3–11 Des |
| C4 Batas min(B, f)·t^−k; koin publik dari seed | Minor | **Diterima** | §3a: batas ketat ditambahkan; r = PRG(⊕ seed_m) dicatat untuk brief WP7a |
| C5 Path tanpa prefix folder | Minor | **Diterima** | Path relatif penuh di K8 dan ilustrasi WP1 (Lampiran B) |

## Lampiran H — Sumber baru v5 → tindakan

| Sumber | Temuan / koreksi | Tindakan di v5 (lokasi) |
|---|---|---|
| T2 `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` + REV13 `internal_review/reviews/review_T2_attack_algebra_v1_2026-11-27.md` | k = 2 tidak cukup untuk 2^−40; k = 3 memberi ≤ 2^−40 di kedua t | §3a tabel + butir 4; Lampiran D WP4 (k = 3) |
| T2 + REV13 | Fiat–Shamir k = 8 (t = 65537) / k = 7 (t = 1032193), r_i = H(⟦q⟧, i) | §3a butir 3 |
| T2 | τ_min ketat (> 1/w_min, w_min ≥ 2); hanya memblokir c ≤ 1; contoh group testing | Ringkasan 3; §3a tabel; §3d butir 2; B.2 |
| T2 | Rumus tertutup r_min; lemma c* | Ringkasan 3; §3d butir 3; B.3 |
| T2 | Urutan harfiah 0–1/20 vs (r⊙q)⊙(q − m) 20/20; slot tak terpakai 20/20 | §3a butir 2 (label "menurut REV12b" diganti path T2); Lampiran E #5 ditutup |
| T2 | Mode A positif palsu 12/2000; Guard 2 t = 65537 memaksa τ ≥ 1/66 | §3d butir 5; B.1 |
| Addendum `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md` | Siaran offline ⟦\|x_i\|⟧ default; both_rows = (L == 8192) seragam; −a\|q\| sebagai kontrol negatif | §3a "Tata letak ⟦Z⟧"; tabel \|q\|; Lampiran D WP4 |
| Addendum | "Tanpa masking" hanya C1; J1 masking wajib | §3a; §3c baris Slot |
| Addendum | Daftar wajib T4 (OMP_NUM_THREADS=1, SetLength(N), exit code, randrange(t)) | Lampiran D WP4; §3b (berlaku juga WP4b) |
| Addendum | Toleransi v (lebar 1 + 1/τ); model toggle; r tersembunyi bermakna hanya bila pemilih r ≠ pemegang kunci | B.3; §3a butir 3 C1 |
| T0 `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` + REV14 `internal_review/reviews/review_T0_lit2_v1_2026-11-27.md` | 7 komponen sudah terbit (cek biner, hitung ulang \|q\|, offset, probe pasca-hit, dua sisi terenkripsi, BFV vs AHE, trade-off) | §1 daftar tambahan; §3d header; §3e-A; §7.2 |
| T0 + REV14 M4, #16 | Pratapa & Essex: RS keygen + enkripsi DB offline, pengguna menghitung; Tabel 5 = rentang nilai | §3b kolom header, baris uji ambang, pembanding sekunder |
| T0 §3.3 | Threshold Paillier ada (abstrak); DKG OU-QR tidak ditemukan | §3b baris multi-RS; Lampiran E #11 |
| T0 + REV14 | Kandidat sisa sempit; frasa "pertama" dilarang | §3e-B, §3e-C, rekomendasi; G-z (§7.1 #10, Lampiran D); K10 |
