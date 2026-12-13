# Rencana hemat token (disetujui @avip 2026-12-13)
1. Konteks otomatis kecil: log CLAUDE.md §7 lama masuk `research_management/reports/CLAUDE_md_log_archive_*`; hanya aturan tetap tetap di CLAUDE.md. Log baru ditulis ringkas (≤ 10 baris per sesi), detail ke STATUS.md atau laporan.
2. Model: tugas mekanis (kompilasi, tambalan LaTeX, regenerasi tabel/gambar, commit) = Sonnet medium/high. Opus hanya untuk review dan analisis keamanan.
3. Brief = berkas di `research_management/task_specs/`; thread diberi path, bukan teks panjang.
4. Laporan thread ≤ 15 baris: apa berubah, path hasil, angka kunci, yang belum beres. Koordinator tidak membuka keluaran penuh.
5. Satu putaran review per paket; tambalan kosmetik tidak direview ulang.
6. Cek kuota agen (satu pesan pendek) sebelum menugaskan; jangan menjadwalkan thread yang kuotanya habis.
7. Baca berkas besar sebagian (`grep`, `sed -n`, `--limit`); jangan baca ulang naskah/log utuh.
8. Satu thread per pekerjaan; tutup setelah commit disetujui.
