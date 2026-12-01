# Brief VCF1 — Claude: Siapkan paket VCF utama untuk dibagikan ke Sensei

> Pemilik riset: `@avip`. Dibuat 2026-11-11 sebagai sesi Claude mandiri (bukan koordinator).
> Permintaan Sensei: "share file VCF yang dipakai". Tugas ini HANYA menyiapkan berkas; @avip yang mengirim sendiri.

## Fakta yang sudah dicek (2026-11-11)
- VCF genom utama riset: **1000 Genomes Phase 3, kromosom 22**, rilis **v5b** —
  `ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz` (+ indeks `.tbi`).
  Bukti v5b: deck/naskah VCF Understanding (`presentations/notes/Penjelasan_VCF_Understanding_1000G_v1_2026-11-10.md`
  baris 251, 273, 515) membaca file v5b di folder Windows @avip. CLAUDE.md masih menulis v5a — selisih ini sudah tercatat, jangan diubah di sini.
- Di clone Linux ini **VCF belum ada**: `data/raw/` hanya berisi `.gitkeep`. Berkas aslinya ada di PC Windows
  (`C:\Users\ubvip\Documents\1 okadai\doctoral`), yang tidak tersambung ke Ghostex.
- Sudah ada: `data/reference/integrated_call_samples_v3.20130502.ALL.panel` (panel sampel/populasi) dan
  `data/processed/chr22_csv/` (CSV hasil konversi dari VCF: 1.103.547 varian dalam 3 part + `vcf_sample_ids.csv` 2.504 sampel, ~75 MB).
- Data publik (1000 Genomes, akses terbuka). Tidak ada data klinis.

## Tugas
1. Unduh dari FTP resmi 1000 Genomes (EBI/IGSR, folder `release/20130502/`) ke `data/raw/`:
   VCF chr22 v5b dan `.tbi`-nya. Ambil juga checksum resmi bila tersedia di folder rilis (mis. `README`/md5 list) dan cocokkan.
   Jangan memakai sumber pihak ketiga.
2. Verifikasi: ukuran, `bcftools view -h` (atau `zcat | head`) untuk header & versi, jumlah sampel = 2.504,
   jumlah baris varian (bandingkan dengan 1.103.547 di CSV), `tabix` index terbaca.
3. Buat folder paket `data/raw/share_sensei_2026-11-11/` (gitignored — JANGAN commit) berisi:
   - VCF + `.tbi` (hardlink/salinan dari `data/raw/`),
   - salinan panel `integrated_call_samples_v3.20130502.ALL.panel`,
   - `MD5SUMS.txt` (md5 + sha256 setiap berkas),
   - `README_for_Sensei.md` dalam **Bahasa Inggris** (singkat): apa berkasnya, URL sumber resmi, versi v5b & build GRCh37,
     jumlah sampel/varian, cara dipakai di riset (filter SNP biallelic langka MAF<1%, kohort JPT 104 / EAS 504 / ALL 2.504,
     encoding carrier 0/1), dan contoh `bcftools` untuk mengambil subset JPT. Jangan menulis angka yang tidak diverifikasi.
     Sebutkan bahwa Sensei juga bisa mengunduh langsung dari URL resmi (lebih ringan daripada kirim ~200 MB).
   - Opsional: arsip `.zip` tidak perlu (VCF sudah terkompresi).
4. Tulis cara @avip mencocokkan salinan di Windows dengan paket ini: `certutil -hashfile <file> MD5` di PowerShell/cmd.
5. Laporan akhir ke @avip (Bahasa Indonesia, ringkas): path paket, ukuran, checksum, hasil verifikasi, dan
   saran cara kirim (link FTP resmi / Google Drive / OneDrive kampus). **Jangan mengunggah, mengirim email, atau commit.**

## Aturan
- Hanya menulis ke `data/raw/` (gitignored). Tidak mengubah dokumen kanonik, skill, `papers/`.
- Jangan mengarang angka; semua angka dari perintah yang benar-benar dijalankan.
- ClinVar tidak termasuk paket ini kecuali @avip meminta (belum diunduh di repo).
