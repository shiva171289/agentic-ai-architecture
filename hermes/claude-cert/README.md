# Claude Certified Architect (Professional) — Telegram drip

Static JSON sources compile into SQLite; Hermes cron sends one lesson per hour (09:00–18:00 IST) to your Telegram DM. No gateway agent at send time.

## Files

| File | Role |
|------|------|
| `objectives.json` | CCAR-P blueprint skills (Section 5) |
| `resources.json` | Curated Anthropic / MCP / deployment links |
| `lessons.json` | 280 pre-authored lessons (generated once via `generate_lessons.py`) |
| `lesson_enrichments.json` | Per-skill overrides with Anthropic doc anchors and curated links |
| `generate_lessons.py` | Regenerate `lessons.json` after editing objectives or enrichments |

## Build database

```bash
python3 hermes/tools/claude_cert_build.py --out ~/data/claude_cert_learn.sqlite --force
```

Set `CLAUDE_CERT_DB` to override the default path.

## Local commands

```bash
python3 hermes/tools/claude_cert_status.py
python3 hermes/tools/claude_cert_send.py --dry-run
python3 hermes/tools/claude_cert_send.py --force --dry-run   # ignore IST window
```

## VPS (after merge)

See [../setup/05-claude-cert-learning.md](../setup/05-claude-cert-learning.md).