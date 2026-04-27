#!/usr/bin/env python3
"""
Transcribe a YouTube video via Gemini API and save raw transcript + chapter
structure into the Knowledge Bank vault under 01_RAW/youtube/, then register
an entry in 01_RAW索引.md per CLAUDE.md §1.5 类别 A.

Does NOT generate a wiki summary. Strictly mechanical ingestion.

Usage:
    python transcribe.py <YOUTUBE_URL> [--model gemini-2.5-pro] [--overwrite]

Outputs JSON to stdout for Claude to consume:
    {
      "raw_path": "...",
      "index_entry_anchor": "...",
      "title": "...",
      "chapters": [{"title": "...", "start_seconds": 0}, ...],
      "duration": "MM:SS"
    }
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

DEFAULT_MODEL = "gemini-2.5-flash"


def die(msg: str, code: int = 1) -> None:
    print(f"[transcribe.py] ERROR: {msg}", file=sys.stderr)
    sys.exit(code)


def find_vault_root() -> Path:
    """Locate vault root.

    Priority:
      1. $KARPATHY_VAULT_ROOT env var
      2. Walk up from cwd looking for 02_WIKI/MASTER_INDEX.md
    """
    env = os.environ.get("KARPATHY_VAULT_ROOT")
    if env:
        return Path(env).expanduser().resolve()
    cwd = Path.cwd().resolve()
    for candidate in [cwd, *cwd.parents]:
        if (candidate / "02_WIKI" / "MASTER_INDEX.md").exists():
            return candidate
    die(
        "Could not locate vault root. Either run from inside the vault, or set:\n"
        '    export KARPATHY_VAULT_ROOT="$HOME/Documents/MyKnowledgeBank"'
    )
    raise SystemExit  # unreachable; satisfies type checkers


VAULT_ROOT = find_vault_root()
RAW_DIR = VAULT_ROOT / "01_RAW" / "youtube"
INDEX_FILE = VAULT_ROOT / "02_WIKI" / "General" / "01_RAW索引.md"


def sanitize_filename(s: str) -> str:
    s = re.sub(r"[\\/:*?\"<>|]", "_", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s[:120]


def ytdlp_metadata(url: str) -> dict:
    try:
        out = subprocess.check_output(
            ["yt-dlp", "--dump-json", "--no-playlist", "--skip-download", url],
            stderr=subprocess.PIPE,
            text=True,
        )
    except FileNotFoundError:
        die("yt-dlp not found. Install with: pip install --user yt-dlp")
    except subprocess.CalledProcessError as e:
        die(f"yt-dlp failed:\n{e.stderr.strip()}")
    info = json.loads(out)
    return {
        "title": info.get("title", "untitled"),
        "channel": info.get("channel") or info.get("uploader", ""),
        "duration": info.get("duration", 0),
        "video_id": info.get("id", ""),
    }


def fmt_duration(secs: int) -> str:
    if not secs:
        return ""
    m, s = divmod(int(secs), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def call_gemini(url: str, model: str) -> dict:
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        die("GOOGLE_API_KEY env var is unset. Add it to ~/.zshrc and source it.")

    try:
        from google import genai
        from google.genai import types
    except ImportError:
        die("google-genai not installed. Install with: pip install --user google-genai")

    client = genai.Client(api_key=api_key)

    prompt = (
        "You will be given a YouTube video. Do TWO things, no more:\n\n"
        "1. Identify chapter boundaries (significant topic shifts). For each chapter,\n"
        "   give a short verbatim or near-verbatim title in the speaker's own language\n"
        "   (do NOT translate or interpret) and the start time in seconds.\n\n"
        "2. Produce a verbatim transcript with [MM:SS] timestamps every ~15 seconds\n"
        "   or at every speaker turn. Do NOT summarize, paraphrase, or add commentary.\n"
        "   Preserve the speaker's exact wording. Skip filler ums/uhs only.\n\n"
        "Return strict JSON:\n"
        "{\n"
        '  "chapters": [{"title": "...", "start_seconds": 0}, ...],\n'
        '  "transcript": "[00:00] First sentence...\\n[00:14] Next sentence..."\n'
        "}"
    )

    response = client.models.generate_content(
        model=model,
        contents=types.Content(
            parts=[
                types.Part(file_data=types.FileData(file_uri=url)),
                types.Part(text=prompt),
            ]
        ),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.0,
        ),
    )

    try:
        return json.loads(response.text)
    except (json.JSONDecodeError, AttributeError) as e:
        die(f"Gemini returned non-JSON output:\n{response.text[:500]}\n\n{e}")


def yt_link(video_id: str, secs: int) -> str:
    return f"https://www.youtube.com/watch?v={video_id}&t={secs}s"


def build_raw_md(meta: dict, gemini: dict, url: str) -> str:
    today = date.today().isoformat()
    title = meta["title"].replace('"', "'")
    channel = meta["channel"].replace('"', "'")
    duration_str = fmt_duration(meta["duration"])

    chapter_lines = []
    for ch in gemini.get("chapters", []):
        secs = int(ch["start_seconds"])
        m, s = divmod(secs, 60)
        ts = f"{m:02d}:{s:02d}"
        chapter_lines.append(
            f"- [{ts}]({yt_link(meta['video_id'], secs)}) — {ch['title']}"
        )

    chapters_md = "\n".join(chapter_lines) if chapter_lines else "（无章节）"

    return f"""---
title: "{title}"
source: "{url}"
channel: "{channel}"
duration: "{duration_str}"
created: {today}
tags:
  - clippings
  - youtube
---
> [✅已索引] {today} · 见 [[01_RAW索引]]

## Chapters

{chapters_md}

## Transcript

{gemini.get('transcript', '（转录为空，可能 Gemini 调用失败）')}
"""


def write_raw_file(meta: dict, content: str, overwrite: bool) -> Path:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    fname = f"{today}_{sanitize_filename(meta['title'])}.md"
    path = RAW_DIR / fname
    if path.exists() and not overwrite:
        die(f"File already exists: {path}\nUse --overwrite to replace.")
    path.write_text(content, encoding="utf-8")
    return path


def append_index_entry(meta: dict, raw_path: Path, gemini: dict, url: str) -> str:
    if not INDEX_FILE.exists():
        die(f"Index file not found: {INDEX_FILE}\nCreate it per CLAUDE.md §1.5.")

    today = date.today().isoformat()
    anchor = raw_path.stem  # filename without .md
    chapter_bullets = "\n".join(
        f"  - {ch['title']}" for ch in gemini.get("chapters", [])
    ) or "  - （无章节）"

    entry = f"""

---

## [[{anchor}]]

- **类别**：Reference
- **来源**：<{url}> · {meta['channel']}
- **摄入日期**：{today}
- **In scope**（原文章节，逐字抄）：
{chapter_bullets}
- **Trigger conditions**：`<待你填写>`
- **Staleness**：永久
"""

    with INDEX_FILE.open("a", encoding="utf-8") as f:
        f.write(entry)

    return anchor


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()

    meta = ytdlp_metadata(args.url)
    gemini = call_gemini(args.url, args.model)
    raw_md = build_raw_md(meta, gemini, args.url)
    raw_path = write_raw_file(meta, raw_md, args.overwrite)
    anchor = append_index_entry(meta, raw_path, gemini, args.url)

    print(json.dumps({
        "raw_path": str(raw_path),
        "index_entry_anchor": anchor,
        "title": meta["title"],
        "chapters": gemini.get("chapters", []),
        "duration": fmt_duration(meta["duration"]),
        "model_used": args.model,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
