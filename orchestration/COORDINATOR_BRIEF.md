# Brief Koordinator Ghostex — Riset PhD *Encrypted Similar-Patient Search for Rare Disease*

> Dibaca oleh sesi **koordinator** (Claude Opus) di Ghostex. Pemilik riset: `@avip`.
> Berkas ini milik bersama semua agen (Claude, Antigravity, GPT/Codex) dan dirujuk dari
> `AGENTS.md`, `CLAUDE.md` §5, dan `.agents/rules/project-context.md`.

## 0. Dua mesin, satu repo
- **Linux (mesin Ghostex ini):** `/home/vipkas/Documents/doctoral` — tempat koordinator dan semua thread berjalan.
- **Windows PC:** `C:\Users\ubvip\Documents\1 okadai\doctoral` — salinan terpisah (clone lain).
- Keduanya clone dari `github.com/avipfirdaus/doctoral` dan hanya tersinkron lewat git. Path `C:\...\doctoral\X`
  di dokumen lama berarti `<root repo>/X`; di sini pakai path Linux, jangan membuat folder `C:\...`.
- Sebelum memulai WP, cek `git status` dan `git log -1`; jika `@avip` baru bekerja di Windows, minta ia push dulu
  (dan setelah WP selesai, hasil di Linux baru terlihat di Windows setelah commit + push yang ia setujui).
- Jika nanti PC Windows disambungkan ke Ghostex (Settings > Remote), thread yang butuh Windows (mis. PowerPoint)
  bisa dijalankan di sana dengan `--computer <nama>`; saat ini belum ada komputer tersambung.

## 1. Tujuan (goal)
Menyelesaikan target wajib Tahun 1: **C1 (IEEE ICCE-TW 2027, 2 halaman, deadline 29 Jan 2027)**
dan **J1 (IEEE Access, submit ≤ Mar 2027)** — dengan hasil eksperimen nyata, sitasi terverifikasi,
dan tanpa satu pun angka atau referensi yang dikarang.

## 2. Inventaris repo (semua agen membaca dari sini)
| Kelompok | Path | Fungsi |
|---|---|---|
| Sumber kebenaran | `CLAUDE.md`, `AGENTS.md`, `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md` | Notasi, protokol 7 langkah, roadmap, sitasi jangkar |
| Aturan agen | `.agents/rules/project-context.md` (Antigravity), `AGENTS.md` (Codex/Antigravity), `CLAUDE.md` (Claude) | Aturan lokasi berkas & sinkronisasi |
| Skill | `.claude/skills/` (Claude) dan `.agents/skills/` (Antigravity/Codex) — `fhe-genomic-protocol`, `phd-publication-roadmap` | **Harus identik**; ubah keduanya bersamaan |
| SLR & teori | `SLR_Research_Gap_Analysis.md`, `SLR_dan_Roadmap_PhD_3Tahun.md`, `MODUL_BELAJAR_FROM_SCRATCH.md` | Gap G1–G6, Theorem 1, matriks SOTA |
| Draf literatur Feynman | `feynman/papers/genomic-similar-patient-fhe.md`, `feynman/outputs/privacy-preserving-genomic-data*.md`, `feynman/outputs/.drafts/`, `feynman/papers/*.pdf` | Bahan related work (perhatikan: draf lama memakai Hamming — harus diselaraskan ke Jaccard) |
| Presentasi | `presentations/proposal/`, `presentations/progress_report/` (versi terbaru: `Progress_Report_1_v2_2026-11-10.pptx`), `presentations/notes/`, `presentations/generators/` | Narasi untuk pembimbing |
| Gambar | `figures/` (kanonik), `claude_workspace/figures/` (eksperimen) | Diagram pipeline |
| Kode bersama | `scripts/sandbox/fhe_genomic_sandbox.py`, `scripts/figures/generate_*.py` | Sandbox plaintext & pembuat diagram |
| Eksperimen Claude | `claude_workspace/scripts/`, `claude_workspace/outputs/` (audit, hasil BFV sintetik, catatan Pratapa & Essex) | Kode & angka |
| Data | `data/reference/` (panel), `data/raw/` (VCF, gitignore), `data/processed/chr22_csv/` (CSV), `.npy` ke `data/processed/` | Input 1000G |
| Review GPT/Codex | `codex_workspace/reviews/` | Laporan review independen |
| Naskah | `papers/C1_ICCE-TW_2027/`, `papers/J1_IEEE_Access/` | LaTeX C1/J1 (dikelola Antigravity) |
| Orkestrasi | `orchestration/COORDINATOR_BRIEF.md`, `orchestration/briefs/`, `orchestration/STATUS.md` | Brief & status lintas agen |

## 3. Pembagian peran agen
| Agen (id Ghostex) | Peran | Boleh menulis ke |
|---|---|---|
| **Claude** (`claude`, koordinator + thread) | Perencanaan, kode eksperimen (TenSEAL/OpenFHE/MP-SPDZ), benchmark, analisis Fano/entropi, **semua `.pptx` dan semua gambar/diagram** | `claude_workspace/`, `orchestration/`, `presentations/`, `figures/` |
| **Antigravity** (`antigravity`) | Dokumen kanonik (Markdown), naskah C1/J1 (LaTeX IEEE), sinkronisasi `feynman/` → naskah. **Tidak membuat `.pptx` atau gambar** — minta ke Claude, rujuk lewat path | root (`.md`), `papers/` |
| **GPT / Codex** (`codex`) | Reviewer independen & red-team: matematika, kode, sitasi/DOI, simulasi reviewer IEEE | **hanya** `codex_workspace/` (read-only di tempat lain) |

Aturan silang: tidak ada agen yang memeriksa pekerjaannya sendiri. Kode Claude → direview Codex.
Naskah Antigravity → direview Codex (isi) + Claude (angka cocok dengan `claude_workspace/outputs/*.json`).

## 4. Instruksi tetap (standing instructions)
1. **Jangan mengarang.** Setiap angka di naskah/slide harus berasal dari berkas di `claude_workspace/outputs/`
   (sebut path-nya). Setiap sitasi harus ada di CLAUDE.md §4 atau diverifikasi lewat DOI; jika belum,
   tandai `[PERLU VERIFIKASI]`.
2. **Data sintetik vs asli** selalu dilabeli jelas. Hasil sintetik tidak boleh masuk tabel C1 sebagai hasil akhir.
3. Notasi wajib CLAUDE.md §3 (q, x_i, |q|, Z_i, t = 1032193, Guard 1 & 2, a/b sebagai parameter kueri —
   jangan pernah menulis "threshold agreed by hospitals").
4. Lingkup bersih: C1 = single-key saja (tanpa MPC/CKG/Fano). J1 = 3-of-3 CKG + PCKS + edaBits + bound + benchmark.
5. **Struktur & versi:** ikuti CLAUDE.md §5 — tiap jenis berkas satu folder, nama `<Topik>_v<N>_<YYYY-MM-DD>`, versi baru = berkas baru, versi lama dipindah ke `_archive/` (tidak dihapus).
6. **Sinkronisasi:** setiap milestone/keputusan baru → perbarui `CLAUDE.md` (aturan `.agents/rules`), dan bila
   menyentuh skill, ubah `.claude/skills/` **dan** `.agents/skills/` bersamaan (cek `diff -r`). Catat di `orchestration/STATUS.md`.
7. Tidak ada `git commit/push`, email, upload, atau submit ke venue tanpa persetujuan eksplisit `@avip`.
8. Data klinis nyata tidak disentuh (belum ada IRB). Hanya 1000G Phase 3 + ClinVar publik.
9. Thread yang menyentuh berkas yang sama berjalan berurutan; pakai `--worktree` hanya untuk kode paralel.
10. Laporan thread wajib berisi: apa yang dikerjakan, path berkas keluaran, perintah verifikasi + hasilnya,
   dan hal yang belum selesai/diragukan.

## 5. Paket kerja awal (urutan & ketergantungan)
Status per 10 Nov 2026: benchmark BFV single-key baru pada data **sintetik**
(`claude_workspace/outputs/jaccard_bfv_singlekey_results_2026-10-26.md`); VCF asli Chr22 belum ada di repo
(hanya CSV di `data/processed/chr22_csv/`); definisi MAF final belum diputuskan.

| WP | Agen | Tugas | Bergantung | Selesai bila |
|---|---|---|---|---|
| WP1 | Claude | VCF Chr22 + `vcf_jpt_filter_measure.py` untuk `JPT`/`EAS`/`ALL`; rekomendasi definisi MAF | — | Tabel \|x_i\| per tier/filter di `claude_workspace/outputs/` |
| WP2 | Codex | Review matematika & kode (`claude_workspace/scripts/`, `scripts/sandbox/fhe_genomic_sandbox.py`, Theorem 1) | — | `codex_workspace/reviews/codex_review_math_code_<tgl>.md` |
| WP3 | Codex | Audit sitasi CLAUDE.md §4 + 15 paper SLR + referensi di `feynman/` | — | `codex_workspace/reviews/codex_citation_audit_<tgl>.md` |
| WP3b | Antigravity | Audit konsistensi dokumen kanonik + `feynman/` + slide terhadap CLAUDE.md (Hamming vs Jaccard, angka, path); **hanya laporan dulu** | — | `orchestration/reports/antigravity_consistency_<tgl>.md` |
| WP4 | Claude | Benchmark BFV single-key pada matriks **asli** JPT & EAS, L∈{4096,8192}; perbaiki temuan WP2 | WP1, WP2 | JSON + MD di `claude_workspace/outputs/`, 0 mismatch |
| WP5 | Antigravity + Claude | Draf C1 2 halaman (IEEE LaTeX) di `papers/C1_ICCE-TW_2027/` (Antigravity); 1 gambar pipeline di `figures/` (Claude) | WP4, WP3 | PDF terkompilasi, angka bertaut ke path WP4 |
| WP6 | Codex | Simulasi 3 reviewer IEEE ICCE-TW atas draf C1 | WP5 | `codex_workspace/reviews/codex_C1_mock_review_<tgl>.md` |
| WP7 | Claude | Prototipe J1: OpenFHE multiparty BFV 3-of-3 (CKG + PCKS) + MP-SPDZ edaBits; benchmark LAN/WAN vs MP-SPDZ murni | WP4 | Skrip + log di `claude_workspace/` |
| WP8 | Antigravity | Draf J1 (IEEE Access) di `papers/J1_IEEE_Access/` + sinkronisasi dokumen kanonik & skill (slide/gambar oleh Claude) | WP7, WP3 | Naskah + changelog |

Gerbang persetujuan `@avip`: (a) setelah WP1 — definisi MAF; (b) setelah WP3b — perbaikan dokumen kanonik
mana yang dijalankan; (c) setelah WP5/WP6 — draf C1 sebelum submit.

## 6. Cara koordinator bekerja
- Mulai WP1, WP2, WP3, WP3b paralel (berkas keluaran berbeda). Tunggu laporan, jangan polling.
- Model: thread Claude kode → `--model opus[1m] --effort high`; Codex → `--agent codex --effort high`;
  Antigravity → `--agent antigravity --effort high`.
- Brief tiap thread: `orchestration/briefs/WPn_<nama>.md`, dikirim dengan `--body-file`.
- Setiap laporan thread → perbarui `orchestration/STATUS.md` (WP, agen, status, path keluaran, keputusan).
- Catat keputusan `@avip` dengan `ghostex coordinator remember` dan di `STATUS.md`.
- Ringkas ke `@avip` dalam Bahasa Indonesia: selesai apa, angka kunci (dengan path), apa yang menunggu keputusannya.
