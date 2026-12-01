# T0 — Cek literatur: kebaruan serangan probe 1 bit, cek biner acak, dan angka HE aditif (2026-11-27)

**Agen:** thread Antigravity (`gemini-4-neon-xhigh`). **Reviewer berikutnya:** thread Claude terpisah.
**Keluaran:** satu berkas baru `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` (Bahasa Indonesia; kutipan pendek boleh bahasa asli).
Read-only di luar berkas itu. Tidak commit/push. Tidak butuh data. Disetujui @avip ("mulai T0 dan T2", 2026-11-27).

## Konteks (baca dulu)
- `research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md` (keputusan @avip Q30: C1 = desain sistem + komparasi
  BFV vs HE aditif; serangan probe hanya motivasi).
- `research_management/reports/security_refocus_proposal_v1_2026-11-27.md` §3c dan Lampiran B (aljabar serangan) — v2 sedang ditulis thread lain.
- `CLAUDE.md` §4 (sitasi terverifikasi; #9 Pratapa & Essex 2024, #10 Salem 2019, Raisaro 2017, Venkatesaramani 2023, Cheon 2024, Checri 2024) dan §7 2026-11-12.

## Pertanyaan
1. **Serangan probe pada oracle ambang 1 bit:** apakah sudah ada karya yang menunjukkan bahwa kueri satu lokus (q = e_j), kueri berpadding
   (lokus yang hampir pasti 0, atau lokus yang diketahui dibawa target), atau kueri keanggotaan (Mode A ≈ Beacon) pada *similarity threshold query*
   / *decision oracle* genomik membuka alel atau keanggotaan? Cari di: serangan Beacon (Shringarpure & Bustamante 2015, von Thenen 2019, Raisaro 2017,
   Ayoz 2021, Venkatesaramani 2023), *query auditing* / *query restriction* (statistical databases), *threshold PSI* (Ghosh–Simkin), SPQ
   (Salem 2019, Pratapa & Essex 2024 — apa batasan kueri dan asumsi "0 atau 1 rekam cocok" mereka), Jaccard/MinHash privat.
   Untuk tiap karya: apa yang persis ditunjukkan, seberapa dekat dengan serangan kita, dan kesimpulan: **sudah ada / sebagian / tidak ditemukan**.
2. **Penegakan kebijakan kueri dalam HE:** prior art untuk (a) cek biner acak ⟦Σ r_j (q_j² − q_j)⟧ atau validasi *well-formedness* input terenkripsi
   tanpa ZK-PoK, (b) server menghitung ulang |q| dari ciphertext, (c) τ_min / w_min / query budget sebagai pertahanan di sistem SPQ/Beacon.
3. **Angka HE aditif (Paillier / Okamoto–Uchiyama) yang sudah terbit** untuk uji ambang kemiripan pasien atau set similarity: ukuran kunci, ms per rekam,
   ukuran ciphertext, jumlah rekam/lokus, perangkat keras. Pratapa & Essex 2024 dulu (teks penuh CC BY 4.0, kode `github.com/mounikapratapa/SecureSPQ_Code`).
   Catat juga pustaka Python yang lazim (python-phe, gmpy2) hanya sebagai info.

## Aturan sumber (wajib — pelanggaran pernah terjadi di SYNC2)
- Setiap DOI/PMCID/arXiv yang Anda tulis **harus Anda cek sendiri** via `api.crossref.org`, Europe PMC, atau arxiv.org, dan tandai "dicek <tanggal>".
  Bila tidak bisa dicek: jangan tulis pengenalnya, tulis **[PERLU VERIFIKASI]**.
- Bedakan: dibaca teks penuh / hanya abstrak / hanya dari kutipan pihak ketiga. Angka hanya dari teks yang Anda baca, dengan lokasi (bagian/tabel/halaman).
- Jangan menyimpulkan "tidak ada prior art" dari pencarian yang dangkal: tulis kueri pencarian dan basis data yang dipakai.

## Laporan
Path berkas; untuk setiap pertanyaan 1–3: kesimpulan satu baris + karya terdekat; daftar yang [PERLU VERIFIKASI]; implikasi untuk C1 (apa yang aman diklaim).
