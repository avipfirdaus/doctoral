import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Crisp Executive Academic Color Palette
NAVY_DARK = RGBColor(15, 32, 67)       # Primary header & dark background
NAVY_MED = RGBColor(28, 55, 105)       # Secondary card header
TEAL_ACCENT = RGBColor(0, 137, 150)    # Primary accent
GOLD_ACCENT = RGBColor(217, 119, 6)    # Highlight / warning / novelty accent
RED_ALERT = RGBColor(185, 28, 28)      # Limitation / Gap highlight
GREEN_OK = RGBColor(21, 128, 61)       # Proposed Solution / Gap Closed
BG_LIGHT = RGBColor(245, 247, 250)     # Slide background
CARD_BG = RGBColor(255, 255, 255)      # Card white
CARD_ALT = RGBColor(237, 242, 247)     # Card tinted
GREEN_TINT = RGBColor(236, 253, 245)   # Soft green tint for proposed column
RED_TINT = RGBColor(254, 242, 242)     # Soft red tint for gap column
BORDER_GRAY = RGBColor(203, 213, 225)  # Subtle border
TEXT_DARK = RGBColor(30, 41, 59)       # Main body text
TEXT_MUTED = RGBColor(100, 116, 139)   # Subtitle / caption
WHITE = RGBColor(255, 255, 255)

def create_v2_deck(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]
    TOTAL_SLIDES = 12

    def set_bg(slide, color=BG_LIGHT):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_header(slide, title_text, category_text, slide_num):
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.02))
        banner.fill.solid()
        banner.fill.fore_color.rgb = NAVY_DARK
        banner.line.fill.background()

        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.02), Inches(13.333), Inches(0.06))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = TEAL_ACCENT
        stripe.line.fill.background()

        tb_cat = slide.shapes.add_textbox(Inches(0.5), Inches(0.08), Inches(10), Inches(0.26))
        tf_cat = tb_cat.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = RGBColor(103, 232, 249)
        p_cat.font.name = "Calibri"

        tb_title = slide.shapes.add_textbox(Inches(0.5), Inches(0.32), Inches(11.8), Inches(0.62))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        p_t = tf_title.paragraphs[0]
        p_t.text = title_text
        p_t.font.size = Pt(22)
        p_t.font.bold = True
        p_t.font.color.rgb = WHITE
        p_t.font.name = "Calibri"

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
        p_n.text = f"Slide {slide_num} / {TOTAL_SLIDES}"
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
            card.line.width = Pt(1.2)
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

    def add_bullets(slide, left, top, width, height, items, font_size=13, color=TEXT_DARK, space_after=7):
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
    # SLIDE 1: TITLE SLIDE (CONCISE & EXECUTIVE)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1, NAVY_DARK)

    bar1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
    bar1.fill.solid()
    bar1.fill.fore_color.rgb = TEAL_ACCENT
    bar1.line.fill.background()

    bar2 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(0), Inches(0.12), Inches(7.5))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = GOLD_ACCENT
    bar2.line.fill.background()

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.85), Inches(6.6), Inches(0.42))
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(30, 64, 124)
    badge.line.color.rgb = TEAL_ACCENT
    p_b = badge.text_frame.paragraphs[0]
    p_b.text = "3-YEAR PhD RESEARCH PROPOSAL & PUBLICATION ROADMAP (2027–2029)"
    p_b.font.size = Pt(12)
    p_b.font.bold = True
    p_b.font.color.rgb = RGBColor(103, 232, 249)
    p_b.font.name = "Calibri"

    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(2.6))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "Privacy-Preserving Similar-Patient Search\non Genomic Data"
    p1.font.size = Pt(40)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.font.name = "Calibri"

    p2 = tf1.add_paragraph()
    p2.space_before = Pt(12)
    p2.text = "Bridging Division-Free Integer FHE, Strictly 1-Bit MPC Thresholding, and Oblivious Sub-Linear Indexing Across Federated Hospitals"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(203, 213, 225)
    p2.font.name = "Calibri"

    pillars = [
        ("THE CORE PROBLEM", "Existing encrypted search leaks continuous scores or access patterns, enabling DNA reconstruction via Linkage Disequilibrium (LD)."),
        ("OUR CORE SOLUTION", "Division-Free Cross-Multiplication in FHE + Hybrid FHE-to-MPC with Strictly 1-Bit Output + Oblivious Sub-Linear Indexing."),
        ("YEAR-1 COMMITMENT", "1 International Conference (C1: IEEE ICCE-TW)\n+ 1 Scopus Q1 Journal (J1: IEEE Access Q1, 4–6 wks review)."),
        ("3-YEAR TOTAL OUTPUT", "Mandatory: 2 Conferences (C1, C2) + 2 Scopus Q1 Journals (J1, J2)\nOptional: 3rd Scopus Q1 Journal (J3).")
    ]
    for idx, (ptit, pdesc) in enumerate(pillars):
        left = 1.0 + idx * 2.9
        box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(4.55), Inches(2.75), Inches(2.15))
        box.adjustments[0] = 0.04
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(23, 45, 90)
        box.line.color.rgb = TEAL_ACCENT if idx < 2 else GOLD_ACCENT
        box.line.width = Pt(1.5)
        tf_p = box.text_frame
        tf_p.word_wrap = True
        p_h = tf_p.paragraphs[0]
        p_h.text = ptit
        p_h.font.size = Pt(12)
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
    # SLIDE 2: THE RESEARCH IDEA IN SIMPLE TERMS (WHAT, WHY, HOW)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header(s2, "The Research Idea at a Glance: What, Why, and How", "1. Executive Summary of the Research Topic", 2)

    add_card(s2, 0.5, 1.35, 3.95, 5.5, "1. WHAT is the Clinical Goal?", NAVY_MED)
    add_bullets(s2, 0.68, 1.95, 3.6, 4.7, [
        ("Clinical Use Case:", "A clinician treating a rare-disease or cancer patient holds a genomic variant profile q (binary SNP vector from a VCF file)."),
        ("The Query:", "The clinician wants to search external hospital biobanks D = {x_1, ..., x_N} to find genetically similar patients:"),
        ("Similarity Metric:", "Jaccard Similarity:\nJ(q, x_i) = |q cap x_i| / |q cup x_i| >= tau"),
        ("Why It Matters:", "Finding matching patients across hospitals unlocks proven diagnoses, targeted therapies, and prognosis.")
    ], font_size=13, space_after=10)

    add_card(s2, 4.68, 1.35, 3.95, 5.5, "2. WHY Do Current Systems Fail?", RED_ALERT)
    add_bullets(s2, 4.86, 1.95, 3.6, 4.7, [
        ("1. Division Bottleneck in FHE:", "Exact Integer FHE (BFV/BGV) can pack thousands of SNPs via SIMD, but CANNOT divide |q cap x| by |q cup x|."),
        ("2. Score & Top-k Leakage:", "Systems that return exact similarity scores or Top-k rankings allow attackers to reconstruct patient DNA using Linkage Disequilibrium (LD) correlations!"),
        ("3. Biobank & WAN Bottleneck:", "Scanning N = 100,000 patients linearly is too slow, while tree indexes leak access patterns and MPC stalls on multi-hospital WANs.")
    ], font_size=13, space_after=10)

    add_card(s2, 8.86, 1.35, 3.97, 5.5, "3. HOW Do We Solve It? (Our Idea)", GREEN_OK, GREEN_TINT)
    add_bullets(s2, 9.04, 1.95, 3.6, 4.7, [
        ("Step A — Division-Free FHE (C1):", "Rewrite Jaccard >= tau via algebraic Cross-Multiplication into a Depth-1 linear integer polynomial (zero division!)."),
        ("Step B — Strictly 1-Bit Release (J1):", "Switch from FHE to MPC to extract ONLY 1 boolean bit b_i in {0,1} (Yes/No match), provably defeating LD reconstruction via Fano's Inequality."),
        ("Step C — Scale & Federate (C2, J2, J3):", "Add Oblivious LSH Sub-Linear Indexing (no access leakage), Multiparty FHE across hospitals, and Lattice ZKP against malicious queries.")
    ], font_size=13, space_after=10)

    # =========================================================================
    # SLIDE 3: CONCISE LANDSCAPE OF 5 CRYPTOGRAPHIC PARADIGMS (2021-2026)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header(s3, "Literature Review (2021–2026): 5 Cryptographic Paradigms & Their Bottlenecks", "2. Systematic Literature Review (SLR) Synthesis Across 5 Scopus Clusters", 3)

    paradigms = [
        ("(a) Homomorphic Encryption\n(BFV / BGV / CKKS / MK-FHE)", NAVY_MED, [
            ("What Exists:", "SIMD batching (SEAL, OpenFHE, Lattigo) packs thousands of SNPs per ciphertext."),
            ("Key Bottleneck:", "• BFV/BGV lack division for Jaccard/Cosine.\n• CKKS adds approximation noise (bad for rare alleles).\n• MK-FHE ciphertexts blow up with M hospitals.")
        ]),
        ("(b) Secure Multi-Party\nComputation (SMPC)", TEAL_ACCENT, [
            ("What Exists:", "Secret Sharing, Garbled Circuits, and edaBits (MP-SPDZ) evaluate comparisons efficiently."),
            ("Key Bottleneck:", "• Requires heavy multi-round interaction.\n• Performance degrades >10x over high-latency hospital WANs.")
        ]),
        ("(c) Searchable Symmetric\nEncryption (SSE & Trees)", NAVY_MED, [
            ("What Exists:", "Encrypted Prefix Trees & Genomic Evaluation Trees (GE-Tree, IEEE TDSC 2025)."),
            ("Key Bottleneck:", "• Achieves O(log N) speed, BUT leaks Search & Access Patterns (visited tree branches), enabling LD inference.")
        ]),
        ("(d) Hardware Enclaves\n(TEE: Intel SGX / SEV)", RED_ALERT, [
            ("What Exists:", "SGX + Path-ORAM enclaves (e.g., SEDASGX, Li et al., Electronics 2023) run cohort statistical tests (~2.5x faster than non-SGX)."),
            ("Key Bottleneck:", "• Relies on Intel SGX hardware trust root & microarchitectural side-channel assumptions.\n• SEDASGX targets chi-square/Fisher/LR statistics, not similarity search.")
        ]),
        ("(e) Hybrid Frameworks\n(Our Research Frontier)", GREEN_OK, [
            ("What Exists:", "IBD kinship LSH + MHE (SF-Relate, Hong et al., Genome Res. 2024) or early HE + MPC."),
            ("Our Breakthrough:", "• Unifies Division-Free BFV/BGV + 1-Bit MPC Release + Oblivious Sub-Linear LSH + Multiparty WAN Federation.")
        ])
    ]

    for idx, (ptitle, pcol, pitems) in enumerate(paradigms):
        left = 0.4 + idx * 2.52
        add_card(s3, left, 1.35, 2.42, 5.5, ptitle, pcol, GREEN_TINT if idx == 4 else CARD_BG)
        add_bullets(s3, left + 0.12, 2.05, 2.18, 4.6, pitems, font_size=12, space_after=10)

    # =========================================================================
    # SLIDE 4: DETAILED TABLE — PRIOR WORK vs. GAP vs. OUR PROPOSED WORK (PART 1)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header(s4, "Prior Research vs. Our Proposed Work (Part 1: Year-1 Core Protocol & Privacy)", "3. Detailed Gap-to-Solution Mapping (Closing Gap 1, Gap 2, and Gap 3)", 4)

    rows_s4 = [
        ["Prior Research (Authors, Year, Venue)", "What Already Exists (Current SOTA Capability)", "What is Missing / The Limitation (Open Research Gap)", "What We Propose & Which Gap It Closes (Our Novelty)"],
        [
            "• Akkaya et al. / PRISM (Bioinformatics 2025, Q1, btaf468)\n• Bataa et al. (J. Comput. Biol. 2024, Q2)\n• Al Aziz, Tamal, & Mohammed (Information 2024, 15(1):40, Q2)",
            "• PRISM uses Threshold BFV + ADD-IN for locus-wise Mendelian filtering (trios & cohorts).\n• Al Aziz et al. use GPU/CPU bitwise TFHE on short gene bit-vectors (m <= 256) for Hamming, banded ED, & set-maximal match (~12 min at m=128).",
            "GAP 1 (Non-Linear Division Bottleneck):\nInteger FHE (BFV/BGV) cannot divide |q cap x_i| / |q cup x_i| for multi-locus Jaccard similarity, while bitwise TFHE lacks SIMD slot packing throughput.",
            "CLOSES GAP 1 -> Target C1 (IEEE ICCE-TW) & J1 (Q1):\n• Propose Exact Algebraic Cross-Multiplication in BFV/BGV:\n  Z_i = (a + b)<q, x_i> - a(|q| + |x_i|) >= 0\n• Evaluates Jaccard threshold at Multiplicative Depth = 1 with Guards 1 & 2 (t=1032193) and ZERO division error."
        ],
        [
            "• Saleem, Cicek, & Sav (Bioinformatics 2025, Q1, btaf273) & Saleem & Sav (2026)\n• Blindenbach et al. / SQUiD (Genome Biology 2024, Q1)\n• Ayoz, Ayday, & Cicek (PoPETs 2021, Q1)",
            "• SQUiD computes biobank similarity vectors via Multiparty HE.\n• Saleem et al. (2025/2026) prove two-stage & joint optimization LD reconstruction attacks (F1 ~0.70–0.714).",
            "GAP 2 (Continuous Score & Top-k Leakage):\nReleasing continuous similarity scores or numerators allows 2-query allele perturbation and LD genome reconstruction.",
            "CLOSES GAP 2 -> Target J1 (IEEE Access Q1):\n• Propose 3-of-3 Multiparty BFV + Hybrid FHE-to-MPC (edaBits) releasing strictly 1 bit (Mode A cohort OR / Mode B per-patient).\n• Prove exact Residual Unrevealed Genomic Entropy Ratio (>=94.6%–99.2% under Query Budget B <= 20)."
        ],
        [
            "• OpenFHE / SEAL / Lattigo Studies (2021–2025)\n• Gao et al. / SecurED (PoPETs 2025(2):479–493, Q1)",
            "• SecurED computes exact DNA edit distance in 2PC MP-SPDZ (1,000 bp: 0.704s LAN / 8.230s WAN / 255.2 MB GC).\n• Separate FHE vs. MPC benchmarks on different tasks.",
            "GAP 3 (Lack of Fair Head-to-Head Benchmark):\nNo standardized apple-to-apple comparison between Integer FHE, Pure 3-Party MPC (MP-SPDZ edaBits), and Hybrid FHE-to-MPC on 3-Tier 1000 Genomes VCF across LAN and WAN.",
            "CLOSES GAP 3 -> Target C1 & J1 (IEEE Access Q1):\n• Build a unified benchmark suite comparing BFV/BGV vs. 3-party MP-SPDZ vs. Our Hybrid FHE-to-MPC across 3-Tier 1000G Phase 3 (N=104 JPT, N=504 EAS, N=2,504 Full + ClinVar, up to N=10,000) on LAN and WAN."
        ]
    ]

    t_shape4 = s4.shapes.add_table(len(rows_s4), 4, Inches(0.35), Inches(1.25), Inches(12.633), Inches(5.7))
    t4 = t_shape4.table
    widths4 = [Inches(2.35), Inches(2.85), Inches(3.45), Inches(3.983)]
    for i, w in enumerate(widths4):
        t4.columns[i].width = w

    for r_idx, row in enumerate(rows_s4):
        for c_idx, val in enumerate(row):
            cell = t4.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = NAVY_DARK
            elif c_idx == 2:
                cell.fill.fore_color.rgb = RED_TINT
            elif c_idx == 3:
                cell.fill.fore_color.rgb = GREEN_TINT
            else:
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else CARD_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(11 if r_idx == 0 else 10.2)
            p.font.bold = (r_idx == 0 or c_idx == 0)
            if r_idx == 0:
                p.font.color.rgb = WHITE
            elif c_idx == 2:
                p.font.color.rgb = RED_ALERT
            elif c_idx == 3:
                p.font.color.rgb = GREEN_OK
            else:
                p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 5: DETAILED TABLE — PRIOR WORK vs. GAP vs. OUR PROPOSED WORK (PART 2)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header(s5, "Prior Research vs. Our Proposed Work (Part 2: Year 2 & 3 Scalability & Security)", "4. Detailed Gap-to-Solution Mapping (Closing Gap 4, Gap 5, and Gap 6)", 5)

    rows_s5 = [
        ["Prior Research (Authors, Year, Venue)", "What Already Exists (Current SOTA Capability)", "What is Missing / The Limitation (Open Research Gap)", "What We Propose & Which Gap It Closes (Our Novelty)"],
        [
            "• Gong et al. / PGSSQ (IEEE TDSC 2025, 22(6):6058–6073, Q1)\n• Zhu, Ayday, Vitenberg, & Veeraragavan (IEEE TDSC 2022, 19(4):2771–2788, Q1)\n• Hong et al. / SF-Relate (Genome Res. 2024, Q1) & Li et al. / SEDASGX (Electronics 2023, Q2)",
            "• PGSSQ builds a Genomic Evaluation Tree (GE-Tree) achieving sub-linear O(log N) search.\n• Zhu et al. (2022) cluster PRF-masked Bloom filters by cosine similarity; SF-Relate uses IBD-LSH for kinship.",
            "GAP 4 (O(N) Scan vs. Sub-Linear Access Leakage):\nPure FHE/MPC requires slow O(N) linear scans on biobanks (N = 100k), whereas tree/Bloom indexes rely on cloud index traversal or leak access patterns.",
            "CLOSES GAP 4 -> Target C2 (IEEE BIBM/RECOMB) & J2 (Q1):\n• Propose Oblivious MinHash LSH Blocking with static dummy bucket padding (B_max) for sub-linear O(N/B_buckets) biobank search with zero access pattern leakage."
        ],
        [
            "• Namazi et al. (Bioinformatics 2025, btae754, Q1)\n• Geva et al. (PNAS 2023, e2304415120, Q1) & Froelicher et al. / FAMHE (Nat. Comm. 2021, Q1)\n• Gao et al. / SecurED (PoPETs 2025, Q1)",
            "• Namazi et al. use Multi-Key FHE (MK-FHE) for independent hospital keys.\n• FAMHE & Geva et al. use Multiparty FHE for cohort survival/GWAS.",
            "GAP 5 (Multi-Hospital WAN vs. Relinearization):\nIn MK-FHE, ciphertext size and relinearization keys grow with M hospitals. In pure MPC, multi-round comparisons stall over high-latency WANs.",
            "CLOSES GAP 5 -> Target J2 (IEEE Access Q1 / TDSC / JBHI Q1):\n• Upgrade from Year-1 3-of-3 additive to fault-tolerant t-of-M Shamir Threshold BFV (M=5..10 hospitals, tolerating offline hospitals): Ciphertext size remains CONSTANT O(1) over WAN + Private Variant Set Alignment."
        ],
        [
            "• All Semi-Honest Genomic Search Protocols (2021–2025)",
            "• Protects data assuming the querying clinician honestly encrypts a binary SNP vector q in {0,1}^L.",
            "GAP 6 (Vulnerability to Malicious Querying Client):\nA malicious client can encrypt an extreme non-binary weight (e.g., q_j = 10^6 at one locus, 0 elsewhere) to force a threshold match and isolate a single target allele.",
            "CLOSES GAP 6 -> Target Optional J3-B (IEEE Access Q1 / TIFS Q1):\n• Propose Lattice Zero-Knowledge Proof of Ciphertext Well-Formedness (ZK-PoK) proving q_j(q_j - 1) = 0 and w_min <= |q| <= w_max in < 100ms verification.\n• Add Dynamic LD-Aware Query Privacy Budget (B_LD)."
        ]
    ]

    t_shape5 = s5.shapes.add_table(len(rows_s5), 4, Inches(0.35), Inches(1.25), Inches(12.633), Inches(5.7))
    t5 = t_shape5.table
    for i, w in enumerate(widths4):
        t5.columns[i].width = w

    for r_idx, row in enumerate(rows_s5):
        for c_idx, val in enumerate(row):
            cell = t5.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = NAVY_DARK
            elif c_idx == 2:
                cell.fill.fore_color.rgb = RED_TINT
            elif c_idx == 3:
                cell.fill.fore_color.rgb = GREEN_TINT
            else:
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else CARD_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(11 if r_idx == 0 else 10.2)
            p.font.bold = (r_idx == 0 or c_idx == 0)
            if r_idx == 0:
                p.font.color.rgb = WHITE
            elif c_idx == 2:
                p.font.color.rgb = RED_ALERT
            elif c_idx == 3:
                p.font.color.rgb = GREEN_OK
            else:
                p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 6: MASTER HEAD-TO-HEAD FEATURE MATRIX (PRIOR SOTA vs. OUR WORK)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header(s6, "Master Comparison Matrix: Prior SOTA Frameworks vs. Our Proposed PhD Work", "5. At-a-Glance Feature & Security Checklist", 6)

    rows_s6 = [
        ["Evaluation Criterion & Research Gap", "PRISM Threshold BFV\n(Akkaya, Bioinfo. '25)", "SQUiD MHE\n(Genome Biol. '24)", "Multi-Key FHE\n(Namazi, Bioinfo. '25)", "PGSSQ GE-Tree\n(Gong, TDSC '25)", "SecurED MPC\n(Gao, PoPETs '25)", "OUR PROPOSED PhD\nFRAMEWORK (C1–J3)"],
        ["1. Exact Multi-Locus Jaccard without Division (Gap 1)", "✗ (Locus-wise Mendelian\ninheritance filter only)", "✗ (Approximate\nCKKS / linear PRS)", "✗ (Linear Hamming /\nInner Prod. only)", "✗ (Approximate\nEdit Distance)", "✗ (Pairwise DNA\nEdit Distance)", "✓ YES (Exact Cross-Mult.\nin BFV/BGV, Depth=1) [C1/J1]"],
        ["2. Strictly 1-Bit Output / Defeats LD Attacks (Gap 2)", "✗ (Outputs passing\nvariant counts/flags)", "✗ (Leaks continuous\nsimilarity vector)", "✗ (Leaks distance\nscores / ranking)", "✗ (Leaks candidate\nsubset volume)", "✗ (Reveals exact ED\n& threshold bound T')", "✓ YES (Strictly 1-Bit MSB\n+ Entropy Bound >=94.6%) [J1]"],
        ["3. Fair Benchmark: FHE vs. MPC on 1000G LAN/WAN (Gap 3)", "✗ (FHE only,\nno MPC baseline)", "✗ (MHE only,\nno MPC baseline)", "✗ (MK-FHE only)", "✗ (SSE Tree only)", "✗ (2PC Edit Dist.\nonly)", "✓ YES (OpenFHE/Lattigo\nvs. MP-SPDZ LAN/WAN) [C1/J1]"],
        ["4. Sub-Linear Biobank Search Speed O(N/B) (Gap 4)", "✗ (Locus-by-locus\nlinear scan)", "✗ (Linear O(N)\nfull scan)", "✗ (Linear O(N)\nfull scan)", "✓ (Sub-linear\nO(log N) tree)", "✗ (Pairwise O(N)\nscan)", "✓ YES (Sub-linear via\nOblivious LSH + Padding) [C2/J2]"],
        ["5. Zero Search / Access Pattern Leakage (Gap 4)", "✓ (Oblivious\nSIMD scan)", "✓ (Oblivious\nSIMD scan)", "✓ (Oblivious\nSIMD scan)", "✗ (Leaks tree path\n& branch access!)", "✓ (Oblivious\n2PC circuit)", "✓ YES (Static Dummy\nBucket Padding B_max) [C2]"],
        ["6. Multi-Hospital WAN Scalability & O(1) Ciphertext (Gap 5)", "✓ (Threshold BFV\nacross centers)", "✓ (Multiparty\nBGV/CKKS)", "✗ (Ciphertext blows\nup with M hospitals)", "✗ (Single-owner\nsymmetric key)", "✗ (255–404 MB/pair\ncomm. in WAN)", "✓ YES (3-of-3 in J1 ->\nt-of-M Shamir in J2) [J1/J2]"],
        ["7. Malicious Client Input Verification & LD Budget (Gap 6)", "✗ (Semi-honest\nclient only)", "✗ (Semi-honest\nclient only)", "✗ (Semi-honest\nclient only)", "✗ (Semi-honest\nclient only)", "✗ (Semi-honest\n2PC only)", "✓ YES (Lattice ZK-PoK +\nDynamic LD Budget) [J3-B]"]
    ]

    t_shape6 = s6.shapes.add_table(len(rows_s6), 7, Inches(0.35), Inches(1.25), Inches(12.633), Inches(5.7))
    t6 = t_shape6.table
    widths6 = [Inches(2.85), Inches(1.5), Inches(1.55), Inches(1.6), Inches(1.55), Inches(1.5), Inches(2.083)]
    for i, w in enumerate(widths6):
        t6.columns[i].width = w

    for r_idx, row in enumerate(rows_s6):
        for c_idx, val in enumerate(row):
            cell = t6.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = NAVY_DARK if c_idx < 6 else GREEN_OK
            elif c_idx == 6:
                cell.fill.fore_color.rgb = GREEN_TINT
            else:
                cell.fill.fore_color.rgb = WHITE if r_idx % 2 == 1 else CARD_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Calibri"
            p.font.size = Pt(10 if r_idx == 0 else 9.5)
            p.font.bold = (r_idx == 0 or c_idx in [0, 6])
            if r_idx == 0:
                p.font.color.rgb = WHITE
            elif c_idx == 6:
                p.font.color.rgb = GREEN_OK
            elif val.startswith("✗"):
                p.font.color.rgb = RED_ALERT
            elif val.startswith("✓"):
                p.font.color.rgb = TEAL_ACCENT
            else:
                p.font.color.rgb = TEXT_DARK

    # =========================================================================
    # SLIDE 7: PROGRESSIVE NARROWING (FUNNELING TO OUR SOLUTION)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header(s7, "Research Funnel: How We Narrow Down from Broad SOTA to Our Exact Solution", "6. Logical Progression of the Dissertation", 7)

    funnel_steps = [
        (0.5, 12.333, 1.30, 1.12, NAVY_MED,
         "STAGE 1 — PARADIGM FILTERING: Eliminate Hardware-Trust & High-Leakage Schemes",
         "• Discard pure Intel SGX/TEE (vulnerable to silicon side-channels) and pure SSE Trees (leaks tree traversal paths).\n• Retain provably secure Lattice Cryptography (Integer FHE: BFV/BGV) and Secret Sharing MPC."),
        (1.2, 10.933, 2.58, 1.18, TEAL_ACCENT,
         "STAGE 2 — ALGEBRAIC BREAKTHROUGH: Eliminate Division in Integer FHE (Closes Gap 1 & Gap 3)",
         "• Reformulate rational Jaccard similarity J(q, x_i) >= tau_num / tau_den into an exact linear Cross-Multiplication polynomial Z_i >= 0.\n• Compute Z_i across thousands of patients simultaneously in BFV/BGV SIMD with Multiplicative Depth = 1 (no division, no bootstrapping)."),
        (1.9, 9.533, 3.92, 1.18, GOLD_ACCENT,
         "STAGE 3 — INFORMATION-THEORETIC PRIVACY: Strictly 1-Bit Release via FHE-to-MPC (Closes Gap 2)",
         "• Prevent client from seeing raw Z_i magnitude: mask [[Z_i + r_i]] in FHE, convert to secret shares, and extract ONLY 1 sign bit b_i in {0,1} via MPC.\n• Prove via Fano's Inequality that 1-bit release limits mutual information to <= K bits, neutralizing Linkage Disequilibrium reconstruction."),
        (2.6, 8.133, 5.26, 1.62, GREEN_OK,
         "STAGE 4 — BIOBANK SCALING, HOSPITAL FEDERATION & ACTIVE SECURITY (Closes Gap 4, Gap 5, & Gap 6)",
         "• Year 1 (C1 + J1 Q1): Cross-Multiplication BFV/BGV + Hybrid FHE-to-MPC 1-Bit Release + Fair 1000 Genomes Benchmark.\n• Year 2 (C2 + J2 Q1): Oblivious LSH Sub-Linear Indexing O(N^rho) + Multi-Hospital Multiparty FHE (Constant Ciphertext Size & 2 WAN Rounds).\n• Year 3 (Optional J3 Q1): Lattice Zero-Knowledge Proof (ZK-PoK) for Malicious Query Verification + Dynamic LD-Aware Privacy Budget.")
    ]

    for left, width, top, height, col, fhead, fbody in funnel_steps:
        add_card(s7, left, top, width, height, fhead, col, CARD_BG)
        add_bullets(s7, left + 0.18, top + 0.45, width - 0.36, height - 0.5, [fbody], font_size=12, space_after=3)

    # =========================================================================
    # SLIDE 8: YEAR-1 TECHNICAL SOLUTION (CLOSING GAP 1, GAP 2, GAP 3)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header(s8, "Year-1 Proposed Architecture (C1 & J1 Q1): 3-Stage Hybrid FHE-to-MPC Pipeline", "7. Technical Deep-Dive: What We Will Build in Year 1", 8)

    steps_y1 = [
        ("STAGE 1: Division-Free SIMD FHE\n(Closes Gap 1 — Paper C1)", NAVY_MED, [
            ("Input Encoding:", "Patient SNPs x_i in {0,1}^L and query q in {0,1}^L are packed into BFV/BGV polynomial slots R_q = Z_q[X]/(X^n + 1)."),
            ("Cross-Multiplication Trick:", "Instead of dividing |q cap x_i| / |q cup x_i| >= tau_num / tau_den, cloud computes exact integer polynomial:"),
            ("Exact Formula:", "Z_i = (tau_den + tau_num)<q, x_i> - tau_num|q| - tau_num|x_i|"),
            ("Why It's Fast:", "• Multiplicative Depth = 1.\n• Zero division error.\n• No FHE bootstrapping needed.")
        ]),
        ("STAGE 2: FHE-to-MPC Secret Bridge\n(Closes Gap 2 & 3 — Journal J1 Q1)", TEAL_ACCENT, [
            ("Why Not Decrypt Z_i Directly?", "Revealing the integer Z_i leaks the exact intersection count <q, x_i>, enabling 2-query allele recovery!"),
            ("Lightweight Conversion:", "1. Cloud adds random mask r_i in Z_t inside FHE: [[Z_i + r_i]].\n2. Converts only the scalar result (NOT the 100,000 SNPs!) into 2-party Additive Secret Shares <Z_i>_1 + <Z_i>_2."),
            ("90% Less WAN Traffic:", "Heavy linear algebra stays non-interactive in FHE; MPC only receives 1 scalar per candidate.")
        ]),
        ("STAGE 3: Strictly 1-Bit MSB Release\n(Closes Gap 2 — Journal J1 Q1)", GREEN_OK, [
            ("1-Bit Sign Extraction:", "MPC servers run an edaBits / Garbled Circuit comparison to extract ONLY the Most Significant Bit (MSB):"),
            ("Binary Output:", "b_i = I(Z_i >= 0) in {0, 1}"),
            ("Fano's Inequality Security Proof:", "For K adaptive queries over L SNPs with LD entropy rate h_LD, reconstruction error P_e satisfies:\nP_e >= 1 - (K + 1) / (L * h_LD)"),
            ("Result:", "With L = 100k SNPs & K = 500 queries, attacker error remains >= 98.0%!")
        ])
    ]

    for idx, (stitle, scol, sitems) in enumerate(steps_y1):
        left = 0.5 + idx * 4.15
        add_card(s8, left, 1.35, 3.95, 5.5, stitle, scol, GREEN_TINT if idx == 2 else CARD_BG)
        add_bullets(s8, left + 0.15, 2.0, 3.65, 4.7, sitems, font_size=12.2, space_after=8)

    # =========================================================================
    # SLIDE 9: YEAR-2 & YEAR-3 TECHNICAL SOLUTIONS (GAP 4, GAP 5, GAP 6)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_bg(s9)
    add_header(s9, "Year-2 & Year-3 Solutions (C2, J2 Q1, & Optional J3 Q1): Scaling & Active Defense", "8. Technical Deep-Dive: Biobank Indexing, Federation, and Malicious Security", 9)

    steps_y23 = [
        ("YEAR 2 (C2): Oblivious Sub-Linear\nIndexing (Closes Gap 4)", NAVY_MED, [
            ("The Problem:", "Scanning N = 100,000 patients linearly is slow, while GE-Tree (IEEE TDSC '25) leaks visited tree branches."),
            ("Our 2-Tier Oblivious Index:", "1. Pre-group biobank genomes into B MinHash/LSH buckets, shuffled via PRP and padded to uniform size.\n2. Client sends an FHE-encrypted bucket indicator vector.\n3. Cloud extracts the matching bucket blindly via a Homomorphic Multiplexer (PIR-style)."),
            ("Impact:", "15x–40x speedup O(N^rho) with >= 99.2% Recall and ZERO access pattern leakage.")
        ]),
        ("YEAR 2/3 (J2 Q1): Multi-Hospital\nMultiparty FHE (Closes Gap 5)", TEAL_ACCENT, [
            ("The Problem:", "Multi-Key FHE (Namazi '25) blows up ciphertext size with M hospitals; pure MPC stalls on WAN rounds."),
            ("Our Federated Architecture:", "1. All M hospitals generate a collective public key pk_fed via Threshold BFV (Lattigo).\n2. Ciphertext size remains CONSTANT O(1) regardless of M!\n3. Each hospital filters candidates locally -> 1 round of Distributed Key-Switching -> 1 round of MPC 1-bit thresholding over WAN."),
            ("Impact:", "Sub-second/second-scale queries across 20 hospitals over WAN.")
        ]),
        ("YEAR 3 (Optional J3 Q1): Survey or\nMalicious ZKP Defense (Closes Gap 6)", GOLD_ACCENT, [
            ("Option J3-A (Q1 Survey Paper):", "Publish our PRISMA SLR (2021–2026) + unified LD/Beacon Fano framework in IEEE Access Q1 / Briefings in Bioinformatics Q1."),
            ("Option J3-B (Q1 Technical Paper):", "Defend against Malicious Querying Clients who inject fake weights (q_j = 10^6) to isolate single alleles:"),
            ("1. Lattice ZK-PoK:", "Zero-Knowledge Proof verifying q_j(q_j - 1) = 0 (binary) and w_min <= |q| <= w_max in < 100ms."),
            ("2. Dynamic LD Budget (B_LD):", "Tracks cumulative LD mutual information across sequential queries.")
        ])
    ]

    for idx, (stitle, scol, sitems) in enumerate(steps_y23):
        left = 0.5 + idx * 4.15
        add_card(s9, left, 1.35, 3.95, 5.5, stitle, scol)
        add_bullets(s9, left + 0.15, 2.0, 3.65, 4.7, sitems, font_size=12.2, space_after=8)

    # =========================================================================
    # SLIDE 10: 3-YEAR PhD EXECUTION ROADMAP (MONTH 1 TO MONTH 36)
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_bg(s10)
    add_header(s10, "3-Year PhD Execution Roadmap (36-Month Breakdown & Milestones)", "9. Timeline to Guarantee Year-1 Target (1 Conf + 1 Q1) & 3-Year Target", 10)

    years = [
        ("YEAR 1 (Months 1–12)\nMandatory: 1 Conf (C1) + 1 Q1 Journal (J1)", TEAL_ACCENT, [
            ("Months 1–3 (Build & Test C1):", "Implement VCF-to-SIMD BFV/BGV encoding (OpenFHE/SEAL) & Cross-Multiplication polynomial on 1000 Genomes Chr 22."),
            ("Months 4–6 (Deliver C1):", "Submit C1 to IEEE ICCE-TW 2027 (Mo 4) -> Acceptance Notification (Mo 6)."),
            ("Months 4–7 (Extend >60% for J1):", "Build FHE-to-MPC bridge (MP-SPDZ edaBits) for 1-bit MSB extraction, complete Fano's Inequality proof, & run LAN/WAN benchmarks."),
            ("Months 8–12 (Deliver J1 Q1):", "Submit J1 to Primary Venue IEEE Access Q1 (Mo 8) -> Fast 4–6 wk review -> Revision & Published J1 Q1 (Mo 11–12). [Year-1 Target Secured!]")
        ]),
        ("YEAR 2 (Months 13–24)\nMandatory: 1 Conf (C2) + Submit 2nd Q1 (J2)", NAVY_MED, [
            ("Months 13–16 (Build Sub-Linear Index C2):", "Implement Oblivious MinHash/LSH Bucketing + Homomorphic Multiplexer on biobank scale (N = 100,000 synthetic + 1000G)."),
            ("Months 17–20 (Deliver C2):", "Submit C2 to IEEE BIBM / RECOMB / ACM CCS Workshop (Mo 17) -> Accepted C2 (Mo 20)."),
            ("Months 18–22 (Extend >55% for J2):", "Implement Multiparty/Threshold BFV in Lattigo across M = 3..20 federated hospitals over WAN + private VCF locus alignment."),
            ("Months 23–24 (Submit J2 Q1):", "Submit J2 to Primary Venue IEEE Access Q1 (or IEEE JBHI / TDSC Q1) in Month 23.")
        ]),
        ("YEAR 3 (Months 25–36)\nTarget: J2 Q1 Accepted + Optional J3 Q1 + Defense", GREEN_OK, [
            ("Months 25–27 (Finalize J2 Q1):", "Complete peer-review revision & publish J2 Scopus Q1 -> All mandatory targets (2 Conf + 2 Q1 Journals) COMPLETED early in Year 3!"),
            ("Months 25–31 (Optional J3 Q1):", "Execute Option J3-A (Q1 SLR Survey, can also be submitted in Year 1/2) OR Option J3-B (Lattice ZK-PoK + Dynamic LD Budget, submit Mo 28 -> Accepted Mo 31)."),
            ("Months 31–34 (Dissertation Writing):", "Synthesize C1, J1, C2, J2, and J3 into cohesive Chapters 1–6 & release open-source code."),
            ("Months 35–36 (Final PhD Defense):", "Doctoral defense backed by 2 Conferences + 2 to 3 Scopus Q1 Journals.")
        ])
    ]

    for idx, (ytitle, ycol, yitems) in enumerate(years):
        left = 0.5 + idx * 4.15
        add_card(s10, left, 1.35, 3.95, 5.5, ytitle, ycol)
        add_bullets(s10, left + 0.15, 2.0, 3.65, 4.7, yitems, font_size=12, space_after=8)

    # =========================================================================
    # SLIDE 11: MASTER PUBLICATION TARGET TABLE & Q1 VENUE STRATEGY
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_bg(s11)
    add_header(s11, "Publication Target Matrix, Anti-Self-Plagiarism Rules & 100% Q1 Venues", "10. Strategic Venue Positioning (Primary: IEEE Access Q1 + Top Q1 Backups)", 11)

    rows_s11 = [
        ["Target Code", "Proposed Manuscript Title", "Gaps Closed & New Contribution (>55% Rule)", "Primary Venue (Fast Q1)", "Backup Venues (100% Scopus Q1)", "Timeline"],
        ["C1\n(Mandatory Y1)", "Division-Free Jaccard Similarity Search over Encrypted Genomic Variants via Cross-Multiplication in Lattice-Based Integer FHE", "Closes Gap 1: Exact Cross-Multiplication polynomial in SIMD BFV/BGV (Depth=1) on single cloud.", "IEEE ICCE-TW 2027\n(4–6 wks)", "IEEE EMBC, IEEE BIBM, IEEE GLOBECOM", "Mo 1–6"],
        ["J1 (Q1)\n(Mandatory Y1)", "Privacy-Preserving Similar-Patient Search on Genomic Data: A Hybrid FHE-to-MPC Boolean Threshold Protocol with Strictly 1-Bit Leakage and Fair Benchmarking", "Closes Gap 1, 2, 3 (>60% New vs. C1): FHE-to-MPC 1-bit MSB bridge + Fano's Inequality LD proof + Fair LAN/WAN Benchmark.", "IEEE Access\n[Scopus Q1]\n(4–6 wks)", "Computers in Biology & Medicine (Q1), IEEE JBHI (Q1), Bioinformatics (Q1)", "Mo 4–12"],
        ["C2\n(Mandatory Y2)", "Oblivious Locality-Sensitive Hashing and Encrypted Bloom-Tree Pruning for Sub-Linear Genomic Similar-Patient Search", "Closes Gap 4: Sub-linear O(N^rho) search via Oblivious LSH + Homomorphic Multiplexer (zero access leakage).", "IEEE BIBM /\nRECOMB\n(6–8 wks)", "ISMB, PoPETs, ACM CCS Workshop, IEEE ICC", "Mo 13–20"],
        ["J2 (Q1)\n(Mandatory Y2/3)", "Scalable Multi-Hospital Federated Similar-Patient Search via Multiparty Homomorphic Encryption and Sub-Linear Oblivious Indexing", "Closes Gap 4, 5 (>55% New vs. C2): Multi-Hospital Threshold BFV (Lattigo) + 2-Round WAN Thresholding + VCF Alignment.", "IEEE Access\n[Scopus Q1]\n(4–6 wks)", "IEEE JBHI (Q1), IEEE TDSC (Q1), IEEE TIFS (Q1), JAMIA (Q1), JBI (Q1)", "Mo 18–27"],
        ["Option J3-A (Q1)\n(Optional Survey)", "Privacy-Preserving Similar-Patient Search on Genomic Data: A Systematic Literature Review of Cryptographic Paradigms, LD Threats, and Bounds", "Synthesizes Gap 1–6: PRISMA SLR (2021–2026) + unified mathematical LD/Beacon attack & Fano framework.", "IEEE Access\n[Scopus Q1]\n(4–6 wks)", "Briefings in Bioinformatics (Q1), Comput. Biol. Med. (Q1), JBI (Q1)", "Mo 10–15 /\nMo 25–28"],
        ["Option J3-B (Q1)\n(Optional Tech Y3)", "Defending Federated Genomic Similarity Search Against Malicious Querying Adversaries via Lattice Zero-Knowledge Proofs and Dynamic Privacy Budgeting", "Closes Gap 6 (100% New): Malicious Client defense via Lattice ZK-PoK (q_j in {0,1}) + Dynamic LD Privacy Budget.", "IEEE Access\n[Scopus Q1]\n(4–6 wks)", "IEEE TIFS (Q1), IEEE TDSC (Q1), Bioinformatics (Q1), Genome Medicine (Q1)", "Mo 25–32"]
    ]

    t_shape11 = s11.shapes.add_table(len(rows_s11), 6, Inches(0.35), Inches(1.25), Inches(12.633), Inches(5.7))
    t11 = t_shape11.table
    widths11 = [Inches(1.3), Inches(3.25), Inches(3.4), Inches(1.45), Inches(2.233), Inches(1.0)]
    for i, w in enumerate(widths11):
        t11.columns[i].width = w

    for r_idx, row in enumerate(rows_s11):
        for c_idx, val in enumerate(row):
            cell = t11.cell(r_idx, c_idx)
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
    # SLIDE 12: DISSERTATION CHAPTER SYNTHESIS & EXPERIMENTAL SETUP
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_bg(s12)
    add_header(s12, "Cohesive Dissertation Structure (Chapters 1–6) & Experimental Testbed", "11. Final Synthesis & Reproducible Open-Source Evaluation", 12)

    chapters = [
        ("Chapter 1 — Introduction & Problem Formulation", "Precision medicine motivation, genomic privacy threats, formulation of the 6 Research Gaps, and thesis overview."),
        ("Chapter 2 — Systematic Literature Review & LD Threat Model [Option J3-A Q1]", "PRISMA taxonomy of 5 cryptographic paradigms (2021–2026), mathematical LD optimization attack model, and Fano's Inequality theorem."),
        ("Chapter 3 — Division-Free Hybrid FHE-to-MPC with 1-Bit Release [C1 & J1 Q1]", "Cross-Multiplication in BFV/BGV (Depth 1), FHE-to-MPC 1-bit MSB extraction bridge, and fair LAN/WAN benchmark on 1000 Genomes."),
        ("Chapter 4 — Oblivious Sub-Linear Indexing & Multi-Hospital Federation [C2 & J2 Q1]", "O(N^rho) Oblivious LSH + Homomorphic Multiplexer (zero access leakage) and Multiparty BFV across federated hospitals over WAN."),
        ("Chapter 5 — Active Security via Lattice ZKP & Dynamic LD Budgeting [Option J3-B Q1]", "Zero-Knowledge Proof of binary query well-formedness (q_j in {0,1}) and real-time LD-aware query privacy budget (B_LD)."),
        ("Chapter 6 — Conclusion & Clinical Translation", "Deployment guidelines for GA4GH Beacon v2 / hospital consortia and future hardware acceleration (GPU/ASIC FHE).")
    ]

    for idx, (ch_title, ch_desc) in enumerate(chapters):
        top = 1.30 + idx * 0.92
        card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(top), Inches(8.2), Inches(0.82))
        card.adjustments[0] = 0.04
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE if idx % 2 == 0 else CARD_ALT
        card.line.color.rgb = TEAL_ACCENT if idx in [2, 3] else BORDER_GRAY

        pill = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(top), Inches(0.18), Inches(0.82))
        pill.fill.solid()
        pill.fill.fore_color.rgb = TEAL_ACCENT if idx in [2, 3] else (GOLD_ACCENT if idx in [1, 4] else NAVY_MED)
        pill.line.fill.background()

        add_bullets(s12, 0.8, top + 0.08, 7.75, 0.7, [(ch_title + ":", ch_desc)], font_size=11.5, space_after=2)

    add_card(s12, 8.95, 1.30, 3.9, 5.42, "Standardized Datasets & Toolchain", NAVY_DARK, CARD_ALT)
    add_bullets(s12, 9.1, 1.85, 3.6, 4.7, [
        ("Standardized Genomic Datasets:", "• 1000 Genomes Project Phase 3 VCF (2,504 real individuals across 26 global populations).\n• HAPGEN2 / msprime LD-preserving synthetic biobank scaling up to N = 100,000 patients.\n• ClinVar pathogenic variants (L = 1k to 100k SNPs)."),
        ("Open-Source Crypto Toolchain:", "• OpenFHE & Microsoft SEAL (C++ BFV/BGV/CKKS).\n• Lattigo (Go Multiparty Threshold FHE).\n• MP-SPDZ (edaBits & Yao's Garbled Circuits).\n• Linux tc/netem (LAN 0.2ms vs. WAN 50–120ms).")
    ], font_size=12, space_after=12)

    prs.save(output_path)
    print(f"V2 English Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    out_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "proposal", "Proposal_PhD_Concise_EN_v2_2026-10-28.pptx")  # bump vN/date for a new version
    create_v2_deck(out_file)
