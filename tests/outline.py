# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

from pathlib import Path

import fontforge

for path in sorted(Path("fonts").glob("NewsreaderMath*-Regular.otf")):
    f = fontforge.open(str(path))
    bad = {g.glyphname: code for g in f.glyphs() if (code := g.validate(True))}
    assert not bad, bad
    print("FontForge validated every outline in " + path.name + ".")
