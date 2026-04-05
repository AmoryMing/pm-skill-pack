#!/usr/bin/env python3
"""
validate_issue.py -- Redmine Issue 发布前字段校验

用法:
    python validate_issue.py issue.json
    echo '{"subject": "xxx", ...}' | python validate_issue.py -

返回:
    0 = 通过
    1 = 不通过（缺失字段或格式错误）
"""

import json
import sys
import re


# 所有项目的必填字段
REQUIRED_ALL = ["project_id", "subject"]

# 综合查询（project_id=23）额外必填
REQUIRED_PROJECT_23 = ["assigned_to_id", "due_date"]

# 可创建 Issue 的项目
ALLOWED_PROJECTS = {23, 62, 112}

# 标题格式：动词+对象+目的（中文动词开头）
SUBJECT_PATTERN = re.compile(r"^[\u4e00-\u9fa5]")

# 日期格式
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# 描述必须包含的 Textile 节
REQUIRED_SECTIONS = ["h2. 背景说明", "h2. 功能描述", "h2. 验收标准"]


def validate(issue: dict) -> tuple[bool, list[str]]:
    """
    校验 Issue 字段。

    返回: (通过, 缺失/错误项列表)
    """
    errors = []

    # 1. 必填字段
    for field in REQUIRED_ALL:
        if not issue.get(field):
            errors.append(f"缺少必填字段: {field}")

    # 2. 项目权限检查
    project_id = issue.get("project_id")
    if project_id and project_id not in ALLOWED_PROJECTS:
        errors.append(
            f"project_id={project_id} 为开发人员项目，无创建权限（允许: {sorted(ALLOWED_PROJECTS)}）"
        )

    # 3. 综合查询额外必填
    if project_id == 23:
        for field in REQUIRED_PROJECT_23:
            if not issue.get(field):
                errors.append(f"综合查询项目额外必填: {field}")

    # 4. 标题格式：必须以中文动词开头
    subject = issue.get("subject", "")
    if subject and not SUBJECT_PATTERN.match(subject):
        errors.append(f"标题格式不符（需以中文动词开头）: {subject!r}")

    # 5. 日期格式
    due_date = issue.get("due_date")
    if due_date and not DATE_PATTERN.match(str(due_date)):
        errors.append(f"due_date 格式错误（需 YYYY-MM-DD）: {due_date!r}")

    # 6. 描述节结构（如有描述则检查）
    description = issue.get("description", "")
    if description:
        for section in REQUIRED_SECTIONS:
            if section not in description:
                errors.append(f"描述缺少节: {section}")

    passed = len(errors) == 0
    return passed, errors


def main():
    if len(sys.argv) < 2:
        print("用法: python validate_issue.py <issue.json 或 ->", file=sys.stderr)
        sys.exit(1)

    path = sys.argv[1]
    if path == "-":
        raw = sys.stdin.read()
    else:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"JSON 解析失败: {e}", file=sys.stderr)
        sys.exit(1)

    # 支持 {"issue": {...}} 和裸 {...} 两种格式
    issue = data.get("issue", data)

    passed, errors = validate(issue)

    if passed:
        print("通过")
        sys.exit(0)
    else:
        print("不通过")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
