---
name: facebook-leads
description: 当需要通过搜索引擎或贴入内容在 Facebook 上调研工业产品线索时使用。当用户想查找切割片、百叶轮、打磨片等产品的买家、分销商或竞品信号时使用。当用户贴入 Facebook 帖子、主页、群组内容并希望结构化提取到 CSV 线索表时使用。当用户说"facebook 线索"、"facebook 找客户"、"切割片 facebook"、"百叶轮客户"、"facebook 挖掘"、"facebook 调研"、"B2B 社媒找客户"时使用。
---

# facebook-leads

工业磨料磨具产品的混合型 Facebook 线索挖掘技能。通过搜索引擎抓取 Facebook 公开内容（主页/群组/Marketplace）中的买家、分销商和竞品信号，并支持贴入私密内容手动解析。

## 适用场景

在以下情况使用本技能：
- 用户想在 Facebook 上查找工业产品的买家/分销商/竞品
- 用户贴入 Facebook 内容（帖子、主页、群组）并希望结构化提取
- 用户说"facebook 线索"、"facebook 找客户"、"切割片 facebook"、"百叶轮客户"、"facebook 挖掘"
- 用户想从社媒信号建立线索数据库（CSV）

**不要**在以下情况使用：
- 用户想登录 Facebook 并自动化浏览（本技能不使用浏览器自动化）
- 用户需要实时监控（本技能是时点调研）
- 产品不是工业/B2B 类（关键词模板针对磨料磨具/工业产品调优）

## 两种模式

### 模式 1 — 搜索（默认）
使用 `firecrawl_search` 查询 `site:facebook.com` 公开内容。智能体从模板构建查询，运行搜索，提取结构化数据，追加到 CSV。

### 模式 2 — 贴入
用户贴入 Facebook 内容。智能体解析内容，提取联系信息和信号，展示解析结果供用户确认，然后追加到 CSV。

触发模式 2 的场景：用户贴入含 URL/帖子的内容并要求"分析"、"提取"、"保存到 CSV"，或使用前缀 `/facebook-leads paste`。

## 工作流（模式 1 — 搜索）

```
1. 用户调用技能，可传参数：产品类型、信号类型、语言、结果数量
2. 从 templates/search-queries.md 加载搜索词模板
3. 若指定 --lang（非 en），从 templates/language-packs.md 加载语言包
4. 构建查询：site:facebook.com + 产品词 + 信号词 + 排除词
5. 读取已有 XLSX（如有），提取已有数据构建去重集合 Set<标准化名称 + url>
6. 调用 firecrawl_search 执行查询（limit 由 --limit 参数控制，默认 30）
7. 对每条结果：
   a. 提取字段（见"字段提取"）
   b. 计算 quality_score（见"质量评分"）
   c. 检查去重集合 — 完全重复则跳过，部分重复则标记
   d. 暂存到新数据列表
8. 输出摘要：新增 X 条，跳过 Y 条（重复），高价值 Z 条（score≥4）
9. 将新数据追加到 XLSX（见"Excel 报告生成"），自动生成美观报告到当前工作目录
```

**执行单位**：每次运行 1 个产品 × 1 个信号类型。**不要**在单个查询中组合多个产品或信号 — 会稀释精度。用户通过多次调用遍历矩阵。

## 搜索策略

### 四种信号类型

| 信号类型 | 目标 | 核心查询模式 |
|---------|------|-------------|
| 求购 (buying) | 找供应商的买家 | `"产品词" (distributor OR importer OR supplier OR "where to buy" OR "looking for" OR "want to buy" OR "supplier wanted")` |
| 销售 (selling) | Marketplace/主页销售帖 | `"产品词" (selling OR sale OR shop OR price OR marketplace OR "for sale")` |
| 竞品 (competitor) | 同行卖家 | `"产品词" (seller OR shop OR price OR discount OR wholesale) -job -jobs` |
| 需求 (demand) | 用户讨论/评测 | `"产品词" (recommendation OR review OR "best brand" OR "which brand" OR "suggestion")` |

### 核心产品词（轮换使用）
- 切割片：cutting disc, cutting disk, cutting wheel, cutoff wheel, abrasive cutting disc
- 百叶轮：flap disc, flap wheel, grinding flap, abrasive flap disc
- 打磨片：grinding disc, grinding wheel, abrasive wheel, grind disc

### 排除词（反噪音）
始终追加：`-job -jobs -hiring -career -recipe -DIY -craft`

### 查询构建示例
产品 = "cutting disc"，信号 = "buying"：
```
site:facebook.com "cutting disc" (distributor OR importer OR supplier OR "where to buy") -job -jobs -hiring
```

## 数据结构（17 列，XLSX 内部结构）

### 必填字段
| # | 字段名 | 类型 | 说明 | 中文对照 |
|---|-------|------|------|---------|
| 1 | company_name | string | 公司/主页/个人名称 | 公司名 |
| 2 | source_type | enum | `page` / `group` / `marketplace` / `post` / `pasted` | 来源类型 |
| 3 | signal_type | enum | `buying` / `selling` / `competitor` / `demand` | 信号类型 |
| 4 | product | string | 匹配的产品词 | 产品 |
| 5 | source_url | url | Facebook 链接 | 来源链接 |
| 6 | snippet | text | 帖子/主页摘要（最多 300 字符） | 内容摘要 |
| 7 | quality_score | int 1-5 | 线索质量评分 | 质量评分 |
| 8 | scraped_date | date | 采集日期 | 采集日期 |

### 可选字段（有则填，无则留空）
| # | 字段名 | 类型 | 说明 | 中文对照 |
|---|-------|------|------|---------|
| 9 | country | string | 推断的国家 | 国家 |
| 10 | contact_name | string | 联系人姓名 | 联系人 |
| 11 | contact_email | email | 邮箱 | 邮箱 |
| 12 | contact_phone | string | 电话 | 电话 |
| 13 | contact_whatsapp | string | WhatsApp（国际格式 +国家码） | WhatsApp |
| 14 | contact_instagram | string | Instagram @用户名或链接 | Instagram |
| 15 | contact_telegram | string | Telegram @用户名或 t.me 链接 | Telegram |
| 16 | website | url | 公司网站 | 网站 |
| 17 | notes | text | 补充说明（采购量、规格、去重标记） | 备注 |

### XLSX 行为
- **追加模式**：若当日 XLSX 已存在，读取已有数据 → 去重 → 追加新数据 → 重新生成完整报告
- **首次创建**：若不存在，新建带格式的 XLSX
- **文件命名**：`facebook-leads-<YYYY-MM-DD>.xlsx`（每天一个文件，跨运行积累）
- **唯一输出**：不生成 CSV，XLSX 是唯一输出文件

## Excel 报告生成

每次模式 1 搜索完成后，**自动生成美观的 Excel 报告**（.xlsx 格式）到当前工作目录。**不生成 CSV，仅输出 XLSX。**

### 文件命名
`facebook-leads-<YYYY-MM-DD>.xlsx`

### 输出路径
**默认输出到当前工作目录**（用户运行技能时的目录）。

### 数据追加逻辑
- 若当日 XLSX 已存在 → 读取已有数据 → 去重 → 追加新数据 → 重新生成带格式的完整报告
- 若不存在 → 新建
- 去重键：标准化 `公司名` + `来源链接`

### Excel 结构

**工作表 1：Facebook 线索库**

| 元素 | 格式 |
|-----|------|
| 标题行 | 合并单元格、深蓝背景、白字 16px、居中 |
| 副标题行 | 灰底、生成时间 + 数据量 |
| 表头行 | 深蓝背景、白字加粗、冻结窗格 |
| 数据行 | 交替行颜色（浅蓝灰/白）、自动行高 |
| 质量评分列 | **条件格式**：5=绿、4=浅绿、3=黄、2=橙、1=红 |
| 信号类型列 | **颜色标签**：求购=绿、销售=蓝、竞品=黄、需求=红 |
| 来源类型列 | **颜色标签**：主页=绿、群组=蓝、Marketplace=黄 |
| 来源链接列 | **蓝色可点击超链接**，直接跳转 Facebook |
| 自动筛选 | 所有列启用，支持按评分/国家/产品/信号类型过滤 |

**工作表 2：📌 图例说明**

包含颜色说明、信号类型解释、来源类型解释、使用技巧。

### 配色方案

```
评分 5  ██ 深绿 #C6EFCE  → 高优先级，24h 内联系
评分 4  ██ 浅绿 #B7E1CD  → 3 天内联系
评分 3  ██ 黄色 #FFEB9C  → 中优先级
评分 2  ██ 橙色 #FFD966  → 跟进
评分 1  ██ 红色 #FFC7CE  → 仅存档
```

### 依赖
- Python 3 + openpyxl（首次使用自动安装：`pip3 install openpyxl`）

## 字段提取

### 联系信息识别模式
- **邮箱**：标准邮箱正则
- **电话**：`+国家码...` 或本地格式
- **WhatsApp**：`whatsapp: +...`、`wa.me/...`、或 `+国家码... (WhatsApp)`。巴西手机号（以 9 开头）→ 同时填入 contact_whatsapp，备注 "Brazil mobile = WhatsApp likely"
- **Instagram**：`@username` 或 `instagram.com/username`
- **Telegram**：`@username` 或 `t.me/username` 或 `t.me/joinchat/...`
- **网站**：`http(s):` 开头，排除 facebook.com

### 来源类型推断（按 URL）
- `/groups/...` → `group`（群组）
- `/marketplace/...` → `marketplace`（Marketplace）
- `/pages/...` 或 `/<name>/` → `page`（主页）
- 单个帖子永久链接 → `post`（帖子）
- 贴入内容 → `pasted`（贴入）

### 信号类型推断（按内容，模式 2）
- 含 "buy"、"supplier"、"distributor wanted"、"looking for"、"need"、"order" → `buying`（求购）
- 含 "sale"、"selling"、"price"、"shop"、"for sale" → `selling`（销售）
- 含竞品品牌名 + "price"/"shop" → `competitor`（竞品）
- 含 "recommend"、"review"、"best"、"which brand" → `demand`（需求讨论）

### 国家推断
1. WhatsApp 国家码（+55→巴西，+49→德国，+33→法国，+34→西班牙，+44→英国，+1→美国/加拿大）
2. URL 国家域名（Facebook 少见）
3. 帖子正文中的地名
4. 内容语言（de→德国，pt→巴西，fr→法国，es→西班牙/拉美）
5. 无法推断则留空

## 质量评分（1-5）

### 基础分：1 分

### 加分项
| 每项 +1 | 条件 |
|---------|------|
| 有邮箱 | contact_email 非空 |
| 有 WhatsApp | contact_whatsapp 非空 |
| 有网站 | website 非空 |
| 有采购量信号 | snippet/notes 含数量词：pcs、tons、container、pallets、monthly、per month、per year、1000、2000 等 |
| 强求购信号 | signal_type = buying 且含明确意图词：want to buy、looking for supplier、need supplier、distributor wanted、urgent、order、quote、RFQ、sample needed |

### 减分项
| 每项 -1 | 条件 |
|---------|------|
| 弱信号 | 仅表情/点赞/转发，无实质内容 |
| 噪音 | 匹配到排除词（招聘帖误抓） |
| 信息极少 | snippet < 50 字符且无任何联系信息 |

### 最终分数
`quality_score = clamp(1 + 加分项之和 - 减分项之和, 1, 5)`

### 使用建议
- **4-5 分**：高优先级 — 24 小时内联系
- **3 分**：中等 — 3 天内联系
- **1-2 分**：低优先级 — 批量联系或仅作市场情报存档

## 去重逻辑

**去重键**：`normalize(company_name)` + `source_url`

**标准化规则**：转小写、去首尾空格、合并连续空格、去除标点（逗号、句号）、去除常见公司后缀（Ltd、LLC、Inc、GmbH、SARL、SA、AB、AS）后再比较。防止 "ABC Abrasives, Inc." 和 "ABC Abrasives Ltd" 被误判为不同公司。

**行为**：
- 完全重复（标准化名称 + URL 均相同）→ 跳过，不写入
- 部分重复（名称相同，URL 不同）→ 保留两条，在 notes 追加：`duplicate_of: <首条行ID>`。不同帖子常含互补联系信息
- 合并：用户后续可手动合并

**实现方式**：写入前加载已有 CSV 到 `Set<名称+url>` 集合，逐行检查。

## 模式 2 — 贴入工作流

```
1. 用户贴入 Facebook 内容（原始文本、URL、截图转文字）
2. 智能体按"字段提取"规则提取字段
3. 智能体推断 source_type、signal_type、country（如用户未明确指定）
4. 智能体计算 quality_score
5. 智能体向用户展示格式化预览
6. 用户确认（或编辑）
7. 智能体追加到 CSV（含去重检查）
```

**批量贴入**：用户贴入多条内容用 `---` 分隔，智能体解析全部，展示预览表，确认一次，追加全部。

**必须确认** — 绝不自动追加贴入内容而不先展示解析结果。自动提取错误（如把群成员个人 WhatsApp 误认为公司电话）会污染 CSV。

## 语言包

### 默认：英语（始终运行）
覆盖：美国、加拿大、英国、澳大利亚，以及国际英语商务帖。

### 扩展包（通过 --lang 标志触发）
| 标志 | 语言 | 主要市场 |
|------|------|---------|
| `--lang de` | 德语 | 德国、奥地利、瑞士 |
| `--lang fr` | 法语 | 法国、比利时、非洲法语区 |
| `--lang es` | 西班牙语 | 西班牙、墨西哥、拉美 |
| `--lang pt` | 葡萄牙语 | 巴西（磨料磨具 ROI 最高） |
| `--lang all` | 全部 | （产生大量查询 — 谨慎使用） |

完整关键词映射见 `templates/language-packs.md`。

**执行逻辑**：默认仅运行英语。`--lang de` 运行英语 + 德语。`--lang all` 运行所有语言包。

## 关键约束

- **仅公开内容** — 不登录、不浏览器自动化。私密内容必须通过贴入模式
- **CSV 仅追加** — 永不覆盖，跨时间积累数据库
- **贴入必须确认** — 始终先展示解析结果再追加
- **评分为启发式** — 最终判断需人工复核 snippet
- **公开帖子极少含联系信息** — Facebook 公开帖子（群组、主页）的文本中很少出现邮箱/WhatsApp（搜索引擎能索引到的部分）。模式 1 擅长*发现需求*和*识别公司*，联系方式通常来自：(a) 打开帖子查看评论区（手动），(b) 贴入含联系信息的内容，(c) 后续手动通过 Facebook 私信联系。**绝不伪造联系信息** — 未找到则留空

## 边界情况处理

### 零结果
若 `firecrawl_search` 返回零结果：
1. 用更宽泛的信号类型重试（如 "buying" 无结果则试 "demand"）
2. 用产品词变体重试（如 "cutoff wheel" 替代 "cutting disc"）
3. 仍无结果则报告 "no public leads found for <产品> <信号> in <语言>" — **绝不伪造行**

### 缺少 company_name
若结果无法推断公司名：
- 从 URL 提取 Facebook 页面名称（`/pages/<分类>/` 后的 slug 或用户名）
- 若 URL 是群组帖子且无公司主体，用 `group:<群组名>`
- company_name 是必填字段 — 始终从 URL 推导，**绝不留空**

### 未指定产品
若用户调用技能时未指定产品：
- 询问用户选择：cutting disc / flap disc / grinding disc / 全部三个
- 若用户说 "全部"，仅运行默认 buying 信号（限制查询量）
- **绝不猜测产品**

### 未指定信号类型
默认 `buying`（价值最高的信号）。询问用户是否需要其他信号。

### 调用语法
技能两种触发方式：
- **斜杠命令**：`/facebook-leads [产品] [信号] [--lang xx] [--limit N]`（Claude Code / 斜杠命令环境）
- **自然语言**：描述中的任何触发词（如 "在 facebook 上找切割片进口商"）
两条路径加载相同技能；斜杠命令只是预解析参数。

### 参数说明

| 参数 | 简写 | 默认值 | 说明 |
|-----|------|--------|------|
| `--lang` | `-l` | `en` | 语言包：`de` `fr` `es` `pt` `all` |
| `--limit` | `-n` | `30` | 单次搜索结果数量（10-100）|

**limit 推荐值**：
- `10`：日常快速扫描，成本低
- `30`：**默认值**，平衡成本与覆盖
- `50`：深度调研，覆盖更多长尾内容
- `100`：一次性全扫（仅用于初始建库，消耗 credits 较多）

## 常见错误

| 错误 | 修正 |
|-----|------|
| 在单个查询中组合多个产品 | 每次运行 1 产品 × 1 信号 |
| 贴入内容未预览即追加 | 始终展示解析结果，等待用户确认 |
| 不确定时推断国家 | 宁可留空也不猜测 |
| 用伪造数据填可选字段 | 未找到则留空 |
| 重新运行时覆盖数据 | XLSX 追加模式，去重逻辑自动处理 |
| 搜索完成后未生成 Excel | 每次模式 1 结束后自动生成 XLSX 到当前目录 |

## 输出文件

每次运行技能后，在当前工作目录生成 **唯一文件**：

| 文件 | 格式 | 用途 |
|-----|------|------|
| `facebook-leads-<日期>.xlsx` | Excel（带格式） | 线索库主文件，支持筛选、打印、追加 |

**不生成 CSV**，XLSX 是唯一输出。

## 快速参考

```
/facebook-leads                                    # 默认：英语，30条结果
/facebook-leads cutting disc buying                # 明确产品 + 信号
/facebook-leads grinding disc competitor --lang pt # 加葡萄牙语包
/facebook-leads cutting disc buying --limit 50     # 查 50 条
/facebook-leads flap disc buying --lang pt --limit 10  # 巴西+少条数
/facebook-leads paste                              # 进入贴入模式
```

### 技能文件结构

```
facebook-leads/
├── SKILL.md                     ← 主文件（本文件）
├── templates/
│   ├── search-queries.md        ← 搜索词模板（4 信号 × 3 产品）
│   └── language-packs.md        ← 语言包（德/法/西/葡）
├── scripts/
│   └── generate_excel.py        ← Excel 生成脚本（条件格式、颜色标签、超链接）
└── examples/
    ├── sample-output.csv        ← 示例数据（仅供参考）
    └── pasted-analysis-demo.md  ← 贴入模式演示
```

## 中文触发词参考

用户可能用的中文表达：
- "facebook 找客户"、"facebook 线索"、"facebook 调研"
- "切割片买家"、"百叶轮进口商"、"打磨片分销商"
- "facebook 挖掘"、"社媒找客户"、"B2B 社媒"
- "分析这个 facebook 帖子"、"保存到线索表"
