# Penjelasan Progress Report 3 — bahasa mudah untuk @avip (v1, 2026-12-01)

> Untuk dibaca sebelum rapat dengan Sensei, **2 Des 2026 pukul 12.00 JST**. Deck: `presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx`.
> Deck memakai istilah **Stage 1** (single-key, satu rumah sakit pemegang kunci) dan **Stage 2** (multi-rumah sakit). Panduan ini memakai istilah yang sama.
> Venue dan jadwal publikasi sengaja **tidak** dibahas.
> Diperbarui ±11.05 JST mengikuti tambalan deck pukul 11.03 (slide 12 Paillier, slide 14–18, review REV17), lalu ±11.10 JST mengikuti tambalan 11.08 (26 slide; slide 19–20 baru tentang Stage 2; Paillier diterima REV18), lalu ±12.20 JST untuk review independen REV19 (`internal_review/reviews/review_PR3_deck_v1_2026-12-01.md`: M1–M4, m3, m6, m7) dan catatan Shimizu 2015 (`literature/notes/paper_review_Shimizu2015_v1_2026-12-01.md` §7).
> Label angka: **REAL** = data 1000 Genomes asli. **SYNTHETIC** = vektor buatan atau hitungan reviewer. **ANALISIS** = argumen di atas kertas, belum diukur.

---

## 1. Ringkasan 1 menit (bisa diucapkan langsung)

> "Sensei, sejak laporan kedua saya mengubah fokus. Pencarian pasien serupa pada varian genetik langka sekarang saya perlakukan sebagai **objek**, dan kontribusi utamanya di **security**.
> Datanya sudah siap: dari 1000 Genomes kromosom 22 saya sudah punya panel tetap dan matriks pembawa varian langka untuk tiga kelompok, JPT, EAS, dan ALL (REAL).
> Desain tahap pertama memakai satu sirkuit BFV depth 1 untuk menguji ambang Jaccard tanpa pembagian, ditambah kebijakan kueri yang ditegakkan sistem, misalnya |q| dihitung ulang oleh server dan cek bahwa kueri benar-benar biner.
> Saya sudah mengecek literatur: komponen-komponen itu **sudah terbit**. Rumus skor saya identik dengan indeks Tversky berambang dari Shimizu 2015, yang juga sudah melepas hasil ambang saja dan menghitung ulang |q| di server; cek biner acak ada di EdalatNejad 2023. Jadi saya tidak mengklaimnya baru. Menggabungkan semuanya dalam satu sirkuit hanyalah cara penyajian, bukan klaim tersendiri. Kandidat kontribusi yang tersisa sempit: analisis batas kebijakan pada varian langka nyata, temuan implementasi BFV, dan evaluasi terkontrol.
> Review independen juga menemukan kelemahan penting: di tahap single-key, rumah sakit pemegang kunci bisa memulihkan sebagian besar kueri. Itu saya tulis sebagai keterbatasan, dan diselesaikan di tahap multi-rumah sakit.
> Yang belum ada: hasil BFV pada data REAL, kalibrasi ambang, dan bukti formal. Saya ingin minta pendapat Sensei apakah fokus dan posisi kontribusi ini sudah tepat."

---

## 2. Penjelasan per bagian alur

### 2.1 Dari mana kita datang (slide 2–3)

**Intinya:** Progress Report 2 (PR2) membereskan data: apa arti "varian langka" di 1000 Genomes chr22. Setelah itu asisten Sensei memberi masukan bahwa fokus terlalu melebar ke bioinformatika, padahal lab kita di bidang information security. Jadi fokus diputar ke security.

**Analogi:** Sebelumnya saya sibuk memilih bahan masakan terbaik (definisi MAF, ROC antar-metrik, HPO). Sekarang pertanyaannya bergeser ke "bagaimana memasak di dapur orang lain tanpa resepnya dicuri".

**Angka penting (REAL):**
- 1.055.454 SNP bialelik di chr22; INFO/AC cocok dengan hitungan ulang dari genotipe di 1.055.454/1.055.454 SNP. Artinya EAS_AF/AF berasal dari sampel 1000G yang sama, **bukan** referensi independen (`experiments/results/maf_validation_REAL_2026-11-24/`).
- Panel JPT A1 L = 8192: 69,8% lokus adalah singleton (hanya satu salinan alel) (`maf_validation_REAL.md`).
- gnomAD v2.1.1 (analisis sensitivitas): 2.747 dari 28.613 lokus JPT A1 yang bisa dicocokkan (9,6%) ternyata tidak langka di gnomAD EAS (`experiments/results/maf_external_reference_REAL_2026-11-24/`).
- ClinVar chr22: hanya 43 SNV patogenik/likely patogenik yang ada di 1000G (`experiments/results/clinvar_chr22_REAL_2026-11-15/`).

**Yang dibekukan/ditunda:** ROC antar-metrik sebagai kontribusi, Jaccard tingkat gen, HPO, gnomAD/jMorp lanjutan, survei TEE/FPGA. MPC dan multi-RS dipindah ke Stage 2.

**Kalau Sensei tanya "kenapa dulu melebar?"** → "Saya perlu memastikan datanya benar dulu. Sekarang data sudah cukup sebagai substrat, jadi tenaga saya pindahkan ke pertanyaan security."

### 2.2 Masalah dan ancaman (slide 4–5)

**Intinya:** Dokter di rumah sakit A punya pasien dengan varian langka dan ingin tahu apakah ada pasien serupa di rumah sakit lain, **tanpa** membuka genom siapa pun. Masalahnya: bahkan jawaban 1 bit ("ya/tidak mirip") bisa disalahgunakan bila dokter penanya jahat.

**Analogi:** Bayangkan permainan "tebak benda" yang hanya menjawab ya/tidak. Satu jawaban memang hanya 1 bit, tetapi penanya yang cerdik bisa menebak isi kotak bila boleh bertanya berkali-kali dengan pertanyaan yang dirancang.

**Tiga cara menyalahgunakan 1 bit:**
- **Probe 1 lokus:** kueri hanya berisi satu varian, sehingga jawaban "mirip" langsung membuka varian pasien target.
- **Padding:** kueri diisi lokus "aman" agar terlihat sah, padahal yang diuji tetap satu lokus.
- **Group testing:** menguji beberapa lokus sekaligus dan menyimpulkan dari pola jawaban.

**Tiga pihak dalam model ancaman (Stage 1):**
- **Cloud:** hanya melihat ciphertext, aman karena RLWE (IND-CPA).
- **Rumah sakit pemegang kunci (RS):** memegang DB dan kunci rahasia; diasumsikan tidak berkolusi dengan cloud.
- **Dokter penanya:** musuh utama, boleh mengirim kueri apa saja, termasuk kueri tidak biner atau norma palsu.

**Kalau ditanya "siapa musuh utamanya?"** → "Dokter penanya yang jahat. Cloud cukup ditangani oleh enkripsi; yang sulit adalah membatasi apa yang bisa disimpulkan dari jawaban."

### 2.3 Pendekatan Stage 1 (slide 6–8)

**Intinya:** Satu sirkuit BFV depth 1 menghitung skor ambang Jaccard tanpa pembagian, lalu pemegang kunci menegakkan kebijakan kueri sebelum melepas jawaban.

**Rumus inti (satu saja):**

  Z_i = (a+b)·⟨q, x_i⟩ − a·(|q| + |x_i|)

- q = vektor varian langka pasien kueri (0/1), x_i = vektor pasien ke-i di DB.
- ⟨q, x_i⟩ = c_i = jumlah varian yang sama-sama dimiliki (irisan).
- |q|, |x_i| = jumlah varian aktif masing-masing.
- τ = a/b = ambang Jaccard (misalnya 1/5).
- **Z_i ≥ 0 ⇔ Jaccard ≥ τ.** Pembagian hilang karena kedua sisi dikali penyebut.
- **Bukan rumus kita:** Z_i identik dengan indeks Tversky berambang Shimizu et al. 2015 Def. 1 dengan α = β = 1 dan θ = a/b (termasuk reduksi gcd). Selalu sebut asalnya.

**Analogi:** Daripada menghitung "persentase kecocokan lalu membandingkan dengan 20%", kita cukup cek "apakah 5 × (jumlah yang sama) ≥ total gabungan". Hasilnya sama, tanpa pembagian, dan cocok untuk enkripsi yang hanya bisa tambah-kali.

**Lima kebijakan kueri (semua sudah terbit, kita kutip):**
1. **|q| dihitung ulang** oleh server dari ⟦q⟧, jadi dokter tidak bisa mengaku "kueri saya berisi 20 varian" padahal hanya 1.
2. **Cek biner acak:** memastikan setiap q_j bernilai 0 atau 1 di slot panel yang aktif, dan 0 di semua slot lain. Dokter jahat tidak bisa memberi bobot 999 pada satu lokus.
   - Mask m: m_j = 1 **hanya** di slot panel aktif (lokus latar + slot cadangan yang benar-benar terisi lokus nyata). m_j = 0 di slot cadangan yang tidak terpakai (UNUSED) dan di slot j ≥ L (REV17 M1, lihat §2.7).
3. **w_min ≤ |q| ≤ w_max:** kueri harus berisi cukup banyak varian.
4. **τ_min > 1/w_min:** ambang tidak boleh terlalu rendah.
5. **Budget B:** jumlah kueri per dokter dibatasi.

**Angka penting (SYNTHETIC, `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/`):**
- τ_min hanya memblokir kueri dengan irisan c ≤ 1 (probe polos). **Group testing c ≥ 2 dan padding positif tetap lolos.**
- Kesimpulan jujur: kebijakan **menaikkan pengetahuan awal** yang dibutuhkan penyerang, **tidak menutup** kebocoran. Rekam yang aman dari serangan ini juga tidak pernah bisa cocok dengan kueri sah ("bisa ditemukan" ⇔ "bisa diprobe", untuk penyerang kuat).
- Cek biner butuh k = 3 cek agar peluang lolos ≤ 2^−40.

**Kalau ditanya "jadi kebijakannya tidak berguna?"** → "Berguna untuk menutup serangan murah (norma palsu, kueri tidak biner, probe satu lokus). Tapi saya tidak mengklaim kebijakan itu menutup kebocoran; itu yang dianalisis."

### 2.4 Temuan implementasi dan hasil BFV (slide 9–10)

**Intinya:** Sirkuitnya benar dan murah pada vektor sintetis; ada beberapa jebakan implementasi di OpenFHE yang kami temukan sendiri.

**Angka penting (SYNTHETIC, `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/`, OpenFHE 1.6.1, satu thread):**
- 0 mismatch ⟨q,x⟩, Z, dan bit dibanding referensi plaintext (461, 475, 475, dan 493 evaluasi Z per konfigurasi; total 1.904).
- Waktu online per pasangan ±31 ms (L = 4096) dan ±32 ms (L = 8192), termasuk enkripsi kueri per pasangan. Ini angka kelayakan, bukan benchmark WP4.
- Ukuran ciphertext 256,8 KiB; per pasien (vektor + norma) 513,7 KiB.
- Penjumlahan slot: 12 rotasi (+1 automorfisme untuk L = 8192), karena `EvalRotateRows` tidak ada di OpenFHE 1.6.1.

**Temuan implementasi (SYNTHETIC):**
- Bila norma diletakkan di slot 0, slot lain menyimpan salinan (a+b)·c (4095/8191 slot untuk L = 4096, 8191/8191 untuk L = 8192). Masking dengan ×e₀ gagal pada t = 1032193, depth 1.
- Urutan cek biner penting: urutan harfiah benar hanya 0–1/20; urutan (r⊙q)⊙(q − m) benar 20/20 (`attack_algebra_check_SYNTHETIC_2026-11-27/`).
- Tanpa mask m, kueri berisi 1 di slot tak terpakai lolos cek 20/20; dengan mask ditolak 20/20.

**Analogi:** Seperti kalkulator yang hasil akhirnya benar, tetapi menyisakan coretan hitungan di kertas sebelahnya. Coretan itu harus dibersihkan sebelum kertas diserahkan.

**Kalau ditanya "apakah ini sudah pada data asli?"** → "Belum. Semua angka BFV masih vektor sintetis. Matriks REAL sudah siap; run BFV REAL adalah langkah berikutnya."

### 2.5 Kebocoran Stage 1 dan baseline Paillier (slide 11–12)

**Intinya:** Di Stage 1, RS pemegang kunci mendekripsi Z_i, sehingga ia tahu c_i untuk semua pasien dan |q|. Karena q biner dan sangat jarang, ia bisa memulihkan sebagian besar kueri.

**Mekanisme sederhana:** pasien DB yang tidak berbagi varian apa pun dengan kueri (c_i = 0) "membuktikan" bahwa semua varian pasien itu **bukan** bagian dari kueri. Dengan banyak pasien seperti itu, kueri tinggal tersisa sedikit kemungkinan.

**Angka (SYNTHETIC, hitungan reviewer, `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md`, bukan dari `experiments/results/`):**
- JPT-like (N = 104, L = 4096): belum ada alel kueri yang pulih eksak, tetapi 50–80% lokus terbukti 0.
- EAS-like (N = 504, L = 4096, |q| = 20): 55,5% alel kueri pulih eksak dari **satu** kueri (peeling, semua lokus; nilai di grafik slide 11). Rentang 53–62% mencakup LP dan khusus lokus d ≥ 2.
- EAS-like L = 8192 (|q| = 32): hanya 4,7%.
- ALL-like satu RS (N = 835): 97,5–100%.

**Mitigasi:**
- ρ·Z_i + s di BFV **tidak layak** (rentang t habis oleh Guard 2, risiko noise).
- *Cloud shuffle* hanya mitigasi parsial.
- Penyelesaian formal di **Stage 2**: tidak ada satu pihak pun yang mendekripsi Z_i.

**Baseline Paillier (WP4b-A, slide 12):** dokter memegang kunci Paillier 3072-bit dan mengirim L + 1 ciphertext. RS menghitung ⟦Z_i⟧ di atas data plaintext miliknya, lalu me-re-randomisasi tiap hasil dengan r^N segar.
Review REV16b (`internal_review/reviews/review_REFOCUS1_v7_recheck_v1_2026-12-01.md`, ANALISIS) mengonfirmasi: **tanpa re-randomisasi per rekam**, dokter bisa memulihkan seluruh supp(x_i) dari satu kueri. Satu re-randomisasi r^N per rekam menutupnya.

**Angka pertama (SYNTHETIC; `experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.md`; **diterima review independen REV18**, `internal_review/reviews/review_PAIL1_paillier_v1_2026-12-01.md`, 0 kritis / 0 mayor / 5 minor):**
- Kebenaran: 240/240 pasangan, 0 mismatch pada Z dan bit.
- Enkripsi kueri (L ciphertext): ±105 s (L = 4096) / ±208 s (L = 8192).
- Ukuran kueri: 3,00 MiB / 6,00 MiB. Balasan per rekam: 768 B (satu ciphertext).
- Per rekam di RS: 26,0–29,7 ms (|x_i| 20–250); ±25,5 ms di antaranya adalah re-randomisasi.

**Cara membaca angka ini:**
- Ini **batas bawah** untuk langkah protokol: rilis 1 bit dan penahan dokter jahat hanya akan menambah biaya.
- Implementasinya **tidak dioptimalkan**: pustaka `phe` (Python), satu core, tanpa r^N offline, tanpa CRT, tanpa packing.
- Dokter masih **melihat Z_i utuh** (belum ada rilis 1 bit). |q| dikirim dokter dan tidak diverifikasi; tidak ada cek biner atau bukti ZK.
- **Belum sebanding dengan BFV.** BFV (OpenFHE C++, dua sisi terenkripsi, cloud yang menghitung) berasal dari setting lain. Perbandingan adil baru di WP4b (fungsi sama, data sama).

**Kalau ditanya "kenapa single-key bocor?"** → "Karena RS pemegang kunci mendekripsi Z_i untuk semua pasien. Dari Z_i dan |x_i| ia dapat c_i, dan dari pasien dengan c_i = 0 ia mempersempit q. Saya tulis sebagai keterbatasan Stage 1; di Stage 2, Z_i hanya dipecah jadi share dan hanya bitnya yang dibuka."

### 2.6 Kontribusi, ditulis jujur (slide 13–14)

**Sudah terbit, jangan diklaim:**
- Offset Jaccard tanpa pembagian (identik dengan Tversky berambang, Def. 1, α = β = 1, θ = a/b), rilis hasil ambang saja (bukan skor), hitung ulang |q| di server, serangan setelah kueri "hit": **Shimizu et al. 2015**.
- Cek biner acak tanpa ZK di BFV: **EdalatNejad et al. 2023**.
- Kueri dan DB sama-sama terenkripsi di cloud: **SQUiD 2024**, Kim & Lauter 2015.
- Perbandingan BFV vs HE aditif: EdalatNejad 2023, Titus 2018.
- Trade-off privasi–utilitas: Venkatesaramani 2023.
- Juga dari sebelumnya: rilis 1 bit (Salem 2019; Pratapa & Essex 2024), Enc2Share (Mouchet 2021), Query Budget (Raisaro 2017).

**Yang tersisa (kandidat sempit, belum terbukti baru).** "Desain gabungan" (offset + kebijakan dalam satu sirkuit) **bukan** kontribusi tersendiri, hanya bingkai penyajian: di sirkuit BFV depth 1 hanya ada ⟦Z_i⟧, ⟦|q|⟧, dan ⟦γ⟧; sisanya cek plaintext di pemegang kunci.
1. Analisis lantai (w_min, τ_min) untuk Jaccard dengan τ kecil pada varian langka **REAL** (memperluas analisis Shimizu yang mengasumsikan ambang tinggi).
2. Temuan implementasi BFV SIMD (salinan slot, urutan cek biner, mask slot tak terpakai).
3. Evaluasi terkontrol pada 1000G REAL, panel L ∈ {4096, 8192}, keamanan 128-bit di kedua sisi pembanding.

**Analogi:** Semua bahan bangunan sudah dijual di toko. Kontribusi saya adalah rumah yang dirakit untuk tanah tertentu (varian langka), ditambah laporan uji kekuatan dan catatan jebakan saat merakit.

**Kalau ditanya "apa yang baru?"** → lihat Q1 di bagian 4.

### 2.7 Data siap (slide 15)

**Angka (REAL, `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md`):**
- Panel tetap: L − 64 lokus latar dipilih dengan aturan hash tetap; 64 slot cadangan untuk lokus spike-in (belum diisi di keluaran REAL).
- Median |x_i| (L = 4096 / 8192): JPT 61 / 125; EAS 15 / 31; ALL 6 / 12. Semua ≤ w_max = 500.
- Guard 1: ALL L = 4096 membuang 26 rekam kosong (N 2504 → 2478); L = 8192 membuang 1. JPT/EAS tidak ada yang kosong.
- ClinVar (`gm_feasibility_REAL.md`): 3.620 SNV P/LP di chr22, hanya 43 ada di 1000G, maksimum 5 per gen. **k = 20 dari satu gen dengan lokus nyata tidak mungkin.** Pilihan: multi-gen (43 lokus) atau satu gen dengan lokus yang tidak ada di 1000G (asumsi homozigot REF).
- Spike-in di slide ini masih **pilot SYNTHETIC**, bukan hasil.
- **Diterima review independen REV17** (`internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md`): matriks REAL tidak perlu dibuat ulang. Spot-check: 120 kolom diturunkan ulang dari VCF mentah, 0 mismatch.
- **Temuan penting REV17:** pilot spike-in (k = 20, penetrasi 0,85) **terlalu mudah**. AUC Jaccard 0,997–1,0, dan **norma |x_i| saja sudah memberi AUC ±0,97** (EAS/ALL L = 4096). Artinya pemisahan kasus terjadi karena pasien kasus "lebih banyak variannya", bukan karena lokusnya sama.
- **Temuan keamanan REV17 M1 (wajib diterapkan di WP4):** dari 64 slot cadangan di dalam panel, pada pilot 21 slot tidak terpakai (UNUSED) dan bernilai 0 untuk semua pasien; bila signature satu gen k = 20 dipilih, jumlahnya 44. Panel diketahui klinisi, jadi bila mask cek biner memasang m_j = 1 di seluruh L slot, slot-slot itu menjadi **slot dummy gratis**: klinisi jahat bisa mengisinya dengan 1 untuk menaikkan |q| ke w_min tanpa menambah irisan. Celah padding yang sudah ditutup terbuka lagi. Aturannya: **m_j = 0 di semua slot cadangan UNUSED** (biaya depth 0); alternatifnya, isi sisa slot dengan lokus latar berikutnya. Matriks REAL tidak perlu diubah.
- **Kalau ditanya "64 slot cadangan itu tidak berbahaya?"** → "Berbahaya bila dibiarkan bernilai 1 di mask. Di WP4, m_j = 0 untuk semua slot cadangan yang tidak terpakai, jadi slot itu ditolak oleh cek biner seperti slot di luar panel."
- Langkah berikut: desain spike-in yang realistis, yaitu heterogenitas alel (pasien kasus membawa varian berbeda di gen yang sama) dan penetrasi lebih rendah.
- **Kalau ditanya "AUC 1,0 bagus, kan?"** → "Justru terlalu mudah. Norma saja sudah memisahkan, jadi itu bukan uji Jaccard yang berarti. Desain berikutnya dibuat lebih sulit."


### 2.8 Yang masih kurang (slide 17)

- Belum ada hasil BFV pada data REAL.
- WP4a (similarity plaintext, ROC, kalibrasi τ) dan WP4 (BFV REAL) belum mulai.
- Signature satu gen vs multi-gen dan ukuran kasus belum diputuskan.
- Kebocoran c_i di Stage 1 (diselesaikan di Stage 2).
- Bukti formal belum ditulis.
- Spike-in pilot terlalu mudah (|x_i| saja memberi AUC ±0,97); desain realistis belum dibuat.
- Perbandingan adil BFV vs Paillier (WP4b) belum dilakukan; Paillier masih melepas Z_i.
- Tiga pencarian literatur terarah sebelum menulis (lantai kebijakan, temuan slot BFV, HE + Jaccard + varian langka).
- Biaya kebijakan (hitung ulang |q|, k = 3 cek biner) belum diukur. Parameter Stage 2 (field MPC, t, log2 q, n) belum ditetapkan.

### 2.9 Rencana dan pertanyaan untuk Sensei (slide 18 dan 21)

Urutan kerja (slide 18):
1. Desain spike-in realistis (heterogenitas alel, penetrasi lebih rendah).
2. WP4a plaintext: pasangan tertanam, TPR/FPR, kalibrasi τ, kurva serangan kecil pada latar REAL.
3. WP4 BFV pada REAL: dasar → + hitung ulang |q| → + cek biner (k = 3); 0 mismatch dengan plaintext.
4. WP4b-A Paillier: fungsi dan data sama, dengan/tanpa re-randomisasi.
5. Menulis Stage 1: pencarian terarah, draf, mock review independen.
- Paralel, persiapan Stage 2: F_SPQ, sketsa bukti simulasi semi-honest, uji kecil Enc2Share dengan noise flooding, pilihan jalur perbandingan MPC bersama t, log2 q, n.
Pertanyaan di slide 21: fokus security dan kontribusi sempit; keterbatasan kebocoran Stage 1; signature satu gen vs multi-gen; model klien "jahat hanya pada nilai q"; kedalaman bukti formal tahun pertama.

### 2.10 Dari Stage 1 ke Stage 2, dan di mana kontribusinya (slide 19–20, PLAN)

**Intinya:** Stage 1 punya satu kelemahan besar: satu rumah sakit memegang kunci utuh, mendekripsi Z_i, dan karena itu belajar c_i, |q|, dan sebagian besar q (slide 11). Stage 2 menutup kelemahan ini dengan **tidak pernah membiarkan satu pihak pun memegang kunci utuh atau melihat Z_i**. Semua di slide 19–20 masih **rencana**, belum ada hasil.

**Kenapa Stage 2 menutup kebocoran Stage 1 (tiga alasan):**
1. **Tidak ada pemegang kunci tunggal.** Tiga RS membangkitkan kunci bersama (CKG 3-of-3, tanpa dealer): kunci rahasia s = s1 + s2 + s3, masing-masing RS hanya memegang satu bagian. Untuk mendekripsi, ketiganya harus ikut.
2. **Z_i hanya ada sebagai pecahan rahasia.** Setelah cloud menghitung ⟦Z_i⟧, ciphertext itu diubah dengan Enc2Share menjadi tiga share acak yang jumlahnya Z_i (mod t). Tiap RS hanya memegang satu share yang terlihat seperti angka acak, jadi tidak ada yang tahu Z_i, c_i, atau |q|.
3. **Hanya 1 bit yang keluar.** Ketiga RS menjalankan MPC untuk **satu perbandingan** per rekam (Z_i ≥ 0?, dengan edaBits di MP-SPDZ), plus cek kebijakan. Yang dibuka hanya bitnya: Mode A (satu bit OR untuk seluruh kohort) atau Mode B (satu bit per pasien; di Mode B indeks i ikut terlihat, jadi diketahui rekam mana yang cocok).
- **Syaratnya:** semua pihak semi-honest dan minimal satu RS jujur. Karena 2 dari 3 RS boleh berkolusi, protokol MPC harus versi *dishonest-majority*. Ciphertext yang sengaja dibuat cacat (IND-CPA^D, klien jahat) tetap di luar cakupan.

**Analogi Enc2Share:** kotak terkunci berisi angka Z_i. Alih-alih membuka kotak, tiga penjaga masing-masing menulis "angka acak" di kertasnya sedemikian rupa sehingga **jumlah ketiga kertas = isi kotak**. Tidak ada penjaga yang tahu isinya, tetapi bersama-sama mereka bisa menghitung dengannya (di MPC) tanpa pernah membukanya.

**Analogi noise flooding:** saat ikut "membuka" kotak secara bersama, tiap penjaga meninggalkan sidik jari kecil (noise dekripsi) yang bisa membocorkan sedikit tentang kunci rahasianya. Noise flooding = **menaburkan pasir tebal** di atas sidik jari itu, sehingga sidik jari asli tidak bisa dibaca lagi. Seberapa tebal pasirnya harus **dihitung** dari berapa kali kotak dibuka per dokter (Q = B(N+1+k) kali), bukan disalin "2^40 σ". (Catatan REV19 m6: bila satu kunci kolektif melayani U dokter, RS yang berkolusi melihat total U·B(N+1+k) pembukaan sepanjang umur kunci, kecuali kunci dirotasi; ini masuk perhitungan di WP7a.)

**Yang dipakai ulang dari Stage 1 (sebagai rumus dan prinsip, bukan konfigurasi yang sama persis):**
- Rumus aljabar sirkuit depth 1 (⟦Z_i⟧, ⟦|q|⟧, ⟦γ⟧) dan uji kebenarannya.
- Prinsip mask m (m_j = 1 hanya di slot panel aktif).
- Aturan kebijakan kueri (|q| dihitung ulang, cek biner, w_min, τ_min, budget B), dipindah ke dalam MPC sehingga |q| dan γ hanya dibuka sebagai "lolos/gagal".
- Data WP1b REAL, desain spike-in, oracle plaintext, dan harness evaluasi (BFV vs plaintext, 0 mismatch).

**Yang berubah:**
- **Koin r untuk cek biner** dipilih **komite RS** (komitmen lalu pembukaan seed setelah ⟦q⟧ diterima), bukan cloud, karena koalisi cloud + klinisi termasuk kelas lawan. γ di-Enc2Share lalu diuji γ = 0 di MPC. Bila t MPC ±52–60 bit, cukup k = 1 cek (bukan k = 3).
- **Masking aditif seragam atas seluruh R_t**, dibangkitkan **per RS di dalam langkah Enc2Share** (bukan ditambahkan cloud sebelumnya, karena cloud boleh berkolusi). Alasannya: bahkan dengan tata letak selaras Stage 1, slot lain memuat **salinan Z_i**, dan di Stage 2 Z_i sendiri rahasia.
- **Tata letak slot dan rotasi berubah bila n = 16384:** matriks slot menjadi 2 × 8192, sehingga L = 8192 muat di satu baris (13 rotasi kolom, tanpa row-swap untuk ⟦c_i⟧ dan ⟦|q|⟧), dan automorfisme untuk ⟦γ⟧ menjadi 32767 (bukan 16383).
- Parameter flooding diturunkan untuk Q = B(N+1+k) panggilan.
- Parameter BFV dipilih bersama field MPC; kemungkinan n = 16384 (belum diukur).
- Keterbatasan yang ditulis: bila **ketiga** RS berkolusi, mereka bisa mendekripsi q (di luar model).

**Di mana kontribusi tiap tahap (slide 20):**

| Tahap | Kontribusi yang direncanakan | Yang sudah dikenal (wajib dikutip) | Status |
|---|---|---|---|
| Stage 1 (single-key) | Bingkai penyajian (bukan klaim): sirkuit depth 1 (Z_i, \|q\|, γ) + cek kebijakan plaintext. Kandidat: analisis (w_min, τ_min) pada varian langka REAL; temuan implementasi BFV; evaluasi terkontrol 128-bit termasuk baseline Paillier | Semua komponen: Shimizu 2015 (offset Tversky, rilis ambang, hitung ulang \|q\|), EdalatNejad 2023, SQUiD 2024 | Hasil sementara, belum final |
| Stage 2 (3 RS) | F_SPQ + sketsa bukti simulasi semi-honest untuk komposisi CKG → evaluasi → Enc2Share/flooding → MPC | Enc2Share: Mouchet 2021; MHE medis: FAMHE 2021, Geva 2023, PRISM 2025; edaBits/MP-SPDZ 2020; Jaccard SNP di MP-SPDZ: Woods 2023; threshold PSI: Ghosh & Simkin 2019 | Rencana |
| Stage 2 | Parameter flooding yang diturunkan untuk Q = B(N+1+k) | Smudging di multiparty HE: Mouchet 2021; serangan CPA^D: Cheon 2024, Checri 2024 | Rencana |
| Stage 2 | Kebocoran keluaran 1 bit di bawah LD dan budget B, diukur dengan serangan | Rilis 1 bit: Shimizu 2015, Salem 2019, Pratapa & Essex 2024; Beacon/LD: Shringarpure 2015, von Thenen 2019; budget: Raisaro 2017; trade-off: Venkatesaramani 2023 | Rencana |
| Stage 2 | Benchmark adil vs MPC murni dengan fungsi identik (LAN/WAN) | MHE vs MPC: Mouchet 2021 | Rencana |
| Nanti | t-of-M dengan RS offline; pencarian sub-linier (LSH); klien jahat penuh (ZK) | t-of-M: Helium 2024 (kebaruan belum dicek); LSH/ZK belum dicari | Belum divalidasi |

**Kalimat batas kebaruan (slide 20):** tidak ada blok bangunan yang diklaim baru; klaimnya ada di **komposisi, bukti, parameter, dan kebocoran yang diukur**.

**Kalau ditanya "apa yang baru di Stage 2?"** → Q11 di bagian 4. **"Kenapa tidak langsung Stage 2?"** → Q12.

---

## 3. Istilah kunci (1 baris)

| Istilah | Arti singkat |
|---|---|
| BFV | Skema enkripsi homomorfik berbasis lattice (RLWE) untuk bilangan bulat eksak; bisa tambah dan kali di atas data terenkripsi. |
| Depth 1 | Hanya satu lapis perkalian ciphertext×ciphertext; murah dan tanpa bootstrapping. |
| Slot / SIMD | Satu ciphertext memuat 8192 angka (slot) yang diproses sekaligus, seperti satu baris spreadsheet. |
| Jaccard | Irisan dibagi gabungan; seberapa banyak varian yang sama dibanding total varian kedua pasien. |
| Z_i | Skor tanpa pembagian; Z_i ≥ 0 berarti Jaccard ≥ τ. |
| \|q\| | Jumlah varian aktif di kueri. |
| c_i | ⟨q, x_i⟩, jumlah varian yang sama antara kueri dan pasien i. |
| w_min | Jumlah varian minimum yang wajib ada di kueri. |
| τ_min | Ambang Jaccard terendah yang diizinkan (ketat > 1/w_min). |
| Budget B | Batas jumlah kueri per dokter. |
| Probe attack | Kueri dirancang (mis. 1 lokus) agar jawaban 1 bit membuka satu varian target. |
| Group testing | Menguji beberapa lokus sekaligus dan menyimpulkan dari pola jawaban ya/tidak. |
| Single-key vs multi-RS | Single-key: satu RS memegang kunci (Stage 1). Multi-RS: kunci dipecah ke 3 RS, tidak ada yang bisa dekripsi sendiri (Stage 2). |
| Enc2Share | Mengubah ciphertext menjadi pecahan rahasia (share) antar-RS tanpa ada yang melihat nilainya (Mouchet 2021). |
| Noise flooding | Menambah noise besar saat dekripsi bersama agar noise asli tidak membocorkan kunci. |
| Paillier | HE aditif berbasis faktorisasi; hanya bisa menjumlah ciphertext, tidak pasca-kuantum. |
| Re-randomisasi | Mengalikan ciphertext dengan "enkripsi nol" baru agar keacakannya tidak bisa ditelusuri. |
| MAF terlipat | min(f, 1−f): frekuensi alel minor, tidak peduli REF atau ALT yang minor. |
| Carrier alel minor | Pasien bernilai 1 bila membawa alel yang minor di tier itu. |
| Spike-in | Menanam varian patogenik ClinVar ke pasien "kasus" buatan di atas latar REAL; hasilnya berlabel SYNTHETIC. |

---

## 4. Perkiraan 12 pertanyaan Sensei + jawaban singkat

1. **"Apa yang baru dari karya Anda?"**
   "Jujur, komponennya sudah ada. Rumus Z_i saya identik dengan indeks Tversky berambang Shimizu 2015 (Definisi 1, α = β = 1, θ = a/b); Shimizu juga sudah hanya melepas hasil ambang, bukan skor, dan menghitung ulang |q| di server. Cek biner acak ada di EdalatNejad 2023, dan kueri serta DB sama-sama terenkripsi di cloud ada di SQUiD 2024. Menggabungkannya dalam satu sirkuit hanya cara penyajian, bukan klaim. Kandidat kontribusi Stage 1 sempit: analisis batas (w_min, τ_min) untuk τ kecil pada varian langka REAL (Shimizu mengandaikan θ ≥ 0,7 dan vektor padat), temuan implementasi BFV, dan evaluasi terkontrol 128-bit. Kontribusi security yang lebih kuat ada di Stage 2."
2. **"Kenapa single-key bocor?"**
   "RS pemegang kunci mendekripsi Z_i untuk semua pasien, jadi ia dapat c_i dan |q|. Karena kueri biner dan jarang, ia bisa memulihkan sebagian besar kueri (hitungan reviewer, SYNTHETIC). Saya tulis sebagai keterbatasan; Stage 2 menyelesaikannya karena Z_i tidak pernah didekripsi oleh satu pihak."
3. **"Kenapa tidak MPC saja?"**
   "MPC penuh atas L = 4096–8192 lokus untuk setiap pasien mahal di komunikasi, apalagi lewat WAN. Rencananya hybrid: BFV menghitung satu skalar Z_i tanpa komunikasi, lalu MPC hanya untuk satu perbandingan. Perbandingan biaya dengan MPC murni direncanakan di Stage 2, belum diukur."
4. **"Kenapa data 1000G, bukan data klinis?"**
   "Data klinis butuh izin etik. 1000G publik dan bisa direproduksi, jadi cocok untuk mengukur biaya dan kebenaran. Pasien 'kasus' adalah spike-in buatan, jadi ini benchmark terkontrol, bukan penemuan klinis."
5. **"Kalau kebijakan kueri tidak menutup kebocoran, apa gunanya?"**
   "Ia menutup serangan murah (kueri tidak biner, norma palsu, probe satu lokus) dan menaikkan pengetahuan awal yang dibutuhkan penyerang. Group testing c ≥ 2 tetap mungkin; itu yang saya ukur, bukan saya klaim tertutup."
6. **"Apa model klien jahatnya?"**
   "Jahat hanya pada nilai q: bisa memilih q tidak biner atau norma palsu. Ciphertext yang dibuat cacat (serangan IND-CPA^D) di luar cakupan Stage 1 dan ditulis sebagai keterbatasan; ZK well-formedness untuk tahun berikutnya."
7. **"Seberapa yakin hasil BFV benar?"**
   "Pada vektor sintetis 0 mismatch dibanding plaintext. Pada data REAL belum dijalankan; syarat WP4 adalah 0 mismatch dengan oracle plaintext."
8. **"Paillier vs BFV, mana lebih baik?"** (jawaban siap pakai)
   "Belum bisa saya jawab dengan angka, dan jawabannya kemungkinan 'tergantung musuhnya'. Angka Paillier yang ada (SYNTHETIC, sudah diterima review independen) adalah batas bawah dengan implementasi Python yang belum dioptimalkan, dan setting-nya berbeda dari BFV, jadi belum sebanding; perbandingan adil adalah WP4b. Secara keamanan, masing-masing unggul di hal berbeda. Paillier menyembunyikan kueri dari rumah sakit tanpa asumsi non-kolusi. BFV bisa menahan dokter yang memanipulasi **nilai q** (bukan ciphertext yang sengaja dibuat cacat / IND-CPA^D) lewat cek biner tanpa ZK, asalkan koin r dipilih segar oleh pihak yang tidak berkolusi dengan dokter, dengan k = 3 cek; bisa di-outsource ke cloud dengan dua sisi terenkripsi; dan berbasis RLWE, kandidat pasca-kuantum (uji kami saat ini memakai parameter HEStd_128_classic). Kelemahan BFV di Stage 1: rumah sakit pemegang kunci belajar c_i dan sebagian besar q. Paillier di bentuk sekarang masih membuka Z_i ke dokter dan butuh bukti ZK per lokus untuk menahan dokter jahat. Jadi saya menyajikannya sebagai trade-off, bukan 'yang satu lebih cepat'."
   - *Jangan* membandingkan 31 ms/pasangan BFV dengan 26–30 ms/rekam Paillier sebagai kemenangan salah satu pihak.
9. **"Kenapa ambang τ itu, siapa yang menentukan?"**
   "Nilai a/b di uji (1/2, 1/5) hanya titik uji aljabar. τ akan dikalibrasi empiris di WP4a dari data, dan diperlakukan sebagai parameter kueri yang ikut dihitung di budget."
10. **"Bagaimana signature penyakitnya dibuat?"**
    "Hanya 43 lokus ClinVar P/LP chr22 ada di 1000G, maksimum 5 per gen. Jadi pilihannya multi-gen (43 lokus nyata) atau satu gen dengan lokus yang tidak ada di 1000G, dengan asumsi homozigot REF. Saya ingin pendapat Sensei."

11. **"Apa yang baru di Stage 2?"** (jawaban siap pakai)
    "Jujur, blok bangunannya sudah dikenal: kunci kolektif dan Enc2Share dari Mouchet dkk. 2021, perbandingan MPC dengan edaBits di MP-SPDZ, rilis 1 bit dari Salem 2019 dan Pratapa & Essex 2024, dan budget kueri dari Raisaro 2017. Shimizu 2015 sudah melepas hasil ambang saja dan menghitung ulang |q|, tetapi menyembunyikan nilai dengan dummy padding yang heuristik; di Stage 2 tidak ada pihak yang melihat Z_i. Yang saya rencanakan sebagai kontribusi adalah empat hal: (1) **komposisi** blok-blok itu untuk pencarian pasien serupa, dengan kebijakan kueri yang ditegakkan di dalam MPC; (2) **bukti formal**, yaitu fungsionalitas ideal F_SPQ dan sketsa bukti simulasi semi-honest untuk seluruh rantai; (3) **parameter flooding yang diturunkan** untuk jumlah panggilan Enc2Share yang sebenarnya, ditambah **evaluasi kebocoran** keluaran 1 bit dengan serangan pada data REAL; dan (4) **benchmark adil** melawan MPC murni dengan fungsi yang identik, di LAN dan WAN. Semua masih rencana, belum ada hasil."
12. **"Kenapa tidak langsung Stage 2?"** (jawaban siap pakai)
    "Karena Stage 2 dibangun di atas Stage 1. Rumus aljabar sirkuit depth 1, prinsip mask m, aturan kebijakan kueri, data REAL, dan harness uji 0-mismatch dipakai ulang; yang disesuaikan hanya rotasi dan tata letak slot untuk n = 16384, serta koin r yang dipilih komite. Jadi kesalahan di bagian yang dipakai ulang lebih murah ditemukan sekarang, dengan satu kunci, sebelum ditambah tiga rumah sakit, Enc2Share, dan MPC. Stage 1 juga sudah memberi temuan yang dibutuhkan Stage 2: masking ×e₀ gagal, urutan cek biner penting, dan kebocoran c_i yang menjadi motivasi formal Stage 2. Selain itu, Stage 1 adalah hasil kecil yang bisa diselesaikan lebih cepat, sementara Stage 2 butuh keputusan parameter yang lebih besar (field MPC, t, n) dan bukti."

---

## 5. Jangan diucapkan

- "**Pertama** di dunia", "belum pernah ada yang melakukan" — dilarang tanpa pencarian terarah; komponen sudah terbit.
- "**Aman sepenuhnya**", "tidak bocor sama sekali" — Stage 1 jelas membocorkan c_i dan |q| ke RS pemegang kunci; jawaban 1 bit pun bisa disalahgunakan.
- "Kebijakan kueri **menutup** serangan probe" — hanya menaikkan pengetahuan awal; group testing tetap lolos.
- Angka pilot spike-in atau hitungan reviewer sebagai "hasil kami" — sebut SYNTHETIC / hitungan reviewer.
- "BFV lebih cepat dari Paillier" atau sebaliknya — angka keduanya berasal dari setting berbeda (diterimanya review Paillier tidak membuatnya sebanding dengan BFV).
- "AUC 1,0 membuktikan Jaccard bekerja" — pilot terlalu mudah, norma |x_i| saja sudah AUC ±0,97 (REV17).
- "Hasil pada data pasien" — belum ada run BFV REAL; tidak ada data klinis.
- "**Threshold disepakati rumah sakit**" — τ hanya parameter uji, dikalibrasi empiris nanti.
- "Mode 1 bit menjamin ≥ 94% entropi tetap tersembunyi" — itu hanya counting bound, bukan jaminan.
- "Stage 2 aman terhadap semua pihak" — aman hanya bila minimal satu RS jujur dan semua semi-honest; kolusi ketiga RS di luar model. Stage 2 juga belum ada hasilnya.
- "Kami memperkenalkan Enc2Share / noise flooding" — itu Mouchet dkk. 2021.
- "Rumus Z_i / offset Jaccard tanpa pembagian adalah usulan kami", "kami yang pertama hanya melepas hasil ambang", atau "kami yang pertama menghitung ulang |q| di server" — semuanya sudah ada di **Shimizu et al. 2015** (Z_i = Tversky berambang Def. 1 dengan α = β = 1, θ = a/b).
- "Desain gabungan dalam satu sirkuit adalah kontribusi kami" — itu hanya bingkai penyajian (REV19 M2).
- "BFV menahan dokter jahat" tanpa kualifikasi — hanya dokter yang memanipulasi nilai q, bukan ciphertext cacat, dan bergantung pada koin r yang segar (REV19 M4).
- "Stage 2 memakai ulang sirkuit Stage 1 tanpa perubahan" — rotasi/slot (n = 16384) dan pemilih koin r berubah (REV19 M1).
- Venue, tenggat konferensi, aturan kelulusan — tidak dibahas di rapat ini.

---

## 6. Peta slide → bagian panduan

Deck yang dicek berisi 26 slide (21 inti + 5 lampiran; versi tambalan REV19 pukul 12.13 JST, dicek 12.15). Nomor slide tidak berubah dibanding versi 11.08. Bila deck berubah, nomor slide bisa bergeser.

| Slide | Isi singkat | Bagian panduan |
|---|---|---|
| 1 | Judul: security sebagai fokus | §1 |
| 2 | Dari PR2 ke refocus (angka WP1 REAL) | §2.1 |
| 3 | Yang dipertahankan / baru / dibekukan; dua lapis security | §2.1 |
| 4 | Masalah: mencari pasien serupa tanpa membuka genom | §2.2 |
| 5 | Model ancaman Stage 1 | §2.2 |
| 6 | Desain Stage 1: satu sirkuit BFV depth 1 (mask m_j = 1 hanya di slot panel aktif) | §2.3 |
| 7 | Kebijakan kueri ditegakkan sistem | §2.3 |
| 8 | Apa yang dihentikan kebijakan dan apa yang tidak | §2.3 |
| 9 | Temuan implementasi BFV SIMD | §2.4 |
| 10 | Kebenaran dan biaya BFV (SYNTHETIC) | §2.4 |
| 11 | Kebocoran: pemegang kunci memulihkan sebagian besar q | §2.5, Q2 |
| 12 | Baseline Paillier: angka kelayakan pertama (SYNTHETIC, diterima REV18) | §2.5, Q8 |
| 13 | Kontribusi jujur 1/2: yang sudah terbit | §2.6, Q1 |
| 14 | Kontribusi jujur 2/2: tiga kandidat sempit; bobot security ada di Stage 2 | §2.6, Q1 |
| 15 | Data siap: WP1b diterima REV17; slot cadangan UNUSED wajib m_j = 0 (REV17 M1); pilot spike-in terlalu mudah | §2.7, Q10 |
| 16 | Ringkasan hasil sementara dengan label | §2.4–2.7 |
| 17 | Yang masih kurang | §2.8 |
| 18 | Langkah berikutnya: mulai dari desain spike-in realistis | §2.9 |
| 19 | **Baru:** dari Stage 1 ke Stage 2 — yang dibawa dan yang berubah | §2.10, Q12 |
| 20 | **Baru:** di mana kontribusi direncanakan per tahap | §2.10, Q11 |
| 21 | Pertanyaan untuk Sensei | §2.9, §4 |
| 22 | Lampiran A: sketsa Stage 2 dan rencana bukti | §2.10, Q3 |
| 23 | Lampiran B: siapa melihat apa (BFV vs Paillier) | §2.5, Q8 |
| 24 | Lampiran C: referensi | §2.6 |
| 25–26 | Lampiran D–E: log proses | — |

*Sumber angka:* `experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL.md`; `experiments/results/maf_external_reference_REAL_2026-11-24/maf_external_reference_REAL.md`;
`experiments/results/clinvar_chr22_REAL_2026-11-15/`; `experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md` dan `gm_feasibility_REAL.md`;
`experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md`; `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/`;
`internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md` (via usulan v7 §3a); `internal_review/reviews/review_REFOCUS1_v7_recheck_v1_2026-12-01.md`;
`experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.md`; `internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md` (REV17); `internal_review/reviews/review_PAIL1_paillier_v1_2026-12-01.md` (REV18);
slide 19–20 dan naskah `presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md`; usulan v7 §3c, §4;
`research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (Ringkasan, §1, §3a, §3b, §3e, §6).
