# 语言包（中文说明）

facebook-leads 扩展语言关键词映射。默认英语（始终运行），扩展包通过 `--lang` 标志触发。

**注意**：查询语句保留原文（德/法/西/葡语），说明文字中文化。各语言的市场信息和示例查询保留原文关键词。

## 标志参考

| 标志 | 语言 | 主要市场 |
|------|------|---------|
| `--lang de` | 德语 | 德国、奥地利、瑞士 |
| `--lang fr` | 法语 | 法国、比利时、非洲法语区 |
| `--lang es` | 西班牙语 | 西班牙、墨西哥、阿根廷、哥伦比亚、拉美 |
| `--lang pt` | 葡萄牙语 | 巴西（磨料磨具 ROI 最高） |
| `--lang all` | 全部 | 谨慎使用 — 会产生大量查询 |

## 德语（de）

### 产品词
- Schleifscheibe（打磨片 — 也用作砂轮统称）
- Trennscheibe（切割片 — 精确技术术语）
- Cutting disc（英语借词 — 德国工业界常用）
- Flap disc（英语借词 — 比德语翻译更常用）
- Schleiflamelle（百叶轮 — 技术术语）
- Fläsche（百叶轮 — 口语缩写）

### 信号词
| 英语 | 德语 |
|-----|------|
| distributor | Distributor, Vertrieb, Händler |
| importer | Importeur, Import |
| supplier | Lieferant, Zulieferer |
| buying | kaufen, bestellen, "brauche Lieferant" |
| "where to buy" | "wo zu kaufen", "woher bekommen" |
| price | Preis |
| for sale | "zu verkaufen", "kaufen gesucht" |
| shop | Shop, Laden |
| recommendation | Empfehlung |
| review | Bewertung, Test |
| "best brand" | "beste Marke" |

### 示例查询
```
site:facebook.com "Schleifscheibe" (Importeur OR Distributor OR Lieferant OR "wo zu kaufen") -job -jobs -stellenanzeige
```

**注意**：德国工业界大量使用英语术语（"cutting disc"、"flap disc"），德语英语都要包含。

## 法语（fr）

### 产品词
- disque à tronçonner（切割片 — 标准术语）
- disque à lamelles（百叶轮）
- meule à tronçonner（切割轮 — 替代词）
- meule à lamelles（百叶轮 — 替代词）
- meule（砂轮 — 通用词）
- disque à meuler（打磨片）

### 信号词
| 英语 | 法语 |
|-----|------|
| distributor | distributeur |
| importer | importateur |
| supplier | fournisseur |
| buying | acheter, "chercher fournisseur" |
| "where to buy" | "où acheter", "où trouver" |
| price | prix |
| for sale | "à vendre", "en vente" |
| recommendation | recommandation |
| review | avis, test |
| "best brand" | "meilleure marque" |

### 示例查询
```
site:facebook.com "disque à tronçonner" (distributeur OR importateur OR fournisseur OR "où acheter") -job -jobs -emploi
```

## 西班牙语（es）

### 产品词
- disco de corte（切割片）
- disco para cortar（切割片 — 口语）
- disco de láminas（百叶轮）
- disco flap（百叶轮 — 拉美常用英语借词）
- disco de amolar（打磨片）
- disco para esmerilar（打磨片 — 替代词）
- rueda abrasiva（砂轮 — 通用词）

### 信号词
| 英语 | 西班牙语 |
|-----|---------|
| distributor | distribuidor |
| importer | importador |
| supplier | proveedor |
| buying | comprar, "busco proveedor" |
| "where to buy" | "dónde comprar", "dónde conseguir" |
| price | precio |
| for sale | "en venta", "a la venda", "vendo" |
| recommendation | recomendación |
| review | reseña, opinión |
| "best brand" | "mejor marca" |

### 示例查询
```
site:facebook.com "disco de corte" (distribuidor OR importador OR proveedor OR "dónde comprar") -job -jobs -empleo
```

## 葡萄牙语（pt）— 巴西重点市场

### 产品词
- disco de corte（切割片 — 巴西主导术语）
- disco de flap（百叶轮 — 巴西标准英语借词）
- disco flap（百叶轮 — 词序变体）
- disco de lixa flap（百叶轮 — 描述性）
- disco de esmeril（打磨片 — 最常用）
- disco de moer（打磨片 — 口语）
- rebolo（砂轮 — 技术术语，广泛理解）
- disco abrasivo（砂轮 — 通用词）

### 信号词
| 英语 | 葡萄牙语 |
|-----|---------|
| distributor | distribuidor |
| importer | importador |
| supplier | fornecedor |
| buying | comprar, "procurando fornecedor" |
| "where to buy" | "onde comprar", "onde encontrar" |
| price | preço |
| for sale | "à venda", "vendo", "a venda" |
| recommendation | recomendação |
| review | avaliação |
| "best brand" | "melhor marca" |
| wholesale | atacado |

### 示例查询
```
site:facebook.com "disco de corte" (distribuidor OR importador OR fornecedor OR "onde comprar") -job -jobs -emprego
```

**巴西特殊规则**：以数字 `9` 开头的手机号（格式 `+55 XX 9XXXX-XXXX`）几乎都是 WhatsApp。提取巴西手机号时，同时填入 `contact_whatsapp`，备注 "Brazil mobile = WhatsApp likely"。

## 添加新语言

添加新语言包的步骤：
1. 复制上面的结构（产品词 + 信号词表 + 示例查询）
2. 在 SKILL.md 语言包表中添加 `--lang` 标志映射
3. 至少包含：3 个产品词、10 个信号词、1 个示例查询

### 后续可能添加的语言
- 意大利语（意大利制造业发达）
- 波兰语（波兰增长市场）
- 土耳其语（土耳其 — 重要五金市场）
- 阿拉伯语（中东/北非）

## 跨语言观察

1. **英语借词主导**：工业语境下，"cutting disc"、"flap disc"、"grinding disc" 在欧洲即使有本地术语也被广泛理解
2. **始终包含英语术语**：即使运行 `--lang de`，也要试英语查询 — 德国进出口商帖子常用英语
3. **巴西是独特的**：葡萄牙语术语与英语的差异比欧洲语言更大；`--lang pt` 有高唯一命中率
4. **西班牙语 vs 葡萄牙语**：注意误判 — "disco de corte" 两种语言都有效，但上下文不同
