---
date: 2026-04-26
tags:
  - Project-Context/Karpathy知识库框架
---

# 给01_RAW的知识来源：
# 场景1:抓取静态文字+图片类网页

# Karpathy 知识库框架 · Obsidian 设置

收录搭建 Obsidian + Karpathy 知识管理 MVP1 过程中，与本知识库结构（`00_DAILY/` / `01_RAW/` / `02_WIKI/` 等）相关的 Obsidian 配置决策。

## 配置 Obsidian 原生附件路径（防止图片污染 RAW 目录）

给 `01_RAW` 的规划，场景 1：使用 Obsidian 插件从网上抓取网页内容生成 `.md`，其中图片用插件抓取。

如果抓下来的几百张图片直接散落在 `01_RAW` 根目录，会极其凌乱。

操作步骤：

1. 在 Obsidian 中创建一个文件夹，命名为 `99_Attachments`（或你习惯的命名）。
2. 打开 Obsidian Settings (设置) → `Files and links` (文件与链接) → `Default location for new attachments` (新附件默认位置)。
3. 选择 `In the folder specified below`，然后选中刚建的 `99_Attachments`。

**Tags：** `#SOP/attachments`

## 配置 Obsidian Web Clipper（浏览器插件）

这是你的"数据挖掘机"。

操作步骤：

1. 在 Chrome 或 Edge 商店搜索并安装官方的 `Obsidian Web Clipper`。
2. 右键点击浏览器右上角的 Clipper 插件图标，选择"选项 (Options)"。
3. 找到 `Default` 模板设置区。
4. **关键修改**：将 `Note location`（默认是 `clippings`）强制修改为 `01_RAW`。
5. （可选）如果希望抓取时自动打上待处理标签，在模板配置里加一行 `tags: [raw-dump]`。

**Tags：** `#SOP/web-clipper`

## 配置 Local Images Plus（社区插件）

这是你的"本地化防断链神器"。Web Clipper 默认只抓网络图片链接，一旦原网页失效或在离线环境下，图片就全挂了，AI 也无法通过视觉模型理解图表。

操作步骤：

1. 打开 Obsidian Settings → `Community plugins` → `Browse`。
2. 搜索 `Local Images Plus`，点击 Install 并 Enable。
3. 进入该插件的选项页面。
4. 确保勾选 `Download images automatically`（自动下载图片）——它会自动把网页引用的外部图片下载到刚才设置的 `99_Attachments` 文件夹中，并将 Markdown 里的网络链接替换为本地 `![[图片名.png]]` 的双链格式。

**Tags：** `#SOP/local-images`

## 相关笔记

- [[Karpathy知识库框架]]（项目 STATUS）
- [[Karpathy知识库框架_RAW摄入哲学]]（关系：理论 ↔ 实践）

## 来源

- [[2026-04-26]] · Notes 段
