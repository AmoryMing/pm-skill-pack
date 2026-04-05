# 数据源采集说明

汇报时从以下 4 个数据源并行采集。工作目录默认 `~/`。

---

## 1. Git 活动

**命令：**
```bash
# 提交列表（按目录分组用）
git log --since="<start_date>" --until="<end_date>" \
  --format="%h %ad %s" --date=short --all

# 带文件变更统计
git log --since="<start_date>" --until="<end_date>" \
  --stat --all
```

**返回数据：** 提交哈希、日期、消息、涉及文件列表、增删行数。

**按项目分组：** 取每个 commit 涉及文件的首层目录（如 `kanban/app.py` → `kanban/`）。

**提取指标：** commit 数、主要改动文件、feat/fix/docs/chore 分布。

**常见问题：**
- `--all` 包含所有分支，去掉只看当前分支
- 时间范围跨月时注意 `--until` 是否包含当天（git 默认包含）
- merge commit 会干扰统计，加 `--no-merges` 过滤

---

## 2. Redmine 活动

**工时记录（实际花了多少时间在什么上）：**
```
GET /time_entries.json?user_id=411&from=<start_date>&to=<end_date>&limit=100
```
返回字段：`project.name`, `activity.name`, `hours`, `comments`, `spent_on`

**Issue 状态变更（做了什么需求/任务）：**
```
GET /issues.json?updated_on=><start_date>&assigned_to_id=411&status_id=*&limit=50
```
返回字段：`subject`, `status.name`, `project.name`, `updated_on`, `done_ratio`

**提取指标：** 按项目汇总工时、Issue 完成数、状态变更记录。

**常见问题：**
- `updated_on=>` 是 Redmine 过滤语法，`>` 表示大于
- status_id=* 包含所有状态（含已关闭），去掉只看开放状态
- 工时 activity 含义：设计=8, 开发=9, 测试=10, 支持=14
- API 通过 MCP `redmine_request` 工具调用

---

## 3. Kanban 活动

**通过 MCP `kanban` 工具查询：**
```
list_issues(project_id="69e02fc6-adac-4624-ac15-a38dda7c2a37")
```

**筛选逻辑：** 取 `updated_at` 在时间范围内的 issue，重点关注状态变为 `inreview` 或 `done` 的卡片。

**提取指标：** 已完成卡片数、进行中卡片、本周新增卡片。

**常见问题：**
- Kanban 无时间过滤参数，需拉全量后在返回数据中手动筛选
- issue 的 `status` 字段：todo / inprogress / inreview / done

---

## 4. 文件产出扫描

**命令：**
```bash
find ~/stuff_AI_force/stuff/<YOUR_USERNAME> -maxdepth 3 \
  \( -name "*.md" -o -name "*.drawio" -o -name "*.py" -o -name "*.html" -o -name "*.png" \) \
  -newermt "<start_date>" \
  -not -path "*/.git/*" \
  -not -path "*/.claude/*" \
  -not -path "*/node_modules/*" \
  -not -path "*/.worktrees/*" \
  | sort
```

**返回数据：** 时间段内新建或修改的文件路径列表。

**提取指标：** 按首层目录分组的文件数量和类型分布（.md=文档、.py=代码、.drawio/.png=图表）。

**常见问题：**
- `-newermt` 是"newer modification time than"，即修改时间晚于指定日期
- PNG 可能是自动生成的，不代表独立工作量，结合 .drawio 判断
- maxdepth 3 避免扫描太深，必要时调整
