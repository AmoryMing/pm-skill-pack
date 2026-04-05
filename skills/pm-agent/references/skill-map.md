# Skill 映射表

## 编排层 vs 原子层

- **pm-agent（编排层）**：接收任意 PM 输入，判断类型，自动组合调用原子 skill
- **原子 skill**：每个只做一件事，被编排层按需调用

pm-agent 不重复原子层的功能，只负责路由和串联。

## 需要做什么 → 调用什么

| 需要做什么 | 调用什么 | 一句话说明 |
|-----------|---------|-----------|
| 挖掘用户需求 | `/jtbd-analysis` | 用 Jobs-to-be-Done 框架分析三层需求、痛点与收益 |
| 映射机会和方案 | `/opportunity-tree` | 从业务目标出发，构建机会方案树（OST） |
| 写 PRD | `/write-prd` | 从想法或文档生成 8 段式 PRD |
| 排优先级 | `/prioritize` | 根据产品阶段推荐排序框架（ICE/RICE/MoSCoW） |
| 风险分析 | `/pre-mortem` | 假设失败，识别 Tigers/Paper Tigers/Elephants |
| 拆用户故事 | `/user-stories` | 按 3C+INVEST 标准拆成带验收标准的用户故事 |
| 产品发现 | `/discover` | 从发散思维到聚焦验证的端到端发现流程 |
| 产品策略 | `/strategy` | 构建 9 段式完整产品策略画布 |
| 用户旅程 | `/journey-map` | 可视化用户从认知到忠诚的全阶段旅程地图 |
| 文档拆解 | `requirement-analysis` skill | 将需求文档拆解为开发可直接动手的功能点清单 |
| 发布 Redmine | `redmine-publish` skill | 统一写入入口：Issue 创建 + 工时登记 + 状态更新 |
| 项目跟踪 | `project-tracker` skill | Redmine 只读查询，生成状态报告和行动建议 |
| 画流程图 | `drawio-diagram` skill | 生成 .drawio 文件并转 PNG，支持 20+ 图表类型 |
| 生成报告 PPT | `pptx` skill | 用 python-pptx 创建专业演示文稿 |
| 生成报告 Word | `docx` skill | 用 python-docx 创建结构化文档 |
| 做数据表 | `xlsx` skill | 用 openpyxl 处理 Excel，支持公式和可视化 |
| 调研 | `/research` skill | 搜集权威信息源，给出明确的做/不做判断 |
| 汇报 | `/brief` skill | 自动采集 Git/Redmine/Kanban 数据，产出提词稿和图表 |
| 产品企划 | `/product-pitch` skill | 完整商业论证：为什么做、凭什么赢、能不能赚钱 |
| GEO 软文 | `/geo-content` skill | 适配豆包/千问等 AI 搜索引擎的优化软文 |
| 写软文 | `/geo-content` skill | 同上 |
