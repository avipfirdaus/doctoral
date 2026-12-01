# Usulan tambahan CLAUDE.md §7 (2026-11-25 + 2026-11-27), v1

Disusun koordinator. **Belum disimpan ke CLAUDE.md.** Disimpan hanya setelah @avip menyetujui (CLAUDE.md §6.2).
Hanya menambah baris baru di bawah §7; tidak ada isi lama yang dihapus atau ditulis ulang.

Catatan: teks usulan 2026-11-25 yang dulu ditampilkan di chat tidak bisa diambil lagi setelah konteks diringkas.
Bagian 2026-11-25 di bawah ini disusun ulang dari koreksi bertanggal 2026-11-25 yang sudah ada di CLAUDE.md §3–§4
(baris-baris itu sudah tercatat di tempatnya; di §7 cukup ringkasan log).

---

### 2026-11-25
- **OFHE1 v2 (SYNTHETIC, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`):** OpenFHE 1.6.1 tidak punya
  `EvalRotateRows`; penjumlahan slot memakai `EvalRotate(+2^k, k = 0..11)` + `EvalAutomorphism(16383)` untuk L = 8192.
  Slot 1..n−1 dari ⟦Z_i⟧ memuat (a+b)⟨q,x_i⟩; masking ×e₀ gagal pada t = 1032193, depth 1, log2 q = 120.
- **Audit sitasi WP3** (`internal_review/reviews/citation_audit_v1_2026-11-25.md`): DOI Sav 2022 dikoreksi ke *Patterns*
  (10.1016/j.patter.2022.100487); daftar penulis FAMHE/Geva dikoreksi; anchor tambahan §4 #10 ditambahkan.
- **Q25/LIT1 PRISM** (`literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md`): PRISM tidak melakukan spike-in ClinVar;
  kode publik commit `f67470a` = kunci aditif N-of-N, keluaran plaintext; deskripsi ADD-IN de novo vs resesif/dominan.
- **VCF = v5b** dikoreksi di §3B. Carrier = alel minor pada tier.
- **SYNC2/SYNC3:** dokumen kanonik (MASTER, SLR, Roadmap, MODUL, README) disinkronkan oleh Antigravity dan direview Claude (REV10).

### 2026-11-27
- **Fokus ulang ke security (Q26–Q28):** atas masukan asisten Sensei, genomic similarity search = objek; kontribusi dominan =
  security (model ancaman, bukti, serangan, pertahanan, biaya keamanan). Usulan mencakup 3 tahun.
- **Definisi published (Q29):** = muncul di IEEE Xplore / Springer LNCS / Scopus, bukan saat presentasi.
- **Target waktu:** C1 disubmit dan sebisa mungkin diterima di semester 1 (notifikasi ≤ akhir Mar 2027); J1 di semester 2
  (submit ≤ 31 Mar, maks 15 Apr 2027). IEEE Access hanya Accept/Reject dan resubmit hanya sekali; DP-SVT dipindah ke J2.
- **Q30 (C1):** C1 = desain sistem + komparasi (BFV depth 1 vs HE aditif Paillier/OU), tanpa MP-SPDZ; serangan probe 1 bit
  hanya motivasi. Kebijakan kueri: |q| dihitung ulang server, w_min ≤ |q| ≤ w_max, τ_min (a·w_min > b), Query Budget B,
  asumsi autentikasi/anti-sybil.
- **T2/WP10 (SYNTHETIC, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/` + addendum, REV13):**
  - Cek biner γ = Σ_j (r_j q_j)(q_j − m_j) dengan urutan (r⊙q)⊙(q−m) = 20/20; urutan literal 0–1/20 pada t = 1032193, depth 1, log2 q = 120.
  - k = 3 cek untuk ≤ 2^−40 (k = 2 hanya 2^−39,95); Fiat–Shamir k = 8 (t = 65537) / k = 7 (t = 1032193).
  - τ_min > 1/w_min ketat (w_min ≥ 2) hanya memblokir kueri dengan irisan c ≤ 1; tidak menahan group testing c ≥ 2 atau padding positif.
  - r_min = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1, layak bila v ≥ τ·w_min.
- **Tata letak C1:** siaran offline ⟦|x_i|⟧ sebagai default (rotasi per pasien menambah ±67–69% waktu evaluasi);
  `both_rows = (L == 8192)` seragam untuk ketiga suku Z, dengan −a|q| sebagai kontrol negatif; "tanpa masking" hanya untuk C1
  (J1 tetap wajib masking sebelum Enc2Share); benchmark WP4 wajib `OMP_NUM_THREADS=1`.
- **T0/WP9 (`literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`, REV14 + REV14b): JANGAN klaim baru:**
  - Cek biner acak tanpa ZK di BFV (EdalatNejad et al., PoPETs 2023, doi:10.56553/popets-2023-0091, §6.3/Alg. 4).
  - Server menghitung ulang |q| (Shimizu et al., BMC Bioinformatics 2015, doi:10.1186/1471-2105-16-S18-S6, Alg. 1 5b; EdalatNejad Alg. 5).
  - Offset Tversky/Jaccard tanpa pembagian (Shimizu Def. 1).
  - Serangan probe setelah kueri "hit" (Shimizu Thm S1; Pagnin 2014) dan probe berpadding (Edge & Coop 2020; Ney).
  - Kueri dan DB sama-sama terenkripsi HE di cloud (SQUiD 2024 Fig. 4D; Kim & Lauter 2015). Non-HE: Zhu 2022 (Bloom), Gong 2025 (SSE).
  - Perbandingan BFV vs HE aditif (EdalatNejad Fig. 8; Titus 2018 — parameter SEAL tidak dilaporkan).
  - Trade-off privasi–utilitas (Venkatesaramani 2023; Shimizu Fig. 3).
  - DOI di atas dicek Crossref oleh koordinator dan REV14; belum masuk §4 (perlu persetujuan terpisah).
- **Pratapa & Essex 2024:** RS membangkitkan kunci dan mengenkripsi DB offline, pengguna yang menghitung, RS mendapat bit;
  Tabel 5 membatasi rentang nilai fungsi (bukan jumlah lokus); untuk Jaccard yang menentukan ≈ (a+b)·w_max.
- **Baseline WP4b:** Paillier 3072-bit dengan klinisi memegang kunci (pola Shimizu/Titus/Ruan). Di C1 BFV, kerahasiaan q terhadap
  RS bergantung pada non-kolusi cloud–RS, dan RS pemegang kunci belajar c_i = ⟨q,x_i⟩ untuk semua i [ANALISIS].
- **ICCE-TW 2023–2026:** konferensi Juli; DOI Crossref dibuat 43–101 hari sesudahnya; perkiraan 2027 ≈ 15 Jul – 11 Sep
  (proksi, bukan tanggal Xplore).
- **Usulan aktif:** `research_management/reports/security_refocus_proposal_v6_2026-11-27.md` (v1–v5 di `_archive/`).
  Gerbang baru G-s..G-z; G-z = posisi kebaruan C1 (opsi 1/2/3) dan apakah WP4b dikerjakan untuk C1.
- **Pemetaan WP:** T0 → WP9, T1 → WP1b, T2 → WP10, T3 → WP4a, T4 → WP4, T4b → WP4b, T5 → WP5/6, WP-SEC1 → WP7a.
- **Koreksi:** PMC5558784 di `research_management/reports/slr_expansion_v2_2026-11-25.md` baris 41 salah (bukan Wan 2017);
  diperbaiki di revisi SLR berikutnya.
- **Belum selesai:** keputusan G-z / jalur C1 / G-a, G-b, G-d; izin pustaka Paillier; revisi kanonik §3C (klinisi tidak lagi
  mengirim ⟦|q|⟧) menunggu G-x; tanggal batas hitung lulus dari Sensei; commit semua berkas 2026-11-25 dan 2026-11-27.
