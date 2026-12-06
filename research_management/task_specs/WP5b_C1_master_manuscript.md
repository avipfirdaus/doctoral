# WP5b — Naskah induk C1 (LaTeX, 6 halaman, double-blind), 2026-12-07

**Agen:** thread penulisan Antigravity. **Reviewer independen terjadwal:** WP6, thread Claude Opus baru (bukan penulis): mock review + cek sitasi §4 + cek klaim §7 + angka vs JSON.
**Keputusan @avip (Q50–Q53, 2026-12-07):** naskah induk **6 halaman** (format IEEE conference 2 kolom, `IEEEtran` mode `conference`, letter);
venue final belum ditetapkan → **jangan menulis nama venue** di naskah atau nama folder. Versi 2 halaman diturunkan nanti bila perlu.
Review kemungkinan **double-blind** (COMPSAC 2027): naskah anonim.
Aturan proyek: `CLAUDE.md` (§2–§4, §5C: Antigravity menulis `papers/` saja, §7 seluruh log 2026-11-27 s.d. 2026-12-07) dan `AGENTS.md`. Tidak commit/push.

## Lokasi
- `papers/C1_master_2027/` — `C1_master_v1_<tgl>.tex`, `references_v1_<tgl>.bib`, `README.md` (cara kompilasi, paket yang dibutuhkan).
- Gambar dan tabel **tidak disalin**: rujuk dengan path relatif ke `figures/C1_*_v2_2026-12-07.pdf` dan `\input{}` ke
  `experiments/results/c1_tables_v2_2026-12-07/T{1..4}.tex` + `C1_figure_captions.tex` (dibuat Claude, diterima REV29b). Jangan mengedit berkas Claude.
- **Jangan menjalankan `pdflatex`/proses CPU berat**: benchmark latensi idle sedang berjalan di mesin ini (dan TeX belum terpasang). Cukup tulis sumber LaTeX yang rapi.

## Isi (C1 = studi sistem/empiris sempit, G-z opsi 1; Q30)
Kerangka yang disarankan (sesuaikan agar muat 6 halaman termasuk referensi):
1. Pendahuluan — masalah: mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit; kontribusi = desain + evaluasi
   keamanan dan biaya, **bukan primitif baru**.
2. Latar & karya terkait — wajib dikutip: EdalatNejad dkk. 2023, Shimizu dkk. 2015, Pratapa & Essex 2024, PatDiscover (Pennekamp dkk. 2025), Jagadeesh dkk. 2019,
   PRISM (Akkaya dkk. 2025); relevan: Salem dkk. 2019, Essex 2019, MedCo, Zhou 2026, Saleem dkk. 2025 (lihat `CLAUDE.md` §4).
3. Model sistem & ancaman (F1): klinisi, cloud semi-honest, RS pemegang kunci semi-honest, non-kolusi; siapa melihat apa.
4. Desain: offset Z_i (`CLAUDE.md` §3A), Guard 1/2, BFV single-key depth 1 (n = 8192, t = 1032193), kebijakan kueri (hitung ulang |q|, w_min ≤ |q| ≤ w_max,
   cek biner k = 3 dengan urutan (r⊙q)⊙(q−m), m_j = 0 pada slot tak terpakai), mode ketat a·w_min > b sebagai opsi; pembanding Paillier 3072-bit (kunci di klinisi, n_P).
5. Evaluasi: data (T1), kualitas & kebenaran (F2, T2), biaya (F3, T3), kebijakan & Guard 2 (T4), kebocoran ke pemegang kunci (F4).
6. Diskusi & keterbatasan: RS pemegang kunci melihat Z_i, c_i, |q| (100%) dan sebagian q; trade-off privasi–utilitas mode ketat (Q47); tidak ada inferensi LD (angka kebocoran = batas bawah);
   spike-in SYNTHETIC; latensi Python/protocol-step; Paillier = klinisi melihat Z_i tanpa cek biner. Ditutup di karya lanjutan (komite multi-RS, rilis 1 bit) — tanpa janji tanggal.
7. Kesimpulan.

## Aturan angka dan klaim
- Setiap angka di teks harus ada di `experiments/results/c1_tables_v2_2026-12-07/c1_tables_numbers.json`, `c1_figures_numbers.json`, atau laporan sumber yang dirujuk di sana;
  pakai `CLAUDE.md` §7 2026-12-06 untuk kalimat aman dikutip (LEAK1: c_i dan |q| 100%; q_j = 1 terbukti DB 1 RS: JPT 0%, EAS 0–1,4%, ALL 57,5–76,7%).
- **Latensi akan diperbarui** (run idle sedang berjalan → tabel v3). Di teks, angka latensi/biaya ditandai makro `\lat{...}` (definisikan sebagai teks biasa + komentar `% LATENCY-V3`)
  supaya mudah diganti; angka non-latensi (AUC, mismatch, kebocoran, ukuran) tidak berubah.
- Label "REAL 1000 Genomes chr22 background + SYNTHETIC ClinVar spike-in" (atau "controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors").
- **Jangan klaim baru / "first"** untuk: offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif, penemuan pasien serupa dengan FHE (`CLAUDE.md` §7 2026-11-12, 2026-11-27, 2026-12-02).
  Jangan menulis "threshold agreed by hospitals"; τ = a/b = parameter kueri dikalibrasi Youden.
- Sitasi hanya dari `CLAUDE.md` §4. Sitasi lain: tulis `[PERLU VERIFIKASI]` di `.bib` (field `note`) dan cek DOI di Crossref/Europe PMC sebelum dipakai; **jangan mengarang DOI, PMCID, halaman, atau angka**.
- Double-blind: tanpa nama/afiliasi penulis, tanpa self-reference yang membuka identitas, tanpa URL repo pribadi. Bagian acknowledgments: hanya komentar
  `% TODO @avip: AI-use disclosure wording (venue policy)` — jangan menulis isinya.
- Tidak ada nama alat/agen AI, nomor REV/PATCH/WP, atau nama folder internal di teks naskah.

## Laporan
Path berkas, estimasi panjang (kata/halaman per bagian), daftar setiap angka di teks → sumber (berkas + kunci), daftar sitasi (§4 vs [PERLU VERIFIKASI]), hal yang ragu.
Target ±10 Jan 2027 untuk draf lengkap; laporkan draf pertama lebih awal bila struktur sudah utuh.
