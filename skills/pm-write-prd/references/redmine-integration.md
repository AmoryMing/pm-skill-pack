# Redmine 发布集成

> 从 redmine-publish Skill 提取的发布逻辑，pm-write-prd 在用户说"发"时调用

## 发布流程（3步）

### 1. 权限检测
```
GET /users/current.json?include=memberships → 在哪些项目有什么角色
GET /roles/{角色id}.json → 有哪些 permissions
```
有 `add_issues` 权限的项目才能发。

可发布项目: 综合查询(23), 企百科(62), 大禹平台(112)
仅查看: AI/机器学习(106), AI尽调(110), 数据挖掘(94)

### 2. 构造 Issue

需求文档 → Redmine Issue:
- **subject**: 从一句话描述提炼（动词+对象+目的）
- **description**: 需求文档内容转 Textile 格式
- **附件**: 竞品报告 + 数据样本 + 配图（PNG）分别上传
  - 先 POST /uploads.json 获取 token
  - 再在 Issue 中关联 token

综合查询项目必填: assigned_to_id + due_date

### 3. 发布 + 验证

发布前必须用户确认（列出不可逆操作）。

写后验证: 每个 Issue 创建后 GET 确认实际状态 == 预期状态。
API 204 不等于成功，必须 GET 回读。

## 附件上传规范

需求文档产出的文件按类型分别上传:
- 需求文档本体 → Issue description（不作为附件）
- 竞品调研报告 .md → 附件
- 用户数据样本 .xlsx → 附件
- 配图 .drawio 转 .png → 附件

## 状态变更

状态流转不可逆，变更前必须用户确认。
