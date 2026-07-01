# facebook-leads

> 工业磨料磨具 Facebook 线索挖掘技能 | Industrial abrasive product lead generation skill for Facebook

[![GitHub](https://img.shields.io/github/license/fxw-labs/facebook-leads)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://claude.ai/code)

工业磨料磨具产品的混合型 Facebook 线索挖掘技能。通过搜索引擎抓取 Facebook 公开内容（主页/群组/Marketplace）中的买家、分销商和竞品信号，并支持贴入私密内容手动解析。

A hybrid Facebook lead generation skill for industrial abrasive products (cutting discs, flap discs, grinding discs). Surfaces buyer, distributor, and competitor signals from Facebook public content via search engine, with a manual paste mode for private content.

---

## 功能特性 | Features

| 功能 | Feature | 说明 |
|-----|---------|------|
| 双模式 | Dual Mode | 模式 1：搜索公开内容；模式 2：贴入私密内容 |
| 4 种信号 | 4 Signal Types | 求购 / 销售 / 竞品 / 需求 |
| 质量评分 | Quality Scoring | 1-5 分评分体系，综合联系方式、采购量信号、意图识别 |
| 多语言 | Multi-language | 英语（默认）+ 德语 / 法语 / 西班牙语 / 葡萄牙语 |
| 美观 Excel | Styled XLSX Output | 条件格式、颜色标签、超链接、冻结窗格、自动筛选 |
| 去重追加 | Dedup & Append | XLSX 追加模式，公司名 + URL 去重 |
| 可配置 | Configurable Limit | `--limit N`（默认 30，范围 10-100）|

---

## 安装 | Installation

### 方式一：克隆并复制 | Option 1: Clone & Copy

```bash
git clone https://github.com/fxw-labs/facebook-leads.git
cp -r facebook-leads ~/.claude/skills/
```

### 方式二：直接下载 | Option 2: Direct Download

```bash
mkdir -p ~/.claude/skills/facebook-leads
cd ~/.claude/skills/facebook-leads
curl -O https://raw.githubusercontent.com/fxw-labs/facebook-leads/main/SKILL.md
# ... 依次复制其他文件
```

---

## 快速开始 | Quick Start

### 斜杠命令 | Slash Command

```bash
/facebook-leads                              # 默认：英语，交互式选择
/facebook-leads cutting disc buying          # 明确产品 + 信号
/facebook-leads flap disc buying --lang pt   # 加葡萄牙语（巴西）
/facebook-leads grinding disc --limit 50    # 查 50 条
/facebook-leads paste                        # 进入贴入模式
```

### 自然语言 | Natural Language

**中文:**
```
"帮我在 facebook 上找切割片的进口商"
"facebook 找百叶轮客户"
"分析这个 facebook 帖子"
"社媒找打磨片分销商"
```

**English:**
```
"Find cutting disc buyers on Facebook"
"Search for flap disc importers"
"Analyze this Facebook post"
```

---

## 参数说明 | Parameters

| 参数 | 简写 | 默认值 | 说明 |
|-----|------|--------|------|
| `--lang` | `-l` | `en` | 语言包：`de` `fr` `es` `pt` `all` |
| `--limit` | `-n` | `30` | 单次搜索结果数量（10-100）|

### 推荐 limit 值 | Recommended Values

| limit | 适用场景 | Credits 消耗 |
|-------|---------|-------------|
| 10 | 日常快速扫描 | 低 |
| 30 | **默认，平衡** | 中 |
| 50 | 深度调研 | 中高 |
| 100 | 初始建库 | 高 |

---

## 输出 | Output

每次运行在**当前工作目录**生成唯一文件：

| 文件 | 格式 | 说明 |
|-----|------|------|
| `facebook-leads-<YYYY-MM-DD>.xlsx` | Excel（带格式） | 主报告，支持筛选、打印、超链接 |

**不生成 CSV，XLSX 为唯一输出。**

---

## Excel 结构 | XLSX Structure

### 工作表 1：Facebook 线索库

| 元素 | 格式 |
|-----|------|
| 标题行 | 合并单元格、深蓝背景、白字 16px |
| 表头行 | 深蓝背景、白字加粗、冻结窗格 |
| 数据行 | 交替行颜色（浅蓝灰/白）、自动行高 |
| 质量评分列 | **条件格式**：5=绿、4=浅绿、3=黄、2=橙、1=红 |
| 信号类型列 | **颜色标签**：求购=绿、销售=蓝、竞品=黄、需求=红 |
| 来源类型列 | **颜色标签**：主页=绿、群组=蓝、Marketplace=黄 |
| 来源链接列 | **蓝色可点击超链接**，直达 Facebook |
| 自动筛选 | 所有列启用 |

### 工作表 2：📌 图例说明

颜色说明、信号类型解释、来源类型解释、使用技巧。

---

## 评分系统 | Scoring System

| 评分 | 优先级 | 行动 |
|-----|--------|------|
| 5 | 高 | 24 小时内联系 |
| 4 | 较高 | 3 天内联系 |
| 3 | 中 | 需进群/看评论区获取联系方式 |
| 2 | 跟进 | 有意向但信息不全，需人工深挖 |
| 1 | 低 | 仅作市场情报存档 |

### 评分标准 | Scoring Criteria

**加分项（每项 +1）：**
- 有邮箱
- 有 WhatsApp
- 有网站
- 有采购量信号（pcs、tons、monthly 等）
- 强求购信号（明确意图词）

**减分项（每项 -1）：**
- 弱信号（仅表情/点赞）
- 噪音（招聘帖误抓）
- 信息极少（<50 字符且无联系方式）

---

## 语言包 | Language Packs

| 标志 | 语言 | 主要市场 |
|------|------|---------|
| `--lang de` | 德语 | 德国、奥地利、瑞士 |
| `--lang fr` | 法语 | 法国、比利时、非洲法语区 |
| `--lang es` | 西班牙语 | 西班牙、墨西哥、拉美 |
| `--lang pt` | 葡萄牙语 | **巴西（ROI 最高）** |
| `--lang all` | 全部 | 谨慎使用 |

---

## 工作流 | Workflow

### 模式 1：搜索

```
1. 用户调用技能（可传参数）
2. 加载搜索词模板
3. 加载语言包（如有 --lang）
4. 构建查询：site:facebook.com + 产品词 + 信号词 + 排除词
5. 读取已有 XLSX，构建去重集合
6. 调用 firecrawl_search 执行查询
7. 对每条结果：提取字段 → 计算评分 → 去重检查 → 暂存
8. 输出摘要
9. 追加到 XLSX，重新生成带格式的完整报告
```

### 模式 2：贴入

```
1. 用户贴入 Facebook 内容
2. 按模式提取字段
3. 推断 source_type、signal_type、country
4. 计算 quality_score
5. 向用户展示解析预览
6. 用户确认（或编辑）
7. 追加到 XLSX
```

---

## 依赖 | Dependencies

- Python 3 + openpyxl
- Firecrawl MCP server（搜索）
- Claude Code 或兼容的 AI agent 环境

安装 Python 依赖：
```bash
pip3 install openpyxl
```

---

## 使用技巧 | Tips

1. **优先跑 buying 信号** — 价值最高，优先跟进
2. **巴西市场用 `--lang pt`** — 磨料磨具在巴西需求巨大
3. **联系方式靠贴入模式** — 公开帖子 90% 没联系方式，私密内容贴入才能提取
4. **每天跑 1-2 个组合** — 日积月累，3 个月后拥有 300+ 家客户数据库
5. **按 quality_score 排序** — 优先跟进 4-5 分线索

---

## 许可证 | License

MIT License

---

## 贡献 | Contributing

欢迎提交 Issues 和 PR！

---

**仓库地址 Repository:** https://github.com/fxw-labs/facebook-leads
