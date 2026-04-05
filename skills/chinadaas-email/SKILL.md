---
name: your-company-email
description: "企业邮箱收发。发邮件、查收件箱、读附件、搜索。当用户说'发邮件'、'查邮件'、'通知XX'、'邮件提醒'时触发。Also triggers on: send email, check inbox, notify, email reminder."
argument-hint: "[send/inbox/read/search] [参数]"
allowed-tools: Bash(python*), Read
metadata:
  author: <YOUR_NAME>
  version: 2.0.0
  category: communication
---

# 企业邮箱 Skill

腾讯企业邮箱（@your-company.com）收发与管理。

## 配置

`config.yaml` 中填入邮箱密码。SMTP/IMAP 服务器已预配置。

## 通讯录

发邮件前查通讯录确定收件人：[references/contacts.md](references/contacts.md)

按姓名查找 → 获取邮箱地址 → 发送。如果用户只说了人名不说邮箱，自动从通讯录匹配。

## 命令

### 发送邮件
```bash
python3 scripts/email_client.py send --to "zhangde@your-company.com" --subject "主题" --body "内容"
```
支持参数：`--cc 抄送` `--html HTML格式` `--attach 附件路径`

### 查看收件箱
```bash
python3 scripts/email_client.py inbox --limit 20
python3 scripts/email_client.py inbox --unread
```

### 阅读邮件
```bash
python3 scripts/email_client.py read --id 42
```

### 搜索邮件
```bash
python3 scripts/email_client.py search --from "someone@your-company.com" --since 2026-03-01
```

## 需求发布通知模板

需求发布后自动发送通知邮件，模板：

```
主题: [需求发布] {Issue标题} - 请确认排期

{指派人}，你好：

以下需求已发布到 Redmine，请查看并确认排期：

  需求标题: {subject}
  优先级: {priority}
  截止日期: {due_date}
  Redmine链接: https://redmine.your-company.com/issues/{id}

需求描述:
{description前200字}

请在2个工作日内确认排期，如有疑问请直接回复本邮件。

--
<YOUR_NAME> | 智能体研究员
<YOUR_COMPANY> AI Force
```

## gotchas

- 腾讯企业邮箱不需要客户端专用密码，直接用登录密码
- IMAP 中文文件夹需要英文前缀（如 Recruit-招聘）
- 自定义文件夹上限约 18 个
- IMAP 默认只收最近 30 天，历史邮件需网页端改设置
