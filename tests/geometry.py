"""Regression tests at the exported grid. All thresholds below are per 1,000 em."""

import string
import sys
import unicodedata as ud

sys.path.insert(0, "src")
import numpy as np
from fontTools.misc.bezierTools import splitCubicAtT
from fontTools.pens.pointInsidePen import PointInsidePen
from fontTools.ttLib import TTFont

import greek
from design import CUT, PS
from engraved import base, cp, upright
from ink import read
from master import source

units = 1


def flatten(segment, out):
    if len(segment) == 2:
        out.append(segment[-1])
        return
    # Bound the error relative to a straight cubic with the same endpoints.
    a, b, c, d = segment
    if all(
        abs((3 * b[i] - 2 * a[i] - d[i])) <= 0.6 and abs(3 * c[i] - 2 * d[i] - a[i]) <= 0.6
        for i in [0, 1]
    ):
        out.append(d)
    else:
        for piece in splitCubicAtT(*segment, 0.5):
            flatten(piece, out)


def points(part):
    xy = []
    for op, pts in part.value:
        if op == "moveTo":
            xy.append(pts[0])
        elif op == "closePath":
            if xy[-1] != xy[0]:
                xy.append(xy[0])
        else:
            flatten((xy[-1], *pts), xy)
    return np.asarray(xy, dtype=float) / units


def separation(A, B):
    # For disjoint polylines the minimum is attained by a vertex against an
    # edge in one of the two directions. FontForge checks self-intersections.
    def side(vertices, edges):
        x, y = edges[:-1].T
        dx, dy = np.diff(edges, axis=0).T
        length = np.maximum(dx * dx + dy * dy, 1e-12)
        u = vertices[:-1, 0, None] - x
        v = vertices[:-1, 1, None] - y
        t = np.clip((u * dx + v * dy) / length, 0, 1)
        return np.min((u - t * dx) ** 2 + (v - t * dy) ** 2)

    return min(side(A, B), side(B, A)) ** 0.5


f = TTFont("fonts/" + PS + ".otf")
cm = f.getBestCmap()
gs = f.getGlyphSet()
subs = {}
for sub in f["GSUB"].table.LookupList.Lookup:
    for t in sub.SubTable:
        subs.update(getattr(t, "alternates", {}))


def actual(ch, level):
    n = cm[ord(ch)]
    name = subs[n][level - 1] if level else n
    return read(gs, name).xf(a=0.5, d=0.5)


def counters():
    count = 0
    for start in [0, 0x1D6A8, 0x1D6E2, 0x1D71C]:
        for level in range(3):
            for ch in greek.GREEK if not start else map(chr, range(start, start + 58)):
                z = chr(int(ud.decomposition(ch).split()[-1], 16)) if start else ch
                p = actual(ch, level)
                parts = list(p.parts())
                expected = (1, 0)
                if z in "ΑΔΟΡαβδορσφϑϖϱ∇∂":
                    expected = (1, 1)
                if z in "ΒΦθϴϕ":
                    expected = (1, 2)
                if z == "Θ":
                    expected = (2, 1)
                if z == "Ξ":
                    expected = (3, 0)
                pairs = (sum(i.area() > 0 for i in parts), sum(i.area() < 0 for i in parts))
                assert pairs == expected, (ch, level, pairs, expected)
                if z in "αδεθικλπστυωϖϵ∂":
                    assert -15 <= p.box[1] <= -5, (ch, level, "round overshoot", p.box)
                if z in "αεηικνρυ":
                    ref = source(start in (0x1D6E2, 0x1D71C), start in (0x1D6A8, 0x1D71C), level)
                    assert abs(p.box[3] - ref.outline("o").box[3]) <= 5, (
                        ch,
                        level,
                        "x height",
                        p.box,
                    )
                if z == "Φ":
                    holes = [-q.area() for q in parts if q.area() < 0]
                    assert max(holes) / min(holes) < 1.17, (ch, level, holes)
                count += 1
    for a, b in zip("𝜙𝜀𝜅𝜈𝑥𝑎𝜌𝜃𝜋", "𝜑𝜖𝜘𝑣𝜒𝛼𝜚𝜗𝜛"):
        assert actual(a, 0).center(0).value != actual(b, 0).center(0).value
    print(CUT, count, "mathematical Greek outlines preserved their counters and components.")


def returns():
    # Compare sampled geometry in both directions, aligned by ink centre.
    # This catches a baseline elbow even when widths and winding are valid.
    largest = 0
    for level in range(3):
        for bold, pair in enumerate(("𝑓𝑗", "𝒇𝒋")):
            for ch, key in zip(pair, "fj"):
                drawings = [actual(ch, level), source(True, bold, level).outline(key)]
                a, b = (sorted(p.center(0).parts(), key=lambda z: z.height) for p in drawings)
                assert len(a) == len(b)
                for u, v in zip(a, b):
                    x, y = points(u), points(v)
                    for q, r in [(x, y), (y, x)]:
                        e = np.diff(r, axis=0)
                        d = q[:, None, :] - r[:-1]
                        t = np.clip(
                            np.sum(d * e, axis=2) / np.maximum(1e-14, np.sum(e * e, axis=1)), 0, 1
                        )
                        err = np.linalg.norm(d - t[:, :, None] * e, axis=2).min(axis=1).max()
                        largest = max(err, largest)
                        assert err < 1.6, (ch, level, err)
    print(
        CUT,
        "italic f and j tested in both weights at all script levels. Largest sampled departure from the source %.3f per mille."
        % largest,
    )


def board():
    wall = 1000
    for ch in string.ascii_letters + string.digits:
        original = base(ch)
        cuts = upright(ch, original)
        n = len(list(original.parts()))
        assert cuts
        for level in range(3):
            p = actual(cp(ch), level)
            parts = list(p.parts())
            assert len(parts) == n + len(cuts), (ch, level, len(parts), n, len(cuts))
            edges = [points(z) for z in parts[:n]]
            for q in parts[n:]:
                assert q.area() < -750, (ch, level, q.area())
                cut = points(q)
                closest = min(separation(cut, e) for e in edges)
                assert closest >= 21, (ch, level, closest)
                wall = min(wall, closest)
                ins = PointInsidePen(None, q.value[0][1][0])
                for r in parts[:n]:
                    r.replay(ins)
                assert ins.getResult(), (ch, level)
                edges.append(cut)
            if ch == "Q":
                assert min(q.box[1] for q in parts[n:]) < -105
            if ch in "ij":
                assert sum(q.box[1] > 540 and q.area() < 0 for q in parts) == 1
            if ch in "HMBDQxgy23":
                assert (
                    len(cuts)
                    >= {
                        "H": 2,
                        "M": 2,
                        "B": 3,
                        "D": 2,
                        "Q": 2,
                        "x": 1,
                        "g": 4,
                        "y": 2,
                        "2": 2,
                        "3": 3,
                    }[ch]
                ), ch
    print(
        CUT,
        "all 62 incised letters and figures, including scripts. Narrowest sampled wall %.2f per mille."
        % wall,
    )


counters()
returns()
board()
