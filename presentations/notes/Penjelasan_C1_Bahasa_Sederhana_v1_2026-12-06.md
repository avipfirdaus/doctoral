Dengan bahasa paling sederhana, begini gambaran utuh **C1**:

---

### 1. Intinya C1 Itu Tentang Apa?

Bayangkan **satu rumah sakit** mengunci data DNA pasiennya memakai enkripsi **BFV (OpenFHE)**, lalu menitipkannya ke **cloud**. Seorang dokter mengirim kueri DNA terenkripsi untuk bertanya: *"Ada pasien yang mirip secara genetik (Jaccard $\ge \tau$)?"*

Masalahnya: **dokter penanya bisa saja curang** — misalnya mengirim angka selain 0/1, berbohong soal jumlah variannya (`|q|`), atau menyelipkan angka `1` di slot kosong untuk memancing data pasien.

Jadi di **C1**, kita membuat sistem pencarian versi **1 rumah sakit (*single-key*)** yang **memaksa pagar keamanan kueri berjalan di atas data terenkripsi**, lalu kita **mengukur berapa mahalnya pagar itu, membongkar jebakan teknisnya, dan menunjukkan batas keamanannya secara jujur** pada data DNA manusia asli (**1000 Genomes Chr22**).

---

### 2. Apa Kontribusi Utama C1?

Karena rumus Jaccard tanpa pembagian (Shimizu 2015) dan cek biner acak (EdalatNejad 2023) sudah ada di paper orang lain, **C1 TIDAK mengklaim rumus atau enkripsi baru**. Kontribusi utama C1 ada **3 hal nyata**:

1. **Mengukur "harga" pagar keamanan pada DNA varian langka asli:**
   Kita mengukur selisih waktu dan ukuran data saat pagar keamanan dipasang bertahap:
   - *Tahap 1:* Pencarian Jaccard terenkripsi polos.
   - *Tahap 2:* + Cloud menghitung ulang ukuran kueri `|q|` (supaya dokter tidak bisa bohong).
   - *Tahap 3:* + Cek biner acak 3 kali (`k = 3`) supaya dokter hanya boleh mengirim 0/1.
   - **Pesan utamanya:** Pagar keamanan ini cuma dihitung **sekali per kueri** (bukan per pasien), jadi biayanya tetap kecil saat jumlah pasien di rumah sakit membesar.
2. **Membongkar 3 jebakan implementasi keamanan di BFV (*security pitfalls*):**
   Hal-hal teknis yang kalau salah sedikit bisa membuat keamanan jebol atau kueri gagal:
   - **Celah slot kosong:** Kalau 60 slot cadangan / slot sisa tidak dikunci dengan masker `m_j = 0`, penanya nakal bisa menaruh `1` di sana untuk memalsukan `|q|`.
   - **Urutan perkalian salah bikin kueri sah ditolak:** Di BFV depth-1, urutan perkalian biasa membuat *noise* meledak sehingga 19–20 dari 20 kueri sah ditolak; harus diubah urutannya menjadi `(r ⊙ q) ⊙ (q − m)` baru lulus 20/20.
   - **Kebocoran slot samping:** Cara penyusunan data lama menyisakan salinan skor di slot lain (`1..n−1`); merapikan tata letak menutup sisa itu tanpa menambah waktu hitung.
3. **Menunjukkan *trade-off* dan batas *single-key* secara jujur (jembatan ke J1):**
   - Dibanding enkripsi lama (**Paillier**), BFV bisa menegakkan cek kueri secara otomatis di cloud.
   - **Tapi ada kelemahan jujur di versi 1 rumah sakit:** rumah sakit pemegang kunci masih melihat skor mentah $Z_i$ dan `|q|`, sehingga ia bisa menghitung balik irisan $c_i$ (dan berpotensi membongkar sebagian kueri dokter). Kelemahan inilah yang menjadi alasan mengapa **J1** (3 rumah sakit berbagi kunci + MPC) dibutuhkan.

---

### 3. Yang Dilakukan di C1 Itu Ngapain Saja? (4 Langkah Kerja)

1. **Siapkan data DNA asli (`WP1b` — sudah selesai):**
   Mengambil data VCF asli 1000 Genomes Chr22 (`JPT` 104 orang, `EAS` 504 orang, `ALL` 2.504 orang), menyaring varian langka (<1%), lalu mengubahnya jadi tabel 0/1 (`L = 4096` dan `8192`).
2. **Cari ambang $\tau$ yang masuk akal di data biasa/plaintext (`WP4a` — mulai sekarang):**
   Menanam mutasi penyakit langka tiruan yang realistis (**1 gen `PLA2G6`, 4 mutasi** pada 20 pasien buatan, dibagi 10 kalibrasi & 10 uji), lalu mengukur akurasi (*ROC/AUPRC*) untuk menemukan nilai ambang $\tau = a/b$ yang pas.
3. **Jalankan versi terenkripsi & ukur angka nyata (`WP4`, `WP4b`, & cek kebocoran):**
   - Menjalankan sistem **OpenFHE BFV** pada data DNA asli dan memastikan hasilnya **100% sama (0 salah)** dengan hitungan biasa.
   - Mengukur waktu (milidetik) per kueri vs per pasien dan ukuran ciphertext (KB) untuk 3 tingkat pagar keamanan tadi.
   - Mengukur pembanding **Paillier** (jika masuk di venue final) serta mengukur langsung seberapa besar kebocoran $c_i$ ke rumah sakit pemegang kunci.
4. **Menulis & mereview draf paper C1 (`WP5–WP6` — target siap 29 Jan 2027):**
   Merangkum sistem, tabel pengukuran biaya, 3 jebakan implementasi, dan batas *single-key* menjadi naskah paper konferensi yang siap disubmit.

---

### 4. Apa Output Akhir C1?

- **1 naskah paper konferensi siap submit (target 29 Januari 2027)** dengan fokus *security* (tanpa MPC dan tanpa multi-RS, supaya >70% materi baru tetap aman untuk **J1**).
- **4 bukti eksperimen terverifikasi pada data DNA asli (`experiments/results/`):**
  1. Tabel akurasi & ambang $\tau$ terkalibrasi pada `PLA2G6` (`WP4a`).
  2. Tabel biaya waktu & ukuran ciphertext BFV (polos vs + `|q|` vs + cek biner `k=3`, 0 *mismatch* dengan plaintext) (`WP4`).
  3. Tabel pembanding biaya & siapa-melihat-apa melawan Paillier (`WP4b`).
  4. Angka pengukuran kebocoran kueri ke rumah sakit pemegang kunci (dasar motivasi ke **J1**).