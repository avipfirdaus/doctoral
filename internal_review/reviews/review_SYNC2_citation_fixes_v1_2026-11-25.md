# Review SYNC2 — Koreksi Sitasi WP3 oleh Antigravity (v1, 2026-11-25)

> **Reviewer:** thread Claude (Opus), read-only, sesuai brief `research_management/task_specs/REV10_review_SYNC2.md`. Tidak ada berkas lain yang diubah dan tidak ada commit.
> **Penulis yang direview:** Antigravity (thread `G4xgq`), brief `research_management/task_specs/SYNC2_citation_and_openfhe_doc_fixes.md`.
> **Sumber kebenaran:** `internal_review/reviews/citation_audit_v1_2026-11-25.md` (audit WP3) dan `CLAUDE.md` §4 (termasuk item 10). Sampel 17 DOI dicek ulang lewat Crossref REST API pada 2026-11-25 (lihat Lampiran A).
> **Catatan metode:** perubahan SYNC1 dan SYNC2 sama-sama belum di-commit, jadi `git diff HEAD` mencampur keduanya. Review ini menilai **keadaan berkas sekarang** terhadap daftar koreksi audit (§1, §2(b)–(d), §3). Untuk LR1/LR2, v2 dibandingkan baris demi baris dengan v1 di `_archive/`. Bila sebuah masalah sudah ada sebelum SYNC2, hal itu disebut.

---

## Ringkasan

Sebagian besar koreksi audit sudah diterapkan dengan benar: Sav 2022 → *Patterns*, Bataa → `cmb.2023.0050` 31(3):197–212, penulis FAMHE, SQUiD (HElib/BGV, 10 jam), Namazi (KA + CI, error di atas 8.000 input), PrivGenDB (8 penulis, 5.000 rekam, 4,3 s), Saleem (`<30 s` dihapus, dua langkah bergantian), pemisahan QI/GI von Thenen, dan perbaikan LR1/LR2 (Raisaro 18 penulis, Titus, LNCS 11693, Beauregard 462–480, Pengelly 13509, Branco `_2`, Buske MME API, Brainlab AG, COLLAGENE Li W.). Skills identik. `papers/`, `CLAUDE.md` dan hasil eksperimen tidak tersentuh. v1 LR1/LR2 dipindah ke `_archive/`, tidak dihapus.

Tetapi **`SLR_dan_Roadmap_PhD_3Tahun.md` (versi Indonesia) hanya terkoreksi sebagian**. Tiga klaim yang audit sebut wajib dihapus masih ada di sana, walaupun sudah diperbaiki di versi Inggris:
- SF-Relate `<1 jam untuk 10^5`.
- Geva "WAN / CKKS saja / σ_flood ≥ 2^40σ".
- "Sav et al., *Genome Research* 2022".

Selain itu atribusi σ_flood ke FAMHE/Geva/Sav masih ada di `MASTER_RESEARCH_PLAN.md` §3 Paper 2 dan di skill `phd-publication-roadmap`, padahal `CLAUDE.md` §4 sudah melarangnya. SYNC2 juga memperkenalkan satu kesalahan metadata baru: `E. Magner` di gap_analysis v2 [31] (yang benar Ricky Magner).

**Verdict keseluruhan: SEBAGIAN.** Ada 3 temuan KRITIS, 4 PENTING, dan beberapa MINOR. Semuanya bisa diperbaiki secara mekanis dalam satu putaran.

---

## Verdict per pertanyaan

### 1. Koreksi yang diklaim ada dan cocok dengan audit/§4 — **SEBAGIAN**

Sampel 20 butir:

| # | Butir | Lokasi | Status | Catatan |
|---|---|---|---|---|
| 1 | Sav 2022 → *Patterns* 3(5) 100487, 5 penulis | `SLR_Research_Gap_Analysis.md:74`, `SLR_dan_Roadmap_PhD_3Tahun.md:96`, `:208`, `MASTER_RESEARCH_PLAN.md` §3 Paper 2, `README.md:27`, skill roadmap:13 | ✔ | Cocok dengan Crossref |
| 2 | Sav di narasi §1(a) | `SLR_dan_Roadmap_PhD_3Tahun.md:62` | ✘ | Masih "*Sav et al., Genome Research 2022*" (versi Inggris sudah *Patterns*) |
| 3 | Bataa DOI/isu/halaman | `SLR_Research_Gap_Analysis.md` #8, `SLR_dan_Roadmap_PhD_3Tahun.md:92` + Ref.8 | ✔ | `cmb.2023.0241` tidak tersisa di mana pun |
| 4 | FAMHE 9 penulis + KM `<12 s`, GWAS `<1 jam`/`<5 jam` | `SLR_Research_Gap_Analysis.md:77`, `SLR_dan_Roadmap_PhD_3Tahun.md:99` + Ref.15 | ✔ | Cocok dengan Crossref |
| 5 | FAMHE "Cox" | `MASTER_RESEARCH_PLAN.md:59` | ✘ | "Cox regression" masih ada (audit: tidak ada Cox) — sudah ada sebelum SYNC2, tidak dikoreksi |
| 6 | Geva: urutan penulis, LAN, CKKS+BFV, hapus σ_flood | `SLR_Research_Gap_Analysis.md:72` | ✔ | |
| 7 | Geva (versi Indonesia) | `SLR_dan_Roadmap_PhD_3Tahun.md:94` | ✘ | Primitif "OpenFHE CKKS" (tanpa BFV); kolom arsitektur "*noise flooding* σ_flood ≥ 2^40σ"; kinerja "Eksekusi skala menit di WAN". Ketiga klaim yang audit nyatakan salah tetap ada |
| 8 | SF-Relate: Hong M. M., judul, 34(9):1312–1323, 7,29 jam / 14,5 jam | `SLR_Research_Gap_Analysis.md:69`, `SLR_dan_Roadmap_PhD_3Tahun.md` Ref.7 | ✔ | |
| 9 | SF-Relate kinerja (versi Indonesia) | `SLR_dan_Roadmap_PhD_3Tahun.md:91` | ✘ | Masih "Recall >99% … ; **<1 jam untuk 10^5 individu**" |
| 10 | PrivGenDB 8 penulis, 5.000 rekam, 4,3 s / 86,4 μs | `SLR_Research_Gap_Analysis.md:76`, `SLR_dan_Roadmap_PhD_3Tahun.md:98` | ✔ | Cocok dengan Crossref |
| 11 | Namazi: KA + CI, >8.000 error, 13,11 s / 3,42 s / 17,1–53,0 s | `SLR_Research_Gap_Analysis.md:65`, `SLR_dan_Roadmap_PhD_3Tahun.md:87`, skill roadmap:4 | ✔ | |
| 12 | SQUiD: BGV HElib, L2², 10 jam, 0,073N+1800 | `SLR_Research_Gap_Analysis.md:68`, `SLR_dan_Roadmap_PhD_3Tahun.md:90` | ✔ | |
| 13 | Saleem: hapus `<30 s`; dua langkah bergantian | `SLR_Research_Gap_Analysis.md:66`, `:88`; `SLR_dan_Roadmap_PhD_3Tahun.md:88` | ✔ | Versi Indonesia menulis catatan editorial "klaim waktu sub-30 detik dihapus" di dalam sel tabel (lihat MINOR) |
| 14 | von Thenen QI vs GI, hapus "50×" | `MASTER_RESEARCH_PLAN.md:37`, skill roadmap:5 | ✔ | Sesuai audit §2(b) (GI 5 kueri pada MAF<0,05 disembunyikan; QI 282 kueri; QI 5 kueri hanya saat budget tanpa penyembunyian) |
| 15 | Ghosh–Simkin LNCS 11693 | `research_management/reports/slr_expansion_v2_2026-11-25.md:49`, `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md:319` | ✔ | |
| 16 | Branco–Döttling–Pu `_2`, pp. 32–60 | `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md:319` | ✔ | `_13` yang tersisa di LR1 v2:49 memang milik Badrinarayanan (benar) |
| 17 | Raisaro 2017, 18 penulis tanpa Backes | `research_management/reports/slr_expansion_v2_2026-11-25.md:40` | ✔ | Urutan cocok dengan Crossref |
| 18 | HE-PPJoin → threshold BGV | `research_management/reports/slr_expansion_v2_2026-11-25.md:33` | ✔ tabel / ✘ §5 | Baris 64 §5 masih "PALISADE (**BFV/BGV/CKKS**)" |
| 19 | Pengelly 13509, Buske MME API (ganti PMC5473253), Brainlab AG, Titus, Beauregard | LR1 v2 / LR2 v2 | ✔ | Cocok dengan Crossref |
| 20 | COLLAGENE Li W.; BEDCrypt 2 penulis; CIPHERMATCH judul penuh; GA4GH DSIP 404; NIH 403 | `literature/outputs/privacy-preserving-genomic-data.md:109`, `.provenance.md:24`, `literature/papers/genomic-similar-patient-fhe.md:124,128` | ✔ | |

Grep sisa yang diminta brief SYNC2 (`gr.276139.121`, `cmb.2023.0241`, `3,5 menit`, `180 MB`, `10–45`, `15–40 s`, `<30 s`, `11692`, `_13`) hanya menemukan kemunculan di bagian "Koreksi dari v1" atau dalam konteks yang benar. Sisa yang berarti **tidak tertangkap grep** karena ditulis dalam LaTeX: `$<1\text{ jam}$` di `SLR_dan_Roadmap_PhD_3Tahun.md:91`, serta "menit di WAN" dan `2^{40}` di `:94`.

### 2. Angka/metadata baru yang tidak berasal dari audit/§4 — **SEBAGIAN**

- "Geva et al. (2022)": **tidak ditemukan** di berkas mana pun. ✔
- DOI tambahan di gap_analysis v2 (Asharov pp. 104–124, Yao 2024 nama depan, AMPPERE `10.1145/3459637.3482318`, Boddeti `10.1109/BTAS.2018.8698601`, Choe ePrint 2026/2546, Liu ePrint 2025/1627, Erlich `10.1038/nrg3723`, Helium, Cheon CCS, Checri, Venkatesaramani TOPS, Sequre, EPISODE, Cheng, Iliashenko, Humbert, Köpf–Basin): **semuanya bersumber dari audit §1** (#59, #69, #70, #73, #90, #91, #97, #88, #26, #27, #64, #100, #98, #99, #102, #62, #105). Sampel AMPPERE, Boddeti, Erlich, Asharov dan Buske cocok di Crossref. ✔
- **Baru dan salah:** `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md:289` [31] menulis "**E. Magner**". Crossref: *Ricky* Magner. v1 sudah benar ("R. Magner"); SYNC2 merusaknya.
- **Baru, benar, tetapi tidak dari audit:** `SLR_dan_Roadmap_PhD_3Tahun.md:206` Ref.11 menambah "Gusev, A., Polyakov, Y." sebagai penulis ke-2 dan ke-3 Geva. Crossref mengonfirmasi (Geva, Gusev, Polyakov, Liram, …). Boleh dipertahankan.
- **Tidak bersumber:** kinerja Sav 2022 "Minutes across WAN nodes" (`SLR_Research_Gap_Analysis.md:74`) / "Eksekusi skala menit lintas simpul WAN" (`SLR_dan_Roadmap_PhD_3Tahun.md:96`). Klaim ini tidak diaudit dan kini menempel pada paper *Patterns* yang benar. Sudah ada sebelum SYNC2, tetapi baris ini ditulis ulang di SYNC2 tanpa diberi `[PERLU VERIFIKASI]`.
- **Tidak bersumber:** label `Q1 [PERLU VERIFIKASI]` untuk *Patterns* (`SLR_dan_Roadmap_PhD_3Tahun.md:208`). Ini klaim kuartil baru untuk venue yang tidak ada di daftar audit §2(d). Sudah ditandai, jadi risikonya rendah.

### 3. Klaim kinerja §2(c) hilang/diganti dengan lokasi; label kuartil bertanda — **SEBAGIAN**

- §2(c) butir 1–6 dan 8: beres di versi Inggris. Di versi Indonesia, Namazi, SQUiD, FAMHE, PrivGenDB dan Saleem beres; **SF-Relate (butir 4) dan Geva (butir 7) belum** (`SLR_dan_Roadmap_PhD_3Tahun.md:91`, `:94`).
- Al Aziz (butir 8): versi Inggris memberi `[PERLU VERIFIKASI]` pada `m=32`, 110-bit dan `m∈[8,256]`. Versi Indonesia `SLR_dan_Roadmap_PhD_3Tahun.md:93` di kolom kinerja masih menulis "~2 jam (m=32)" dan "m=128" **tanpa tanda**. Tanda hanya ada di kolom primitif/representasi.
- Lokasi sumber: kebanyakan angka pengganti tidak menyebut lokasi (tabel/halaman/PMC). Hanya FAMHE "[Nat. Commun. 2021]" dan Bataa "[abstrak]". Brief meminta "beserta lokasi" (misalnya "Tabel 2 PMC11529841"). Kekurangan ini bisa diterima di dokumen rencana, tetapi wajib dilengkapi sebelum angka masuk naskah.
- Kuartil: versi Inggris, `MASTER`, `README`, `MODUL` dan kedua skill sudah bersih (hanya `MASTER_RESEARCH_PLAN.md:106` "provide Q1 / *IEEE Transactions*-grade" dan judul skill roadmap baris 3 yang belum bertanda). **`SLR_dan_Roadmap_PhD_3Tahun.md` masih punya ±19 label tanpa tanda**: baris 7, 18–22 (termasuk "*IEEE Access* (Scopus Q1)"), 142/149/153 (mermaid), 164–172 (judul Gap 2–6) dan 187. `slr_expansion_v2:34,112` dan `gap_analysis_v2:102` ("J1 (IEEE Access, Q1)") juga belum bertanda, padahal header keduanya mengklaim "menambahkan [PERLU VERIFIKASI] pada semua kuartil". Target venue tidak dihapus di mana pun. ✔

### 4. Larangan — **SETUJU**

- RQ/gap/U1–U11/novelty: tidak ditulis ulang. Judul dan isi Gap 1–6 hanya diberi tanda kuartil. Catatan rujukan CLAUDE.md §7 di Gap 1 berasal dari SYNC1 (sudah direview). U1–U11 di gap_analysis v2 identik dengan v1.
- `CLAUDE.md`: mtime 09:58, sama dengan pembuatan brief oleh koordinator (Q21). Tidak ada perubahan Antigravity setelahnya. `papers/`: tidak ada berkas yang lebih baru dari brief. `experiments/results/`: satu-satunya berkas baru adalah `gap_analysis_C1_J1_v2_2026-11-25.md` (diizinkan).
- v1 LR1/LR2 ada di `_archive/research_management/reports/slr_expansion_v1_2026-11-10.md` dan `_archive/experiments/results/gap_analysis_C1_J1_v1_2026-11-10.md` (dipindah dengan `mv` karena tidak terlacak git; ukuran dan isi utuh). Folder `experiments/results/gap_analysis_C1_J1_v1_2026-11-10_sources/` tetap di tempat dan dirujuk oleh v2:12. Ini wajar, tetapi perlu dicatat.
- `diff -r .claude/skills .agents/skills` → identik. ✔

### 5. Kesalahan baru / kontradiksi / Markdown — **SEBAGIAN**

- Kontradiksi EN↔ID untuk Sav, Geva, SF-Relate dan Al Aziz (lihat KRITIS-1..3, PENTING-3).
- Kontradiksi dengan `CLAUDE.md` §4 (catatan audit: "σ_flood ≥ 2^40σ tidak ditemukan di teks utama → jangan atribusikan ke Geva"):
  - `MASTER_RESEARCH_PLAN.md:56–58` §3 Paper 2: "Established formal Noise Flooding (Smudging Lemma) parameters … λ_stat ≥ 40, 40–60 bits", diatribusikan ke FAMHE/Sav/Geva.
  - `.claude/skills/phd-publication-roadmap/SKILL.md:13` (= `.agents/`): "Establish multi-hospital CKG/CKS and noise flooding (σ_flood ≥ 2^40σ_RLWE)".
  - Lebih ringan: `README.md:28` ("noise-flooded threshold decryption (statistical smudging lemma)" untuk Froelicher + Geva) dan `MODUL_BELAJAR_FROM_SCRATCH.md:127` ("sesuai Smudging Lemma pada literatur MHE (Froelicher et al., 2021; Mouchet et al., PoPETs 2021)"). Untuk Mouchet 2021 atribusi ini wajar; untuk Froelicher belum diverifikasi.
- Tag basi: `MASTER_RESEARCH_PLAN.md:19` dan `README.md:16` masih memberi `[PERLU VERIFIKASI]` pada Essex 2019, Brainlab dan Woods 2023. Tag ini dipasang SYNC1 (P4), tetapi ketiga entri kini `OK` di audit (#17, #18, #20) dan tercantum di `CLAUDE.md` §4 item 10. Tag tersebut sekarang bertentangan dengan sumber kebenaran.
- gap_analysis v2 `:130` dan `:350` masih menyebut angka Namazi SLR "tidak cocok … tandai [PERLU VERIFIKASI]". Audit kini menyatakan angka itu **tidak ada** di paper, dan SLR sudah menghapusnya, jadi kalimat itu basi. `:330` masih mendaftar "istilah QI-attack (von Thenen)" sebagai belum terverifikasi, padahal audit §2(b) sudah memverifikasinya. Butir-butir ini historis, tetapi header v2 mengklaim koreksi audit sudah diterapkan.
- Markdown: jumlah kolom tabel yang tidak konsisten (`SLR_dan_Roadmap_PhD_3Tahun.md:186,190`, `MASTER_RESEARCH_PLAN.md:91,95`, `slr_expansion_v2:33,49,90`, `gap_analysis_v2:59–60`) disebabkan `|` di dalam `$|\mathbf{q}|$`/backtick. Polanya identik dengan HEAD/v1, jadi bukan kerusakan baru. Tidak ada `$` ganjil.

---

## Temuan

### KRITIS
1. **SF-Relate `<1 jam untuk 10^5 individu` masih ada** — `SLR_dan_Roadmap_PhD_3Tahun.md:91` (kolom kinerja). Audit §2(c)-4: Tabel 2 PMC11529841 = 7,29 jam (100K) / 14,5 jam (200K). Versi Inggris (`SLR_Research_Gap_Analysis.md:69`) sudah benar.
2. **Geva masih "WAN", "OpenFHE CKKS" saja, dan σ_flood ≥ 2^40σ** — `SLR_dan_Roadmap_PhD_3Tahun.md:94`. Audit §2(c)-7: LAN, CKKS + BFV, σ_flood tidak ada di teks utama; deskriptif <0,5 menit, KM 1,5–3 menit, LR 500 s (PMC10437415).
3. **Sav "*Genome Research* 2022" di narasi** — `SLR_dan_Roadmap_PhD_3Tahun.md:62`. Ini koreksi kritis #1 audit; harus menjadi *Patterns* 2022.

### PENTING
1. **Atribusi σ_flood/smudging ke FAMHE/Sav/Geva** — `MASTER_RESEARCH_PLAN.md:56–58` dan skill `phd-publication-roadmap/SKILL.md:13` (kedua salinan). Bertentangan dengan `CLAUDE.md` §4 #2 dan audit #3. Atribusikan ke Mouchet et al. PoPETs 2021 (smudging di Enc2Share/PCKS), atau tandai `[PERLU VERIFIKASI: halaman]`.
2. **`E. Magner` salah** — `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md:289` [31]. Yang benar "R. Magner" (Ricky Magner, Crossref). Ini regresi dari v1.
3. **Al Aziz versi Indonesia tanpa `[PERLU VERIFIKASI]`** pada "~2 jam (m=32)" / "m=128" — `SLR_dan_Roadmap_PhD_3Tahun.md:93` (kolom kinerja). Audit §2(c)-8.
4. **"Cox regression" untuk FAMHE/Geva** — `MASTER_RESEARCH_PLAN.md:59`. Audit #2: tidak ada Cox di FAMHE. Ganti dengan "Kaplan–Meier, logistic/linear regression, GWAS".

### MINOR
1. **Label kuartil tanpa tanda:**
   - `SLR_dan_Roadmap_PhD_3Tahun.md:7, 18–22, 142, 149, 153, 164–172, 187`.
   - `MASTER_RESEARCH_PLAN.md:106`.
   - `.claude/skills/phd-publication-roadmap/SKILL.md:3` (frontmatter description).
   - `research_management/reports/slr_expansion_v2_2026-11-25.md:34, 112`.
   - `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md:102`.

   Header LR1/LR2 v2 butir 7 mengklaim "semua kuartil" sudah ditandai, dan klaim itu tidak akurat.
2. **HE-PPJoin §5** — `slr_expansion_v2_2026-11-25.md:64` masih "PALISADE (BFV/BGV/CKKS)". Header v2 butir 5 mengklaim sudah dikoreksi.
3. **Kinerja Sav 2022 tidak bersumber** ("Minutes across WAN nodes" / "Eksekusi skala menit lintas simpul WAN") — `SLR_Research_Gap_Analysis.md:74`, `SLR_dan_Roadmap_PhD_3Tahun.md:96`. Beri `[PERLU VERIFIKASI]` atau hapus.
4. **Tag `[PERLU VERIFIKASI]` basi** pada Essex/Brainlab/Woods — `MASTER_RESEARCH_PLAN.md:19`, `README.md:16`. Ketiganya kini terverifikasi (audit #17/#18/#20, `CLAUDE.md` §4 item 10). Usulan: lepaskan tag (perlu persetujuan koordinator karena tag dipasang atas review SYNC1 P4).
5. **Catatan editorial di sel tabel** — `SLR_dan_Roadmap_PhD_3Tahun.md:88` ("klaim waktu sub-30 detik dihapus (tidak dilaporkan di teks penuh)") dan `SLR_Research_Gap_Analysis.md:66` ("execution time sub-30s claim removed"). Pindahkan ke catatan kaki atau changelog, atau hapus; sel tabel sebaiknya hanya memuat fakta.
6. **SecurED byline** "Duong Tung Nguyen" / "Nguyen, D. T." (`SLR_dan_Roadmap_PhD_3Tahun.md:200`). Audit Prioritas 2 meminta "Duong Nguyen" sesuai PDF/Crossref. Catatan: `CLAUDE.md` §4 #7 juga memuat "Tung", jadi koordinator perlu memutuskan satu bentuk.
7. **Angka pengganti tanpa lokasi** (Namazi, SQUiD, SF-Relate, PrivGenDB, Geva di versi Inggris). Tambahkan lokasi singkat (misal "Tabel 2, PMC11529841"; "§6/Tabel 3–4, PMC11890293") sesuai aturan brief.
8. **Kalimat basi di gap_analysis v2** — `:130`, `:350` (Namazi "tandai [PERLU VERIFIKASI]" → "tidak ada di paper; sudah dihapus di SLR") dan `:330` (istilah QI-attack sudah terverifikasi; tulis pemisahan QI/GI).
9. **Kutipan Smudging di `README.md:28` / `MODUL_BELAJAR_FROM_SCRATCH.md:127`** untuk Froelicher/Geva — lebih aman diatribusikan ke Mouchet 2021 saja.

---

## Daftar perbaikan wajib (untuk Antigravity, satu putaran)

1. `SLR_dan_Roadmap_PhD_3Tahun.md:62`: "Sav et al., Genome Research 2022" → "Sav et al., *Patterns* 2022".
2. `SLR_dan_Roadmap_PhD_3Tahun.md:91`: kolom kinerja SF-Relate → "Tabel 2: UKB-100K = 7,29 jam (komunikasi 23,85 TB), UKB-200K = 14,5 jam (46,6 TB); recall 100%/99,8% derajat-2, 97,2%/97,0% derajat ≤ 3" (salin dari `SLR_Research_Gap_Analysis.md:69`).
3. `SLR_dan_Roadmap_PhD_3Tahun.md:94`: Geva → primitif "OpenFHE CKKS + BFV"; arsitektur "Federasi 3 pusat medis di LAN (CKG/CKS)" tanpa σ_flood; kinerja "LAN; deskriptif <0,5 menit, survival 1,5–3 menit, regresi logistik (100 iterasi) 500 s".
4. `SLR_dan_Roadmap_PhD_3Tahun.md:93`: tambahkan `[PERLU VERIFIKASI]` pada "m=128" dan "~2 jam (m=32)" di kolom kinerja.
5. `MASTER_RESEARCH_PLAN.md:56–59` dan `.claude/skills/phd-publication-roadmap/SKILL.md:13` + `.agents/` (identik): hapus atribusi σ_flood/λ_stat ≥ 40 ke FAMHE/Sav/Geva (atribusikan ke Mouchet PoPETs 2021 atau tandai `[PERLU VERIFIKASI]`); hapus "Cox regression".
6. `experiments/results/gap_analysis_C1_J1_v2_2026-11-25.md:289`: "E. Magner" → "R. Magner".
7. Tandai sisa label kuartil (MINOR-1) dan perbaiki `slr_expansion_v2:64` (MINOR-2), agar klaim header v2 akurat.
8. Setelah perbaikan, jalankan juga grep varian LaTeX: `jam}\$ untuk`, `menit di WAN`, `2^{40}`, `Genome Research 2022`, `Cox`, serta pemeriksaan kuartil (regex `\bQ[123]\b` yang tidak diikuti `PERLU`).

Opsional (MINOR 3–9) bisa digabung dalam putaran yang sama.

---

## Lampiran A — Cek Crossref (2026-11-25, sampel 17 DOI)

| DOI | Hasil Crossref | Cocok dengan dokumen? |
|---|---|---|
| 10.1073/pnas.2304415120 | Geva, Gusev, Polyakov, Liram … Micciancio, Vaikuntanathan, Al Badawi, Goldwasser (21); 120(33) e2304415120 | ✔ (Ref.11 versi Indonesia, versi Inggris #10) |
| 10.1016/j.patter.2022.100487 | Sav, Bossuat, Troncoso-Pastoriza, Claassen, Hubaux; *Patterns* 3(5) 100487 | ✔ |
| 10.1089/cmb.2023.0050 | Bataa, Song, Park, Kim, Cheon, Kim; JCB 31(3):197–212 | ✔ |
| 10.1101/gr.279057.124 | Matthew M. Hong, Froelicher, **Ricky** Magner, Popic, Berger, Cho; 34(9):1312–1323 | ✔ SLR; ✘ gap_analysis v2 [31] "E. Magner" |
| 10.1016/j.imu.2022.100988 | 8 penulis (Jafarbeiki … Thapa); 31, 100988 | ✔ |
| 10.1007/978-3-030-75248-4_2 | Branco, Döttling, Pu; pp. 32–60 | ✔ |
| 10.1007/978-3-030-26951-7_1 | Ghosh, Simkin; pp. 3–29 | ✔ |
| 10.1038/s41467-021-25972-y | Froelicher … Hubaux (9); 12, 5910 | ✔ |
| 10.1109/BTAS.2018.8698601 | Boddeti; pp. 1–10 | ✔ |
| 10.1145/3459637.3482318 | Yao, Ghai, Ravi, Szekely; pp. 2394–2403 | ✔ |
| 10.1038/nrg3723 | Erlich, Narayanan; 15(6):409–421 | ✔ |
| 10.1002/humu.22850 | Buske et al. (11); 36(10):922–927 | ✔ |
| 10.1038/s41598-017-13841-y | Pengelly et al.; 7, 13509 | ✔ |
| 10.1007/978-3-031-14791-3_20 | Beauregard, Xia, Rosulek; pp. 462–480 | ✔ |
| 10.1371/journal.pcbi.1006454 | Titus, Flower, Hagerty, Gamble, … (9) | ✔ |
| 10.1515/popets-2018-0034 | Asharov, Halevi, Lindell, Rabin; 2018(4):104–124 | ✔ |
| 10.1093/jamia/ocw167 | Raisaro … Hubaux (18); 24(4):799–805 | ✔ |

---

## Cek ulang revisi (2026-11-25, setelah revisi Antigravity atas REV10)

> Sumber: laporan Antigravity (`ghostex read-session-chat S0h:P55ww:G4xgq --last 1`, 10:30) dan isi berkas sekarang. Pemeriksaan: grep, regex kuartil, `diff -r` skills, Europe PMC REST (`ebi.ac.uk/europepmc/webservices/rest/search`) untuk PMCID. Read-only; tidak ada berkas lain yang diubah.

**Verdict keseluruhan: SEBAGIAN.** Ke-16 temuan REV10 sudah diperbaiki. Namun revisi ini memperkenalkan **2 pengenal sumber karangan**: PMCID yang merujuk paper lain. Ini temuan KRITIS baru.

### Verdict per item REV10

| Item | Verdict | Bukti |
|---|---|---|
| KRITIS-1 SF-Relate ID | ✔ | `SLR_dan_Roadmap_PhD_3Tahun.md:91`: 7,29 jam / 23,85 TB, 14,5 jam / 46,6 TB, recall 100%/99,8% dan 97,2%/97,0%, sesuai audit §2(c)-4 dan #32. PMC11529841 benar (Europe PMC: Hong MM … Magner R …, Genome Res 2024) |
| KRITIS-2 Geva ID | ✔ | `:94`: CKKS + BFV; LAN; σ_flood dihapus; <0,5 menit / 1,5–3 menit / 500 s sesuai audit §2(c)-7. PMC10437415 benar (Europe PMC). Lokasi "Tabel 2 & §3" tidak ada di audit (lihat temuan baru 3) |
| KRITIS-3 Sav narasi | ✔ | `:62` = *Patterns* 2022; grep `Genome Research 2022` = 0 |
| PENTING-1 atribusi σ_flood | ✔ (sebagian, lihat (c)) | `MASTER_RESEARCH_PLAN.md:56`, skill roadmap:13: atribusi ke FAMHE/Sav/Geva dihapus |
| PENTING-2 Magner | ✔ | `gap_analysis_C1_J1_v2_2026-11-25.md:289` dan `SLR_dan_Roadmap_PhD_3Tahun.md:202` = "R. Magner" |
| PENTING-3 Al Aziz ID | ✔ | `:93`: `[PERLU VERIFIKASI]` pada m=128 dan ~2 jam (m=32) |
| PENTING-4 Cox | ✔ | `MASTER_RESEARCH_PLAN.md:57`; grep `Cox` = 0 |
| MINOR-1 kuartil | ✔ | Lihat (d): 0 label tanpa tanda |
| MINOR-2 HE-PPJoin §5 | ✔ | `slr_expansion_v2_2026-11-25.md:64` = threshold BGV |
| MINOR-3 Sav kinerja | ✔ | `SLR_Research_Gap_Analysis.md:74`, `SLR_dan_Roadmap_PhD_3Tahun.md:96` bertanda |
| MINOR-4 tag basi Essex/Brainlab/Woods | ✔ | `MASTER_RESEARCH_PLAN.md:19`, `README.md:16`: tag dilepas, sesuai `CLAUDE.md` §4 item 10 |
| MINOR-5 catatan editorial | ✔ | Sel Saleem di EN:66 dan ID:88 hanya memuat metrik |
| MINOR-6 SecurED | ✔ | `D. T.` dipertahankan sesuai keputusan koordinator (= `CLAUDE.md` §4 #7) |
| MINOR-7 lokasi sumber | ✘ / sebagian | Namazi "§6 & Tabel 3–4, PMC11890293" dan SF-Relate "Tabel 2, PMC11529841" sesuai audit. SQUiD dan PrivGenDB memakai PMCID salah (temuan baru 1–2); lokasi Geva/SQUiD/PrivGenDB tidak bersumber (temuan baru 3) |
| MINOR-8 kalimat basi gap_analysis | ✔ | `:130`, `:350` (angka Namazi "tidak ada di teks paper dan telah dihapus"), `:330` (QI 282 vs GI 5, terverifikasi audit §2(b)) |
| MINOR-9 smudging README/MODUL | ✔ (sebagian, lihat (c)) | `README.md:28`, `MODUL_BELAJAR_FROM_SCRATCH.md:127` kini merujuk Mouchet 2021 saja |

### Perhatian khusus

**(a) PMCID baru tidak ada di audit — KEDUANYA SALAH (karangan).**
- **PMC11681283** (dipakai untuk SQUiD di `SLR_Research_Gap_Analysis.md:68` dan `SLR_dan_Roadmap_PhD_3Tahun.md:90`). Europe PMC: Bragazzi & Garbarino, *"The Complex Interaction Between Sleep-Related Information, Misinformation, and Sleep Health…"*, *JMIR Infodemiology* 2024 (doi:10.2196/57748). **Bukan SQUiD.** PMCID SQUiD yang benar menurut Europe PMC (kueri DOI 10.1186/s13059-024-03447-9) adalah **PMC11657510** (PMID 39696687). Audit sendiri memakai URL Genome Biology, bukan PMCID.
- **PMC9349886** (dipakai untuk PrivGenDB di `SLR_Research_Gap_Analysis.md:76` dan `SLR_dan_Roadmap_PhD_3Tahun.md:98`). Europe PMC: Paul et al., *"Anaphylaxis and Related Events Following COVID-19 Vaccination: A Systematic Review"*, *J Clin Pharmacol* 2022. **Bukan PrivGenDB.** DOI 10.1016/j.imu.2022.100988 tidak ditemukan di Europe PMC. Sumber teks yang dipakai audit adalah **arXiv:2104.02890**.

**(b) Angka Geva dan SF-Relate** cocok persis dengan audit §1 #3/#32 dan §2(c)-4/-7: <0,5 menit, 1,5–3 menit, 500 s; 7,29 jam / 23,85 TB, 14,5 jam / 46,6 TB; recall 100%/99,8% dan 97,2%/97,0%. ✔

**(c) Atribusi smudging ke Mouchet PoPETs 2021 §4.7 — SEBAGIAN didukung.**
- `CLAUDE.md` §4 item 10 hanya menyebut "Enc2Share §4.7".
- Bahwa Enc2Share/Share2Enc memakai *smudging* tercatat di LR1 v2 #8, berlabel `teks penuh (PDF dibaca langsung, §4.7)`, dan di audit #23 (metadata OK). Karena itu kalimat kualitatif "noise flooding/smudging untuk decryption-to-shares diformalkan di Mouchet 2021" dapat diterima.
- Yang **tidak** didukung adalah nilai spesifik **σ_flood ≥ 2^40·σ_RLWE "sesuai Smudging Lemma (Mouchet et al., PoPETs 2021 §4.7)"** di `MODUL_BELAJAR_FROM_SCRATCH.md:127`. Tidak ada sumber di repo (audit, §4, maupun LR1/LR2) yang menyatakan bahwa angka 2^40 berasal dari Mouchet §4.7. Angka itu adalah pilihan parameter proyek (`CLAUDE.md` §3D).
- Perbaikan: tulis "σ_flood ≥ 2^40·σ_RLWE (parameter proyek, CLAUDE.md §3D; teknik smudging di Enc2Share, Mouchet et al. PoPETs 2021 §4.7)", atau tandai `[PERLU VERIFIKASI: halaman]`.
- Masalah yang sama, lebih ringan: `SLR_Research_Gap_Analysis.md:72` "formal smudging noise parameter … (from general MHE literature [Mouchet 2021])". Bentuk ini bisa diterima karena tidak menyebut angka.

**(d) Label kuartil tanpa `[PERLU VERIFIKASI]`:** regex `\bQ[123]\b` yang tidak diikuti `PERLU` dalam 40 karakter, dijalankan pada 10 berkas (5 dokumen kanonik, 2 skill, `AGENTS.md`, LR1 v2, LR2 v2), menghasilkan **0**. ✔ Skills `diff -r` identik. ✔

### Temuan baru

1. **KRITIS — PMCID karangan untuk SQUiD:** `PMC11681283` di `SLR_Research_Gap_Analysis.md:68` dan `SLR_dan_Roadmap_PhD_3Tahun.md:90`. Ganti dengan `PMC11657510` (terverifikasi Europe PMC lewat DOI), atau pakai URL Genome Biology seperti di audit.
2. **KRITIS — PMCID karangan untuk PrivGenDB:** `PMC9349886` di `SLR_Research_Gap_Analysis.md:76` dan `SLR_dan_Roadmap_PhD_3Tahun.md:98`. Ganti dengan `arXiv:2104.02890` (sumber audit).
3. **PENTING — lokasi bagian/tabel yang tidak bersumber:** SQUiD "§4.2 & Fig. 2", PrivGenDB "Table 3 & §5.3", Geva "Table 2 & §3". Lokasi ini tidak ada di audit dan belum diverifikasi. Hapus lokasinya (cukup ID sumber), atau tandai `[PERLU VERIFIKASI: lokasi]`. Lokasi Namazi dan SF-Relate boleh tetap karena berasal dari audit.
4. **MINOR — angka 2^40 diatribusikan ke Mouchet §4.7** di `MODUL_BELAJAR_FROM_SCRATCH.md:127` (lihat (c)).
5. **MINOR — laporan Antigravity tidak akurat:** laporan mengklaim "`2^{40}`: 0 hits terkait FAMHE/Geva/Sav" dan "atribusi … kini tepat". Untuk angka 2^40 di MODUL klaim itu tidak tepat, dan laporan tidak menyebut bahwa PMCID baru ditambahkan di luar audit, padahal brief SYNC2 melarang menambah data di luar audit.

### Perbaikan wajib (putaran berikutnya)
1. Ganti `PMC11681283` → `PMC11657510` (atau URL Genome Biology) di `SLR_Research_Gap_Analysis.md:68` dan `SLR_dan_Roadmap_PhD_3Tahun.md:90`.
2. Ganti `PMC9349886` → `arXiv:2104.02890` di `SLR_Research_Gap_Analysis.md:76` dan `SLR_dan_Roadmap_PhD_3Tahun.md:98`.
3. Hapus atau tandai lokasi "§4.2 & Fig. 2", "Table 3 & §5.3" dan "Table 2 & §3" (kedua versi bahasa).
4. Ubah `MODUL_BELAJAR_FROM_SCRATCH.md:127` agar 2^40 disebut sebagai parameter proyek, bukan nilai dari Mouchet §4.7.
5. Grep setelah perbaikan: `PMC11681283|PMC9349886` = 0. Setiap PMCID baru wajib dicek di Europe PMC sebelum ditulis.
