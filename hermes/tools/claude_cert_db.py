#!/usr/bin/env python3
"""SQLite schema for Claude Certified Architect (Professional) learning drip."""

from __future__ import annotations

import hashlib
import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 2
DEFAULT_DB = Path(os.path.expanduser("~/data/claude_cert_learn.sqlite"))

CERT_ROOT = Path(__file__).resolve().parents[1] / "claude-cert"


def cert_db_path() -> Path:
    raw = (os.environ.get("CLAUDE_CERT_DB") or "").strip()
    if raw:
        return Path(raw).expanduser()
    return DEFAULT_DB


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def lesson_body_hash(fields: dict[str, Any]) -> str:
    keys = (
        "title",
        "concept",
        "why_cert",
        "architecture_example",
        "code_sample",
        "pitfalls",
        "links_json",
        "follow_ups_json",
        "exercise",
        "anthropic_docs",
    )
    payload = {k: fields.get(k) for k in keys}
    blob = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def connect(db_path: Path | None = None) -> sqlite3.Connection:
    path = db_path or cert_db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def migrate(db_path: Path | None = None) -> None:
    with connect(db_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS schema_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)"
        )
        row = conn.execute("SELECT value FROM schema_meta WHERE key='version'").fetchone()
        if row is None:
            conn.executescript(
                """
                CREATE TABLE objectives (
                    id TEXT PRIMARY KEY,
                    domain INTEGER NOT NULL,
                    domain_title TEXT NOT NULL,
                    skill_title TEXT NOT NULL,
                    skill_summary TEXT NOT NULL,
                    exam_weight REAL NOT NULL
                );

                CREATE TABLE resources (
                    id TEXT PRIMARY KEY,
                    url TEXT NOT NULL UNIQUE,
                    title TEXT NOT NULL,
                    category TEXT NOT NULL,
                    tags_json TEXT NOT NULL DEFAULT '[]'
                );

                CREATE TABLE lessons (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sequence_order INTEGER NOT NULL UNIQUE,
                    topic_slug TEXT NOT NULL UNIQUE,
                    domain INTEGER NOT NULL,
                    domain_title TEXT NOT NULL,
                    week_number INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    concept TEXT NOT NULL,
                    why_cert TEXT NOT NULL,
                    architecture_example TEXT NOT NULL,
                    code_sample TEXT,
                    pitfalls TEXT NOT NULL,
                    links_json TEXT NOT NULL DEFAULT '[]',
                    follow_ups_json TEXT NOT NULL DEFAULT '[]',
                    exercise TEXT,
                    anthropic_docs TEXT,
                    prerequisite_slugs_json TEXT NOT NULL DEFAULT '[]',
                    body_hash TEXT NOT NULL UNIQUE,
                    sent_at TEXT
                );

                CREATE INDEX idx_lessons_unsent ON lessons(sent_at, sequence_order);

                CREATE TABLE delivery_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    lesson_id INTEGER NOT NULL REFERENCES lessons(id),
                    sent_at TEXT NOT NULL,
                    telegram_message_id INTEGER
                );
                """
            )
            conn.execute(
                "INSERT INTO schema_meta(key, value) VALUES ('version', ?)",
                (str(SCHEMA_VERSION),),
            )
        else:
            version = int(row["value"])
            if version < 2:
                cols = {
                    r["name"]
                    for r in conn.execute("PRAGMA table_info(lessons)").fetchall()
                }
                if "anthropic_docs" not in cols:
                    conn.execute("ALTER TABLE lessons ADD COLUMN anthropic_docs TEXT")
                conn.execute(
                    "UPDATE schema_meta SET value=? WHERE key='version'",
                    (str(SCHEMA_VERSION),),
                )
        conn.commit()


def next_unsent_lesson(conn: sqlite3.Connection) -> sqlite3.Row | None:
    return conn.execute(
        """
        SELECT * FROM lessons
        WHERE sent_at IS NULL
        ORDER BY sequence_order ASC
        LIMIT 1
        """
    ).fetchone()


def lesson_counts(conn: sqlite3.Connection) -> tuple[int, int]:
    total = conn.execute("SELECT COUNT(*) AS c FROM lessons").fetchone()["c"]
    sent = conn.execute(
        "SELECT COUNT(*) AS c FROM lessons WHERE sent_at IS NOT NULL"
    ).fetchone()["c"]
    return int(sent), int(total)


def mark_lesson_sent(
    conn: sqlite3.Connection,
    lesson_id: int,
    *,
    telegram_message_id: int | None = None,
) -> None:
    now = utc_now_iso()
    conn.execute("UPDATE lessons SET sent_at=? WHERE id=?", (now, lesson_id))
    conn.execute(
        "INSERT INTO delivery_log(lesson_id, sent_at, telegram_message_id) VALUES (?,?,?)",
        (lesson_id, now, telegram_message_id),
    )