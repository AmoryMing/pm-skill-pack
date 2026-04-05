---
name: skill-optimizer
description: "Skill 优化器。用 Karpathy 实验循环 + Anthropic 最佳实践 + 用户旅程设计，系统化优化任何 Skill。当用户说'优化技能'、'改进skill'、'skill不好用'、'怎么让skill更好'时触发。Also triggers on: optimize skill, improve skill, skill audit, skill review."
argument-hint: "[skill名称]"
allowed-tools: Read, Write, Grep, Glob, Edit, Bash
metadata:
  author: <YOUR_NAME>
  version: 1.0.0
  category: meta-skill
---

# Skill 优化器

系统化优化任何 Skill 的通用方法论。四条优化路径，各解决不同问题：

| 路径 | 解决什么 | 来源 | 触发时机 |
|------|---------|------|---------|
| **结构优化** | Skill 文件怎么组织、上下文怎么分配 | Thariq/Anthropic | Skill 初建或重构时 |
| **测试迭代** | 改了 Skill 效果变好还是变差 | Karpathy/autoresearch | 每次修改后 |
| **用户体验** | 用户能不能顺畅使用、知道怎么说 | 用户旅程设计 | 用户反馈"不好用"时 |
| **领域补盲** | Skill 覆盖了真实任务的全部环节吗 | 常识 + 调研 | 发现产出"少了什么"时 |

## 先读参考材料

- 结构最佳实践: `references/best-practices.md`（Anthropic 内部数百个 Skill 的实战经验）
- 测试优化方法论: `references/test-optimize-loop.md`（Karpathy autoresearch 的 Skill 版本）
- 用户体验检查清单: `references/user-experience.md`（用户旅程 + 反馈收集）
- 领域补盲方法: `references/domain-gap-analysis.md`（用真实流程审视 Skill 覆盖面）

## 运行流程

### Phase 1: 诊断（读现有 Skill）

1. 读目标 Skill 的所有文件
2. 按以下维度打分（每项 0-10）：

| 维度 | 检查什么 | 满分标准 |
|------|---------|---------|
| **结构** | 是否文件夹结构？有 gotchas/examples/templates？ | 完整的 Progressive Disclosure |
| **Gotchas** | 有独立的避坑文件？条目具体可操作？ | 5+ 条来自真实失败的 Gotcha |
| **反直觉信息** | 内容是否聚焦 Claude 不知道的？ | 无通用知识重复 |
| **用户旅程** | 有"你可以说"引导？有反馈收集？ | 完整的首次使用→熟练使用路径 |
| **验证** | 有自动检查产出质量的机制？ | 检查清单或验证脚本 |
| **测试基线** | 有 test cases + 评分标准？ | 3+ 测试用例 + 量化评分 |

3. 输出诊断报告：每项得分 + 改进建议

### Phase 2: 优化（按优先级改）

按 ROI 从高到低执行：

1. **补用户旅程**（投入最小，体验提升最大）
   - 加"你可以说"示例（3-5 个典型用法）
   - 加"我会做什么"能力声明
   - 加反馈收集触发点

2. **提取 Gotchas**（信号密度最高）
   - 翻对话历史/memory 找失败记录
   - 每条写成：错误做法 → 正确做法 → 为什么

3. **拆文件结构**（减少上下文消耗）
   - SKILL.md 只保留流程骨架（<100行）
   - 模板/数据/策略移到 references/
   - 好坏示例移到 examples/

4. **加验证机制**（防止产出质量滑坡）
   - 产出后自动执行检查清单
   - 或写验证脚本 scripts/validate.sh

5. **建测试基线**（量化迭代）
   - 定义 3-5 个测试用例
   - 定义评分标准
   - 跑基线分数

### Phase 3: 验证（跑测试）

1. 用优化后的 Skill 跑所有测试用例
2. 记录分数到实验表
3. 与优化前对比
4. 分数提升 → keep，下降 → 排查原因

## 输出格式

```
## [Skill名] 优化报告

### 诊断得分
| 维度 | 得分 | 改进空间 |
|------|------|---------|
| 结构 | ?/10 | ... |
| Gotchas | ?/10 | ... |
| 反直觉信息 | ?/10 | ... |
| 用户旅程 | ?/10 | ... |
| 验证 | ?/10 | ... |
| 测试基线 | ?/10 | ... |
| **总分** | **?/60** | |

### 已执行的优化
1. ...
2. ...

### 测试结果
| 测试用例 | 优化前 | 优化后 | 变化 |
|---------|--------|--------|------|

### 后续迭代建议
- ...
```
