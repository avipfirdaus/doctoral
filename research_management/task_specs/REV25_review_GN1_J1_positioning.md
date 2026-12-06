# REV25 — Review independen ringkasan posisi J1 untuk Sensei (G-n), 2026-12-06

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`), read-only. Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** `research_management/reports/J1_positioning_for_Sensei_v1_2026-12-06.md` (brief: `research_management/task_specs/GN1_J1_positioning_for_Sensei.md`).
**Keluaran:** satu berkas baru `internal_review/reviews/review_J1_positioning_Sensei_v1_2026-12-06.md`. Jangan ubah berkas lain. Tidak commit/push.

## Periksa
1. **Kebenaran fakta tentang paper pembanding**, buka sendiri sumbernya bila bisa: Zhou dkk. 2026 (doi:10.1093/bioinformatics/btag081, PMC13157224 + suplemen),
   MedCo 2019 (doi:10.1109/TCBB.2018.2854776), PatDiscover 2025 (doi:10.1109/ACSACW69556.2025.00022; termasuk sel "Jaringan": LAN atau WAN?).
   Cocokkan setiap sel tabel perbandingan.
2. **Pembeda J1** konsisten dengan `CLAUDE.md` §4 #10 (catatan Zhou 2026), §7 2026-12-04 (N1, N3) dan
   `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` §3a–§3c; tidak ada klaim "pertama"/kebaruan berlebihan; fakta vs analisis vs usulan dibedakan.
3. **Disiplin sumber:** angka hanya dari `experiments/results/` (cek path dan nilainya); sitasi dari CLAUDE.md §4 atau [PERLU VERIFIKASI]; DOI tidak karangan.
4. **Aturan dokumen untuk Sensei:** sudut pandang @avip; tanpa nama alat/agen/AI, nomor REV/PATCH, atau pembahasan venue. Ringkasan bahasa Inggris akurat terhadap isi Indonesia.
5. **Kegunaan:** apakah 3 pertanyaan untuk Sensei jelas dan bisa dijawab; apakah risiko (jadwal ≤ Mar 2027, protokol J1 belum diimplementasikan) jujur.

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis / mayor / minor), lokasi (baris), bukti (URL + tanggal akses), usulan perbaikan.
