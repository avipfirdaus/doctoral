#!/usr/bin/env python3
"""C1 figures F1-F4 (SVG + PDF + 300-dpi PNG at print size) read straight from accepted results.

v5 (2026-12-07; review internal_review/reviews/review_WP6c_C1_manuscript_v3_v1_2026-12-07.md m1 = REV31 m3, WP6 M1c):
imports generate_c1_tables_v5 (VERSION = "v5"; REV31 m4/m5: math-mode scalars in the .tex captions). F1 only: the cloud
box no longer says the records were "uploaded once by the KH"; as in the manuscript (System and Threat Model), the M = 3
hospitals each encrypt their own records once under the KH public key and upload them. Only F1 is published as v5
(figures/C1_Architecture_Threat_Model_v5_<date>); F2-F4 keep their v4 names: v5 draws them into a temporary folder and
stops unless the SVG, PDF and PNG are byte-identical to the published v4 files (FIG_VERSION). Plotted numbers unchanged.
v4 (WP6a, 2026-12-07; brief research_management/task_specs/WP6a_baseline_and_c1_generators_v4.md, review WP6 M7/M8/m14/m15):
imports generate_c1_tables_v4 (VERSION = "v4", defaults = the final idle timing runs of 2026-12-07); "RS" -> "KH"
(key-holder hospital) in F1, F4 and the captions; vectors q, x_i drawn bold in the SVG text (as in the manuscript);
"Table 3" -> "Table III" (a LaTeX ref in the .tex captions); the F3 caption refers to Table III for the machine
conditions instead of repeating them (WP6 M7). Text layout: inside one text line only the first run (tspan) has an x
position, later runs (bold, sub/superscript) follow the renderer's advance; and the PNG is rendered at 4x and
downsampled, because cairo's hinted advances at 300 dpi differ from the unhinted ones. Both fix runs touching the next
run (seen in v3 as "n_P:" in F3). Plotted numbers are unchanged from v3.
v3 (WP5c, 2026-12-07): identical to v2 except that it imports generate_c1_tables_v3 (VERSION = "v3"). Same internal-code
check (tables.need_no_internal_codes) on the captions and on every SVG.
WP5a (brief research_management/task_specs/WP5a_C1_figures_tables.md). All numbers come from the same extraction code
as the tables (generate_c1_tables_v5.extract); nothing is typed by hand. Each plotted value, with its source, is written
to <tables dir>/c1_figures_numbers.json, and the captions to <tables dir>/C1_figure_captions.{md,tex}.

  F1 figures/C1_Architecture_Threat_Model_<version>_<date>   two columns (7.16 in)
  F2 figures/C1_Retrieval_AUC_Youden_<version>_<date>        two columns
  F3 figures/C1_Cost_per_Query_vs_N_<version>_<date>         two columns
  F4 figures/C1_Keyholder_Leakage_<version>_<date>           two columns

Black-and-white readable (grey levels, markers, dash patterns, hatching); smallest font 8 pt at print size;
every text box is checked against the canvas and against every other text box (the run stops on an overlap).
Labels: REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in.

Run with the isolated figure environment (cairosvg, Pillow, fontTools), one thread, low priority:
  OMP_NUM_THREADS=1 nice -n 19 ~/.venvs/doctoral-figures/bin/python -I scripts/figures/generate_c1_figures_v5.py
Other timing runs: --bfv-timing <csv> [--bfv-json <json>] and --paillier-json <json>.
"""
import argparse
import datetime
import hashlib
import io
import json
import math
import os
import sys
import tempfile
from xml.sax.saxutils import escape

os.environ.setdefault("SOURCE_DATE_EPOCH", "1796515200")      # fixed PDF creation date 2026-12-06T00:00:00Z (deterministic)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import generate_c1_tables_v5 as tables                       # noqa: E402  (shared extraction + input defaults)

import cairosvg                                               # noqa: E402
from fontTools.ttLib import TTFont                            # noqa: E402
from PIL import Image, ImageFont                              # noqa: E402
from PIL.PngImagePlugin import PngInfo                        # noqa: E402

ROOT = tables.ROOT
DATE, VERSION = tables.DATE, tables.VERSION
# v5: version of each published figure; a figure whose version is not VERSION must redraw byte-identical to that file
FIG_VERSION = {"F1": "v5", "F2": "v4", "F3": "v4", "F4": "v4"}
PUBLISHED_FIG_DIR = "figures"
PNG_SUPERSAMPLE = 4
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


# ---------------------------------------------------------------- rich text: **bold**, _{sub}, ^{sup} (one level nested)
SHIFT = {None: (1.0, 0.0), "sub": (SUB, 0.24), "sup": (SUB, -0.38), "supsub": (SUB * 0.8, -0.22)}


def parse(markup, bold=False, shift=None):
    out, i = [], 0
    while i < len(markup):
        if markup.startswith("**", i):
            bold = not bold
            i += 2
            continue
        if markup.startswith("_{", i) or markup.startswith("^{", i):
            inner = "sub" if markup[i] == "_" else "sup"
            depth, j = 1, i + 2
            while depth:                                  # matching brace
                depth += {"{": 1, "}": -1}.get(markup[j], 0)
                j += 1
            new = inner if shift is None else ("supsub" if (shift, inner) == ("sup", "sub") else None)
            if new is None:
                sys.exit(f"unsupported nesting in figure text: {markup!r}")
            out += parse(markup[i + 2:j - 1], bold, new)
            i = j
            continue
        out.append((markup[i], bold, shift))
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
    return sum(_pil((k[0], k[1], False)).getlength(s) * size * SHIFT[k[2]][0] / 100
               for k, s in runs(parse(markup, bold)))


def wrap(markup, size, maxw, bold=False):
    """Greedy word wrap on measured widths (markup braces never contain spaces)."""
    lines, cur = [], ""
    for wd in markup.split(" "):
        t = (cur + " " + wd) if cur else wd
        if cur and text_w(t, size, bold) > maxw:
            lines.append(cur)
            cur = wd
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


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
            fs = size * SHIFT[sh][0]
            dy = SHIFT[sh][1] * size
            # v4: only the first run gets an x; later runs follow the renderer's own advance. Fixed x per run made a long
            # regular run overlap the next run (cairo's advance differs from Pillow's by up to ~0.5 pt over 80 characters).
            xa = f'x="{cx:.2f}" ' if not spans else ""
            attrs = f'{xa}y="{y + dy:.2f}" font-family="{fam}" font-size="{fs:.2f}"'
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
        lines = wrap(markup, size, maxw, kw.get("bold", False))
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
    pin creation date and title so that two runs give byte-identical PDFs. No Author field (double-blind review)."""

    def _create_surface(self, width, height):
        surf, w_, h_ = super()._create_surface(width, height)
        import cairocffi
        stamp = datetime.datetime.fromtimestamp(int(os.environ["SOURCE_DATE_EPOCH"]), datetime.timezone.utc)
        surf.set_metadata(cairocffi.PDF_METADATA_CREATE_DATE, stamp.strftime("%Y-%m-%dT%H:%M:%S+00:00"))
        surf.set_metadata(cairocffi.PDF_METADATA_TITLE, self._title)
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
    tables.need_no_internal_codes(data, f"{fig.name}.svg (text and title; also the PDF/PNG title)")
    base = os.path.join(ROOT, out_dir, fig.name)
    with open(base + ".svg", "w", encoding="utf-8") as f:
        f.write(data)
    write_pdf(data, base + ".pdf", fig.title)
    px_w = round(fig.w / 72 * DPI)
    # v4: cairo hints glyph advances at the PNG's pixel size, while the tspan positions use unhinted metrics (as the
    # PDF does); at 300 dpi a long regular run then overlaps the next (bold) run. Render 4x larger and downsample.
    png = cairosvg.svg2png(bytestring=data.encode("utf-8"), output_width=px_w * PNG_SUPERSAMPLE, background_color="white")
    im = Image.open(io.BytesIO(png)).convert("RGB")
    im = im.resize((px_w, round(im.height / PNG_SUPERSAMPLE)), Image.LANCZOS)
    info = PngInfo()
    info.add_text("Title", fig.title)
    im.save(base + ".png", dpi=(DPI, DPI), pnginfo=info, optimize=True)
    # PATCH29 m4: no author or person name in the metadata of any output (double-blind review)
    with open(base + ".pdf", "rb") as fh:
        tables.need(b"/Author" not in fh.read(), f"{fig.name}.pdf has an /Author field")
    tables.need(set(Image.open(base + ".png").text) == {"Title"}, f"{fig.name}.png metadata other than Title")
    tables.need("author" not in data.lower(), f"{fig.name}.svg mentions an author")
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
    """C1 architecture and threat model (PATCH29 M3): trust per party, packed ⟦q⟧ and slot sum, k check ciphertexts,
    the accept/refuse decision, and what each party sees (sources: WP4 v4 report §6/§10 and caveats, LEAK1 v2 §4)."""
    args = tables.load_json(P["bfv_json"])["args"]
    k, wmax = args["k_checks"], args["w_max"]
    num("F1", "k binary checks", k, P["bfv_json"], "args.k_checks")
    num("F1", "w_max", wmax, P["bfv_json"], "args.w_max")
    w = W2
    f = Fig(f"C1_Architecture_Threat_Model_{FIG_VERSION['F1']}_{DATE}", w, 400.0, "Single-key BFV architecture and threat model")
    S, LEAD = 8.0, 1.25
    cols = [(6, 134), (176, 170), (382, 127.5)]   # (x, width): clinician, cloud, key-holder hospital (KH)
    top = 6
    heads = [("Clinician (querier)", "may send an invalid **q** (checked)"),
             ("Cloud", "semi-honest; does not collude with the KH"),
             ("Key-holder hospital (KH)", "semi-honest; does not collude with the cloud")]
    bodies = [
        "Holds **q** ∈ {0,1}^{L} and τ = a/b; encrypts **q** into one packed ciphertext ⟦**q**⟧ under the KH public key",
        "Stores ⟦**x**_{i}⟧, ⟦|**x**_{i}|⟧ of all N records: each of the M = 3 hospitals encrypts its own records "
        "once under the KH public key and uploads them; evaluates at depth 1",
        "Holds sk and its own records **x**_{i}; decrypts the policy values and Z_{i}",
    ]
    nlines = [len(wrap(hd[1], S, cw - 10)) + len(wrap(b, S, cw - 10)) for (x, cw), hd, b in zip(cols, heads, bodies)]
    bh = 16 + max(nlines) * S * LEAD + 2
    for (x, cw), (hd, trust), body in zip(cols, heads, bodies):
        f.rect(x, top, cw, bh, fill="#F2F2F2", sw=0.8)
        n0 = len(f.boxes)
        f.text(x + 5, top + 12, hd, S, bold=True)
        yy = f.para(x + 5, top + 12 + S * LEAD, trust, S, cw - 10, lead=LEAD, color=MUTED)
        f.para(x + 5, yy, body, S, cw - 10, lead=LEAD)
        f.inside(n0, (x, top, x + cw, top + bh))
    cx = [x + cw / 2 for x, cw in cols]
    y0 = top + bh
    dy = 17.0
    steps = [
        ("arrow", 0, 1, ["(1) ⟦**q**⟧, τ = a/b"]),
        ("local", 1, 1, ["(2) ⟦|**q**|⟧ = slot sum of ⟦**q**⟧ (rotations)"]),
        ("local", 1, 1, [f"(3) ⟦γ_{{1}}⟧, …, ⟦γ_{{k}}⟧: k = {k} random binary checks of ⟦**q**⟧"]),
        ("arrow", 1, 2, ["(4) ⟦|**q**|⟧, ⟦γ_{1}⟧, …, ⟦γ_{k}⟧, τ = a/b"]),
        ("local", 2, 2, ["(5) decrypt |**q**|, γ_{1}, …, γ_{k};", f"accept iff 1 ≤ |**q**| ≤ {wmax} and all γ_{{j}} = 0"]),
        ("dashed", 2, 1, ["(6) accept / refuse (refused: no ⟦Z_{i}⟧, no answer)"]),
        ("local", 1, 1, ["(7) if accepted: ⟦Z_{i}⟧ = (a+b)⟦⟨**q**, **x**_{i}⟩⟧ − a(⟦|**q**|⟧ + ⟦|**x**_{i}|⟧), i = 1..N"]),
        ("arrow", 1, 2, ["(8) ⟦Z_{i}⟧, i = 1..N"]),
        ("arrow", 2, 0, ["(9) b_{i} = 1[Z_{i} ≥ 0] (per record) or ⋁_{i} b_{i} (any match)"]),
    ]
    y = y0 + 20
    ys = []
    for kind, a, b, lab in steps:
        ys.append(y)
        if kind == "local":
            tw = max(text_w(ln, S) for ln in lab)
            hgt = 3.5 + len(lab) * S * LEAD
            if a == 2:
                xs = cx[2] + 0 - tw / 2
                xs = min(xs, w - 10 - tw)
            else:
                xs = cx[a] - tw / 2
            f.rect(xs - 3, y - 9, tw + 6, hgt, fill="white", sw=0.5)
            for i, ln in enumerate(lab):
                f.text(xs, y + i * S * LEAD, ln, S)
            y += dy + (len(lab) - 1) * S * LEAD
        else:
            xa, xb = cx[a], cx[b]
            f.arrow([(xa, y), (xb - (3 if xb > xa else -3), y)], sw=0.6 if kind == "dashed" else 0.8,
                    dash="3,2" if kind == "dashed" else None)
            if b == 0:                               # long return arrow: label left of the cloud lifeline
                f.text(cx[1] - 6, y - 3, lab[0], S, anchor="end")
            else:
                f.text((xa + xb) / 2, y - 3, lab[0], S, anchor="middle")
            y += dy
    y1 = ys[-1] + 4
    for x in cx:                                     # lifelines behind the step boxes
        f.el.insert(0, f'<line x1="{x:.2f}" y1="{y0:.2f}" x2="{x:.2f}" y2="{y1:.2f}" stroke="{G3}" '
                       f'stroke-width="0.6" stroke-dasharray="2,2"/>')
    # who-sees-what box
    by = y1 + 8
    f.text(11, by + 11, "Who sees what (single-key BFV; cloud and KH semi-honest and not colluding; the clinician's query values "
                        "are checked)", S, bold=True)
    rows = [
        ("Clinician:", "the released bit(s) only, or no answer if the query is refused; provided the KH releases "
                       "only bits."),
        ("Cloud:", "ciphertexts ⟦**q**⟧, ⟦**x**_{i}⟧, ⟦|**x**_{i}|⟧, ⟦|**q**|⟧, ⟦γ_{1}⟧, …, ⟦γ_{k}⟧, ⟦Z_{i}⟧; in clear: τ = a/b, "
                   "whether the query was accepted, the number of queries, and the public parameters."),
        ("Key holder (KH):", "|**q**| and γ_{1}, …, γ_{k} (step 5), τ, and Z_{i} for every record; hence c_{i} = ⟨**q**, **x**_{i}⟩ "
                             "exactly for every record whose |**x**_{i}| it knows (its own records), and part of **q** (Fig. 4)."),
        ("Assumptions:", "cloud and KH do not collude (else the KH decrypts ⟦**q**⟧); the check coins are drawn after "
                         f"⟦**q**⟧ by a party that does not collude with the clinician; q_{{j}} ∉ {{0,1}} fails the checks "
                         f"and |**q**| outside [1, {wmax}] is refused; the checks cover the values of **q**, not the form of the "
                         "ciphertext."),
    ]
    yy = by + 24
    n0 = len(f.boxes) - 1          # include the box title
    for lab, body in rows:
        f.text(11, yy, lab, S, bold=True)
        yy = f.para(80, yy, body, S, w - 12 - 80, lead=LEAD)
    f.h = yy + 2
    f.rect(6, by, w - 12, f.h - by - 4, sw=0.8)
    f.inside(n0, (6, by, w - 6, f.h - 4))
    return f


def fig2(D, P):
    w, h = W2, 222.0
    f = Fig(f"C1_Retrieval_AUC_Youden_{FIG_VERSION['F2']}_{DATE}", w, h, "Retrieval quality: AUC and Youden operating points")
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
            f.rect(xc - 3.2, ax.Y(q["q3"]), 6.4, max(ax.Y(q["q1"]) - ax.Y(q["q3"]), 0.4), fill="#EAEAEA", sw=0.6)
            mk, fill = styles[met]
            f.marker(mk, xc, ax.Y(q["median"]), r=2.2, fill=fill)
            for kk in ("median", "q1", "q3", "min", "max"):
                num("F2a", f"AUC {met} {tier} L={L} {kk}", q[kk], P["wp4a_auc_csv"],
                    f"config={tables.CONFIG}, tier={tier}, L={L}, split=test, metric={met}, column AUC")
        f.text(ax.X(gi + 0.5), ax.y + ax.h + 11, tier, S, anchor="middle")
        f.text(ax.X(gi + 0.5), ax.y + ax.h + 21, f"L={L}", S, anchor="middle")
        if gi % 2 == 1 and gi < 5:
            f.line(ax.X(gi + 1), ax.y, ax.X(gi + 1), ax.y + ax.h, stroke=G3, sw=0.5)
    f.text(ax.x, 12, "(a) AUC: median (marker), IQR (grey box), range (whisker)", S, bold=True)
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
                f.marker(tshape[tier], bx.X(fpr), bx.Y(tpr), r=1.6, fill=lfill[L])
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
    """Cost per query vs N (PATCH29 M4): lines join only the test-split and full size of the same tier, tier labels
    at the points, Paillier modulus written n_P (N is the number of records)."""
    w, h = W2, 236.0
    f = Fig(f"C1_Cost_per_Query_vs_N_{FIG_VERSION['F3']}_{DATE}", w, h, "Cost per query vs number of records (N x mean)")
    S = 8.0
    series = [
        ("bfv_on_dec", "BFV online + decryption", "circle", INK, None),
        ("pai_on", "Paillier online (single-use r^{n_{P}} precomputed)", "square", "white", "1.2,1.8"),
        ("pai_on_dec", "Paillier online + decryption (r^{n_{P}} precomputed)", "diamond", G3, "4,2"),
        ("pai_total", "Paillier, no precomputation", "triangle", INK, "6,2,1.5,2"),
    ]
    vals = {}
    for L in LS:
        for tier in TIERS:
            for kind in ("test", "tier"):
                N = D["N_points"][(tier, L)][kind]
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
    ymin, ymax = 0.05, 1500
    yt = [0.1, 1, 10, 100]
    xt = [50, 100, 200, 500, 1000, 2000]
    for pi, L in enumerate(LS):
        ax = Axes(f, 46 + pi * 246, 20, 200, 138, (40, 3000), (ymin, ymax), xlog=True, ylog=True)
        ax.frame(xt, yt, "records scanned per query, N", "seconds per query" if pi == 0 else None,
                 xfmt=lambda v: f"{v:,}", yfmt=lambda v: f"{v:g}")
        f.text(ax.x, 12, f"({'ab'[pi]}) L = {L}", S, bold=True)
        for tier in TIERS:
            keys = sorted((k for k in vals if k[0] == L and k[2] == tier), key=lambda k: k[1])
            for sk, name, mk, fill, dash in series:
                pts = [(ax.X(k[1]), ax.Y(vals[k][sk])) for k in keys]
                f.poly(pts, sw=0.9, dash=dash)
                for x, y in pts:
                    f.marker(mk, x, y, r=2.3, fill=fill)
            xm = math.sqrt(keys[0][1] * keys[-1][1])          # tier label above the pair, inside the axes
            top = max(vals[k]["pai_total"] for k in keys)
            tables.need(ax.Y(top) - 2.6 > ax.y + 13, "F3: tier label would touch the highest marker")
            f.text(ax.X(xm), ax.y + 11, tier, S, anchor="middle", bold=True)
    # legend (two rows) and notes
    ly = 196
    for i, (sk, name, mk, fill, dash) in enumerate(series):
        x = 46 + (i % 2) * 246
        y = ly + (i // 2) * 12
        f.poly([(x, y - 2.8), (x + 18, y - 2.8)], sw=0.9, dash=dash)
        f.marker(mk, x + 9, y - 2.8, r=2.3, fill=fill)
        f.text(x + 23, y, name, S)
    f.text(46, ly + 26, "Each line joins the test-split size and the full size of one tier (JPT, EAS, ALL); "
                        "n_{P}: Paillier modulus (n_{P} ≠ N).", S, color=MUTED)
    return f, vals


def fig4(D, P):
    w, h = W2, 206.0
    f = Fig(f"C1_Keyholder_Leakage_{FIG_VERSION['F4']}_{DATE}", w, h, "Leakage of the query to the key-holder hospital (KH)")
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
    pts_n = sorted({v["test"] for v in D["N_points"].values()} | {v["tier"] for v in D["N_points"].values()})
    # PATCH29 m1: share of the key-holder decryption, stated against BFV online (the denominator of the sentence)
    adds = [v["bfv_on_dec"] / v["bfv_on"] - 1 for v in f3vals.values()]
    add_lo, add_hi = min(adds) * 100, max(adds) * 100
    k = tables.load_json(P["bfv_json"])["args"]["k_checks"]
    wmax = tables.load_json(P["bfv_json"])["args"]["w_max"]
    cap = {
        "F1": ("Single-key BFV system and threat model. The cloud and the key-holder hospital (KH) are "
               "semi-honest and do not collude; the clinician may send an invalid query. The clinician encrypts q "
               "into one packed ciphertext under the KH public key; the cloud obtains the encrypted norm by summing "
               f"the slots of ⟦q⟧ and runs k = {k} random binary checks; the KH decrypts |q| and the k check values "
               f"and accepts only if 1 ≤ |q| ≤ {wmax} and every check is zero; only then the cloud computes the "
               "depth-1 offset Z_i for every record, and the KH decrypts and releases only the match bit(s). The box "
               "lists what each party sees: the KH learns c_i (the inner product of q and x_i) for every record whose "
               "|x_i| it knows, |q| exactly, and part of q (Fig. 4), a limitation of the single-key design. "
               f"{LABEL} (evaluation data of Figs. 2–4)."),
        "F2": ("(a) AUC on the test split for the Jaccard score, the Hamming score (−d_H) and a norm-only score "
               f"(|x_i| alone), {D['wp4a_params']['seeds']} seeds per tier and panel length L. (b) Test operating "
               "points of Jaccard at the τ = a/b that maximises the Youden index on the calibration split of each "
               f"seed (t = {T_MAIN}). Per-threshold ROC curves were not stored, so curves are not drawn. "
               f"{LABEL}: PLA2G6 M = {D['signature']['M']}, m = {D['signature']['m']}, p = {D['signature']['p']}."),
        "F3": ("Time per query against the number of records N scanned, both axes logarithmic, on one basis: "
               "N × the mean per-record cost plus the per-query costs (same formulas as Table III). Points are the "
               f"test-split and full sizes of the three tiers (N = {', '.join(f'{n:,}' for n in pts_n)}); each line "
               "joins the two sizes of one tier, and the per-record Paillier cost differs between tiers because it "
               f"grows with |x_i|. Key-holder decryption adds {add_lo:.1f}–{add_hi:.1f}% to BFV online time. Paillier: "
               "the clinician holds the key and decrypts every Z_i (exact score, no binary check); the r^{n_P} mod n_P^2 "
               "factors (n_P: the 3072-bit Paillier modulus, n_P ≠ N) are single-use per query, so the online curves "
               "assume they were precomputed for this query and the no-precomputation curve includes them. Timing runs "
               f"and machine conditions as in Table III. {LABEL}."),
        "F4": ("What the key-holder hospital (KH) proves about the query from the decrypted Z_i (exact ILP). Bars: REAL "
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
    tex = [f"% Figure captions generated by {prov['script']} (sha256 {prov['script_sha256']}); file names in the .md"]
    for fid in ("F1", "F2", "F3", "F4"):
        md += [f"**{fid}** (`figures/{names[fid]}.pdf`): {cap[fid]}", ""]
        tex.append(f"\\newcommand{{\\CapCOneFig{'ABCD'[int(fid[1]) - 1]}}}{{{tables.tex(cap[fid])}}}  % {fid}")
    with open(os.path.join(ROOT, out_dir, "C1_figure_captions.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    for fid in ("F1", "F2", "F3", "F4"):
        tables.need_no_internal_codes(cap[fid], f"caption {fid}")
    tables.need_no_internal_codes("\n".join(tex), "C1_figure_captions.tex")
    with open(os.path.join(ROOT, out_dir, "C1_figure_captions.tex"), "w") as f:
        f.write("\n".join(tex) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for k_, v in tables.DEFAULTS.items():
        ap.add_argument("--" + k_.replace("_", "-"), default=v)
    ap.add_argument("--bfv-timing-other-run", action="store_true",
                    help="accept a timing CSV whose statistics differ from --bfv-json (recorded in the provenance)")
    ap.add_argument("--fig-dir", default="figures")
    ap.add_argument("--tables-dir", default=f"experiments/results/c1_tables_{VERSION}_{DATE}")
    a = ap.parse_args(argv)
    P = {k_: getattr(a, k_) for k_ in tables.DEFAULTS}
    for k_, p in P.items():
        tables.need(os.path.exists(os.path.join(ROOT, p)), f"input missing: {k_} = {p}")
        tables.need("_archive" not in p, f"input from _archive refused: {p}")
    os.makedirs(os.path.join(ROOT, a.fig_dir), exist_ok=True)
    os.makedirs(os.path.join(ROOT, a.tables_dir), exist_ok=True)
    D = tables.extract(P, a.bfv_timing_other_run)
    me = os.path.relpath(os.path.abspath(__file__), ROOT)
    shared = os.path.relpath(tables.__file__, ROOT)
    prov = {"script": me, "script_sha256": tables.sha256(me), "shared_extraction": shared,
            "shared_extraction_sha256": tables.sha256(shared), "date_tag": DATE, "label": LABEL,
            "inputs": {k_: {"path": tables.rel(p), "sha256": tables.sha256(p)} for k_, p in sorted(P.items())},
            "python": sys.version.split()[0], "cairosvg": cairosvg.__version__, "Pillow": Image.__version__,
            "matplotlib": "not used", "SOURCE_DATE_EPOCH": os.environ["SOURCE_DATE_EPOCH"],
            "metadata": "PDF: Title, CreationDate (fixed), Creator/Producer set by cairo, no Author; PNG: Title only; "
                        "SVG: <title> only"}
    prov["consistency_checks"] = D["checks"]
    prov["machine_conditions"] = {"bfv": D["machine"]["bfv"], "paillier": D["machine"]["paillier"]}
    f1 = fig1(D, P)
    f2 = fig2(D, P)
    f3, f3vals = fig3(D, P)
    f4, leak_exact = fig4(D, P)
    out = {}
    names = {}
    for fid, fg in (("F1", f1), ("F2", f2), ("F3", f3), ("F4", f4)):
        names[fid] = fg.name
        if FIG_VERSION[fid] == VERSION:
            out[fid] = {"files": f"{a.fig_dir}/{fg.name}.{{svg,pdf,png}}"} | render(fg, a.fig_dir)
            print(f"{fid}: {a.fig_dir}/{fg.name}.{{svg,pdf,png}}  {out[fid]['size_in']} in, "
                  f"min font {out[fid]['min_font_pt']} pt, {out[fid]['text_boxes_checked']} text boxes checked")
            continue
        # v5: unchanged figure -> draw it in a temporary folder, require byte-identical files, keep the published ones
        with tempfile.TemporaryDirectory() as tmp:
            stats = render(fg, tmp)
            for ext in ("svg", "pdf", "png"):
                pub = os.path.join(ROOT, PUBLISHED_FIG_DIR, f"{fg.name}.{ext}")
                tables.need(os.path.exists(pub), f"{fid}: published {FIG_VERSION[fid]} file missing: {pub}")
                with open(os.path.join(tmp, f"{fg.name}.{ext}"), "rb") as fa, open(pub, "rb") as fb:
                    tables.need(fa.read() == fb.read(), f"{fid}: redrawn {fg.name}.{ext} differs from the published "
                                f"{FIG_VERSION[fid]} file; give {fid} version {VERSION} in FIG_VERSION")
        out[fid] = {"files": f"{PUBLISHED_FIG_DIR}/{fg.name}.{{svg,pdf,png}}",
                    "unchanged": f"published {FIG_VERSION[fid]} files; redrawn by this script byte-identical (svg, pdf, png)"} | stats
        print(f"{fid}: unchanged, {PUBLISHED_FIG_DIR}/{fg.name}.{{svg,pdf,png}} redrawn byte-identical (not rewritten)")
    cap = captions(D, P, f3vals, leak_exact)
    write_captions(cap, a.tables_dir, prov, names)
    with open(os.path.join(ROOT, a.tables_dir, "c1_figures_numbers.json"), "w") as fh:
        json.dump({"provenance": prov, "figures": out, "captions": cap, "numbers": NUM}, fh, indent=1,
                  sort_keys=True, ensure_ascii=False)
        fh.write("\n")
    print(f"captions + {len(NUM)} plotted numbers -> {a.tables_dir}/C1_figure_captions.{{md,tex}}, c1_figures_numbers.json")


if __name__ == "__main__":
    main()
