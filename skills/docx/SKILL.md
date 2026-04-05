---
name: docx
description: "Word 文档生成器。用 python-docx 创建结构化文档（PRD、投标书、技术规范、报告）。当用户说'写个文档'、'生成Word'、'写报告'、'做投标书'时触发。Also triggers on: create document, Word file, generate report, write proposal."
argument-hint: "[文档类型:PRD/报告/投标书] [主题]"
allowed-tools: Bash(python*), Read
metadata:
  author: <YOUR_NAME>
  version: 1.0.0
  category: document-generation
---

# DOCX Creation Skill

用 python-docx 生成专业 .docx 文件。

## 依赖

```bash
pip install python-docx
```

系统需安装中文字体（Noto Sans CJK SC、Noto Serif CJK SC 或同类）。

## 工作流

1. **分析需求** -- 明确文档类型和结构
2. **选择模板** -- 选对应文档结构
3. **生成 Python 脚本** -- 用 python-docx 构建
4. **运行验证** -- 执行脚本，检查输出

## 字体规范（中文企业）

| 用途 | 字体 | 字号 |
|------|------|------|
| 文档标题 | Noto Sans CJK SC Bold | 22pt，居中 |
| 一级标题 | Noto Sans CJK SC Bold | 16pt |
| 二级标题 | Noto Sans CJK SC Bold | 14pt |
| 三级标题 | Noto Sans CJK SC Bold | 12pt |
| 正文 | Noto Serif CJK SC | 12pt（五号） |
| 表格表头 | Noto Sans CJK SC Bold | 11pt |
| 表格正文 | Noto Serif CJK SC | 10.5pt |
| 页脚/注释 | Noto Sans CJK SC | 9pt |

## 页面规范

- A4：21 × 29.7 cm
- 四边页边距：2.5 cm
- 行距：1.5，段后 6pt

## 文档类型与结构

| 文档类型 | 标准结构 |
|---------|---------|
| 投标书 | 封面→目录→公司概述→技术方案→实施计划→项目团队→报价→售后→附件 |
| PRD | 文档信息→需求背景→用户故事→功能需求→非功能需求→数据要求→接口规范→验收标准 |
| 接口文档 | 文档信息→系统概述→接口清单→接口详情→错误码→附录 |
| 技术规范 | 概述→架构设计→模块说明→数据模型→部署说明→运维规范 |
| 正式报告 | 封面→执行摘要→正文→结论→建议→附录 |

## 中文字体关键注意

python-docx 必须同时设置 `w:eastAsia` 属性，中文才能正确渲染：
```python
run.font.name = 'Noto Sans CJK SC'
run.element.rPr.rFonts.set(qn('w:eastAsia'), 'Noto Sans CJK SC')
```
缺少此属性会回退到 SimSun 等系统默认字体。

## 代码规范

- 最简 Python
- 每个文档开头调用 `setup_styles(doc)`
- 所有中文 run 都设置 `w:eastAsia` 字体
- 章节结构用常量/列表存储，便于修改
- 输出文件名用描述性中文名

## References

- 模板与规范速查：[references/template-guide.md](references/template-guide.md)
- python-docx API 代码示例（文档模板/表格辅助函数）：[references/docx-api.md](references/docx-api.md)
