# Naskah Progress Report 2 (v2, 2026-11-18): WP1 dan proses similarity search

Deck: `presentations/progress_report/Progress_Report_2_v2_2026-11-18.pptx` (23 slide: 10 slide WP1, 11 slide proses similarity search, 2 lampiran).
Angka WP1 berlabel REAL (`experiments/results/wp1_maf_REAL_2026-11-15/`). Angka contoh pada proses similarity search adalah **ilustrasi hitungan tangan**, bukan hasil eksperimen. Hasil nyata baru ada setelah WP4a.

---

## Bagian A — WP1 (slide 1–10)

**Slide 1 — Judul.** Laporan ini merangkum WP1: mengukur varian "langka" pada data 1000 Genomes kromosom 22 yang sebenarnya, sebelum benchmark enkripsi. Ada satu keputusan yang dibutuhkan di akhir.

**Slide 2 — Mengapa WP1.** Sebelum mengukur BFV atau MPC, kita perlu tahu berapa varian aktif tiap pasien (|x_i|). Angka ini menentukan ukuran vektor dan apakah Guard 1 dan Guard 2 terpenuhi. "Langka" (MAF < 1%) tidak bisa diuji langsung pada 104 orang JPT.

**Slide 3 — Data.** Rilis v5b, 2.504 sampel, GRCh37. Dari 1.103.547 record didapat 1.055.454 SNP biallelic. Tiga tier: JPT (104), EAS (504), ALL (2.504). JPT termasuk di dalam EAS, jadi uji EAS adalah uji sensitivitas, bukan replikasi.

**Slide 4 — Pipeline dan empat filter.** A1: frekuensi referensi EAS < 0,01. A2: frekuensi global 1000G < 0,01. B: frekuensi dalam tier < 0,01. C: frekuensi dalam tier ≤ 0,02. Dari tiap pool diambil L varian secara acak, lima kali, seed 42.

**Slide 5 — Grafik median |x_i|.** Median kira-kira dua kali lipat saat L naik dari 4096 ke 8192 di semua tier dan filter. JPT berada sekitar 47–127; ALL hanya 6–35.

**Slide 6 — Tabel lengkap.** Median, min–maks (repeat 0), dan jumlah record kosong pada lima repeat. Maksimum |x_i| di semua run = 238 (JPT, A2, L = 8192), di bawah w_max = 500.

**Slide 7 — Guard 1 dan Guard 2.** Guard 1: record kosong hanya ada di ALL: 0–26 pada L = 4096 dan 0–2 pada L = 8192 (lihat koreksi di CLAUDE.md §7 2026-11-18). JPT dan EAS tanpa record kosong. Usulan: buang dari indeks. Guard 2: maksimum 238 < 500, jadi t = 65.537 aman untuk panel ini; t = 1.032.193 tetap default. Bobot query |q| belum diukur.

**Slide 8 — Temuan.** A1 dan B identik di EAS (pool 198.241). A2 dan B identik di ALL (pool 880.724), karena frekuensi INFO dihitung dari sampel yang sama. Aturan memilih L mengendalikan besar vektor, dan CLAUDE.md mensyaratkan slot untuk lokus spike-in.

**Slide 9 — Keputusan (gerbang a).** Usulan: JPT dan EAS memakai A1; ALL memakai A2. Filter memakai frekuensi referensi populasi, sehingga tidak bergantung pada kohort uji. Dua keputusan tambahan: (1) record kosong di ALL, dibuang dari indeks (disarankan) atau ALL dikeluarkan dari benchmark Tahun 1; (2) aturan panel L, dengan slot tersisih untuk spike-in (disarankan).

**Slide 10 — Langkah berikutnya.** Matriks carrier dengan numpy ke `data/processed/` (saat ini Python murni, ±46 menit untuk ALL); WP4a; benchmark BFV masih SINTETIK; ukur |q|.

---

## Bagian B — Proses similarity search: plaintext dulu, lalu terenkripsi (slide 11–21)

**Slide 11 — Roadmap.** Urutannya: WP1 (selesai) → panel L + spike-in (perlu keputusan) → WP4a plaintext → WP4 BFV → J1 MPC 3 rumah sakit. Alasan plaintext dulu: (1) kunci jawaban untuk versi terenkripsi; (2) sensitivitas, PPV, dan ROC dihitung tanpa efek enkripsi; (3) τ hanya bisa dikalibrasi saat skor terlihat, sedangkan di FHE skor tersembunyi; (4) selisih waktu plaintext dan enkripsi adalah harga privasi.

**Slide 12 — Cara dokter vs cara riset ini.** Dua alur berdampingan. Di klinik (matchmaking gen + gejala, mis. jaringan Matchmaker Exchange; nama perlu diverifikasi): dokter punya gen kandidat dan daftar gejala (istilah HPO), mencari pasien lain dengan gen yang sama (cocok atau tidak), mengurutkan kandidat menurut kemiripan gejala, lalu dokter saling menghubungi dengan izin pasien, dan konfirmasi dilakukan di luar sistem. Di riset ini: vektor 0/1 varian langka, Jaccard dihitung terenkripsi (tingkat varian, juga tingkat gen), jawaban 1 bit, lalu dokter menghubungi lewat jalur klinis biasa. Catatan kecil di slide: nama alat dan jaringan klinis berasal dari pengetahuan umum, masih [to be verified].

**Slide 13 — Perbandingan.** Masukan: gen kandidat + gejala HPO vs vektor 0/1 tanpa gejala. Satuan pencocokan: gen vs posisi varian (C1), gen ditambahkan di J1. Fenotipe: inti pencocokan vs belum dipakai (ditunda ke Tahun 2–3). Keluaran: daftar berperingkat dengan skor vs 1 bit (Mode A: ada yang cocok? Mode B: pasien ini cocok?). Privasi: profil dibuka ke jaringan vs data tetap terenkripsi dan skor tidak dibuka (J1). Tujuan: menemukan pasien kedua untuk diagnosis atau bukti gen baru vs membuktikan pencarian kemiripan bisa dihitung terenkripsi dengan benar, murah, dan bocor terbatas. C1 mengevaluasi Jaccard varian sebagai metrik minimal yang ramah enkripsi; pencocokan tingkat gen memakai protokol yang sama dengan slot lebih sedikit.

**Slide 14 — Mengapa berbeda, dan lima jembatan.** Alasan tidak langsung meniru dokter: (1) fokus riset kriptografi, dan Jaccard varian adalah metrik paling sederhana yang cocok dengan enkripsi (depth 1, tanpa pembagian); (2) data publik tidak punya gejala, karena donor 1000G sehat tanpa fenotipe, jadi pencocokan HPO belum bisa diuji dengan jujur; (3) matchmaking butuh gen kandidat yang sudah diinterpretasi dokter, sedangkan pendekatan varian bekerja langsung dari genotipe. Lima jembatan: (1) operasi inti sama: "gen kandidat sama?" adalah Jaccard di atas vektor gen, rumus Z dan protokol tidak berubah, hanya L lebih kecil; (2) dua skenario uji: S1 (C1) kasus membawa varian yang persis sama, S2 (J1) kasus membawa varian berbeda di gen yang sama, Jaccard varian seharusnya gagal di S2 dan Jaccard gen seharusnya berhasil; (3) bobot HPO bisa menyusul, bobot bilangan bulat tetap penjumlahan berbobot sehingga depth 1 masuk akal (Guard 2 dihitung ulang), kandidat Tahun 2–3 (G11), bukan hasil; (4) 1 bit adalah saringan pertama yang aman: "ya" pada Mode A memicu kontak dokter yang biasa, dan tidak ada profil yang dibuka sebelum ada kecocokan; (5) nilai tambah: rumah sakit yang enggan membagikan profil ke jaringan terbuka tetap bisa ikut.

**Slide 15 — Spike-in.** Data 1000G berasal dari donor sehat, jadi kita membuat "soal ujian" dengan jawaban diketahui. Dipilih k = 20 lokus ClinVar patogenik, lalu ditempelkan ke sebagian donor sebagai kasus dengan penetrance 70–100%. Label: kasus–kasus seharusnya mirip; kasus–kontrol dan kontrol–kontrol seharusnya tidak. Hanya 43 lokus ClinVar P/LP yang ada di 1000G (pembawa: 1 JPT, 8 EAS, 42 ALL), jadi panel L harus menyisakan slot. Ini benchmark terkontrol dengan spike-in sintetis, bukan diagnosis.

**Slide 16 — Metrik dari tiga angka.** Semua metrik dihitung dari ⟨q,x⟩, |q|, dan |x|: Jaccard (utama, depth 1 lewat Z), Hamming (depth 1), cosine (depth 2, tidak masuk C1), dan Jaccard tingkat gen (dekat dengan matchmaking klinis). Plaintext dihitung untuk keempatnya agar perbandingan adil; hanya metrik yang dipilih kemudian dienkripsi.

**Slide 17 — Mengapa Jaccard (ilustrasi).** Ilustrasi hitungan tangan, bukan hasil. Dengan ukuran dari WP1 (JPT, A1, L = 8192): x_A (kasus, |x| = 142, irisan ≈ 14) → Jaccard 14/270 ≈ 0,052, Hamming 256. x_B (kontrol, |x| = 125, irisan ≈ 1) → Jaccard 1/266 ≈ 0,004, Hamming 265. x_C (kontrol, |x| = 60, irisan 0) → Jaccard 0, Hamming 202. Jaccard memisahkan kasus dari kontrol sekitar 13 kali. Hamming tertipu: x_C tidak berbagi apa pun, tetapi jaraknya (202) lebih kecil dari pasien yang benar-benar mirip (256). Inilah alasan memakai Jaccard: masalahnya bias ukuran |x|, bukan "inflasi 0-0".

**Slide 18 — Memilih τ.** τ adalah parameter kueri yang dipilih dari data, bukan nilai yang disepakati rumah sakit. Langkah: bagi data kalibrasi dan uji per individu dan per signature; pindai banyak τ di kalibrasi dengan ROC dan PR (PR lebih jujur untuk penyakit langka); tulis τ sebagai a/b dengan penyebut kecil; laporkan sensitivitas, FPR, dan PPV pada data uji beserta interval bootstrap; pecah hasil per |x|, tier, dan penetrance. Setiap τ yang berbeda dihitung ke anggaran kueri B.

**Slide 19 — Z tanpa pembagian dan dua guard.** Jaccard ≥ a/b setara dengan Z = (a+b)⟨q,x⟩ − a(|q|+|x|) ≥ 0. Ilustrasi dengan τ = 1/20: q vs x_A → Z = +10 → 1 (mirip). q vs x_B → Z = −246 → 0 (tidak mirip). Ini bukan klaim kebaruan; yang diuji adalah penerapannya pada varian langka nyata. Guard 1: vektor tidak boleh kosong (ALL dibuang dari indeks). Guard 2: maksimum 238 < 500, jadi Z aman dalam rentang modulus.

**Slide 20 — Run terenkripsi di C1.** Langkah: enkripsi BFV (n = 8192, satu pasien satu ciphertext); perkalian slot demi slot dengan rotasi (depth 1); hitung Z secara terenkripsi; pemegang kunci membaca Z dan tanda-nya; bandingkan bit dengan plaintext untuk setiap pasangan, target 0 perbedaan. C1 mengukur kebenaran dan biaya. C1 tidak mengklaim privasi, karena pemegang kunci melihat Z. Privasi 1-bit baru di J1: 3 rumah sakit memegang potongan kunci, Z diubah menjadi potongan rahasia (Enc2Share + noise flooding), dan tanda Z dihitung di MP-SPDZ.

**Slide 21 — Keputusan sebelum spike-in dimulai.** (1) Filter kepemilikan MAF (gerbang a): usulan A1 dan A2. (2) Aturan panel L dan slot tersisih. (3) Signature: satu gen atau beberapa; contoh LZTR1 atau CHEK2, belum dipilih. (4) Jaccard tingkat gen di C1: wajib atau opsional; usulan wajib, belum diputuskan. (5) Jumlah kasus dan rasio kalibrasi/uji.

---

## Lampiran
Slide 22–23: tangkapan layar proses 01, 05, 06, 07 (`experiments/figures/process_log_2026-11-15/`).

## Penutup
Keputusan yang dibutuhkan: (1) filter A1/A2, (2) record kosong di ALL, (3) aturan panel L, (4) signature, (5) Jaccard tingkat gen di C1, dan (6) jumlah kasus serta rasio kalibrasi/uji.
