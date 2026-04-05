# Redmine 数据采集

## 连接方式

通过 MCP 工具调用：`mcp__redmine__redmine_request`

MCP 配置在 Claude Code 的 `.mcp.json` 或 `claude_desktop_config.json` 中，包含 Redmine URL 和 API Key。skill 本身不存储凭证。

如果 MCP 未连接，跳过 Redmine 数据采集，降级到记忆 + 历史对话。

## 可访问的项目

| 项目名称 | ID | 标识符 | 用途 |
|---------|-----|--------|------|
| 1.01 综合查询 | 23 | integrated-query | 企百科查询系统 |
| 2.01 企百科 | 62 | ent-wiki | 企百科产品 |
| 3.16 大禹智汇-数据智能化平台 | 112 | dayu-data-intelligence-platform | **数字员工主项目** |

## 数字员工相关查询（常用）

### 查看数字员工项目所有待办

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/projects/dayu-data-intelligence-platform/issues.json",
  params={"status_id": "open", "limit": 50, "sort": "updated_on:desc"}
)
```

### 查看我（<YOUR_NAME>）负责的任务

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/issues.json",
  params={"project_id": "dayu-data-intelligence-platform", "assigned_to_id": "me", "status_id": "open", "sort": "priority:desc,due_date:asc", "limit": 100}
)
```

### 查看逾期任务

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/issues.json",
  params={"project_id": "dayu-data-intelligence-platform", "status_id": "open", "due_date": "<=today", "sort": "due_date:asc"}
)
```

### 查看里程碑/版本

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/projects/dayu-data-intelligence-platform/versions.json"
)
```

## 通用查询模式

### 获取 Issue 详情（含日志和关联）

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/issues/{issue_id}.json",
  params={"include": "journals,relations,children"}
)
```

### 获取状态枚举（首次查询时缓存）

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/issue_statuses.json"
)
```

### 获取跟踪器（Tracker）枚举

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/trackers.json"
)
```

### 本周完成的任务

```python
# 需要先计算日期
from datetime import date, timedelta
today = date.today()
monday = today - timedelta(days=today.weekday())

mcp__redmine__redmine_request(
  method="GET",
  path="/issues.json",
  params={"project_id": "dayu-data-intelligence-platform", "status_id": "closed", "updated_on": f"><{monday}|{today}"}
)
```

### 本周新建的任务

```python
mcp__redmine__redmine_request(
  method="GET",
  path="/issues.json",
  params={"project_id": "dayu-data-intelligence-platform", "created_on": f"><{monday}|{today}"}
)
```

## 创建 Issue（批量导入用）

```python
mcp__redmine__redmine_request(
  method="POST",
  path="/issues.json",
  params={
    "issue": {
      "project_id": 112,
      "tracker_id": 2,           # 需先查 trackers 确认
      "subject": "MIG-01 迁移流程 SOP 文档",
      "description": "脚本→作业→集成三步流程梳理",
      "assigned_to_id": "me",
      "status_id": 1,            # 新建
      "priority_id": 2,          # 正常
      "due_date": "2026-03-14"
    }
  }
)
```

## 快速模式

### 模式一：我的任务总览

查询当前用户所有活跃任务，按优先级和截止日期排序，输出格式：

```
你当前有 {N} 个活跃任务：

  逾期: {overdue_count} 个
  本周到期: {this_week_count} 个
  进行中: {inprogress_count} 个
  新建: {new_count} 个

逾期任务（需立即处理）：
  #{id} {subject} | 逾期{days}天 | 项目: {project}

本周到期：
  #{id} {subject} | 截止: {due_date} | 项目: {project}

进行中：
  #{id} {subject} | 进度: {done_ratio}% | 项目: {project}
```

### 模式二：逾期检测

按逾期天数建议不同操作：
- 1~3 天：更新进度，评估是否需要延期
- 3~7 天：联系干系人，确认阻塞原因
- 7 天以上：评估是否关闭或重新排期

### 模式三：周报数据

同时查询本周完成和本周新建的任务，计算完成率，生成周报。

## 数据解读

- `due_date` 与今天对比判断是否逾期
- `status_id` 映射：首次查询 `/issue_statuses.json` 建立查找表
- `done_ratio` 字段显示完成百分比（0~100）
- `done_ratio < 100` 且 `due_date` 已过 = 高优先级风险
- `journals` 中查看最近活动 — 多天无日志 = 可能停滞

## 数字员工 Issue 结构（建议）

项目 A（数据迁移）和项目 B（数字员工 NL2SQL）的 Issue 建议按以下结构创建：

### 项目 A：数据迁移

| Issue 标题 | 状态 | 负责人 | 截止日期 |
|-----------|------|--------|---------|
| MIG-01 迁移流程 SOP 文档 | 已完成 | <YOUR_NAME> | — |
| MIG-02 GP 有AE 模板测试 | 已完成 | <YOUR_NAME> | — |
| MIG-03 GP 无AE 模板测试 | 已完成 | <YOUR_NAME> | — |
| MIG-04 SQL 客户测试环境验证 | 已完成 | <YOUR_NAME> | — |
| MIG-05 搜索接口上线（生产） | 阻塞 | 崔亚坤 | 待确认 |
| MIG-06 大禹 OB 迁移组件上线 | 阻塞 | 张德 | 原计划 3/3 |
| MIG-07 OB 有AE/无AE 模板测试 | 待启动 | <YOUR_NAME> | 等 MIG-06 |
| MIG-08 RPA 流程微调 + 联调 | 待启动 | <YOUR_NAME> | 等 MIG-05+06 |
| MIG-09 批量配置 150+ 表 | 待启动 | <YOUR_NAME> | 等 MIG-08 |

### 项目 B：数字员工（NL2SQL）

| Issue 标题 | 状态 | 负责人 | 截止日期 |
|-----------|------|--------|---------|
| DE-01 NL2SQL 方案调研 | 已完成 | <YOUR_NAME> | — |
| DE-02 工单字段设计 | 已完成 | <YOUR_NAME> | — |
| DE-03 概念原型 v3 | 已完成 | <YOUR_NAME> | — |
| DE-04 DolphinScheduler API 调研 | 已完成 | <YOUR_NAME> | — |
| DE-05 开发对齐问题清单 | 已完成 | <YOUR_NAME> | — |
| DE-06 获取表关联关系（ER图） | 阻塞/信息缺口 | 周若愚 | — |
| DE-07 获取完整数据字典 | 阻塞/信息缺口 | 周若愚 | — |
| DE-08 获取真实 SQL 样例 | 阻塞/信息缺口 | 崔亚坤/工厂 | — |
| DE-09 确认执行环境 | 阻塞/信息缺口 | 王健翔 | — |
| DE-10 确认 DS 版本号 | 阻塞/信息缺口 | 崔亚坤 | — |
| DE-11 SingleFile 保存平台页面 | 待操作 | <YOUR_NAME> | — |
| DE-12 技术对齐会 | 进行中 | <YOUR_NAME> | 本周 |
| DE-13 NL2SQL 实验验证 | 待启动 | <YOUR_NAME> | 等 DE-06~10 |
| DE-14 高仿原型 | 待启动 | <YOUR_NAME> | 等 DE-11 |
