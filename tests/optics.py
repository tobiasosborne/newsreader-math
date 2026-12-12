"""Look for design regressions FontForge cannot recognise on its own."""

import sys
import unicodedata as ud
from pathlib import Path

from fontTools.ttLib import TTFont

sys.path.insert(0, "src")
from ink import read

fonts = [TTFont(p) for p in sorted(Path("fonts").glob("NewsreaderMath*-Regular.otf"))]
assert len(fonts) == 3
gs = [f.getGlyphSet() for f in fonts]
rev = {v: chr(k) for k, v in fonts[0].getBestCmap().items()}
order = fonts[0].getGlyphOrder()
assert all(f.getGlyphOrder() == order for f in fonts)
blanks = 0
for n in order:
    ps = [list(read(g, n).parts()) for g in gs]
    counts = [(sum(q.area() > 0 for q in parts), sum(q.area() < 0 for q in parts)) for parts in ps]
    assert len(set(counts)) == 1, (n, counts)
    if not ps[0]:
        assert ud.category(rev[n]) in ("Zs", "Cf"), n
        blanks += 1
        continue
    assert counts[0][0] > 0
    assert min(abs(q.area()) for parts in ps for q in parts) > 340, (n, counts)
print(
    f"Compared component and counter counts for {len(order):,} glyphs in all three cuts. {blanks} intentional spaces or controls. No contour under 340 square output units."
)
for f, g in zip(fonts, gs):
    c = f.getBestCmap()
    axis = f["MATH"].table.MathConstants.AxisHeight.Value
    family = f["name"].getDebugName(1)

    def load(ch, suf=""):
        name = c[ord(ch)] + suf
        return read(g, name).move(-g[name].width / 2, -axis)

    worst = 0
    for ch, num in zip("∮∯∰", (1, 2, 3)):
        for suf in ("", ".large", ".erect", ".erect.large"):
            p = load(ch, suf)
            holes = sorted([q for q in p.parts() if q.area() < 0], key=lambda q: q.box[0])
            assert len(holes) == num + 1, (ch, suf)
            for a, b in zip(holes, holes[::-1]):
                # Inner apertures are point reflections about the axis.
                error = abs(1 - a.area() / b.area())
                worst = max(worst, error)
                assert error < 0.000001, (ch, suf, error)
                assert abs(a.box[0] + b.box[2]) < 4, (ch, suf, a.box, b.box)
                assert abs(a.box[1] + b.box[3]) < 5, (ch, suf, a.box, b.box)
    for ch in "⊕⊖⊗⊙⊘⊚⊛⊞⊟⊠⊡⨀⨁⨂":
        for suf in ("", ".large") if ch in "⨀⨁⨂" else ("",):
            p = load(ch, suf)
            assert abs(p.width - p.height) <= 1, (ch, suf)
            x, y, X, Y = p.box
            assert max(abs(x + X), abs(y + Y)) <= 1, (ch, suf, p.box)
    for ch, count in zip("⃡↚↛↮⇍⇏⇎⊕⊗⊞⊠⊖⊘", (0, 0, 0, 0, 1, 1, 2, 4, 4, 4, 4, 2, 2)):
        assert sum(p.area() < 0 for p in load(ch).parts()) == count, ch
    for ch in "∛∜":
        for suf in ["", ".foot"] + [".v" + str(i) for i in range(1, 15)]:
            p = load(ch, suf)
            digit = sorted(p.parts(), key=lambda z: z.height)[-2]
            assert 0.44 < digit.width / digit.height < 1, (ch, suf, digit.box)
    for left, right in ("()", "{}", "[]", "⌊⌋", "⌈⌉", "⟦⟧", "⟨⟩", "⟪⟫"):
        for j in range(17 if left in "⟨⟪" else 13):
            suf = ".v" + str(j) if j else ""
            a, b = load(left, suf), load(right, suf)
            assert max(abs(v - w) for v, w in zip(a.xf(a=-1).box, b.box)) <= 1
            assert abs(1 - a.area() / b.area()) < 0.008
    print(
        f"{family} passed ring, arrowhead, radical-index and mirrored fence checks. Largest paired aperture difference across ∮ ∯ ∰ was {worst:.2%}."
    )
