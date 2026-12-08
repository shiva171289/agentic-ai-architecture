#!/usr/bin/env bash
# Cron-friendly wrapper: PATH, Hermes binary, and user-runtime dir for the gateway socket.
# Usage (from repo root):
#   bash hermes/setup/cron-run.sh python3 hermes/tools/weekly_pipeline.py friday-adr
#   bash hermes/setup/cron-run.sh hermes chat -q "..." -s growth-analyst --oneshot
set -euo pipefail
export PATH="${HOME}/.local/bin:/usr/local/bin:/usr/bin:/bin"
export HERMES_HOME="${HERMES_HOME:-${HOME}/.hermes}"
if [[ -x "${HERMES_HOME}/hermes-agent/.hermes/bin/hermes" ]]; then
  export HERMES_BIN="${HERMES_HOME}/hermes-agent/.hermes/bin/hermes"
fi
export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
exec "$@"