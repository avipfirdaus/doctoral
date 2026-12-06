# GN1 — Ringkasan 1 halaman posisi J1 untuk Sensei (G-n), 2026-12-06

**Agen:** thread Claude. **Reviewer berikutnya:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip (2026-12-06):** "Ya, bawa ke Sensei" — posisi J1 dibahas ulang setelah ditemukan Zhou dkk. 2026 dan MedCo 2019.

## Baca dulu (sumber kebenaran; rujuk, jangan salin panjang)
- `CLAUDE.md` §2 (J1), §3C–§3D, §4 #10 (MedCo 2019, Zhou 2026, PatDiscover, Shimizu, EdalatNejad), §7 2026-12-01, 2026-12-02, 2026-12-04, 2026-12-06.
- `literature/notes/same_case_search_v2_2026-12-04.md` (§3a, baris pembeda J1), `internal_review/reviews/review_LIT3_same_case_v1_recheck_2026-12-04.md` (N1, N3).
- `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (§3a–§3c: F_SPQ, koalisi, σ_flood untuk Q = B(N+1+k), kebijakan kueri di MPC).
- Hasil WP4a v2 bila relevan: `experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/` (plafon TPR ≈ 0,83 → argumen Jaccard tingkat gen di J1).

## Isi (≤ 1 halaman A4 inti; lampiran tabel boleh)
1. Apa yang berubah: Zhou 2026 (MHE OpenFHE + MP-SPDZ + HE2MPC, bandingkan MPC murni) dan MedCo 2019 (kunci kolektif, DP, anggaran per investigator)
   menutup klaim "arsitektur hibrida pertama" dan "anggaran privasi per peneliti pertama". Jangan pernah tulis "pertama".
2. Pembeda J1 yang tersisa (N1 REV23b): fungsi ambang 1 bit per pasien atas varian langka; pilar security formal (fungsionalitas ideal, bukti simulasi
   koalisi cloud + klinisi + ≤ M−1 RS, σ_flood untuk Q = B(N+1+k), kebijakan kueri ditegakkan di MPC); analisis kebocoran kueri berulang/LD; benchmark LAN + WAN
   vs MPC murni; (opsional) Jaccard tingkat gen. Sebut kontras ke cloud/kolusi vs MedCo F2 (N3).
3. Tabel kecil: J1 vs Zhou 2026 vs MedCo 2019 vs PatDiscover 2025 (fungsi, kunci, keluaran, model ancaman/bukti, jaringan).
4. Risiko dan syarat: pembeda hanya sah bila semua pilar benar-benar ada di naskah; beban kerja vs jadwal J1 (submit ≤ Mar 2027).
5. 2–3 pertanyaan untuk Sensei (mis. apakah pilar security cukup sebagai kontribusi J1 di lab infosec; prioritas WAN vs bukti formal).

## Aturan
- Bahasa: **Bahasa Indonesia** (versi utama) + **ringkasan bahasa Inggris** ±150 kata di akhir untuk Sensei.
- Ditulis dari sudut pandang @avip: tanpa nama alat/agen/AI, tanpa nomor REV/PATCH, tanpa pembahasan venue. Kode C1/J1 boleh (dokumen kerja, bukan deck).
- Sitasi hanya dari CLAUDE.md §4 atau [PERLU VERIFIKASI]; angka hanya dari `experiments/results/`. Fakta vs analisis vs usulan dibedakan.
- Keluaran: satu berkas baru `research_management/reports/J1_positioning_for_Sensei_v1_2026-12-06.md`. Jangan ubah berkas lain. Tidak commit/push.

## Laporan
Path; ringkasan 5 baris; daftar [PERLU VERIFIKASI].
