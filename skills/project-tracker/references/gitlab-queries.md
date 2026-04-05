# GitLab 数据采集

## 配置信息

- **GitLab 地址**：`https://<YOUR_GITLAB_HOST>`
- **项目**：`<YOUR_PROJECT_PATH>`
- **认证**：HTTPS + access token（通过 git credential store）

## 通过 Git CLI 查询

本地有 git 访问权限时，直接用命令行查询：

### 查看当前分支最近提交

```bash
git log --oneline -20 --format="%h %ad %an: %s" --date=short
```

### 查看所有远程分支及最后提交时间

```bash
git for-each-ref --sort=-committerdate refs/remotes/origin --format='%(refname:short) %(committerdate:short) %(authorname): %(subject)' | head -30
```

### 检测停滞分支（7 天以上无提交）

```bash
git for-each-ref --sort=committerdate refs/remotes/origin --format='%(refname:short) %(committerdate:iso)' | while read branch date; do
  days_ago=$(( ($(date +%s) - $(date -d "$date" +%s)) / 86400 ))
  if [ $days_ago -gt 7 ]; then
    echo "停滞 ($days_ago 天): $branch"
  fi
done
```

### 统计近 7 天各开发者提交数

```bash
git log --since="7 days ago" --format="%an" | sort | uniq -c | sort -rn
```

### 查看未合入主分支的提交

```bash
git log main..origin/PM --oneline | head -10
```

## 通过 GitLab API 查询

如果有 `glab` CLI 或 curl + token 可用：

### 查看待合并的 MR

```bash
curl -s --header "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "https://<YOUR_GITLAB_HOST>/api/v4/projects/<项目ID>/merge_requests?state=opened" | jq '.[] | {title, author: .author.name, created_at, web_url}'
```

### 查找项目 ID

```bash
curl -s --header "PRIVATE-TOKEN: $GITLAB_TOKEN" \
  "https://<YOUR_GITLAB_HOST>/api/v4/projects?search=data_compare_lite" | jq '.[0].id'
```

## 数据解读

- 分支命名规范：在分支名中查找 Issue ID（如 `feature/PROJ-42-xxx`）
- 提交信息中可能引用看板 Issue ID 或 Redmine 工单号
- 停滞分支 + 对应看板卡片仍为"进行中" = 潜在阻塞信号
- 同一开发者有多个活跃分支 = 可能存在上下文切换风险
