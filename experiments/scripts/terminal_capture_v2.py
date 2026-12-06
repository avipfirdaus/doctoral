#!/usr/bin/env python3
"""
terminal_capture_v2.py — progress-report evidence for each processing step.

v2 (2026-12-06, REV26 m1): (1) every line is split on embedded newlines before wrapping, so multi-line commands no
longer overprint in the PNG; (2) the command runs under `bash -o pipefail`, so `cmd | tail` reports the exit code of
cmd, not of tail. v1 (terminal_capture.py) is kept unchanged.

Runs a shell command from the repo root, saves the exact transcript (command, start time,
stdout+stderr, exit code) as .txt, and renders the same transcript as a terminal-style PNG.
The PNG is a rendering of the real captured output (not a desktop screenshot); the .txt
next to the log path is the source of truth.

Usage (from repo root):
  python3 experiments/scripts/terminal_capture_v2.py \
     --title "WP1 · ClinVar MD5 check" \
     --png experiments/figures/process_log_2026-11-15/01_clinvar_md5_v1_2026-11-15.png \
     --log experiments/results/wp1_maf_REAL_2026-11-15/process_log/01_clinvar_md5.txt \
     -- "md5sum data/raw/clinvar_GRCh37_2026-11-15/clinvar.vcf.gz"
"""
import argparse
import datetime
import os
import subprocess
import textwrap

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
BG, FG, PROMPT, DIM, BAR = (24, 26, 33), (220, 223, 228), (120, 200, 140), (140, 146, 160), (44, 47, 58)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def render(title, lines, png, max_cols=150, max_lines=70):
    font = ImageFont.truetype(FONT, 15)
    bold = ImageFont.truetype(FONT.replace(".ttf", "-Bold.ttf"), 15) if os.path.exists(FONT.replace(".ttf", "-Bold.ttf")) else font
    wrapped = []
    split = [(kind, part) for kind, text in lines for part in (text.split("\n") or [""])]
    for kind, text in split:
        for seg in (textwrap.wrap(text, max_cols, replace_whitespace=False, drop_whitespace=False) or [""]):
            wrapped.append((kind, seg))
    if len(wrapped) > max_lines:
        cut = len(wrapped) - max_lines
        wrapped = wrapped[:max_lines - 1] + [("dim", f"... [{cut} more lines in the .txt log]")]
    cw = font.getbbox("M")[2]
    lh = 20
    width = 28 + cw * max(60, min(max_cols, max(len(t) for _, t in wrapped)))
    height = 40 + 16 + lh * len(wrapped) + 16
    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width, 34], fill=BAR)
    for i, c in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 84)]):
        d.ellipse([12 + i * 20, 11, 24 + i * 20, 23], fill=c)
    d.text((80, 8), title, font=bold, fill=FG)
    y = 50
    for kind, text in wrapped:
        d.text((14, y), text, font=font, fill={"prompt": PROMPT, "dim": DIM}.get(kind, FG))
        y += lh
    os.makedirs(os.path.dirname(png) or ".", exist_ok=True)
    img.save(png)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--png", required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("--max-lines", type=int, default=70)
    ap.add_argument("cmd", nargs="+")
    a = ap.parse_args()
    cmd = " ".join(c for c in a.cmd if c != "--")
    start = datetime.datetime.now().astimezone()
    p = subprocess.run(["bash", "-o", "pipefail", "-c", cmd], cwd=REPO, capture_output=True, text=True)
    out = (p.stdout + p.stderr).rstrip("\n").splitlines()
    head = [("dim", f"# {start:%Y-%m-%d %H:%M:%S %Z}  ·  cwd: <repo root>  ·  exit code {p.returncode}"),
            ("prompt", f"$ {cmd}"), ("dim", "# shell: bash -o pipefail")]
    lines = head + [("out", l.expandtabs(4)) for l in out]
    os.makedirs(os.path.dirname(a.log) or ".", exist_ok=True)
    with open(a.log, "w") as fh:
        fh.write("\n".join(t for _, t in lines) + "\n")
    render(a.title, lines, a.png, max_lines=a.max_lines)
    print(f"[+] {a.png}  ({len(out)} output lines, exit {p.returncode})")


if __name__ == "__main__":
    main()
