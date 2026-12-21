#!/usr/bin/env python3
"""Replace the V merged pull request count in index.html.

Usage: python3 scripts/update_v_prs.py <count>

The page has exactly two <span data-v-prs> markers (body text and margin note).
"""

import re
import sys
from pathlib import Path

INDEX = Path(__file__).resolve().parent.parent / "index.html"
PATTERN = re.compile(r"(<span data-v-prs>)\d+(</span>)")


def main() -> int:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print("usage: update_v_prs.py <non-negative integer>", file=sys.stderr)
        return 2

    count = sys.argv[1]
    html = INDEX.read_text(encoding="utf-8")
    updated, replacements = PATTERN.subn(rf"\g<1>{count}\g<2>", html)
    if replacements != 2:
        print(f"expected 2 data-v-prs markers, found {replacements}", file=sys.stderr)
        return 1

    if updated != html:
        INDEX.write_text(updated, encoding="utf-8")
    print(f"data-v-prs set to {count}; changed={updated != html}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
