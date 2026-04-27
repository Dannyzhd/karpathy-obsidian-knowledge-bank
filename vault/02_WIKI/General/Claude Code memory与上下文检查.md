---
date: 2026-04-26
tags:
  - SOP/claude-code
---

# Claude Code Memory 与上下文检查

Claude 运行 `/memory` 可以列出当前加载的 context。

- **User memory（用户级记忆）**：明确指向 `~/.claude/CLAUDE.md`
- **Project memory（项目级记忆）**：指向 `./CLAUDE.md`

只要文件在这个列表中显示出来，就代表大模型在和你对话的最开始，就已经把这些文件里的规则作为上下文记在脑子里了。

这种检查方式既直观，又避免了让它每次强制打招呼所带来的 Token 浪费，是非常标准的最佳实践！

## 补充更新 (2026-04-26)

输入 `/memory` 命令，不仅能看到生效的 `CLAUDE.md`，还能看到 Auto Memory 是否开启，并可以直接点击打开自动记忆文件夹进行查看或修改。

**Tags：** `#auto-memory`

## 相关笔记

- [[Claude Code 工作目录与 session 生命周期]]（关系：同 Claude Code 持续性主题；Auto Memory 是其中一层）

## 来源

- [[2026-04-26]] · Notes 段
