# Review independen Progress Report 2 v2 — 24 November 2026

## Ringkasan

**Belum siap dipresentasikan tanpa revisi.** Angka utama WP1 pada tabel dan dua chart cocok dengan berkas hasil, dan angka ClinVar 43 serta pembawa 1/8/42 juga cocok dalam lingkup yang diukur. Namun, keamanan modulus disimpulkan dari bobot rekam saja tanpa membatasi koefisien ambang dan bobot kueri; ini dapat menghasilkan keputusan bertanda yang salah. Slide klinis juga mencampur keluaran C1 dan J1, sementara rancangan satu signature bertentangan dengan pemisahan kalibrasi/uji berdasarkan signature. Naskah salah menyebut rentang median JPT dan beberapa klaim prosedural atau klinis perlu dibatasi. Review ini berdasarkan teks dan data chart PPTX, naskah, generator dan berkas hasil; tampilan dan overflow tidak diverifikasi melalui render.

## Verdict A–G

| Butir | Verdict | Lokasi dan alasan |
|---|---|---|
| A Angka | SEBAGIAN | Slide 3–8, 15 dan chart slide 5 cocok untuk nilai yang diperiksa; naskah baris 18 salah 47–127; ±46 menit tidak ditemukan bukti durasinya dalam log hasil yang diperiksa; rincian ada di tabel. |
| B Label | SEBAGIAN | Slide 3, 5, 10, 15, 17, 19 membedakan REAL, SYNTHETIC, dan ilustrasi; slide 20 menyebut correctness 0 mismatch sebagai sesuatu yang ditunjukkan, padahal baru target. |
| C Klaim | SEBAGIAN | Slide 18 τ parameter kueri; slide 17 bias ukuran; slide 1, 3 v5b; slide 20 menjelaskan C1. Namun slide 12–14 mencampur C1/J1, dan beberapa klaim privasi/kesehatan terlalu pasti. Tidak ditemukan klaim offset atau 1 bit sebagai baru. |
| D Sitasi dan alat | SEBAGIAN | Slide 12–13 menandai MME dan nama alat `[to be verified]`; klaim alur klinis dan persamaan gene matching masih perlu verifikasi, tidak cukup hanya melabel nama. Tidak tampak DOI yang dibuat-buat dalam teks slide. |
| E Notasi | SEBAGIAN | Slide 16–20 memakai q, x, irisan, Z dan t secara dapat dipahami, tetapi menghilangkan indeks i; batas t dan syarat nonkosong tidak lengkap pada slide 19. |
| F Naskah | SEBAGIAN | Baris 10–54 mencakup slide 1–21 berurutan dan baris 58–59 mencakup 22–23; rentang JPT salah di baris 18, dan pembacaan ALL di baris 50 ambigu. |
| G Kejelasan | SEBAGIAN | Slide 6 dan 14 padat; slide 9 dan 21 memecah daftar keputusan dan status rekomendasi; istilah MAF, HPO, ROC/PR, penetrance, Guard dan Enc2Share membutuhkan penjelasan ringkas. |

## Tabel pemeriksaan angka

Path sumber relatif ke root. `J`, `E`, `A` = `experiments/results/wp1_maf_REAL_2026-11-15/vcf_jpt_filter_measure.md`, `vcf_eas_filter_measure.md`, `vcf_all_filter_measure.md`; JSON dengan nama sama memuat lima repeat. `C` = `experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md`. Angka pada tabel slide 6 adalah repeat 0 kecuali kolom rentang kosong.

| Slide/lokasi | Angka | Sumber | Cocok/tidak |
|---|---|---|---|
| 2 | 104 orang, 208 haplotipe, <1% maksimum 2 kopi | J; aritmetika 2/208 < 0,01 | Cocok; frekuensi dapat dihitung tetapi resolusinya kasar, jadi “cannot be checked” terlalu mutlak. |
| 3 | 205.612.353 B, MD5 VCF afdf383a…, JPT 104, EAS 504, ALL 2.504 | `experiments/results/wp1_maf_REAL_2026-11-15/process_log/01_input_data_1000G.txt` | Cocok. MD5 indeks cc305093… dan GRCh37/VCF 4.1 tercatat di CLAUDE.md §7 2026-11-11, bukan pada log hasil tersebut; belum diverifikasi ulang dari file mentah. |
| 3–4 | 1.103.547 record; 1.055.454 SNP; polimorfik 155.475/304.669/1.051.673 | J/E/A | Cocok. |
| 4 | Pool A1 J/E/A: 51.673/198.241/945.245; A2: 56.571/190.983/880.724 | J/E/A | Cocok. |
| 4 | Pool B J/E/A: 51.056/198.241/880.724; C: 62.261/210.808/917.634 | J/E/A | Cocok. Kesamaan jumlah pool saja tidak membuktikan identitas setiap lokus. |
| 5–6 chart/tabel | JPT A1: 60,5 (40–92), 125 (76–172); A2: 85 (53–121), 166 (110–238) | J | Cocok; urutan L=4096, 8192. |
| 5–6 chart/tabel | JPT B: 47 (24–81), 97 (59–154); C: 62,5 (37–95), 127 (81–199) | J | Cocok; kosong 0 di seluruh repeat. |
| 5–6 chart/tabel | EAS A1: 16 (4–41), 32 (11–77); A2: 24 (6–44), 47 (23–68) | E | Cocok. |
| 5–6 chart/tabel | EAS B: 16 (4–35), 31 (5–76); C: 21 (7–44), 44 (12–94) | E | Cocok; kosong 0 di seluruh repeat. |
| 5–6 chart/tabel | ALL A1: 16 (0–89), 35 (0–164); A2: 6 (0–33), 12 (0–55) | A | Cocok. Kosong A1 repeat 0/rentang: 20/(20–26), 2/(1–2); A2: 17/(8–17), 1/(0–1). |
| 5–6 chart/tabel | ALL B: 6 (0–34), 13 (1–52); C: 8 (0–48), 16 (1–85) | A | Cocok. Kosong B: 20/(7–24), 0/(0–1); C: 1/(0–2), 0/(0–0). |
| 6–7, 19 | 238, 500, selisih 262; kosong ALL 0–26 dan 0–2; JPT/EAS 0 | J/E/A dan JSON | Cocok sebagai hasil panel yang diuji dan parameter; 238 bukan bukti keamanan semua kueri/panel/ambang. |
| 8 dan naskah 18 | JPT median 47–127; seluruh median 6–127 | J/E/A | **Tidak cocok:** maksimum JPT dan keseluruhan repeat 0 adalah 166 (JPT A2 L=8192). ALL 6–35 cocok. |
| 9, 18–19 | 0–26; τ=1/20, a=1, b=20; t=65.537 atau 1.032.193; L=4096/8192; w=500 | A; `CLAUDE.md` §3; metode §5–6 | Cocok sebagai rentang teramati, parameter atau contoh; bukan bukti keamanan t untuk τ sembarang. |
| 10/naskah 28 | ±46 menit ALL | `experiments/results/wp1_maf_REAL_2026-11-15/run_ALL.txt` dan `process_log/07_wp1_maf_measure_all.txt` | Tidak ditemukan durasi dalam dua log yang diperiksa; angka ada di CLAUDE.md §7 2026-11-15. Tambahkan bukti waktu atau tandai estimasi tidak terverifikasi. |
| 15 | 43 SNV P/LP cocok POS/REF/ALT; ≥1 pembawa 1/8/42 di JPT/EAS/ALL | C | Cocok. Ini jumlah lokus dengan pembawa di tiap tier, bukan jumlah individu pembawa; 43 mencakup satu lokus dengan 0 pembawa ALL. Tidak membuktikan 20 lokus tersedia pada satu gen. |
| 15 | k=20; 70–100% | `presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md` §2 | Rencana sintetis, bukan hasil ClinVar; tidak ada sumber hasil yang menunjukkan realisasi atau validasi. 70–100% adalah probabilitas penanaman per lokus dalam metode, bukan penetrans klinis yang diukur. |
| 17, 19 | 142, 125, 60, 14, 1, 0; 14/270≈0,052; 1/266≈0,00376; 256/265/202; rasio ≈13; Z=+10/−246 | Metode §4 dan §6; hitung tangan | Cocok sebagai ilustrasi dengan bobot q=142. Angka 125 sesuai median JPT A1 8192, tetapi 142/60 dan irisan adalah contoh, bukan pengamatan pasien atau hasil eksperimen. |
| 20 | n=8192, depth 1, 3 rumah sakit, 0 mismatch | `CLAUDE.md` §3; metode §7 | Parameter/rancangan/target, bukan hasil REAL; 0 mismatch belum diukur. |
| 1–23 | Nomor slide, tanggal, tahun, urutan langkah, nomor keputusan, label 0/1 | PPTX dan brief | Identifikasi, definisi, atau rencana; bukan angka hasil eksperimen. |

## Temuan diurutkan berdasarkan prioritas

### KRITIS 1 — Guard 2 tidak dijamin oleh 238 < 500

**Lokasi:** slide 7 dan 19; naskah baris 22 dan 50; generator baris 183–185, 356. Slide menyatakan t=65.537 aman karena `|Z| ≤ (a+b)·500 ≪ 32.768`, padahal a dan b tidak dibatasi, |q| belum diukur, dan kondisi yang sebenarnya adalah `-2aw ≤ Z ≤ (b-a)w` untuk |q|,|x|≤w. Contoh τ=1/100 dengan dua vektor sama berbobot 500 memberi Z=49.500, melewati maksimum signed 32.768; nilai ini membantah klaim umum. Contoh τ=1/20 dengan w=500 menghasilkan batas −1.000…9.500 dan aman untuk t tersebut **jika** kedua bobot dibatasi dan encoding signed benar; hasil WP1 sendiri belum membuktikan syarat kueri atau panel baru setelah spike-in. Saran: tulis syarat eksplisit kedua bobot, a/b tereduksi dan bounded, uji `max(2aw,(b-a)w) ≤ (t−1)/2`, lalu ulangi setelah panel/spike-in dipilih. Terapkan juga pada t default, bukan menganggapnya otomatis aman untuk semua penyebut.

### PENTING 1 — C1 dan J1 tercampur dalam keluaran serta privasi

**Lokasi:** slide 11–14, 20; naskah 34–40, 52. Slide 12–13 memberi keluaran “1 bit” pada kolom C1/J1, padahal slide 20 menyatakan pemegang kunci C1 membaca Z; 1 bit adalah target J1. Klaim slide 14 “safe” dan tidak ada profil dibuka sebelum cocok mengabaikan kebocoran dari kueri berulang, metadata dan model ancaman; J1 masih rencana. Slide 11 juga keliru menyatakan skor selalu tersembunyi dalam FHE dan kalibrasi hanya mungkin saat skor terlihat. Saran: pecah C1 (pemegang kunci melihat Z) dan J1 (target 1 bit dalam model ancaman yang dijelaskan); nyatakan risiko keluaran berulang, dan sebut plaintext sebagai pilihan praktis untuk kalibrasi, bukan satu-satunya cara.

### PENTING 2 — Desain signature dan evaluasi belum konsisten

**Lokasi:** slide 15, 18, 21; naskah 42, 48, 54. Slide 15 menetapkan satu signature k=20, sedangkan slide 18 dan 21 mensyaratkan pemisahan berdasarkan signature; satu signature tidak dapat dibagi menjadi signature kalibrasi dan uji yang saling terpisah. Dari 43 lokus total tidak mengikuti ketersediaan 20 untuk satu gen; tabel C memuat 3 LZTR1 dan 4 CHEK2 pada daftar 43, bukan 20 masing-masing. Kontrol juga tidak otomatis bebas signature karena varian P/LP sudah ada di latar. Saran: sebut k=20 dan satu/multi-gen sebagai usulan bersyarat; periksa ketersediaan, atur label dan latar, lalu pilih beberapa signature independen untuk split atau ubah klaim generalisasi dan jelaskan split lain. Sebut 70–100% probabilitas penyisipan, bukan penetrans penyakit yang tervalidasi.

### PENTING 3 — Angka ringkasan salah dan bukti durasi tidak jelas

**Lokasi:** slide 8; naskah baris 18, 28. Median repeat 0 JPT A2 L=8192 adalah 166, sehingga rentang JPT 47–166 dan semua tier 6–166, bukan 47–127 dan 6–127. Waktu ±46 menit disebut, tetapi log run dan transkrip ALL yang diperiksa tidak mencatat elapsed time. Saran: perbaiki dua rentang, lampirkan bukti pengukuran waktu atau hapus/tandai sebagai estimasi yang belum diverifikasi.

### PENTING 4 — Kedekatan klinis dan metrik terlalu pasti

**Lokasi:** slide 12–16; naskah 36–44. Label `[to be verified]` berlaku pada nama, tetapi generalisasi alur MME, profil yang dibuka, semua donor “healthy”, dan klaim “same gene” identik dengan gene-level Jaccard belum dibuktikan. Kesamaan satu gen adalah overlap nonkosong; Jaccard plus ambang dapat menghasilkan keputusan berbeda untuk himpunan multigen. “Variant-level should fail S2” juga tidak universal karena latar dapat beririsan. Pernyataan cosine “depth 2” belum menjelaskan perbandingan kuadrat, penanganan akar, dan batas overflow; rencana sumber menyebut cosine sebagai baseline plaintext C1, sehingga slide 16 “not in C1” ambigu. Saran: beri label skema klinis ilustratif dan verifikasi sumber primer; ganti “donor sehat” dengan deskripsi data dan keterbatasan fenotipe yang didukung; jelaskan gene-level sebagai pendekatan berbeda, hasil S2 sebagai hipotesis, dan bedakan cosine plaintext dari implementasi terenkripsi yang belum ditetapkan.

### PENTING 5 — Klaim independensi filter dan identitas pool terlalu kuat

**Lokasi:** slide 4, 8–9; naskah 24–26. EAS_AF berasal dari sampel EAS yang diuji dan global AF dari ALL yang diuji; bukan referensi eksternal independen. Pemilihan pool juga mensyaratkan polimorfik dalam tier, sehingga rule tetap bergantung kohort. Jumlah pool sama tidak dengan sendirinya membuktikan himpunan identik, meskipun sumber proyek mencatat ekuivalensi. Saran: sebut referensi populasi 1000G yang bertumpang tindih dan pool polimorfik per tier; jika mempertahankan kata identik, dukung dengan perbandingan daftar lokus atau jelaskan dasar perhitungan dan batasnya.

### MINOR — Keterbacaan, notasi dan keputusan

**Lokasi:** slide 2, 6, 9, 14, 16, 19–21; naskah 10, 50, 62. Slide 2 mengatakan <1% tidak dapat diperiksa pada 104 orang, padahal dapat dihitung dengan resolusi 1/208; isu sebenarnya estimasi kasar. Slide 6 dan 14 padat menurut teks/generator; verifikasi tampilan perlu render. Definisikan MAF, HPO, ROC/PR dan Enc2Share; gunakan x_i dan Z_i konsisten, jelaskan q dan rekam yang diindeks harus nonkosong. Baris 50 “ALL dibuang dari indeks” dapat dibaca seluruh kohort dibuang: sebut hanya rekam kosong. Samakan daftar akhir: slide 9 mencakup keputusan rekam kosong dan panel, slide 21 lima keputusan tetapi tidak memuat rekam kosong, penutup naskah memuat enam, sementara baris 10 menjanjikan satu. Perjelas mana rekomendasi dan mana persetujuan yang diminta.

## Perbaikan wajib sebelum presentasi

1. Koreksi syarat Guard 2, batas koefisien dan bobot kueri; tandai 0 mismatch sebagai target.
2. Pisahkan keluaran dan privasi C1/J1; batasi klaim klinis dan kebocoran sesuai model ancaman.
3. Selaraskan jumlah signature, split dan label kontrol; pastikan ketersediaan lokus sebelum menyatakan k=20 layak.
4. Perbaiki rentang median JPT dan keseluruhan; beri sumber waktu atau hapus angka ±46 menit.
5. Koreksi narasi filter referensi dan klinis, klarifikasi cosine, lalu samakan daftar keputusan slide/naskah.
6. Render semua slide di luar repo, cek overflow dan keterbacaan termasuk tabel slide 6 dan slide 14, lalu verifikasi ulang deck dan naskah hasil revisi.

## Metode dan batas review

- Dibandingkan teks `ppt/slides/slide*.xml`, data cache `ppt/charts/chart*.xml`, naskah bernomor baris, generator, ringkasan dan JSON hasil WP1, tabel ClinVar, dua brief, metode v2 dan CLAUDE.md §3–§4/§7. Grafik native dibandingkan dengan tabel sumber per tier/filter/L; nilai tabel slide 6 diperiksa per baris. Catatan generator juga diperiksa untuk klaim relevan.
- Tidak merender PPTX, memeriksa isi gambar screenshot lampiran atau mengulang eksperimen/MD5 dari data mentah; visual, overflow, dan isi gambar lampiran tetap belum diverifikasi. Sumber metode dipakai untuk membedakan rencana dari hasil, bukan sebagai bukti empiris. Tidak menambah DOI atau sitasi baru.
