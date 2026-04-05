# python-docx API 代码示例

## 依赖安装

```bash
pip install python-docx
```

## 页面初始化

```python
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

# A4 页面，标准页边距
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)
```

## 样式初始化

```python
from docx.oxml.ns import qn

def setup_styles(doc):
    """Configure document styles for Chinese enterprise documents."""
    style = doc.styles['Normal']
    style.font.name = 'Noto Serif CJK SC'
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Serif CJK SC')
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

    for level, size in [('Heading 1', 16), ('Heading 2', 14), ('Heading 3', 12)]:
        h = doc.styles[level]
        h.font.name = 'Noto Sans CJK SC'
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0x2E, 0x50, 0x90)
        h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(6)
```

## 文档模板

### 1. 投标书

结构：封面 → 目录 → 公司概述 → 技术方案 → 实施计划 → 项目团队 → 报价 → 售后 → 附件

```python
doc = Document()
setup_styles(doc)

# 封面
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(120)
run = p.add_run("XX项目投标书")
run.font.size = Pt(28)
run.font.bold = True
run.font.name = 'Noto Sans CJK SC'
run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p2.paragraph_format.space_before = Pt(40)
run2 = p2.add_run("投标单位：<YOUR_COMPANY>科技股份有限公司")
run2.font.size = Pt(16)
run2.font.name = 'Noto Sans CJK SC'
run2.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')

p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
run3 = p3.add_run("2026年3月")
run3.font.size = Pt(14)
run3.font.name = 'Noto Sans CJK SC'
run3.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')

doc.add_page_break()

# 内容章节
doc.add_heading('一、公司概述', level=1)
doc.add_paragraph('公司基本情况介绍...')

doc.add_heading('二、技术方案', level=1)
doc.add_heading('2.1 系统架构', level=2)
doc.add_paragraph('系统整体架构设计...')

doc.add_heading('三、实施计划', level=1)
doc.add_heading('3.1 项目里程碑', level=2)

# 里程碑表格
table = doc.add_table(rows=4, cols=4, style='Table Grid')
headers = ['阶段', '时间', '交付物', '负责人']
for i, h in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.size = Pt(11)

doc.save('投标书.docx')
```

### 2. 需求文档（PRD）

结构：文档信息 → 需求背景 → 用户故事/用例 → 功能需求 → 非功能需求 → 数据要求 → 接口规范 → 验收标准

```python
doc = Document()
setup_styles(doc)

# 文档信息表
info_table = doc.add_table(rows=4, cols=4, style='Table Grid')
info_data = [
    ['文档名称', 'XX功能需求文档', '版本', 'V1.0'],
    ['作者', '<YOUR_NAME>', '日期', '2026-03-05'],
    ['审核人', '', '审核日期', ''],
    ['状态', '草稿', '密级', '内部']
]
for r, row_data in enumerate(info_data):
    for c, val in enumerate(row_data):
        cell = info_table.rows[r].cells[c]
        cell.text = val
        if c in (0, 2):
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.bold = True

doc.add_paragraph()  # spacer

doc.add_heading('1. 需求背景', level=1)
doc.add_paragraph('描述需求产生的背景、业务目标和预期收益。')

doc.add_heading('2. 功能需求', level=1)
doc.add_heading('2.1 功能点清单', level=2)

# 需求表格
req_table = doc.add_table(rows=1, cols=5, style='Table Grid')
req_headers = ['编号', '功能名称', '优先级', '描述', '验收标准']
for i, h in enumerate(req_headers):
    cell = req_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for run in p.runs:
            run.font.bold = True

doc.add_heading('3. 非功能需求', level=1)
doc.add_heading('3.1 性能要求', level=2)
doc.add_paragraph('响应时间、并发量、吞吐量等指标。')

doc.add_heading('4. 验收标准', level=1)
doc.add_paragraph('整体验收条件和测试标准。')

doc.save('需求文档.docx')
```

### 3. 接口说明文档

结构：文档信息 → 系统概述 → 接口清单 → 接口详情 → 错误码 → 附录

```python
doc = Document()
setup_styles(doc)

doc.add_heading('接口说明文档', level=0)
doc.add_heading('1. 接口概览', level=1)

# 接口汇总表
api_table = doc.add_table(rows=1, cols=5, style='Table Grid')
api_headers = ['接口编号', '接口名称', '请求方式', '路径', '说明']
for i, h in enumerate(api_headers):
    api_table.rows[0].cells[i].text = h

doc.add_heading('2. 接口详情', level=1)
doc.add_heading('2.1 企业查询接口', level=2)

doc.add_paragraph('请求方式：GET')
doc.add_paragraph('路径：/api/v1/enterprise/search')
doc.add_paragraph('鉴权：Bearer Token')

doc.add_heading('请求参数', level=3)
param_table = doc.add_table(rows=1, cols=5, style='Table Grid')
param_headers = ['参数名', '类型', '必填', '默认值', '说明']
for i, h in enumerate(param_headers):
    param_table.rows[0].cells[i].text = h

doc.add_heading('响应示例', level=3)
code_p = doc.add_paragraph()
code_run = code_p.add_run('{\n  "code": 200,\n  "data": {...}\n}')
code_run.font.name = 'Noto Sans Mono CJK SC'
code_run.font.size = Pt(10)

doc.add_heading('3. 错误码', level=1)
err_table = doc.add_table(rows=1, cols=3, style='Table Grid')
err_headers = ['错误码', '含义', '处理建议']
for i, h in enumerate(err_headers):
    err_table.rows[0].cells[i].text = h

doc.save('接口说明文档.docx')
```

## 表格辅助函数

```python
from docx.oxml import OxmlElement

def style_table_header(table, bg_color='2E5090', text_color='FFFFFF'):
    """Style the first row of a table as header."""
    for cell in table.rows[0].cells:
        shading = OxmlElement('w:shd')
        shading.set(qn('w:fill'), bg_color)
        cell._tc.get_or_add_tcPr().append(shading)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor.from_string(text_color)
                run.font.size = Pt(11)
                run.font.name = 'Noto Sans CJK SC'
                run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')

def add_table_row(table, values):
    """Add a data row to an existing table."""
    row = table.add_row()
    for i, val in enumerate(values):
        row.cells[i].text = str(val)
        for p in row.cells[i].paragraphs:
            for run in p.runs:
                run.font.size = Pt(10.5)
                run.font.name = 'Noto Serif CJK SC'
                run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Serif CJK SC')
    return row
```

## 关键注意事项

### 中文字体处理
python-docx 必须同时设置 `w:eastAsia` 属性，中文才能正确渲染：
```python
run.font.name = 'Noto Sans CJK SC'
run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')
```
缺少 `w:eastAsia` 会回退到 SimSun 等系统默认字体。

### 段落编号
自动编号标题用内置 Heading 样式（python-docx 映射到 Word 大纲编号）。
中文式编号（一、二、三）手动在标题文字前加前缀。

### 表格列宽控制
```python
from docx.shared import Cm
table.columns[0].width = Cm(2)   # 窄 ID 列
table.columns[1].width = Cm(6)   # 宽描述列
```

## 验证

```bash
# 转 PDF 做视觉检查
soffice --headless --convert-to pdf output.docx
# 或验证文件有效
python -c "from docx import Document; d = Document('output.docx'); print(f'{len(d.paragraphs)} paragraphs')"
```
