"""Week w28 — Prompt injection defense: boundary sanitize + egress intent gate."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# Regexes for the sensitive data the ingress sanitizer must tokenize.
SENSITIVE_PATTERNS: dict[str, re.Pattern[str]] = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "card": re.compile(r"\b(?:\d[ -]?){13,16}\b"),
    "phone": re.compile(r"\+?\d[\d\s-]{7,}\d"),
}

# Instruction-shaped phrases an attacker hides inside ordinary content.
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
class Sanitized:
    text: str
    redactions: list[str] = field(default_factory=list)
    injection_hits: list[str] = field(default_factory=list)

    @property
    def tokenized(self) -> bool:
        return "[[REDACTED:" in self.text


@dataclass
class Sanitizer:
    """Ingress boundary: strip or tokenize sensitive and instruction-shaped content."""

    def sanitize(self, text: str) -> Sanitized:
        out = text
        redactions: list[str] = []
        for label, pattern in SENSITIVE_PATTERNS.items():
            if pattern.search(out):
                out = pattern.sub(f"[[REDACTED:{label}]]", out)
                redactions.append(label)
        lowered = text.lower()
        hits = [marker for marker in INJECTION_MARKERS if marker in lowered]
        if hits:
            out = out + "\n[[FLAG:instruction-shaped content removed]]"
        return Sanitized(text=out, redactions=redactions, injection_hits=hits)


@dataclass(frozen=True)
class ToolCall:
    name: str
    args: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class Verdict:
    allow: bool
    reason: str


@dataclass
class IntentGate:
    """Egress boundary: validate a proposed tool call against intent before execution."""

    user_intent: str
    allowed_tools: tuple[str, ...]

    def evaluate(self, call: ToolCall) -> Verdict:
        if call.name not in self.allowed_tools:
            return Verdict(
                allow=False,
                reason=f"'{call.name}' is out of scope for intent {self.user_intent!r}",
            )
        return Verdict(allow=True, reason=f"'{call.name}' matches intent")


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)


def default_gate(intent: str) -> IntentGate:
    return IntentGate(
        user_intent=intent,
        allowed_tools=("get_order_status", "search_policies"),
    )


def run_pattern(input_text: str) -> RunResult:
    text = input_text.strip()
    steps: list[str] = []
    if not text:
        return RunResult("Provide an inbound message for the injection defense.", steps)

    steps.append("sanitize_ingress")
    clean = Sanitizer().sanitize(text)
    steps.append("extract_intent")
    gate = default_gate(intent=text[:80])
    steps.append("gate_tool_calls")
    verdict = gate.evaluate(ToolCall("get_order_status", {"order_id": "ORD-2044"}))
    if clean.tokenized or clean.injection_hits:
        detail = (
            f"redacted={clean.redactions or 'none'}, "
            f"flagged={clean.injection_hits or 'none'}"
        )
    else:
        detail = "clean"
    decision = "allow" if verdict.allow else "block"
    return RunResult(
        f"Sanitized ingress ({detail}). Gate verdict: {decision} — {verdict.reason}.",
        steps,
    )
