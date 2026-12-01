# PR2b — Lanjutan deck PR2: proses similarity search (plaintext → terenkripsi)

**Diminta @avip 2026-11-18.** Jangan commit/push/kirim.

## Output
- Deck baru: `presentations/progress_report/Progress_Report_2_v2_<YYYY-MM-DD>.pptx` = 12 slide v1 (WP1) + bagian baru
  "Next: similarity search process" (sekitar 6–8 slide), disisipkan SEBELUM lampiran screenshot.
  v1 dipindah ke `_archive/presentations/progress_report/` (git mv bila ter-track, kalau tidak mv biasa). Bump konstanta OUT di
  `presentations/generators/build_progress_report_2_wp1.js` (jangan buat generator paralel).
- Naskah: `presentations/notes/Naskah_Progress_Report_2_v2_<YYYY-MM-DD>.md` (v1 diarsipkan sama seperti deck).

## Sumber isi (satu-satunya)
`presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md`. Pakai angka di sana apa adanya.
Tabel ilustrasi (Bagian 4) dan contoh Z (Bagian 6) WAJIB diberi label "Illustration (hand calculation), not a result".

## Slide yang disarankan
1. Roadmap: WP1 (done) → panel L + spike-in → WP4a plaintext → WP4 BFV → J1 MPC
2. Spike-in = "exam questions" (k=20 ClinVar loci, penetrance 70–100%, labels case–case / case–control; panel L must reserve slots)
3. Metrics from ⟨q,x⟩, |q|, |x| (Jaccard, Hamming, cosine, gene-level Jaccard)
4. Illustration table: Jaccard separates, Hamming size bias (x_C 202 < x_A 256)
5. Choosing τ: calibration/test split, ROC + PR, τ = a/b small denominator, report sensitivity/FPR/PPV + bootstrap, stratify
6. Division-free Z (τ=1/20 example) + Guards 1/2 with WP1 numbers (empty: ALL 0–26 @4096, 0–2 @8192; max 238 < 500); not claimed as novel
7. Encrypted C1 run: depth 1, equivalence check (0 mismatches), cost; C1 single-key → no privacy claim; J1 adds 1-bit via Enc2Share + MPC
8. Decisions needed (5 items from Bagian 9)

## Aturan
Bahasa dan tema sama dengan v1. Render semua slide dan cek overflow/overlap. Jangan ubah CLAUDE.md; usulkan baris §7.
Laporkan path file dan daftar slide.

## Revisi 2026-11-18 (tambahan @avip)
Sumber isi sekarang **v2** (`Penjelasan_Similarity_Search_v2_2026-11-18.md`; v1 sudah diarsipkan). Tambahkan **Bagian 1A**
sebagai 2–3 slide tepat setelah slide roadmap:
- 1A-a/b: alur klinis (MME: gen kandidat + HPO → cocok gen → urut kemiripan gejala → dokter saling menghubungi) vs alur riset ini (vektor varian → Jaccard terenkripsi → 1 bit). Diagram dua alur berdampingan.
- 1A-c: tabel perbandingan (masukan, satuan pencocokan, fenotipe, keluaran, privasi, tujuan).
- 1A-d/e: alasan berbeda + 5 jembatan (Jaccard tingkat gen = operasi yang sama; S1 vs S2; HPO berbobot Tahun 2–3; 1 bit = saringan pertama sebelum kontak klinis; nilai tambah privasi).
Nama alat/jaringan klinis diberi catatan kecil "[to be verified]". Naskah v2 juga mencakup bagian ini.
