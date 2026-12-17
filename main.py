#!/usr/bin/env python3
"""grandma-oneliner — one-line entry."""
import os
from pathlib import Path
# Soup for twelve, guest list escalates to the router boy.
LINE = 'I made soup for twelve, so bring friends, enemies, or that nice boy who fixes routers.'
assert 0 < len(LINE) <= 120 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
