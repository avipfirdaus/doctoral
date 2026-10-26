import os
import shutil
from PIL import Image, ImageDraw, ImageFont

TARGET_DIR = r"C:\Users\ubvip\Documents\1 okadai\doctoral"
os.makedirs(TARGET_DIR, exist_ok=True)

def get_font(size, bold=False):
    font_candidates = [
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in font_candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

def get_mono_font(size, bold=False):
    mono_candidates = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/courbd.ttf" if bold else "C:/Windows/Fonts/cour.ttf",
    ]
    for path in mono_candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return get_font(size, bold)

def draw_genomic_funnel(output_path):
    W, H = 2400, 1880
    img = Image.new("RGB", (W, H), (244, 247, 252))
    draw = ImageDraw.Draw(img)

    # Palette
    NAVY_DARK = (15, 32, 67)
    NAVY_MED = (28, 55, 105)
    TEAL = (0, 137, 150)
    TEAL_LIGHT = (224, 247, 250)
    BLUE_LIGHT = (235, 243, 255)
    GOLD = (217, 119, 6)
    GOLD_LIGHT = (254, 249, 231)
    PURPLE = (109, 40, 217)
    PURPLE_LIGHT = (243, 232, 255)
    GREEN = (21, 128, 61)
    GREEN_LIGHT = (236, 253, 245)
    RED = (185, 28, 28)
    GRAY_BOX = (226, 232, 240)
    WHITE = (255, 255, 255)
    TEXT_DARK = (30, 41, 59)
    TEXT_MUTED = (100, 116, 139)

    # Top Header
    draw.rectangle([0, 0, W, 135], fill=NAVY_DARK)
    draw.rectangle([0, 135, W, 145], fill=GOLD)

    f_title = get_font(36, bold=True)
    f_sub = get_font(20, bold=False)
    draw.text((45, 24), "VISUAL GUIDE: DARI 3 MILIAR HURUF DNA MANUSIA MENUJU VEKTOR BINER 8.192 SLOT FHE", fill=WHITE, font=f_title)
    draw.text((45, 80), "Menjawab Tuntas: Asal-Usul Kamus REF (GRCh38), 99,9% Titik Fundamental vs. 0,1% SNP, Penyaringan Penyakit ClinVar, & Kapasitas Wadah FHE", fill=(253, 224, 71), font=f_sub)

    f_h = get_font(22, bold=True)
    f_b = get_font(18, bold=False)
    f_bb = get_font(18, bold=True)
    f_mono = get_mono_font(16, bold=True)
    f_mono_sm = get_mono_font(15, bold=False)

    def section_card(x1, y1, x2, y2, num, title, tag, hcol, bg=WHITE):
        draw.rounded_rectangle([x1, y1, x2, y2], radius=15, fill=bg, outline=hcol, width=3)
        draw.rounded_rectangle([x1, y1, x2, y1 + 52], radius=15, fill=hcol)
        draw.rectangle([x1, y1 + 32, x2, y1 + 52], fill=hcol)
        draw.ellipse([x1 + 14, y1 + 8, x1 + 50, y1 + 44], fill=WHITE)
        draw.text((x1 + 26, y1 + 12), str(num), fill=hcol, font=get_font(22, bold=True))
        draw.text((x1 + 64, y1 + 13), title, fill=WHITE, font=f_h)
        if tag:
            f_t = get_font(15, bold=True)
            tw = draw.textlength(tag, font=f_t) + 24
            draw.rounded_rectangle([x2 - tw - 14, y1 + 12, x2 - 14, y1 + 40], radius=8, fill=WHITE)
            draw.text((x2 - tw - 2, y1 + 16), tag, fill=hcol, font=f_t)

    def arrow_down(cx, y1, y2, text="", col=NAVY_MED):
        draw.line([cx, y1, cx, y2 - 14], fill=col, width=6)
        draw.polygon([(cx - 14, y2 - 18), (cx + 14, y2 - 18), (cx, y2)], fill=col)
        if text:
            ft = get_font(16, bold=True)
            tw = draw.textlength(text, font=ft) + 20
            draw.rounded_rectangle([cx + 14, (y1 + y2)//2 - 15, cx + 14 + tw, (y1 + y2)//2 + 15], radius=8, fill=WHITE, outline=col, width=2)
            draw.text((cx + 24, (y1 + y2)//2 - 11), text, fill=col, font=ft)

    # =========================================================================
    # LAYER 1: 3 BILLION LETTERS & REFERENCE GENOME (GRCh38)
    # =========================================================================
    section_card(40, 170, 2360, 445, 1, "Peta Jalan Raya DNA Manusia (~3,08 Miliar Huruf) & Kamus Standar Dunia (GRCh38)", "FONDASI BIOLOGI & KOORDINAT", NAVY_MED)

    draw.rounded_rectangle([65, 238, 1175, 425], radius=12, fill=BLUE_LIGHT, outline=NAVY_MED, width=2)
    draw.text((85, 248), "A. Apakah Jumlahnya Pasti Bulat 3.000.000.000 Huruf?", fill=NAVY_DARK, font=f_bb)
    draw.text((85, 276), "• Angka '3 Miliar' adalah pembulatan dari 3.088.269.832 huruf pada peta standar GRCh38.", fill=TEXT_DARK, font=f_b)
    draw.text((85, 304), "• Tiap orang bisa selisih sedikit, TAPI mesin lab melakukan Alignment (Penyejajaran)", fill=TEXT_DARK, font=f_b)
    draw.text((85, 330), "  ke patok jalan raya GRCh38 sehingga Nomor Posisi (Alamat Koordinat) semua", fill=TEXT_DARK, font=f_b)
    draw.text((85, 356), "  manusia di seluruh rumah sakit dunia DIJAMIN 100% SAMA!", fill=NAVY_MED, font=f_bb)
    draw.text((85, 388), "  Contoh Patok Alamat: [Posisi #1: A] ... [Posisi #16.050.075: C] ... [Posisi #3.088.269.832: T]", fill=TEAL, font=f_mono_sm)

    draw.rounded_rectangle([1205, 238, 2335, 425], radius=12, fill=GOLD_LIGHT, outline=GOLD, width=2)
    draw.text((1225, 248), "B. Dari Mana Kamus 'REF' (Normal = 0) Ditentukan? Apakah 20–60 Orang Cukup?", fill=GOLD, font=f_bb)
    draw.text((1225, 276), "• Awalnya (2001–2013), GRCh38 disusun dari mosaik 20–60 relawan sehat sebagai 'Titik Nol'.", fill=TEXT_DARK, font=f_b)
    draw.text((1225, 304), "• Kemudian divalidasi ulang pada >1.000.000 manusia lintas benua (Proyek 1000 Genomes,", fill=TEXT_DARK, font=f_b)
    draw.text((1225, 330), "  gnomAD, & UK Biobank) untuk menghitung frekuensi huruf di setiap titik koordinat:", fill=TEXT_DARK, font=f_b)
    draw.text((1225, 358), "  -> Huruf Mayoritas (dimiliki 95%–99,9% manusia sehat) ditetapkan sebagai REF ('0').", fill=GREEN, font=f_bb)
    draw.text((1225, 386), "  -> Huruf Minoritas / Berbeda dari REF ditetapkan sebagai Varian / Mutasi ALT ('1').", fill=RED, font=f_bb)

    arrow_down(600, 445, 500, "99,9% Titik SAMA PERSIS", TEXT_MUTED)
    arrow_down(1770, 445, 500, "0,1% Titik BISA BERBEDA (SNP)", TEAL)

    # =========================================================================
    # LAYER 2: 99.9% FUNDAMENTAL vs 0.1% VARIABLE SNPs
    # =========================================================================
    section_card(40, 500, 1130, 810, 2, "99,9% Titik Fundamental (~2,99 Miliar Huruf) -> DIBUANG", "TIDAK DIPAKAI KOMPUTER", TEXT_MUTED, GRAY_BOX)
    draw.text((65, 568), "Mengapa 99,9% titik ini 100% SAMA di semua manusia yang hidup?", fill=NAVY_DARK, font=f_bb)
    draw.text((65, 598), "1. Titik Vital Kehidupan (Essential Loci):", fill=RED, font=f_bb)
    draw.text((65, 624), "   Mengatur mesin dasar sel, jantung, & otak. Jika mutasi di titik ini,", fill=TEXT_DARK, font=f_b)
    draw.text((65, 650), "   janin gagal berkembang sejak awal (tidak pernah lahir).", fill=TEXT_DARK, font=f_b)
    draw.text((65, 682), "2. Warisan Leluhur yang Sama & Copy-Paste Akurat:", fill=NAVY_MED, font=f_bb)
    draw.text((65, 708), "   Mesin penyalin DNA tubuh sangat akurat (salah 1 per 100 juta huruf),", fill=TEXT_DARK, font=f_b)
    draw.text((65, 734), "   sehingga ter-copy-paste mulus dari nenek moyang manusia.", fill=TEXT_DARK, font=f_b)
    draw.rounded_rectangle([65, 764, 1105, 798], radius=8, fill=WHITE, outline=TEXT_MUTED, width=2)
    draw.text((80, 771), "Keputusan Sistem: Karena semua orang sama, 99,9% titik ini DIABAIKAN.", fill=RED, font=f_bb)

    section_card(1180, 500, 2360, 810, 3, "0,1% Titik Variasi SNP (3 Juta – 84 Juta Titik) -> Disaring Medis", "DIPILIH KHUSUS PENYAKIT", TEAL, WHITE)
    draw.text((1205, 568), "Dari jutaan titik yang bisa berbeda (SNP), dibagi menjadi 2 kelompok:", fill=NAVY_DARK, font=f_bb)

    draw.rounded_rectangle([1205, 600, 1755, 790], radius=10, fill=GRAY_BOX, outline=TEXT_MUTED, width=2)
    draw.text((1220, 610), "A. Variasi Fisik Normal (Benign SNP)", fill=TEXT_DARK, font=f_bb)
    draw.text((1220, 638), "• Jumlah: >98% dari titik SNP.", fill=TEXT_DARK, font=f_b)
    draw.text((1220, 664), "• Hanya membedakan warna mata,", fill=TEXT_DARK, font=f_b)
    draw.text((1220, 690), "  rambut lurus/ikal, golongan darah.", fill=TEXT_DARK, font=f_b)
    draw.text((1220, 716), "• Orang berhuruf '0' maupun '1'", fill=TEXT_DARK, font=f_b)
    draw.text((1220, 742), "  sama-sama hidup sehat.", fill=TEXT_DARK, font=f_b)
    draw.text((1220, 766), "-> Tidak dipakai untuk cari penyakit!", fill=RED, font=f_bb)

    draw.rounded_rectangle([1775, 600, 2335, 790], radius=10, fill=TEAL_LIGHT, outline=TEAL, width=2)
    draw.text((1790, 610), "B. Titik Mutasi Penyakit (ClinVar / Panel)", fill=TEAL, font=f_bb)
    draw.text((1790, 638), "• Jumlah: L = 1.000 s.d. 100.000 titik.", fill=NAVY_DARK, font=f_bb)
    draw.text((1790, 664), "• Terbukti secara klinis memicu penyakit", fill=TEXT_DARK, font=f_b)
    draw.text((1790, 690), "  langka / kanker (Pathogenic Variants).", fill=TEXT_DARK, font=f_b)
    draw.text((1790, 716), "• Alamat titiknya SUDAH FIX & terdaftar", fill=TEXT_DARK, font=f_b)
    draw.text((1790, 742), "  resmi dengan kode internasional (rsID).", fill=TEXT_DARK, font=f_b)
    draw.text((1790, 766), "-> INILAH YANG MASUK KE VEKTOR KITA!", fill=GREEN, font=f_bb)

    arrow_down(2055, 810, 865, "Susun Daftar Panel L Titik Fix", GREEN)

    # =========================================================================
    # LAYER 3: FIXED QUESTIONNAIRE TABLE (WHY 5 SHOWN vs 8,192 REAL)
    # =========================================================================
    section_card(40, 865, 2360, 1310, 4, "Analogi Formulir Kuesioner Standar: Alamat Titiknya FIX, Isi (0 atau 1) Tiap Pasien Berbeda", "JEMBATAN KOTAK 1 KE KOTAK 2", GREEN, WHITE)

    draw.text((65, 932), "Semua Rumah Sakit sepakat memakai urutan Slot Alamat yang SAMA PERSIS (misal L = 8.192 titik). Di gambar kita tampilkan 5 slot pertama + '...' agar terbaca:", fill=TEXT_DARK, font=f_bb)

    tx, ty = 65, 965
    slot_cols = [380, 290, 290, 290, 290, 290, 220, 220]
    slot_headers = [
        "Atribut / Identitas Pasien",
        "Slot #1\nchr22:16050075\n(rs5877)",
        "Slot #2\nchr22:16050115\n(rs5878)",
        "Slot #3\nchr22:16050250\n(rs5879)",
        "Slot #4\nchr22:16050400\n(rs5880)",
        "Slot #5\nchr22:16050610\n(rs5881)",
        "Slot #6 s.d.\nSlot #8.191\n( ribuan titik )",
        "Slot #8.192\nchr22:50801100\n(rs9999)"
    ]
    slot_rows = [
        ["Kamus Standar (REF / Normal)", "Huruf [C]", "Huruf [G]", "Huruf [A]", "Huruf [T]", "Huruf [C]", "Huruf Standar", "Huruf [G]"],
        ["Pasien Dokter (q) -> Total |q|=3", "Huruf [T] -> 1", "Huruf [G] -> 0", "Huruf [G] -> 1", "Huruf [C] -> 1", "Huruf [C] -> 0", "... 0, 0, 0 ...", "Huruf [G] -> 0"],
        ["Pasien RS 1 (x_1) -> Total |x_1|=3", "Huruf [T] -> 1", "Huruf [A] -> 1", "Huruf [G] -> 1", "Huruf [T] -> 0", "Huruf [C] -> 0", "... 0, 0, 0 ...", "Huruf [G] -> 0"],
        ["Irisan <q, x_1> (q_j * x_1,j)", "1 x 1 = 1 (Cocok!)", "0 x 1 = 0", "1 x 1 = 1 (Cocok!)", "1 x 0 = 0", "0 x 0 = 0", "... 0 x 0 = 0 ...", "0 x 0 = 0"]
    ]

    cur_x = tx
    for c_i, h_text in enumerate(slot_headers):
        w = slot_cols[c_i]
        draw.rectangle([cur_x, ty, cur_x + w, ty + 82], fill=NAVY_DARK if c_i > 0 else NAVY_MED, outline=WHITE, width=2)
        for l_i, line in enumerate(h_text.split("\n")):
            draw.text((cur_x + 12, ty + 8 + l_i * 22), line, fill=WHITE if l_i == 0 else (165, 243, 252), font=get_font(16, bold=(l_i == 0)))
        cur_x += w

    for r_i, r_data in enumerate(slot_rows):
        cur_x = tx
        ry = ty + 82 + r_i * 52
        for c_i, val in enumerate(r_data):
            w = slot_cols[c_i]
            bg = GREEN_LIGHT if r_i == 3 else (GOLD_LIGHT if r_i == 0 else (WHITE if r_i == 1 else BLUE_LIGHT))
            if "-> 1" in val or "Cocok" in val:
                bg = (254, 226, 226) if r_i < 3 else (187, 247, 208)
            draw.rectangle([cur_x, ry, cur_x + w, ry + 52], fill=bg, outline=(203, 213, 225), width=1)
            tcol = RED if "-> 1" in val else (GREEN if "Cocok" in val else NAVY_DARK)
            draw.text((cur_x + 12, ry + 15), val, fill=tcol, font=get_font(16, bold=(c_i == 0 or "-> 1" in val or "Cocok" in val)))
            cur_x += w

    draw.text((65, 1268), "Kesimpulan Tabel: 5 angka [1, 0, 1, 1, 0] di gambar hanyalah 5 slot pertama dari 8.192 slot agar Anda bisa melihat langsung bahwa Slot #1 dan #3 sama-sama bernilai 1 (Irisan = 2)!", fill=NAVY_DARK, font=f_bb)

    arrow_down(1200, 1310, 1365, "Masukkan ke Wadah Enkripsi FHE (Kapasitas 2^13 = 8.192 Lubang)", PURPLE)

    # =========================================================================
    # LAYER 4: WHY 8,192 vs 100,000 & WHAT IF NEW SNPs ARE DISCOVERED?
    # =========================================================================
    section_card(40, 1365, 2360, 1810, 5, "Mengapa Wadah FHE Berukuran 8.192? Bagaimana Jika Panel Penyakit Ada 100.000 Titik atau Bertambah?", "ATURAN MATEMATIKA FHE & SKALABILITAS", PURPLE, WHITE)

    draw.rounded_rectangle([65, 1435, 810, 1785], radius=12, fill=PURPLE_LIGHT, outline=PURPLE, width=2)
    draw.text((85, 1448), "5A. Kenapa Angkanya Persis 8.192 (Bukan 8.000)?", fill=PURPLE, font=f_bb)
    draw.text((85, 1482), "• Angka 8.192 BUKAN dari biologi, melainkan", fill=TEXT_DARK, font=f_b)
    draw.text((85, 1508), "  syarat matematika FHE (Ring Z_q[X]/(X^n + 1)).", fill=TEXT_DARK, font=f_b)
    draw.text((85, 1540), "• Algoritma NTT (Number Theoretic Transform)", fill=TEXT_DARK, font=f_b)
    draw.text((85, 1566), "  mewajibkan jumlah lubang n = perpangkatan 2:", fill=TEXT_DARK, font=f_b)
    draw.text((85, 1598), "  - n = 2^12 = 4.096 slot", fill=NAVY_DARK, font=f_mono)
    draw.text((85, 1626), "  - n = 2^13 = 8.192 slot (Standar Emas FHE)", fill=PURPLE, font=f_mono)
    draw.text((85, 1654), "  - n = 2^14 = 16.384 slot", fill=NAVY_DARK, font=f_mono)
    draw.text((85, 1690), "• Jika titik SNP < 8.192 (misal 5.000 titik):", fill=GREEN, font=f_bb)
    draw.text((85, 1718), "  Lubang #5.001 s.d. #8.192 diisi angka 0", fill=TEXT_DARK, font=f_b)
    draw.text((85, 1744), "  (Zero Padding) -> Tidak mengubah hasil!", fill=TEXT_DARK, font=f_b)

    draw.rounded_rectangle([850, 1435, 1595, 1785], radius=12, fill=TEAL_LIGHT, outline=TEAL, width=2)
    draw.text((870, 1448), "5B. Bagaimana Jika Panel Penyakit = 100.000 Titik?", fill=TEAL, font=f_bb)
    draw.text((870, 1482), "• Jika dokter memeriksa 100.000 titik ClinVar,", fill=TEXT_DARK, font=f_b)
    draw.text((870, 1508), "  sedangkan 1 wadah FHE muat 8.192 lubang,", fill=TEXT_DARK, font=f_b)
    draw.text((870, 1534), "  kita cukup memakai 13 Wadah FHE (Batches):", fill=NAVY_DARK, font=f_bb)
    draw.text((870, 1568), "  [Wadah #1] : SNP #1     s.d. #8.192", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((870, 1594), "  [Wadah #2] : SNP #8.193 s.d. #16.384", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((870, 1620), "  ...        : ...", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((870, 1646), "  [Wadah #13]: SNP #98.305 s.d. #100.000 + Padding 0", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((870, 1682), "• Di Cloud, ke-13 wadah dikalikan lalu dijumlahkan:", fill=GREEN, font=f_bb)
    draw.text((870, 1712), "  [[Total Irisan]] = Sum_{b=1..13} [[Irisan Wadah b]]", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((870, 1744), "  Tetap Multiplicative Depth = 1!", fill=GREEN, font=f_bb)

    draw.rounded_rectangle([1635, 1435, 2335, 1785], radius=12, fill=GOLD_LIGHT, outline=GOLD, width=2)
    draw.text((1655, 1448), "5C. Bagaimana Jika Ditemukan Titik Mutasi Baru?", fill=GOLD, font=f_bb)
    draw.text((1655, 1482), "• Peta Jalan Raya (GRCh38) TIDAK berubah.", fill=NAVY_DARK, font=f_bb)
    draw.text((1655, 1510), "• Jika ilmuwan menemukan titik mutasi penyakit", fill=TEXT_DARK, font=f_b)
    draw.text((1655, 1536), "  baru di masa depan, titik itu tinggal ditambahkan", fill=TEXT_DARK, font=f_b)
    draw.text((1655, 1562), "  ke slot kosong berikutnya (Append-Only):", fill=TEXT_DARK, font=f_b)
    draw.text((1655, 1596), "  Slot #100.001 -> Titik Baru (rsBaru_1)", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((1655, 1624), "  Slot #100.002 -> Titik Baru (rsBaru_2)", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((1655, 1660), "• Bagaimana jika RS A dan RS B memakai versi", fill=RED, font=f_bb)
    draw.text((1655, 1686), "  daftar panel yang sedikit berbeda?", fill=RED, font=f_bb)
    draw.text((1655, 1714), "  Diselesaikan oleh modul Private Variant Set", fill=TEXT_DARK, font=f_b)
    draw.text((1655, 1740), "  Alignment pada Jurnal ke-2 (J2 Q1) kita!", fill=GREEN, font=f_bb)

    draw.text((45, 1832), "PhD Dissertation Visual Supplement | Modul Fondasi Data Genomik: Dari 3 Miliar Huruf DNA ke Representasi Vektor Polinomial FHE", fill=TEXT_MUTED, font=get_font(18))

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path, "PNG")
    print(f"Saved genomic funnel diagram to: {output_path}")

if __name__ == "__main__":
    out_main = os.path.join(TARGET_DIR, "Genomic_Data_Funnel_From_3Billion_to_8192_FHE.png")
    draw_genomic_funnel(out_main)

    # Also copy all previous key deliverables into C:\Users\ubvip\Documents\1 okadai\doctoral
    prev_files = [
        (r"c:\Users\ubvip\.gemini\antigravity\scratch\encrypted-genomic-search\figures\FHE_Genomic_Encryption_Pipeline.png", "FHE_Genomic_Encryption_Pipeline.png"),
        (r"c:\Users\ubvip\.gemini\antigravity\scratch\encrypted-genomic-search\Presentasi_PhD_Genomic_Search_3Tahun.pptx", "Presentasi_PhD_Genomic_Search_3Tahun.pptx"),
        (r"c:\Users\ubvip\.gemini\antigravity\scratch\encrypted-genomic-search\PhD_Proposal_V2_Concise_English.pptx", "PhD_Proposal_V2_Concise_English.pptx"),
        (r"C:\Users\ubvip\.gemini\antigravity\brain\8bc75056-b5f2-4bfe-b418-57510f15a648\slr_phd_3year_roadmap.md", "SLR_dan_Roadmap_PhD_3Tahun.md"),
    ]
    for src, dst_name in prev_files:
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(TARGET_DIR, dst_name))
            print(f"Copied {dst_name} to {TARGET_DIR}")
