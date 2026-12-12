"""Large operators. The typographic Σ and Π share components with their display
sizes. An integral is built from the two hooks of the selected italic f."""

from design import HAIR, HORIZONTAL, OPSZ, STEM, WIDTH
from greek import sum_body
from ink import AXIS, Ink, bar, ink, oval, poly, rect, repeat, ring, subtract
from master import Master, unite


def parameters(large):
    rate = 1.0 if not large else 1.318
    H = 972 if not large else 1387
    v = STEM * (1.20 if not large else 1.51)
    h = (HORIZONTAL + 8) * rate
    serif = max(21, (HORIZONTAL - 22) * rate)
    return WIDTH * rate, H, v, h, serif


def sigma(large):
    k, h, t, r, s = parameters(large)
    return sum_body(round(k * 866), h, t, r, s).fit(h=h)


def product(large):
    k, h, t, r, s = parameters(large)
    w = 966 * k
    x = t + 106 * k
    foot = 106 * k
    # The upper and lower wedge serifs on the text I are planes, not fillets.
    p = poly(
        (0, h),
        (w, h),
        (w, h - s),
        (w - foot, h - s - 27 * k),
        (w - foot, s + 26 * k),
        (w, s),
        (w, 0),
        (w - x - foot, 0),
        (w - x - foot, s),
        (w - x, s + 26 * k),
        (w - x, h - r),
        (x, h - r),
        (x, s + 26 * k),
        (x + foot, s),
        (x + foot, 0),
        (0, 0),
        (0, s),
        (foot, s + 26 * k),
        (foot, h - s - 27 * k),
        (0, h - s),
    )
    return p


def integral(large, upright=False):
    m = Master(True, min(68, OPSZ * (1.35 if large else 1)), 407 if not large else 430)
    stroke = max(m.raw("f").parts(), key=lambda z: z.height)
    long = []
    for i, (op, pts) in enumerate(stroke.value):
        if op == "lineTo":
            a, b = stroke.value[i - 1][1][-1], pts[-1]
            if abs(b[1] - a[1]) > 284:
                long.append((b[0] - a[0]) / (b[1] - a[1]))
    assert len(long) == 2
    sl = sum(long) / 2
    height = (1068, 2108)[large]
    sy = (1.03, 1.30)[large]
    sx = (0.949, 1.327)[large]
    gap = height - stroke.height * sy
    # Cancel the slight taper of the original f in the lengthened shaft.
    # Place both line segments about the axis and transfer their endpoint
    # shifts to the adjacent cubic handles, including the wraparound join.
    adjust = {}
    middle = (stroke.box[1] + stroke.box[3]) / 2
    for i, (op, pts) in enumerate(stroke.value):
        if op != "lineTo":
            continue
        a, b = stroke.value[i - 1][1][-1], pts[-1]
        if abs(b[1] - a[1]) < 284:
            continue
        delta = sl - (b[0] - a[0]) / (b[1] - a[1])
        for z in [a, b]:
            adjust[z] = (z[1] - middle) * delta
        before = stroke.value[i - 1 if i > 1 else -2][1][-2]
        after = stroke.value[i + 1][1][0]
        for knot, ctrl in ((a, before), (b, after)):
            adjust[ctrl] = adjust[knot] + (ctrl[1] - knot[1]) * delta

    def move(pt):
        x, y = pt
        x += adjust.get(pt, 0)
        if upright:
            x -= y * sl
        rise = gap if y > 290 else 0
        return (sx * x + (0 if upright else sl * sx / sy * rise), sy * y + rise)

    q = Ink()
    q.value = [(op, tuple(map(move, pts))) for op, pts in stroke.value]
    # The upper and lower hooks do not extend equally far. Register every
    # mark against the two *edges* of the nib at the mathematical axis.
    p = unite(q).center(y=0)
    sides = []
    x, y = p.value[0][1][0]
    for op, pts in p.value:
        if op == "lineTo":
            X, Y = pts[0]
            if (Y > 0) != (y > 0):
                sides.append((X * y - x * Y) / (y - Y))
        if pts:
            x, y = pts[-1]
    assert len(sides) == 2, sides
    return p.move(-sum(sides) / 2)


def big(
    b, ch, drawings, widths, ic=(0, 0), origin="Newsreader Math / large operator", registered=False
):
    n = b.n(ch)
    sizes = []
    for i, (p, w) in enumerate(zip(drawings, widths)):
        key = n if not i else n + ".large"
        b.set(
            key,
            p.move(w * 0.5, AXIS) if registered else p.center(w * 0.5, AXIS),
            w,
            origin,
            ic[i],
            w * 0.5,
        )
        sizes.append((key, p.height))
    b.variants(n, sizes)
    b.feats["ssty"].pop(n, None)


def circ_mark(ch, z, num, step):
    rx = (204, 304)[z]
    d = (step * (num - 1)) / 2
    t = HAIR * (0.83, 1.04)[z]
    if ch in "∮∯∰":
        return ring(0, 0, rx + d, rx, t, t * 0.94)
    if ch in "∱∲∳⨑":
        arc = ring(0, 0, rx, rx, t)
        if ch in "∱⨑":
            arc = subtract(arc, rect(-rx - 10, -rx - 12, rx + 10, -16))
        # Put the arrow on the free shoulder where it clears the stem.
        head = ink("M-55 94 Q-13 34 66 9 V-9 Q-13 -34 -55 -94 L-76 -79 L-27 0 L-76 79 Z")
        head = head.xf(a=rx / 210, d=rx / 210).move(y=rx - t / 2).rotate(-67)
        if ch == "∳":
            head = head.xf(a=-1).rotate(-134)
        arrow = unite(arc, head)
        return arrow.xf(d=-1 if ch == "⨑" else 1)
    if ch == "⨐":
        edge = ring(0, 0, rx, rx, t)
        return subtract(edge, poly((0, 0), (rx * 1.72, rx * 0.83), (rx * 1.72, -rx * 1.46)))
    if ch == "⨖":
        return rect(-rx, -rx, rx, rx) + rect(-rx + t, -rx + t, rx - t, rx - t).reverse()
    if ch in "⨙⨚":
        from signs import cup

        a = cup(rx * 1.5, rx * 1.7, t)
        return a.center(0, 0).xf(d=-1 if ch == "⨙" else 1)
    if ch == "⨗":
        q = ink(
            "M-282 0 L-154 131 L-128 113 L-195 26 H172 C341 26 345 -198 194 -198 H141 V-150 H183 C275 -150 272 -26 183 -26 H-195 L-128 -113 L-154 -131 Z"
        )
        return q.xf(a=rx / 203, d=rx / 203)
    if ch in "⨍⨎⨏⨘⨛⨜":
        q = bar(-rx, rx, 0, t)
        if ch == "⨎":
            q = repeat(q, 2, dy=t * 2.7).center(0, 0)
        if ch == "⨏":
            q = q.rotate(36)
        if ch == "⨘":
            q = unite(q, q.rotate(90)).rotate(45)
        if ch in "⨛⨜":
            q = q.move(y=((1068, 2108)[z] / 2 + 119) * (1 if ch == "⨛" else -1))
        return q
    return Ink()


def interrupted(stem, ch, i):
    # The line integral distinguished by a dot has a genuine break. The
    # limbs meet the contour at its top and bottom, leaving the dot clear.
    rx = (218, 310)[i]
    t = HAIR * (0.88, 1.10)[i]
    y = rx - t * 0.53
    mid = oval(0, 0, rx * 0.352)
    opening = rect(-900, -y, 900, y)
    upper = subtract(stem, opening)
    if ch == "⨒":
        outer = rect(-rx, -rx, rx, rx)
        inner = rect(-rx - 1, -rx + t, rx - t, rx - t)
        frame = subtract(outer, inner)
        frame = subtract(frame, rect(-rx - 2, -rx - 2, -rx * 0.5, rx * 0.8))
        frame = subtract(frame, rect(-rx - 2, rx * 0.78, -rx * 0.10, rx + 2))
    else:
        frame = ring(0, 0, rx, rx, t)
        if ch != "⨕":
            reach = rx * (0.34 if ch == "⨓" else 1.08)
            frame = subtract(
                frame,
                poly((0, 0), (-reach, rx), (-2 * rx, rx * 2), (-2 * rx, -rx * 2), (-reach, -rx)),
            )
    return unite(frame, upper, mid)


def install(b):
    for ch, draw in [("∑", sigma), ("∏", product), ("∐", lambda i: product(i).xf(d=-1))]:
        paths = [draw(i) for i in [0, 1]]
        big(b, ch, paths, [p.width + s for p, s in zip(paths, [130, 169])])
    # The white centre follows both diagonals. Thicken the operator first.
    from master import grade

    two = []
    for i in (0, 1):
        p = sigma(i)
        q = unite(grade(p, 34 + i * 9, 13))
        # Locate the channel at a fixed distance from the edge of the wide form.
        from engraved import perforate

        two.append(perforate(q, 32 if not i else 41, minimum=8500))
    big(b, "⅀", two, [p.width + 140 for p in two])
    for upright in (False, True):
        stems = [integral(i, upright) for i in [0, 1]]
        for ch in "∫∬∭⨌∮∯∰∱∲∳⨍⨎⨏⨐⨑⨒⨓⨔⨕⨖⨗⨘⨙⨚⨛⨜":
            num = {"∬": 2, "∭": 3, "⨌": 4, "∯": 2, "∰": 3}.get(ch, 1)
            rows = []
            widths = []
            ics = []
            for i, stem in enumerate(stems):
                step = (0.57, 0.465)[i] * (stems[i].width if not upright else stem.width * 1.42)
                step = max(step, (351, 509)[i] * WIDTH)
                p = repeat(stem, num, step).move(-step * (num - 1) / 2)
                mark = circ_mark(ch, i, num, step)
                if ch in "⨒⨓⨔⨕":
                    p = interrupted(p, ch, i)
                if ch in "⨛⨜":
                    mark = mark.move((1 if ch == "⨛" else -1) * stem.width * 0.24)
                if mark.value:
                    p = unite(p, mark)
                if ch in "∮∯∰":
                    # Cut both sides with one template. Reflect the left
                    # counter(s) about the shaft before grid fitting so
                    # rounding cannot change the balance of a small ring.
                    from ink import final_outline

                    body = sum((part for part in p.parts() if part.area() > 0), Ink())
                    holes = sorted(
                        (part for part in p.parts() if part.area() < 0), key=lambda q: q.box[0]
                    )
                    assert len(holes) == num + 1
                    for a in holes[: len(holes) // 2]:
                        a = final_outline(a.xf(a=2, d=2)).xf(a=0.5, d=0.5)
                        body += a + a.xf(a=-1, d=-1)
                    if len(holes) % 2:
                        body += holes[len(holes) // 2]
                    p = body
                rows.append(p)
                ics.append(0 if upright else (288, 512)[i] * WIDTH)
                widths.append(round(max(p.width + 116, step * (num - 1) + (684, 855)[i] * WIDTH)))
            key = b.n(ch)
            if upright:
                b.feats["ss03"][key] = key + ".erect"
                key += ".erect"
            big(b, key, rows, widths, ics, "Newsreader / integral from italic f", registered=True)
