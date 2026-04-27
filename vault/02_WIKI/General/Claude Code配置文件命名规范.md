---
date: 2026-04-26
tags:
  - quick fix/claude-code
  - 配置
---

# Claude Code 配置文件命名规范

## 核心要点

Claude Code 的项目级指令文件**必须命名为大写 `CLAUDE.md`**，不能写成 `claude.md`。

- 文件名大小写敏感：小写的 `claude.md` 不会被 Claude Code 识别为指令文件，等同于普通 Markdown 笔记。
- 适用范围：项目根目录、子目录、用户全局目录 (`~/.claude/CLAUDE.md`) 均遵循此命名。

## 来源

- [[2026-04-26]] · Notes 段
