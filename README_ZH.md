# cloudwallker

为开发者与研究者制作实用工具：本地使用，结果可检查，源码可复用。

[English](README.md) · 中文

**[浏览全部 65 个项目](PROJECTS_ZH.md)** · [双语索引](projects.json)

下载本仓库后，可用 Python 3.9 或更高版本离线检索。输入 `python projects.py PostgreSQL 只读 --language Python --zh`，即可找到使用 Python 的 PostgreSQL 只读工具。可将中英文关键词组合使用，`--json` 输出完整双语记录。

[按任务找工具](#按任务找工具) · [按主题查文献](#按主题查文献) · [科研与写作](#科研与写作) · [后端与系统实验](#后端与系统实验)

## 按任务找工具

| 想做的事 | 直达项目 |
| --- | --- |
| 定位分支组合冲突 | [branch-compare](https://github.com/cloudwallker/branch-compare#readme) |
| 分析自动构建中的缓存问题 | [cachescope](https://github.com/cloudwallker/cachescope#readme) |
| 复核重试后的检查收据 | [repoproof](https://github.com/cloudwallker/repoproof#readme) |
| 预演 SQLite 回滚 | [migreplay](https://github.com/cloudwallker/migreplay#readme) |
| 检查压缩包文件名 | [archive-preflight](https://github.com/cloudwallker/archive-preflight#readme) |
| 检查论文图件字号与线宽 | [figure-preflight](https://github.com/cloudwallker/figure-preflight#readme) |
| 核对公式量纲 | [unit-trace](https://github.com/cloudwallker/unit-trace#readme) |
| 比较加权决策 | [tilttrace](https://github.com/cloudwallker/tilttrace#readme) |

## 按主题查文献

按方向浏览阅读笔记，或直接查看结构化索引。每个目录均可用 `--title` 按标题关键词筛选后导出 BibTeX 和 RIS。还可用 `--chapter 01 --output reading.md` 生成阅读清单。条目数已于 2026 年 12 月 20 日核对。

| 方向 | 条目 | 索引 |
| --- | ---: | --- |
| [大语言模型与智能体](https://github.com/cloudwallker/llm-agents-survey/blob/main/README_ZH.md) | 135 | [JSON](https://github.com/cloudwallker/llm-agents-survey/blob/main/bibliography.json) |
| [推荐、搜索与个性化](https://github.com/cloudwallker/recommendation-search-personalization-survey/blob/main/README_ZH.md) | 96 | [JSON](https://github.com/cloudwallker/recommendation-search-personalization-survey/blob/main/bibliography.json) |
| [视觉、图形学与三维](https://github.com/cloudwallker/vision-graphics-3d-survey/blob/main/README_ZH.md) | 109 | [JSON](https://github.com/cloudwallker/vision-graphics-3d-survey/blob/main/bibliography.json) |
| [可信机器学习](https://github.com/cloudwallker/trustworthy-ml-survey/blob/main/README_ZH.md) | 102 | [JSON](https://github.com/cloudwallker/trustworthy-ml-survey/blob/main/bibliography.json) |
| [安全与隐私](https://github.com/cloudwallker/security-privacy-survey/blob/main/README_ZH.md) | 71 | [JSON](https://github.com/cloudwallker/security-privacy-survey/blob/main/bibliography.json) |
| [边缘计算、网络与数字孪生](https://github.com/cloudwallker/edge-computing-networks-digital-twins-survey/blob/main/README_ZH.md) | 72 | [JSON](https://github.com/cloudwallker/edge-computing-networks-digital-twins-survey/blob/main/bibliography.json) |
| [算法、优化与控制](https://github.com/cloudwallker/algorithms-optimization-control-survey/blob/main/README_ZH.md) | 142 | [JSON](https://github.com/cloudwallker/algorithms-optimization-control-survey/blob/main/bibliography.json) |
| [生物医学人工智能](https://github.com/cloudwallker/biomedical-ai-survey/blob/main/README_ZH.md) | 37 | [JSON](https://github.com/cloudwallker/biomedical-ai-survey/blob/main/bibliography.json) |

## 从这里开始

下面是按用途整理的项目入口。各仓库都提供示例和上手说明。

### 开发工具

- **[meaning-lock](https://github.com/cloudwallker/meaning-lock)** — 接受改写前，逐项复核数字、日期、限定词、链接与代码的变化。检查在浏览器本地运行，从源码安装。
- **[release-compare](https://github.com/cloudwallker/release-compare)** — 将前后截图制作成对比 GIF，用于 README 或发布说明。在浏览器中预览和导出。
- **[CallTrace](https://github.com/cloudwallker/CallTrace)** — 静态分析函数调用，生成带源码位置、控制流与未解析目标的 Mermaid 时序图。
- **[toolpayload](https://github.com/cloudwallker/toolpayload)** — 找出让已保存 MCP 结果变大的字段，对比基线，在 CI 中检查大小预算。提供离线 HTML 报告。

更多：[pgscope-mcp](https://github.com/cloudwallker/pgscope-mcp)，只读检查 PostgreSQL · [packlens](https://github.com/cloudwallker/packlens)，解释 npm 入包原因并试改虚拟规则。

Agent 工作流技能：[project-skill-builder-skill](https://github.com/cloudwallker/project-skill-builder-skill)，生成项目专用技能 · [Reuse-Scout-skill](https://github.com/cloudwallker/Reuse-Scout-skill)，开展工程研究 · [github-publish-skill](https://github.com/cloudwallker/github-publish-skill)，检查并发布配有双语说明的项目。

### 科研与写作

- **[paper-figure-workflow-skill](https://github.com/cloudwallker/paper-figure-workflow-skill)** — 规划并制作整篇论文的主图与补充图，关联证据和图注，交付可重建的源文件以便返修。
- **[resume-workbench-skill](https://github.com/cloudwallker/resume-workbench-skill)** — 根据目标岗位整理已确认的经历，制作可编辑 Word 简历及其导出的 PDF，也可从最新 Word 继续修改。

更多：[TableProof](https://github.com/cloudwallker/TableProof)，对照原始单元格检查 Excel 转 Markdown 的保真情况。

[term-history-skill](https://github.com/cloudwallker/term-history-skill) 用可核验的证据调查词条出处、传播与趋势。

### 学习与生活

- **[codex-student-tutor-skill](https://github.com/cloudwallker/codex-student-tutor-skill)** — 基于教材开展小学、初中与高中学习辅导的 Skill。
- **[video-recipe-extractor-skill](https://github.com/cloudwallker/video-recipe-extractor-skill)** — 从做菜视频整理菜谱长图，配一张真实视频画面和文字步骤，沿用来源中的用量。

## 试用一个项目

打开仓库 README，先运行随附示例，再在本地使用自己的材料。提问或报告可复现的问题时，可在对应仓库发起 issue，并附上适合公开的小例子。

## 后端与系统实验

- [Compute Window](https://github.com/cloudwallker/compute-window) — 按团队配额与维护窗口安排 GPU 预约。
- [PGScope MCP](https://github.com/cloudwallker/pgscope-mcp) — 用只读工具查看 PostgreSQL 查询计划。
- [QueuePilot](https://github.com/cloudwallker/queuepilot) — 观察本地任务队列重试和恢复。
- [DOMScope](https://github.com/cloudwallker/domscope) — 检查 HTML 数据集的跨划分重合与标签冲突。
- [EdgePulse C](https://github.com/cloudwallker/edgepulse-c) — 在没有开发板的情况下复现遥测交付和故障处理。
