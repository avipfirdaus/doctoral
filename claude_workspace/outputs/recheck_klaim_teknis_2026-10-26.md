# Recheck "Teknis yang bisa mengganggu klaim makalah" — 26 Okt 2026

Mengoreksi dan melengkapi `audit_inkonsistensi_2026-10-26.md`. Skrip: `claude_workspace/scripts/fano_bound_check.py` dan `jaccard_edge_and_range_check.py`.

## Koreksi atas audit sebelumnya
- **A6 (1 bit per pasien vs OR):** audit menulis bukti Fano "tidak berlaku" untuk bit per pasien dan kebocoran "≤ K·N bit". Itu berlebihan. Untuk satu pasien target, pengamat hanya melihat K bit miliknya (b_i pada K kueri) jika antar pasien independen, jadi batas K bit tetap berlaku per pasien. Yang berbeda adalah kebocoran *siapa/rumah sakit mana yang cocok* (mirip access pattern), yang tidak tercakup batas Fano, dan independensi gugur untuk kerabat. Status: butuh keputusan granularitas rilis (OR global / per RS / per pasien).
- **B2 (Saleem 2025 "Bioinformatics Q1"):** ternyata keliru, lihat tabel sitasi.

## Status tiap poin
| # | Poin | Status | Bukti |
|---|---|---|---|
| 6 | Granularitas "1 bit" | Terbuka — perlu keputusan | lihat koreksi di atas |
| 7 | Klaim ≥98% kegagalan rekonstruksi | Tidak clear | angka 98% hanya benar untuk L=100.000, 0,25 bit/SNP. Untuk MAF 1%, L=8192: K=500 → 24,3%; K=50 → 92,3%; K=20 → 96,8%. L=4096, K=500 → 0%. Dengan p=1/208 (singleton JPT) L=8192, K=500 → 0%. Bentuk 1−(K+1)/H mengandaikan \|X_eff\|=2^H (heuristik). Fano ketat (H−K−1)/L hanya ≈ 8% (MAF 1%). Teorema 1 belum rigorous |
| 8 | Definisi MAF < 1% | Terbuka | N=104 → 208 haplotipe; MAF<1% berarti ≤2 salinan alel (2/208=0,96%, 3/208=1,44%). Belum diukur pada VCF (tidak ada akses VCF di sesi ini) |
| 9 | Asumsi komite MPC | Terbuka — keputusan desain | dokumen-level, tidak bisa dihitung |
| 10 | Sandbox | Sebagian clear | hasil direproduksi persis: 0 selisih, TP 12 / FP 0 / TN 85 / FN 2, recall 85,71%. Brute-force semua pasangan vektor L=6 × 4 ambang (p/q = 1/2, 3/4, 1/3, 1/1): 0 selisih bila union>0. Tetapi: plaintext murni; kontrol saling berbagi ≤1 varian (data terlalu mudah, precision 100% tidak informatif) |
| 10a | Kasus tepi baru | Bug logika | bila kedua vektor kosong (union=0), J tak terdefinisi tetapi Z=0 → bit 1 ("mirip"). Pada data MAF<1% individu tanpa varian langka mungkin ada. Perlu guard (mis. wajib \|q\|≥1 dan \|x\|≥1) |
| 10b | Rentang Z vs plain_modulus | Perlu guard | **KOREKSI (27 Okt):** Zmin = −p·L (bukan −2pL; brute-force L≤8 membuktikan). Maka p/q=3/4 dan 4/5 AMAN dengan t=65537 untuk L=4096/8192; wrap terjadi untuk p/q=5/10 (tak tereduksi) pada L=8192 (−40960) dan 9/10 pada L=4096 (−36864) dan L=8192 (−73728). t=1032193 aman untuk semua. Untuk vektor langka (≤50 aktif) \|Z\|≤1850, aman. Kueri jahat padat bisa memicu wrap → perlu batas \|q\| (terkait J3) |
| 11 | Sitasi | Sebagian terverifikasi | tabel di bawah |

## Verifikasi sitasi (dari sumber primer/repositori hari ini)
| Rujukan | Hasil |
|---|---|
| Geva et al., PNAS 2023, 120(33), DOI 10.1073/pnas.2304415120 | Terkonfirmasi (eprint IACR 2023/1203): penulis Geva, Gusev, Polyakov, … Goldwasser. Versi Master Plan benar. Entri roadmap "Sav et al. PNAS 120(25) e2219115120" salah |
| PRISM, Bioinformatics 41(10), btaf468, DOI 10.1093/bioinformatics/btaf468 | Terkonfirmasi (repositori Tübingen). "btae717" di gap file salah. Abstrak tidak terbaca di sumber ini, jadi klaim "hanya Mendelian trio filtering" belum saya verifikasi — baca teks lengkap sebelum menjadikannya dasar gap |
| edaBits | Escudero, Ghosh, Keller, Rachuri, Scholl, "Improved Primitives for MPC over Mixed Arithmetic-Binary Circuits", CRYPTO 2020 (eprint 2020/338). Atribusi "Keller, Crypto 2020" tidak akurat |
| Gong et al., IEEE TDSC 22(6), 6058–6073, 16 Jun 2025 | Terkonfirmasi (OpenAlex), DOI 10.1109/TDSC.2025.3580140 |
| Saleem "single-stage joint optimization" | (Koreksi: makalah dua tahap terpisah ada — Beacon Reconstruction Attack, Bioinformatics 2025, PMC12133290 / bioRxiv 2024.12.10.627379, F1≈70%; detail penulis/btaf273 dari PMC belum terbaca karena reCAPTCHA.) Makalah satu tahap BUKAN Bioinformatics 2025. Yang ditemukan: Saleem & Sav, "A joint optimization-based novel attack for genomic beacon reconstruction", Turkish J. Elec. Eng. & Comp. Sci. 34(2), 214–233, 2026, DOI 10.55730/1300-0632.4171; juga tesis MS Bilkent (Saleem, 2026). F1 71,4% vs 70% metode dua tahap. Ini serangan atas statistik ringkasan beacon, bukan atas skor kemiripan, jadi klaim "rilis skor kemiripan menjamin rekonstruksi genom penuh" melampaui isi sumbernya |
| Ayoz et al., PoPETs 2021 | Halaman PETS memuat sebagai popets-2021-0036; DOI "popets-2021-0024" di gap file salah; popets-2021-0036 terkonfirmasi (vol 2021, issue 3, hlm 28–48) |
| Namazi et al. 2025 | Judul ada di PMC (PMC11890293), tetapi halaman diblokir reCAPTCHA; volume/DOI belum terverifikasi |
| SQUiD, Al Aziz, Match Quest, SecureED, Zhu, entri generik | Belum diverifikasi |


---

## Status Sinkronisasi Putaran ke-2 (26 Okt 2026)
Seluruh temuan baru dari recheck ini (Guard 1: $1 \le |\mathbf{q}|, |\mathbf{x}_i| \le w_{\max}=500$ untuk mencegah bug $J(\mathbf{0},\mathbf{0}) \to Z_i=0 \to \text{bit } 1$; Guard 2: penetapan `plain_modulus` default $t = 1032193$ untuk mencegah *wrap-around*; penggantian klaim heuristik *typical-set* Fano dengan identitas eksak **Residual Unrevealed Genomic Entropy Ratio** $\frac{H(\mathbf{X}_i \mid \mathbf{b}_{1:B})}{H(\mathbf{X}_i)} \ge 1 - \frac{B \cdot H_2(\alpha)}{H(\mathbf{X}_i)}$; serta pemutakhiran kedua sitasi Saleem [2025 `btaf273` & 2026 `10.55730/1300-0632.4171`], Ayoz [`popets-2021-0036`], dan Gong [`10.1109/TDSC.2025.3580140`]) telah dimasukkan ke seluruh dokumen utama di root dan `.claude/skills/`.

## Putaran 3 — Finalisasi Keputusan Desain & Verifikasi Web (5 Poin Tambahan):
1. **Model Kepercayaan Komite (`3-of-3` vs `t-of-M`):** Tahun 1 (`C1` & `J1`) diseragamkan pada **`3-of-3` (`M-of-M` dengan $M=3$) semi-honest additive multiparty sharing** tanpa *trusted dealer* (bebas overhead rekonstruksi Lagrange Shamir), sedangkan **`t-of-M` Shamir threshold sharing** untuk toleransi RS *offline* diposisikan khusus sebagai kontribusi Tahun 2 (`J2`). Semua istilah `"Key Authority"` dan `"2-server"` telah dihapus.
2. **Pemisahan Cakupan Bersih `C1` vs `J1` & Target Wajib Kelulusan:**
   - **Target Wajib Kelulusan (11–12 Bulan Pertama):** **1 Konferensi Internasional (C1) + 1 Jurnal Scopus Q1 (J1) TERBIT**, sedangkan **C2, J2, J3** diposisikan sebagai **Lintasan Lanjutan Doktoral Tahun 2–3**.
   - **C1 (2 halaman IEEE ICCE-TW 2027):** Hanya single-key BFV/BGV, formulasi Jaccard bebas pembagian $Z_i = (a+b)\langle \mathbf{q},\mathbf{x}_i\rangle - a(|\mathbf{q}|+|\mathbf{x}_i|)$ dengan Guard 1 & Guard 2, kedalaman perkalian 1, dan 1 tabel latensi single-key pada 1000G JPT ($N=104$)—**tanpa MPC, tanpa multi-hospital CKG, dan tanpa bukti entropi/Fano**.
   - **J1 (>70% materi baru):** Protokol penuh **3-of-3 Multiparty BFV/BGV + Noise-Flooded PCKS + 3-party MP-SPDZ `edaBits` 1-Bit Extraction (Mode A & Mode B) + Residual Unrevealed Genomic Entropy Bound & Query Budget $B$ + Fair Benchmark LAN/WAN**.
3. **Verifikasi CFP Resmi IEEE ICCE-TW 2027 & Cadangan:** Terverifikasi langsung dari `icce-tw.org` bahwa **Batas Submit 2-Page Paper adalah 29 Januari 2027**, **Notifikasi: 1 April 2027**, **Camera-Ready: 20 Mei 2027**, **Konferensi: 31 Mei – 2 Juni 2027 (Penghu, Taiwan)**. Cadangan juga telah dilengkapi tanggal resminya (*IEEE EMBC 2027*: Full Paper 24 Jan 2027, 1-Page Paper 23 Apr 2027; *ITC-CSCC 2027*: Submit Feb 2027, Notifikasi Mar/Apr 2027).
4. **Verifikasi Teks Lengkap PRISM (`btaf468`, Okt 2025):** Terverifikasi dari publikasi OUP/NIH dan repositori `github.com/mdppml/PRISM` bahwa PRISM menyaring varian kandidat berdasarkan **model pewarisan Mendel (`recessive`, `dominant`, `*de novo*`)** baik pada **trio keluarga maupun kohort sampel terdampak/kontrol (`MUL-IN` & `ADD-IN`)**. Oleh karena itu, klaim gap kita telah dipertajam menjadi: PRISM melakukan **penyaringan pewarisan Mendel lokus-demi-lokus (*locus-by-locus Mendelian inheritance filtering*)** yang menuntut kecocokan lokus tunggal yang persis sama, dan tidak mendukung **kemiripan himpunan multi-lokus Jaccard berpasangan** $J(\mathbf{q}, \mathbf{x}_i) \ge a/b$ secara *division-free* maupun ekstraksi ambang batas 1-bit FHE-ke-MPC.
5. **Sinkronisasi Aturan `claude_workspace/`:** Seluruh file `AGENTS.md`, `CLAUDE.md`, `.agents/rules/project-context.md`, `.claude/skills/*`, dan `.agents/skills/*` kini memuat aturan seragam: Claude menulis ke `claude_workspace/`, Antigravity menulis dokumen utama di root `doctoral/`.
6. **Penyeragaman Jadwal J1 & Pemisahan Sitasi `edaBits` vs `MP-SPDZ`:** Jadwal `J1` telah diseragamkan di seluruh dokumen dan skill menjadi **Submit $\le$ Bulan 6 (Maret 2027), Published Bulan 11–12 (Agustus–September 2027)**; serta kalimat di `fhe-genomic-protocol/SKILL.md` telah dipisah secara eksplisit menjadi *"in the **MP-SPDZ** framework (Keller, ACM CCS 2020) using `edaBits` mixed-circuit conversion (Escudero et al., CRYPTO 2020)"*.
