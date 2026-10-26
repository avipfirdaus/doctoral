import os
from PIL import Image, ImageDraw, ImageFont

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

def draw_pipeline_diagram(output_path):
    W, H = 2400, 1780
    img = Image.new("RGB", (W, H), (244, 247, 252))
    draw = ImageDraw.Draw(img)

    # Colors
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
    WHITE = (255, 255, 255)
    TEXT_DARK = (30, 41, 59)
    TEXT_MUTED = (100, 116, 139)

    # Top Header Banner
    draw.rectangle([0, 0, W, 135], fill=NAVY_DARK)
    draw.rectangle([0, 135, W, 145], fill=TEAL)

    f_title = get_font(38, bold=True)
    f_sub = get_font(21, bold=False)
    draw.text((50, 25), "END-TO-END PROCESS: GENOMIC DATA ENCRYPTION & HOMOMORPHIC SEARCH WITH FHE (BFV/BGV)", fill=WHITE, font=f_title)
    draw.text((50, 82), "Step-by-Step Mathematical & System Flow: From Raw DNA / VCF Variants -> SIMD Polynomial Packing -> RLWE Lattice Encryption -> 1-Bit Decision", fill=(165, 243, 252), font=f_sub)

    def draw_step_box(x1, y1, x2, y2, step_num, step_title, phase_badge, header_color, bg_color):
        draw.rounded_rectangle([x1, y1, x2, y2], radius=16, fill=bg_color, outline=header_color, width=3)
        draw.rounded_rectangle([x1, y1, x2, y1 + 56], radius=16, fill=header_color)
        draw.rectangle([x1, y1 + 36, x2, y1 + 56], fill=header_color)

        draw.ellipse([x1 + 14, y1 + 8, x1 + 54, y1 + 48], fill=WHITE)
        f_num = get_font(24, bold=True)
        draw.text((x1 + 27, y1 + 13), str(step_num), fill=header_color, font=f_num)

        f_head = get_font(22, bold=True)
        draw.text((x1 + 66, y1 + 14), step_title, fill=WHITE, font=f_head)

        f_badge = get_font(15, bold=True)
        bw = draw.textlength(phase_badge, font=f_badge) + 24
        draw.rounded_rectangle([x2 - bw - 14, y1 + 13, x2 - 14, y1 + 43], radius=10, fill=(255, 255, 255))
        draw.text((x2 - bw - 2, y1 + 18), phase_badge, fill=header_color, font=f_badge)

    def draw_arrow_down(cx, y_start, y_end, label="", color=NAVY_MED):
        draw.line([cx, y_start, cx, y_end - 14], fill=color, width=6)
        draw.polygon([(cx - 14, y_end - 18), (cx + 14, y_end - 18), (cx, y_end)], fill=color)
        if label:
            f_lbl = get_font(17, bold=True)
            lw = draw.textlength(label, font=f_lbl) + 20
            draw.rounded_rectangle([cx + 16, (y_start + y_end)//2 - 16, cx + 16 + lw, (y_start + y_end)//2 + 16], radius=8, fill=WHITE, outline=color, width=2)
            draw.text((cx + 26, (y_start + y_end)//2 - 11), label, fill=color, font=f_lbl)

    def draw_arrow_right(x_start, x_end, cy, label="", color=NAVY_MED):
        draw.line([x_start, cy, x_end - 16, cy], fill=color, width=6)
        draw.polygon([(x_end - 20, cy - 14), (x_end - 20, cy + 14), (x_end, cy)], fill=color)
        if label:
            f_lbl = get_font(16, bold=True)
            lw = draw.textlength(label, font=f_lbl)
            draw.text(((x_start + x_end - lw)//2, cy - 28), label, fill=color, font=f_lbl)

    f_body = get_font(18, bold=False)
    f_bold = get_font(18, bold=True)
    f_mono = get_mono_font(16, bold=True)
    f_mono_sm = get_mono_font(15, bold=False)

    # =========================================================================
    # ROW 1: STEP 1 (Left) -> STEP 2 (Right)
    # =========================================================================
    draw_step_box(40, 175, 1130, 485, 1, "Raw DNA Sequence -> SNP Identification (VCF File)", "CLIENT / HOSPITAL PRE-PROCESSING", NAVY_MED, WHITE)
    draw.text((65, 245), "1. Humans share 99.9% identical DNA. Only variable sites (SNPs) are extracted into a VCF file:", fill=TEXT_DARK, font=f_bold)

    draw.rounded_rectangle([65, 280, 1105, 375], radius=10, fill=BLUE_LIGHT, outline=NAVY_MED, width=2)
    draw.text((80, 290), "Reference (GRCh38):  ..AT[C]GA..  ..TG[G]CC..  ..AA[A]TG..  ..CG[T]AA..  ..GT[C]CA..", fill=TEXT_MUTED, font=f_mono)
    draw.text((80, 320), "Query DNA (q):       ..AT[T]GA..  ..TG[G]CC..  ..AA[G]TG..  ..CG[C]AA..  ..GT[C]CA..", fill=NAVY_DARK, font=f_mono)
    draw.text((80, 348), "Mutation Status:      MUTATED(1)   NORMAL(0)    MUTATED(1)   MUTATED(1)   NORMAL(0)", fill=RED, font=f_mono_sm)

    draw.text((65, 390), "2. Hospital Patient (x_i) in Database has mutations at Locus 1, Locus 2, and Locus 3:", fill=TEXT_DARK, font=f_bold)
    draw.text((80, 420), "VCF Record -> CHROM: chr22 | POS: 16050075 (rs5877) | REF: C | ALT: T | GT: 0/1 (Variant = 1)", fill=TEAL, font=f_mono_sm)
    draw.text((80, 448), "Result: Raw 3-billion base-pair genome is compressed into L standardized SNP loci.", fill=TEXT_MUTED, font=f_body)

    draw_arrow_right(1130, 1260, 330, "Parse VCF", TEAL)

    # STEP 2: Binary Vector & Pre-Computed Norms
    draw_step_box(1260, 175, 2360, 485, 2, "Binary Vector Encoding & Pre-Computed Norms", "PLAIN INTEGER DOMAIN {0, 1}^L", TEAL, WHITE)
    draw.text((1285, 245), "Each patient's VCF variants become a binary vector of length L (e.g., L = 8,192 SNPs):", fill=TEXT_DARK, font=f_bold)

    draw.rounded_rectangle([1285, 280, 2335, 395], radius=10, fill=TEAL_LIGHT, outline=TEAL, width=2)
    draw.text((1300, 290), "Query Patient Vector (q)    = [ 1, 0, 1, 1, 0, ..., 0 ]  --> Mutation Count |q|   = 3", fill=NAVY_DARK, font=f_mono)
    draw.text((1300, 325), "Database Patient Vector (x) = [ 1, 1, 1, 0, 0, ..., 0 ]  --> Mutation Count |x_i| = 3", fill=NAVY_DARK, font=f_mono)
    draw.text((1300, 360), "Target Similarity Metric: Jaccard J(q, x_i) = |q cap x_i| / |q cup x_i| >= tau (e.g., tau = 1/2)", fill=GREEN, font=f_mono_sm)

    draw.text((1285, 410), "Why Pre-Compute |q| and |x_i|?", fill=RED, font=f_bold)
    draw.text((1285, 440), "Counting 1-bits (|q|=3, |x_i|=3) is done BEFORE encryption so the cloud only computes <q, x_i>!", fill=TEXT_DARK, font=f_body)

    draw_arrow_down(1810, 485, 545, "Pack L=8,192 bits into 1 Polynomial", PURPLE)

    # =========================================================================
    # ROW 2: STEP 3 (Right) -> STEP 4 (Left)
    # =========================================================================
    draw_step_box(1260, 545, 2360, 865, 3, "SIMD Batching: Packing 8,192 SNPs into 1 Polynomial", "RING R_t = Z_t[X] / (X^n + 1)", PURPLE, WHITE)
    draw.text((1285, 615), "Instead of encrypting 1 SNP per ciphertext (slow!), we pack n = 8,192 SNPs into ONE polynomial:", fill=TEXT_DARK, font=f_bold)

    draw.rounded_rectangle([1285, 650, 2335, 765], radius=10, fill=PURPLE_LIGHT, outline=PURPLE, width=2)
    draw.text((1300, 660), "Slot Vector (8,192 slots): [ Slot_0: 1 | Slot_1: 0 | Slot_2: 1 | Slot_3: 1 | ... | Slot_8191: 0 ]", fill=NAVY_DARK, font=f_mono)
    draw.text((1300, 695), "                                   ||  Inverse Number Theoretic Transform (INTT / CRT mod t)", fill=PURPLE, font=f_mono_sm)
    draw.text((1300, 725), "Plaintext Polynomial m_q(X) = c_0 + c_1*X + c_2*X^2 + ... + c_8191*X^8191 (mod t = 65537)", fill=NAVY_DARK, font=f_mono)

    draw.text((1285, 780), "Key Advantage of SIMD Batching:", fill=PURPLE, font=f_bold)
    draw.text((1285, 810), "• Compresses 8,192 SNPs into 1 polynomial! Multiplying two polynomials multiplies all 8,192 slots in parallel.", fill=TEXT_DARK, font=f_body)

    # Reverse arrow from right to left (Step 3 -> Step 4)
    draw.line([1260, 705, 1146, 705], fill=GOLD, width=6)
    draw.polygon([(1150, 691), (1150, 719), (1130, 705)], fill=GOLD)
    draw.text((1148, 672), "RLWE Encrypt", fill=GOLD, font=get_font(16, bold=True))

    # STEP 4: Lattice RLWE / BFV Encryption
    draw_step_box(40, 545, 1130, 865, 4, "BFV / BGV Lattice Encryption (Adding RLWE Security Noise)", "CIPHERTEXT RING R_q^2 (IND-CPA)", GOLD, WHITE)
    draw.text((65, 615), "Using Public Key pk = (p_0(X), p_1(X)), where p_0(X) = -[a(X)*s(X) + e(X)] mod q:", fill=TEXT_DARK, font=f_bold)

    draw.rounded_rectangle([65, 650, 1105, 775], radius=10, fill=GOLD_LIGHT, outline=GOLD, width=2)
    draw.text((80, 660), "Scale message by Delta = floor(q / t) and inject fresh Gaussian noise e_1(X), e_2(X) and ternary u(X):", fill=TEXT_DARK, font=f_body)
    draw.text((80, 695), "  ct_0(X) = [ p_0(X)*u(X) + e_1(X) + Delta * m_q(X) ] mod q", fill=NAVY_DARK, font=f_mono)
    draw.text((80, 730), "  ct_1(X) = [ p_1(X)*u(X) + e_2(X) ] mod q              ===> Ciphertext [[q]] = (ct_0, ct_1)", fill=NAVY_DARK, font=f_mono)

    draw.text((65, 790), "Why Is It Completely Secure (IND-CPA)?", fill=RED, font=f_bold)
    draw.text((65, 820), "Without secret key s(X), [[q]] is indistinguishable from random polynomials (Ring-LWE hardness).", fill=TEXT_DARK, font=f_body)

    draw_arrow_down(585, 865, 925, "Send [[q]] & [[|q|]] to Cloud Server", NAVY_MED)

    # =========================================================================
    # ROW 3: STEP 5 (Left) -> STEP 6 (Right)
    # =========================================================================
    draw_step_box(40, 925, 1130, 1275, 5, "Homomorphic Inner Product: EvalMult + Galois Rotate-and-Sum", "UNTRUSTED CLOUD SERVER (FHE)", NAVY_MED, WHITE)
    draw.text((65, 995), "Cloud computes intersection |q cap x_i| = <q, x_i> directly on ciphertexts without decrypting:", fill=TEXT_DARK, font=f_bold)

    draw.rounded_rectangle([65, 1030, 1105, 1185], radius=10, fill=BLUE_LIGHT, outline=NAVY_MED, width=2)
    draw.text((80, 1040), "Step 5a — Slot-wise Multiplication (EvalMult + Relinearize, Multiplicative Depth = 1):", fill=NAVY_MED, font=f_bold)
    draw.text((80, 1070), "  [[q]] (x) [[x_i]] = [[ [1, 0, 1, 1, 0] * [1, 1, 1, 0, 0] ]] = [[ [1, 0, 1, 0, 0, ...] ]]", fill=NAVY_DARK, font=f_mono)
    draw.text((80, 1108), "Step 5b — Tree-based Galois Rotation Sum (log_2(n) = 13 rotations via EvalRotate + EvalAdd):", fill=NAVY_MED, font=f_bold)
    draw.text((80, 1140), "  SumSlots([[ [1, 0, 1, 0, 0] ]]) = [[ 1 + 0 + 1 + 0 + 0 ]] = [[ 2 ]] (Encrypted Intersection!)", fill=GREEN, font=f_mono)

    draw.text((65, 1200), "Notice: The cloud has computed [[ <q, x_i> ]] = [[ 2 ]], but has ZERO idea that the value is 2!", fill=TEXT_DARK, font=f_bold)
    draw.text((65, 1230), "Problem: BFV/BGV CANNOT divide [[ 2 ]] / [[ 4 ]] to get Jaccard = 0.5! How do we test Jaccard >= 1/2?", fill=RED, font=f_bold)

    draw_arrow_right(1130, 1260, 1100, "No Division!", TEAL)

    # STEP 6: Division-Free Cross-Multiplication Thresholding
    draw_step_box(1260, 925, 2360, 1275, 6, "Division-Free Cross-Multiplication Polynomial (C1 Novelty)", "EXACT INTEGER ALGEBRA (DEPTH = 1)", TEAL, WHITE)
    draw.text((1285, 995), "Our Algebraic Reformulation eliminates division completely inside integer FHE:", fill=TEXT_DARK, font=f_bold)

    draw.rounded_rectangle([1285, 1030, 2335, 1185], radius=10, fill=TEAL_LIGHT, outline=TEAL, width=2)
    draw.text((1300, 1040), "Mathematical Equivalence for Rational Threshold tau = tau_num / tau_den (e.g., tau = 1 / 2):", fill=TEAL, font=f_bold)
    draw.text((1300, 1072), "  |q cap x_i| / |q cup x_i| >= 1/2  <===>  [[Z_i]] = (2+1)*[[<q, x_i>]] - 1*[[|q|]] - 1*[[|x_i|]] >= 0", fill=NAVY_DARK, font=f_mono)
    draw.text((1300, 1110), "Plugging in our encrypted numbers ([[<q, x_i>]] = [[2]], [[|q|]] = [[3]], [[|x_i|]] = [[3]]):", fill=TEAL, font=f_bold)
    draw.text((1300, 1142), "  [[ Z_i ]] = 3 * [[ 2 ]] - [[ 3 ]] - [[ 3 ]] = [[ 6 - 3 - 3 ]] = [[ 0 ]]  (0 >= 0 --> MATCH!)", fill=GREEN, font=f_mono)

    draw.text((1285, 1200), "Why This Solves Gap 1:", fill=GREEN, font=f_bold)
    draw.text((1285, 1230), "• 100% Exact integer arithmetic! Zero division, zero Chebyshev approximation error, and zero bootstrapping.", fill=TEXT_DARK, font=f_body)

    draw_arrow_down(1810, 1275, 1335, "Blind & Extract Sign Bit", GREEN)

    # =========================================================================
    # ROW 4: STEP 7 (Full Width Bottom Box: Hybrid FHE-to-MPC 1-Bit Release)
    # =========================================================================
    draw_step_box(40, 1335, 2360, 1710, 7, "Hybrid FHE-to-MPC Conversion & Strictly 1-Bit Boolean Release (J1 Q1 Novelty — Closes Gap 2)", "OUTPUT PRIVACY & LD DEFENSE", GREEN, WHITE)

    draw.rounded_rectangle([65, 1410, 810, 1685], radius=12, fill=GREEN_LIGHT, outline=GREEN, width=2)
    draw.text((85, 1422), "7A. Homomorphic Noise Blinding in FHE", fill=GREEN, font=f_bold)
    draw.text((85, 1455), "• Why not let the doctor decrypt [[ Z_i ]] directly?", fill=RED, font=f_bold)
    draw.text((85, 1483), "  Revealing the raw integer Z_i leaks exact intersection", fill=TEXT_DARK, font=f_body)
    draw.text((85, 1508), "  counts, enabling 2-query LD genome reconstruction!", fill=TEXT_DARK, font=f_body)
    draw.text((85, 1542), "• Cloud samples random blinding mask r_i in Z_t:", fill=NAVY_DARK, font=f_bold)
    draw.text((85, 1572), "  [[ Masked_i ]] = [[ Z_i + r_i ]]  (e.g., [[ 0 + 540 ]])", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((85, 1605), "• Cloud keeps Share 1:  <Z_i>_1 = -r_i = -540", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((85, 1635), "• Decrypts Share 2 to MPC Server: <Z_i>_2 = +540", fill=NAVY_DARK, font=f_mono_sm)

    draw_arrow_right(810, 860, 1545, "", GREEN)

    draw.rounded_rectangle([860, 1410, 1605, 1685], radius=12, fill=GREEN_LIGHT, outline=GREEN, width=2)
    draw.text((880, 1422), "7B. Lightweight MPC Sign / MSB Extraction", fill=GREEN, font=f_bold)
    draw.text((880, 1455), "• Notice the massive dimensionality reduction:", fill=NAVY_DARK, font=f_bold)
    draw.text((880, 1483), "  MPC does NOT process L = 8,192 SNPs! It only", fill=TEXT_DARK, font=f_body)
    draw.text((880, 1508), "  receives ONE scalar share per candidate patient!", fill=TEXT_DARK, font=f_body)
    draw.text((880, 1542), "• Using edaBits / Garbled Circuit in MP-SPDZ:", fill=NAVY_DARK, font=f_bold)
    draw.text((880, 1572), "  Check if (<Z_i>_1 + <Z_i>_2) = (-540 + 540) >= 0", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((880, 1605), "• Extracts ONLY the Most Significant Bit (MSB):", fill=NAVY_DARK, font=f_bold)
    draw.text((880, 1635), "  b_i = I(Z_i >= 0) in {0, 1}  -->  Outputs b_i = 1", fill=GREEN, font=f_mono)

    draw_arrow_right(1605, 1655, 1545, "", GREEN)

    draw.rounded_rectangle([1655, 1410, 2335, 1685], radius=12, fill=GOLD_LIGHT, outline=GOLD, width=2)
    draw.text((1675, 1422), "7C. Strictly 1-Bit Release & Fano's Inequality Bound", fill=GOLD, font=f_bold)
    draw.text((1675, 1455), "• Doctor receives ONLY 1 bit:  b_i = 1 (Match) or 0 (No)", fill=NAVY_DARK, font=f_bold)
    draw.text((1675, 1488), "• Mutual Information leaked per query is <= 1 bit:", fill=TEXT_DARK, font=f_body)
    draw.text((1675, 1518), "  I(X ; B_1:K) <= Sum H(B_k) <= K bits", fill=NAVY_DARK, font=f_mono_sm)
    draw.text((1675, 1552), "• By Fano's Inequality, attacker reconstruction error:", fill=RED, font=f_bold)
    draw.text((1675, 1582), "  P_e >= 1 - (K + 1) / (L * h_LD) >= 98.0% Failure!", fill=RED, font=f_mono_sm)
    draw.text((1675, 1618), "• Result: Defeats Linkage Disequilibrium (LD) &", fill=GREEN, font=f_bold)
    draw.text((1675, 1645), "  Beacon reconstruction attacks (Saleem et al., 2025)!", fill=GREEN, font=f_bold)

    draw.text((50, 1732), "PhD Dissertation Architecture | End-to-End Genomic FHE Encryption & 1-Bit Hybrid FHE-to-MPC Pipeline (BFV/BGV + MP-SPDZ)", fill=TEXT_MUTED, font=get_font(18))

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path, "PNG")
    print(f"Saved high-res diagram to: {output_path}")

if __name__ == "__main__":
    out1 = r"C:\Users\ubvip\Documents\1 okadai\doctoral\figures\FHE_Genomic_Encryption_Pipeline.png"
    out2 = r"C:\Users\ubvip\.gemini\antigravity\brain\8bc75056-b5f2-4bfe-b418-57510f15a648\FHE_Genomic_Encryption_Pipeline.png"
    draw_pipeline_diagram(out1)
    draw_pipeline_diagram(out2)
