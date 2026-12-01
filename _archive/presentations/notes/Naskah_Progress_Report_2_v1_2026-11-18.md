# Naskah Progress Report 2 (v1, 2026-11-18): WP1 — Definisi "langka" pada data 1000 Genomes asli

Deck: `presentations/progress_report/Progress_Report_2_v1_2026-11-18.pptx` (12 slide, termasuk 2 lampiran).
Semua angka bersumber dari `experiments/results/wp1_maf_REAL_2026-11-15/` (berlabel REAL).

---

## Slide 1 — Judul
Selamat siang, Sensei. Laporan ini merangkum hasil WP1: mengukur seperti apa varian "langka" (MAF < 1%) pada data VCF 1000 Genomes kromosom 22 yang sebenarnya, sebelum kita menjalankan benchmark enkripsi. Ada satu keputusan yang kami perlukan di akhir.

## Slide 2 — Mengapa WP1
Sebelum mengukur kinerja BFV atau MPC, kita perlu tahu berapa banyak varian aktif yang dimiliki tiap pasien (|x_i|). Angka ini menentukan ukuran vektor, dan juga apakah Guard 1 (vektor tidak kosong) dan Guard 2 (modulus plaintext) terpenuhi. Definisi "langka" juga tidak bisa diuji langsung pada 104 orang JPT, karena frekuensi di bawah 1% hanya berarti paling banyak 2 salinan alel.

## Slide 3 — Data
Kami memakai rilis v5b (bukan v5a seperti tertulis di naskah lama). Ukuran dan checksum-nya tercatat. Ada 2.504 sampel, GRCh37. Dari 1.103.547 record, didapat 1.055.454 SNP biallelic. Tiga tier: JPT (104), EAS (504), dan ALL (2.504). Perlu dicatat: JPT termasuk di dalam EAS, jadi uji EAS adalah uji sensitivitas, bukan replikasi independen.

## Slide 4 — Pipeline dan empat filter
Ada empat aturan untuk "langka": A1 memakai frekuensi referensi EAS (< 0,01); A2 memakai frekuensi global 1000G (< 0,01); B memakai frekuensi dalam tier sendiri (< 0,01); C memakai frekuensi dalam tier (≤ 0,02). Dari setiap kumpulan (pool) kami mengambil L varian secara acak, lima kali, dengan seed 42. Lalu tiap varian diberi kode 0/1.

## Slide 5 — Grafik median |x_i|
Grafik ini menunjukkan median jumlah varian aktif per pasien. Pola utamanya: angka ini kira-kira dua kali lipat ketika L naik dari 4096 ke 8192, di semua tier dan filter. Perbedaan antar tier terutama berasal dari pool yang berbeda. JPT berada sekitar 47–127, sedangkan ALL hanya 6–35.

## Slide 6 — Tabel lengkap
Tabel ini memuat median dan rentang min–maks dari repeat 0, serta jumlah record kosong pada lima repeat. Rentang tertinggi |x_i| yang kami amati adalah 238 (JPT, A2, L = 8192). Jadi semua di bawah w_max = 500.

## Slide 7 — Guard 1 dan Guard 2
- **Guard 1:** Record kosong hanya muncul di tier ALL. Pada L = 4096 jumlahnya 0–26 tergantung filter dan repeat; pada L = 8192 juga ada, tetapi hanya 0–2. JPT dan EAS tidak punya record kosong. Ini berarti record kosong harus dibuang dari indeks atau panel diubah sebelum benchmark.
- **Guard 2:** Dengan maksimum 238 < 500, t = 65.537 aman untuk panel ini. t = 1.032.193 tetap default karena memberi ruang pengaman lebih besar.
- **Catatan:** bobot query |q| belum diukur di WP1. Batas w_max juga berlaku untuk query, jadi ini perlu diukur berikutnya.

## Slide 8 — Temuan
Dua pasang filter ternyata identik: A1 dan B di EAS (pool 198.241, median sama), serta A2 dan B di ALL (pool 880.724). Penyebabnya: frekuensi INFO dihitung dari sampel yang sama dengan yang kami uji. Yang lebih penting, aturan memilih L secara acak mengendalikan besar vektor, bukan hanya filternya. CLAUDE.md mensyaratkan panel harus menyisakan slot untuk lokus spike-in ClinVar (untuk WP4a), dan pengambilan acak tidak menjamin hal itu.

## Slide 9 — Keputusan yang diperlukan (gerbang a)
Usulan kami: JPT dan EAS memakai A1 (EAS_AF < 0,01); ALL memakai A2 (AF global < 0,01). Kedua filter memakai frekuensi referensi populasi, bukan frekuensi dalam kohort yang diuji, sehingga aturan tidak bergantung pada kohort uji.

Dua keputusan tambahan:
1. **Record kosong di ALL:** (a) buang dari indeks — ini yang kami sarankan; atau (b) keluarkan ALL dari benchmark Tahun 1.
2. **Aturan panel L:** tetap acak dari pool, atau sisihkan slot untuk lokus spike-in ClinVar. Kami menyarankan slot tersisihkan, dan keputusan ini diambil sebelum matriks carrier dibangun.

## Slide 10 — Langkah berikutnya
1. Membangun matriks carrier sekali dengan numpy ke `data/processed/`. Saat ini masih Python murni dan butuh sekitar 46 menit untuk ALL.
2. WP4a: menyisipkan spike-in ClinVar, membandingkan ROC Jaccard, Hamming, dan cosine, serta mengkalibrasi τ pada data terpisah. Ini bergantung pada aturan L.
3. Benchmark BFV masih SINTETIK. Akan dijalankan ulang dengan data REAL setelah dua keputusan di atas.
4. Mengukur |q| pada sampel query.

## Slide 11–12 — Lampiran
Tangkapan layar proses (01, 05, 06, 07) dibuat dengan `experiments/scripts/terminal_capture.py` dan disimpan di `experiments/figures/process_log_2026-11-15/`. Run ALL memakai Python murni dan memakan sekitar 46 menit.

---

## Penutup
Keputusan yang kami butuhkan hari ini: (1) setuju dengan usulan filter A1/A2, (2) pilih opsi untuk record kosong di ALL, dan (3) pilih aturan panel L.
