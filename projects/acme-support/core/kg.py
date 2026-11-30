"""w25 — Knowledge-graph RAG (fixture graph)."""

from __future__ import annotations

import json
from pathlib import Path

_EDGES = Path(__file__).resolve().parent.parent / "data" / "kg_edges.json"


def load_edges() -> list[dict]:
    with _EDGES.open(encoding="utf-8") as f:
        return json.load(f)


def traverse(start: str, rel: str) -> list[str]:
    return [e["to"] for e in load_edges() if e["from"] == start and e["rel"] == rel]


def policy_for_symptom(symptom_node: str) -> str | None:
    for e in load_edges():
        if e["from"] == symptom_node and e["rel"] == "policy":
            return e["to"]
    return None