# T2 — Verifikasi aljabar serangan, syarat τ_min, dan kebijakan kueri C1 (2026-11-27)

**Agen:** thread Claude (bukan penulis usulan REFOCUS1). **Reviewer berikutnya:** thread Antigravity terpisah.
Disetujui @avip ("mulai T0 dan T2", 2026-11-27). Tidak butuh data REAL; semua uji SYNTHETIC kecil. Tidak commit/push.

## Keluaran
- `experiments/scripts/attack_algebra_check.py` (Python standar + `fractions.Fraction`; tanpa dependensi baru).
- `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/`: catatan `attack_algebra_check_SYNTHETIC_2026-11-27.md` + keluaran JSON/teks skrip.
- Dokumentasi proses: transkrip + PNG via `experiments/scripts/terminal_capture.py` ke `experiments/figures/process_log_2026-11-27/` (CLAUDE.md §5D.7).
Jangan ubah berkas lain (termasuk usulan REFOCUS1, CLAUDE.md, dokumen kanonik).

## Baca dulu
- `research_management/reports/security_refocus_proposal_v1_2026-11-27.md` §3c + Lampiran B (klaim yang diuji; v2 sedang ditulis thread lain).
- `internal_review/reviews/review_REFOCUS1_security_refocus_v1_2026-11-27.md` (REV12, terutama T1 dan T5).
- `research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md` (desain C1 Q30).
- `CLAUDE.md` §3A–§3C (notasi, Guard 1/2, Z_i).

## Yang diverifikasi (turunkan sendiri dulu, lalu uji brute-force/eksak)
1. Probe satu lokus q = e_j: Z, J, dan b_i = x_ij untuk τ ≤ 1/|x_i|.
2. Padding "pasti nol" (q = {j} ∪ D, |q| = k): J = 1/(k + |x_i| − 1); syarat τ_min yang menahan untuk semua rekam (klaim: τ_min > 1/w_min).
3. Padding "pasti positif" dengan w_min (q = {j} ∪ R ∪ D, R ⊆ supp(x_i) \ {j}, |R| = r, |q| = u ≥ w_min, v = |x_i|): syarat
   r < τ(u+v)/(1+τ) ≤ r + 1, 0 ≤ r ≤ v − 1, u ≥ r + 1; kebutuhan v ≥ τ·w_min (REV12 T1); titik buta utilitas untuk v < τ·w_min.
   Nyatakan pengetahuan awal minimum yang dibutuhkan penyerang sebagai fungsi (τ, w_min, v).
4. Interaksi dengan Guard 2 (max(2aw, (b−a)w) ≤ (t−1)/2) untuk t ∈ {65537, 1032193}, w = w_max = 500: τ mana yang mungkin sekaligus.
5. Kebijakan Q30:
   a. Cek biner acak ⟦Σ r_j (q_j² − q_j)⟧ mod t: peluang lolos palsu untuk q non-biner (r_j seragam di Z_t, t prima), dan apakah ada q non-biner
      yang selalu lolos (mis. nilai yang memenuhi q² ≡ q mod t hanya 0, 1 — buktikan untuk t prima). Siapa mendekripsi hasil cek dan apa yang ia pelajari.
   b. |q| dihitung ulang server dari ⟦q⟧ (rotasi yang sama): apakah Z_i tetap depth 1; apakah norma kueri tetap rahasia dari cloud.
   c. Cek τ_min (a·w_min > b, plaintext publik) dan w_min ≤ |q| ≤ w_max (rahasia): di single-key siapa yang bisa memeriksanya dan apa yang bocor.
   d. Query Budget B: asumsi identitas/autentikasi klinisi dan sybil — cukup dinyatakan sebagai asumsi.
6. Mode A (OR kohort) dan Mode B: apa yang dibuka satu kueri probe (B_OR = OR_i x_ij; Mode B: kolom j untuk N pasien).

Uji: enumerasi lengkap untuk L kecil (mis. L ≤ 10, semua pasangan biner q, x dengan Guard 1) dan sampel acak untuk |x_i| ≤ 500 dengan Fraction;
semua klaim harus PASS atau dicatat sebagai salah dengan contoh tandingan. Label semua hasil **SYNTHETIC**.

## Laporan
Path berkas; tabel klaim → PASS/GAGAL (+ contoh tandingan); koreksi yang perlu masuk v2 usulan; hal yang masih [PERLU VERIFIKASI].
