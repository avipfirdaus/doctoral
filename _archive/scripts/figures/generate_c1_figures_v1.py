#!/usr/bin/env python3
"""C1 figures F1-F4 (SVG + PDF + 300-dpi PNG at print size) read straight from accepted results.

WP5a (brief research_management/task_specs/WP5a_C1_figures_tables.md). All numbers come from the same extraction code
as the tables (generate_c1_tables_v1.extract); nothing is typed by hand. Each plotted value, with its source, is written
to <tables dir>/c1_figures_numbers.json, and the captions to <tables dir>/C1_figure_captions.{md,tex}.

  F1 figures/C1_Architecture_Threat_Model_v1_<date>   two columns (7.16 in)
  F2 figures/C1_Retrieval_AUC_Youden_v1_<date>        two columns
  F3 figures/C1_Cost_per_Query_vs_N_v1_<date>         two columns
  F4 figures/C1_Keyholder_Leakage_v1_<date>           two columns

Black-and-white readable (grey levels, markers, dash patterns, hatching); smallest font 8 pt at print size;
every text box is checked against the canvas and against every other text box (the run stops on an overlap).
Labels: REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in.

Run with the isolated figure environment (cairosvg, Pillow, fontTools), one thread, low priority:
  OMP_NUM_THREADS=1 nice -n 19 ~/.venvs/doctoral-figures/bin/python -I scripts/figures/generate_c1_figures_v1.py
Re-measured timing runs: --bfv-timing <csv> [--bfv-json <json>] and --paillier-json <json>.
"""
import argparse
import datetime
import hashlib
import io
import json
import math
import os
import sys
from xml.sax.saxutils import escape

os.environ.setdefault("SOURCE_DATE_EPOCH", "1796515200")      # fixed PDF creation date 2026-12-06T00:00:00Z (deterministic)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import generate_c1_tables_v1 as tables                       # noqa: E402  (shared extraction + input defaults)

import cairosvg                                               # noqa: E402
from fontTools.ttLib import TTFont                            # noqa: E402
from PIL import Image, ImageFont                              # noqa: E402
from PIL.PngImagePlugin import PngInfo                        # noqa: E402

ROOT = tables.ROOT
DATE, VERSION = tables.DATE, tables.VERSION
TIERS, LS, T_MAIN = tables.TIERS, tables.LS, tables.T_MAIN
W2 = 7.16 * 72            # two-column width in pt
MIN_FONT = 8.0
DPI = 300
LABEL = tables.LABEL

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
FORCE_DEJAVU = set("→←⟦⟧⟨⟩∑∈≤≥⊥⋁")


def _pil(key):
    if key not in _PIL:
        _PIL[key] = ImageFont.truetype(FILES[key], 100)
    return _PIL[key]


def family_for(ch):
    if ch in FORCE_DEJAVU:
        return "DejaVu Sans"
    if "Liberation Sans" not in _CMAP:
        _CMAP["Liberation Sans"] = set(TTFont(FILES[("Liberation Sans", False, False)]).getBestCmap())
    return "Liberation Sans" if ord(ch) in _CMAP["Liberation Sans"] else "DejaVu Sans"


INK, MUTED = "#000000", "#404040"
G1, G2, G3, G4 = "#1A1A1A", "#5E5E5E", "#9A9A9A", "#D0D0D0"     # grey levels for B/W printing
SUB = 0.72


# ---------------------------------------------------------------- rich text: **bold**, _{sub}, ^{sup}
def parse(markup, bold=False):
    out, i = [], 0
    while i < len(markup):
        if markup.startswith("**", i):
            bold = not bold
            i += 2
            continue
        if markup.startswith("_{", i) or markup.startswith("^{", i):
            shift = "sub" if markup[i] == "_" else "sup"
            j = markup.index("}", i)
            out += [(c, bold, shift) for c in markup[i + 2:j]]
            i = j + 1
            continue
        out.append((markup[i], bold, None))
        i += 1
    return out


def runs(chars):
    """Group characters into runs of equal (family, bold, shift)."""
    out = []
    for ch, b, sh in chars:
        fam = "Liberation Sans" if ch == " " else family_for(ch)
        key = (fam, b, sh)
        if out and out[-1][0] == key:
            out[-1][1] += ch
        else:
            out.append([key, ch])
    return out


def text_w(markup, size, bold=False):
    return sum(_pil((k[0], k[1], False)).getlength(s) * size * (SUB if k[2] else 1) / 100
               for k, s in runs(parse(markup, bold)))


class Fig:
    def __init__(self, name, w, h, title):
        self.name, self.w, self.h, self.title = name, w, h, title
        self.el, self.boxes, self.min_font = [], [], 99.0
        self.defs = []
        self.errors = []

    def add(self, s):
        self.el.append(s)

    # -------------------------------------------- text
    def text(self, x, y, markup, size=8.0, anchor="start", bold=False, color=INK, rotate=None, tag=None, check=True):
        w = text_w(markup, size, bold)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        self.min_font = min(self.min_font, size)
        spans, cx = [], x0
        for (fam, b, sh), s in runs(parse(markup, bold)):
            fs = size * (SUB if sh else 1)
            dy = {"sub": 0.24 * size, "sup": -0.38 * size, None: 0.0}[sh]
            attrs = f'x="{cx:.2f}" y="{y + dy:.2f}" font-family="{fam}" font-size="{fs:.2f}"'
            if b:
                attrs += ' font-weight="bold"'
            spans.append(f"<tspan {attrs}>{escape(s)}</tspan>")
            cx += _pil((fam, b, False)).getlength(s) * fs / 100
        g = f'<text fill="{color}" xml:space="preserve">' + "".join(spans) + "</text>"
        if rotate is not None:
            g = f'<g transform="rotate({rotate} {x:.2f} {y:.2f})">' + g + "</g>"
            # rotate(-90) about (x, y): the run's horizontal extent [x0, x0 + w] becomes vertical [y - (x0+w-x), y - (x0-x)]
            bb = (x - 0.78 * size, y - (x0 + w - x), x + 0.24 * size, y - (x0 - x))
        else:
            bb = (x0, y - 0.78 * size, x0 + w, y + 0.24 * size)
        self.add(g)
        if check:
            self.boxes.append((bb, markup, tag))
        return w

    def para(self, x, y, markup, size, maxw, lead=1.22, **kw):
        """Greedy word wrap on measured widths; returns the y after the last line."""
        words, lines, cur = markup.split(" "), [], ""
        for wd in words:
            t = (cur + " " + wd) if cur else wd
            if cur and text_w(t, size, kw.get("bold", False)) > maxw:
                lines.append(cur)
                cur = wd
            else:
                cur = t
        if cur:
            lines.append(cur)
        for i, ln in enumerate(lines):
            self.text(x, y + i * size * lead, ln, size, **kw)
        return y + len(lines) * size * lead

    def inside(self, n0, box, pad=1.0):
        """Every text box drawn since index n0 must lie inside box (x0, y0, x1, y1)."""
        for (x0, y0, x1, y1), m, _ in self.boxes[n0:]:
            if x0 < box[0] + pad or y0 < box[1] + pad or x1 > box[2] - pad or y1 > box[3] - pad:
                self.errors.append(f"text outside its box: {m!r}")

    # -------------------------------------------- shapes
    def rect(self, x, y, w, h, fill="none", stroke=INK, sw=0.6, rx=0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def line(self, x1, y1, x2, y2, stroke=INK, sw=0.6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" '
                 f'stroke-width="{sw}"{d}/>')

    def poly(self, pts, stroke=INK, sw=0.9, dash=None, fill="none"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        self.add(f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d} '
                 f'stroke-linejoin="round"/>')

    def arrow(self, pts, sw=0.8, dash=None, head=4.0):
        self.poly(pts, sw=sw, dash=dash)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        a = math.atan2(y2 - y1, x2 - x1)
        p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
        p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
        self.add(f'<polygon points="{x2:.2f},{y2:.2f} {p1[0]:.2f},{p1[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}" fill="{INK}"/>')

    def marker(self, kind, x, y, r=2.6, fill=INK):
        if kind == "circle":
            self.add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.6"/>')
        elif kind == "square":
            self.rect(x - r * 0.9, y - r * 0.9, 1.8 * r, 1.8 * r, fill=fill, sw=0.6)
        elif kind == "triangle":
            self.add(f'<polygon points="{x:.2f},{y - r * 1.15:.2f} {x - r:.2f},{y + r * 0.75:.2f} {x + r:.2f},'
                     f'{y + r * 0.75:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.6"/>')
        elif kind == "diamond":
            self.add(f'<polygon points="{x:.2f},{y - r * 1.2:.2f} {x + r:.2f},{y:.2f} {x:.2f},{y + r * 1.2:.2f} '
                     f'{x - r:.2f},{y:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.6"/>')
        elif kind == "cross":
            self.line(x - r, y - r, x + r, y + r, sw=0.9)
            self.line(x - r, y + r, x + r, y - r, sw=0.9)

    def hatch(self, pid="hatch", spacing=2.6):
        if pid not in [d[0] for d in self.defs]:
            self.defs.append((pid, f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{spacing}" '
                                   f'height="{spacing}" patternTransform="rotate(45)"><rect width="{spacing}" '
                                   f'height="{spacing}" fill="white"/><line x1="0" y1="0" x2="0" y2="{spacing}" '
                                   f'stroke="{INK}" stroke-width="0.7"/></pattern>'))
        return f"url(#{pid})"

    # -------------------------------------------- output
    def svg(self):
        defs = "<defs>" + "".join(d[1] for d in self.defs) + "</defs>" if self.defs else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w:.2f}pt" height="{self.h:.2f}pt" '
                f'viewBox="0 0 {self.w:.2f} {self.h:.2f}">\n<title>{escape(self.title)}</title>\n{defs}\n'
                f'<rect width="100%" height="100%" fill="white"/>\n' + "\n".join(self.el) + "\n</svg>\n")

    def check(self):
        errs = list(self.errors)
        for (x0, y0, x1, y1), m, _ in self.boxes:
            if x0 < 0.5 or y0 < 0.5 or x1 > self.w - 0.5 or y1 > self.h - 0.5:
                errs.append(f"text outside canvas: {m!r} {x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f}")
        bs = self.boxes
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                a, b = bs[i][0], bs[j][0]
                if a[0] < b[2] - 0.3 and b[0] < a[2] - 0.3 and a[1] < b[3] - 0.3 and b[1] < a[3] - 0.3:
                    errs.append(f"text overlap: {bs[i][1]!r} / {bs[j][1]!r}")
        if self.min_font < MIN_FONT:
            errs.append(f"font {self.min_font} pt < {MIN_FONT} pt")
        return errs


class FixedDatePDF(cairosvg.surface.PDFSurface):
    """cairo stamps the wall-clock time as /CreationDate (SOURCE_DATE_EPOCH is ignored by this cairo build);
    pin creation date, title and author so that two runs give byte-identical PDFs."""

    def _create_surface(self, width, height):
        surf, w_, h_ = super()._create_surface(width, height)
        import cairocffi
        stamp = datetime.datetime.fromtimestamp(int(os.environ["SOURCE_DATE_EPOCH"]), datetime.timezone.utc)
        surf.set_metadata(cairocffi.PDF_METADATA_CREATE_DATE, stamp.strftime("%Y-%m-%dT%H:%M:%S+00:00"))
        surf.set_metadata(cairocffi.PDF_METADATA_TITLE, self._title)
        surf.set_metadata(cairocffi.PDF_METADATA_AUTHOR, "avip")
        return surf, w_, h_


def write_pdf(svg_text, path, title):
    FixedDatePDF._title = title
    with open(path, "wb") as fh:
        FixedDatePDF.convert(bytestring=svg_text.encode("utf-8"), write_to=fh)


def render(fig, out_dir):
    errs = fig.check()
    if errs:
        sys.exit(f"{fig.name}: layout check failed:\n  " + "\n  ".join(errs))
    data = fig.svg()
    base = os.path.join(ROOT, out_dir, fig.name)
    with open(base + ".svg", "w", encoding="utf-8") as f:
        f.write(data)
    write_pdf(data, base + ".pdf", fig.title)
    px_w = round(fig.w / 72 * DPI)
    png = cairosvg.svg2png(bytestring=data.encode("utf-8"), output_width=px_w, background_color="white")
    im = Image.open(io.BytesIO(png)).convert("RGB")
    info = PngInfo()
    info.add_text("Title", fig.title)
    info.add_text("Author", "avip")
    im.save(base + ".png", dpi=(DPI, DPI), pnginfo=info, optimize=True)
    return {ext: tables.sha256(os.path.relpath(base + "." + ext, ROOT)) for ext in ("svg", "pdf", "png")} | {
        "size_in": [round(fig.w / 72, 3), round(fig.h / 72, 3)], "png_px": list(im.size),
        "min_font_pt": fig.min_font, "text_boxes_checked": len(fig.boxes)}


# ---------------------------------------------------------------- axes helpers
class Axes:
    def __init__(self, fig, x, y, w, h, xr, yr, xlog=False, ylog=False):
        self.f, self.x, self.y, self.w, self.h = fig, x, y, w, h
        self.xr, self.yr, self.xlog, self.ylog = xr, yr, xlog, ylog

    def _t(self, v, r, log):
        if log:
            return (math.log10(v) - math.log10(r[0])) / (math.log10(r[1]) - math.log10(r[0]))
        return (v - r[0]) / (r[1] - r[0])

    def X(self, v):
        return self.x + self._t(v, self.xr, self.xlog) * self.w

    def Y(self, v):
        return self.y + self.h - self._t(v, self.yr, self.ylog) * self.h

    def frame(self, xticks, yticks, xlabel, ylabel, xfmt=str, yfmt=str, grid=True, size=8.0):
        f = self.f
        for v in yticks:
            if grid:
                f.line(self.x, self.Y(v), self.x + self.w, self.Y(v), stroke=G4, sw=0.4)
            f.line(self.x - 2.5, self.Y(v), self.x, self.Y(v), sw=0.6)
            f.text(self.x - 4, self.Y(v) + 0.3 * size, yfmt(v), size, anchor="end")
        for v in xticks:
            if grid:
                f.line(self.X(v), self.y, self.X(v), self.y + self.h, stroke=G4, sw=0.4)
            f.line(self.X(v), self.y + self.h, self.X(v), self.y + self.h + 2.5, sw=0.6)
            f.text(self.X(v), self.y + self.h + 3 + size, xfmt(v), size, anchor="middle")
        f.rect(self.x, self.y, self.w, self.h, sw=0.7)
        if xlabel:
            f.text(self.x + self.w / 2, self.y + self.h + 6 + 2 * size, xlabel, size, anchor="middle")
        if ylabel:
            ywidth = max(text_w(yfmt(v), size) for v in yticks)
            f.text(self.x - 8 - ywidth - 0.2 * size, self.y + self.h / 2, ylabel, size, anchor="middle", rotate=-90)


# ---------------------------------------------------------------- figures
NUM = []          # plotted numbers with sources


def num(fig, what, value, source, key):
    NUM.append({"figure": fig, "what": what, "value": value, "source": tables.rel(source), "key": key})
    return value


def fig1(D, P):
    args = tables.load_json(P["bfv_json"])["args"]
    k, wmax = args["k_checks"], args["w_max"]
    num("F1", "k binary checks", k, P["bfv_json"], "args.k_checks")
    num("F1", "w_max", wmax, P["bfv_json"], "args.w_max")
    w, h = W2, 268.0
    f = Fig(f"C1_Architecture_Threat_Model_{VERSION}_{DATE}", w, h, "C1 single-key architecture and threat model")
    S = 8.0
    cols = [(6, 128), (172, 176), (390, 119.5)]   # (x, width): clinician, cloud, key-holder RS
    top, bh = 6, 56
    heads = ["Clinician (querier)", "Cloud (semi-honest)", "Key-holder hospital (RS)"]
    bodies = [
        "Holds q ∈ {0,1}^{L} and τ = a/b; encrypts q under the RS public key",
        "Stores ⟦x_{i}⟧, ⟦|x_{i}|⟧ uploaded once by the RS; evaluates at depth 1",
        "Holds sk and its own records x_{i}; decrypts policy values and Z_{i}",
    ]
    for (x, cw), hd, body in zip(cols, heads, bodies):
        f.rect(x, top, cw, bh, fill="#F2F2F2", sw=0.8)
        n0 = len(f.boxes)
        f.text(x + 5, top + 12, hd, S, bold=True)
        f.para(x + 5, top + 25, body, S, cw - 10, lead=1.3)
        f.inside(n0, (x, top, x + cw, top + bh))
    # lifelines
    cx = [x + cw / 2 for x, cw in cols]
    y0, y1 = top + bh, 188
    for x in cx:
        f.line(x, y0, x, y1, stroke=G3, sw=0.6, dash="2,2")
    steps = [
        (0, 1, 78, f"(1) ⟦q⟧, τ = a/b"),
        (1, 1, 96, f"(2) ⟦|q|⟧ = ∑_{{j}}⟦q_{{j}}⟧;  ⟦γ⟧ from k = {k} random binary checks"),
        (1, 2, 114, "(3) ⟦|q|⟧, ⟦γ⟧"),
        (2, 2, 132, f"(4) decrypt; accept iff 1 ≤ |q| ≤ {wmax} and γ = 0"),
        (1, 1, 150, "(5) ⟦Z_{i}⟧ = (a+b)⟦⟨q, x_{i}⟩⟧ − a(⟦|q|⟧ + ⟦|x_{i}|⟧),  i = 1..N"),
        (1, 2, 168, "(6) ⟦Z_{i}⟧, i = 1..N"),
        (2, 0, 186, "(7) b_{i} = 1[Z_{i} ≥ 0] (per record) or ⋁_{i} b_{i} (any match)"),
    ]
    for a, b, y, lab in steps:
        if a == b:                                  # local computation: small box on the lifeline
            tw = text_w(lab, S)
            if a == 2:
                xs = cx[2] - tw - 8
                f.rect(xs - 3, y - 9, tw + 6, 12.5, fill="white", sw=0.5)
                f.text(xs, y, lab, S)
            else:
                f.rect(cx[a] - tw / 2 - 3, y - 9, tw + 6, 12.5, fill="white", sw=0.5)
                f.text(cx[a], y, lab, S, anchor="middle")
        else:
            xa, xb = cx[a], cx[b]
            f.arrow([(xa, y), (xb - (3 if xb > xa else -3), y)], sw=0.8)
            mid = (xa + xb) / 2
            if b == 0:                               # long return arrow: label left of the cloud lifeline
                f.text(cx[1] - 6, y - 3, lab, S, anchor="end")
            else:
                f.text(mid, y - 3, lab, S, anchor="middle")
    # who-sees-what box
    by = 198
    f.text(11, by + 11, "Who sees what (C1, semi-honest parties)", S, bold=True)
    rows = [
        ("Clinician:", "the released bit(s) only, provided the RS releases only bits."),
        ("Cloud:", "ciphertexts only (⟦q⟧, ⟦x_{i}⟧, ⟦|x_{i}|⟧, ⟦γ⟧, ⟦Z_{i}⟧) and public parameters."),
        ("Key-holder RS:", "Z_{i} for every record, hence c_{i} = ⟨q, x_{i}⟩ and |q| exactly; the binary-check result; "
                           "part of q (Fig. 4)."),
        ("Assumptions:", "cloud and RS do not collude (else the RS decrypts ⟦q⟧); the binary-check coins are "
                         "drawn after ⟦q⟧ by a party that does not collude with the clinician."),
    ]
    yy = by + 23
    n0 = len(f.boxes) - 1          # include the box title
    for lab, body in rows:
        f.text(11, yy, lab, S, bold=True)
        yy = f.para(80, yy, body, S, w - 12 - 80, lead=1.25)
    f.h = yy + 2
    f.rect(6, by, w - 12, f.h - by - 4, sw=0.8)
    f.inside(n0, (6, by, w - 6, f.h - 4))
    return f


def fig2(D, P):
    w, h = W2, 222.0
    f = Fig(f"C1_Retrieval_AUC_Youden_{VERSION}_{DATE}", w, h, "C1 retrieval quality: AUC and Youden operating points")
    S = 8.0
    # (a) AUC per tier x L: median, IQR box and min-max whiskers for the three scores
    ax = Axes(f, 40, 22, 250, 140, (0, 6), (0.3, 1.0))
    groups = [(t, L) for t in TIERS for L in LS]
    ax.frame([], [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0], None, "AUC (test split, 20 seeds)", yfmt=lambda v: f"{v:.1f}")
    f.line(ax.x, ax.Y(0.5), ax.x + ax.w, ax.Y(0.5), stroke=G2, sw=0.6, dash="3,2")
    styles = {"jaccard": ("circle", INK), "neg_hamming": ("square", "white"), "norm_only": ("triangle", G3)}
    offs = {"jaccard": -0.25, "neg_hamming": 0.0, "norm_only": 0.25}
    for gi, (tier, L) in enumerate(groups):
        for met, _ in tables.METRICS:
            q = D["auc"][(tier, L, met)]
            xc = ax.X(gi + 0.5 + offs[met])
            f.line(xc, ax.Y(q["min"]), xc, ax.Y(q["max"]), sw=0.5)
            f.rect(xc - 2.2, ax.Y(q["q3"]), 4.4, max(ax.Y(q["q1"]) - ax.Y(q["q3"]), 0.4), fill="white", sw=0.6)
            mk, fill = styles[met]
            f.marker(mk, xc, ax.Y(q["median"]), r=2.5, fill=fill)
            for kk in ("median", "q1", "q3", "min", "max"):
                num("F2a", f"AUC {met} {tier} L={L} {kk}", q[kk], P["wp4a_auc_csv"],
                    f"config={tables.CONFIG}, tier={tier}, L={L}, split=test, metric={met}, column AUC")
        f.text(ax.X(gi + 0.5), ax.y + ax.h + 11, tier, S, anchor="middle")
        f.text(ax.X(gi + 0.5), ax.y + ax.h + 21, f"L={L}", S, anchor="middle")
        if gi % 2 == 1 and gi < 5:
            f.line(ax.X(gi + 1), ax.y, ax.X(gi + 1), ax.y + ax.h, stroke=G3, sw=0.5)
    f.text(ax.x, 12, "(a) AUC: median (marker), IQR (box), range (whisker)", S, bold=True)
    lx, ly = ax.x + 2, ax.y + ax.h + 36
    for met, name in tables.METRICS:
        mk, fill = styles[met]
        f.marker(mk, lx + 3, ly - 2.6, r=2.5, fill=fill)
        lx += 9 + f.text(lx + 9, ly, name if met != "neg_hamming" else "Hamming (score −d_{H})", S) + 14
    f.line(ax.x + 2, ly + 9, ax.x + 20, ly + 9, stroke=G2, sw=0.6, dash="3,2")
    f.text(ax.x + 25, ly + 12, "AUC = 0.5 (chance)", S)

    # (b) ROC space: per-seed Youden operating points on the test split (Jaccard, t = 1032193)
    bx = Axes(f, 334, 22, 124, 140, (0, 1), (0, 1))
    tk = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
    bx.frame(tk, tk, "test FPR", "test TPR", xfmt=lambda v: f"{v:.1f}", yfmt=lambda v: f"{v:.1f}")
    f.line(bx.X(0), bx.Y(0), bx.X(1), bx.Y(1), stroke=G2, sw=0.6, dash="3,2")
    tshape = {"JPT": "circle", "EAS": "square", "ALL": "triangle"}
    lfill = {4096: INK, 8192: "white"}
    for tier in TIERS:
        for L in LS:
            for fpr, tpr, seed in D["tau"][(tier, L)]["points"]:
                f.marker(tshape[tier], bx.X(fpr), bx.Y(tpr), r=1.9, fill=lfill[L])
                num("F2b", f"Youden point {tier} L={L} seed {seed}", [fpr, tpr], P["wp4a_tau_csv"],
                    f"config={tables.CONFIG}, tier={tier}, L={L}, objective=Youden, t={T_MAIN}, seed={seed}; "
                    f"columns test_FPR, test_TPR")
    f.text(bx.x - 30, 12, "(b) Youden points per seed (Jaccard)", S, bold=True)
    lx = bx.x + bx.w + 8
    for i, tier in enumerate(TIERS):
        yy = bx.y + 8 + i * 12
        f.marker(tshape[tier], lx + 3, yy - 2.6, r=2.3, fill="white")
        f.text(lx + 10, yy, tier, S)
    for i, L in enumerate(LS):
        yy = bx.y + 50 + i * 12
        f.marker("circle", lx + 3, yy - 2.6, r=2.3, fill=lfill[L])
        f.text(lx + 10, yy, f"L={L}", S)
    for i, ln in enumerate(("τ chosen on", "calibration", "split only")):
        f.text(lx, bx.y + 92 + i * 10, ln, S, color=MUTED)
    return f


def fig3(D, P):
    w, h = W2, 222.0
    f = Fig(f"C1_Cost_per_Query_vs_N_{VERSION}_{DATE}", w, h, "C1 cost per query vs number of records (N x mean)")
    S = 8.0
    series = [
        ("bfv_on_dec", "BFV online + decryption", "circle", INK, None),
        ("pai_on", "Paillier online (r^{N} precomputed)", "square", "white", "1.2,1.8"),
        ("pai_on_dec", "Paillier online + decryption", "diamond", G3, "4,2"),
        ("pai_total", "Paillier, no precomputation", "triangle", INK, "6,2,1.5,2"),
    ]
    vals = {}
    for L in LS:
        pts = []
        for tier in TIERS:
            for kind in ("test", "tier"):
                pts.append((D["N_points"][(tier, L)][kind], tier, kind))
        pts.sort()
        for N, tier, kind in pts:
            b = D["bfv_query"](tier, L, T_MAIN, N, "mean_ms")
            p = D["pai_query"](tier, L, N)
            v = {"bfv_on": b["online_ms"] / 1000, "bfv_on_dec": (b["online_ms"] + b["decrypt_ms"]) / 1000,
                 "pai_on": p["online_ms"] / 1000, "pai_on_dec": (p["online_ms"] + p["decrypt_ms"]) / 1000,
                 "pai_total": p["total_incl_ms"] / 1000}
            vals[(L, N, tier, kind)] = v
            for sk, sv in v.items():
                src = P["bfv_timing"] if sk.startswith("bfv") else P["paillier_json"]
                num("F3", f"{sk} {tier} L={L} N={N} ({kind})", sv, src,
                    "N x mean of the per-operation means (same formulas as T3 part B), seconds")
    ymin, ymax = 0.05, 500
    yt = [0.1, 1, 10, 100]
    xt = [50, 100, 200, 500, 1000, 2000]
    for pi, L in enumerate(LS):
        ax = Axes(f, 46 + pi * 246, 20, 200, 138, (40, 3000), (ymin, ymax), xlog=True, ylog=True)
        ax.frame(xt, yt, "records scanned per query, N", "seconds per query" if pi == 0 else None,
                 xfmt=lambda v: f"{v:,}", yfmt=lambda v: f"{v:g}")
        f.text(ax.x, 12, f"({'ab'[pi]}) L = {L}", S, bold=True)
        keys = sorted((k for k in vals if k[0] == L), key=lambda k: k[1])
        for sk, name, mk, fill, dash in series:
            pts = [(ax.X(k[1]), ax.Y(vals[k][sk])) for k in keys]
            f.poly(pts, sw=0.9, dash=dash)
            for x, y in pts:
                f.marker(mk, x, y, r=2.3, fill=fill)
    # legend (two rows)
    ly = 196
    lx = 46
    for i, (sk, name, mk, fill, dash) in enumerate(series):
        x = lx + (i % 2) * 246
        y = ly + (i // 2) * 12
        f.poly([(x, y - 2.8), (x + 18, y - 2.8)], sw=0.9, dash=dash)
        f.marker(mk, x + 9, y - 2.8, r=2.3, fill=fill)
        f.text(x + 23, y, name, S)
    return f, vals


def fig4(D, P):
    w, h = W2, 206.0
    f = Fig(f"C1_Keyholder_Leakage_{VERSION}_{DATE}", w, h, "C1 leakage of the query to the key-holder RS")
    S = 8.0
    LK = D["leak"]
    src = P["leak1_summary"]
    for r in LK.values():
        tables.need(int(r["c_ilp__ones_d0_proven"]) == 0, "LEAK1: a d = 0 allele counted as proven")
    total_q = sum(int(r["n_queries"]) for r in LK.values())
    exact_q = sum(int(r["n_queries"]) for r in LK.values() if r["c_exact_all"] == "1"
                  and all(float(r[c]) == 100.0 for c in ("w_from_max_ok_pct_t1032193", "w_from_max_ok_pct_t65537",
                                                          "w_from_max_ok_pct_a2", "c_exact_from_max_pct")))
    num("F4", "queries with c_i exact for every record / all attacks", [exact_q, total_q], src,
        "sum n_queries where c_exact_all == 1 and w_from_max_ok_pct_{t1032193,t65537,a2} == c_exact_from_max_pct == 100 / sum n_queries")
    panels = [("c_ilp__ones_proven_pct", "(a) query alleles q_{j} = 1 proven (%)"),
              ("c_ilp__zeros_poly_proven_pct", "(b) query zeros proven, at loci polymorphic in the DB (%)")]
    groups = [(t, L) for t in TIERS for L in LS]
    for pi, (col, title) in enumerate(panels):
        ax = Axes(f, 34 + pi * 252, 20, 218, 128, (0, 6), (0, 100))
        ax.frame([], [0, 20, 40, 60, 80, 100], None, "%" if pi == 0 else None, yfmt=lambda v: f"{v:g}")
        f.text(ax.x - 28 if pi == 0 else ax.x, 12, title, S, bold=True)
        bw = 9.0
        for gi, (tier, L) in enumerate(groups):
            for bi, (db, fill) in enumerate((("1RS(H1,H2,H3)", G3), ("full", f.hatch()))):
                r, rc = LK[(tier, L, db, "noncase_REAL")], LK[(tier, L, db, "case_SYNTHETIC")]
                v = float(r[col])
                vc = float(rc[col])
                xc = ax.X(gi + 0.5) + (bi - 0.5) * (bw + 2)
                f.rect(xc - bw / 2, ax.Y(v), bw, max(ax.Y(0) - ax.Y(v), 0.01), fill=fill, sw=0.6)
                f.marker("diamond", xc, ax.Y(vc), r=2.2, fill="white")
                for kq, vv in (("noncase_REAL", v), ("case_SYNTHETIC", vc)):
                    num("F4", f"{col} {tier} L={L} db={db} {kq}", vv, src,
                        f"tier={tier}, L={L}, db={db}, query_kind={kq}; column {col}")
            f.text(ax.X(gi + 0.5), ax.y + ax.h + 11, tier, S, anchor="middle")
            f.text(ax.X(gi + 0.5), ax.y + ax.h + 21, f"L={L}", S, anchor="middle")
            if gi % 2 == 1 and gi < 5:
                f.line(ax.X(gi + 1), ax.y, ax.X(gi + 1), ax.y + ax.h, stroke=G3, sw=0.5)
    ly = 180
    x = 34
    f.rect(x, ly - 7, 9, 8, fill=G3, sw=0.6)
    x += 13 + f.text(x + 13, ly, "attacker DB = 1 hospital of 3 (main case)", S) + 14
    f.rect(x, ly - 7, 9, 8, fill=f.hatch(), sw=0.6)
    x += 13 + f.text(x + 13, ly, "full DB of the tier (upper bound only)", S) + 14
    f.marker("diamond", x + 4, ly - 3, r=2.2, fill="white")
    f.text(x + 11, ly, "SYNTHETIC spike-in case queries", S)
    f.text(34, ly + 13, "Bars: REAL non-case queries. Exact ILP; a query allele carried by no record of the attacker DB "
                        "(d = 0) is never counted as proven.", S, color=MUTED)
    return f, (exact_q, total_q)


# ---------------------------------------------------------------- captions
def captions(D, P, f3vals, leak_exact):
    T = D["tau"]
    pts_n = sorted({v["test"] for v in D["N_points"].values()} | {v["tier"] for v in D["N_points"].values()})
    ratios = []
    for (L, N, tier, kind), v in f3vals.items():
        ratios.append(v["bfv_on_dec"] / v["bfv_on"] - 1)
    bfv_dec_share = (min(ratios) * 100, max(ratios) * 100)
    mc = D["pai_machine"] or {}
    k = tables.load_json(P["bfv_json"])["args"]["k_checks"]
    cap = {
        "F1": ("C1 single-key BFV system and threat model. The clinician encrypts q under the public key of the "
               "key-holder hospital (RS); the cloud recomputes the encrypted norm, runs k = "
               f"{k} random binary checks, and, if the RS accepts, computes the depth-1 offset Z_i for every record; "
               "the RS decrypts and releases only the match bit(s). The box lists what each semi-honest party sees; "
               "the RS learns every c_i (the inner product of q and x_i) and |q| exactly and part of q (Fig. 4), a limitation of the single-key "
               f"design. {LABEL} (evaluation data of Figs. 2-4)."),
        "F2": ("(a) AUC on the test split for the Jaccard score, the Hamming score (-d_H) and a norm-only score "
               f"(|x_i| alone), {D['wp4a_params']['seeds']} seeds per tier and panel length L. (b) Test operating "
               "points of Jaccard at the Youden-optimal τ = a/b chosen on the calibration split of each seed "
               f"(t = {T_MAIN}). Per-threshold ROC curves were not stored, so curves are not drawn. "
               f"{LABEL}: PLA2G6 M = {D['signature']['M']}, m = {D['signature']['m']}, p = {D['signature']['p']}."),
        "F3": ("Time per query against the number of records N scanned, both axes logarithmic, on one basis: "
               "N x the mean per-record cost plus the per-query costs (same formulas as Table 3). Points are the "
               f"test-split and full sizes of the three tiers (N = {', '.join(str(n) for n in pts_n)}); lines join "
               "points of different tiers, whose per-record Paillier cost grows with |x_i|. BFV online alone is "
               f"{bfv_dec_share[0]:.1f}-{bfv_dec_share[1]:.1f}% below the BFV curve shown. Paillier: the clinician "
               "holds the key and decrypts every Z_i (exact score, no binary check); the r^N factors are single-use "
               "per query. BFV and Paillier were timed in separate runs on the same shared desktop, one thread, "
               "powersave governor, with different swap and memory state (Table 3); to be re-measured. "
               f"{LABEL}."),
        "F4": ("What the key-holder RS proves about the query from the decrypted Z_i (exact ILP). Bars: REAL "
               "non-case queries; diamonds: SYNTHETIC spike-in case queries. Grey: the attacker DB is one hospital "
               "of three (main case); hatched: the full DB of the tier, an upper bound only. c_i and |q| were "
               f"recovered exactly in {leak_exact[0]:,} of {leak_exact[1]:,} attacks. Inference from linkage "
               f"disequilibrium is not modelled, so these are lower bounds for that attacker. {LABEL}."),
    }
    return cap


def write_captions(cap, out_dir, prov, names):
    md = ["# C1 figure captions (generated)", "",
          f"Generated by `{prov['script']}` (sha256 `{prov['script_sha256'][:16]}…`). Plain text for the manuscript; "
          "numbers and sources in `c1_figures_numbers.json`.", ""]
    tex = [f"% C1 figure captions generated by {prov['script']} (sha256 {prov['script_sha256']})"]
    for fid in ("F1", "F2", "F3", "F4"):
        md += [f"**{fid}** (`figures/{names[fid]}.pdf`): {cap[fid]}", ""]
        tex.append(f"% {fid}: figures/{names[fid]}.pdf")
        tex.append(f"\\newcommand{{\\CapCOneFig{'ABCD'[int(fid[1]) - 1]}}}{{{tables.tex(cap[fid])}}}  % {fid}")
    with open(os.path.join(ROOT, out_dir, "C1_figure_captions.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(ROOT, out_dir, "C1_figure_captions.tex"), "w") as f:
        f.write("\n".join(tex) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for k_, v in tables.DEFAULTS.items():
        ap.add_argument("--" + k_.replace("_", "-"), default=v)
    ap.add_argument("--fig-dir", default="figures")
    ap.add_argument("--tables-dir", default=f"experiments/results/c1_tables_{VERSION}_{DATE}")
    a = ap.parse_args(argv)
    P = {k_: getattr(a, k_) for k_ in tables.DEFAULTS}
    for k_, p in P.items():
        tables.need(os.path.exists(os.path.join(ROOT, p)), f"input missing: {k_} = {p}")
        tables.need("_archive" not in p, f"input from _archive refused: {p}")
    os.makedirs(os.path.join(ROOT, a.fig_dir), exist_ok=True)
    os.makedirs(os.path.join(ROOT, a.tables_dir), exist_ok=True)
    D = tables.extract(P)
    me = os.path.relpath(os.path.abspath(__file__), ROOT)
    shared = os.path.relpath(tables.__file__, ROOT)
    prov = {"script": me, "script_sha256": tables.sha256(me), "shared_extraction": shared,
            "shared_extraction_sha256": tables.sha256(shared), "date_tag": DATE, "label": LABEL,
            "inputs": {k_: {"path": tables.rel(p), "sha256": tables.sha256(p)} for k_, p in sorted(P.items())},
            "python": sys.version.split()[0], "cairosvg": cairosvg.__version__, "Pillow": Image.__version__, "matplotlib": "not used", "SOURCE_DATE_EPOCH":
            os.environ["SOURCE_DATE_EPOCH"]}
    prov["consistency_checks"] = D["checks"]
    f1 = fig1(D, P)
    f2 = fig2(D, P)
    f3, f3vals = fig3(D, P)
    f4, leak_exact = fig4(D, P)
    out = {}
    names = {}
    for fid, fg in (("F1", f1), ("F2", f2), ("F3", f3), ("F4", f4)):
        out[fid] = {"files": f"{a.fig_dir}/{fg.name}.{{svg,pdf,png}}"} | render(fg, a.fig_dir)
        names[fid] = fg.name
        print(f"{fid}: {a.fig_dir}/{fg.name}.{{svg,pdf,png}}  {out[fid]['size_in']} in, "
              f"min font {out[fid]['min_font_pt']} pt, {out[fid]['text_boxes_checked']} text boxes checked")
    cap = captions(D, P, f3vals, leak_exact)
    write_captions(cap, a.tables_dir, prov, names)
    with open(os.path.join(ROOT, a.tables_dir, "c1_figures_numbers.json"), "w") as fh:
        json.dump({"provenance": prov, "figures": out, "captions": cap, "numbers": NUM}, fh, indent=1,
                  sort_keys=True, ensure_ascii=False)
        fh.write("\n")
    print(f"captions + {len(NUM)} plotted numbers -> {a.tables_dir}/C1_figure_captions.{{md,tex}}, c1_figures_numbers.json")


if __name__ == "__main__":
    main()
