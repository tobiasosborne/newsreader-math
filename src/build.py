"""Compile one chosen optical cut, or the complete set from the command line."""

import argparse
import os
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cut", choices=["Text", "Caption", "Display", "all"], default="all")
    choice = parser.parse_args().cut
    if choice == "all":
        for cut in ["Text", "Caption", "Display"]:
            subprocess.run([sys.executable, __file__, "--cut", cut], check=True)
        return
    os.environ["NR_CUT"] = choice
    import accents
    import ams
    import arrows
    import engraved
    import extensions
    import fences
    import letters
    import operators
    import repertoire
    import signs
    from book import Book

    b = Book()
    letters.install(b)
    engraved.install(b)
    operators.install(b)
    fences.install(b)
    signs.install(b)
    arrows.install(b)
    accents.install(b)
    accents.braces(b)
    repertoire.install(b)
    extensions.install(b)
    ams.install(b)
    b.export()


if __name__ == "__main__":
    main()
