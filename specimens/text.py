# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

"""Static text instances for consistent LuaLaTeX and XeLaTeX proofs."""

from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

for tag in ("Regular", "Italic"):
    f = TTFont(
        Path("sources")
        / ("Newsreader" + ("-Italic" if tag == "Italic" else "") + "[opsz,wght].ttf"),
        recalcTimestamp=False,
    )
    instantiateVariableFont(f, dict(wght=400, opsz=11), inplace=True)
    family = "Newsreader Proof"
    for i, name in {
        1: family,
        2: tag,
        3: f"Proof-11-{tag}",
        4: f"{family} {tag}",
        6: f"NewsreaderProof-{tag}",
        16: family,
        17: tag,
    }.items():
        f["name"].setName(name, i, 3, 1, 0x409)
    Path("text").mkdir(exist_ok=True)
    f.save("text/NewsreaderProof-" + tag + ".ttf")
