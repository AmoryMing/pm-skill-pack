# Redmine API 速查

## 认证

所有请求带 Header: `X-Redmine-API-Key: <api_key>`, Content-Type: `application/json`

## 创建 Issue

```
POST /issues.json
{
  "issue": {
    "project_id": 23,
    "tracker_id": 2,
    "subject": "动词+对象+目的",
    "description": "Textile格式: 背景+功能+验收标准",
    "priority_id": 2,
    "assigned_to_id": 411,
    "due_date": "2026-03-25",
    "status_id": 1
  }
}
```

## 查询 Issue

```
GET /issues.json?assigned_to_id=me&status_id=*&limit=25&offset=0
GET /issues.json?project_id=23&status_id=open
GET /issues.json?issue_id=184013
```

常用过滤: `status_id=open|closed|*`, `tracker_id=`, `created_on=><2026-03-01|2026-03-31`

## 更新 Issue

```
PUT /issues/{id}.json
{
  "issue": {
    "status_id": 3,
    "notes": "Textile格式的备注"
  }
}
```

status_id: 1=新建, 2=进行中, 3=已解决, 5=已关闭

## 登记工时

```
POST /time_entries.json
{
  "time_entry": {
    "issue_id": 184013,
    "hours": 2.0,
    "activity_id": 8,
    "spent_on": "2026-03-23",
    "comments": "实际做了什么（务实描述）"
  }
}
```

activity_id: 设计=8, 开发=9, 测试=10, 支持=14

查询工时: `GET /time_entries.json?user_id=411&spent_on=2026-03-23`

## 上传附件

```bash
# 第一步: 上传文件获取 token
POST /uploads.json
Content-Type: application/octet-stream
Body: 文件二进制内容
# 返回: {"upload": {"token": "abc123"}}

# 第二步: 创建/更新 Issue 时关联
{
  "issue": {
    "uploads": [
      {"token": "abc123", "filename": "设计图.png", "content_type": "image/png"}
    ]
  }
}
```

## 常用字段 ID

| 字段 | 说明 |
|------|------|
| tracker_id | 1=缺陷, 2=功能, 3=支持, 4=任务 |
| status_id | 1=新建, 2=进行中, 3=已解决, 5=已关闭 |
| priority_id | 1=低, 2=普通, 3=高, 4=紧急, 5=立即 |

## 关键注意事项

1. **API 204 不等于成功** -- 写操作后必须 GET 验证数据确实写入
2. **开发人员项目(106/110/94)不能创建 Issue** -- 会返回 422
3. **删除 Issue 需管理员权限** -- API 不支持，需联系管理员
4. **附件必须先上传再关联** -- 不能直接在 Issue 里传文件
