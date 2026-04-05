---
name: deliver
description: "每日交付管道 v2。扫描工作日志+Git+文件变更，匹配 Redmine Issue（仅挂非自建 Issue），打包工时+备注+附件+图解提交。18:00 cron 自动触发。当用户说'今天提交什么'、'交付'、'补工时'、'deliver'、'提交Redmine'、'补录'时触发。Also triggers on: submit deliverables, log hours, backfill time."
argument-hint: "[日期/范围] 如: 今天, 本周, 补录, 3/12-3/18"
allowed-tools: Bash, Read, Grep, Glob, Write, Edit
metadata:
  author: <YOUR_NAME>
  version: 2.0.0
  category: pm-management
---

# Deliver v2 -- 每日交付管道

做了活没提交 = 没做。此 Skill 确保每天的工作闭环到 Redmine。

## !! 先读 gotchas.md

**每次提交前必须先读 `gotchas.md`。** 跳过 = 重复犯错。

## 铁律

1. **写后必验** -- POST 完 GET 回来确认，204 不等于成功（G2）
2. **提交前确认** -- 展示完整计划，用户拍板后才提交（G8）
3. **诚实记录** -- comments 写实际做了什么，不编造不注水（G4）
4. **不可逆警告** -- 工时提交后普通用户无法删除，谨慎再谨慎
5. **日期真实** -- spent_on 用实际工作日期，不堆到今天（G3）
6. **严禁创建 Issue** -- 提交工时时绝对不允许创建新 Issue，只用现有已分配的任务（G1）
7. **只挂非自建 Issue** -- 工时挂到上级/同事创建的 Issue，不挂自建 Issue（G6）
8. **附件+图解** -- 有产出物就上传，并画当日工作图解（G9）

## Redmine 常量

- user_id: 411（<YOUR_NAME> rd）
- 活动类型: 设计=8, 开发=9, 测试=10, 支持=14
- **可登工时项目: AI/机器学习(106)**（开发人员角色，这是唯一能登工时的项目）
- 工时 API: POST /time_entries.json, GET /time_entries.json
- 备注 API: PUT /issues/{id}.json (含 notes 字段)
- 附件 API: POST /uploads.json → PUT /issues/{id}.json (含 uploads 字段)
- **MCP 工具**: 使用 `mcp__redmine__redmine_request` 和 `mcp__redmine__redmine_upload`

## 参数解析

`$ARGUMENTS` 支持:
- 空 / `今天` → 扫描今天（前一天18:00到今天18:00）
- `本周` → 本周一到今天
- `补录` → 扫描最近 2 周所有缺口日
- `3/12-3/18` → 指定日期范围
- `--dry-run` → 只展示计划，不提交

解析后确定 `<start_date>` 和 `<end_date>`（YYYY-MM-DD 格式），过滤掉周末。

---

## 工作流（8 步）

### Step 0: LISTEN -- 读工作日志

**首先读取 worklog 文件：**

```
vault/1-knowledge/project/worklog/<date>.md
```

Worklog 由多个来源写入（衍明 session 收尾、OpenClaw 对话、用户手动），是最权威的"今天做了什么"数据源。

**如果 worklog 文件不存在或内容不足：**
1. 先自动采集（见 Step 1）
2. 再问用户补充："worklog 里只有 X，你今天还做了什么？"

### Step 1: SCAN -- 自动采集

**并行查询 5 个数据源：**

1. **Worklog 文件**（Step 0 已读）
2. **Redmine 开放任务**（仅 author != 411 的）
   ```
   GET /issues.json?assigned_to_id=411&status_id=open&limit=100&sort=updated_on:desc
   ```
   过滤: 只保留 author.id != 411 的 Issue
3. **已登工时**
   ```
   GET /time_entries.json?user_id=411&from=<start>&to=<end>&limit=100
   ```
4. **Git 记录**
   ```bash
   git log --all --since=<start> --until=<end+1day> --format="%ai | %s" --stat
   ```
5. **文件变更**（扫描关键目录）
   ```bash
   find <目录> -newermt <start> ! -newermt <end+1day> -type f
   ```
   关键目录: `.claude/skills/`, `vault/`, `infra/`, `archive/`

**产出:**
```
本周工时: Xh / 50h (Y%)
缺口日期: [列出每个 0h 的工作日]
开放任务(非自建): N 个
今日 worklog 条目: M 条
```

### Step 2: EVIDENCE -- 整理证据

合并所有数据源，按日期分组：

```
3/25 (周二):
  worklog: "GEO软文Skill重构 5h" + "Scout面板开发 3h"
  git: "feat: geo-content v4" (12 files)
  file: vault/1-knowledge/project/seogeo/articles/ 下 5 个新 docx
  预估: 8h
```

### Step 3: MATCH -- 匹配到非自建 Issue

**匹配规则（见 references/matching-rules.md）：**

1. **worklog 显式关联** → worklog 里写了 `关联: #NNNNN` 直接用
2. **commit message 含 #NNNNN** → 精确匹配
3. **关键词+目录映射** → 见 matching-rules.md
4. **兜底** → #183971（产品智能体闭环总任务）

**铁律：**
- 匹配结果中的 Issue 必须是他人创建的（author.id != 当前用户）
- 如果匹配到了自建 Issue，自动回退到其父任务或同类非自建 Issue
- **严禁创建新 Issue**（G1）——找不到匹配就挂父任务或总任务

**展示匹配表供用户确认：**
```
日期  | 工作内容         | → Issue              | 时长 | 活动
X/XX  | Skill开发        | #NNNNN XXX任务       | 5h  | 设计
X/XX  | Demo面板开发     | #NNNNN XXX任务       | 3h  | 开发
```

### Step 4: PLAN -- 生成提交计划

为每条匹配生成 4 件套：

**1) 工时条目:**
```json
{
  "time_entry": {
    "issue_id": 184596,
    "spent_on": "2026-03-25",
    "hours": 5.0,
    "activity_id": 8,
    "comments": "GEO 软文 Skill v4 重构：重写产品知识库+避坑指南+5类模板，产出5篇企百科软文交运营"
  }
}
```

**comments 质量规则：**
- 动词开头，说做了什么
- 有量化（"5篇"、"重写3个模板"）
- 禁止空话（"推进XX建设"、"优化XX体系"）
- 禁止技术黑话包装简单事

**2) Issue 备注（Textile 格式）:**
```textile
h3. 进展更新 2026-03-25

* GEO 软文 Skill v4 重构完成：产品知识库+避坑指南+5类正文模板
* 产出 5 篇企百科软文（值得买2+腾讯云1+头条1+工具集1），已交运营

h4. 交付物

* @.claude/skills/geo-content/SKILL.md@ -- Skill 定义 v4
* @vault/.../articles/*.docx@ -- 5 篇软文
```

**3) 附件清单:**
列出所有相关产出文件（.md, .docx, .svg, .png, .py 等），排除含密钥/个人信息的文件。
附件通过 `mcp__redmine__redmine_upload` 上传获取 token，再关联到 Issue。

**4) 当日工作图解:**
使用 drawio-diagram skill 画一张当日工作总览图：
- 纵轴: 时间线（9:00-18:00）
- 横轴: 项目/Issue 分组
- 节点: 每项工作（含时长、类型、产出）
- 连线: 工作间的依赖关系
导出 PNG 作为附件一并上传。

### Step 5: DEBATE -- 辩论

展示完整计划后，主动挑战：
- 工时分配合理吗？有没有高估/低估？
- Issue 归属准确吗？是不是挂到了自建 Issue？
- comments 说人话了吗？
- 附件有没有泄露密钥或个人信息？

**等用户拍板。用户说"提交"才执行。**

### Step 6: SUBMIT -- 提交

**用户明确说"提交"后逐条操作：**

1. **上传附件**: `mcp__redmine__redmine_upload` → 获取 token
2. **登记工时**: POST `/time_entries.json` → 验证 201
3. **验证入库**: GET `/time_entries/{id}.json` → 确认数据一致
4. **添加备注+附件**: PUT `/issues/{id}.json` (notes + uploads)
5. **验证备注**: GET `/issues/{id}.json` → 确认备注存在

**失败处理:**
- 非 201 → 打印错误，跳过该条，继续下一条
- 验证不一致 → 警告，标记为需手动检查

### Step 7: VERIFY -- 收尾

```
提交结果:
  [OK] #184596  3/25  5h  设计  "GEO软文Skill v4重构"  📎3个附件
  [OK] #184607  3/25  3h  开发  "Scout情报面板"         📎1个附件+图解

本周累计: Xh / 50h
仍有缺口: [日期列表]
图解已上传: worklog-2026-03-25.png
```

---

## 时间分配参考

| 工作类型 | 典型时长 | 活动类型 |
|---------|---------|---------|
| Skill 设计/重构 | 3-5h | 设计(8) |
| 代码开发/调试 | 3-5h | 开发(9) |
| 调研/文档阅读 | 2-3h | 设计(8) |
| 知识库整理 | 2-3h | 设计(8) |
| 方案评审/沟通 | 1-2h | 支持(14) |
| Demo 制作/验证 | 2-4h | 开发(9) |
| 软文/内容产出 | 3-5h | 设计(8) |
| 情报面板/工具开发 | 3-5h | 开发(9) |
| 需求整理/Bug修复 | 1-3h | 支持(14) |

**每日 8h 分配原则:** 主线工作 5-6h + 辅助工作 2-3h = 8h

## 回补策略（补录模式）

1. worklog 按天读取 → 有就用
2. git log 按天分组 → 补充 worklog 没覆盖的
3. 文件修改时间 → 再补充
4. 8h/天 分配到对应 Issue（按工作量比例）
5. 没有任何证据的日期 → 必须问用户，不猜
6. spent_on = 实际日期，**不堆到今天**

## 自动化（18:00 cron）

`infra/scripts/redmine_daily_deliver.py` 在 18:00 自动运行：
1. 扫描 worklog + git + file mtime
2. 匹配 Issue
3. 生成提交计划摘要
4. 桌面通知 + 打开审核面板
5. **不自动提交**（需用户在面板确认或运行 /deliver 确认）

## 与其他 Skill 的关系

```
衍明 session → worklog ← OpenClaw 对话
                  ↓
              /deliver (本 Skill: 扫描+匹配+提交)
                  ↓
               Redmine (工时+备注+附件+图解)
                  ↓
               /brief (汇报生成器)
                  ↓
               领导拍板
```

- **数据源**: worklog（主）、git log、file mtime、kanban DB
- **下游**: `/brief`（汇报生成器）
- **协同**: `redmine-publish`（Issue 创建）、`project-tracker`（状态监控）、`drawio-diagram`（图解）
