# Redmine API 参考

## 项目权限

| 项目名称 | project_id | identifier | 角色 | 额外必填 |
|---------|-----------|-----------|------|---------|
| 综合查询 | 23 | integrated-query | 产品人员 | assigned_to_id, due_date |
| 企百科 | 62 | ent-wiki | 产品人员 | 无 |
| 大禹数据智能化平台 | 112 | dayu-data-intelligence-platform | 产品人员 | 无 |
| AI/机器学习 | 106 | — | 开发人员 | **不可创建，仅编辑** |
| AI尽调 | 110 | — | 开发人员 | **不可创建，仅编辑** |
| 数据挖掘 | 94 | — | 开发人员 | **不可创建，仅编辑** |

开发人员项目创建 Issue 会报 422，提前拦截，不要等报错。

---

## 元数据端点

首次操作时查询并缓存：

```
GET /trackers.json
GET /issue_statuses.json
GET /enumerations/issue_priorities.json
GET /enumerations/time_entry_activities.json
```

**常用映射（以实际查询为准）：**

- Tracker: 缺陷=1, 功能=2, 任务=4
- Priority: 低=1, 普通=2, 高=3, 紧急=4, 立刻=5
- Status: 新建=1, 进行中=2, 已解决=3, 反馈=4, 关闭=5
- Activity: 设计=8, 开发=9, 测试=10, 支持=14

---

## 创建 Issue

```
POST /issues.json
{
  "issue": {
    "project_id": 23,
    "subject": "动词+对象+目的",
    "tracker_id": 2,
    "priority_id": 3,
    "assigned_to_id": 411,
    "due_date": "2026-03-31",
    "description": "h2. 背景说明\n\n...\n\nh2. 功能描述\n\n...\n\nh2. 验收标准\n\n# ...\n# ..."
  }
}
```

**优先级映射：**

| 需求优先级 | priority_id | 名称 |
|-----------|------------|------|
| P0 | 4 | 紧急 |
| P1 | 3 | 高 |
| P2 | 2 | 普通 |
| P3 | 1 | 低 |

**描述格式（Textile）：**

```textile
h2. 背景说明

{background}

h2. 功能描述

{description}

h2. 验收标准

# {criterion_1}
# {criterion_2}
```

注意：`h2.` 后必须有空格；`#` = 有序列表；`*` = 无序列表。

---

## 父子关系与关联

先创建父 Issue 获取 id，再创建子 Issue 设 `parent_issue_id`。

所有 Issue 创建完后，调用关联接口：

```
POST /issues/{id}/relations.json
{
  "relation": {
    "issue_to_id": {target_id},
    "relation_type": "precedes"   // precedes=前置, blocks=阻塞, relates=相关
  }
}
```

---

## 附件上传

1. 上传文件获取 token：`redmine_upload`
2. 创建 Issue 时放入 `uploads` 数组：

```json
{
  "issue": {
    "uploads": [
      {"token": "{token}", "filename": "{name}", "content_type": "application/octet-stream"}
    ]
  }
}
```

---

## 登记工时

```
POST /time_entries.json
{
  "time_entry": {
    "issue_id": 184017,
    "hours": 3.0,
    "activity_id": 8,
    "spent_on": "2026-03-10",
    "comments": "做了什么（说人话，不堆数据）"
  }
}
```

**查询当日工时：**

```
GET /time_entries.json?user_id=411&spent_on={today}
```

user_id=411 是 <YOUR_USERNAME> 的账号 ID。

---

## 更新 Issue

```
PUT /issues/{id}.json
{
  "issue": {
    "status_id": 2,
    "done_ratio": 50,
    "notes": "备注说明"
  }
}
```

**状态流转限制（项目 106）：**

| 当前状态 | 可流转到 | 不可流转到 |
|---------|---------|-----------|
| 新建(1) | 进行中(2) | — |
| 进行中(2) | 已解决(3)、反馈(4) | — |
| 已解决(3) | — | 进行中(2)、已关闭(5)（需管理员） |
| 反馈(4) | 进行中(2) | — |

违反工作流的流转会**静默失败**（返回 204 但不生效）。必须用写后验证捕获。

---

## 异常处理

| 错误 | 处理 |
|------|------|
| HTTP 201/200 但 GET 验证不一致 | 报告"静默失败"，分析原因（权限/工作流） |
| HTTP 422 | 解析错误信息，提示缺少的字段或权限不足 |
| HTTP 401/403 | API Key 过期或无效，提示检查配置 |
| HTTP 500 | Redmine 服务异常，重试 2 次后报告 |
| 网络超时 | 重试 2 次（间隔 5 秒），仍失败则报告 |
