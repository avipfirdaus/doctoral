# REV31 — Review independen WP6a (baseline "c_i ≥ 1" + generator C1 v4), 2026-12-07

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/WP6a_baseline_and_c1_generators_v4.md` (baca juga temuan M4/M6/M7/M8 di `internal_review/reviews/review_WP6_C1_mock_review_v1_2026-12-07.md` dan m1–m5 di `review_WP5c_idle_remeasure_v1_2026-12-07.md`).
- Baseline: `experiments/scripts/wp6a_shared_variant_baseline_v1.py`, hasil `experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07/`.
- Generator: `scripts/figures/generate_c1_{tables,figures}_v4.py` (bandingkan dengan v3), keluaran `experiments/results/c1_tables_v4_2026-12-07/`, `figures/C1_*_v4_2026-12-07.{svg,pdf,png}`.
- Alat: `experiments/scripts/wp6a_c1_numbers_diff_v3_v4_v1.py`, `experiments/scripts/wp6a_internal_code_tamper_v2.py`; PNG proses 56–60 di `experiments/figures/process_log_2026-12-07/`.
**Keluaran:** satu berkas baru `internal_review/reviews/review_WP6a_baseline_generators_v4_v1_2026-12-07.md`. Jangan ubah berkas lain. Tidak commit/push. Tidak memasang paket. Semua run `OMP_NUM_THREADS=1 nice -n 19`, keluaran ulang ke folder sementara (jangan menimpa berkas repo).

## Periksa
1. **Baseline benar dan jujur:** skrip memakai split/seed/kasus WP4a yang sama tanpa mengubah skrip WP4a (cek sha256); reproduksi angka WP4a; telusuri sendiri ≥ 15 angka tabel baseline (AUC c_i, TPR/FPR c ≥ 1, ketidaksesuaian Z vs c ≥ 1) ke CSV/JSON; benarkan klaim "semua ketidaksesuaian = c ≥ 1 tetapi Z < 0" (Guard 1). Tidak ada kebocoran uji→kalibrasi; JPT ⊂ EAS ditangani seperti WP4a. Label REAL bg + SYNTHETIC spike-in.
2. **Generator v4:** hanya perubahan yang disengaja (jalankan diff v3 vs v4 sendiri); ≥ 25 sel acak T1–T4 dan ≥ 15 titik gambar ditelusuri ke sumber; headroom dari run idle 2026-12-07 benar; kolom T2 baru benar; KH vs "hospital" di T3 konsisten dengan model ancaman (BFV: KH memegang kunci; Paillier: klinisi memegang kunci); notasi tebal; rujukan `Table~\ref{…}`/`Fig.~\ref{…}`; tidak ada kode internal/"RS"/"Table 3".
3. **Reprodusibilitas:** dua run generator → sha256 sama (kecuali path yang dicatat); tamper test v2 benar-benar gagal (exit ≠ 0) bila satu nilai input diubah di salinan sementara.
4. **Kelayakan cetak:** PNG F1–F4 tanpa teks terpotong/tumpang tindih (khususnya perbaikan posisi span teks), font ≥ 8 pt, terbaca hitam-putih; lebar T2 (estimasi 508,7 pt ≤ 516 pt) masuk akal.
5. Tidak ada klaim baru, nama venue, nama alat/agen AI di keluaran.

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis/mayor/minor), lokasi, bukti, usulan; tabel sampel angka yang dicek.
