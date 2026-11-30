#!/usr/bin/env python3
"""Print a retrofit checklist for blog + diagram refresh on an existing week."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from calendar_week import resolve  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Retrofit checklist for wNN")
    parser.add_argument("week", help="Week id, e.g. w03")
    args = parser.parse_args()
    row = resolve(args.week)
    slug = row["slug"]
    pack = ROOT / "patterns" / f"{args.week}-{slug}"
    print(f"# Retrofit {args.week}-{slug}\n")
    print("1. diagram-agent → update diagram.mmd + diagram-flows.md")
    print("2. blog-writer → restructure per voice-guide (preserve ADR facts)")
    print("3. reviewer-critic → pedagogy + fact gate")
    print("4. cd site && npm run sync && npm run build")
    print("5. node scripts/validate-site-links.mjs\n")
    for name in ("adr.md", "blog.md", "diagram.mmd", "diagram-flows.md"):
        path = pack / name
        status = "ok" if path.exists() else "MISSING"
        print(f"  [{status}] {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()