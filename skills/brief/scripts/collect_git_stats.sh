#!/bin/bash
# 采集指定时间范围的 git 统计
# 用法: ./collect_git_stats.sh [since] [until]
#   since: 开始日期，格式 YYYY-MM-DD，默认上周五
#   until: 结束日期，格式 YYYY-MM-DD，默认今天
# 输出: 结构化统计，含提交数、文件变更数、增删行数、贡献者、按目录分组的提交列表

set -euo pipefail

# 计算默认时间范围（上周五到今天）
default_since() {
    local dow
    dow=$(date +%u)  # 1=Monday ... 7=Sunday
    local days_back=$(( (dow + 1) % 7 + 1 ))
    date -d "${days_back} days ago" +%Y-%m-%d
}

SINCE="${1:-$(default_since)}"
UNTIL="${2:-$(date +%Y-%m-%d)}"

echo "===== Git 统计: ${SINCE} 到 ${UNTIL} ====="
echo ""

# 1. 提交汇总
COMMIT_COUNT=$(git log --since="${SINCE}" --until="${UNTIL}" --no-merges --oneline --all 2>/dev/null | wc -l)
echo "提交数（不含 merge）: ${COMMIT_COUNT}"
echo ""

# 2. 文件变更统计
echo "--- 变更统计 ---"
git log --since="${SINCE}" --until="${UNTIL}" --no-merges --all \
    --pretty=tformat: --numstat 2>/dev/null \
    | awk 'NF==3 && $1 ~ /^[0-9]+$/ {add+=$1; del+=$2; files++} END {
        printf "新增行数: %d\n删除行数: %d\n涉及文件: %d\n", add, del, files
    }'
echo ""

# 3. 提交类型分布（feat/fix/docs/chore/refactor/其他）
echo "--- 提交类型分布 ---"
git log --since="${SINCE}" --until="${UNTIL}" --no-merges --format="%s" --all 2>/dev/null \
    | awk '{
        msg = tolower($0)
        if (msg ~ /^feat/)       feat++
        else if (msg ~ /^fix/)   fix++
        else if (msg ~ /^docs/)  docs++
        else if (msg ~ /^chore/) chore++
        else if (msg ~ /^refactor/) refactor++
        else                     other++
    } END {
        if (feat)     printf "feat(新功能): %d\n", feat
        if (fix)      printf "fix(修复): %d\n", fix
        if (docs)     printf "docs(文档): %d\n", docs
        if (chore)    printf "chore(杂项): %d\n", chore
        if (refactor) printf "refactor(重构): %d\n", refactor
        if (other)    printf "其他: %d\n", other
    }'
echo ""

# 4. 按首层目录分组（哪些项目有活动）
echo "--- 按项目目录分组 ---"
git log --since="${SINCE}" --until="${UNTIL}" --no-merges --name-only --format="" --all 2>/dev/null \
    | grep -v '^$' \
    | awk -F'/' '{print $1}' \
    | sort | uniq -c | sort -rn \
    | awk '{printf "  %-30s %d 个文件变更\n", $2, $1}'
echo ""

# 5. 提交明细列表
echo "--- 提交明细 ---"
git log --since="${SINCE}" --until="${UNTIL}" --no-merges \
    --format="%ad %h %s" --date=short --all 2>/dev/null \
    | head -50

echo ""
echo "===== 采集完成 ====="
