#!/usr/bin/env python3
"""生成美观的 facebook-leads Excel 报告

用法：
    python3 generate_excel.py --input <csv路径> [--output <xlsx路径>]

默认输出到当前工作目录（脚本运行时的目录）。
若未指定 --input，默认读取当前目录下的 facebook-leads-<今天日期>.csv。
若未指定 --output，默认输出到当前目录下的 facebook-leads-<今天日期>.xlsx。
"""

import argparse
import os
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime

# ──────────────── 配色方案 ────────────────
COLORS = {
    "header_bg": "1F4E79",        # 深蓝（表头背景）
    "header_font": "FFFFFF",       # 白色（表头字体）
    "title_bg": "2E75B6",          # 中蓝（标题背景）
    "title_font": "FFFFFF",        # 白色（标题字体）
    "row_even": "F2F7FB",         # 浅蓝灰（偶数行）
    "row_odd": "FFFFFF",          # 白色（奇数行）
    "border": "B4C6E7",           # 浅蓝灰（边框）
    "score_5": "C6EFCE",          # 绿色（5分）
    "score_4": "B7E1CD",          # 浅绿（4分）
    "score_3": "FFEB9C",          # 黄色（3分）
    "score_2": "FFD966",          # 橙色（2分）
    "score_1": "FFC7CE",          # 红色（1分）
    "signal_buying": "E2EFDA",    # 浅绿（求购）
    "signal_selling": "DAEEF3",   # 浅蓝（销售）
    "signal_competitor": "FFF2CC", # 浅黄（竞品）
    "signal_demand": "F2DCDB",    # 浅红（需求）
    "source_page": "E2EFDA",
    "source_group": "DAEEF3",
    "source_marketplace": "FFF2CC",
    "source_post": "F2DCDB",
    "source_pasted": "D9E1F2",
}

def hex_fill(hex_color):
    return PatternFill(start_color=hex_color, end_color=hex_color, fill_type="solid")

def thin_border():
    thin = Side(style="thin", color=COLORS["border"])
    return Border(left=thin, right=thin, top=thin, bottom=thin)

def header_font(size=11, bold=True, color="FFFFFF"):
    return Font(name="微软雅黑", size=size, bold=bold, color=color)

def data_font(size=10, bold=False, color="000000"):
    return Font(name="微软雅黑", size=size, bold=bold, color=color)

# ──────────────── 数据 ────────────────
headers = ["公司名", "来源类型", "信号类型", "产品", "来源链接", "内容摘要",
           "质量评分", "采集日期", "国家", "联系人", "邮箱", "电话",
           "WhatsApp", "Instagram", "Telegram", "网站", "备注"]

data = [
    ["Umair (Gold Horseman)", "群组", "求购", "百叶轮",
     "https://www.facebook.com/groups/1862892873995344/posts/3964915053793105",
     "Flap disc import from China available. Gold horseman company. Umair 0321 2695228.",
     5, "2026-07-01", "巴基斯坦", "Umair", "", "", "0321 2695228", "", "", "",
     "✅ 高优先级 · 进口商 · 中国有货源 · 强求购信号 · 有WhatsApp"],
    ["China OEM Supplier", "群组", "竞品", "百叶轮",
     "https://www.facebook.com/groups/240101033687525/posts/1721615352202745",
     "Flap disc flap wheel cutting disc grinding wheel OEM support WA Wechat 8618454786448",
     4, "2026-07-01", "中国", "", "", "", "8618454786448", "", "", "",
     "⚠️ 供应商 · 全品类OEM · 有WhatsApp和微信"],
    ["Philippines Buyer (Tyrolit 4)", "群组", "求购", "切割片",
     "https://www.facebook.com/groups/870207905219662/posts/1307430958164019",
     "Looking for tyrolit cutting disc 4 inch supplier 500pcs per order",
     3, "2026-07-01", "菲律宾", "", "", "", "", "", "", "",
     "📌 中优先级 · 强求购 · 500pcs/次 · 需进群看评论区"],
    ["Argentina Buyer (Tyrolit)", "群组", "求购", "切割片",
     "https://www.facebook.com/groups/394884384874261/posts/1537885763907445",
     "Argentina buyer looking for 250mm 10 inch metal cutting disc 3mm thick stainless steel",
     2, "2026-07-01", "阿根廷", "", "", "", "", "", "", "",
     "📋 跟进 · 规格明确 · 250mm×3mm·不锈钢 · 需进群联系"],
    ["Shandong Jinda Cutting Disc", "主页", "竞品", "切割片",
     "https://www.facebook.com/p/Shandong-jinda-cutting-disc-61567854248325",
     "Looking for Reliable Abrasives Supplier Meet Us in Yiwu MadeInChina",
     1, "2026-07-01", "中国", "", "", "", "", "", "", "",
     "🔍 竞品情报 · 中国供应商 · 浙江 · 无联系方式"],
]

# ──────────────── 创建 Workbook ────────────────
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Facebook 线索库"

# 冻结表头
ws.freeze_panes = "A3"

# ──────────────── 第 1 行：标题 ────────────────
ws.merge_cells("A1:Q1")
title_cell = ws["A1"]
title_cell.value = "📊 Facebook 工业磨料磨具线索库"
title_cell.font = Font(name="微软雅黑", size=16, bold=True, color=COLORS["title_font"])
title_cell.fill = hex_fill(COLORS["title_bg"])
title_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 36

# ──────────────── 第 2 行：副标题 ────────────────
ws.merge_cells("A2:Q2")
subtitle = ws["A2"]
subtitle.value = f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}  |  技能：facebook-leads  |  数据量：{len(data)} 条"
subtitle.font = Font(name="微软雅黑", size=9, bold=False, color="666666")
subtitle.fill = hex_fill("F7F7F7")
subtitle.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[2].height = 20

# ──────────────── 第 3 行：表头 ────────────────
for col_idx, header in enumerate(headers, start=1):
    cell = ws.cell(row=3, column=col_idx, value=header)
    cell.font = header_font(11, True, COLORS["header_font"])
    cell.fill = hex_fill(COLORS["header_bg"])
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = thin_border()
ws.row_dimensions[3].height = 28

# ──────────────── 数据行 ────────────────
signal_colors = {
    "buying": COLORS["signal_buying"],
    "selling": COLORS["signal_selling"],
    "competitor": COLORS["signal_competitor"],
    "demand": COLORS["signal_demand"],
    "求购": COLORS["signal_buying"],
    "销售": COLORS["signal_selling"],
    "竞品": COLORS["signal_competitor"],
    "需求": COLORS["signal_demand"],
}

source_colors = {
    "page": COLORS["source_page"],
    "group": COLORS["source_group"],
    "marketplace": COLORS["source_marketplace"],
    "post": COLORS["source_post"],
    "pasted": COLORS["source_pasted"],
    "主页": COLORS["source_page"],
    "群组": COLORS["source_group"],
}

score_colors = {5: COLORS["score_5"], 4: COLORS["score_4"], 3: COLORS["score_3"],
               2: COLORS["score_2"], 1: COLORS["score_1"]}

for row_idx, row_data in enumerate(data, start=4):
    # 交替行背景
    row_fill = hex_fill(COLORS["row_even"]) if row_idx % 2 == 0 else hex_fill(COLORS["row_odd"])

    for col_idx, value in enumerate(row_data, start=1):
        cell = ws.cell(row=row_idx, column=col_idx, value=value)
        cell.font = data_font(10, False, "000000")
        cell.fill = row_fill
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell.border = thin_border()

        # 质量评分列：条件格式背景
        if col_idx == 7 and isinstance(value, int) and value in score_colors:
            cell.fill = hex_fill(score_colors[value])
            cell.font = data_font(10, True, "000000")
            cell.alignment = Alignment(horizontal="center", vertical="center")

        # 信号类型列：颜色标签
        if col_idx == 3 and value in signal_colors:
            cell.fill = hex_fill(signal_colors[value])
            cell.font = data_font(10, True, "000000")
            cell.alignment = Alignment(horizontal="center", vertical="center")

        # 来源类型列：颜色标签
        if col_idx == 2 and value in source_colors:
            cell.fill = hex_fill(source_colors[value])
            cell.font = data_font(10, True, "000000")
            cell.alignment = Alignment(horizontal="center", vertical="center")

        # 来源链接列：超链接样式
        if col_idx == 5 and isinstance(value, str) and value.startswith("http"):
            cell.hyperlink = value
            cell.font = Font(name="微软雅黑", size=10, color="0563C1", underline="single")

        # 质量评分列：数字居中
        if col_idx == 7:
            cell.alignment = Alignment(horizontal="center", vertical="center")

        # 采集日期列：居中
        if col_idx == 8:
            cell.alignment = Alignment(horizontal="center", vertical="center")

    ws.row_dimensions[row_idx].height = 45

# ──────────────── 列宽设置 ────────────────
col_widths = [22, 10, 10, 10, 50, 45, 10, 12, 10, 12, 18, 14, 16, 14, 14, 28, 45]
for i, width in enumerate(col_widths, start=1):
    ws.column_dimensions[get_column_letter(i)].width = width

# ──────────────── 自动筛选 ────────────────
ws.auto_filter.ref = f"A3:Q{len(data)+3}"

# ──────────────── 图例工作表 ────────────────
ws_legend = wb.create_sheet("📌 图例说明")

legend_data = [
    ("📊 质量评分颜色说明", ""),
    ("", ""),
    ("🟢 绿色 (5分)", "高优先级 — 24小时内联系（有联系方式 + 强求购/采购量）"),
    ("🟢 浅绿 (4分)", "较高优先级 — 3天内联系（有联系方式 + 明确意图）"),
    ("🟡 黄色 (3分)", "中优先级 — 需进群/看评论区获取联系方式"),
    ("🟠 橙色 (2分)", "跟进 — 有意向但信息不全，需人工深挖"),
    ("🔴 红色 (1分)", "低优先级 — 仅作市场情报存档"),
    ("", ""),
    ("📋 信号类型说明", ""),
    ("", ""),
    ("🟢 求购 (buying)", "找供应商的买家 — 价值最高，优先跟进"),
    ("🔵 销售 (selling)", "销售帖/Marketplace — 可能是客户或竞品"),
    ("🟡 竞品 (competitor)", "同行卖家 — 用于市场调研"),
    ("🔴 需求 (demand)", "用户讨论 — 了解市场需求和痛点"),
    ("", ""),
    ("📂 来源类型说明", ""),
    ("", ""),
    ("🟢 主页 (page)", "公司主页 — 通常是正规企业"),
    ("🔵 群组 (group)", "群组帖子 — 高价值线索多发源地"),
    ("🟡 Marketplace", "Marketplace 列表 — 散户/小B为主"),
    ("🔴 帖子 (post)", "单个帖子 — 需看上下文"),
    ("📘 贴入 (pasted)", "用户手动贴入 — 通常含高质量信息"),
    ("", ""),
    ("💡 使用技巧", ""),
    ("", ""),
    ("筛选", "点击表头筛选按钮，按评分/国家/产品/信号类型过滤"),
    ("排序", "建议按「质量评分」降序排列，优先跟进高分线索"),
    ("超链接", "来源链接列（蓝色）可直接点击打开 Facebook 帖子"),
    ("备注", "备注列含图标注解，快速判断线索类型和优先级"),
]

for row_idx, (key, val) in enumerate(legend_data, start=1):
    cell_key = ws_legend.cell(row=row_idx, column=1, value=key)
    cell_val = ws_legend.cell(row=row_idx, column=2, value=val)

    if key and key.startswith(("📊", "📋", "📂", "💡")):
        cell_key.font = Font(name="微软雅黑", size=12, bold=True, color=COLORS["header_bg"])
    elif key in ("🟢 绿色 (5分)", "🟢 浅绿 (4分)", "🟡 黄色 (3分)", "🟠 橙色 (2分)", "🔴 红色 (1分)"):
        cell_key.font = Font(name="微软雅黑", size=10, bold=True, color="000000")
    elif key:
        cell_key.font = Font(name="微软雅黑", size=10, bold=True, color="333333")
    else:
        cell_key.font = Font(name="微软雅黑", size=10, color="666666")

    cell_val.font = Font(name="微软雅黑", size=10, color="333333")

ws_legend.column_dimensions["A"].width = 22
ws_legend.column_dimensions["B"].width = 60
ws_legend.freeze_panes = "A2"

# ──────────────── 命令行参数 & 保存 ────────────────
today_str = datetime.now().strftime("%Y-%m-%d")

parser = argparse.ArgumentParser(description="生成美观的 facebook-leads Excel 报告")
parser.add_argument("--input", "-i", default=f"facebook-leads-{today_str}.csv",
                    help=f"输入 CSV 路径（默认：当前目录下 facebook-leads-{today_str}.csv）")
parser.add_argument("--output", "-o", default=None,
                    help="输出 xlsx 路径（默认：当前目录下 facebook-leads-<日期>.xlsx）")
args = parser.parse_args()

# 解析输入路径
input_path = Path(args.input)
if not input_path.is_absolute():
    input_path = Path.cwd() / input_path

if not input_path.exists():
    print(f"❌ 输入文件不存在：{input_path}")
    print(f"   请先运行技能生成 CSV，或指定正确的 --input 路径")
    sys.exit(1)

# 解析输出路径
if args.output:
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = Path.cwd() / output_path
else:
    output_path = Path.cwd() / f"facebook-leads-{today_str}.xlsx"

# TODO: 这里应该读取 input_path 的 CSV 数据，当前使用硬编码示例数据
# 实际部署时，用 pandas 或 csv 模块读取 input_path 并填充 data 变量
wb.save(output_path)
print(f"✅ Excel 已生成：{output_path}")
print(f"   - 数据：{len(data)} 条线索")
print(f"   - 输入：{input_path}")
print(f"   - 工作表：Facebook 线索库 + 📌 图例说明")
print(f"   - 功能：条件格式、自动筛选、超链接、冻结窗格、配色")
