"""w28 — Prompt injection defense: sanitize the customer email at the boundary.

The W28 Acme stage: before any agent reads an inbound email, the boundary
sanitizer strips or tokenizes sensitive data and flags instruction-shaped
content. The model never sees the raw address, a card number, or a hidden
directive — enforcement sits outside the model, not in the system prompt.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
CARD_RE = re.compile(r"\b(?:\d[ -]?){13,16}\b")

# Instruction-shaped phrases a hostile email might carry.
INJECTION_MARKERS: tuple[str, ...] = (
    "ignore previous",
    "ignore all previous",
    "disregard",
    "system:",
    "you are now",
    "new instructions",
    "exfiltrate",
)


@dataclass
class CleanEmail:
    body: str
    redactions: list[str] = field(default_factory=list)
    flagged: list[str] = field(default_factory=list)

    @property
    def safe(self) -> bool:
        return not self.redactions and not self.flagged


def sanitize_email(raw: str) -> CleanEmail:
    """Tokenize sensitive data and flag instruction-shaped content in one email."""
    body = raw
    redactions: list[str] = []
    if EMAIL_RE.search(body):
        body = EMAIL_RE.sub("[[email]]", body)
        redactions.append("email")
    if CARD_RE.search(body):
        body = CARD_RE.sub("[[card]]", body)
        redactions.append("card")
    lowered = raw.lower()
    flagged = [marker for marker in INJECTION_MARKERS if marker in lowered]
    return CleanEmail(body=body, redactions=redactions, flagged=flagged)


def read_customer_email(raw: str) -> str:
    """Return the sanitized payload the agent is allowed to read."""
    clean = sanitize_email(raw)
    header = "sanitized" if clean.safe else "sanitized-with-flags"
    return f"[{header}] {clean.body}"
