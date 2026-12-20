# cloudwallker

I build practical tools for developers and researchers: local workflows, inspectable results, and reusable source.

English · [中文](README_ZH.md)

**[Browse all 65 projects](PROJECTS.md)** · [Bilingual index](projects.json)

Download this repository and run `python projects.py PostgreSQL read-only --language Python` with Python 3.9+ for offline search. Combine English and Chinese keywords, use `--zh` for Chinese summaries or `--json` for bilingual records.

[Find a tool](#find-a-tool) · [Literature by topic](#literature-by-topic) · [Research & writing](#research--writing) · [Backend and systems labs](#backend-and-systems-labs)

## Find a tool

| Task | Open project |
| --- | --- |
| Review branch interactions | [branch-compare](https://github.com/cloudwallker/branch-compare#readme) |
| Diagnose Actions caches | [cachescope](https://github.com/cloudwallker/cachescope#readme) |
| Check receipts after a retry | [repoproof](https://github.com/cloudwallker/repoproof#readme) |
| Rehearse a SQLite rollback | [migreplay](https://github.com/cloudwallker/migreplay#readme) |
| Check ZIP filenames | [archive-preflight](https://github.com/cloudwallker/archive-preflight#readme) |
| Inspect SVG readability | [figure-preflight](https://github.com/cloudwallker/figure-preflight#readme) |
| Trace formula units | [unit-trace](https://github.com/cloudwallker/unit-trace#readme) |
| Compare weighted choices | [tilttrace](https://github.com/cloudwallker/tilttrace#readme) |

## Literature by topic

Browse the reading notes or open a machine-readable index. Use `--title` to narrow each catalog by keyword before exporting BibTeX or RIS. Use `--chapter 01 --output reading.md` to create a reading checklist. Counts checked on 20 December 2026.

| Topic | Entries | Index |
| --- | ---: | --- |
| [LLMs and agents](https://github.com/cloudwallker/llm-agents-survey#readme) | 135 | [JSON](https://github.com/cloudwallker/llm-agents-survey/blob/main/bibliography.json) |
| [Recommendation, search and personalization](https://github.com/cloudwallker/recommendation-search-personalization-survey#readme) | 96 | [JSON](https://github.com/cloudwallker/recommendation-search-personalization-survey/blob/main/bibliography.json) |
| [Vision, graphics and 3D](https://github.com/cloudwallker/vision-graphics-3d-survey#readme) | 109 | [JSON](https://github.com/cloudwallker/vision-graphics-3d-survey/blob/main/bibliography.json) |
| [Trustworthy machine learning](https://github.com/cloudwallker/trustworthy-ml-survey#readme) | 102 | [JSON](https://github.com/cloudwallker/trustworthy-ml-survey/blob/main/bibliography.json) |
| [Security and privacy](https://github.com/cloudwallker/security-privacy-survey#readme) | 71 | [JSON](https://github.com/cloudwallker/security-privacy-survey/blob/main/bibliography.json) |
| [Edge computing, networks and digital twins](https://github.com/cloudwallker/edge-computing-networks-digital-twins-survey#readme) | 72 | [JSON](https://github.com/cloudwallker/edge-computing-networks-digital-twins-survey/blob/main/bibliography.json) |
| [Algorithms, optimization and control](https://github.com/cloudwallker/algorithms-optimization-control-survey#readme) | 142 | [JSON](https://github.com/cloudwallker/algorithms-optimization-control-survey/blob/main/bibliography.json) |
| [Biomedical AI](https://github.com/cloudwallker/biomedical-ai-survey#readme) | 37 | [JSON](https://github.com/cloudwallker/biomedical-ai-survey/blob/main/bibliography.json) |

## Start here

Project entry points, organized by the task you want to do. Each repository has examples and instructions for getting started.

### Developer tools

- **[meaning-lock](https://github.com/cloudwallker/meaning-lock)** — Review changes to numbers, dates, qualifiers, links, and code before accepting a rewrite. Checks run locally in your browser; install from source.
- **[release-compare](https://github.com/cloudwallker/release-compare)** — Turn before-and-after screenshots into comparison GIFs for READMEs and release notes. Preview and export in your browser.
- **[CallTrace](https://github.com/cloudwallker/CallTrace)** — Follow function calls through static analysis and generate Mermaid sequence diagrams with source locations, control flow, and unresolved targets.
- **[toolpayload](https://github.com/cloudwallker/toolpayload)** — Find the fields that make saved MCP results large, compare a baseline, and enforce size budgets in CI. Includes an offline HTML report.

Also: [pgscope-mcp](https://github.com/cloudwallker/pgscope-mcp) for read-only PostgreSQL inspection · [packlens](https://github.com/cloudwallker/packlens) for explaining npm package contents and testing virtual rule changes.

Agent workflow skills: [project-skill-builder-skill](https://github.com/cloudwallker/project-skill-builder-skill) for project-specific skills · [Reuse-Scout-skill](https://github.com/cloudwallker/Reuse-Scout-skill) for engineering research · [github-publish-skill](https://github.com/cloudwallker/github-publish-skill) for checked, bilingual project publishing.

### Research & writing

- **[paper-figure-workflow-skill](https://github.com/cloudwallker/paper-figure-workflow-skill)** — Plan and produce a paper's main and supplementary figures, keep evidence and captions connected, and deliver sources that can be rebuilt for revisions.
- **[resume-workbench-skill](https://github.com/cloudwallker/resume-workbench-skill)** — Shape confirmed experience for a target role and create an editable Word resume with its PDF export. Continue from your latest Word file.

Also: [TableProof](https://github.com/cloudwallker/TableProof) for checking Excel-to-Markdown fidelity against source cells.

[term-history-skill](https://github.com/cloudwallker/term-history-skill) traces verifiable term origins, spread, and trends.

### Learning & everyday life

- **[codex-student-tutor-skill](https://github.com/cloudwallker/codex-student-tutor-skill)** — Textbook-based tutoring skills for primary, junior, and senior school learning.
- **[video-recipe-extractor-skill](https://github.com/cloudwallker/video-recipe-extractor-skill)** — Turn a cooking video into a recipe image with a real video frame and written steps, preserving the quantities given in the source.

## Try a project

Open its README, try the included example, then use your own input locally. For a question or reproducible problem, open an issue in that repository with a small example you can share publicly.

## Backend and systems labs

- [Compute Window](https://github.com/cloudwallker/compute-window) — Plan a GPU reservation around team quotas and maintenance.
- [PGScope MCP](https://github.com/cloudwallker/pgscope-mcp) — Inspect a PostgreSQL query plan through read-only tools.
- [QueuePilot](https://github.com/cloudwallker/queuepilot) — Observe retries and recovery in a local job queue.
- [DOMScope](https://github.com/cloudwallker/domscope) — Audit cross-split overlap and label conflicts in an HTML dataset.
- [EdgePulse C](https://github.com/cloudwallker/edgepulse-c) — Reproduce telemetry delivery and fault handling without a device.
