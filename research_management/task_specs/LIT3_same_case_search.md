# LIT3 — Pencarian literatur "kasus yang sama": pencarian pasien serupa genomik terenkripsi untuk penyakit langka, 2026-12-02

**Permintaan @avip:** "Referensi jurnal dengan case yang sama dengan saya ada gak, carikan."
Kasus @avip: mencari **pasien penyakit langka yang mirip secara genetik (berbagi varian langka)** di **banyak rumah sakit**, dengan data/kueri
terenkripsi (HE/MPC/TEE), keluaran minimal (bit/ambang), dan analisis kebocoran.

**Sudah diketahui (jangan ulang, cukup tandai "sudah ada"):** lihat `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`,
`research_management/reports/slr_expansion_v2_2026-11-25.md`, `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md`, CLAUDE.md §4.
Termasuk: Jagadeesh 2017 (Science), Wang 2015 (CCS), Asharov 2018, Salem 2019, Shimizu 2015, Pratapa & Essex 2024, Zhu 2022, Namazi 2025,
SQUiD 2024, Kim & Lauter 2015, PRISM 2025, Woods 2023, EdalatNejad 2023, SF-Relate 2024.

**Cari yang BARU** (fokus 2022–2026, juga yang lebih lama bila sangat dekat): kata kunci mis. privacy-preserving / secure similar patient query,
genomic matchmaking, Matchmaker Exchange privacy, rare disease patient matching encrypted, federated rare variant sharing, secure genotype
similarity, homomorphic encryption patient similarity, Beacon + similarity, iDASH similar patient track, multi-hospital genomic search.
Sumber: Google Scholar, PubMed/Europe PMC, Semantic Scholar/OpenAlex (termasuk citation chaining maju dari Wang 2015, Asharov 2018,
Jagadeesh 2017, Salem 2019, PRISM 2025), dblp, IACR ePrint, arXiv/bioRxiv.

**Keluaran:** `literature/notes/same_case_search_v1_2026-12-02.md` (bahasa Indonesia):
1. Ringkasan 5 baris: apakah ada paper dengan kasus yang SAMA persis; mana 3 paling dekat.
2. Tabel per paper: sitasi lengkap + DOI (**wajib dicek Crossref sendiri**, tulis "dicek"; tanpa DOI terverifikasi = jangan tulis DOI),
   tahun, venue, data (genom? varian langka? penyakit langka?), multi-RS?, primitif (HE/MPC/TEE/DP), metrik kemiripan, keluaran, model ancaman,
   tingkat kedekatan (Sama / Sangat dekat / Dekat / Jauh) + alasan 1 kalimat, sumber dibaca (teks penuh / abstrak).
3. Dampak ke klaim kebaruan @avip (apa yang tidak boleh diklaim), tanpa overclaim.
Tidak mengubah berkas lain. Tidak commit/push. Laporkan path + ringkasan.
