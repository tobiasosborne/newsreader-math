# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

"""Use only vector paths from the four local Typst sheets."""

import subprocess as sp
from pathlib import Path

sp.run(["mutool", "draw", "-F", "svg", "-o", "work/loupe%d.svg", "work/Loupe.pdf"], check=True)
template = Path("specimens/viewer.html").read_text()
pages = []
for n in range(4):
    svg = Path(f"work/loupe{n + 1}.svg").read_text()
    pages.append(f'<template id="p{n}">{svg}</template>')
Path("proofs/Loupe.html").write_text(template.replace("<!--PAGES-->", "\n".join(pages)))
