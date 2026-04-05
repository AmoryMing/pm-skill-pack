---
name: brief
description: "工作汇报生成器。自动采集 Git/Redmine/Kanban 数据，产出可直接念给领导的提词稿和总览图。当用户说'汇报'、'写汇报'、'工作汇报'、'帮我汇报'、'我做了什么'、'汇报一下'、'准备周会'时触发。Also triggers on: report, briefing, weekly summary, status update, what did I do."
argument-hint: "[时间范围] 如: 本周, 上周, --since 03-01 --until 03-12"
allowed-tools: Bash, Read, Grep, Glob
metadata:
  author: <YOUR_NAME>
  version: 2.0.0
  category: pm-management
---

# Brief -- 汇报智能体

**汇报的目的是让领导当场拍板，不是展示你做了多少工作。**

产出物放 `docs/briefs/`，包含提词稿（可直接念）和总览图（可选）。

## 参数解析

`$ARGUMENTS` 支持：
- 空（默认上周五到今天）
- `--since 03-01 --until 03-12`
- `本周` / `上周` / `这周`

解析后确定 `<start_date>` 和 `<end_date>`（格式 YYYY-MM-DD）。

---

## 工作流

### 1. 采集数据（并行）

从 4 个数据源同时采集，详见 [references/data-sources.md](references/data-sources.md)。

采集后按**项目目录**分组（如 kanban/、SEOGEO关键词/、产品智能体闭环/）。

### 2. 提炼结论

每个项目提炼三要素：

1. **成果数字** -- "完成3个功能"比"推进了多项工作"有力一万倍
2. **当前状态** -- 诚实定性：调研中 / 设计完成 / 开发中 / 已交付
3. **结论或决策请求** -- 有决策请求写"需要您决定XX"，没有写下一步

对每个项目打侧重标签：

| 活动特征 | 标签 | 汇报角度 |
|---------|------|---------|
| 调研文档、对比分析 | **[决策建议]** | "调研了X，建议选Y，需要您拍板" |
| feat commit、功能交付 | **[工程进展]** | "完成了X个功能，能演示Y" |
| 设计文档、PRD、流程图 | **[业务价值]** | "设计了X，解决Y问题" |
| 工具/脚本/配置 | **[基础设施]** | "搭建了X，支撑Y场景" |

### 3. 暂停确认

展示以下预览，**等用户确认后才继续**：

```
===== 汇报结论预览 =====

【本次最重要的事】<一句话>

1. [项目名] [标签]
   成果: ...
   状态: ...
   需要您决定: ... / 下一步: ...

=========================
请确认、修改或删除项目，确认后继续出稿。
```

### 4. 生成提词稿

生成 `docs/briefs/<date>-brief.md`，格式见 [references/report-template.md](references/report-template.md)。

### 5. 生成图表（可选）

用户要求或有复杂决策建议时才出图。调用 **drawio-diagram** skill，图表模板见 [references/diagram-templates.md](references/diagram-templates.md)。

总览图：`docs/briefs/<date>-overview.drawio`，转 PNG 后关联到提词稿。

---

## 质量自检（出稿前必过）

- [ ] 第一句话是结论还是铺垫？（必须是结论）
- [ ] 每条成果有具体数字吗？（"3个"比"多个"有力）
- [ ] 决策请求说清楚要领导决定什么了吗？（"需要您确认是否投入开发"而不是"供领导参考"）
- [ ] 提词稿可以直接念吗？（不需要二次加工）
- [ ] 风险/坏消息主动说了吗？（别等领导问）
- [ ] 全部内容3分钟能念完吗？（念不完就删）
- [ ] 领导听完能用一句话转述给他的领导吗？（能转述才算说清楚了）

---

## 收尾

输出产出物清单：

```
===== 汇报材料已生成 =====

docs/briefs/<date>-brief.md      <- 提词稿（直接念）
docs/briefs/<date>-overview.png  <- 总览图（如有）

建议：开场念第一段，重点项目切图，提词稿放手边备查。
=========================
```
