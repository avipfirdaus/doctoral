# REFOCUS1 — Usulan fokus ulang ke sisi security (3 tahun), 2026-11-27

**Agen:** thread Claude (Opus). **Reviewer berikutnya:** thread Antigravity terpisah (`gemini-4-neon-xhigh`) — bukan Anda.
**Keluaran:** `research_management/reports/security_refocus_proposal_v1_2026-11-27.md` (satu berkas baru). Bahasa Indonesia yang jelas;
istilah teknis Inggris boleh. Untuk dibaca @avip dan dibawa ke diskusi dengan Sensei dan asisten Sensei.

## Latar belakang (keputusan @avip, Q26–Q28, 2026-11-27)
- Asisten Sensei mereview: pembahasan @avip "terlalu melebar dari fokus security". Seharusnya *similarity search pada data genomik
  adalah objek*, dan kontribusi paling dominan adalah **security**, karena lab dan Sensei berada di bidang **information security**.
- @avip memilih: **fokus ulang ke security** (Q27), dan minta usulan tertulis (Q28).
- Catatan @avip: usulan harus mencakup **seluruh 3 tahun** (C1, J1, C2, J2, J3 — bukan hanya C1/J1), dan **C1 diberi opsi venue
  selain IEEE ICCE-TW 2027 (Taiwan) yang layak; ICCE-TW jadi cadangan**.

## Baca dulu (sumber kebenaran; jangan salin panjang, rujuk path)
- `CLAUDE.md` (§2 roadmap & aturan lulus: terhitung hanya bila PUBLISHED; target Tahun 1 = 1 konferensi internasional + 1 jurnal Scopus Q1
  terbit dalam 11–12 bulan pertama, Okt 2026–Sep 2027; §3 protokol; §4 sitasi; §7 log, terutama 2026-11-12 dan 2026-11-15 tentang
  novelty yang TIDAK boleh diklaim, review Codex, risiko IND-CPA^D, target IACR Tahun 2).
- `MASTER_RESEARCH_PLAN.md`, `SLR_Research_Gap_Analysis.md` (G1–G6), `research_management/WORKPLAN.md`, `research_management/STATUS.md`
  (WP dan gerbang G-a..G-r).
- `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_notes_v2_2026-11-25.md`
  (kebocoran slot 1..n−1, masking ×e₀ gagal di t=1032193 depth 1).
- `experiments/results/gap_analysis_C1_J1_v2_*.md`, `internal_review/reviews/review_LR1_LR2_novelty_v1_2026-11-15.md`.

## Isi yang diminta (inti ≤ ±3 halaman; tabel dan rincian di lampiran)
1. **Diagnosis singkat:** apa yang melebar (MAF/gnomAD/jMorp, ROC klinis/kalibrasi τ, Jaccard tingkat gen, HPO, LSH, TEE/FPGA, LR3) dan
   mengapa kontribusi yang tersisa memang harus security (komponen dasar sudah ada di literatur — CLAUDE.md §7 2026-11-12).
2. **Framing baru:** objek = similar-patient search genomik untuk penyakit langka; kontribusi = model ancaman, definisi keamanan,
   bukti, serangan, pertahanan, biaya keamanan. Rumuskan ulang RQ1–RQ3 (3 tahun) dengan sudut security.
3. **Pilar security Tahun 1** (masing-masing: pertanyaan, apa yang sudah ada di repo, apa yang harus dikerjakan, keluaran):
   a. Model ancaman + fungsionalitas ideal (hanya b_i / B_OR keluar) + sketsa bukti simulasi semi-honest (cloud; ≤ M−1 RS berkolusi;
      klinisi), komposisi CKG → evaluasi → Enc2Share + flooding → MP-SPDZ.
   b. Kanal bocor implementasi: kebocoran slot (OFHE1 v2), IND-CPA^D / parameter noise flooding (dampak ke q, n, ukuran ct),
      Guard 2 wrap-around, kueri tidak biner.
   c. Serangan dan pertahanan pada keluaran 1 bit. Wajib dimuat sebagai **analisis aljabar (belum diuji, tandai jelas)**:
      - Probe satu lokus: q = e_j (|q| = 1). Bila x_{i,j}=1 maka J = 1/|x_i|, bila 0 maka J = 0; dengan τ ≤ 1/w_max (mis. 1/500)
        bit = x_{i,j} tepat → 1 kueri = 1 alel pilihan penyerang. Periksa ulang derivasinya sendiri.
      - Padding: w_min dikalahkan dengan menambah k−1 lokus langka yang hampir pasti 0 pada target; turunkan syarat τ_min yang
        benar-benar menahan (fungsi k dan |x_i|), dan tunjukkan kapan Guard 2 / budget B tidak cukup.
      - Akibatnya "≥ 94,6% entropi tersembunyi" (counting bound I ≤ B) tidak mengukur risiko: bit bisa diarahkan ke lokus ClinVar
        paling sensitif. Usulkan ukuran privasi yang lebih tepat (mis. advantage per lokus sensitif, keberhasilan rekonstruksi).
      - Mode A (OR kohort) dengan q = e_j ≈ serangan keanggotaan Beacon; Mode B membocorkan indeks yang cocok.
      - Rencana eksperimen serangan (REAL latar 1000G chr22, label SYNTHETIC untuk kasus tanam) + pertahanan (B, τ_min, w_min, DP-SVT).
      Jangan klaim serangan ini baru: tandai **[PERLU VERIFIKASI — cek literatur]** dan sebut kemiripannya dengan serangan Beacon.
4. **Peta 3 tahun yang security-dominan:** C1, J1, C2, J2, J3 (A/B) dengan judul kerja, gap, kontribusi security, data, dan jadwal;
   kaitkan dengan jalur IACR Tahun 2 (CLAUDE.md §7 2026-11-15). Jaga aturan lulus dan pemisahan C1/J1 (>70% materi baru di J1).
5. **Opsi venue C1** (lampiran tabel): konferensi **internasional bidang security/privacy/kriptografi terapan** yang (i) tenggat
   submit antara sekarang dan ±April 2027, (ii) prosiding terbit (IEEE/ACM/Springer LNCS, terindeks Scopus) sebelum ±September 2027,
   (iii) cocok untuk paper pendek/menengah dari mahasiswa Tahun 1. Kandidat untuk DICEK (bukan daftar final): ACNS 2027, ACISP 2027,
   IWSEC 2027 (Jepang), AsiaJCIS 2027, WISA 2027, ICICS 2027, ACM AsiaCCS 2027 (poster/short), workshop genome privacy (mis. GenoPri)
   bila ada, IEEE TrustCom / CSR, IEEE EMBC 2027 (bukan security; pembanding). ICCE-TW 2027 = cadangan (data resmi di CLAUDE.md §2).
   **Setiap tanggal wajib dari situs resmi CFP** (tulis URL dan tanggal akses); bila situs resmi 2027 belum ada, tulis pola tahun lalu
   dengan URL dan beri **[PERLU VERIFIKASI]**. Kolom: nama, penerbit/indeks, batas halaman, tenggat, notifikasi, konferensi, tanggal terbit
   kira-kira, kecocokan topik, risiko. Beri rekomendasi 1 utama + 1–2 alternatif + ICCE-TW sebagai cadangan, dan catat larangan submit ganda.
   Ingat: C1 single-key membocorkan Z_i ke pemegang kunci, jadi usulkan isi C1 yang punya klaim security (mis. analisis serangan probe
   1 bit + pertahanan, dengan sirkuit BFV depth 1 sebagai mekanisme) dan bandingkan dengan isi C1 lama.
6. **Yang dibekukan / ditunda / tetap:** per WP (WP1b, WP4a, WP4, WP5–WP8) dan per gerbang (G-a..G-p): apa yang berubah, apa yang
   tidak lagi diperlukan, gerbang baru yang diperlukan. Kerja data yang sudah ada (WP1, MAF, gnomAD, ClinVar) dipakai ulang sebagai
   substrat eksperimen serangan, bukan dibuang.
7. **Keputusan yang diminta dari @avip/Sensei** (daftar bernomor) dan **risiko** (jadwal 29 Jan 2027, kecocokan venue, novelty serangan).

## Aturan
- Angka hanya dari `experiments/results/` (sebut path). Sitasi hanya dari CLAUDE.md §4 atau beri **[PERLU VERIFIKASI]**. DOI/PMCID baru
  hanya bila Anda cek sendiri via Crossref/Europe PMC (tulis bahwa sudah dicek); bila tidak, jangan tulis DOI-nya.
- Jangan mengubah berkas lain: tidak menyentuh CLAUDE.md, dokumen kanonik, WORKPLAN, STATUS, skills, papers/, presentations/.
  Jangan menjalankan eksperimen. Tidak commit/push.
- Bedakan dengan jelas: fakta terverifikasi (dengan sumber) vs analisis Anda vs usulan.

## Laporan (pesan terakhir Anda)
Path berkas; ringkasan 5–8 baris (framing baru, rekomendasi venue C1 + cadangan, perubahan WP utama); daftar hal yang [PERLU VERIFIKASI];
venue yang tanggalnya tidak bisa Anda pastikan dari situs resmi.
