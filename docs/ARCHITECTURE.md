# Architecture

## Overview

Karpathy Obsidian Knowledge Bank 是一个个人知识 ETL pipeline。Obsidian vault 作为知识仓库，Claude Code 作为 **Knowledge Compiler**：扫描三类输入源、按内容路由到结构化的 `02_WIKI/`、维护 4 个 Bases 视图。

## ETL Pipeline

```mermaid
flowchart LR
    A[00_DAILY/<br/>日记 fragments] --> R{保真路由<br/>§1.7}
    B[01_RAW/<br/>外部素材] --> R
    C[Claude 对话<br/>§1.6 endorsed] --> R
    R -->|项目活动 / 进展| E[02_WIKI/Events/]
    R -->|项目 nuance| P[02_WIKI/Projects/]
    R -->|跨项目 / 长青| G[02_WIKI/General/]
    R -->|闪念 / 开放问题| T[02_WIKI/Thoughts/]
    P -. embed .-> EB[(_EVENTS.base)]
    E --> EB
    G --> RB[(_RESOURCES.base)]
    T --> TB[(_THOUGHTS.base)]
    P --> PB[(_PROJECTS.base)]
```

## 三类输入源

| 来源 | 路径 | 进入路径 |
|---|---|---|
| Daily fragments | `00_DAILY/YYYY-MM-DD.md` | 用户主动："归档今天" |
| 外部素材（RAW） | `01_RAW/` (网页 / youtube / pdf) | 摄入工具自动写入 |
| 对话 endorsed 内容 | Claude Code 对话 | 检测 wiki-worthy 时刻 → propose-then-confirm |

下游处理统一：所有 fragment 都走 §1.7 路由 + §3 保真 + §4 防覆盖 + §6 跨链。

## 关键设计原则

- **保真原则**：Claude 不替用户咀嚼参考文档；用户原话原封不动
- **A/B/C 三类内容**：A 用户原话严格保真；B Claude 提议须用户 endorse 才入持久化；C 联合产出标注共识形成痕迹
- **propose-then-confirm**：模糊判断停下来问用户；高置信 best-judgment 直接做后报告
- **防覆盖**：向 wiki 写入时永远 append 不 overwrite
- **闪念 close-the-loop**：扫描时检测到实质性回答某 open 闪念 → 更新其 status

## 详细规则

完整 ETL 规则见 [`vault/CLAUDE.md`](../vault/CLAUDE.md)：

| 章节 | 主题 |
|---|---|
| §1 | Daily 三段式 + 保真原则 |
| §1.5 | RAW A/B 分类（参考型 vs 学习型） |
| §1.6 | 对话上下文摄入 wiki |
| §1.7 | Daily 项目级路由（多目的地） |
| §2 | 路由判断（Project vs General） |
| §3 | 加载 + schema（§3.3） |
| §4 | 防覆盖（merge never overwrite） |
| §5 | 零散知识聚合（cheat sheet） |
| §6 | 跨链关系维护 + 闪念 close-the-loop |
| §7 | 项目 onboarding 序列 |
