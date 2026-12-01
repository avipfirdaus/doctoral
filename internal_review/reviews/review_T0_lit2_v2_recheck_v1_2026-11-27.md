# REV14b — Cek ulang T0 / WP-LIT2 v2 (penutupan temuan REV14), v1, 2026-11-27

**Yang dicek:** `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` (366 baris; v1 sudah di `_archive/literature/notes/`).
**Acuan:** review saya sebelumnya `internal_review/reviews/review_T0_lit2_v1_2026-11-27.md` (M1–M4, m1–m10, Tabel B #24).
**Reviewer:** thread Claude G113r (bukan penulis). Read-only; satu keluaran ini. Tidak commit/push.
**Cara cek (2026-11-27):** baca v2 seluruhnya; Crossref untuk 5 DOI baru; abstrak OpenAlex untuk kelimanya; teks penuh Europe PMC `PMC11657510` (SQUiD);
cek ulang teks penuh/halaman render yang sudah saya unduh di REV14 (EdalatNejad, Salem Fig. 3, Pratapa Fig. 2, Titus);
`research_management/reports/security_refocus_proposal_v5_2026-11-27.md` (tabel kebijakan, baris 150–165).

---

## Putusan: **TERIMA DENGAN REVISI MINOR** (tidak perlu review ulang)

- **M1–M4 tertutup.** Klaim yang dulu berlebihan sudah dihapus atau dipersempit, dan alasan M4 (rentang nilai, bukan jumlah lokus) sudah benar di semua tempat.
- **m1–m10 dan Tabel B #24 tertutup.** Saya cek per baris (tabel B di bawah).
- **Lima DOI baru untuk M1 benar** (judul, penulis, venue, volume cocok di Crossref).
  Isinya mendukung klaim "komputasi kemiripan terenkripsi di cloud sudah terbit". Namun hanya dua yang persis "HE dengan kedua sisi terenkripsi di cloud": Kim & Lauter 2015 dan SQUiD 2024.
  Zhu 2022 dan Gong 2025 bukan HE, dan abstrak Namazi tidak menyebut cloud (N1).
- **Tiga klaim C1 di §5.3 tidak lagi berlebihan sebagai klaim kebaruan.** Masih ada empat ketidaktepatan kecil di rumusannya (N2–N4, N6): satu soal letak penegakan kebijakan, satu soal batas lantai τ_min, dan dua soal kualifikasi.
  Semuanya bisa diperbaiki penulis tanpa review ulang.

Tidak ada temuan kritis atau mayor baru.

---

## A. Temuan baru (bernomor)

### Minor

**N1 — Lima karya M1 dikelompokkan terlalu seragam** (§5.1 #5 baris 253; §5.3 #1 baris 266).
- Baris 253 menulis bahwa keenam karya melakukan "komputasi kemiripan genomik dengan kedua sisi terenkripsi di cloud menggunakan HE lattice/hibrida". Hasil cek isi:
  - **Kim & Lauter 2015**: abstrak mendukung penuh ("all the computations can be performed in an untrusted cloud without requiring the decryption key …
    privately compute the Hamming distance and approximate Edit distance between encrypted DNA sequences"; BGV dan YASHE).
  - **SQUiD 2024**: **teks penuh mendukung penuh**, lebih kuat daripada label `hanya abstrak / metadata` di v2.
    Keterangan Fig. 4D (PMC11657510): "The target patient's genome is encrypted with the owner's public key when it is sent to the public cloud".
    DB juga terenkripsi di cloud (BGV, HElib), dan kuerinya adalah *similarity query* (L2² → jumlah pasien serupa dengan/tanpa penyakit).
    Ini contoh tandingan paling dekat dengan C1: kemiripan pasien, kedua sisi terenkripsi, cloud publik.
  - **Namazi 2025**: abstrak hanya menyebut MK-HE untuk "multiparty tests … operations involving multiple databases". Abstrak tidak menyebut cloud tak tepercaya.
    Teks penuh tidak saya buka; Europe PMC XML hanya memberi metadata.
  - **Zhu 2022**: indeks Bloom filter bermasker PRF + AES + CP-ABE di cloud. **Bukan HE.**
  - **Gong 2025**: SSE + GE-Tree atas sekuens terenkripsi ("secure under selective chosen-plaintext attacks"). **Bukan HE.**
- Pengelompokan ini sebagian berasal dari M1 saya sendiri di REV14, yang juga mendaftar keenamnya tanpa membedakan primitifnya.
- Usulan: tulis per karya, misalnya "kedua sisi terenkripsi di cloud dengan HE lattice: Kim & Lauter 2015, SQUiD 2024 (Fig. 4D);
  pencarian kemiripan terenkripsi di cloud dengan primitif lain: Zhu 2022 (Bloom filter + PRF), Gong 2025 (SSE); multi-RS MK-HE: Namazi 2025".
  Naikkan kedalaman baca SQUiD menjadi `teks penuh (keterangan Fig. 4D, PMC11657510)`, dan jadikan SQUiD rujukan utama M1 di naskah C1.

**N2 — §5.3 #1: tidak semua bagian "paket kebijakan" berada di dalam satu sirkuit BFV depth 1** (baris 266).
- Kalimatnya menaruh "lantai (w_min, τ_min > 1/w_min) + budget B" di dalam "satu sirkuit SIMD BFV depth-1 atas DB terenkripsi di cloud".
  Menurut tabel kebijakan di `security_refocus_proposal_v5` (baris 154–160), hanya dua hal yang ada di sirkuit:
  hitung ulang |q| (cloud, rotasi) dan γ untuk cek biner (pt×ct + ct×ct).
  Tiga hal lain dikerjakan pemegang kunci di luar sirkuit:
  - w_min ≤ |q| ≤ w_max: perbandingan **plaintext** setelah |q| didekripsi.
  - τ_min: cek plaintext atas a/b, yang memang publik.
  - B: pencacah per klinisi.
  Reviewer kripto akan menangkap ini karena BFV depth 1 tidak bisa membandingkan |q| dengan w_min.
- Dua perbaikan kecil di kalimat yang sama:
  - "paket kebijakan kueri **lengkap**" → hapus "lengkap".
  - "hitung ulang |q| memakai 13 rotasi yang sama" → "memakai kunci rotasi yang sama; 12 rotasi (L = 4096) atau 12 + 1 automorfisme (L = 8192) per kueri", sesuai v5 baris 156.
- Usulan rumusan: "… sirkuit BFV depth 1 (⟦Z_i⟧, hitung ulang ⟦|q|⟧, ⟦γ⟧) ditambah cek plaintext di pemegang kunci (γ = 0, w_min ≤ |q| ≤ w_max, τ ≥ τ_min, pencacah B)".

**N3 — §5.3 #2: batas lantai τ_min belum disebut, dan analisis yang belum dikerjakan ditulis sebagai kontribusi** (baris 268–270; juga baris 104).
- `security_refocus_proposal_v5` baris 159 sudah mencatat bahwa τ_min > 1/w_min **hanya memblokir kueri dengan c ≤ 1** (probe polos, padding nol).
  Lantai ini tidak menahan *group testing* c ≥ 2 (contoh T2 2e: w_min = 20, τ = 1/19, v = 2, c = 2) maupun padding positif.
  v2 tidak menyebut *group testing* sama sekali (0 kemunculan). Klaim "karakterisasi lantai" tanpa batas ini akan terbaca sebagai lantai yang menahan semua probe.
- Kurva *blind spot* dan syarat v ≥ τ·w_min pada 1000G REAL belum diukur. Tulis sebagai analisis yang direncanakan ("akan dikarakterisasi"), bukan sebagai hasil.
- Ada ketegangan internal: baris 104 menyebut hal ini "bukan kontribusi utama, cukup sebagai motivasi", sedangkan §5.3 #2 mendaftarnya sebagai kontribusi C1.
  Pilih salah satu sesuai Q30 (C1 = desain sistem + komparasi; probe = motivasi). Saya sarankan menulisnya sebagai "analisis pendukung", bukan kontribusi utama.

**N4 — §5.3 #3: kualifikasi "128-bit di kedua sisi" hanya membedakan dari EdalatNejad, belum tentu dari Titus** (baris 272–273, 352).
- EdalatNejad Fig. 8 = BFV 128-bit vs Ruan 80-bit, jadi kualifikasi ini memang membedakan.
- Titus 2018 memakai Paillier 3072-bit (≥ 128-bit) vs SEAL. Kalimat SEAL-nya hanya satu ("an FHE implementation of SIG-DB required 2.25 times as long …"),
  dengan rujukan SEAL v2.2, **tanpa parameter atau tingkat keamanan SEAL** (dicek di teks penuh; tidak ada "128" selain untuk Paillier).
  Jadi belum bisa dikatakan bahwa Titus tidak setara 128-bit di kedua sisi.
- Usulan: "dengan parameter kedua sisi dilaporkan lengkap dan setara 128-bit (Titus 2018 tidak melaporkan parameter SEAL-nya)". Pembeda utamanya tetap fungsi ambang Jaccard yang identik pada panel varian langka 1000G REAL.

### Nit

**N5 — Dua angka turunan belum berlabel.**
- (i) Salem "Laptop MacBook Pro … (~260 ms/pasien untuk 1.000 SNP)" (baris 174) = 5 × 52,6 ms, dihitung penulis.
  Paper hanya menulis "we perform several experiments locally … on average five times slower", tanpa menyebut konfigurasi 1 juta pasien × 1.000 SNP.
  Hapus angka 260 ms, atau beri label "estimasi kami, bukan angka paper".
- (ii) Shimizu "setara `<100`-bit keamanan" (baris 176) tetap inferensi. secp192k1 ≈ 96-bit memang pengetahuan umum, tetapi tidak tertulis di paper. Beri label "inferensi kami".

**N6 — Baris 131: "keunggulan struktural BFV depth-1 *kita*".** Keunggulan BFV atas HE aditif untuk cek biner sudah dimanfaatkan EdalatNejad 2023.
Tulis "keunggulan struktural BFV (sudah dipakai EdalatNejad 2023) atas HE aditif".

**N7 — Rujukan ke `security_refocus_proposal_v4`** (baris 5, 55, 124, 184–187, 255–259). v4 sudah digantikan v5 dan dipindah ke `_archive/research_management/reports/`.
Isi §3b yang dikoreksi di §5.2 perlu dicek terhadap v5; v5 baris 235 sudah memuat koreksi arah protokol Pratapa & Essex. Perbarui path atau tambah catatan "v4 (kini di _archive; v5 berlaku)".

---

## B. Tabel penutupan REV14 → dicek di v2 → hasil

| Kode | Temuan REV14 | Dicek di v2 (baris) | Hasil |
|---|---|---|---|
| M1 | "Two-sided encrypted outsourcing" bukan pembeda | 253 (larangan #5), 265–266 (klaim 1), 215 | **Tertutup.** Frasa hanya muncul sebagai larangan atau penyangkalan. Baris 215 ("tidak bisa melakukan outsourcing dua-sisi") adalah perbandingan kapabilitas Paillier, bukan klaim kebaruan, jadi boleh. Ketelitian per karya: N1. |
| M2 | Komparasi BFV vs AHE sudah ada (EdalatNejad Fig. 8, Titus) | 18, 177–178, 272–273 | **Tertutup.** Kedua karya diakui eksplisit; "belum ada pengukuran sejajar" sudah hilang (0 kemunculan). Kualifikasi 128-bit: N4. |
| M3 | "Trade-off privasi–utilitas" + Shimizu Fig. 3 | 65, 71, 104, 162, 268–270 | **Tertutup.** Frasa hanya dipakai untuk karya orang lain atau sebagai larangan; baris 273 "trade-off biaya … melawan kapabilitas" konteksnya lain. Batas lantai: N3. |
| M4 | Tabel 5 = rentang nilai, bukan jumlah lokus | 18, 173, 189–196, 258 | **Tertutup.** Kedua kolom Tabel 5 dicantumkan; rentang ≈ (a+b)w; contoh τ = 1/5, w = 500 → ≈ 3.000 > 1.092 dan > 2.712. Tidak ada lagi "≤ 273 lokus → gagal untuk L". |
| m1 | Lattigo, bukan SEAL | 115, 178, 267 | **Tertutup.** "Lattigo v2.1.1" cocok dengan daftar pustaka EdalatNejad [41]; i7-9700 dan kutipan "does not support circuit privacy" cocok dengan teks §10.2. |
| m2 | Lokasi Asharov | 78 | **Tertutup** (§7, hlm. 119). |
| m3 | Nuansa Shimizu | 65, 98, 176 | **Tertutup.** Ditulis "algoritma linear"; "no deterministic attack" dikutip; benchmark tanpa *sign-preserving randomization* dicatat. Sisa inferensi `<100-bit`: N5. |
| m4 | Label angka grafik; kurva Ruan dihitung | 173, 174, 178 | **Tertutup.** Angka baru di v2 saya cocokkan dengan halaman render: Pratapa Hosp Dec 10k ≈ 280 s (grafik ≈ 250–300 s), Salem waktu RS ≈ 0,2–0,3 s/1.000 (grafik ≈ 0,2–0,4 s). Keduanya dalam ±. |
| m5 | 256 B "tampak tidak konsisten" | 173, 199 | **Tertutup.** |
| m6 | Detail repo | 203–206 | **Tertutup** (101 digit/336 bit; numpy, galois; `sk = p,q`). |
| m7 | Emura 4 penulis; Denning [PERLU VERIFIKASI] | 73, 134, 236, 304, 330 | **Tertutup.** |
| m8 | "HE.IsIn memaksa 32768" | 267 | **Tertutup.** Diganti fakta §10.2 dan penyangkalan eksplisit; "menjembatani" sudah hilang dari isi. |
| m9 | Kritik Teorema 6.4 = interpretasi | 93 | **Tertutup** (peringatan eksplisit). |
| m10 | Guo singleton toy attack | 75, 100, 252 | **Tertutup** (kutipan verbatim). |
| B #24 | "mixnet" Salem | 83, 174 | **Tertutup.** "mixnet" hanya tersisa di tabel pelacakan (baris 365); diganti Kerschbaum & Terzidis [45]. |

---

## C. Lima DOI baru untuk M1

| DOI | Crossref (dicek 2026-11-27) | Isi yang dicek | Mendukung "komputasi kemiripan terenkripsi di cloud sudah terbit"? |
|---|---|---|---|
| `10.1186/1472-6947-15-S5-S3` | Kim, Lauter — "Private genome analysis through homomorphic encryption", *BMC Med. Inform. Decis. Mak.* 15(S5):S3, 2015 | Abstrak (OpenAlex) | **Ya, penuh.** Cloud tak tepercaya, tanpa kunci; Hamming/Edit antar sekuens DNA terenkripsi; BGV/YASHE. |
| `10.1186/s13059-024-03447-9` | Blindenbach, Kang, Hong, Karam, Lehner, Gürsoy — "SQUiD …", *Genome Biology* 25(1):314, 2024 | Abstrak + teks penuh PMC11657510 (Fig. 4D, Methods) | **Ya, penuh, dan paling dekat.** Genom target dienkripsi dengan kunci publik pemilik lalu dikirim ke cloud; DB terenkripsi; *similarity query*; BGV/HElib. |
| `10.1093/bioinformatics/btae754` | Namazi, Farahpoor, Ayday, Pérez-González — "Privacy-preserving framework for genomic computations via multi-key homomorphic encryption", *Bioinformatics* 41(3):btae754, 2025 | Abstrak | **Sebagian.** Komputasi genomik multi-pihak dengan MK-HE; abstrak tidak menyebut cloud tak tepercaya. |
| `10.1109/TDSC.2021.3074327` | Zhu, Ayday, Vitenberg, Veeraragavan — "Privacy-Preserving Search for a Similar Genomic Makeup in the Cloud", *IEEE TDSC* 19(4):2771–2788, 2022 | Abstrak | **Ya untuk "pencarian pasien serupa di cloud".** Bukan HE (Bloom filter + PRF, AES, CP-ABE). |
| `10.1109/TDSC.2025.3580140` | Gong, Wang, Zhu, Huang, Ma, Ma — "Enabling Efficient and Privacy-Preserving Sequence Similarity Query on Encrypted Genomes", *IEEE TDSC* 22(6):6058–6073, 2025 | Abstrak | **Ya untuk "SSQ atas genom terenkripsi".** Bukan HE (SSE + GE-Tree). |

Kelima DOI benar dan metadatanya cocok dengan v2 §6 (baris 337–341). Penandaan `hanya abstrak` di v2 jujur. Untuk SQUiD, teks penuh justru memperkuat klaim (lihat N1).

---

## D. Tiga klaim C1 di §5.3: masih berlebihan?

| # | Klaim v2 (ringkas) | Masih berlebihan sebagai kebaruan? | Sisa ketidaktepatan |
|---|---|---|---|
| 1 | Co-design: offset Jaccard bebas pembagian + kebijakan kueri dalam satu sirkuit BFV depth 1 atas DB terenkripsi di cloud; prior art diakui; bukan "pertama" | **Tidak.** Ditulis sebagai kombinasi, dengan Kim & Lauter, SQUiD, EdalatNejad, dan Shimizu diakui. | N2: lantai dan B ada di luar sirkuit; "lengkap"; jumlah rotasi. N1: rujukan utama sebaiknya SQUiD. |
| 2 | Karakterisasi lantai (w_min, τ_min) untuk Jaccard varian langka, memperluas Shimizu Fig. 3 ke τ kecil | **Tidak.** Frasa "trade-off privasi–utilitas" sudah dilarang; Shimizu dan Venkatesaramani dikutip. | N3: lantai hanya memblokir c ≤ 1 (bukan *group testing* c ≥ 2); analisis belum diukur; tegang dengan baris 104. |
| 3 | Pengulangan terkontrol BFV vs AHE setara 128-bit untuk ambang Jaccard pada 1000G REAL | **Tidak.** EdalatNejad Fig. 8 dan Titus 2018 diakui sebagai pendahulu. | N4: "128-bit di kedua sisi" belum terbukti membedakan dari Titus (parameter SEAL tidak dilaporkan). |

---

## E. Yang saya baca vs tidak

- **Dibaca ulang/baru:** v2 seluruhnya; tabel kebijakan dan baris 235 `security_refocus_proposal_v5`; Crossref dan abstrak OpenAlex untuk 5 DOI;
  teks penuh SQUiD PMC11657510 (Fig. 4D, Methods); teks penuh EdalatNejad (Lattigo v2.1.1, ref [41]); teks Titus (bagian SEAL); teks dan halaman render Salem (Fig. 3, paragraf laptop);
  halaman render Pratapa Fig. 2.
- **Tidak dibaca:** teks penuh Namazi 2025 (Europe PMC XML hanya metadata), Zhu 2022, dan Gong 2025 (hanya abstrak).
  Isi bagian v2 yang tidak berubah sejak v1 saya tidak cek ulang; yang sudah tidak saya cek di REV14 §F tetap tidak dicek (Raisaro S3, Essex 2019 DGK, Ayoz, Venkatesaramani, Kales, Hagen, dan lainnya).

## F. Revisi minor yang diminta (penulis; tanpa review ulang)

1. N1: §5.1 #5 dan §5.3 #1 dirinci per karya dan per primitif; kedalaman baca SQUiD dinaikkan ke teks penuh (Fig. 4D); SQUiD dijadikan rujukan utama M1.
2. N2: §5.3 #1 memisahkan isi sirkuit dari cek plaintext di pemegang kunci; hapus "lengkap"; perbaiki jumlah rotasi.
3. N3: §5.3 #2 menyebut lantai hanya menahan c ≤ 1 (bukan *group testing* atau padding positif), ditulis sebagai analisis yang direncanakan, dan diselaraskan dengan baris 104.
4. N4: §5.3 #3 menambahkan catatan bahwa Titus tidak melaporkan parameter SEAL.
5. N5–N7: label dua angka turunan; ubah "kita" di baris 131; perbarui rujukan v4 → v5 atau path `_archive`.
