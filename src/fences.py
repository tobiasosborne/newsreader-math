"""Grow the shoulders of a fence more slowly than its body.
All connector lengths are in the straight portions of each join.
"""

import math

from design import HAIR, HORIZONTAL, STEM, WIDTH
from ink import AXIS, RULE, ink, poly, rect, repeat

HEIGHTS = (972, 1150, 1370, 1570, 1780, 2000, 2240, 2490, 2750, 3040, 3360, 3700, 4060)


def shape_range(h):
    return min(1.0, (h - 972) / 3088)


def parenthesis(h, part=False):
    """The two sides have different curvature. End with the oblique cut
    of the text parenthesis, including at the largest assembled size."""
    e = shape_range(h)
    w = (269 + 254 * e**0.76) * WIDTH
    weight = STEM * (0.985 + 0.33 * e**0.64)
    dx = HAIR * (0.652 + 0.246 * e)
    dy = HAIR * (0.65 + 0.251 * e)

    def half(d, z):
        top = d + z
        return ink(f"""M0 0 V{d} C0 {d + z * 0.405} {w * 0.28} {top - z * 0.293} {w - dx} {top}
            L{w} {top - dy} C{w * 0.478} {top - z * 0.36} {weight} {d + z * 0.36} {weight} {d} V0 Z""")

    if part:
        p = half(355, 1250)
        return [p.xf(d=-1), rect(0, 0, weight, 721), p], w
    p = half(0, h / 2)
    return p.union(p.xf(d=-1)), w


def brace(h, part=False):
    e = shape_range(h)
    a = h / 2
    w = (330 + 204 * e**0.69) * WIDTH
    l = (98 + 62 * e**0.59) * WIDTH
    t = STEM * (0.95 + 0.34 * e**0.65)
    swell = 23 + 20 * e
    u = HAIR * (0.95 + 0.27 * e)
    turn = min(a * 0.488, 408 + 314 * e)
    curl = min(a * 0.46, 260 + 289 * e)
    r = l + t

    def top(d):
        h = d + turn
        return ink(f"""M{l} 0 V{d}
          C{l} {h - 0.38 * turn} {l + 0.18 * (w - l)} {h - 12} {w - 63} {h - 5}
          L{w - 6} {h} L{w} {h - u} L{w - 46} {h - u - 6}
          C{r + 0.27 * (w - r)} {h - u - 16} {r} {h - 0.42 * turn} {r} {d} V0 Z""")

    def waist(z):
        f = curl * 0.78
        return ink(f"""M0 0 V{u * 0.5} L{l * 0.319} {u * 0.52}
         C{l * 0.998} {u * 0.54} {l + swell} {f * 0.44} {l + swell} {f * 0.77}
         C{l + swell} {curl * 0.76} {l} {curl * 0.85} {l} {curl}
         V{z} H{r} V{curl}
         C{r} {curl * 0.85} {r + swell} {curl * 0.72} {r + swell} {f * 0.76}
         C{r + swell} {f * 0.29} {r - 4} {u * 0.283} {l - 4} 0 Z""")

    if part:
        p = top(362)
        mid = waist(curl + 338)
        ext = rect(l, 0, r, 566)
        return [p.xf(d=-1), ext, mid.union(mid.xf(d=-1)), ext, p], w
    at = (a - turn + curl) / 2
    p = waist(at).union(top(a - at - turn).move(y=at))
    return p.union(p.xf(d=-1)), w


def square(h, kind, part=False):
    e = shape_range(h)
    w = WIDTH * (242 + 120 * e)
    t = STEM * (0.908 + 0.24 * e)
    s = HAIR * (1 + 0.33 * e)
    double = kind == "⟦"
    if double:
        w += 119
        t *= 0.795

    def panel(top, bottom, height):
        p = rect(0, 0, t, height)
        if top:
            p = p.union(rect(0, height - s, w, height))
        if bottom:
            p = p.union(rect(0, 0, w, s))
        if double:
            l = t + 89 + 27 * e
            p = p.union(rect(l, 0, l + t * 0.92, height))
        return p

    if part:
        return [
            panel(False, kind != "⌈", 576),
            panel(False, False, 687),
            panel(kind != "⌊", False, 576),
        ], w
    return panel(kind != "⌊", kind != "⌈", h), w


def angle(h, double):
    q = shape_range(h)
    w = WIDTH * (259 + 347 * q**0.7)
    t = HORIZONTAL + 9 + q * 16
    a = h / 2
    p = poly(
        (0, -20),
        (0, 20),
        (w - t * 0.64, a),
        (w, a - t * 0.41),
        (t, 0),
        (w, -a + t * 0.41),
        (w - t * 0.64, -a),
    )
    if double:
        dx = WIDTH * (161 + 48 * q)
        p = repeat(p, 2, dx)
        w += dx
    return p, w


def make_pair(b, lr, func, l, r, ext=True):
    for flip, ch in enumerate(lr):
        n = b.n(ch)
        sizes = []
        for j, h in enumerate(HEIGHTS if ext else (*HEIGHTS, 4510, 5070, 5800, 6800)):
            p, w = func(h)
            if flip:
                p = p.xf(a=-1, x=w)
            width = w + l + r
            p = p.move(r if flip else l).center(y=AXIS)
            name = b.set(n if not j else f"{n}.v{j}", p, width, "Newsreader Math / fences")
            sizes.append((name, h))
        parts = []
        if ext:
            pieces, w = func(HEIGHTS[-1], True)
            for i, z in enumerate(pieces):
                if flip:
                    z = z.xf(a=-1, x=w)
                z = z.move(r if flip else l, -z.box[1])
                name = b.set(
                    f"{n}.part{1 if i % 2 else i}", z, w + l + r, "Newsreader Math / fence pieces"
                )
                a = z.height
                join = a - 10 if i % 2 else 300
                parts.append((name, i % 2, join if i else 0, join if i + 1 < len(pieces) else 0, a))
        b.variants(n, sizes, parts=parts)
        b.feats["ssty"].pop(n, None)


def rules(b):
    for char, num in zip("|∣‖∥⦀⫼", (1, 1, 2, 2, 3, 3)):
        n = b.n(char)
        t = HORIZONTAL if num == 1 else HORIZONTAL - 4
        w = 249 + (num - 1) * 153
        items = []

        def draw(h):
            return repeat(rect(0, 0, t, h), num, 153).center(w / 2)

        for i, h in enumerate(HEIGHTS):
            nm = b.set(
                n if not i else f"{n}.v{i}", draw(h).center(y=AXIS), w, "Newsreader Math / modulus"
            )
            items.append((nm, h))
        nm = b.set(n + ".ext", draw(610), w, "Newsreader Math / modulus")
        b.variants(n, items, parts=[(nm, 0, 0, 600, 610), (nm, 1, 600, 600, 610)])
        b.feats["ssty"].pop(n, None)


def surd(h, part=False):
    # The right end of the bar extends 21 units into the engine's rule.
    # This prevents a light seam at screen sizes.
    e = max(0, (h - 832) / 3200)
    w = WIDTH * (761 + 213 * e**0.54)
    toe = WIDTH * (359 + 48 * e)
    crown = min(h * 0.474, 594 + 310 * e)
    shoulder = WIDTH * (180 + 17 * e)
    tip = crown - 69
    thick = STEM + 35 * e
    edge = w - 99
    x = toe
    # Intersect the inward edge of the rising hairline with the heavy stroke.
    # Work in the same frame at the knee in the finite and assembled forms.
    z = h if not part else 1790
    run = (edge + RULE - x - 17) / (z if not part else z - 605)
    normal = RULE * math.hypot(1, run)
    inward = x + 17 - normal
    slope = (x - 39 - shoulder + 3) / (crown - 49)
    knee_y = (shoulder + thick * 0.88 + slope * (crown + 20) - inward) / (run + slope)
    knee_x = inward + knee_y * run
    if part:
        a = knee_y + 530
        k = inward + a * run
        end = f"L{k} {a} C{k + run * 414} {a + 414} {edge} {z - 477} {edge} {z - 259} V{z} H{edge + RULE} V{z - 259} C{edge + RULE} {z - 477} {k + normal + run * 414} {a + 414} {k + normal} {a}"
    else:
        end = f"L{inward + run * (z - 19)} {z - 19} C{inward + run * (z - 4)} {z - 4} {inward + run * z + 5} {z} {inward + run * z + 19} {z} H{w + 21} V{z - RULE} H{x + 17 + run * (z - RULE)}"
    # A sharp wedge and a flat heel. The roof is aligned to the dynamic
    # rule thickness of this cut and overlaps the typesetter's rule.
    p = ink(f"""M18 {tip + 15} L{shoulder + thick * 0.88} {crown + 20}
        L{knee_x} {knee_y} {end}
        L{x + 17} 0 H{x - 39} L{shoulder - 3} {crown - 36}
        L{30} {tip - 27} Z""")
    if part:
        v = rect(edge, 0, edge + RULE, 648)
        cap = rect(edge, 0, edge + RULE, 653).union(rect(edge, 653 - RULE, w + 21, 653))
        return [p, v, cap], w
    return p, w


def radicals(b):
    heights = (
        834,
        948,
        1060,
        1190,
        1340,
        1500,
        1690,
        1900,
        2130,
        2380,
        2660,
        2970,
        3310,
        3670,
        4060,
    )
    for ch in "√∛∜":
        n = b.n(ch)

        def index(p, h):
            if ch == "√":
                return p
            digit = b[b.n("3" if ch == "∛" else "4") + ".s2"].outline
            factor = 313 / digit.height
            crown = min(h * 0.474, 594 + 310 * max(0, (h - 832) / 3200))
            return p + digit.xf(a=factor * 1.08, d=factor).center(
                188 * WIDTH, min(p.height - 166, crown + 256)
            )

        sizes = []
        for i, h in enumerate(heights):
            p, w = surd(h)
            key = b.set(
                n if not i else f"{n}.v{i}",
                index(p, h).move(y=AXIS - h / 2),
                w,
                "Newsreader Math / radicals",
            )
            sizes.append((key, h))
        parts, w = surd(4060, True)
        rows = []
        for i, p in enumerate(parts):
            if i == 0:
                p = index(p, 4060)
            name = b.set(
                n + [".foot", ".stem", ".head"][i], p, w, "Newsreader Math / radical pieces"
            )
            rows.append((name, int(i == 1), [0, 630, 550][i], [235, 630, 0][i], p.height))
        b.variants(n, sizes, parts=rows)
        b.feats["ssty"].pop(n, None)


def install(b):
    make_pair(b, "()", parenthesis, 74, 40)
    make_pair(b, "{}", brace, 44, 55)
    for lr in ("[]", "⌊⌋", "⌈⌉", "⟦⟧"):
        make_pair(b, lr, lambda h, part=False: square(h, lr[0], part), 76, 43)
    for lr in ("⟨⟩", "⟪⟫"):
        make_pair(b, lr, lambda h: angle(h, lr[0] == "⟪"), 57, 48, False)
    rules(b)
    radicals(b)
