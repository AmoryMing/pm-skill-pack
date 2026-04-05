# Redmine MCP 配置指南

## Claude Code 配置

在项目根目录创建 `.mcp.json`：

```json
{
  "mcpServers": {
    "redmine": {
      "command": "/usr/bin/uvx",
      "args": ["mcp-redmine"],
      "env": {
        "REDMINE_URL": "https://redmine.your-company.com",
        "REDMINE_API_KEY": "<你的 API Key>"
      }
    }
  }
}
```

或者写入全局配置 `~/.claude/claude_desktop_config.json`。

## 验证连接

配置后在 Claude Code 中运行：

```
查一下 Redmine 上数字员工项目的所有 open issue
```

如果 MCP 连接正常，会调用 `mcp__redmine__redmine_request` 返回数据。

## 安全注意

- API Key 只存在本地配置文件中，不写入 skill
- 不要在对话中明文发送 API Key
- 如果 Key 泄露，去 Redmine 个人设置 → API 访问密钥 → 重置
