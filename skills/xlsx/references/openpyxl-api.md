# openpyxl API 速查

## 创建与保存

```python
from openpyxl import Workbook
wb = Workbook()
sheet = wb.active
wb.save('output.xlsx')
```

## 读取与加载

```python
from openpyxl import load_workbook

wb = load_workbook('existing.xlsx')           # 保留公式
wb = load_workbook('file.xlsx', data_only=True)  # 读取计算值（公式丢失）
wb = load_workbook('file.xlsx', read_only=True)  # 只读大文件
sheet = wb.active                              # 活跃工作表
sheet = wb['SheetName']                        # 按名称
```

> **警告**：用 `data_only=True` 打开后再保存，公式永久替换为值。

## 工作表操作

```python
for name in wb.sheetnames:
    ws = wb[name]

new_ws = wb.create_sheet('NewSheet')
sheet.insert_rows(2)     # 在第2行插入
sheet.delete_cols(3)     # 删除第3列
```

## 写入数据

```python
sheet['A1'] = 'Hello'
sheet['B2'] = '=SUM(A1:A10)'   # 公式用字符串
sheet.append(['Row', 'of', 'data'])

# 按坐标
sheet.cell(row=1, column=1, value='data')
```

## 格式化

```python
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# 字体
sheet['A1'].font = Font(bold=True, color='FF0000', name='Noto Sans CJK SC', size=11)

# 填充
sheet['A1'].fill = PatternFill('solid', fgColor='FFFF00')
sheet['A1'].fill = PatternFill('solid', fgColor='2E5090')  # 深蓝表头

# 对齐
sheet['A1'].alignment = Alignment(horizontal='center', vertical='center')

# 边框
thin = Side(style='thin')
sheet['A1'].border = Border(left=thin, right=thin, top=thin, bottom=thin)

# 列宽 / 行高
sheet.column_dimensions['A'].width = 20
sheet.row_dimensions[1].height = 25

# 冻结行
sheet.freeze_panes = 'A2'

# 自动筛选
sheet.auto_filter.ref = "A1:E1"
```

## 条件格式

```python
from openpyxl.formatting.rule import CellIsRule

red_fill = PatternFill('solid', fgColor='FFC7CE')
green_fill = PatternFill('solid', fgColor='C6EFCE')
sheet.conditional_formatting.add('H2:H1000',
    CellIsRule(operator='equal', formula=['"异常"'], fill=red_fill))
sheet.conditional_formatting.add('H2:H1000',
    CellIsRule(operator='equal', formula=['"正常"'], fill=green_fill))
```

## 数据验证

```python
from openpyxl.worksheet.datavalidation import DataValidation

dv = DataValidation(type="list", formula1='"GET,POST,PUT,DELETE,PATCH"')
sheet.add_data_validation(dv)
dv.add('C2:C500')
```

## pandas 集成

```python
import pandas as pd

df = pd.read_excel('file.xlsx')                        # 默认第一张表
all_sheets = pd.read_excel('file.xlsx', sheet_name=None)  # 全部表 → dict
df = pd.read_excel('file.xlsx', dtype={'id': str})     # 指定类型
df = pd.read_excel('file.xlsx', usecols=['A', 'C'])    # 指定列
df = pd.read_excel('file.xlsx', parse_dates=['date'])  # 日期解析

df.head(); df.info(); df.describe()                    # 探索

df.to_excel('output.xlsx', index=False)
```

## 列号转换

```python
from openpyxl.utils import get_column_letter, column_index_from_string
get_column_letter(64)          # → 'BL'
column_index_from_string('BL') # → 64
```

## recalc.py 用法

```bash
python recalc.py output.xlsx         # 重算并检查错误
python recalc.py output.xlsx 30      # 自定义超时（秒）
```

输出 JSON：

```json
{
  "status": "success",
  "total_errors": 0,
  "total_formulas": 42,
  "error_summary": {
    "#REF!": {"count": 2, "locations": ["Sheet1!B5", "Sheet1!C10"]}
  }
}
```

`status` 为 `errors_found` 时，按 `error_summary` 定位修复，再次运行直到 `success`。
