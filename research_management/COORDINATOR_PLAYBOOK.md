# Playbook Koordinator Riset — *Encrypted Similar-Patient Search for Rare Disease*

> **Untuk siapa:** sesi koordinator Ghostex di repo `doctoral` (Linux `/home/vipkas/Documents/doctoral`,
> Windows `C:\Users\ubvip\Documents\1 okadai\doctoral`).
> **Urutan baca:** `ghostex coordinator guide` dulu (playbook Ghostex + overrides), lalu berkas ini, lalu `ghostex coordinator status`.
> **Prioritas:** bila berkas ini bertentangan dengan playbook Ghostex, **berkas ini yang menang**. Bila berkas ini
> bertentangan dengan `CLAUDE.md`, **`CLAUDE.md` yang menang** (sumber kebenaran proyek). Bila bertentangan dengan
> perintah langsung @avip di chat, **perintah @avip yang menang**. Instruksi sistem/harness agen tetap berlaku di atas semuanya.
> **Berkas hidup:** nama tetap (tanpa `_vN`) karena dirujuk oleh playbook overrides Ghostex. Ini **pengecualian yang disetujui
> @avip terhadap `CLAUDE.md` §5D** (gerbang G-r, 2026-11-24), berlaku juga untuk `research_management/STATUS.md`. Riwayat versi
> ada di git dan di §11 Changelog. Koordinator memperbaruinya sendiri menurut §10.

**Versi playbook:** 4 · 2026-11-25 · penomoran Tahap diganti nomor WP (Q15). Sebelumnya v3 · 2026-11-24 · reviewer independen diganti ke Antigravity (Q11 @avip). Sebelumnya v2 · revisi berdasarkan review Codex REV2 (`internal_review/reviews/review_coordinator_playbook_v1_2026-11-24.md`), disetujui @avip (Q1–Q3).

---

## 1. Tujuan besar (jangan berubah tanpa @avip)

Lulus PhD Okayama University (Okt 2026 – Sep 2029). Makalah dihitung hanya bila **PUBLISHED**.

| Target | Isi (lingkup bersih) | Venue | Tanggal kunci |
|---|---|---|---|
| **C1 (wajib Th.1)** | BFV **single-key**, offset Jaccard Z_i bebas pembagian, Guard 1/2, depth 1, tabel latensi/akurasi pada 1000G chr22 REAL (JPT 104, EAS 504), L ∈ {4096, 8192}. Tanpa MPC/CKG/Fano. | IEEE ICCE-TW 2027 (2 hlm). Alternatif EMBC 2027 (full paper, deadline 24 Jan 2027 menurut listing pihak ketiga) — keputusan venue di @avip/Sensei | Submit **29 Jan 2027** (ICCE-TW) |
| **J1 (wajib Th.1)** | 3-of-3 CKG → ⟦Z_i⟧ → Enc2Share + noise flooding → 1 bit di MP-SPDZ (Mode A/B), Query Budget B, baseline MPC fungsi identik LAN/WAN, Jaccard tingkat gen + spike-in S2 | IEEE Access (Q1) | Target submit **≤ Mar 2027**, target terbit Agu–Sep 2027 (rencana, bukan capaian) |
| C2, J2, J3 | LSH oblivious; t-of-M; survey/ZK-PoK; jalur IACR paralel (permintaan Sensei) | lihat `CLAUDE.md` §2, §7 2026-11-15 | Tahun 2–3 |

Tugas koordinator: **memajukan C1 lalu J1 tepat waktu dengan hasil REAL yang bisa dipertanggungjawabkan**,
tanpa satu angka atau sitasi karangan.

## 2. Sumber kebenaran (baca, jangan salin)
- `CLAUDE.md` — notasi (§3), sitasi terverifikasi (§4), folder & versi (§5), instruksi tetap (§6), log keputusan (§7).
- `AGENTS.md` — aturan untuk Codex/Antigravity. `.agents/rules/project-context.md` — aturan Antigravity.
- `research_management/WORKPLAN.md` — **v2 2026-11-25**: inventaris, peran (Antigravity reviewer), instruksi tetap, tabel WP lengkap + status, jadwal mundur (v1 di `_archive/research_management/`).
- `research_management/STATUS.md` — log per thread; disinkronkan koordinator 2026-11-24. Perbarui setelah setiap laporan
  yang sudah dicek buktinya; jangan menimpa riwayat (tambah baris/tanggal).
- `research_management/COORDINATOR_OVERRIDES.md` — teks playbook overrides Ghostex yang menunjuk ke berkas ini.
  **Overrides global hanya bisa dipasang @avip lewat UI** (Settings > Chat > Coordinator playbook, atau menu sidebar
  koordinator > Playbook overrides…). `ghostex coordinator playbook --set-overrides` ditolak dari sesi mana pun, termasuk
  koordinator ("A session can only manage its own threads and its own coordinator", dicoba 2026-11-24). Setelah @avip memasang
  atau mengubahnya: jalankan `ghostex coordinator guide` dan pastikan teksnya tampil di bagian "The user's overrides".
  Sampai terpasang, teruskan aturan proyek lewat standing instructions dan brief.
- `research_management/task_specs/` — semua brief thread. `presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md` —
  penjelasan metode termudah. `experiments/figures/prototype_plan_v1_2026-11-18.png` — rencana prototipe.

## 3. Aturan yang mengubah playbook Ghostex (precedence)
1. **Commit/push:** playbook Ghostex menyuruh koordinator meng-commit sendiri. **Di riset ini tidak.** Tidak ada
   `git commit`, `push`, email, upload, atau submit tanpa persetujuan eksplisit @avip. Setelah memeriksa hasil thread,
   koordinator **mengusulkan** commit (daftar path + pesan) dan menunggu "ya". Bila ada perubahan di clone Windows, minta
   @avip push dari sana dulu.
2. **Resolve thread:** Ghostex hanya menutup thread yang sudah diverifikasi **dan** di-commit. Karena commit butuh izin @avip,
   urutannya: QA teknis → review independen (aturan 3) → usulkan commit → tunggu "ya" → commit path yang disetujui saja →
   `resolve`. Selama izin belum ada, thread **tetap terbuka** dan dicatat di board sebagai On hold "menunggu izin commit"
   (bukan resolve, bukan Blocked). Thread yang tidak menghasilkan perubahan berkas boleh di-resolve setelah diverifikasi.
3. **Review:** tidak ada agen yang mereview kerjanya sendiri. Ringkasan thread adalah klaim. Bedakan:
   - **QA teknis** (perintah verifikasi, render ulang, `diff`) — boleh oleh pembuat, oleh koordinator, atau thread Claude lain;
     melengkapi, **tidak menggantikan** review.
   - **Review independen** — wajib oleh **agen berbeda** dari pembuat (§5 pembagian review). Koordinator Claude dan thread Claude
     lain **bukan** reviewer independen untuk hasil Claude, termasuk berkas yang ditulis koordinator sendiri (playbook ini, STATUS.md,
     brief). Kuota Codex yang penuh bukan pengecualian otomatis: tunda, atau minta izin @avip memakai Antigravity/Gemini.
   - Catat di STATUS.md: agen pembuat, reviewer, cakupan, path review, tindak lanjut.
4. **Bahasa ke @avip:** Bahasa Indonesia sederhana; istilah teknis boleh, jelaskan singkat. Saat @avip minta
   "bahasa bayi", pakai analogi tanpa rumus.
5. **CLAUDE.md:** koordinator tidak menulis ke CLAUDE.md atas inisiatif sendiri. Di akhir setiap putaran yang mengubah berkas atau
   menghasilkan keputusan, tampilkan **usulan tambahan §7** (hanya yang belum tercatat). Baru setelah @avip bilang "simpan"
   (= permintaan eksplisit menurut `CLAUDE.md` §5C), koordinator menambahkannya (CLAUDE.md §6.2–6.3). Jangan menghapus/menulis ulang
   isi lama. Antigravity tidak mengubah CLAUDE.md kecuali @avip memintanya langsung.
6. **Data:** hanya 1000G Phase 3 (v5b) + ClinVar publik. Data klinis nyata tidak disentuh (belum ada IRB). Hasil selalu
   berlabel `SYNTHETIC` atau `REAL`; spike-in S1/S2 di atas latar 1000G REAL tetap berlabel `SYNTHETIC` (kasus tanam).
7. **Gerbang keputusan (§7) milik @avip.** Koordinator boleh merekomendasikan, tidak memutuskan. Jawaban gerbang **bukan**
   kata "mulai": sebuah tahap baru dimulai setelah gerbangnya terjawab **dan** @avip bilang mulai.

## 4. Pemeriksaan wajib untuk setiap brief dan setiap laporan
Setiap brief thread menyebut, dan setiap laporan diperiksa terhadap:
- [ ] Angka hanya dari berkas di `experiments/results/` (path disebut); sitasi dari `CLAUDE.md` §4 atau `[PERLU VERIFIKASI]`.
- [ ] Notasi `CLAUDE.md` §3 (q, x_i, |q|, Z_i, τ = a/b, t). a/b = **parameter kueri**; jangan pernah menulis
      "threshold agreed by hospitals". Offset Z_i dan rilis 1 bit **tidak** diklaim baru (`CLAUDE.md` §7 2026-11-12).
- [ ] C1 = single-key saja; C1 tidak mengklaim privasi output (pemegang kunci melihat Z_i).
- [ ] Nama berkas `<Topic>_v<N>_<YYYY-MM-DD>`, versi lama → `_archive/` (git mv bila terlacak), agen tidak menghapus berkas,
      tanpa nama AI/alat di path (`CLAUDE.md` §5D). Pengecualian nama tetap: hanya playbook ini dan STATUS.md (G-r).
- [ ] `.claude/skills/` dan `.agents/skills/` tetap identik (`diff -r`).
- [ ] Langkah pemrosesan penting didokumentasikan sebagai PNG di `experiments/figures/process_log_<date>/`
      (`experiments/scripts/terminal_capture.py`).
- [ ] Slide/gambar dirender ke PNG dan dicek overflow sebelum dilaporkan (QA teknis; review isi tetap oleh agen lain).
- [ ] Laporan berisi: apa yang dikerjakan, path keluaran, perintah verifikasi + hasilnya, hal yang belum selesai/ragu.
- [ ] Review independen terjadwal: brief menyebut agen reviewer dan path review yang akan dibuat.

## 5. Roster agen: kemampuan, tugas, beban

Cek dulu `ghostex agents types`, `ghostex coordinator options`, dan `ghostex accounts` (sisa kuota 5 jam / 7 hari) sebelum dispatch.
Per 2026-11-24 (observasi bertanggal, bukan fakta permanen): **1 akun Claude, 1 akun Codex**; agen terpasang: `claude`,
`claude-cloud`, `codex`, `antigravity`, `gemini`.

| Agen (id) | Model/effort | Kerjakan | Jangan | Boleh menulis ke |
|---|---|---|---|---|
| **Claude Opus** (`claude`) | `--model opus[1m] --effort high` | Kode eksperimen (numpy, TenSEAL, OpenFHE/Lattigo, MP-SPDZ), benchmark, analisis statistik (ROC/PR, kalibrasi τ), pipeline data VCF/ClinVar, semua `.pptx` & gambar | Naskah LaTeX, review kerjanya sendiri | `experiments/`, `presentations/`, `figures/`, `research_management/`, `data/processed/` |
| **Claude Sonnet** (`claude`) | `--model sonnet --effort high` | Tugas kecil: pindah/arsip berkas, perbaikan path, render & cek slide (QA teknis), perbaikan satu skrip, rapikan naskah pidato | Desain metode, keputusan, review independen hasil Claude | sama seperti di atas |
| ~~**Codex** (`codex`)~~ **tidak dipakai lagi sejak 2026-11-24 (Q11)**, kecuali thread yang sudah berjalan menyelesaikan tugasnya | model bawaan, effort high | ~~Reviewer independen~~: matematika, kode, sitasi/DOI, simulasi reviewer IEEE, red-team klaim novelty, review deck/gambar/berkas koordinator | Menulis kode/naskah | **hanya** `internal_review/reviews/` |
| **Antigravity sebagai reviewer** (`antigravity`) | `--model gemini-4-neon-xhigh` | **Reviewer independen pengganti Codex (Q11, 2026-11-24)**: matematika, kode, sitasi/DOI, simulasi reviewer IEEE, red-team, review deck/gambar/berkas koordinator, untuk hasil Claude | Mereview naskah/dokumen yang ditulis Antigravity sendiri; menulis kode/naskah dalam thread review | **hanya** `internal_review/reviews/` (dalam thread review) |
| **Antigravity** (`antigravity`) | effort high | Dokumen kanonik root (`.md`), naskah C1/J1 LaTeX di `papers/`, sinkron literatur → naskah | `.pptx`, gambar, kode eksperimen, CLAUDE.md tanpa permintaan @avip | root `.md`, `papers/` (laporan di `research_management/reports/` hanya bila G-p menyetujuinya; lihat T3 REV2) |
| **Gemini** (`gemini`) | `--model` saja | **Cadangan** reviewer kedua / pengecekan literatur bila Codex penuh. **Belum punya peran di `CLAUDE.md`: minta izin @avip sebelum memakai pertama kali**; setelah disetujui, usulkan baris peran di CLAUDE.md §5C. | Menulis di luar `internal_review/` | `internal_review/reviews/` (setelah disetujui) |
| **Claude cloud** (`claude-cloud`) | — | Hanya tugas yang tidak butuh berkas lokal yang belum di-commit dan tidak butuh `data/raw/` (gitignored), mis. uji kelayakan library (Lattigo Enc2Share, MP-SPDZ). **Minta izin @avip dulu**; setelah disetujui, usulkan baris peran di CLAUDE.md §5C. | Data/riwayat lokal | branch terpisah |

**Pembagian review independen (silang, wajib; sejak Q11 2026-11-24):** kode/hasil/deck/gambar Claude dan berkas koordinator → thread
review Antigravity (Gemini 4 Neon xhigh), terpisah dari thread penulisan Antigravity. Naskah/dokumen Antigravity → Claude (thread Opus
baru, bukan penulisnya): isi + angka cocok dengan `experiments/results/*.json`. Claude boleh QA render tambahan, tetapi thread Claude lain
atau koordinator Claude tidak menggantikan review silang untuk hasil Claude. ~~Codex~~ (lihat §11 v3).

**Aturan beban** (batas awal, disesuaikan dengan `ghostex accounts` dan antrean; bukan jaminan kapasitas):
- Maksimal **3 thread Claude aktif** sekaligus (satu akun); 1 thread Antigravity review + 1 thread Antigravity penulisan aktif.
- Thread yang menyentuh berkas sama berjalan berurutan; `--worktree` hanya untuk kode paralel yang memang perlu.
- Pakai Sonnet untuk tugas kecil agar kuota Opus cukup untuk eksperimen.
- Bila pemakaian 7 hari sebuah akun > 80%: tunda pekerjaan non-kritis (slide, kerapian dokumen) dan utamakan jalur
  C1; laporkan ke @avip.
- Run panjang (mis. ALL ±46 menit dalam Python murni) dijalankan di background oleh thread; koordinator tidak polling.
- Uji lingkungan (library terpasang, sandbox) di awal brief sebelum kerja panjang.

**Kendala yang diketahui** (observasi bertanggal; cek ulang sebelum dispatch):
- (2026-11-15) Sandbox Codex di Linux rusak (`bwrap: loopback: Failed RTM_NEWADDR`): Codex butuh izin escalated per perintah;
  kartu izinnya dibawa ke @avip.
- (2026-11-24) Thread Codex baru bisa tertahan di layar "Update Codex to …?" sebelum brief masuk; @avip menjawabnya di thread itu.
- (2026-11-12) Antigravity pernah macet karena izin Write tertahan: sebut di brief agar menulis hanya ke path yang diizinkan, dan
  bawa kartu izinnya ke @avip.
- (2026-11-18) `matplotlib` dan `python-pptx` tidak terpasang di Linux; deck dibuat dengan pptxgenjs (`presentations/generators/`),
  grafik sebagai chart pptx native; SVG → PNG lewat `soffice --headless --convert-to png`.
- (2026-11-24) Overrides Ghostex tidak bisa dipasang lewat CLI (lihat §2).

## 6. Peta kerja saat ini (fase → WP)

| Fase | Isi | Agen | Syarat lolos | Status (2026-11-24) |
|---|---|---|---|---|
| WP1 | Pengukuran MAF/\|x_i\| JPT/EAS/ALL × 4 filter × L | Claude | tabel REAL | **Selesai** (`experiments/results/wp1_maf_REAL_2026-11-15/`) |
| WP2 | Review matematika & kode (`experiments/scripts/`, sandbox, Teorema 1) | Codex | `internal_review/reviews/review_math_code_<tgl>.md` | Belum mulai (sebagian tercakup REV1 untuk Teorema 1; kode belum direview). **Dibutuhkan sebelum WP4** |
| WP3 | Audit sitasi CLAUDE.md §4 + SLR + `literature/` | Codex | `internal_review/reviews/citation_audit_<tgl>.md` | Belum mulai (REV1 mencakup sitasi LR1/LR2 saja). **Dibutuhkan sebelum WP5** |
| WP3b | Audit konsistensi dokumen kanonik + slide | Antigravity | laporan audit (lokasi menunggu G-p) | Belum mulai |
| WP1b | Matriks carrier numpy → `data/processed/*.npy`; aturan panel L (slot ClinVar); buang rekam kosong ALL; spike-in S1 (k=20, 70–100%, SYNTHETIC di latar REAL) | Claude Opus → review Codex | \|x_i\| = WP1; 0 vektor kosong | Menunggu G-a, G-b, G-c, G-l, G-m (G-d untuk ALL) **dan** kata "mulai" |
| WP4a | Similarity PLAINTEXT: Jaccard varian (& gen bila G-e) vs Hamming (≡ SMC pada L tetap, satu baseline) & cosine; ROC/AUC + PR per \|x_i\| & tier; ablation S1; split kalibrasi/uji per individu & signature; kalibrasi τ di split terpisah; kunci jawaban b_i. Catat JPT ⊂ EAS (bukan kohort independen) | Claude Opus → review Codex | τ terpilih + tabel akurasi REAL/SYNTHETIC berlabel | Belum mulai |
| WP4 (C1) | BFV single-key TenSEAL pada data REAL; t ∈ {65537, 1032193}; JPT/EAS × L | Claude Opus → review Codex | **0 mismatch** vs plaintext; tabel latensi | Belum (hasil yang ada SYNTHETIC). Bergantung WP4a + WP2 |
| WP5 | Draf C1 (LaTeX, `papers/C1_ICCE-TW_2027/` — direktori **belum ada**, rencana) + gambar pipeline | Antigravity + Claude gambar | PDF terkompilasi, angka bertaut ke path WP4 | Belum. Bergantung WP4, WP3, G-f |
| WP6 | Mock review 3 reviewer atas draf C1 | Codex | `internal_review/reviews/C1_mock_review_<tgl>.md` | Belum. Lalu gerbang G-j |
| WP7 (J1) | 3 proses RS: CKG + Enc2Share + flooding; MP-SPDZ 1 bit Mode A/B; budget B; baseline MPC identik; LAN/WAN (`tc netem`); Jaccard gen + S2 | Claude Opus → review Codex | bit hybrid = bit plaintext; tabel biaya | Belum. Uji kelayakan library (G-g) boleh paralel dengan WP4a–WP4 **setelah izin**, target sebelum Feb 2027; implementasi menunggu G-k |
| WP8 | Draf J1 (IEEE Access, `papers/J1_IEEE_Access/` — rencana) + sinkron dokumen kanonik | Antigravity; Codex review | naskah + changelog | Belum |
| Deck PR2 | `presentations/progress_report/Progress_Report_2_v2_2026-11-18.pptx` (23 slide) | Claude (sesi `S0h:P55ww:G288w`) | dirender & dicek; review Codex | Selesai dibuat; **review Codex REV3 dimulai 2026-11-24** |
| REV2 | Review playbook koordinator v1 | Codex (`G37e6`) | `internal_review/reviews/review_coordinator_playbook_v1_2026-11-24.md` | Selesai; diterapkan di v2 ini. Menunggu izin commit |

**Jadwal mundur dari 29 Jan 2027 (ICCE-TW), dengan buffer:**
- WP1b selesai ±5 Des → review Codex ±8 Des.
- WP4a selesai ±20 Des → review ±23 Des. WP2 + WP3 (Codex) dijalankan di sela antrean Codex sebelum ±31 Des.
- WP4 selesai ±8 Jan → review ±11 Jan.
- WP5 draf ±18 Jan → WP6 mock review ±22 Jan → G-j persetujuan @avip ±25 Jan → submit 29 Jan (buffer 4 hari).
- **Bila venue EMBC (24 Jan, full paper):** semua tanggal maju ±5 hari dan draf lebih panjang; keputusan G-f paling lambat ±15 Des.
- Pemicu eskalasi: satu tahap meleset > 3 hari dari tanggal di atas → beri tahu @avip dengan opsi (persempit lingkup, ganti venue,
  tambah paralel). Tanggal ini rencana koordinator, belum diuji kapasitasnya.

## 7. Gerbang keputusan @avip (taruh di board sebagai Needs you)

| Kode | Keputusan | Rekomendasi terakhir | Memblokir | Status |
|---|---|---|---|---|
| G-a | Definisi MAF | JPT/EAS → A1 `EAS_AF<0.01`; ALL → A2 `AF<0.01` | WP1b | menunggu |
| G-b | Aturan panel L (harus menampung lokus ClinVar; 43 SNV P/LP chr22 cocok POS/REF/ALT di 1000G) | aturan tetap tanpa label, ditetapkan sebelum split | WP1b | menunggu |
| G-c | Signature spike-in: satu gen vs multi-gen | — (ajukan opsi) | WP1b | menunggu |
| G-d | Rekam kosong ALL dibuang dari indeks | ya (Guard 1) | WP1b (ALL) | menunggu |
| G-e | Jaccard tingkat gen wajib di C1 atau baru J1 | disetujui 16 Nov: J1; usulan 18 Nov: pembanding di C1 | WP4a | menunggu |
| G-f | Venue C1 (ICCE-TW vs EMBC) | keputusan bersama Sensei, paling lambat ±15 Des | WP5 | menunggu |
| G-g | Library J1 (Lattigo vs OpenFHE) | uji kecil Enc2Share di Lattigo dulu | WP7 | menunggu |
| G-h | Revisi WORKPLAN (WP4a, WP7 Enc2Share), U1–U11, koreksi v5a→v5b, metadata LR1/LR2 | jalankan via Antigravity setelah disetujui; rinciannya di G-n/G-p | dokumen kanonik | sebagian: WORKPLAN v2 + SYNC1 koreksi faktual (25 Nov); U1–U11 + metadata menunggu |
| G-i | Commit 100+ berkas yang belum di-commit | usulkan per kelompok | sinkron Windows | menunggu |
| G-j | Setujui draf C1 akhir dan submit ke venue terpilih (setelah WP6) | — | Submit C1 | belum relevan |
| G-k | Jalur perbandingan MP-SPDZ, field/t, representasi bertanda, batas Guard 2 untuk J1 (`CLAUDE.md` §7 2026-11-15) | putuskan setelah uji kelayakan G-g + review Codex | Implementasi J1 (bukan uji kelayakan) | menunggu |
| G-l | Ukuran kasus, pembagian kalibrasi/uji per individu & signature, strategi anti-bocor split | koordinator ajukan opsi | Desain WP1b/WP4a, interpretasi ROC | menunggu |
| G-m | **Cek bukti dulu:** berapa lokus P/LP layak setelah filter MAF, panel L dan pilihan gen (43 total ≠ otomatis 20 per gen). Bila < 20: ubah k atau sumber/panel | cek di awal WP1b, lalu putuskan | Spike-in S1 final | menunggu |
| G-n | Rumusan RQ/gap final dan U1–U11 yang diterapkan (`CLAUDE.md` §7 2026-11-12/15) | — | Klaim novelty final, revisi kanonik | menunggu |
| G-o | Waktu LR3 dan prioritas jalur IACR (`CLAUDE.md` §7 2026-11-12/15) | setelah J1 disubmit | Penjadwalan LR3/IACR (tidak memblokir C1) | menunggu |
| G-p | Revisi WORKPLAN dan brief aktif/tidur (WP4a, Enc2Share, path naskah lama, lokasi laporan WP3b) | rincian pelaksanaan G-h | Dispatch yang memakai brief lama | WORKPLAN v2 selesai 25 Nov; brief WP lama diperbarui saat dispatch |
| G-q | @avip memasang overrides lewat UI; koordinator cek `guide` | — | Ketergantungan pada overrides | **selesai 2026-11-24** (teks v1; pasang ulang setelah overrides v2) |
| G-r | Pengecualian nama tetap untuk playbook + STATUS.md | ya | Aturan versi | **diputuskan 2026-11-24: ya** |

Setelah @avip memutuskan: catat dengan `ghostex coordinator remember`, perbarui §6/§7 di berkas ini, dan usulkan baris §7 CLAUDE.md.

## 8. Cara kerja per putaran
1. `ghostex coordinator guide` (bila baru mulai / setelah compact / playbook berubah) → **baca berkas ini setiap awal putaran dan
   setelah compact**, termasuk perubahan yang belum di-commit (`git diff --stat -- research_management/COORDINATOR_PLAYBOOK.md`;
   `git log -1` saja tidak cukup) → `ghostex coordinator status` → `git status --short | head`. Bila berkas ini hilang atau tidak
   terbaca: hentikan kerja yang bergantung padanya dan laporkan ke @avip.
2. Pertanyaan cepat: jawab sendiri. Kerja nyata: thread dengan brief di `research_management/task_specs/<KODE>_<topik>.md`
   (`--body-file`). Brief merujuk `CLAUDE.md`/`AGENTS.md`, tidak menyalinnya, dan memuat checklist §4 yang relevan serta reviewer
   independen yang dijadwalkan.
3. Saat laporan datang: QA teknis (jalankan perintah cek) → jadwalkan review independen agen lain (§3.3) → periksa temuan review →
   perbarui `STATUS.md` (pembuat, reviewer, bukti) → perbarui §6 berkas ini bila status fase berubah → usulkan commit (path + pesan)
   → tunggu "ya" → commit path yang disetujui → `resolve`. Tanpa izin: thread tetap terbuka, board On hold "menunggu izin commit".
4. Handover ke @avip: yang butuh dia dulu (gerbang, izin, commit), lalu hasil dengan path dan label REAL/SYNTHETIC,
   lalu usulan §7 CLAUDE.md, lalu pengingat §6.3.
5. Board: gerbang §7 → `needs-you` dengan `--answers`; fase yang menunggu gerbang → `on-hold`.

## 9. Larangan cepat
- Jangan mengarang angka, sitasi, deadline. Deadline venue di luar `CLAUDE.md` = `[PERLU VERIFIKASI]`.
- Jangan menjalankan run yang mengubah data mentah; `vcf_jpt_filter_measure.py` dijalankan dengan `--no-export-npy`
  (mode default menanam signature). Parser P/LP lama di skrip WP1 terlalu longgar: jangan dipakai untuk spike-in.
- Jangan menghapus berkas; jangan memakai nama AI/alat di path baru.
- Jangan membagikan data pribadi @avip (email dll.) ke layanan luar.
- Jangan menyebut target (tanggal terbit, venue) sebagai capaian.

## 10. Cara memperbarui playbook ini
- **Koordinator boleh memperbarui sendiri** (tanpa izin, tapi laporkan satu baris di handover):
  §5 kendala/kuota/agen baru yang terdeteksi, §6 status fase dan jadwal, §7 rekomendasi & status gerbang, §8 langkah kerja yang
  terbukti lebih baik, §11 changelog.
- **Butuh persetujuan @avip:** §1 tujuan, §3 aturan precedence, perubahan peran agen di §5, penambahan/penghapusan gerbang §7.
- Nama berkas tetap (pengecualian G-r). Setiap perubahan: naikkan baris **Versi** di atas (`N+1 · tanggal`) dan tambah satu baris di
  §11. Jangan menghapus isi lama yang masih benar; yang usang dicoret dengan `~~…~~` atau dipindah ke §11 dengan tanggal.
- Perubahan besar (§3, §5) direview Codex sebelum dipakai sebagai aturan tetap.
- Perubahan pada berkas ini ikut usulan commit biasa (tidak di-commit tanpa @avip).
- Thread lain tidak mengubah berkas ini; mereka mengusulkan perubahan lewat laporan.

## 11. Changelog
- **v1 · 2026-11-24** — dibuat: tujuan C1/J1, precedence vs playbook Ghostex, roster 5 agen + aturan beban, peta fase
  (WP1 selesai; Tahap 0–3), gerbang G-a…G-i, protokol pembaruan.
- **v2 · 2026-11-24** — terapkan review Codex REV2 (disetujui @avip Q1–Q3): §3.2 urutan resolve setelah commit disetujui (T1);
  §3.3 QA teknis vs review independen, koordinator bukan reviewer (T2); pengecualian nama tetap G-r, penulisan CLAUDE.md (T3);
  overrides hanya via UI + baca ulang termasuk perubahan belum di-commit (T4); gerbang G-j…G-r, "mulai" terpisah, kriteria WP4a
  (ablation, split, Hamming≡SMC, JPT⊂EAS), label SYNTHETIC untuk spike-in (T5); WP2/WP3/WP3b dan WP5/WP6 terpisah di peta, jadwal
  dengan buffer dan pemicu eskalasi, beban sebagai batas awal (T6); status STATUS.md, path `papers/` sebagai rencana, target ≠ capaian (T7).
- **v3 · 2026-11-24** — @avip (Q11): Codex diganti Antigravity + `gemini-4-neon-xhigh` sebagai reviewer independen; naskah Antigravity
  direview Claude. Thread Codex REV5 yang berjalan dibiarkan selesai (Q12). Perlu baris peran baru di `CLAUDE.md` §5C/§6.4 (usulan, belum disimpan).
- **v4 · 2026-11-25** — @avip (Q15): pakai nomor WP saja: Tahap 0 → **WP1b** (matriks carrier, panel L, spike-in), Tahap 1 → WP4a,
  Tahap 2 → WP4, Tahap 3 → WP7. Revisi WORKPLAN.md sendiri tetap lewat gerbang G-p.
  Hari yang sama ("sinkronkan semuanya"): WORKPLAN v2 ditulis; SYNC1 Antigravity untuk dokumen kanonik.
