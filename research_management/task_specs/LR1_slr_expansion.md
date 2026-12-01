# Brief LR1 — Antigravity: Perluasan SLR untuk Validasi Novelty (mode riset)

> Pemilik riset: `@avip`. Dikirim 2026-11-10 sebagai sesi Antigravity mandiri (bukan bagian koordinator).
> Pasangannya: Claude mengerjakan validasi klaim mendalam di
> `experiments/results/novelty_validation_v1_2026-11-10.md`. Codex akan mereview hasil kalian berdua nanti.

## Tujuan
Memperbanyak literatur yang **belum** ada di repo, khususnya yang bisa mengancam klaim novelty kita.
Daftar yang sudah ada (jangan diulang kecuali ada temuan baru): CLAUDE.md §4 dan 15 paper di
`SLR_Research_Gap_Analysis.md` §2 (PRISM, PGSSQ, Namazi, Saleem ×2, SecurED, SQUiD, SF-Relate, Bataa,
Al Aziz, Geva, SEDASGX, Sav, Zhu 2022, PrivGenDB, FAMHE, Ayoz, Pratapa & Essex, edaBits, MP-SPDZ).

## Klaim yang diuji (MASTER_RESEARCH_PLAN.md §1)
1. Ambang **Jaccard** privat atas vektor varian langka (C1).
2. Cross-multiplication **tanpa pembagian** untuk uji rasio/ambang di BFV/BGV, depth 1.
3. Rilis **hanya 1 bit keputusan**, bukan skor.
4. **Multiparty BFV + decryption-to-shares + ekstraksi bit di MPC** (hybrid HE→MPC).
5. **Query Budget B + batas kebocoran** di bawah serangan LD/Beacon.

## Ruang pencarian (2010–2026; prioritaskan 2019–2026)
- Venue: IEEE TDSC, TIFS, S&P, CCS, USENIX Sec, NDSS, PoPETs, CRYPTO/EUROCRYPT/ASIACRYPT (untuk primitif),
  Bioinformatics, BMC Bioinformatics/BMC Med Genomics (iDASH), Genome Research, Genome Biology, Nature Comms,
  JAMIA, IEEE JBHI, J. Biomed. Inform., Comput. Biol. Med., IEEE Access, JISA, Computers & Security, arXiv/ePrint.
- Contoh kata kunci (gabungkan): "privacy-preserving Jaccard", "private set similarity", "PSI cardinality similarity",
  "threshold PSI", "secure similar patient query", "genomic similarity homomorphic encryption",
  "rare variant matching privacy", "Matchmaker Exchange privacy", "homomorphic comparison threshold BFV",
  "HE to MPC conversion / share conversion", "threshold FHE decryption to shares", "beacon attack query budget",
  "differential privacy genomic beacon", "iDASH secure genome analysis competition".
- Wajib dicek: Salem et al. PoPETs 2019 (rujukan [13] Pratapa & Essex), EsPRESSo/Blundo–De Cristofaro–Gasti
  (private Jaccard via PSI-CA), kompetisi iDASH yang relevan, Matchmaker Exchange / GA4GH privasi.

## Aturan
1. **Jangan mengarang.** Setiap entri harus punya DOI atau URL arXiv/ePrint yang benar-benar Anda buka.
   Jika tidak bisa diverifikasi, tulis `[PERLU VERIFIKASI]` dan alasannya.
2. Bedakan apa yang Anda baca: `abstrak` / `teks penuh`.
3. **Hanya menulis satu berkas:** `research_management/reports/slr_expansion_v1_2026-11-10.md`.
   Jangan mengubah dokumen kanonik, skill, atau `papers/`. Tidak membuat gambar/pptx. Tidak commit/push.
4. Notasi kita: q, x_i, |q|, Z_i, a/b sebagai parameter kueri (jangan menulis "threshold agreed by hospitals").

## Format keluaran
1. Ringkasan 5 kalimat: klaim mana yang paling terancam.
2. Tabel paper baru: `# | Penulis, tahun, judul | Venue (kuartil bila tahu) | DOI/URL | Dibaca (abstrak/penuh) |
   Primitif | Metrik kemiripan | Output (skor/bit/ID) | Klaim kita yang terdampak (1–5) | Ancaman (tinggi/sedang/rendah) | Catatan`.
3. Per klaim 1–5: paper paling dekat dan apa yang masih membedakan kita (atau "tidak ada pembeda").
4. Daftar yang gagal diverifikasi.
5. Usulan (bukan perubahan langsung) untuk SLR_Research_Gap_Analysis.md.
