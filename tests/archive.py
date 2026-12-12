# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright 2026 Newsreader Math contributors.

"""Pack the public font tree, standalone tools and verified build products."""

import hashlib
import re
import subprocess as sp
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from fontTools.ttLib import TTFont

root = "Newsreader Math/"
out = Path("Newsreader-Math.zip")
sp.run(["sha256sum", "-c", "SHA256SUMS"], check=True)
sp.run(["sha256sum", "-c", "sources/SHA256SUMS"], check=True)
files = [
    Path(p)
    for p in (
        ".gitignore",
        "LICENSE",
        "README.md",
        "WORKFLOW.md",
        "Makefile",
        "requirements.txt",
        "newsreader-math.sty",
        "newsreader-math.typ",
        "SHA256SUMS",
        "glyphs-text.tsv",
        "glyphs-caption.tsv",
        "glyphs-display.tsv",
        "sources/SHA256SUMS",
    )
]
for directory, extensions in {
    "src": ["py"],
    "tests": ["py", "sh"],
    "specimens": ["py", "html", "typ", "tex"],
    "examples": ["tex", "typ"],
    "proofs": ["pdf", "txt", "html"],
    "licences": ["txt"],
    "text": ["ttf"],
    "sources": ["otf", "ttf"],
    "fonts": ["otf"],
}.items():
    for ext in extensions:
        files.extend(sorted(Path(directory).glob("*." + ext)))
files.append(Path("proofs/Newsreader-Math.png"))

def ofl_terms(path):
    # The GitHub template spells out AND in the heading. The bundled
    # foundry notices use an ampersand and retain their original credits.
    text = Path(path).read_text()
    assert "SIL OPEN FONT LICENSE Version 1.1" in text
    terms = text.split("PREAMBLE", 1)[1]
    return terms.replace("PERMISSION & CONDITIONS", "PERMISSION AND CONDITIONS").split()


assert ofl_terms("LICENSE") == ofl_terms("licences/OFL.txt")

assert "GNU AFFERO GENERAL PUBLIC LICENSE" in Path("licences/AGPL-3.0.txt").read_text()
names = {p.as_posix() for p in files}
assert len(names) == len(files)
assert {p.as_posix() for p in files if p.suffix in (".otf", ".ttf")} == {
    "sources/Newsreader[opsz,wght].ttf",
    "sources/Newsreader-Italic[opsz,wght].ttf",
    "sources/STIXTwoMath-Regular.otf",
    "text/NewsreaderProof-Regular.ttf",
    "text/NewsreaderProof-Italic.ttf",
    *("fonts/NewsreaderMath" + s + "-Regular.otf" for s in ("", "Caption", "Display")),
}
for p in files:
    assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(Path.cwd()), p
    if p.suffix == ".md":
        for link in re.findall(r"\]\(([^)]+)\)", p.read_text()):
            assert link.startswith("https://") or link in names, (p, link)
    if p.suffix in (".otf", ".ttf"):
        f = TTFont(p)
        assert f["name"].getDebugName(1).startswith(("Newsreader", "STIX Two Math"))
    elif p.suffix == ".pdf":
        info = sp.check_output(["pdffonts", p], text=True).splitlines()[2:]
        assert all(
            ("Newsreader" in row or "DejaVuSansMono" in row) and "yes" in row for row in info
        ), info
    else:
        data = p.read_bytes()
        assert b"/mnt/" + b"c/Users/" not in data and b"/" + b"home/" not in data, p
with ZipFile(out.with_suffix(".tmp"), "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
    for p in files:
        z.write(p, root + p.as_posix())
with ZipFile(out.with_suffix(".tmp")) as z:
    assert z.testzip() is None
    assert {root + p for p in names} == set(z.namelist())
    for p in files:
        assert z.read(root + p.as_posix()) == p.read_bytes()
out.with_suffix(".tmp").replace(out)
print(len(files), "validated entries", hashlib.sha256(out.read_bytes()).hexdigest())
