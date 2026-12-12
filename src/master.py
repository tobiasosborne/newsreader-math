"""Access the two OFL sources in their original quadratic design space.
The external grid is 2,000 upm. The drawing functions work on 1,000 upm.
"""

from functools import lru_cache
from pathlib import Path

import pathops
import uharfbuzz as hb
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

from ink import Ink

ROOT = Path(__file__).resolve().parents[1]
from design import CUT, OPSZ

FILES = [ROOT / "sources" / ("Newsreader" + s + "[opsz,wght].ttf") for s in ("", "-Italic")]
DATA = [p.read_bytes() for p in FILES]
FILES_TT = [TTFont(p, recalcTimestamp=False) for p in FILES]


class Elevate(BasePen):
    def __init__(self):
        super().__init__(None)
        self.p = Ink()

    def _moveTo(self, pt):
        self.p.moveTo(pt)

    def _lineTo(self, pt):
        self.p.lineTo(pt)

    def _curveToOne(self, u, v, p):
        self.p.curveTo(u, v, p)

    def _closePath(self):
        self.p.closePath()


def unite(*ps, counters=None):
    # PathOps uses floats. An extremum nearly coincident with an intersection
    # can erase a lobe of a compound. Ink unions must preserve their extrema.
    valid = [q for q in ps if q.value]
    if not valid:
        return Ink()
    boxes = list(zip(*(q.box for q in valid)))
    expected = [(min if i < 2 else max)(vals) for i, vals in enumerate(boxes)]
    for k in (1, 1.001, 1.01, 1.23, 0.981):
        p = pathops.Path()
        for q in valid:
            q.orient().xf(a=k, d=k).replay(p.getPen())
        p.simplify(fix_winding=True, clockwise=False)
        dest = Elevate()
        p.draw(dest)
        out = sum((c for c in dest.p.parts() if abs(c.area()) > 3.5 * k * k), Ink()).xf(
            a=1 / k, d=1 / k
        )
        if counters is not None and sum(c.area() < 0 for c in out.parts()) != counters:
            continue
        if max(abs(x - y) for x, y in zip(expected, out.box)) < 0.8:
            return out
    raise ValueError(f"Contour union lost ink at {expected}, got {out.box}")


class Master:
    def __init__(self, it=False, size=OPSZ, weight=400):
        self.it = int(it)
        self.size = size
        self.weight = weight
        self.bold = weight >= 560
        self.font = hb.Font(hb.Face(DATA[self.it]))
        self.font.set_variations(dict(opsz=size, wght=weight))
        self.scale = 1000 / self.font.face.upem
        self.tt = FILES_TT[self.it]
        self.cap = self.outline("H").box[3]
        self.xh = self.outline("o").box[3] - 10
        self.asc = self.outline("f").box[3]
        self.desc = -self.outline("g").box[1]
        self.angle = 0.303 if self.it else 0

    @lru_cache(maxsize=1024)
    def raw(self, ch):
        gid = self.font.get_nominal_glyph(ord(ch)) if len(ch) == 1 else self.tt.getGlyphID(ch)
        if not gid:
            raise KeyError(ch)
        q = Elevate()
        self.font.draw_glyph_with_pen(gid, q)
        p = q.p.xf(a=self.scale, d=self.scale).orient()
        return p

    @lru_cache(maxsize=1024)
    def outline(self, ch):
        p = self.raw(ch)
        return unite(p) if p.value else p

    def advance(self, ch):
        gid = self.font.get_nominal_glyph(ord(ch)) if len(ch) == 1 else self.tt.getGlyphID(ch)
        return self.font.get_glyph_h_advance(gid) * self.scale


@lru_cache(None)
def source(it=False, bold=False, level=0):
    size = max(6, OPSZ * (1, 0.708, 0.535)[level])
    if CUT == "Display" and level:
        size = (34, 17, 11)[level]
    if not bold:
        weight = (400, 415, 437)[level]
    else:
        weight = (655, 668, 682)[level]
    return Master(it, size, weight)


def grade(p, dx, dy):
    """Shift the on-curve knots along their normals, holding Bézier end
    tangents. Hairlines and stems take different amounts of the change.
    dx and dy are per edge. A bounded mitre preserves a cut at a corner.
    """
    if abs(dx) + abs(dy) < 0.05:
        return p
    out = Ink()

    def unit(v):
        return v / abs(v) if abs(v) > 1e-8 else 0j

    def shift(a, b, c):
        l = unit(b - a)
        r = unit(c - b)
        normal = -1j * (l + r)
        n = unit(normal)
        factor = 1 / max(0.78, abs(normal) / 2)
        return factor * complex(n.real * dx, n.imag * dy)

    for part in p.parts():
        pieces = []
        for op, pts in part.value:
            pts = [complex(*pt) for pt in pts]
            if op == "moveTo":
                start = pos = pts[0]
            elif op == "closePath":
                if abs(pos - start) > 0.01:
                    pieces.append((pos, start))
            else:
                if max(abs(x - pos) for x in pts) > 0.01:
                    pieces.append((pos, *pts))
                pos = pts[-1]
        if len(pieces) < 2:
            continue
        jumps = []
        for i, row in enumerate(pieces):
            v = pieces[i - 1]
            a = next((x for x in v[-2::-1] if abs(x - v[-1]) > 0.01), v[0])
            c = next((x for x in row[1:] if abs(x - row[0]) > 0.01), row[-1])
            jumps.append(shift(a, row[0], c))
        xy = lambda z: (z.real, z.imag)
        out.moveTo(xy(pieces[0][0] + jumps[0]))
        for i, row in enumerate(pieces):
            a, c = jumps[i], jumps[(i + 1) % len(jumps)]
            if len(row) == 2:
                out.lineTo(xy(row[1] + c))
            else:
                f = min(
                    1.38, max(0.5, abs(row[-1] + c - row[0] - a) / max(0.01, abs(row[-1] - row[0])))
                )
                u = row[0] + a + (row[1] - row[0]) * f
                v = row[-1] + c + (row[2] - row[-1]) * f
                out.curveTo(xy(u), xy(v), xy(row[-1] + c))
        out.closePath()
    return out
