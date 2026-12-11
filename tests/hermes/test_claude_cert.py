"""Tests for Claude cert learning pipeline (stdlib tools)."""

from __future__ import annotations

import json
import os
import sqlite3
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "hermes" / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from claude_cert_build import build  # noqa: E402
from claude_cert_db import connect, migrate, next_unsent_lesson, lesson_counts, mark_lesson_sent  # noqa: E402
from claude_cert_format import format_lesson, in_send_window, IST  # noqa: E402


class ClaudeCertTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.db_path = Path(self.tmp.name) / "cert.sqlite"
        os.environ["CLAUDE_CERT_DB"] = str(self.db_path)

    def tearDown(self) -> None:
        os.environ.pop("CLAUDE_CERT_DB", None)
        if self.db_path.is_file():
            try:
                conn = sqlite3.connect(self.db_path)
                conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                conn.close()
            except sqlite3.Error:
                pass
        self.tmp.cleanup()

    def test_build_loads_280_lessons(self) -> None:
        build(self.db_path, force=True)
        migrate(self.db_path)
        with connect(self.db_path) as conn:
            total = conn.execute("SELECT COUNT(*) AS c FROM lessons").fetchone()["c"]
            objs = conn.execute("SELECT COUNT(*) AS c FROM objectives").fetchone()["c"]
        self.assertEqual(total, 280)
        self.assertEqual(objs, 39)

    def test_build_rejects_duplicate_slug_in_source(self) -> None:
        build(self.db_path, force=True)
        lessons_path = ROOT / "hermes" / "claude-cert" / "lessons.json"
        lessons = json.loads(lessons_path.read_text(encoding="utf-8"))
        dup_db = Path(self.tmp.name) / "dup.sqlite"
        cert_dir = Path(self.tmp.name) / "cert"
        cert_dir.mkdir()
        bad = list(lessons)
        bad[1] = {**bad[1], "topic_slug": bad[0]["topic_slug"]}
        (cert_dir / "objectives.json").write_text(
            (ROOT / "hermes" / "claude-cert" / "objectives.json").read_text(encoding="utf-8")
        )
        (cert_dir / "resources.json").write_text(
            (ROOT / "hermes" / "claude-cert" / "resources.json").read_text(encoding="utf-8")
        )
        (cert_dir / "lessons.json").write_text(json.dumps(bad), encoding="utf-8")
        import claude_cert_build as cb

        old_root = cb.CERT_ROOT
        cb.CERT_ROOT = cert_dir
        try:
            with self.assertRaises(SystemExit):
                build(dup_db, force=True)
        finally:
            cb.CERT_ROOT = old_root

    def test_send_ordering(self) -> None:
        build(self.db_path, force=True)
        with connect(self.db_path) as conn:
            first = next_unsent_lesson(conn)
            self.assertIsNotNone(first)
            assert first is not None
            mark_lesson_sent(conn, int(first["id"]))
            conn.commit()
            second = next_unsent_lesson(conn)
            self.assertIsNotNone(second)
            assert second is not None
            self.assertGreater(int(second["sequence_order"]), int(first["sequence_order"]))

    def test_format_respects_max_length(self) -> None:
        build(self.db_path, force=True)
        with connect(self.db_path) as conn:
            row = next_unsent_lesson(conn)
        assert row is not None
        parts = format_lesson(dict(row), sent=0, total=280)
        for part in parts:
            self.assertLessEqual(len(part), 4096)

    def test_first_lesson_has_anthropic_doc_tie_in(self) -> None:
        build(self.db_path, force=True)
        with connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT * FROM lessons WHERE topic_slug=?",
                ("d1-task-delegation-foundations",),
            ).fetchone()
        assert row is not None
        self.assertIn("workflows", (row["concept"] or "").lower())
        self.assertIn("permission policies", (row["anthropic_docs"] or "").lower())
        parts = format_lesson(dict(row), sent=0, total=280)
        body = parts[0]
        self.assertIn("<b>Anthropic docs tie-in</b>", body)
        self.assertIn("<b>workflows</b>", body)
        self.assertNotIn("**workflows**", body)
        self.assertIn('href="https://www.anthropic.com/engineering/building-effective-agents"', body)
        self.assertIn('href="https://docs.anthropic.com/en/docs/managed-agents/permission-policies"', body)

    def test_ist_window(self) -> None:
        inside = datetime(2026, 6, 1, 10, 30, tzinfo=IST)
        outside_morning = datetime(2026, 6, 1, 8, 59, tzinfo=IST)
        outside_evening = datetime(2026, 6, 1, 19, 0, tzinfo=IST)
        self.assertTrue(in_send_window(inside))
        self.assertFalse(in_send_window(outside_morning))
        self.assertFalse(in_send_window(outside_evening))
        edge = datetime(2026, 6, 1, 18, 0, tzinfo=IST)
        self.assertTrue(in_send_window(edge))


if __name__ == "__main__":
    unittest.main()