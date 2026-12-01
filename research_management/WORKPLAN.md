# WORKPLAN — Riset PhD *Encrypted Similar-Patient Search for Rare Disease*

> **Versi 2 · 2026-11-25** (disinkronkan koordinator atas permintaan @avip; v1 2026-11-10 → `_archive/research_management/WORKPLAN_v1_2026-11-10.md`).
> Nama berkas tetap `WORKPLAN.md` karena dirujuk `CLAUDE.md` §5, `AGENTS.md` dan `.agents/rules/project-context.md`; versi lama diarsipkan.
> Rincian operasional koordinator (precedence, review, beban, gerbang, jadwal): `research_management/COORDINATOR_PLAYBOOK.md`.
> Status per thread: `research_management/STATUS.md`. Pemilik riset: `@avip`.

## 0. Dua mesin, satu repo
- **Linux** `/home/vipkas/Documents/doctoral` — koordinator Ghostex dan semua thread berjalan di sini.
- **Windows** `C:\Users\ubvip\Documents\1 okadai\doctoral` — clone terpisah; sinkron hanya lewat git (`github.com/avipfirdaus/doctoral`).
- Sebelum WP baru: `git status`, `git log -1`; bila @avip bekerja di Windows, ia push dulu. Tidak ada commit/push tanpa izin @avip.

## 1. Tujuan
Target wajib Tahun 1 (dihitung hanya bila **PUBLISHED**): **C1** (IEEE ICCE-TW 2027, 2 hlm, submit **29 Jan 2027**; alternatif EMBC 2027 — G-f)
dan **J1** (IEEE Access, target submit ≤ Mar 2027) — dengan hasil REAL, sitasi terverifikasi, tanpa angka/referensi karangan.

## 2. Inventaris repo
| Kelompok | Path | Fungsi |
|---|---|---|
| Sumber kebenaran | `CLAUDE.md`, `AGENTS.md`, `MASTER_RESEARCH_PLAN.md` | Notasi, protokol, sitasi, log keputusan (§7) |
| Aturan agen | `.agents/rules/project-context.md`, `AGENTS.md`, `CLAUDE.md` | Lokasi berkas & sinkronisasi |
| Skill | `.claude/skills/` = `.agents/skills/` (`fhe-genomic-protocol`, `phd-publication-roadmap`) | Harus identik |
| SLR & teori | `SLR_Research_Gap_Analysis.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `MODUL_BELAJAR_FROM_SCRATCH.md` | Gap, matriks SOTA |
| Literatur | `literature/` (draf lama berbasis Hamming — selaraskan ke Jaccard sebelum dipakai), `literature/notes/` | Related work |
| Presentasi | `presentations/progress_report/` (terbaru: `Progress_Report_2_v5_2026-11-24.pptx`), `presentations/notes/` (`Naskah_Progress_Report_2_v5_2026-11-24.md`, `Penjelasan_Similarity_Search_v5_2026-11-24.md`), `presentations/generators/` | Narasi untuk Sensei |
| Gambar | `figures/` (kanonik), `experiments/figures/` (eksperimen, `process_log_<tgl>/`) | Diagram, bukti proses |
| Kode | `experiments/scripts/` (`vcf_jpt_filter_measure.py`, `clinvar_chr22_availability.py`, `maf_validation_check.py`, `maf_external_reference_check.py`, `jaccard_bfv_singlekey.py`, `terminal_capture.py`), `scripts/` | Eksperimen |
| Hasil | `experiments/results/` (`wp1_maf_REAL_2026-11-15/`, `clinvar_chr22_REAL_2026-11-15/`, `maf_validation_REAL_2026-11-24/`, `maf_external_reference_REAL_2026-11-24/`, `jaccard_bfv_singlekey_*` = SYNTHETIC) | Satu-satunya sumber angka |
| Data | `data/raw/` (VCF 1000G v5b, ClinVar GRCh37, gnomAD v2.1.1 chr22 — gitignored), `data/reference/`, `data/processed/` | Input |
| Review | `internal_review/reviews/` | Review independen |
| Naskah | `papers/C1_ICCE-TW_2027/`, `papers/J1_IEEE_Access/` (**belum dibuat**; Antigravity) | LaTeX |
| Orkestrasi | `research_management/` (`WORKPLAN.md`, `COORDINATOR_PLAYBOOK.md`, `STATUS.md`, `task_specs/`, `reports/`) | Brief & status |

## 3. Pembagian peran (sejak 2026-11-24, keputusan @avip Q11)
| Agen | Peran | Boleh menulis ke |
|---|---|---|
| **Claude** (koordinator + thread) | Perencanaan, kode eksperimen, benchmark, analisis, **semua `.pptx` dan gambar** | `experiments/`, `research_management/`, `presentations/`, `figures/`, `data/processed/` |
| **Antigravity — thread penulisan** | Dokumen kanonik root (`.md`), naskah C1/J1 (LaTeX) | root `.md`, `papers/` |
| **Antigravity — thread review** (`--model gemini-4-neon-xhigh`) | **Reviewer independen** hasil Claude (menggantikan GPT/Codex) | hanya `internal_review/reviews/` |
| ~~GPT/Codex~~ | Tidak dipakai lagi; hanya menyelesaikan tugas yang sudah berjalan | `internal_review/reviews/` |

Aturan silang: tidak ada agen yang mereview kerjanya sendiri. Hasil Claude → thread review Antigravity. Naskah/dokumen Antigravity → thread
Claude Opus baru (isi + angka cocok `experiments/results/*.json`). QA teknis oleh pembuat tidak menggantikan review.

## 4. Instruksi tetap
1. Angka hanya dari `experiments/results/` (sebut path); sitasi dari `CLAUDE.md` §4 atau `[PERLU VERIFIKASI]`.
2. Label `REAL` / `SYNTHETIC` selalu jelas; spike-in di atas latar REAL tetap `SYNTHETIC`. Hasil sintetik tidak masuk tabel C1 sebagai hasil akhir.
3. Notasi `CLAUDE.md` §3: q, x_i, |q|, Z_i, τ = a/b sebagai **parameter kueri** (jangan pernah "threshold agreed by hospitals").
   **Guard 2:** dengan |q|, |x_i| ≤ w dan a/b tereduksi, −2aw ≤ Z_i ≤ (b−a)w → wajib max(2aw, (b−a)w) ≤ (t−1)/2 (t = 1032193 bukan jaminan untuk sembarang a/b).
   **Filter MAF:** dilipat `min(f, 1−f) < 0,01`, lokus polimorfik di tier; carrier = alel minor. INFO/EAS_AF dan AF berasal dari sampel 1000G yang sama.
4. Lingkup: **C1** = single-key saja (pemegang kunci melihat Z_i; tanpa klaim privasi output, tanpa MPC/CKG/Fano).
   **J1** = 3-of-3 CKG → ⟦Z_i⟧ → **Enc2Share** + noise flooding (bukan "PCKS") → 1 bit MP-SPDZ (Mode A/B), Query Budget B
   (hanya membatasi jumlah jawaban), baseline MPC fungsi identik LAN/WAN. Offset Z_i dan rilis 1 bit **tidak** diklaim baru.
5. Struktur & versi: `CLAUDE.md` §5 (nama `<Topik>_v<N>_<YYYY-MM-DD>`, versi lama → `_archive/`, agen tidak menghapus).
   Pengecualian nama tetap: `COORDINATOR_PLAYBOOK.md`, `STATUS.md` (G-r), `WORKPLAN.md` (versi lama diarsipkan).
6. Data: hanya 1000G Phase 3 **v5b** chr22 + ClinVar GRCh37 + gnomAD v2.1.1 chr22 (publik). jMorp belum diunduh (syarat penggunaan, Q8). Tanpa data klinis (belum IRB).
7. Tidak ada commit/push/email/upload/submit tanpa izin eksplisit @avip.
8. Langkah pemrosesan penting → PNG di `experiments/figures/process_log_<tgl>/` lewat `experiments/scripts/terminal_capture.py`.
9. Laporan thread: apa yang dikerjakan, path keluaran, perintah verifikasi + hasil, hal belum selesai/ragu, usulan baris CLAUDE.md §7.

## 5. Paket kerja — alur lengkap dan status (per 2026-11-25)
Penomoran: hanya nomor WP (keputusan @avip Q15; istilah "Tahap" tidak dipakai lagi).

| WP | Agen | Isi | Bergantung | Selesai bila | Status |
|---|---|---|---|---|---|
| **LR1/LR2/REV1** | Antigravity / Claude / Codex | SLR expansion, gap C1/J1, validasi novelty + review | — | laporan + review | ✅ Selesai 12–15 Nov |
| **WP1** | Claude | MAF & \|x_i\| JPT/EAS/ALL × 4 filter × L | VCF v5b | tabel REAL | ✅ Selesai 15 Nov (`wp1_maf_REAL_2026-11-15/`) |
| **ClinVar** | Claude | Ketersediaan P/LP chr22 di 1000G | ClinVar GRCh37 | tabel REAL | ✅ Selesai 15 Nov (43 SNV) |
| **WP1-val** | Claude → review | Uji validitas MAF (INFO vs hitung ulang, identitas pool, MAC) + cek eksternal gnomAD | WP1 | hasil REAL + review | ✅ Selesai 24 Nov (REV4, review gnomAD, REV5/REV6). Terbuka: skrip gnomAD v2 dengan CHROM/build (Q13), parser (Q10) |
| **PR2** | Claude → review | Deck Progress Report 2 (v1 → v5) | WP1, WP1-val | lolos review | ✅ v5 siap dipresentasikan (REV6) |
| **WP2** | Antigravity review | Review matematika & kode (`experiments/scripts/`, sandbox) | — | `internal_review/reviews/review_math_code_<tgl>.md` | ⏳ Belum. Wajib sebelum WP4 |
| **WP3** | Antigravity review | Audit sitasi `CLAUDE.md` §4 + SLR + `literature/` | — | `internal_review/reviews/citation_audit_<tgl>.md` | ⏳ Belum. Wajib sebelum WP5 |
| **WP3b** | Antigravity penulisan | Audit konsistensi dokumen kanonik + slide | — | `research_management/reports/consistency_audit_<tgl>.md` | 🔄 Bagian faktual dikerjakan lewat sinkron dokumen kanonik 25 Nov |
| **WP1b** | Claude Opus → review | Matriks carrier `.npy`, aturan panel L (slot lokus ClinVar), buang rekam kosong ALL, spike-in S1 (k=20, SYNTHETIC) | G-a, G-b, G-c, G-l, G-m (+G-d) **dan "mulai"** | \|x_i\| = WP1; 0 vektor kosong | ⛔ Menunggu gerbang |
| **WP4a** | Claude Opus → review | Similarity PLAINTEXT: Jaccard (varian, gen bila G-e) vs Hamming (≡ SMC) vs cosine; ROC/AUC + PR per \|x_i\| & tier; ablation; split per individu & signature; kalibrasi τ | WP1b, G-e | τ + tabel akurasi berlabel | ⛔ Belum |
| **WP4** | Claude Opus → review | BFV single-key TenSEAL pada data REAL, t ∈ {65537, 1032193}, JPT/EAS × L | WP4a, WP2 | **0 mismatch** vs plaintext + latensi | ⛔ Belum (yang ada SYNTHETIC) |
| **WP5** | Antigravity + Claude gambar | Draf C1 LaTeX + 1 gambar pipeline | WP4, WP3, G-f | PDF, angka bertaut ke WP4 | ⛔ Belum |
| **WP6** | Antigravity review (bukan penulis WP5 → gunakan thread Claude bila naskah ditulis Antigravity) | Mock review 3 reviewer C1 | WP5 | laporan review | ⛔ Belum → gerbang G-j (submit) |
| **WP7** | Claude Opus → review | J1: 3 proses RS, CKG + Enc2Share + flooding, MP-SPDZ 1 bit Mode A/B, budget B, baseline MPC identik, LAN/WAN, Jaccard gen + S2 | WP4, G-g (uji kelayakan boleh paralel setelah izin), G-k | bit hybrid = bit plaintext; tabel biaya | ⛔ Belum |
| **WP8** | Antigravity penulisan; review Claude | Draf J1 (IEEE Access) + sinkron dokumen kanonik | WP7, WP3 | naskah + changelog | ⛔ Belum |

**Jadwal mundur (rencana, ke 29 Jan 2027):** WP1b ±5 Des → WP4a ±20 Des (WP2+WP3 sebelum ±31 Des) → WP4 ±8 Jan → WP5 ±18 Jan →
WP6 ±22 Jan → G-j ±25 Jan → submit 29 Jan. Jalur EMBC (24 Jan) maju ±5 hari; G-f paling lambat ±15 Des. Meleset > 3 hari → @avip diberi opsi.

## 6. Gerbang keputusan @avip
Daftar lengkap dan rekomendasi: `research_management/COORDINATOR_PLAYBOOK.md` §7 (G-a … G-r) dan board koordinator. Gerbang lama WORKPLAN v1:
(a) definisi MAF → **G-a**; (b) perbaikan dokumen kanonik setelah WP3b → **G-h/G-n/G-p**; (c) draf C1 sebelum submit → **G-j**.
Pertanyaan terbuka per 2026-11-25: Q8 (jMorp), Q10 (parser), Q13 (skrip gnomAD v2), Q14 (`external_unknown`).

## 7. Cara koordinator bekerja
Lihat `research_management/COORDINATOR_PLAYBOOK.md` §8. Ringkas: brief di `research_management/task_specs/<KODE>_<topik>.md` (`--body-file`);
QA teknis → review independen agen lain → STATUS.md → usulan commit → izin @avip → commit → resolve.
Model: Claude kode → `--model opus[1m] --effort high`; Claude kecil → `--model sonnet --effort high`;
Antigravity review → `--agent antigravity --model gemini-4-neon-xhigh`; Antigravity penulisan → `--agent antigravity --effort high`.
