# REV27 — Review independen LEAK1 (kebocoran C1 ke RS pemegang kunci, latar REAL), 2026-12-06

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`). Penulis = thread Claude lain; Anda bukan penulisnya.
**Yang direview:** brief `research_management/task_specs/LEAK1_c1_keyholder_leakage_REAL.md`; skrip `experiments/scripts/leak1_c1_keyholder_leakage.py`,
`experiments/scripts/leak1_integrity_check.py`; hasil `experiments/results/leak1_c1_keyholder_REAL_bg_SYNTHETIC_spikein_2026-12-06/` (md, json, csv, data mentah gz,
`process_log/`); PNG 13–15 `…leak1…` di `experiments/figures/process_log_2026-12-06/`.
**Keluaran:** satu berkas baru `internal_review/reviews/review_LEAK1_c1_keyholder_v1_2026-12-06.md`. Jangan ubah berkas lain. Tidak commit/push.

## ⚠️ Batas CPU (benchmark latensi Paillier sedang berjalan ±3,4 jam)
Hanya baca berkas dan cek kecil: setiap perintah Python dengan `nice -n 19`, 1 thread, < 1 menit CPU. **Jangan menjalankan ulang LEAK1 penuh** atau MILP besar.
Bila menurut Anda run ulang penuh perlu, tulis itu sebagai rekomendasi di laporan.

## Periksa
1. **Model penyerang** sesuai brief dan CLAUDE.md §7 2026-12-01: RS pemegang kunci melihat semua Z_i satu kueri, tahu τ dan X miliknya; DB penuh vs 1 RS dari 3.
2. **Kebenaran aljabar:** pemulihan c_i dari Z_i dan |x_i|; |q| = max_i(−Z_i/a − |x_i|) (kapan gagal?); zero-row peeling; irisan; formulasi ILP (apakah benar hanya
   menyatakan "pulih" bila solusi unik/terbukti?). Cek ulang sebagian kecil baris `_per_query_loci.jsonl.gz` secara independen (numpy, kueri kecil).
3. **Definisi metrik:** "nol terbukti" atas lokus polimorfik di DB penyerang, "pulih penuh", d ≥ 2; apakah penyebutnya jujur; 10 MILP timeout diperlakukan sebagai batas bawah.
4. **Label & sampel:** kueri kasus = latar REAL + spike-in SYNTHETIC; non-kasus = REAL; seed tetap; tidak ada kebocoran dari split uji.
5. **Perbandingan dengan angka reviewer SYNTHETIC** (`internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`): selisih EAS L=4096 (15% vs 53–56%) dan ALL 1 RS
   (68% vs 98%) — apakah penjelasan "hanya 67–80% alel di lokus polimorfik" didukung data dan tidak dinyatakan sebagai penyebab tunggal.
6. **Klaim:** tidak ada klaim serangan baru; tabel "siapa melihat apa" Paillier konsisten dengan CLAUDE.md §4/§7 (EdalatNejad 2023); sitasi lain bertanda [PERLU VERIFIKASI].

## Format laporan
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis / mayor / minor), lokasi (berkas:baris), bukti, usulan; daftar angka yang aman dikutip di C1.
