# Customization Guide

如何根据自己的 workflow 改 Bases 视图、扩 frontmatter schema、写新 helper skill。

## 1. 改 Bases 视图

每个 `_*.base` 文件用 YAML 定义 properties + views。改某 view 直接编辑文件。

### 加一个 "Active P0/P1" 视图（_PROJECTS.base 例子）

```yaml
views:
  - type: table
    name: Active P0/P1
    filters:
      and:
        - state == "On Going"
        - or:
            - priority == "P0"
            - priority == "P1"
    groupBy:
      property: priority
      direction: ASC
    order:
      - file.name
      - main_poc
      - last_updated
```

### 把 "Sample Project View" 改为你的真实项目（_EVENTS.base）

```yaml
  - type: table
    name: Sample Project View    # ← 改这个名字为你的项目
    filters:
      and:
        - project == "Karpathy 知识库框架"   # ← 改这个 filter 为你的项目名
    order:
      - date_added
      - event_type
      - file.name
      - owner
```

或在 STATUS 文件里嵌入 `_EVENTS.base#<your-project-view>` 实现 "Event Log" 段自动渲染。

### Bases 函数 reference

见 `~/.claude/skills/obsidian-bases/references/FUNCTIONS_REFERENCE.md`（如已 install obsidian-bases skill）或 [Obsidian 官方文档](https://help.obsidian.md/bases)。

## 2. 扩 Frontmatter Schema

### 加新字段

例：给 Project STATUS 加 `repo_url` 字段。

1. 改 [`vault/CLAUDE.md`](../vault/CLAUDE.md) §3.3 Project STATUS schema 块加 `repo_url: ""`
2. 改 `vault/TEMPLATES/Project STATUS Template.md` frontmatter 加同字段
3. 改 `vault/02_WIKI/Projects/_PROJECTS.base`：
   ```yaml
   properties:
     ...
     repo_url:
       displayName: Repo
   ```
4. （可选）加进 "All Projects" view 的 `order:` list

### 加新 type 值

例：给 Thought 加 `decision` type（已确定的决策记录）。

1. 改 `vault/CLAUDE.md` §3.3 type enum 行
2. `_THOUGHTS.base` filters 加 `or - type == "decision"`

## 3. 写新 Helper Skill

参考 `skills/youtube-to-raw/` 作为模板。

### Skill 最小结构

```
skills/<skill-name>/
├── SKILL.md          # 必需
├── transcribe.py     # 可选 helper script
└── references/       # 可选参考文档
    └── *.md
```

### SKILL.md 必备 frontmatter

```yaml
---
name: my-skill-name
description: 一句话精确说明何时用此 skill。Use when ... / TRIGGER when ... / SKIP when ...
---
```

`description` 决定 Claude 何时自动触发——写得越精确，触发越准。参考 youtube-to-raw 的 description。

### 调外部 API 的 best practices

- 用环境变量传 API key（**绝不**硬编码）
- vault 路径走 `KARPATHY_VAULT_ROOT` env var 或 cwd ascent（见 `transcribe.py` `find_vault_root()`）
- 出错明确 `die("...修复方法: pip install ...")`
- 输出 JSON 给 Claude 消费（Claude 负责 orchestration + 用户协商）

### 安装

新 skill 加到 `skills/` 后跑：

```bash
bash scripts/install-skills.sh
```

会 symlink 进 `~/.claude/skills/<skill-name>`，Claude Code 重启后自动加载。

## 4. 加新输入源（场景 3+）

CLAUDE.md 现支持三类输入源（daily / RAW / 对话）。要加场景 3（如 GitHub repo 摄入）：

1. 写一个 `repo-to-raw` skill 处理摄入（`skills/repo-to-raw/`）
2. 在 `vault/CLAUDE.md` §1.5 加分类规则（参考 RAW 类别 A/B 模式）
3. 在 `01_RAW/` 加子目录 `01_RAW/repo/`
4. 在 `_RESOURCES.base` 或 `01_RAW索引.md` 加注册逻辑

参考 thought file `2026-04-26_场景3-github-repo摄入.md` 中的 open exploration。
