# PR3 — Progress Report 3 untuk Sensei (fokus pekerjaan, TANPA venue), 2026-12-01

**Agen:** thread Claude (Opus). **Reviewer:** thread Antigravity terpisah, bukan Anda.
**Permintaan @avip:** progress report ke Sensei yang fokus pada pekerjaan: dari mana, sampai mana, masalah apa yang mau diselesaikan,
kontribusi apa, hasil sementara, apa yang masih kurang. **Venue, tenggat konferensi, dan nama konferensi TIDAK dibahas sama sekali**
(venue baru dibahas setelah Sensei menilai pekerjaannya OK). Juga jangan bahas aturan kelulusan/jadwal publikasi.

## Keluaran
- Deck: `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx` (slide **bahasa Inggris**, ±14–18 slide inti + lampiran).
- Generator baru: `presentations/generators/build_progress_report_3.js` (pola dan tema sama dengan `build_progress_report_2_wp1.js`;
  pakai `presentations/generators/package.json` yang ada).
- Naskah bicara **bahasa Indonesia**: `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md` (per slide, + daftar sumber tiap angka).
- Gambar baru (bila perlu) ke `experiments/figures/` dengan nama `_v1_2026-12-01`. Grafik = chart pptx native atau gambar dari data hasil yang ada.

## Alur cerita yang diminta
1. **Dari mana:** PR2 (WP1: definisi "langka" pada 1000G chr22 REAL, uji MAF). Lalu masukan asisten Sensei: fokus terlalu melebar →
   genomic similarity search = objek, **security = kontribusi utama**. Apa yang diubah karenanya (yang dibekukan/ditunda).
2. **Masalah:** rumah sakit ingin mencari pasien serupa (varian langka) tanpa membuka genom; bahkan keluaran 1 bit bisa disalahgunakan
   (probe 1 lokus, padding, group testing). Model ancaman: cloud, rumah sakit pemegang kunci, klinisi jahat.
3. **Pendekatan C1 (single-key, sebagai fondasi):** sirkuit BFV depth 1 untuk ambang Jaccard tanpa pembagian
   Z_i = (a+b)⟨q,x_i⟩ − a(|q|+|x_i|); kebijakan kueri: |q| dihitung ulang server, cek biner acak, w_min ≤ |q| ≤ w_max, τ_min, budget B;
   tata letak slot. Arah J1: multi-RS (CKG 3-of-3, Enc2Share + noise flooding, MPC 1 bit) — singkat saja, sebagai rencana.
4. **Kontribusi — ditulis jujur:** apa yang SUDAH ada di literatur (jangan klaim baru: offset Jaccard tanpa pembagian & hitung ulang |q| &
   probe pasca-hit = Shimizu 2015; cek biner acak tanpa ZK di BFV = EdalatNejad 2023; dua sisi terenkripsi di cloud = SQUiD 2024, Kim & Lauter 2015;
   BFV vs HE aditif = EdalatNejad 2023, Titus 2018; trade-off = Venkatesaramani 2023) vs apa yang tersisa sebagai kontribusi kita
   (desain gabungan + analisis (w_min, τ_min) untuk τ kecil pada varian langka nyata + temuan implementasi BFV SIMD + evaluasi terkontrol).
   Sumber: `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md`, usulan §3e.
5. **Hasil sementara** (setiap angka dengan label REAL/SYNTHETIC dan path):
   - WP1 + uji MAF (REAL): `experiments/results/wp1_maf_REAL_2026-11-15/`, `experiments/results/maf_validation_REAL_2026-11-24/`,
     gnomAD `experiments/results/maf_external_reference_REAL_2026-11-24/`, ClinVar `experiments/results/clinvar_chr22_REAL_2026-11-15/`.
   - Kelayakan BFV OpenFHE (SYNTHETIC): `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/` (rotasi, ukuran ct, waktu,
     kebocoran slot 1..n−1, masking ×e₀ gagal).
   - Aljabar serangan + urutan cek biner (SYNTHETIC): `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/` (+ addendum).
   - Temuan kebocoran (review independen, SYNTHETIC hitungan reviewer — sebut begitu): di C1 rumah sakit pemegang kunci mendapat c_i dan |q|
     dan bisa memulihkan sebagian besar q (`internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`); ρZ+s tidak layak;
     Paillier tanpa re-randomisasi membocorkan supp(x_i) (`internal_review/reviews/review_REFOCUS1_v7_recheck_v1_2026-12-01.md`).
   - WP1b (REAL) dan uji Paillier (SYNTHETIC): pakai hasil di `experiments/results/wp1b_carrier_REAL_2026-12-01/` dan
     `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/` HANYA bila catatan `.md` finalnya sudah ada; bila belum, tulis "in progress".
6. **Yang masih kurang:** belum ada hasil BFV pada data REAL; WP4a (similarity plaintext, ROC, kalibrasi τ) dan WP4 belum mulai;
   pilihan signature satu gen vs multi-gen dan ukuran kasus belum diputuskan; kebocoran c_i di C1 (diselesaikan di J1); bukti formal belum ditulis.
7. **Rencana berikutnya** (urutan kerja, tanpa venue/tanggal konferensi) dan **pertanyaan untuk Sensei**
   (mis. apakah fokus security dan posisi kontribusi yang sempit ini sudah tepat; apakah kebocoran c_i di single-key boleh diterima sebagai
   keterbatasan tahap awal; signature satu gen vs multi-gen).

## Sumber wajib dibaca
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (sumber utama), CLAUDE.md §3 dan §7 (2026-11-27),
deck PR2 dan naskahnya (`presentations/notes/Naskah_Progress_Report_2_v5_2026-11-24.md`).

## Aturan
- Angka hanya dari `experiments/results/` atau berkas review di atas (sebut path di naskah). Sitasi dari CLAUDE.md §4/§7 atau catatan lit2 v2.
- Hindari jargon berlebih; Sensei ahli information security, jadi bagian model ancaman dan kebocoran boleh teknis.
- Cek visual: render deck ke gambar dan periksa tiap slide (teks terpotong, tumpang tindih). Tidak commit/push. Jangan ubah berkas lain.

## Laporan
Path deck/naskah/generator; daftar slide (judul 1 baris); angka yang dipakai + sumbernya; bagian yang ditandai "in progress".
