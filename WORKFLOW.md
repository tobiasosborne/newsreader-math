# The Newsreader workshop

All three input fonts are in sources and have matching OFL notices in licences. The Easy Hill Open compiler supplied the initial CFF, MATH, proof and test machinery. This tree builds independently. See the [licence breakdown](README.md) before reusing the tools.

## Reproduce the result

Run everything from the kit root on Linux. For the Python tools use uv and Python 3.11 with [the pinned packages](requirements.txt). The proof suite also uses system Python 3 with FontForge bindings, Cairo, DejaVu Sans Mono for catalogue labels, Typst, TeX Live with LuaLaTeX, XeLaTeX, amsmath, unicode-math, fontspec, geometry and xcolor, Poppler, MuPDF, GNU make, Bash and sha256sum. The [audit](proofs/Audit.txt) records the tested typesetters.

```sh
make setup
make font
make check
make archive
```

Each later target includes its prerequisites. For a full rebuild after setup just run `make archive`. To compile a single master during iteration run `.venv/bin/python src/build.py --cut Text`. The choices are Caption, Text and Display. Restore the complete set before proofing. A shared environment can be selected with `make check PYTHON=../.venv/bin/python` in the lab.

[The compiler](src/build.py) starts a separate process for each cut. [The inputs](sources/SHA256SUMS) are checked before compiling. [The export module](src/book.py) builds the CFF, GSUB, variation sequences and MATH data. It fixes the font clock unless SOURCE_DATE_EPOCH is set. Use the same environment for binary comparison. The PDF timestamps may differ.

For an extraction test, preserve the shipped SHA256SUMS outside the extracted tree. Rebuild under a new directory without the parent environment or previous outputs. Verify against the saved manifest, since the check target writes a fresh one. Compare all three math OTFs, both static text instances, the source ledgers and the three inspectors. [The packer](tests/archive.py) checks file types, names, links, fonts embedded in PDFs, zip integrity and each entry against the local file.

## Start with the pen

1. Measure the actual roman and italic at the target optical sizes. Read H, I, O, f, g, n, o and x before drawing signs. The x-height, descender, return angle and position of the equal sign are separate observations. [Design constants](src/design.py) use 1,000 units per em. [The source reader](src/master.py) instances the variable masters through HarfBuzz and elevates quadratic segments exactly to cubics. The final CFF is on a 2,000-unit grid.
2. Make a ruled specimen with the real family. Put the candidate between related Latin shapes at several sizes. We used two image-model studies, first with a Newsreader Italic reference and then with the first study and an actual ruled Newsreader sheet at 7, 11 and 36 pt. The model was useful for considering silhouettes. It confused characters and lost details. Draw the contours from explicit control points and verify them independently. No image, tracing program or model call is a build input.
3. Start with α, γ, ε, θ, λ, ν, ξ, π, ρ, σ, φ, χ, ψ and ω. Test aα, xχ, vν and pρ. Keep the two phis, epsilons, thetas and rhos visibly different. Compare the openings of β and Ω in both script levels. The final Display cut settled at 34 pt. [The Greek source](src/greek.py) draws in an upright plane, adjusts width and weight, restores alignment bands, then applies the inclination. The Latin-like capitals share actual components. The central stem of Φ must leave two counters.
4. Set the page at nominal size first. Use [the book](specimens/Book.typ) to inspect line colour and the relative weight of Greek, numerals and rules. Then zoom. A good enlarged shape can be too dark in a 7 pt line. Conversely, shrinking a display outline can close the smallest white gaps.

| Cut | Nominal size | Axis | x-height | Cap height | Fraction and radical rule |
| --- | ---: | ---: | ---: | ---: | ---: |
| Caption | 7 pt | 255 | 505 | 704 | 59 |
| Text | 11 pt | 242 | 476 | 692 | 49 |
| Display | 34 pt | 231 | 451 | 683 | 35 |

The script scales are 71% and 55%. Text uses optical sizes 11, 7.788 and 6. Display uses 34, 17 and 11. Caption uses 7, 6 and 6. The regular weights are 400, 415 and 437. Bold uses 655, 668 and 682. The two smallest Caption levels still differ in spacing and stroke weight.

## Decisions worth keeping

- [Latin fitting](src/letters.py) preserves the italic f and j. A trial shortened their returns by translating control points near the ends. That broke the flow at the baseline and above the crossbar. Adjust side bearings, italic correction and corner kerns independently. Compare the two curves after aligning their ink centres. The sampled distance limit is 1.6 thousandths of an em.
- [Integrals](src/operators.py) use the two original hooks of f. Remove the crossbar before union, find the two long edges, extend through the straight segment and preserve the adjoining tangents. The optical centre is the midpoint between those edges at the math axis. Centring a ring on the two hooks displaced it by about 29 thousandths of an em in the larger Text integral. Pair the apertures by half-turn about the shaft before encoding. Keep contour marks visible in both upright and sloping forms.
- [Engraving](src/engraved.py) starts from the 28 pt bold design. Offset the ink inward, choose which channels should run through the junctions, then draw the mitres explicitly. The second post of H, both bowls of B, the tail of Q, the foot of y and the i and j dots have separate checks. Test the final walls against the edges of the original counters and the other channels.
- [Fences](src/fences.py), [arrows](src/arrows.py), [accents](src/accents.py) and [less common extensions](src/extensions.py) define both finite sizes and assemblies. Slice an extender only on a straight stretch of constant width. Test a real tall matrix, root and overbrace. Centre the shafts of arrows on the same axis as plus. A horizontal or vertical shift of the head alone leaves a step.
- In [the signs](src/signs.py), keep circles circular across the three widths. Use a matching weight for bar, cross and rim. A cancellation slash must have enough space between arrowheads. Check small white triangles where the slash crosses an inequality, especially in the [AMS alternates](src/ams.py).

## Read the evidence

[Structural tests](tests/check.py) examine every unicode-math entry, use HarfBuzz to exercise the substitutions, run OpenType Sanitizer, and compile 204 amssymb declarations plus 20 companion commands in both engines. The example PDFs must embed the intended fonts and nothing else. The vector catalogue uses a separate label font.

[Cross-cut checks](tests/optics.py) compare the number and orientation of components at every glyph ID, including unencoded pieces. [Shape checks](tests/geometry.py) measure the Greek bowls, letter returns and engraved walls. [Pair sampling](tests/spacing.py) checks advances with italic corrections on a 5-unit grid. [Script checks](tests/placements.py) read actual Typst positions from a MuPDF trace and sample the outlines at 2-unit vertical intervals. Those units are thousandths of an em. [The assembly test](tests/joins.py) measures cross sections at three places in the overlap for zero, one and two repeats at both extremes of overlap. Its tolerance is one final grid unit.

Inspect at least one real equation before and after each change. Save scratch comparisons under work and regenerate [the microscope](proofs/Microscope.html) from the compiled font. A clean contour validator cannot judge proportion, rhythm, historical conventions or the right number of counters. The checks are finite digital tests. Physical print trials and independent proofreading remain useful.
