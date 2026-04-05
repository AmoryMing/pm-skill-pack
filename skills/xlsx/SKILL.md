---
name: xlsx
description: "Excel 处理器。用 openpyxl 创建、编辑和分析电子表格，支持公式、格式化和数据可视化。当用户说'做个表'、'分析数据'、'处理Excel'、'做数据报表'时触发。Also triggers on: spreadsheet, Excel, data analysis, create table, CSV processing."
argument-hint: "[操作:创建/编辑/分析] [文件路径或描述]"
allowed-tools: Bash(python*), Read
metadata:
  author: <YOUR_NAME>
  version: 1.0.0
  category: document-generation
---

# Excel 处理工作流

## 工具选择

- **pandas**：数据分析、批量操作、简单导出
- **openpyxl**：复杂格式、公式、Excel 特性

## 核心原则：用公式，不硬编码

**始终用 Excel 公式，不在 Python 里算好再写入。**

```python
# 错误 -- Python 算完硬编码
sheet['B10'] = df['Sales'].sum()

# 正确 -- 让 Excel 计算
sheet['B10'] = '=SUM(B2:B9)'
sheet['C5'] = '=(C4-C2)/C2'
sheet['D20'] = '=AVERAGE(D2:D19)'
```

适用于所有计算：合计、百分比、比率、差值。

## 标准工作流

1. 选工具：pandas 用于数据，openpyxl 用于公式/格式
2. 创建或加载文件
3. 写入数据和公式
4. 保存文件
5. **重算公式（含公式时必做）**：
   ```bash
   python recalc.py output.xlsx
   ```
6. 检查 JSON 输出，`status` 为 `errors_found` 时按 `error_summary` 定位修复，循环直到 `success`

## 创建新文件

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

wb = Workbook()
sheet = wb.active
sheet['A1'] = 'Hello'
sheet['B2'] = '=SUM(A1:A10)'
sheet['A1'].font = Font(bold=True)
sheet.column_dimensions['A'].width = 20
wb.save('output.xlsx')
```

## 编辑已有文件

```python
from openpyxl import load_workbook

wb = load_workbook('existing.xlsx')
sheet = wb['SheetName']
sheet['A1'] = 'New Value'
sheet.insert_rows(2)
wb.save('modified.xlsx')
```

## 数据分析（pandas）

```python
import pandas as pd
df = pd.read_excel('file.xlsx')
df.head(); df.info(); df.describe()
df.to_excel('output.xlsx', index=False)
```

## 中文企业模板

### 客户清单

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = Workbook()
ws = wb.active
ws.title = "客户清单"
headers = ["序号", "企业名称", "统一社会信用代码", "联系人", "联系电话",
           "所属行业", "注册资本(万元)", "状态", "备注"]
header_fill = PatternFill('solid', fgColor='2E5090')
header_font = Font(name='Noto Sans CJK SC', bold=True, color='FFFFFF', size=11)
thin = Side(style='thin')
border = Border(left=thin, right=thin, top=thin, bottom=thin)
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal='center', vertical='center')
    cell.border = border
widths = [6, 30, 22, 10, 15, 15, 14, 8, 20]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"
ws.freeze_panes = 'A2'
wb.save('客户清单.xlsx')
```

### 数据排查表（条件格式）

```python
from openpyxl.formatting.rule import CellIsRule
red_fill = PatternFill('solid', fgColor='FFC7CE')
green_fill = PatternFill('solid', fgColor='C6EFCE')
ws.conditional_formatting.add('H2:H1000',
    CellIsRule(operator='equal', formula=['"异常"'], fill=red_fill))
ws.conditional_formatting.add('H2:H1000',
    CellIsRule(operator='equal', formula=['"正常"'], fill=green_fill))
```

### 接口梳理表（数据验证）

```python
from openpyxl.worksheet.datavalidation import DataValidation
dv = DataValidation(type="list", formula1='"GET,POST,PUT,DELETE,PATCH"')
ws.add_data_validation(dv)
dv.add('C2:C500')
```

## 质量要求

- **零公式错误**：交付前必须 `recalc.py` 验证，`#REF!` `#DIV/0!` `#VALUE!` `#NAME?` 一个不留
- **模板优先**：修改已有文件时完全沿用原有格式和规范，不强加默认样式

## 参考文档

- [openpyxl API 速查](references/openpyxl-api.md) -- 创建/读取/写入/格式化/公式/recalc 输出解读
- [公式规范与财务模型标准](references/formula-standards.md) -- 公式规范、色彩规范、数字格式、错误防范清单
