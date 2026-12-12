"""Common arithmetic, relations, logic, set operations and punctuation."""

from design import HAIR, HORIZONTAL, TEXT_H, WIDTH
from ink import AXIS, bar, ink, oval, poly, rect, repeat, ring, stroke
from master import grade, source
from operators import big


def cross(r, t):
    p = bar(-r, r, 0, t)
    return p.union(p.rotate(90))


def vee(w, h, t):
    # The apex is blunted slightly, as in the lining 4.
    t *= HORIZONTAL / 61
    u = w / 2
    z = t * (1 + (u / h) ** 2) ** 0.5
    i = (z - t * 0.42) * h / (u - 0.42 * t)
    return ink(f"""M{-u} {h - 9} C{-u - 4} {h + 1} {-u + 5} {h + 4} {-u + z - 4} {h}
    L0 {i} L{u - z + 4} {h} C{u - 5} {h + 4} {u + 4} {h + 1} {u} {h - 9}
    L{t * 0.48} 8 C{t * 0.42} 0 {t * 0.25} 0 0 0 C{-t * 0.25} 0 {-t * 0.42} 0 {-t * 0.48} 8 Z""")


def cup(w, h, t, sq=False):
    a = w / 2
    t *= HORIZONTAL / 61
    if sq:
        return poly(
            (-a, 0), (a, 0), (a, h), (a - t, h), (a - t, t), (-a + t, t), (-a + t, h), (-a, h)
        )
    return ink(f"""M{-a} {h - 9} C{-a} {h + 3} {-a + t} {h + 3} {-a + t} {h - 9}
       V{a} C{t - a} {a * 0.396 + t * 0.604} {-0.55 * (a - t)} {t * 0.856} 0 {t * 0.856}
       C{0.55 * (a - t)} {t * 0.856} {a - t} {a * 0.396 + t * 0.604} {a - t} {a}
       V{h - 9} C{a - t} {h + 3} {a} {h + 3} {a} {h - 9} V{a}
       C{a} {a * 0.39} {a * 0.56} 0 0 0 C{-a * 0.56} 0 {-a} {a * 0.39} {-a} {a} Z""")


def circled(symbol, d, t):
    p = ring(0, 0, d / 2, d / 2, t * HORIZONTAL / 56, t * HORIZONTAL / 60)
    if symbol in "⊕⨁":
        p = p.union(cross(0.476 * d, t))
    if symbol in "⊗⨂":
        p = p.union(cross(0.476 * d, t).rotate(45))
    if symbol == "⊖":
        p = p.union(bar(-d * 0.476, d * 0.476, 0, t))
    if symbol in "⊙⨀":
        p += oval(0, 0, d * 0.093)
    if symbol == "⊘":
        p = p.union(bar(-d * 0.476, d * 0.476, 0, t).rotate(50))
    if symbol == "⊚":
        p += ring(0, 0, d * 0.219, d * 0.219, 0.853 * t * HORIZONTAL / 56)
    if symbol == "⊛":
        p += star(d * 0.293, t * 0.826, 6)
    return p


def star(r, t, n):
    if n == 6:
        p = bar(-r, r, 0, t)
        return p.union(p.rotate(60), p.rotate(120)).rotate(90)
    p = bar(0, r, 0, t)
    return p.union(*(p.rotate(i * 360 / n) for i in range(1, n))).rotate(90)


def install(b):
    def put(ch, p, w=737, cy=AXIS, source="Newsreader Math / signs"):
        if ch in "⊕⊖⊗⊙⊘⊚⊛⊞⊟⊠⊡∘∙⋅·•÷∵∴∅⋮⋯…⋱⋰":
            w *= WIDTH
        elif ch not in "≠≢≁≄≇≉≮≯≰≱⊄⊅⊈⊉∉∌∄⊤":
            p = p.xf(a=WIDTH)
            w *= WIDTH
        n = b.set(ch, p.center(w / 2, cy), w, source)
        b.feats["ssty"].pop(n, None)
        return n

    def neg(ch, orig):
        g = b[orig]
        u = g.outline
        height = max(u.height + 139, 685)
        offset = {"≱": -65, "≰": -12, "⊉": -47, "∄": -21}.get(ch, 0)
        slash = (
            bar(-height * 0.55, height * 0.55, 0, 46).rotate(67).center(g.width / 2 + offset, AXIS)
        )
        put(ch, u.union(slash), g.width, TEXT_H / 2 if ch == "∄" else AXIS)

    def stack(p, q, gap=99):
        return p.center(0, (p.height + gap) / 2) + q.center(0, -(q.height + gap) / 2)

    minus = bar(-301, 301, 0, 56)
    plus = cross(301, 57)
    equal = minus.move(y=94) + minus.move(y=-94)
    put("+", plus)
    put("−", minus)
    put("×", cross(322, 57).rotate(45))
    dot = source().outline(".").fit(124, 119).center(0, 0)
    put("÷", minus.xf(a=WIDTH) + repeat(dot, 2, dy=386).center(0, 0))
    put("⋅", dot, 282)
    put("·", dot, 282)
    put("∙", dot.fit(178, 178), 315)
    put("•", dot.fit(282, 282), 414)
    put("∘", ring(0, 0, 171, 171, HORIZONTAL * 0.88, HORIZONTAL * 0.83), 459)
    put("∗", star(211, 55, 6), 537)
    put(
        "⋆",
        ink(
            "M0 224 L54 65 L220 65 L85 -34 L137 -195 L0 -97 L-137 -195 L-85 -34 L-220 65 L-54 65 Z"
        ),
        544,
    )
    pm = stack(cross(252, 56), bar(-252, 252, 0, 54), 68)
    put("±", pm)
    put("∓", pm.xf(d=-1))
    put("=", equal)
    put("≡", repeat(minus, 3, dy=168))
    put("≔", equal.move(188) + repeat(dot, 2, dy=192).center(-285, 0), 934)
    put("≕", equal.move(-188) + repeat(dot, 2, dy=192).center(285, 0), 934)
    put("≜", stack(delta_mark(), equal, 71))
    put("≐", stack(dot, equal, 91))
    put("≑", equal + dot.move(y=266) + dot.move(y=-266))
    put("∶", repeat(dot, 2, dy=260), 286)
    put("∷", repeat(repeat(dot, 2, dy=260), 2, 238), 528)
    tri = dot.move(y=191) + dot.move(-221, -191) + dot.move(221, -191)
    put("∴", tri)
    put("∵", tri.rotate(180))
    p = grade(lemniscate(), (HAIR - 52) * 0.43, (HAIR - 52) * 0.36)
    put("∞", p, 890, AXIS, "Newsreader Math / infinity")
    wave = source().outline("~").fit(w=598, h=174 * (HORIZONTAL / 62) ** 0.37).center(0, 0)
    put("∼", wave)
    put("∽", wave.xf(a=-1))
    put("≈", repeat(wave, 2, dy=194))
    put("≋", repeat(wave, 3, dy=184))
    put("≃", stack(wave, minus, 61))
    put("≅", stack(wave, equal, 67))
    put("≂", stack(minus, wave, 62))
    put("≊", stack(repeat(wave, 2, dy=194), minus, 67))
    gauge = HORIZONTAL
    lt = poly(
        (-294, -gauge / 2),
        (-294, gauge / 2),
        (294, 277),
        (294, 277 - gauge - 6),
        (-294 + gauge * 2.7, 0),
        (294, -277 + gauge + 6),
        (294, -277),
    )
    for mirror in (0, 1):
        a = lt.xf(a=-1 if mirror else 1)
        rel = a.fit(h=465)
        put("<>"[mirror], a)
        put("≤≥"[mirror], stack(rel, minus, 75))
        put("≦≧"[mirror], stack(rel, equal, 72))
        put("≲≳"[mirror], stack(rel, wave, 71))
        put("⪅⪆"[mirror], stack(rel, repeat(wave, 2, dy=194), 73))
        put("≶≷"[mirror], stack(rel, rel.xf(a=-1), 80))
        put("⋚⋛"[mirror], stack(stack(rel, equal, 70), rel.xf(a=-1), 70))
        put("≪≫"[mirror], repeat(a.fit(w=503), 2, 340), 977)
        put("⋘⋙"[mirror], repeat(a.fit(w=497), 3, 313), 1259)
        put(
            "⩽⩾"[mirror],
            stack(rel, stroke(-298, 105, 298, -129, 54).xf(a=-1 if mirror else 1), -44),
        )
    for ch, num in zip("…⋯⋮⋱⋰", (0, 1, 2, 3, 4)):
        dx = [328, 328, 0, 349, 349][num]
        dy = [0, 0, 314, -308, 308][num]
        put(ch, repeat(dot, 3, dx, dy), 2 * dx + 302, [57, AXIS, AXIS, AXIS, AXIS][num])
    for ch, sgn in [("′", 1), ("″", 2), ("‴", 3), ("⁗", 4), ("‵", -1), ("‶", -2), ("‷", -3)]:
        prime = ink("M0 5 L37 -3 L164 274 L80 302 Z")
        p = repeat(prime, abs(sgn), 162).xf(a=-1 if sgn < 0 else 1)
        n = put(ch, p, 237 + (abs(sgn) - 1) * 162, 570)
        sw = 300 + (abs(sgn) - 1) * 215
        script = (
            repeat(prime.fit(199, 463), abs(sgn), 215)
            .xf(a=-1 if sgn < 0 else 1)
            .center(sw / 2, 360)
        )
        b.feats["ssty"][n] = [
            b.set(n + f".sub{i}", script, sw, "Newsreader Math / prime") for i in (1, 2)
        ]
    for ch in "⊕⊖⊗⊙⊘⊚⊛":
        put(ch, circled(ch, 674, 51), 802)
    for ch in "⊞⊟⊠⊡":
        r = 319 - 50 * HORIZONTAL / 56
        p = rect(-319, -319, 319, 319) + rect(-r, -r, r, r).reverse()
        if ch == "⊞":
            p = p.union(cross(295, 51))
        if ch == "⊟":
            p = p.union(bar(-295, 295, 0, 52))
        if ch == "⊠":
            p = p.union(cross(413, 51).rotate(45))
        if ch == "⊡":
            p += dot
        put(ch, p, 766)
    for ch in "⨀⨁⨂":
        big(b, ch, [circled(ch, 960, 63), circled(ch, 1380, 77)], (1098, 1532))
    for u, v, bu, bv, sq in [("∪", "∩", "⋃", "⋂", False), ("⊔", "⊓", "⨆", "⨅", True)]:
        p = cup(555, 581, 56, sq)
        put(u, p, 689)
        put(v, p.xf(d=-1), 689)
        large = [cup(756, 962, 70, sq), cup(1062, 1380, 86, sq)]
        big(b, bu, large, (919, 1258))
        big(b, bv, [z.xf(d=-1) for z in large], (919, 1258))
        if not sq:
            put("⊎", p + cross(146, 49).move(y=306), 689)
            big(
                b,
                "⨄",
                [
                    z + cross(z.width * 0.25, t).move(y=z.height * 0.55)
                    for z, t in zip(large, [62, 77])
                ],
                (919, 1258),
            )
    for ch, lg, dy in [("∨", "⋁", 1), ("∧", "⋀", -1)]:
        put(ch, vee(611, 590, 59).xf(d=dy), 738)
        big(b, lg, [vee(822, 955, 74).xf(d=dy), vee(1163, 1380, 90).xf(d=dy)], (966, 1321))
    for i in (0, 1):
        a = cup(533, 598, 56).rotate(-90).center(0, 0).xf(a=(-1) ** i)
        put("⊂⊃"[i], a)
        put("⊆⊇"[i], stack(a, minus, 82))
        put("⫅⫆"[i], stack(a, equal, 78))
        sq = cup(533, 598, 56, True).rotate(-90).center(0, 0).xf(a=(-1) ** i)
        put("⊏⊐"[i], sq)
        put("⊑⊒"[i], stack(sq, minus, 82))
        for ch, sc in [("∈∋"[i], 1), ("∊∍"[i], 0.777)]:
            p = cup(576, 527, 57).rotate(-90).center(0, 0).union(bar(-248, 263.5, 0, 54))
            put(ch, p.xf(a=sc * (-1) ** i, d=sc), 674 * sc)
    put(
        "∅",
        ring(0, 0, 293, 293, HORIZONTAL * 0.94, HORIZONTAL * 0.87).union(
            stroke(-254, -344, 254, 344, 49)
        ),
        728,
    )
    h = TEXT_H
    t = HORIZONTAL * 0.94
    exists = rect(235 - t, 0, 235, h).union(
        rect(-235, 0, 231, t), rect(-235, h - t, 231, h), rect(-206, (h - t) / 2, 231, (h + t) / 2)
    )
    put("∃", exists, 623, h / 2)
    put("∀", vee(620, h, 63).union(bar(-181, 181, h * 0.635, 52)), 692, h / 2)
    put("¬", bar(-279, 279, 0, 55).union(stroke(252, 0, 252, -227, 54)), 689, 197)
    put("∖", stroke(-170, 273, 170, -273, 51), 449)
    put("⊥", bar(-300, 300, 0, 56).union(stroke(0, 0, 0, 651, 55)), 736, 318)
    put("⊤", b["⊥"].outline.xf(d=-1), b["⊥"].width, 318)
    for ch, orig in zip("≠≢≁≄≇≉≮≯≰≱⊄⊅⊈⊉∉∌∄", " =≡∼≃≅≈<>≤≥⊂⊃⊆⊇∈∋∃".strip()):
        neg(ch, orig)
    for ch in "+−=×÷±∓<>≤≥∞∼≈∈∉∪∩∧∨⋅∘":
        n = b.n(ch)
        g = b[n]
        alts = []
        for i in (1, 2):
            w = g.width + 24 * i
            p = g.outline.xf(a=1 + 0.016 * i, d=1 + 0.033 * i).center(w / 2, AXIS)
            alts.append(b.set(n + f".sub{i}", p, w, g.origin))
        b.feats["ssty"][n] = alts


def delta_mark():
    return (
        poly((0, 390), (21, 390), (210, 0), (-211, 0)).orient()
        + poly((-139, 40), (121, 40), (-10, 312)).orient().reverse()
    )


def lemniscate():
    # Draw one broad falling stroke and a narrow return. Construct the
    # counters separately so the crossing has a continuous outer contour.
    outer = ink("""M-15 58 C54 146 108 201 213 201
       C319 201 396 119 396 6 C396 -100 319 -201 206 -201
       C116 -201 60 -153 15 -58 C-54 -146 -108 -201 -213 -201
       C-319 -201 -396 -119 -396 -6 C-396 100 -319 201 -206 201
       C-116 201 -60 153 -15 58 Z""")
    a = ink("""M17 16 C65 -42 131 -125 226 -125 C305 -125 347 -62 347 6
      C347 81 299 132 223 132 C145 132 80 96 17 16 Z""")
    return outer + a.reverse() + a.rotate(180).reverse()
