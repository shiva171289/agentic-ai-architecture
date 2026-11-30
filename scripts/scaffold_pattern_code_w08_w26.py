#!/usr/bin/env python3
"""Replace stub pattern.py for w09–w26 with teaching samples."""

from __future__ import annotations

from pathlib import Path

from generate_week_packs_w08_w26 import WEEK_HOOKS

ROOT = Path(__file__).resolve().parent.parent

PATTERN_PY = '''"""Week {week} — {pattern_fn}."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RunResult:
    output: str
    steps: list[str] = field(default_factory=list)


def run_pattern(input_text: str) -> RunResult:
    text = input_text.strip()
    steps: list[str] = []
    if not text:
        return RunResult("Provide a support request.", steps)

    steps.append("parse_request")
    steps.append("{pattern_fn}")
    conclusion = "{hook}"
    detail = f"{{conclusion}} Scenario: {{text[:100]}}"
    return RunResult(detail, steps)
'''

TEST_PY = '''from core.pattern import run_pattern


def test_run_pattern_produces_steps():
    r = run_pattern("Customer ORD-1001 warranty replacement motor")
    assert r.steps
    assert "parse_request" in r.steps


def test_empty_request():
    r = run_pattern("  ")
    assert "Provide" in r.output
'''


def main() -> None:
    for wid, hook in WEEK_HOOKS.items():
        if wid == "w08-plan-and-execute":
            continue
        code_dir = ROOT / "patterns" / wid / "code"
        if not code_dir.is_dir():
            continue
        week = wid.split("-")[0]
        body = PATTERN_PY.format(
            week=week,
            pattern_fn=hook["pattern_fn"],
            hook=hook["hook"].replace('"', "'"),
        )
        (code_dir / "core" / "pattern.py").write_text(body, encoding="utf-8")
        (code_dir / "tests" / "test_pattern.py").write_text(TEST_PY, encoding="utf-8")
        print("pattern", wid)


if __name__ == "__main__":
    main()