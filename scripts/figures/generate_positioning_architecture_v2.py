#!/usr/bin/env python3
"""Two academic figures (SVG + 300-dpi PNG, 13.333 x 7.5 in, white background).

  figures/PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.{svg,png}
  figures/Two_Layer_Security_Architecture_v2_2026-12-04.{svg,png}

Content sources (checked by hand, see research_management/task_specs/FIG1_positioning_architecture_png.md):
  research_management/reports/security_refocus_proposal_v7_2026-12-01.md (sections 3a-3e, appendix C),
  CLAUDE.md sections 3-4 and 7, literature/notes/paper_review_{Shimizu2015,PRISM_Akkaya2025}_v2_2026-12-01.md,
  presentations/paper_review/Paper_Review_Shimizu_PRISM_v1_2026-12-02.pptx slides 18-20.

v2 (2026-12-04): review fixes F1-M1 (Shimizu output is a count via heuristic dummies, real TI values still decrypted),
  F1-m1 (adversary line), F1-m2 (per-record vs per-query terms; full depth not verified), F1-m3 (v = |x_i|; layer-2 role),
  F1-m4 (tau_min > 1/w_min; footnote after the same-case search).

Text is laid out here (glyph widths measured with the same font files the renderer uses), so every run has an
explicit x position and nothing depends on the SVG renderer's line breaking.

Run with an isolated environment that has cairosvg, Pillow and fontTools, e.g.
  ~/.venvs/doctoral-figures/bin/python scripts/figures/generate_positioning_architecture_v2.py
"""
import os
import sys
from xml.sax.saxutils import escape

import cairosvg
from fontTools.ttLib import TTFont
from PIL import Image, ImageFont
from PIL.PngImagePlugin import PngInfo

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, "figures")
FIG1 = "PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04"
FIG2 = "Two_Layer_Security_Architecture_v2_2026-12-04"

W, H = 960, 540            # viewBox units = points (13.333 in x 7.5 in)
PX_W, PX_H = 4000, 2250    # 300 dpi
MIN_FONT = 10.0            # projector-readable floor for body text (sub/superscripts excepted)

LIB = "/usr/share/fonts/truetype/liberation/"
DJV = "/usr/share/fonts/truetype/dejavu/"
FILES = {
    ("Liberation Sans", False, False): LIB + "LiberationSans-Regular.ttf",
    ("Liberation Sans", True, False): LIB + "LiberationSans-Bold.ttf",
    ("Liberation Sans", False, True): LIB + "LiberationSans-Italic.ttf",
    ("Liberation Sans", True, True): LIB + "LiberationSans-BoldItalic.ttf",
    ("DejaVu Sans", False, False): DJV + "DejaVuSans.ttf",
    ("DejaVu Sans", True, False): DJV + "DejaVuSans-Bold.ttf",
    ("DejaVu Sans", False, True): DJV + "DejaVuSans-Oblique.ttf",
    ("DejaVu Sans", True, True): DJV + "DejaVuSans-BoldOblique.ttf",
}
_PIL, _CMAP = {}, {}


def _pil(key):
    if key not in _PIL:
        _PIL[key] = ImageFont.truetype(FILES[key], 100)
    return _PIL[key]


def _has(family, ch):
    if family not in _CMAP:
        _CMAP[family] = set(TTFont(FILES[(family, False, False)]).getBestCmap().keys())
    return ord(ch) in _CMAP[family]


FORCE_DEJAVU = set("→←⊙⊕")


def family_for(ch):
    if ch in FORCE_DEJAVU:
        return "DejaVu Sans"
    return "Liberation Sans" if _has("Liberation Sans", ch) else "DejaVu Sans"


# ---------------------------------------------------------------- palette
INK = "#1E2329"
MUTED = "#4A5360"
SLATE = dict(fill="#F1F3F6", stroke="#8B95A3", head="#46505E", band="#DDE2E8")
AMBER = dict(fill="#FDF5E4", stroke="#D4A24C", head="#8A5A0B", band="#F7E4BC")
NAVY = dict(fill="#EDF2FA", stroke="#284B85", head="#1F3A68", band="#D3DEEF")
TEAL = dict(fill="#EAF5F3", stroke="#3D8A80", head="#245F58", band="#CFE7E3")
RED = "#9B2C2C"


# ---------------------------------------------------------------- rich text
def parse(markup, bold=False, italic=False):
    """**bold**, //italic//, _{sub}, ^{sup}. Returns [(char, bold, italic, shift)]."""
    out, i = [], 0
    while i < len(markup):
        if markup.startswith("**", i):
            bold = not bold
            i += 2
            continue
        if markup.startswith("//", i):
            italic = not italic
            i += 2
            continue
        if markup.startswith("_{", i) or markup.startswith("^{", i):
            shift = "sub" if markup[i] == "_" else "sup"
            j = markup.index("}", i)
            out += [(c, bold, italic, shift) for c in markup[i + 2:j]]
            i = j + 1
            continue
        out.append((markup[i], bold, italic, None))
        i += 1
    return out


SUB_SCALE = 0.75


def char_w(c, size):
    ch, b, it, shift = c
    s = size * (SUB_SCALE if shift else 1.0)
    if ch in (" ", " "):
        return _pil(("Liberation Sans", b, it)).getlength(" ") * s / 100
    return _pil((family_for(ch), b, it)).getlength(ch) * s / 100


def seq_w(chars, size):
    # group runs so kerning inside a run is measured like the renderer draws it
    total, run, key = 0.0, "", None
    for c in chars:
        ch, b, it, shift = c
        k = (family_for(ch) if ch not in (" ", " ") else "Liberation Sans", b, it, shift)
        if k != key and run:
            total += _pil(key[:3]).getlength(run) * size * (SUB_SCALE if key[3] else 1) / 100
            run = ""
        key = k
        run += " " if ch == " " else ch
    if run:
        total += _pil(key[:3]).getlength(run) * size * (SUB_SCALE if key[3] else 1) / 100
    return total


def wrap(chars, size, maxw):
    words, cur = [], []
    for c in chars:
        if c[0] == " ":
            if cur:
                words.append(cur)
            cur = []
        else:
            cur.append(c)
    if cur:
        words.append(cur)
    space = char_w((" ", False, False, None), size)
    lines, line, lw = [], [], 0.0
    for w in words:
        ww = seq_w(w, size)
        if line and lw + space + ww > maxw:
            lines.append(line)
            line, lw = list(w), ww
        else:
            if line:
                line.append((" ", False, False, None))
                lw += space
            line += w
            lw += ww
    if line:
        lines.append(line)
    return lines


class SVG:
    def __init__(self, title):
        self.title = title
        self.el = []
        self.min_font = 99.0

    def add(self, s):
        self.el.append(s)

    # ------------------------------------------------ text
    def line(self, x, y, chars, size, color=INK, anchor="start"):
        """Draw one pre-wrapped line; returns its width."""
        width = seq_w(chars, size)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        self.min_font = min(self.min_font, size)
        spans, cx, run, rkey, rx = [], x, "", None, x

        def flush():
            if not run.strip():
                return
            fam, b, it, shift = rkey
            s = size * (SUB_SCALE if shift else 1)
            dy = {"sub": 0.22 * size, "sup": -0.36 * size, None: 0}[shift]
            attrs = f'x="{rx:.2f}" y="{y + dy:.2f}" font-family="{fam}" font-size="{s:.2f}"'
            if b:
                attrs += ' font-weight="bold"'
            if it:
                attrs += ' font-style="italic"'
            spans.append(f"<tspan {attrs}>{escape(run)}</tspan>")

        for c in chars:
            ch, b, it, shift = c
            if ch in (" ", " "):
                flush()
                run, rkey = "", None
                cx += char_w(c, size)
                continue
            k = (family_for(ch), b, it, shift)
            if k != rkey:
                flush()
                run, rkey, rx = "", k, cx
            run += ch
            cx += char_w(c, size)
        flush()
        self.add(f'<text fill="{color}">{"".join(spans)}</text>')
        return width

    def text(self, x, y, markup, size, color=INK, anchor="start", bold=False, italic=False):
        return self.line(x, y, parse(markup, bold, italic), size, color, anchor)

    def para(self, x, y, w, markup, size=10.5, color=INK, lh=1.24, bullet=None, bold=False, anchor="start"):
        """Wrapped paragraph; y is the first baseline. Returns the baseline after the last line."""
        indent = 0.0
        if bullet:
            indent = size * 0.85
            self.text(x, y, bullet, size, color)
        lines = wrap(parse(markup, bold), size, w - indent)
        for ln in lines:
            if anchor == "middle":
                self.line(x + w / 2, y, ln, size, color, "middle")
            else:
                self.line(x + indent, y, ln, size, color)
            y += size * lh
        return y

    def measure_para(self, w, markup, size=10.5, lh=1.24, bullet=None, bold=False):
        indent = size * 0.85 if bullet else 0
        return len(wrap(parse(markup, bold), size, w - indent)) * size * lh

    # ------------------------------------------------ shapes
    def rect(self, x, y, w, h, fill="none", stroke=INK, sw=0.8, rx=4, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def arrow(self, pts, color=MUTED, sw=1.2, head=6.5, dash=None, both=False):
        d = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{da}/>')
        ends = [(pts[-2], pts[-1])] + ([(pts[1], pts[0])] if both else [])
        for (ax, ay), (bx, by) in ends:
            import math
            ang = math.atan2(by - ay, bx - ax)
            p1 = (bx - head * math.cos(ang) + head * 0.45 * math.sin(ang),
                  by - head * math.sin(ang) - head * 0.45 * math.cos(ang))
            p2 = (bx - head * math.cos(ang) - head * 0.45 * math.sin(ang),
                  by - head * math.sin(ang) + head * 0.45 * math.cos(ang))
            self.add(f'<polygon points="{bx:.2f},{by:.2f} {p1[0]:.2f},{p1[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}" fill="{color}"/>')

    def badge(self, x_right, y_top, label="PLANNED", color=NAVY["head"], size=10):
        w = seq_w(parse(label, True), size) + 10
        self.rect(x_right - w, y_top, w, size + 5, fill="#FFFFFF", stroke=color, sw=0.9, rx=3)
        self.text(x_right - w / 2, y_top + size + 0.6, label, size, color, "middle", bold=True)
        return w

    def svg(self):
        body = "\n".join(self.el)
        return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" width="13.333in" height="7.5in" viewBox="0 0 {W} {H}">\n'
                f"<title>{escape(self.title)}</title>\n"
                f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>\n{body}\n</svg>\n')


def card(s, x, y, w, h, pal, title, bullets, size=10.5, title_size=11.5, badge=None, check=None, gap=2.5):
    """Card with a tinted header strip and bullet list. Returns content bottom (for overflow checks)."""
    s.rect(x, y, w, h, fill=pal["fill"], stroke=pal["stroke"], sw=0.9)
    head_lines = wrap(parse(title, True), title_size, w - 16 - (70 if badge else 0))
    hh = 7 + len(head_lines) * title_size * 1.2
    s.add(f'<path d="M{x + 0.45:.2f},{y + hh:.2f} L{x + 0.45:.2f},{y + 4:.2f} Q{x + 0.45:.2f},{y + 0.45:.2f} '
          f'{x + 4:.2f},{y + 0.45:.2f} L{x + w - 4:.2f},{y + 0.45:.2f} Q{x + w - 0.45:.2f},{y + 0.45:.2f} '
          f'{x + w - 0.45:.2f},{y + 4:.2f} L{x + w - 0.45:.2f},{y + hh:.2f} Z" fill="{pal["band"]}"/>')
    s.add(f'<line x1="{x:.2f}" y1="{y + hh:.2f}" x2="{x + w:.2f}" y2="{y + hh:.2f}" stroke="{pal["stroke"]}" stroke-width="0.6"/>')
    ty = y + 3 + title_size
    for ln in head_lines:
        s.line(x + 8, ty, ln, title_size, pal["head"])
        ty += title_size * 1.2
    if badge:
        s.badge(x + w - 6, y + 4, badge, pal["head"])
    by = y + hh + 5 + size
    for b in bullets:
        by = s.para(x + 8, by, w - 16, b, size, INK, bullet="•") + gap
    bottom = by - size - gap + size * 0.35
    if bottom > y + h - 2:
        print(f"WARNING overflow in card '{title[:40]}': content to {bottom:.1f}, box ends {y + h:.1f}", file=sys.stderr)
    if check is not None:
        check.append((title, bottom, y + h))
    return bottom


def tier_label(s, x, y, w, h, pal, lines):
    s.rect(x, y, w, h, fill=pal["band"], stroke=pal["stroke"], sw=0.9)
    total = sum(sz * 1.25 for _, sz, _ in lines)
    ty = y + (h - total) / 2 + lines[0][1]
    for txt, sz, bold in lines:
        s.para(x + 4, ty, w - 8, txt, sz, pal["head"], bold=bold, anchor="middle")
        ty += sz * 1.25 * max(1, len(wrap(parse(txt, bold), sz, w - 8)))


# ================================================================= FIGURE 1
def figure1():
    s = SVG("Research Positioning: From Prior Art to End-to-End Security Contribution")
    s.text(W / 2, 28, "Research Positioning: From Prior Art to End-to-End Security Contribution", 19, INK, "middle", bold=True)
    s.text(W / 2, 44, "Encrypted search for genetically similar rare-disease patients (shared rare variants) across hospitals: "
                      "genomic similarity is the object; security is the contribution", 11, MUTED, "middle", italic=True)

    LX, LW = 18, 112          # tier label column
    CX, CW = 140, 802         # content area
    gapx = 8

    # ---- Tier 1: prior art
    y1, h1 = 54, 142
    tier_label(s, LX, y1, LW, h1, SLATE, [("Tier 1", 12, True), ("Prior art", 12, True), ("cited, not claimed", 10.5, False)])
    cw = (CW - 3 * gapx) / 4
    t1 = [
        ("Shimizu et al., BMC Bioinf. 2015",
         ["Division-free Tversky / Jaccard threshold offset Z_{i}",
          "Server recomputes |q|; match count via heuristic dummies (the user still decrypts real TĪ values)",
          "Two-party additive HE; chemical fingerprints",
          "Leakage analysis assumes θ ≥ 0.7"]),
        ("EdalatNejad et al., PoPETs 2023",
         ["Randomised binary check of the query in BFV, without zero-knowledge proofs",
          "Server-side recomputation of |q|",
          "BFV vs additive-HE cost comparison (PSI-CA)"]),
        ("PRISM: Akkaya et al., Bioinformatics 2025",
         ["Rare-disease VCF analysis; BFV in OpenFHE with a joint key (public code: N-of-N)",
          "Per-locus variant filter in families or affected / unaffected cohorts",
          "Plaintext output to the researcher, protected by governance"]),
        ("Mouchet et al., PoPETs 2021",
         ["Multiparty RLWE homomorphic encryption",
          "Collective key generation without a trusted dealer",
          "Enc2Share: decryption into additive secret shares"]),
    ]
    for k, (title, bl) in enumerate(t1):
        card(s, CX + k * (cw + gapx), y1, cw, h1, SLATE, title, bl, size=10.2, title_size=10.8, gap=1.5)

    # arrow tier1 -> tier2
    s.arrow([(CX + CW / 2, y1 + h1 + 2), (CX + CW / 2, y1 + h1 + 15)], MUTED, 1.4)

    # ---- Tier 2: remaining gaps
    y2, h2 = 210, 116
    tier_label(s, LX, y2, LW, h2, AMBER, [("Tier 2", 12, True), ("Two remaining gaps", 12, True),
                                          ("to our knowledge", 10.5, False)])
    cw2 = (CW - gapx) / 2
    card(s, CX, y2, cw2, h2, AMBER, "Layer 1 · Protocol security (who sees what inside the system)",
         ["PRISM-style analysis opens plaintext; it relies on governance.",
          "Not found in the literature reviewed so far: a multi-hospital composition that enforces the query policy "
          "inside MPC without opening Z_{i} or |q|, while bounding partial-decryption leakage (IND-CPA^{D}).",
          "The building blocks exist (Enc2Share, query budget, private SNP Jaccard); the open point is their composition."],
         size=10.3, title_size=11.2, gap=1.5)
    card(s, CX + cw2 + gapx, y2, cw2, h2, AMBER, "Layer 2 · Answer-side security (what the released bit reveals)",
         ["Even 1 bit leaks under repeated queries in the rare-variant regime (small τ, LD, relatives); "
          "Shimizu's analysis assumed θ ≥ 0.7, where hits are rare.",
          "Policy floors (w_{min}, τ_{min}, B) trade the attacker's required prior knowledge r_{min} against a "
          "utility blind spot: records with v < τ·w_{min} (v = |x_{i}|) can never match.",
          "τ_{min} (> 1/w_{min}) blocks only probes sharing ≤ 1 locus; floors raise the attack cost, they do not close leakage."],
         size=10.3, title_size=11.2, gap=1.5)

    s.arrow([(CX + CW / 2, y2 + h2 + 2), (CX + CW / 2, y2 + h2 + 15)], MUTED, 1.4)

    # ---- Tier 3: contributions (planned)
    y3, h3 = 339, 163
    tier_label(s, LX, y3, LW, h3, NAVY, [("Tier 3", 12, True), ("PhD contributions", 12, True),
                                         ("all PLANNED", 10.5, False)])
    cw3 = (CW - 2 * gapx) / 3
    card(s, CX, y3, cw3, h3, NAVY, "Year 1 Short Paper",
         ["Single-key BFV, depth-1 circuit for Z_{i}, |q| and the binary check γ; policy checked by the key holder",
          "Cost and implementation lessons: mask m_{j} = 0 on unused slots, noise-safe check order (r⊙q)⊙(q − m), aligned slot layout",
          "Cost compared with an additive-HE (Paillier) baseline on 1000 Genomes chr22 rare variants",
          "Honest limit: the key-holding hospital learns c_{i} = ⟨q,\u00a0x_{i}⟩, |q| and much of q"],
         size=10.1, title_size=11.5, badge="PLANNED", gap=1.2)
    card(s, CX + cw3 + gapx, y3, cw3, h3, NAVY, "Year 1 Main Journal",
         ["3-hospital protocol (3-of-3 joint key) for an ideal functionality F_{SPQ}, with a semi-honest simulation proof sketch",
          "Noise flooding against IND-CPA^{D}, sized for Q = B(N+1+k) Enc2Share calls",
          "Query policy and 1-bit sign test enforced in dishonest-majority MPC (MP-SPDZ)",
          "Repeated-query and LD leakage measured on 1000 Genomes + ClinVar; cost vs a pure-MPC baseline (LAN / WAN)"],
         size=10.1, title_size=11.5, badge="PLANNED", gap=1.2)
    card(s, CX + 2 * (cw3 + gapx), y3, cw3, h3, NAVY, "Years 2–3",
         ["Access-pattern leakage of sub-linear LSH indexing",
          "DP-SVT inside MPC (beyond a fixed budget B)",
          "Leakage through relatives (kinship)",
          "t-of-M threshold keys that tolerate hospital dropout",
          "Fully malicious clients (lattice ZK-PoK), or an SoK survey"],
         size=10.1, title_size=11.5, badge="PLANNED", gap=1.2)

    # ---- footer
    s.add(f'<line x1="{LX}" y1="507" x2="{CX + CW}" y2="507" stroke="#C5CBD3" stroke-width="0.6"/>')
    s.para(LX, 520, CX + CW - LX,
           "Gaps are to our knowledge (not found in the literature reviewed so far; closest same-case work, PatDiscover 2025 and "
           "Jagadeesh et al. 2019, matches clinical attributes or phenotypes). PLANNED = not yet built, measured or proven. "
           "Also cited, not claimed: Essex 2019 (offset); Salem et al. 2019, Pratapa & Essex 2024 (1-bit release); "
           "Raisaro et al. 2017 (query budget); SQUiD 2024 (both sides encrypted).",
           10, MUTED, lh=1.2)
    return s


# ================================================================= FIGURE 2
def figure2():
    title = "Two-Layer End-to-End Security Architecture for Cross-Hospital Rare-Disease Similar-Patient Search"
    s = SVG(title)
    s.text(W / 2, 28, title, 17.5, INK, "middle", bold=True)
    s.text(W / 2, 45, "Design of the Year 1 Main Journal: PLANNED, not yet built, measured or proven", 11, MUTED, "middle", italic=True)

    top, lh = 62, 336
    # ---- columns: clinician | cloud | layer 1 | layer 2
    cx, cw = 16, 142
    ux, uw = 186, 212
    lx, lw = 452, 272
    rx, rw = 760, 184
    cy, ch = top + 34, 212
    uy, uh = top + 34, 212

    card(s, cx, cy, cw, ch, SLATE, "Querying clinician",
         ["Holds the query q\u00a0∈\u00a0{0,1}^{L}",
          "Sends ⟦q⟧ under the joint public key; sends no norm",
          "Threshold τ = a/b is public",
          "Threat: may be malicious in its choice of q values (malformed ciphertexts: Years 2–3)",
          "Receives only the released bit"],
         size=10.2, title_size=11.5, gap=1.5)

    card(s, ux, uy, uw, uh, SLATE, "Untrusted cloud",
         ["Sees only ciphertexts (IND-CPA, RLWE)",
          "Per record (BFV, depth 1): ⟦Z_{i}⟧\u00a0=\u00a0(a+b)⟦⟨q,\u00a0x_{i}⟩⟧ −\u00a0a(⟦|q|⟧\u00a0+\u00a0⟦|x_{i}|⟧); ⟦|x_{i}|⟧ broadcast offline by the data owner",
          "Once per query: ⟦|q|⟧ recomputed from ⟦q⟧ by the server",
          "Once per query: ⟦γ⟧ = masked binary check, k checks, with coins r from the committee (never chosen by the cloud)"],
         size=10.2, title_size=11.5, gap=1.5)

    # ---- layer 1 container
    s.rect(lx, top, lw, lh, fill="#F7F9FD", stroke=NAVY["stroke"], sw=1.4, rx=6)
    s.text(lx + 10, top + 18, "LAYER 1 · Protocol security", 13, NAVY["head"], bold=True)
    s.badge(lx + lw - 8, top + 6, "PLANNED", NAVY["head"])
    s.para(lx + 10, top + 34, lw - 20, "Committee of 3 hospitals H_{1}, H_{2}, H_{3}; 3-of-3 joint key (collective key "
           "generation, no trusted dealer)", 10.3, MUTED)
    ix, iw = lx + 10, lw - 20
    b1y, b1h = top + 62, 72
    card(s, ix, b1y, iw, b1h, NAVY, "① Public coins for the binary check",
         ["Each hospital commits to a seed and opens it after ⟦q⟧ arrives: r = PRG(⊕ seeds), sent to the cloud"],
         size=10.2, title_size=10.8)
    b2y, b2h = b1y + b1h + 8, 88
    card(s, ix, b2y, iw, b2h, NAVY, "② Enc2Share (decryption into shares)",
         ["Each hospital adds its own uniform mask over all of R_{t} inside Enc2Share",
          "Noise flooding sized for Q = B(N+1+k) calls; likely n = 16384 (full depth and n not yet verified)"],
         size=10.2, title_size=10.8, gap=1.2)
    b3y = b2y + b2h + 8
    b3h = top + lh - 10 - b3y
    card(s, ix, b3y, iw, b3h, NAVY, "③ 3-party MPC, dishonest majority (MP-SPDZ)",
         ["Secure even if 2 of the 3 hospitals collude",
          "Enforces γ = 0 and w_{min} ≤ |q| ≤ w_{max}",
          "Enforces τ ≥ τ_{min} and the query budget B",
          "Sign test b_{i} = I(Z_{i} ≥ 0) on secret shares"],
         size=10.2, title_size=10.8, gap=1.2)

    # ---- layer 2 container
    s.rect(rx, top, rw, lh, fill="#F5FAF9", stroke=TEAL["stroke"], sw=1.4, rx=6)
    s.text(rx + 10, top + 18, "LAYER 2 ·", 13, TEAL["head"], bold=True)
    s.badge(rx + rw - 8, top + 6, "PLANNED", TEAL["head"])
    s.text(rx + 10, top + 35, "Answer-side security", 13, TEAL["head"], bold=True)
    s.text(rx + 10, top + 49, "MPC output gate + offline audit", 10, MUTED, italic=True)
    r1y, r1h = top + 56, 108
    card(s, rx + 10, r1y, rw - 20, r1h, TEAL, "Controlled 1-bit release",
         ["Mode A: B_{OR} = OR of all b_{i}; 1 bit per query (cohort)",
          "Mode B: b_{i} per candidate; reveals the index i",
          "Z_{i} and |q| are never opened"],
         size=10.2, title_size=10.8, gap=1.2)
    r2y = r1y + r1h + 8
    card(s, rx + 10, r2y, rw - 20, top + lh - 10 - r2y, TEAL, "Repeated-query audit",
         ["Prior knowledge r_{min} vs utility blind spot (v < τ·w_{min}, v = |x_{i}|)",
          "Effects of LD and relatives",
          "Budget B (Year 1) → DP-SVT inside MPC (Years 2–3)"],
         size=10.2, title_size=10.8, gap=1.2)

    # ---- arrows and labels
    g1 = (cx + cw + ux) / 2
    ay = uy + 62
    s.arrow([(cx + cw, ay), (ux, ay)], INK, 1.3)
    s.text(g1, ay - 18, "⟦q⟧,", 10.5, INK, "middle", bold=True)
    s.text(g1, ay - 5, "τ", 10.5, INK, "middle", bold=True)

    g2 = (ux + uw + lx) / 2
    ay3 = b1y + 40
    s.arrow([(lx, ay3), (ux + uw, ay3)], NAVY["head"], 1.1, dash="4 2.5")
    s.text(g2, ay3 - 5, "coins r", 10.5, NAVY["head"], "middle", bold=True)
    ay2 = b2y + 58
    s.arrow([(ux + uw, ay2), (lx, ay2)], INK, 1.3)
    s.text(g2, ay2 - 31, "⟦Z_{i}⟧,", 10.5, INK, "middle", bold=True)
    s.text(g2, ay2 - 18, "⟦|q|⟧,", 10.5, INK, "middle", bold=True)
    s.text(g2, ay2 - 5, "⟦γ⟧", 10.5, INK, "middle", bold=True)

    g3 = (lx + lw + rx) / 2
    ay4 = b3y + 52
    s.arrow([(lx + lw, ay4), (rx, ay4)], INK, 1.3)
    s.text(g3, ay4 - 18, "[b_{i}]", 10.5, INK, "middle", bold=True)
    s.text(g3, ay4 - 5, "shares", 10, INK, "middle")

    # offline database upload, hospitals -> cloud
    oy = top + lh + 17
    s.arrow([(lx + 40, top + lh), (lx + 40, oy), (ux + uw / 2, oy), (ux + uw / 2, uy + uh)], MUTED, 1.0, dash="3 2.5")
    s.text(ux + uw / 2 + 8, oy - 4, "offline: hospitals upload ⟦x_{i}⟧, ⟦|x_{i}|⟧", 10, MUTED)

    # released bit, layer 2 -> clinician, routed below everything
    by_ = top + lh + 40
    s.arrow([(rx + rw / 2, top + lh), (rx + rw / 2, by_), (cx + cw / 2, by_), (cx + cw / 2, cy + ch)], TEAL["head"], 1.6)
    s.text((lx + lw + rx) / 2 - 10, by_ - 5, "released: 1 bit (B_{OR} or b_{i}), within budget B", 10.5, TEAL["head"], "end", bold=True)

    # ---- trust line + single-key note
    s.para(16, 466, 928,
           "Adversaries (semi-honest in running the protocol; the clinician may still choose adversarial q values, which the query "
           "policy filters): the cloud, the clinician, up to 2 hospitals, and coalitions up to cloud + clinician + 2 hospitals. "
           "Collusion of all 3 hospitals is outside the model (they could decrypt q).",
           10.2, MUTED, lh=1.2)
    s.rect(16, 490, 928, 34, fill="#FBF1F1", stroke="#C98A8A", sw=0.9, rx=4)
    s.para(26, 511, 908,
           "**Single-key baseline (Year 1 Short Paper):** one hospital decrypts Z_{i} (learns c_{i} = ⟨q, x_{i}⟩, |q| and much "
           "of q) → addressed by the 3-hospital committee above (PLANNED).", 10.8, RED, lh=1.25)
    return s


def render(s, name):
    svg_path = os.path.join(OUT_DIR, name + ".svg")
    png_path = os.path.join(OUT_DIR, name + ".png")
    data = s.svg()
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(data)
    tmp = png_path + ".tmp.png"
    cairosvg.svg2png(bytestring=data.encode("utf-8"), write_to=tmp, output_width=PX_W, output_height=PX_H,
                     background_color="white")
    im = Image.open(tmp).convert("RGB")
    info = PngInfo()
    info.add_text("Title", s.title)
    info.add_text("Author", "avip")
    im.save(png_path, dpi=(300, 300), pnginfo=info, optimize=True)
    os.remove(tmp)
    if s.min_font < MIN_FONT:
        print(f"WARNING {name}: smallest body font {s.min_font} pt < {MIN_FONT}", file=sys.stderr)
    print(f"wrote {os.path.relpath(svg_path, ROOT)} and {os.path.relpath(png_path, ROOT)} "
          f"({im.size[0]}x{im.size[1]} px, min font {s.min_font} pt)")


if __name__ == "__main__":
    render(figure1(), FIG1)
    render(figure2(), FIG2)
