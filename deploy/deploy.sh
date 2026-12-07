#!/bin/bash
# Auto-deploy for ecopergola.us on cPanel.
# Pulls the latest code from GitHub and syncs ./public into the web root.
# Run by cron every 10 minutes:  */10 * * * * /bin/bash $HOME/repos/ecopergolaus/deploy/deploy.sh >/dev/null 2>&1
set -euo pipefail
REPO_DIR="${REPO_DIR:-$HOME/repos/ecopergolaus}"
BRANCH="${BRANCH:-main}"
WEB_ROOT="${WEB_ROOT:-$HOME/public_html}"
LOG="${LOG:-$HOME/logs/ecopergola-deploy.log}"
LOCK="/tmp/ecopergola-deploy.lock"
mkdir -p "$(dirname "$LOG")"
exec 9>"$LOCK"; flock -n 9 || exit 0

cd "$REPO_DIR"
git fetch --quiet origin "$BRANCH"
LOCAL=$(git rev-parse HEAD); REMOTE=$(git rev-parse "origin/$BRANCH")
if [ "$LOCAL" = "$REMOTE" ] && [ -f "$WEB_ROOT/index.html" ] && [ "${1:-}" != "--force" ]; then
  exit 0
fi
git reset --hard --quiet "origin/$BRANCH"

# Sync site files. Keeps cPanel/SSL folders and the Google verification file.
rsync -a --delete \
  --exclude='.well-known/' --exclude='cgi-bin/' --exclude='google*.html' \
  --exclude='.user.ini' --exclude='php.ini' --exclude='error_log' \
  "$REPO_DIR/public/" "$WEB_ROOT/"
echo "$(date '+%F %T') deployed $(git rev-parse --short HEAD): $(git log -1 --pretty=%s)" >> "$LOG"
