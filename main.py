#!/usr/bin/env python3
"""Weirdest job title.

Entry: a program that writes one text to /output/entry.txt: one line,
the weirdest job title.
"""
import os

JOKE = "Chief Prompt Officer — I ask the AI nicely so it doesn't replace me first."

# The entry must be exactly one line.
assert "\n" not in JOKE, "JOKE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
