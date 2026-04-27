---
type: user-guide
project: Karpathy 知识库框架
date: 2026-04-26
tags:
  - SOP
  - vault-onboarding
  - Project-Context/Karpathy知识库框架
---

# Karpathy 知识库框架 · 快速上手 / 失忆 recovery

> **场景**：你一周（或一个月）没碰这个 vault，打开 Obsidian 只记得点开 daily notes。本指南帮你 5 分钟内 re-onboard。

## 1. 你现在在哪

Obsidian vault 路径：`/Users/handingzhang/Documents/Obsidian Knowledge Bank/`

四个核心目录：

| 目录 | 干什么 |
|---|---|
| `00_DAILY/` | 每天 dump 的笔记，文件名 `YYYY-MM-DD.md` |
| `01_RAW/` | 外部摄入素材（网页剪报、YouTube 转录等）|
| `02_WIKI/` | 结构化知识库，分 4 个子目录：`Projects/` / `Events/` / `Thoughts/` / `General/` |
| `TEMPLATES/` | Obsidian 模板 |

## 2. 日常工作流

### 2.1 写 Daily Notes（dump fragments）

打开当天 daily（Obsidian Daily Notes 插件 → ⌘P → "Open today's daily"）。结构：

```markdown
# To Do
- [ ] ...

# Meeting Notes
## Meeting: <project> · <time> · w/ <people>
- ...

# Notes
（自由 dump，提及项目名 / 别名 / 人名能帮 Claude 路由）

# 闪念
（开放问题 / 想法 / 障碍 / 探索）
```

**随时 dump，不用边 dump 边路由**。一天结束（或下次开 session 时）跟 Claude 说 **"归档今天"** 或 **"扫描"**，Claude 会按 [[CLAUDE]] §1.7 把 fragments 路由到：

- 项目相关 events → `02_WIKI/Events/<date>_<project>_<short>.md`
- 项目特定 nuance → 对应 STATUS 文件 Nuances 段
- 跨项目长青知识 → `02_WIKI/General/<topic>.md`
- 闪念 → `02_WIKI/Thoughts/<date>_<topic>.md`

### 2.2 摄入外部内容

**网页**：浏览器 Obsidian Web Clipper 一键剪藏 → 自动落 `01_RAW/`。配置见 [[Karpathy知识库框架_Obsidian设置]]。

**YouTube 视频**：跟 Claude 说视频 URL，触发 `youtube-to-raw` skill → Gemini Flash 转录 + 章节切分自动写入 `01_RAW/youtube/`，索引到 [[01_RAW索引]]。Claude 会问你 trigger conditions（"将来什么场景下会想回来翻这个视频"）。

### 2.3 跟 Claude 协作

每次新 session：

```bash
cd "/Users/handingzhang/Documents/Obsidian Knowledge Bank" && claude
```

详细 best practice 见 [[Claude Code 工作目录与 session 生命周期]]。

进 session 后说 **"继续 Karpathy 知识库框架"**（或其他项目名），Claude 自动按 [[CLAUDE]] §7 onboarding：读 STATUS + 近期 events + open 闪念 + design docs → 给你 1-2 段 briefing → 等你指令。

## 3. Bases 视图（spreadsheet 体验）

| 文件 | 等价 Google Sheet Tab | 用途 |
|---|---|---|
| `02_WIKI/Projects/_PROJECTS.base` | Tab 1（Projects）| 所有项目元数据视图（priority / state / category / POCs）|
| `02_WIKI/Events/_EVENTS.base` | Tab 2（Event Log）| 跨项目事件流；含 "Last 7 Days" / "By Project" / "Blocks Only" 视图 |
| `02_WIKI/General/_RESOURCES.base` | Tab 3（Info & Note & Resource）| 跨项目共享资源 / SOP / tips / experiences |
| `02_WIKI/Thoughts/_THOUGHTS.base` | Tab 4（Question & Block & Exploration & Thoughts）| 闪念视图，按 type / status / project group |

打开 `.base` 文件就能像 spreadsheet 一样 sort / filter。

## 4. 常用触发词（跟 Claude 说什么）

| 你说 | Claude 做什么 |
|---|---|
| "归档今天" / "扫描" / "整理 daily" | §1.7 把 daily fragments 多目的地路由 |
| "继续 X 项目" / "load X 上下文" | §7 项目 onboarding，给 briefing |
| "扫描跨链" / "治理双链" / "找一下相关笔记" | §6 全 vault 跨链 + tag 协同 |
| "把刚才关于 X 加到 wiki" | §1.6 对话→wiki 摄入 |
| 直接给 YouTube URL | `youtube-to-raw` skill 转录 + 索引 |

## 5. 周末 Sheet 同步（可选）

每周从 4 个 `.base` 的 "Last 7 Days" 视图 copy → paste 到外部 Google Sheet 作为云端归档。

- vault 是 source of truth
- Sheet 是单向归档（你可以在 Sheet 上 fine-tune 历史行）
- 主动 edit 应该在 vault 端做

详见 `CLAUDE.md` 的 "周末 Sheet 同步" 章节。

## 6. 失忆 recovery 速查

| 你忘了什么 | 去哪 |
|---|---|
| 当前项目状态 / Phase / blockers | `02_WIKI/Projects/<project>.md` STATUS（或直接 "继续 X 项目"）|
| 项目某 nuance / 设计哲学 | STATUS 的 Nuances 段，或 design docs（如 [[Karpathy知识库框架_RAW摄入哲学]]）|
| 闪念 / 开放问题 | `_THOUGHTS.base` "Open" 视图 |
| 之前看过哪些 RAW 素材 | [[01_RAW索引]] |
| Claude 行为规则 | 项目 `CLAUDE.md` + 用户级 `~/.claude/CLAUDE.md` |
| 历史 vault 改动 | `git log` |
| 某 wiki 页面在哪 | [[MASTER_INDEX]] |

## 7. 紧急自救

**Claude 没按预期工作**：
- session 内运行 `/memory` 看是否两个 CLAUDE.md 都加载了（详见 [[Claude Code memory与上下文检查]]）
- 检查是否 cd 到了 vault（不 cd 项目级规则不生效）

**忘了某 trigger 词怎么写**：
- 看 `CLAUDE.md` 顶部的 "触发词" 表格

**Vault 文件结构混乱了**：
- 所有规则都在 `CLAUDE.md` §1-§7 + `~/.claude/CLAUDE.md`
- 跟 Claude 说"按 §X 规则重新整理 Y"，它会 mechanical 执行

**完全失忆**：
- 打开本指南 → daily notes → 跟 Claude 说"继续 Karpathy 知识库框架"
- §7 onboarding 会带你回归
