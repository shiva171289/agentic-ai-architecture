# Claude Certified Architect (CCAR-P) Telegram drip

Deterministic pipeline: JSON in git → SQLite on disk → hourly Telegram DM. **No Hermes agent** at send time.

## 1. Build (dev or Cursor)

```bash
cd ~/work/agentic-ai-architecture
python3 hermes/tools/claude_cert_build.py --out ~/data/claude_cert_learn.sqlite --force
python3 hermes/tools/claude_cert_status.py
python3 hermes/tools/claude_cert_send.py --dry-run
```

Optional env:

```bash
CLAUDE_CERT_DB=~/data/claude_cert_learn.sqlite
```

## 2. Telegram routing

Sends to the **owner DM** (same resolution as `notify_dm.py`):

- `TELEGRAM_APPROVAL_CHAT_ID` or `TELEGRAM_HOME_CHANNEL`, then first `TELEGRAM_ALLOWED_USERS`
- Does **not** use `TELEGRAM_CHAT_ID` (news group)

Requires `TELEGRAM_BOT_TOKEN` in `~/.hermes/.env`.

## 3. IST window

`claude_cert_send.py` sends only when Asia/Kolkata time is **09:00–18:00** inclusive. Outside that window the cron job exits 0 without sending.

For a one-off test after deploy:

```bash
python3 hermes/tools/claude_cert_send.py --force
```

## 4. Copy database to VPS

From your workstation (after merge):

```bash
scp -o ConnectTimeout=10 ~/data/claude_cert_learn.sqlite hostinger-vps:~/data/
```

On VPS:

```bash
ssh -o ConnectTimeout=10 hostinger-vps
cd ~/work/agentic-ai-architecture && git pull --ff-only origin main
python3 hermes/tools/claude_cert_send.py --dry-run
python3 hermes/tools/claude_cert_send.py --force   # first live test when ready
```

## 5. Cron

Installed from [crontab.hermes](crontab.hermes):

```cron
# CCAR-P learning — hourly 03:30–12:30 UTC = 09:00–18:00 IST (:30)
30 3-12 * * * cd ~/work/agentic-ai-architecture && python3 hermes/tools/claude_cert_send.py >> ~/logs/claude-cert-send.log 2>&1
```

Reinstall after editing:

```bash
crontab ~/work/agentic-ai-architecture/hermes/setup/crontab.hermes
```

## 6. Content updates

Edit `hermes/claude-cert/objectives.json`, add Anthropic-specific copy in `lesson_enrichments.json`, then regenerate:

```bash
python3 hermes/claude-cert/generate_lessons.py
python3 hermes/tools/claude_cert_build.py --out ~/data/claude_cert_learn.sqlite --force
```

Re-scp to VPS. Sent lessons stay marked `sent_at` unless you `--force` rebuild (which wipes progress).