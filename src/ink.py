"""Cubic pen tools. Design grid is 1000, output grid is 2000."""

import math
from functools import cached_property

import pathops
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

from design import AXIS as AXIS
from design import RULE as RULE


class Ink(RecordingPen):
    @cached_property
    def box(self):
        pen = BoundsPen(None)
        self.replay(pen)
        return pen.bounds or (0, 0, 0, 0)

    @property
    def width(self):
        x, _, X, _ = self.box
        return X - x

    @property
    def height(self):
        _, y, _, Y = self.box
        return Y - y

    def xf(self, a=1, b=0, c=0, d=1, x=0, y=0):
        out = Ink()
        pen = ReverseContourPen(out) if a * d - b * c < 0 else out
        self.replay(TransformPen(pen, (a, b, c, d, x, y)))
        return out

    def move(self, x=0, y=0):
        return self.xf(x=x, y=y)

    def center(self, x=None, y=None):
        l, b, r, t = self.box
        return self.move(
            0 if x is None else x - (l + r) * 0.5, 0 if y is None else y - (b + t) * 0.5
        )

    def fit(self, w=None, h=None):
        return self.xf(a=w / self.width if w else 1, d=h / self.height if h else 1)

    def reverse(self):
        p = Ink()
        self.replay(ReverseContourPen(p))
        return p

    def __add__(self, other):
        p = Ink()
        p.value = self.value + other.value
        return p

    def parts(self):
        p = Ink()
        for op, pts in self.value:
            p.value.append((op, pts))
            if op in ("closePath", "endPath"):
                yield p
                p = Ink()

    def area(self):
        pen = AreaPen()
        self.replay(pen)
        return pen.value

    def orient(self):
        # CFF uses counterclockwise exterior contours.
        return self.reverse() if self.area() < 0 else self

    def union(self, *others):
        merged = Ink()
        for obj in (self, *others):
            merged.value.extend(obj.orient().value)
        p = pathops.Path()
        merged.replay(p.getPen())
        p.simplify(fix_winding=True, clockwise=False)
        out = Ink()
        p.draw(out)
        return out

    def rotate(self, deg):
        a = math.radians(deg)
        return self.xf(math.cos(a), math.sin(a), -math.sin(a), math.cos(a))


def ink(d):
    p = Ink()
    parse_path(d, p)
    return p.orient()


def read(gs, n):
    p = Ink()
    gs[n].draw(p)
    return p


def poly(*xy):
    p = Ink()
    p.moveTo(xy[0])
    for pt in xy[1:]:
        p.lineTo(pt)
    p.closePath()
    return p.orient()


def rect(x, y, X, Y):
    return poly((x, y), (X, y), (X, Y), (x, Y))


def oval(x, y, rx, ry=None):
    if ry is None:
        ry = rx
    k = 0.5522847498
    p = Ink()
    p.moveTo((x + rx, y))
    for a, b, c, d in ((1, 0, 0, 1), (0, 1, -1, 0), (-1, 0, 0, -1), (0, -1, 1, 0)):
        p.curveTo(
            (x + (a + k * c) * rx, y + (b + k * d) * ry),
            (x + (c + k * a) * rx, y + (d + k * b) * ry),
            (x + c * rx, y + d * ry),
        )
    p.closePath()
    return p


def ring(x, y, rx, ry, t, ty=None):
    return oval(x, y, rx, ry) + oval(x, y, rx - t, ry - (ty or t)).reverse()


def bar(x1, x2, y, t=54, s=10):
    from design import HORIZONTAL

    # Newsreader uses sharp, square text arithmetic.
    thick = t * HORIZONTAL / 56
    return rect(x1, y - thick / 2, x2, y + thick / 2)


def stroke(x1, y1, x2, y2, t=54, s=10):
    return (
        bar(0, math.hypot(x2 - x1, y2 - y1), 0, t, s)
        .rotate(math.degrees(math.atan2(y2 - y1, x2 - x1)))
        .move(x1, y1)
    )


def repeat(p, n, dx=0, dy=0):
    return sum((p.move(i * dx, i * dy) for i in range(n)), Ink())


def with_extrema(p):
    """Split cubics by de Casteljau at interior x and y extrema before rounding."""
    from fontTools.misc.bezierTools import (
        calcCubicParameters,
        solveQuadratic,
        splitCubicAtT,
    )

    q = Ink()
    pos = None
    for op, pts in p.value:
        if op == "curveTo":
            assert pos is not None
            a, b, c, _ = calcCubicParameters(pos, *pts)
            ts = sorted(
                set(
                    t for i in [0, 1] for t in solveQuadratic(3 * a[i], 2 * b[i], c[i]) if 0 < t < 1
                )
            )
            for _, u, v, w in splitCubicAtT(pos, *pts, *ts) if ts else [(pos, *pts)]:
                if (
                    math.dist(pos, w) > 0.45
                    or math.dist(pos, u) + math.dist(u, v) + math.dist(v, w) > 1.5
                ):
                    q.curveTo(u, v, w)
                pos = w
        else:
            q.value.append((op, pts))
            if pts:
                pos = pts[-1]
    return q


def final_outline(p):
    """Degree-elevated quadratics can acquire a new extremum on the output
    grid, especially at half-unit ties. Split again after the grid snap."""
    from fontTools.misc.roundTools import otRound

    def snap(p):
        dest = Ink()
        for op, pts in p.value:
            pts = tuple((otRound(x), otRound(y)) for x, y in pts)
            if op == "moveTo":
                last = pts[0]
            elif op == "closePath":
                dest.closePath()
                continue
            elif all(math.dist(last, xy) < 1.76 for xy in pts):
                continue
            last = pts[-1]
            dest.value.append((op, pts))
        return dest

    if any(op == "qCurveTo" for op, pts in p.value):
        from master import Elevate

        dest = Elevate()
        p.replay(dest)
        p = dest.p
    return snap(with_extrema(snap(p)))


def subtract(p, q):
    a = pathops.Path()
    p.replay(a.getPen())
    b = pathops.Path()
    q.replay(b.getPen())
    r = pathops.op(a, b, pathops.PathOp.DIFFERENCE, clockwise=False)
    from master import Elevate

    target = Elevate()
    r.draw(target)
    return target.p
