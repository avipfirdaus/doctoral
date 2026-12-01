# REV15 — Review Independen Usulan Fokus Ulang Security v5 (`security_refocus_proposal_v5_2026-11-27.md`)

- **Tanggal:** 2026-11-27
- **Reviewer:** Thread review Antigravity (`gemini-4-neon-xhigh`, read-only; terpisah dari penulis usulan)
- **Dokumen yang direview:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md` (756 baris; v4 sudah diarsipkan di `_archive/research_management/reports/security_refocus_proposal_v4_2026-11-27.md`)
- **Sumber pembanding yang dibaca penuh:**
  - `experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md` (T2) + `attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md` (addendum T2)
  - `internal_review/reviews/review_T2_attack_algebra_v1_2026-11-27.md` (REV13)
  - `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` (T0 / WP-LIT2 v2; 365 baris)
  - `internal_review/reviews/review_T0_lit2_v1_2026-11-27.md` (REV14; 215 baris)
  - `research_management/task_specs/REFOCUS1_addendum_Q30_C1_design_comparison.md` (Q30)
  - `experiments/results/pratapa_essex_2024_dan_ambang_jaccard_2026-11-10.md`
- **Ruang lingkup:** Read-only; satu keluaran ini; tidak mengubah berkas lain; tidak commit/push.

---

## Putusan: **TERIMA DENGAN REVISI**

**Ringkasan eksekutif (0 Kritis, 4 Mayor, 5 Minor):**
- **Integrasi T2 / REV13 / addendum T2 sangat rapi dan akurat (butir 1 REV15):** Seluruh angka teknis (`k = 3`, Fiat–Shamir `k = 8/7`, `τ_min > 1/w_min` ketat dengan `w_min ≥ 2`, `r_min` tertutup + toleransi `±(1+1/τ)/2` + asumsi `u+v−r ≤ L`/toggle, urutan cek OpenFHE `0–1/20` vs `20/20`, siaran offline `⟦|x_i|⟧`, `both_rows = (L == 8192)` + kontrol negatif `−a|q|`, batas *"tanpa masking"* khusus C1, dan daftar wajib WP4) sudah diterapkan dengan benar dan tidak ada angka karangan. Uraian pembanding sekunder **Pratapa & Essex (2024)** di §3b juga sudah akurat penuh (RS enkripsi DB offline, pengguna menghitung, Tabel 5 = rentang nilai).
- **Empat temuan Mayor wajib diperbaiki sebelum v5 menjadi dasar keputusan @avip/Sensei (G-s/G-t/G-z):**
  1. **V1 (Baseline utama WP4b di §3b cacat secara kriptografis):** Menempelkan label *"pola Shimizu 2015 / Titus 2018 / Ruan 2019"* ke skema *"RS pemilik DB memegang kunci `sk` dan menghitung sendiri tanpa cloud atas `L` ciphertext `⟦q_j⟧` di bawah kunci RS"*. Di Shimizu/Titus/Ruan **klien** lah pemegang kunci; jika RS memegang sekaligus `x_i` plaintext dan `sk` tanpa cloud, enkripsi `q_j` menjadi hampa dan langsung menggugurkan sel tabel §3b sendiri bahwa RS tidak dapat memeriksa kebineran `q_j`.
  2. **V2 (Kontradiksi langsung rekomendasi venue + klaim *"jalur aman"* di §3e):** Ringkasan #7, §3e, dan §7.1 #10 merekomendasikan **Skenario B (ICCE-TW)** dan menyebut Skenario A tidak lagi punya kontribusi yang bisa dibela, tetapi **§5 baris 426 masih menulis *"Saya condong ke A"*** (sisa v4 yang belum dipatch). Selain itu, melabeli *"opsi (1) di skenario B (ICCE-TW)"* sebagai *"jalur aman syarat lulus"* melampaui fakta waktu (notifikasi 1 Apr meleset 1 hari, preseden Xplore pernah 27 Okt, tanpa cadangan bila ditolak, dan batas 2 halaman menekan Opsi (1) menuju Opsi (2)).
  3. **V3 (7 path `lit2 v1` putus + salah atribusi baca `REV14 §F` + prior art inti hilang di §3e-A):** Seluruh 7 tautan masih mengarah ke `lit2_probe_attack_novelty_v1_2026-11-27.md` (sudah diarsipkan; `v2` sudah terbit), baris 330 salah menuliskan `Teks penuh (REV14 M3)` untuk `Venkatesaramani 2023` (REV14 §F baris 205 tidak membacanya; hanya cek judul Crossref), dan beberapa prior art inti (`Pagnin 2014`, `Zhu 2022`, `Cheng 2023`, `Gong 2025`, `EdalatNejad Alg. 5`, `Shringarpure/von Thenen`) belum masuk §3e-A.
  4. **V4 (Jebakan jadwal Opsi (3) + ketergantungan `G-z` + konflik tanggal `G-c`/`G-y`):** Menunggu E1 ±5 Jan lalu menambah ±1 minggu eksperimen tidak menyisakan waktu menulis 20 halaman untuk ACNS (draf ±15 Jan, submit 21 Jan); `G-z` hilang dari kolom `Butuh` untuk `WP4a`/`WP4b`/`WP5+WP6`; `G-c` hilang di §5 langkah 1; `G-y` bentrok antara `±2 Des` (§5) dan `±Jan` (Lampiran D).
- **Kejujuran intelektual patut diapresiasi:** Pembahasan risiko tiga kandidat sempit di §3e-B (bahkan lebih konservatif daripada `lit2 v2` §5.3 #1), pemetaan konflik `K10` terhadap Q30 butir 3, dan disiplin tanpa DOI/angka karangan semuanya sangat baik.

---

## Temuan Bernomor

### V1 — [Mayor] Baseline utama WP4b di §3b mencampur pola Shimizu/Titus/Ruan dengan "RS pemegang kunci tanpa cloud", membuat model keamanannya hampa dan bertentangan dengan tabelnya sendiri

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:210, 212-218, 224-228`
- **Bukti:**
  1. Baris 224–226 mendefinisikan baseline utama WP4b: *"Utama, model kepercayaan identik dengan C1 BFV: Paillier 3072-bit single-key, **pemegang kunci = RS pemilik DB**. Pola ini milik Shimizu 2015 / Titus 2018 / Ruan 2019, bukan Pratapa & Essex (lit2 §3.2 #1). Klinisi mengirim L ciphertext `⟦q_j⟧` di bawah kunci RS. **RS sendiri (tanpa cloud)** menghitung `⟦Z_i⟧` ... mendekripsi `Z_i`, lalu melepas bit setelah cek kebijakan."*
  2. **Salah atribusi pemegang kunci terhadap Shimizu/Titus/Ruan:** Pada Shimizu et al. (2015, `lit2 v2:176`), Titus et al. (2018, `lit2 v2:177`), dan Ruan et al. (2019, `lit2 v2:178`), **klien** yang membangkitkan dan memegang kunci dekripsi `sk` (melindungi kueri `q` dari server pemilik DB plaintext `x_i`), lalu server mengirim hasil terenkripsi kembali kepada **klien** untuk didekripsi.
  3. **Kehampaan kriptografis & kontradiksi internal pada Tabel §3b:** Jika **tidak ada cloud** dan **RS sendiri memegang sekaligus `x_i` plaintext dan kunci rahasia `sk`**, maka mengenkripsi `q_j` di bawah kunci publik RS tidak menyembunyikan apa pun dari pihak mana pun — RS cukup mendekripsi `⟦q_j⟧`, mengevaluasi `Z_i` secara plaintext dalam mikrodetik, **dan langsung memvalidasi `q_j ∈ {0,1}` secara plaintext**. Kondisi ini bertentangan langsung dengan baris 216–217 Tabel §3b (*"Cek biner kueri: Tidak bisa non-interaktif"*, *"hitung ulang `|q|` tidak aman tanpa `O(L)` bukti ZK/OR"*). Reviewer keamanan akan segera menolak komparasi yang membangun baseline *strawman* seperti ini.
  4. *(Catatan positif untuk separuh kedua butir (3) REV15:)* Seluruh uraian **Pratapa & Essex (2024)** sebagai pembanding sekunder (baris 229–240) — RS membangkitkan kunci dan mengenkripsi DB offline, pengguna menghitung, Tabel 5 membatasi **rentang nilai** (`742/1092/2712/5436` pada `112/128/192/256-bit`, `|p| = 1024/1530/3840/7680`, contoh adaptasi Jaccard `a/b = 1/5, w = 500 → ≈ 3000 > 2712`), dan kode `SecureSPQ_Code` tidak bisa dijalankan langsung — **sudah akurat penuh** dan cocok 100% dengan `lit2 v2` §3.2 dan `REV14` M4/#16.
- **Usulan perbaikan:**
  - Pulihkan peran pemegang kunci asli pola Shimizu/Titus/Ruan pada baseline utama WP4b (§3b baris 210–228): **klinisi** memegang pasangan kunci `(pk, sk)` Paillier 3072-bit dan mengirim `L` ciphertext `⟦q_j⟧` ke RS; RS menghitung `⟦Z_i⟧` atas `x_i` plaintext (dengan menambahkan skalar plaintext `−a|x_i|`, bukan `⟦|x_i|⟧` dari luar — biaya aritmetika homomorfik tetap identik!).
  - Perbarui baris *"Uji ambang"*, *"Cek biner"*, dan *"Kebocoran"* di Tabel §3b secara jujur: pada pola Shimizu/Titus/Ruan, RS **tidak** belajar `q` (keunggulan privasi kueri atas C1 BFV single-key), tetapi (a) tidak ada *outsourcing* ke cloud, (b) RS benar-benar tidak dapat mengecek kebineran `q_j` tanpa `O(L)` NIZK per lokus (seperti Shimizu 2015), dan (c) pelepasan 1 bit (tanpa membuka `Z_i` ke klinisi) menuntut *sign-preserving randomization* atau sub-protokol pembanding interaktif (seperti Salem 2019). Nyatakan tegas bahwa HE aditif memang tidak dapat meniru arsitektur *two-sided encrypted outsourcing* C1 BFV.

---

### V2 — [Mayor] Kontradiksi internal langsung rekomendasi venue (§3e/Ringkasan/§7.1 → Skenario B vs §5 baris 426 → *"Saya condong ke A"*), plus ketegangan Skenario B terhadap kriteria waktu ≤ Sep 2027 dan batas 2 halaman

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:81, 358, 363-365, 410, 424-427, 478`
- **Bukti:**
  1. **Kontradiksi internal langsung akibat patch parsial:**
     - Ringkasan #7 (baris 81), §3e Rekomendasi (baris 363–365: *"Pilih **opsi (1) di skenario B (ICCE-TW)** sebagai jalur aman syarat lulus ... Skenario A (ACNS) **tidak lagi punya kontribusi utama yang bisa dibela** tanpa opsi (3)"*), dan §7.1 #10 (baris 478) tegas merekomendasikan **Skenario B (ICCE-TW)**.
     - Sebaliknya, §5 baris 425–426 (sisa v2/v4 yang tidak ter-patch) masih menulis: ***"Saya condong ke A, karena bila diterima, online Jun–Jul pasti di dalam batas, sedangkan risiko B tidak bisa dikendalikan kualitas naskah."***
  2. **Evaluasi kecocokan rekomendasi "opsi (1) di skenario B (ICCE-TW)" terhadap kriteria waktu (`notifikasi ≤ akhir Mar 2027`; `published = Xplore/LNCS/Scopus ≤ Sep 2027`):**
     - Di satu sisi, pergeseran dari A ke B **masuk akal dari sisi risiko penerimaan** setelah T0 menunjukkan seluruh primitif dan komparasi sudah terbit: membawa Opsi (1) ke ACNS (20 halaman, venue security kompetitif, nol cadangan setelah 25 Mar) berisiko tinggi ditolak.
     - Di sisi lain, menyebutnya ***"jalur aman syarat lulus"*** (baris 363) **bertentangan dengan analisis §5 penulis sendiri**: (i) notifikasi ICCE-TW 1 Apr meleset 1 hari dari kriteria `@avip` (K5); (ii) preseden Crossref ICCE-TW (`31 Agu 2023`, `18 Sep 2024`, **`27 Okt 2025`**, `24 Agu 2026`) pernah melewati Sep 25% dari preseden yang dicek, inklusi Xplore bersifat bersyarat (*"submitted for possible inclusion"*), dan tanggal konferensi 2023–2026 masih `[PERLU VERIFIKASI]` (baris 398, 689) sehingga jeda konferensi→Xplore belum diketahui (apakah jadwal lebih awal 31 Mei–2 Jun 2027 sungguh menjamin online ≤ Sep); dan (iii) bila ICCE-TW menolak 1 Apr, C1 tetap gugur dari Tahun 1 tanpa cadangan. Jadi Skenario B bukan "jalur aman", melainkan **pertukaran risiko penerimaan (A) dengan risiko keterlambatan Xplore (B)** yang baru aman bila Sensei mengonfirmasi kelonggaran tanggal hitung di §7.1 #3.
  3. **Tekanan batas 2 halaman ICCE-TW pada Opsi (1):** Memasukkan desain BFV depth-1 + 5 kebijakan Q30 (termasuk cek biner bermask `k = 3`) + benchmark Paillier WP4b + pembanding Pratapa & Essex + kurva E1/E2 + daftar sitasi prior art lengkap (Shimizu, EdalatNejad, Titus, Salem, Pratapa, Kim–Lauter, dll.) ke dalam **2 halaman IEEE dua kolom** (termasuk referensi) hampir pasti tidak muat (penulis sendiri mengakui di baris 358 bahwa kandidat 2 hampir tak kebagian ruang dan di baris 363 siap memindahkan kandidat 1 ke J1). Artinya, memilih Skenario B secara praktis mendorong C1 ke **Opsi (2)** — keputusan yang harus disadari di G-z **sebelum** menghabiskan 2–3 minggu mengimplementasikan WP4b untuk C1.
- **Usulan perbaikan:**
  - Hapus kalimat *"Saya condong ke A"* di §5 baris 426 dan sinkronkan §5 dengan §3e: sajikan trade-off jujur antara **risiko penerimaan tinggi di A** (apalagi pasca-T0 tanpa Opsi (3)) melawan **risiko jeda Xplore di B** (yang tidak bisa dikendalikan kualitas naskah, sehingga sangat bergantung pada jawaban Sensei di §7.1 #3 dan verifikasi tanggal konferensi ICCE-TW 2023–2026).
  - Ganti *"sebagai jalur aman syarat lulus"* (baris 363) menjadi *"sebagai jalur dengan risiko penerimaan paling rendah, dengan syarat risiko waktu Xplore dikonfirmasi Sensei (G-t)"*, dan nyatakan eksplisit di G-z apakah WP4b tetap dikerjakan untuk C1 jika naskah 2 halaman ICCE-TW dipilih.

---

### V3 — [Mayor] 7 path `lit2 v1` putus (sudah diarsipkan, v2 sudah terbit), salah atribusi status baca `REV14 §F` untuk `Venkatesaramani`, dan beberapa prior art inti terlewat di §3e-A

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:5, 103, 107-108, 230, 295, 315, 317, 323, 326-330, 366, 433, 630, 753`
- **Bukti:**
  1. **7 path berkas tidak ada (broken) & status v2 usang:** Pengecekan sistem berkas memastikan seluruh 7 rujukan ke `literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md` (baris 5, 103, 230, 295, 315, 630, 753) **tidak ada** — v1 sudah dipindahkan ke `_archive/literature/notes/lit2_probe_attack_novelty_v1_2026-11-27.md`, sedangkan `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` sudah terbit penuh (365 baris, menutup REV14 M1–M4 & m1–m10). Pernyataan *"v2 sedang ditulis"* / *"Sisa: WP9 v2"* (baris 5, 315, 433, 630) kini keliru.
  2. **Salah atribusi kedalaman baca `REV14 §F` (disiplin sumber):** Baris 317 menyatakan *"Kolom 'dibaca' mengikuti REV14 §F"*, tetapi baris 330 (Tabel §3e-A) menuliskan **`Teks penuh (REV14 M3)`** pada baris **`Venkatesaramani et al. 2023 (judul); Shimizu 2015 Fig. 3`**. Faktanya, `REV14` §F baris 205 secara eksplisit mencatat: **`Tidak saya cek (di luar prioritas brief): ... isi Ayoz 2021, Venkatesaramani, ...`** — REV14 hanya mengecek **judul** Venkatesaramani 2023 via Crossref (baris 52), sedangkan teks penuh arXiv-nya dibaca oleh penulis `lit2 v2` (bukan REV14).
  3. **Kelengkapan daftar "Jangan klaim" (§1 & §3e-A) terhadap `lit2 v2` dan `REV14`:**
     - **Pagnin et al. (2014, INDOCRYPT — *Center Search Attack* pada oracle jarak 1 bit)** hilang sama sekali dari §1 (baris 103–110) dan Tabel §3e-A (baris 321–331), padahal menjadi pilar prior art Q1 di `lit2 v2` (§1.1 #2, §1.3 #2, §5.1 #4) dan baru disebut di Lampiran E #14 (baris 695).
     - **Zhu et al. (2022 *IEEE TDSC*)**, **Cheng et al. (2023 *IEEE TCC*)**, dan **Gong et al. (2025 *IEEE TDSC*)** belum tercantum di baris *kedua sisi terenkripsi di cloud* (§1 baris 108; §3e-A baris 328), padahal ditegaskan eksplisit di `REV14` M1 (baris 33–34) dan `lit2 v2` §5.1 #5.
     - **EdalatNejad et al. (2023, Alg. 5)** belum disebut pada baris offset Tversky/Jaccard tanpa pembagian (baris 323; tercatat di `lit2 v2` §5.1 #1).
     - **Shringarpure & Bustamante (2015)** dan **von Thenen et al. (2019)** (serangan Beacon 1-bit, relevan untuk Mode A ≈ Beacon) sudah disebut di §3d (baris 297), tetapi belum masuk daftar §1 & §3e-A.
- **Usulan perbaikan:**
  - Ganti ketujuh path `lit2_probe_attack_novelty_v1_2026-11-27.md` menjadi `literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md` dan ubah status WP9 v2 menjadi selesai (sisa hanya pencarian terarah singkat §3e bila disetujui).
  - Koreksi kolom `Dibaca` baris 330 menjadi: *"Shimizu: teks penuh (REV14 §F); Venkatesaramani: judul via Crossref di REV14, teks penuh arXiv di lit2 v2"*.
  - Tambahkan `Pagnin et al. 2014` (pihak ketiga via Durbet), `Zhu 2022 / Cheng 2023 / Gong 2025`, `EdalatNejad Alg. 5`, dan `Shringarpure & Bustamante 2015 / von Thenen 2019` ke §1 dan Tabel §3e-A.

---

### V4 — [Mayor] Jebakan jadwal Opsi (3) vs ACNS, ketergantungan `G-z` tidak konsisten di Lampiran D, dan konflik tanggal `G-c`/`G-y`

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:359-360, 364, 431-440, 474-478, 631-636, 653-667`
- **Bukti:**
  1. **Jebakan jadwal Opsi (3) untuk ACNS (21 Jan):** Baris 364 menetapkan Opsi (3) hanya dipakai bila `@avip`/Sensei mencabut Q30 #3 **dan** *"hasil E1 ±5 Jan menunjukkan rezim varian langka memang berbeda tajam dari asumsi Shimizu"*. Namun baris 360 menyatakan Opsi (3) mengharuskan *"WP4a E1/E2 harus diperbesar (±1 minggu)"*, sedangkan jadwal ACNS (baris 439) menuntut draf 20 halaman selesai **±15 Jan** (review ±18 Jan, submit **21 Jan**). Menunggu 5 Jan lalu menambah ±1 minggu eksperimen hanya menyisakan **~3 hari** (12→15 Jan) untuk menyusun naskah 20 halaman ACNS — secara operasional mustahil.
  2. **Ketergantungan `G-z` terputus di Lampiran D:** Di tabel WP (baris 633–636), `G-z` (`±11 Des`) hanya dicantumkan di kolom `Butuh` untuk `WP4` (baris 634), tetapi **tidak** dicantumkan pada:
     - `WP4a` (baris 633) — padahal Opsi (3) di G-z memperbesar cakupan WP4a ±1 minggu (baris 360);
     - `WP4b` (baris 635) — padahal Opsi (2) di G-z membuat WP4b mungkin tidak lagi dibutuhkan untuk C1 (baris 359);
     - `WP5 + WP6` (baris 636) — draf C1 secara langsung bergantung pada keputusan posisi kebaruan C1 di G-z.
  3. **`G-c` hilang dari garis waktu §5 langkah 1:** Baris 431 (`±2 Des 2026`) mencantumkan `G-s, G-u, G-v, G-w, G-a, G-b, G-d, G-l, G-m, G-y` — **melewatkan `G-c`**, padahal §7.1 #8 (baris 476), K8 (baris 510), dan Lampiran D (baris 631, 654) tegas mempertahankan **`G-c` tetap dibuka (±2 Des)** karena 1000G chr22 hanya punya maks. 5 SNV P/LP per gen.
  4. **Tanggal `G-y` bentrok antarbagian:** §5 langkah 1 (baris 431) menjadwalkan `G-y` pada **±2 Des 2026**, sedangkan Lampiran D (baris 666) menjadwalkannya pada **±Jan**.
- **Usulan perbaikan:**
  - Tambahkan `G-z` ke kolom `Butuh` untuk `WP4a`, `WP4b`, dan `WP5 + WP6` di Lampiran D (baris 633, 635, 636).
  - Bila Opsi (3) tetap dipertahankan sebagai jalur potensial ke ACNS, majukan eksperimen plaintext E1 segera setelah WP1b selesai (±12–16 Des, bukan ±5 Jan) agar keputusan final Opsi (3) jatuh ±17 Des.
  - Tambahkan `G-c` ke §5 langkah 1 (baris 431) dan selaraskan tanggal `G-y` antara §5 baris 431 dan Lampiran D baris 666.

---

### V5 — [Minor] Notasi `Q = B(N+2)` vs `B(N+1+k)` belum seragam setelah `k = 3`

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:72, 201, 278, 288, 373, 617, 637`
- **Bukti:** Ringkasan #4 (baris 72), §3c H2 (baris 278), §4 (baris 373), Lampiran C (baris 617), dan WP7a (baris 637) masih menulis `Q = B(N+2)` tanpa syarat, padahal jumlah itu hanya berlaku bila `k = 1` cek biner per kueri (yaitu jika G-k menetapkan prima MPC `t ≈ 2^52–2^60` seperti disebut di baris 201). Baru di tabel §3c baris 288 muncul bentuk umum `B(N+1+k)`.
- **Usulan perbaikan:** Gunakan `Q = B(N+1+k)` (dengan catatan `= B(N+2)` bila `k = 1` pada `t ≥ 2^40` di G-k) secara seragam di §3c H2 dan WP7a.

---

### V6 — [Minor] Deklarasi Lampiran D *"label T0–T5 tidak dipakai lagi"* bertentangan dengan isi patch v5

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:64, 68, 80, 103, 143, 292, 313, 433, 625-626, 751`
- **Bukti:** Lampiran D baris 625 menyatakan *"Label T0–T5 dari addendum Q30 dan label WP v1/v2 tidak dipakai lagi."* Namun patch v5 kembali menggunakan `T0` dan `T2` di puluhan tempat di tubuh utama, bahkan menulis **`"Daftar wajib T4"`** pada Lampiran H baris 751.
- **Usulan perbaikan:** Ubah baris 625 menjadi lebih realistis (*"nomor rencana kerja memakai WP; label T0/T2 hanya dipakai merujuk artefak historis yang sudah selesai"*), dan ganti `"Daftar wajib T4"` di baris 751 menjadi `"Daftar wajib WP4"`.

---

### V7 — [Minor] Sisa redaksi v3/v4, ketidakselarasan `13 rotasi` di Tabel §3b, tabrakan simbol `w = 10`, dan penomoran Lampiran E loncat

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:24, 139-142, 215, 590, 651, 693-696`
- **Bukti:**
  1. Baris 24 (Riwayat v3): masih menulis `"v3 belum direview ulang."` walau baris 15 langsung di atasnya mencatat v3 sudah direview oleh REV12c.
  2. Baris 651 (Lampiran D): tajuk kolom tabel gerbang masih `| Gerbang | Usulan v3 | Kapan |` padahal tabelnya sudah memuat `G-z` (v5, baris 667).
  3. Baris 215 (Tabel §3b): `Biaya per rekam: Satu ct×ct + 13 rotasi` — mestinya `12–13 rotasi` (`12` untuk `L = 4096`, `13` untuk `L = 8192`) agar seragam dengan `both_rows = (L == 8192)` di §3a baris 147 & 156.
  4. Baris 139–142 (§3a): baris 142 menulis `"Keterbatasan ini diselesaikan di J1"` tepat sesudah menyinggung slot `1..n−1` tata letak lama, sebelum baris 143–149 menerangkan bahwa siaran offline default v5 sudah menghapus `(a+b)⟨q,x_i⟩` di C1. Perjelas bahwa yang dibawa ke J1 adalah keterbatasan RS melihat `Z_i` dan memegang `sk`.
  5. Baris 590 (Lampiran B.3): simbol `w = 10` (untuk `|x \ {j}|` pada contoh model *toggle*) bertabrakan dengan `w = 500` (`w_max`) di baris 553; sebaiknya ganti menjadi `v_0 = 10`.
  6. Baris 693–696 (Lampiran E): penomoran item tidak berurutan: `11.` → **`13.`** → **`14.`** → **`12.`**.
- **Usulan perbaikan:** Perbaiki keenam nit redaksi dan penomoran ini dalam satu sapuan saat membuat v6.

---

### V8 — [Minor] Empat sitasi peninggalan v1 di Lampiran E #2 tidak dipakai di mana pun dalam v5

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:684`
- **Bukti:** Lampiran E #2 mencampur rujukan T0 yang DOI/PMCID-nya sudah terverifikasi di `lit2 v2` Bagian 6 & REV14 §C (siap diusulkan masuk `CLAUDE.md §4`) dengan empat nama peninggalan v1 — **`Smith 2009, Köpf & Basin, Humbert 2013, Lyu 2017`** — yang pengecekan teks menunjukkan **hanya muncul di baris 684** (0 kemunculan di bagian lain v5) dan tidak pernah diverifikasi pengenalnya.
- **Usulan perbaikan:** Hapus keempat nama yang tidak lagi dirujuk di v5, dan pisahkan daftar rujukan T0 yang sudah terverifikasi (menunggu persetujuan masuk `CLAUDE.md §4`) dari rujukan yang memang masih perlu verifikasi teks penuh (`lit2 v2` Bagian 4).

---

### V9 — [Minor] Posisi terhadap klaim *co-design* `lit2 v2` §5.3 #1 dan cakupan pencarian terarah lanjutan WP9

- **Lokasi:** `research_management/reports/security_refocus_proposal_v5_2026-11-27.md:334-366`
- **Bukti:** `lit2 v2` §5.3 #1 masih menyarankan *"kombinasi / co-design sistem dalam satu sirkuit SIMD BFV depth-1"* sebagai klaim aman #1, sedangkan `v5` §3e-B bersikap lebih ketat/konservatif dengan tidak memasukkannya sebagai kandidat kebaruan terpisah (meleburnya ke Opsi (1)). Sikap konservatif `v5` ini lebih realistis di depan reviewer ACNS/security, tetapi belum dijelaskan secara eksplisit perbedaannya terhadap `lit2 v2` §5.3 #1. Selain itu, baris 366 hanya meminta 2 pencarian terarah singkat (kandidat 2 dan 3), padahal baris 341 juga mencatat pencarian T0 untuk kandidat 1 (`lantai gabungan (w_min, τ_min)`) baru memakai kueri umum.
- **Usulan perbaikan:** Tambahkan satu kalimat di §3e yang menjelaskan mengapa *co-design* (`lit2 v2` §5.3 #1) tidak diangkat sebagai kandidat kebaruan terpisah (risiko dinilai inkremental di venue security), dan sertakan kandidat 1 bila pencarian terarah lanjutan WP9 dilakukan.

---

## Tabel Cek per Butir REV15 (1)–(5)

| Butir REV15 | Sub-item yang Diperiksa | Lokasi di v5 | Hasil Cek | Rujukan Temuan |
|---|---|---|---|---|
| **(1) Koreksi T2 / REV13 / addendum** | `k = 3` untuk `≤ 2^−40` (`2^−48` / `2^−59,9`; atas `B=20`: `2^−43,7` / `2^−55,6`); `k = 2` dikoreksi | L9, L157, L197–200, L634, L687, L743 | **Cocok** (catatan kecil: `Q = B(N+2)` vs `B(N+1+k)` di J1) | **V5** |
| **(1)** | Fiat–Shamir `k = 8` (`t = 65537`, `128,0` bit) / `k = 7` (`t = 1032193`, `139,8` bit), `r_i = H(⟦q⟧, i)`, demo `t = 257` (`253,9` / `72.825,5`) | L9, L191–194, L744 | **Cocok penuh** | — |
| **(1)** | `τ_min > 1/w_min` ketat (`w_min ≥ 2`), hanya blokir `c ≤ 1`, contoh group testing `w_min=20, τ=1/19, v=2, c=2`, Guard 2 per `t` | L10, L63, L68, L159, L301, L553, L561–567 | **Cocok penuh** | — |
| **(1)** | `r_min` tertutup, lemma `c*`, contoh tabel, toleransi `±(1+1/τ)/2`, asumsi `u+v−r ≤ L` & model *toggle* | L10, L71, L306, L585–590 | **Cocok** (tabrakan simbol kecil `w = 10` di L590) | **V7** |
| **(1)** | Urutan cek OpenFHE `0–1/20` vs `20/20`, `unused_row_ones` `20/20` vs `0/20`, label "menurut REV12b" diganti path T2 | L9, L178–182, L344–345, L687, L747 | **Cocok penuh** | — |
| **(1)** | Siaran offline `⟦|x_i|⟧` default, `+67,5%–69,4%`, `both_rows = (L == 8192)` seragam, kontrol negatif `−a|q|`, "tanpa masking" khusus C1, daftar wajib WP4 (`OMP_NUM_THREADS=1`, `SetLength(N)`, exit code, `randrange(t)`) | L11, L143–149, L156, L255, L287, L634, L694 | **Cocok** (`13 rotasi` di L215 belum diubah ke `12–13`; L142 perlu diperjelas) | **V7** |
| **(2) §3e Posisi kebaruan C1** | Daftar "jangan klaim" vs `REV14` / `lit2 v2` | L103–110, L319–332 | **Sebagian cocok — perlu dilengkapi & koreksi status baca** (`Pagnin 2014`, `Zhu/Cheng/Gong`, `EdalatNejad Alg. 5`, `Shringarpure/von Thenen` hilang; `Venkatesaramani` salah diklaim dibaca teks penuh oleh REV14) | **V3** |
| **(2)** | Tiga kandidat kebaruan tersisa & penilaian risikonya | L334–352 | **Jujur & realistis** (lebih konservatif daripada `lit2 v2` §5.3 #1; patut dipertahankan dengan 1 kalimat penjelas) | **V9** |
| **(2)** | Opsi (1)–(3), gerbang `G-z`, konflik `K10` vs Q30 #3 | L354–366, L478, L512, L633–636, L667 | **K10 tepat**, namun `G-z` hilang dari dependensi `WP4a`/`WP4b`/`WP5+WP6` dan Opsi (3) punya jebakan jadwal (5 Jan → +1 mgg vs ACNS 15/21 Jan) | **V4** |
| **(2)** | Rekomendasi "opsi (1) di skenario B (ICCE-TW)" terhadap kriteria waktu (notifikasi ≤ Mar; published ≤ Sep 2027) | L81, L362–365, L410, L424–427, L478 | **Bertentangan langsung dengan §5:426 (*"condong ke A"*)**; label *"jalur aman syarat lulus"* terlalu optimistis terhadap risiko Xplore Okt/notifikasi 1 Apr & jepitan 2 halaman ICCE-TW | **V2** |
| **(3) Tabel §3b** | Baseline utama Paillier 3072-bit pola Shimizu/Titus | L210–218, L223–228 | **Cacat kriptografis & salah atribusi pemegang kunci** (di Shimizu/Titus/Ruan **klien** pegang `sk`; jika RS pegang `sk` tanpa cloud, enkripsi hampa dan menggugurkan klaim "tidak bisa cek biner") | **V1** |
| **(3)** | Pembanding sekunder Pratapa & Essex (RS enkripsi DB offline, pengguna hitung, Tabel 5 = rentang nilai, contoh `a/b=1/5, w=500 → ≈3000`, `SecureSPQ_Code`) | L229–240 | **Cocok penuh** terhadap `lit2 v2` & `REV14` M4/#16 | — |
| **(4) Konsistensi internal** | Kontradiksi lintas bagian akibat patch tanpa baca ulang | L24, L142, L215, L426, L431, L590, L625, L633–636, L651, L666, L684, L693–696, L751 | **Ditemukan beberapa sisa kontradiksi** (rekomendasi A vs B; `G-c` hilang; `G-y` Des vs Jan; `G-z` dependensi; `T0–T5` vs WP; `v3 belum direview`; `Usulan v3`; Lampiran E loncat `11→13→14→12`) | **V1–V8** |
| **(5) Disiplin sumber** | Angka hanya dari sumber terverifikasi, tanpa DOI karangan, tanpa klaim kebaruan terlarang, validitas path & status baca | Seluruh berkas (53 path dicek, 8 DOI Crossref) | **Angka & DOI bersih (0 karangan)**; **7 path `lit2 v1` putus** (sudah diarsipkan); 1 salah atribusi baca REV14 (`Venkatesaramani`); 4 nama tak terpakai di Lampiran E #2 | **V3, V8** |
