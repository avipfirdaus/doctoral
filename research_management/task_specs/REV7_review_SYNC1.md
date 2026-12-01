# Brief REV7 — Claude (reviewer): Review independen hasil SYNC1 (sinkron dokumen kanonik oleh Antigravity)

> Dibuat 2026-11-25 oleh koordinator. Penulis: Antigravity (thread `G1b1z`). Kamu reviewer **read-only** (WORKPLAN v2 §3: naskah/dokumen Antigravity
> direview thread Claude baru). Jangan mengedit berkas yang direview. Tanpa commit.

## Yang direview
`git diff -- AGENTS.md .agents/rules/project-context.md .claude/skills .agents/skills README.md MASTER_RESEARCH_PLAN.md SLR_Research_Gap_Analysis.md SLR_dan_Roadmap_PhD_3Tahun.md MODUL_BELAJAR_FROM_SCRATCH.md`
(11 berkas, ±104+/83−). Perhatian: diff juga bisa memuat perubahan lama yang belum di-commit sebelum 2026-11-25 (rename path 15 Nov); fokus pada baris bertanda
"Disinkronkan 2026-11-25" dan perubahan isi terkait.
Brief penulis: `research_management/task_specs/SYNC1_canonical_docs_sync.md` (9 koreksi faktual + larangan).

## Sumber kebenaran
`CLAUDE.md` §3A (Guard 2), §3B (v5b, filter MAF dilipat), §7 (2026-11-12 klaim yang tidak boleh baru; 2026-11-15 review Codex: Enc2Share, Teorema 1; 2026-11-24 MAF),
`research_management/WORKPLAN.md` v2 §3–§5.

## Pertanyaan (verdict SETUJU / SEBAGIAN / TIDAK + berkas:baris)
1. Ke-9 koreksi SYNC1 diterapkan benar dan lengkap di setiap berkas? Sisa klaim lama (t = 1032193 aman untuk sembarang a/b; |Z| ≤ (a+b)w; INFO/EAS_AF sebagai "referensi eksternal"; PCKS di badan teks; "0-0 inflation"; v5a)? Grep juga varian bahasa Indonesia.
2. Matematika Guard 2 dan filter MAF ditulis benar (tanda, batas, contoh angka cocok dengan CLAUDE.md §3A)?
3. Larangan dilanggar? (RQ/gap/U1–U11 ditulis ulang, novelty ditulis ulang di luar catatan rujukan, sitasi baru di luar §4 tanpa [PERLU VERIFIKASI], `papers/` atau CLAUDE.md diubah, angka baru tanpa path hasil.)
4. Kesalahan baru, kontradiksi antar berkas, Markdown/LaTeX rusak, `diff -r .claude/skills .agents/skills` identik.

## Keluaran satu-satunya
`internal_review/reviews/review_SYNC1_canonical_docs_v1_2026-11-25.md` (Bahasa Indonesia): ringkasan, verdict 1–4, temuan KRITIS/PENTING/MINOR (lokasi, bukti, saran), daftar perbaikan wajib.
Laporan akhir: path + 3–5 temuan teratas.
