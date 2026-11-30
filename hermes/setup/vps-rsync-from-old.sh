#!/bin/bash
set -euo pipefail
OLD=hermes@187.127.179.218
RS="ssh -i $HOME/.ssh/migrate_to_old -o StrictHostKeyChecking=accept-new"
mkdir -p "$HOME/logs" "$HOME/work/agentic-ai-kids"
rsync -avz -e "$RS" --exclude=cache --exclude=gateway.sock --exclude='state/*.sock' \
  "$OLD:/home/hermes/.hermes/" "$HOME/.hermes/"
rsync -avz -e "$RS" "$OLD:/home/hermes/data/" "$HOME/data/"
rsync -avz -e "$RS" "$OLD:/home/hermes/.config/" "$HOME/.config/"
rsync -avz -e "$RS" "$OLD:/home/hermes/.ssh/gh_deploy" "$OLD:/home/hermes/.ssh/gh_deploy.pub" "$OLD:/home/hermes/.ssh/config" "$HOME/.ssh/"
rsync -avz -e "$RS" "$OLD:/home/hermes/work/agentic-ai-kids/.env" "$HOME/work/agentic-ai-kids/.env"
chmod 600 "$HOME/.hermes/.env" "$HOME/work/agentic-ai-kids/.env" "$HOME/.ssh/gh_deploy" 2>/dev/null || true
echo RSYNC_DONE > "$HOME/logs/rsync-migrate.status"