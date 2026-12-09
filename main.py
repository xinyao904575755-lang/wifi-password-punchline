#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one original one-line joke about Wi-Fi passwords to
``<OUTPUT_DIR>/entry.txt`` (``OUTPUT_DIR`` defaults to ``/output``).
"""

import os
import sys

JOKE = "My Wi-Fi password is 'thepassword' \u2014 guests keep asking for it, and I keep answering them."


def main() -> int:
    text = JOKE.strip()
    if not text or text != JOKE:
        return 1
    if not 1 <= len(text) <= 140:
        return 1
    if "\n" in text or "\r" in text:
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write the joke with no trailing newline, so the file holds exactly
    # the one line the gate measures (1-140 characters, single line).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
