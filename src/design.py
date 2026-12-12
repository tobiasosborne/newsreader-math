"""Optical masters measured in the 1000 unit construction grid."""

import os

CUT = os.environ.get("NR_CUT", "Text")
OPSZ = {"Caption": 7, "Text": 11, "Display": 34}[CUT]
NAME = "Newsreader Math" + ("" if CUT == "Text" else " " + CUT)
PS = NAME.replace(" ", "") + "-Regular"
AXIS = {"Caption": 255, "Text": 242, "Display": 231}[CUT]
HAIR = {"Caption": 63, "Text": 52, "Display": 36}[CUT]
RULE = {"Caption": 59, "Text": 49, "Display": 35}[CUT]
STEM = {"Caption": 107, "Text": 97, "Display": 88}[CUT]

HORIZONTAL = {"Caption": 71, "Text": 63, "Display": 42}[CUT]
WIDTH = {"Caption": 1.053, "Text": 1.0, "Display": 0.943}[CUT]
TEXT_X = {"Caption": 505, "Text": 476, "Display": 451}[CUT]
TEXT_H = {"Caption": 704, "Text": 692, "Display": 683}[CUT]
