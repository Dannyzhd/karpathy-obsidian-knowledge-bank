---
type: question
projects: [Karpathy 知识库框架]
poc_resource: []
topic_tags: [base视图, frontmatter, 字段对齐]
status: resolved
date_added: 2026-04-26
---

# `_PROJECTS.base` 字段是否漏渲染 STATUS frontmatter

**原文：**
> 为什么项目 property 中有 downstream_customer 等等继承自历史 googlesheet 的 fields，而 base 中没有，是不是忘记加了一些

**关键词：** base 字段、frontmatter 对齐、视图渲染、googlesheet 继承

**已答**：(2026-04-26 partial) 字段差异已查证：

- STATUS schema (CLAUDE.md §3.3) 11 个 frontmatter 字段：`type / project / aliases / priority / state / category / main_poc / downstream_customers / developers / other_stakeholders / created / last_updated`
- `_PROJECTS.base` `properties` 块只声明 6 个：`file.name / priority / state / category / main_poc / last_updated`
- **未在 base 渲染的字段**：`aliases / downstream_customers / developers / other_stakeholders / created`（`project` 与 `file.name` 等价可省）

**是"忘了加"还是"故意不渲染 list 字段保持表格清爽"是设计判断**——list 类字段（downstream_customers / developers / other_stakeholders）在 Bases 表格里展示密度低，可能是有意省略；但 `aliases` 和 `created` 是简单 scalar，人眼浏览时有用（看项目别名 / 看项目老旧度）。是否补全留用户拍板。

**完结**：(2026-04-26) 已补全所有 STATUS schema 字段（`aliases / downstream_customers / developers / other_stakeholders / created`）至 `_PROJECTS.base` `properties` + "All Projects" view order，对齐历史 Google Sheet Tab 1 schema。其他 view（Active / Work Only / Personal Only）保留原 focus 模式不变。

## 来源

- Claude Code 对话 · 2026-04-26 · 主题：项目待办/闪念补充
