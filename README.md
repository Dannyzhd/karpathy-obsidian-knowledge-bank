# Karpathy Obsidian Knowledge Bank

> Obsidian + Claude Code 个人知识 ETL pipeline。Daily 笔记 / RAW 素材 / 对话 → 自动结构化路由进 wiki，强 schema、强保真、强 propose-then-confirm 协作。

## What is this

一个把 Obsidian vault 改造成 **自动化编译器（Knowledge Compiler）目标库** 的工程。Claude Code 作为 compiler，扫描三类输入源（每日 fragment / 外部素材 / 对话 endorsed 共识），按内容路由到 4 类目的地（Projects STATUS / Events / Thoughts / General），同时维护 4 个 Bases 视图作为人眼浏览入口。

灵感来自 Andrej Karpathy 的个人知识管理哲学——保真存原始信息，结构化触发记忆，避免 LLM 替用户咀嚼造成「假装懂了」。

详细架构见 [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)。

## Why

解决三个常见痛点：

1. **碎片堆在 daily 找不到**：fragment 没有结构归档，retrieval 几乎不可能
2. **LLM 帮你"总结"反而丢信息**：A/B/C 三类内容保真区分（用户原话 / Claude 提议须 endorse / 联合产出）
3. **项目切换 onboarding 成本高**：每次切回某项目，得手动翻历史；本框架的 §7 onboarding 序列让 Claude 自动 brief（State Snapshot + 近期 events + 仍 open 闪念）

## Requirements

| 依赖 | 用途 | 必需 |
|---|---|---|
| Obsidian Desktop ≥ 1.7 | vault 主体（需 Bases 支持） | ✅ |
| Claude Code | ETL pipeline 执行 | ✅ |
| Python 3.10+ | youtube-to-raw skill | optional |
| ffmpeg + yt-dlp + google-genai | youtube-to-raw skill | optional |
| Google AI Studio API key | youtube-to-raw 转录 | optional |

## Install

```bash
git clone https://github.com/<your-username>/karpathy-obsidian-knowledge-bank.git ~/Documents/MyKnowledgeBank
cd ~/Documents/MyKnowledgeBank
bash scripts/install-skills.sh         # symlink skills → ~/.claude/skills/
cp dotfiles/CLAUDE.md ~/.claude/CLAUDE.md   # 如已有则手动 merge
bash scripts/verify-setup.sh           # 检查 6 项依赖
```

## Setup

```bash
# 加到 ~/.zshrc 或 ~/.bashrc
export GOOGLE_API_KEY="<your-gemini-key>"     # 仅 youtube-to-raw 需
export KARPATHY_VAULT_ROOT="$HOME/Documents/MyKnowledgeBank/vault"
```

Obsidian 端：

1. "Open folder as vault" → 选 `MyKnowledgeBank/vault/`
2. Trust author + 装推荐插件：Templater / Local Images Plus / Obsidian Web Clipper
3. Settings → Templates → folder location: `TEMPLATES`

详见 [`docs/ONBOARDING.md`](docs/ONBOARDING.md)。

## First Run

```bash
cd ~/Documents/MyKnowledgeBank/vault
claude
```

试三件事：

```
> 继续 Karpathy 项目          # 触发 §7 onboarding，输出项目 briefing
> 归档今天                    # 走 §1.7 路由，把今天 daily 编译进 wiki
> 把这个加到知识库 https://www.youtube.com/watch?v=...   # 触发 youtube-to-raw skill
```

## Usage Examples

### Daily 编译

`00_DAILY/2026-04-26.md`：
```markdown
# To Do
- [ ] ...

# Notes
## Meeting: <project-name> · 8am · w/ <stakeholder>
- 讨论了 X，决定 Y...

# 闪念
- 是不是该把 Z 抽成共享 wiki？
```

`> 归档今天` → Claude 按 §1.7 propose 路由：
- Meeting 段 → `02_WIKI/Events/2026-04-26_<project>_meeting.md`
- 闪念 → `02_WIKI/Thoughts/2026-04-26_z共享.md`
- daily fragment 末加 `[✅已编译]`

### Project Onboarding

`> 继续 <project>` → Claude 读 STATUS + 最近 5 events + open thoughts → 输出 briefing：
```
当前 Phase: <一句话>
近期 deliveries: ...
仍 open: <top blockers>
关键 nuances: ...
要从哪入手？
```

## Customization

- 改 Bases 视图、扩 frontmatter 字段、写新 helper skill → [`docs/CUSTOMIZATION.md`](docs/CUSTOMIZATION.md)
- 完整 schema 参考 → [`docs/SCHEMA.md`](docs/SCHEMA.md)

## Troubleshooting

| 症状 | 修复 |
|---|---|
| Bases 视图空白 | Obsidian 升级到 ≥ 1.7 |
| Templater 占位符没替换 | 装 Templater 插件，设 template folder 为 `TEMPLATES` |
| Claude 不读 vault/CLAUDE.md | 在 vault 目录启动 `claude` |
| youtube-to-raw 报 GOOGLE_API_KEY 缺失 | 加到 `~/.zshrc` 后重开 shell |
| `KARPATHY_VAULT_ROOT not set` | 设环境变量或在 vault 里启动 |

完整 troubleshooting 见 [`docs/ONBOARDING.md`](docs/ONBOARDING.md#常见问题)。

## License

- **代码**（`scripts/`、`skills/*/transcribe.py` 等）：[MIT](LICENSE)
- **文档与模板**（`vault/CLAUDE.md`、`docs/`、`vault/TEMPLATES/`、wiki 笔记）：[CC-BY-SA 4.0](LICENSE-DOCS)

## Contributing

PR 欢迎，特别是：

- Schema 字段扩展（保持向后兼容）
- 新 helper skills（参考 `youtube-to-raw` 模板）
- ETL 规则改进（vault/CLAUDE.md §1–§6）
- 跨平台（Linux / Windows）支持

Issue 优先标签：`good-first-issue` / `schema-design` / `new-skill` / `docs`。

## Acknowledgments

灵感来自 Andrej Karpathy 关于个人知识管理与第二大脑的哲学。
