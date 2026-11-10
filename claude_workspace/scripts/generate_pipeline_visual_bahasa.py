#!/usr/bin/env python3
"""
Generates a high-resolution visual infographic in Bahasa Indonesia using PIL (Pillow):
1. Tahap 1: Bedah Isi File Genomik (.vcf.gz vs CSV converted_chr22 - Publik vs Rahasia)
2. Tahap 2 (Step 0): Strategi 3-Tier (JPT 104 -> EAS 504 -> ALL 2,504) & Konversi ke Matriks Biner .npy
3. Tahap 3: Kenapa Jaccard Similarity (Anti 0-0 Inflation) & Rumus Silang Bebas-Pembagian (Z_i)
4. Tahap 4 (Step 1): Enkripsi RLWE-BFV SIMD di jaccard_bfv_singlekey.py -> Keputusan 1-Bit
"""
import os
from PIL import Image, ImageDraw, ImageFont


def get_font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def get_mono_font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/courbd.ttf" if bold else "C:/Windows/Fonts/cour.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return get_font(size, bold)


def draw_down_arrow(draw, cx, y1, y2, label=None, color=(15, 23, 42)):
    draw.line([(cx, y1), (cx, y2 - 14)], fill=color, width=5)
    draw.polygon([(cx - 12, y2 - 16), (cx + 12, y2 - 16), (cx, y2)], fill=color)
    if label:
        f_lbl = get_font(19, bold=True)
        bbox = draw.textbbox((0, 0), label, font=f_lbl)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        bx1 = cx + 22
        by1 = (y1 + y2) // 2 - th // 2 - 8
        draw.rounded_rectangle([bx1, by1, bx1 + tw + 24, by1 + th + 16], radius=8,
                               fill=(254, 249, 195), outline=color, width=2)
        draw.text((bx1 + 12, by1 + 6), label, fill=color, font=f_lbl)


def draw_right_arrow(draw, x1, x2, cy, color=(109, 40, 217)):
    draw.line([(x1, cy), (x2 - 12, cy)], fill=color, width=4)
    draw.polygon([(x2 - 14, cy - 10), (x2 - 14, cy + 10), (x2, cy)], fill=color)


def main():
    W, H = 2400, 2720
    img = Image.new("RGB", (W, H), (248, 250, 252))
    draw = ImageDraw.Draw(img)

    # Fonts
    f_h1 = get_font(38, bold=True)
    f_sub = get_font(22, bold=False)
    f_sec = get_font(26, bold=True)
    f_card_title = get_font(23, bold=True)
    f_body = get_font(20, bold=False)
    f_body_b = get_font(20, bold=True)
    f_mono = get_mono_font(19, bold=True)

    # ================= HEADER =================
    draw.rectangle([0, 0, W, 130], fill=(15, 23, 42))
    draw.rectangle([0, 130, W, 138], fill=(37, 99, 235))
    draw.text((W // 2, 42), "BAGAN VISUAL END-TO-END: DARI FILE GENOMIK (.VCF.GZ) KE ENKRIPSI HOMOMORFIK (BFV)",
              fill=(255, 255, 255), font=f_h1, anchor="mm")
    draw.text((W // 2, 92), "Alur Data Step 0 (vcf_jpt_filter_measure.py) -> Strategi 3-Tier (JPT/EAS/ALL) -> Matriks Biner (.npy) -> Step 1 (jaccard_bfv_singlekey.py)",
              fill=(147, 197, 253), font=f_sub, anchor="mm")

    # ================= TAHAP 1: FILE VCF MENTAH VS CSV (Y: 160..690) =================
    y1_top, y1_bot = 160, 690
    draw.rounded_rectangle([40, y1_top, W - 40, y1_bot], radius=16, fill=(255, 255, 255), outline=(37, 99, 235), width=3)
    draw.rounded_rectangle([40, y1_top, W - 40, y1_top + 56], radius=16, fill=(29, 78, 216))
    draw.rectangle([40, y1_top + 30, W - 40, y1_top + 56], fill=(29, 78, 216))
    draw.text((W // 2, y1_top + 28),
              "TAHAP 1: BEDAH ISI FILE GENOMIK (ALL.chr22...vcf.gz — 196 MB, 1.103.547 Baris Varian x 2.513 Kolom)",
              fill=(255, 255, 255), font=f_sec, anchor="mm")

    # Left Card: Columns 1-8 Public
    draw.rounded_rectangle([70, y1_top + 80, 1170, y1_bot - 25], radius=12, fill=(239, 246, 255), outline=(59, 130, 246), width=2)
    draw.text((620, y1_top + 110), "KOLOM 1 s/d 8: KAMUS METADATA MUTASI (TERBUKA / PUBLIK)",
              fill=(30, 64, 175), font=f_card_title, anchor="mm")
    draw.text((620, y1_top + 142), "Diekstrak ke: data/processed/chr22_csv/chr22_variants_part1..3.csv",
              fill=(29, 78, 216), font=f_mono, anchor="mm")

    left_lines = [
        "• Contoh Baris 7:  CHROM=22 | POS=16050568 | REF=C | ALT=A | AC=2 | AN=5008",
        "• POS (16050568) : Alamat koordinat fisik mutasi pada untai DNA Kromosom 22.",
        "• REF (C) & ALT (A): Huruf DNA normal ('C') berubah menjadi huruf mutasi ('A').",
        "• AC (2) & AN (5008): Dari 5.008 kromosom (2.504 orang x 2), mutasi ini cuma muncul 2 kali!",
        "• AF (0,000399) & EAS_AF (0,002): Frekuensi Global (0,04%) & Asia Timur (0,2% -> Langka <1%).",
        "• IS_BIALLELIC_SNP = True: Total ada 1.055.454 SNP murni (196.714 langka di Asia Timur).",
        "",
        "[STATUS PRIVASI]: TIDAK DIENKRIPSI (Kamus Posisi Publik / Shared Schema).",
        "Semua Rumah Sakit memakai daftar posisi ini sebagai urutan indeks kotak ke-1 s/d ke-L."
    ]
    ty = y1_top + 178
    for ln in left_lines:
        is_hl = ln.startswith("[STATUS")
        draw.text((95, ty), ln, fill=(30, 64, 175) if is_hl else (15, 23, 42), font=f_body_b if is_hl else f_body)
        ty += 34

    # Right Card: Columns 10-2513 Private
    draw.rounded_rectangle([1230, y1_top + 80, W - 70, y1_bot - 25], radius=12, fill=(254, 242, 242), outline=(220, 38, 38), width=2)
    draw.text((1780, y1_top + 110), "KOLOM 10 s/d 2513: PROFIL GENOTIPE 2.504 PASIEN (RAHASIA)",
              fill=(153, 27, 27), font=f_card_title, anchor="mm")
    draw.text((1780, y1_top + 142), "Hanya ada di file .vcf.gz asli (Sengaja dibuang dari CSV agar muat di Excel)",
              fill=(185, 28, 28), font=f_mono, anchor="mm")

    right_lines = [
        "• Kolom HG00096 .. NA18939 (Jepang) .. NA21144 (1 Kolom = 1 Individu Manusia).",
        "• Isi sel: '0|0' (Normal), '0|1' atau '1|0' (Heterozigot), '1|1' (Homozigot Mutasi).",
        "  (Angka kiri '|' = kromosom warisan Ayah; angka kanan '|' = warisan Ibu).",
        "• Mengapa Wajib Dilindungi Ketat (Privacy-Preserving)?",
        "  1) Mutasi langka (AC=1..10) adalah sidik jari genetik unik (3-5 titik = 100% re-identifikasi).",
        "  2) Permanen (tidak bisa diganti seperti password) & mengikat keluarga kandung.",
        "  3) Korelasi Linkage Disequilibrium (LD) memungkinkan rekonstruksi alel berantai.",
        "",
        "[STATUS PRIVASI]: WAJIB DIENKRIPSI DENGAN FHE (Menjadi Ciphertext [[x_i]] & [[|x_i|]])."
    ]
    ty = y1_top + 178
    for ln in right_lines:
        is_hl = ln.startswith("[STATUS")
        draw.text((1255, ty), ln, fill=(153, 27, 27) if is_hl else (15, 23, 42), font=f_body_b if is_hl else f_body)
        ty += 34

    draw_down_arrow(draw, W // 2, y1_bot, 755, "Step 0: Ekstraksi oleh vcf_jpt_filter_measure.py")

    # ================= TAHAP 2: STEP 0 & STRATEGI 3-TIER (Y: 755..1425) =================
    y2_top, y2_bot = 755, 1425
    draw.rounded_rectangle([40, y2_top, W - 40, y2_bot], radius=16, fill=(255, 255, 255), outline=(5, 150, 105), width=3)
    draw.rounded_rectangle([40, y2_top, W - 40, y2_top + 56], radius=16, fill=(4, 120, 87))
    draw.rectangle([40, y2_top + 30, W - 40, y2_top + 56], fill=(4, 120, 87))
    draw.text((W // 2, y2_top + 28),
              "TAHAP 2 (STEP 0): MENGAPA URUTANNYA JPT (104) -> EAS (504) -> ALL (2.504) & KONVERSI KE .NPY",
              fill=(255, 255, 255), font=f_sec, anchor="mm")

    tiers = [
        (70, 790, "Tier 1a: --pop JPT (N = 104 Orang)",
         [
             "• 104 Warga Jepang di Tokyo (208 haplotipe).",
             "• Relevansi Riset: Sesuai ekosistem RS Univ.",
             "  Okayama (pusat klinis jaringan IRUD Jepang).",
             "• Tujuan Biologis: Mengontrol bias etnis",
             "  (Population Stratification) agar kecocokan",
             "  murni karena penyakit, bukan kesamaan ras.",
             "• Keterbatasan jika sendiri: 1% dari 208 = 2",
             "  kopi alel (mayoritas mutasi cuma milik 1 orang)."
         ]),
        (830, 1570, "Tier 1b: --pop EAS (N = 504 Orang)",
         [
             "• 504 Orang Asia Timur (1.008 haplotipe:",
             "  JPT 104 + CHB 103 + CHS 105 + CDX 93 + KHV 99).",
             "• Tujuan Statistik: Memecahkan masalah N=104!",
             "  Pada 1.008 kromosom serumpun Asia Timur,",
             "  MAF_EAS < 1% = 1 s/d 10 salinan alel.",
             "• Menghasilkan 196.714 SNP langka Asia Timur",
             "  yang kaya secara statistik (bebas singleton).",
             "• Digunakan bersama Tier 1a di Paper C1 & J1."
         ]),
        (1610, W - 70, "Tier 2: --pop ALL (N = 2.504 Orang)",
         [
             "• Seluruh 2.504 Individu 1000 Genomes Phase 3",
             "  (5.008 haplotipe dari 26 populasi dunia).",
             "• Dipetakan ke 3 Rumah Sakit Simulasi:",
             "  RS H1 = 835, RS H2 = 835, RS H3 = 834 pasien.",
             "• Tujuan Komputasi Q1 (Paper J1): Menyajikan",
             "  kurva skalabilitas nyata (N = 104 -> 504 ->",
             "  1.000 -> 2.504) untuk menguji beban waktu",
             "  komputasi FHE & trafik jaringan LAN/WAN."
         ])
    ]
    for x_left, x_right, t_title, t_lines in tiers:
        draw.rounded_rectangle([x_left, y2_top + 78, x_right, y2_top + 415], radius=12,
                               fill=(236, 253, 245), outline=(16, 185, 129), width=2)
        draw.text(((x_left + x_right) // 2, y2_top + 108), t_title,
                  fill=(6, 95, 70), font=f_card_title, anchor="mm")
        ty = y2_top + 140
        for ln in t_lines:
            draw.text((x_left + 20, ty), ln, fill=(15, 23, 42), font=f_body)
            ty += 31

    # Bottom sub-box of Tahap 2: Binary .npy extraction
    draw.rounded_rectangle([70, y2_top + 435, W - 70, y2_bot - 22], radius=12,
                           fill=(240, 253, 244), outline=(5, 150, 105), width=2)
    draw.text((W // 2, y2_top + 465),
              "MEKANISME KONVERSI KE MATRIKS BINER 0/1 (.NPY) DI DALAM vcf_jpt_filter_measure.py:",
              fill=(6, 95, 70), font=f_card_title, anchor="mm")
    conv_lines = [
        "1) Pilih L = 4.096 atau L = 8.192 lokasi SNP bialelik langka (MAF < 1%) -> Setiap lokasi menjadi 1 kolom matriks (j = 0 .. L-1).",
        "2) Konversi Genotipe Pasien ke Biner:  '0|0' (Normal) -> 0   |   '0|1', '1|0', atau '1|1' (Pembawa Mutasi Langka / Carrier) -> 1.",
        "3) Suntikkan (Spike-in) k = 20 titik mutasi penyakit langka (ClinVar Pathogenic) ke pasien kasus & terapkan Guard 1 (1 <= |x_i| <= 500).",
        "4) Hasil Ekspor Otomatis:  matrix_{pop}_{filter}_L4096.npy (Matriks N x L)  +  labels_{pop}_{filter}_L4096.npy (Label Kasus True/False)."
    ]
    ty = y2_top + 498
    for ln in conv_lines:
        draw.text((95, ty), ln, fill=(15, 23, 42), font=f_body_b if "4)" in ln else f_body)
        ty += 34

    draw_down_arrow(draw, W // 2, y2_bot, 1490, "Input --npy langsung ke jaccard_bfv_singlekey.py")

    # ================= TAHAP 3: KENAPA JACCARD & RUMUS SILANG (Y: 1490..1990) =================
    y3_top, y3_bot = 1490, 1990
    draw.rounded_rectangle([40, y3_top, W - 40, y3_bot], radius=16, fill=(255, 255, 255), outline=(217, 119, 6), width=3)
    draw.rounded_rectangle([40, y3_top, W - 40, y3_top + 56], radius=16, fill=(180, 83, 9))
    draw.rectangle([40, y3_top + 30, W - 40, y3_top + 56], fill=(180, 83, 9))
    draw.text((W // 2, y3_top + 28),
              "TAHAP 3: MENGAPA MEMILIH JACCARD SIMILARITY & BAGAIMANA MENGHINDARI PEMBAGIAN DI FHE?",
              fill=(255, 255, 255), font=f_sec, anchor="mm")

    # Left: Why Jaccard
    draw.rounded_rectangle([70, y3_top + 80, 1170, y3_bot - 25], radius=12, fill=(255, 251, 235), outline=(245, 158, 11), width=2)
    draw.text((620, y3_top + 112), "KENAPA JACCARD? (MENOLAK JEBAKAN '0-0 INFLATION')",
              fill=(146, 64, 14), font=f_card_title, anchor="mm")
    j_left = [
        "• Vektor mutasi langka sangat jarang (sparse): dari L = 4.096 titik,",
        "  pasien rata-rata hanya bernilai '1' di ~25 titik & '0' di ~4.071 titik.",
        "• Jebakan Hamming Similarity pada 2 pasien yang TIDAK punya mutasi",
        "  yang sama (irisan = 0): karena sama-sama '0' (sehat) di 4.046 titik,",
        "  skor Hamming = 4.046 / 4.096 = 98,8% (Ilusi! Orang sehat dianggap mirip).",
        "• Solusi Jaccard Similarity: Membuang seluruh kecocokan '0-0' dan",
        "  hanya membandingkan Irisan mutasi ('1-1') terhadap Gabungan mutasi:",
        "",
        "     J(q, x_i) = Irisan(q, x_i) / Gabungan(q, x_i) = <q, x_i> / (|q| + |x_i| - <q, x_i>)"
    ]
    ty = y3_top + 150
    for ln in j_left:
        is_eq = "J(q, x_i)" in ln
        draw.text((95, ty), ln, fill=(146, 64, 14) if is_eq else (15, 23, 42), font=f_mono if is_eq else f_body)
        ty += 34

    # Right: Division-Free Cross Multiplication
    draw.rounded_rectangle([1230, y3_top + 80, W - 70, y3_bot - 25], radius=12, fill=(254, 243, 199), outline=(217, 119, 6), width=2)
    draw.text((1780, y3_top + 112), "SOLUSI GAP 1: RUMUS SILANG BEBAS-PEMBAGIAN (Z_i)",
              fill=(146, 64, 14), font=f_card_title, anchor="mm")
    j_right = [
        "• Hambatan FHE: Skema BFV/BGV tidak mendukung operasi pembagian (/).",
        "• Transformasi Kita: Untuk ambang rasional τ = a/b (misal 1/2, 1/3, 3/4),",
        "  kalikan silang penyebut (selalu > 0 berkat Guard 1: |q|, |x_i| >= 1):",
        "",
        "     <q, x_i> / (|q| + |x_i| - <q, x_i>)  >=  a / b",
        " <=> b * <q, x_i>  >=  a * (|q| + |x_i| - <q, x_i>)",
        " <=> Z_i = (a + b) * <q, x_i> - a * (|q| + |x_i|)  >=  0",
        "",
        "• Keunggulan: 0 Pembagian, 100% Eksak, & Kedalaman Perkalian = 1!"
    ]
    ty = y3_top + 150
    for ln in j_right:
        is_eq = "<=>" in ln or "<q, x_i> /" in ln
        draw.text((1255, ty), ln, fill=(146, 64, 14) if is_eq else (15, 23, 42), font=f_mono if is_eq else f_body)
        ty += 34

    draw_down_arrow(draw, W // 2, y3_bot, 2055, "Dievaluasi di dalam Ciphertext BFV (TenSEAL / SEAL)")

    # ================= TAHAP 4: PROSES ENKRIPSI DI JACCARD_BFV_SINGLEKEY.PY (Y: 2055..2680) =================
    y4_top, y4_bot = 2055, 2680
    draw.rounded_rectangle([40, y4_top, W - 40, y4_bot], radius=16, fill=(255, 255, 255), outline=(124, 58, 237), width=3)
    draw.rounded_rectangle([40, y4_top, W - 40, y4_top + 56], radius=16, fill=(109, 40, 217))
    draw.rectangle([40, y4_top + 30, W - 40, y4_top + 56], fill=(109, 40, 217))
    draw.text((W // 2, y4_top + 28),
              "TAHAP 4 (STEP 1): ALGORITMA ENKRIPSI & KOMPUTASI HOMOMORFIK DI jaccard_bfv_singlekey.py",
              fill=(255, 255, 255), font=f_sec, anchor="mm")

    boxes_4 = [
        (65, 595, "4A. SIMD CRT Packing & Enkripsi", (245, 243, 255), (139, 92, 246),
         [
             "• Algoritma: RLWE-BFV",
             "  (Post-Quantum Lattice FHE).",
             "• Derajat Cincin: n = 8192",
             "  (>= 128-bit security standard).",
             "• Modulus Plaintext: t = 1032193",
             "  (Prima 20-bit, t = 1 mod 16384,",
             "  rentang bertanda ±516.096",
             "  -> Guard 2 bebas overflow).",
             "• 4.096 angka 0/1 dibungkus ke",
             "  1 Ciphertext [[x_i]] (422,4 KB)",
             "  dalam waktu ~11 milidetik.",
             "• Norma |x_i| -> [[|x_i|]]."
         ]),
        (635, 1165, "4B. Homomorphic Inner Product", (245, 243, 255), (139, 92, 246),
         [
             "• Menghitung irisan [[<q, x_i>]]",
             "  tanpa mendekripsi vektor:",
             "  1) SIMD Slot-wise Multiply:",
             "     Mengalikan 4.096 kotak",
             "     ciphertext secara serentak",
             "     [[q_1*x_1, ..., q_L*x_L]]",
             "     (Multiplicative Depth = 1).",
             "  2) Relinearization: Menjaga",
             "     ukuran ciphertext tetap 2.",
             "  3) 12 Rotasi Galois (log2 4096):",
             "     Menggeser & menjumlahkan",
             "     slot jadi 1 skalar (~48,6 ms)."
         ]),
        (1205, 1735, "4C. Evaluasi Affine [[Z_i]]", (245, 243, 255), (139, 92, 246),
         [
             "• Menghitung skor silang Jaccard",
             "  langsung di atas ciphertext:",
             "",
             "  [[Z_i]] = (a + b) * [[<q, x_i>]]",
             "          - a * ([[|q|]] + [[|x_i|]])",
             "",
             "• Karena (a+b) dan a adalah",
             "  angka bulat publik biasa,",
             "  perkalian skalar ini TIDAK",
             "  menambah kedalaman perkalian",
             "  (Depth tetap = 1)!",
             "• Waktu evaluasi: ~0,57 ms."
         ]),
        (1775, W - 65, "4D. Ekstraksi Keputusan 1-Bit", (253, 242, 248), (219, 39, 119),
         [
             "• Di Paper C1 (Single-Key Uji):",
             "  [[Z_i]] didekripsi di harness uji",
             "  -> 0% mismatch vs Fraction",
             "  pada 1.485 evaluasi pasangan.",
             "• Di Paper J1 (3 Rumah Sakit):",
             "  [[Z_i]] TIDAK PERNAH DIDEKRIPSI!",
             "  Diberi Noise Flooding (40-bit)",
             "  -> dipecah jadi Secret Shares",
             "  [Z_i]_1 + [Z_i]_2 + [Z_i]_3",
             "  -> 3-Party MP-SPDZ (edaBits)",
             "  merilis HANYA 1 BIT:",
             "  b_i = 1 (Mirip) / 0 (Tidak)."
         ])
    ]

    for idx, (bx1, bx2, btitle, bfill, bborder, blines) in enumerate(boxes_4):
        draw.rounded_rectangle([bx1, y4_top + 78, bx2, y4_bot - 25], radius=12, fill=bfill, outline=bborder, width=2)
        draw.text(((bx1 + bx2) // 2, y4_top + 110), btitle,
                  fill=(76, 29, 149) if idx < 3 else (157, 23, 77), font=f_card_title, anchor="mm")
        ty = y4_top + 148
        for ln in blines:
            draw.text((bx1 + 18, ty), ln, fill=(15, 23, 42), font=f_body)
            ty += 34
        if idx < 3:
            draw_right_arrow(draw, bx2 + 4, boxes_4[idx + 1][0] - 4, (y4_top + 78 + y4_bot - 25) // 2)

    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")  # claude_workspace/figures
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "complete_pipeline_vcf_to_bfv_jaccard.png")
    img.save(out_path, "PNG")
    print("Saved high-res visual diagram to:", out_path)


if __name__ == "__main__":
    main()
