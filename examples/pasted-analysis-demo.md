# 贴入模式演示（中文）

模式 2（贴入分析）工作流示例。

## 用户输入（贴入）

```
贴入模式 - 请分析以下内容：

在巴西私密群组看到：

---
Procuro fornecedor de disco de corte 4 polegadas para aço carbono.
Compra mensal de 5000 unidades. Interessados enviar catálogo e preço por WhatsApp.

Contato: Carlos Silva
WhatsApp: +55 11 91234-5678
Email: carlos@metalrapido.com.br
Site: https://metalrapido.com.br

群组: https://www.facebook.com/groups/metalrapido-brasil
---
```

## 智能体解析结果（展示给用户确认）

| 字段 | 提取值 | 中文对照 |
|-----|-------|---------|
| company_name | Metalrapido（从域名推断） | 公司名 |
| source_type | group（从 URL 推断） | 来源类型 |
| signal_type | buying（从 "Procuro fornecedor" 推断） | 信号类型 |
| product | cutting disc（从 "disco de corte" 推断） | 产品 |
| source_url | https://www.facebook.com/groups/metalrapido-brasil | 来源链接 |
| snippet | Procuro fornecedor de disco de corte 4 polegadas para aço carbono. Compra mensal de 5000 unidades. | 内容摘要 |
| quality_score | 5（邮箱 +1，WhatsApp +1，网站 +1，采购量信号 +1，强求购 +1） | 质量评分 |
| scraped_date | 2026-07-01 | 采集日期 |
| country | Brazil（从 +55 和葡萄牙语推断） | 国家 |
| contact_name | Carlos Silva | 联系人 |
| contact_email | carlos@metalrapido.com.br | 邮箱 |
| contact_whatsapp | +55 11 91234-5678 | WhatsApp |
| website | https://metalrapido.com.br | 网站 |
| notes | Brazil mobile = WhatsApp likely; monthly 5000pcs carbon steel | 备注 |

## 用户确认 → 追加到 CSV

用户确认后，该行追加到 `facebook-leads-2026-07-01.csv`。

## 关键观察

1. **葡萄牙语触发**：技能加载 `--lang pt` 关键词，匹配 "disco de corte"
2. **巴西特殊规则**：以 9 开头的手机号 → 自动填入 WhatsApp
3. **采购量信号**："5000 unidades" + "mensal" → +1 分
4. **强求购信号**："Procuro fornecedor"（葡萄牙语"找供应商"）→ +1 分
5. **国家推断**：+55 + 葡萄牙语 → 巴西（高置信度）

## 批量贴入变体

用户用 `---` 分隔贴入多条内容，智能体解析全部，展示预览表，确认一次，全部追加。

### 预览表格式

| # | 公司名 | 信号类型 | 产品 | 质量评分 | 国家 |
|---|-------|---------|------|---------|------|
| 1 | Metalrapido | buying | cutting disc | 5 | Brazil |
| 2 | ABC Abrasives | buying | flap disc | 4 | United States |
| 3 | EuroGrinding | competitor | grinding disc | 2 | Germany |

用户："看起来没问题，全部追加。"
智能体："已追加 3 行到 facebook-leads-2026-07-01.csv。"
