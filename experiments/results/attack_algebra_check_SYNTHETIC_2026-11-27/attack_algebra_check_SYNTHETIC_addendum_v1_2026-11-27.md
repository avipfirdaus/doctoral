# T2 — Addendum v1: tindak lanjut REV13 (SYNTHETIC, 2026-11-27)

**Label: SYNTHETIC.** Addendum ini melengkapi `attack_algebra_check_SYNTHETIC_2026-11-27.md` tanpa mengubahnya. Catatan, JSON, transkrip, PNG, dan kedua skrip T2 tetap apa adanya sebagai catatan historis.
Review yang ditanggapi: `internal_review/reviews/review_T2_attack_algebra_v1_2026-11-27.md` (REV13, Antigravity: TERIMA DENGAN REVISI; 0 kritis, 1 mayor, 4 minor).
Penulis: thread Claude penulis T2. Addendum ini belum direview.

## Temuan REV13 → tindakan

| Temuan | Tingkat | Tindakan | Lokasi |
|---|---|---|---|
| T1 — Klaim 5b tanpa biaya rotasi per pasien, tanpa alternatif siaran offline, tanpa risiko −a\|q\| di baris 2, dan "tanpa masking" terlalu luas | Mayor | **Diterima.** Biaya dihitung dari OFHE1 v2; siaran offline dan kebocoran −a\|q\| **diuji sendiri** di OpenFHE (uji kecil, kode di Lampiran); batas "tanpa masking" dipersempit ke C1 | §1 |
| T2 — Toleransi v ditulis ±1/τ | Minor | **Diterima.** Lebar total 1 + 1/τ, yaitu ±(1 + 1/τ)/2 dari titik tengah | §2 |
| T3 — Asumsi implisit u + v − r ≤ L dan v tetap | Minor | **Diterima.** Kedua asumsi ditulis; model *toggle* satu bit diturunkan dan contoh REV13 dicek | §3 |
| T4 — Makna "r tersembunyi" di single-key | Minor | **Diterima.** Kualifikasi ditulis | §4 |
| T5 — Higiene skrip dan nit redaksi | Minor | **Diterima sebagai daftar wajib di T4**; skrip T2 tidak diubah | §5 |

## 1. T1 — Klaim 5b: biaya, alternatif siaran offline, kebocoran −a|q|, dan batas masking

**Koreksi atas catatan utama §1 #5b, §4 (baris 5b), dan §5 #7.** Klaim aljabarnya tetap: bila ⟦c⟧, ⟦|q|⟧, dan ⟦|x_i|⟧ memakai tata letak jumlah yang sama, semua slot terpakai ⟦Z⟧ berisi Z.
Yang perlu ditambahkan adalah biaya, cara yang lebih murah, satu syarat konsistensi, dan batas berlakunya.

### 1a. Biaya bila ⟦|x_i|⟧ dijumlah-rotasi online per pasien

Angka dari `experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md` (SYNTHETIC; i5-9400, `OMP_NUM_THREADS=1`, OpenFHE 1.6.1, median ms).
Evaluasi server per pasien = `evalmult_ct_ct` + `slot_sum_manual` + `affine_Z_single_tau`.

| L | t | evalmult | slot_sum | affine Z | server per pasien | porsi slot_sum | + slot_sum kedua untuk \|x_i\| |
|---|---|---|---|---|---|---|---|
| 4096 | 65537 | 6,826 | 14,993 | 0,320 | 22,139 | 67,7% | 37,132 (+67,7%) |
| 4096 | 1032193 | 6,839 | 14,846 | 0,318 | 22,003 | 67,5% | 36,849 (+67,5%) |
| 8192 | 65537 | 6,831 | 16,207 | 0,320 | 23,358 | 69,4% | 39,565 (+69,4%) |
| 8192 | 1032193 | 6,811 | 16,139 | 0,320 | 23,270 | 69,4% | 39,409 (+69,4%) |

- Menjumlah-rotasi ⟦|x_i|⟧ online menambah 12 rotasi (L = 4096) atau 12 rotasi + 1 row-swap (L = 8192) **per pasien per kueri**: **+67,5% sampai +69,4%** waktu evaluasi server (angka di atas hanya penjumlahan median per operasi, bukan pengukuran ujung ke ujung).
- Menghitung ulang ⟦|q|⟧ hanya **sekali per kueri** (+14,8–16,2 ms per kueri, bukan per pasien), jadi biayanya terbagi atas N pasien.
- Pra-hitung `slot_sum(⟦x_i⟧)` sekali saat unggah menghindari biaya online, tetapi cloud menyimpan ciphertext kedua (256,8 KiB per pasien menurut OFHE1 v2) dan noise-nya membawa 12–13 rotasi.

### 1b. Alternatif tanpa rotasi: siaran offline ⟦|x_i|⟧ = [|x_i|]·L + [0]·(n − L)

RS sudah mengenkripsi ciphertext norma terpisah (OFHE1 v2: ct norma 256,8 KiB, `encrypt_norm` 4,44–4,46 ms). Cukup ubah isinya dari "|x_i| di slot 0" menjadi "|x_i| di semua slot panel".
Tidak ada rotasi tambahan per pasien, tidak ada ciphertext tambahan, dan ukuran ct sama. ⟦|q|⟧ tetap dihitung ulang server sekali per kueri.
REV13 melaporkan tata letak ini identik dengan versi "keduanya dirotasi". **Saya menguji sendiri** (uji kecil, Lampiran A):

| L | t | tata letak norma | 3 ulangan | slot baris 1 | slot baris 2 |
|---|---|---|---|---|---|
| 4096 | 65537 / 1032193 | norma di slot 0 saja (desain C1 lama) | identik | {Z = −15, (a+b)c = 80} | {0} |
| 4096 | 65537 / 1032193 | ⟦\|q\|⟧ dan ⟦\|x_i\|⟧ dirotasi | identik | {Z = −15} | {0} |
| 4096 | 65537 / 1032193 | ⟦\|q\|⟧ dirotasi + **⟦\|x_i\|⟧ siaran offline** | identik | {Z = −15} | {0} |
| 4096 | 65537 / 1032193 | **TIDAK SELARAS**: ⟦\|q\|⟧ 12 rotasi + row-swap, ⟦c⟧ 12 rotasi | identik | {Z = −15} | **{−40 = −a\|q\|}** |
| 8192 | 65537 / 1032193 | norma di slot 0 saja | identik | {−15, 80} | {80 = (a+b)c} |
| 8192 | 65537 / 1032193 | ⟦\|q\|⟧ dan ⟦\|x_i\|⟧ dirotasi | identik | {−15} | {−15} |
| 8192 | 65537 / 1032193 | ⟦\|q\|⟧ dirotasi + ⟦\|x_i\|⟧ siaran offline | identik | {−15} | {−15} |

Parameter uji: BFV, depth 1, `HEStd_128_classic`, n = 8192, a/b = 1/3, |q| = 40, |x_i| = 55, c = 20 (dipaksa beririsan), seed 20261127, semua 8192 slot didekripsi (khusus uji).
Hasil: **siaran offline identik dengan versi rotasi**, sesuai REV13. Ini 3 ulangan pada satu pasangan vektor per sel, jadi ini konfirmasi tata letak, bukan uji noise atau waktu.

### 1c. Syarat konsistensi tata letak (kebocoran −a|q| di baris 2, L = 4096)

Untuk L = 4096, ⟦c⟧ dijumlah di baris 1 saja (12 rotasi). Bila ⟦|q|⟧ dijumlah dengan 12 rotasi **ditambah row-swap**, |q| ikut tersalin ke baris 2, sehingga baris 2 ⟦Z⟧ berisi **−a|q|** (terkonfirmasi di tabel 1b).
Aturan untuk T4/C1: pakai `both_rows = (L == 8192)` yang **sama** untuk ⟦c⟧, ⟦|q|⟧, dan ⟦|x_i|⟧ (atau untuk siaran offline: isi tepat slot panel [0, L)).
Catatan: cek biner v3 (Σ_j (r_j q_j)(q_j − m_j)) tetap boleh memakai jumlah atas semua 8192 slot, karena ia memang harus mencakup slot di luar panel. Yang harus selaras adalah ketiga suku Z.

### 1d. Batas klaim "tanpa masking"

- **C1 single-key:** dengan tata letak selaras, slot 1..n−1 tidak lagi memuat besaran tambahan di luar Z (hanya salinan Z, atau 0 di baris 2 untuk L = 4096). Pemegang kunci tetap melihat Z dan tetap memegang sk (keterbatasan Q30 #4). Dalam batas itu masking slot 1..n−1 tidak diperlukan.
- **J1 (Enc2Share):** Z_i sendiri rahasia (keluaran resmi hanya 1 bit dari MPC). Mengisi slot 1..L−1 dengan Z_i **tidak** menggantikan masking aditif per share atau ekstraksi slot-0-saja sebelum/saat Enc2Share. **Masking tetap wajib di J1.**
- Kalimat catatan utama §5 #7 "kebocoran (a+b)c di slot 1..n−1 hilang tanpa masking" harus dibaca dengan dua batas ini, dan dengan siaran offline sebagai rekomendasi (bukan rotasi ⟦|x_i|⟧ per pasien).

## 2. T2 — Toleransi v

Koreksi catatan utama §1 #3, butir "Ketelitian v". Untuk (u, r) tetap, serangan bekerja untuk semua v ∈ ((1+τ)r/τ − u, (1+τ)(r+1)/τ − u]. Lebar totalnya 1 + 1/τ.
Jadi penyerang cukup mengetahui v dalam rentang selebar 1 + 1/τ, yaitu sekitar **±(1 + 1/τ)/2 ≈ ±1/(2τ) dari titik tengah**, bukan ±1/τ.
Contoh REV13 (dicek ulang dengan rumus di atas): τ = 1/5, u = 20, r = 12 → interval (52, 58], v ∈ {53, …, 58}: lebar 6, ±3 dari titik tengah.

## 3. T3 — Asumsi lemma ambang dan r_min

Koreksi catatan utama §1 #3. Syarat v ≥ τ·w_min dan bentuk tertutup r_min berlaku di bawah dua asumsi:
1. **Kapasitas panel:** u − 1 − r dummy harus muat di luar supp(x_i) ∪ {j}, jadi u + v − r ≤ L.
   Untuk parameter proyek (u, v ≤ w_max = 500, L ≥ 4096) berlaku u + v − r ≤ 1000 < 4096, jadi selalu aman. Skrip T2 (3j) melewati undian dengan u + v + 2 > L.
   Contoh tandingan REV13 di L kecil: L = 25, w_min = 20, v = 10, τ = 1/10 → r_min = 2, u = 20, butuh 17 dummy padahal hanya 14 slot non-karier tersedia.
2. **Model dua-dunia dengan bobot v tetap:** kedua dunia punya |x_i| = v; di dunia x_ij = 0 satu karier berada di luar q. Ini model "penyerang tahu v".
   - Bila modelnya *toggle* satu bit (dunia 0 = dunia 1 tanpa j, jadi v₀ = v₁ − 1 = w), syaratnya menjadi
     τ(u + w + 1)/(1+τ) − 1 ≤ r < τ(u + w)/(1+τ), interval selebar 1/(1+τ) < 1 [turunan saya, dari lemma ambang].
   - Akibatnya pada u tertentu bisa tidak ada r bulat, dan penyerang perlu menggeser u. Contoh REV13 dicek ulang: τ = 1/2, w = 10, w_min = 20 → u = 20: tidak ada r; u = 21: r = 10.
   - Bentuk tertutup r_min di catatan utama hanya untuk model v tetap. Untuk model toggle saya belum menurunkan bentuk tertutup atau batas pergeseran u.

## 4. T4 — "r tersembunyi" di C1 single-key

Koreksi catatan utama §1 #5a (kalimat "nilai seragam (bila r tersembunyi darinya)").
Sifat "pemegang kunci hanya mempelajari 1 bit lolos/gagal" hanya bermakna bila **pemilih r terpisah dari pemegang kunci**. Contohnya cloud memilih r di C1, atau koin publik komite dengan dekripsi terdistribusi di J1.
Bila RS pemegang kunci sendiri yang memilih r (salah satu opsi C1), S yang tidak nol tidak independen dari q di mata RS.
Ini tidak menambah kebocoran baru di C1: RS single-key memegang sk dan sudah bisa mendekripsi ⟦q⟧ langsung (keterbatasan Q30 #4). Sifat itu baru relevan di J1.

## 5. T5 — Daftar wajib di T4 (skrip T2 tidak diubah)

Wajib diterapkan pada skrip T4/E3, atau pada versi baru (`_v2`) skrip T2 bila dipakai ulang:
1. **Kode keluar:** skrip pengecekan harus keluar dengan kode ≠ 0 bila ada FAIL di luar daftar FAIL yang disengaja (di T2: `2e.tau_min_not_block_c>=2`, `3f.v1_any_tau_with_wmin`). T2 selalu `return 0`.
2. **r seragam di Z_t:** pakai `randrange(t)` di semua tempat. `check_unused_slot_gap` di T2 memakai `randrange(1, t)`. Ini tidak mengubah hasil R1a (satu contoh deterministik), tetapi tidak seragam dengan bagian lain.
3. **Cek semua slot di OpenFHE:** dekripsi dengan `SetLength(N)` dan cek semua 8192 slot (bukan slot 0 saja) untuk cek biner dan ⟦Z⟧. REV13 sudah memverifikasi ini secara terpisah (5/5 semua slot, 10/10 untuk input ±(t−1)/2 dan k = 3 cek paralel); itu angka REV13, belum ada di `experiments/results/`.
4. **`OMP_NUM_THREADS=1`** untuk setiap run yang melaporkan waktu, dan tanpa beban paralel lain di mesin. REV13 mendapat ±23,4–23,8 ms per evaluasi cek dengan `OMP_NUM_THREADS=1`, dibanding 36–440 ms di T2 (menurut REV13; T2 berjalan bersamaan dengan skrip aljabar dan tanpa `OMP_NUM_THREADS=1`).
5. **Konsistensi tata letak** `both_rows = (L == 8192)` untuk ⟦c⟧, ⟦|q|⟧, ⟦|x_i|⟧, plus kontrol negatif −a|q| di baris 2 (§1c).
6. **Siaran offline ⟦|x_i|⟧** sebagai tata letak default (§1b), dengan pembanding norma di slot 0.

Nit redaksi catatan utama (dicatat di sini, catatan utama tidak diubah):
- §6 "angka ms di §3 hanya dari uji kecil ini": tabel §3 memang tidak memuat ms; yang dimaksud adalah angka ms di JSON/transkrip OpenFHE.
- §4 "31/33 PASS; 2 FAIL": tabel §4 menampilkan **3** sel GAGAL (2d, 2e, 3f). 2d dicatat PASS di skrip karena skrip menguji bahwa τ = 1/w_min memang bocor; di tabel, klaim "τ = 1/w_min cukup" yang GAGAL.

## Lampiran A — Kode dan keluaran uji tata letak (§1b–§1c)

Dijalankan 2026-11-27 dengan `OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I <skrip>`. Skrip disimpan di scratchpad sesi (tidak di repo, karena brief addendum meminta satu berkas baru); kodenya disalin utuh di bawah supaya bisa dijalankan ulang.

```python
# T2 addendum / REV13 T1 — slot layout of [[Z]] for four norm layouts (SYNTHETIC, OpenFHE BFV, depth 1).
import random, openfhe as ofhe
N, ROW, SWAP, SEED = 8192, 4096, 2 * 8192 - 1, 20261127
a, b = 1, 3

def ctx(t):
    p = ofhe.CCParamsBFVRNS(); p.SetPlaintextModulus(t); p.SetMultiplicativeDepth(1); p.SetBatchSize(N)
    p.SetSecurityLevel(ofhe.SecurityLevel.HEStd_128_classic)
    cc = ofhe.GenCryptoContext(p)
    for f in (ofhe.PKESchemeFeature.PKE, ofhe.PKESchemeFeature.KEYSWITCH, ofhe.PKESchemeFeature.LEVELEDSHE,
              ofhe.PKESchemeFeature.ADVANCEDSHE):
        cc.Enable(f)
    kp = cc.KeyGen(); cc.EvalMultKeyGen(kp.secretKey)
    cc.EvalRotateKeyGen(kp.secretKey, [1 << k for k in range(12)])
    sm = cc.EvalAutomorphismKeyGen(kp.secretKey, [SWAP])
    return cc, kp, sm

def ssum(cc, ct, sm, swap):
    for k in range(12):
        ct = cc.EvalAdd(ct, cc.EvalRotate(ct, 1 << k))
    return cc.EvalAdd(ct, cc.EvalAutomorphism(ct, SWAP, sm)) if swap else ct

def rows(cc, sk, ct, t):
    pt = cc.Decrypt(sk, ct); pt.SetLength(N)
    v = [x % t for x in pt.GetPackedValue()]
    v = [x - t if x > (t - 1) // 2 else x for x in v]
    return sorted(set(v[:ROW])), sorted(set(v[ROW:]))

rng = random.Random(SEED)
for t in (65537, 1032193):
    cc, kp, sm = ctx(t)
    E = lambda vec: cc.Encrypt(kp.publicKey, cc.MakePackedPlaintext(vec))
    P = lambda k: cc.MakePackedPlaintext([k] * N)
    for L in (4096, 8192):
        swap = (L == 8192)
        for rep in range(3):
            q = [0] * N; x = [0] * N
            pick = rng.sample(range(L), 75)          # 40 query loci, 55 record loci, overlap c = 20
            for j in pick[:40]: q[j] = 1
            for j in pick[20:75]: x[j] = 1
            u, v = sum(q), sum(x); c = sum(qi * xi for qi, xi in zip(q, x)); Zt = (a + b) * c - a * (u + v)
            cq, cx = E(q), E(x)
            cc_ip = ssum(cc, cc.EvalMult(cq, cx), sm, swap)
            Zf = lambda cu, cv: cc.EvalSub(cc.EvalMult(cc_ip, P(a + b)), cc.EvalMult(cc.EvalAdd(cu, cv), P(a)))
            lay = {
              "slot0_norms": Zf(E([u] + [0] * (N - 1)), E([v] + [0] * (N - 1))),
              "both_recomputed": Zf(ssum(cc, cq, sm, swap), ssum(cc, cx, sm, swap)),
              "q_recomputed+x_offline_bcast": Zf(ssum(cc, cq, sm, swap), E([v] * L + [0] * (N - L))),
            }
            if L == 4096:
                lay["MISMATCH_q_with_rowswap"] = Zf(ssum(cc, cq, sm, True), E([v] * L + [0] * (N - L)))
            for name, ct in lay.items():
                r1, r2 = rows(cc, kp.secretKey, ct, t)
                print(f"t={t} L={L} rep={rep} {name:30s} Z={Zt:5d} (a+b)c={(a+b)*c:4d} -a|q|={-a*u:4d} "
                      f"row1={r1[:4]}{'...' if len(r1) > 4 else ''} row2={r2[:4]}{'...' if len(r2) > 4 else ''}")
    ofhe.ClearEvalMultKeys(); cc.ClearEvalAutomorphismKeys()
```

Keluaran (diringkas per sel; ketiga ulangan identik di setiap sel):

| L | t | tata letak | ulangan | nilai |
|---|---|---|---|---|
| 4096 | 65537 | slot0_norms | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15, 80] row2=[0] |
| 4096 | 65537 | both_recomputed | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[0] |
| 4096 | 65537 | q_recomputed+x_offline_bcast | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[0] |
| 4096 | 65537 | MISMATCH_q_with_rowswap | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[-40] |
| 8192 | 65537 | slot0_norms | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15, 80] row2=[80] |
| 8192 | 65537 | both_recomputed | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[-15] |
| 8192 | 65537 | q_recomputed+x_offline_bcast | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[-15] |
| 4096 | 1032193 | slot0_norms | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15, 80] row2=[0] |
| 4096 | 1032193 | both_recomputed | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[0] |
| 4096 | 1032193 | q_recomputed+x_offline_bcast | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[0] |
| 4096 | 1032193 | MISMATCH_q_with_rowswap | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[-40] |
| 8192 | 1032193 | slot0_norms | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15, 80] row2=[80] |
| 8192 | 1032193 | both_recomputed | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[-15] |
| 8192 | 1032193 | q_recomputed+x_offline_bcast | 3/3 identik | Z=  -15 (a+b)c=  80 -a|q|= -40 row1=[-15] row2=[-15] |
