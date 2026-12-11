#!/usr/bin/env python3
"""Print Claude cert learning progress."""

from __future__ import annotations

import sys
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from claude_cert_db import connect, lesson_counts, migrate, next_unsent_lesson  # noqa: E402


def main() -> int:
    migrate()
    with connect() as conn:
        sent, total = lesson_counts(conn)
        nxt = next_unsent_lesson(conn)
        by_domain = conn.execute(
            """
            SELECT domain_title, COUNT(*) AS total,
                   SUM(CASE WHEN sent_at IS NOT NULL THEN 1 ELSE 0 END) AS sent
            FROM lessons GROUP BY domain ORDER BY domain
            """
        ).fetchall()
    print(f"Progress: {sent}/{total} lessons sent")
    if nxt:
        print(
            f"Next: #{nxt['sequence_order']} {nxt['title']} "
            f"({nxt['domain_title']}, week {nxt['week_number']})"
        )
    else:
        print("Next: (none — queue complete)")
    print("By domain:")
    for row in by_domain:
        print(f"  {row['domain_title']}: {row['sent']}/{row['total']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())