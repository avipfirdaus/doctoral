import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Palette: Academic Deep Navy, Teal Accent, Gold/Amber Highlight, Crisp Light Slate
NAVY_DARK = RGBColor(15, 32, 67)       # Primary header & dark background
NAVY_MED = RGBColor(28, 55, 105)       # Secondary card header
TEAL_ACCENT = RGBColor(0, 137, 150)    # Primary accent
GOLD_ACCENT = RGBColor(217, 119, 6)    # Highlight / warning / novelty accent
RED_ALERT = RGBColor(185, 28, 28)      # Threat / vulnerability highlight
GREEN_OK = RGBColor(21, 128, 61)       # Solution / target achieved
BG_LIGHT = RGBColor(245, 247, 250)     # Slide background
CARD_BG = RGBColor(255, 255, 255)      # Card white
CARD_ALT = RGBColor(237, 242, 247)     # Card tinted
BORDER_GRAY = RGBColor(203, 213, 225)  # Subtle border
TEXT_DARK = RGBColor(30, 41, 59)       # Main body text
TEXT_MUTED = RGBColor(100, 116, 139)   # Subtitle / caption
WHITE = RGBColor(255, 255, 255)

def create_deck(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def set_bg(slide, color=BG_LIGHT):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_header(slide, title_text, category_text, slide_num, total_slides=16):
        # Top banner
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
        banner.fill.solid()
        banner.fill.fore_color.rgb = NAVY_DARK
        banner.line.fill.background()

        # Accent stripe
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.05), Inches(13.333), Inches(0.06))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = TEAL_ACCENT
        stripe.line.fill.background()

        # Category pill
        tb_cat = slide.shapes.add_textbox(Inches(0.5), Inches(0.08), Inches(10), Inches(0.28))
        tf_cat = tb_cat.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = RGBColor(103, 232, 249)
        p_cat.font.name = "Calibri"

        # Main slide title
        tb_title = slide.shapes.add_textbox(Inches(0.5), Inches(0.32), Inches(11.8), Inches(0.65))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        p_t = tf_title.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = WHITE
        p_t.font.name = "Calibri"

        # Footer & slide number
        tb_foot = slide.shapes.add_textbox(Inches(0.5), Inches(7.15), Inches(10.5), Inches(0.28))
        tf_foot = tb_foot.text_frame
        p_f = tf_foot.paragraphs[0]
        p_f.text = "PhD Research Proposal (3-Year Roadmap) | Privacy-Preserving Similar-Patient Search on Genomic Data"
        p_f.font.size = Pt(9.5)
        p_f.font.color.rgb = TEXT_MUTED
        p_f.font.name = "Calibri"

        tb_num = slide.shapes.add_textbox(Inches(11.5), Inches(7.15), Inches(1.333), Inches(0.28))
        tf_num = tb_num.text_frame
        p_n = tf_num.paragraphs[0]
        p_n.alignment = PP_ALIGN.RIGHT
        p_n.text = f"Slide {slide_num} / {total_slides}"
        p_n.font.size = Pt(9.5)
        p_n.font.bold = True
        p_n.font.color.rgb = NAVY_MED
        p_n.font.name = "Calibri"

    def add_card(slide, left, top, width, height, header_text=None, header_color=NAVY_MED, bg_color=CARD_BG, border_color=BORDER_GRAY):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.adjustments[0] = 0.02
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1)
        else:
            card.line.fill.background()

        if header_text:
            hbar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.42))
            hbar.adjustments[0] = 0.02
            hbar.fill.solid()
            hbar.fill.fore_color.rgb = header_color
            hbar.line.fill.background()
            tf = hbar.text_frame
            tf.word_wrap = True
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            p.text = "  " + header_text
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = WHITE
            p.font.name = "Calibri"
        return card

    def add_bullets(slide, left, top, width, height, items, font_size=13, color=TEXT_DARK, space_after=6):
        tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = tb.text_frame
        tf.word_wrap = True
        for idx, item in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_after = Pt(space_after)
            if isinstance(item, tuple):
                lead, body = item
                r1 = p.add_run()
                r1.text = lead + " "
                r1.font.bold = True
                r1.font.size = Pt(font_size)
                r1.font.color.rgb = NAVY_DARK
                r1.font.name = "Calibri"

                r2 = p.add_run()
                r2.text = body
                r2.font.bold = False
                r2.font.size = Pt(font_size)
                r2.font.color.rgb = color
                r2.font.name = "Calibri"
            else:
                p.text = item
                p.font.size = Pt(font_size)
                p.font.color.rgb = color
                p.font.name = "Calibri"
        return tb

    # =========================================================================
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1, NAVY_DARK)

    # Decorative geometric accent bars on left
    bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = TEAL_ACCENT
    bar1.line.fill.background()

    bar2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(0), Inches(0.12), Inches(7.5))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = GOLD_ACCENT
    bar2.line.fill.background()

    # Badge
    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.9), Inches(6.8), Inches(0.45))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(30, 64, 124)
    badge.line.color.rgb = TEAL_ACCENT
    p_b = badge.text_frame.paragraphs[0]
    p_b.text = "PROPOSAL & PETA JALAN RISET DOKTORAL (PhD 3 TAHUN: 2027–2029)"
    p_b.font.size = Pt(12)
    p_b.font.bold = True
    p_b.font.color.rgb = RGBColor(103, 232, 249)
    p_b.font.name = "Calibri"

    # Main Title
    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(11.3), Inches(1.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "Privacy-Preserving Similar-Patient Search\non Genomic Data"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.font.name = "Calibri"

    # Subtitle
    p2 = tf1.add_paragraph()
    p2.space_before = Pt(12)
    p2.text = "Systematic Literature Review (2021–2026), Analisis Ancaman Linkage Disequilibrium, Isolasi Research Gap, dan Solusi Hybrid FHE-to-MPC dengan Rilis 1-Bit"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(203, 213, 225)
    p2.font.name = "Calibri"

    # 4 Key Pillar Boxes at Bottom of Cover
    pillars = [
        ("TARGET LUARAN 3 TAHUN", "Wajib: 2 Conference (C1, C2) +\n2 Jurnal Scopus Q1 (J1, J2)\nOpsional: Jurnal ke-3 Q1 (J3)"),
        ("TARGET TAHUN PERTAMA", "1 Conference (IEEE ICCE-TW 2027)\n+ 1 Jurnal Q1 (Venue Utama:\nIEEE Access Q1, Review 4–6 Mgg)"),
        ("INTI NOVELTY PROTOKOL", "Division-Free Cross-Multiplication\nBFV/BGV + Hybrid FHE-to-MPC\nStrictly 1-Bit Release (Fano Bound)"),
        ("EKSPANSI SKALA BIOBANK", "Oblivious LSH Sub-Linear Indexing\n+ Multi-Hospital Multiparty FHE\n+ Lattice ZKP Malicious Security")
    ]
    for idx, (ptit, pdesc) in enumerate(pillars):
        left = 1.0 + idx * 2.9
        box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(4.55), Inches(2.75), Inches(2.1))
        box.adjustments[0] = 0.04
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(23, 45, 90)
        box.line.color.rgb = TEAL_ACCENT if idx < 2 else GOLD_ACCENT
        box.line.width = Pt(1.5)
        tf_p = box.text_frame
        tf_p.word_wrap = True
        p_h = tf_p.paragraphs[0]
        p_h.text = ptit
        p_h.font.size = Pt(11.5)
        p_h.font.bold = True
        p_h.font.color.rgb = RGBColor(103, 232, 249) if idx < 2 else RGBColor(253, 224, 71)
        p_h.font.name = "Calibri"
        p_h.space_after = Pt(8)

        p_d = tf_p.add_paragraph()
        p_d.text = pdesc
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = WHITE
        p_d.font.name = "Calibri"

    # =========================================================================
    # SLIDE 2: LATAR BELAKANG & MOTIVASI KLINIS
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header(s2, "Latar Belakang: Dilema Kedokteran Presisi vs. Privasi Genomik", "1. Motivasi Klinis & Perumusan Masalah", 2)

    add_card(s2, 0.5, 1.35, 6.0, 5.5, "Kebutuhan Klinis: Similar-Patient Search (SPQ)", NAVY_MED)
    add_bullets(s2, 0.7, 1.9, 5.6, 4.8, [
        ("Paradigma Kedokteran Presisi:", "Dokter yang menangani pasien penyakit langka (rare Mendelian disorders) atau kanker kompleks memegang profil varian genomik pasien kueri q (berkas VCF / vektor SNP)."),
        ("Interogasi Lintas Biobank:", "Dokter perlu mencari pasien dengan kemiripan genetik tinggi (J(q, x_i) >= tau) di repositori biobank atau jaringan rumah sakit eksternal D = {x_1, ..., x_N} untuk rujukan terapi & prognosis."),
        ("Skala Data Masif:", "Satu genom manusia memuat 3–5 juta varian SNP/Indel; panel klinis terstandarisasi mencakup 10.000 hingga >100.000 lokus SNP polimorfik per pasien."),
        ("Kebutuhan Akurasi Eksak:", "Pada penyakit genetik langka, kesalahan aproksimasi pada beberapa lokus patogenik (ClinVar) dapat menyebabkan salah diagnosis fatal.")
    ], font_size=13.5, space_after=10)

    add_card(s2, 6.8, 1.35, 6.0, 5.5, "Ancaman Privasi & Regulasi Genomik", RED_ALERT)
    add_bullets(s2, 7.0, 1.9, 5.6, 4.8, [
        ("Identitas Biometrik Permanen:", "Berbeda dari kata sandi atau kartu kredit, sekuens DNA bersifat tidak dapat diubah (immutable) seumur hidup dan mengidentifikasi kerabat sedarah (kinship leakage)."),
        ("Kepatuhan Regulasi Ketat:", "HIPAA, GDPR (Pasal 9 Data Genetik), dan kebijakan GA4GH melarang pertukaran berkas VCF mentah lintas institusi rumah sakit tanpa perlindungan kriptografi."),
        ("Kerentanan Kueri Berulang:", "Sekalipun data dienkripsi di cloud, perilisan skor kemiripan kontinu atau daftar peringkat Top-k memungkinkan penyerang merekonstruksi genom pasien menggunakan korelasi Linkage Disequilibrium (LD)."),
        ("Pertanyaan Riset Utama (PhD):", "Bagaimana merancang protokol pencarian pasien serupa yang (1) Eksak tanpa operasi pembagian, (2) Merilis strictly 1-bit informasi, (3) Sub-linier tanpa bocor pola akses, dan (4) Skalabel di jaringan WAN multi-rumah sakit?")
    ], font_size=13.5, space_after=10)

    # =========================================================================
    # SLIDE 3: METODOLOGI SLR (5 KLASTER SCOPUS 2021-2026)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header(s3, "Metodologi Systematic Literature Review (PRISMA 2021–2026)", "2. Cakupan Penyaringan Literatur & Strategi Kuartil", 3)

    clusters = [
        ("Klaster 1: Security & Cryptography (Q1)", TEAL_ACCENT, [
            "• IEEE S&P (Oakland), ACM CCS, USENIX Security, NDSS",
            "• IEEE TDSC & IEEE TIFS (Scopus Q1)",
            "• PoPETs (Privacy Enhancing Technologies) & IACR ePrint",
            "• Fokus: Model keamanan formal, FHE, SMPC, ZKP, & bukti kebocoran."
        ]),
        ("Klaster 2: Bioinformatics & Med. Info (Q1/Q2)", NAVY_MED, [
            "• Nature Communications, PNAS, Genome Biology",
            "• Bioinformatics (Oxford), JAMIA, IEEE JBHI, CBM (Q1)",
            "• RECOMB, ISMB, BMC Med. Genomics, Frontiers, PeerJ CS",
            "• Fokus: Pipeline genomik praktis, pencocokan VCF, & kohort klinis."
        ]),
        ("Klaster 3: Human Genetics & Vulnerability (Q1)", RED_ALERT, [
            "• American Journal of Human Genetics (AJHG)",
            "• Nature Genetics, Genome Medicine",
            "• Briefings in Bioinformatics (Oxford Q1)",
            "• Fokus: Serangan GA4GH Beacon, korelasi LD, & re-identifikasi."
        ]),
        ("Klaster 4: Database & Info. Retrieval (Q1/Core)", NAVY_MED, [
            "• IEEE TKDE, PVLDB / VLDB, ACM SIGMOD",
            "• IEEE BIBM (Bioinformatics & Biomedicine)",
            "• Fokus: Struktur indeks pohon terenkripsi, LSH, MinHash, & pencarian sub-linier skala biobank."
        ]),
        ("Klaster 5: Fast-Track Q1 & Open-Source", GOLD_ACCENT, [
            "• IEEE Access (Scopus Q1 - Venue Utama Target Jurnal)",
            "• MDPI (Mathematics, Sensors, Cryptography, Genes)",
            "• Pustaka Kriptografi: OpenFHE, Microsoft SEAL, Lattigo, MP-SPDZ."
        ])
    ]

    for idx, (ctitle, ccol, citems) in enumerate(clusters):
        row = idx // 3
        col = idx % 3
        left = 0.5 + col * 4.15 if row == 0 else 0.5 + col * 6.2
        width = 3.95 if row == 0 else 5.95
        top = 1.35 if row == 0 else 4.25
        height = 2.65
        add_card(s3, left, top, width, height, ctitle, ccol)
        add_bullets(s3, left + 0.15, top + 0.5, width - 0.3, height - 0.6, citems, font_size=12.5, space_after=5)

    # Strategy box in row 2 col 2
    add_card(s3, 6.7, 4.25, 6.1, 2.65, "Pedoman Kuartil & Strategi Venue Publikasi PhD", GREEN_OK, CARD_ALT)
    add_bullets(s3, 6.85, 4.75, 5.8, 2.0, [
        ("Prioritas Literatur Q1:", "Diambil untuk model keamanan formal, bukti matematis (Fano's Inequality), dan klaim novelty utama (Target J1, J2, J3 Q1)."),
        ("Serapan Literatur Q2/Q3:", "Diambil untuk implementasi konkret (OpenFHE, SEAL, Lattigo, MP-SPDZ) & kendala teknis data VCF rumah sakit."),
        ("Strategi Venue Jurnal Q1:", "IEEE Access (Scopus Q1, review 4–6 minggu) sebagai Venue Utama guna menjamin target Tahun 1 (1 Conf + 1 Q1) tepat waktu, didukung Venue Cadangan 100% Scopus Q1 (JBHI, Bioinformatics, CBM, TDSC, TIFS).")
    ], font_size=12, space_after=5)

    # =========================================================================
    # SLIDE 4: TAKSONOMI 5 PARADIGMA METODOLOGIS (2021-2026)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header(s4, "Taksonomi & Landscape Metodologis (5 Paradigma Utama 2021–2026)", "3. Pemetaan Paradigma Kriptografi Genomik", 4)

    paradigms = [
        ("(a) Homomorphic Encryption\n(FHE / TFHE / MK-FHE)", NAVY_MED, [
            ("BFV / BGV:", "Integer eksak & SIMD batching cepat untuk dot product, namun TIDAK mendukung pembagian non-linear."),
            ("CKKS:", "Aritmetika aproksimasi; rentan galat pada alel langka & serangan pemulihan kunci pasca-dekripsi."),
            ("TFHE:", "Perbandingan per gerbang via LUT, namun kehilangan SIMD packing masif."),
            ("MK-FHE / MHE:", "Mendukung multi-RS (Lattigo), tapi relinearization MK-FHE membengkak.")
        ]),
        ("(b) Secure Multi-Party\nComputation (SMPC)", TEAL_ACCENT, [
            ("Secret Sharing (LSSS):", "Penjumlahan lokal bebas komunikasi, perkalian via Beaver Triples."),
            ("Garbled Circuits & OT:", "Efisien untuk fungsi non-linear/perbandingan bit & Edit Distance."),
            ("edaBits (MP-SPDZ):", "Mempercepat konversi Aritmetika-ke-Boolean (A2B)."),
            ("Kelemahan Utama:", "Sangat peka terhadap latensi putaran (RTT) di jaringan WAN lintas rumah sakit.")
        ]),
        ("(c) Searchable Symmetric\nEncryption (SSE & Trees)", NAVY_MED, [
            ("Indeks Pohon Terenkripsi:", "Prefix Tree & Genomic Evaluation Tree (GE-Tree, Gong et al. 2025)."),
            ("Bloom Filter & Cuckoo:", "Pencarian sub-linier O(log N) sangat cepat (~ms-detik)."),
            ("Kelemahan Kritis:", "Membocorkan Search Pattern & Access Pattern (jalur cabang pohon) yang dapat direkonstruksi dengan matriks LD.")
        ]),
        ("(d) Trusted Execution\nEnvironments (TEE)", RED_ALERT, [
            ("Intel SGX & AMD SEV:", "Dekripsi di dalam secure enclave CPU pada kecepatan mendekati plaintext."),
            ("Kelemahan Kritis:", "Rentan serangan side-channel mikroarsitektural (Prime+Probe, page-fault, ÆPIC Leak)."),
            ("Dilema ORAM:", "Wajib menerapkan Oblivious RAM yang memicu overhead 10x–100x & bergantung pada pabrikan CPU.")
        ]),
        ("(e) Hybrid Frameworks\n(Frontier Riset 2024–2026)", GREEN_OK, [
            ("FHE + MPC:", "Menggabungkan SIMD aljabar linier BFV/BGV di cloud dengan perbandingan bit MPC."),
            ("LSH/MinHash + Crypto:", "Penyaringan sub-linier sebelum evaluasi jarak kriptografi."),
            ("Peluang Novelty Kita:", "Menyatukan Cross-Multiplication BFV/BGV + 1-Bit MPC Release + Oblivious LSH Indexing.")
        ])
    ]

    for idx, (ptitle, pcol, pitems) in enumerate(paradigms):
        left = 0.4 + idx * 2.52
        add_card(s4, left, 1.35, 2.42, 5.55, ptitle, pcol, CARD_ALT if idx == 4 else CARD_BG)
        add_bullets(s4, left + 0.1, 2.0, 2.22, 4.8, pitems, font_size=11.5, space_after=6)

    # =========================================================================
    # SLIDE 5: MATRIKS SOTA BAGIAN 1 (FHE, MHE, & SMPC)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header(s5, "Referensi Jurnal Utama & Komparasi SOTA (1/2: Klaster FHE & SMPC)", "4. State-of-the-Art Literature Matrix (2021–2026)", 5)

    rows_s5 = [
        ["Referensi (Tahun, Venue, Kuartil)", "Primitif Utama", "Data & Metrik", "Output & Arsitektur", "Kelemahan / Celah Riset (Gap)"],
        ["Akkaya, Erdoğmuş, & Akgün / PRISM (2025)\nBioinformatics [Q1] (btaf468)", "Threshold BFV\n(OpenFHE DKG + ADD-IN)", "VCF Trio & Kohort;\nFilter Pewarisan Mendel", "Jumlah/flag varian lolos;\nKomite Multi-Institusi", "Hanya penyaringan lokus tunggal pewarisan Mendel (recessive, dominant, de novo); tidak mendukung kemiripan multi-lokus Jaccard antar-pasien maupun gerbang 1-bit."],
        ["Namazi et al. (2025)\nBioinformatics (Oxford) [Q1] (btae754)", "Multi-Key FHE\n(MK-FHE RLWE)", "SNP VCF;\nHamming & Inner Prod.", "Skor jarak didekripsi;\nMulti-hospital silos", "Hanya metrik linier (tanpa pembagian Jaccard); ekspansi ciphertext & kunci relinearization terhadap jumlah RS M; rilis skor mentah."],
        ["Gao et al. / SecurED (2025)\nPoPETs [Q1] (2025(2):479–493)", "2PC SMPC di MP-SPDZ\n(GC & Secret Sharing)", "Sekuens {A,C,G,T};\nExact Edit Distance", "Jarak edit eksak & batas T';\n2-Party Semi-Honest", "1.000 bp: 0,704 s LAN / 8,230 s WAN / 255,2 MB (GC) & 262,5 s / 9.971 s / 404 MB (SS); komunikasi per pasang sangat berat jika diulang se-biobank."],
        ["Blindenbach et al. / SQUiD (2024)\nGenome Biology [Q1] (25:314)", "Multiparty HE\n(BGV / CKKS)", "Genotipe Biobank;\nPRS & Inner Product", "Vektor skor kontinu;\nCloud + Multi-Pihak", "Menggunakan kombinasi linier atau aproksimasi CKKS; merilis skor kemiripan kontinu yang rentan terhadap serangan kueri berulang."],
        ["Bataa, Song, Park et al. (2024)\nJ. Comput. Biol. [Q2] (31(4):312–328)", "Word/Bit-wise HE\n(CKKS / BGV)", "Blok sekuens genomik;\nLocal Similarity", "Wilayah serupa & skor;\nSingle Cloud Server", "Multiplicative depth sangat dalam untuk perbandingan non-linear; membutuhkan bootstrapping mahal & evaluation key ratusan MB."],
        ["Al Aziz, Tamal, & Mohammed (2024)\nMDPI Information [Q2] (15(1):40)", "GPU/CPU-Parallel TFHE\n(Bitwise, 110-bit sec.)", "Vektor bit gen bialelik\nm in [8, 256]; Hamming,\nBanded ED, Set-Maximal", "Jarak integer terenkripsi;\nCloud + Peneliti", "Percepatan ~20x pada gerbang Boolean 32-bit, namun tanpa SIMD slot-packing RLWE: m=128 butuh ~12 menit dan banded ED m=32 butuh ~2 jam."],
        ["Geva et al. (2023) PNAS [Q1] &\nFroelicher et al. / FAMHE (2021) Nat. Comm.", "Multiparty FHE\n(OpenFHE / Lattigo)", "Klinis-Genomik Multi-RS;\nKaplan-Meier & GWAS", "Kurva/statistik agregat;\nFederasi RS (CKG/PCKS)", "Dirancang untuk statistik kohort makro (survival/GWAS); belum menangani pencarian kemiripan varian langka Jaccard maupun ekstraksi 1-bit."]
    ]

    table_shape5 = s5.shapes.add_table(len(rows_s5), 5, Inches(0.4), Inches(1.3), Inches(12.533), Inches(5.6))
    t5 = table_shape5.table
    col_widths5 = [Inches(2.4), Inches(1.8), Inches(1.8), Inches(2.0), Inches(4.533)]
    for i, w in enumerate(col_widths5):
        t5.columns[i].width = w

    for r_idx, row in enumerate(rows_s5):
        for c_idx, val in enumerate(row):
            cell = t5.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = NAVY_DARK
            elif r_idx % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = CARD_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(11 if r_idx == 0 else 10.5)
            p.font.bold = (r_idx == 0 or c_idx == 0)
            p.font.color.rgb = WHITE if r_idx == 0 else (RED_ALERT if c_idx == 4 else TEXT_DARK)

    # =========================================================================
    # SLIDE 6: MATRIKS SOTA BAGIAN 2 (SSE, TEE, LSH, & BEACON/LD ATTACKS)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header(s6, "Referensi Jurnal Utama & Komparasi SOTA (2/2: SSE, TEE, LSH & Serangan LD)", "4. State-of-the-Art Literature Matrix (2021–2026)", 6)

    rows_s6 = [
        ["Referensi (Tahun, Venue, Kuartil)", "Primitif Utama", "Data & Metrik", "Output & Arsitektur", "Kelemahan / Celah Riset (Gap)"],
        ["Gong et al. / PGSSQ (2025)\nIEEE TDSC [Q1] (22(6):6058–6073)", "SSE + Genomic Eval.\nTree (GE-Tree)", "Sekuens DNA dimensi tinggi;\nApprox. Edit Distance", "Kandidat di bawah threshold;\nSingle Symmetric Key + Cloud", "Mencapai sub-linier O(log N), TETAPI bergantung pada kunci simetris tunggal serta membocorkan Search Pattern & Access Pattern (jalur GE-Tree)."],
        ["Saleem, Cicek, & Sav (2025) Bioinfo. [Q1]\n& Saleem & Sav (2026) Turk J Elec Eng", "Two-Stage (2025) & Joint\nOptimization (2026) Attack", "VCF 1000G / HapMap /\nOpenSNP + Matriks LD", "Merekonstruksi genom dari\nstatistik ringkasan Beacon", "Membuktikan rekonstruksi genom F1 ~0,70–0,714 via matriks korelasi LD; pada SPQ, perturbasi skor mentah membocorkan alel tunggal."],
        ["Ayoz, Ayday, & Cicek (2021)\nPoPETs [Q1] (2021(3):28–48)", "LD Clustering &\nMarkov Attack", "Sekuens SNP Biobank\n(CEU / 1000 Genomes)", "Inferensi genom individu\npada layanan Beacon", "Membuktikan bahwa kueri berulang tanpa pembatasan kuota yang digabungkan dengan korelasi LD publik menghancurkan privasi genom."],
        ["Li, Zhou, Wang, & Feng / SEDASGX (2023)\nMDPI Electronics [Q2] (12(24):5004)", "Intel SGX Enclave +\nPath-ORAM + AES-GCM", "Blok VCF 1000G Phase 3;\nUji Chi-Square, Fisher, LR", "Hasil statistik terenkripsi;\nEdge & Cloud SGX Enclaves", "Hampir 2,5x lebih efisien dari non-SGX, namun hanya untuk uji statistik kohort (bukan pencarian pasien serupa) & bergantung pada akar kepercayaan SGX."],
        ["Zhu, Ayday, Vitenberg, & Veeraragavan\n(2022) IEEE TDSC [Q1] (19(4):2771–2788)", "PRF-Masked Bloom Filter\n+ MDS/Ward + AES/CP-ABE", "Pasangan SNP (ID, 0/1/2);\nCosine Similarity", "Pseudonim + rekam medis;\nMulti-RS + Semi-Honest Cloud", ">60x–95x lebih cepat dari skema lama, namun mengandalkan pengklasteran Bloom filter di cloud dan mengembalikan pseudonim/rekam di atas ambang."],
        ["Hong et al. / SF-Relate (2024)\nGenome Research [Q1] (34:1–13)", "Hybrid IBD-LSH +\nMultiparty FHE (Lattigo)", "Panel SNP haplotipe;\nEstimasi Kekerabatan IBD", "Klasifikasi derajat kerabat;\nFederasi Biobank", "Dirancang khusus untuk mendeteksi segmen kekerabatan keluarga (Identity-by-Descent), bukan kemiripan Jaccard varian patogenik langka tak berkerabat."],
        ["Jafarbeiki, Sakzad, & Steinfeld / PrivGenDB\n(2022) Inform. Med. Unlocked [Q2] (31:100988)", "Searchable Symmetric\nEncryption (SSE)", "Rekam SNP-Fenotipe;\nCount, Boolean, k'-of-k", "ID rekam / hitungan cocok;\nHonest-but-Curious Cloud", "Paradigma SSE pemilik tunggal; tidak mendukung evaluasi kemiripan Jaccard bebas pembagian di atas ciphertext RLWE multi-rumah sakit."]
    ]

    table_shape6 = s6.shapes.add_table(len(rows_s6), 5, Inches(0.4), Inches(1.3), Inches(12.533), Inches(5.6))
    t6 = table_shape6.table
    for i, w in enumerate(col_widths5):
        t6.columns[i].width = w

    for r_idx, row in enumerate(rows_s6):
        for c_idx, val in enumerate(row):
            cell = t6.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = NAVY_DARK
            elif r_idx % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = CARD_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(11 if r_idx == 0 else 10.5)
            p.font.bold = (r_idx == 0 or c_idx == 0)
            p.font.color.rgb = WHITE if r_idx == 0 else (RED_ALERT if c_idx == 4 else TEXT_DARK)

    # =========================================================================
    # SLIDE 7: ANALISIS ANCAMAN PRIVASI GENOMIK (BEACON & LD ATTACKS)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header(s7, "Analisis Ancaman: Mengapa Rilis Skor Kontinu & Top-k Gagal terhadap Serangan LD?", "5. Pemodelan Serangan Rekonstruksi Genom (AJHG, PoPETs, Bioinformatics 2025)", 7)

    add_card(s7, 0.5, 1.35, 4.0, 5.5, "1. Korelasi Biologis Linkage Disequilibrium", NAVY_MED)
    add_bullets(s7, 0.65, 1.9, 3.7, 4.8, [
        ("Ketidakbebasan Antar-SNP:", "Alel pada lokus kromosom yang berdekatan diwariskan bersama secara non-acak (Linkage Disequilibrium / LD):"),
        ("Koefisien Korelasi LD:", "D_ab = p_ab - p_a * p_b\nr^2_ab = D^2_ab / [p_a(1-p_a) p_b(1-p_b)]"),
        ("Serangan Optimasi Satu Tahap (Saleem et al., Bioinformatics 2025):", "Penyerang meminimalkan fungsi rugi gabungan antara respons kueri, frekuensi alel publik (gnomAD/1000G), dan matriks kovarians LD publik Sigma_LD untuk merekonstruksi genom pasien (F1-score ~70%).")
    ], font_size=12.5, space_after=8)

    add_card(s7, 4.7, 1.35, 4.1, 5.5, "2. Bukti Kegagalan Skor Kontinu & Top-k", RED_ALERT)
    add_bullets(s7, 4.85, 1.9, 3.8, 4.8, [
        ("Kasus A — Rilis Pembilang/Penyebut (u, v) atau Skor Jaccard Kontinu:", "Jika sistem merilis u = <q, x> dan v = |q| + |x| - u, penyerang langsung mengetahui bobot Hamming |x| dalam 1 kueri."),
        ("Serangan Perturbasi 1-Lokus:", "Dengan mengirim kueri ke-2: q^(1) = q^(0) XOR e_j*, selisih pembilang:\nDelta_u = u_1 - u_0 = +/- x_j*\nmembocorkan alel x_j* dengan kepastian 100% hanya dalam 2 kueri!"),
        ("Bypass Blokir Lokus Sensitif via LD:", "Jika lokus BRCA1/ClinVar j* diblokir, penyerang cukup mengueri lokus tetangga dalam blok LD yang sama (r^2 > 0.8) untuk menebak x_j*."),
        ("Kasus B — Rilis Urutan Top-k:", "Memicu rank-swapping event yang membocorkan log_2(k!) bit informasi per kueri.")
    ], font_size=12, space_after=7)

    add_card(s7, 9.0, 1.35, 3.833, 5.5, "3. Bukti Ketahanan Rilis Strictly 1-Bit", GREEN_OK, CARD_ALT)
    add_bullets(s7, 9.15, 1.9, 3.53, 4.8, [
        ("Output Hanya 1 Bit Boolean:", "b = I(tau_den * |q cap x| - tau_num * |q cup x| >= 0) in {0, 1}."),
        ("Batas Informasi Timbal Balik:", "I(X ; B_1:K) <= Sum H(B_k) <= K bit (bahkan << K bit karena kecocokan klinis p_k << 0.5)."),
        ("Teorema Ketaksamaan Fano (Fano's Inequality Bound):", "Probabilitas galat rekonstruksi P_e memenuhi batas bawah ketat:\nP_e >= 1 - (K + 1) / (L * h_LD)"),
        ("Dampak Kuantitatif Nyata:", "Untuk L = 100.000 SNP (h_LD = 0.25 -> H(X) = 25.000 bit) dan kuota K = 500 kueri, kegagalan rekonstruksi penyerang tetap P_e >= 98.0%!")
    ], font_size=12, space_after=8)

    # =========================================================================
    # SLIDE 8: ISOLASI 6 OPEN RESEARCH GAPS
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header(s8, "Isolasi 6 Open Research Gaps (Pondasi Novelty Disertasi 3 Tahun)", "6. Pemetaan Celah Riset (Research Gaps) dari Literatur 2021–2026", 8)

    gaps = [
        ("GAP 1 (Target C1 & J1 — Tahun 1)", "Hambatan Pembagian Non-Linear di Integer FHE", RED_ALERT,
         "Skema integer FHE (BFV/BGV) unggul dalam SIMD batching namun tidak mendukung operasi pembagian rasional pada indeks Jaccard J(q,x) = |q cap x| / |q cup x| maupun Cosine, memaksa SOTA menggunakan aproksimasi CKKS yang berisiko galat atau membocorkan pembilang/penyebut."),
        ("GAP 2 (Target J1 Q1 — Tahun 1)", "Kebocoran Skor Kontinu & Ranked Top-k terhadap LD", RED_ALERT,
         "Sistem SOTA merilis skor kemiripan kontinu atau urutan Top-k yang terbukti runtuh terhadap serangan optimasi gabungan Linkage Disequilibrium (Saleem et al., 2025). Belum ada protokol FHE-MPC yang menegakkan rilis strictly 1-bit dengan bukti batas bawah Fano."),
        ("GAP 3 (Target C1 & J1 Q1 — Tahun 1)", "Ketiadaan Fair Benchmark FHE vs. MPC (1000 Genomes)", GOLD_ACCENT,
         "Komunitas FHE (OpenFHE/SEAL/Lattigo) dan MPC (MP-SPDZ) menguji protokol pada dataset dan metrik yang terpisah. Belum ada evaluasi head-to-head yang adil pada dataset standar 1000 Genomes di jaringan LAN vs. WAN."),
        ("GAP 4 (Target C2 & J2 Q1 — Tahun 2)", "Bottleneck O(N) vs. Access Pattern Leakage Sub-Linier", TEAL_ACCENT,
         "Pemindaian linier O(N) di FHE/MPC tidak skalabel untuk biobank (N >= 100.000), sedangkan indeks pohon sub-linier (GE-Tree, Gong et al. 2025) dan LSH membocorkan search/access pattern serta distribusi klaster populasi."),
        ("GAP 5 (Target J2 Q1 — Tahun 2/3)", "Skalabilitas Multi-RS: WAN MPC vs. MK-FHE Blowup", TEAL_ACCENT,
         "Pada federasi multi-rumah sakit lintas geografis, SMPC murni lumpuh akibat ribuan putaran komunikasi di WAN, sementara Multi-Key FHE (Namazi et al. 2025) mengalami pembengkakan ciphertext & kunci relinearization terhadap jumlah RS (M)."),
        ("GAP 6 (Target Opsional J3 Q1 — Tahun 3)", "Kerentanan terhadap Malicious Querying Adversary", NAVY_MED,
         "Protokol yang ada mengasumsikan dokter pengueri jujur (semi-honest). Klien jahat dapat menyuntikkan vektor kueri non-biner ekstrem (q_j = 10^6) ke dalam ciphertext FHE untuk mengisolasi alel tunggal tanpa terdeteksi.")
    ]

    for idx, (gcode, gtitle, gcol, gdesc) in enumerate(gaps):
        row = idx // 3
        col = idx % 3
        left = 0.5 + col * 4.15
        top = 1.35 + row * 2.85
        add_card(s8, left, top, 3.95, 2.65, f"{gcode}: {gtitle}", gcol)
        add_bullets(s8, left + 0.15, top + 0.52, 3.65, 2.0, [gdesc], font_size=12.5, space_after=4)

    # =========================================================================
    # SLIDE 9: PENGERUCUTAN MASALAH (FUNNELING DARI LANDSCAPE KE SOLUSI INTI)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_bg(s9)
    add_header(s9, "Alur Pengerucutan Riset (Funneling): Dari Landscape Luas ke Solusi Disertasi", "7. Sintesis & Pengerucutan Solusi (Bagaimana Riset Kita Mengerucut)", 9)

    funnel_steps = [
        (0.5, 12.333, 1.30, 1.15, NAVY_MED,
         "TAHAP 1 — PENYARINGAN PARADIGMA KRIPTOGRAFI (Eliminasi Asumsi Lemah)",
         "• Eliminasi TEE/SGX murni (rentan side-channel silikon & ÆPIC Leak) dan SSE murni (bocoran pola akses pohon).\n• Fokus pada keamanan kriptografi berbasis bukti matematis: Lattice-based FHE (BFV/BGV/MHE) dan Secret Sharing MPC."),
        (1.2, 10.933, 2.60, 1.20, TEAL_ACCENT,
         "TAHAP 2 — PENYELESAIAN HAMBATAN ALJABAR & ARSITEKTUR (Gap 1 & Gap 3)",
         "• Mengatasi ketiadaan operasi pembagian pada Jaccard Similarity di Integer FHE melalui transformasi aljabar Cross-Multiplication (Depth = 1).\n• Mengawinkan kekuatan SIMD aljabar linier BFV/BGV di Cloud dengan sirkuit perbandingan bit edaBits/GC di MPC (Hybrid FHE-to-MPC)."),
        (1.9, 9.533, 3.95, 1.20, GOLD_ACCENT,
         "TAHAP 3 — PENEGAKAN BATAS INFORMASI-TEORITIS TERHADAP SERANGAN LD (Gap 2)",
         "• Memangkas kebocoran output dari skor kontinu (32-bit) / Top-k menjadi Strictly 1-Bit Boolean Threshold Release b_i in {0,1}.\n• Membuktikan batas bawah probabilitas galat rekonstruksi alel menggunakan Fano's Inequality (P_e >= 98% pada kuota klinis)."),
        (2.6, 8.133, 5.30, 1.55, GREEN_OK,
         "TAHAP 4 — SOLUSI UTUH DISERTASI: SKALA BIOBANK, FEDERASI MULTI-RS & KEAMANAN AKTIF (Gap 4, 5, 6)",
         "1. Tahun 1 (C1 & J1 Q1): Division-Free Cross-Multiplication BFV/BGV + Hybrid FHE-to-MPC 1-Bit Release + Fair Benchmark 1000 Genomes.\n2. Tahun 2 (C2 & J2 Q1): Oblivious LSH Sub-Linear Indexing O(N^rho) + Multi-Hospital Multiparty FHE (Constant-Round WAN).\n3. Tahun 3 (Opsional J3 Q1): Lattice Zero-Knowledge Proof (ZK-PoK) untuk Malicious Query Verification + Dynamic LD-Aware Privacy Budget.")
    ]

    for left, width, top, height, col, fhead, fbody in funnel_steps:
        add_card(s9, left, top, width, height, fhead, col, CARD_BG)
        add_bullets(s9, left + 0.18, top + 0.45, width - 0.36, height - 0.5, [fbody], font_size=12, space_after=3)

    # =========================================================================
    # SLIDE 10: SOLUSI INTI TAHUN 1 (C1 & J1 Q1)
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_bg(s10)
    add_header(s10, "Solusi Tahun 1 (C1 & J1 Q1): Cross-Multiplication FHE & Hybrid 1-Bit Release", "8. Rancangan Teknis & Matematis Tahun Pertama (Menjawab Gap 1, Gap 2, Gap 3)", 10)

    add_card(s10, 0.5, 1.35, 6.0, 5.5, "Inovasi 1: Division-Free Cross-Multiplication (Target C1)", NAVY_MED)
    add_bullets(s10, 0.68, 1.9, 5.65, 4.8, [
        ("Masalah Pembagian Jaccard:", "Indeks Jaccard J(q, x_i) = |q cap x_i| / |q cup x_i| >= tau tidak dapat dihitung langsung di gelanggang integer BFV/BGV R_q = Z_q[X]/(X^n + 1)."),
        ("Transformasi Aljabar Eksak:", "Untuk ambang rasional tau = tau_num / tau_den in (0, 1] cap Q, pertidaksamaan ditransformasikan menjadi polinomial integer linier:"),
        ("Rumus Polinomial Selisih Z_i:", "Z_i = (tau_den + tau_num) <q, x_i> - tau_num |q| - tau_num |x_i| >= 0"),
        ("Keunggulan Komputasi FHE:", "• Dievaluasi secara paralel pada ribuan slot SIMD (NTT batching).\n• Multiplicative Depth = 1 (hanya 1 kali EvalMult ciphertext-ciphertext).\n• Bebas operasi pembagian, bebas aproksimasi Chebyshev, dan bebas bootstrapping!")
    ], font_size=13, space_after=8)

    add_card(s10, 6.8, 1.35, 6.0, 5.5, "Inovasi 2: Hybrid FHE-to-MPC 1-Bit Release (Target J1 Q1)", TEAL_ACCENT)
    add_bullets(s10, 6.98, 1.9, 5.65, 4.8, [
        ("Mengapa C1 Saja Belum Cukup?", "Jika Z_i didekripsi langsung oleh klien, nilai magnitudo Z_i membocorkan kardinalitas irisan <q, x_i>. Kita wajib mengekstrak hanya bit tanda (MSB): b_i = I(Z_i >= 0) in {0, 1}."),
        ("Jembatan Konversi FHE-ke-MPC Ringkas:", "1. Cloud menghitung [[Z_i]] di BFV/BGV lalu menyuntikkan multiplicative/additive noise masking [[Z_i + r_i]].\n2. Konversi non-interaktif ke Additive Secret Shares <Z_i>_1 + <Z_i>_2 mod t.\n3. Komite MPC 2-server mengeksekusi sirkuit ekstraksi MSB menggunakan edaBits / Garbled Circuits hanya pada skalar Z_i (bukan pada L = 100.000 SNP!)."),
        ("Hasil Benchmark & Keamanan J1 Q1:", "• Memangkas komunikasi WAN >90% dibanding Pure MPC.\n• Menjamin batas bawah Fano P_e >= 1 - (K+1)/(L * h_LD) terhadap serangan LD.")
    ], font_size=12.5, space_after=8)

    # =========================================================================
    # SLIDE 11: SOLUSI INTI TAHUN 2 (C2 & J2 Q1)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_bg(s11)
    add_header(s11, "Solusi Tahun 2 (C2 & J2 Q1): Oblivious Sub-Linear Indexing & Federasi Multi-RS", "9. Rancangan Teknis Tahun Kedua (Menjawab Gap 4 & Gap 5)", 11)

    add_card(s11, 0.5, 1.35, 6.0, 5.5, "Inovasi 3: Oblivious Sub-Linear Indexing (Target C2)", NAVY_MED)
    add_bullets(s11, 0.68, 1.9, 5.65, 4.8, [
        ("Masalah Skala Biobank (Gap 4):", "Pemindaian linier O(N) melambat saat N = 100.000 pasien, namun indeks pohon SOTA (GE-Tree, Gong et al. 2025) membocorkan jalur cabang (access pattern leakage)."),
        ("Arsitektur Indeks Dua-Lapis Oblivious:", "• Lapis 1 (Coarse Pre-filtering): Mengelompokkan tanda tangan MinHash/LSH pasien ke dalam B bucket yang diacak dengan Pseudorandom Permutation (PRP) dan dummy padding berukuran seragam.\n• Blind Bucket Extraction: Klien mengirim indikator bucket terenkripsi FHE; server mengekstrak bucket kandidat via Homomorphic Multiplexing / PIR tanpa mengetahui bucket mana yang diakses!"),
        ("Lapis 2 (Fine FHE-to-MPC Verification):", "Menjalankan evaluasi Cross-Multiplication FHE-to-MPC hanya pada bucket kandidat terpilih -> Akselerasi 15x–40x (kompleksitas O(N^rho), rho < 1) dengan Recall >= 99.2% dan Zero Access Pattern Leakage.")
    ], font_size=12.5, space_after=8)

    add_card(s11, 6.8, 1.35, 6.0, 5.5, "Inovasi 4: Multi-Hospital Multiparty FHE (Target J2 Q1)", GREEN_OK)
    add_bullets(s11, 6.98, 1.9, 5.65, 4.8, [
        ("Masalah Federasi Lintas Rumah Sakit (Gap 5):", "Multi-Key FHE murni (Namazi et al. 2025) mengalami pembengkakan ciphertext & kunci relinearization seiring jumlah rumah sakit M, sedangkan MPC murni terkendala latensi ratusan putaran di jaringan WAN."),
        ("Arsitektur Threshold/Multiparty BFV (Berbasis Lattigo):", "• Seluruh M rumah sakit membangkitkan kunci publik kolektif pk_fed secara terdistribusi (kunci rahasia sk = Sum sk_m).\n• Ukuran ciphertext tetap KONSTAN O(1) independen dari jumlah rumah sakit M!"),
        ("Constant-Round Distributed Thresholding di WAN:", "Tiap RS menyaring kandidat lokal secara sub-linier -> melakukan 1 putaran Distributed Key-Switching / Decryption-to-Shares -> 1 putaran perbandingan threshold MPC lintas RS."),
        ("Penyelarasan Panel VCF Heterogen:", "Mendukung penyelarasan lokus SNP secara privat antar-RS dengan chip array berbeda.")
    ], font_size=12.5, space_after=8)

    # =========================================================================
    # SLIDE 12: SOLUSI TAHUN 3 / OPSIONAL JURNAL KE-3 SCOPUS Q1 (J3-A & J3-B)
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_bg(s12)
    add_header(s12, "Target Opsional Jurnal ke-3 Scopus Q1 (J3): Dua Skenario Strategis", "10. Ekspansi Luaran Opsional J3 Q1 (Opsi Survey Awal vs. Opsi Keamanan Aktif Tahun 3)", 12)

    add_card(s12, 0.5, 1.35, 6.0, 5.5, "Opsi J3-A: Q1 Systematic Review & Threat Modeling Paper", GOLD_ACCENT)
    add_bullets(s12, 0.68, 1.9, 5.65, 4.8, [
        ("Strategi 'Low-Hanging Fruit' (Akhir Tahun 1 / Awal Tahun 2):", "Mengonversi langsung hasil SLR PRISMA 2021–2026 dan kerangka matematis Bab 2 Disertasi menjadi artikel Review/Survey di Jurnal Scopus Q1."),
        ("Usulan Judul J3-A:", "\"Privacy-Preserving Similar-Patient Search on Genomic Data: A Systematic Literature Review of Cryptographic Paradigms, Linkage Disequilibrium Threats, and Information-Theoretic Bounds\""),
        ("Kontribusi Ilmiah Utama:", "1. Taksonomi komprehensif 5 paradigma kriptografi genomik (2021–2026).\n2. Unifikasi model matematis serangan Beacon & optimasi LD.\n3. Pembuktian teoretis batas bawah Fano's Inequality sebagai standar audit privasi biobank."),
        ("Target Venue Q1:", "• Venue Utama: IEEE Access (Scopus Q1 — Review 4–6 minggu).\n• Venue Cadangan (100% Q1): Briefings in Bioinformatics, Computers in Biology and Medicine, J. Biomedical Informatics.")
    ], font_size=12.5, space_after=7)

    add_card(s12, 6.8, 1.35, 6.0, 5.5, "Opsi J3-B: Q1 Technical Paper — Malicious Security (Tahun 3)", NAVY_DARK)
    add_bullets(s12, 6.98, 1.9, 5.65, 4.8, [
        ("Menuntaskan Gap 6 (Tahun 3, Bulan 25–32):", "Meningkatkan model ancaman dari Semi-Honest Client menjadi Malicious Querying Adversary yang memalsukan bobot kueri untuk mengisolasi alel tunggal."),
        ("Usulan Judul J3-B:", "\"Defending Federated Genomic Similarity Search Against Malicious Querying Adversaries via Lattice Zero-Knowledge Proofs and Dynamic LD-Aware Privacy Budgeting\""),
        ("Kontribusi Teknis Utama:", "1. Lattice ZK-PoK of Ciphertext Well-Formedness: Membuktikan secara zero-knowledge bahwa setiap slot kueri adalah biner q_j(q_j - 1) = 0 dan bobot Hamming w_min <= |q| <= w_max (< 100 ms verifikasi).\n2. Dynamic LD-Aware Privacy Budget (B_LD): Melacak akumulasi informasi timbal balik blok LD antar-kueri berurutan milik pengueri yang sama."),
        ("Target Venue Q1:", "• Venue Utama: IEEE Access (Scopus Q1 — Review 4–6 minggu).\n• Venue Cadangan (100% Q1): IEEE TIFS, IEEE TDSC, Bioinformatics, Genome Medicine.")
    ], font_size=12.5, space_after=7)

    # =========================================================================
    # SLIDE 13: BREAKDOWN ROADMAP PhD 3 TAHUN (TIMELINE 36 BULAN)
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_bg(s13)
    add_header(s13, "Breakdown Roadmap Eksekusi Riset PhD 3 Tahun (Bulan 1 s.d. Bulan 36)", "11. Peta Jalan Waktu & Pencapaian Target Tahun 1, Tahun 2, dan Tahun 3", 13)

    years = [
        ("TAHUN 1 (Bulan 1–12)\nTarget Wajib: 1 Conf (C1) + 1 Jurnal Q1 (J1)", TEAL_ACCENT, [
            ("Bulan 1–3 (Fondasi & Eksperimen C1):", "Implementasi pengkodean VCF ke SIMD BFV/BGV (OpenFHE/SEAL) & evaluasi polinomial Cross-Multiplication pada Chr 22 (1000 Genomes)."),
            ("Bulan 4–6 (Publikasi C1):", "Submit C1 ke IEEE ICCE-TW 2027 (Bln 4) -> Notification of Acceptance C1 (Bln 6)."),
            ("Bulan 4–7 (Ekstensi >60% ke J1):", "Pengembangan jembatan konversi FHE-ke-MPC (MP-SPDZ edaBits) untuk ekstraksi MSB 1-bit, pembuktian Fano's Inequality, & eksperimen WAN."),
            ("Bulan 8–12 (Publikasi J1 Q1 & Opsi J3-A):", "Submit J1 ke Venue Utama IEEE Access Q1 (Bln 8) -> Review 4–6 minggu -> Revisi & J1 Q1 Published (Bln 11–12). (Opsional: Submit SLR J3-A di Bln 11).")
        ]),
        ("TAHUN 2 (Bulan 13–24)\nTarget Wajib: 1 Conf (C2) + Submit J2 Q1", NAVY_MED, [
            ("Bulan 13–16 (Desain Indeks Sub-Linier C2):", "Merancang Oblivious MinHash/LSH Bucketing + Homomorphic Multiplexer pada kohort skala biobank (N = 100.000 pasien sintetis + 1000G)."),
            ("Bulan 17–20 (Publikasi C2):", "Submit C2 ke IEEE BIBM / RECOMB / ACM CCS Workshop (Bln 17) -> Accepted C2 (Bln 20)."),
            ("Bulan 18–22 (Ekstensi Federasi Multi-RS J2):", "Implementasi Multiparty/Threshold BFV menggunakan pustaka Lattigo untuk M = 3..20 rumah sakit lintas WAN & penyelarasan panel VCF."),
            ("Bulan 23–24 (Submission J2 Q1):", "Submit naskah J2 ke Venue Utama IEEE Access Q1 (atau IEEE JBHI / TDSC Q1) pada Bulan 23.")
        ]),
        ("TAHUN 3 (Bulan 25–36)\nTarget: J2 Q1 + Opsional J3 Q1 + Disertasi", GREEN_OK, [
            ("Bulan 25–27 (Finalisasi J2 Scopus Q1):", "Revisi peer-review & publikasi resmi J2 Scopus Q1 -> Target minimal wajib (2 Conf + 2 Jurnal Q1) TUNTAS di awal Tahun 3!"),
            ("Bulan 25–31 (Eksekusi Opsional J3-B Q1):", "Implementasi Lattice ZK-PoK untuk verifikasi input kueri biner & Dynamic LD-Aware Privacy Budget -> Submit J3-B ke IEEE Access Q1 / IEEE TIFS Q1 (Bln 28) -> Accepted (Bln 31)."),
            ("Bulan 31–34 (Sintesis Disertasi Bab 1–6):", "Merajut C1, J1, C2, J2, dan J3 menjadi naskah Disertasi Doktoral utuh & rilis repositori kode open-source."),
            ("Bulan 35–36 (Sidang Promosi Doktor):", "Ujian tertutup & terbuka (Thesis Defense) dengan portofolio 2 Conf + 2/3 Jurnal Scopus Q1.")
        ])
    ]

    for idx, (ytitle, ycol, yitems) in enumerate(years):
        left = 0.5 + idx * 4.15
        add_card(s13, left, 1.35, 3.95, 5.55, ytitle, ycol)
        add_bullets(s13, left + 0.15, 2.0, 3.65, 4.75, yitems, font_size=12, space_after=8)

    # =========================================================================
    # SLIDE 14: MATRIKS MASTER PUBLIKASI & STRATEGI VENUE SCOPUS Q1
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_bg(s14)
    add_header(s14, "Matriks Master Target Publikasi, Pembeda Novelty & Venue Scopus Q1", "12. Strategi Publikasi Bebas Self-Plagiarism (>50% Kontribusi Baru)", 14)

    rows_s14 = [
        ["Kode & Target", "Usulan Judul Spesifik", "Gap & Pembeda Matematis (Anti Self-Plagiarism)", "Venue Utama (Fast Q1)", "Venue Cadangan (100% Scopus Q1)", "Jadwal"],
        ["C1\n(Wajib Thn 1)", "Division-Free Jaccard Similarity Search over Encrypted Genomic Variants via Cross-Multiplication in Lattice-Based Integer FHE", "Gap 1: Transformasi Cross-Multiplication di SIMD BFV/BGV (depth=1) pada single cloud server.", "IEEE ICCE-TW 2027\n(4–6 mgg)", "IEEE EMBC, IEEE BIBM, IEEE GLOBECOM", "Bln 1–6"],
        ["J1 (Q1)\n(Wajib Thn 1)", "Privacy-Preserving Similar-Patient Search on Genomic Data: A Hybrid FHE-to-MPC Boolean Threshold Protocol with Strictly 1-Bit Leakage and Fair Benchmarking", "Gap 1, 2, 3 (>60% Baru dari C1): Jembatan FHE-ke-MPC ekstraksi MSB 1-bit + Bukti Fano's Inequality vs. LD + Fair Benchmark LAN/WAN.", "IEEE Access\n[Scopus Q1]\n(4–6 mgg)", "Computers in Biology & Medicine (Q1), IEEE JBHI (Q1), Bioinformatics (Q1)", "Bln 4–12"],
        ["C2\n(Wajib Thn 2)", "Oblivious Locality-Sensitive Hashing and Encrypted Bloom-Tree Pruning for Sub-Linear Genomic Similar-Patient Search", "Gap 4: Indeks sub-linier O(N^rho) via Oblivious LSH + Homomorphic Multiplexer tanpa bocor pola akses.", "IEEE BIBM /\nRECOMB\n(6–8 mgg)", "ISMB, PoPETs, ACM CCS Workshop, IEEE ICC", "Bln 13–20"],
        ["J2 (Q1)\n(Wajib Thn 2/3)", "Scalable Multi-Hospital Federated Similar-Patient Search via Multiparty Homomorphic Encryption and Sub-Linear Oblivious Indexing", "Gap 4, 5 (>55% Baru dari C2): Federasi M Rumah Sakit via Multiparty BFV (Lattigo) + Constant-Round WAN Thresholding + VCF Alignment.", "IEEE Access\n[Scopus Q1]\n(4–6 mgg)", "IEEE JBHI (Q1), IEEE TDSC (Q1), IEEE TIFS (Q1), JAMIA (Q1), JBI (Q1)", "Bln 18–27"],
        ["Opsi J3-A (Q1)\n(Opsional SLR)", "Privacy-Preserving Similar-Patient Search on Genomic Data: A Systematic Literature Review of Cryptographic Paradigms, LD Threats, and Bounds", "Sintesis Gap 1–6: Artikel PRISMA SLR 2021–2026 + unifikasi model serangan LD/Beacon & Fano Bound.", "IEEE Access\n[Scopus Q1]\n(4–6 mgg)", "Briefings in Bioinformatics (Q1), Comput. Biol. Med. (Q1), JBI (Q1)", "Bln 10–15 /\nBln 25–28"],
        ["Opsi J3-B (Q1)\n(Opsional Thn 3)", "Defending Federated Genomic Similarity Search Against Malicious Querying Adversaries via Lattice Zero-Knowledge Proofs and Dynamic Privacy Budgeting", "Gap 6 (100% Baru): Pertahanan Malicious Client via Lattice ZK-PoK (q_j in {0,1}) + Dynamic LD-Aware Privacy Budget.", "IEEE Access\n[Scopus Q1]\n(4–6 mgg)", "IEEE TIFS (Q1), IEEE TDSC (Q1), Bioinformatics (Q1), Genome Medicine (Q1)", "Bln 25–32"]
    ]

    table_shape14 = s14.shapes.add_table(len(rows_s14), 6, Inches(0.35), Inches(1.25), Inches(12.633), Inches(5.7))
    t14 = table_shape14.table
    col_widths14 = [Inches(1.25), Inches(3.25), Inches(3.45), Inches(1.45), Inches(2.233), Inches(1.0)]
    for i, w in enumerate(col_widths14):
        t14.columns[i].width = w

    for r_idx, row in enumerate(rows_s14):
        for c_idx, val in enumerate(row):
            cell = t14.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = NAVY_DARK
            elif r_idx % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = CARD_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(10.5 if r_idx == 0 else 9.8)
            p.font.bold = (r_idx == 0 or c_idx in [0, 3])
            p.font.color.rgb = WHITE if r_idx == 0 else (GREEN_OK if c_idx == 3 else TEXT_DARK)

    # =========================================================================
    # SLIDE 15: DESAIN EKSPERIMEN, DATASET & TOOLCHAIN OPEN-SOURCE
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    set_bg(s15)
    add_header(s15, "Lingkungan Eksperimen, Dataset Terstandarisasi & Metrik Evaluasi", "13. Metodologi Evaluasi Empiris & Reproducibility", 15)

    add_card(s15, 0.5, 1.35, 4.0, 5.5, "1. Dataset Genomik Standar", NAVY_MED)
    add_bullets(s15, 0.65, 1.9, 3.7, 4.8, [
        ("1000 Genomes Project (Phase 3 VCF):", "2.504 individu nyata dari 26 populasi global (EUR, EAS, AFR, AMR, SAS) untuk evaluasi akurasi & distribusi alel riil."),
        ("Skalabilitas Biobank Sintetis Berstruktur LD:", "Ekspansi menggunakan simulator genetik populasi HAPGEN2 / msprime hingga N = 100.000 pasien dengan mempertahankan struktur blok Linkage Disequilibrium asli."),
        ("Lokus Patogenik ClinVar & BRCA1/2:", "Digunakan untuk menguji ketahanan terhadap serangan rekonstruksi alel sensitif dan akurasi pencocokan varian penyakit langka (L = 1.024 s.d. 100.000 SNP).")
    ], font_size=12.5, space_after=8)

    add_card(s15, 4.7, 1.35, 4.0, 5.5, "2. Toolchain Kriptografi & Jaringan", TEAL_ACCENT)
    add_bullets(s15, 4.85, 1.9, 3.7, 4.8, [
        ("OpenFHE & Microsoft SEAL (C++):", "Implementasi skema Integer FHE (BFV & BGV) dengan optimasi AVX-512 HEXL dan SIMD NTT batching."),
        ("Lattigo (Go):", "Implementasi Multiparty / Threshold BFV (MHE) untuk federasi multi-rumah sakit pada Tahun 2 (J2 Q1)."),
        ("MP-SPDZ Framework:", "Implementasi protokol SMPC (Shamir/Additive Secret Sharing, edaBits, dan Yao's Garbled Circuits) untuk jembatan ekstraksi MSB 1-bit."),
        ("Emulasi Jaringan Linux tc/netem:", "Pengujian head-to-head pada topologi LAN (10 Gbps, RTT 0.2 ms) dan WAN lintas rumah sakit (50–200 Mbps, RTT 50–120 ms).")
    ], font_size=12.5, space_after=8)

    add_card(s15, 8.9, 1.35, 3.933, 5.5, "3. Metrik Evaluasi Kuantitatif", GOLD_ACCENT)
    add_bullets(s15, 9.05, 1.9, 3.63, 4.8, [
        ("Kinerja Komputasi & Memori:", "Waktu enkripsi kueri, waktu evaluasi homomorfik, waktu ekstraksi 1-bit MPC, ukuran ciphertext, dan RAM."),
        ("Overhead Komunikasi WAN:", "Total volume data yang ditransmisikan (MB) dan sensitivitas terhadap jumlah putaran (communication rounds)."),
        ("Utilitas Klinis:", "Presisi & Recall@Threshold (100% eksak pada C1/J1; >= 99.2% pada indeks sub-linier C2/J2)."),
        ("Audit Privasi Empiris:", "Kurva Reconstruction Error Rate penyerang optimasi LD (Saleem et al. 2025) vs. batas bawah teoritis Fano's Inequality.")
    ], font_size=12.5, space_after=8)

    # =========================================================================
    # SLIDE 16: INTEGRASI BAB DISERTASI & KESIMPULAN
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    set_bg(s16)
    add_header(s16, "Sintesis Disertasi Doktoral (Bab 1–6) & Kesimpulan", "14. Kohesi Naskah Disertasi & Ringkasan Kontribusi", 16)

    chapters = [
        ("BAB 1: Pendahuluan & Perumusan Masalah", "Konteks kedokteran presisi, bahaya kebocoran genomik, isolasi 6 Open Research Gaps, dan kerangka kontribusi disertasi."),
        ("BAB 2: SLR & Model Ancaman Informasi-Teoritis (Basis Opsi J3-A Q1)", "Taksonomi PRISMA 5 paradigma kriptografi (2021–2026), pemodelan matematis serangan optimasi LD/Beacon, dan teorema umum Fano's Inequality."),
        ("BAB 3: Protokol Dasar Hybrid FHE-to-MPC 1-Bit Release (Basis C1 & J1 Q1)", "Aljabar Cross-Multiplication BFV/BGV tanpa pembagian, konversi FHE-ke-MPC untuk rilis 1-bit, serta Fair Benchmark FHE vs. MPC pada 1000 Genomes."),
        ("BAB 4: Indeks Sub-Linier Oblivious & Federasi Multi-RS (Basis C2 & J2 Q1)", "Akselerasi O(N) -> O(N^rho) via Oblivious LSH + Homomorphic Multiplexer, serta arsitektur Multiparty BFV lintas rumah sakit di jaringan WAN."),
        ("BAB 5: Keamanan Aktif via Lattice ZKP & Dynamic Budget (Basis Opsi J3-B Q1)", "Verifikasi zero-knowledge atas validitas kueri biner dokter (q_j in {0,1}) dan manajemen anggaran privasi dinamis sadar-LD (B_LD)."),
        ("BAB 6: Kesimpulan, Standarisasi Klinis & Arah Masa Depan", "Integrasi ke ekosistem GA4GH Beacon v2, pedoman adopsi di rumah sakit rujukan, dan prospek akselerasi perangkat keras (GPU/ASIC FHE).")
    ]

    for idx, (ch_title, ch_desc) in enumerate(chapters):
        top = 1.30 + idx * 0.92
        card = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(top), Inches(8.3), Inches(0.82))
        card.adjustments[0] = 0.04
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE if idx % 2 == 0 else CARD_ALT
        card.line.color.rgb = TEAL_ACCENT if idx in [2, 3] else BORDER_GRAY

        # Left pill badge
        pill = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(top), Inches(0.18), Inches(0.82))
        pill.fill.solid()
        pill.fill.fore_color.rgb = TEAL_ACCENT if idx in [2, 3] else (GOLD_ACCENT if idx in [1, 4] else NAVY_MED)
        pill.line.fill.background()

        add_bullets(s16, 0.8, top + 0.08, 7.85, 0.7, [(ch_title + " —", ch_desc)], font_size=11.5, space_after=2)

    # Right summary box
    add_card(s16, 9.05, 1.30, 3.8, 5.42, "Ringkasan Target Luaran PhD", GREEN_OK, CARD_ALT)
    add_bullets(s16, 9.2, 1.85, 3.5, 4.7, [
        ("Target Tahun Pertama (Terkunci):", "• 1 Prosiding Scopus (C1: IEEE ICCE-TW 2027)\n• 1 Jurnal Scopus Q1 (J1: IEEE Access Q1)"),
        ("Target 3 Tahun (Terkunci):", "• Minimal 2 Conference Internasional (C1, C2)\n• Minimal 2 Jurnal Scopus Q1 (J1, J2)\n• Opsional Jurnal ke-3 Scopus Q1 (J3-A Survey / J3-B ZKP)"),
        ("Keunggulan Strategis:", "• 100% venue jurnal utama & cadangan berada di kuartil Scopus Q1.\n• Alur riset mengerucut secara tajam dari kelemahan empiris & teoritis SOTA 2021–2026 menuju solusi matematis dan sistem yang utuh.")
    ], font_size=12, space_after=10)

    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    out_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "proposal", "Proposal_PhD_3Tahun_ID_v1_2026-10-28.pptx")  # bump vN/date for a new version
    create_deck(out_file)
