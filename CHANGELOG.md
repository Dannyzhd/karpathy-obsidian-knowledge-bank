# Changelog

## [v0.1.0] — 2026-04-26

Initial v0 (personal mirror) release.

### Included
- `vault/` — Obsidian vault skeleton + ETL CLAUDE.md (§1–§7) + 4 Bases (Projects / Events / Thoughts / Resources) + 5 templates
- `vault/02_WIKI/General/` — 5 long-form wiki notes (Claude Code conventions, Obsidian setup, knowledge revisit mechanism)
- `vault/02_WIKI/Projects/` — Karpathy framework project (STATUS + 3 design docs) as live demo
- `skills/youtube-to-raw/` — Helper skill: YouTube URL → vault `01_RAW/youtube/` via Gemini API + yt-dlp
- `dotfiles/CLAUDE.md` — User-level CLAUDE.md template (持久化知识捕获 + auto memory protocol)
- `scripts/install-skills.sh` — Symlink skills into `~/.claude/skills/`
- `scripts/verify-setup.sh` — Check 6 dependencies
- `docs/` — ARCHITECTURE / SCHEMA / ONBOARDING / CUSTOMIZATION

### Schema (v0.1.0)
- Project STATUS: 16 fields aligned with historic Google Sheet Tab 1
- Event: 7 fields incl. `status` (done/on_going/cancelled)
- Thought: 7 fields incl. `status` (open/partial/resolved)
- Shared Resource: 7 fields incl. `link` and `query`

### Known Limitations
- v0 is a personal mirror; CLAUDE.md still contains user-specific examples (e.g., "data probono" in §1.7) that should be replaced with placeholders before public release.
- macOS-tested only. Windows path handling untested.
- `youtube-to-raw` requires Google AI Studio API key (no fallback to other providers).
