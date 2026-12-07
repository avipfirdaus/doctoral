# WP6 — Mock review independen naskah induk C1 v2 (2026-12-07)

**Agen:** thread Claude Opus baru. Penulis naskah = thread Antigravity; Anda **bukan** penulisnya, jadi Anda reviewer independen.
**Keputusan @avip (2026-12-07):** "mulai WP6 setelah v3". Aturan proyek: `CLAUDE.md` (§3 notasi, §4 sitasi terverifikasi, §5D nama berkas, §7 log s.d. 2026-12-07) dan `AGENTS.md`.
**Keluaran:** hanya `internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md` (+ catatan kerja di folder sementara Anda). Jangan mengubah naskah, tabel, gambar, atau berkas lain. Tidak commit/push. Tidak memasang paket; tidak `pdflatex` (TeX belum terpasang); perintah ringan dengan `nice -n 19`, 1 thread.

## Yang direview
- `papers/C1_master_2027/C1_master_v2_2026-12-07.tex`, `references_v1_2026-12-07.bib`, `README.md`.
- Tabel/gambar yang di-`\input`/`\includegraphics`: `experiments/results/c1_tables_v3_2026-12-07/` (T1–T4, `C1_figure_captions.tex`, `c1_tables_numbers.json`, `c1_figures_numbers.json`) dan `figures/C1_*_v3_2026-12-07.pdf` (lihat PNG-nya).
- Brief penulis: `research_management/task_specs/WP5b_C1_master_manuscript.md` dan `WP5b_addendum_v3_update.md`.

## Periksa
1. **Mock review 3 reviewer** (format konferensi IEEE, short paper 6 hlm, double-blind, lingkup security/privacy): ringkasan, kekuatan, kelemahan, pertanyaan, skor (−3..+3) dan keyakinan per reviewer; satu meta-review. Nilai jujur: kontribusi = studi sistem/empiris sempit tanpa primitif baru.
2. **Angka:** telusuri **setiap** angka di teks naskah (termasuk abstrak dan semua `\lat{}`) ke `c1_tables_numbers.json` / `c1_figures_numbers.json` atau laporan sumber yang dirujuk di sana (`experiments/results/…`). Tabel: angka teks → kunci sumber → cocok/tidak. Pembulatan konsisten?
3. **Sitasi:** setiap entri `.bib` dibandingkan dengan `CLAUDE.md` §4 (penulis, judul, venue, volume, halaman, DOI). Lima entri `[PERLU VERIFIKASI]` (fan2012bfv, paillier1999, albadawi2022openfhe, thousandgenomes2015, landrum2018clinvar) dan entri lain di luar §4: cek DOI dan metadata di **Crossref** (`https://api.crossref.org/works/<doi>`) atau Europe PMC; tulis hasilnya (cocok / salah + metadata benar). Jangan mengarang. Klaim tentang karya lain di teks harus sesuai catatan §4/§7 (mis. PRISM, Shimizu, EdalatNejad, PatDiscover, Pratapa & Essex).
4. **Klaim terlarang (`CLAUDE.md` §7 2026-11-12, 11-27, 12-02):** tidak ada klaim baru/"first" untuk offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif, penemuan pasien serupa dengan FHE; tidak ada "threshold agreed by hospitals"; τ = a/b parameter kueri (Youden). C1 tidak mengklaim privasi output; kebocoran ke pemegang kunci (c_i, |q| 100%; q_j = 1 terbukti DB 1 RS JPT 0%, EAS 0–1,4%, ALL 57,5–76,7%; batas bawah tanpa LD) dinyatakan jujur. Paillier selalu bersama dekripsi, prakomputasi r^{n_P} sekali pakai, klinisi melihat Z_i tanpa cek biner. Label REAL background + SYNTHETIC spike-in.
5. **Double-blind & kebersihan:** tanpa nama/afiliasi/URL repo, tanpa nama alat/agen AI, kode internal (WP/REV/PATCH/LEAK1/C1), nama venue; acknowledgments hanya TODO.
6. **Notasi & konsistensi:** `CLAUDE.md` §3 (q, x_i, |q|, Z_i, τ = a/b, t, n_P); teks vs tabel/keterangan (catat: tabel Claude memakai q, x_i miring, teks tebal; T2 berisi "Paillier (T3)").
7. **Panjang & struktur LaTeX:** estimasi ≤ 6 hlm (kata, float, referensi); `\label`/`\ref` tak ada yang menggantung; paket yang dibutuhkan (booktabs, amssymb, stmaryrd, dll.) dideklarasikan; path `\RepoRoot` benar.

## Format laporan
Putusan (SIAP UNTUK REVISI KECIL / PERLU REVISI MAYOR / TIDAK SIAP); temuan bernomor dengan tingkat (kritis/mayor/minor), lokasi (berkas + baris), bukti, usulan perbaikan; tabel cek angka; tabel cek sitasi (sumber verifikasi per DOI); tiga mock review + meta-review; daftar hal yang hanya bisa dicek setelah kompilasi.
