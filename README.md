# Obsidian Paper Lineage

将一组论文整理成文献总览、逐篇精读、阅读顺序和带会议/期刊及年份的分组脉络图。默认中文讲解，支持其他领域与语言。

本技能提炼了用户认可的 Plan B 和 1–19 号研究笔记的组织形式。单篇展开问题、承重机制、公式算例、实验出处与适用条件。综合图采用分组 Mermaid，加上论文会议或期刊、年份、决策单位、问题、对照关系和阅读优先级表。

## 安装

将本仓库克隆到 Codex 的 skills 目录。

```bash
git clone https://github.com/qingtong1997/obsidian-paper-lineage.git ~/.codex/skills/obsidian-paper-lineage
```

Windows PowerShell 可将目标目录设为 `$env:USERPROFILE\.codex\skills\obsidian-paper-lineage`。已有目录时先检查已有版本，再更新。启动新的 Codex 会话可重新发现技能。

## 调用

```text
使用 $obsidian-paper-lineage，将这些论文整理到我的 Obsidian。
先给文献总览，逐篇精读公式、实验和局限，
再给阅读顺序与标注会议/期刊、年份的文献脉络图。
直接完善现有笔记，标清我应该先精读哪些。
```

只更新图或阅读顺序时，也可明确指定已有笔记文件。现有研究库的路径和参考论文由使用者提供或从当前会话中查找。

## 验证

```bash
python scripts/check_vault.py /path/to/vault --scope /path/to/vault/research/topic
```

验证本地文件引用、相对附件与 Canvas 路径，输出需要处理的缺失或歧义。它不验证论文结论和 Mermaid 布局。PDF 未获取或公式未核查时，实际产物需要注明状态。

模板位于 assets，精读与关系图规则位于 references。使用标准 Markdown、Obsidian wikilink 和 Mermaid。单篇深度规则已随仓库提供，也可结合可用的 paper-xray 技能使用。


## 发表信息样式

- 会议论文写为 Hybrid LLM · ICLR 2024、HybridFlow · ICML 2026。
- 期刊论文写为 FrugalGPT · TMLR 2024，可另注预印本首发 2023。
- 预印本写为论文简称 · arXiv 2026 v1。已录用但尚无正式出版记录时注明录用状态。

同一份发表信息贯穿总览、单篇正文、阅读顺序与脉络图。正式来源待核时显示待核状态。
