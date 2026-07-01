# 搜索查询模板（中文说明）

facebook-leads 技能的查询构建器。所有查询针对 `site:facebook.com` 公开内容。

## 查询结构

```
site:facebook.com "<产品词>" (<信号词>) <排除词>
```

**注意**：查询语句本身保留英文（Facebook 公开内容以英文为主），说明文字中文化。

## 信号词表

### 求购信号（进口商/分销商找供应商）
distributor, importer, supplier, "where to buy", "looking for", "want to buy", "supplier wanted", buying, "need supplier", "who sells", "where can I get", "distributor wanted", urgent, order, quote, RFQ, "sample needed"

### 销售信号（Marketplace/主页销售帖）
selling, sale, shop, price, marketplace, "for sale", "buy now", "order here", "DM for price", "wholesale price", "bulk order"

### 竞品信号（同行卖家）
seller, shop, price, discount, wholesale, "best price", "cheap", "affordable", deal, promotion

### 需求信号（用户讨论）
recommendation, review, "best brand", "which brand", "suggestion", "what brand", "any suggestion", "opinions", "experiences"

## 产品词簇

### 簇 1：切割
cutting disc, cutting disk, cutting wheel, cutoff wheel, abrasive cutting disc, cutting-off wheel, "cut off disc"

### 簇 2：百叶轮
flap disc, flap wheel, grinding flap, abrasive flap disc, "flap grinding disc"

### 簇 3：打磨
grinding disc, grinding wheel, abrasive wheel, grind disc, abrasive grinding disc, "surface grinding"

## 组合查询示例

### 示例 1：切割片求购（英语）
```
site:facebook.com "cutting disc" (distributor OR importer OR supplier OR "where to buy" OR "looking for") -job -jobs -hiring
```

### 示例 2：百叶轮 Marketplace（英语）
```
site:facebook.com "flap disc" (selling OR sale OR shop OR price OR marketplace OR "for sale") -job -jobs -recipe
```

### 示例 3：打磨片竞品（英语）
```
site:facebook.com "grinding disc" (seller OR shop OR price OR discount OR wholesale) -job -jobs -hiring
```

### 示例 4：切割片需求讨论（英语）
```
site:facebook.com "cutting disc" (recommendation OR review OR "best brand" OR "which brand" OR "suggestion") -job -jobs
```

## 反噪音排除词

每个查询始终追加：
```
-job -jobs -hiring -career -recipe -DIY -craft
```

**原因**：
- `-job -jobs -hiring -career`：去除招聘帖（很多 "cutting disc sales" 帖子实际是招销售代表）
- `-recipe -DIY -craft`：去除消费级手工内容（部分 cutting disc 帖子关于 DIY 手工）

## 搜索技巧

1. **多词术语加引号**：`"cutting disc"` 而非 `cutting disc`
2. **OR 大写**：firecrawl_search 把小写 `or` 当作普通单词
3. **始终限制 site**：没有 `site:facebook.com` 会匹配到无关的切割片内容
4. **始终加排除词**：Facebook 噪音极大
5. **每次一个信号**：混合 buying+selling 词会稀释精度

## Facebook 帖子词频观察

| 术语 | 频率 | 备注 |
|-----|------|------|
| cutting disc | 高 | 全球最常用英语术语 |
| flap disc | 高 | 广泛理解 |
| grinding disc | 高 | 同时用 "grinding wheel" 扩大匹配 |
| cutoff wheel | 中 | 美式英语偏好 |
| cutting wheel | 中 | 通用词，可能匹配到非切割片内容 |
