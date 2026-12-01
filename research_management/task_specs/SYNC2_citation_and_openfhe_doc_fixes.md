# Brief SYNC2 — Antigravity (penulisan): Terapkan koreksi audit sitasi WP3 (+ koreksi dokumen OpenFHE bila disetujui)

> Dibuat 2026-11-25 oleh koordinator. Keputusan @avip: Q21 = koordinator memperbaiki `CLAUDE.md` §4 (sudah dikerjakan: Sav 2022 → *Patterns*, catatan FAMHE/Geva, item 10 anchor tambahan); Q22 = Antigravity menerapkan **semua** koreksi audit §3, lalu Claude mereview.
> Sumber: `internal_review/reviews/citation_audit_v1_2026-11-25.md` (§1 tabel, §2(c) klaim kinerja, §2(d) kuartil, §3 prioritas). `CLAUDE.md` §4 (sudah dikoreksi) adalah sumber kebenaran sitasi.
> Jangan ubah `CLAUDE.md`, `papers/`, berkas hasil di `experiments/results/` (kecuali yang disebut di bawah), dan berkas review. Tanpa commit. Hasilmu direview thread Claude.

## Berkas yang boleh diubah
1. **Dokumen kanonik** (ubah di tempat; tambah/perbarui baris "Disinkronkan 2026-11-25 (SYNC2): …" di atas): `SLR_Research_Gap_Analysis.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`,
   `MASTER_RESEARCH_PLAN.md`, `README.md`, `MODUL_BELAJAR_FROM_SCRATCH.md`, dan kedua `SKILL.md` di `.claude/skills/` + `.agents/skills/` (harus tetap identik).
2. **Laporan historis LR1/LR2** — JANGAN menimpa: buat versi baru `research_management/reports/slr_expansion_v2_2026-11-25.md` dan
   `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md` (salin v1 lalu koreksi; tambahkan bagian "Koreksi dari v1 (audit WP3)"). Versi v1 dipindah ke
   `_archive/<path sama>/` dengan `git mv` (bila terlacak) atau `mv`.
3. **`literature/`**: berkas yang disebut audit (`literature/papers/genomic-similar-patient-fhe.md`, `literature/outputs/privacy-preserving-genomic-data*.md`) — koreksi di tempat dengan catatan "Dikoreksi 2026-11-25 (audit WP3)" (ini draf lama, bukan laporan bertanggal).

## Aturan koreksi
- Metadata: pakai persis yang di audit §1 / `CLAUDE.md` §4 (penulis, judul, venue, volume, halaman, DOI). Contoh wajib: Sav 2022 → *Patterns* 3(5) 100487; Bataa 2024 → `10.1089/cmb.2023.0050`, 31(3):197–212;
  FAMHE penulis; Geva urutan penulis, LAN, CKKS+BFV; SF-Relate (Hong, M. M., judul resmi, 34(9):1312–1323); PrivGenDB; Raisaro 2017; Titus 2018; Ghosh–Simkin LNCS 11693; Beauregard 462–480;
  Pengelly 13509; COLLAGENE first author Li, W.; Branco–Döttling–Pu `_2`; PMC5473253 → Buske et al. `10.1002/humu.22850` untuk MME API; Venkatesaramani (bukan *Science Advances*).
- **Klaim kinerja** yang audit nyatakan tidak ditemukan/bertentangan: hapus, atau ganti dengan angka yang audit kutip dari teks penuh **beserta lokasi** (mis. "Kaplan–Meier < 12 s [Nat. Commun. 2021]"). Jangan menambah angka di luar audit.
- `tidak terverifikasi`: biarkan teksnya tetapi tambahkan `[PERLU VERIFIKASI]`. **Label kuartil Scopus (Q1/Q2)**: tambahkan `[PERLU VERIFIKASI]` pada tiap label (jangan hapus target venue).
- von Thenen 2019: pisahkan QI-attack vs GI-attack sesuai audit §2(b) (5 kueri = GI-attack; hapus "50×" bila tidak didukung).
- Saleem 2025 di `SLR_Research_Gap_Analysis.md` §3.1: dua langkah bergantian (bukan single-stage).
- Jangan menulis ulang RQ/gap/U1–U11 atau novelty (gerbang G-n).

## Laporan akhir
Per berkas: daftar koreksi (baris) → nomor baris audit; daftar yang sengaja tidak diubah + alasan; `diff -r .claude/skills .agents/skills`; grep sisa
(`gr.276139.121`, `cmb.2023.0241`, `3,5 menit`, `180 MB`, `10–45`, `15–40 s`, `<30 s`, `11692`, `_13`).
