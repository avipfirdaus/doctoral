# REV33 — Review independen LEAK2 (2026-12-12)

**Reviewer:** Copilot (sesuai permintaan @avip; bukan Codex dan bukan pembuat eksperimen).
**Putusan:** **TERIMA DENGAN REVISI** — 0 kritis, 0 mayor, 2 minor.
**Cakupan:** `research_management/task_specs/LEAK2_keyholder_other_hospitals.md`, `experiments/scripts/leak2_c1_keyholder_other_hospitals_v1.py`, laporan/JSON/CSV dan process log pada `experiments/results/leak2_c1_keyholder_other_hospitals_REAL_bg_SYNTHETIC_spikein_2026-12-07/`, serta konteks LEAK1 dan Mayor B di review WP6c. Tidak mengubah artefak eksperimen atau naskah.

## Ringkasan

Analisis mengukur konsekuensi aljabar yang memang sudah ada pada model C1 single-key, bukan serangan baru. Rumus solusi satu ambang, syarat cukup keunikan, dan pemulihan dari dua nilai ambang berbeda benar. Implementasi membatasi solusi sesuai domain yang diminta, menjaga nilai sebenarnya dalam prior ketika tidak dikeluarkan prior, dan memiliki pengecekan silang yang berguna. Klaim utama laporan untuk prior maksimum seluruh tier didukung: median keunikan 100% pada keenam kombinasi tier × L; minimum antar-seed 19,2%–44,4% pada konfigurasi yang memiliki seed dengan `a+b` lebih kecil dari maksimum tier. Solusi unik pada prior `w500`/`tiermax` tidak salah; prior `khmax` memang dapat mengeluarkan kebenaran dan harus dibaca hati-hati.

**Kualifikasi label data:** latar 1000G adalah REAL, sedangkan baris kasus ClinVar yang ditanam adalah SYNTHETIC. Laporan menyebutnya benchmark terkontrol dan bukan data klinis; label tersebut konsisten.

## Temuan

### Minor

**m1 — Jelaskan cakupan prior `khmax` pada analisis DB uji.**

Pada `leak2_c1_keyholder_other_hospitals_v1.py:358–374`, `kh_wmax` dihitung dari `kh_idx` yang dibatasi oleh `idx`; ketika `dbn == "test"`, `idx` hanya berisi rekam split uji. Jadi angka `khmax` untuk DB uji memakai maksimum bobot rekam H1 di split uji, bukan maksimum seluruh data milik KH. Itu valid sebagai prior untuk sub-DB yang sedang dievaluasi, tetapi belum tentu merepresentasikan informasi KH pada deployment bila KH mengetahui semua rekam rumah sakitnya. Karena angka ini disebut “prior realistis” di laporan, mohon beri batasan cakupannya atau hitung ulang prior KH penuh untuk kasus DB uji. Angka utama `tiermax` dan kesimpulan matematis tidak terpengaruh.

**m2 — Samakan batas ketaksamaan di kalimat siap-kutip.**

Di laporan §7, “unique whenever `a+b` exceeds the largest record weight” adalah kondisi yang benar tetapi lebih ketat daripada proposisi yang dibuktikan. Kondisi cukup yang tepat dalam laporan §2 dan selftest adalah `a+b >= w_max` untuk prior `1 <= w <= w_max`. Untuk menghindari perbedaan saat mengutip di naskah, ubah menjadi “is at least the largest allowed record weight” atau tulis eksplisit `a+b >= w_max`. Jangan mengubah klaim bahwa ambang berbeda pada query yang sama menentukan pasangan secara unik.

## Validasi yang dilakukan

- **Matematika:** Enumerasi murni Python independen memeriksa 60.280 kombinasi kecil untuk proposisi keunikan satu ambang dan implikasi `a+b >= w_max`; semuanya lulus. Rumus dua ambang juga benar secara aljabar: determinan `a₁b₂ − a₂b₁` bukan nol bila `a₁/b₁ != a₂/b₂`.
- **Konsistensi artefak:** SHA-256 semua path input yang dicantumkan di JSON cocok (0 mismatch). Ringkasan JSON/CSV dan klaim angka laporan selaras; JSON mencatat 0 solusi salah untuk prior `w500`, `tiermax`, dan dua-τ, serta 728 solusi unik salah pada `khmax` ketika kebenaran berada di luar prior.
- **Bukti run yang tersedia:** Process log menyimpan sukses untuk selftest 2.735 kasus, run utama (seed 0 ekspor cocok; 120/120 confusion counts cocok; crosscheck seed 0 sebesar 60 query/21.136 pasangan), dan `--crosscheck`. Saya mencoba menjalankan ulang, tetapi Python yang tersedia di sesi ini tidak memiliki NumPy (`ModuleNotFoundError`), dan lokasi virtualenv tidak dapat dibaca. Karena itu saya tidak mengklaim reproduksi independen untuk run numerik penuh; artefak run dan log sebelumnya tetap tersedia untuk audit.
- **Batas interpretasi:** Pengukuran alel adalah upper-bound skenario dengan KH mengetahui query uji secara eksak dan memakai propagasi unit LEAK1; ia bukan batas atas kemampuan adversary umum. Laporan sudah menyatakan ILP, LD, dan query adaptif tidak diukur serta tidak membuat klaim rekonstruksi genom.

## Tindak lanjut

1. Perjelas cakupan `khmax` pada split uji seperti m1, atau hitung ulang jika yang dimaksud adalah seluruh rekam KH.
2. Perbarui kalimat siap-kutip mengikuti batas `a+b >= w_max` seperti m2.
3. Setelah perubahan, cek ulang angka `khmax` yang dikutip dan pastikan tidak ada interpretasi “serangan baru” atau “rekonstruksi genom”.

