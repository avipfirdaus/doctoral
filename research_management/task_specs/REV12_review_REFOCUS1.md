# REV12 — Review independen usulan fokus ulang security (REFOCUS1), 2026-11-27

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`), read-only. Penulis berkas = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** `research_management/reports/security_refocus_proposal_v1_2026-11-27.md` (brief penulisan:
`research_management/task_specs/REFOCUS1_security_refocus_proposal.md`).
**Keluaran:** satu berkas baru `internal_review/reviews/review_REFOCUS1_security_refocus_v1_2026-11-27.md`. Jangan ubah berkas lain. Tidak commit/push.

## Konteks keputusan @avip (2026-11-27)
- Asisten Sensei: fokus terlalu melebar; genomic similarity search = objek, kontribusi dominan = security (lab bidang infosec).
- Usulan harus mencakup 3 tahun (C1, J1, C2, J2, J3).
- C1: submit dan sebisa mungkin accepted di semester 1 (notifikasi ≤ ±akhir Mar 2027); J1 di semester 2 (Apr–Sep 2027); minimal C1 + J1 terbit dalam tahun 1.
- "Published" (Q29) = muncul di IEEE Xplore / Springer LNCS / Scopus, bukan saat presentasi. ICCE-TW 2027 = cadangan.

## Yang harus diperiksa
1. **Aljabar serangan** (§3c dan Lampiran B): probe satu lokus, padding "pasti nol" (syarat τ_min > 1/w_min), padding "pasti positif"
   (τ|x_i| − 1 ≤ r < τ(|x_i| + 1)), akibatnya untuk Teorema 1, Mode A/B. Turunkan ulang sendiri dan sebut setiap kesalahan atau asumsi tersembunyi
   (mis. j ∉ R, R ⊆ supp(x_i), Guard 1/2, apakah penyerang bisa memilih τ bebas).
2. **Model ancaman dan sketsa bukti** (§3a): apakah fungsionalitas ideal, pihak, kolusi, dan komposisi CKG → Enc2Share + flooding → MP-SPDZ
   dinyatakan konsisten dengan CLAUDE.md §3D dan risiko IND-CPA^D (§4 #10 Cheon 2024, Checri 2024). Apa yang kurang supaya bisa ditulis sebagai bukti.
3. **Venue C1** (§5, Lampiran A): **buka sendiri** URL resmi untuk minimal ACNS 2027 (cycle 2 + HybridPETs), IFIP SEC 2027, ICCE-TW 2027, AsiaCCS 2027,
   dan cocokkan tenggat, notifikasi, tanggal konferensi, penerbit. Catat setiap selisih. Periksa logika rekomendasi terhadap kriteria waktu di atas,
   termasuk larangan submit ganda dan titik keputusan ±2 Des 2026 / ±15 Jan 2027.
4. **Peta 3 tahun dan pemisahan C1/J1** (§4, Lampiran C): aturan lulus CLAUDE.md §2, >70% materi baru di J1, kelayakan J1 terbit ≤ Sep 2027.
5. **WP dan gerbang** (§6, Lampiran D): apakah pembekuan masuk akal dan tidak membuang prasyarat (mis. WP1b, Guard 1/2, label REAL/SYNTHETIC).
6. **Disiplin sumber:** setiap angka harus punya path di `experiments/results/` (cek path-nya ada dan angkanya cocok); sitasi hanya dari
   CLAUDE.md §4 atau bertanda [PERLU VERIFIKASI]; tidak ada DOI/PMCID karangan. Klaim kebaruan serangan tidak boleh muncul.

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor dengan tingkat (kritis / mayor / minor), lokasi (baris), bukti, dan usulan perbaikan;
tabel cek venue (klaim vs situs resmi, URL, tanggal akses). Jangan menulis ulang usulan.
