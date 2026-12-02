# REV19 — Review independen deck + panduan Progress Report 3, 2026-12-01

**Agen:** thread review Antigravity, read-only. Penulis = thread Claude lain; Anda bukan penulisnya.
**Konteks:** rapat @avip dengan Sensei besok 2026-12-02 pukul 12.00 JST. Deck tanpa pembahasan venue (permintaan @avip).
**Yang direview:**
- `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` (26 halaman; generator `presentations/generators/build_progress_report_3.js`)
- `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md` (naskah per slide)
- `presentations/notes/Penjelasan_Progress_Report_3_v1_2026-12-01.md` (panduan bahasa mudah untuk @avip)
Fokus utama: slide 12 (Paillier), 15–16 (WP1b, status), 17–18 (yang kurang, rencana), 19–20 (Stage 1→2 dan rencana kontribusi). Slide lain cek sekilas.

**Periksa:**
1. Setiap angka cocok dengan sumbernya di `experiments/results/` (WP1b: `experiments/results/wp1b_carrier_REAL_2026-12-01/`; Paillier:
   `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/`; BFV: `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`)
   dan label REAL/SYNTHETIC benar. Status review cocok dengan `internal_review/reviews/` (REV16b, REV17, REV18).
2. Klaim kebaruan: tidak ada yang bertentangan dengan daftar "jangan klaim" di CLAUDE.md §7 (2026-11-12, 2026-11-27) dan
   `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`. Slide 20: apakah kolom "already known" jujur dan lengkap.
3. Kebenaran teknis slide 19 (CKG 3-of-3, Enc2Share + flooding, IND-CPA^D, MPC 1 perbandingan, Mode A/B) terhadap CLAUDE.md §3C–§3D dan
   `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3c.
4. Sitasi hanya dari CLAUDE.md §4 / lit2 v2 (DOI dicek); tidak ada DOI karangan. Venue tidak disebut.
5. Panduan: analogi dan jawaban siap pakai tidak menyesatkan atau overclaim; konsisten dengan deck.
6. Tampilan (render PDF bila bisa: `soffice --headless --convert-to pdf` ke scratchpad Anda): teks terpotong/tumpang tindih.

**Keluaran:** satu berkas baru `internal_review/reviews/review_PR3_deck_v1_2026-12-01.md`. Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK),
temuan bernomor (kritis/mayor/minor) dengan slide/baris, bukti, dan usulan perbaikan. Jangan ubah berkas lain. Tidak commit/push.
