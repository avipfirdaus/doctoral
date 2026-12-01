# REV1 — Review independen LR1/LR2: novelty C1/J1

Tanggal: 15 November 2026. Reviewer: Codex. Status: review A–F selesai dengan batas akses yang dinyatakan; bukan persetujuan submit. Tidak menjalankan eksperimen atau mengubah dokumen sumber. Basis git: `a388057`; LR1/LR2, lima catatan sumber dan novelty validation masih untracked pada awal review. Tidak ada commit/push.

## 1. Ringkasan

Positioning baru C1/J1 **SEBAGIAN dapat dipakai**, sebagai hipotesis kontribusi empiris dan sistem yang masih harus dibuktikan. Larangan mengklaim aljabar Z_i, keluaran satu bit, Jaccard privat SNP, Enc2Share, benchmark MHE–MP-SPDZ generik, dan query budget sebagai penemuan baru sudah beralasan. C1 berpotensi cukup untuk paper IEEE dua halaman jika menghasilkan evaluasi terkontrol, kalibrasi di data terpisah, dan pengukuran BFV nyata; daftar konfigurasi yang sangat spesifik saja tidak membuktikan novelty. Label yang benar ialah latar genom asli dengan label penyakit/sinyal ClinVar sintetis, bukan validasi klinis pasien penyakit langka. J1 masih layak diteliti sebagai instansiasi komposisi yang dikenal, tetapi klaim komite dengan bit saja perlu dibandingkan lebih ketat dengan threshold PSI, bukan hanya SPQ. Klaim modulus MP-SPDZ perlu dibatasi pada algoritma perbandingan yang dipilih, sedangkan jaminan entropi, serangan Mode A, dan implementasi impor share memerlukan koreksi substantif. Rekomendasi akhir: lanjutkan eksperimen C1, revisi positioning kanonik melalui pemilik dokumen, dan tahan klaim keamanan/novelty kuat J1 sampai bukti protokol serta evaluasi kebocoran tersedia.

## 2. A — Verifikasi sitasi

**Verdict A: SEBAGIAN.** Banyak jangkar utama benar, tetapi label baca LR1 terlalu optimistis untuk HE-PPJoin, ada metadata penulis rusak, dan sebagian klaim keamanan baru terverifikasi pada abstrak. TERVERIFIKASI di bawah berarti metadata dan klaim terbatas yang disebutkan sudah ditemukan langsung pada sumber primer/teks dokumen; bukan seluruh isi paper telah diaudit. METADATA SAJA mencakup halaman abstrak primer jika mekanisme yang diminta belum terbaca. Semua PDF yang gagal dibuka ditandai **[PERLU VERIFIKASI]**; gagal akses tidak berarti sitasi salah. Crossref diperiksa langsung lewat `https://api.crossref.org/works/<DOI>` tanpa menyimpan unduhan.

| Sumber | Status, kedalaman baca reviewer | Bukti dan batas klaim |
|---|---|---|
| Essex, TIFS 14(10), 2623–2632 (2019), **10.1109/TIFS.2019.2903651** | **TERVERIFIKASI**, Crossref + bagian kunci preprint penulis | Nama Aleksander Essex, judul dan DOI cocok. Threshold Dice berbasis HE aditif sudah ada. Kesetaraan Jaccard–Dice membatasi klaim aljabar baru. [Preprint](https://whisperlab.org/papers/SASM_PRL-TIFS-19.pdf), [Crossref](https://api.crossref.org/works/10.1109/TIFS.2019.2903651). Tidak perlu menunggu Xplore untuk menganggap DOI ini terkonfirmasi. |
| Brainlab, **US11750364B2**, Shiva Ashish Thumparthy | **TERVERIFIKASI**, bagian deskripsi paten; sumber reproduksi Google Patents | Prioritas 17-03-2020, grant 05-09-2023. Deskripsi mendukung bentuk Tversky bertanda, packing dan BFV/BGV; hasil mencakup matriks ukuran bertanda yang didekripsi. Jangan menyamakan narasi “binary match” dengan bukti kriptografi hanya satu bit terungkap. [Deskripsi paten](https://patents.google.com/patent/US11750364B2/en). Ruang lingkup klaim legal tidak dinilai. |
| Salem, Berrang, Humbert, Backes, PoPETs 2019(1):47–67, **10.2478/popets-2019-0004** | **TERVERIFIKASI**, bagian protokol dan §9.1 | Euclidean/Pearson, pilihan keluaran bit/skor, serta SVT dengan batas kueri dan hasil positif memang dibahas. Pertahanan §9.1 memakai setting RS mengetahui ukuran, pengguna mendapat indikator; jangan menganggap seluruh setting bit memakai DP. [PDF primer](https://petsymposium.org/popets/2019/popets-2019-0004.pdf). |
| Mouchet, Troncoso-Pastoriza, Bossuat, Hubaux, PoPETs 2021(4):291–311, **10.2478/popets-2021-0071** | **TERVERIFIKASI**, §4.7 dan evaluasi | Enc2Share menghasilkan share aditif di R_t; berbeda dari PubKeySwitch. Evaluasi melawan MP-SPDZ/Overdrive ada. Klaim primitif jembatan dan benchmark generik baru tidak bertahan. [PDF primer](https://petsymposium.org/popets/2021/popets-2021-0071.pdf). |
| Woods, Kramer, Xu, Jiang, JMIR Bioinform Biotech 4:e44700 (2023), **10.2196/44700** | **TERVERIFIKASI**, HTML metode/hasil/diskusi | **0,36 s** semi-honest dan **2,16 s** malicious honest-majority untuk dua set masing-masing 400.000 SNP benar. Diskusi juga mengusulkan satu inequality check di akhir; jadi “MPC Jaccard + threshold” bukan ruang kosong. Angka ini bukan latency pencarian N pasien atau benchmark WAN J1. [Artikel primer](https://bioinform.jmir.org/2023/1/e44700). |
| Ghai, Yao, Ravi, Szekely, **arXiv:2208.07999**, DOI **10.48550/arXiv.2208.07999** | **TERVERIFIKASI**, algoritma 1–3 dan §4.1 | Skema protokol yang dinyatakan adalah **threshold BGV**, bukan tiga skema BFV/BGV/CKKS sekaligus. `IsMatch` mendekripsi selisih token tersamarkan untuk mendapat Boolean; PSI menghitung jumlah kecocokan, kemudian HE-Verify membandingkan `overlap >= alpha` di kontrol biasa. Bukan sirkuit akhir yang membandingkan overlap terenkripsi menggunakan polinomial. Juga bukan sekadar klien mendekripsi satu overlap terenkripsi di akhir. [Teks primer](https://arxiv.org/html/2208.07999). |
| Mahdi, Al Aziz, Alhadidi, Mohammed, JBHI 23(6):2611–2618 (2019), **10.1109/JBHI.2018.2881086** | **METADATA SAJA**, abstrak PubMed; teks penuh **[PERLU VERIFIKASI]** | Prefix-tree, enkripsi dan GC semi-honest didukung abstrak. Metrik eksak, jumlah lokus dan penerima skor/ID tidak diselesaikan oleh abstrak; jangan isi pasti. [Rekaman primer bibliografis](https://pubmed.ncbi.nlm.nih.gov/30442622/). |
| Raisaro et al., JAMIA 24(4):799–805 (2017), **10.1093/jamia/ocw167** | **TERVERIFIKASI**, Crossref + bagian strategi S3 HTML penerbit | Budget **per individu genom, per pengguna terautentikasi**, berkurang saat genom berkontribusi pada jawaban positif dan bergantung frekuensi alel. Bukan identik dengan hard cap 20 kueri. [Artikel penerbit](https://academic.oup.com/jamia/article/24/4/799/3038412). Daftar penulis LR1 baris 31 **SALAH**, lihat E. |
| Chillotti, Orsini, Scholl, Smart, Van Leeuwen, Scooby, SCN 2022, 540–563, **10.1007/978-3-031-14791-3_24** | **METADATA SAJA**, Crossref + abstrak penerbit; konstruksi penuh **[PERLU VERIFIKASI]** | Judul/tahun/penulis benar. Abstrak eksplisit memperkenalkan HEDS dan HSS. Tidak cukup untuk mengesahkan pilihan distribusi flooding atau kode E2S J1. [Penerbit](https://link.springer.com/chapter/10.1007/978-3-031-14791-3_24). |
| Son, Paik, Kim, Kim, Chung, Seo, IEEE Access 13:217108–217125 (2025), **10.1109/ACCESS.2025.3648455**, ePrint 2025/054 | **METADATA SAJA**, Crossref + abstrak ePrint; PDF **TIDAK DAPAT DIAKSES (403)** | Judul benar. Abstrak primer menyatakan cosine, CKKS, threshold comparison, packing dan penanganan aproksimasi sign bersama noise flooding. Detail pemegang kunci/sirkuit tetap **[PERLU VERIFIKASI]**. [ePrint](https://eprint.iacr.org/2025/054), [Crossref](https://api.crossref.org/works/10.1109/ACCESS.2025.3648455). |
| Cheon, Choe, Passelègue, Stehlé, Suvanto, **ePrint 2024/127** | **METADATA SAJA**, abstrak primer dan venue; PDF **TIDAK DAPAT DIAKSES (403)** | Judul *Attacks Against the INDCPA-D Security of Exact FHE Schemes* dan venue **ACM CCS 2024** terkonfirmasi. Abstrak mendukung serangan exact FHE dan perluasan threshold dengan correctness longgar. Instansiasi terhadap oracle bit J1 **[PERLU VERIFIKASI]**. [ePrint primer](https://eprint.iacr.org/2024/127). |
| Checri, Sirdey, Boudguiga, Bultel, CRYPTO 2024, **ePrint 2024/116**, DOI **10.1007/978-3-031-68382-4_1** | **METADATA SAJA**, abstrak primer + Crossref/penerbit; PDF **TIDAK DAPAT DIAKSES (403)** | Nama/judul/venue benar. Abstrak mendukung kebutuhan proper smudging untuk threshold BFV/BGV/CKKS. Tidak membuktikan setiap pipeline bit J1 otomatis dapat dieksploitasi. [Penerbit](https://link.springer.com/chapter/10.1007/978-3-031-68382-4_1), [ePrint](https://eprint.iacr.org/2024/116). |

Sumber tambahan yang menopang koreksi di bawah: [dokumentasi primer MP-SPDZ](https://mp-spdz.readthedocs.io/en/latest/non-linear.html) dan [Compiler/comparison.py](https://github.com/data61/MP-SPDZ/blob/master/Compiler/comparison.py), dibaca langsung melalui raw GitHub; khususnya `Mod2mField`, `PRandM`, dan `require_bit_length(k + kappa)`. Nomor baris kode daring merujuk master saat akses, bukan commit yang dipatok; reproduksi harus mematok versi. Tidak ada eksperimen compiler/protokol dalam review ini.

## 3. Temuan B–F, berdasarkan keparahan

Singkatan lokasi: **LR2** = `experiments/results/gap_analysis_C1_J1_v1_2026-11-10.md`; **LR1** = `research_management/reports/slr_expansion_v1_2026-11-10.md`; **NV** = `experiments/results/novelty_validation_v1_2026-11-10.md`. Semua nomor baris adalah file pada sesi ini.

### F01 — Kritis: baseline J1 harus menghasilkan fungsi keluaran identik

**Butir C/F: SEBAGIAN. Lokasi:** LR2:137,189–205; LR1:23,80–84.

**Masalah:** “versus Jaccard-MPC penuh” dapat menyesatkan jika MPC menghitung pembagian/skor sementara hybrid hanya memerlukan indikator. Penghematan demikian berasal dari fungsi berbeda. Membandingkan MPC honest-majority dengan hybrid yang mengklaim tahan dua RS berkolusi juga tidak setara.

**Bukti/analisis reviewer:** MPC murni dapat memakai Z_i dan satu perbandingan yang sama, tanpa pembagian Jaccard. Pilih baseline utama semi-honest dishonest-majority tiga pihak jika target toleransi kolusi dua dari tiga; jangan menyimpulkan keamanan MPC dari threshold kunci BFV saja.

**Saran:** Hitung inner product, norma, Z_i, bit dan OR identik dalam baseline; samakan ancaman, input, kebocoran output, hardware dan jaringan. Pisahkan setup, input upload, preprocessing MPC, E2S, online latency, bandwidth dan amortisasi. Woods menjadi preseden aplikasi, bukan angka pembanding langsung tanpa reproduksi.

### F02 — Kritis: memasukkan share E2S sebagai input biasa MPC berisiko membuka share

**Butir C/D/F: SEBAGIAN. Lokasi:** catatan `..._sources/j1_hybrid_he_mpc_and_baselines.md`:92–94; LR2:150–151,194–195.

**Masalah:** catatan mengusulkan menulis tiap share ke `Player-Data/Input-P*-0`. File tersebut bukan bukti bahwa register `[Z]` sudah terbentuk atau bahwa share impor valid.

**Bukti/analisis reviewer:** Jika z_1,z_2,z_3 adalah share aditif modulo t, MPC harus menginput setiap z_m secara **secret**, lalu menghitung `[Z] = [z_1]+[z_2]+[z_3] mod t`. Jika output MPC dibuka per share, nilai pulih; jika field p berbeda dari t, penjumlahan tidak merepresentasikan nilai bertanda semula tanpa konversi. Koefisien R_t juga bukan langsung slot SIMD; perlu decoding linear yang benar. “Satu skalar” ialah satu pesan logis per pasien, bukan satu ciphertext fisik kecil atau satu pertukaran untuk seluruh basis data.

**Saran:** Tentukan antarmuka secret input, field, decoding slot, dan representasi signed secara eksplisit. Buktikan bahwa transcript tidak membuka partial sum/slot lain, dan cocokkan protokol MPC dengan ambang kolusi. Ini pekerjaan implementer, tidak dilakukan reviewer.

### F03 — Tinggi: U1 terlalu mutlak tentang modulus

**Butir D(2): SEBAGIAN. Lokasi:** LR2:19,145–150,225,329; catatan hybrid:62–66.

**Masalah:** “prime-field MP-SPDZ memerlukan sekitar 52/60 bit” berlaku untuk jalur statistik tertentu, bukan teorema untuk semua perbandingan field.

**Bukti:** dokumentasi memisahkan unknown prime (diberikan runtime `-P`) dari known prime (diberikan saat kompilasi). Kode `PRandM` baris 330–335 meminta `k + program.security` bit, termasuk saat memakai edaBits. Karena itu field 20 bit gagal memenuhi jalur ini jika k sekitar 12 dan s=40. Jalur exact-prime menggunakan dekomposisi lain; tidak boleh dikesampingkan hanya dengan ukuran modulus. Klaim catatan bahwa domain kecil relatif p otomatis membuat jalur known-prime tidak berlaku tidak dibuktikan.

**Saran:** Pilih dan patok jalur compiler/protokol lebih dahulu. Laporkan k signed, s, p/t, bound input, opsi compiler dan smoke test. Sekitar 52 bit hanya ilustrasi untuk k=12; 60 bit opsi rekayasa, bukan keharusan matematis. Jika memakai ring `semi2k`, konversi share wajib; mengganti opsi runtime saja tidak cukup.

### F04 — Tinggi: Guard 2 membutuhkan batas a,b, bukan hanya w_max

**Butir D/F: SEBAGIAN. Lokasi:** LR2:52,149,329; `CLAUDE.md` §3A; `MASTER_RESEARCH_PLAN.md` §5.

**Masalah:** t=1032193 dan bahkan rekomendasi 60 bit tidak aman secara universal bila a,b boleh berubah tanpa batas. Dua representasi rasional sama bisa memperbesar Z tanpa mengubah τ.

**Bukti/analisis reviewer:** untuk u=|q|, v=|x|≤w, c=intersection, a≤b, berlaku **−2aw ≤ Z ≤ (b−a)w**. Bound ini tercapai oleh set terpisah/identik jika domain cukup besar. Untuk domain dense panjang L, batas negatif yang lebih ketat adalah −aL. Guard harus memastikan t/2 melebihi maksimum nilai absolut yang diizinkan. Memilih τ dengan penyebut besar memengaruhi k MPC dan noise budget HE.

**Saran:** Reduksi gcd(a,b), batasi penyebut/koefisien, dokumentasikan galat rasionalisasi τ dan uji Z=0, min/max, serta kasus mendekati t/2. Contoh modulus aman untuk koefisien kecil tidak boleh dipromosikan menjadi default semua τ.

### F05 — Tinggi: Teorema 1 bukan jaminan re-identifikasi atau LD

**Butir D(4)/B: SETUJU pada kritik inti, SEBAGIAN pada rumus mitigasi. Lokasi:** LR2:170–187,343–353; `SLR_Research_Gap_Analysis.md`:88–106; NV:18,27,55,66.

**Masalah:** B keluaran bit memberi counting bound umum. LD tidak ditangani hanya dengan mengganti H(X) menjadi L h̄_LD. Entropi marginal lokus menjumlah sebagai **upper bound**, bukan lower bound atas joint entropy; memakai angka itu sebagai denominator dapat melebihkan sisa ketidakpastian. Carrier frequency juga berbeda dari minor allele frequency.

**Bukti/analisis reviewer:** dengan informasi samping S dan transcript T adaptif yang dibatasi B bit, **I(X;T|S)≤H(T|S)≤B** tetap benar. Faktor H2(α) membutuhkan kontrol distribusi output yang sesuai; α klinis rata-rata bukan α penyerang. Adaptivitas sendiri tidak membatalkan bound marginal jika semua marginal memang dibatasi; masalah utamanya ialah α itu belum dijamin. Pada Mode B seluruh vektor N bit atau OR per tiga RS, transcript bukan satu bit total. Korelasi antar pasien membuat jawaban tentang pasien lain relevan bagi target.

**Saran:** jadikan counting bound lemma sekunder dengan S, kueri publik, panjang keluaran, penolakan dan adaptivitas eksplisit. Hapus angka 94,6–99,2% sebagai jaminan sampai lower bound entropi bersyarat yang sah tersedia. Fano pada typical set memerlukan asumsi asimtotik/probabilitas di luar typical set; bukan pembenaran otomatis untuk genom tunggal. “11,3 bit cukup” hanyalah kapasitas identifikasi 2504 kandidat, bukan bukti oracle Jaccard bisa mewujudkan setiap partisi kandidat.

### F06 — Tinggi: serangan Mode A bukan ekuivalensi keanggotaan sempurna

**Butir D(4): SEBAGIAN. Lokasi:** LR2:179–184,348; catatan leakage bagian Inferences.

**Masalah:** kalimat `B_OR=1 tepat ketika target ada` terlalu kuat.

**Bukti/analisis reviewer:** q=x_target memastikan true positive jika target ada dan memenuhi guard. Jika target tidak ada, pasien lain tetap dapat memiliki J≥τ; kembar/kerabat, signature sama, atau τ rendah memberi false positive. Untuk τ=1 sekalipun, bit menyatakan keberadaan profil sama, bukan identitas orang unik. Dalam game D0 versus D0∪{target}, advantage satu kueri dapat tinggi bila tidak ada tetangga yang melampaui ambang; nilainya harus diukur, bukan diasumsikan dari sparsity.

**Saran:** ubah menjadi serangan membership berpotensi tinggi satu kueri; laporkan TPR/FPR/advantage pada D0/D1 dan pengetahuan panel yang sama. Untuk Mode B, q=e_j dan τ≤1/|x_i| memang membuka x_ij persis pada vektor non-kosong. Floor τ>1/w_min memblokir konstruksi satu-irisan ketika |q|≥w_min, tetapi tidak membuktikan perlindungan group-testing, kueri tetangga, atau side information. Mengubah τ harus dihitung sebagai kueri; kueri sama berulang pada mekanisme random juga memakai budget.

### F07 — Tinggi: keamanan IND-CPA-D relevan, tetapi belum exploit J1

**Butir D(3): SEBAGIAN. Lokasi:** LR2:20,139–144,217,333–337; catatan leakage G7.

**Masalah:** relevansi threshold BFV benar; menyatakan pipeline bit “persis” oracle serangan tanpa memetakan view adversary terlalu jauh. Partial decryption dan ciphertext yang bisa dipilih klien perlu dibedakan dari bit yang dibuka di akhir MPC.

**Bukti:** abstrak primer Cheon dan Checri pada tabel A mendukung perlunya audit correctness dan smudging; tidak menyelesaikan analisis komposisi J1.

**Saran:** nyatakan siapa melihat partial decryptions/E2S, apakah cloud/klinisi bisa berkolusi dengan dua RS, apakah ciphertext malformed diizinkan, dan bagaimana abort/failure terlihat. Model semi-honest tidak otomatis mencakup ciphertext jahat; jika klaim diperluas, beri mekanisme validasi yang benar. Flag `NOISE_FLOODING_MULTIPARTY` saja bukan bukti CPA-D. Turunkan parameter flooding dari error hasil evaluasi, jumlah pihak/dimensi/kueri dan target statistical distance. U2 tidak boleh mengesahkan rasio simpangan baku 2^40 atau rumus konversi varians sebagai jaminan universal tanpa theorem dan konstanta yang relevan.

### F08 — Tinggi: novelty komite + bit bukan kosong di threshold PSI

**Butir C: SEBAGIAN. Lokasi:** LR1:13,40,83; LR2:119,135–137; NV:54.

**Masalah:** LR1 sudah mencantumkan Ghosh–Simkin dan PKC 2021 tetapi mengecilkan kedekatannya sebagai “bit implisit”. Eprint Ghosh–Simkin 2019 bagian multiparty cardinality testing yang terindeks primer menjelaskan threshold FHE bersama dan dekripsi bit similar/different; teks penuh versi ini gagal dibuka (403), sehingga detail tetap **[PERLU VERIFIKASI]**. Klaim umum “committee + 1 bit belum ada” karenanya tidak layak dipakai.

**Bukti tambahan:** Ghosh–Simkin PKC 2023 secara eksplisit membahas protokol bit threshold dengan output secret-shared (lihat §4 di bawah). Ini bukan Jaccard pasien langka, tetapi melemahkan novelty komposisi generik. Untuk ukuran set tetap n, ambang Jaccard berubah menjadi ambang intersection c≥ceil(2an/(a+b)); perbedaan denominator berubah adalah masalah representasi/domain, bukan penghalang universal.

**Saran:** pembeda J1 dibatasi pada aplikasi rare-variant, biaya mengevaluasi L lokus sebelum konversi, komposisi keamanan spesifik, dan privacy–utility empiris. “Satu Enc2Share per pasien” perlu dibandingkan dengan E2S terbatch dan MPC murni yang sudah dioptimalkan. Tidak ditemukan bukti primer dalam sesi ini yang sudah melakukan seluruh paket J1 persis; ini tidak membuktikan klaim pertama.

### F09 — Tinggi: C1 berpotensi layak, belum tervalidasi oleh rancangan saja

**Butir C: SEBAGIAN. Lokasi:** LR2:13,49,53,81–89; LR1:15,80,100.

**Masalah:** “opsi 1+2 sudah cukup” adalah prediksi reviewer internal, bukan jaminan penerimaan. Spike-in 20 varian P/LP yang identik dapat membuat overlap menjadi label yang sengaja menguntungkan Jaccard; P/LP dari banyak penyakit tidak otomatis satu signature penyakit yang sah. Carrier binary menghilangkan zigositas dan fase, sehingga bukan model diagnosis Mendelian lengkap.

**Bukti/analisis reviewer:** pada L tetap, **SMC=1−d_H/L** monoton persis terhadap −Hamming; ROC/AUC harus sama bila orientasi skor benar, termasuk ties. Tidak perlu empat kurva independen. Jika semua u=v tetap, Jaccard, cosine dan −Hamming juga semuanya monoton terhadap c; perbedaan ranking hanya muncul ketika ukuran berubah. Jaccard sendiri tetap sensitif terhadap ukuran dan bukan metrik klinis optimal universal.

**Saran:** tampilkan Hamming/SMC satu baseline dengan penjelasan ekuivalensi; evaluasi cosine, Jaccard dan strata ukuran. Split individu/signature sebelum kalibrasi τ; JPT merupakan bagian EAS sehingga keduanya bukan kohort validasi independen tanpa mengecualikan overlap. Hindari pasangan berbagi individu antara train/test, gunakan CI yang menghormati ketergantungan pasangan. Sertakan ablation k, dropout/noise dan burden, latar non-anggota, serta strata ancestry. Sebut “benchmark terkontrol dengan spike-in sintetis”, bukan bukti akurasi klinis. Pilih hasil paling informatif agar muat dua halaman; Guard 1/2 ialah syarat correctness pendukung.

### F10 — Sedang: mekanisme 0–0 dikoreksi benar, tetapi narasi ranking masih perlu dipertegas

**Butir D(1): SETUJU. Lokasi:** LR2:57–67,355; NV:63; MASTER:18 dan §3 Paper 3.

**Masalah:** dokumen lama mengaitkan Hamming/Euclidean dengan menghitung normal matches; itu salah. Rumus LR2 benar, tetapi frasa ranking “untuk |x_i| tetap” dapat mengaburkan ekuivalensi global SMC–Hamming pada L tetap.

**Bukti/analisis reviewer:** d_H=u+v−2c, squared Euclidean=d_H untuk biner. Contoh LR2 menghasilkan 78,118,60 dan J=20/98,0,0, benar. Menambah lokus 0–0 tidak mengubah d_H atau J; hanya normalisasi SMC berubah. Kedekatan yang bias burden adalah hasil empiris yang perlu diuji, bukan bukti Hamming selalu gagal.

**Saran:** terapkan U7 dengan koreksi ekuivalensi ROC di F09. Gunakan contoh sebagai ilustrasi analitis, bukan angka dataset.

### F11 — Sedang: nama Step 5 memang harus Enc2Share

**Butir D(5): SETUJU. Lokasi:** LR2:127,335; LR1:30,101; `SLR_Research_Gap_Analysis.md`:141–143; MASTER §5C.

**Masalah/bukti:** PubKeySwitch menargetkan ciphertext di bawah public key lain, bukan keluaran share aritmetika. Definisi Enc2Share pada §4.7 Mouchet adalah referensi langsung yang sesuai.

**Saran:** ubah terminologi melalui pemilik dokumen, sertakan distribusi mask, decoding dan pihak yang menyimpan share. Jangan menyatakan implementasi selesai hanya dengan mengganti istilah.

### F12 — Sedang: status baca dan metadata LR1/LR2 tidak konsisten

**Butir E: SEBAGIAN (arah kesimpulan selaras; detail belum bersih).**

| Lokasi | Kontradiksi/masalah dan bukti | Saran |
|---|---|---|
| LR1:24 vs LR1:90; LR2:54,308 | HE-PPJoin diberi label teks penuh tetapi gate akhir belum diketahui. Kini algoritma 1–3 bisa dicek; threshold BGV dan dekripsi equality tersedia. | Ganti baris arsitektur dengan hasil tabel A, bedakan membaca PDF dari memverifikasi klaim. |
| LR1:31 | Daftar penulis Raisaro 2017 mencampurkan nama yang tidak cocok Crossref. Daftar benar: Jean Louis Raisaro, Florian Tramèr, Zhanglong Ji, Diyue Bu, Yongan Zhao, Knox Carey, David Lloyd, Heidi Sofia, Dixie Baker, Paul Flicek, Suyash Shringarpure, Carlos Bustamante, Shuang Wang, Xiaoqian Jiang, Lucila Ohno-Machado, Haixu Tang, XiaoFeng Wang, Jean-Pierre Hubaux. | Impor ulang metadata, jangan salin daftar lama. Urutan ini diperiksa ulang dari rekaman Crossref lengkap; dua penulis bermarga Wang adalah orang berbeda. |
| LR1:43 (entri 21) | `Titus, Flower, Hagerty,amble` rusak; Crossref DOI 10.1371/journal.pcbi.1006454 menyatakan **Paul Gamble**, sesudah Patrick Hagerty. | Perbaiki menjadi Titus, Flower, Hagerty, Gamble, et al.; metadata DOI benar. |
| LR1:40 vs catatan `c1_simd_he_threshold_prior_art.md`:106 | DOI 10.1007/978-3-030-75248-4_13 benar milik Badrinarayanan, Miao, Raghuraman, Rindal; catatan LR2 mengaitkannya dengan Branco, Döttling, Pu. | Label **SALAH** untuk pemetaan penulis–DOI di catatan; LR1 sudah memperbaiki satu bagian tetapi belum menjelaskan perbedaan karya. |
| LR2:31,244,307 vs LR1:45 | DOI Essex masih pending Xplore di LR2; LR1 menyebut Crossref verified. Review ini mengonfirmasi Crossref. | Tutup item metadata ini; tidak perlu gate khusus Xplore. |
| LR2:119 vs 158 | “Satu-satunya karya dengan budget formal Salem” hanya benar dalam subset tabel tertentu; Raisaro ditemukan di bagian lain. | Nyatakan domain pembanding, kutip kedua mekanisme. |
| LR1:80 vs LR2:71,83; NV:80 | Kalimat kontribusi masih bisa dibaca sebagai C1 menghasilkan bit saja, sementara single-key mendekripsi Z_i. | U11 wajib; “uji ambang” bukan “protokol output-private bit-only”. |
| LR2:121,131,341,375 vs kanonik | Namazi: ~17–53 s vs angka menit/180 MB; SF-Relate: 97%/200 ribu/~15 jam vs >99%/100 ribu/<1 jam. | Konflik nyata, tetapi angka pengganti belum diaudit primer di review ini: **[PERLU VERIFIKASI]** tabel, tugas, hardware dan skenario sebelum mengganti. |
| LR1:40 | Volume LNCS untuk Ghosh–Simkin 2019 ditulis 11692; referensi penerbit PKC 2021 menyatakan **11693**, DOI tetap benar. | Koreksi volume dan jangan campur threshold t sebagai jumlah selisih dengan ambang intersection. |
| LR2:127,323 | Angka speedup Mouchet bercampur pembanding/tugas. | Tidak kutip speedup hingga tabel dan denominator jelas; keberadaan benchmark sudah terverifikasi tanpa angka itu. |
| LR1:23 vs LR2:251 | Woods: LR1 teks penuh, LR2 abstrak. Angka 0,36/2,16 s kini terkonfirmasi primer. | Pertahankan angka dengan model ancaman dan unit workload lengkap. |

### F13 — B: keputusan “tidak boleh diklaim baru”

| Kandidat | Verdict | Alasan dan batas penerapan |
|---|---|---|
| Z_i / cross multiplication | **SETUJU** | Reduksi aljabar dasar dan preseden threshold Dice/Tversky cukup. Tidak perlu mencari persis notasi Z_i agar klaim baru gugur. |
| Rilis satu bit | **SETUJU** | Essex/Salem dan threshold PSI mendahului; Mode A bukan otomatis mekanisme privasi baru. |
| Jaccard privat SNP | **SETUJU** | Woods adalah pendahulu langsung. Klaim aplikasi sempit harus menyebut threshold extension yang mereka diskusikan. |
| Enc2Share | **SETUJU** | Definisi eksplisit 2021, HEDS 2022; instansiasi/optimasi boleh menjadi kontribusi terukur. |
| Benchmark MHE vs MP-SPDZ | **SETUJU** untuk larangan generik; **SEBAGIAN** untuk domain | Benchmark generik sudah ada; benchmark domain Jaccard langka dengan output/ancaman identik masih bisa bernilai. |
| Query Budget | **SETUJU** | Raisaro/Salem mendahului, dengan accounting berbeda. B=20 dan counting bound bukan mekanisme baru atau bukti aman. |

Larangan ini tidak terlalu keras bila ditujukan pada penemuan konsep. Terlalu keras jika diartikan melarang paper aplikasi/rekayasa sama sekali; terlalu lunak jika menyebut komposisi tertentu “baru” hanya karena tidak ditemukan dalam daftar pendek.

### F14 — F: keputusan U1–U11 dan LR1 §6

| Usulan | Verdict | Keputusan yang direkomendasikan |
|---|---|---|
| U1, LR2:329 | **SEBAGIAN** | Terima kebutuhan kompatibilitas domain; ubah aturan wajib 60 bit menjadi keputusan per jalur perbandingan dan bound koefisien. Tidak wajib membebani C1 dengan dua modulus sebelum parameter J1 dipilih. |
| U2, LR2:331–335 | **SEBAGIAN** | Terima Enc2Share dan definisi varians versus simpangan baku; jangan salin rasio dan anggaran 40–64 bit sebagai jaminan sebelum derivasi protokol. |
| U3, LR2:337 | **SEBAGIAN** | Terima audit CPA-D; jangan klaim flag library/noise bound saja menyelesaikan seluruh keamanan. ePrint 2026/2546 belum diverifikasi reviewer, tetap **[PERLU VERIFIKASI]**. |
| U4, LR2:339 | **SETUJU** | Sempitkan G3 pada domain, model dan workload setara; frasa “belum ada” tetap dibatasi cakupan penelusuran. |
| U5, LR2:341 | **SEBAGIAN** | Flag kontradiksi Namazi sekarang; ganti detail KA/CI dan angka hanya setelah pembacaan primer tersendiri. |
| U6, LR2:343–353 | **SEBAGIAN** | Terima lemma sekunder dan evaluasi multi-metrik. Ubah klaim Mode A, entropy calibration dan “bit cukup”. DP-SVT ialah opsi riset yang perlu sensitivity, adjacency dan proof sendiri. |
| U7, LR2:355 | **SETUJU** | Koreksi mekanisme Hamming; tegaskan SMC mempunyai ROC identik pada L tetap. |
| U8, LR2:357–362 | **SEBAGIAN** | Terima atribusi primitif dan batas C1; “pelengkap DP-SVT” hanya jika DP benar-benar dirancang dan diimplementasi. |
| U9, LR2:363–375 | **SEBAGIAN** | Tambah sitasi dengan label baca reviewer; Essex sudah verified. SF-Relate/angka pengganti tetap pending primer. |
| U10, LR2:377 | **SETUJU** | Ukur 8192-slot path; satu ciphertext 8192 slot tidak sama dengan dua ciphertext 4096 slot. Perbedaan API library dan row swap harus dilaporkan. |
| U11, LR2:379 | **SETUJU** | C1 sebagai correctness/accuracy/cost prototype; buka margin saat decrypt diakui. |
| LR1 §6.1, baris 100 | **SEBAGIAN** | Reposisi C1 layak; hindari “membuktikan” superiority atau klinis dari satu skenario planted. |
| LR1 §6.2, baris 101 | **SETUJU** | Enc2Share, Mouchet dan Woods wajib; Scooby dilabel abstrak sampai konstruksi dibaca. |
| LR1 §6.3, baris 102 | **SEBAGIAN** | Tambah serangan dan budget prior art; floors/blacklist bukan bukti aman. |
| LR1 §6.4, baris 103 | **SEBAGIAN** | Perkaya matriks dengan metadata terverifikasi; sel mekanisme yang belum terbaca tetap pending, termasuk Mahdi dan Son. |

**Catatan DP (analisis reviewer):** menambahkan Laplace pada Z_i/τ dan menyimpan counter rahasia belum otomatis SVT yang benar. Harus tentukan adjacency (satu lokus, satu pasien, atau satu genom lengkap), sensitivitas terhadap a,b dan norma, komposisi lintas τ/pengguna, pembentukan randomness bersama, serta leakage abort. DP melindungi perubahan satu individu dengan definisi tertentu, bukan menjamin tidak ada inferensi tentang kerabat. Hindari klaim “optimal” atau “hanya jawaban positif membocorkan/memakai privasi” tanpa mekanisme dan accounting yang tepat.

## 4. Prior art baru / pendalaman yang ditemukan Codex

“Baru” di sini berarti belum menjadi entri terverifikasi yang dianalisis dalam LR1/LR2, atau detail primer yang terlewat; bukan penemuan ilmiah reviewer. Tidak mengarang DOI jika belum ditemukan.

1. **Ghosh & Simkin, *Threshold Private Set Intersection with Better Communication Complexity*, PKC 2023, DOI 10.1007/978-3-031-31371-4_9**, ePrint **2023/919**. **[metadata Crossref + abstrak penerbit dan ePrint; teks penuh PDF PERLU VERIFIKASI]**. Abstrak menyebut protokol single-bit threshold dengan output secret-shared; ini pembanding penting untuk klaim “komite + satu bit” dan batas FHE/MPC. [ePrint primer](https://eprint.iacr.org/2023/919), [penerbit](https://link.springer.com/chapter/10.1007/978-3-031-31371-4_9). Tidak mengerjakan Jaccard varian langka.
2. **Branco, Döttling, Pu, *Multiparty Cardinality Testing for Threshold Private Intersection*, PKC 2021, DOI 10.1007/978-3-030-75248-4_2**. **[metadata dan abstrak penerbit dibaca; isi konstruksi penuh PERLU VERIFIKASI]**. Abstrak menyatakan fase cardinality testing multipihak; inilah karya yang salah dipasangkan ke DOI _13 dalam catatan LR2, berbeda dari Badrinarayanan et al. [Penerbit](https://link.springer.com/chapter/10.1007/978-3-030-75248-4_2).
3. **Yu, Li, Zhao, Dai, Tang, *Multiparty Threshold Private Set Intersection Protocol with Low Communication Complexity*, SCN 2022, DOI 10.1155/2022/9245516**. **[abstrak penerbit; PERLU VERIFIKASI teks penuh dan status publikasi]**. Kandidat tambahan threshold FHE + sparse interpolation untuk multiparty TPSI. [Penerbit](https://onlinelibrary.wiley.com/doi/10.1155/2022/9245516). Tidak dipakai sebagai bukti penentu sebelum pemeriksaan penuh.
4. **Böhler & Kerschbaum, *Secure Multi-party Computation of Differentially Private Median*, USENIX Security 2020**. **[abstrak primer; DOI tidak ditemukan/tidak diklaim]**. Menunjukkan DP di MPC tiga pihak sudah ada sebagai pola; bukan implementasi SVT untuk Jaccard. [Halaman dan PDF primer](https://www.usenix.org/conference/usenixsecurity20/presentation/boehler). Perlu ditambahkan ke penelusuran DP-in-MPC, bukan mengklaim semua DP di MPC baru.
5. **Pendalaman, bukan entri baru:** Ghosh–Simkin 2019, DOI **10.1007/978-3-030-26951-7_1**, bagian multiparty cardinality testing versi ePrint 2019/175. **[potongan primer terindeks; PDF gagal 403; PERLU VERIFIKASI versi penuh]**. Deskripsi dekripsi bit oleh komite memperingatkan bahwa klasifikasi “bit hanya implisit” LR1 belum memadai. [Penerbit](https://link.springer.com/chapter/10.1007/978-3-030-26951-7_1), [ePrint](https://eprint.iacr.org/2019/175).

Tidak ada hasil penelusuran yang membuktikan seluruh kombinasi ROC rare-variant–ClinVar C1 atau komposisi J1 sudah dilakukan persis. Sebaliknya, tidak ada dasar untuk menyatakan ketiadaan itu sebagai hasil SLR exhaustif: penelusuran ini terfokus dan sebagian PDF tertutup.

## 5. Tindakan wajib sebelum C1 disubmit (target internal 29 Januari 2027)

1. **Bekukan klaim kontribusi:** studi empiris/rekayasa, atribusi Essex/paten/Woods, tanpa klaim primitif baru, bit-only privacy atau jaminan klinis. Jelaskan siapa memegang kunci dan mengetahui Z_i.
2. **Bersihkan bibliografi:** metadata Crossref, penulis Raisaro/Titus, HE-PPJoin threshold BGV dan gate biasa, pemetaan DOI PKC. Baca sumber terdekat yang masih pending: full Son, paten bagian operasi output, Randall/RLWE Dice, threshold PSI, serta karya genomik relevan. Cantumkan batas akses; jangan ubah label abstrak menjadi penuh.
3. **Protokol data sebelum hasil:** versi 1000G/ClinVar, genome build/normalisasi/REF-ALT, aturan carrier/missingness/MAF, pilihan lokus sebelum split dan provenance setiap signature. Pastikan k=20 benar tersedia sesuai kriteria; jangan mengasumsikannya. Label latar REAL dan spike-in SYNTHETIC secara terpisah.
4. **Validasi desain empiris:** pisahkan individu dan signature untuk kalibrasi/test, kendalikan overlap JPT–EAS, ancestry dan burden; laporkan ROC/AUC, PR/operating-point jika relevan, FPR/recall dan CI yang sesuai. Satukan Hamming/SMC dan lakukan ablation untuk menghindari keunggulan yang hanya akibat rancangan spike-in.
5. **Kalibrasi τ terpisah:** aproksimasi rasional tereduksi, batas penyebut/koefisien, guard non-empty/weight serta proof bound Z untuk semua parameter yang diizinkan.
6. **Ukur implementasi final BFV:** L=4096/8192 dan packing yang benar, kasus batas Z=0/negatif/positif, semua hasil versus oracle plaintext, keys/rotations/ciphertext size, parameter security/noise, latency dan variasi ulangan. Hasil TenSEAL dua batch tidak membuktikan row-swap satu ciphertext. Semua angka manuskrip wajib menunjuk artefak `experiments/results/`.
7. **Ringkas dua halaman:** satu pertanyaan empiris jelas, gambar utama, tabel biaya kecil, keterbatasan, dan rujukan prior art terdekat. Tidak perlu memasukkan semua usulan J1 untuk menyelesaikan C1.
8. **Gate J1 terpisah:** sebelum memakai ulang klaim komposisi, selesaikan domain E2S–MPC, toleransi kolusi, parameter flooding, baseline fungsi setara dan evaluasi one-query attacks. Ini bukan prasyarat menjalankan eksperimen single-key C1, tetapi klaim J1 belum boleh dipakai sebagai hasil C1.
9. **Verifikasi CFP langsung sebelum penyerahan:** tanggal 29 Januari 2027 di sini diambil dari brief, bukan audit jadwal venue baru dalam sesi ini. Pemilik dokumen menerapkan revisi dan @avip memberi persetujuan submit; reviewer tidak commit/push atau mengubah manuskrip.

## 6. Batas audit

Sumber primer terbuka telah diperiksa pada bagian yang relevan; tidak semua PDF dibaca penuh. PDF ePrint Son/Cheon/Checri gagal 403, dan detail teknisnya tetap pending meskipun abstrak dapat diakses melalui browser pencarian. Metadata, abstrak, teks protokol, dan inferensi reviewer dibedakan di atas. Tidak ada pengukuran baru, proof implementasi, validasi statistik data, pemeriksaan kuartil venue, atau audit hukum paten dalam review ini. Seluruh temuan adalah rekomendasi bagi Claude/Antigravity dan @avip; satu-satunya keluaran yang ditulis adalah berkas review ini.
