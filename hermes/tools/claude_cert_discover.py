#!/usr/bin/env python3
"""
One-shot helper: merge seed URLs into resources.json draft (stdlib fetch optional).

Usage:
  python3 hermes/tools/claude_cert_discover.py --write-draft
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
CERT_ROOT = Path(__file__).resolve().parents[1] / "claude-cert"

SEEDS = [
    ("academy", "https://academy.claude.com/courses", "Claude Academy courses", "academy"),
    (
        "docs-platform",
        "https://docs.anthropic.com/en/docs/intro",
        "Claude Developer Platform docs",
        "documentation",
    ),
    (
        "api-messages",
        "https://docs.anthropic.com/en/api/messages",
        "Messages API reference",
        "api",
    ),
    (
        "cookbook",
        "https://github.com/anthropics/anthropic-cookbook",
        "Anthropic Cookbook",
        "cookbook",
    ),
    ("mcp-spec", "https://modelcontextprotocol.io/", "Model Context Protocol", "mcp"),
    (
        "claude-code-docs",
        "https://docs.anthropic.com/en/docs/claude-code/overview",
        "Claude Code overview",
        "claude-code",
    ),
    (
        "agent-sdk",
        "https://docs.anthropic.com/en/docs/claude-code/sdk",
        "Claude Agent SDK",
        "sdk",
    ),
    (
        "skills",
        "https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview",
        "Agent Skills",
        "skills",
    ),
    (
        "managed-agents",
        "https://docs.anthropic.com/en/docs/about-claude/models/overview",
        "Models overview",
        "models",
    ),
    (
        "prompt-engineering",
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
        "Prompt engineering",
        "prompting",
    ),
    (
        "tool-use",
        "https://docs.anthropic.com/en/docs/build-with-claude/tool-use",
        "Tool use",
        "tools",
    ),
    (
        "context-windows",
        "https://docs.anthropic.com/en/docs/build-with-claude/context-windows",
        "Context windows",
        "context",
    ),
    (
        "prompt-caching",
        "https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching",
        "Prompt caching",
        "cost",
    ),
    (
        "bedrock",
        "https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages.html",
        "Claude on Amazon Bedrock",
        "deployment",
    ),
    (
        "vertex",
        "https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude",
        "Claude on Vertex AI",
        "deployment",
    ),
    (
        "engineering-blog",
        "https://www.anthropic.com/engineering",
        "Anthropic Engineering",
        "blog",
    ),
    (
        "research",
        "https://www.anthropic.com/research",
        "Anthropic Research",
        "research",
    ),
    (
        "responsible-ai",
        "https://www.anthropic.com/news/responsible-scaling-policy",
        "Responsible scaling policy",
        "governance",
    ),
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write-draft",
        action="store_true",
        help="Write resources-discover-draft.json under claude-cert/",
    )
    args = parser.parse_args()
    resources = [
        {"id": sid, "url": url, "title": title, "category": cat, "tags": [cat]}
        for sid, url, title, cat in SEEDS
    ]
    if args.write_draft:
        out = CERT_ROOT / "resources-discover-draft.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(resources, indent=2), encoding="utf-8")
        print(f"Wrote {len(resources)} seeds to {out}")
    else:
        print(json.dumps(resources, indent=2))
    return 0


if __name__ == "__main__":
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    raise SystemExit(main())