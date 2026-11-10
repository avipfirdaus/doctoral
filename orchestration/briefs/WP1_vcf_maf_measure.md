# WP1 — Ukur filter MAF pada VCF asli 1000G Chr22 (Claude)
Repo: /home/vipkas/Documents/doctoral. Baca CLAUDE.md §3B, AGENTS.md, dan skill .claude/skills/fhe-genomic-protocol/SKILL.md dulu.

Tugas:
1. Pastikan ada `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz` (+ .tbi) dan
   `data/reference/integrated_call_samples_v3.20130502.ALL.panel` (sudah ada). Jika VCF belum ada, unduh dari
   FTP resmi 1000 Genomes ke `data/raw/` (gitignored, JANGAN commit), cek ukuran ≈204 MB.
2. Jalankan `claude_workspace/scripts/vcf_jpt_filter_measure.py` untuk `--pop JPT`, `--pop EAS`, `--pop ALL`
   (filter A1 EAS_AF, A2 AF global, B in-sample MAF<1%, C in-sample MAF≤2%; L ∈ {4096, 8192}).
3. Simpan ke `claude_workspace/outputs/vcf_maf_measure_REAL_<YYYY-MM-DD>.md` (+ JSON): jumlah SNP lolos,
   min/median/mean/max |x_i|, jumlah vektor kosong, per tier × filter × L.
4. Beri rekomendasi definisi MAF (dengan alasan) — keputusan akhir milik @avip.
5. Simpan matriks biner .npy untuk JPT dan EAS (L=4096 dan 8192) ke `data/processed/` (gitignored), catat path-nya.

Jangan: mengubah dokumen kanonik root, commit, atau menyebut hasil sintetik sebagai hasil asli.
Laporan: tabel ringkas, path berkas, perintah yang dijalankan, anomali.
