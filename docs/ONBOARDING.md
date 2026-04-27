# Onboarding Guide

详细 setup 步骤。如已熟悉 Obsidian + Claude Code，看 [`README.md`](../README.md) 的 Quickstart 即可。

## 前置依赖

| 依赖 | 用途 | 安装 |
|---|---|---|
| Obsidian Desktop ≥ 1.7 | vault 主体（需 Bases 支持） | https://obsidian.md/download |
| Claude Code | ETL pipeline 执行者 | `npm i -g @anthropic-ai/claude-code` |
| Python 3.10+ | youtube-to-raw skill | `brew install python@3.12` (macOS) |
| ffmpeg | youtube-to-raw 音频处理 | `brew install ffmpeg` (macOS) |
| yt-dlp | youtube-to-raw 元数据 | `pip install --user yt-dlp` |
| google-genai | Gemini API SDK | `pip install --user google-genai` |
| Google AI Studio API key | youtube-to-raw 转录调用 | https://aistudio.google.com/ (免费层够用) |

## 安装步骤

### 1. Clone repo

```bash
cd ~/Documents
git clone https://github.com/<your-username>/karpathy-obsidian-knowledge-bank.git
cd karpathy-obsidian-knowledge-bank
```

### 2. Symlink skills

```bash
bash scripts/install-skills.sh
```

把 `skills/youtube-to-raw` symlink 到 `~/.claude/skills/youtube-to-raw`，让 Claude Code 自动发现。

### 3. 配置 user-level CLAUDE.md（可选但推荐）

```bash
# 如果你还没有自己的 ~/.claude/CLAUDE.md
cp dotfiles/CLAUDE.md ~/.claude/CLAUDE.md

# 如果已有，手动 merge 你想要的章节（如「持久化知识捕获」）
```

`vault/CLAUDE.md` §1.6 引用了 `~/.claude/CLAUDE.md` 的「持久化知识捕获」章节。如果不配，§1.6 引用会指向不存在的章节，但项目仍可运行（只是对话→wiki 摄入需 inline 处理）。

### 4. 配置 Gemini API key（仅 youtube-to-raw 需要）

```bash
# 加到 ~/.zshrc 或 ~/.bashrc
export GOOGLE_API_KEY="<your-key>"
export KARPATHY_VAULT_ROOT="$HOME/Documents/karpathy-obsidian-knowledge-bank/vault"

# 重新 source
source ~/.zshrc
```

### 5. 验证设置

```bash
bash scripts/verify-setup.sh
```

应该看到 6 项 PASS（如果跳过 youtube-to-raw 则 4 项 PASS + 部分 WARN）。

### 6. 在 Obsidian 中打开 vault

- 启动 Obsidian
- "Open folder as vault" → 选 `~/Documents/karpathy-obsidian-knowledge-bank/vault/`
- 弹出 "Trust author and enable plugins" → Yes
- Settings → Community plugins → 安装推荐插件：
  - **Templater**（模板插件，让 4 个 schema 模板的 `<% tp.date.now() %>` 等占位符工作）
  - **Local Images Plus**（网页剪报抓图本地化）
  - **Obsidian Web Clipper**（浏览器插件，配 default location 到 `01_RAW/`，详见 [[Karpathy知识库框架_Obsidian设置]]）
- Settings → Core plugins → Templates → folder location: `TEMPLATES`

### 7. 第一次 dogfood

启动 Claude Code：

```bash
cd ~/Documents/karpathy-obsidian-knowledge-bank/vault
claude
```

试三件事：

**a. Onboarding**：
> 继续 Karpathy 项目

应该看到按 §7 输出的项目 briefing（Phase / 近期 deliveries / 仍 open 闪念）。

**b. Daily 编译**：
- 在 `00_DAILY/` 用 Daily Notes Template 建今天的 daily（Templater 触发：`Cmd+P` → "Templater: Insert Template" → Daily Notes Template）
- 在 daily 里写 2-3 个项目 fragment
- 让 Claude：`归档今天`
- 应该看到 §1.7 路由提议（对话内 propose-then-confirm）

**c. YouTube 摄入**：
- 丢一个 YouTube URL：`把这个加到知识库 https://...`
- 应该触发 `youtube-to-raw` skill → 转录 → 写入 `01_RAW/youtube/` + 注册到 `01_RAW索引.md`

## 常见问题

| 症状 | 原因 | 修复 |
|---|---|---|
| Bases 视图空白或报错 | Obsidian 版本 < 1.7 | 升级 Obsidian |
| Templater 占位符没替换 | Templater 插件没装 / 路径错 | 装 Templater 并设 template folder |
| `claude` 不读 vault/CLAUDE.md | 不在 vault 目录启动 | `cd vault/ && claude` |
| youtube-to-raw 报 GOOGLE_API_KEY 缺失 | 环境变量没 export | 加到 `~/.zshrc` 后重开 shell |
| `KARPATHY_VAULT_ROOT not set` 报错 | env 没设 + cwd 不在 vault | 设 env var 或 `cd vault/` |
