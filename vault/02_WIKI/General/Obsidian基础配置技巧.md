---
date: 2026-04-26
tags:
  - obsidian
  - 配置
  - 工具
---

# Obsidian 基础配置技巧

收录日常使用 Obsidian 时积累的配置类小技巧。

## 1. 阅读模式与源码模式同时关闭

Obsidian 默认的两种编辑视图（Reading Mode / Source Mode）并不是必须二选一的。

- 在 Settings 中把两个选项都勾掉，笔记会以 Reading Mode 的渲染样式显示，但**仍然可编辑**。
- 适合既想看到 Markdown 渲染效果（标题、加粗、列表样式），又不想切换视图就能直接修改的场景。
- 实际效果接近 "Live Preview"，但比传统 Source Mode 更接近最终呈现。

**Tags：** `#SOP/view-mode`

## 2. 设置 Daily Notes 模板

希望每天的 Daily Note 自动套用统一的结构（如 To Do / Notes / 闪念 三段式）时，可以使用 Daily Notes 核心插件的模板功能。

操作路径：

1. 在 vault 中创建一个 template note，建议放在专门的 `Templates/` 文件夹下，便于管理。
2. 进入 `Settings` → `Core plugins` → `Daily notes`。
3. 在 `Template file location` 字段中指定上一步创建的 template 文件路径。
4. 之后每次新建 Daily Note 都会自动以该模板为初始内容。

### 关键点

- 模板路径必须指向具体的 `.md` 文件，而不是文件夹。
- 模板内可使用 `{{date}}`、`{{time}}` 等占位符，会在生成时被自动替换。
- 配合 Templater 插件可以实现更复杂的逻辑（条件分支、动态 frontmatter 等）。

**Tags：** `#SOP/daily-notes-template`

## 来源

- [[2026-04-26]] · Notes 段
