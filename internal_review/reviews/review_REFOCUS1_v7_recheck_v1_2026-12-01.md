# REV16b — Cek Ulang Singkat Usulan v7 (`security_refocus_proposal_v7_2026-12-01.md`)

- **Tanggal:** 2026-12-01
- **Reviewer:** Thread review Antigravity (`gemini-4-neon-xhigh`, read-only)
- **Dokumen yang direview:** `research_management/reports/security_refocus_proposal_v7_2026-12-01.md` (900 baris; diff penuh terhadap `_archive/research_management/reports/security_refocus_proposal_v6_2026-11-27.md`; tabel tindakan di Lampiran J baris 889–900)
- **Acuan review sebelumnya:** `internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md` (REV16: K1, M1, M2, m1)
- **Ruang lingkup:** Read-only; satu keluaran ini; tidak mengubah berkas lain; tidak commit/push.

---

## Putusan: **TERIMA** *(0 Kritis, 0 Mayor, 3 Minor ringan — tidak menghalangi keputusan gerbang)*

**Ringkasan:**
1. **Seluruh temuan REV16 (`K1`, `M1`, `M2`, `m1`) tertutup dengan bersih dan konsisten** di §3a, §3b, dan semua bagian yang merujuknya (Header, Ringkasan #2, §3e, §5 langkah 3, §6, §7.1 #10, K4, Lampiran D, E, I, J). Tidak ada sisa aktif `ρ·Z_i + s` di mana pun dalam dokumen.
2. **Butir baru penulis (`[ANALISIS]` re-randomisasi Paillier per rekam, baris 280, 299, 744, 899) TERKONFIRMASI 100% BENAR — bahkan lebih tajam daripada yang ditulis:**
   - Tanpa re-randomisasi per rekam, klinisi pemegang kunci `sk = (p, q)` mengekstrak keacakan gabungan `R_i` secara eksak dan — dengan `r_j` terstruktur (`r_j = p_j` prima kecil, atau `r_{j*} = 2` untuk satu lokus) — dapat memulihkan **seluruh `supp(x_i)` (100% vektor pasien!) dalam 1 kueri** meskipun kueri `q` 100% biner jujur (lolos NIZK biner sekalipun).
   - **Satu eksponensiasi `r_i^N mod N^2` yang segar, independen, dan seragam di `Z_N^*` per rekam CUKUP secara sempurna (teoretis-informasi, kebocoran 0 bit)** untuk menutup serangan tautan keacakan ini, dengan dua prasyarat validitas baku (`gcd(N, φ(N)) = 1` dan `gcd(C_j, N) = 1`) serta satu catatan praktis biaya untuk WP4b-A (`r_i^N` dapat diprahitung offline bila `pk` klinisi persisten).

---

## (1) Verifikasi Penutupan `K1`, `M1`, `M2`, `m1`

| Temuan REV16 | Lokasi di v7 | Status | Bukti Cek Ulang |
|---|---|---|---|
| **K1** (`ρ·Z_i + s` tidak layak; ganti ke WP4b-A / WP4b-B) | L10–11, L22, L90, L283, L294–302, L328, L448, L458, L543, L559, L586, L614, L744–745, L776, L878, L895 | **Tertutup penuh** | Seluruh pemakaian aktif `ρ·Z_i + s` dicabut (ke-5 kemunculan di v7 menyatakan pencabutannya). WP4b-A didefinisikan jujur sebagai batas bawah biaya evaluasi `⟦Z_i⟧` tanpa klaim 1 bit; WP4b-B (perbandingan interaktif semi-honest) opsional bila jadwal cukup. |
| **M1** (Asimetri model kepercayaan; koreksi "yang disamakan" & tabel §3b) | L275–292, L303–309, L614, L896 | **Tertutup penuh** *(nit kecil N1–N2)* | "Yang disamakan" dipersempit ke fungsi `Z_i`, `τ`, data, 128-bit (L305). Tabel §3b menambah baris `Mode keluaran` (Paillier hanya Mode B), `Musuh klinisi yang ditahan` (semi-honest vs klien jahat terbatas), `τ` & identitas klinisi pada kedua kolom RS, serta syarat perbandingan interaktif + `O(L)` NIZK pada baris asumsi Paillier. |
| **M2** (`c_i` & `|q|` bocor dari slot 0 walau tata letak selaras; pemulihan `q` biner-jarang; mitigasi C1) | L92–93, L175–207, L221, L287, L309, L327, L448, L458, L614, L808, L897 | **Tertutup penuh** | Ketiga kebocoran (`c_i` dari slot 0, `|q| = max_i(−Z_i/a − |x_i|)` tanpa dekripsi `⟦|q|⟧`, *zero-row peeling*/LP biner), seluruh 6 baris tabel simulasi REV16 (cocok sampai 1 desimal, berlabel `SYNTHETIC` dan dirujuk ke REV16 bukan `experiments/results/`), keempat evaluasi mitigasi (termasuk *Cloud Shuffle* `π` dengan sisa linkage histogram `|x_i|`), dampak ke opsi (1) G-z, dan Lampiran E #14 (pengukuran REAL) semuanya diterapkan tepat. |
| **m1** (Rincian biaya pemangkatan Paillier & Mode A/B) | L280, L284, L898 | **Tertutup penuh** | Baris biaya Paillier merinci `|x_i| − 1` perkalian + 1 pemangkatan kecil `(a+b)` + `L − 1` perkalian per kueri + varian terpisah re-randomisasi `r^N` (3072-bit), serta menegaskan biaya perbandingan/NIZK tidak termasuk. |

---

## (2) Analisis & Verifikasi Butir Baru Penulis: Tautan Keacakan Paillier (`supp(x_i)`) dan Kecukupan `r^N`

### 2a. Apakah tanpa re-randomisasi per rekam klinisi bisa mempelajari `supp(x_i)`? **YA — 100% BENAR (dan menghancurkan privasi DB bahkan pada kueri biner jujur)**

**Turunan aljabar (Paillier baku `g = 1 + N`, `N = pq`, `gcd(N, φ(N)) = 1`):**
- Ciphertext masukan klinisi untuk lokus `j` adalah `C_j = (1 + N)^{q_j} · r_j^N (mod N^2)` dengan `r_j ∈ Z_N^*`.
- Tanpa re-randomisasi, evaluasi homomorfik RS pada WP4b-A menghasilkan:
  $$C_{Z_i} = \left(\prod_{j \in \text{supp}(\mathbf{x}_i)} C_j\right)^{a+b} \cdot \left(\prod_{j=1}^L C_j\right)^{-a} \cdot (1 + N)^{-a|\mathbf{x}_i|} \equiv (1 + N)^{Z_i} \cdot R_i^N \pmod{N^2},$$
  dengan keacakan hasil:
  $$R_i \equiv \left(\prod_{j \in \text{supp}(\mathbf{x}_i)} r_j\right)^{a+b} \cdot \left(\prod_{j=1}^L r_j\right)^{-a} \pmod N.$$
- Karena klinisi memegang `sk = (p, q)` (tahu `φ(N)` dan `N^{−1} mod φ(N)`), dari `C_{Z_i} mod N ≡ R_i^N (mod N)` klinisi memulihkan `R_i` secara **eksak**, lalu menghilangkan faktor publik `R_{\text{all}} = \prod_{j=1}^L r_j \bmod N`:
  $$R_i \equiv (C_{Z_i} \bmod N)^{N^{-1} \bmod \varphi(N)} \pmod N, \qquad T_i \equiv R_i \cdot R_{\text{all}}^a \equiv \left(\prod_{j \in \text{supp}(\mathbf{x}_i)} r_j\right)^{a+b} \pmod N.$$

**Tiga tingkat serangan (semuanya bekerja walaupun `q ∈ {0,1}^L` 100% jujur dan lolos NIZK biner!):**
1. **Kueri `r_j` terstruktur satu lokus (berlaku untuk sembarang `|x_i|` dan `(a, b)`):** Pilih `r_{j*} = 2` dan `r_j = 1` untuk `j ≠ j*`. Maka `T_i = 2^{(a+b) x_{i, j*}} mod N` (`1` jika `x_{i, j*} = 0`; `2^{a+b}` jika `x_{i, j*} = 1`), membuka kolom `j*` seluruh `N` pasien dalam 1 kueri tanpa perlu akar `(a+b)`. *(Diverifikasi Python, `a+b = 6`: `x_{i,j*} = 0 → T_i = 1`, `x_{i,j*} = 1 → T_i = 64`.)*
2. **Kueri `r_j = p_j` (prima kecil ke-`j`) — ekstraksi penuh seluruh `supp(x_i)` dalam 1 kueri:** Dengan `gcd(a+b, φ(N)) = 1` (mudah diatur klinisi pembuat kunci, atau ambil akar kecil mod `p, q`), klinisi menghitung:
   $$U_i \equiv T_i^{(a+b)^{-1} \bmod \varphi(N)} \equiv \prod_{j \in \text{supp}(\mathbf{x}_i)} p_j \pmod N.$$
   Untuk `L = 4096` (`p_{4096} = 38.873`, `15,25` bit), modulus Paillier 3072-bit menampung produk hingga **`|x_i| ≤ 191–201` lokus tanpa *wrap-around* mod `N`** (untuk `L = 8192`, `p_{8192} ≈ 84.017 < 2^{17}`, hingga **`|x_i| ≤ 180` lokus** — mencakup **100%** rekam JPT/EAS/ALL A1/A2 di WP1!). Pembagian coba oleh `p_1, …, p_L` (< 1 ms) memulihkan **seluruh `supp(x_i)` secara eksak**!
   - *Verifikasi Python reviewer (SYNTHETIC, Paillier eksak `N` 1200-bit, `L = 4096`, `|x_i| = 60`, `a/b = 1/4`, `q` biner jujur `|q| = 40`):* `tmp == 1`, **`60/60` lokus `supp(x_i)` pulih 100% eksak** dalam 1 kueri.
3. **Bahkan untuk `r_j` acak jujur (klinisi semi-honest yang menyimpan `r_j` miliknya):** `U_i` tetap membocorkan kesamaan rekam (`U_i = U_k ⇒ x_i = x_k`), rekam berbobot 1 (`U_i ∈ {r_j}`), serta selisih 1–2 lokus antar-kerabat (`U_i U_k^{−1} ≡ r_a r_b^{−1}`) dalam `O(L)`.

### 2b. Apakah satu eksponensiasi `r_i^N mod N^2` per rekam cukup menutupnya? **YA — CUKUP SECARA SEMPURNA (kebocoran 0 bit), dengan 2 prasyarat validitas & 1 catatan implementasi**

**Bukti teoretis-informasi:**
- Bila `N` adalah modulus Paillier yang valid (`gcd(N, φ(N)) = 1`) dan setiap ciphertext masukan valid di `Z_{N^2}^*` (`gcd(C_j, N) = 1`), maka berlaku dekomposisi hasil kali langsung:
  $$\mathbb{Z}_{N^2}^* \cong \langle 1 + N \rangle \times \{r^N \bmod N^2 : r \in \mathbb{Z}_N^*\}.$$
- Ketika RS memilih `r_{\text{fresh}, i} \leftarrow_\$ \mathbb{Z}_N^*` **segar, independen, dan seragam** untuk tiap rekam `i`, lalu menghitung `C'_{Z_i} = C_{Z_i} \cdot r_{\text{fresh}, i}^N \pmod{N^2}`, komponen keacakannya menjadi:
  $$R'_i \equiv R_i \cdot r_{\text{fresh}, i} \pmod N.$$
- Berdasarkan sifat *one-time pad* grup pada `(\mathbb{Z}_N^*, \cdot)`, `R'_i` berdistribusi **seragam eksak pada `Z_N^*` dan independen secara statistik (kebocoran 0 bit) dari `R_i` maupun `supp(x_i)`**, bahkan terhadap klinisi tak terbatas secara komputasi yang mengetahui `(p, q)` dan merancang `r_j` sembarang. *(Diverifikasi Python: `Z_dec == Z_true` eksak dan `R'_i = R_i · r_fresh mod N` seragam.)*

**Dua prasyarat batas (penting bila klinisi jahat juga membangkitkan kunci) + catatan WP4b-A:**
1. **`gcd(C_j, N) = 1` untuk semua `j`:** otomatis terjamin bila RS memverifikasi koprimalitas atau menghitung `(∏ C_j)^{−a} mod N^2` (invers gagal bila ada `C_j` tak koprima `N`).
2. **Modulus Paillier valid (`gcd(N, φ(N)) = 1`):** jika klinisi jahat sengaja membangkitkan `N` cacat dengan `d = gcd(N, φ(N)) > 1` dan menaruh `C_j` di luar subgrup `⟨1+N⟩ · G_N`, perkalian dengan `r^N ∈ G_N` mempertahankan kosetnya. Pada keygen baku (`|p| = |q|`), `gcd(N, φ(N)) = 1` selalu berlaku; nyatakan sebagai asumsi kunci publik valid.
3. **Catatan biaya & `phe` untuk WP4b-A:** Di pustaka `phe`, operasi homomorfik **tidak** otomatis memanggil `.obfuscate()` (`r^N mod N^2`) sehingga varian dengan/tanpa `.obfuscate()` yang diusulkan v7 (baris 280, 299) tepat. Catat juga bahwa `r_i^N mod N^2` hanya bergantung pada `pk = N` (bukan `q` atau `x_i`): bila `pk` klinisi persisten, RS dapat **memprahitung** kumpulan `r^N mod N^2` secara offline (biaya online turun menjadi 1 perkalian `mod N^2`), sedangkan untuk `pk` sementara per kueri, 1 eksponensiasi 3072-bit harus dihitung online dan kemungkinan besar mendominasi waktu per rekam.

---

## Temuan Minor Ringan (Opsional — Tidak Menghalangi Putusan TERIMA)

1. **N1 (Minor — Baris pembuka §3b L270):** Baris 270 masih menulis `Fungsi yang dibandingkan identik: b_i = 1(Z_i ≥ 0)...`, sedangkan baris 305 sudah dengan benar mempersempit *"Yang disamakan"* menjadi **`fungsi Z_i dan ambang τ`** (karena WP4b-A hanya mengevaluasi `⟦Z_i⟧`, bukan `b_i`). Selaraskan kalimat pembuka baris 270 saat sempat.
2. **N2 (Minor — Ketepatan kalimat L286):** Sel `Klinisi melihat` (baris 286) menulis `Z_i utuh per rekam di WP4b-A (sehingga c_i dan |x_i|)`. Dari satu kueri saja, `Z_i = (a+b) c_i − a(|q| + |x_i|)` adalah 1 persamaan dengan 2 variabel tak diketahui `(c_i, |x_i|)` (berbeda dari RS yang tahu `|x_i|`!); yang langsung bocor ke klinisi adalah skor `Z_i`, batas bawah `c_i` & `|x_i|`, kelas `|x_i| mod (a+b)`, serta alel individual lewat diferensial 2 kueri (`ΔZ_i`). Lebih akurat ditulis `(sehingga skor Z_i utuh, batas c_i/|x_i|, dan alel lewat diferensial 2 kueri)`.
3. **N3 (Minor — Kosmetik L760 & catatan brief WP4b-A):** Tajuk tabel gerbang di Lampiran D baris 760 masih tertulis `Usulan (v3–v6)` walau baris `G-z` (L776) sudah memuat perubahan v7. Saat menyusun brief WP4b-A, sertakan catatan asumsi kunci Paillier valid (`gcd(N, φ(N)) = 1`, `gcd(C_j, N) = 1`) dan pisahkan pengukuran `.obfuscate()` online vs prahitung offline `r^N mod N^2`.
