# REV14 — Review independen T0 (cek literatur serangan probe, cek biner, angka HE aditif), 2026-11-27

**Agen:** thread Claude (bukan penulis; penulis = Antigravity `G45zv`). Read-only.
**Yang direview:** `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` (brief penulis: `research_management/task_specs/T0_lit_probe_attack_novelty.md`).
**Keluaran:** satu berkas baru `internal_review/reviews/review_T0_lit2_v1_2026-11-27.md`. Jangan ubah berkas lain. Tidak commit/push.

## Latar
Penulis Antigravity pernah mengarang PMCID (SYNC2: SQUiD, PrivGenDB; dan `PMC5558784` di `research_management/reports/slr_expansion_v2_2026-11-25.md`
ternyata artikel *indoor tanning* — dicek koordinator di Europe PMC). Koordinator sudah mengecek 5 DOI via Crossref dan cocok judul/penulis:
`10.56553/popets-2023-0091` (EdalatNejad et al., Private Collection Matching Protocols), `10.1186/1471-2105-16-S18-S6` (Shimizu et al.,
Privacy-preserving search for chemical compound databases), `10.7554/eLife.51810` (Edge & Coop), `10.1007/978-3-319-13039-2_16` (Pagnin et al.),
`10.1145/320064.320069` (Denning & Denning, The tracker). **DOI yang valid belum berarti isi yang diatribusikan benar.**

## Periksa (prioritas: klaim yang mengubah apa yang boleh diklaim C1)
1. **Buka teks penuh open access dan cocokkan isi persis** (bagian/algoritma/tabel yang disebut):
   - EdalatNejad et al. 2023 §6.3, Alg. 2/4/5: benarkah ada cek biner acak Σ r_i(z_i² − z_i) di BFV tanpa ZK-PoK dengan batas 1/(q−1),
     dan server menghitung ulang ukuran kueri? Apakah DB mereka plaintext di server?
   - Shimizu et al. 2015 (+ Additional File 1): Def. 1 offset Tversky/Jaccard tanpa pembagian? Alg. 1 Langkah 5b hitung ulang |q|? Teorema S1/Alg. S1
     rekonstruksi dari oracle 1 bit (≤ 2ℓ kueri)? NIZK per bit untuk kebineran? Angka 0,13–0,69 ms/rekam, secp192k1?
   - Edge & Coop 2020 (IBS probing/baiting); Ney et al. NDSS 2020 §VII; Guo et al. USENIX Security 2022 (SMIA pada PSI-CA): apa persisnya.
   - Pratapa & Essex 2024 §5.2–5.3 dan Tabel 5: siapa membangkitkan kunci, siapa mengenkripsi DB, siapa menghitung, 273 lokus @128-bit / 1.359 @256-bit,
     ±121 ms/rekam; konsistensi dengan `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md` §B (RS mendekripsi dan mendapat bit).
   - Salem et al. 2019 angka Paillier 2048-bit 27,5–52,6 ms/rekam pada L = 1000.
2. **Sampel identitas:** cek ≥ 15 DOI/PMCID/arXiv lain secara acak (Crossref / Europe PMC / arxiv.org), termasuk semua PMCID (5).
3. **Kesimpulan "sudah ada / sebagian / tidak ditemukan"** untuk Q1–Q3: apakah didukung bukti atau berlebihan; tandai mana yang hanya dari abstrak/pihak ketiga.
4. **Saran klaim aman C1** (bagian Suggestions/implikasi): apakah klaim "two-sided encrypted outsourcing", "trade-off privasi–utilitas", "komparasi
   BFV vs HE aditif" benar-benar belum ada di karya yang dikutip; sebut risiko klaim yang tersisa.
5. Klaim audit kode `github.com/mounikapratapa/SecureSPQ_Code` dan metadata `phe` v1.5.0 / `gmpy2` v2.3.2 (cek cepat).

## Format
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis/mayor/minor) + lokasi baris + bukti (URL, bagian) + usulan;
tabel "klaim → dicek → hasil". Tulis jelas mana yang Anda baca sendiri dan mana yang tidak bisa diakses.
