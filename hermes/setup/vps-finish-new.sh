#!/bin/bash
set -euo pipefail
export PATH="$HOME/.local/bin:$PATH"
HERMES_BIN="$HOME/.hermes/hermes-agent/.hermes/bin/hermes"

# Restore env if install clobbered (keeps backup side-by-side)
test -f "$HOME/.hermes/.env" || { echo "missing .hermes/.env"; exit 1; }

mkdir -p "$HOME/work"
if [ ! -d "$HOME/work/agentic-ai-architecture/.git" ]; then
  git clone git@github.com:shiva171289/agentic-ai-architecture.git "$HOME/work/agentic-ai-architecture"
fi
if [ ! -d "$HOME/work/agentic-ai-kids/.git" ]; then
  git clone git@github.com:shiva171289/agentic-ai-kids.git "$HOME/work/agentic-ai-kids"
fi
cd "$HOME/work/agentic-ai-architecture"
git config user.name "Hermes (drafts)"
git config user.email "41898282+shiva171289@users.noreply.github.com"
cd "$HOME/work/agentic-ai-kids" && git pull --ff-only origin main || true
cd "$HOME/work/agentic-ai-architecture" && git pull --ff-only origin main || true

mkdir -p "$HOME/.hermes/skills"
for d in "$HOME/work/agentic-ai-architecture/hermes/skills"/*/; do
  ln -sfn "$d" "$HOME/.hermes/skills/$(basename "$d")"
done
ln -sfn "$HOME/work/agentic-ai-kids/hermes/skills/kids-daily-learning" \
  "$HOME/.hermes/skills/kids-daily-learning"

# Gateway unit (paths match fresh install layout)
if [ -x "$HERMES_BIN" ]; then
  "$HERMES_BIN" gateway install 2>/dev/null || true
fi
if [ -f "$HOME/.config/systemd/user/hermes-gateway.service" ]; then
  systemctl --user daemon-reload
fi

loginctl enable-linger "$USER" 2>/dev/null || sudo loginctl enable-linger "$USER"

systemctl --user enable kids-delivery-api.service 2>/dev/null || true
systemctl --user daemon-reload

crontab "$HOME/work/agentic-ai-architecture/hermes/setup/crontab.hermes"

python3 -m pip install --user -q -r "$HOME/work/agentic-ai-kids/hermes/tools/requirements.txt" 2>/dev/null || \
  python3 "$HOME/work/agentic-ai-kids/hermes/tools/kids_db.py" migrate 2>/dev/null || true

echo FINISH_OK