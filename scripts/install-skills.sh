#!/usr/bin/env bash
# Symlink all skills/ subdirectories into ~/.claude/skills/
# so Claude Code can discover them.
#
# Re-running is safe (uses -sfn).

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_SRC="$REPO_ROOT/skills"
SKILLS_DEST="$HOME/.claude/skills"

mkdir -p "$SKILLS_DEST"

if [ ! -d "$SKILLS_SRC" ] || [ -z "$(ls -A "$SKILLS_SRC" 2>/dev/null)" ]; then
  echo "No skills found in $SKILLS_SRC. Nothing to install."
  exit 0
fi

echo "Linking skills from $SKILLS_SRC → $SKILLS_DEST"
for skill_dir in "$SKILLS_SRC"/*/; do
  name="$(basename "$skill_dir")"
  target="$SKILLS_DEST/$name"

  if [ -e "$target" ] && [ ! -L "$target" ]; then
    echo "  ⚠️  $target exists and is NOT a symlink — skipping (move it aside if you want to replace)."
    continue
  fi

  ln -sfn "$skill_dir" "$target"
  echo "  ✓ $name → $target"
done

echo "Done. Restart Claude Code if it was running."
