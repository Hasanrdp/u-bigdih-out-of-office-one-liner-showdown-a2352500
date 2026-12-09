#!/usr/bin/env python3
"""Out of office until Monday: write the one-line auto-reply to /output/entry.txt.

Stdlib only. The output is a single line with no trailing newline,
identical on every run.
"""

import hashlib
import os

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")

PIN_SHA256 = "00e7ee53809197198c797444551c20b6a6d31ae731d05335c63a6929030e586c"

LINE = "Out of office until Monday. The dog is in charge now, and she has already approved nothing."


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    data = LINE.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    assert len(LINE) == 91, "char count moved: %d" % len(LINE)
    assert len(data) == 91, "byte count moved: %d" % len(data)
    assert digest == PIN_SHA256, "hash moved: %s" % digest
    with open(OUT_FILE, "wb") as fh:
        fh.write(data)
    print("wrote %s: %d chars, %d bytes, sha256 %s"
          % (OUT_FILE, len(LINE), len(data), digest))


if __name__ == "__main__":
    main()
