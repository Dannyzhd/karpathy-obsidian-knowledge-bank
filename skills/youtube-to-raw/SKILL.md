---
name: youtube-to-raw
description: Ingest a YouTube video URL into the Knowledge Bank vault as raw transcript + chapter structure (no summary). Calls Gemini API for transcription, writes to 01_RAW/youtube/, registers an entry in 01_RAW索引.md per §1.5 类别 A. Use when user provides a YouTube URL and wants it added to the knowledge base for later engagement.
---

# YouTube → 01_RAW (Knowledge Bank vault)

把 YouTube 视频机械化摄入到 Obsidian Knowledge Bank vault 的 `01_RAW/youtube/`，并在 `02_WIKI/General/01_RAW索引.md` 注册条目。**不生成 wiki 摘要**——遵循 vault 的 CLAUDE.md §1.5 类别 A 流程。

## 何时触发

- 用户给一个 YouTube URL 并要求"摄入 / 抓取 / 转录 / 加进知识库 / 加进 vault"
- 不要在用户只是分享视频但没要求摄入时主动触发

## 工作流

### Step 1：跑 Python 脚本

默认用 `gemini-2.5-flash`：

```bash
python ~/.claude/skills/youtube-to-raw/transcribe.py "<YOUTUBE_URL>"
```

如果用户预期内容质量高（讲座、技术深度对话）或 Flash 试过转录质量不行，**先征得用户同意**再切 Pro：

```bash
python ~/.claude/skills/youtube-to-raw/transcribe.py "<YOUTUBE_URL>" --model gemini-2.5-pro
```

脚本输出 JSON 到 stdout，结构：

```json
{
  "raw_path": "/path/to/01_RAW/youtube/YYYY-MM-DD_title.md",
  "index_entry_anchor": "YYYY-MM-DD_title",
  "title": "...",
  "chapters": [{"title": "...", "start_seconds": 0}, ...],
  "duration": "MM:SS",
  "model_used": "gemini-2.5-flash"
}
```

脚本已经做了：
- yt-dlp 拿元数据
- Gemini 转录
- 写 `01_RAW/youtube/YYYY-MM-DD_<title>.md`（含 `[✅已索引]` 标记）
- 在 `01_RAW索引.md` 末尾追加条目（trigger conditions 占位为 `<待你填写>`）

### Step 2：按 §1.5 step 2 问用户 trigger conditions + staleness

读 stdout 的 chapter 列表，**主动给用户提候选 trigger conditions**（基于章节内容推断"将来什么场景下会想回看这条"），让用户挑选 / 修改 / 拍板。

**同时问 staleness**：知识 / 长青类保持 `永久`（脚本默认写好），时效类（财经事件、本周市场分析等）改为 `90d` 或 `180d`。如果章节明显是时效内容（"本周"、"事件复盘"等），主动建议时效值。

**不要替用户写死**——如果用户连候选都挑不出来，提示其考虑归档/删除该 RAW 文件。

### Step 3：把用户给的 trigger conditions 写进索引

在 `02_WIKI/General/01_RAW索引.md` 中找到对应条目（用 `[[anchor]]` 定位），把 `<待你填写>` 替换成：

```markdown
- **Trigger conditions**（LLM 候选 + 用户确认 YYYY-MM-DD）：
  - <用户拍板的条件 1>
  - <用户拍板的条件 2>
```

如果用户给的是完全自己写的 trigger，标注为 `（用户原创 YYYY-MM-DD）` 而非 LLM 候选。

## 错误处理

- `GOOGLE_API_KEY` 未设置 → 提示用户去 aistudio.google.com 拿免费 key 加到 `~/.zshrc`
- `yt-dlp` 未安装 → `pip install --user yt-dlp`
- `google-genai` 未安装 → `pip install --user google-genai`
- 同名文件已存在 → 询问用户是否 `--overwrite`
- Gemini 返回非 JSON → 大概率是 prompt 触发了安全过滤；建议换视频或 Pro 模型重试

## 不该做的事

- ❌ 不要让 Claude 读完转录后写"我的思考"或"关键洞察"段——这是 §3 保真原则的红线
- ❌ 不要把 RAW 文件内容压缩 / 整合后写入 `02_WIKI/`——视频默认走 Reference 路径
- ❌ 不要替用户编 trigger conditions 直接落地（一定要让用户确认）

## 模型成本提示

- Flash free tier：1500 RPD，1 天 1 个 20 分钟视频 = 几乎零风险
- Pro free tier：~100 RPD（含视频可能更紧），切 Pro 时**先告诉用户**"切到 Pro 后日免费额度更紧，是否继续？"
