# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

PYTHON ?= .venv/bin/python
.PHONY: all setup font check proofs archive verify-inputs
all: check
setup:
	uv venv --allow-existing --python 3.11 .venv
	uv pip install --python $(PYTHON) -r requirements.txt
verify-inputs:
	sha256sum --check sources/SHA256SUMS
font: verify-inputs
	$(PYTHON) src/build.py
proofs: font
	$(PYTHON) specimens/text.py
	bash tests/proofs.sh
	$(PYTHON) specimens/atlas.py
	$(PYTHON) specimens/viewer.py
	$(PYTHON) specimens/inspect_font.py fonts/NewsreaderMath-Regular.otf
	$(PYTHON) specimens/inspect_font.py fonts/NewsreaderMathCaption-Regular.otf --index glyphs-caption.tsv --output proofs/Caption-Microscope.html
	$(PYTHON) specimens/inspect_font.py fonts/NewsreaderMathDisplay-Regular.otf --index glyphs-display.tsv --output proofs/Display-Microscope.html
check: proofs
	$(PYTHON) tests/check.py
	$(PYTHON) tests/optics.py > work/optics.txt
	$(PYTHON) tests/joins.py > work/joins.txt
	set -e; for cut in Text Caption Display; do \
	  export NR_CUT=$$cut; $(PYTHON) tests/geometry.py; \
	  $(PYTHON) tests/spacing.py; $(PYTHON) tests/placements.py; \
	done > work/fitting.txt
	python3 tests/outline.py > work/outline.txt
	cat work/optics.txt work/joins.txt work/fitting.txt work/outline.txt
	cat work/audit.txt work/optics.txt work/joins.txt work/fitting.txt work/outline.txt > proofs/Audit.txt
	sha256sum fonts/*.otf text/*.ttf glyphs-*.tsv proofs/*Microscope.html > SHA256SUMS
archive: check
	$(PYTHON) tests/archive.py
