# Brief PR2c — Uji validitas MAF + Penjelasan v3 + Deck/Naskah PR2 v3

> Pemilik riset: `@avip`. Dibuat 2026-11-24 oleh koordinator (sesi Ghostex `S0h:P55ww:G734p`).
> Sumber permintaan: anotasi @avip pada `presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md` (2026-11-24)
> dan review Codex REV3 `internal_review/reviews/review_PR2_deck_v1_2026-11-24.md`.
> Kerjakan tiga bagian **berurutan** (A → B → C). Selesaikan semuanya, lalu laporkan sekali.
> Aturan proyek: `CLAUDE.md` §3–§6 dan `AGENTS.md`. Tidak ada commit/push/kirim. Jangan ubah CLAUDE.md (usulkan baris §7 di laporan).
> Hasil Anda akan direview Codex (agen lain) setelah selesai; jangan menilai kerja sendiri sebagai "sudah direview".

## Bagian A — Uji validitas definisi MAF (REAL, baca-saja terhadap data mentah)

Tujuan: memberi bukti untuk gerbang G-a (definisi MAF: usulan JPT/EAS → A1 `INFO/EAS_AF<0.01`, ALL → A2 `INFO/AF<0.01`).
Input: `data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz` (gitignored, sudah ada; jangan diubah),
panel `data/reference/integrated_call_samples_v3.20130502.ALL.panel`. `bcftools` tidak terpasang; pakai Python (boleh numpy).
Skrip baru: `experiments/scripts/maf_validation_check.py` (jangan memakai mode default `vcf_jpt_filter_measure.py` — ia menanam signature).

Uji minimal (SNP biallelic saja, seperti WP1):
1. **INFO vs hitung ulang:** hitung AF dari genotipe untuk EAS (504) dan ALL (2.504); bandingkan dengan `INFO/EAS_AF` dan `INFO/AF`
   (selisih maks, jumlah lokus berbeda > pembulatan). Tujuannya membuktikan apakah INFO = sampel yang sama (bukan referensi eksternal).
2. **Identitas pool, bukan hanya jumlah:** bandingkan **daftar lokus** pool A1 vs B (EAS) dan A2 vs B (ALL); laporkan irisan/selisih.
   (Codex REV3 PENTING 5: jumlah sama belum membuktikan himpunan identik.)
3. **AF vs MAF:** berapa lokus dengan AF > 0,5 (alel minor = REF) dan bagaimana filter menanganinya.
4. **Resolusi:** distribusi MAC (minor allele count) lokus terpilih per tier — fraksi singleton/doubleton, terutama JPT dengan A1.
5. **Keterbatasan:** cek eksternal (gnomAD EAS, ToMMo jMorp 54KJPN) **tidak** dijalankan karena butuh unduhan baru — tulis sebagai
   usulan dengan perkiraan ukuran unduhan; jangan mengunduh tanpa izin @avip.
Run ALL bisa ±46 menit di Python murni: jalankan di background dan tunggu notifikasinya; jangan mengakhiri turn sambil menunggu tanpa
mengatakannya. Keluaran: `experiments/results/maf_validation_REAL_2026-11-24/` (`.md` + `.json`), transkrip + PNG proses di
`experiments/figures/process_log_2026-11-24/` lewat `experiments/scripts/terminal_capture.py`. Label REAL.

## Bagian B — `Penjelasan_Similarity_Search_v3_2026-11-24.md`

Buat v3 dari v2 (`presentations/notes/Penjelasan_Similarity_Search_v2_2026-11-18.md`); v2 → `_archive/presentations/notes/`
(berkas tidak terlacak git → `mv` biasa). Jangan menghapus isi v2 yang masih benar. Jawab anotasi @avip (bahasa Indonesia; "bahasa bayi" =
analogi sehari-hari tanpa rumus, lalu boleh diikuti versi teknis singkat):
1. **(baris ±121) Vektor 0/1 sepanjang L:** jelaskan *kenapa* L = 4096 atau 8192 (slot SIMD BFV n = 8192 sebagai matriks 2×4096 —
   `CLAUDE.md` §3C; satu pasien = satu ciphertext; L = 100.000 butuh 13 ciphertext) dan kenapa biner carrier (0/0 → 0; 0/1, 1/1 → 1).
2. **(±134–135) "Ukuran tas" WP1:** bahasa bayi untuk median 125 / maksimum 238 / batas 500. Angka hanya dari `experiments/results/wp1_maf_REAL_2026-11-15/`.
3. **(±141–142) Kenapa perlu pasien kasus tiruan (spike-in):** bahasa bayi. Sertakan koreksi REV3: 70–100% = peluang penanaman per lokus
   (bukan penetrans klinis terukur); "orang sehat" → deskripsikan data 1000G apa adanya (tanpa fenotipe penyakit, bukan "dijamin sehat");
   k = 20 dan satu/multi-gen = usulan bersyarat (gerbang G-c, G-m: 43 SNV P/LP total, bukan 20 per gen).
4. **(±190–196) Pelajaran tabel → baseline pemilihan Jaccard:** sorot dan perdetail sebagai **alasan memilih Jaccard** (Jaccard vs
   Hamming ≡ SMC pada L tetap vs cosine): bias ukuran |x| pada Hamming (bukan "inflasi 0-0", `CLAUDE.md` §7 2026-11-12), depth 1 untuk
   Jaccard vs cosine butuh lebih dalam, tetap berlabel "Illustration (hand calculation), not a result", dan bahwa pilihan akhir dibuktikan
   oleh ROC/PR di Tahap 1 (belum dijalankan).
5. **(±244) Kenapa BFV, bukan yang lain:** bandingkan singkat BFV vs BGV (setara untuk integer eksak; pilihan library), CKKS (aproksimasi,
   tidak cocok untuk tanda Z yang eksak), TFHE (gerbang per bit, tanpa SIMD ribuan slot). Sumber: `CLAUDE.md` §3, `SLR_Research_Gap_Analysis.md` §1(a).
   Sitasi hanya dari `CLAUDE.md` §4 atau `[PERLU VERIFIKASI]`.
6. **(±252–255) Catatan jujur C1:** dinilai baik oleh @avip — pertahankan.
7. **(±272) Definisi MAF:** bahasa bayi *kenapa* perlu definisi MAF, *bagaimana* caranya (A1/A2/B/C), dan *bagaimana menguji validitasnya*
   — rangkum hasil Bagian A dengan path. Nyatakan jujur: EAS_AF/AF dihitung dari sampel 1000G yang sama (bukan referensi independen) bila
   Bagian A membuktikannya.
Juga terapkan koreksi REV3 yang menyentuh isi metode: syarat Guard 2 yang benar (lihat C.1), C1 vs J1 (C1: pemegang kunci membaca Z;
1 bit = target J1), dan satu signature vs split berdasarkan signature.

## Bagian C — Deck + naskah PR2 v3

Terapkan "Perbaikan wajib sebelum presentasi" 1–6 dari `internal_review/reviews/review_PR2_deck_v1_2026-11-24.md`, ditambah ringkasan
hasil Bagian A (1 slide atau ganti isi slide MAF) dan isi Bagian B yang relevan:
1. **Guard 2 (KRITIS):** hapus klaim "t = 65.537 aman karena |Z| ≤ (a+b)·500". Tulis syarat eksplisit: |q|, |x_i| ≤ w, τ = a/b tereduksi
   dengan penyebut dibatasi, −2aw ≤ Z_i ≤ (b−a)w, uji `max(2aw, (b−a)w) ≤ (t−1)/2`; contoh τ = 1/20, w = 500 → [−1.000, 9.500] aman untuk
   65.537; contoh τ = 1/100 gagal. "0 mismatch" = target, bukan hasil.
2. Pisahkan keluaran/privasi C1 dan J1 (slide 11–14, 20); batasi klaim "safe".
3. Selaraskan signature/split/kontrol (slide 15, 18, 21).
4. Perbaiki rentang median: JPT 47–166, semua tier 6–166 (slide 8, naskah baris 18); ±46 menit → beri bukti waktu atau tandai estimasi.
5. Koreksi narasi filter referensi (EAS_AF/AF dari sampel yang sama), klaim klinis (label skema ilustratif), cosine (baseline plaintext di C1,
   implementasi terenkripsi belum ditetapkan), samakan daftar keputusan slide 9/21/naskah (sebut "rekam kosong ALL dibuang", bukan "ALL dibuang").
6. Render semua slide ke PNG (`soffice --headless`), cek overflow — terutama slide 6 dan 14.
Berkas: `presentations/progress_report/Progress_Report_2_v3_2026-11-24.pptx` dan `presentations/notes/Naskah_Progress_Report_2_v3_2026-11-24.md`;
v2 keduanya → `_archive/` path yang sama (`mv` biasa, tidak terlacak). Bump konstanta OUT di `presentations/generators/build_progress_report_2_wp1.js`
(jangan buat generator paralel). Bahasa dan tema sama dengan v2.

## Laporan akhir (sekali, setelah A–C)
- Tabel hasil Bagian A (angka + path), kesimpulan untuk G-a.
- Daftar anotasi 1–7 → bagian v3 yang menjawabnya.
- Daftar perbaikan REV3 1–6 → slide yang berubah; path PNG render.
- Perintah verifikasi + hasilnya; hal yang belum selesai/ragu; usulan baris CLAUDE.md §7.
