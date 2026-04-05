# Skill 最佳实践（来源：Anthropic Thariq Shihipar, 2026-03）

Anthropic 内部数百个活跃 Skill 的实战总结。

---

## 核心认知

**Skill 不是 Markdown 文件，是完整的文件夹。** 包含脚本、资产、数据、模板等。Agent 可以自主发现、探索和操作。一个精心打磨的 Skill 和一个随手写的 .md 文件，效果天差地别。

**Skill 本质是"可复用的 Context Engineering 单元"** — 把散落在文档、Wiki、Slack 对话、老员工脑子里的知识，变成 Agent 可以直接使用的结构化资产。

---

## 六大分类

每个 Skill 应该只归一类：

| # | 类型 | 说明 | 示例 |
|---|------|------|------|
| 1 | **Library/API Reference** | 教 Claude 正确用某个库/API，含 Gotchas 清单 | Redmine API Skill（含12条 gotcha） |
| 2 | **Product Verification** | 验证产出是否正确，**ROI 最高** | Playwright 截图对比设计稿 |
| 3 | **Code Quality & Review** | 代码规范+审查，可自动化 | ruff.toml + review.sh |
| 4 | **Data & Monitoring** | 连接数据/监控系统，含 Dashboard ID 和查询模板 | Grafana Skill |
| 5 | **Business Process Automation** | 重复流程封装成一条命令 | 发版流程、On-call 交接 |
| 6 | **Framework & Scaffolding** | 生成框架代码/文档模板 | API endpoint 生成器 |

---

## 一个真实的 Skill 长什么样？

以 Anthropic 内部的「内部 API 接入指南」Skill 为例：

```
internal-api-skill/
├── skill.md              # 主指令：何时触发、总体说明
├── gotchas.md            # 避坑指南：已知的 8 个常见错误
├── examples/             # 参考代码片段
│   ├── basic_query.ts
│   └── pagination.ts
├── scripts/              # 可执行脚本
│   └── validate.sh
├── templates/            # 脚手架模板
│   └── new_endpoint.ts
└── data/                 # 配置数据
    └── endpoints.json
```

当 Claude 收到一个使用该 API 的任务时，它不是一次性加载所有文件，而是：
**先读 skill.md 获取概览 → 按需查看 gotchas.md → 如果需要写新代码，参考 examples/**

Thariq 把这种模式叫做 **Progressive Disclosure（渐进式信息披露）** — 不一次性塞满上下文窗口，让 Agent 按需发现。

### 关键设计原则

- skill.md 是入口，控制在 100 行以内
- 把整个文件系统当作上下文工程，告诉 Claude 有哪些资源可用
- scripts/ 可被直接运行验证结果
- templates/ 可被复制修改后使用
- data/ 存放配置数据（ID、端点列表、参数映射等）

---

## 四条黄金实践

### 1. Gotchas 是最高价值内容

> "如果你只能在 Skill 中写一个部分，写 Gotchas。" — Thariq

**差的 Gotcha**：`"注意 API 的参数"` — 太模糊，Claude 无法采取行动
**好的 Gotcha**：`"offset 参数从 1 开始，不是 0。Claude 默认写 offset=0 导致第一页数据重复"` — 具体、可操作

**Gotcha 飞轮效应**：
1. Claude 犯错 → 记录 Gotcha
2. 持续积累 → Skill 越用越准
3. 第 N 周：15 个 Gotchas，成功率从 60% → 95%

### 2. 验证类 Skill 值得重金投入

> "让一个工程师花一整周只做验证类 Skill，是值得的。" — Thariq

- 写完代码后自动运行测试
- 用 Playwright 截图对比 UI 渲染结果
- 对 API 响应做 schema 校验

### 3. 避免过于具体，保留灵活性

**差**：`"创建 React 组件时，必须使用 functional component，必须用 useState"`
**好**：`"团队偏好 functional component 和 hooks。参考 examples/counter.tsx 了解组件风格"`

给 Claude 需要的信息，但给它灵活适应具体情况的空间。

### 4. 聚焦"反直觉"信息

Claude 的训练数据已经覆盖了大量公共知识。重点写它不知道的：
- 你的 API 认证方式和公共 API 不同（用 X-Internal-Token 而非 Bearer）
- 你的 CI 流程有非标准步骤（deploy 前必须先跑 migration check）
- 你的数据库表名用 snake_case 但 ORM 映射用 camelCase

---

## Thariq 的两个判断

> "Using Skills well is a skill issue."
> — 善用 Skills 本身就是一种能力。

> "Skills are the abstraction that all agents will build on."
> — Skills 是所有 Agent 都将构建的抽象层。

**Agent 时代的核心竞争力不在模型本身，而在于你如何组织和工程化给模型的上下文。**
