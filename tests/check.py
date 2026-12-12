# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

"""Font, layout and PDF checks. Run at the root of the local build."""

import csv
import hashlib
import re
import subprocess as sp
import unicodedata as ud
from pathlib import Path

import ots
import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

summary = []


def record(s):
    print(s, flush=True)
    summary.append(s)


def run(*argv):
    result = sp.run(argv, stdout=sp.PIPE, stderr=sp.STDOUT, text=True, errors="replace")
    if result.returncode:
        raise RuntimeError(result.stdout[-2000:])
    return result.stdout


def kps(name):
    return Path(run("kpsewhich", name).strip()).read_text()


def has_ink(g):
    pen = BoundsPen(None)
    gs[g].draw(pen)
    return bool(pen.bounds and pen.bounds[2] > pen.bounds[0] and pen.bounds[3] > pen.bounds[1])


for cut, rule, axis in [("Text", 49, 242), ("Caption", 59, 255), ("Display", 35, 231)]:
    path = Path("fonts/NewsreaderMath" + ("" if cut == "Text" else cut) + "-Regular.otf")
    font = TTFont(path)
    c = font.getBestCmap()
    gs = font.getGlyphSet()
    raw = path.read_bytes()
    record("Newsreader Math 1.000 / " + cut)
    assert font["name"].getDebugName(5) == "Version 1.000"
    record("SHA-256  " + hashlib.sha256(raw).hexdigest())
    r = ots.sanitize(str(path), "work/sanitized.otf", capture_output=True)
    assert r.returncode == 0 and not r.stderr, r.stderr
    assert "MATH" in TTFont("work/sanitized.otf")
    record("OpenType Sanitizer passed and retained MATH.")
    ledger = list(
        csv.DictReader(open("glyphs-" + cut.lower() + ".tsv", encoding="utf8"), delimiter="\t")
    )
    assert [row["glyph"] for row in ledger] == font.getGlyphOrder()
    pua = sum(ud.category(chr(k)) == "Co" for k in c)
    record(
        f"{len(gs):,} glyphs. {len(c) - pua:,} standard code points and {pua} private AMS slots."
    )
    syms = {
        int(k, 16)
        for k in re.findall(r'UnicodeMathSymbol\{"([0-9A-Fa-f]+)\}', kps("unicode-math-table.tex"))
    }
    assert len(syms) > 2400
    missed = [hex(u) for u in syms if u not in c or not has_ink(c[u])]
    assert not missed, missed
    record(f"All {len(syms):,} distinct unicode-math-table.tex code points have ink.")
    for a, z in [(0x2190, 0x2300), (0x27C0, 0x2800), (0x2900, 0x2B00), (0x1D400, 0x1D800)]:
        assert all(i in c for i in range(a, z) if ud.category(chr(i)) != "Cn")
    math = font["MATH"].table
    v = math.MathVariants
    for direct in ("Vert", "Horiz"):
        vs = getattr(v, direct + "GlyphConstruction")
        count = 0
        for r in vs:
            widths = [q.AdvanceMeasurement for q in r.MathGlyphVariantRecord]
            assert widths == sorted(set(widths)) and all(widths)
            assert all(has_ink(q.VariantGlyph) for q in r.MathGlyphVariantRecord)
            if not r.GlyphAssembly:
                continue
            count += 1
            parts = r.GlyphAssembly.PartRecords
            assert any(p.PartFlags & 1 for p in parts)
            for p in parts:
                assert has_ink(p.glyph)
                assert max(p.StartConnectorLength, p.EndConnectorLength) <= p.FullAdvance
                if p.PartFlags & 1:
                    assert (
                        min(p.StartConnectorLength, p.EndConnectorLength) >= v.MinConnectorOverlap
                    )
            for repeats in (0, 1, 2):
                expanded = [p for p in parts for _ in range(repeats if p.PartFlags & 1 else 1)]
                for p, q in zip(expanded, expanded[1:]):
                    assert (
                        min(p.EndConnectorLength, q.StartConnectorLength) >= v.MinConnectorOverlap
                    ), (
                        p.glyph,
                        q.glyph,
                    )
        record(
            f"{len(vs)} {dict(Vert='vertical', Horiz='horizontal')[direct]} constructions, including {count} assemblies. Variant order and connector lengths passed."
        )
    assert (
        math.MathConstants.FractionRuleThickness.Value
        == math.MathConstants.RadicalRuleThickness.Value
        == 2 * rule
    )
    assert math.MathConstants.AxisHeight.Value == 2 * axis
    hbfont = hb.Font(hb.Face(raw))

    def glyph(string, **features):
        buf = hb.Buffer()
        buf.add_str(string)
        buf.script = "math"
        buf.direction = "ltr"
        hb.shape(hbfont, buf, features)
        info = buf.glyph_infos
        assert len(info) == 1 and info[0].codepoint
        return info[0].codepoint

    for char in "02az𝑥𝑓𝑖ℎ𝜋𝛽𝐶𝑋𝐼𝐓𝐳𝑭𝒘":
        assert len(set(glyph(char, ssty=i) for i in range(3))) == 3, char
    for char in "ij𝑖𝑗":
        assert glyph(char) != glyph(char, dtls=1)
    assert glyph("𝒜\ufe00") != glyph("𝒜\ufe01") == glyph("𝒜", ss01=1)
    assert glyph("0") != glyph("0\ufe00")
    for char, tag in [
        ("𝑓", "ss02"),
        ("𝑗", "ss02"),
        ("∫", "ss03"),
        ("∬", "ss03"),
        ("\u0302", "flac"),
    ]:
        assert glyph(char) != glyph(char, **{tag: 1})
    for char in "𝑓𝑗":
        for level in [1, 2]:
            assert glyph(char, ssty=level, ss02=1) != glyph(char, ssty=level)
    for ch in "⨒⨓⨔⨕":
        from fontTools.pens.recordingPen import RecordingPen

        for suf in ("", ".large", ".erect", ".erect.large"):
            p = RecordingPen()
            gs[c[ord(ch)] + suf].draw(p)
            assert sum(op == "moveTo" for op, pts in p.value) == (3 if ch == "⨕" else 2)
    record(
        "HarfBuzz selected two script levels, dotless letters, roundhand, slashed zero, wide returns, upright integrals and flat accents."
    )
for pdf, expected in [
    ("Newsreader-Math", 8),
    ("LuaLaTeX", 2),
    ("XeLaTeX", 2),
    ("Start-Typst", 1),
    ("Start-LuaLaTeX", 1),
    ("Start-XeLaTeX", 1),
]:
    file = f"proofs/{pdf}.pdf"
    assert re.search(rf"Pages:\s*{expected}\b", run("pdfinfo", file)), file
    names = run("pdffonts", file).splitlines()[2:]
    assert all("Newsreader" in n and "yes" in n for n in names), names
    for cut in ("", "Display", "Caption"):
        assert any("NewsreaderMath" + cut + "-Regular" in n for n in names), names
record(
    "The book and all five engine samples embed all three optical cuts and only Newsreader families."
)
src = re.sub(r"%.*", "", kps("amssymb.sty"))
names = list(dict.fromkeys(re.findall(r"\\DeclareMathSymbol\s*\{?\\([A-Za-z]+)", src)))
assert len(names) >= 200
extras = "restriction Doteq doublecup doublecap llless gggtr ulcorner urcorner llcorner lrcorner dasharrow dashrightarrow dashleftarrow Box Diamond leadsto lhd rhd unlhd unrhd".split()
commands = names + extras
tex = r"""\documentclass{article}
\usepackage{newsreader-math}
\setmathfont{NewsreaderMath-Regular.otf}[Path=fonts/]
\pagestyle{empty}
\begin{document}
\setlength\parindent{0pt}
"""
for i in range(0, len(commands), 16):
    tex += "".join(r"\makebox[19pt]{$" + "\\" + n + "$}" for n in commands[i : i + 16]) + "\\par\n"
Path("work/ams.tex").write_text(tex + r"\end{document}")
for engine in ("lualatex", "xelatex"):
    out = run(
        engine,
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-output-directory=work",
        "-jobname=ams-" + engine,
        "work/ams.tex",
    )
    assert not re.search("Missing character|Overfull|Undefined control", out), out[-800:]
    names_used = run("pdffonts", f"work/ams-{engine}.pdf").splitlines()[2:]
    assert names_used and all("NewsreaderMath-Regular" in s for s in names_used), names_used
    record(
        f"{engine} passed {len(names)} amssymb declarations and {len(extras)} companion commands without fallback."
    )
record(run("typst", "--version").strip())
for cmd in ["lualatex", "xelatex"]:
    record(run(cmd, "--version").splitlines()[0])
Path("work/audit.txt").write_text("\n".join(summary) + "\n")
