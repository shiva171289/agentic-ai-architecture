"""w12 — Agentic RAG gate: search only when context lacks policy text."""

from __future__ import annotations


def needs_retrieval(question: str, thread_context: str) -> bool:
    """Return True when we should hit the retriever."""
    if "policy:" in thread_context.lower() or "warranty" in thread_context.lower():
        if any(w in question.lower() for w in ("refund", "return", "warranty")):
            return False
    if len(thread_context.strip()) > 120:
        return False
    return True