"""Small families that have to match the large assemblies.

Draw in a frame with distance along the stretch on x. Split a long version
on its parallel sections so end pieces meet the exact same extender. Turn
that frame for vertical operators only after splitting.
"""

import pathops

from arrows import arrow, family
from design import AXIS, HAIR, HORIZONTAL, RULE, STEM, TEXT_H, TEXT_X, WIDTH
from ink import ink, poly, rect
from master import Elevate, unite


def strip(p, l, r):
    a = pathops.Path()
    b = pathops.Path()
    p.replay(a.getPen())
    rect(l, -2100, r, 2100).replay(b.getPen())
    out = Elevate()
    pathops.op(a, b, pathops.PathOp.INTERSECTION, clockwise=False).draw(out)
    return out.p.move(-l)


def span(b, ch, lengths, drawer, vertical=False, combining=False, offset=0):
    key = b.n(ch)
    sizes = []

    def place(p):
        if not vertical:
            return p.move(y=offset)
        return p.rotate(90).move(offset)

    for i, w in enumerate(lengths):
        p = place(drawer(w))
        if vertical:
            p = p.move(y=AXIS - w / 2)
        if combining and i == 0:
            p = p.move(-w)
        advance = offset * 2 if vertical else (0 if combining and not i else w)
        name = b.set(
            key if not i else f"{key}.span{i}",
            p,
            advance,
            "Newsreader Math / extensions",
            accent=(-w / 2 if combining and not i else w / 2) if not vertical else None,
        )
        sizes.append((name, w))
    p = drawer(3600)
    rows = []
    for i, (l, r) in enumerate([(0, 1410), (1420, 2180), (2190, 3600)]):
        q = place(strip(p, l, r))
        k = b.set(
            f"{key}.join{i}",
            q,
            offset * 2 if vertical else r - l,
            "Newsreader Math / extension pieces",
        )
        rows.append((k, int(i == 1), 0 if i == 0 else 470, 0 if i == 2 else 470, r - l))
    b.variants(key, sizes, vertical, rows)
    b.feats["ssty"].pop(key, None)


def fan(w, count, reverse, vertical):
    # Three or four rails go all the way inside the pointed canopy.
    t = HORIZONTAL * 0.94
    pitch = (185 if count == 3 else 159) * WIDTH
    d = (count - 1) * pitch / 2
    r = d + 174 * WIDTH
    end = w if vertical else w - 47
    start = 0 if vertical else 47
    slope = 0.93
    roof = poly(
        (end - slope * r, r),
        (end, t * 0.26),
        (end, -t * 0.26),
        (end - slope * r, -r),
        (end - slope * r - t * 0.65, -r + t * 0.41),
        (end - t * 1.35, 0),
        (end - slope * r - t * 0.65, r - t * 0.41),
    )
    p = unite(
        roof,
        *(
            rect(start, y - t / 2, end - abs(y) * slope - t * 0.79, y + t / 2)
            for y in [i * pitch - d for i in range(count)]
        ),
    )
    return p.xf(a=-1, x=w) if reverse else p


def curl(w):
    # U+23B0, upper-left and lower-right bracket section.
    t = STEM * 1.04
    a = w / 2
    h = min(382, w * 0.39)
    r = 273 * WIDTH
    p = ink(f"""M0 {-t * 0.5} H{a - h}
     C{a - h * 0.32} {-t * 0.5} {a - 19} {-r * 0.48} {a - HAIR} {-r}
     L{a} {-r + 6} C{a - 14} {r * 0.38} {a - h * 0.48} {t * 0.5} {a - h} {t * 0.5} H0 Z""")
    return unite(p, p.xf(a=-1, d=-1)).move(a)


def overset(w, round_ends):
    reach = min(490, w * 0.465)
    h = min(314, 144 + w * 0.083)
    t = RULE * 1.06
    if not round_ends:
        return unite(rect(0, h - t, w, h), rect(0, 0, t, h), rect(w - t, 0, w, h))
    p = ink(f"""M0 5 C{reach * 0.2} {h * 0.8} {reach * 0.5} {h} {reach} {h}
      H{w * 0.5} V{h - t * 1.37} H{reach} C{reach * 0.50} {h - t * 1.37}
      {reach * 0.25} {h * 0.63} {t * 0.68} 0 Z""")
    return unite(p, p.xf(a=-1, x=w))


def install(b):
    for ch, l, r in [
        ("⥎", "high", "high"),
        ("⥐", "low", "low"),
        ("⥚", "high", "map"),
        ("⥛", "map", "high"),
        ("⥞", "low", "map"),
        ("⥟", "map", "low"),
    ]:
        family(b, ch, l, r, False, False)
    for ch in "⇚⇛⤊⤋⟰⟱":
        v = ch not in "⇚⇛"
        span(
            b,
            ch,
            (1090, 1450, 1900, 2560, 3200),
            lambda w: fan(w, 4 if ch in "⟰⟱" else 3, ch in "⇚⤋⟱", v),
            vertical=v,
            offset=AXIS if not v else (506 if ch in "⟰⟱" else 461) * WIDTH,
        )
    for ch in "⎰⎱":
        span(
            b,
            ch,
            (985, 1240, 1600, 2090, 2700, 3400),
            lambda w: curl(w).xf(d=1 if ch == "⎰" else -1),
            vertical=True,
            offset=329 * WIDTH,
        )
    for ch in "⎴⎵⏜⏝":
        high = ch in "⎴⏜"
        span(
            b,
            ch,
            (647, 900, 1200, 1550, 2000, 2620, 3400, 4180),
            lambda w: overset(w, ch in "⏜⏝").xf(d=1 if high else -1),
            offset=TEXT_X + 83 if high else -81,
        )
    for ch in "_‾":
        span(
            b,
            ch,
            (523,),
            lambda w: rect(0, 0, w, RULE),
            offset=TEXT_H + 82 if ch == "‾" else -RULE - 74,
        )
    for ch in "⃮⃯":
        l, r = ("head", "plain") if ch == "⃮" else ("plain", "head")
        span(
            b,
            ch,
            (492, 670, 900, 1150, 1590, 2300, 3000),
            lambda w: arrow(l, r, max(900, w + 108), False).fit(w, 219).center(w / 2, -191),
            combining=True,
        )
