# Review WP6 — Mock review independen naskah induk C1 v2 (2026-12-07)

**Reviewer:** thread Claude Opus baru (bukan penulis naskah; penulis = thread Antigravity WP5b). Tabel/gambar v3 dibuat thread Claude lain (WP5a/WP5c) dan sudah direview REV29b/REV30; di sini hanya dicek sejauh dipakai naskah.
**Yang direview:** `papers/C1_master_2027/C1_master_v2_2026-12-07.tex` (168 baris), `references_v1_2026-12-07.bib` (19 entri), `README.md`; `experiments/results/c1_tables_v3_2026-12-07/` (T1–T4, `C1_figure_captions.tex`, `c1_tables_numbers.json`, `c1_figures_numbers.json`); `figures/C1_*_v3_2026-12-07.{pdf,png}`; brief `WP5b_C1_master_manuscript.md` + `WP5b_addendum_v3_update.md`.
**Metode:** baca penuh; setiap angka di teks ditelusuri ke JSON v3 atau laporan sumber yang tercantum di `provenance.inputs`; 18 DOI dicek di Crossref (`api.crossref.org/works/<doi>`, 2026-12-07) dan 1 entri di IACR ePrint; klaim karya lain dicocokkan dengan `CLAUDE.md` §4/§7 dan catatan `literature/notes/` (`same_case_search_v2_2026-12-04.md`, `paper_review_Shimizu2015_v2_2026-12-01.md`, `lit2_probe_attack_novelty_v2_2026-11-27.md`). Tidak ada TeX → tidak dikompilasi. Tidak ada berkas lain yang diubah.

---

## Putusan: **PERLU REVISI MAYOR** (pada teks; tidak butuh eksperimen baru)

- **Lolos:** semua angka di teks dapat ditelusuri dan cocok dengan sumber, kecuali satu angka usang ("9–10 bits headroom", M4). Semua 19 sitasi benar (metadata dan DOI cocok dengan Crossref/ePrint). Tidak ada klaim "first/novel", tidak ada "threshold agreed by hospitals", label REAL/SYNTHETIC konsisten, kebocoran ke pemegang kunci dinyatakan jujur, dan tidak ada identitas atau kode internal di teks yang tercetak.
- **Alasan mayor:** (i) model sistem tidak konsisten soal siapa pemilik rekam, dan kebocoran Z_i rekam RS lain ke RS pemegang kunci tidak dibahas (M1); (ii) dua kalimat salah tentang privasi/atribusi (M2 kesimpulan "avoiding … score exposure"; M3 Shimizu dikutip sebagai "tanpa cek biner"); (iii) label "online" Paillier di abstrak/teks berbeda 15–40× dari kolom "Paillier online" T3 (M5); (iv) naskah sangat padat, sehingga mock review condong ke *weak reject* karena keterbacaan dan pembingkaian kontribusi (M7, M8).
- Semua perbaikan berupa suntingan teks (plus 3 perbaikan kecil di generator Claude: "RS", "Table 3"/Romawi, notasi). Satu analisis opsional (baseline "c_i ≥ 1", M7) butuh izin "mulai" dari @avip.

---

## 1. Temuan bernomor

Tingkat: **kritis** = angka/sitasi karangan atau klaim terlarang (tidak ditemukan); **mayor** = mengubah makna klaim atau akan menjatuhkan nilai review; **minor** = perbaikan lokal.

### Mayor

**M1 — Model sistem: siapa pemilik rekam, dan kebocoran rekam RS lain ke RS pemegang kunci.**
- Lokasi: `.tex` b. 88 ("holding $sk$ and its own $\mathbf{x}_i$"), b. 150 ("in a one-of-three RS database"); F1 kotak Cloud ("Stores ⟦x_i⟧, ⟦|x_i|⟧ uploaded once by the RS") vs kotak Key-holder RS ("c_i exactly for every record whose |x_i| it knows (its own records)").
- Bukti: F1 menyatakan semua rekam diunggah oleh RS, sedangkan kebocoran utama (F4, §7 2026-12-06) memakai skenario "attacker DB = 1 hospital of 3". Bila ada rekam dari dua RS lain yang dienkripsi dengan kunci publik RS pemegang kunci, RS itu mendekripsi Z_i **semua** N rekam. Dengan |q| diketahui, ia memperoleh (a+b)c_i − a|x_i| untuk tiap pasien RS lain di setiap kueri. Kebocoran tentang pasien basis data milik RS lain ini tidak disebut di naskah, F1, maupun Diskusi. Judul "Across Hospitals" memperkuat pertanyaan reviewer.
- Usulan: (a) nyatakan eksplisit di §III: N rekam dari M = 3 RS, semuanya dienkripsi dengan pk milik satu RS pemegang kunci; RS lain mempercayai non-kolusi cloud–RS. (b) Tambah satu kalimat di §III/§VI: RS pemegang kunci juga melihat Z_i rekam RS lain, sehingga mendapat (a+b)c_i − a|x_i| per rekam per kueri; ini tidak diukur di C1 dan ditutup oleh komite di karya lanjutan. (c) Generator F1 (berkas Claude): ganti "uploaded once by the RS" menjadi "uploaded once by the hospitals (under the RS public key)".

**M2 — Kesimpulan mengklaim BFV menghindari "score exposure".**
- Lokasi: b. 160: "…while avoiding Paillier's single-use $r^{n_{\mathrm{P}}}$ cost and score exposure".
- Bukti: di desain BFV, RS pemegang kunci mendekripsi Z_i (b. 88, b. 155, F1). Yang benar: Paillier membuka Z_i ke **klinisi**, BFV membuka Z_i ke **RS pemegang kunci**. Kalimat sekarang bertentangan dengan b. 155 dan aturan "C1 tidak mengklaim privasi output".
- Usulan: "…while avoiding Paillier's single-use $r^{n_P}$ cost and exposure of $Z_i$ to the clinician (BFV instead exposes $Z_i$ to the key holder)".

**M3 — Shimizu dikutip sebagai karya "tanpa cek biner".**
- Lokasi: b. 155: "Paillier … exposes $Z_i$ without binary checks or Guard~1 \cite{shimizu2015,salem2019}".
- Bukti: Shimizu dkk. 2015 melampirkan NIZK bahwa q_k ∈ {0,1} (Alg. 1 langkah 2–4; `literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md` b. 33–34). Naskah sendiri di b. 83 menulis "zero-knowledge binary proofs". Yang benar dari §7 2026-12-01 hanyalah: Shimizu tidak punya Guard 1.
- Usulan: "…exposes $Z_i$ to the clinician, without binary checks (unlike the NIZK of \cite{shimizu2015}) or Guard~1 (absent in \cite{shimizu2015})". Pindahkan atau hapus `salem2019` di sini (Salem tidak memakai offset Z_i).

**M4 — "9–10 bits headroom" tidak sesuai run BFV final (idle 2026-12-07).**
- Lokasi: b. 137.
- Bukti: sumber 0/292.440 adalah run idle `experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_idle_2026-12-07/wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-07.md` (tabel "Noise headroom"). Di t = 1032193, Z tepi (|q| = |x_i| = 500) = **8–12 bit** (minimum 8: ALL L = 8192, τ = 516/1547) dan Z pasangan spike-in = **13–16 bit**. Angka "9–10" berasal dari run 6 Des (§7, tepi 9–13). Angka ini tidak ada di JSON v3.
- Usulan: "(empirical headroom ≥ 8 bits on edge vectors, 13–16 bits on spike-in pairs)" dan catat sumbernya. Lebih baik lagi: tambahkan angka ini ke JSON tabel v3 oleh generator.

**M5 — "Paillier online" di abstrak/teks ≠ kolom "Paillier online" T3.**
- Lokasi: b. 58 ("Paillier's \lat{3.91~s} online"), b. 141 ("\lat{0.85--18.93~s} online (\lat{7.25--7.31~ms} decryption …)").
- Bukti: 3.91 dan 0.85–18.93 adalah kolom T3B "Paillier + decryption". Kolom T3B "Paillier online" = 0.256 s (EAS 8192) dan 0.099–0.679 s. Reviewer yang membandingkan akan melihat selisih 15–40×.
- Usulan: "\lat{3.91~s} online including clinician decryption" (abstrak) dan "\lat{0.85--18.93~s} online including decryption (RS share \lat{0.10--0.68~s})" di b. 141. Kedua angka ada di T3B.

**M6 — Pembingkaian: τ terkalibrasi berada di rezim "berbagi ≥ 1–2 varian langka".**
- Lokasi: b. 137, 147, 155; T2 (τ median 0,0069–0,0308), T4C (τ = 1/219 … 1/32).
- Bukti: pada τ ≈ 1/32–1/219 dan |q|, |x_i| ≈ 6–125 (T1), Z_i ≥ 0 hampir setara dengan c_i ≥ 1 atau 2. Ini persis rezim probe 1 bit yang diblokir mode ketat (a·w_min > b hanya menahan c ≤ 1), sehingga TPR mode ketat runtuh. Naskah menyebut keduanya terpisah ("strict … collapses sensitivity") tanpa menjelaskan mekanismenya. Reviewer bioinformatika akan bertanya apakah Jaccard lebih baik dari aturan trivial "c_i ≥ 1".
- Usulan: (a) satu kalimat di §V-2/§VI yang menjelaskan mekanisme ini (inilah inti trade-off Q47). (b) **Opsional, butuh "mulai":** laporkan AUC/TPR aturan plaintext "c_i ≥ 1" dari matriks WP4a yang sudah ada (komputasi ringan, tanpa run BFV baru).

**M7 — Kepadatan dan keterbacaan (penentu skor di mock review).**
- Lokasi: abstrak b. 58 (132 kata, ±20 angka; "Guards 1–2", "c_i", "N × mean", "multiplication-ordered masked binary checks against … Paillier" dibaca seolah cek dilakukan terhadap Paillier); pendahuluan b. 68 tanpa daftar kontribusi/RQ eksplisit; token kode di teks: `both\_rows = (L == 8192)` (b. 110), `presolve=False` (b. 150); bagian Evaluasi berupa daftar angka tanpa *take-away*.
- Usulan: abstrak cukup 4–5 angka kunci (AUC Jaccard vs Hamming, 0 mismatch, biaya BFV vs Paillier pada satu N, kebocoran ALL); tambah 3 butir kontribusi/RQ di akhir pendahuluan; ganti token kode dengan prosa ("the same slot-summation layout for all three terms"; "exact ILP"); beri satu kalimat *take-away* per subbagian evaluasi. Untuk menghemat ruang: keterangan F3 mengulang paragraf kondisi mesin dari T3 (±60 kata), cukup sekali.

**M8 — "RS" sebagai singkatan Inggris.**
- Lokasi: b. 88 (didefinisikan "key-holder hospital (RS)"), b. 150, 155; F1, F4, keterangan F1/F4.
- Bukti: "RS" = *Rumah Sakit*. Bagi reviewer berbahasa Inggris singkatan ini tidak bermakna dan tampak seperti salah ketik; dipakai ±15 kali di teks, gambar, dan keterangan.
- Usulan: "KH" (key holder) atau "H_1" di teks dan generator F1/F4/keterangan (berkas Claude). Tingkat mayor karena muncul di gambar arsitektur utama; perbaikannya mekanis.

### Minor

- **m1 — "5/6 ceiling" bukan plafon keras.** B. 134 dan 155. T4C mencatat TPR default 0,84–0,91 (seed 0) dan F2(b) memuat titik Youden dengan TPR hingga ≈ 0,95. 5/6 adalah peluang dua kasus (2 dari 4 lokus) berbagi ≥ 1 lokus tanam; tumpang-tindih latar bisa melampauinya. Ubah menjadi "only 5/6 of case pairs share a planted locus in expectation".
- **m2 — "refuses 36/36 invalid runs".** B. 147. Angka itu per kelas; totalnya 6 × 36 + 18 = **234/234**. Usulan: "all 234 invalid runs (36/36 per class; 18/18 for $j \ge L$)".
- **m3 — "31,110/31,110 pairs" salah konteks.** B. 150. Di LEAK1 v2 (`…_v2_2026-12-06.md` b. 41, 220), angka ini adalah jumlah pasangan dengan Z hasil dekripsi BFV = Z plaintext, bukan jumlah pemulihan. Usulan: "(decrypted BFV $Z_i$ equal plaintext on 31,110/31,110 pairs)".
- **m4 — "query zeros" tanpa kualifikasi.** B. 150. F4(b) menulis "at loci polymorphic in the DB". Tambahkan kualifikasi itu.
- **m5 — Mode ketat.** B. 115 "blocking $c_i \le 1$ probes". Tambahkan "but not $c \ge 2$ group testing or positive padding" (§7 2026-11-27).
- **m6 — Kedalaman PatDiscover.** B. 83 "depth 13–25 Enum/Range/Distance" mencampur skema. Menurut catatan LIT3 v2 (Tabel 4): BFV Enum 16, Range/Distance 21; CKKS 13/18/25. Usulan: "depth 16–21 (BFV) or 13–25 (CKKS) for Enum/Range/Distance".
- **m7 — Uji urutan perkalian tanpa label.** B. 115 "20/20 exact vs 0–1/20" berasal dari uji SYNTHETIC `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/` (§7), tidak ada di JSON v3. Beri label "(SYNTHETIC test)". Angka "20/20 of supp(x_i)" di b. 118 (WP4b) juga perlu label yang sama.
- **m8 — "(513.7 KiB)" menempel pada evaluasi per rekam.** B. 140. 513,7 KiB adalah penyimpanan per rekam; balasan per rekam 257,0 KiB (T3A). Perjelas.
- **m9 — Label data di kesimpulan.** B. 160 "On a controlled 1000G and ClinVar benchmark" kehilangan kata *synthetic*. Usulan: "controlled benchmark with synthetic ClinVar spike-in on real 1000G carrier vectors".
- **m10 — Abstrak:** "while exposing $Z_i$" → "to the clinician"; $c_i$ belum didefinisikan (ganti "intersection sizes $c_i$").
- **m11 — Kesetaraan keamanan dan sifat pengukuran.** B. 110/117. Tulis bahwa kedua skema ±128-bit (Paillier 3072-bit; `HEStd_128_classic`). "protocol-step lower bound" (b. 141, 155) ambigu karena Python Paillier vs OpenFHE C++. Usulan: "unoptimised Python, protocol steps only, no network time".
- **m12 — Venkatesaramani dikutip untuk hasil sendiri.** B. 155 "strict … collapses sensitivity \cite{venkatesaramani2023}". Usulan: "…, consistent with the privacy–utility trade-off reported for beacons \cite{…}".
- **m13 — Guard 2 di t = 65537.** B. 107 "τ ≥ 1/66" adalah syarat perlu, bukan cukup (33/98 ditolak, T4B). Tambah "and $a \le 32$". (Nit.)
- **m14 — Notasi.** Teks memakai **q**, **x**_i tebal; T1–T4 dan keterangan F1–F4 memakai q, x_i miring. "SlotSum" (b. 110) vs "SlotSum_n" (pers. 2). Perbaiki di generator v4 (berkas Claude) atau terima sebagai beda gaya.
- **m15 — Penomoran tabel IEEE.** IEEEtran mencetak "TABLE III". Keterangan F3 menulis "Table 3" dan keterangan T2 menulis "Paillier (T3)" (berkas Claude; sudah tercatat sebagai temuan minor REV30, §7 2026-12-07), sehingga tidak cocok dengan cetakan. Generator: "Table III" atau rujukan \ref.
- **m16 — `.bib`.**
  - Lima `note = {[PERLU VERIFIKASI]}` akan tercetak di daftar pustaka. Kelimanya sekarang terverifikasi (§3 di bawah). Usulkan masuk §4, lalu hapus `note`.
  - `jagadeesh2019` ditulis sebagai `@article` dengan journal = bioRxiv. IEEEtran.bst kemungkinan tidak mencetak `doi` (dicek setelah kompilasi), sehingga preprint tidak dapat ditemukan. Tambahkan `note = {doi:10.1101/746230}` atau `url`, dan tulis "preprint".
- **m17 — README.** README menyatakan naskah bisa dikompilasi dari root repo (via `\RepoRoot`). Namun `\bibliography{references_v1_2026-12-07}` relatif terhadap folder kerja, sehingga bibtex dari root gagal. Tulis bahwa naskah hanya dikompilasi dari `papers/C1_master_2027/`.
- **m18 — Pembulatan.** Generator membulatkan half-even (77,25 → "77.2" di T3A; EAS 1,45 → "1.4%", sesuai laporan LEAK1). Konsisten antara teks dan tabel; cukup dicatat.

---

## 2. Cek angka (teks naskah → sumber)

Sumber: `T*` = sel di `c1_tables_numbers.json` (kunci tabel/baris/kolom); `F*` = `c1_figures_numbers.json`; laporan = berkas di `provenance.inputs`.

| # | Teks (baris) | Angka | Sumber (kunci / berkas) | Status |
|---|---|---|---|---|
| 1 | 58, 110 | n = 8192, t = 1.032.193, log2 q = 120, `HEStd_128_classic`, depth 1 | Laporan BFV idle v4 tabel parameter b. 11–18 | cocok |
| 2 | 58, 107 | L ∈ {4096, 8192}; w_max = 500; k = 3 | T1 kolom L; F1 `args.w_max`, `args.k_checks` | cocok |
| 3 | 58, 137 | AUC Jaccard median 0,675–0,896 | T2 "AUC Jaccard" JPT L8192 0,6747 … ALL L4096 0,896 | cocok |
| 4 | 58, 137 | AUC Hamming 0,470–0,494 | T2 "AUC Hamming" EAS L8192 … ALL L4096 | cocok |
| 5 | 137 | Norma saja 0,550–0,642 | T2 "AUC norm only" JPT L8192 … EAS L4096 | cocok |
| 6 | 58, 137, 160 | 0/292.440 BFV | T2 baris "All", kolom BFV mismatches | cocok |
| 7 | 58, 137, 160 | 0/264.880 Paillier | Keterangan T2; laporan Paillier idle | cocok |
| 8 | 58 | BFV 12,45 s (EAS L8192, N = 504) | T3B EAS L8192 "BFV + decryption" = 12,449 | cocok |
| 9 | 58, 140 | 256,8 KiB | T3A Query size BFV (263011 B) | cocok |
| 10 | 58 | Paillier 3,91 s "online" | T3B EAS L8192 "Paillier + decryption" = 3,91 | **cocok, label keliru (M5)** |
| 11 | 58, 141 | 6.144,0 KiB / 3.072,0 KiB | T3A Query size Paillier | cocok |
| 12 | 58 | 222,8 s r^{n_P} | T3B EAS L8192 "Paillier r^{n_P} single-use" = 222,77 | cocok |
| 13 | 58, 150, 155, 160 | 100% (c_i, \|q\|); 1.500/1.500 | F4 "queries with c_i exact" [1500, 1500] | cocok |
| 14 | 58, 150 | q_j = 1 terbukti 1 RS: JPT 0%, EAS 0–1,4%, ALL 57,5–76,7% | F4 `c_ilp__ones_proven_pct` 1RS: JPT 0; EAS 0/1,45/0/0; ALL 68,24/76,69/57,52/58,82 | cocok |
| 15 | 150 | DB penuh EAS 1,7–21,7%, ALL 80,2–90,2% | F4 db=full: EAS 16,07/21,74/1,69/7,02; ALL 85,25/90,24/80,22/86,88 | cocok |
| 16 | 150 | Nol kueri 22,9–99,9% | F4 `zeros_poly_proven_pct` 1RS: min 22,86, maks 99,89 | cocok (perlu kualifikasi, m4) |
| 17 | 150 | 31.110/31.110 pasangan | Laporan LEAK1 v2 `.md` b. 41/220 (Z BFV = Z plaintext) | **cocok, konteks keliru (m3)** |
| 18 | 107 | t = 65537 ⟹ τ ≥ 1/66; t = 1032193 ⟹ τ ≥ 1/1033, a ≤ 516, b − a ≤ 1032; t ≡ 1 mod 16384 | Dihitung ulang dari Guard 2 (CLAUDE.md §3A): 32768/500 → b − a ≤ 65; 516096/500 → 1032; 1032192 = 63·16384 | cocok |
| 19 | 115 | Soundness 2^−48, 2^−59,9; k = 2: 2^−32, 2^−39,95 | Dihitung ulang: 3·log2 65537 = 48,0; 3·log2 1032193 = 59,93; 2·19,977 = 39,95 | cocok |
| 20 | 115 | 20/20 vs 0–1/20 | §7 2026-11-27; `attack_algebra_check_SYNTHETIC_2026-11-27/` | cocok (label SYNTHETIC hilang, m7) |
| 21 | 115 | w_min = ⌊b/a⌋ + 1 | Keterangan T4 bagian C | cocok |
| 22 | 118 | 768 B | T3A Reply per record Paillier | cocok |
| 23 | 118 | 20/20 supp(x_i) tanpa r_i^{n_P} | §7 2026-12-06 (WP4b-A) | cocok (tidak ada di JSON v3) |
| 24 | 134 | JPT 104, EAS 504, ALL 2.504; rekam kosong 26/1; R = 64 | T1 | cocok |
| 25 | 134 | m = 2, M = 4, 10 kalibrasi + 10 uji, 20 seed, p = 1,0 | Keterangan T1 | cocok |
| 26 | 134, 155 | Plafon 5/6 | Dihitung: P(dua 2-subset dari 4 saling lepas) = 1/6; §7 2026-12-06 "≈ 0,83" | cocok sebagai harapan; bukan plafon keras (m1) |
| 27 | 137 | TPR median 0,69–0,80; FPR 0,03–0,41 | T2 "Test TPR", "Test FPR" | cocok |
| 28 | 137 | t = 65537: TPR rata-rata JPT L8192 0,703 → 0,148 | Laporan WP4a v2 `.md` b. 107–108 (mean ± sd) | cocok |
| 29 | 137 | 0/225.456.048 | Laporan WP4a v2 `.md` b. 191 | cocok |
| 30 | 137 | Headroom 9–10 bit | Laporan BFV idle v4: Z tepi 8–12, Z spike-in 13–16 (t = 1032193) | **tidak cocok (M4)** |
| 31 | 140 | ≈ 1,36 GiB swap menganggur | Keterangan T3; `machine_conditions.*.swap_used_GiB_start_end` | cocok |
| 32 | 140 | Enkripsi 4,56–4,58 ms | T3A BFV [4,574, 4,563, 4,574]/[4,578, 4,562, 4,556] | cocok |
| 33 | 140 | Cek k = 3 77,0–77,2 ms | T3A BFV L4096 "77.1–77.2", L8192 "77.0" | cocok |
| 34 | 140 | Evaluasi 22,6–24,0 ms/rekam | T3A BFV 22,555–22,737 / 23,843–24,04 | cocok |
| 35 | 140 | 513,7 KiB | T3A Stored per record BFV (526022 B) | cocok (konteks, m8) |
| 36 | 140 | Dekripsi Z 0,62 ms; 2,4–2,7% | T3A 0,616–0,623; keterangan F3. Dihitung ulang: 2,48–2,73% pada N penuh, 2,4 pada titik N uji | cocok |
| 37 | 140 | 2,53–61,33 s/kueri | T3B "BFV + decryption" JPT L4096 … ALL L8192 | cocok |
| 38 | 141 | Paillier 0,85–18,93 s "online" | T3B "Paillier + decryption" | **cocok, label keliru (M5)** |
| 39 | 141 | Dekripsi 7,25–7,31 ms | T3A Paillier 7,2528–7,3055 | cocok |
| 40 | 141 | r^{n_P} 107,1–272,5 s; total 107,9–291,5 s | T3B | cocok |
| 41 | 147 | 36/36; 18/18; 12/12 | T4A | cocok (total 234, m2) |
| 42 | 147 | 26 dan 7 τ terkunci; 11/11; 960/960 | T4B | cocok |
| 43 | 147 | Mode ketat 10/10 di 10 dari 11 baris; 0,42 pada τ = 1/143 | T4C | cocok |
| 44 | 155, 160 | Hingga 76,7% | F4 ALL L4096 1RS kasus 76,69 | cocok |

Semua 23 angka di dalam `\lat{}` = nilai v3 (baris 31–40 + 8, 10, 12). Tidak ditemukan sisa angka v2.

---

## 3. Cek sitasi

Kolom "§4" = ada di `CLAUDE.md` §4. Verifikasi Crossref 2026-12-07: judul, penulis, venue, volume/nomor, halaman, DOI.

| Kunci .bib | §4 | Sumber verifikasi | Hasil |
|---|---|---|---|
| akkaya2025 (PRISM) | #1 | Crossref 10.1093/bioinformatics/btaf468 | Cocok (Bioinformatics 41(10) btaf468; terbit online Agu 2025, edisi Okt) |
| edalatnejad2023 | #10 | Crossref 10.56553/popets-2023-0091 | Cocok (PoPETs 2023(3) 446–468) |
| shimizu2015 | #10 | Crossref 10.1186/1471-2105-16-S18-S6 | Cocok (11 penulis; BMC Bioinf. 16(S18) S6) |
| pratapa2024 | #9 | Crossref 10.1016/j.jisa.2024.103861 | Cocok |
| pennekamp2025 (PatDiscover) | #10 | Crossref 10.1109/ACSACW69556.2025.00022 | Cocok (hlm. 169–184, 6 penulis) |
| jagadeesh2019 | #10 | Crossref 10.1101/746230 | Cocok; *posted-content*, tanpa relasi ke versi jurnal → tetap preprint (m16) |
| salem2019 | #10 | Crossref 10.2478/popets-2019-0004 | Cocok (PoPETs 2019(1) 47–67) |
| essex2019 | #10 | Crossref 10.1109/TIFS.2019.2903651 | Cocok (TIFS 14(10) 2623–2632) |
| raisaro2019medco | #10 | Crossref 10.1109/TCBB.2018.2854776 | Cocok (TCBB 16(4) 1328–1341, 9 penulis) |
| zhou2026 | #10 | Crossref 10.1093/bioinformatics/btag081 | Cocok (22 penulis, urutan sama; 42(5) btag081) |
| saleem2025 | #5 | Crossref 10.1093/bioinformatics/btaf273 | Cocok |
| venkatesaramani2023 | #10 | Crossref 10.1145/3603627 | Cocok (Crossref: "Bradley A. Malin"; .bib "Bradley Malin" boleh) |
| cheon2024 | #10 | Crossref 10.1145/3658644.3690341 | Cocok (CCS 2024, 2505–2519) |
| mouchet2021 | #10 | Crossref 10.2478/popets-2021-0071 | Cocok (PoPETs 2021(4) 291–311) |
| fan2012bfv [PERLU VERIFIKASI] | — | IACR ePrint 2012/144 (halaman + meta `citation_*`) | **Cocok:** "Somewhat Practical Fully Homomorphic Encryption", Junfeng Fan, Frederik Vercauteren, 2012 |
| paillier1999 [PERLU VERIFIKASI] | — | Crossref 10.1007/3-540-48910-X_16 | **Cocok:** Pascal Paillier, EUROCRYPT '99, LNCS (vol. 1592 dari DOI buku 3-540-48910-X), hlm. 223–238 |
| albadawi2022openfhe [PERLU VERIFIKASI] | — | Crossref 10.1145/3560827.3563379 | **Cocok:** 21 penulis sama urutannya (termasuk "Saraswathy R.V."); WAHC '22 hlm. 53–63. Crossref memberi judul singkat "OpenFHE"; judul lengkap di .bib adalah judul paper yang lazim |
| thousandgenomes2015 [PERLU VERIFIKASI] | — | Crossref 10.1038/nature15393 | **Cocok:** "A global reference for human genetic variation", Nature 526(7571) 68–74; penulis utama "The 1000 Genomes Project Consortium"; terbit online 30 Sep 2015, edisi cetak Okt |
| landrum2018clinvar [PERLU VERIFIKASI] | — | Crossref 10.1093/nar/gkx1153 | **Cocok:** 22 penulis sama urutannya; NAR 46(D1) D1062–D1067; terbit online Nov 2017, edisi Jan 2018 |

**Klaim tentang karya lain:**

| Karya | Klaim di naskah (b.) | Cek terhadap §4/§7/catatan | Status |
|---|---|---|---|
| PRISM | 83: multiparty OpenFHE BFV, MUL-IN/ADD-IN, penyaringan per lokus, mendekripsi kandidat | §4 #1 (bukan single-key; keluaran plaintext) | Cocok |
| PatDiscover | 83: 17 atribut klinis, depth 1 Boolean / 13–25, satu key manager, klien mendekripsi per rekam, tanpa cek kueri | LIT3 v2 b. 59 | Cocok kecuali pencampuran depth (m6) |
| Jagadeesh 2019 | 83: SS + GC, O(N²) cohort discovery + gene prioritization, bukan genotipe satu-lawan-N | LIT3 v2 b. 60, 200 | Cocok |
| MedCo, Zhou 2026 | 83: hitungan kohort / uji agregat | §4 #10 | Cocok |
| Shimizu 2015 | 83: offset Tversky/Jaccard, hitung ulang \|q\|, bukti ZK biner, dummy lifted-ElGamal | Catatan Shimizu v2 b. 33–36 | Cocok |
| Shimizu 2015 | 155: dikutip untuk "without binary checks" | Shimizu punya NIZK | **Salah atribusi (M3)** |
| Salem 2019, Pratapa & Essex 2024 | 83: HE aditif 2 pihak dengan keluaran 1 bit; ≤ 256 lokus (Pratapa) | lit2 v2 b. 173–174 (OU-QR; Paillier 2048 + perbandingan multi-ronde); §4 #9 | Cocok |
| EdalatNejad 2023 | 68, 83, 110: cek biner BFV acak, hitung ulang norma, BFV vs HE aditif | §4 #10 / §7 2026-11-27 | Cocok; wajib dikutip di C1 (N2) — terpenuhi |
| Cheon 2024 | 88, 155: cek nilai slot, bukan noise | §4 #10 | Cocok |
| Mouchet 2021 | 155: decryption-to-shares bernoise | §4 #10 | Cocok |

**Klaim terlarang (`CLAUDE.md` §7 2026-11-12, 11-27, 12-02):** tidak ada kata *first/novel/new* kecuali "no new primitive" (b. 58, 68). Offset, rilis 1 bit, hitung ulang |q|, dan cek biner acak semuanya dikutip ke prior art (b. 68). BFV vs HE aditif dikutip ke EdalatNejad. Tidak ada "threshold agreed by hospitals". τ ditulis sebagai *query parameter* (Youden). Paillier selalu disebut bersama dekripsi, prakomputasi sekali pakai, Z_i terbuka, dan tanpa cek biner. **Lolos**, dengan pengecualian M2 (klaim "avoiding score exposure").

**Double-blind dan kebersihan:** penulis ditulis "Anonymous Authors"; `\pdfinfo /Author ()`. PDF gambar tidak punya Author (pdfinfo), font tertanam (pdffonts: semua `emb yes`). Tidak ada nama venue, alat/agen AI, kode WP/REV/PATCH/LEAK1, atau URL repo di teks tercetak. String "c1-" hanya ada di kunci `\label` (tidak tercetak). Acknowledgments hanya berisi TODO. CPU "i5-9400" di keterangan T3/F3 tidak membuka identitas. **Lolos.**

**Struktur LaTeX (tanpa kompilasi):**
- Semua `\ref` menunjuk label yang ada (fig:c1-f1…f4, tab:c1-t1…t4); tidak ada yang menggantung. `eq:offset` dan `eq:bincheck` tidak dirujuk (boleh).
- 19 kunci `\cite` = 19 entri `.bib`; tidak ada yang hilang atau berlebih.
- Paket booktabs, amssymb, stmaryrd, amsmath, graphicx, url sudah dideklarasikan.
- `\RepoRoot` = `../..` ketika dikompilasi dari `papers/C1_master_2027/`, dan semua path T1–T4/captions/PDF ada. Dari root repo, `.bib` tidak ditemukan (m17).
- Estimasi panjang:
  - Teks ±1.080 kata badan + 132 kata abstrak, padat matematika (±1,4–1,6 halaman).
  - Float ±3,4 halaman: F1 + T1 ≈ 0,9; F2 + T2 ≈ 0,7; F3 ≈ 0,45; T3 + F4 ≈ 0,8; T4 ≈ 0,55.
  - Referensi 19 entri ≈ 0,45 halaman; blok judul ≈ 0,2 halaman.
  - Total ±5,7–6,0 halaman: **muat, tetapi sangat ketat**, dan penempatan float figure*/table* rapuh.

---

## 4. Mock review (format konferensi IEEE, short paper 6 hlm, double-blind, lingkup security/privacy)

Skala skor: −3 (strong reject) … +3 (strong accept); keyakinan 1–5.

### Reviewer 1 — kriptografi terapan / FHE

**Ringkasan.** Makalah mengevaluasi prototipe BFV single-key depth 1 untuk ambang Jaccard tanpa pembagian pada vektor pembawa varian langka (1000G chr22 + spike-in ClinVar sintetis). Kebijakan kueri terdiri dari hitung ulang |q| di server, cek biner acak k = 3, dan Guard 1/2. Pembandingnya Paillier dengan kunci di klinisi. Penulis juga mengukur, dengan ILP eksak, apa yang dipelajari pemegang kunci tentang kueri.

**Kekuatan.**
- Jujur soal kebaruan: semua primitif dikutip ke prior art (Shimizu, Essex, EdalatNejad, Salem, Pratapa & Essex).
- Kebenaran diuji sangat teliti: 0 mismatch pada 292.440 evaluasi BFV dan 264.880 Paillier, uji tepi Guard 2, kontrol negatif.
- Analisis urutan perkalian (r ⊙ q) ⊙ (q − m) dan mask m_j untuk slot tak terpakai adalah detail implementasi yang berguna.
- Kebocoran ke pemegang kunci dikuantifikasi, bukan disembunyikan.

**Kelemahan.**
- Tidak ada teknik baru. Desain single-key membocorkan c_i, |q|, dan hingga 76,7% alel kueri ke RS pemegang kunci, sehingga nilai privasi sistem terhadap pihak utama lemah. Kontribusinya hanya pengukuran.
- Tidak ada definisi keamanan atau bukti, bahkan sketsa simulasi untuk cloud.
- Tata letak satu ciphertext per rekam memakan N perkalian ct×ct + 13 rotasi. Tidak dibahas alternatif *packing* banyak rekam per ciphertext atau ct×pt dengan DB plaintext di RS (padahal itu setup Paillier-nya).
- Implementasinya asimetris (OpenFHE C++ vs Python `phe`), sehingga "lower bound" ambigu. Tingkat keamanan setara (±128-bit) tidak dinyatakan.
- IND-CPA^D hanya disebut, tidak ditangani.

**Pertanyaan.**
1. Mengapa tidak memakai ct×pt BFV dengan DB plaintext di RS, agar perbandingan dengan Paillier setara?
2. Berapa biaya jika 2–4 rekam dipaketkan per ciphertext pada L = 4096?
3. Siapa yang mengambil koin r_ℓ, dan apa yang terjadi bila cloud dan klinisi berkolusi?
4. Apakah Z_i rekam RS lain juga didekripsi RS pemegang kunci?

**Skor: −1 (weak reject); keyakinan 4.**

### Reviewer 2 — privasi genomik / bioinformatika

**Ringkasan.** Benchmark terkontrol pencarian pasien serupa berbasis varian langka di tiga tier 1000G (JPT/EAS/ALL), dengan spike-in dua dari empat lokus PLA2G6. Penulis membandingkan Jaccard, Hamming, dan skor norma; mengkalibrasi τ dengan Youden; lalu menguji BFV/Paillier serta kebocoran.

**Kekuatan.**
- Latar genotipe nyata dengan definisi MAF jelas, rekam kosong dilaporkan, dan label sintetis/nyata yang konsisten.
- Bias ukuran pada Hamming (AUC < 0,5) ditunjukkan dengan baik; baseline norma saja adalah kontrol yang bagus.
- Ketidakstabilan τ antar seed dilaporkan (median, IQR, rentang), dan trade-off mode ketat ditunjukkan terang-terangan.

**Kelemahan.**
- Tugas retrievalnya sangat sintetis: dua lokus tertanam, penetrance 1,0, satu gen.
- τ Youden ≈ 0,007–0,03 berarti "cocok" hampir sama dengan "berbagi ≥ 1–2 varian langka". Tidak dibandingkan dengan aturan trivial c_i ≥ 1, jadi nilai tambah Jaccard belum jelas.
- Plafon "5/6" disebut, tetapi titik Youden dan T4 menunjukkan TPR > 5/6. Penjelasannya kurang.
- Tidak ada LD, analisis kueri berulang oleh klinisi, maupun relevansi klinis (genotipe tingkat lokus saja).
- Skenario multi-RS ("1 dari 3") tidak dijelaskan di model sistem.

**Pertanyaan.**
1. Bagaimana AUC/TPR aturan c_i ≥ 1?
2. Bagaimana hasilnya dengan m = 1, penetrance < 1, atau lebih banyak gen?
3. Mengapa JPT L = 8192 lebih buruk dari L = 4096?
4. Bagaimana pemegang kunci membedakan rekam miliknya dari rekam RS lain?

**Skor: 0 (borderline); keyakinan 3.**

### Reviewer 3 — security/sistem umum (pembaca short paper)

**Ringkasan.** Studi sistem tentang pencocokan pasien terenkripsi antar rumah sakit, dengan pesan utama: BFV single-key benar dan bebas prakomputasi, tetapi pemegang kunci belajar banyak; Paillier lebih cepat online tetapi butuh prakomputasi besar dan membuka skor ke klinisi.

**Kekuatan.**
- Pesan trade-off yang jujur dan berguna bagi praktisi.
- Laporan kondisi pengukuran sangat transparan.
- Sumber angka tampak dapat diaudit.

**Kelemahan.**
- Sangat sulit dibaca. Abstrak berisi ±20 angka dan istilah yang belum didefinisikan (Guards 1–2, c_i, N × mean). Teks memuat token kode (`both_rows = (L == 8192)`, `presolve=False`).
- "RS" tidak bermakna dalam bahasa Inggris.
- Tidak ada daftar kontribusi atau pertanyaan riset.
- Delapan float lebar penuh mendominasi halaman.
- Kesimpulan menyiratkan BFV menghindari paparan skor, padahal RS melihat Z_i.
- "Paillier online" di teks berbeda dengan tabel.
- Tidak ada pengukuran jaringan.
- Judul menjanjikan "Across Hospitals", tetapi desainnya satu pemegang kunci.

**Pertanyaan.**
1. Apa tiga *take-away* utama?
2. Berapa waktu end-to-end termasuk transfer 257 KiB × N balasan ke RS (≈ 630 MiB untuk N = 2.503)?
3. Untuk siapa sistem ini layak dipakai hari ini?

**Skor: −1 (weak reject); keyakinan 3.**

### Meta-review

**Rekomendasi: weak reject / major revision** (rata-rata −0,67).
- Semua reviewer menghargai kejujuran terhadap prior art, ketelitian uji kebenaran, dan kuantifikasi kebocoran ke pemegang kunci.
- Kekhawatiran bersama:
  - Model sistem multi-RS tidak jelas (siapa pemilik rekam; kebocoran Z_i rekam RS lain).
  - Kontribusi hanya pengukuran tanpa daftar kontribusi atau *take-away* yang tegas.
  - Keterbacaan buruk.
  - Ada inkonsistensi teks–tabel (Paillier online, plafon 5/6) dan klaim kesimpulan yang keliru.
  - Tugas retrievalnya sintetis, dan τ berada di rezim "berbagi ≥ 1 varian" tanpa baseline trivial.
- Dengan perbaikan M1–M8, naskah realistis untuk venue terapan/regional (simposium security di konferensi IEEE umum). Untuk venue security selektif, ketiadaan definisi/bukti dan desain single-key tetap menjadi hambatan, dan itu memang lingkup J1.

---

## 5. Hanya bisa dicek setelah kompilasi

1. Jumlah halaman ≤ 6 (termasuk referensi) dan penempatan float. F1 + T1 (≈ 0,9 textheight) harus muat di halaman 2. Urutan figure*/table* tidak boleh tertunda ke halaman 7. Periksa juga apakah ada halaman float yang hampir kosong.
2. Overfull/underfull hbox di T1–T4 (`\scriptsize`, estimasi lebar ≤ 516 pt) dan di persamaan (2) pada lebar kolom.
3. Penomoran tabel Romawi ("TABLE III") vs "Table 3"/"(T3)" di keterangan F3/T2 (m15).
4. Apakah IEEEtran.bst mencetak `doi` (dugaan: tidak) dan apakah `note = {[PERLU VERIFIKASI]}` tercetak (pasti tercetak bila belum dihapus). Periksa tampilan entri preprint `jagadeesh2019` dan `@misc` ePrint.
5. `pdfinfo` PDF akhir: Author kosong, Title benar, tanpa Creator yang membuka identitas.
6. Kepatuhan IEEE PDF eXpress: font tertanam (gambar: lolos), ukuran letter, tanpa *bookmark*/hyperref.
7. Rendering `\llbracket`/`\rrbracket` (stmaryrd) di keterangan yang di-`\input` di preamble; `$^D$` di judul referensi Cheon.
8. Apakah `figure*`/`table*` yang ditulis sebelum abstrak menggeser abstrak atau kata kunci di halaman 1 IEEEtran conference.
9. Ukuran font efektif gambar setelah diskala ke `\textwidth` (generator melaporkan ≥ 8 pt pada 7,16 in; lebar sama, jadi seharusnya tetap).
