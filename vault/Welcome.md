# Welcome

You've opened a vault built on the **Karpathy Obsidian Knowledge Bank** framework — an Obsidian + Claude Code knowledge ETL pipeline.

## Quick Links

- [[02_WIKI/MASTER_INDEX|MASTER_INDEX]] — global wiki index
- `CLAUDE.md` (in this folder) — ETL pipeline rules (Claude Code reads this on every session)
- Repo `README.md` (one level up) — install, onboarding, troubleshooting

## How to use

- Daily fragments → `00_DAILY/YYYY-MM-DD.md`
- External material (clippings, transcripts) → `01_RAW/`
- Compiled wiki → `02_WIKI/{Projects,Events,Thoughts,General}/`
- Templates → `TEMPLATES/` (use Templater plugin to insert)

## Common Claude Code commands

In Claude Code, `cd` into this vault directory and run `claude`. Then try:

```
> 归档今天                  # compile today's daily into wiki
> 继续 <project>            # onboard into a project (reads STATUS + recent events + open thoughts)
> 把这个加到知识库 https://...   # ingest external content (YouTube via youtube-to-raw skill)
```

## See also

- `02_WIKI/Projects/Karpathy知识库框架.md` — live project STATUS for this framework itself (good demo)
- `02_WIKI/General/` — cross-project / evergreen knowledge
