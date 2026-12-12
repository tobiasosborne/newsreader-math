"""Stroke-continuous arrows. Parameterise by the two ends of the shaft."""

from design import HORIZONTAL, WIDTH
from ink import AXIS, ink, rect, stroke


def half(end, w, double=False, edge=54):
    a = w - edge
    t = HORIZONTAL * 0.5
    k = WIDTH
    y = 94
    if end == "stem":
        s = rect(0, -t, w, t)
        return s if not double else s.move(y=-y) + s.move(y=y)
    if end in ["plain", "map"]:
        shaft = rect(-40, -t, a, t)
        if double:
            shaft = shaft.move(y=y) + shaft.move(y=-y)
        if end == "map":
            span = 257 if double else 211
            shaft = shaft.union(rect(a - 2 * t, -span, a, span))
        return shaft
    if end == "hook":
        return ink(f"""M-40 {t} H{a - 147} C{a - 87} {t} {a - 2 * t} 58 {a - 2 * t} 108
          C{a - 2 * t} 159 {a - 104} 177 {a - 149} 191 L{a - 141} {199 + t}
          C{a - 48} {190 + t} {a} 168 {a} 98 C{a} 10 {a - 48} {-t} {a - 142} {-t} H-40 Z""")
    # Reuse the angled, flaring terminals of the capitals. The straight
    # interior is the same gauge as + and the long minus used by TeX.
    d = 317 * k
    if double:
        outside = y + t
        inside = y - t
        l = a - d
        return ink(f"""M-40 {inside} H{a - 201 * k} L{a - 89 * k} 0
           L{a - 201 * k} {-inside} H-40 V{-outside} H{a - 234 * k}
           L{l - 19} {-256} L{l + 16} -283 C{a - 186 * k} -154 {a - 111 * k} -92 {a} {-t * 0.83}
           V{t * 0.83} C{a - 111 * k} 92 {a - 186 * k} 154 {l + 16} 283 L{l - 19} 256
           L{a - 234 * k} {outside} H-40 Z""")
    top = f"""M-40 {t} H{a - 176 * k} C{a - 244 * k} 84 {a - 280 * k} 141 {a - d} 202
          L{a - d + 36} 229 C{a - 172 * k} 124 {a - 81 * k} 58 {a} {t * 0.75}"""
    if end in ("high", "low"):
        p = ink(top + f" V{-t} H-40 Z")
        return p if end == "high" else p.xf(d=-1)
    return ink(
        top
        + f"""V{-t * 0.75} C{a - 81 * k} -58 {a - 172 * k} -124 {a - d + 36} -229
         L{a - d} -202 C{a - 280 * k} -141 {a - 244 * k} -84 {a - 176 * k} {-t} H-40 Z"""
    )


def arrow(l, r, w, double):
    return half(l, w / 2, double).xf(a=-1).union(half(r, w / 2, double)).move(w / 2)


def family(b, ch, l, r, double, vertical, long=False):
    key = b.n(ch)
    sizes = []
    start = 1062 if l == r or double else 1002
    if vertical:
        start = 1030 if l == r else 937
    for i, w in enumerate(([1648] if long else [start, 1320, 1648]) + [2070, 2560, 3100]):
        name = key if i == 0 else f"{key}.size{i}"
        p = arrow(l, r, w, double)
        if vertical:
            p = p.rotate(90)
            width = p.width + 114
            p = p.center(width / 2, AXIS)
        else:
            width = w
            p = p.move(y=AXIS)
        b.set(name, p, width, "Newsreader Math / arrows")
        sizes.append((name, p.height if vertical else w))
    parts = []
    for i, end in enumerate((l, "stem", r)):
        name = f"{key}.part{i}"
        w = 755 if i != 1 else 600
        # The negative 40-unit overlap in a half-arrow is internal. Remove
        # it from the assembled advance by translating the part's origin.
        p = half(end, w, double, 0 if vertical else 54)
        if i != 1:
            if i == 0:
                p = p.xf(a=-1, x=w)
            else:
                p = p.move(40)
            w += 40
        if vertical:
            p = p.rotate(90).move(width / 2)
            p = p.move(y=-p.box[1])
            w = p.height
        else:
            p = p.move(y=AXIS)
        b.set(name, p, width if vertical else w, "Newsreader Math / arrow pieces")
        parts.append((name, int(i == 1), [0, 556, 330][i], [330, 556, 0][i], w))
    b.variants(key, sizes, vertical, parts)
    b.feats["ssty"].pop(key, None)


def install(b):
    b.set(
        "⎯",
        rect(0, AXIS - HORIZONTAL / 2, 420, AXIS + HORIZONTAL / 2),
        420,
        "Newsreader Math / arrow extender",
    )
    for series, dbl, vert, lg in [
        ("←→↔↤↦", 0, 0, 0),
        ("⇐⇒⇔⤆⤇", 1, 0, 0),
        ("⟵⟶⟷⟻⟼", 0, 0, 1),
        ("⟸⟹⟺⟽⟾", 1, 0, 1),
        ("↓↑↕", 0, 1, 0),
        ("⇓⇑⇕", 1, 1, 0),
    ]:
        for ch, (l, r) in zip(
            series,
            [
                ("head", "plain"),
                ("plain", "head"),
                ("head", "head"),
                ("head", "map"),
                ("map", "head"),
            ],
        ):
            family(b, ch, l, r, dbl, vert, lg)
    for ch, l, r in [
        ("↩", "head", "hook"),
        ("↪", "hook", "head"),
        ("↼", "high", "plain"),
        ("↽", "low", "plain"),
        ("⇀", "plain", "high"),
        ("⇁", "plain", "low"),
    ]:
        family(b, ch, l, r, False, False)
    for c, rot in zip("↖↗↘↙", (135, 45, -45, -135)):
        p = arrow("plain", "head", 1002, False).rotate(rot)
        b.set(c, p.center(430, AXIS), 860, "Newsreader Math / arrows")
    for ch, sgn in [("⇌", 1), ("⇋", -1)]:
        p = arrow("plain", "high", 1047, False).move(-523.5, 102)
        b.set(ch, (p + p.rotate(180)).xf(a=sgn).move(523.5, AXIS), 1047, "Newsreader Math / arrows")
    for tgt, src in zip("↚↛↮⇍⇏⇎", "←→↔⇐⇒⇔"):
        # Make room for the cancelling stroke between the arrowheads.
        # An overlong head can touch a slash only in the caption cut.
        double = src in "⇐⇒⇔"
        w = (1264 if double else 1124) * WIDTH
        ends = ("head" if src in "←↔⇐⇔" else "plain", "head" if src in "→↔⇒⇔" else "plain")
        p = arrow(*ends, w, double).move(y=AXIS)
        b.set(
            tgt,
            p.union(stroke(-132, -343, 132, 343, 46).move(w / 2, AXIS)),
            w,
            "Newsreader Math / arrows",
        )
