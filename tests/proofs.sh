#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

set -euo pipefail
mkdir -p proofs work
typeset_math() {
    typst compile --root . --no-pdf-tags --font-path fonts --font-path sources "$1" "$2" 2> work/typst.log || { cat work/typst.log; exit 1; }
    if [[ -s work/typst.log ]]; then cat work/typst.log; exit 1; fi
}
typeset_latex() {
    "$1" -interaction=nonstopmode -halt-on-error -jobname="$2" -output-directory=work "$3" > "work/$2.txt" || { tail -40 "work/$2.txt"; exit 1; }
    if grep -Ei 'Missing character|Overfull|Font Warning|undefined control sequence' "work/$2.txt"; then exit 1; fi
    cp "work/$2.pdf" "proofs/$2.pdf"
}
typeset_math specimens/Book.typ proofs/Newsreader-Math.pdf
typeset_math examples/start.typ proofs/Start-Typst.pdf
typeset_math specimens/Loupe.typ work/Loupe.pdf
pdftoppm -f 2 -l 2 -r 216 -singlefile -png work/Loupe.pdf proofs/Newsreader-Math
for engine in lualatex xelatex; do
    if [[ $engine = lualatex ]]; then name=LuaLaTeX; else name=XeLaTeX; fi
    typeset_latex "$engine" "$name" specimens/TeX.tex
    typeset_latex "$engine" "Start-$name" examples/start.tex
done
