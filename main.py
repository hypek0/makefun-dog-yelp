#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

LINE = "★★★★☆ He talks to the television every night and it has never answered him once. I sit beside him anyway, because somebody has to."

os.umask(0o022)
os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(path, 0o644)
