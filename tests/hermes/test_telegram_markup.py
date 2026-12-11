"""Tests for Telegram HTML markup helpers."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "hermes" / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from telegram_markup import format_link_html, inline_markup, pre_block  # noqa: E402


class TelegramMarkupTests(unittest.TestCase):
    def test_bold_and_code(self) -> None:
        out = inline_markup("Use **workflows** and `always_ask`.")
        self.assertEqual(out, "Use <b>workflows</b> and <code>always_ask</code>.")

    def test_italic_after_bold(self) -> None:
        out = inline_markup("See *Building effective agents* and **not** `auto`.")
        self.assertIn("<i>Building effective agents</i>", out)
        self.assertIn("<b>not</b>", out)

    def test_html_escape(self) -> None:
        out = inline_markup("a < b & c")
        self.assertEqual(out, "a &lt; b &amp; c")

    def test_link_html(self) -> None:
        out = format_link_html(
            {"title": "Docs & more", "url": "https://example.com?q=1&x=2"}
        )
        self.assertIn('<a href="https://example.com?q=1&amp;x=2">', out)
        self.assertIn("Docs &amp; more", out)

    def test_pre_block(self) -> None:
        out = pre_block('if a < b:\n    pass')
        self.assertTrue(out.startswith("<pre>"))
        self.assertIn("&lt;", out)


if __name__ == "__main__":
    unittest.main()