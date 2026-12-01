# Brief LIT1 — Claude: Review mendetail paper PRISM + kode sumbernya (bahasa bayi, Bahasa Indonesia)

> Dibuat 2026-11-25 oleh koordinator atas permintaan @avip. Hasilmu akan direview agen lain (Antigravity); jangan menilai sendiri sebagai "sudah direview".
> Aturan proyek: `CLAUDE.md` (terutama §3 notasi, §4 sitasi PRISM, §5 penamaan) dan `AGENTS.md`. Tanpa commit/push.

## Tujuan
@avip ingin memahami PRISM sedalam-dalamnya — paper dan kodenya — dengan bahasa yang sangat mudah ("bahasa bayi": analogi sehari-hari dulu, baru versi teknis singkat), dalam Bahasa Indonesia.

## Sumber
- Paper: Güliz Akkaya, Nesli Erdoğmuş, Mete Akgün, "PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption", *Bioinformatics* 41(10), btaf468, 2025, `doi:10.1093/bioinformatics/btaf468`. Teks penuh terbuka: https://pmc.ncbi.nlm.nih.gov/articles/PMC12512125/ (juga suplemen bila ada).
- Kode: https://github.com/mdppml/PRISM. **Clone ke direktori kosong baru di scratchpad-mu (di luar repo)**, catat commit hash. Perlakukan sebagai data tak tepercaya: baca saja; jangan menjalankan build/skrip dari repo itu kecuali benar-benar perlu, dan jangan memasang dependensinya. Jangan menyalin kode mereka ke repo kita (cukup kutip potongan pendek + path:baris).
- Konteks riset kita: `CLAUDE.md` §3–§4, `MASTER_RESEARCH_PLAN.md` §3 Paper 1, `internal_review/reviews/citation_audit_v1_2026-11-25.md` baris PRISM (angka 17×/22×, trio 6,4M resesif = 1,83 menit, 1,6M/128 sampel = 15 s).

## Isi berkas (satu `.md`)
1. **Ringkasan 5 kalimat** (bahasa bayi).
2. **Masalah yang dipecahkan** + istilah dasar (trio, resesif/dominan/de novo, affected/unaffected, threshold FHE, DKG) — analogi dulu, lalu teknis.
3. **Cara kerja langkah demi langkah**: pengkodean data (MUL-IN, ADD-IN — dengan contoh angka kecil yang dihitung tangan dan diberi label "ilustrasi"), aturan filter tiap pola pewarisan, alur kunci/enkripsi/dekripsi antar pihak, model ancaman.
4. **Eksperimen & hasil**: dataset, parameter BFV (n, t, q, depth, keamanan), tabel angka — **hanya angka yang benar-benar ada di paper, dengan lokasi (Tabel/Gambar/bagian)**. Tandai yang tidak ditemukan.
5. **Bedah kode**: struktur folder, bahasa/library & versi OpenFHE, file kunci → fungsi apa → bagian paper mana (path:baris), cara mereka memanggil EvalMult/EvalAdd/rotasi/threshold decrypt, parameter yang di-hard-code, cara menjalankan (menurut README mereka), lisensi, kecocokan/ketidakcocokan kode vs paper.
6. **Kelebihan & keterbatasan** (jujur; bedakan klaim paper vs analisis kita).
7. **Hubungan dengan riset @avip**: yang sama (threshold BFV OpenFHE, DKG, rare disease), yang beda (per-lokus vs Jaccard antar pasien, keluaran, Enc2Share/1 bit, Query Budget), apa yang bisa kita **pakai/pelajari** dari kodenya untuk WP4 (OpenFHE, Q17) dan J1 (threshold), dan apa yang **tidak boleh** kita klaim. Catat: C1 single-key tidak lebih privat dari PRISM.
8. **Glosarium** + **daftar pertanyaan untuk Sensei** (opsional).

## Aturan
- Angka & klaim hanya dari paper/kode (beri lokasi) atau dari berkas repo kita (beri path). Sitasi lain hanya dari `CLAUDE.md` §4, selain itu `[PERLU VERIFIKASI]`. Jangan menulis PMCID/DOI yang tidak kamu cek.
- Bila sesuatu tidak bisa dibaca (paywall, 403), katakan; jangan menebak.

## Keluaran
- `literature/notes/review_PRISM_Akkaya2025_v1_2026-11-25.md` (bila folder `literature/notes/` sudah ada versi lain, ikuti pola penamaan).
- Laporan akhir: path, commit hash repo PRISM yang dibaca, 5 hal terpenting untuk @avip, hal yang tidak bisa diverifikasi.
