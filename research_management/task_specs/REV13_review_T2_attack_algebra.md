# REV13 — Review independen T2 (aljabar serangan + uji cek biner OpenFHE), 2026-11-27

**Agen:** thread review Antigravity (`gemini-4-neon-xhigh`), read-only. Penulis = thread Claude `G0jo2`.
**Yang direview:**
- `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` (+ 2 JSON, `process_log/`).
- `experiments/scripts/attack_algebra_check.py`, `experiments/scripts/binary_check_order_openfhe.py` (venv `~/.venvs/doctoral-openfhe`).
- Brief penulis: `research_management/task_specs/T2_attack_algebra_check.md` (+ tambahan R1(a)–(c), bentuk cek v3, klaim Fiat–Shamir).
**Keluaran:** satu berkas baru `internal_review/reviews/review_T2_attack_algebra_v1_2026-11-27.md`. Jangan ubah berkas lain. Tidak commit/push.

## Periksa
1. Turunan dan tabel klaim (33 cek, 31 PASS, 2 FAIL disengaja): lemma bit = 1 ⇔ c ≥ ⌈τ(u+v)/(1+τ)⌉; r_min = ⌈max(τ(w_min+v)/(1+τ), τv)⌉ − 1;
   τ_min ketat (> 1/w_min, w_min ≥ 2) hanya memblokir c ≤ 1; contoh tandingan w_min = 20, τ = 1/19, v = 2, c = 2; Guard 2 per t.
2. Cek biner: hanya 0 dan 1 memenuhi q² ≡ q (t prima); peluang lolos 1/t; r dipilih setelah ⟦q⟧ dan disembunyikan; k = 3 untuk ≤ 2^−40;
   Fiat–Shamir k = 8 (t = 65537) / 7 (t = 1032193).
3. Uji OpenFHE: jalankan ulang skrip (atau subset yang masuk akal) dan cocokkan dengan JSON; periksa definisi "exact", "check-pass", "expected-pass",
   celah slot tak terpakai (L = 4096) dan Fix B (m = 1_L), urutan harfiah 0–1/20 vs (r⊙q)⊙(q−m) 20/20 pada t = 1032193, depth 1.
4. Klaim 5b: bila |q| dan |x_i| sama-sama dihitung ulang dengan rotasi penuh, semua slot berisi Z (kebocoran (a+b)c hilang) — saat ini hanya simulasi
   plaintext; nilai apakah klaim dan biayanya (rotasi per pasien) dinyatakan jujur.
5. Label SYNTHETIC, tidak ada angka ms yang disajikan sebagai benchmark, tidak ada klaim kebaruan, path dan PNG proses ada.

## Format
Putusan (TERIMA / TERIMA DENGAN REVISI / TOLAK); temuan bernomor (kritis/mayor/minor) dengan lokasi + bukti + usulan; tabel klaim → cek ulang Anda.
