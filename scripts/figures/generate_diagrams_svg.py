"""
Generates 4 high-resolution SVG architectural and design-flow diagrams
for the Tuesday, Oct 20 Progress Report Presentation (Sensei-friendly edition):
1. figures/1_literature_gap_positioning.svg
2. figures/2_system_architecture_and_protocol_flow.svg
3. figures/3_dataset_and_experimental_plan.svg
4. figures/4_genomic_to_fhe_visual_guide.svg (Concrete Step-by-Step How Cryptography Works on Genomic VCF Data)
"""

import os
_FIG = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "figures")  # <repo>/figures
os.makedirs(_FIG, exist_ok=True)

os.makedirs(_FIG, exist_ok=True)

# -------------------------------------------------------------------------
# DIAGRAM 1: 3 MAIN JOURNALS BREAKDOWN & RESEARCH GAP
# -------------------------------------------------------------------------
svg_literature = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" width="100%" height="100%" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="100%" stop-color="#eef2f6"/>
    </linearGradient>
    <linearGradient id="gapGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#1e3a8a"/>
      <stop offset="100%" stop-color="#0f766e"/>
    </linearGradient>
    <filter id="shadow" x="-3%" y="-3%" width="106%" height="108%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.12"/>
    </filter>
    <marker id="arrowDown" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#475569"/>
    </marker>
  </defs>

  <rect width="1200" height="760" fill="url(#bgGrad)"/>

  <!-- Header -->
  <text x="600" y="42" text-anchor="middle" font-size="24" font-weight="700" fill="#0f172a">
    Breakdown of the 3 Core Reference Papers &amp; Identified Research Gap
  </text>
  <text x="600" y="68" text-anchor="middle" font-size="14" fill="#475569">
    Positioning Our PhD Research: Multi-Hospital Threshold FHE + Division-Free Jaccard + 1-Bit Decision Release
  </text>

  <!-- PAPER 1: PRISM (2025) -->
  <g filter="url(#shadow)">
    <rect x="35" y="95" width="355" height="340" rx="12" fill="#ffffff" stroke="#3b82f6" stroke-width="2.5"/>
    <rect x="35" y="95" width="355" height="54" rx="12" fill="#eff6ff"/>
    <text x="212" y="120" text-anchor="middle" font-size="16" font-weight="700" fill="#1d4ed8">1. PRISM (Bioinformatics, Oct 2025)</text>
    <text x="212" y="139" text-anchor="middle" font-size="12" fill="#1e40af">Akkaya, Erdoğmuş, &amp; Akgün (OpenFHE)</text>

    <text x="52" y="174" font-size="13" font-weight="700" fill="#0f172a">What They Did (Strengths):</text>
    <text x="52" y="196" font-size="12.5" fill="#334155">• Uses Threshold BFV with Distributed Key</text>
    <text x="64" y="213" font-size="12.5" fill="#334155">Generation (DKG) — no trusted dealer.</text>
    <text x="52" y="234" font-size="12.5" fill="#334155">• ADD-IN encoding replaces boolean products</text>
    <text x="64" y="251" font-size="12.5" fill="#334155">with linear sums (17x–22x speedup).</text>
    <text x="52" y="272" font-size="12.5" fill="#334155">• SIMD slot packing over VCF variants.</text>

    <rect x="48" y="290" width="329" height="130" rx="8" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.5"/>
    <text x="60" y="312" font-size="13" font-weight="700" fill="#b91c1c">Limitation / Research Gap:</text>
    <text x="60" y="333" font-size="12" fill="#7f1d1d">✗ Restricted to locus-by-locus Mendelian filtering</text>
    <text x="72" y="349" font-size="12" fill="#7f1d1d">(Recessive, Dominant, de novo on trios &amp; cohorts).</text>
    <text x="60" y="369" font-size="12" fill="#7f1d1d">✗ Cannot compute pairwise multi-locus Jaccard</text>
    <text x="72" y="385" font-size="12" fill="#7f1d1d">similarity across unrelated patients.</text>
    <text x="60" y="405" font-size="12" fill="#7f1d1d">✗ No 1-bit threshold comparison gate.</text>
  </g>

  <!-- PAPER 2: FAMHE (2021) & Geva et al. (2023) -->
  <g filter="url(#shadow)">
    <rect x="422" y="95" width="355" height="340" rx="12" fill="#ffffff" stroke="#0d9488" stroke-width="2.5"/>
    <rect x="422" y="95" width="355" height="54" rx="12" fill="#f0fdfa"/>
    <text x="600" y="120" text-anchor="middle" font-size="16" font-weight="700" fill="#0f766e">2. FAMHE (2021) &amp; Geva et al. (2023)</text>
    <text x="600" y="139" text-anchor="middle" font-size="12" fill="#115e59">Nature Comm. 2021 (Lattigo) / PNAS 2023 (OpenFHE)</text>

    <text x="439" y="174" font-size="13" font-weight="700" fill="#0f172a">What They Did (Strengths):</text>
    <text x="439" y="196" font-size="12.5" fill="#334155">• Multi-hospital Collective Key Gen (CKG) &amp;</text>
    <text x="451" y="213" font-size="12.5" fill="#334155">Collective Key Switching (CKS).</text>
    <text x="439" y="234" font-size="12.5" fill="#334155">• Formalizes Noise-Flooding (Smudging Lemma)</text>
    <text x="451" y="251" font-size="12.5" fill="#334155">to secure partial decryptions (σ_flood ≥ 2^40).</text>
    <text x="439" y="272" font-size="12.5" fill="#334155">• Validated across 3 real oncology centers.</text>

    <rect x="435" y="290" width="329" height="130" rx="8" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.5"/>
    <text x="447" y="312" font-size="13" font-weight="700" fill="#b91c1c">Limitation / Research Gap:</text>
    <text x="447" y="333" font-size="12" fill="#7f1d1d">✗ Built for cohort-level macro statistics</text>
    <text x="459" y="349" font-size="12" fill="#7f1d1d">(Kaplan-Meier survival, Cox regression, GWAS).</text>
    <text x="447" y="369" font-size="12" fill="#7f1d1d">✗ Does not solve patient-level rare-variant</text>
    <text x="459" y="385" font-size="12" fill="#7f1d1d">similarity search or division-free Jaccard.</text>
    <text x="447" y="405" font-size="12" fill="#7f1d1d">✗ Decrypts aggregate curves, not a 1-bit flag.</text>
  </g>

  <!-- PAPER 3: Gong et al. (IEEE TDSC 2025) -->
  <g filter="url(#shadow)">
    <rect x="810" y="95" width="355" height="340" rx="12" fill="#ffffff" stroke="#d97706" stroke-width="2.5"/>
    <rect x="810" y="95" width="355" height="54" rx="12" fill="#fffbeb"/>
    <text x="987" y="120" text-anchor="middle" font-size="16" font-weight="700" fill="#b45309">3. Gong et al. (IEEE TDSC, Nov 2025)</text>
    <text x="987" y="139" text-anchor="middle" font-size="12" fill="#92400e">Sequence Similarity Query on Encrypted Genomes</text>

    <text x="827" y="174" font-size="13" font-weight="700" fill="#0f172a">What They Did (Strengths):</text>
    <text x="827" y="196" font-size="12.5" fill="#334155">• Fast genomic similarity query via Searchable</text>
    <text x="839" y="213" font-size="12.5" fill="#334155">Symmetric Encryption (SSE).</text>
    <text x="827" y="234" font-size="12.5" fill="#334155">• Builds hierarchical GE-Tree index on a single</text>
    <text x="839" y="251" font-size="12.5" fill="#334155">cloud server for sublinear O(log M) pruning.</text>
    <text x="827" y="272" font-size="12.5" fill="#334155">• Evaluates approximate edit distance.</text>

    <rect x="823" y="290" width="329" height="130" rx="8" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.5"/>
    <text x="835" y="312" font-size="13" font-weight="700" fill="#b91c1c">Limitation / Research Gap:</text>
    <text x="835" y="333" font-size="12" fill="#7f1d1d">✗ Single-owner symmetric key model — cannot</text>
    <text x="847" y="349" font-size="12" fill="#7f1d1d">work across mutually distrustful hospitals.</text>
    <text x="835" y="369" font-size="12" fill="#7f1d1d">✗ High Leakage: Tree traversal leaks Access</text>
    <text x="847" y="385" font-size="12" fill="#7f1d1d">Pattern, Search Pattern, &amp; distance scores.</text>
    <text x="835" y="405" font-size="12" fill="#7f1d1d">✗ Vulnerable if cloud colludes with querier.</text>
  </g>

  <!-- Arrows pointing down to Research Gap -->
  <line x1="212" y1="435" x2="212" y2="478" stroke="#475569" stroke-width="2.5" marker-end="url(#arrowDown)"/>
  <line x1="600" y1="435" x2="600" y2="478" stroke="#475569" stroke-width="2.5" marker-end="url(#arrowDown)"/>
  <line x1="987" y1="435" x2="987" y2="478" stroke="#475569" stroke-width="2.5" marker-end="url(#arrowDown)"/>

  <!-- RESEARCH GAP & OUR SOLUTION BOX -->
  <g filter="url(#shadow)">
    <rect x="35" y="488" width="1130" height="242" rx="14" fill="#ffffff" stroke="#0f766e" stroke-width="3"/>
    <rect x="35" y="488" width="1130" height="48" rx="14" fill="url(#gapGrad)"/>
    <text x="600" y="518" text-anchor="middle" font-size="18" font-weight="700" fill="#ffffff">
      THE RESEARCH GAP &amp; OUR PROPOSED PHD CONTRIBUTION
    </text>

    <!-- Left Column: Unsolved Gap -->
    <rect x="55" y="550" width="530" height="162" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="75" y="575" font-size="15" font-weight="700" fill="#1e293b">Identified Literature Gap:</text>
    <text x="75" y="600" font-size="13" fill="#334155">1. No existing framework performs cross-hospital rare-disease</text>
    <text x="92" y="618" font-size="13" fill="#334155">similar-patient search over Threshold FHE (BFV/BGV) while</text>
    <text x="92" y="636" font-size="13" fill="#334155">releasing strictly a 1-bit answer (similar or not).</text>
    <text x="75" y="662" font-size="13" fill="#334155">2. Lack of head-to-head empirical cost benchmarks (Threshold FHE</text>
    <text x="92" y="680" font-size="13" fill="#334155">vs. MPC/MP-SPDZ) and formal leakage bounds under repeated</text>
    <text x="92" y="698" font-size="13" fill="#334155">1-bit queries (Beacon / LD re-identification attacks).</text>

    <!-- Right Column: Our Solution -->
    <rect x="615" y="550" width="530" height="162" rx="10" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>
    <text x="635" y="575" font-size="15" font-weight="700" fill="#166534">Our Proposed Architecture &amp; Evidence (RQ1–RQ3):</text>
    <text x="635" y="600" font-size="13" fill="#14532d">✓ Multi-Hospital Committee: t-of-n joint key (BFV SIMD slot packing).</text>
    <text x="635" y="624" font-size="13" fill="#14532d">✓ Division-Free Jaccard Algebra: d = (p+q)·ip − p(|a|+|b|) ≥ 0 at depth 1.</text>
    <text x="635" y="648" font-size="13" fill="#14532d">✓ Strictly 1-Bit Decision Release: Noise-flooded threshold decryption</text>
    <text x="652" y="666" font-size="13" fill="#14532d">/ hybrid FHE-to-MPC comparison + per-clinician Query Budget (B).</text>
    <text x="635" y="692" font-size="13" font-weight="700" fill="#166534">✓ Claimed Novelty: Application, fair MPC comparison, &amp; leakage proof.</text>
  </g>
</svg>
"""

with open(os.path.join(_FIG, "1_literature_gap_positioning.svg"), "w", encoding="utf-8") as f:
    f.write(svg_literature)

# -------------------------------------------------------------------------
# DIAGRAM 2: SYSTEM ARCHITECTURE & 7-STEP DESIGN FLOW
# -------------------------------------------------------------------------
svg_architecture = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 820" width="100%" height="100%" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <linearGradient id="bg2" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="100%" stop-color="#f1f5f9"/>
    </linearGradient>
    <filter id="sh2" x="-2%" y="-2%" width="104%" height="106%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.1"/>
    </filter>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#2563eb"/>
    </marker>
    <marker id="arrTeal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#0d9488"/>
    </marker>
    <marker id="arrPurple" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#7c3aed"/>
    </marker>
  </defs>

  <rect width="1200" height="820" fill="url(#bg2)"/>

  <!-- Title -->
  <text x="600" y="38" text-anchor="middle" font-size="23" font-weight="700" fill="#0f172a">
    End-to-End System Architecture &amp; 7-Step Encrypted Protocol Flow
  </text>
  <text x="600" y="62" text-anchor="middle" font-size="13.5" fill="#475569">
    Threat Model: Semi-Honest Parties (Untrusted Server &amp; up to t−1 Colluding Committee Members) · Output: Strictly 1 Bit
  </text>

  <!-- PHASE 1: HOSPITALS & KEYGEN (STEPS 1, 2, 3) -->
  <g filter="url(#sh2)">
    <rect x="30" y="85" width="350" height="620" rx="12" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
    <rect x="30" y="85" width="350" height="44" rx="12" fill="#dbeafe"/>
    <text x="205" y="113" text-anchor="middle" font-size="15.5" font-weight="700" fill="#1e40af">
      PHASE I: HOSPITALS &amp; SETUP (Steps 1–3)
    </text>

    <!-- Step 1 -->
    <rect x="48" y="145" width="314" height="145" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>
    <text x="62" y="168" font-size="13.5" font-weight="700" fill="#1d4ed8">Step 1: Collective Key Generation (CKG)</text>
    <text x="62" y="190" font-size="12" fill="#1e293b">• Committee of n hospitals (H₁, H₂, H₃).</text>
    <text x="62" y="208" font-size="12" fill="#1e293b">• Each Hᵢ holds ONLY secret share sᵢ ∈ R_q.</text>
    <text x="62" y="226" font-size="12" fill="#1e293b">• Joint Public Key: pk = (∑ pᵢ, a) ∈ R_q².</text>
    <text x="62" y="244" font-size="12" font-weight="600" fill="#1e40af">• No single party can decrypt alone.</text>
    <rect x="62" y="254" width="285" height="24" rx="4" fill="#dbeafe"/>
    <text x="204" y="270" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1e3a8a">H₁ (s₁)  |  H₂ (s₂)  |  H₃ (s₃)  →  Joint pk</text>

    <!-- Step 2 -->
    <rect x="48" y="308" width="314" height="175" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>
    <text x="62" y="331" font-size="13.5" font-weight="700" fill="#1d4ed8">Step 2: Hospital Vector SIMD Encryption</text>
    <text x="62" y="353" font-size="12" fill="#1e293b">• Rare variants (MAF &lt; 1%) mapped to 0/1:</text>
    <text x="74" y="371" font-size="12" font-family="Consolas, monospace" fill="#0f172a">b = (0, 1, 0, 0, 1, ..., 0) ∈ {0,1}^m</text>
    <text x="62" y="391" font-size="12" fill="#1e293b">• Active variant count (norm): |b| = ∑ b_k</text>
    <text x="62" y="409" font-size="12" fill="#1e293b">• Encrypted with BFV / BGV under pk:</text>
    <text x="74" y="427" font-size="12" font-weight="600" fill="#1d4ed8">Many positions packed into 1 ciphertext</text>
    <text x="74" y="445" font-size="12" font-family="Consolas, monospace" fill="#0f172a">ct_b = Enc_pk(b),  ct_|b| = Enc_pk(|b|)</text>

    <!-- Step 3 -->
    <rect x="48" y="501" width="314" height="182" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>
    <text x="62" y="524" font-size="13.5" font-weight="700" fill="#15803d">Step 3: Clinician Query Encryption</text>
    <text x="62" y="546" font-size="12" fill="#1e293b">• Clinician has undiagnosed query patient a:</text>
    <text x="74" y="564" font-size="12" font-family="Consolas, monospace" fill="#0f172a">a = (0, 1, 1, 0, 1, ..., 0) ∈ {0,1}^m</text>
    <text x="62" y="584" font-size="12" fill="#1e293b">• Computes query norm |a| = ∑ a_k</text>
    <text x="62" y="602" font-size="12" fill="#1e293b">• Encrypts query under the SAME joint key pk:</text>
    <text x="74" y="622" font-size="12" font-family="Consolas, monospace" fill="#166534">ct_a = Enc_pk(a),  ct_|a| = Enc_pk(|a|)</text>
    <text x="62" y="646" font-size="12" fill="#15803d">• Sends (ct_a, ct_|a|) to server for matching.</text>
  </g>

  <!-- PHASE 2: UNTRUSTED CLOUD SERVER (STEP 4) -->
  <g filter="url(#sh2)">
    <rect x="425" y="85" width="350" height="620" rx="12" fill="#ffffff" stroke="#0d9488" stroke-width="2"/>
    <rect x="425" y="85" width="350" height="44" rx="12" fill="#ccfbf1"/>
    <text x="600" y="113" text-anchor="middle" font-size="15.5" font-weight="700" fill="#0f766e">
      PHASE II: UNTRUSTED SERVER (Step 4)
    </text>

    <!-- Step 4A: Inner Product -->
    <rect x="443" y="145" width="314" height="235" rx="8" fill="#f0fdfa" stroke="#5eead4" stroke-width="1.5"/>
    <text x="457" y="168" font-size="13.5" font-weight="700" fill="#0f766e">Step 4a: Homomorphic Inner Product (ip)</text>
    <text x="457" y="192" font-size="12" fill="#1e293b">1. Slot-by-Slot Ciphertext Multiplication:</text>
    <rect x="457" y="202" width="286" height="30" rx="5" fill="#ffffff" stroke="#99f6e4"/>
    <text x="600" y="222" text-anchor="middle" font-size="12.5" font-family="Consolas, monospace" font-weight="700" fill="#0f766e">
      ct_prod = EvalMult(ct_a, ct_b)
    </text>
    <text x="457" y="252" font-size="12" fill="#1e293b">2. Sum Slots via log₂(m) Rotations:</text>
    <rect x="457" y="262" width="286" height="48" rx="5" fill="#ffffff" stroke="#99f6e4"/>
    <text x="600" y="282" text-anchor="middle" font-size="12" font-family="Consolas, monospace" fill="#0f172a">
      for i = 0 to log₂(m) − 1:
    </text>
    <text x="600" y="300" text-anchor="middle" font-size="12" font-family="Consolas, monospace" font-weight="700" fill="#0f766e">
      ct_ip ← ct_ip + Rotate(ct_ip, 2^i)
    </text>
    <text x="457" y="332" font-size="12" fill="#1e293b">• Result: Encrypted shared rare variants</text>
    <text x="469" y="350" font-size="12.5" font-weight="700" fill="#0f766e">ip = ⟨a, b⟩ = ∑ a_k · b_k  (Depth = 1)</text>

    <!-- Step 4B: Division-Free Jaccard Score Offset -->
    <rect x="443" y="400" width="314" height="283" rx="8" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.5"/>
    <text x="457" y="424" font-size="13.5" font-weight="700" fill="#b45309">Step 4b: Division-Free Score Offset (d)</text>
    <text x="457" y="446" font-size="12" fill="#1e293b">• Standard Jaccard requires division (impossible</text>
    <text x="469" y="463" font-size="12" fill="#1e293b">directly in BFV integer ring Z_t):</text>
    <rect x="457" y="474" width="286" height="36" rx="5" fill="#ffffff" stroke="#fde68a"/>
    <text x="600" y="497" text-anchor="middle" font-size="13" font-weight="700" fill="#92400e">
      J(a,b) = ip / (|a| + |b| − ip) ≥ p / q
    </text>
    <text x="457" y="530" font-size="12" fill="#1e293b">• Cross-multiply to eliminate division:</text>
    <rect x="457" y="540" width="286" height="42" rx="5" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="600" y="566" text-anchor="middle" font-size="13.5" font-weight="700" fill="#78350f">
      d = (p + q)·ip − p·(|a| + |b|) ≥ 0
    </text>
    <text x="457" y="604" font-size="12" fill="#1e293b">• Server computes linear combination:</text>
    <text x="469" y="624" font-size="12" font-family="Consolas, monospace" font-weight="700" fill="#b45309">
      ct_d = (p+q)·ct_ip − p·(ct_|a| + ct_|b|)
    </text>
    <text x="457" y="650" font-size="12" font-weight="600" fill="#0f766e">✓ Multiplicative Depth stays strictly 1!</text>
    <text x="457" y="668" font-size="12" fill="#475569">✓ Server learns ZERO information about ip or d.</text>
  </g>

  <!-- PHASE 3: COMMITTEE COMPARISON & 1-BIT RELEASE (STEPS 5, 6, 7) -->
  <g filter="url(#sh2)">
    <rect x="820" y="85" width="350" height="620" rx="12" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>
    <rect x="820" y="85" width="350" height="44" rx="12" fill="#ede9fe"/>
    <text x="995" y="113" text-anchor="middle" font-size="15.5" font-weight="700" fill="#5b21b6">
      PHASE III: 1-BIT DECISION (Steps 5–7)
    </text>

    <!-- Step 5 -->
    <rect x="838" y="145" width="314" height="205" rx="8" fill="#f5f3ff" stroke="#c4b5fd" stroke-width="1.5"/>
    <text x="852" y="168" font-size="13.5" font-weight="700" fill="#6d28d9">Step 5: Compare d ≥ 0 (1 Encrypted Bit)</text>
    <text x="852" y="190" font-size="12" fill="#1e293b">• Challenge: Decrypting ct_d directly leaks the</text>
    <text x="864" y="207" font-size="12" fill="#1e293b">exact score margin d; pure FHE sign is slow.</text>
    <text x="852" y="229" font-size="12" font-weight="700" fill="#5b21b6">• Mitigation / Hybrid FHE-to-MPC Design:</text>
    <text x="864" y="248" font-size="12" fill="#1e293b">1. Committee converts ct_d into additive</text>
    <text x="876" y="265" font-size="12" fill="#1e293b">secret shares [d]ᵢ ∈ Z_t (no plaintext d).</text>
    <text x="864" y="284" font-size="12" fill="#1e293b">2. Lightweight MPC comparison (MP-SPDZ)</text>
    <text x="876" y="301" font-size="12" fill="#1e293b">evaluates boolean bit: b = ([d] ≥ 0).</text>
    <text x="852" y="325" font-size="11.5" font-style="italic" fill="#4c1d95">Benchmarked head-to-head as part of RQ1.</text>

    <!-- Step 6 -->
    <rect x="838" y="368" width="314" height="165" rx="8" fill="#f5f3ff" stroke="#c4b5fd" stroke-width="1.5"/>
    <text x="852" y="391" font-size="13.5" font-weight="700" fill="#6d28d9">Step 6: t-of-n Threshold Decryption</text>
    <text x="852" y="413" font-size="12" fill="#1e293b">• At least t committee hospitals participate.</text>
    <text x="852" y="432" font-size="12" fill="#1e293b">• Each member adds Noise Flooding first:</text>
    <text x="864" y="452" font-size="12" font-family="Consolas, monospace" font-weight="700" fill="#5b21b6">
      hᵢ = c₁·sᵢ + e_flood,i  (σ_flood ≥ 2^40)
    </text>
    <text x="852" y="474" font-size="12" fill="#1e293b">• Protects secret key shares sᵢ from leakage.</text>
    <rect x="852" y="486" width="286" height="32" rx="6" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5"/>
    <text x="995" y="507" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d">
      Output: Strictly 1 Bit b ∈ {0, 1}
    </text>

    <!-- Step 7 -->
    <rect x="838" y="550" width="314" height="133" rx="8" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.5"/>
    <text x="852" y="573" font-size="13.5" font-weight="700" fill="#b91c1c">Step 7: Per-Clinician Query Budget (B)</text>
    <text x="852" y="595" font-size="12" fill="#1e293b">• Each answer releases ≤ 1 bit of entropy.</text>
    <text x="852" y="614" font-size="12" fill="#1e293b">• Enforces maximum query budget B per</text>
    <text x="864" y="631" font-size="12" fill="#1e293b">clinician to block Beacon / repeated-query</text>
    <text x="864" y="648" font-size="12" fill="#1e293b">patient reconstruction (studied in RQ2).</text>
  </g>

  <!-- Connecting Arrows Between Phases -->
  <line x1="380" y1="395" x2="420" y2="395" stroke="#2563eb" stroke-width="3" marker-end="url(#arrBlue)"/>
  <line x1="380" y1="590" x2="420" y2="590" stroke="#0d9488" stroke-width="3" marker-end="url(#arrTeal)"/>
  <line x1="775" y1="530" x2="815" y2="250" stroke="#7c3aed" stroke-width="3" marker-end="url(#arrPurple)"/>

  <!-- Bottom Summary Banner -->
  <rect x="30" y="725" width="1140" height="72" rx="10" fill="#1e293b"/>
  <text x="600" y="753" text-anchor="middle" font-size="14.5" font-weight="700" fill="#f8fafc">
    Key Design Guarantee: The untrusted server never sees plaintext genomes or scores; the clinician receives ONLY b ∈ {0, 1}.
  </text>
  <text x="600" y="777" text-anchor="middle" font-size="13" fill="#94a3b8">
    Tools: OpenFHE (Python 3.12 / C++) for Joint-Key BFV &amp; Noise-Flooded Decryption  |  TenSEAL (Single-Key)  |  MP-SPDZ (MPC Baseline)  |  Lattigo (Go Fallback)
  </text>
</svg>
"""

with open(os.path.join(_FIG, "2_system_architecture_and_protocol_flow.svg"), "w", encoding="utf-8") as f:
    f.write(svg_architecture)

# -------------------------------------------------------------------------
# DIAGRAM 3: PUBLIC DATASET PIPELINE (JPT + JAPANESE ECOSYSTEM) & EVALUATION
# -------------------------------------------------------------------------
svg_dataset = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" width="100%" height="100%" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <linearGradient id="bg3" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="100%" stop-color="#eef2f6"/>
    </linearGradient>
    <filter id="sh3" x="-2%" y="-2%" width="104%" height="106%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.1"/>
    </filter>
    <marker id="arrNext" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#0f766e"/>
    </marker>
  </defs>

  <rect width="1200" height="760" fill="url(#bg3)"/>

  <!-- Header -->
  <text x="600" y="40" text-anchor="middle" font-size="23" font-weight="700" fill="#0f172a">
    Dataset Strategy (1000 Genomes JPT + Japanese Ecosystem) &amp; Evaluation Plan
  </text>
  <text x="600" y="64" text-anchor="middle" font-size="14" fill="#475569">
    Step 0: Public Japanese Cohort (104 JPT Individuals, Chr 22) + ClinVar/MGeND Planting  →  Future Real Data (IRUD Hub: Okayama Univ. Hospital)
  </text>

  <!-- TOP SECTION: STEP 0 PUBLIC DATA PIPELINE (4 STAGES) -->
  <!-- Box 1: 1000 Genomes JPT -->
  <g filter="url(#sh3)">
    <rect x="30" y="92" width="262" height="255" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
    <rect x="30" y="92" width="262" height="42" rx="10" fill="#e0f2fe"/>
    <text x="161" y="118" text-anchor="middle" font-size="14.5" font-weight="700" fill="#0369a1">1. Public Japanese VCF (JPT)</text>
    <text x="46" y="153" font-size="12.5" font-weight="700" fill="#0f172a">1000 Genomes: 104 JPT (Tokyo)</text>
    <text x="46" y="174" font-size="12" fill="#334155">• Region: Chromosome 22 VCF</text>
    <text x="58" y="191" font-size="12" fill="#334155">(4,096 biallelic SNPs sampled).</text>
    <text x="46" y="212" font-size="12" fill="#334155">• Controls ancestry bias by using</text>
    <text x="58" y="229" font-size="12" font-weight="700" fill="#0369a1">a single Japanese cohort (JPT).</text>
    <text x="46" y="250" font-size="12" fill="#334155">• Map genotypes to binary 0/1:</text>
    <text x="58" y="268" font-size="12" font-family="Consolas, monospace" fill="#0f172a">0/1 or 1/1 → 1 (Carrier)</text>
    <text x="58" y="285" font-size="12" font-family="Consolas, monospace" fill="#0f172a">0/0        → 0 (Reference)</text>
    <text x="46" y="312" font-size="11.5" font-weight="600" fill="#0369a1">Target Filter: Rare SNPs (MAF &lt; 1%)</text>
    <text x="46" y="328" font-size="11" fill="#475569">(jMorp 54KJPN for JP allele freq)</text>
  </g>

  <line x1="292" y1="220" x2="320" y2="220" stroke="#0f766e" stroke-width="2.5" marker-end="url(#arrNext)"/>

  <!-- Box 2: Synthetic Disease Signature -->
  <g filter="url(#sh3)">
    <rect x="325" y="92" width="262" height="255" rx="10" fill="#ffffff" stroke="#0d9488" stroke-width="2"/>
    <rect x="325" y="92" width="262" height="42" rx="10" fill="#ccfbf1"/>
    <text x="456" y="118" text-anchor="middle" font-size="14.5" font-weight="700" fill="#0f766e">2. Disease Signature Planting</text>
    <text x="341" y="153" font-size="12.5" font-weight="700" fill="#0f172a">ClinVar / MGeND Pathogenic Set</text>
    <text x="341" y="174" font-size="12" fill="#334155">• JPT is a healthy cohort, so we</text>
    <text x="353" y="191" font-size="12" fill="#334155">plant k rare pathogenic variants</text>
    <text x="353" y="208" font-size="12" fill="#334155">(ClinVar / Japan MGeND).</text>
    <text x="341" y="229" font-size="12" fill="#334155">• Planted into case rows with:</text>
    <text x="353" y="248" font-size="12.5" font-weight="700" fill="#0f766e">70% to 100% signature presence</text>
    <text x="353" y="265" font-size="12" fill="#334155">+ natural JPT background noise.</text>
    <rect x="341" y="283" width="230" height="48" rx="6" fill="#f0fdf4" stroke="#86efac"/>
    <text x="456" y="302" text-anchor="middle" font-size="11.5" font-weight="600" fill="#166534">Stated openly as simulated:</text>
    <text x="456" y="319" text-anchor="middle" font-size="11" fill="#15803d">Tests cost &amp; correctness, not clinical claim</text>
  </g>

  <line x1="587" y1="220" x2="615" y2="220" stroke="#0f766e" stroke-width="2.5" marker-end="url(#arrNext)"/>

  <!-- Box 3: 3 Simulated Hospitals -->
  <g filter="url(#sh3)">
    <rect x="620" y="92" width="262" height="255" rx="10" fill="#ffffff" stroke="#4f46e5" stroke-width="2"/>
    <rect x="620" y="92" width="262" height="42" rx="10" fill="#e0e7ff"/>
    <text x="751" y="118" text-anchor="middle" font-size="14.5" font-weight="700" fill="#3730a3">3. Multi-Hospital Split</text>
    <text x="636" y="153" font-size="12.5" font-weight="700" fill="#0f172a">3 Simulated Hospitals + Queries</text>
    <text x="636" y="174" font-size="12" fill="#334155">• Split JPT individuals across 3</text>
    <text x="648" y="191" font-size="12" fill="#334155">hospitals with uneven case counts:</text>
    <rect x="636" y="202" width="230" height="68" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="648" y="221" font-size="12" font-weight="600" fill="#1e293b">• Hospital A (Large Hub): Majority</text>
    <text x="648" y="240" font-size="12" font-weight="600" fill="#1e293b">• Hospital B (Medium Center)</text>
    <text x="648" y="259" font-size="12" font-weight="600" fill="#1e293b">• Hospital C (Small Clinic)</text>
    <text x="636" y="292" font-size="12" fill="#334155">• Hold out a subset of cases as</text>
    <text x="648" y="309" font-size="12" font-weight="700" fill="#3730a3">Clinician Test Queries (Train/Test).</text>
  </g>

  <line x1="882" y1="220" x2="910" y2="220" stroke="#0f766e" stroke-width="2.5" marker-end="url(#arrNext)"/>

  <!-- Box 4: Future Real Japanese Data -->
  <g filter="url(#sh3)">
    <rect x="915" y="92" width="255" height="255" rx="10" fill="#ffffff" stroke="#d97706" stroke-width="2"/>
    <rect x="915" y="92" width="255" height="42" rx="10" fill="#fef3c7"/>
    <text x="1042" y="118" text-anchor="middle" font-size="14.5" font-weight="700" fill="#b45309">4. Future Real Clinical Data</text>
    <text x="931" y="153" font-size="12.5" font-weight="700" fill="#0f172a">Japanese Rare-Disease Network</text>
    <text x="931" y="175" font-size="12" fill="#334155">• IRUD (Initiative on Rare and</text>
    <text x="943" y="192" font-size="12" fill="#334155">Undiagnosed Diseases):</text>
    <text x="943" y="209" font-size="12" font-weight="700" fill="#b45309">Okayama Univ. Hospital is an</text>
    <text x="943" y="226" font-size="12" font-weight="700" fill="#b45309">official IRUD Clinical Hub!</text>
    <text x="931" y="248" font-size="12" fill="#334155">• Controlled Repositories:</text>
    <text x="943" y="265" font-size="12" fill="#334155">JGA / NBDC &amp; BioBank Japan.</text>
    <text x="931" y="290" font-size="11.5" font-weight="600" fill="#0f766e">• Public data path stands alone</text>
    <text x="943" y="307" font-size="11.5" fill="#334155">for C1, J1, &amp; C2 while ethics/IRB</text>
    <text x="943" y="324" font-size="11.5" fill="#334155">approvals are prepared for J3.</text>
  </g>

  <!-- BOTTOM SECTION: 5 EVALUATION QUESTIONS & BASELINES -->
  <g filter="url(#sh3)">
    <rect x="30" y="375" width="1140" height="355" rx="12" fill="#ffffff" stroke="#334155" stroke-width="2"/>
    <rect x="30" y="375" width="1140" height="46" rx="12" fill="#1e293b"/>
    <text x="600" y="404" text-anchor="middle" font-size="17" font-weight="700" fill="#ffffff">
      RIGOROUS 5-POINT EVALUATION PLAN &amp; BASELINE BENCHMARKS
    </text>

    <!-- Table Headers -->
    <rect x="50" y="435" width="230" height="36" fill="#e2e8f0"/>
    <rect x="282" y="435" width="560" height="36" fill="#e2e8f0"/>
    <rect x="844" y="435" width="306" height="36" fill="#e2e8f0"/>
    <text x="65" y="458" font-size="13.5" font-weight="700" fill="#0f172a">Evaluation Question</text>
    <text x="297" y="458" font-size="13.5" font-weight="700" fill="#0f172a">Concrete Quantitative Measure</text>
    <text x="859" y="458" font-size="13.5" font-weight="700" fill="#0f172a">Reference Baseline</text>

    <!-- Row 1 -->
    <rect x="50" y="473" width="1100" height="46" fill="#f8fafc"/>
    <text x="65" y="501" font-size="13" font-weight="700" fill="#1d4ed8">1. Is it correct?</text>
    <text x="297" y="501" font-size="12.5" fill="#1e293b">100% agreement of the encrypted 1-bit decision with plaintext Jaccard on every pair</text>
    <text x="859" y="501" font-size="12.5" font-weight="600" fill="#0f766e">Plaintext Jaccard (Ground Truth)</text>

    <!-- Row 2 -->
    <rect x="50" y="521" width="1100" height="46" fill="#ffffff"/>
    <text x="65" y="549" font-size="13" font-weight="700" fill="#1d4ed8">2. Is the signal real?</text>
    <text x="297" y="549" font-size="12.5" fill="#1e293b">Precision &amp; Recall (Sensitivity) at retrieving planted rare-disease case patients</text>
    <text x="859" y="549" font-size="12.5" font-weight="600" fill="#0f766e">Plaintext Jaccard</text>

    <!-- Row 3 -->
    <rect x="50" y="569" width="1100" height="46" fill="#f8fafc"/>
    <text x="65" y="597" font-size="13" font-weight="700" fill="#1d4ed8">3. What does it cost?</text>
    <text x="297" y="597" font-size="12.5" fill="#1e293b">KeyGen, encryption, &amp; query time; ciphertext size; scaling with patients N &amp; variants m</text>
    <text x="859" y="597" font-size="12.5" font-weight="700" fill="#b45309">MPC (MP-SPDZ) on same hardware</text>

    <!-- Row 4 -->
    <rect x="50" y="617" width="1100" height="46" fill="#ffffff"/>
    <text x="65" y="645" font-size="13" font-weight="700" fill="#1d4ed8">4. What leaks? (RQ2)</text>
    <text x="297" y="645" font-size="12.5" fill="#1e293b">Number of repeated 1-bit queries needed to infer membership/vectors vs. Query Budget B</text>
    <text x="859" y="645" font-size="12.5" font-weight="600" fill="#b91c1c">Unbounded Queries (No Budget)</text>

    <!-- Row 5 -->
    <rect x="50" y="665" width="1100" height="46" fill="#f8fafc"/>
    <text x="65" y="693" font-size="13" font-weight="700" fill="#1d4ed8">5. Is comparison fair?</text>
    <text x="297" y="693" font-size="12.5" fill="#1e293b">Threat models, collusion thresholds, &amp; network assumptions stated side by side</text>
    <text x="859" y="693" font-size="12.5" font-weight="600" fill="#334155">Explicit side-by-side table in paper</text>
  </g>
</svg>
"""

with open(os.path.join(_FIG, "3_dataset_and_experimental_plan.svg"), "w", encoding="utf-8") as f:
    f.write(svg_dataset)

# -------------------------------------------------------------------------
# DIAGRAM 4: SENSEI-FRIENDLY VISUAL GUIDE — HOW FHE WORKS ON GENOMIC VCF DATA
# -------------------------------------------------------------------------
svg_visual_guide = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 840" width="100%" height="100%" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <linearGradient id="bg4" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="100%" stop-color="#f1f5f9"/>
    </linearGradient>
    <filter id="sh4" x="-2%" y="-2%" width="104%" height="106%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.1"/>
    </filter>
    <marker id="arrD" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#1d4ed8"/>
    </marker>
  </defs>

  <rect width="1200" height="840" fill="url(#bg4)"/>

  <!-- Header -->
  <text x="600" y="38" text-anchor="middle" font-size="23" font-weight="700" fill="#0f172a">
    How BFV Homomorphic Encryption Works on Genomic Data (Concrete Example)
  </text>
  <text x="600" y="62" text-anchor="middle" font-size="14" fill="#475569">
    From Raw VCF Genotypes → Binary 0/1 Vectors → SIMD Slot Packing (N=8,192) → Encrypted Dot Product → 1-Bit Decision
  </text>

  <!-- STAGE 1: FROM VCF TO BINARY VECTOR -->
  <g filter="url(#sh4)">
    <rect x="35" y="85" width="1130" height="155" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
    <rect x="35" y="85" width="270" height="155" rx="10" fill="#e0f2fe"/>
    <text x="170" y="135" text-anchor="middle" font-size="16" font-weight="700" fill="#0369a1">STAGE 1</text>
    <text x="170" y="158" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0c4a6e">VCF to Binary Vector</text>
    <text x="170" y="180" text-anchor="middle" font-size="12" fill="#0369a1">(e.g., 104 JPT × 4,096 SNPs)</text>
    <text x="170" y="202" text-anchor="middle" font-size="11.5" fill="#0c4a6e">1 = Carrier (0/1 or 1/1)</text>
    <text x="170" y="218" text-anchor="middle" font-size="11.5" fill="#0c4a6e">0 = Normal Ref (0/0)</text>

    <text x="325" y="114" font-size="13" font-weight="700" fill="#0f172a">Example with 6 Rare Variant Loci (out of m = 4,096 loci on Chr 22):</text>
    <text x="325" y="142" font-size="13" font-family="Consolas, monospace" fill="#334155">Locus Position :   [ SNP_1 , SNP_2 , SNP_3 , SNP_4 , SNP_5 , SNP_6 , ... , SNP_4096 ]</text>
    <text x="325" y="168" font-size="13.5" font-family="Consolas, monospace" font-weight="700" fill="#15803d">Query Patient A:   [   1   ,   0   ,   1   ,   1   ,   0   ,   0   , ... ,    0     ]   → Norm |A| = 3</text>
    <text x="325" y="194" font-size="13.5" font-family="Consolas, monospace" font-weight="700" fill="#1d4ed8">Hosp. Patient B:   [   1   ,   1   ,   0   ,   1   ,   0   ,   0   , ... ,    0     ]   → Norm |B| = 3</text>
    <text x="325" y="222" font-size="12.5" fill="#475569">• Plaintext Truth: Both patients share mutations at SNP_1 and SNP_4  →  Shared variants ip = ⟨A,B⟩ = 2.</text>
  </g>

  <line x1="600" y1="240" x2="600" y2="265" stroke="#1d4ed8" stroke-width="2.5" marker-end="url(#arrD)"/>

  <!-- STAGE 2: SIMD SLOT PACKING IN BFV -->
  <g filter="url(#sh4)">
    <rect x="35" y="270" width="1130" height="150" rx="10" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
    <rect x="35" y="270" width="270" height="150" rx="10" fill="#dbeafe"/>
    <text x="170" y="320" text-anchor="middle" font-size="16" font-weight="700" fill="#1e40af">STAGE 2</text>
    <text x="170" y="343" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e3a8a">BFV SIMD Slot Packing</text>
    <text x="170" y="365" text-anchor="middle" font-size="12" fill="#1e40af">poly_modulus_degree = 8192</text>
    <text x="170" y="385" text-anchor="middle" font-size="11.5" fill="#1e3a8a">1 Patient = 1 Ciphertext (~422 KB)</text>

    <text x="325" y="298" font-size="13" font-weight="700" fill="#0f172a">Why SIMD Packing? Instead of 4,096 separate encryptions, all 4,096 SNPs fit inside ONE polynomial ciphertext:</text>
    <rect x="325" y="312" width="815" height="38" rx="6" fill="#eff6ff" stroke="#93c5fd"/>
    <text x="732" y="336" text-anchor="middle" font-size="13" font-family="Consolas, monospace" font-weight="700" fill="#1e3a8a">
      ct_A = Enc_pk( 1, 0, 1, 1, 0, 0, ..., 0 )   [8,192 parallel slots locked inside RLWE polynomial ring R_q]
    </text>
    <rect x="325" y="358" width="815" height="38" rx="6" fill="#eff6ff" stroke="#93c5fd"/>
    <text x="732" y="382" text-anchor="middle" font-size="13" font-family="Consolas, monospace" font-weight="700" fill="#1e3a8a">
      ct_B = Enc_pk( 1, 1, 0, 1, 0, 0, ..., 0 )   [Server sees ONLY random-looking polynomial coefficients]
    </text>
  </g>

  <line x1="600" y1="420" x2="600" y2="445" stroke="#1d4ed8" stroke-width="2.5" marker-end="url(#arrD)"/>

  <!-- STAGE 3: HOMOMORPHIC MULTIPLICATION & ROTATION SUM -->
  <g filter="url(#sh4)">
    <rect x="35" y="450" width="1130" height="175" rx="10" fill="#ffffff" stroke="#0d9488" stroke-width="2"/>
    <rect x="35" y="450" width="270" height="175" rx="10" fill="#ccfbf1"/>
    <text x="170" y="505" text-anchor="middle" font-size="16" font-weight="700" fill="#0f766e">STAGE 3</text>
    <text x="170" y="528" text-anchor="middle" font-size="13.5" font-weight="700" fill="#115e59">Encrypted Inner Product</text>
    <text x="170" y="550" text-anchor="middle" font-size="12" fill="#0f766e">1 Slot-wise Multiply +</text>
    <text x="170" y="568" font-size="12" fill="#0f766e">log₂(4096) = 12 Rotations</text>
    <text x="170" y="590" text-anchor="middle" font-size="11.5" font-weight="700" fill="#115e59">Runtime: ~102.2 ms / pair</text>

    <text x="325" y="478" font-size="13" font-weight="700" fill="#0f172a">Step 3a — Slot-by-Slot Multiplication (1 × 1 = 1 ONLY where BOTH patients carry the same mutation):</text>
    <text x="325" y="503" font-size="13" font-family="Consolas, monospace" font-weight="700" fill="#0f766e">
      ct_mult = ct_A × ct_B = Enc_pk( 1×1, 0×1, 1×0, 1×1, 0×0, 0×0 ) = Enc_pk( 1, 0, 0, 1, 0, 0 )
    </text>
    <text x="325" y="532" font-size="13" font-weight="700" fill="#0f172a">Step 3b — Folding Rotation Sum (Galois Keys shift and add slots until Slot 0 holds the total sum ip):</text>
    <text x="325" y="556" font-size="12.5" font-family="Consolas, monospace" fill="#334155">
      Rotate &amp; Add (shift by 1, 2, 4, ..., 2048)  →  Slot 0 accumulates:  1 + 0 + 0 + 1 + 0 + 0 = 2
    </text>
    <rect x="325" y="570" width="815" height="38" rx="6" fill="#f0fdfa" stroke="#5eead4"/>
    <text x="732" y="594" text-anchor="middle" font-size="13" font-family="Consolas, monospace" font-weight="700" fill="#0f766e">
      ct_ip = Enc_pk( [Slot 0: ip = 2], ... )   →  Exact count of shared mutations, still 100% encrypted!
    </text>
  </g>

  <line x1="600" y1="625" x2="600" y2="650" stroke="#1d4ed8" stroke-width="2.5" marker-end="url(#arrD)"/>

  <!-- STAGE 4: SIMILARITY FORMULA & 1-BIT THRESHOLD RELEASE -->
  <g filter="url(#sh4)">
    <rect x="35" y="655" width="1130" height="160" rx="10" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>
    <rect x="35" y="655" width="270" height="160" rx="10" fill="#ede9fe"/>
    <text x="170" y="705" text-anchor="middle" font-size="16" font-weight="700" fill="#5b21b6">STAGE 4</text>
    <text x="170" y="728" text-anchor="middle" font-size="13.5" font-weight="700" fill="#4c1d95">Division-Free Jaccard</text>
    <text x="170" y="748" text-anchor="middle" font-size="13.5" font-weight="700" fill="#4c1d95">&amp; 1-Bit Decryption</text>
    <text x="170" y="772" text-anchor="middle" font-size="11.5" fill="#5b21b6">Threshold p/q = 1/2 (50%)</text>

    <text x="325" y="683" font-size="13" font-weight="700" fill="#0f172a">Test if Jaccard J(A,B) = ip / (|A| + |B| − ip) ≥ 1/2  (i.e., p = 1, q = 2) WITHOUT Division:</text>
    <text x="325" y="710" font-size="13.5" font-family="Consolas, monospace" font-weight="700" fill="#6d28d9">
      ct_d = (p + q)·ct_ip − p·(ct_|A| + ct_|B|)  =  (1 + 2)·(2) − 1·(3 + 3)  =  6 − 6  =  0
    </text>
    <text x="325" y="738" font-size="13" fill="#1e293b">
      • Since d = 0 ≥ 0, the condition J(A,B) = 2 / (3 + 3 − 2) = 2/4 = 0.50 ≥ 0.50 is TRUE!
    </text>
    <rect x="325" y="752" width="815" height="44" rx="6" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5"/>
    <text x="732" y="779" text-anchor="middle" font-size="13.5" font-weight="700" fill="#15803d">
      Hospital Committee Jointly Decrypts ONLY the 1-Bit Decision:  b = 1 ("Similar Patient Found!")
    </text>
  </g>
</svg>
"""

with open(os.path.join(_FIG, "4_genomic_to_fhe_visual_guide.svg"), "w", encoding="utf-8") as f:
    f.write(svg_visual_guide)

print("Successfully generated all 4 SVG diagrams in figures/ directory.")
