#!/usr/bin/env python3
"""Format Claude cert lessons for Telegram."""

from __future__ import annotations

import json
from datetime import datetime
from typing import Any
from zoneinfo import ZoneInfo

from telegram_markup import format_link_html, inline_markup, pre_block, section_heading

MESSAGE_MAX = 4096
IST = ZoneInfo("Asia/Kolkata")


def _loads_list(raw: str | list | None) -> list:
    if raw is None:
        return []
    if isinstance(raw, list):
        return raw
    try:
        data = json.loads(raw)
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def format_lesson(row: dict[str, Any], *, sent: int, total: int) -> list[str]:
    """Return one or more Telegram message bodies (≤4096 chars each)."""
    title = row.get("title") or "Lesson"
    domain_title = row.get("domain_title") or f"Domain {row.get('domain')}"
    week = row.get("week_number") or 1
    seq = row.get("sequence_order") or sent + 1

    parts: list[str] = [
        f"🎓 {inline_markup(title)}",
        f"📚 {inline_markup(domain_title)} · Week {week}",
        "",
        section_heading("Concept"),
        inline_markup((row.get("concept") or "").strip()),
        "",
        section_heading("Why it matters for CCAR-P"),
        inline_markup((row.get("why_cert") or "").strip()),
        "",
        section_heading("Architecture example"),
        inline_markup((row.get("architecture_example") or "").strip()),
    ]
    doc_tie = (row.get("anthropic_docs") or "").strip()
    if doc_tie:
        parts.extend(["", section_heading("Anthropic docs tie-in"), inline_markup(doc_tie)])
    code = (row.get("code_sample") or "").strip()
    if code:
        parts.extend(["", section_heading("Sample code"), pre_block(code)])
    parts.extend(
        [
            "",
            section_heading("Common pitfalls"),
            inline_markup((row.get("pitfalls") or "").strip()),
        ]
    )
    links = _loads_list(row.get("links_json"))
    if links:
        parts.append("")
        parts.append(section_heading("Go deeper"))
        for link in links[:6]:
            parts.append(f"• {format_link_html(link)}")
    follow = _loads_list(row.get("follow_ups_json"))
    if follow:
        parts.append("")
        parts.append(section_heading("Suggested follow-up topics"))
        for item in follow[:5]:
            parts.append(f"• {inline_markup(str(item).strip())}")
    exercise = (row.get("exercise") or "").strip()
    if exercise:
        parts.extend(["", section_heading("Exercise"), inline_markup(exercise)])
    parts.extend(
        [
            "",
            f"— Lesson {sent + 1}/{total} · #{seq} —",
        ]
    )
    body = "\n".join(parts).strip()
    return _split_message(body)


def _split_message(text: str) -> list[str]:
    if len(text) <= MESSAGE_MAX:
        return [text]
    chunks: list[str] = []
    while text:
        if len(text) <= MESSAGE_MAX:
            chunks.append(text)
            break
        cut = text.rfind("\n\n", 0, MESSAGE_MAX)
        if cut < MESSAGE_MAX // 2:
            cut = MESSAGE_MAX
        chunks.append(text[:cut].strip())
        text = text[cut:].strip()
    return chunks


def in_send_window(
    now_ist: datetime | None = None,
    *,
    start_hour: int = 9,
    end_hour: int = 18,
) -> bool:
    """True when IST is within hourly send window (9:00 through 18:00 inclusive)."""
    now = now_ist or datetime.now(IST)
    if now.tzinfo is None:
        now = now.replace(tzinfo=IST)
    else:
        now = now.astimezone(IST)
    hour = now.hour
    if hour < start_hour:
        return False
    if hour > end_hour:
        return False
    return True