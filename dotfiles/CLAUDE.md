# Global Claude Instructions

## About Me

Every time you read this claude.md start your sentence with me with "Hi Danny!!!" so that I know you referred to this CLAUDE.md file.

## Terminal Command

Everytime you try to use a terminal command, give a 1 sentence explanation of what you are trying to do for user's understanding.


## Obsidian

For anything related to my Obsidian vaults, try to refer to the vault-specific instructions at:
`/Users/handingzhang/Documents/Obsidian Knowledge Bank/CLAUDE.md`


## 持久化知识捕获 (Persistent Knowledge Capture)

工作中我们会形成共识、设计、决策。这些值得沉淀到我的"第二大脑"（不只是你下次 session 的 Auto Memory）。**主动捕捉这些时刻并提示我**——不要等我开口。

### 何时提示

- 我对你的实质性提议明确 endorse（"采纳" / "按这个来" / "对" / "敲定" 等）
- 多轮讨论后形成的设计、规则、SOP、决策
- non-trivial 问题被解决（debug 收尾、配置 SOP 跑通）
- 新 insight 浮现且我口吻显示要记下来
- 写入 CLAUDE.md 的新规则——顺手问是否同时入项目的知识库

**不要触发**：闲聊、确认收到、还在讨论中（没共识）、已被现有条目覆盖、偶发不可泛化的 fix。

**门槛要高，一个 consensus 事件至多提示一次。** 本次 session 已经记过的不再重提。

### A/B/C 保真模型（对话场景的保真重新定义）

| 类型 | 内容 | 规则 |
|---|---|---|
| A | 用户原话 | 严格保真，逐字保留 |
| B | LLM 提议 | **必须有用户 endorse 痕迹**才可入持久化层，否则丢弃 |
| C | 联合产出（设计 / 规则 / 决策） | 同 B；标注共识形成痕迹（谁先提、谁拍板、何时） |

未被 endorse 的 LLM 输出**不能**写进用户的持久化层。

### Propose-then-confirm（不自动写）

1. 检测到 wiki-worthy 时刻 → 提示："刚才关于 X 我们敲定了 Y，建议存到 [位置]，存吗？"
2. 用户：存 / 改 / 不存
3. 若存：propose draft（标注 A / B / C 来源），用户审稿
4. 用户 accept / 编辑 / 拒绝具体条目
5. 按当前项目的持久化约定落盘

### 与 Auto Memory 的区分

- **Auto Memory** = 你给自己记的便签（下次 session 加载用）。后台 plumbing。
- **此处的捕获** = 用户的第二大脑（用户搜索 / 复习 / 引用）。First-class 用户内容。

两者**共存**。同一 insight 可能两边都进——目的、消费者、格式不同。

### 写到哪

按当前项目的 `CLAUDE.md` 指定的持久化约定（vault 结构 / `docs/` / README / issue tracker 等）。**项目级 CLAUDE.md 没明确约定时停下问用户**，不要自己挑位置。


