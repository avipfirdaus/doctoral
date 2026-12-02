# PR3b — Panduan bahasa mudah untuk @avip sebelum rapat Sensei (13.00 JST hari ini), 2026-12-01

**Agen:** thread Claude. **Tenggat keras: selesai paling lambat 12.15 JST.** Tulis cepat, ringkas, jelas.
**Tujuan:** @avip harus paham dan bisa menjelaskan dengan kata-katanya sendiri isi Progress Report 3 (deck sedang dibuat paralel oleh thread lain,
brief `research_management/task_specs/PR3_progress_report_security_refocus.md` — baca alur ceritanya, ikuti urutannya). Venue TIDAK dibahas.

## Keluaran
`presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md` — bahasa Indonesia sehari-hari, analogi sederhana, tanpa rumus berat
(boleh 1–2 rumus inti dengan arti tiap simbol). Panjang ±4–6 halaman. Struktur:
1. **Ringkasan 1 menit** (5–7 kalimat yang bisa @avip ucapkan langsung ke Sensei).
2. Per bagian alur (dari mana → masalah & ancaman → pendekatan → kontribusi jujur → hasil sementara → yang kurang → rencana):
   "intinya apa", "contoh/analogi", "angka penting (dengan label REAL/SYNTHETIC)", "kalau ditanya Sensei, jawab…".
3. **Istilah kunci** (glosarium 1 baris): BFV, depth 1, slot/SIMD, Jaccard, Z_i, |q|, c_i, w_min, τ_min, budget B, probe attack,
   group testing, single-key vs multi-RS, Enc2Share, noise flooding, Paillier, re-randomisasi, MAF terlipat, carrier alel minor, spike-in.
4. **Perkiraan 10 pertanyaan Sensei + jawaban singkat**, termasuk yang sulit: "apa yang baru dari karya Anda?" (jawab jujur: komponen
   sudah ada — Shimizu 2015, EdalatNejad 2023, SQUiD 2024; kontribusi = desain gabungan + analisis (w_min, τ_min) pada varian langka nyata
   + temuan implementasi + evaluasi), "kenapa single-key bocor?" (c_i dan |q| ke rumah sakit pemegang kunci → diselesaikan J1),
   "kenapa tidak MPC saja?", "kenapa data 1000G, bukan data klinis?".
5. **Hal yang jangan diucapkan** (klaim berlebihan: "pertama", "aman sepenuhnya", angka pilot sebagai hasil, "threshold disepakati rumah sakit").

## Sumber (baca seperlunya, jangan semuanya)
- `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (Ringkasan, §1, §3a, §3b, §3e).
- `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` (§5.1, §5.3).
- Hasil: `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md`, `gm_feasibility_REAL.md`;
  `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/`; `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`;
  review kebocoran `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`, `review_REFOCUS1_v7_recheck_v1_2026-12-01.md`.
- Bila deck `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` sudah ada saat Anda selesai, tambahkan bagian akhir
  "Peta slide → bagian panduan" (nomor slide + 1 kalimat). Kalau belum ada, lewati.

## Aturan
Angka hanya dari path di atas, dengan label REAL/SYNTHETIC. Jangan ubah berkas lain. Tidak commit. Laporkan path + ringkasan 1 menit di laporan.
