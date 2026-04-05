# python-pptx API 代码示例

## 依赖安装

```bash
pip install python-pptx
```

## 颜色常量

```python
COLORS = {
    'primary':    'FF2E5090',  # Deep blue - titles, headers
    'secondary':  'FF4A90E2',  # Medium blue - accents
    'accent':     'FFE74C3C',  # Red - highlights, warnings
    'text_dark':  'FF333333',  # Body text
    'text_light': 'FF666666',  # Secondary text
    'bg_light':   'FFF5F7FA',  # Light background
    'success':    'FF27AE60',  # Green - positive indicators
    'warning':    'FFF39C12',  # Orange - warnings
}
```

## 基础初始化

```python
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)
```

## 幻灯片模板

### 1. 标题页

```python
slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout

# Background
bg = slide.background
fill = bg.fill
fill.solid()
fill.fore_color.rgb = RGBColor(0x2E, 0x50, 0x90)

# Title
txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.33), Inches(1.5))
tf = txBox.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Presentation Title"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
p.font.name = 'Noto Sans CJK SC'
p.alignment = PP_ALIGN.CENTER

# Subtitle
txBox2 = slide.shapes.add_textbox(Inches(1), Inches(4.2), Inches(11.33), Inches(1))
tf2 = txBox2.text_frame
p2 = tf2.paragraphs[0]
p2.text = "Subtitle - Date - Author"
p2.font.size = Pt(18)
p2.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
p2.font.name = 'Noto Sans CJK SC'
p2.alignment = PP_ALIGN.CENTER
```

### 2. 章节标题页

```python
slide = prs.slides.add_slide(prs.slide_layouts[6])

# Left accent bar
shape = slide.shapes.add_shape(
    1, Inches(0), Inches(0), Inches(0.3), Inches(7.5))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(0x2E, 0x50, 0x90)
shape.line.fill.background()

# Section number + title
txBox = slide.shapes.add_textbox(Inches(1), Inches(2.8), Inches(10), Inches(2))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "01"
p.font.size = Pt(48)
p.font.bold = True
p.font.color.rgb = RGBColor(0x2E, 0x50, 0x90)
p.font.name = 'Noto Sans CJK SC'

p2 = tf.add_paragraph()
p2.text = "Section Title"
p2.font.size = Pt(28)
p2.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
p2.font.name = 'Noto Sans CJK SC'
```

### 3. 内容页（标题 + 要点）

```python
slide = prs.slides.add_slide(prs.slide_layouts[6])

# Title bar
shape = slide.shapes.add_shape(
    1, Inches(0), Inches(0), Inches(13.33), Inches(1.2))
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(0x2E, 0x50, 0x90)
shape.line.fill.background()

txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.2), Inches(11), Inches(0.8))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "Slide Title"
p.font.size = Pt(24)
p.font.bold = True
p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
p.font.name = 'Noto Sans CJK SC'

# Bullet points
txBox2 = slide.shapes.add_textbox(Inches(1), Inches(1.8), Inches(11), Inches(5))
tf2 = txBox2.text_frame
tf2.word_wrap = True

bullets = ["First key point description", "Second key point with details", "Third point"]
for i, text in enumerate(bullets):
    p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
    p.text = text
    p.font.size = Pt(16)
    p.font.name = 'Noto Sans CJK SC'
    p.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    p.space_after = Pt(12)
    p.level = 0
```

### 4. 两栏布局

```python
slide = prs.slides.add_slide(prs.slide_layouts[6])
# Add title bar (same as above)...

# Left column
left_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(5.5), Inches(5))
# Right column
right_box = slide.shapes.add_textbox(Inches(7), Inches(1.8), Inches(5.5), Inches(5))
```

### 5. 表格页

```python
from pptx.util import Inches, Pt

slide = prs.slides.add_slide(prs.slide_layouts[6])
# Add title bar...

rows, cols = 5, 4
table_shape = slide.shapes.add_table(rows, cols, Inches(1), Inches(1.8), Inches(11), Inches(4.5))
table = table_shape.table

# Header row styling
for col_idx in range(cols):
    cell = table.cell(0, col_idx)
    cell.text = f"Header {col_idx+1}"
    for paragraph in cell.text_frame.paragraphs:
        paragraph.font.size = Pt(14)
        paragraph.font.bold = True
        paragraph.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        paragraph.font.name = 'Noto Sans CJK SC'
    cell.fill.solid()
    cell.fill.fore_color.rgb = RGBColor(0x2E, 0x50, 0x90)

# Data rows with alternating colors
for row_idx in range(1, rows):
    for col_idx in range(cols):
        cell = table.cell(row_idx, col_idx)
        cell.text = f"Data {row_idx},{col_idx}"
        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(12)
            paragraph.font.name = 'Noto Sans CJK SC'
        if row_idx % 2 == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(0xF5, 0xF7, 0xFA)
```

### 6. 图表页

```python
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

slide = prs.slides.add_slide(prs.slide_layouts[6])

chart_data = CategoryChartData()
chart_data.categories = ['Q1', 'Q2', 'Q3', 'Q4']
chart_data.add_series('Product A', (19.2, 21.4, 16.7, 28.3))
chart_data.add_series('Product B', (12.5, 18.3, 22.1, 15.8))

chart_frame = slide.shapes.add_chart(
    XL_CHART_TYPE.COLUMN_CLUSTERED,
    Inches(1), Inches(1.8), Inches(11), Inches(5),
    chart_data)

chart = chart_frame.chart
chart.has_legend = True
chart.legend.include_in_layout = False
plot = chart.plots[0]
plot.has_data_labels = True
data_labels = plot.data_labels
data_labels.font.size = Pt(10)
data_labels.font.name = 'Noto Sans CJK SC'
```

## 图表类型选择规则

| 数据模式 | 图表类型 | 适用场景 |
|---|---|---|
| 分类对比 | COLUMN_CLUSTERED | 3-8 个类目并排对比 |
| 时间趋势 | LINE | 时间序列变化 |
| 构成比例 | PIE | 整体中各部分（最多6块） |
| 排名 | BAR_CLUSTERED | 横向柱状，类目名称较长时 |
| 双指标 | COLUMN_CLUSTERED + LINE | 收入（柱）+ 增长率（线） |
| 分布 | XY_SCATTER | 两变量相关性 |

## 辅助函数

```python
def add_title_bar(slide, title_text):
    """Add standard blue title bar to a slide."""
    shape = slide.shapes.add_shape(
        1, Inches(0), Inches(0), Inches(13.33), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0x2E, 0x50, 0x90)
    shape.line.fill.background()

    txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.2), Inches(11), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    p.font.name = 'Noto Sans CJK SC'
    return txBox

def add_bullets(slide, items, left=1, top=1.8, width=11, height=5, font_size=16):
    """Add bullet point list to a slide."""
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, text in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = Pt(font_size)
        p.font.name = 'Noto Sans CJK SC'
        p.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        p.space_after = Pt(12)
    return txBox

def add_page_number(slide, num, total=None):
    """Add page number to bottom right."""
    text = f"{num}/{total}" if total else str(num)
    txBox = slide.shapes.add_textbox(Inches(12), Inches(7), Inches(1), Inches(0.4))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(10)
    p.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    p.font.name = 'Noto Sans CJK SC'
    p.alignment = PP_ALIGN.RIGHT
```

## 验证

```bash
# 转 PDF 做视觉检查
soffice --headless --convert-to pdf output.pptx
# 或验证文件有效
python -c "from pptx import Presentation; p = Presentation('output.pptx'); print(f'{len(p.slides)} slides')"
```
