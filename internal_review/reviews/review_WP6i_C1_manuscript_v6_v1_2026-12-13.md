# Review WP6i — Review Ringkas Naskah Induk C1 v6 (2026-12-13)

**Reviewer:** Thread review Antigravity independen (read-only; bukan penulis tambalan v6 maupun generator v7).
**Berkas direview:**
- `papers/C1_master_2027/C1_master_v6_2026-12-13.tex` (176 baris) + `README.md`
- `scripts/figures/generate_c1_figures_v7.py` + `experiments/results/c1_figures_v7_2026-12-13/{C1_figure_captions.tex,c1_figures_numbers.json}`
- Tabel ter-`\input` (tetap v5): `experiments/results/c1_tables_v5_2026-12-07/T1..T4.tex` (khususnya catatan `T2.tex` b. 25)
- Pembanding: `_archive/papers/C1_master_2027/C1_master_v5_2026-12-13.tex`, `scripts/figures/generate_c1_figures_v6.py`, `experiments/results/c1_figures_v6_2026-12-13/c1_figures_numbers.json`, brief `research_management/task_specs/PATCH_WP6h_C1_tiers_narrative_v6.md`.

**Batasan dipatuhi:** Hanya berkas laporan ini yang ditulis di dalam repositori; kompilasi dilakukan di `/tmp/wp6i_compile/` lalu dihapus; tidak ada perubahan berkas lain dan tidak ada commit.

---

## Vonis: **TERIMA** (0 Mayor, 3 Minor opsional)

Tambalan narasi *nested population tiers* (R1–R7) dan dua perbaikan minor WP6g terlaksana penuh tanpa mengubah satu pun angka hasil maupun gambar (321/321 angka identik; SVG/PDF/PNG v6 terverifikasi identik byte-per-byte oleh generator v7). Bahasa kausal antar tier di badan teks telah dinetralkan, aturan double-blind/anti-klaim/kode internal lolos, dan naskah terkompilasi rapi dalam **6 halaman** dengan **0 overfull**, **0 undefined**, dan metadata `Author` kosong.

---

## Ringkasan 6 Butir Pemeriksaan WP6i

| # | Aspek | Hasil | Rincian |
|---|---|---|---|
| (1) | R1–R7 + dua minor WP6g | **TUNTAS** | Semua 7 butir R1–R7 dan 2 perbaikan keterangan WP6g terlaksana tepat sasaran (rincian di bawah). |
| (2) | Diff angka hasil vs v5 & gambar 321/321 | **LOLOS** | 0 angka hasil berubah/hilang di `.tex` (hanya tambahan ukuran kohort `104/504/2,504` sesuai R2 dan penyatuan pengulangan `$c_i \ge 1$` di b. 145). `c1_figures_numbers.json` v7 vs v6: **321/321** identik (`0` selisih); generator v7 memeriksa byte-identical terhadap berkas v6. |
| (3) | Bahasa kausal antar tier & konsistensi istilah | **LOLOS** (catatan T2 di butir 5) | 0 kemunculan `denser`, `sparser`, `curbs`, `due to`, `scal*` di `.tex`/caption. Istilah *nested population tiers* konsisten (§V.1 b. 142, §VI b. 163), `$\text{JPT} \subset \text{EAS} \subset \text{ALL}$` tertulis (b. 142), `EAS` sebagai kondisi menengah tertulis (b. 142). `Because`/`explaining` di b. 163 menjelaskan mekanisme aljabar mode ketat $a \cdot w_{\min} > b$, bukan klaim kausal antar tier. |
| (4) | `$N = 104$/$504$/$2{,}504$` (b. 142) vs Tabel I (`2,478`/`2,503`) | **TIDAK MENYESATKAN** (nit m1) | Sesuai penyebut `N` pada kolom `N kept / N` Tabel I di halaman yang sama; namun simbol `$N$` di Tabel IIIB dan Fig. 3 merujuk rekam *setelah* Guard 1 (`2,478`/`2,503`), sehingga menambahkan `before Guard~1` lebih presisi (m1). |
| (5) | Catatan T2 `'for JPT (larger $|\mathbf{x}_i|$)'` (`T2.tex` b. 25) | **BERNUANSA KAUSAL** (nit m2) | Parentesis `(larger $|\mathbf{x}_i|$)` tersirat sebagai penyebab tunggal ketidaksesuaian JPT, padahal $\tau$ dan komposisi panel ikut berubah (confounded, R5). Usul: hapus parentesis bila tabel diperbarui ke v6 (m2). |
| (6) | Aturan & kompilasi | **LOLOS** | Double-blind, tanpa nama venue/kode internal/klaim novel/`"threshold agreed by hospitals"`. Kompilasi `TEXINPUTS=.:../../:`: **6 halaman**, `Author:` kosong, **0 Overfull**, **0 Undefined**, **0 BibTeX warning** (6 `Underfull \vbox` kosmetik; hlm. 6 makin rapi: Acknowledgment menutup kol. 1, References `[1]`–`[19]` mengisi kol. 2 dengan ~110 pt sisa). |

---

## Rincian Verifikasi

### (1) Pelacakan R1–R7 & Minor WP6g
- **R1 (`C1_master_v6_2026-12-13.tex` b. 142):** `uses three \emph{nested population tiers}, $\text{JPT} \subset \text{EAS} \subset \text{ALL}$, from one 1000G chr22 v5b VCF \cite{thousandgenomes2015}; they are neither independent cohorts nor replications.` — Tuntas.
- **R2 (b. 142):** `The tiers provide distinct experimental conditions (database size $N = 104$/$504$/$2{,}504$, population composition, and carrier sparsity, median $|\mathbf{x}_i| = 6$--$125$) for assessing retrieval, cost, and leakage.` — Tuntas.
- **R3 (b. 142):** `EAS is an intermediate condition between the homogeneous JPT and the larger, more diverse ALL.` — Tuntas.
- **R4 (b. 145, 168):** Menghapus `on sparse EAS/ALL`, `curbs FPR`, `on denser JPT` (b. 145 kini: `disagree on $0.8$--$1.9\%$ of test pairs in the EAS and ALL tiers and on $14.5$--$28.0\%$ in the JPT tier, where the FPR at $L = 8{,}192$ is $0.41$ vs.\ $0.72$, respectively`) dan mengganti `on sparse tiers` $\to$ `on the EAS and ALL tiers` (b. 168). — Tuntas.
- **R5 & R6 (b. 163):** `Database size, population composition, and panel change together across the nested population tiers (confounded), so tier differences support no causal claim; per-ancestry analysis is left to supplementary follow-up work.` (0 angka per-ancestry). — Tuntas.
- **R7 (b. 55, 62–71):** Abstrak (101 kata, $\le 7$ angka) dan Pendahuluan identik 100% dengan v5. — Tuntas.
- **WP6g m1 & m2 (`generate_c1_figures_v7.py` b. 665, 672; `experiments/results/c1_figures_v7_2026-12-13/C1_figure_captions.tex` b. 2, 4):** Fig. 1 kini menulis `and the KH decrypts $Z_i$ and releases only the match bit(s)`; Fig. 3 kini menulis `Time per query against records $N$ scanned (log--log):` (terverifikasi visual di PDF hlm. 2 dan hlm. 4). — Tuntas.

### (2)–(5) Analisis Khusus: Bahasa Kausal, Notasi `$N$`, dan Catatan Tabel II
- **Audit kata kausal di badan teks:**
  - `Because calibrated $\tau$ lies in the $c_i \ge 1$--$2$ regime on sparse panels, matches overlap the $c_i \le 1$ probes blocked by strict $a \cdot w_{\min} > b$, explaining recall collapse` (b. 163): menjelaskan mekanisme aljabar aturan ketat pada rezim ambang kecil, **bukan** klaim kausal antar tier.
  - `Paillier per-record cost grows with $|\mathbf{x}_i|$` (keterangan Fig. 3 & catatan Tabel III): fakta kompleksitas deterministik produk $\prod_{j \in \mathrm{supp}(\mathbf{x}_i)} C_j$, bukan klaim kausal populasi.
  - `the larger, more diverse ALL` (b. 142): deskripsi faktual definisi tier sesuai R3.
- **Analisis `$N = 104$/$504$/$2{,}504$` (b. 142) vs Tabel I (`2,478`/`2,503`):** Tidak menyesatkan karena tepat di atas §V.1 pada halaman 2 terdapat Tabel I dengan kolom `N kept / N` (`2,478 / 2,504` dan `2,503 / 2,504`) dan kolom `Empty records dropped` (`26` dan `1`), serta §IV b. 115 sudah menyebut `dropping empty rows`. Namun karena Tabel IIIB dan Fig. 3 memakai simbol `$N$` untuk jumlah rekam *setelah* Guard 1 (`2,478`/`2,503`), sedikit pemolesan frasa di b. 142 akan menutup ambiguitas kecil (m1).
- **Analisis catatan Tabel II (`experiments/results/c1_tables_v5_2026-12-07/T2.tex` b. 25):** Frasa `on 14.5--28.0\% for JPT (larger $|\mathbf{x}_i|$)` memang memberi kesan penjelasan kausal satu-faktor, sementara ketidaksesuaian $I(Z_i \ge 0)$ vs $I(c_i \ge 1)$ bergantung bersama pada $(|\mathbf{q}| + |\mathbf{x}_i|)$ dan ambang terkalibrasi $\tau = a/b$, dan antar tier ukuran/komposisi/panel saling *confounded* (R5). Tidak cukup berat untuk menahan penerimaan karena §V.2 dan §VI sudah eksplisit menolak klaim kausal dan brief WP6h menetapkan tabel v5 tidak diubah pada putaran ini; namun sangat dianjurkan dibersihkan bila generator tabel disentuh lagi (m2).

---

## Temuan Mayor
Tidak ada (**0 Mayor**).

---

## Temuan Minor (Opsional / Non-Pemblokir)

- **m1 — Presisi simbol `$N$` di §V.1 (`C1_master_v6_2026-12-13.tex` b. 142).** Ganti `database size $N = 104$/$504$/$2{,}504$` menjadi `cohort size $104$/$504$/$2{,}504$, before Guard~1` (atau `database size $N = 104$/$504$/$2{,}504$ before dropping empty rows`) agar selaras persis dengan `$N = 2{,}478$/$2{,}503$` pada Tabel IIIB dan Fig. 3.
- **m2 — Parentesis bernuansa kausal di catatan Tabel II (`experiments/results/c1_tables_v5_2026-12-07/T2.tex` b. 25).** Bila generator tabel diperbarui ke v6, hapus `(larger $|\mathbf{x}_i|$)` sehingga berbunyi `...for EAS and ALL and on 14.5--28.0\% for JPT.` (atau rujuk deskriptif `median $|\mathbf{x}_i|$ 61--125 in Table~\ref{tab:c1-t1}` tanpa nada kausal).
- **m3 — Higiene arsip berkas versi lama sebelum commit.** Berkas tergantikan (`figures/C1_*_v4*`, `figures/C1_Architecture_Threat_Model_v5*`, `scripts/figures/generate_c1_figures_v{4,5,6}.py`, `experiments/results/c1_figures_v6_2026-12-13/`) masih di folder kerja; arsipkan ke `_archive/` saat finalisasi sesuai `CLAUDE.md` §5D.3.

---

## Tambahan Pemeriksaan (2026-12-13 — Klaim Lintas-Ancestry & Proporsionalitas Discussion)

- **Klaim *ancestry fairness* / *ancestry-independent performance* / generalisasi lintas ancestry:** **LOLOS (0 kemunculan)** pada `C1_master_v6_2026-12-13.tex`, `T1..T4.tex`, `C1_figure_captions.tex`, dan 4 SVG v6. Kata `bias` (b. 145) hanya merujuk `size bias of Hamming`; penyebutan `East Asian`/`all-population` (b. 55) dan `homogeneous JPT`/`larger, more diverse ALL` (b. 142) bersifat deskriptif murni, disertai penolakan eksplisit terhadap klaim replikasi/kohort independen (b. 142) dan klaim kausal antar tier (b. 163).
- **Proporsionalitas keterbatasan per-ancestry di Discussion (b. 163):** Kalimat `Database size, population composition, and panel change together across the nested population tiers (confounded), so tier differences support no causal claim; per-ancestry analysis is left to supplementary follow-up work.` sudah **proporsional** terhadap lingkup studi sistem/keamanan 6 halaman (jujur menyatakan keterbatasan tanpa *overclaim* maupun angka tambahan).
- **m4 (opsional, non-pemblokir — b. 163):** Kata `supplementary` pada `supplementary follow-up work` dapat ditafsirkan reviewer sebagai lampiran pendamping paper ini; jika tidak ada suplemen, menggantinya menjadi `future work` (mis. `stratified per-ancestry evaluation is left to future work`) lebih jernih dan tegas bahwa kinerja/kebocoran per ancestry belum dievaluasi di sini.
- **Vonis tetap: TERIMA** (0 Mayor, 4 Minor opsional).
