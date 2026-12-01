# Brief SYNC3 — Antigravity (penulisan): Koreksi tentang PRISM di dokumen kanonik (Q25)

> Dibuat 2026-11-25 oleh koordinator. Keputusan @avip Q25: "Ya, perbaiki". `CLAUDE.md` sudah dikoreksi koordinator (§3B Tier 3 baris 55 dan catatan baru di §4 #1) — pakai sebagai acuan, jangan ubah CLAUDE.md.
> Sumber: `literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md` §7.5 butir 1–4 (terverifikasi review Antigravity REV11 `internal_review/reviews/review_LIT1_PRISM_notes_v1_2026-11-25.md`). Hasilmu direview thread Claude. Tanpa commit.

## Koreksi
1. **"Following PRISM" untuk spike-in ClinVar** — hapus atribusinya (mis. `MASTER_RESEARCH_PLAN.md` §5A ±baris 111 dan tempat lain hasil grep). Desain spike-in milik kita; PRISM hanya memakai ClinVar sebagai saringan temuan insidental (§5.4.3).
2. **"TFHE" sebagai singkatan PRISM** — hapus klaim bahwa PRISM menyingkat Threshold FHE sebagai "TFHE" (`MASTER` §3 ±48, `SLR_Research_Gap_Analysis.md` §1(a) ±38, `SLR_dan_Roadmap_PhD_3Tahun.md` §1(a) ±61, skill `phd-publication-roadmap`, README bila ada). Penjelasan umum tentang Torus FHE (TFHE) sebagai paradigma tetap boleh.
3. **Deskripsi ADD-IN** (`MASTER` §3 ±48 dan tempat lain): "nilai untuk affected + (1 − nilai) untuk unaffected" hanya ADD-IN **de novo**; resesif/dominan menjumlahkan indikator kecocokan genotipe.
4. **Catatan N-of-N**: di tempat PRISM disebut "Threshold BFV/Threshold FHE … DKG" (MASTER §3, kedua SLR, README, skill), tambahkan catatan singkat: implementasi publik (commit `f67470a`) memakai kunci aditif N-of-N; keluaran plaintext untuk peneliti.

## Aturan
- Berkas yang boleh diubah: `MASTER_RESEARCH_PLAN.md`, `SLR_Research_Gap_Analysis.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `README.md`, `MODUL_BELAJAR_FROM_SCRATCH.md`, kedua `.claude/skills/*/SKILL.md` = `.agents/skills/*/SKILL.md` (harus identik), `.agents/rules/project-context.md` bila memuat klaim yang sama.
- Jangan menulis angka, PMCID, DOI, nomor baris/tabel yang tidak ada di catatan PRISM v2 atau CLAUDE.md §4. Jangan ubah RQ/gap/novelty.
- Laporan akhir sekali: perubahan → berkas:baris; grep `Following PRISM`, `TFHE` (sisa hanya dalam konteks Torus FHE/koreksi), `1-val\|1 − val\|1 - val`; `diff -r .claude/skills .agents/skills`.
