---
type: project-status
project: Karpathy 知识库框架
aliases: [Karpathy 框架]
priority: P1
state: On Going
category: personal
initiative: ""
main_poc: Danny
pocs: [Danny]
main_stakeholders: []
downstream_customers: [Danny]
developers: [Danny, Claude Code]
other_stakeholders: []
brief_description: ""
business_value: ""
created: 2026-04-26
last_updated: 2026-04-26
---

# Karpathy 知识库框架

## State Snapshot

- **Phase**: MVP1 搭建中——摄入侧（场景 1 网页 / 场景 2 视频 / 对话）已建好；retrieval 侧未启动；项目 STATUS 子系统刚起步。

- **Goals**:
  - 把 Obsidian + Karpathy 知识管理框架搭成 Danny 日常可用的 MVP1
  - 自动 ETL：daily / RAW / Claude 对话 → wiki（按内容路由到 Project / General）
  - 长期：Danny 的 second brain

- **Open Decisions / Blockers**:
  - **Cadence ritual 未设计** — 没有时间驱动的健康检查（Q4 仍 open）
  - **Retrieval / interaction 模型缺位** — Q1 仅通过 Scenario 2 部分覆盖；Scenario 1（topic synthesis）未做
  - **CLAUDE.md 体积治理** — 已 200+ 行（Q7 仍 open）
  - **`[✅已编译]` ↔ wiki 双向 trace** — Q5 设计未实施
  - **Project 子目录结构待决** — 现 1 个项目零迁移成本，越晚改成本越高（见 [[2026-04-26_project子目录结构]]）

- **Open Questions** (项目级闪念):
  - 见 [[知识库交互与revisit机制]]（归档索引，9 条已迁移到 `02_WIKI/Thoughts/`：4 条 `open` / 2 条 `partial` / 3 条 `resolved`）
  - 新闪念去 [[_THOUGHTS]] 视图筛 `projects: Karpathy 知识库框架`

- **Project-specific Nuances**:
  - **保真原则**：LLM 不替用户咀嚼参考文档；用户原话严格保留。详见 [[Karpathy知识库框架_RAW摄入哲学]]
  - **A/B/C 三类保真模型** 适用于对话→wiki 摄入：A 原话 / B Claude 提议 / C 联合产出（详见用户级 `~/.claude/CLAUDE.md` "持久化知识捕获"）
  - **高置信 best judgment** 直接做，**模糊 propose-then-confirm**（§2.3 / §6.2 / §6.3）
  - **命名约定**：`<project>.md` 是 STATUS（frontmatter `type: project-status`）；`<project>_<topic>.md` 是 design doc / SOP
  - **旧 vault** `Obsidian Vault/` 仍在磁盘但已停用，用户级 CLAUDE.md 引用已迁到本 vault

- **相关共享知识**:
  - 暂无（本项目主要是元方法 framework，将来 domain 知识进入后会涌现）

- **关键人 & 联系**:
  - Main POC: Danny (self)
  - Designer / Implementer: Danny + Claude Code

## Event Log

> 自动渲染本项目所有事件（按 date_added 排序）。事件文件存于 `02_WIKI/Events/`。

![[_EVENTS.base#Karpathy 知识库框架]]

## 相关笔记

- [[Karpathy知识库框架_快速上手]]（关系：用户操作指南 / 失忆 recovery）
- [[Karpathy知识库框架_Obsidian设置]]（关系：实践 / 场景 1 配置）
- [[Karpathy知识库框架_RAW摄入哲学]]（关系：设计哲学 / 理论）
- [[01_RAW索引]]（关系：摄入索引）
- [[知识库交互与revisit机制]]（关系：项目衍生的开放问题集）

## 来源

- Claude Code 对话 · 2026-04-26 · 主题：Karpathy 知识库框架 MVP1 设计与搭建
