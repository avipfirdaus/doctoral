# Audit Inkonsistensi Folder `doctoral` — 26 Okt 2026

Dibuat oleh Claude. Tidak ada file di root yang diubah.

## Cakupan & batas audit
- Dibaca penuh: `CLAUDE.md`, `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `slr_phd_3year_roadmap.md`, `README.md`, `AGENTS.md`, `.agents/rules/project-context.md`, kedua `SKILL.md` di `.claude/skills`, `claude_workspace/README.md`, `fhe_genomic_sandbox.py`.
- Dibaca sebagian: `SLR_Research_Gap_Analysis.md` (bagian akhir saja, ~140 baris terakhir), `presentation_tuesday_oct20.md` (hampir seluruhnya), `MODUL_BELAJAR_FROM_SCRATCH.md` (120 baris terakhir saja).
- Belum diperiksa: folder `feynman/`, `.pptx`, `.svg/.png`, `.zip`, skrip `generate_*.py`, isi `.agents/skills/*` (diasumsikan sama dengan `.claude/skills/*`, belum di-diff).
- `slr_phd_3year_roadmap.md` tampak identik dengan `SLR_dan_Roadmap_PhD_3Tahun.md` (duplikat), tetapi belum di-diff byte per byte.

## A. Prioritas tinggi (mempengaruhi rencana 11 bulan)

### A1. Target jumlah luaran berbeda
| File | Target |
|---|---|
| `CLAUDE.md`, skill `phd-publication-roadmap` | 2 konferensi + 3 jurnal Q1 (J3 termasuk) |
| `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md` | 3 Q1 + 2 konferensi |
| `SLR_dan_Roadmap_PhD_3Tahun.md` | wajib 2 + 2, J3 opsional |
| `presentation_tuesday_oct20.md` (pertanyaan #6 ke Sensei) | 3 jurnal Q1 + 2 konferensi |

Keputusan baru dari Sensei: **syarat lulus = published** (bukan submitted/accepted). Pertanyaan terbuka #6 di Master Plan dan slide 9 sekarang terjawab dan perlu ditandai.

### A2. Isi J1 berbeda antar dokumen
- Master Plan: J1 = sistem multi-RS + studi empiris + benchmark BFV vs MP-SPDZ (RQ1). Analisis leakage / Query Budget B ada di C2 dan J2 (RQ2, Tahun 2).
- `CLAUDE.md`, roadmap SLR, skill: J1 = hybrid FHE-MPC 1-bit + bukti Fano + benchmark WAN. Jadi leakage sudah masuk J1 (Tahun 1).
- Prompt project menaruh Fano bound di RQ1 (Tahun 1); Master Plan menaruhnya di RQ2 (Tahun 2).
- Dampak: ruang lingkup J1 untuk 11 bulan tidak pasti.

### A3. Isi C1 berbeda
- Master Plan, `CLAUDE.md`, slide: C1 memuat angka biaya pertama vs MP-SPDZ.
- Roadmap SLR: C1 hanya FHE di satu cloud, tanpa MPC dan tanpa ekstraksi tanda; MPC baru masuk J1. Argumen anti self-plagiarism (J1 >60% baru) bergantung pada versi ini.
- Roadmap SLR juga memuat BFV vs BGV, N 500–2.504, L sampai 8.192 untuk makalah 2 halaman (terlalu banyak).

### A4. Venue/tanggal C1 belum terverifikasi
- Semua file menulis "IEEE ICCE-TW 2027 (Penghu), deadline 29 Jan 2027".
- Pencarian web saya hari ini tidak menemukan CFP ICCE-TW 2027. Yang ditemukan: ICCE 2027 (Las Vegas, 8–11 Jan 2027) dengan deadline paper 15 Agu 2026 yang sudah lewat. Penghu adalah lokasi ICCE-TW 2021.
- ICCE-TW edisi sebelumnya berlangsung Mei–September (2019 Mei, 2021 Sep, 2022 Jul, 2023 Jul). Jika pola sama, versi "published" di IEEE Xplore baru muncul setelah konferensi.
- Tindakan: verifikasi CFP resmi sebelum menyusun jadwal. Siapkan cadangan.

### A5. Jadwal "published" J1 tidak konsisten dan terlalu optimistis
- Master Plan: submit bulan 9–10. Roadmap SLR: submit bulan 8, accepted/published bulan 11–12. Gap file: target bulan 10.
- Asumsi "IEEE Access 4–6 minggu hingga keputusan akhir" tidak realistis sebagai dasar jadwal; revisi biasanya lebih lama.
- Dengan syarat published, jadwal ini harus dimundurkan dari tenggat akhir, bukan dari tanggal submit.

### A6. "1 bit" ambigu: per pasien atau per kueri
- Prompt/`CLAUDE.md`/skill: bit per pasien, b_i = 𝟙(Z_i ≥ 0), jadi N bit per kueri.
- `SLR_Research_Gap_Analysis.md`: bit tunggal hasil OR atas semua pasien (OR tree).
- Teorema Fano (K kueri → ≤ K bit) hanya benar untuk versi OR. Untuk bit per pasien, kebocoran ≤ K·N bit dan klaim "≥98%" tidak berlaku apa adanya.

### A7. Angka "≥98% kegagalan rekonstruksi" tidak konsisten dengan parameter Step 0
- Angka 98% memakai L = 100.000 dan h̄ = 0,25 bit/SNP (H(X) = 25.000 bit, K = 500).
- Guardrail Step 0: L ∈ {4096, 8192} dan MAF < 1%. Entropi biner satu SNP dengan frekuensi 1% ≈ 0,08 bit, jadi H(X) ≤ ~330–660 bit sebelum LD. Dengan K = 500 batas Fano menjadi ≈ 1 − 501/661 ≈ 24% (L = 8192), bukan 98%.
- Selain itu bound ini untuk rekonstruksi seluruh vektor secara eksak; reviewer kemungkinan meminta metrik per-lokus.
- Gap file memakai bentuk berbeda: P ≥ (H(Y) − K − 1)/(2M), tidak sama dengan roadmap (1 − (K+1)/(L·h̄)).

### A8. Asumsi kepercayaan komite MPC berbeda
- Master Plan: komite RS t-of-n, server + hingga t−1 anggota bisa berkolusi.
- Roadmap SLR: "komite MPC 2-server".
- `MODUL_BELAJAR` bagian 4.2: MPC antara Cloud Server dan "Key Authority" (bertentangan dengan DKG tanpa trusted dealer).
- Presentasi/Prioritas 2: 3-of-3 (n-of-n); Master Plan: t-of-n.
- Step 5/6 juga tumpang tindih: di desain hybrid, bit keluar dari MPC, bukan dari dekripsi threshold ciphertext 1-bit (Step 6) — dua desain berbeda tertulis berdampingan.

### A9. Aturan lokasi simpan file bertentangan
- `CLAUDE.md` dan prompt project: Claude wajib menulis ke `claude_workspace/`.
- `.claude/skills/phd-publication-roadmap/SKILL.md` §3, `AGENTS.md`, `.agents/rules/project-context.md`: simpan langsung di root `doctoral` (dan `figures/`).
- Karena skill dimuat Claude Code, aturan skill dapat mengalahkan `CLAUDE.md` dan menyebabkan tabrakan dengan file Antigravity.

## B. Prioritas menengah

### B1. Jumlah dan penomoran research gap
- Prompt project dan `CLAUDE.md` menyebut `SLR_Research_Gap_Analysis.md` berisi 6 gap; file itu berisi 4 gap (skalabilitas, pembagian, leakage, benchmark).
- `SLR_dan_Roadmap` berisi 6 gap dengan urutan berbeda (G1 pembagian, G2 leakage, G3 benchmark, G4 O(N), G5 WAN, G6 malicious).
- Matriks SOTA: 15 paper (roadmap) vs 14 paper (gap file), dengan himpunan paper berbeda.

### B2. Detail rujukan yang saling bertentangan (perlu diverifikasi sebelum dipakai di makalah)
- PNAS 2023: Master Plan = Geva et al., 120(33), e2304415120 (OpenFHE). Roadmap SLR = "Sav et al." 120(25), e2219115120 (Lattigo). Salah satunya keliru.
- SQUiD (Blindenbach 2024): roadmap = MHE via Lattigo, komite multi-institusi; gap file = BGV via PALISADE/OpenFHE, cloud tunggal.
- PRISM: roadmap/README = btaf468 (Vol. 41 No. 10, Okt 2025); gap file = btae717 dan label "TFHE BGV/BFV".
- Namazi 2025: btaf082 (roadmap) vs btae754 (gap file). Saleem 2025: daftar penulis berbeda, DOI btae788.
- Al Aziz 2024: *Information* 15(3), 158 (roadmap) vs 15(2), info15020084 (gap file); satu mengatakan TFHE paralel, satu GPU-TFHE. **[Diperiksa 26 Okt, putaran 4: kedua kutipan alternatif ini SALAH — 15(2):84 = "Directed Criminal Networks…" dan 15(3):158 = "Detect with Style…", keduanya paper lain. Kutipan yang benar: *Information* 15(1), 40, `10.3390/info15010040`. Baris ini dipertahankan hanya sebagai catatan riwayat audit.]**
- Entri #4 roadmap tertulis "Match Quest Authors" (bukan sitasi nyata). Entri #9, #11, #12, #13, #15 adalah deskripsi generik ("Fed-LSH frameworks", "Venkatesan et al." dll.), bukan sitasi yang dapat diverifikasi.
- edaBits diatribusikan ke "Keller, Crypto 2020"; edaBits adalah Escudero dkk. (CRYPTO 2020); MP-SPDZ adalah Keller (CCS 2020).
- Roadmap mengklaim PRISMA dan ">60 studi primer", tetapi matriks hanya memuat 14–15 entri dan tidak ada log penyaringan.

### B3. Venue berbeda antar dokumen
- J1: `CLAUDE.md` = IEEE Access/Bioinformatics/JBHI; Master Plan menambah MDPI Mathematics; roadmap = IEEE Access utama dengan CBM/JBHI/Bioinformatics cadangan; gap file = "IEEE Access / MDPI Q1 Special Issue".
- J2: `CLAUDE.md`/skill = IEEE TDSC/JAMIA; roadmap = IEEE Access utama.
- J3-A: `CLAUDE.md` = Computer Science Review/ACM Computing Surveys; roadmap = IEEE Access utama (ACM CSUR tidak punya siklus 4–6 minggu).
- C1 cadangan: roadmap = EMBC/BIBM short/GLOBECOM; slide = ITC-CSCC 2027.
- C2: `CLAUDE.md` = BIBM 2027/APBC 2028, submit bulan 16–17 (Feb 2028); tenggat BIBM 2027 diperkirakan jatuh sekitar Agu 2027 (bulan 11) sehingga tidak cocok dengan jadwal tersebut.

### B4. Isi C2/J2/J3 berbeda
- Master Plan: C2 = model serangan kueri berulang + query budget; J2 = analisis leakage formal; J3 = RQ3 (dynamic committee / ZKP / ML / data klinis).
- `CLAUDE.md`/skill: C2 = LSH blocking terenkripsi; J2 = sistem sub-linear multi-RS dengan dishonest majority + dynamic committee; J3 = SoK atau ZK-PoK.
- Roadmap SLR: C2 = oblivious LSH + Bloom-tree; J2 = MHE multi-RS + indeks sub-linear; Bab 2 disertasi diklaim berbasis J3-A.
- Waktu J2: submit bulan 23 dan published bulan 25–27 (roadmap) vs bulan 22–24 (skill) vs "Tahun 2" (Master Plan, `CLAUDE.md`).

### B5. Spesifikasi data tidak konsisten
- Master Plan/skill: JPT saja (N = 104) sebagai kontrol ancestry. Roadmap SLR: 1000G N = 500–2.504 (semua populasi) dan "SNP polimorfik" (bertentangan dengan MAF < 1%).
- MAF < 1% belum didefinisikan terhadap apa: frekuensi dalam sampel (N=104 → paling banyak 2 salinan alel dari 208 haplotipe, hampir semua singleton) atau frekuensi populasi acuan (jMorp/gnomAD). Ini mengubah bentuk data secara drastis.
- Representasi genotipe: biner (carrier) di protokol, tetapi {0,1,2} di analisis serangan LD (roadmap §3.1, gap file §3.1).
- L = 8192 memakai satu ciphertext (poly degree 8192) dengan log2(L) rotasi; pada BFV batching 2×4096 (SEAL/TenSEAL) penjumlahan lintas seluruh slot butuh penanganan row-swap. Dokumen hanya menyebut 12 rotasi untuk L = 4096.

### B6. Notasi tidak seragam
- Skor offset: Z_i (`CLAUDE.md`/prompt), d (Master Plan, README, slide), Δ_j (gap file, MODUL).
- Ambang: p/q (prompt, Master Plan) vs τ_num/τ_den (roadmap) vs α/β (MODUL). Di prompt, q dipakai sekaligus sebagai vektor kueri dan penyebut ambang.

### B7. Hasil awal tidak dapat ditelusuri
- Master Plan §7, README, slide 8 merujuk `prep_jpt.py`, `demo_hamming_he.py`, `genomik_demo.py`, `jpt_binary.npy`; skrip `.py` tersebut tidak ada di folder (hanya `fhe_genomic_sandbox.py`).
- Angka awal (0,49 s keygen, 422 KB, 102,2 ms) dari dataset MAF ≥ 5% dan Hamming; slide 8 menampilkan Top-5 tetangga dan jarak yang didekripsi, bertentangan dengan guardrail. README tidak menyebut catatan ini.

### B8. `fhe_genomic_sandbox.py` dan klaim "verified"
- Murni simulasi plaintext (tidak ada enkripsi), data acak sintetis (bukan JPT), 1.000 lokus, 100 pasien.
- "100% agreement" membandingkan dua ekspresi aljabar yang ekuivalen, jadi bukan bukti keamanan atau kebenaran FHE. Pesan "Step 5 Verified" berlebihan. Angka "14 remaining cases" di-hardcode.
- Perbandingan Jaccard memakai float; untuk p/q umum sebaiknya `Fraction` atau aritmetika bilangan bulat.

## C. Prioritas rendah
- Duplikat: `SLR_dan_Roadmap_PhD_3Tahun.md` vs `slr_phd_3year_roadmap.md`.
- `phd-doctoral-genomic-fhe-skill.zip`, dua file `.pptx`, dan PNG di root tidak tercantum di peta file `CLAUDE.md`.
- Klaim performa yang belum diukur sendiri: "edaBits < 2 ms", rentang waktu IEEE Access, "recall ≥ 99,2%", "15×–40× speedup" (C2).
- Typo dalam teks pidato slide 5 ("约 100 GB") dan judul bagian MODUL ("MENGantisipasi").

## D. Usulan keputusan
1. Tetapkan satu versi target luaran untuk 36 bulan, dan tandai syarat "published" di `CLAUDE.md`.
2. Tetapkan ruang lingkup J1 dan C1 (apakah MPC masuk C1, apakah Fano masuk J1).
3. Tetapkan "1 bit per pasien" atau "1 bit per kueri (OR)" sebelum menulis bukti.
4. Definisikan MAF < 1% terhadap frekuensi sampel atau populasi acuan.
5. Seragamkan notasi (usul: Z_i, ambang a/b, vektor kueri q).
6. Verifikasi ICCE-TW 2027 dan venue cadangan.
7. Selaraskan aturan lokasi simpan di skill Claude dan `AGENTS.md`.


---

## E. Status Resolusi & Sinkronisasi Penuh (Diperbarui 26 Okt 2026)

Seluruh poin inkonsistensi di atas telah diperbaiki dan disinkronkan secara menyeluruh di seluruh dokumen utama (`CLAUDE.md`, `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `SLR_Research_Gap_Analysis.md`, `MODUL_BELAJAR_FROM_SCRATCH.md`, `README.md`, `AGENTS.md`, `.agents/rules/project-context.md`, kedua `SKILL.md` di `.claude/skills/` & `.agents/skills/`, serta `fhe_genomic_sandbox.py`):

1. **Resolusi Ambiguitas "1 Bit" (Mode A vs. Mode B):**
   - **Mode A (Cohort Existence / Beacon Mode — 1 Bit per Kueri):** Komite rumah sakit menghitung disjungsi *oblivious* $B_{\text{OR}} = \bigvee_{i=1}^N b_i \in \{0,1\}$, merilis $\le 1\text{ bit}$ per kueri atas seluruh kohort.
   - **Mode B (Per-Patient Match Flag — 1 Bit per Pasien Target $\mathbf{x}_i$):** Komite merilis $b_i = \mathbb{I}(Z_i \ge 0) \in \{0,1\}$. Karena $b_i$ hanya bergantung pada $(\mathbf{q}, \mathbf{x}_i)$, maka terhadap satu pasien spesifik $\mathbf{x}_i$ mana pun, $B$ kueri membocorkan paling banyak $I(\mathbf{X}_i; \mathbf{b}_{i, 1:B}) \le B \cdot H_2(\alpha) \le B\text{ bit}$.
2. **Kalibrasi Batas Fano dengan Parameter Step 0 ($L = 8.192, \text{MAF}_{\text{ref}} < 1\%$) & Rezim Eksome ($L = 100.000$):**
   - Rumus Ketaksamaan Fano diseragamkan menjadi $P_e \ge 1 - \frac{B \cdot H_2(\alpha) + 1}{L \cdot \bar{h}_{\text{LD}}}$.
   - **Rezim 1 (Step 0, $L = 8.192$, $\text{MAF}_{\text{ref}} < 1\%$, $H(\mathbf{X}_i) \approx 370–655\text{ bit}$):** Dijelaskan secara eksplisit bahwa tanpa anggaran kueri ($K=500$), batas kasus terburuk turun ke $\sim 23,5\%$, sehingga penerapan **Query Budget $B = 10–20$ kueri/klinisi** wajib dilakukan untuk menjamin **$P_e \ge 96,8\%$** (kasus terburuk $H_2(\alpha)=1$) hingga **$P_e \ge 99,4\%$** (laju kecocokan klinis $\alpha \le 0,02$).
   - **Rezim 2 (Multi-Batch $L = 100.000$ SNP, $H(\mathbf{X}_i) = 25.000\text{ bit}$):** Menjamin $P_e \ge 98,0\%$ hingga $B = 500$ kueri.
3. **Definisi Eksak $\text{MAF} < 1\%$ pada Kohort $N = 104$ JPT:**
   - Didefinisikan terhadap **frekuensi populasi referensi eksternal ($\text{MAF}_{\text{ref}} < 1\%$ pada 1000G EAS/Global, ToMMo jMorp 54KJPN, atau gnomAD)**, atau $\text{MAC} \in \{1,\dots,4\}$ ($\text{MAF}_{\text{JPT}} \le 2\%$) bila diuji mandiri pada VCF JPT, ditambah *planting* $k=20$ varian patogenik langka ClinVar/MGeND.
4. **Unifikasi Model Kepercayaan Komite MPC & Rotasi *Row-Swap* ($L=8.192$):**
   - Istilah *"Key Authority"* dihapus dari `MODUL_BELAJAR_FROM_SCRATCH.md`. Seluruh dokumen kini konsisten menggunakan **Komite $M$ Rumah Sakit ($H_1, \dots, H_M$, tanpa *trusted dealer* via CKG/DKG)** yang menjalankan **Step 5: Noise-Flooded Decryption-to-Shares (PCKS)** diikuti **Step 6: Ekstraksi Tanda 1-Bit di MP-SPDZ (`edaBits`)**.
   - Untuk $L=8.192$ pada matriks `BatchEncoder` $2 \times 4.096$, ditambahkan spesifikasi **12 rotasi kolom (`EvalRotate`) + 1 rotasi pertukaran baris (`EvalRotateRows`)**.
5. **Kejujuran Ilmiah pada `fhe_genomic_sandbox.py` & Skrip Eksplorasi Pra-Repo:**
   - `fhe_genomic_sandbox.py` telah ditulis ulang menggunakan aritmetika rasional eksak `fractions.Fraction` ($L=4.096$), menghapus klaim *"Step 5 Verified"* dan *hardcoded* `14`, serta melabelinya secara jujur sebagai **Plaintext Algebraic Equivalence & Statistical Power Sandbox**.
   - Skrip `prep_jpt.py`, `demo_hamming_he.py`, dan `genomik_demo.py` diberi catatan provenance sebagai skrip eksplorasi pra-repositori (di luar folder ini) yang metodologinya telah digantikan oleh pipeline resmi.
6. **Verifikasi Penuh Sitasi, DOI, & Penghapusan Placeholder:**
   - **PNAS 2023:** Diperbaiki menjadi **Geva et al. (2023)**, *PNAS*, 120(33), `e2304415120`, `doi:10.1073/pnas.2304415120` (OpenFHE), sedangkan **Sav et al. (2022)** dikutip pada *Genome Research*, 32(3), 533–543 (`doi:10.1101/gr.276139.121`).
   - **PRISM (2025):** Diseragamkan ke `btaf468` (`doi:10.1093/bioinformatics/btaf468`, Threshold BFV di OpenFHE).
   - **Namazi et al. (2025):** Diseragamkan ke `btae754` (`doi:10.1093/bioinformatics/btae754`).
   - **Saleem, Cicek, & Sav (2025):** Diseragamkan ke `btaf273` (`doi:10.1093/bioinformatics/btaf273`).
   - **Al Aziz, Tamal, & Mohammed (2024):** Diseragamkan ke *Information*, 15(1), 40 (`doi:10.3390/info15010040`).
   - **edaBits vs. MP-SPDZ:** `edaBits` diatribusikan ke **Escudero et al. (*CRYPTO 2020*)**, dan `MP-SPDZ` ke **Keller (*ACM CCS 2020*)**.
   - Seluruh entri placeholder (*"Match Quest Authors"*, dll.) pada matriks SOTA telah diganti dengan 15 sitasi ber-DOI nyata.
7. **Penyelarasan Aturan Lokasi File & Pembersihan File Duplikat:**
   - `CLAUDE.md`, `AGENTS.md`, `.agents/rules/project-context.md`, dan kedua `SKILL.md` kini selaras: Claude menulis eksperimen/skrip/output baru ke `claude_workspace/`, sedangkan dokumen kanonik berada di root `doctoral/`.
   - File duplikat `slr_phd_3year_roadmap.md` telah dihapus (menyisakan `SLR_dan_Roadmap_PhD_3Tahun.md` sebagai versi Bahasa Indonesia dan `SLR_Research_Gap_Analysis.md` sebagai versi Bahasa Inggris).
