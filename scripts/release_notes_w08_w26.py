#!/usr/bin/env python3
"""Generate .github/release-notes/stage-w08.md … stage-w26.md."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / ".github" / "release-notes"
CALENDAR = ROOT / "site" / "src" / "data" / "calendar.json"
from generate_week_packs_w08_w26 import WEEK_HOOKS  # noqa: E402


TEMPLATE = """## Week {n} snapshot (Acme Support Platform)

**Pattern:** {pattern} — {hook}

### Try it

```bash
git fetch --tags
git checkout stage-w{nn}
cd projects/acme-support && uv sync --extra dev && uv run pytest
```

Pattern sample: `patterns/{id}/code`

### Learn

- Blog: [Week {n} — {pattern}](https://shiva171289.github.io/agentic-ai-architecture/blog/{id}/)
- Acme spine: [projects/acme-support](https://github.com/shiva171289/agentic-ai-architecture/tree/stage-w{nn}/projects/acme-support)

Synthetic data only; mock LLM; learning material.
"""


def main() -> None:
    cal = json.loads(CALENDAR.read_text(encoding="utf-8"))
    for w in cal["weeks"]:
        if not ("w08" <= w["week"] <= "w26"):
            continue
        nn = w["week"][1:]
        hook = WEEK_HOOKS[w["id"]]
        body = TEMPLATE.format(
            n=int(nn),
            nn=nn,
            pattern=w["pattern"],
            hook=hook["hook"],
            id=w["id"],
        )
        path = NOTES / f"stage-w{nn}.md"
        path.write_text(body, encoding="utf-8")
        print(path.name)


if __name__ == "__main__":
    main()