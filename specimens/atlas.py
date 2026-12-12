# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

"""Vector catalogue of actual CFF outlines, including zero-advance accents."""

import math
import re
import subprocess
from pathlib import Path

import cairocffi as cairo
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cairoPen import CairoPen
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
font = TTFont(root / "fonts/NewsreaderMath-Regular.otf")
gs = font.getGlyphSet()
cmap = font.getBestCmap()
table = Path(
    subprocess.check_output(["kpsewhich", "unicode-math-table.tex"], text=True).strip()
).read_text()
macros = {}
for code, cmd in re.findall(r'UnicodeMathSymbol\{"([0-9A-Fa-f]+)\}\{([^}]+)\}', table):
    macros.setdefault(int(code, 16), cmd.strip())
items = sorted(macros)
assert not set(items) - cmap.keys()
pdf = cairo.PDFSurface(str(root / "proofs" / "Symbol-index.pdf"), 595, 842)
pdf.set_metadata(
    cairo.PDF_METADATA_TITLE,
    "Newsreader Math — an index to unicode-math",
)
ctx = cairo.Context(pdf)
ink = (0.129, 0.114, 0.102)
red = (0.064, 0.36, 0.32)
mute = (0.41, 0.365, 0.32)


def rule(y):
    ctx.set_source_rgb(0.73, 0.67, 0.61)
    ctx.set_line_width(0.33)
    ctx.move_to(34, y)
    ctx.line_to(561, y)
    ctx.stroke()


def label(s, x, y, size, fill=mute, anchor=0, limit=500, face="DejaVu Sans Mono"):
    ctx.select_font_face(face)
    ctx.set_font_size(size)
    w = ctx.text_extents(s)[4]
    if w > limit:
        ctx.set_font_size(size * limit / w)
        w = ctx.text_extents(s)[4]
    ctx.move_to(x - w * anchor, y)
    ctx.set_source_rgb(*fill)
    ctx.show_text(s)


def draw(ch, x, y, size):
    p = BoundsPen(None)
    gs[cmap[ch]].draw(p)
    l, b, r, t = p.bounds
    k = min(size / 2000, 53 / (r - l), 25 / (t - b))
    ctx.save()
    ctx.translate(x - k * (l + r) / 2, y + k * (t + b) / 2)
    ctx.scale(k, -k)
    gs[cmap[ch]].draw(CairoPen(gs, ctx))
    ctx.set_source_rgb(*ink)
    ctx.fill()
    ctx.restore()


def heading(st, x, y, sz):
    for ch in st:
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(sz / 2000, -sz / 2000)
        gs[cmap[ord(ch)]].draw(CairoPen(gs, ctx))
        ctx.set_source_rgb(*ink)
        ctx.fill()
        ctx.restore()
        x += gs[cmap[ord(ch)]].width * sz / 2000


rows = 13
cols = 8
N = rows * cols
for i in range(0, len(items), N):
    page = items[i : i + N]
    ctx.set_source_rgb(1, 0.993, 0.974)
    ctx.paint()
    heading("Newsreader Math", 34, 41, 17)
    label("SYMBOL INDEX", 297.5, 40, 8, red, 0.5)
    label(f"U+{page[0]:04X}   –   U+{page[-1]:04X}", 561, 40, 8, red, 1)
    for row in range(rows):
        if row * cols >= len(page):
            break
        top = 58 + row * 55.9
        rule(top)
        for col, u in enumerate(page[row * cols : (row + 1) * cols]):
            x = 34 + (col + 0.5) * 527 / cols
            draw(u, x, top + 18, 20)
            label(macros.get(u, ""), x, top + 38, 6.45, ink, 0.5, 62)
            label(f"{u:04X}", x, top + 48, 6.3, red, 0.5)
    rule(785)
    label("UNICODE-MATH     /     " + str(len(items)) + " CODE POINTS", 34, 805, 7.3)
    label(f"{1 + i // N:02}   /   {math.ceil(len(items) / N):02}", 561, 805, 7.3, red, 1)
    ctx.show_page()
pdf.finish()
print(f"{len(items)} indexed symbols in {math.ceil(len(items) / N)} pages")
