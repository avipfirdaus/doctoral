# REV23 — Review independen pencarian literatur kasus sama (LIT3), 2026-12-04

**Agen:** thread review Antigravity, read-only. Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** `literature/notes/same_case_search_v1_2026-12-02.md` (brief `research_management/task_specs/LIT3_same_case_search.md`).

**Periksa:**
1. **Metadata:** setiap DOI di catatan dicek sendiri via Crossref (`https://api.crossref.org/works/<doi>`) atau Europe PMC; penulis, judul, venue, tahun, halaman cocok.
   Tulis daftar DOI yang Anda cek beserta hasilnya. Jangan menambah DOI/PMCID yang tidak Anda cek sendiri.
2. **Klaim isi:** untuk minimal 3 paper terdekat (PatDiscover 2025, Jagadeesh dkk. 2019, Akgün dkk. 2020) dan 3 lainnya pilihan Anda, buka teks (abstrak/teks penuh
   open access) dan cek deskripsi di tabel (data genotipe vs fenotipe/atribut, primitif, model kunci, siapa melihat hasil). Untuk PatDiscover, cek juga §5.4
   (apakah ada analisis kueri berulang / serangan probe) bila teks bisa dibuka.
3. **Kelengkapan:** apakah ada paper kasus sama yang terlewat (similar-patient / cohort discovery / matchmaking penyakit langka dengan HE/MPC/TEE, 2015–2026),
   termasuk sumber Jepang (IRUD, MGeND, J-matchmaking) dan Matchmaker Exchange privat. Hanya laporkan yang DOI-nya Anda cek.
4. **Kesimpulan:** daftar klaim "pertama" yang dilarang dan kalimat pembeda C1/J1 di catatan — apakah tepat, terlalu longgar, atau terlalu ketat.
   Konsisten dengan CLAUDE.md §4/§7 (daftar "jangan klaim" 2026-11-12, 2026-11-27, 2026-12-01, 2026-12-02).

**Keluaran:** satu berkas baru `internal_review/reviews/review_LIT3_same_case_v1_2026-12-04.md`: putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK), temuan bernomor
(kritis/mayor/minor) dengan baris, bukti (URL + tanggal akses), usulan perbaikan; tabel cek DOI; daftar paper terlewat (bila ada). Jangan ubah berkas lain. Tidak commit/push.
Laporan akhir: path berkas, putusan, jumlah temuan, paper terlewat paling penting.
