#!/usr/bin/env bash
# Single-repository publisher: profile README at root, agent-forge/ subdirectory.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
USER_NAME="wozhendeyaowanyuanshen-tech"
TMP="${TMPDIR:-/tmp}/wb-profile-publish"
FULL="$USER_NAME/$USER_NAME"

if gh repo view "$FULL" >/dev/null 2>&1; then
  echo "[repo] $FULL already exists"
else
  gh repo create "$FULL" --public \
    --description "GitHub 主页 README - Agent 开发者" --confirm
fi

if [ ! -d "$TMP/.git" ]; then
  gh repo clone "$FULL" "$TMP"
fi

git -C "$TMP" config user.name  >/dev/null 2>&1 || git -C "$TMP" config user.name  "$USER_NAME"
git -C "$TMP" config user.email >/dev/null 2>&1 || git -C "$TMP" config user.email "$USER_NAME@users.noreply.github.com"

cp -R "$ROOT"/. "$TMP"/
git -C "$TMP" add -A
if git -C "$TMP" diff --cached --quiet; then
  echo "[git] nothing to commit"
else
  git -C "$TMP" commit -m "feat: agent profile README and agent-forge scaffold"
fi
git -C "$TMP" push

echo "Done: https://github.com/$FULL"
