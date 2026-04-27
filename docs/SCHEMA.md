# Frontmatter Schema

权威定义：[`vault/CLAUDE.md` §3.3](../vault/CLAUDE.md)。本文件是独立可链接版本。

所有 schema 字段对齐历史 Google Sheet metadata（4 tabs：Projects / Events / Resources / Thoughts），便于跨工具迁移。

## Project STATUS

文件位置：`02_WIKI/Projects/<project>.md`

```yaml
type: project-status
project: <name>             # 项目正名
aliases: []                 # 别名（用于 daily 归档项目识别）
priority: P0 | P1 | P2 | P3
state: On Going | Completed | Paused | Archived
category: work | personal
initiative: ""              # 业务倡议 / 大类（如 "Well Managed Analytic"）
main_poc: <person>          # 单一主要对接人
pocs: []                    # 业务/技术对接人 list
main_stakeholders: []       # 主要利益相关者 / 高管 list
downstream_customers: []
developers: []
other_stakeholders: []
brief_description: ""       # 项目目标简短描述（一句话）
business_value: ""          # 业务价值（一句话）
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
```

Body 见 `vault/TEMPLATES/Project STATUS Template.md`。

## Event

文件位置：`02_WIKI/Events/<YYYY-MM-DD>_<project>_<short>.md`

```yaml
type: event
project: <project name>
event_type: Task | Meeting | Delivery | Log | Block | Debug | Communication
status: ""                  # 可选：done / on_going / cancelled（Task 类常用）
date_added: YYYY-MM-DD HH:MM:SS    # 必须秒级精度
owner: <person>
note_ref: ""                # 可选 wikilink，指向更详细笔记
```

## Thought / Question / Block / Exploration

文件位置：`02_WIKI/Thoughts/<YYYY-MM-DD>_<topic>.md`

```yaml
type: thought | question | block | exploration
projects: []                # 关联项目（可多个；纯元方法可空）
poc_resource: []            # 求助 / 参考人
topic_tags: []
status: open | partial | resolved
date_added: YYYY-MM-DD
source: ""                  # 可选
```

## Shared Resource

文件位置：`02_WIKI/General/<topic>.md`

```yaml
type: info | sop | resource | tip | experience | query | note
projects: []                # 适用于哪些项目（可多）
topic_tags: []
source: <person>            # tribal knowledge attribution
link: ""                    # 可选：相关文档 / 外链
query: ""                   # 可选：相关 SQL / 查询
date_added: YYYY-MM-DD HH:MM:SS
```

## 长青 General Wiki（无 type）

设计哲学、cheat sheet 等不被 Bases 聚合的文件：

```yaml
date: YYYY-MM-DD
tags: []
```

## Bases 视图聚合

| Base | 渲染 type |
|---|---|
| `_PROJECTS.base` | `project-status` |
| `_EVENTS.base` | `event` |
| `_THOUGHTS.base` | `thought / question / block / exploration` |
| `_RESOURCES.base` | `info / sop / resource / tip / experience / query / note` |

每个 Bases 有 "All XX" 总览视图（含全部字段）+ 若干 focus 视图（如 "Last 7 Days" / "Active" / "By Project"）。
