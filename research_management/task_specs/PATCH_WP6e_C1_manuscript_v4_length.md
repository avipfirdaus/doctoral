# PATCH WP6e: naskah C1 v3 -> v4 (panjang <= 6 halaman, overfull, DOI)
Baca hanya: `papers/C1_master_2027/C1_master_v3_2026-12-07.tex`, `references_v2_2026-12-07.bib`, CLAUDE.md §4 (sitasi) dan aturan naskah di §7 (2026-12-07/12-12). Jangan baca berkas lain kecuali perlu.
Hasil kompilasi (pdflatex+bibtex, IEEEtran): 7 halaman, batas <= 6 termasuk gambar dan referensi.
Tugas (buat `C1_master_v4_<tanggal>.tex` + `references_v3_<tanggal>.bib`; v3 ke `_archive/papers/C1_master_2027/` via git mv):
1. Pangkas ke <= 6 halaman tanpa menghapus angka kunci atau batasan jujur (KH melihat Z_i, c_i >= 1 baseline, LEAK2). Utamakan memadatkan kalimat, bukan membuang hasil. Jangan tambah klaim baru; jangan ubah angka (hanya dari experiments/results/).
2. Persamaan Jaccard tampilan (overfull 39,7 pt): pecah jadi dua baris.
3. T2 overfull 6,3 pt: perkecil lebar (mis. `\tabcolsep`/`\resizebox`) tanpa mengubah isi; jangan ubah generator tabel kecuali perlu (kalau perlu, tulis versi generator baru).
4. DOI Jagadeesh ganda di .bib: hapus duplikasi (field `doi` ATAU `note`).
5. Aturan tetap: double-blind, tanpa nama venue/kode internal (WP/REV/PATCH/LEAK), tanpa klaim "first/novel" untuk offset Z_i, rilis 1 bit, hitung ulang |q|, cek biner acak, BFV vs HE aditif; jangan tulis "threshold agreed by hospitals". Abstrak <= 110 kata, <= 7 angka.
6. Verifikasi: kompilasi (`TEXINPUTS=.:../../: pdflatex` + `BIBINPUTS=. bibtex` + 2x pdflatex, `-output-directory` di scratchpad), cek halaman dengan `pdfinfo`, Author metadata kosong, tanpa referensi tak terselesaikan.
Jangan commit/push. Laporan <= 15 baris: halaman akhir, daftar perubahan, path berkas, sisa peringatan overfull.
