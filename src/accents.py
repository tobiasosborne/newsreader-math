"""Math accents and their width ladders. Combining marks retain zero advance."""

from arrows import arrow
from design import HORIZONTAL, TEXT_X
from ink import RULE, Ink, bar, ink, rect, repeat, ring, stroke
from master import source


def hat(w, flat):
    a = w * 0.5
    k = 1 - (322 / w) ** 0.56
    h = (158 + 97 * k) * (0.81 if flat else 1)
    f = 22 + 26 * k
    t = (68 - 13 * k) * (HORIZONTAL / 62) ** 0.68
    return ink(f"""M{-a} 14 C{-a} 9 {-a + 15} -6 {-a + 26} 2
      L0 {h - t} L{a - 26} 2 C{a - 15} -6 {a} 9 {a} 14 C{a} 19 {a - 2} 23 {a - 6} 26
      L{f} {h - 6} C{f * 0.73} {h - 1} {f * 0.55} {h} 0 {h}
      C{-f * 0.55} {h} {-f * 0.73} {h - 1} {-f} {h - 6}
      L{-a + 6} 26 C{-a + 2} 23 {-a} 19 {-a} 14 Z""")


def wave(w, flat):
    a = w / 2
    k = 1 - (340 / w) ** 0.68
    h = (139 + k * 70) * (0.85 if flat else 1)
    t = 57 + 10 * k
    q = 33 + 38 * k
    e = a * (0.451 + 0.107 * k)
    c = w * 0.146
    return ink(f"""M{-a} 18 C{-a} {h * 0.593} {-e - c} {h} {-e} {h}
    C{-e * 0.31} {h} {e * 0.325} {t} {e} {t}
    C{e + c * 0.94} {t} {a - q * 1.11} {h * 0.595} {a - q} {h - 17}
    C{a - q + 1} {h + 4} {a} {h + 5} {a} {h - 16}
    C{a} {h * 0.407} {e + c} 0 {e} 0
    C{e * 0.31} 0 {-e * 0.325} {h - t} {-e} {h - t}
    C{-e - c * 0.94} {h - t} {-a + q * 1.11} {h * 0.405} {-a + q} 17
    C{-a + q - 1} -4 {-a} -5 {-a} 18 Z""")


def add_series(b, ch, widths, drawer, bottom, flatten=True):
    if bottom > 0:
        bottom += TEXT_X - 476
    key = b.n(ch)
    for flat in range(1 + int(flatten)):
        sub = key + ".flat" if flat else key
        if flat:
            b.feats["flac"][key] = sub
        rows = []
        for i, w in enumerate(widths):
            p = drawer(w, flat)
            x = -230 if not i else w / 2
            p = p.center(x).move(y=bottom - p.box[1])
            n = b.set(
                sub if not i else f"{sub}.w{i}",
                p,
                w if i else 0,
                "Newsreader Math / accents",
                accent=x,
            )
            rows.append((n, w))
        if len(widths) > 1:
            b.variants(sub, rows, False)
    b.feats["ssty"].pop(key, None)


def install(b):
    widths = [318, 456, 591, 756, 937, 1178, 1440, 1740, 2110, 2530, 3030, 3600, 4300, 5200]
    add_series(b, "\u0302", widths, hat, 541)
    add_series(b, "\u030c", widths, lambda w, f: hat(w, f).xf(d=-1), 541)
    add_series(b, "\u0303", widths, wave, 548)
    for i, ch in enumerate("\u0307\u0308\u20db\u20dc", 1):

        def dots(w, flat):
            d = (113 if i == 1 else 101) * (1 - 0.041 * flat)
            return repeat(source().outline(".").fit(d, d * 0.946), i, 192)

        add_series(b, ch, [119 + (i - 1) * 192], dots, 553)
    for ch, face, w in [
        ("\u0306", "breve", 294),
        ("\u030a", "ring", 188),
        ("\u0300", "grave", 174),
        ("\u0301", "acute", 174),
    ]:
        p = {
            "breve": ink(
                "M0 142 C7 46 63 0 147 0 C227 0 283 50 294 142 L257 149 C244 87 206 57 147 57 C87 57 51 84 36 149 Z"
            ),
            "ring": ring(0, 0, 94, 94, 37, 35),
            "acute": stroke(0, 0, 143, 147, 61, 13),
            "grave": stroke(0, 147, 143, 0, 61, 13),
        }[face].fit(w)
        add_series(b, ch, [w], lambda _, f: p.xf(d=0.83 if f else 1), 548)
    add_series(b, "\u0304", [323], lambda w, f: bar(0, w, 0, 48), 559)
    for c in "\u0305\u0332":
        bot = 558 if c == "\u0305" else -139
        add_series(b, c, [337, *widths[1:]], lambda w, f: rect(0, 0, w, RULE), bot, False)
        if bot > 0:
            bot += TEXT_X - 476
        n = b.n(c)
        part = b.set(n + ".ext", rect(0, bot, 495, bot + RULE), 495, "Newsreader Math / accents")
        b.ha[n] = ([(part, 0, 0, 485, 495), (part, 1, 485, 485, 495)], 0)
    for ch, l, r in [
        ("\u20d7", "plain", "head"),
        ("\u20d6", "head", "plain"),
        ("\u20e1", "head", "head"),
    ]:

        def vector(w, f):
            # A double vector needs an interval of bare shaft even at its
            # first size. Keep its two heads independent at all scales.
            nominal = max(1040 if l == r else 692, w * 1.38 + 157)
            a = arrow(l, r, nominal, False)
            return a.fit(w, 194 if f else 216)

        add_series(b, ch, [421, *widths[2:]], vector, 546)


def braces(b):
    # A horizontal brace has different stress from a turned vertical one.
    # Its ends spring into a thin rule, with an open, centrally aligned cusp.
    for ch, sgn, y in [("⏞", 1, 560 + TEXT_X - 476), ("⏟", -1, -73)]:
        n = b.n(ch)

        def ends(width):
            a = width / 2
            e = min(1.0, (width - 660) / 2690)
            span = min(a * 0.53, 290 + 160 * e)
            rise = 124 + 35 * e
            t = 48 + 9 * e
            cusp = rise + 102 + 19 * e
            btm = rise - t
            neck = min(a * 0.4, 185 + 112 * e)
            p = ink(f"""M0 15 C{0.12 * span} {rise * 0.78} {0.43 * span} {rise} {span} {rise}
              H{a - neck} C{a - neck * 0.35} {rise} {a - 29} {rise + 15} {a - 16} {cusp - 10}
              C{a - 15} {cusp - 3} {a - 11} {cusp} {a} {cusp}
              V{rise + 23} C{a - 26} {btm + 16} {a - neck * 0.49} {btm} {a - neck} {btm}
              H{span} C{0.46 * span} {btm} {0.26 * span} {btm * 0.77} 32 5
              C25 -4 -3 2 0 15 Z""")
            return p.union(p.xf(a=-1, x=width)).xf(d=sgn, y=y)

        series = []
        for i, width in enumerate(
            (660, 905, 1150, 1440, 1760, 2140, 2550, 3000, 3500, 4100, 4790, 5520)
        ):
            name = b.set(
                n if not i else f"{n}.w{i}", ends(width), width, "Newsreader Math / braces"
            )
            series.append((name, width))
        # Cut the large master only along its constant-width strokes.
        ref = ends(4000)

        def slice_part(x1, x2):
            from pathops import Path, PathOp, op

            p, q = Path(), Path()
            ref.replay(p.getPen())
            rect(x1, -900, x2, 900).replay(q.getPen())
            z = Ink()
            op(p, q, PathOp.INTERSECTION, clockwise=False).draw(z)
            return z.move(-x1)

        parts = []
        for i, (l, r) in enumerate(
            ((0, 950), (600, 1240), (1210, 2790), (600, 1240), (3050, 4000))
        ):
            nm = b.set(n + f".part{i}", slice_part(l, r), r - l, "Newsreader Math / brace pieces")
            parts.append(
                (
                    nm,
                    i % 2,
                    0 if i == 0 else (603 if i % 2 else 420),
                    0 if i == 4 else (603 if i % 2 else 420),
                    r - l,
                )
            )
        b.variants(n, series, False, parts)
