# WP6b — Revisi naskah induk C1 ke v3 (tanggapi WP6 M1–M8 + baseline c_i ≥ 1), 2026-12-07

**Agen:** thread penulisan Antigravity (WP5b). **Reviewer independen terjadwal:** WP6c, thread Claude Opus baru (cek ulang M1–M8 + angka vs JSON v4).
**Keputusan @avip (Q55, 2026-12-07):** generator v4 dulu (selesai, REV31 TERIMA), lalu naskah. Aturan brief `WP5b_C1_master_manuscript.md` tetap berlaku (double-blind, tanpa venue/alat AI/kode internal, sitasi `CLAUDE.md` §4, tidak commit/push, tanpa `pdflatex`).

## Masukan (baca dulu)
- `internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md` — M1–M8 dan 18 minor, serta tiga mock review.
- `internal_review/reviews/review_WP6a_baseline_generators_v4_v1_2026-12-07.md` — REV31 (m1–m3 relevan untuk teks).
- Tabel/gambar final v4: `experiments/results/c1_tables_v4_2026-12-07/` (T1–T4, `C1_figure_captions.tex`, `c1_tables_numbers.json`, `c1_figures_numbers.json`) dan `figures/C1_*_v4_2026-12-07.pdf`. Baseline: `experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/`.
- `CLAUDE.md` §4 kini memuat 5 pustaka dasar (Fan–Vercauteren, Paillier, OpenFHE, 1000G, ClinVar) → hapus `note = {[PERLU VERIFIKASI]}` dari kelima entri itu.

## Tugas
1. Buat `papers/C1_master_2027/C1_master_v3_2026-12-07.tex` dan `references_v2_2026-12-07.bib`; pindahkan v2 `.tex` dan v1 `.bib` ke `_archive/papers/C1_master_2027/` dengan `git mv` (keduanya sudah terlacak). Perbarui `README.md`.
2. Semua `\input`/`\includegraphics` ke v4. Tabel v4 sudah memakai `Table~\ref{tab:c1-tN}`/`Fig.~\ref{fig:c1-fN}` — pastikan label naskah cocok.
3. Tanggapi **M1–M8** sesuai usulan WP6 (M8 "RS" → "KH" = key-holder hospital di teks, sama dengan generator v4; Paillier: pihak pemegang rekam = "hospital", kunci di klinisi). M1: nyatakan N rekam dari 3 rumah sakit dienkripsi dengan pk milik KH; KH juga melihat Z_i rekam rumah sakit lain ((a+b)c_i − a|x_i| per rekam per kueri), tidak diukur di C1, ditutup oleh komite di karya lanjutan. M4: headroom dari kunci `BFV-headroom` JSON v4.
4. **Baseline (M6):** satu–dua kalimat di Evaluasi + Diskusi, jujur: pada EAS/ALL di τ Youden keputusan Jaccard hampir sama dengan "berbagi ≥ 1 varian langka" (ketidaksesuaian 0,8–1,9%, |ΔAUC| ≤ 0,010, semua ketidaksesuaian c_i ≥ 1 tetapi Z_i < 0); di JPT (rekam lebih padat) 14,5–28%. Jelaskan mekanisme: rezim τ kecil = probe c ≤ 1 yang diblokir mode ketat (trade-off privasi–utilitas). Angka hanya dari JSON baseline/T2 v4; perhatikan REV31 m1 (persen ketidaksesuaian per kelas adalah laju bersyarat).
5. Minor WP6 sejauh muat. Abstrak ≤ ±5 angka kunci; 3 butir kontribusi di akhir pendahuluan (tanpa "first/novel"); ganti token kode (`both_rows`, `presolve=False`) dengan prosa.
6. Target ≤ 6 halaman (estimasi seperti sebelumnya).

## Laporan
Tabel tanggapan M1–M8 + minor (diterapkan / tidak + alasan) dengan baris; daftar setiap angka baru/berubah → kunci JSON sumber; estimasi panjang; hal yang perlu diubah di gambar Claude (mis. F1 "uploaded once by the KH" → "by the hospitals (under the KH public key)") — tulis saja, jangan edit berkas Claude.
