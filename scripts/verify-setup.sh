#!/usr/bin/env bash
# Verify all dependencies for the Karpathy Obsidian Knowledge Bank are installed.
# Exits 0 if all critical checks pass, 1 otherwise. Optional checks print warnings.

set -uo pipefail

PASS=0
FAIL=0
WARN=0

check_cmd() {
  local cmd="$1"
  local label="$2"
  local hint="$3"
  local critical="${4:-yes}"

  if command -v "$cmd" >/dev/null 2>&1; then
    echo "  ✓ $label"
    PASS=$((PASS+1))
  else
    if [ "$critical" = "yes" ]; then
      echo "  ✗ $label — missing"
      echo "      fix: $hint"
      FAIL=$((FAIL+1))
    else
      echo "  ⚠ $label — missing (optional)"
      echo "      fix: $hint"
      WARN=$((WARN+1))
    fi
  fi
}

echo "=== Karpathy Obsidian Knowledge Bank · setup check ==="
echo

echo "[Core]"
check_cmd python3   "python3 ≥ 3.10"        "install via brew install python@3.12 / apt install python3"
check_cmd git       "git"                    "brew install git / apt install git"

echo
echo "[Skills · youtube-to-raw]"
check_cmd ffmpeg    "ffmpeg"                 "brew install ffmpeg / apt install ffmpeg"
check_cmd yt-dlp    "yt-dlp"                 "pip install --user yt-dlp" "no"

if python3 -c "import google.genai" 2>/dev/null; then
  echo "  ✓ google-genai (python package)"
  PASS=$((PASS+1))
else
  echo "  ✗ google-genai (python package) — missing"
  echo "      fix: pip install --user google-genai"
  FAIL=$((FAIL+1))
fi

if [ -n "${GOOGLE_API_KEY:-}" ]; then
  echo "  ✓ GOOGLE_API_KEY env var set"
  PASS=$((PASS+1))
else
  echo "  ⚠ GOOGLE_API_KEY env var not set (only needed for youtube-to-raw)"
  echo "      fix: get a key at https://aistudio.google.com/, then add to ~/.zshrc:"
  echo "           export GOOGLE_API_KEY=..."
  WARN=$((WARN+1))
fi

echo
echo "[Claude Code]"
check_cmd claude    "claude (Claude Code CLI)"  "npm i -g @anthropic-ai/claude-code"

if [ -d "$HOME/.claude/skills" ]; then
  echo "  ✓ ~/.claude/skills/ exists"
  PASS=$((PASS+1))
  if [ -L "$HOME/.claude/skills/youtube-to-raw" ]; then
    echo "  ✓ youtube-to-raw symlinked"
    PASS=$((PASS+1))
  else
    echo "  ⚠ youtube-to-raw not symlinked yet"
    echo "      fix: bash scripts/install-skills.sh"
    WARN=$((WARN+1))
  fi
else
  echo "  ⚠ ~/.claude/skills/ does not exist"
  echo "      fix: bash scripts/install-skills.sh"
  WARN=$((WARN+1))
fi

echo
echo "=== Summary: $PASS pass · $WARN warn · $FAIL fail ==="

if [ "$FAIL" -gt 0 ]; then
  exit 1
fi
