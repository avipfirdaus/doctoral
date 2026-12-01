# Brief REV2 — Codex: Review independen playbook koordinator riset

> Pemilik riset: `@avip`. Dibuat 2026-11-24 oleh koordinator (sesi Ghostex `S0h:P55ww:G734p`).
> Codex = reviewer read-only. Playbook ditulis oleh Claude, jadi review harus oleh agen lain (Codex).

## Yang direview (jangan diubah)
1. `research_management/COORDINATOR_PLAYBOOK.md` (v1, 2026-11-24) — playbook riset untuk koordinator Ghostex.
2. `research_management/COORDINATOR_OVERRIDES.md` — teks playbook overrides Ghostex yang menunjuk ke berkas no. 1.

## Dibandingkan terhadap
- `CLAUDE.md` (terutama §2, §5 Folder/Who Writes Where/Naming, §6 Instruksi Tetap, §7 log keputusan s.d. 2026-11-24).
- `AGENTS.md` dan `.agents/rules/project-context.md`.
- `research_management/WORKPLAN.md` (WP1–WP8, 3 gerbang persetujuan lama).
- `research_management/STATUS.md` (baru disinkronkan koordinator 2026-11-24).
- Playbook Ghostex untuk koordinator: `~/.claude/skills/ghostex-orchestrator/SKILL.md`
  (atau keluaran `ghostex coordinator playbook --default`).

## Satu-satunya berkas yang boleh ditulis
`internal_review/reviews/review_coordinator_playbook_v1_2026-11-24.md` (Bahasa Indonesia).
Tidak mengubah berkas lain, tidak commit/push, tidak menjalankan skrip eksperimen.

## Catatan lingkungan
- Sandbox Codex di Linux rusak (`bwrap: loopback: Failed RTM_NEWADDR`); perintah butuh izin escalated. Minta izin
  per perintah seperlunya (cukup `cat`/`sed -n`/`grep`/`diff` dan satu kali menulis berkas keluaran).
- Fakta dari koordinator: `ghostex coordinator playbook --set-overrides --body-file research_management/COORDINATOR_OVERRIDES.md`
  **ditolak** dari sesi koordinator ("A session can only manage its own threads and its own coordinator").
  Overrides Ghostex berlaku global untuk semua koordinator, jadi harus dipasang @avip lewat UI. Nilai dampaknya pada playbook §2/§8.

## Pertanyaan review (verdict per butir: SETUJU / SEBAGIAN / TIDAK + alasan + lokasi file:baris)
A. **Konsistensi:** apakah peran, path, nama berkas, status fase (§6) dan gerbang (§7) di playbook cocok dengan CLAUDE.md §5–§7,
   AGENTS.md, WORKPLAN.md dan STATUS.md? Daftar setiap selisih (path yang tidak ada, status yang berbeda, nama WP yang bentrok).
B. **Aturan yang bertentangan:** precedence (Ghostex playbook < playbook riset < CLAUDE.md < @avip), commit (Ghostex menyuruh koordinator
   commit sendiri; riset melarang), resolve thread sebelum commit, bahasa, penulisan CLAUDE.md, siapa boleh menulis ke mana.
   Apakah ada celah di mana dua aturan sama-sama berlaku dan memberi perintah berbeda?
C. **Peran agen (§5):** apakah tabel roster sesuai CLAUDE.md §5C/§6.4 (Claude = kode/pptx/gambar, Antigravity = root .md + papers/,
   Codex = review saja)? Apakah Gemini/Claude cloud perlu entri di CLAUDE.md? Apakah aturan review silang menjamin tidak ada agen
   mereview kerjanya sendiri (termasuk koordinator Claude memverifikasi hasil thread Claude)?
D. **Gerbang yang hilang:** keputusan terbuka di CLAUDE.md §7 (mis. jalur perbandingan/t untuk J1, waktu LR3, IACR, ukuran kasus/split,
   jumlah 20 SNP P/LP yang tersedia, revisi brief WP1–WP8, naskah dengan path lama) yang belum ada di §7 playbook. Usulkan kode G-j dst.
E. **Kelayakan operasional:** aturan beban (3 Claude / 1 Codex / 1 Antigravity), jadwal mundur ke 29 Jan 2027, protokol pembaruan §10,
   langkah per putaran §8. Apa yang tidak realistis atau ambigu?
F. **Overrides:** apakah teks COORDINATOR_OVERRIDES.md jelas, aman untuk koordinator proyek lain ("ignore"), dan cukup untuk memaksa
   playbook riset dibaca setelah compact?

## Format keluaran
1. Ringkasan 5–8 kalimat: apakah playbook siap dipakai.
2. Temuan diurutkan dari paling parah (KRITIS / PENTING / MINOR). Tiap temuan: lokasi (file:baris), masalah, bukti (kutip baris), saran perbaikan konkret.
3. Daftar gerbang baru yang diusulkan (kode, keputusan, memblokir apa).
4. Usulan teks pengganti untuk bagian yang perlu diubah (diff-style bila singkat).

## Aturan
- Independen: jangan menerima klaim playbook tanpa cek ke berkas sumber. Jangan mengarang path atau keputusan.
- Selesai bila berkas keluaran ada; laporan akhir berisi path keluaran dan 3–5 temuan teratas.
