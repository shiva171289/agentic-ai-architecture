#!/usr/bin/env python3
"""
Compile hermes/claude-cert/*.json into claude_cert_learn.sqlite.

Usage:
  python3 hermes/tools/claude_cert_build.py
  python3 hermes/tools/claude_cert_build.py --out ~/data/claude_cert_learn.sqlite --force
"""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from claude_cert_db import (  # noqa: E402
    CERT_ROOT,
    lesson_body_hash,
    connect,
    migrate,
)


def load_json(name: str) -> list | dict:
    path = CERT_ROOT / name
    if not path.is_file():
        raise SystemExit(f"Missing {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def build(db_path: Path, *, force: bool) -> None:
    objectives = load_json("objectives.json")
    resources = load_json("resources.json")
    lessons_raw = load_json("lessons.json")
    if not isinstance(objectives, list):
        raise SystemExit("objectives.json must be a list")
    if not isinstance(resources, list):
        raise SystemExit("resources.json must be a list")
    if not isinstance(lessons_raw, list):
        raise SystemExit("lessons.json must be a list")

    if db_path.is_file() and not force:
        raise SystemExit(
            f"{db_path} exists; pass --force to rebuild (sent progress will be lost)"
        )
    if force and db_path.is_file():
        db_path.unlink()

    migrate(db_path)
    slug_seen: set[str] = set()
    hash_seen: set[str] = set()
    seq_seen: set[int] = set()

    with connect(db_path) as conn:
        for obj in objectives:
            conn.execute(
                """
                INSERT INTO objectives(id, domain, domain_title, skill_title, skill_summary, exam_weight)
                VALUES (?,?,?,?,?,?)
                """,
                (
                    obj["id"],
                    obj["domain"],
                    obj["domain_title"],
                    obj["skill_title"],
                    obj["skill_summary"],
                    obj["exam_weight"],
                ),
            )

        for res in resources:
            conn.execute(
                """
                INSERT INTO resources(id, url, title, category, tags_json)
                VALUES (?,?,?,?,?)
                """,
                (
                    res["id"],
                    res["url"],
                    res["title"],
                    res["category"],
                    json.dumps(res.get("tags") or [], ensure_ascii=False),
                ),
            )

        for les in lessons_raw:
            slug = les["topic_slug"]
            seq = int(les["sequence_order"])
            if slug in slug_seen:
                raise SystemExit(f"Duplicate topic_slug: {slug}")
            if seq in seq_seen:
                raise SystemExit(f"Duplicate sequence_order: {seq}")
            slug_seen.add(slug)
            seq_seen.add(seq)

            body_fields = {
                "title": les["title"],
                "concept": les["concept"],
                "why_cert": les["why_cert"],
                "architecture_example": les["architecture_example"],
                "code_sample": les.get("code_sample"),
                "pitfalls": les["pitfalls"],
                "links_json": les.get("links"),
                "follow_ups_json": les.get("follow_ups"),
                "exercise": les.get("exercise"),
                "anthropic_docs": les.get("anthropic_docs"),
            }
            bhash = lesson_body_hash(
                {
                    **body_fields,
                    "links_json": json.dumps(les.get("links") or [], ensure_ascii=False),
                    "follow_ups_json": json.dumps(
                        les.get("follow_ups") or [], ensure_ascii=False
                    ),
                }
            )
            if bhash in hash_seen:
                raise SystemExit(f"Duplicate body_hash for slug {slug}")
            hash_seen.add(bhash)

            conn.execute(
                """
                INSERT INTO lessons(
                    sequence_order, topic_slug, domain, domain_title, week_number,
                    title, concept, why_cert, architecture_example, code_sample,
                    pitfalls, links_json, follow_ups_json, exercise, anthropic_docs,
                    prerequisite_slugs_json, body_hash, sent_at
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,NULL)
                """,
                (
                    seq,
                    slug,
                    les["domain"],
                    les["domain_title"],
                    les["week_number"],
                    les["title"],
                    les["concept"],
                    les["why_cert"],
                    les["architecture_example"],
                    les.get("code_sample"),
                    les["pitfalls"],
                    json.dumps(les.get("links") or [], ensure_ascii=False),
                    json.dumps(les.get("follow_ups") or [], ensure_ascii=False),
                    les.get("exercise"),
                    les.get("anthropic_docs"),
                    json.dumps(les.get("prerequisite_slugs") or [], ensure_ascii=False),
                    bhash,
                ),
            )
        conn.commit()

    print(f"Built {db_path}: {len(lessons_raw)} lessons, {len(objectives)} objectives")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="SQLite path (default: CLAUDE_CERT_DB or ~/data/claude_cert_learn.sqlite)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace existing database",
    )
    args = parser.parse_args()
    from claude_cert_db import cert_db_path

    out = args.out or cert_db_path()
    build(out, force=args.force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())