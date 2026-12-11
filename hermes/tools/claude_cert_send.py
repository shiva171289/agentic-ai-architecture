#!/usr/bin/env python3
"""
Send the next unsent Claude cert lesson to the owner's Telegram DM.

Usage:
  python3 hermes/tools/claude_cert_send.py
  python3 hermes/tools/claude_cert_send.py --dry-run
  python3 hermes/tools/claude_cert_send.py --force
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from approval_notify import approval_chat_id  # noqa: E402
from claude_cert_db import (  # noqa: E402
    connect,
    lesson_counts,
    mark_lesson_sent,
    migrate,
    next_unsent_lesson,
)
from claude_cert_format import format_lesson, in_send_window  # noqa: E402
from news_queue import load_env_file, telegram_bot_token  # noqa: E402
from telegram_api import send_message  # noqa: E402

SEND_GAP_SEC = 1.0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Print message; do not send")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Send even outside 9–18 IST (for post-deploy test)",
    )
    args = parser.parse_args()

    load_env_file()
    migrate()

    if not args.force and not args.dry_run and not in_send_window():
        print("Outside IST send window (09:00–18:00); skip")
        return 0

    token = telegram_bot_token()
    chat_id = approval_chat_id()
    if not args.dry_run and (not token or not chat_id):
        print(
            "Set TELEGRAM_BOT_TOKEN and a DM target "
            "(TELEGRAM_APPROVAL_CHAT_ID, TELEGRAM_HOME_CHANNEL, or TELEGRAM_ALLOWED_USERS)",
            file=sys.stderr,
        )
        return 1

    with connect() as conn:
        row = next_unsent_lesson(conn)
        if row is None:
            print("No unsent lessons in queue")
            return 0
        sent, total = lesson_counts(conn)
        payload = dict(row)
        bodies = format_lesson(payload, sent=sent, total=total)

    if args.dry_run:
        for part in bodies:
            print(part)
            print("---")
        return 0

    message_id: int | None = None
    for i, part in enumerate(bodies):
        result = send_message(
            token,
            chat_id,
            part,
            parse_mode="HTML",
            disable_preview=True,
        )
        if not result.get("ok"):
            print(f"Telegram error: {result}", file=sys.stderr)
            return 1
        msg = result.get("result") or {}
        message_id = msg.get("message_id")
        if i + 1 < len(bodies):
            time.sleep(SEND_GAP_SEC)

    with connect() as conn:
        mark_lesson_sent(conn, int(payload["id"]), telegram_message_id=message_id)
        conn.commit()

    print(f"Sent lesson #{payload['sequence_order']}: {payload['title']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())