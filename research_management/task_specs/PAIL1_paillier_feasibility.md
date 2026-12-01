# PAIL1 — Uji kelayakan kecil Paillier (tanpa OU), 2026-12-01

**Agen:** thread Claude (Sonnet). **Reviewer hasil:** thread Antigravity terpisah, bukan Anda.
**Keputusan @avip (Q33, 2026-12-01):** pasang `phe`/`gmpy2` di venv proyek terisolasi, lalu cukup uji kelayakan kecil Paillier dulu.
Okamoto–Uchiyama TIDAK dikerjakan. WP4b penuh (komparasi lengkap) BELUM dijalankan; itu menunggu venue C1 dan review independen
skema randomisasi keluaran.

## Langkah
1. Buat venv baru `~/.venvs/doctoral-paillier` (terpisah dari `~/.venvs/doctoral-openfhe`; jangan sentuh venv itu atau Python sistem).
   Pasang `phe` dan `gmpy2` (catat versi pastinya; dari catatan T0, `phe` 1.5.0 / `gmpy2` 2.3.2). Pastikan `phe` memakai backend gmpy2.
2. Tulis `experiments/scripts/paillier_feasibility.py` (path relatif repo, `argparse`, seed tetap). Hanya data SINTETIS:
   - Kunci 3072-bit; klinisi memegang kunci (pola Shimizu 2015 / Titus 2018): klinisi mengenkripsi ⟦q_j⟧ per lokus, RS menghitung
     ⟦⟨q,x_i⟩⟧ = Σ_{j ∈ supp(x_i)} ⟦q_j⟧ di atas x_i plaintext miliknya, lalu ⟦Z_i⟧ = (a+b)⟦⟨q,x_i⟩⟧ − a(|q|+|x_i|)
     (|q| dikirim terenkripsi oleh klinisi; RS mengalikan dengan konstanta dan menambah plaintext).
   - Vektor biner sintetis L ∈ {4096, 8192}, bobot |q|, |x_i| dalam rentang langka (mis. 20–250), τ = 1/5 dan 1/10 (ilustratif, bukan klinis).
   - Cek kebenaran: dekripsi Z_i (pemetaan bertanda mod n) harus sama persis dengan Z_i plaintext dan bit 1(Z_i ≥ 0) sama untuk ≥ 20 pasang.
   - Ukur (dengan `OMP_NUM_THREADS=1`, ≥ 5 ulangan, median dan rentang): KeyGen; enkripsi kueri L lokus; evaluasi per rekam; dekripsi;
     ukuran ciphertext (byte) dan ukuran kueri total.
   - JANGAN implementasikan randomisasi keluaran (ρZ + s) atau perbandingan interaktif: itu menunggu review independen. Cukup catat sebagai TODO.
3. Simpan hasil ke `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/` (catatan `.md` + JSON, label SYNTHETIC, versi pustaka,
   CPU, parameter). PNG proses ke `experiments/figures/process_log_2026-12-01/` via `experiments/scripts/terminal_capture.py`.
4. Jangan bandingkan dengan BFV di kesimpulan selain menyebut angka BFV yang sudah ada beserta path-nya
   (`experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`); perbandingan adil = WP4b nanti.

## Aturan
- Tidak commit/push. Tidak mengubah berkas lain di repo. Tidak memasang apa pun di luar venv baru.
- Angka hanya dari run Anda sendiri. Sitasi hanya dari CLAUDE.md §4/§7 atau [PERLU VERIFIKASI].

## Laporan
Path skrip/hasil; versi pustaka; tabel waktu dan ukuran; hasil cek kebenaran; hal yang belum diuji.
