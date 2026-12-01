# Review REV7 — Hasil SYNC1 (sinkron faktual dokumen kanonik oleh Antigravity)

- **Tanggal:** 2026-11-25
- **Reviewer:** thread Claude (read-only, independen dari penulis; WORKPLAN v2 §3)
- **Penulis yang direview:** Antigravity (thread `G1b1z`), brief `research_management/task_specs/SYNC1_canonical_docs_sync.md`
- **Cakupan:** `git diff` atas 11 berkas: `AGENTS.md`, `.agents/rules/project-context.md`, `.claude/skills/*/SKILL.md`, `.agents/skills/*/SKILL.md`,
  `README.md`, `MASTER_RESEARCH_PLAN.md`, `SLR_Research_Gap_Analysis.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `MODUL_BELAJAR_FROM_SCRATCH.md`
  (±104+/83−; termasuk rename path 15 Nov yang belum di-commit).
- **Sumber kebenaran:** `CLAUDE.md` §3A, §3B, §4, §7 (2026-11-12, 2026-11-15, 2026-11-24); brief SYNC1.
- **Cara cek:** `git diff --word-diff`, grep sisa klaim lama (Inggris + Indonesia), `diff -r .claude/skills .agents/skills`,
  cek paritas `$`/backtick di setiap baris yang ditambahkan, hitung ulang contoh Guard 2 dengan Python.

## Ringkasan

Sebagian besar SYNC1 sudah benar. v5a dan PCKS sudah hilang dari isi teks (PCKS hanya tersisa di baris "Disinkronkan").
Rumus Guard 2 benar di semua berkas. Filter MAF sudah ditulis dilipat dan EAS_AF/AF tidak lagi disebut referensi eksternal.
Catatan Teorema 1 ada di setiap tempat angkanya muncul. Kedua salinan skill identik.
Masih ada lima hal yang perlu diperbaiki: satu contoh angka yang salah, sisa argumen "0-0" di satu tempat, Enc2Share
yang ditempelkan ke baris FAMHE, sitasi prior art di luar §4 tanpa tanda verifikasi, dan aturan pengodean carrier yang belum
mengikuti filter dilipat. Tidak ada temuan KRITIS. Tidak ada pelanggaran larangan yang besar.

## Verdict

| No | Pertanyaan | Verdict |
|---|---|---|
| 1 | 9 koreksi diterapkan benar dan lengkap; sisa klaim lama | **SEBAGIAN** |
| 2 | Matematika Guard 2 dan filter MAF benar | **SEBAGIAN** (rumus benar; satu contoh salah) |
| 3 | Larangan dilanggar? | **SEBAGIAN** (tidak ada yang besar; 2 pelanggaran kecil) |
| 4 | Kesalahan baru, kontradiksi, Markdown, skill identik | **SEBAGIAN** (skill identik, Markdown utuh; ada kontradiksi kecil) |

### 1. Status per koreksi

| # | Koreksi | Status | Bukti |
|---|---|---|---|
| 1 | v5b | OK | `grep v5a` = 0 hasil; README.md:60, MASTER_RESEARCH_PLAN.md:102, fhe skill:11 sudah v5b; ukuran ≈205,6 MB cocok dengan CLAUDE.md §7 (205.612.353 B) |
| 2 | Guard 2 | OK, kecuali satu contoh | Klaim "|Z| ≤ (a+b)w_max ≪ 32768" dan "65537 aman bila w ≤ 500" dihapus (MASTER:124, fhe skill:24, MODUL:111). Lihat P1 |
| 3 | MAF dilipat / bukan referensi eksternal | OK, tetapi belum lengkap | MASTER:109, README:40, fhe skill:16, MODUL:43. Pengodean carrier belum mengikuti (P5). Notasi `MAF_ref` masih ada di SLR_Research_Gap_Analysis.md:16,104; SLR_dan_Roadmap_PhD_3Tahun.md:128,186; MASTER:175 (M1) |
| 4 | PCKS → Enc2Share | OK untuk Step 5; berlebihan di baris FAMHE | `grep PCKS` di isi teks = 0. Lihat P3 |
| 5 | Peran agen | OK | AGENTS.md:11, project-context.md:15, roadmap skill:34, README:82. Sisa kecil di AGENTS.md:21 (M3) |
| 6 | Penomoran WP / hapus "Tahap" | OK, sedikit berlebihan | `grep Tahap` = 0. Di SLR_dan_Roadmap_PhD_3Tahun.md:88 "2-Tahap" (nama serangan Saleem, bukan nomor WP) juga diganti menjadi "Dua-Langkah (Two-Stage)". Artinya tetap sama, jadi tidak perlu diubah balik |
| 7 | Catatan novelty → §7 | OK | README.md:16, MASTER:19, SLR_Research_Gap_Analysis.md:117, SLR_dan_Roadmap:163. Lihat P4 dan M2 |
| 8 | 0-0 → bias ukuran | Hampir lengkap | Hamming sudah dikoreksi (MASTER:20,169; README:69; SLR_Gap:117). Sisa di MASTER:69 (P2) |
| 9 | Catatan Teorema 1 | OK | MASTER:152–153, SLR_Gap:106,108, SLR_dan:130,132, MODUL:137, fhe skill:36, roadmap skill:22. Angka tidak dihapus |

### 2. Matematika

- Batas Guard 2 sudah benar. Dengan Z = (a+b)u − a(|q|+|x|) dan 0 ≤ u ≤ min(|q|,|x|) ≤ w: nilai maksimum (u = |q| = |x| = w) = (b−a)w,
  nilai minimum (u = 0, |q| + |x| = 2w) = −2aw. Ini cocok dengan CLAUDE.md §3A.
- Contoh-contoh dari §3A sudah dihitung ulang (w = 500): t = 1032193 → (t−1)/2 = 516096; a ≤ 516 (2·516·500 = 516000) dan b−a ≤ 1032 aman.
  t = 65537 → 32768; τ = 1/20 → 9500, aman; τ = 1/100 → 49500, gagal. Semua benar.
- Contoh baru di MODUL salah (P1).
- Filter MAF `min(f, 1−f) < 0,01` sudah benar, dan "in-cohort MAC ≥ 1" (fhe skill:16) cocok dengan "lokus polimorfik di tier" (§7 2026-11-24).

### 3. Larangan

- RQ, gap G1–G6, dan U1–U11 tidak diubah. Teks RQ1 di MASTER sama seperti sebelumnya.
- `papers/` tidak diubah oleh SYNC1. Diff `papers/README.md` hanya rename path, dengan mtime 2026-11-15 20:46 (sebelum SYNC1).
  `CLAUDE.md` memiliki mtime 08:08:01, sama dengan brief SYNC1, jadi itu perubahan koordinator, bukan Antigravity.
- Tidak ada angka hasil baru (gnomAD v2.1.1 dan ukuran VCF berasal dari CLAUDE.md §7).
- Pelanggaran kecil: sitasi di luar §4 tanpa `[PERLU VERIFIKASI]` (P4), dan klaim baru di butir novelty (M2).

### 4. Konsistensi dan format

- `diff -r .claude/skills .agents/skills` tidak menghasilkan keluaran. **Identik.**
- Semua baris yang ditambahkan memiliki `$` dan backtick yang berpasangan. Tabel Markdown tidak rusak (baris tabel tetap satu baris).
- Setiap berkas yang berubah mempunyai satu baris "Disinkronkan 2026-11-25: …".
- Kontradiksi yang tersisa: lihat P5 dan M3.

## Temuan

### KRITIS
Tidak ada.

### PENTING

**P1. Contoh τ = 1/1000 di Guard 2 salah.** `MODUL_BELAJAR_FROM_SCRATCH.md:111`
- Bukti: teks menulis "untuk τ sangat kecil seperti 1/1000, (b−a)w dapat melampaui (t−1)/2", dan dalam kalimat yang sama memakai
  t = 1.032.193 dan w = 500. Padahal (b−a)w = 999·500 = 499.500 ≤ 516.096, jadi τ = 1/1000 **aman**. Batasnya baru terlewati
  pada b−a ≥ 1033 (mis. τ = 1/1034 → 516.500 > 516.096). Teks ini juga bertentangan dengan kalimat berikutnya ("b−a ≤ 1032 aman").
- Saran: ganti menjadi "untuk τ sangat kecil seperti 1/1100 (b−a = 1099 > 1032)", atau cukup rujuk syarat umum. Ada ketidaktepatan serupa
  di `MASTER_RESEARCH_PLAN.md:124`: "extremely small τ can exceed (t−1)/2". Yang melampaui adalah (b−a)w, bukan τ.

**P2. Argumen "0-0" masih tersisa di baris Pratapa & Essex.** `MASTER_RESEARCH_PLAN.md:69`
- Bukti: "(counting `0-0` normal matches, which fails on ultra-sparse L ∈ {4096, 8192} rare-variant vectors)". Koreksi #8 (§7 2026-11-12)
  menyatakan bahwa untuk vektor biner, jarak (Hamming, atau squared Euclidean pada 0/1) = |q| + |x_i| − 2⟨q,x_i⟩. Jadi pasangan 0-0
  menyumbang 0 dan tidak "menggelembungkan" jarak; cacat yang sebenarnya adalah bias ukuran. Klaim "fails" juga belum diukur (ROC WP4a belum dijalankan).
- Saran: "(squared Euclidean over user-chosen loci; on binary carrier vectors this reduces to |q|+|x_i|−2⟨q,x_i⟩ and inherits the
  size bias of Hamming)". Tetap pertahankan fakta "[0-0 matches counted]" dari CLAUDE.md §4 #9 sebagai deskripsi saja, bukan argumen kegagalan.

**P3. Enc2Share ditempelkan ke deskripsi FAMHE (Froelicher 2021).** `SLR_Research_Gap_Analysis.md:77`, `SLR_dan_Roadmap_PhD_3Tahun.md:99`
- Bukti: "CKG/PCKS" diubah menjadi "CKG/CKS (or Enc2Share / decryption-to-shares)". Koreksi #4 hanya mengganti **nama Step 5 kita**.
  PCKS (public collective key switching) adalah primitif yang sah dalam lini MHE/Lattigo, sedangkan CLAUDE.md §7 mengaitkan Enc2Share
  dengan Mouchet PoPETs 2021 §4.7, bukan dengan FAMHE. Perubahan ini mengubah deskripsi faktual paper lain tanpa verifikasi teks penuh.
- Saran: kembalikan deskripsi FAMHE ke versi asli ("CKG/CKS & PCKS"), atau tulis "CKG/CKS [PERLU VERIFIKASI: apakah FAMHE memakai
  decryption-to-shares]".

**P4. Sitasi prior art di luar §4 tanpa `[PERLU VERIFIKASI]`.** `MASTER_RESEARCH_PLAN.md:19`, `README.md:16`
- Bukti: Essex 2019, Brainlab US 11,750,364 B2, dan Woods 2023 (MASTER), serta Essex 2019 dan Brainlab (README), disebut sebagai prior art.
  Semuanya hanya ada di log §7, tidak ada di §4 (anchor citations). Brief SYNC1 melarang sitasi baru di luar §4 tanpa `[PERLU VERIFIKASI]`.
  Salem 2019 dan Pratapa & Essex 2024 ada di §4 #9, jadi itu OK. Mouchet §4.7 diminta eksplisit oleh brief.
- Saran: tambahkan `[PERLU VERIFIKASI]` setelah nama-nama tersebut, atau biarkan rujukannya hanya "lihat CLAUDE.md §7 log 2026-11-12"
  tanpa menyebut nama satu per satu.

**P5. Filter dilipat belum diikuti aturan pengodean carrier.** `MASTER_RESEARCH_PLAN.md:111`, `.claude/skills/fhe-genomic-protocol/SKILL.md:20`
(dan salinan `.agents`), `README.md:40`; sumbernya sendiri, `CLAUDE.md:61` §3B, juga belum diperbarui
- Bukti: CLAUDE.md §7 2026-11-24 menulis "carrier = alel minor (bila REF minor: 0/0, 0/1 → 1; 1/1 → 0)". Dokumen yang sudah disinkronkan
  menulis filter `min(f,1−f)` tetapi tetap memakai "`0/1` or `1/1` → 1" (carrier ALT). Kalau kode mengikuti teks ini, lokus dengan REF minor
  akan menghasilkan vektor yang hampir semuanya bernilai 1. Ini bukan salah satu dari 9 koreksi yang diminta brief, tetapi akibat langsung dari koreksi #3.
- Saran: koordinator memutuskan apakah aturan ini dimasukkan ke §3B CLAUDE.md lebih dulu, lalu Antigravity menyalinnya ke tiga berkas di atas.
  Jumlah lokus REF-minor di panel belum diukur di sini. Jangan menulis angkanya tanpa path hasil.

### MINOR

**M1.** Notasi `MAF_ref` masih dipakai di `SLR_Research_Gap_Analysis.md:16,104`, `SLR_dan_Roadmap_PhD_3Tahun.md:128,186`, `MASTER_RESEARCH_PLAN.md:175`.
Notasi ini mengesankan "referensi eksternal". Konsisten dengan §3B (yang juga masih memakai `MAF_ref`), jadi boleh tetap. Bila ingin seragam, cukup tulis `MAF`.

**M2.** Butir novelty `MASTER_RESEARCH_PLAN.md:20` sekarang menulis "which overcomes the patient size bias |x_i| inherent in binary Hamming".
Ini klaim empiris baru di bagian novelty (brief: jangan menulis ulang novelty), dan perbandingan ROC Jaccard vs Hamming (G-C1a/WP4a) belum ada.
Saran: "which is normalized by the union size, unlike binary Hamming … (to be tested in WP4a)", atau hapus frasa kausalnya.

**M3.** `AGENTS.md:21` masih menulis "`.agents/skills/` (Antigravity/Codex)". Juga, CLAUDE.md §5C dan §6.4 masih menyebut GPT/Codex sebagai reviewer
(§7 2026-11-24 meminta keduanya dibaca dengan penggantian). Karena CLAUDE.md berada di luar cakupan SYNC1, ini catatan untuk koordinator.

**M4.** `SLR_dan_Roadmap_PhD_3Tahun.md:88`: "2-Tahap" diganti "Dua-Langkah (Two-Stage, 2025)". Penggantian ini tidak diperlukan oleh koreksi #6
(bukan nomor WP), tetapi tidak salah. Tidak perlu diubah balik.

## Daftar perbaikan wajib (sebelum commit)

1. P1: perbaiki contoh 1/1000 di `MODUL_BELAJAR_FROM_SCRATCH.md:111`, dan ubah kata "τ can exceed" di `MASTER_RESEARCH_PLAN.md:124`.
2. P2: ganti argumen 0-0 di baris Pratapa & Essex, `MASTER_RESEARCH_PLAN.md:69`.
3. P3: kembalikan atau tandai deskripsi FAMHE di `SLR_Research_Gap_Analysis.md:77` dan `SLR_dan_Roadmap_PhD_3Tahun.md:99`.
4. P4: beri `[PERLU VERIFIKASI]` pada Essex 2019, Brainlab, dan Woods 2023 di `MASTER_RESEARCH_PLAN.md:19` dan `README.md:16`.
5. P5: perlu keputusan koordinator/@avip (aturan carrier = alel minor di §3B), lalu sinkronkan ke MASTER:111, fhe skill:20 (kedua salinan), dan README:40.

Setelah perbaikan, jalankan ulang `diff -r .claude/skills .agents/skills` (harus kosong).

---

## Cek ulang revisi (2026-11-25, read-only)

Cara cek: `git diff` pada berkas SYNC1 versi sekarang, grep sisa klaim, `diff -r .claude/skills .agents/skills` (identik), cek paritas `$`/backtick
pada baris tambahan (semua seimbang), dan aritmetika Guard 2 dihitung ulang.

| Item | Verdict | Bukti |
|---|---|---|
| P1 contoh Guard 2 | **SETUJU** | `MODUL_BELAJAR_FROM_SCRATCH.md:111` dan `MASTER_RESEARCH_PLAN.md:124` sekarang menulis "b−a ≥ 1033, mis. τ = 1/1034 → 1033·500 = 516.500 > 516.096". Ini benar dan konsisten dengan "b−a ≤ 1032 aman". Contoh 1/1000 sudah hilang |
| P2 argumen 0-0 Pratapa & Essex | **SETUJU** | `MASTER_RESEARCH_PLAN.md:69`: "on binary carrier vectors this reduces to |q|+|x_i|−2⟨q,x_i⟩ and inherits the size bias of Hamming; 0-0 matches counted". Klaim "fails" sudah dihapus |
| P3 deskripsi FAMHE | **SETUJU** | `SLR_Research_Gap_Analysis.md:77` "CKG/CKS & PCKS"; `SLR_dan_Roadmap_PhD_3Tahun.md:99` "CKG/CKS & PCKS" dan "Fondasi CKG/PCKS Kami". Enc2Share tidak lagi dikaitkan ke FAMHE. PCKS di sini memang nama primitif lini MHE, bukan Step 5 kita |
| P4 `[PERLU VERIFIKASI]` | **SETUJU** | `MASTER_RESEARCH_PLAN.md:19` dan `README.md:16`: Essex 2019, Brainlab, dan Woods 2023 sudah bertanda. Salem 2019 dan Pratapa & Essex 2024 ada di §4 #9; Mouchet 2021 diminta brief |
| P5 carrier = alel minor | **SETUJU** | `CLAUDE.md:61` §3B sudah diperbarui (koreksi 2026-11-25). MASTER:111, fhe skill:18–20 (kedua salinan identik), dan README:40 sekarang memuat aturan yang sama: ALT minor → 0/0→0, 0/1,1/1→1; REF minor (f_ALT > 0,5) → 0/0,0/1→1, 1/1→0. Aturannya benar |
| M1 MAF_ref → MAF | **SEBAGIAN** | Lihat catatan di bawah |
| M2 klaim novelty | **SETUJU** | `MASTER_RESEARCH_PLAN.md:20`: "normalized by the union size … [subject to size bias, to be evaluated in WP4a]". Klaim kausal "overcomes" sudah dihapus |
| M3 AGENTS.md | **SETUJU** | `AGENTS.md:21`: "`.agents/skills/` (Antigravity)". CLAUDE.md §5C/§6.4 (GPT/Codex) tetap di luar cakupan SYNC1 |
| M4 "Dua-Langkah" | **SETUJU** (tidak diubah, sesuai saran) | `SLR_dan_Roadmap_PhD_3Tahun.md:88` |

### Catatan M1: apakah MAF_ref → MAF menghilangkan makna atau menimbulkan kontradiksi?

- **Bukan kontradiksi faktual.** CLAUDE.md §3B memakai `MAF_ref` untuk opsi 1, yaitu frekuensi dari populasi pembanding (EAS_AF, AF; atau gnomAD/jMorp).
  Opsi 2 adalah fallback in-sample (MAC_JPT ∈ {1..4}). Kata "MAF" tanpa indeks tidak menyatakan hal yang berlawanan dengan itu.
- **Tetapi ada sedikit makna yang hilang, khususnya untuk tier JPT.** Untuk EAS dan ALL, filter referensi ≡ in-sample (A1 ≡ B, A2 ≡ B; §7 2026-11-24),
  jadi tidak ada bedanya. Untuk JPT, filter yang direkomendasikan (A1, EAS_AF dihitung dari 504 sampel EAS) **berbeda** dari MAF in-sample JPT
  (A1 ∩ B = 44.445 lokus; §7 2026-11-24). Tanpa indeks `ref`, "MAF < 1%" pada C1/JPT bisa dibaca sebagai in-sample JPT, padahal yang dimaksud EAS_AF.
- **Di mana dampaknya:** `MASTER_RESEARCH_PLAN.md:175` aman karena MASTER:109 sudah mendefinisikan filternya.
  `SLR_Research_Gap_Analysis.md:16,104` dan `SLR_dan_Roadmap_PhD_3Tahun.md:15,128,186` **tidak punya definisi filter MAF sama sekali**
  (grep "EAS_AF / folded / dilipat" di kedua berkas = 0 hasil). Jadi di sana "MAF" sekarang tidak terdefinisi, dan notasinya berbeda dari CLAUDE.md §3B/§3D (Regime 1 memakai `MAF_ref`).
- **Koreksi atas saran saya sendiri:** M1 di review awal menyebut "boleh tetap; bila ingin seragam, cukup tulis MAF". Saran itu kurang tepat
  karena CLAUDE.md adalah sumber kebenaran.
- **Saran (MINOR, tidak memblokir commit):** kembalikan `MAF_ref` di kedua berkas SLR (dan boleh juga MASTER:175) agar sama dengan CLAUDE.md §3B.
  Alternatifnya, pertahankan "MAF" dengan menambahkan satu rujukan "(definisi: CLAUDE.md §3B; untuk JPT = EAS_AF dilipat)" di kemunculan pertama tiap berkas.
  Bila `MAF_ref` dipakai lagi, makna "ref" tetap seperti di §3B: frekuensi populasi pembanding 1000G, bukan referensi independen.

### Temuan baru

Tidak ada temuan KRITIS atau PENTING baru. Satu catatan kecil: kasus batas f_ALT = 0,5 (REF dan ALT sama-sama "minor") tidak didefinisikan
di CLAUDE.md §3B maupun di dokumen. Pada filter `min(f,1−f) < 0,01` kasus ini tidak mungkin lolos, jadi tidak berpengaruh. Tidak perlu tindakan.

### Verdict akhir cek ulang

P1–P5, M2–M4: **SETUJU**. M1: **SEBAGIAN** (perbaikan opsional, notasi). Kedua salinan skill identik dan Markdown/LaTeX utuh.
Dari sisi review, SYNC1 layak di-commit. Perbaikan M1 boleh dikerjakan sebelum atau sesudahnya, dan commit tetap menunggu izin @avip.
