#!/usr/bin/env python3
"""Grandma's one-liner: soup for twelve."""
import os
from pathlib import Path

# The guest list escalates to the router boy.
LINE = "I made soup for twelve, so bring friends, enemies, or that nice boy who fixes routers."
LIMIT = 120


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
