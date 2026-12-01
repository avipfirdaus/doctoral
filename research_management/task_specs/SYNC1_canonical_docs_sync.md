# Brief SYNC1 — Antigravity (penulisan): Sinkron faktual dokumen kanonik dengan keputusan s.d. 2026-11-25

> Dibuat 2026-11-25 oleh koordinator atas permintaan @avip ("sinkronkan semuanya"). Hasilmu akan direview thread Claude (bukan kamu sendiri).
> Sumber kebenaran: `CLAUDE.md` (terutama §3 yang sudah dikoreksi 2026-11-24/25 dan §7 s.d. 2026-11-24), `research_management/WORKPLAN.md` v2.
> Jangan ubah `CLAUDE.md` (sudah disinkronkan koordinator). Tanpa commit.

## Berkas yang boleh diubah (hanya ini)
`MASTER_RESEARCH_PLAN.md`, `README.md`, `SLR_Research_Gap_Analysis.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `MODUL_BELAJAR_FROM_SCRATCH.md`,
`AGENTS.md`, `.agents/rules/project-context.md`, `.claude/skills/*/SKILL.md` **dan** `.agents/skills/*/SKILL.md` (harus tetap identik: `diff -r .claude/skills .agents/skills`).
Ubah di tempat (dokumen kanonik nama tetap), dan tambahkan satu baris "Disinkronkan 2026-11-25: …" di atas tiap berkas yang berubah.

## Koreksi FAKTUAL saja (sudah diputuskan; lihat CLAUDE.md §7)
1. VCF **v5b** (bukan v5a): `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz`.
2. **Guard 2:** hapus klaim "t = 1032193 mencegah wrap-around untuk sembarang a/b". Ganti: dengan |q|, |x_i| ≤ w dan a/b tereduksi, −2aw ≤ Z_i ≤ (b−a)w,
   wajib max(2aw, (b−a)w) ≤ (t−1)/2 (lihat CLAUDE.md §3A). Juga klaim "|Z_i| ≤ (a+b)w_max ≪ 32768".
3. **Filter MAF:** EAS_AF/AF ditulis dilipat `min(f,1−f) < 0,01`; INFO 1000G berasal dari sampel yang sama → bukan "referensi eksternal"; referensi independen = gnomAD (analisis sensitivitas) / jMorp (belum).
4. **Step 5:** nama "PCKS" → **Enc2Share** (decryption-to-shares, Mouchet PoPETs 2021 §4.7) + noise flooding.
5. **Peran agen:** GPT/Codex → Antigravity thread review (`gemini-4-neon-xhigh`) sebagai reviewer independen hasil Claude; naskah Antigravity direview Claude (WORKPLAN §3).
6. **Penomoran:** hanya nomor WP (WP1b, WP4a, WP4, WP7); hapus istilah "Tahap" bila ada.
7. **Klaim yang tidak boleh lagi tampil sebagai baru** (CLAUDE.md §7 2026-11-12): offset Z_i bebas pembagian dan rilis 1 bit. Di bagian "Claimed Novelty" cukup tambahkan catatan rujukan ke §7; jangan menulis ulang novelty.
8. "Inflasi 0-0" pada Hamming → bias ukuran |x_i| (Hamming biner = |q| + |x_i| − 2⟨q,x_i⟩).
9. Angka Teorema 1 (94,6–99,2%, ≥98%) diberi catatan "bukan jaminan; counting bound I ≤ B saja (review Codex 2026-11-15)" — jangan menghapus, beri catatan.

## Jangan dikerjakan (masih menunggu keputusan @avip)
Rumusan RQ/gap baru dan usulan U1–U11 (gerbang G-n), metadata LR1/LR2, `papers/`. Tidak menambah sitasi baru di luar CLAUDE.md §4 (pakai `[PERLU VERIFIKASI]`).

## Laporan akhir
Per berkas: daftar perubahan (baris/bagian), hasil `diff -r .claude/skills .agents/skills`, `grep -n "v5a\|PCKS\|any threshold\|Tahap"` sebelum/sesudah, hal ragu.
