# 看板（VibeKanban）数据采集

## 项目配置

当前工作区默认项目：
- **项目 ID**：`69e02fc6-adac-4624-ac15-a38dda7c2a37`
- **仓库 ID**：`24023c78-38c9-4718-93dd-f99b4721addd`
- **看板地址**：`http://localhost:36617/projects/69e02fc6-adac-4624-ac15-a38dda7c2a37`

## 查询模式

### 获取所有任务（项目全量快照）

```python
mcp__vibe_kanban__list_issues(project_id="69e02fc6-adac-4624-ac15-a38dda7c2a37")
```

### 按状态筛选

有效状态值：`todo`（待办）、`inprogress`（进行中）、`inreview`（审核中）、`done`（已完成）、`cancelled`（已取消）

```python
mcp__vibe_kanban__list_issues(project_id="...", status="inprogress")
mcp__vibe_kanban__list_issues(project_id="...", status="todo")
```

### 按优先级筛选

有效优先级值：`urgent`（紧急）、`high`（高）、`medium`（中）、`low`（低）

```python
mcp__vibe_kanban__list_issues(project_id="...", priority="urgent")
```

### 获取任务详情（含标签、关联、子任务）

```python
mcp__vibe_kanban__get_issue(issue_id="<uuid>")
```

### 获取某个父任务的子任务

```python
mcp__vibe_kanban__list_issues(project_id="...", parent_issue_id="<父任务uuid>")
```

### 按关键词搜索任务

```python
mcp__vibe_kanban__list_issues(project_id="...", search="关键词")
```

## 数据解读

- `status=inprogress` 且长时间无更新 → 可能停滞
- 查看 `parent_issue_id` 了解任务层级关系
- 用 `simple_id`（如 `PROJ-42`）在报告中作为可读引用
- 标签（tags）可标注模块、功能区域或迭代周期
