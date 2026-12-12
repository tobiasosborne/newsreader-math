"""Newsreader mathematical variables. Fit ink independently of text kerning."""

from string import ascii_letters, digits
from unicodedata import decomposition

import greek
from design import AXIS, HAIR
from ink import rect
from master import source, unite

# The right and left edges of a variable require space at different heights.
# Early-lifting pen strokes and left feet are allowed a little more freedom.
LEFT = dict(
    A=21,
    B=31,
    C=52,
    D=32,
    E=31,
    F=31,
    G=52,
    H=31,
    I=31,
    J=17,
    K=32,
    L=31,
    M=27,
    N=34,
    O=54,
    P=32,
    Q=51,
    R=32,
    S=43,
    T=23,
    U=36,
    V=22,
    W=24,
    X=18,
    Y=24,
    Z=29,
    a=34,
    b=36,
    c=42,
    d=36,
    e=42,
    f=1,
    g=8,
    h=27,
    i=50,
    j=4,
    k=28,
    l=44,
    m=37,
    n=37,
    o=43,
    p=9,
    q=35,
    r=38,
    s=34,
    t=38,
    u=35,
    v=35,
    w=36,
    x=22,
    y=7,
    z=30,
)
RIGHT = dict(
    A=26,
    B=43,
    C=22,
    D=45,
    E=22,
    F=13,
    G=27,
    H=22,
    I=22,
    J=20,
    K=19,
    L=25,
    M=23,
    N=16,
    O=48,
    P=24,
    Q=15,
    R=23,
    S=26,
    T=12,
    U=18,
    V=17,
    W=17,
    X=19,
    Y=12,
    Z=21,
    a=36,
    b=40,
    c=34,
    d=19,
    e=41,
    f=4,
    g=18,
    h=32,
    i=42,
    j=22,
    k=29,
    l=25,
    m=32,
    n=34,
    o=43,
    p=41,
    q=31,
    r=22,
    s=34,
    t=31,
    u=27,
    v=35,
    w=31,
    x=21,
    y=22,
    z=24,
)
IC = dict(
    A=0,
    B=21,
    C=64,
    D=20,
    E=75,
    F=101,
    G=51,
    H=79,
    I=88,
    J=120,
    K=73,
    L=0,
    M=75,
    N=113,
    O=18,
    P=76,
    Q=3,
    R=4,
    S=48,
    T=139,
    U=105,
    V=146,
    W=131,
    X=87,
    Y=137,
    Z=68,
    a=23,
    b=10,
    c=26,
    d=68,
    e=17,
    f=172,
    g=54,
    h=1,
    i=25,
    j=31,
    k=13,
    l=65,
    m=0,
    n=2,
    o=10,
    p=14,
    q=30,
    r=55,
    s=13,
    t=34,
    u=25,
    v=24,
    w=22,
    x=25,
    y=26,
    z=22,
    Γ=110,
    Λ=0,
    Δ=0,
    Θ=19,
    Ξ=72,
    Π=92,
    Σ=48,
    Υ=113,
    Φ=14,
    Ψ=104,
    Ω=6,
    α=24,
    β=53,
    γ=65,
    δ=59,
    ε=31,
    ζ=126,
    η=31,
    θ=45,
    ι=29,
    κ=21,
    λ=0,
    μ=3,
    ν=63,
    ξ=90,
    ο=10,
    π=66,
    ρ=13,
    ς=54,
    σ=80,
    τ=63,
    υ=15,
    φ=15,
    χ=30,
    ψ=34,
    ω=18,
)
ACC = dict(
    A=0.75,
    B=0.585,
    C=0.675,
    D=0.59,
    E=0.612,
    F=0.62,
    G=0.66,
    H=0.618,
    I=0.638,
    J=0.714,
    K=0.596,
    L=0.588,
    M=0.60,
    N=0.574,
    O=0.613,
    P=0.573,
    Q=0.591,
    R=0.561,
    S=0.608,
    T=0.541,
    U=0.57,
    V=0.515,
    W=0.542,
    X=0.594,
    Y=0.526,
    Z=0.628,
    a=0.616,
    b=0.506,
    c=0.604,
    d=0.801,
    e=0.631,
    f=0.683,
    g=0.61,
    h=0.477,
    i=0.754,
    j=0.812,
    k=0.489,
    l=0.758,
    m=0.568,
    n=0.591,
    o=0.603,
    p=0.556,
    q=0.68,
    r=0.596,
    s=0.604,
    t=0.681,
    u=0.571,
    v=0.584,
    w=0.535,
    x=0.553,
    y=0.58,
    z=0.65,
    α=0.62,
    β=0.704,
    γ=0.531,
    δ=0.614,
    ε=0.644,
    ζ=0.641,
    η=0.579,
    θ=0.663,
    ι=0.603,
    κ=0.58,
    λ=0.375,
    μ=0.579,
    ν=0.54,
    ξ=0.661,
    ο=0.603,
    π=0.544,
    ρ=0.697,
    σ=0.54,
    τ=0.585,
    υ=0.562,
    φ=0.62,
    χ=0.561,
    ψ=0.611,
    ω=0.547,
)
# First entry is the side-bearing reduction at the upper right for a high
# superscript, second at the lower right for subscripts. Distances in 1/1000 em.
SHOULDER = {
    "A": (-108, 1),
    "B": (-17, 0),
    "C": (-9, -25),
    "D": (-36, -12),
    "E": (0, -5),
    "F": (2, -103),
    "G": (-15, -4),
    "H": (1, 1),
    "I": (2, 0),
    "J": (0, -65),
    "K": (-5, 9),
    "L": (-102, 6),
    "M": (0, 0),
    "N": (3, -62),
    "O": (-31, -22),
    "P": (-18, -92),
    "Q": (-24, 24),
    "R": (-28, 7),
    "S": (-7, -8),
    "T": (3, -102),
    "U": (2, -54),
    "V": (3, -130),
    "W": (3, -98),
    "X": (2, 3),
    "Y": (0, -122),
    "Z": (-3, 4),
    "a": (-19, 0),
    "b": (-37, -6),
    "c": (-19, -8),
    "d": (4, -3),
    "e": (-17, -2),
    "f": (8, -74),
    "g": (3, 10),
    "h": (-42, 2),
    "i": (0, 0),
    "j": (1, -23),
    "k": (-18, -1),
    "l": (3, 0),
    "m": (-29, 0),
    "n": (-31, 0),
    "o": (-18, -8),
    "p": (-14, -3),
    "q": (-8, -3),
    "r": (-7, -52),
    "s": (-23, 4),
    "t": (-10, -8),
    "u": (-10, 1),
    "v": (-5, -41),
    "w": (-9, -16),
    "x": (-6, 4),
    "y": (0, -32),
    "z": (-11, 3),
    "Δ": (-84, 0),
    "Γ": (2, -98),
    "Λ": (-97, 2),
    "Σ": (0, 1),
    "Θ": (-32, -13),
    "Ψ": (-2, -80),
    "λ": (-73, 2),
    "ζ": (3, -52),
    "ξ": (4, -35),
    "γ": (-4, -38),
    "ν": (-4, -47),
    "σ": (2, -31),
    "τ": (2, -59),
    "π": (2, -24),
    "φ": (-15, -4),
    "ω": (-8, -2),
    "α": (-6, 1),
    "ψ": (-8, -6),
    "ϕ": (-15, -4),
}


def label(m, ch):
    if ch in ascii_letters + digits or ch in greek.SAME or ch == "ο":
        return "Newsreader / " + ("italic" if m.it else "roman") + f" {m.size:g} pt {m.weight}"
    return "Cut / mathematical Greek " + ch


def fit(p, m, ch, level=0, loose=False):
    it = m.it
    k = greek.SAME.get(ch, "o" if ch == "ο" else ch)
    cap = ch.isupper() or ch == "∇"
    extra = (0, 12, 23)[level]
    if it:
        l = LEFT.get(k, 30 if cap else 35)
        r = RIGHT.get(k, 28 if cap else 30)
        if k in "μρβφψχϕϱ":
            l = 10
        if k in "ξζπστνΓΥΨ":
            r = 17
        # Keep the original f and j curves. Let the returns use the space
        # below a neighbour's baseline and above its shoulder.
        if not loose and k == "f":
            l, r = -14, 4
        if not loose and k == "j":
            l, r = -16, 23
        if loose and k in "fj":
            l, r = 41, 35
        ic = IC.get(k, 24) * (1.02 if m.bold else 1.0)
    else:
        l = r = 51 if cap else 43
        if k in "AΛΔVWTY":
            l = r = 26
        if k in "vwxyzk":
            l = r = 26
        if k in "ΒΗΒΗΠEIL":
            l = 52
        if k in "fr":
            r = 18
        if k in "jJ":
            l = 5
        if k == "f":
            l = 32
        ic = 74 if k == "f" else 0
    adjust = 1 + 0.003 * (11 - min(34, m.size)) + 0.037 * m.bold
    l = l * adjust + extra
    r = r * adjust + extra
    p = p.move(l - p.box[0])
    w = p.width
    acc = l + w * (
        ACC.get(k, 0.603 if cap else 0.592)
        if it
        else {"f": 0.571, "j": 0.717, "J": 0.686, "Q": 0.5}.get(k, 0.5)
    )
    if ch == "∂":
        acc = l + w * (0.649 if m.it else 0.51)
    kern = None
    if k in SHOULDER:
        a, c = SHOULDER[k]
        magnify = 1 if it else 0.75
        hi = a * magnify
        lo = c * magnify
        if not it and k in "Qj":
            lo = 26
        kern = {
            "TopRight": ([212, 413, 548], [max(0, hi + 3), hi * 0.47, hi * 0.83, hi]),
            "BottomRight": ([20, 296, 414], [lo, lo * 0.87, lo * 0.43, max(0, lo)]),
        }
    # Recessed script forms of italic f and j otherwise leave a false word gap.
    if it and k in "fj":
        kern["TopLeft"] = ([170, 392], [0, -19, -41])
        kern["BottomLeft"] = ([231, 431], [4, 0, -13])
    return p, w + l + r - ic, ic, acc, kern


def letter(b, u, ch, it, bold):
    n = b.n(chr(u))
    series = [n, n + ".s1", n + ".s2"]
    b.feats["ssty"][n] = series[1:]
    dotless = None
    if ch in "ij":
        bare = b.n(("𝚤𝚥" if it else "ıȷ")[ch == "j"]) if not bold else n + ".bare"
        dotless = [bare, bare + ".s1", bare + ".s2"]
        b.feats["ssty"][bare] = dotless[1:]
    for level, target in enumerate(series):
        m = source(it, bold, level)
        p = m.outline(ch) if ch in ascii_letters + digits else greek.draw(m, ch)
        origin = label(m, ch)
        if ch in digits:
            width = m.advance("0") + level * 14
            p = p.center(width / 2)
            b.set(target, p, width, origin, accent=width / 2)
            continue

        def put(key, p, origin):
            p, w, ic, acc, kern = fit(p, m, ch, level, key.endswith(".open"))
            return b.set(key, p, w, origin, ic, acc, kern)

        if it and ch in "fj":
            b.feats["ss02"][target] = put(target + ".open", p, origin + " wide fit")
            origin += " fitted"
        put(target, p, origin)
        if dotless:
            g = b[target]
            body = max(g.outline.parts(), key=lambda z: z.height)
            d = dotless[level]
            b.set(d, body, g.width, origin + " dotless", g.ic, g.accent, g.kern)
            b.feats["dtls"][target] = d
    if it and ch in "fj":
        b.feats["ssty"][n + ".open"] = [z + ".open" for z in series[1:]]


def install(b):
    for ch in ascii_letters + digits + greek.GREEK:
        letter(b, ord(ch), ch, False, False)
    for start, length, it, bold in [
        (0x1D400, 52, 0, 1),
        (0x1D434, 52, 1, 0),
        (0x1D468, 52, 1, 1),
        (0x1D6A8, 58, 0, 1),
        (0x1D6E2, 58, 1, 0),
        (0x1D71C, 58, 1, 1),
        (0x1D7CE, 10, 0, 1),
        (0x1D7CA, 2, 0, 1),
    ]:
        for i in range(start, start + length):
            u = i if i != 0x1D455 else 0x210E
            ch = chr(int(decomposition(chr(u)).split()[-1], 16))
            letter(b, u, ch, bool(it), bool(bold))
    for ch, src in zip("∆Ωµ", "ΔΩμ"):
        b.g[b.n(ch)] = b[src]
    for ch, src in zip("ℏħ", "ℎh"):
        g = b[src]
        a = g.outline
        x = a.box[0] + (181 if ch == "ℏ" else 122)
        y = source().xh + 86
        t = max(35, HAIR * 0.86)
        bar = rect(-163, -t / 2, 165, t / 2).xf(b=0.165 if ch == "ℏ" else 0, x=x, y=y)
        b.set(ch, unite(a, bar), g.width, "Newsreader / barred h", g.ic, g.accent, g.kern)
        b.feats["ssty"].pop(b.n(ch), None)
    m = source()
    for u, n in m.tt.getBestCmap().items():
        ch = chr(u)
        if (
            u < 0x20
            or ch in ascii_letters + digits + "ıȷħ"
            or (u >= 0x370 and ch not in "“”‘’†‡§¶‰⁄°£¥€©®–—")
        ):
            continue
        if not (ch.isalpha() or ch in " .,;:!?@%&#$“”‘’†‡§¶‰⁄°£¥€©®–—-*<>+="):
            continue
        p = m.outline(ch)
        w = m.advance(ch)
        if ch in ",.":
            w = 257
            p = p.center(w / 2)
        if ch == ":":
            w = 281
            p = p.center(w / 2, AXIS)
        b.set(ch, p, w, "Newsreader / roman text")
        b.feats["ssty"].pop(b.n(ch), None)
    greek.extended(b, m)
