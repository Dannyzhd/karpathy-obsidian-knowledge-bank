---
date: 2026-04-26
tags:
  - SOP/claude-code
  - session-management
---

# Claude Code 工作目录与 session 生命周期最佳实践

> **来源**：Claude 提议，用户 2026-04-26 确认。

## 工作目录：每次开 session 必须 cd 到项目根

```bash
cd "/path/to/project" && claude
```

理由：

1. **Project 级 CLAUDE.md 加载依赖 cwd** —— 不 cd 就只有 user 级 `~/.claude/CLAUDE.md` 生效，项目特定规则不会加载
2. **Auto Memory namespace 按 cwd 编码**：`~/.claude/projects/-<encoded-cwd>/memory/`。cd 不对就读不到本项目跨 session 的 feedback / project memories（详见 [[Claude Code memory与上下文检查]]）
3. **文件 glob / 相对路径** 全部基于 cwd 解析

## Session 生命周期：每"工作块"一个 session

| 模式 | 何时 |
|---|---|
| 1 session = 1-3 小时（一个工作块）| **默认推荐**。坐下做事 → 开 → 做 → 关 |
| 1 session = 1 工作日 | 上下午都做同件事时可接着用 |
| 跨多日 / 跨周长留 | **不推荐** |

### 为什么不跨周长留

1. Claude Code 在 session ~200K tokens 后会自动 context 压缩——长 session 中部细节会丢
2. 跨多日累积大量历史，但真正"current state"在 vault / repo / disk 上；靠对话历史保留是脆弱的
3. 系统重启 / 更新 / 网络抖动会强制断
4. 跨项目混在同一 session 里，context 互相干扰

## 跨 session 持续性靠什么（不是靠长 session）

依赖**三个外部持久层**——session 是临时的，状态在外面：

| 层 | 内容 | 加载时机 |
|---|---|---|
| **Project 级 CLAUDE.md** | 行为规则、schema、触发词 | 每次新 session 自动加载 |
| **Auto Memory** | Claude 自己的跨 session 元学习（feedback / project memories）| 每次新 session 自动加载 |
| **项目 vault / repo / disk 状态** | STATUS 文件、Events、文档、代码本身 | 不自动加载——需 onboarding 协议主动读 |

每次新 session 通过 **项目 onboarding 协议** 从三层快速重建项目上下文。本 vault 的 onboarding 协议见 `CLAUDE.md` §7。
