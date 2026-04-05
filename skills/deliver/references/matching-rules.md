# 工作 → Issue 匹配规则

## 核心原则

**工时只挂"非自建 Issue"**：即 author.id != 411（非<YOUR_NAME>创建）的任务。
当前所有非自建 Issue 均由 **薛泓涛 rd (id=314)** 创建，项目为 **AI/机器学习(106)**。

---

## 第一层：Issue 任务树（薛泓涛创建，截止 2026-04-03）

### 主任务
| Issue | Subject | 状态 |
|-------|---------|------|
| **#183971** | 产品智能体闭环 | 反馈 |

### 子任务（6 大方向）

| 方向 | 父Issue | 子Issue列表 |
|------|---------|------------|
| **需求发布智能体** | #184014 | #184595(场景梳理) #184596(MCP/Skill清单) #184597(方案文档) #184598(评审修订) #184599(终版归档) |
| **文档类智能体** | #184015 | #184600(PPT) #184601(Word) #184602(Excel) #184603(效果对比) #184604(Demo材料) |
| **流程图智能体** | #184016 | #184605(流程图梳理) #184606(任务规划) #184607(Vibe Coding Demo) #184608(测试优化) #184609(总结文档) |
| **AI汇报智能体** | #184017 | #184610(场景分析) #184611(模板对接) #184612(Demo开发) #184613(演示反馈) #184614(方案文档) |
| **Skill说明书** | #184018 | #184615(MCP说明书) #184616(Skill教程) #184617(快速入门) #184618(内部评审) |
| **培训与需求文档** | #184019 | #184619(需求模板) #184620(需求文档) #184621(培训材料) #184622(培训执行) #184623(终版归档) |

---

## 第二层：工作内容 → Issue 映射

### 按目录匹配

| 目录/文件模式 | 映射到 Issue | 理由 |
|-------------|-------------|------|
| `.claude/skills/geo-content/` | #184596 MCP/Skill能力清单 | Skill 体系建设 |
| `.claude/skills/deliver/` | #184596 MCP/Skill能力清单 | Skill 体系建设 |
| `.claude/skills/brief/` | #184610 AI汇报场景分析 | 汇报智能体 |
| `.claude/skills/pptx/` | #184600 PPT智能体 | 文档类智能体 |
| `.claude/skills/docx/` | #184601 Word智能体 | 文档类智能体 |
| `.claude/skills/xlsx/` | #184602 Excel智能体 | 文档类智能体 |
| `.claude/skills/drawio-diagram/` | #184605 流程图梳理 | 流程图智能体 |
| `.claude/skills/pm-agent/` | #184018 Skill说明书 | PM智能体主控 |
| `.claude/skills/scout/` | #184607 Vibe Coding Demo | 创新Demo |
| `.claude/skills/*/` | #184596 MCP/Skill能力清单 | 通用Skill开发 |
| `vault/1-knowledge/project/seogeo/` | #184596 MCP/Skill能力清单 | GEO内容=Skill产出 |
| `vault/1-knowledge/project/ai-intel-hub/` | #184607 Vibe Coding Demo | 情报面板Demo |
| `vault/1-knowledge/project/bizradar/` | #184607 Vibe Coding Demo | 商机雷达Demo |
| `vault/1-knowledge/project/worklog/` | #184596 MCP/Skill能力清单 | 自动化基础设施 |
| `vault/1-knowledge/opportunity/` | #184596 MCP/Skill能力清单 | 商机调研 |
| `vault/1-knowledge/competitor/` | #184596 MCP/Skill能力清单 | 竞品调研 |
| `vault/` (其他) | #183971 产品智能体闭环(总) | 知识库建设 |
| `infra/scripts/redmine*` | #184596 MCP/Skill能力清单 | Redmine工具链 |
| `infra/scripts/delivery*` | #184596 MCP/Skill能力清单 | 交付自动化 |
| `infra/kanban/` | #184607 Vibe Coding Demo | 看板Demo |

### 按关键词匹配

| 关键词 | 映射到 Issue |
|--------|-------------|
| GEO, 软文, SEO, 投放 | #184596 MCP/Skill能力清单 |
| Scout, 情报, CBinsights, 商机 | #184607 Vibe Coding Demo |
| OpenClaw, 爬虫, 飞书 | #184596 MCP/Skill能力清单 |
| Amory, PM智能体, 数字替身 | #184018 Skill说明书 |
| 汇报, brief, 周报 | #184610 AI汇报场景分析 |
| PPT, 演示文稿 | #184600 PPT智能体 |
| Word, docx, 文档生成 | #184601 Word智能体 |
| Excel, xlsx, 表格 | #184602 Excel智能体 |
| drawio, 流程图, 架构图 | #184605 流程图梳理 |
| Skill, MCP, 能力清单 | #184596 MCP/Skill能力清单 |
| 培训, 教程 | #184621 培训材料 |
| Demo, 演示 | #184607 Vibe Coding Demo |
| 需求发布, requirement | #184595 需求发布场景梳理 |
| 知识库, vault, obsidian | #183971 产品智能体闭环(总) |
| 论坛, discourse, 最佳实践 | #184616 Skill使用教程 |
| autoresearch, 深度解读 | #184596 MCP/Skill能力清单 |

---

## 第三层：活动类型判断

| 工作特征 | activity_id | 名称 |
|---------|-------------|------|
| 方案设计、架构、调研、文档、Skill设计、软文策略 | 8 | 设计 |
| 代码编写、脚本、调试、重构、面板开发、Demo | 9 | 开发 |
| 测试、验证、QA、基线测试 | 10 | 测试 |
| 沟通、评审、需求整理、Bug修复、培训、论坛 | 14 | 支持 |

---

## 兜底规则

如果以上都匹配不到：
1. 尝试挂到最近更新的父任务（#184014-#184019）
2. 实在不行挂 **#183971 产品智能体闭环（总任务）**
3. **绝不自建新 Issue 来挂工时**
