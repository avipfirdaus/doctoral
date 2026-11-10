# WP3b — Audit konsistensi lintas dokumen (Antigravity) — LAPORAN SAJA
Repo: /home/vipkas/Documents/doctoral (clone Linux; clone Windows di C:\Users\ubvip\Documents\1 okadai\doctoral terpisah, sinkron via git). Ikuti AGENTS.md dan .agents/rules/project-context.md.

Bandingkan setiap berkas berikut terhadap CLAUDE.md (notasi §3, roadmap §2, sitasi §4):
- MASTER_RESEARCH_PLAN_FOR_CLAUDE.md, SLR_Research_Gap_Analysis.md, SLR_dan_Roadmap_PhD_3Tahun.md,
  MODUL_BELAJAR_FROM_SCRATCH.md, README.md, presentations/notes/*.md
- feynman/papers/genomic-similar-patient-fhe.md dan feynman/outputs/*.md (draf lama memakai Hamming similarity)
- teks di presentations/**/*.pptx (ekstrak dengan python-pptx) dan label di figures/*.svg
- .claude/skills/ vs .agents/skills/ (harus identik)

Cari: notasi berbeda, angka yang tidak cocok (t, L, N tier, persentase entropi, tanggal CFP), Hamming vs Jaccard,
klaim novelty yang bertentangan dengan catatan Pratapa & Essex (1-bit release bukan novel), path Windows vs Linux,
frasa "threshold agreed by hospitals".

JANGAN mengedit berkas apa pun (masalah di .pptx/gambar dicatat untuk diperbaiki Claude). Keluaran: orchestration/reports/antigravity_consistency_<tanggal>.md
berupa tabel: berkas:baris | masalah | nilai kanonik (CLAUDE.md) | usulan perbaikan | prioritas.
