---
name: redmine-publish
description: "Redmine 需求发布。将结构化需求发布到 Redmine，含权限检测、破坏性操作警告、发布后 MCP-APP 回显。当用户说'发布到Redmine'、'创建Issue'、'提交需求'时触发。Also triggers on: create issue, publish to Redmine, submit requirement."
argument-hint: "[项目名或Issue号]"
disable-model-invocation: true
allowed-tools: Bash, Read
metadata:
  author: <YOUR_NAME>
  version: 3.0.0
  category: pm-management
---

# 需求发布 Skill

从结构化功能点到 Redmine Issue 的发布流程。6 步，4 次用户确认。

API 详情见 [references/api-reference.md](references/api-reference.md)。

---

## 6 步流程

### Step 1: 接收结构化需求

输入来源：
- 用户直接提供功能点清单
- 从 /requirement-analysis 串联过来的拆解结果
- 用户粘贴的已有需求文本

### Step 2: 权限检测

发布前必须查清"你能往哪里发"。不用一个个试，2 步查清：

```
1. GET /users/current.json?include=memberships → 你在哪些项目有什么角色
2. GET /roles/{角色id}.json → 这个角色有哪些 permissions
```

有 `add_issues` 权限的项目才能发。

### Step 3: 选择发布目标 -- 用户确认 1

展示可发布项目列表，让用户选择：

```
你有 N 个可发布项目：
  [1] 综合查询    (必填指派人+截止日期)
  [2] 企百科      (标准必填)
  [3] 大禹平台    (标准必填)
选哪个？
```

用户选完后，补全该项目的必填字段：
- 指派人：展示该项目成员列表（`GET /projects/{id}/memberships.json`）
- 截止日期：用户指定或按优先级建议

**用户确认**: 发到哪个项目？指派给谁？截止日期？

### Step 4: 构造 Issue + 校验

对每个功能点构造 Redmine Issue：
- subject: 功能点标题（动词+对象+目的）
- description: Markdown 格式（背景+功能描述+验收标准）
- tracker_id / priority_id / assigned_to_id / due_date

用 [scripts/validate_issue.py](scripts/validate_issue.py) 校验必填字段和格式。

### Step 5: 破坏性操作警告 -- 用户确认 2

根据用户角色的实际权限，列出本次发布中所有不可逆操作：

**不可逆操作清单（基于权限动态生成）**：

| 操作 | 不可逆条件 | 原因 |
|------|----------|------|
| 创建 Issue | 无 `delete_issues` 权限 | 创建后无法删除 |
| 添加备注 | 无 `delete_issue_notes` 权限 | 备注只能编辑不能删 |
| 上传附件 | 无 `delete_attachments` 权限 | 附件无法移除 |
| 状态流转 | 工作流配置单向 | 某些状态转换不可回退 |

**可逆操作**（不需要警告）：
- 创建/删除关联（有 `manage_issue_relations`）
- 添加/移除关注人（有 `delete_issue_watchers`）
- 编辑自己创建的 Issue（有 `edit_own_issues`）

展示确认清单：

```
即将发布 {N} 个 Issue 到 {项目名}：

  #  标题                    优先级  指派     截止
  1  {subject_1}             紧急    {人名}   {date}
  2  {subject_2}             高      {人名}   {date}

  !! 以下操作不可撤回（你的角色无对应删除权限）：
     - 创建 {N} 个 Issue（无法删除）
     - 上传 {M} 个附件（无法移除）
     - 添加备注（只能编辑不能删）

确认发布？(y/n)
```

**用户确认**: 看清不可逆操作后确认。

### Step 6: 发布 + MCP-APP 回显

依次创建 Issue：附件 → 父 Issue → 子 Issue → 关联。

**断连恢复**：如果中途超时/断连，先查已创建的再补漏：
```
GET /issues.json?author_id=我&created_on=>=今天 → 对比标题 → 跳过已存在的
```

**写后验证**：每个 Issue 创建后 GET 验证实际状态 == 预期状态。

**MCP-APP 回显** -- 用户确认 3：
用 [scripts/render_issue_card.py](scripts/render_issue_card.py) + [templates/issue-card.html](templates/issue-card.html) 渲染发布结果页面。

每个 Issue 一张卡片，包含：项目/类型/指派/优先级/描述/验收标准/Redmine链接。

用户在回显页面看到最终效果，确认发布成功。

---

## Step 7: 邮件通知 -- 用户确认 4

Issue 发布成功后，自动发送邮件通知相关人员。

**通知对象自动识别**：
- **指派人**：Issue 的 assigned_to → 从通讯录查邮箱（`your-company-email/references/contacts.md`）
- **PM 自己**：抄送 <YOUR_EMAIL>（存档）
- **相关人**：用户可追加（如测试负责人、上级）

**通知流程**：
1. 按指派人姓名从通讯录匹配邮箱（邮箱规律：`姓名拼音小写@your-company.com`）
2. 用 `your-company-email` Skill 生成通知邮件
3. 展示邮件预览（收件人+主题+正文），用户确认后发送

**发送命令**：
```bash
python3 ~/.claude/skills/your-company-email/scripts/email_client.py send \
  --to "{assignee_email}" --cc "<YOUR_EMAIL>" \
  --subject "[需求发布] {subject} - 请确认排期" \
  --body "{通知正文}"
```

**不同场景的通知差异**：
- **正常发布**：通知指派人"需求已发，请确认排期"
- **紧急插单**：邮件主题加"[紧急]"前缀，正文说明紧迫原因
- **需求变更**：通知当前指派人"需求已变更"，含变更对比（改了什么+影响什么）
- **跨团队**：通知对方团队 PM/TL，抄送双方

---

## 快速模式（紧急插单）

触发词：用户说"紧急"、"插单"、"急"、"先做再补"。

跳过完整 6 步流程，3 步搞定：

### Step 1: 用户口述需求

用户用 1-2 句话说清楚要什么。不要求格式，不要求完整，能听懂就行。

### Step 2: AI 自动构造最小 Issue

基于口述内容自动填充：
- subject: 从口述中提炼（动词+对象+目的）
- priority_id: 紧急（4）
- assigned_to_id: 用户指定，或默认指派给用户自己
- description: 用户原话 + 标注 `*待补全*`
- tracker_id: 默认"功能"（2），用户说 bug 则用"缺陷"（1）

权限检测复用 Step 2 逻辑（静默执行，不展示）。如果用户没指定项目，取最近一次发布的项目。

### Step 3: 发布并返回链接

创建 Issue 后返回：
```
已创建紧急 Issue：
  #{issue_id} {subject}
  项目: {project_name} | 优先级: 紧急 | 指派: {assignee}
  链接: {redmine_url}/issues/{issue_id}

  !! 标记为"待补全"，请在 24h 内补充：
    - 详细描述
    - 验收标准
```

写后验证同主流程：GET 验证实际状态 == 预期状态。

**后续提醒**：AI 在当天结束前（或下次对话开始时）提醒用户补全描述和验收标准。如果用户 24h 内未补全，再次提醒。

---

## 变更模式（需求变更）

触发词：用户说"改需求"、"变更"、"修改 Issue"、"更新需求"。

### Step 1: 定位 Issue

用户提供 Issue 编号和要改的内容。如果用户只说了编号没说改什么，追问一次。

### Step 2: 获取当前状态并对比

```
GET /issues/{id}.json?include=journals,attachments
```

提取当前值，与用户要求的变更点逐项对比，生成变更清单：

```
Issue #{id} 变更对比：

  字段        当前值              -> 变更为
  ----------  ------------------  ------------------
  subject     原标题              -> 新标题
  priority    高                  -> 紧急
  due_date    2026-04-01          -> 2026-03-25
  description (见下方 diff)

  描述变更摘要：
  + 新增验收标准第 3 条
  - 删除原需求中"XX功能"
  ~ 修改交互流程（从 3 步改为 2 步）
```

### Step 3: 影响分析 + 确认 -- 用户确认

评估变更影响：
- **范围影响**：是否影响其他关联 Issue（父子/关联）
- **进度影响**：如果 Issue 已在开发中（状态非 New），提醒可能需要通知开发
- **通知建议**：列出应该知会的人（指派人、关注人、父 Issue 负责人）

```
变更影响评估：
  - 关联 Issue: #{parent_id}（父任务）、#{related_id}（前置依赖）
  - 当前状态: 进行中 -> 开发可能已经开始，建议通知 {assignee}
  - 建议通知: {assignee}, {watcher_1}, {watcher_2}

确认提交变更？(y/n)
```

**用户确认**: 看清影响后确认。

### Step 4: 提交变更 + 记录变更原因

用户确认后，PUT 更新 Issue：

```
PUT /issues/{id}.json
{
  "issue": {
    "subject": "新标题",
    "priority_id": 4,
    "due_date": "2026-03-25",
    "notes": "### 需求变更记录\n\n**变更原因**: {用户说明的原因}\n\n**变更内容**:\n1. subject: 原标题 -> 新标题\n2. priority: 高 -> 紧急\n3. due_date: 2026-04-01 -> 2026-03-25\n4. description: 新增验收标准第3条，删除XX功能\n\n**影响范围**: 关联 #{related_id}，已通知 {assignee}"
  }
}
```

写后验证：GET 确认所有字段已更新。备注中的变更记录作为审计痕迹，不可删除。

---

## Skill 包结构

```
redmine-publish/
├── SKILL.md                    # 本文件（6步流程）
├── references/
│   └── api-reference.md        # Redmine API 端点+字段映射+权限矩阵
├── scripts/
│   ├── validate_issue.py       # 发布前校验（权限+必填字段+格式）
│   └── render_issue_card.py    # 发布后 MCP-APP 回显渲染
└── templates/
    └── issue-card.html         # Issue 可视化卡片模板
```
