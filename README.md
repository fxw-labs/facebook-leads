# facebook-leads

> Industrial abrasive product lead generation skill for Facebook | 工业磨料磨具 Facebook 线索挖掘技能

[![GitHub](https://img.shields.io/github/license/fxw-labs/facebook-leads)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://claude.ai/code)

A hybrid Facebook lead generation skill for industrial abrasive products (cutting discs, flap discs, grinding discs). Surfaces buyer, distributor, and competitor signals from Facebook public content via search engine, with a manual paste mode for private content.

工业磨料磨具产品的混合型 Facebook 线索挖掘技能。通过搜索引擎抓取 Facebook 公开内容中的买家、分销商和竞品信号，并支持贴入私密内容手动解析。

---

## Features | 功能特性

| Feature | 功能 | Description |
|---------|------|-------------|
| Dual Mode | 双模式 | Mode 1: Search public content / 搜索公开内容；Mode 2: Paste private content / 贴入私密内容 |
| 4 Signal Types | 4 种信号 | Buying / Selling / Competitor / Demand / 求购 / 销售 / 竞品 / 需求 |
| Quality Scoring | 质量评分 | 1-5 scoring system with contact info, volume signals, intent detection |
| Multi-language | 多语言 | English (default) + German / French / Spanish / Portuguese |
| Styled XLSX Output | 美观 Excel | Conditional formatting, color tags, hyperlinks, freeze panes, auto-filter |
| Dedup & Append | 去重追加 | XLSX append mode with company_name + URL deduplication |
| Configurable Limit | 可配置 | `--limit N` (default 30, range 10-100) |

---

## Installation | 安装

### Option 1: Clone & Copy | 方式一：克隆并复制

```bash
git clone https://github.com/fxw-labs/facebook-leads.git
cp -r facebook-leads ~/.claude/skills/
```

### Option 2: Direct Copy | 方式二：直接复制

```bash
mkdir -p ~/.claude/skills/facebook-leads
cd ~/.claude/skills/facebook-leads
curl -O https://raw.githubusercontent.com/fxw-labs/facebook-leads/main/SKILL.md
# ... copy other files similarly
```

---

## Quick Start | 快速开始

### Slash Command | 斜杠命令

```bash
/facebook-leads                              # Default: English, interactive
/facebook-leads cutting disc buying          # Explicit product + signal
/facebook-leads flap disc buying --lang pt   # Add Portuguese (Brazil)
/facebook-leads grinding disc --limit 50    # Fetch 50 results
/facebook-leads paste                        # Enter paste mode
```

### Natural Language | 自然语言

**English:**
```
"Find cutting disc buyers on Facebook"
"Search for flap disc importers"
"Analyze this Facebook post"
```

**中文:**
```
"帮我在 facebook 上找切割片的进口商"
"facebook 找百叶轮客户"
"分析这个 facebook 帖子"
"社媒找打磨片分销商"
```

---

## Parameters | 参数说明

| Parameter | Short | Default | Description |
|-----------|-------|---------|-------------|
| `--lang` | `-l` | `en` | Language pack: `de` `fr` `es` `pt` `all` |
| `--limit` | `-n` | `30` | Results per query (10-100) |

### Recommended Limit Values | 推荐 limit 值

| limit | Use Case | Credits |
|-------|----------|---------|
| 10 | Quick scan / 快速扫描 | Low |
| 30 | **Default / 默认** | Medium |
| 50 | Deep research / 深度调研 | Medium-High |
| 100 | Initial database build / 初始建库 | High |

---

## Output | 输出

Each run generates a single file in the **current working directory**:

| File | Format | Description |
|------|--------|-------------|
| `facebook-leads-<YYYY-MM-DD>.xlsx` | Excel (styled) | Main report with filtering, formatting, hyperlinks |

**No CSV output.** XLSX is the sole output file.

每次运行在**当前工作目录**生成唯一文件：

| 文件 | 格式 | 说明 |
|-----|------|------|
| `facebook-leads-<YYYY-MM-DD>.xlsx` | Excel（带格式） | 主报告，支持筛选、格式化、超链接 |

**不生成 CSV，XLSX 为唯一输出。**

---

## XLSX Structure | Excel 结构

### Worksheet 1: Facebook 线索库

| Element | Format |
|---------|--------|
| Title row | Merged cells, dark blue background, white text 16px |
| Header row | Dark blue background, white bold text, frozen panes |
| Data rows | Alternating row colors, auto row height |
| Quality Score column | **Conditional formatting**: 5=Green, 4=Light Green, 3=Yellow, 2=Orange, 1=Red |
| Signal Type column | **Color tags**: Buying=Green, Selling=Blue, Competitor=Yellow |
| Source Type column | **Color tags**: Page=Green, Group=Blue, Marketplace=Yellow |
| Source URL column | **Blue clickable hyperlinks** to Facebook |
| Auto-filter | All columns enabled |

### Worksheet 2: 📌 图例说明 / Legend

Color explanations, signal type descriptions, usage tips.

---

## Scoring System | 评分系统

| Score | Priority | Action |
|-------|----------|--------|
| 5 | High | Contact within 24h |
| 4 | Medium-High | Contact within 3 days |
| 3 | Medium | Check comments for contact info |
| 2 | Follow-up | Needs manual deep-dive |
| 1 | Low | Market intelligence only |

### Scoring Criteria | 评分标准

**Additions (+1 each):**
- Has email
- Has WhatsApp
- Has website
- Has volume signal (pcs, tons, monthly, etc.)
- Strong buying signal (explicit intent phrases)

**Subtractions (-1 each):**
- Weak signal (only reactions/likes)
- Noise (job posting misidentified)
- Minimal info (<50 chars, no contact)

---

## Language Packs | 语言包

| Flag | Language | Primary Markets |
|------|----------|-----------------|
| `--lang de` | German | Germany, Austria, Switzerland |
| `--lang fr` | French | France, Belgium, Francophone Africa |
| `--lang es` | Spanish | Spain, Mexico, Latin America |
| `--lang pt` | Portuguese | **Brazil (highest ROI)** |
| `--lang all` | All packs | Use sparingly |

---

## Workflow | 工作流

### Mode 1: Search | 模式 1：搜索

```
1. User invokes skill with optional args
2. Load search query templates
3. Load language pack (if --lang specified)
4. Build query: site:facebook.com + product + signal + exclusions
5. Read existing XLSX, build dedup Set
6. Call firecrawl_search
7. For each result: extract → score → dedup check → buffer
8. Output summary
9. Append to XLSX, regenerate styled report
```

### Mode 2: Paste | 模式 2：贴入

```
1. User pastes Facebook content
2. Extract fields using patterns
3. Infer source_type, signal_type, country
4. Compute quality_score
5. Show parsed preview to user
6. User confirms (or edits)
7. Append to XLSX
```

---

## Dependencies | 依赖

- Python 3 + openpyxl
- Firecrawl MCP server (for search)
- Claude Code or compatible AI agent environment

Install Python dependency:
```bash
pip3 install openpyxl
```

---

## Examples | 示例

### Example 1: Find cutting disc buyers in Brazil | 找巴西切割片买家

```bash
/facebook-leads cutting disc buying --lang pt --limit 50
```

Output: `facebook-leads-2026-07-01.xlsx` with ~50 results, Portuguese keywords included.

### Example 2: Analyze a pasted Facebook post | 分析贴入的 Facebook 帖子

```bash
/facebook-leads paste
```

Then paste content. Skill extracts contact info, scores the lead, shows preview for confirmation.

---

## Tips | 使用技巧

1. **Start with buying signal** — highest value, prioritize follow-up
2. **Use `--lang pt` for Brazil** — abrasive products have huge market there
3. **Paste mode for contacts** — public posts rarely have contact info, paste mode extracts from private content
4. **Run daily** — accumulate 100+ leads over time for competitive intelligence
5. **Sort by quality_score** — focus on 4-5 score leads first

---

## License | 许可证

MIT License | MIT 许可证

---

## Contributing | 贡献

Issues and PRs welcome! | 欢迎提交 Issues 和 PR！

---

**Repository:** https://github.com/fxw-labs/facebook-leads
