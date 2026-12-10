#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe (u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Sauvage at home: 2 drops vetiver, 1 bergamot zest, a pinch of pepper - shake with confidence, wear sparingly, call it Sauvage-adjacent."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
