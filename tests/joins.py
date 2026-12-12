"""Measure the cross sections of the two ends of each MATH intersection."""

import sys

sys.path.insert(0, "src")
import csv
from functools import lru_cache

from fontTools.misc.bezierTools import cubicPointAtT
from fontTools.ttLib import TTFont

from ink import read


@lru_cache(None)
def cut(n, vertical, height):
    p = read(gs, n)
    out = []
    for op, pts in p.value:
        if op == "moveTo":
            a = start = pts[0]
            continue
        if op == "closePath":
            pts = [start]
        nodes = (
            [a, pts[-1]] if len(pts) == 1 else [cubicPointAtT(a, *pts, v / 48) for v in range(49)]
        )
        for (x, y), (X, Y) in zip(nodes, nodes[1:]):
            if not vertical:
                x, y, X, Y = y, x, Y, X
            if (Y > height) != (y > height):
                out.append(round(x + (X - x) * (height - y) / (Y - y), 1))
        a = pts[-1]
    return sorted(out)


for suffix, cutname in [("", "text"), ("Caption", "caption"), ("Display", "display")]:
    f = TTFont("fonts/NewsreaderMath" + suffix + "-Regular.otf")
    recs = {
        r["glyph"]: r["source"]
        for r in csv.DictReader(open("glyphs-" + cutname + ".tsv"), delimiter="\t")
    }
    gs = f.getGlyphSet()
    cut.cache_clear()
    v = f["MATH"].table.MathVariants
    count = 0
    errors = {}
    for vertical in [True, False]:
        direction = "Vert" if vertical else "Horiz"
        for r in getattr(v, direction + "GlyphConstruction"):
            if not r.GlyphAssembly:
                continue
            parts = r.GlyphAssembly.PartRecords
            assert all(not recs[part.glyph].startswith("STIX") for part in parts)
            for repeats in (0, 1, 2):
                expanded = [p for p in parts for _ in range(repeats if p.PartFlags & 1 else 1)]
                for p, q in zip(expanded, expanded[1:]):
                    for overlap in (
                        v.MinConnectorOverlap,
                        min(p.EndConnectorLength, q.StartConnectorLength),
                    ):
                        for ratio in (0.035, 0.5, 0.965):
                            a = cut(p.glyph, vertical, p.FullAdvance - overlap * ratio)
                            b = cut(q.glyph, vertical, overlap * (1 - ratio))
                            count += 1
                            if (
                                not a
                                or not b
                                or len(a) != len(b)
                                or max(abs(i - j) for i, j in zip(a, b)) > 1.01
                            ):
                                errors[p.glyph, q.glyph] = [a, b, overlap, ratio]
    assert not errors, errors
    print(
        f"{cutname} passed {count:,} assembly cross sections with a one-unit tolerance on the 2,000-unit grid."
    )
