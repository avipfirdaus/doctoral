# Brief REV3 — Codex: Review independen deck Progress Report 2 v2

> Pemilik riset: `@avip`. Dibuat 2026-11-24 oleh koordinator (sesi Ghostex `S0h:P55ww:G734p`). Disetujui @avip (Q4).
> Deck dibuat oleh Claude, jadi review harus oleh agen lain (Codex). Codex = reviewer read-only.

## Yang direview (jangan diubah)
1. `presentations/progress_report/Progress_Report_2_v2_2026-11-18.pptx` (23 slide, bahasa Inggris).
2. `presentations/notes/Naskah_Progress_Report_2_v2_2026-11-18.md` (naskah pidato).
3. Generator: `presentations/generators/build_progress_report_2_wp1.js` (untuk melihat teks dan angka yang ditulis ke slide).

## Sumber kebenaran untuk dicocokkan
- Angka WP1: `experiments/results/wp1_maf_REAL_2026-11-15/` (REAL).
- Angka ClinVar: `experiments/results/clinvar_chr22_REAL_2026-11-15/` (REAL).
- Isi metode: `presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md`.
- Brief deck: `research_management/task_specs/PR2_progress_report_wp1.md`, `research_management/task_specs/PR2b_similarity_search_slides.md`.
- Notasi, sitasi terverifikasi, keputusan: `CLAUDE.md` §3, §4, §7 (terutama 2026-11-12, 2026-11-15, 2026-11-16, 2026-11-18).

## Cara membaca deck
Teks slide dapat diambil tanpa render, mis. `python3 -c "import zipfile,re,sys; z=zipfile.ZipFile(sys.argv[1]); ..."`
atau `unzip -p <pptx> ppt/slides/slideN.xml`, ditambah `ppt/notesSlides/` dan `ppt/charts/` (chart pptx native: cek angka di XML chart).
Render ke PNG (`soffice --headless --convert-to pdf`) hanya bila bisa dan hasilnya ditaruh di luar repo; tidak wajib.
Sandbox Codex di Linux rusak (`bwrap: loopback: Failed RTM_NEWADDR`): perintah butuh izin escalated, mintalah seperlunya.

## Satu-satunya berkas yang boleh ditulis
`internal_review/reviews/review_PR2_deck_v1_2026-11-24.md` (Bahasa Indonesia). Tidak mengubah berkas lain, tidak commit/push.

## Pertanyaan review (verdict per butir: SETUJU / SEBAGIAN / TIDAK + lokasi slide/baris)
A. **Angka:** setiap angka di slide, chart dan naskah cocok dengan berkas di `experiments/results/`? Daftar setiap angka tanpa sumber
   atau yang berbeda (mis. maks |x_i| = 238; vektor kosong ALL L=4096: 0–26, L=8192: 0–2; JPT/EAS tanpa vektor kosong; 43 SNV P/LP).
B. **Label:** hasil REAL vs SYNTHETIC vs ilustrasi hitung tangan dibedakan dengan jelas? Contoh tabel/Z ilustrasi berlabel
   "Illustration (hand calculation), not a result"?
C. **Klaim:** tidak ada klaim baru untuk offset Z_i atau rilis 1 bit; C1 single-key tidak mengklaim privasi output; tidak ada
   "threshold agreed by hospitals"; τ = a/b disebut parameter kueri; argumen Hamming = bias ukuran |x| (bukan inflasi 0-0); rilis VCF v5b.
D. **Sitasi dan nama alat:** sesuai `CLAUDE.md` §4 atau ditandai "[to be verified]" (MME, Exomiser, Phenomizer, LIRICAL, dsb.).
E. **Notasi** `CLAUDE.md` §3 (q, x_i, |q|, ⟨q,x_i⟩, Z_i, t) konsisten di slide dan naskah.
F. **Naskah vs slide:** naskah mencakup semua 23 slide, urutan sama, tidak ada isi yang bertentangan.
G. **Kejelasan untuk Sensei:** slide yang terlalu padat, istilah tanpa penjelasan, keputusan yang diminta tidak jelas.

## Format keluaran
1. Ringkasan 4–6 kalimat: apakah deck siap dipresentasikan.
2. Tabel angka: slide | angka | sumber (path) | cocok/tidak.
3. Temuan diurutkan KRITIS / PENTING / MINOR, tiap temuan dengan lokasi (slide N / naskah baris), bukti, saran konkret.
4. Daftar perbaikan wajib sebelum presentasi.

## Aturan
- Independen: jangan menerima isi deck tanpa cek ke sumber. Tidak mengarang angka/DOI.
- Selesai bila berkas keluaran ada; laporan akhir berisi path keluaran dan 3–5 temuan teratas.
