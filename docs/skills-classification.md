# PM Agent Skills 分类（共 25 个）

从 PM 工作流视角出发，按职能域分为 **6 大类**：

---

## 1. 需求与产品规划（核心产品力）

| Skill | 一句话定位 |
|---|---|
| **requirement-analysis** | 需求拆解 → 可开发的功能点清单 |
| **write-prd** | 从模糊想法 → 开发可直接编码的 PRD |
| **product-pitch** | 商业论证：为什么做、凭什么赢、能不能赚钱 |
| **redmine-publish** | 结构化需求 → 发布到 Redmine Issue |
| **conflict** | 干系人对齐 & 冲突检测（需求/voice 交叉比对） |

---

## 2. 调研与决策支持（信息输入）

| Skill | 一句话定位 |
|---|---|
| **research** | 围绕决策问题搜集信息、算账、给做/不做判断 |
| **ai-industry-intel-digest** | AI 行业情报深度分析（信号评分 → 叙事输出） |
| **scout** | 信息采集器（配置多源爬取：量子位/HN/Reddit 等） |
| **challenge** | 压力测试信念/计划，用历史数据构建反方论证 |
| **emerge** | 从知识库浮现隐藏洞察、矛盾和趋势 |

---

## 3. 项目管理与交付（执行闭环）

| Skill | 一句话定位 |
|---|---|
| **project-tracker** | 项目状态监控（Redmine/Kanban → 报告/里程碑/行动） |
| **deliver** | 每日交付管道（工作日志+Git → 匹配 Issue → 提交工时） |
| **brief** | 工作汇报生成（多源采集 → 提词稿 + 总览图） |
| **pm-lens** | 把技术发现/实验结果转化为产品提案 + 汇报图解 |

---

## 4. 文档与内容生产（交付物输出）

| Skill | 一句话定位 |
|---|---|
| **docx** | Word 文档生成（PRD/投标书/技术规范/报告） |
| **pptx** | PPT 演示文稿生成（中文企业场景） |
| **xlsx** | Excel 处理（公式/格式化/数据可视化） |
| **drawio-diagram** | 20+ 类型图表生成（流程图/架构图/ER 图等） |
| **geo-content** | GEO 软文批量生成 & 投放策略 |

---

## 5. 协作与知识沉淀（团队协同）

| Skill | 一句话定位 |
|---|---|
| **capture** | 对话沉淀器（决策/洞察/经验 → 落盘到 vault） |
| **discourse-forum** | 内部论坛交互（发帖/回帖/社交互动） |
| **web-recorder** | Web 教程视频自动生成（Playwright 录屏 + AI 配音） |

---

## 6. 元能力 & 系统级（自我进化）

| Skill | 一句话定位 |
|---|---|
| **pm-agent** | 数字替身总调度（自动路由到最佳 Skill 链） |
| **skill-optimizer** | Skill 优化器（诊断 → 优化 → 验证循环） |
| **careful** | 安全防护（破坏性命令拦截预警） |

---

## 全貌

```
信息输入                    核心产品力                  执行闭环
┌─────────────┐      ┌──────────────────┐      ┌─────────────┐
│ research    │      │ requirement-     │      │ project-    │
│ ai-intel    │ ──→  │   analysis       │ ──→  │   tracker   │
│ scout       │      │ write-prd        │      │ deliver     │
│ challenge   │      │ product-pitch    │      │ brief       │
│ emerge      │      │ conflict         │      │ pm-lens     │
└─────────────┘      │ redmine-publish  │      └─────────────┘
                     └──────────────────┘             │
                             │                        ▼
                     ┌──────────────────┐      ┌─────────────┐
                     │  交付物输出        │      │ 协作 & 沉淀  │
                     │ docx/pptx/xlsx   │      │ capture     │
                     │ drawio-diagram   │      │ discourse   │
                     │ geo-content      │      │ web-recorder│
                     └──────────────────┘      └─────────────┘
                             ▲
                     ┌──────────────────┐
                     │ 元能力 (pm-agent │
                     │ skill-optimizer  │
                     │ careful)         │
                     └──────────────────┘
```

**总结**：这套 Skills 覆盖了 PM 从 **情报采集 → 需求分析 → 产品规划 → 项目执行 → 文档交付 → 汇报沉淀** 的完整闭环，`pm-agent` 作为总调度串联全链路，`skill-optimizer` 负责自我迭代进化。
