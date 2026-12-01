# Brief REV1 — Codex: Review independen LR1 + LR2 (validasi novelty C1/J1)

> Pemilik riset: `@avip`. Dibuat 2026-11-15. Sesi Codex mandiri (bukan koordinator). Codex = reviewer read-only.

## Yang direview (jangan diubah)
1. LR2 (Claude): `experiments/results/gap_analysis_C1_J1_v1_2026-11-10.md` + folder `..._sources/` (5 catatan).
2. LR1 (Antigravity): `research_management/reports/slr_expansion_v1_2026-11-10.md`.
3. Pendukung: `experiments/results/novelty_validation_v1_2026-11-10.md`.
Konteks kanonik: `CLAUDE.md` (§2–§4), `MASTER_RESEARCH_PLAN.md` §1 dan §3, `SLR_Research_Gap_Analysis.md` §4.

## Satu-satunya berkas yang boleh ditulis
`internal_review/reviews/review_LR1_LR2_novelty_v1_2026-11-15.md` (Bahasa Indonesia). Tidak mengubah berkas lain, tidak commit/push.

## Pertanyaan review (jawab per butir, beri verdict: SETUJU / SEBAGIAN / TIDAK + alasan)
A. **Ketepatan sitasi (prioritas tertinggi).** Untuk setiap sumber yang menopang kesimpulan utama, cek metadata dan klaim isi
   di sumber primer bila bisa diakses (Crossref, arXiv, ePrint, PMC, PDF penerbit open access):
   Essex IEEE TIFS 2019 (10.1109/TIFS.2019.2903651); paten US 11,750,364 B2; Salem PoPETs 2019 (10.2478/popets-2019-0004);
   Mouchet PoPETs 2021 §4.7 Enc2Share (10.2478/popets-2021-0071); Woods JMIR Bioinform Biotech 2023 (10.2196/44700, angka 0,36 s / 2,16 s);
   Ghai HE-PPJoin arXiv:2208.07999 (apakah uji ambang dievaluasi homomorfik atau setelah dekripsi?); Mahdi JBHI 2019 (10.1109/JBHI.2018.2881086);
   Raisaro JAMIA 2017; Scooby/HEDS SCN 2022; Son IEEE Access 2025 (10.1109/ACCESS.2025.3648455); Cheon ePrint 2024/127; Checri CRYPTO 2024.
   Tandai setiap sitasi: TERVERIFIKASI / METADATA SAJA / SALAH / TIDAK DAPAT DIAKSES. Jangan menebak; yang tak bisa dibuka → [PERLU VERIFIKASI].
B. **Kesimpulan "tidak boleh diklaim baru"** (Z_i, rilis 1 bit, Jaccard privat SNP, Enc2Share, benchmark MHE vs MP-SPDZ, Query Budget): apakah
   didukung bukti, terlalu keras, atau terlalu lunak?
C. **Novelty yang dianggap bertahan:** C1 = ROC/AUC Jaccard vs Hamming/SMC/cosine pada 1000G Chr22 varian langka + ClinVar k=20, kalibrasi τ,
   Guard 1/2; J1 = komposisi 3-of-3 → 1 skalar ⟦Z_i⟧ → Enc2Share → bit MP-SPDZ (Mode A/B), benchmark vs Jaccard-MPC penuh, kebocoran LD.
   Cari prior art yang LR1/LR2 lewatkan dan yang sudah melakukan salah satunya. Apakah C1 cukup untuk konferensi IEEE 2 halaman?
D. **Klaim teknis:** (1) koreksi "inflasi 0-0" → bias ukuran (Hamming biner = |q|+|x_i|−2⟨q,x_i⟩); (2) t = 1032193 terlalu kecil untuk
   perbandingan prime-field MP-SPDZ (cek dokumentasi/kode MP-SPDZ: syarat bit-length + parameter statistik); (3) relevansi IND-CPA-D untuk
   threshold BFV + noise flooding; (4) kritik Teorema 1 (counting bound; serangan Mode A satu kueri q = x_target, Mode B satu lokus q = e_j);
   (5) Step 5 seharusnya Enc2Share, bukan PCKS.
E. **Konsistensi LR1 vs LR2:** daftar kontradiksi, angka/DOI berbeda, entri rusak (mis. nama penulis entri 21 LR1).
F. **Usulan U1–U11 (LR2 §4) dan LR1 §6:** mana yang layak diterapkan, mana yang ditolak/diubah.

## Format keluaran
1. Ringkasan 5–8 kalimat: apakah positioning C1/J1 baru bisa dipakai.
2. Tabel verifikasi sitasi (A).
3. Temuan per butir B–F, diurutkan dari paling parah. Tiap temuan: lokasi (file:baris), masalah, bukti, saran.
4. Daftar prior art baru yang ditemukan Codex (DOI + label baca).
5. Daftar tindakan yang wajib sebelum C1 disubmit (29 Jan 2027).

## Aturan
- Independen: jangan menerima klaim LR1/LR2 tanpa cek. Tidak mengarang angka/DOI. Read-only selain berkas keluaran.
- Selesai bila berkas keluaran ada.
