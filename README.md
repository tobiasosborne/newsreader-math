# Newsreader Math 1.000

An independent OpenType math companion to Hugues Gentile’s Newsreader, with three optical sizes for Typst, LuaLaTeX and XeLaTeX.

[Download the complete project](https://github.com/tobiasosborne/newsreader-math/archive/refs/heads/main.zip) · [Read the eight-page specimen](proofs/Newsreader-Math.pdf) · [Browse the symbol index](proofs/Symbol-index.pdf)

![Cauchy’s integral formula, Euler’s identity and the exponential series set in Newsreader Math](proofs/Newsreader-Math.png)

Pages 2–4 of the specimen compare Greek and Latin on the same ruled lines, first enlarged and then at reading size. To zoom in on the drawings, download the project and open [the loupe](proofs/Loupe.html) or [the microscope](proofs/Microscope.html) locally.

## Choose a size

| Surrounding type | Family | Master | Ready to use |
| --- | --- | ---: | --- |
| Below 9 pt | Newsreader Math Caption | 7 pt | [Caption](fonts/NewsreaderMathCaption-Regular.otf) |
| 9 pt to below 20 pt | Newsreader Math | 11 pt | [Text](fonts/NewsreaderMath-Regular.otf) |
| 20 pt and above | Newsreader Math Display | 34 pt | [Display](fonts/NewsreaderMathDisplay-Regular.otf) |

These are separate static fonts. Each contains the full mathematical repertoire, a MATH table, and its own script drawings. If you choose one face for a whole book, choose Text. A display equation in an 11 pt paragraph generally belongs in Text. Display is for genuinely large type.

## Try it without installing fonts

Run from the extracted directory. The supplied examples need no Python or build step.

```sh
typst compile --root . --font-path fonts --font-path sources examples/start.typ trial-typst.pdf
lualatex -jobname=trial-lua examples/start.tex
xelatex -jobname=trial-xe examples/start.tex
```

[Typst starter](examples/start.typ) · [LaTeX starter](examples/start.tex) · [Typst output](proofs/Start-Typst.pdf) · [LuaLaTeX output](proofs/Start-LuaLaTeX.pdf) · [XeLaTeX output](proofs/Start-XeLaTeX.pdf)

In Typst, the two bundled variable text faces have the family name `Newsreader 16pt`. The [size selector](newsreader-math.typ) uses the surrounding type size and disables fallback inside equations. For a document placed at the kit root use

```typst
#import "newsreader-math.typ": newsreader-math
#set text(font: "Newsreader 16pt", size: 11pt)
#show: newsreader-math

For $z in bb(C)$ with $Re(z)>0$ we have
$ Gamma(z) = integral_0^infinity t^(z-1) e^(-t) dif t. $
```

To select Text alone, use `#show math.equation: set text(font: "Newsreader Math")` instead of importing the selector. In the Typst web app upload the fonts alongside the document.

In LuaLaTeX or XeLaTeX, [the package](newsreader-math.sty) loads amsmath and unicode-math and adds the traditional AMS names. Select the face after loading the package. The starter includes the three optical sizes via fontspec's SizeFeatures. A minimal single-size setup is

```tex
\documentclass{article}
\usepackage{newsreader-math}
\setmainfont{NewsreaderProof-Regular.ttf}[Path=text/,ItalicFont=NewsreaderProof-Italic.ttf]
\setmathfont{NewsreaderMath-Regular.otf}[Path=fonts/]
\begin{document}
\[ f(a)=\frac{1}{2\pi i}\oint_\gamma \frac{f(z)}{z-a}\,\mathrm{d}z. \]
\end{document}
```

The two Newsreader Proof files in the text directory are static 11 pt, weight 400 instances for the examples. They let both TeX engines use identical text outlines. You can substitute your own text setup. Use unicode-math commands such as `\symbf`, `\symbfit`, `\symbb` and `\symfrak` for the mathematical alphabets. The package supplies the AMS aliases itself. Omit amssymb. This build targets Unicode TeX engines. It has no pdfLaTeX Type 1 or TFM support.

## Options and repertoire

| Feature | Use |
| --- | --- |
| ss01 | Roundhand alternates for the script alphabet |
| ss02 | More side space for italic f and j, including their bold and script forms. Both fits preserve the original curves. |
| ss03 | Upright integrals in both operator sizes |
| ssty | Purpose-fitted first and second script forms |
| dtls, flac | Dotless letters and lower accents where the engine requests them |

For example, try `#text(stylistic-set: 3)[$ integral_0^1 f(x) dif x $]` in Typst or add `StylisticSet=3` to the math font options in TeX. The sequence U+0030 U+FE00 selects a slashed zero in shapers that support variation sequences. The encoded default zero is open.

Each cut contains **6,910 glyphs** mapped to 4,098 standard characters and 23 private slots used by the package. The [symbol index](proofs/Symbol-index.pdf) pairs the 2,437 distinct entries from the tested unicode-math table with their TeX commands. [LuaLaTeX](proofs/LuaLaTeX.pdf) and [XeLaTeX](proofs/XeLaTeX.pdf) show the same analysis and construction tests. See [the audit](proofs/Audit.txt) for actual tool versions, coverage, geometry and font hashes.

Open the [microscope](proofs/Microscope.html) in a browser. Choose **All glyphs** to page through every outline or filter by source, glyph name or character. The optical menu keeps the same glyph index in [Caption](proofs/Caption-Microscope.html), Text and [Display](proofs/Display-Microscope.html). Keep the three pages together. **Other forms** includes script drawings and stretch pieces. Drag to pan, use the plus and minus controls to zoom, or switch on **Ruler** and drag between two points. The final grid has 2,000 units per em.

## Origins and terms

This is an independent project. Production Type and the STIX Fonts Project have not endorsed it. No proprietary text fonts or outside font files are needed to rebuild it.

- The original [Newsreader sources](https://github.com/google/fonts/tree/main/ofl/newsreader), version 1.003, provide the Latin, figures, shared capital shapes, integral terminals and material for the double-struck alphabet. Their author is Hugues Gentile. The source metadata identifies [this revision](https://github.com/googlefonts/Newsreader/tree/1ece6a8bfe5db1a2b90c76cc1fe5d3b2eed5dcf3).
- The new work includes the mathematical Greek drawings, optical fitting, the principal operators and relations, the engraved channels, and every component of the extensible assemblies. The math Greek is intended for equations. Use a dedicated Greek text family for extended Greek prose.
- [STIX Two Math](https://github.com/stipub/stixfonts) version 2.12 b168 supplies the secondary alphabets, including script, Fraktur, sans-serif and monospaced forms, and much of the extended symbol repertoire. The source ledgers distinguish these drawings from the new ones. See [Text](glyphs-text.tsv), [Caption](glyphs-caption.tsv) and [Display](glyphs-display.tsv).

## Licences

**The fonts are under the [SIL Open Font License 1.1](LICENSE).** Keep the [project](licences/OFL.txt), [Newsreader](licences/Newsreader-OFL.txt) and [STIX](licences/STIX-OFL.txt) notices with them. Documents you typeset can use your choice of licence.

The OFL also covers this project’s font sources, drawings, metrics, font-specific scripts and supporting materials, except for the standalone tools listed below. Third-party materials retain their own copyright and licence notices.

**The standalone tools are under the [GNU Affero General Public License, version 3 or later](licences/AGPL-3.0.txt).** These are the Makefile, the Python programs in `specimens/`, and `tests/archive.py`, `tests/check.py`, `tests/outline.py` and `tests/proofs.sh`. Each has an `AGPL-3.0-or-later` header. You can use the prebuilt fonts without running any of these tools.

See the [workshop notes](WORKFLOW.md) for design decisions, tests, limitations and a clean rebuild.
