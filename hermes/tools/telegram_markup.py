"""Convert lesson Markdown-ish text to Telegram HTML (parse_mode=HTML)."""

from __future__ import annotations

import html
import re
from typing import Any

_BOLD_RE = re.compile(r"\*\*(.+?)\*\*", re.DOTALL)
_ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", re.DOTALL)
_CODE_RE = re.compile(r"`([^`]+)`")

def inline_markup(text: str) -> str:
    """Escape HTML, then apply **bold**, *italic*, and `code` spans."""
    if not text:
        return ""
    escaped = html.escape(text, quote=False)
    escaped = _CODE_RE.sub(r"<code>\1</code>", escaped)
    escaped = _BOLD_RE.sub(r"<b>\1</b>", escaped)
    escaped = _ITALIC_RE.sub(r"<i>\1</i>", escaped)
    return escaped


def pre_block(text: str) -> str:
    return f"<pre>{html.escape(text)}</pre>"


def format_link_html(item: Any) -> str:
    if isinstance(item, dict):
        title = (item.get("title") or "").strip()
        url = (item.get("url") or "").strip()
        if title and url:
            return (
                f'<a href="{html.escape(url, quote=True)}">'
                f"{html.escape(title, quote=False)}</a>"
            )
        if url:
            return f'<a href="{html.escape(url, quote=True)}">{html.escape(url)}</a>'
        return html.escape(title)
    return inline_markup(str(item).strip())


def section_heading(label: str) -> str:
    return f"<b>{html.escape(label)}</b>"