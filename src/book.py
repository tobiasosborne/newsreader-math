"""OpenType layout and source selection for the local Newsreader Math build."""

import csv
import os
import unicodedata as ud
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.otlLib.builder import buildMathTable
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont

from design import CUT, NAME, OPSZ, PS, TEXT_H, TEXT_X, WIDTH
from ink import AXIS, RULE, Ink, final_outline, read, with_extrema
from master import FILES_TT

ROOT = Path(__file__).resolve().parents[1]


def stix():
    p = ROOT / "sources" / "STIXTwoMath-Regular.otf"
    return TTFont(p, recalcTimestamp=False)


@dataclass
class Glyph:
    outline: Ink
    width: float
    origin: str
    ic: float = 0
    accent: float | None = None
    kern: dict | None = None


def scale(n):
    return round(n * 2)


def namesource(f, index):
    return f["name"].getDebugName(index) or ""


def glyph_name(i):
    return f"uni{i:04X}" if i <= 65535 else f"u{i:05X}"


class Book:
    def __init__(self):
        self.base = stix()
        self.bgs = self.base.getGlyphSet()
        self.bc = self.base.getBestCmap().copy()
        self.g = {}
        self.c = {}
        self.v, self.h, self.va, self.ha = {}, {}, {}, {}
        self.feats = defaultdict(dict)
        self.uvs = []
        self.ext = set()
        self._extended_repertoire()

    def n(self, key):
        if len(key) > 1:
            return key
        i = ord(key)
        if i not in self.c:
            self.c[i] = self.bc.get(i, glyph_name(i))
        return self.c[i]

    def set(self, key, p, w, origin="Newsreader Math", ic=0, accent=None, kern=None):
        n = self.n(key)
        self.g[n] = Glyph(p, w, origin, ic, accent, kern)
        return n

    def __getitem__(self, key):
        return self.g[self.n(key)]

    def variants(self, key, items, vertical=True, parts=None, ic=0):
        n = self.n(key)
        v, a = (self.v, self.va) if vertical else (self.h, self.ha)
        v[n] = [(self.n(g), size) for g, size in items]
        a.pop(n, None)
        if parts:
            a[n] = (parts, ic)

    def _extended_repertoire(self):
        """Keep Unicode mathematics, constructions, variation sequences and secondary alphabets."""
        f = self.base
        t = f["MATH"].table
        gi = t.MathGlyphInfo

        def values(info, cov, rec):
            return {n: r.Value for n, r in zip(getattr(info, cov).glyphs, getattr(info, rec))}

        ic = values(gi.MathItalicsCorrectionInfo, "Coverage", "ItalicsCorrection")
        ac = values(gi.MathTopAccentAttachment, "TopAccentCoverage", "TopAccentAttachment")
        self.ext.update(gi.ExtendedShapeCoverage.glyphs)

        def take(n, sy=1, sx=1):
            if n in self.g:
                return
            p = read(self.bgs, n)
            # Auxiliary relations and arrows in the source sit on its own
            # 258-unit axis. Retain the optical offset of each design from
            # that axis. Never translate a component or a baseline letter.
            if n in centred:
                p = p.move(y=AXIS - t.MathConstants.AxisHeight.Value)
            self.set(
                n,
                p.xf(a=sx, d=sy),
                self.bgs[n].width * sx,
                "STIX Two Math",
                ic.get(n, 0) * sx,
                ac[n] * sx if n in ac else None,
            )

        centred = set()
        for u, n in self.bc.items():
            if ud.category(chr(u)) not in ("Sm", "So") or not (0x2190 <= u <= 0x2BFF or u == 126):
                continue
            bounds = read(self.bgs, n).box
            if abs((bounds[1] + bounds[3]) / 2 - t.MathConstants.AxisHeight.Value) <= 14:
                centred.add(n)
        for tag in ("Vert", "Horiz"):
            variants = t.MathVariants
            for n, row in zip(
                getattr(variants, tag + "GlyphCoverage").glyphs,
                getattr(variants, tag + "GlyphConstruction"),
            ):
                if n in centred:
                    for alt in row.MathGlyphVariantRecord:
                        q = read(self.bgs, alt.VariantGlyph)
                        if abs((q.box[1] + q.box[3]) / 2 - t.MathConstants.AxisHeight.Value) <= 14:
                            centred.add(alt.VariantGlyph)
        for feature in f["GSUB"].table.FeatureList.FeatureRecord:
            if feature.FeatureTag == "ssty":
                for li in feature.Feature.LookupListIndex:
                    for table in f["GSUB"].table.LookupList.Lookup[li].SubTable:
                        for n, alts in getattr(table, "alternates", {}).items():
                            if n in centred:
                                centred.update(alts)
        for cmap in f["cmap"].tables:
            if cmap.format == 14:
                for pairs in cmap.uvsDict.values():
                    for cp, alt in pairs:
                        if alt and self.bc.get(cp) in centred:
                            centred.add(alt)
        take(".notdef")
        for u, n in self.bc.items():
            if not (u <= 0x3FF or 0x1D00 <= u <= 0x30FF or 0xFE00 <= u <= 0xFEFF or u >= 0x1D400):
                continue
            self.c[u] = n
            nam = ud.name(chr(u), "")
            secondary = (
                0x1D49C <= u <= 0x1D6A3
                or 0x1D756 <= u <= 0x1D7FF
                or (0x2100 <= u <= 0x214F and ud.category(chr(u))[0] == "L")
            )
            high = secondary and ("CAPITAL" in nam or "DIGIT" in nam or u in (0x2111, 0x211C))
            take(
                n,
                TEXT_H / 657 if high else (TEXT_X / 474 if secondary else 1),
                WIDTH * 1.024 if secondary else 1,
            )
        for tag in ("Vert", "Horiz"):
            v = t.MathVariants
            for n, r in zip(
                getattr(v, tag + "GlyphCoverage").glyphs, getattr(v, tag + "GlyphConstruction")
            ):
                if n not in self.g:
                    continue
                items = []
                for var in r.MathGlyphVariantRecord:
                    take(var.VariantGlyph)
                    items.append((var.VariantGlyph, var.AdvanceMeasurement))
                parts = []
                corr = 0
                if r.GlyphAssembly:
                    corr = r.GlyphAssembly.ItalicsCorrection.Value
                    for a in r.GlyphAssembly.PartRecords:
                        take(a.glyph)
                        parts.append(
                            (
                                a.glyph,
                                a.PartFlags,
                                min(a.StartConnectorLength, a.FullAdvance),
                                min(a.EndConnectorLength, a.FullAdvance),
                                a.FullAdvance,
                            )
                        )
                self.variants(n, items, tag == "Vert", parts, corr)
        gsub = f["GSUB"].table
        for feat in gsub.FeatureList.FeatureRecord:
            tag = feat.FeatureTag
            if tag not in ("dtls", "flac", "ssty", "ss01"):
                continue
            for li in feat.Feature.LookupListIndex:
                for sub in gsub.LookupList.Lookup[li].SubTable:
                    for n, targ in getattr(sub, "mapping", getattr(sub, "alternates", {})).items():
                        if n not in self.g:
                            continue
                        for z in targ if isinstance(targ, list) else [targ]:
                            take(z)
                        self.feats[tag][n] = targ
        for cmap in f["cmap"].tables:
            if cmap.format != 14:
                continue
            for vs, lst in cmap.uvsDict.items():
                for cp, n in lst:
                    if cp not in self.c or cp == 48:
                        continue
                    if n:
                        take(n)
                    self.uvs.append((cp, vs, n))

    def export(self):
        # Drop unused pieces after replacement of the construction families.
        live = set(self.c.values()) | {".notdef"} | {n for _, _, n in self.uvs if n}
        while True:
            old = len(live)
            for table in (self.h, self.v, self.va, self.ha):
                for n, lst in table.items():
                    if n in live:
                        live.update(x[0] for x in (lst[0] if isinstance(lst, tuple) else lst))
            for table in self.feats.values():
                for n, targ in table.items():
                    if n in live:
                        live.update(targ if isinstance(targ, list) else [targ])
            if len(live) == old:
                break
        self.g = {n: g for n, g in self.g.items() if n in live}
        assert not live - self.g.keys(), live - self.g.keys()
        # Adobe's Delta, Omega and mu names refer to compatibility characters.
        # Use semantic names for the Greek alphabet where these names collide.
        for u in (0x394, 0x3A9, 0x3BC):
            if u not in self.c:
                continue
            old = self.c[u]
            new = glyph_name(u)
            if old == new or new in self.g:
                continue
            self.c[u] = new
            self.g[new] = self.g.pop(old)
            live.remove(old)
            live.add(new)
            for table in self.feats.values():
                if old in table:
                    table[new] = table.pop(old)
        fb = FontBuilder(2000, isTTF=False)
        fb.setupGlyphOrder(list(self.g))
        fb.setupCharacterMap(self.c, uvs=self.uvs or None)
        met = {}
        cs = {}
        for n, g in self.g.items():
            p = (with_extrema if g.origin.startswith("STIX") else final_outline)(
                g.outline.xf(a=2, d=2)
            )
            # Resolve numerical noise at half-grid ties before encoding deltas.
            p.value = [
                (op, tuple((round(x, 7), round(y, 7)) for x, y in pts)) for op, pts in p.value
            ]
            pen = T2CharStringPen(scale(g.width), None)
            p.replay(pen)
            cs[n] = pen.getCharString()
            met[n] = (scale(g.width), round(p.box[0]))
        fam, ps = NAME, PS
        version = "1.000"
        credit = (
            "Copyright 2026 Newsreader Math contributors. "
            + namesource(FILES_TT[0], 0)
            + " "
            + namesource(self.base, 0)
        )
        note = f"Independent mathematical companion to Newsreader. {CUT} master at {OPSZ} pt. Original Greek and constructions. Includes STIX Two Math components."
        trade = namesource(self.base, 7)
        author = (
            "Newsreader Math contributors. Latin by Production Type. Additional symbols by "
            + namesource(self.base, 9)
        )
        fb.setupCFF(
            ps,
            dict(
                FullName=fam + " Regular",
                FamilyName=fam,
                Weight="Regular",
                version=version,
                Copyright=credit,
                Notice=note,
                UnderlinePosition=-220,
                UnderlineThickness=96,
            ),
            cs,
            {},
        )
        fb.setupHorizontalMetrics(met)
        fb.setupHorizontalHeader(ascent=1820, descent=-640, lineGap=0)
        fb.setupNameTable(
            {
                0: credit,
                1: fam,
                2: "Regular",
                3: version + ";NRMA;" + ps,
                4: fam + " Regular",
                5: "Version " + version,
                6: ps,
                7: trade,
                8: "Newsreader Math",
                9: author,
                10: note,
                13: "Licensed under the SIL Open Font License, Version 1.1.",
                14: "https://openfontlicense.org/open-font-license-official-text/",
                16: fam,
                17: "Regular",
            },
            mac=False,
        )
        fb.setupOS2(
            version=4,
            sTypoAscender=1820,
            sTypoDescender=-640,
            sTypoLineGap=0,
            usWinAscent=2040,
            usWinDescent=760,
            sxHeight=2 * TEXT_X,
            sCapHeight=2 * TEXT_H,
            fsType=0,
            fsSelection=192,
            achVendID="NRMA",
            usWeightClass=400,
            yStrikeoutPosition=2 * AXIS,
            yStrikeoutSize=96,
            ySubscriptXSize=1440,
            ySubscriptYSize=1440,
            ySuperscriptXSize=1440,
            ySuperscriptYSize=1440,
            ySuperscriptYOffset=820,
            ySubscriptYOffset=494,
        )
        fb.setupPost(underlinePosition=-220, underlineThickness=96)
        fb.setupMaxp()
        f = fb.font
        f["head"].fontRevision = float(version)
        f["head"].created = f["head"].modified = (
            int(os.getenv("SOURCE_DATE_EPOCH", "1797033600")) + 2082844800
        )
        f.recalcTimestamp = False
        fea = [
            "languagesystem DFLT dflt;",
            "languagesystem math dflt;",
            "languagesystem latn dflt;",
        ]
        for tag in ("dtls", "flac", "ss01", "ss02", "ss03", "ssty"):
            lines = []
            for n, t in self.feats[tag].items():
                if n not in live:
                    continue
                if isinstance(t, list):
                    lines.append(f"sub {n} from [{' '.join(t)}];")
                else:
                    lines.append(f"sub {n} by {t};")
            if lines:
                fea.extend([f"feature {tag} {{", *lines, f"}} {tag};"])
        addOpenTypeFeaturesFromString(f, "\n".join(fea))

        def variants(v):
            return {n: [(z, scale(a)) for z, a in rows] for n, rows in v.items() if n in live}

        def assemblies(a):
            return {
                n: ([(z, b, scale(c), scale(d), scale(e)) for z, b, c, d, e in rows], scale(ic))
                for n, (rows, ic) in a.items()
                if n in live
            }

        ext = set(self.ext)
        for v in (self.v, self.h):
            for lst in v.values():
                ext.update(n for n, _ in lst)
        buildMathTable(
            f,
            constants={k: (v if "Percent" in k else scale(v)) for k, v in CONSTANTS.items()},
            italicsCorrections={n: scale(g.ic) for n, g in self.g.items() if g.ic},
            topAccentAttachments={
                n: scale(g.accent) for n, g in self.g.items() if g.accent is not None
            },
            extendedShapes=ext & live,
            mathKerns={
                n: {
                    side: ([scale(x) for x in heights], [scale(x) for x in vals])
                    for side, (heights, vals) in g.kern.items()
                }
                for n, g in self.g.items()
                if g.kern
            },
            minConnectorOverlap=40,
            vertGlyphVariants=variants(self.v),
            horizGlyphVariants=variants(self.h),
            vertGlyphAssembly=assemblies(self.va),
            horizGlyphAssembly=assemblies(self.ha),
        )
        out = ROOT / "fonts" / f"{ps}.otf"
        out.parent.mkdir(exist_ok=True)
        f.save(out)
        print(
            out.name,
            len(self.c),
            "characters",
            len(self.g),
            "glyphs",
            out.stat().st_size,
            "bytes",
            flush=True,
        )
        print(Counter(g.origin.split(" /")[0] for g in self.g.values()))
        reverse = defaultdict(list)
        for u, n in sorted(self.c.items()):
            reverse[n].append(f"U+{u:04X}")
        with open(
            ROOT / ("glyphs-" + CUT.lower() + ".tsv"), "w", encoding="utf8", newline=""
        ) as fp:
            wr = csv.writer(fp, delimiter="\t", lineterminator="\n")
            wr.writerow(
                ("gid", "unicode", "glyph", "source", "advance", "italic correction", "accent x")
            )
            for i, (n, g) in enumerate(self.g.items()):
                wr.writerow(
                    (
                        i,
                        " ".join(reverse[n]),
                        n,
                        g.origin,
                        scale(g.width),
                        scale(g.ic),
                        "" if g.accent is None else scale(g.accent),
                    )
                )


CONSTANTS = dict(
    ScriptPercentScaleDown=71,
    ScriptScriptPercentScaleDown=55,
    DelimitedSubFormulaMinHeight=1430,
    DisplayOperatorMinHeight=1380,
    MathLeading=160,
    AxisHeight=AXIS,
    AccentBaseHeight=TEXT_X + 8,
    FlattenedAccentBaseHeight=TEXT_H - 44,
    SubscriptShiftDown=246 + round((TEXT_X - 476) * 0.45),
    SubscriptTopMax=365,
    SubscriptBaselineDropMin=165,
    SuperscriptShiftUp=402 + round((TEXT_X - 476) * 0.55),
    SuperscriptShiftUpCramped=327,
    SuperscriptBottomMin=128,
    SuperscriptBaselineDropMax=258,
    SubSuperscriptGapMin=162,
    SuperscriptBottomMaxWithSubscript=382,
    SpaceAfterScript=41,
    UpperLimitGapMin=132,
    UpperLimitBaselineRiseMin=345,
    LowerLimitGapMin=139,
    LowerLimitBaselineDropMin=652,
    StackTopShiftUp=474,
    StackTopDisplayStyleShiftUp=757,
    StackBottomShiftDown=393,
    StackBottomDisplayStyleShiftDown=713,
    StackGapMin=162,
    StackDisplayStyleGapMin=293,
    StretchStackTopShiftUp=799,
    StretchStackBottomShiftDown=590,
    StretchStackGapAboveMin=88,
    StretchStackGapBelowMin=88,
    FractionNumeratorShiftUp=481,
    FractionNumeratorDisplayStyleShiftUp=706,
    FractionDenominatorShiftDown=408,
    FractionDenominatorDisplayStyleShiftDown=697,
    FractionNumeratorGapMin=84,
    FractionNumDisplayStyleGapMin=159,
    FractionRuleThickness=RULE,
    FractionDenominatorGapMin=84,
    FractionDenomDisplayStyleGapMin=159,
    SkewedFractionHorizontalGap=341,
    SkewedFractionVerticalGap=65,
    OverbarVerticalGap=133,
    OverbarRuleThickness=RULE,
    OverbarExtraAscender=RULE,
    UnderbarVerticalGap=133,
    UnderbarRuleThickness=RULE,
    UnderbarExtraDescender=RULE,
    RadicalVerticalGap=89,
    RadicalDisplayStyleVerticalGap=143,
    RadicalRuleThickness=RULE,
    RadicalExtraAscender=56,
    RadicalKernBeforeDegree=59,
    RadicalKernAfterDegree=-320,
    RadicalDegreeBottomRaisePercent=58,
)
