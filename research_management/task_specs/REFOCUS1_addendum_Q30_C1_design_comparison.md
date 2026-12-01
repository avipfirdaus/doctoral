# REFOCUS1 — Tambahan brief: keputusan @avip Q30 (2026-11-27)

Diteruskan koordinator dari sesi Claude G7ix3 atas permintaan @avip ("setuju ya teruskan ke koordinator"). Berlaku untuk v2 usulan REFOCUS1.

## Keputusan @avip: isi C1
C1 = desain sistem + komparasi, dengan satu sudut security:
1. Desain: sirkuit BFV single-key depth 1 untuk Z_i, plus kebijakan kueri yang ditegakkan sistem (bukan bergantung pada kejujuran klien):
   - |q| dihitung ulang server dari ⟦q⟧ memakai rotasi yang sudah ada; klien tidak mengirim |q|.
   - Cek biner acak ⟦Σ r_j (q_j² − q_j)⟧ (depth 1).
   - τ_min > 1/w_min (τ = a/b publik → cek mudah), w_min, Query Budget B dicek sebelum bit dilepas.
2. Komparasi: BFV SIMD vs HE aditif (Paillier / Okamoto–Uchiyama, setting Pratapa & Essex 2024) untuk uji ambang yang sama di data 1000G yang sama. Ukur biaya (ms, KB, depth) DAN profil keamanan per pihak (siapa melihat apa, asumsi trust). TEE boleh hanya kualitatif.
   - JANGAN bandingkan dengan MP-SPDZ di C1 — itu kontribusi J1 (G3); jaga aturan >70% materi baru di J1.
   - Tabel kualitatif literatur saja tidak dipakai sebagai kontribusi C1 (lebih cocok J3-A).
3. Serangan probe 1 bit (q = e_j, padding, Mode A ≈ Beacon) = motivasi saja (1 paragraf + 1 angka dari E1), bukan kontribusi utama, supaya C1 tidak runtuh bila serangan ternyata sudah ada di literatur.
4. Model ancaman C1: musuh utama = klinisi penanya jahat; cloud hanya ciphertext (IND-CPA); RS pemegang kunci melihat Z_i dan slot 1..n−1 → ditulis jujur sebagai keterbatasan single-key, diselesaikan di J1.

## Rencana task (usulan, menunggu gerbang dan kata "mulai")
- T0 cek literatur: novelty serangan probe dan cek biner acak; cari angka AHE (Paillier/OU) terbit untuk setting ini. Tidak butuh data.
- T1 WP1b ringkas: carrier .npy, satu panel tetap, spike-in S1 minimal (butuh G-a, G-b, G-d, G-m + "mulai").
- T2 verifikasi aljabar serangan dan syarat τ_min (tanpa data).
- T3 E1/E2 diperkecil: motivasi + kurva kecil keamanan vs utilitas.
- T4 E3: biaya pertahanan di OpenFHE (dasar vs + cek |q| + cek biner), REAL, L ∈ {4096, 8192}, 0 mismatch dengan plaintext.
- T4b baru: implementasi Paillier/OU untuk uji ambang yang sama (python-phe/gmpy2 belum terpasang; ±1–2 minggu) → tabel biaya + leakage.
- T5 draf C1 (Antigravity menulis, Claude gambar, review silang), butuh G-f.
- Keluar dari C1: ROC antar-metrik sebagai kontribusi, Jaccard tingkat gen, HPO, gnomAD/jMorp lanjutan, MPC, multi-RS. G-c dan G-e kemungkinan bisa ditutup.

## Masukan tambahan (analisis, belum diuji — periksa ulang)
- Padding: q = e_j + (k−1) lokus hampir pasti 0 → J = 1/(k+|x_i|−1) bila x_ij = 1, 0 bila tidak; τ ≤ 1/(k+w_max−1) tetap membuka alel, jadi w_min saja tidak cukup. τ_min > 1/w_min menahan irisan 1 (J ≤ 1/|q| ≤ 1/w_min); penyerang lalu butuh pengetahuan awal m−1 alel target. Framing: kebijakan menaikkan pengetahuan awal yang dibutuhkan, bukan menutup kebocoran → kurva pengetahuan awal vs peluang sukses.
- Penegakan kebijakan: τ publik (cek plaintext), |q| rahasia (cek di sirkuit/MPC + hitung ulang server). Budget B butuh identitas klinisi → masukkan sybil/autentikasi ke model ancaman atau tulis sebagai asumsi.
- Venue C1: yang krusial tanggal notifikasi vs syarat terbit ±Sep 2027 dan larangan submit ganda dengan ICCE-TW (29 Jan). Buat dua skenario urutan: (A) venue security dulu, cadangan sesudahnya; (B) ICCE-TW dulu, venue security untuk paper lain/Tahun 2. Format desain+komparasi bisa diringkas 2 hlm (ICCE-TW) atau diperpanjang (venue security).
- Venue J1: dengan framing security, pertimbangkan juga JISA / Computers & Security di samping IEEE Access (kuartil dan lama review [PERLU VERIFIKASI]); TIFS/TDSC kemungkinan terlalu lambat. Usul jadi gerbang baru.
- Risiko: serangan bisa dianggap "obvious" (mirip Beacon); ekspektasi bukti formal di lab security (Tahun 1 cukup sketsa simulasi semi-honest — sepakati dengan Sensei); hindari framing baru melebar lagi — C1 satu pesan.
