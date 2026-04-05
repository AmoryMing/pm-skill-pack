---
name: pptx
description: "PPT 生成器。用 python-pptx 创建专业演示文稿。当用户说'做个PPT'、'做演示文稿'、'准备汇报PPT'时触发。Also triggers on: create presentation, PowerPoint, slide deck, make slides."
argument-hint: "[主题或内容描述]"
allowed-tools: Bash(python*), Read
metadata:
  author: <YOUR_NAME>
  version: 1.0.0
  category: document-generation
---

# PPTX Creation Skill

用 python-pptx 生成专业 .pptx 文件。面向中文企业场景：产品评审、项目汇报、技术架构、数据报告。

## 依赖

```bash
pip install python-pptx
```

系统需安装中文字体（Noto Sans CJK SC 或同类）。

## 工作流

1. **分析内容** -- 明确需要哪些幻灯片
2. **选择布局** -- 按内容类型选页面结构
3. **生成 Python 脚本** -- 用 python-pptx 构建
4. **运行验证** -- 执行脚本，LibreOffice 检查输出

## 字体规范（中文商务）

| 用途 | 字体 | 字号 |
|------|------|------|
| 标题 | Noto Sans CJK SC Bold | 28-32pt |
| 副标题 | Noto Sans CJK SC | 18-20pt |
| 正文 | Noto Sans CJK SC | 14-16pt |
| 注释 | Noto Sans CJK SC | 10-12pt |
| 代码 | Noto Sans Mono CJK SC | 12pt |

## 页面尺寸

- 默认 16:9 宽屏：13.33 × 7.5 英寸
- 所有尺寸用 Inches 或 Emu

## 演示结构规范

**标准商务汇报（10-15页）**
1. 标题页
2. 目录/概览
3. 背景/上下文（1-2页）
4. 主体内容（5-8页，每页一个核心信息）
5. 总结/结论
6. 下一步 / Q&A

**产品评审模板**
1. 标题：产品名 + 评审周期
2. 执行摘要：3-5 个核心指标
3. 目标完成情况：表格或图表
4. 功能交付：已上线内容
5. 质量指标：Bug、测试覆盖
6. 用户反馈：关键发现
7. 下季度计划
8. 风险与依赖

**技术架构演示**
1. 标题
2. 系统总览（高层架构描述）
3. 组件架构（模块表格）
4. 数据流（分步骤）
5. API 设计（端点表格）
6. 部署架构
7. 性能目标
8. 时间线

## 代码规范

- 最简 Python，不写冗余注释
- 用辅助函数避免跨页重复
- 颜色/字体定义统一放脚本顶部常量
- 输出文件名用描述性中文名

## References

- 布局与设计规范：[references/layout-guide.md](references/layout-guide.md)
- python-pptx API 代码示例（幻灯片模板/图表/辅助函数）：[references/pptx-api.md](references/pptx-api.md)
