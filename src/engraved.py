"""Channel studies for the double-struck alphabet."""

import pathops

from master import Elevate


def channels(p, t):
    a = pathops.Path()
    p.xf(a=4, d=4).replay(a.getPen())
    border = pathops.Path(a)
    border.stroke(t * 8, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    border.convertConicsToQuads(0.5)
    inside = pathops.op(a, border, pathops.PathOp.DIFFERENCE, clockwise=False)
    out = Elevate()
    inside.draw(out)
    return list(out.p.xf(a=0.25, d=0.25).parts())


def perforate(p, t, minimum=1350):
    q = p
    for part in channels(p, t):
        if part.area() > minimum and min(part.width, part.height) > 30:
            q += part.reverse()
    return q


# These are coordinates on the 28 pt bold design. It has enough contrast
# to split the stem without opening the bar across H or the shoulder of n.
# Straight mitres replace the round islands an uncorrected inset would leave.
import string

from design import TEXT_H, TEXT_X, WIDTH
from ink import Ink, ink, poly, rect
from master import Master

DIAGONALS = {
    "A": "M344 580 L364 637 L631 43 H568 Z",
    "M": "M195 637 H273 L496 100 L470 36 H455 Z M780 637 H839 L886 41 H815 Z",
    "N": "M172 637 H252 L617 122 V45 H606 Z",
    "V": "M104 636 H174 L406 92 L384 36 H358 Z",
    "W": "M106 637 H180 L336 112 L301 36 H276 Z M523 557 L550 638 H577 L779 103 L756 36 H737 Z",
    "X": "M137 638 H220 L647 41 H557 Z",
    "Y": "M114 638 H190 L406 322 V41 H338 V306 Z",
    "Z": "M103 41 L473 637 H544 L169 41 Z",
    "v": "M90 407 H156 L277 78 L268 33 H259 Z",
    "w": "M96 409 H153 L258 99 L234 32 H212 Z M399 345 L419 411 H443 L552 90 L538 34 H528 Z",
    "x": "M106 408 H160 L430 36 H377 Z",
    "y": "M98 410 H159 L313 64 L291 18 Z",
    "z": "M84 38 L314 408 H369 L140 38 Z",
    "4": "M333 37 H409 V646 H361 L333 601 Z",
}


def upright(ch, p):
    small = ch.islower() or ch.isdigit()
    t = 36 if small else 40
    # Keep one continuous main channel through all the cross-stroke joins.
    cuts = [q for q in channels(p, t) if q.area() > 1380 and min(q.height, q.width) > 35]
    if ch in DIAGONALS:
        cuts = [] if ch != "y" else [q for q in cuts if q.box[3] < 0]
        cuts.extend(q.orient() for q in ink(DIAGONALS[ch]).parts())
    if ch in "BDEFIHKLPRT":
        cuts = [q for q in cuts if q.box[0] > 300 and ch not in "HT"]
        for x in {"H": [149, 612], "T": [313]}.get(ch, [149]):
            cuts.append(rect(x, 41, x + 70, 637))
    if ch in "bhkmpnr":
        cuts = [q for q in cuts if q.box[0] > 220]
        if ch == "b":
            cuts.append(ink("M101 57 L101 614 L81 646 L164 671 V60 Z"))
        elif ch in "hk":
            cuts.append(ink("M113 37 V604 L90 645 L175 670 V37 Z"))
        else:
            x, y = (115, -209) if ch == "p" else (122, 37)
            cuts.append(
                poly((x, y), (x, 352), (x - 22, 386), (x + 50, 407), (x + 61, 359), (x + 61, y))
            )
    if ch == "f":
        cuts = [q for q in cuts if q.height < 200]
        cuts.append(ink("M132 37 V455 C132 520 156 581 199 614 C191 578 192 554 192 521 V37 Z"))
    if ch == "t":
        cuts = [ink("M116 452 L173 489 V135 C173 78 205 49 252 34 C150 5 113 40 113 123 Z")]
    # The smallest light traps are at the end of the C, the downturned
    # tip on Z, the tail of J, and the ear above g. Open them separately.
    if ch in "CEFGJLSTZag":
        cuts += [
            q
            for q in channels(p, 29)
            if 1200 < q.area() < 6350
            and min(q.height, q.width) > 27
            and (ch != "g" or q.box[1] > 300)
        ]
    # A thin spur in the relief of these letters can fold on a 2000-unit
    # grid. Set their tips by hand and leave a clean point at each end.
    if ch == "R":
        cuts = [q for q in cuts if q.box[0] < 400 or q.box[1] > 310]
        cuts.append(
            ink(
                "M443 300 C513 296 521 272 542 216 L584 92 Q596 58 608 37 C537 36 525 45 505 106 L466 232 Q453 279 443 300 Z"
            )
        )
    if ch == "S":
        cuts = [q for q in cuts if q.box[3] > 160]
        cuts.append(ink("M84 138 L107 40 L176 23 L153 44 Z"))
    if ch == "g":
        cuts = [q for q in cuts if q.box[1] < 150 or q.box[0] > 210]
        cuts.append(
            ink(
                "M146 405 C104 388 69 351 69 295 C69 232 109 201 161 178 C120 241 123 350 146 405 Z"
            )
        )
    return cuts


FONT = Master(0, 28, 655)


def base(ch):
    return FONT.outline(ch)


def drawing(ch):
    p = base(ch)
    for c in upright(ch, p):
        p += c.reverse()
    return p


def cp(ch):
    if ch.isdigit():
        return chr(0x1D7D8 + int(ch))
    return dict(zip("CHNPQRZ", "ℂℍℕℙℚℝℤ")).get(
        ch, chr(0x1D538 + (string.ascii_uppercase + string.ascii_lowercase).index(ch))
    )


def install(b):
    def register(c, ch, p, it=False):
        cap = ch.isupper() or ch.isdigit()
        sy = TEXT_H / FONT.cap if cap else TEXT_X / FONT.xh
        sx = WIDTH * (1.042 if cap else 1.074)
        p = p.xf(a=sx, d=sy)
        l = r = 51 if cap else 41
        if ch in "AVWXYvwxzy":
            l = r = 26
        if ch in "jJ":
            l = 10
        if ch in "Rf":
            r = 17
        if it:
            l = 30
            r = 27
        w = p.width + l + r
        if ch.isdigit():
            w = max(698 * WIDTH, p.width + 62)
            l = (w - p.width) * 0.5
        p = p.move(l - p.box[0])
        key = b.n(c)
        keys = [key, key + ".s1", key + ".s2"]
        b.feats["ssty"][key] = keys[1:]
        if ch in "ij":
            d = [key + ".bare", key + ".bare.s1", key + ".bare.s2"]
            b.feats["ssty"][d[0]] = d[1:]
        for j, k in enumerate(keys):
            a = 1 + j * 0.05
            h = 1 + j * 0.018
            w0 = w * a + 20 * j
            body = p.xf(a=a, d=h, x=10 * j)
            kern = {"TopRight": ([180, 371], [-23, -48, -91])} if ch == "Q" else None
            b.set(
                k,
                body,
                w0,
                "Newsreader / double-struck " + ch,
                16 if it else 0,
                w0 * (0.63 if it else 0.5),
                kern,
            )
            if ch in "ij":
                bare = sum((z for z in body.parts() if z.box[1] < 550), Ink())
                b.set(d[j], bare, w0, "Newsreader / incised dotless", 0, w0 * 0.53)
                b.feats["dtls"][k] = d[j]

    for ch in string.ascii_letters + string.digits:
        register(cp(ch), ch, drawing(ch))
    italic = Master(1, 28, 655)
    for c, ch in zip("ⅅⅆⅇⅈⅉ", "Ddeij"):
        register(c, ch, perforate(italic.outline(ch), 32), True)
    import greek

    for ch, c in zip("πγΓΠ", "ℼℽℾℿ"):
        p = greek.draw(FONT, ch)
        if ch == "π":
            left = ink("M88 36 Q119 155 150 412 H198 L168 36 Z")
            right = ink("M392 413 H457 L459 104 Q451 55 476 29 Q379 7 379 74 Z")
            p += left.reverse() + right.reverse()
        elif ch == "γ":
            right = ink("M372 413 C425 386 404 250 382 169 Q513 373 465 413 Q426 434 372 413 Z")
            left = ink(
                "M44 399 C168 483 266 334 272 125 Q276 61 306 56 Q308 -223 247 -223 Q174 -225 195 -178 Q199 -125 236 -33 C239 29 202 156 125 348 Q104 414 44 399 Z"
            )
            p += left.reverse() + right.reverse()
        else:
            p = perforate(p, 36)
        register(c, ch, p)
