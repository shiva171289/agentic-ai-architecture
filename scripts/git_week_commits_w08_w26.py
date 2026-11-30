#!/usr/bin/env python3
"""Create one commit and stage tag per week w08–w26 (run from repo root)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Files introduced per week (cumulative tags include all prior paths on disk; staging only adds this week's)
WEEK_FILES: dict[str, list[str]] = {
    "w08": [
        "projects/acme-support/docs/story-bible.md",
        "projects/acme-support/core/plan_execute.py",
        "projects/acme-support/tests/test_plan_execute.py",
        "patterns/w08-plan-and-execute/",
        "scripts/render_expanded_blogs_w08_w26.py",
        "scripts/scaffold_pattern_code_w08_w26.py",
        "scripts/generate_week_packs_w08_w26.py",
    ],
    "w09": [
        "projects/acme-support/docs/agent-or-workflow-matrix.md",
        "patterns/w09-agent-or-workflow/",
    ],
    "w10": [
        "projects/acme-support/core/tools_registry.py",
        "patterns/w10-tool-calling/",
    ],
    "w11": [
        "projects/acme-support/core/mcp_registry.py",
        "patterns/w11-mcp-servers/",
    ],
    "w12": [
        "projects/acme-support/core/retrieval/gate.py",
        "patterns/w12-agentic-rag/",
    ],
    "w13": [
        "projects/acme-support/core/memory.py",
        "patterns/w13-memory-context/",
    ],
    "w14": [
        "projects/acme-support/docs/challenges/q1-10x-returns.md",
        "projects/acme-support/core/quarter_metrics.py",
        "patterns/w14-q1-retrospective/",
    ],
    "w15": [
        "projects/acme-support/core/supervisor.py",
        "patterns/w15-supervisor/",
    ],
    "w16": ["patterns/w16-hierarchical-teams/"],
    "w17": [
        "projects/acme-support/core/handoff.py",
        "patterns/w17-handoff-swarm/",
    ],
    "w18": [
        "projects/acme-support/core/blackboard.py",
        "patterns/w18-blackboard/",
    ],
    "w19": [
        "projects/acme-support/core/case_agent.py",
        "patterns/w19-long-running-background-agents/",
    ],
    "w20": [
        "projects/acme-support/core/a2a.py",
        "patterns/w20-a2a-protocol/",
    ],
    "w21": [
        "projects/acme-support/core/events.py",
        "patterns/w21-event-driven-agents/",
    ],
    "w22": [
        "projects/acme-support/core/saga.py",
        "patterns/w22-saga-compensation/",
    ],
    "w23": [
        "projects/acme-support/core/durable.py",
        "patterns/w23-durable-execution/",
    ],
    "w24": [
        "projects/acme-support/core/approval.py",
        "patterns/w24-human-in-the-loop/",
    ],
    "w25": [
        "projects/acme-support/data/kg_edges.json",
        "projects/acme-support/core/kg.py",
        "patterns/w25-kg-rag/",
    ],
    "w26": [
        "projects/acme-support/core/platform.py",
        "projects/acme-support/docs/v2-reference.md",
        "projects/acme-support/tests/test_spine_w08_w26.py",
        "patterns/w26-multi-agent-reference/",
        "scripts/release_notes_w08_w26.py",
        "scripts/git_week_commits_w08_w26.py",
    ],
}


def run(cmd: list[str]) -> int:
    print("+", " ".join(cmd))
    return subprocess.run(cmd, cwd=ROOT).returncode


def main() -> int:
    cal = json.loads((ROOT / "site/src/data/calendar.json").read_text(encoding="utf-8"))
    weeks = [w["week"] for w in cal["weeks"] if "w08" <= w["week"] <= "w26"]

    # Blogs + release notes for all weeks in one sweep at end of w26, but include per-week blog in each commit
    for week in weeks:
        wid = next(w["id"] for w in cal["weeks"] if w["week"] == week)
        paths = list(WEEK_FILES.get(week, []))
        paths.append(f"patterns/{wid}/blog.md")
        paths.append(f"site/src/content/blog/{wid}.md")
        paths.append(f"site/public/diagrams/{wid}.mmd")
        paths.append(f"site/public/diagrams/{wid}.svg")
        paths.append(f".github/release-notes/stage-{week}.md")
        if week == "w13":
            paths.append("projects/acme-support/STAGES.md")
        if week in ("w13", "w26"):
            paths.append("projects/acme-support/STAGES.md")

        for p in paths:
            run(["git", "add", p])
        slug = wid.split("-", 1)[1] if "-" in wid else wid
        rc = run(["git", "commit", "-m", f"{week}: {slug} Acme spine, pattern sample, and lesson"])
        if rc != 0:
            print("commit skipped or failed for", week, file=sys.stderr)
        rc = run(["python", "hermes/tools/tag_stage.py", week, "--at", "HEAD", "--no-push"])
        if rc != 0:
            return rc
        if week == "w13":
            subprocess.run(
                ["git", "tag", "-a", "v1", "-m", "Acme v1 — single-agent support through w13"],
                cwd=ROOT,
            )
        if week == "w26":
            subprocess.run(
                ["git", "tag", "-a", "v2", "-m", "Acme v2 — multi-agent reference through w26"],
                cwd=ROOT,
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())