"""Read the actual origins Typst chose for one-letter script runs.
Sample each outline at intervals of 2/1000 em along y. A scanline is
conservative when a compound has a gap between components."""

import subprocess
import sys

sys.path.insert(0, "src")
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont

from design import NAME, PS
from ink import read

f = TTFont("fonts/" + PS + ".otf")
gs = f.getGlyphSet()
c = f.getBestCmap()
alt = {}
for l in f["GSUB"].table.LookupList.Lookup:
    for s in l.SubTable:
        alt.update(getattr(s, "alternates", {}))
tests = list("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz") + [
    "alpha",
    "beta",
    "gamma",
    "delta",
    "epsilon",
    "zeta",
    "eta",
    "theta",
    "iota",
    "kappa",
    "lambda",
    "mu",
    "nu",
    "xi",
    "omicron",
    "pi",
    "rho",
    "sigma",
    "tau",
    "upsilon",
    "phi",
    "chi",
    "psi",
    "omega",
]
types = list("ijfgAT0123") + ["-", "+", "prime", "gamma"]
p = Path("work/placements.typ")
p.write_text(
    '#set page(width:1000pt,height:auto,margin:8pt)\n#set text(size:12pt)\n#show math.equation:set text(font:"'
    + NAME
    + '",fallback:false)\n'
    + "\n".join(
        "$ " + " quad ".join(t + sg + "(" + b + ")" for t in tests[i : i + 18]) + " $"
        for sg in ["^", "_"]
        for b in types
        for i in range(0, len(tests), 18)
    )
)
subprocess.run(
    [
        "typst",
        "compile",
        "--root",
        ".",
        "--font-path",
        "fonts",
        "--no-pdf-tags",
        str(p),
        "work/placements.pdf",
    ],
    check=True,
)
raw = subprocess.check_output(
    ["mutool", "draw", "-F", "trace", "work/placements.pdf"], stderr=subprocess.DEVNULL
)
rows = []
for fill in ET.fromstring(raw).iter("fill_text"):
    x, y = map(float, fill.get("transform").split()[-2:])
    for span in fill:
        for g in span:
            if not g.get("unicode") or g.get("unicode") == " ":
                continue
            rows.append(
                (
                    g.get("unicode"),
                    x + float(g.get("x")),
                    y + float(g.get("y")),
                    float(span.get("trm").split()[0]),
                )
            )
assert len(rows) == len(types) * len(tests) * 4
from functools import lru_cache

from fontTools.misc.bezierTools import cubicPointAtT


@lru_cache(None)
def edge(ch, small):
    n = c[ord(ch)]
    if small and n in alt:
        n = alt[n][0]
    p = read(gs, n).xf(a=0.355 if small else 0.5, d=0.355 if small else 0.5)
    ys = np.arange(-900, 1251, 2)
    l = ys * 0 + 1.0e5
    r = -l
    for op, pts in p.value:
        if op == "moveTo":
            a = start = pts[0]
            continue
        if op == "closePath":
            pts = [start]
        points = (
            [a, pts[-1]] if len(pts) == 1 else [cubicPointAtT(a, *pts, v / 32) for v in range(33)]
        )
        for (x, y), (X, Y) in zip(points, points[1:]):
            if Y == y:
                continue
            i, j = sorted(ys.searchsorted([y, Y]))
            if i == j:
                continue
            val = x + (X - x) * (ys[i:j] - y) / (Y - y)
            l[i:j] = np.minimum(l[i:j], val)
            r[i:j] = np.maximum(r[i:j], val)
        a = pts[-1]
    return l, r


pairs = [[], []]
for (a, x, y, s), (b, X, Y, S) in zip(rows[::2], rows[1::2]):
    assert s == 12 and 8.5 < S < 8.53, (a, b, s, S)
    g = (X - x) * 1000 / s
    offset = round((y - Y) * 500 / s)
    gap = (np.roll(edge(b, 1)[0], offset) - edge(a, 0)[1]).min() + g
    pairs[offset < 0].append((round(gap), a + ("_" if offset < 0 else "^") + b))
for which, pair in zip(("superscripts", "subscripts"), pairs):
    narrow, run = min(pair)
    print(
        NAME,
        len(pair),
        "Typst",
        which,
        "with a minimum sampled horizontal gap of",
        narrow,
        "per mille at",
        run,
    )
    assert narrow >= 17, sorted(pair)[:6]
