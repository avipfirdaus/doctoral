# REV30 — Review independen WP5c (ukur ulang latensi idle + generator v3), 2026-12-07

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/WP5c_idle_latency_remeasure.md` (termasuk revisi syarat mesin 2026-12-07 dan tambahan "tanpa kode internal");
laporan `experiments/results/wp5c_idle_remeasure_2026-12-07/` (laporan v1, perbandingan latensi, process_log, sampel mesin);
hasil `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/` dan `experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/`;
pembungkus `experiments/scripts/wp5c_paillier_idle_wrapper_v1.py`, uji `experiments/scripts/wp5c_internal_code_tamper_v1.py`;
generator `scripts/figures/generate_c1_{tables,figures}_v3.py` (bandingkan dengan v2 yang sudah diterima REV29b) dan keluaran `experiments/results/c1_tables_v3_2026-12-07/`, `figures/C1_*_v3_2026-12-07.*`;
PNG 38–53 di `experiments/figures/process_log_2026-12-07/`.
Pembanding: run 2026-12-06 (WP4 v4, WP4b-A v2) dan WP5a v2.
**Keluaran:** satu berkas baru `internal_review/reviews/review_WP5c_idle_remeasure_v1_2026-12-07.md`. Jangan ubah berkas lain. Tidak commit/push.

## Batas CPU
Tidak ada benchmark ulang. Pemeriksaan ringan saja (`OMP_NUM_THREADS=1 nice -n 19`), keluaran ke folder sementara. Jangan memasang paket.

## Periksa
1. Skrip kanonik tidak berubah (sha256 = run 12-06) dan argumen sama; pembungkus Paillier hanya mengganti konstanta path BFV — benarkah tidak ada perubahan logika atau timing?
2. Kondisi mesin: sampel per menit konsisten dengan klaim (si/so, MemAvailable, swap, majflt, CPU/wall); apakah run layak disebut "idle" menurut syarat brief revisi
   (tanpa swapping aktif, MemAvailable ≥ 8 GiB; governor powersave dan swap lama yang menganggur dicatat).
3. **Perubahan kriteria idle di generator v3** (perubahan logika): adil dan tidak menyesatkan? Kontrol negatif dengan input 12-06 benar menulis "not idle"?
4. Verifier: BFV ALL PASS, Paillier VERIFY PASS, mismatch 0 (plaintext dan Paillier ↔ BFV idle). Jalankan ulang verifier bila ringan.
5. Angka v3 vs sumber idle: sampel ≥ 25 sel T3/F3 + ≥ 10 sel lain; satu basis N × mean; non-latensi identik dengan v2.
6. Teks bebas kode internal (WP/REV/PATCH/LEAK1/C1) di .tex, keterangan, SVG/PDF metadata; uji tamper bekerja.
7. Reprodusibilitas generator v3 (dua run → sha256 sama).
8. Catatan sisa: teks template laporan Paillier v2 yang masih menyebut kondisi 12-06 (§5, §9, §11) — apakah menyesatkan?

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis/mayor/minor), lokasi, bukti, usulan; tabel sampel angka.
