#!/usr/bin/env python3
"""Entry for 'Your Session Has Expired: The One-Line Excuse' (round 2).

Writes one line (<=199 chars): the 'your session has expired, please
log in again' notice, rewritten as funny and as painful as possible.
"""
import os

LINE = "Your session has expired. Please log in again \u2014 your unsaved work died unnoticed, and this login screen is its entire obituary."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
