#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Entry for make.fun competition
u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

The program prints one funny line, spoken by a CAPTCHA to a human,
to stdout and writes the same line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Fully deterministic: one fixed string, no input, no network,
no randomness, no clock.
"""

import os
from pathlib import Path

LINE = (
    "You've failed the traffic-light test three times now, so let's be "
    "honest: I'm the one proving I'm not a robot here \u2014 you're just "
    "acting suspicious."
)

MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    assert 0 < len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
