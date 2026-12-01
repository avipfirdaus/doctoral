# Review SYNC3: koreksi kanonik tentang PRISM (karya Antigravity G4xgq)

> **Reviewer:** Claude (thread "Review PRISM paper dan kode"), read-only. Saya bukan penulis edit SYNC3. Saya penulis catatan sumbernya (`literature/notes/review_PRISM_Akkaya2025_v2_2026-11-25.md` §7.5).
> **Tanggal:** 2026-11-25. **Brief yang direview:** `research_management/task_specs/SYNC3_PRISM_canonical_fixes.md`. **Laporan penulis:** `ghostex read-session-chat S0h:P55ww:G4xgq --last 1`.
> **Acuan:** `CLAUDE.md:55` (Tier 3, coretan "Following PRISM" + catatan) dan `CLAUDE.md:93` (catatan kode di bawah §4 #1). Fakta PRISM dari teks PMC12512125 dan kode `mdppml/PRISM` commit `f67470a`, yang saya baca untuk LIT1.
> **Berkas yang diperiksa:** `MASTER_RESEARCH_PLAN.md` (3, 48, 111), `SLR_Research_Gap_Analysis.md` (4, 38, 63), `SLR_dan_Roadmap_PhD_3Tahun.md` (4, 61, 62, 85), `README.md` (3, 25), `.claude/skills/phd-publication-roadmap/SKILL.md` = `.agents/skills/phd-publication-roadmap/SKILL.md` (8, 12). Tidak ada berkas yang saya ubah selain berkas review ini.

## Verdict: **TERIMA**

- **Tidak ada perbaikan wajib.**
- Keempat koreksi benar menurut paper dan kode.
- Tidak ada angka, DOI, atau sitasi baru tanpa sumber.
- Sisa "TFHE" hanya dalam konteks Torus FHE atau catatan sinkronisasi.
- Skill identik, Markdown utuh, RQ/gap/novelty tidak tersentuh.
- Ada 2 catatan minor opsional dan 2 masalah **lama** (sudah ada sebelum SYNC3, di luar cakupan brief) yang sebaiknya ditangani terpisah.

---

## 1. Keempat koreksi vs fakta paper/kode

| # | Koreksi | Lokasi | Teks sekarang (ringkas) | Fakta sumber | Status |
|---|---|---|---|---|---|
| 1 | Hapus "Following PRISM" untuk spike-in ClinVar | `MASTER:111` | Atribusi dihapus; ditambah "(note: PRISM does not perform ClinVar spike-in; ClinVar in PRISM is only an incidental findings filter §5.4.3—this spike-in evaluation design is our own)" | Paper menyebut ClinVar hanya di §5.4.3 (penyaringan temuan insidental pasca-dekripsi). Data PRISM = eksom 6 pasien + data acak (§6.1; `saveData.h:135-207`) | ✓ benar; konsisten dengan `CLAUDE.md:55` |
| 2 | Hapus klaim singkatan "TFHE" untuk PRISM | `MASTER:48`, `SLR-EN:38`, `SLR-ID:61` | Kalimat "(abbreviated as 'TFHE' …)" dan catatan "PRISM uses the acronym 'TFHE'" dihapus; penjelasan Torus FHE tetap | "TFHE" tidak ada di teks HTML (pencarian LIT1) maupun di 4 gambar (REV11) | ✓ benar |
| 3 | Deskripsi ADD-IN: de novo vs resesif/dominan | `MASTER:48` | "recessive/dominant sums genotype matching indicators per digit, whereas summing variant values for affected samples and 1 − val for unaffected samples applies specifically to *de novo* filtering" | Algoritma 2 (indikator (v−q)(q−v)+1 dijumlah; `recessive_dominant_add-in.cpp:31-41`) vs Algoritma 4 (nilai affected + (1 − nilai) unaffected; `denovo_add-in.cpp:34-59`) | ✓ benar (lihat §2 soal "per digit") |
| 4 | Catatan N-of-N + keluaran plaintext | `MASTER:48`, `SLR-EN:63`, `SLR-ID:62`, `SLR-ID:85`, `README:25`, `SKILL:12` | "public code [commit `f67470a`] implements N-of-N additive keys … plaintext output to researcher". MASTER menambahkan "Akkaya et al. describe a t-of-n threshold setting … all parties participate in decryption … see CLAUDE.md §4 #1" | Paper §5.1–5.2 (t-out-of-n; peneliti menggabungkan *partial decryption* menjadi plaintext). Kode: rantai `MultipartyKeyGen` (`saveData.h:352-355`), dekripsi Lead/Main/Fusion dengan semua `numberOfParties` (`recessive_dominant_mul-in.cpp:204-208`) | ✓ benar; tidak menyebut PRISM "single-key" |

Catatan N-of-N ditempatkan di semua tempat PRISM disebut sebagai Threshold BFV/FHE + DKG: MASTER §3, kedua SLR (§1(a) MHE di SLR-ID dan tabel SOTA keduanya), README, dan skill. SLR-EN §1(a) MHE (baris 39) tidak menyebut PRISM, jadi memang tidak perlu catatan. MODUL, AGENTS.md, dan `.agents/rules/project-context.md` tidak menyebut PRISM (grep = 0), jadi tidak perlu diubah.

## 2. Klaim baru tanpa sumber dan kalimat yang melampaui sumber

- **Angka/DOI/PMCID baru:** tidak ada. Hanya muncul commit `f67470a` dan "§5.4.3", keduanya ada di catatan v2 dan `CLAUDE.md:55, 93`.
- **"per digit" (MASTER:48): didukung sumber, tidak melampaui.**
  - Tabel 1 paper mengodekan tiap genotipe sebagai 2 digit (00/01/10).
  - Algoritma 2 baris 8 menggabungkan "first and second allelic values".
  - Kode mengenkripsi tiap digit sebagai ciphertext terpisah (`saveData.h:212-237`) dan menghitung indikator per ciphertext digit (`recessive_dominant_add-in.cpp:28-37`).
  - Istilah "digit" adalah istilah catatan v2 kita; paper memakai "allelic values". Lihat saran minor m-1.
- **"all parties participate in decryption"** (MASTER:48): sesuai kode (`numberOfParties` = semua kunci). Ini fakta tentang kode, bukan tentang paper, dan sudah ditulis demikian.
- **"this spike-in evaluation design is our own"** (MASTER:111): pernyataan tentang desain kita sendiri, sejalan dengan `CLAUDE.md:55`.

## 3. Sisa "TFHE" dan ketepatan ADD-IN

Hasil `grep -n TFHE` pada berkas kanonik + skill + AGENTS/rules:

| Lokasi | Konteks | Status |
|---|---|---|
| `SLR-EN:4`, `SLR-ID:4`, `MASTER:3` | Catatan sinkronisasi SYNC3 ("penghapusan klaim singkatan TFHE") | ✓ konteks koreksi |
| `SLR-EN:31, 34, 38, 71` | Diagram taksonomi, judul §1(a), Torus FHE (Al Aziz 2024), baris tabel Al Aziz | ✓ Torus FHE |
| `SLR-ID:32, 40, 57, 61, 93` | Diagram mermaid, judul §1(a), Torus FHE, tabel Al Aziz | ✓ Torus FHE |
| `CLAUDE.md:93` | Catatan koordinator ("paper tidak menyingkat … sebagai 'TFHE'") | ✓ konteks koreksi (tidak diubah SYNC3) |

Klaim "PRISM menyingkat Threshold FHE sebagai TFHE" sudah tidak ada. ADD-IN dibedakan dengan tepat di satu-satunya tempat yang sebelumnya salah (`MASTER:48`). `grep "1-\text{val}|1 − val"` hanya menemukan `MASTER:48`, dan di sana sudah dikualifikasi sebagai de novo. "Following PRISM" (tanpa membedakan huruf besar, termasuk "per/as in/like PRISM") = 0 temuan.

## 4. Skill, Markdown/LaTeX, RQ/gap/novelty

- **Skill:** `diff -r .claude/skills .agents/skills` → identik (exit 0).
- **Markdown/LaTeX pada baris yang diubah** (skrip cek di scratchpad):
  - Jumlah `$`, `**`, dan backtick genap di setiap baris.
  - Baris tabel `SLR-EN:63` dan `SLR-ID:85` punya 10 pipa, sama dengan baris header.
  - Jumlah blok kode berpagar genap di setiap berkas (0 atau 4).
  - `$N$-of-$N$` di MASTER/README/skill valid sebagai LaTeX inline; di sel tabel SLR ditulis polos "N-of-N" (aman).
- **RQ/gap/novelty:** tidak ada baris yang diubah di MASTER §1 "Claimed Novelty" (baris 18), §3 G1–G6 (baris 70 dst.), §4 RQ1–RQ3 (baris 82 dst.), SLR-EN §4 (baris 116 dst.), maupun SLR-ID Bagian 4 (baris 160 dst.).
  - Nomor baris `MASTER:46-49, 111, 165` sama dengan grep saya sebelum SYNC3, jadi tidak ada baris yang disisipkan atau dihapus di atasnya.
  - *mtime* hanya berubah pada 6 berkas yang dilaporkan (15:30–15:31). MODUL, skill `fhe-genomic-protocol`, dan `project-context.md` tetap pada waktu sebelumnya.
  - **Batas verifikasi:** saya tidak punya salinan byte pra-edit (berkas sudah berbeda dari HEAD sebelum SYNC3, dan edit dilakukan lewat skrip Python). Bukti "tidak ada perubahan lain" bersifat tidak langsung: posisi baris, *mtime*, dan pembacaan baris-baris kunci.

## 5. Saran minor (opsional; tidak memblokir)

- **m-1 (`MASTER:48`):** agar terlacak ke istilah paper, "per digit" bisa ditulis "per sample and per digit of the 2-digit genotype code (paper Table 1; 'allelic values')".
- **m-2 (`MASTER:111`):** "§5.4.3" bisa dibaca sebagai bagian dokumen kita. Usul ditulis "PRISM §5.4.3".

## 6. Masalah lama di luar cakupan SYNC3 (bukan kesalahan G4xgq; usul ditangani di sinkronisasi berikutnya, perlu persetujuan @avip)

- **L-1 (`SLR-EN:63`, `SLR-ID:85`, kolom Performance):** "17×–22× speedup via ADD-IN; filters millions of variants in seconds (trio 6.4M recessive = 1.83 min)" mencampur dua hal.
  - Angka trio 1,831/1,827 menit adalah **MUL-IN** pada data nyata (paper Tabel 2), bukan ADD-IN, dan bukan "seconds".
  - Contoh "detik" yang tepat dari paper §7: ADD-IN 1,6 juta varian / 128 sampel = 15 s; de novo 6,4 juta / 16 sampel = 1,5 s.
  - Usul: "17×–22× speedup of ADD-IN over MUL-IN (§7: 15 s vs 4 min 14 s at 1.6M/128); real trio recessive with MUL-IN = 1.83 min (Table 2)".
- **L-2 (`CLAUDE.md:92`, `MASTER:49`, `README:26`, kedua SLR baris PRISM; `SKILL:12` hanya menulis "locus-by-locus Mendelian inheritance filtering", jadi aman):** "checking whether the exact same single variant locus is shared across affected individuals and absent in unaffected controls" hanya tepat untuk **de novo**.
  - Filter resesif/dominan mencocokkan **pola genotipe yang diharapkan per anggota keluarga** pada setiap lokus. Contoh: ibu dan ayah heterozigot, anak homozigot (paper §3.1, §4.3; catatan v2 §3.2).
  - Usul: "locus-by-locus filtering against an expected per-member genotype pattern (recessive/dominant) or affected-present/unaffected-absent rule (de novo)".
  - Karena menyentuh `CLAUDE.md` §4 #1, perubahan ini perlu keputusan @avip/koordinator.

---
*Cara verifikasi: membaca semua baris yang diubah; grep `Following PRISM` (tanpa membedakan huruf besar, beberapa varian), `TFHE`, `1-\text{val}|1 − val`, dan `PRISM` pada berkas kanonik, skill, AGENTS.md, dan `.agents/rules/project-context.md`; `diff -r` skill; skrip cek pasangan `$`/`**`/backtick dan jumlah pipa tabel; pembandingan dengan fakta paper/kode dari LIT1.*

---

## Cek ulang L-1/L-2 (+ m-1, m-2), 2026-11-25

> Read-only. Yang diperiksa: laporan G4xgq (`ghostex read-session-chat S0h:P55ww:G4xgq --last 1`, 15:37) dan baris `SLR-EN:63`, `SLR-ID:85`, `MASTER:48, 49, 111`, `README:26`, dengan acuan `CLAUDE.md:92`.

### Verdict: **TERIMA** (tidak ada perbaikan wajib)

| Butir | Lokasi | Isi sekarang | Cek terhadap paper/catatan v2 | Status |
|---|---|---|---|---|
| **L-1** | `SLR-EN:63`, `SLR-ID:85` (kolom kinerja) | "17×–22× speedup of ADD-IN over MUL-IN (§7: 15 s vs 4 min 14 s at 1.6M/128); real trio recessive with MUL-IN = 1.83 min (Table 2)" (versi ID setara) | PRISM §7: 1,6 juta varian / 128 sampel, ADD-IN 15 s vs MUL-IN 4 min 14 s (resesif/dominan). Tabel 2: trio 1 = 1,831 menit, trio 2 = 1,827 menit, MUL-IN (§6.1). "in seconds" / "hitungan detik" = 0 temuan | ✓ benar |
| **L-2** | `MASTER:49`, `README:26`, `SLR-EN:63`, `SLR-ID:85` (kolom gap) | "checking each variant locus independently against the genotype pattern expected per family member (recessive/dominant) or present-in-affected/absent-in-unaffected (*de novo*)" (versi ID setara) | Sama dengan rumusan `CLAUDE.md:92`. Sesuai paper §3.1/§4.3 dan Algoritma 1–4 (resesif/dominan = kueri genotipe per anggota; de novo = affected punya, unaffected tidak) dan catatan v2 §3.2–3.3. Sisa "exact same" hanya di `MASTER:101` (tentang VCF 1000G) dan di dalam coretan `~~…~~` `CLAUDE.md:92` | ✓ benar |
| **m-1** | `MASTER:48` | "per sample and per digit of the 2-digit genotype code [paper Table 1; 'allelic values']" | Tabel 1 (kode 00/01/10); Algoritma 2 baris 8 ("first and second allelic values") | ✓ |
| **m-2** | `MASTER:111` | "incidental findings filter in PRISM §5.4.3" | PRISM §5.4.3 | ✓ |

**Integritas:**
- Jumlah pipa baris tabel `SLR-EN:63` dan `SLR-ID:85` = 10, sama dengan header.
- Jumlah `$`, `**`, dan backtick genap di semua baris yang diubah; coretan `~~` di `CLAUDE.md:92` berpasangan.
- Jumlah blok kode berpagar per berkas tidak berubah.
- `diff -r .claude/skills .agents/skills` → identik. Skill `phd-publication-roadmap` tidak perlu diubah untuk L-2: `SKILL:12` hanya menulis "locus-by-locus Mendelian inheritance filtering". *mtime* skill tetap 15:31.
- Berkas yang berubah pada putaran ini (15:36): MASTER, README, SLR-EN, SLR-ID. `CLAUDE.md` (15:35) diubah koordinator, bukan G4xgq. MODUL, AGENTS.md, dan `project-context.md` tidak tersentuh.
- RQ/gap/novelty tidak tersentuh.

### Temuan baru (semuanya minor, opsional)
- **n-1:** contoh "(§7: 15 s vs 4 min 14 s at 1.6M/128)" hanya menggambarkan ujung **17×** (resesif/dominan). Ujung **22×** (de novo) punya contoh sendiri di §7: 6,4 juta / 16 sampel, ADD-IN 1,5 s vs MUL-IN 33 s. Bila ingin lengkap, tambahkan "; de novo 6.4M/16: 1.5 s vs 33 s". Kalimat sekarang tidak salah.
- **n-2:** di sel tabel SLR tertulis "§7" dan "Table 2" tanpa "PRISM". Konteks baris PRISM sudah jelas, tetapi demi konsistensi dengan m-2 bisa ditulis "PRISM §7" / "PRISM Table 2".
- **n-3 (kosmetik):** `MASTER:111` menyebut "PRISM" dua kali dalam satu klausa ("ClinVar in PRISM is only an incidental findings filter in PRISM §5.4.3").
