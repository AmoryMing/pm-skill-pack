# Word 文档模板规范

## 支持的文档类型

| 文档类型 | 触发词 | 典型场景 |
|---------|--------|---------|
| **PRD / 需求文档** | "写需求文档"、"做PRD" | 产品功能需求描述 |
| **投标书** | "写投标书"、"做标书" | 项目投标响应文件 |
| **技术规范** | "写技术方案"、"写接口文档" | 系统架构、API规范 |
| **正式报告** | "写报告"、"做分析报告" | 调研报告、分析报告 |
| **接口文档** | "写接口说明"、"API文档" | REST API 规范文件 |

---

## 页面设置（所有类型通用）

- 纸张：A4（21cm × 29.7cm）
- 上下左右边距：各 2.5cm
- 行间距：1.5 倍
- 段后间距：6pt

---

## 字体规范

| 层级 | 字体 | 字号 | 样式 | 颜色 |
|------|------|------|------|------|
| 文档主标题 | 黑体（Noto Sans CJK SC Bold） | 22pt | Bold，居中 | #333333 |
| 一级标题 Heading 1 | 黑体（Noto Sans CJK SC Bold） | 16pt | Bold | #2E5090 |
| 二级标题 Heading 2 | 黑体（Noto Sans CJK SC Bold） | 14pt | Bold | #2E5090 |
| 三级标题 Heading 3 | 黑体（Noto Sans CJK SC Bold） | 12pt | Bold | #2E5090 |
| 正文 | 宋体（Noto Serif CJK SC） | 11pt（五号） | Regular | #333333 |
| 表格表头 | 黑体（Noto Sans CJK SC Bold） | 11pt | Bold | #FFFFFF |
| 表格内容 | 宋体（Noto Serif CJK SC） | 10.5pt | Regular | #333333 |
| 页脚/注释 | Noto Sans CJK SC | 9pt | Regular | #666666 |
| 代码块 | Noto Sans Mono CJK SC | 10pt | Regular | #333333 |

**重要：** python-docx 操作中文字体必须同时设置 `w:eastAsia`，否则中文回退 SimSun：

```python
run.font.name = 'Noto Sans CJK SC'
run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')
```

---

## 各文档类型标准结构

### 1. PRD / 需求文档

```
文档信息表（版本/作者/日期/状态）
├── 1. 需求背景
│   ├── 1.1 业务背景
│   └── 1.2 目标与收益
├── 2. 用户故事 / 使用场景
├── 3. 功能需求
│   ├── 3.1 功能点清单（表格：编号/名称/优先级/描述/验收标准）
│   └── 3.2 功能详述（逐点展开）
├── 4. 非功能需求
│   ├── 4.1 性能要求（响应时间、并发量）
│   ├── 4.2 安全要求
│   └── 4.3 兼容性要求
├── 5. 数据需求
├── 6. 接口规范（概述）
├── 7. 验收标准
└── 附录：变更记录
```

文档信息表结构（4行4列）：

| 文档名称 | XX功能需求文档 | 版本 | V1.0 |
| 作者 | <YOUR_NAME> | 日期 | 2026-03-xx |
| 审核人 |  | 审核日期 |  |
| 状态 | 草稿 | 密级 | 内部 |

### 2. 投标书

```
封面（项目名称/投标单位/日期）
页码断页
目录
├── 一、公司概述
│   ├── 1.1 公司简介
│   └── 1.2 资质与案例
├── 二、技术方案
│   ├── 2.1 系统架构
│   ├── 2.2 核心功能
│   └── 2.3 技术选型
├── 三、实施计划
│   ├── 3.1 项目里程碑（表格）
│   └── 3.2 交付物清单
├── 四、项目团队
│   └── 人员配置表（姓名/职务/职责/工作量）
├── 五、报价清单
│   └── 分项报价表
├── 六、售后服务
└── 七、附件
```

里程碑表列：`阶段 | 时间 | 交付物 | 负责人`

### 3. 接口说明文档

```
文档信息表
├── 1. 系统概述
├── 2. 接口概览（汇总表格）
│   列：接口编号 | 接口名称 | 请求方式 | 路径 | 说明
├── 3. 接口详情（每个接口一个 Heading 2）
│   ├── 请求方式、路径、鉴权
│   ├── 请求参数表（参数名/类型/必填/默认值/说明）
│   ├── 响应示例（代码块）
│   └── 错误码（局部）
├── 4. 全局错误码
│   列：错误码 | 含义 | 处理建议
└── 附录：数据字典
```

### 4. 技术规范 / 方案文档

```
封面或文档信息表
├── 1. 背景与目标
├── 2. 系统架构
│   ├── 2.1 架构概述
│   └── 2.2 模块说明表（模块名/职责/技术/依赖）
├── 3. 详细设计
│   ├── 3.1 数据模型
│   ├── 3.2 核心流程（步骤列表）
│   └── 3.3 关键算法/策略
├── 4. 部署方案
├── 5. 性能与容量规划
├── 6. 风险与应对
└── 7. 变更记录
```

### 5. 正式报告（调研/分析）

```
封面
摘要（Executive Summary，200-300字）
目录
├── 1. 研究背景
├── 2. 研究方法
├── 3. 主要发现
│   ├── 3.1 发现一
│   ├── 3.2 发现二
│   └── ...
├── 4. 分析与结论
├── 5. 建议
└── 参考资料
```

---

## 表格设计标准

### 表格表头样式

- 背景色：深蓝 #2E5090
- 文字：白色 #FFFFFF，11pt Bold，居中
- 使用 `OxmlElement('w:shd')` 设置背景色

### 数据行样式

- 文字：10.5pt，宋体，左对齐（数字右对齐）
- 奇偶行不强制交替（Word 中实现成本高，可选）
- 列宽按内容调整：ID列 2cm，描述列 6cm

### 常用列宽参考

| 列类型 | 推荐宽度 |
|--------|---------|
| 编号/序号 | 1.5-2cm |
| 名称/标题 | 4-6cm |
| 描述/说明 | 6-8cm |
| 状态/类型 | 2-3cm |
| 日期 | 3cm |
| 负责人 | 3cm |

---

## 封面设计标准

投标书/正式报告封面排版：

```
（空白 -- 约 120pt 段前距）
项目名称（28pt Bold 居中）
（空白 40pt）
投标单位：XXXX（16pt 居中）
日期：2026年3月（14pt 居中）
```

---

## 页眉页脚规范

**页眉：**
- 左侧：文档名称，9pt，灰色 #666666
- 右侧：公司名称或项目代号（可选）
- 下边框：0.5pt 细线

**页脚：**
- 居中：第 X 页 / 共 Y 页，9pt
- 或右对齐：页码数字

python-docx 页眉设置：

```python
from docx.oxml.ns import qn
section = doc.sections[0]
header = section.header
header_para = header.paragraphs[0]
header_para.text = "文档名称"
header_para.style.font.size = Pt(9)
header_para.style.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
```

---

## python-docx 常用代码速查

### 初始化文档

```python
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)
```

### 设置样式

```python
def setup_styles(doc):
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

### 添加中文段落

```python
p = doc.add_paragraph('正文内容')
run = p.runs[0]
run.font.name = 'Noto Serif CJK SC'
run.font.size = Pt(11)
run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Serif CJK SC')
```

### 添加表格并设置表头

```python
from docx.oxml import OxmlElement

def style_table_header(table, bg_color='2E5090'):
    for cell in table.rows[0].cells:
        shading = OxmlElement('w:shd')
        shading.set(qn('w:fill'), bg_color)
        cell._tc.get_or_add_tcPr().append(shading)
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(11)
                run.font.name = 'Noto Sans CJK SC'
                run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')
```

### 分页符

```python
doc.add_page_break()
```

### 保存

```python
doc.save('文档名称.docx')
```

### 验证

```bash
python -c "from docx import Document; d = Document('output.docx'); print(f'{len(d.paragraphs)} paragraphs')"
soffice --headless --convert-to pdf output.docx
```
