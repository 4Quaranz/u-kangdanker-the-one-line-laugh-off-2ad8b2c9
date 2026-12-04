#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes exactly one funny line to /output/entry.txt: a therapist's
advice about boundaries, taken so literally that it locks the
therapist out too. No setup, no explanation, just the line.
"""

import os

LINE = (
    "My therapist told me to set boundaries, so I fenced off my inbox "
    "\u2014 now even my therapist can't reach me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
