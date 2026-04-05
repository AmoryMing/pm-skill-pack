#!/usr/bin/env python3
"""
Issue 回显渲染器
用法: python3 render_issue_card.py <issue_id> [issue_id2] [issue_id3] ...
从 Redmine API 拉取 Issue 数据，用 templates/issue-card.html 模板渲染为可视化 HTML。
输出: /tmp/issue-preview-{timestamp}.html，自动打开浏览器。
"""
import sys
import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
TEMPLATE = SKILL_DIR / "templates" / "issue-card.html"

# Redmine 配置（从环境变量或 .claude.json 读取）
REDMINE_URL = os.environ.get("REDMINE_URL", "https://redmine.your-company.com")
REDMINE_KEY = os.environ.get("REDMINE_API_KEY", "")

STATUS_CLASS = {
    "新建": "status-new",
    "进行中": "status-progress",
    "已解决": "status-resolved",
    "已关闭": "status-closed",
    "反馈": "status-progress",
}

PRIORITY_CLASS = {
    "低": "priority-low",
    "普通": "priority-normal",
    "高": "priority-high",
    "紧急": "priority-high",
    "立刻": "priority-high",
}


def render_card(issue: dict) -> str:
    """渲染单个 Issue 卡片 HTML"""
    i = issue
    status = i.get("status", {}).get("name", "新建")
    priority = i.get("priority", {}).get("name", "普通")

    # 从描述中提取验收标准（按 # 开头的行）
    desc = i.get("description", "") or ""
    acceptance = []
    desc_lines = []
    in_acceptance = False
    for line in desc.split("\n"):
        stripped = line.strip()
        if "验收" in stripped and ("标准" in stripped or "h2." in stripped):
            in_acceptance = True
            continue
        if in_acceptance and stripped.startswith("#"):
            acceptance.append(stripped.lstrip("# ").strip())
        elif in_acceptance and stripped.startswith("h2."):
            in_acceptance = False
            desc_lines.append(line)
        else:
            if not in_acceptance:
                desc_lines.append(line)

    clean_desc = "\n".join(desc_lines).strip()
    if not clean_desc:
        clean_desc = desc

    acceptance_html = ""
    for a in acceptance:
        acceptance_html += f'      <li>{a}</li>\n'
    if not acceptance_html:
        acceptance_html = '      <li>未定义验收标准</li>\n'

    # 附件
    attachments = i.get("attachments", [])
    att_html = ""
    for a in attachments:
        att_html += f'<span class="attachment">{a.get("filename", "")}</span> '
    if not att_html:
        att_html = '<span style="color:#787774;font-size:12px">无附件</span>'

    url = f'{REDMINE_URL}/issues/{i["id"]}'

    return f'''<div class="card">
  <div class="card-header">
    <span class="issue-id">#{i["id"]}</span>
    <span class="issue-subject">{i.get("subject", "")}</span>
    <span class="status-badge {STATUS_CLASS.get(status, "status-new")}">{status}</span>
  </div>
  <div class="card-meta">
    <div class="meta-item"><span class="meta-label">项目</span><span class="meta-value">{i.get("project", {}).get("name", "")}</span></div>
    <div class="meta-item"><span class="meta-label">类型</span><span class="meta-value">{i.get("tracker", {}).get("name", "")}</span></div>
    <div class="meta-item"><span class="meta-label">指派</span><span class="meta-value">{i.get("assigned_to", {}).get("name", "未指派")}</span></div>
    <div class="meta-item"><span class="meta-label">优先级</span><span class="meta-value {PRIORITY_CLASS.get(priority, "priority-normal")}">{priority}</span></div>
    <div class="meta-item"><span class="meta-label">开始</span><span class="meta-value">{i.get("start_date", "--")}</span></div>
    <div class="meta-item"><span class="meta-label">截止</span><span class="meta-value">{i.get("due_date", "--")}</span></div>
    <div class="meta-item"><span class="meta-label">预估</span><span class="meta-value">{i.get("estimated_hours", "--")}h</span></div>
    <div class="meta-item"><span class="meta-label">创建人</span><span class="meta-value">{i.get("author", {}).get("name", "")}</span></div>
  </div>
  <div class="card-body">
    <h3>描述</h3>
    <div class="description">{clean_desc}</div>
  </div>
  <div class="card-section">
    <h3>验收标准</h3>
    <ul class="acceptance-list">
{acceptance_html}    </ul>
  </div>
  <div class="card-footer">
    <a class="footer-link" href="{url}" target="_blank">在 Redmine 中查看 &rarr;</a>
    <span class="footer-meta">{i.get("created_on", "")[:16].replace("T", " ")}</span>
  </div>
</div>'''


def main():
    if len(sys.argv) < 2:
        print("用法: python3 render_issue_card.py <issue_id> [issue_id2] ...")
        print("也接受 JSON stdin: echo '[{issue_data}]' | python3 render_issue_card.py --stdin")
        sys.exit(1)

    issues_data = []

    if sys.argv[1] == "--stdin":
        issues_data = json.load(sys.stdin)
    else:
        # 从命令行参数读取 Issue ID，这里只输出模板提示
        for issue_id in sys.argv[1:]:
            print(f"提示: 请通过 MCP 获取 Issue #{issue_id} 数据后用 --stdin 模式传入")
        sys.exit(0)

    # 读取 CSS（从模板中提取）
    css = """<style>
  :root{--bg:#F9F8F5;--card:#fff;--border:#E3E2DE;--text:#37352F;--dim:#787774;--accent:#6366f1;--green:#10b981;--amber:#f59e0b;--red:#ef4444;--blue:#4A9EDB}
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:-apple-system,'SF Pro','Segoe UI',sans-serif;background:var(--bg);color:var(--text);padding:20px}
  .card{max-width:700px;margin:0 auto;background:var(--card);border:1px solid var(--border);border-radius:12px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,0.04)}.card+.card{margin-top:16px}
  .card-header{padding:16px 20px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:12px}
  .issue-id{font-size:14px;color:var(--accent);font-weight:600}.issue-subject{font-size:16px;font-weight:600;flex:1}
  .status-badge{font-size:11px;padding:3px 10px;border-radius:12px;font-weight:600}
  .status-new{background:#EBF5FF;color:#4A9EDB}.status-progress{background:#FFF4EB;color:#D4874E}.status-resolved{background:#EEFBF3;color:#5CB68A}.status-closed{background:#F3F0FF;color:#9B87C4}
  .card-meta{padding:16px 20px;display:grid;grid-template-columns:1fr 1fr;gap:8px 24px;border-bottom:1px solid var(--border)}
  .meta-item{display:flex;gap:8px;font-size:13px}.meta-label{color:var(--dim);min-width:56px}.meta-value{font-weight:500}
  .card-body{padding:16px 20px}.card-body h3{font-size:13px;color:var(--dim);margin-bottom:8px;text-transform:uppercase;letter-spacing:0.5px}
  .description{font-size:14px;line-height:1.7;white-space:pre-wrap;background:#FAFAFA;padding:12px 16px;border-radius:8px;border:1px solid var(--border)}
  .card-section{padding:12px 20px;border-top:1px solid var(--border)}.card-section h3{font-size:13px;color:var(--dim);margin-bottom:8px}
  .acceptance-list{list-style:none}.acceptance-list li{font-size:13px;padding:4px 0;display:flex;align-items:flex-start;gap:6px}
  .acceptance-list li::before{content:"";display:inline-block;width:16px;height:16px;border:2px solid var(--border);border-radius:4px;flex-shrink:0;margin-top:2px}
  .card-footer{padding:12px 20px;border-top:1px solid var(--border);display:flex;justify-content:space-between;align-items:center}
  .footer-link{font-size:12px;color:var(--accent);text-decoration:none}.footer-meta{font-size:11px;color:var(--dim)}
  .priority-high{color:var(--red);font-weight:600}.priority-normal{color:var(--dim)}.priority-low{color:var(--dim);font-style:italic}
  .warning-bar{background:#FFF0EE;border-left:3px solid var(--red);padding:10px 16px;margin:16px auto;max-width:700px;border-radius:0 6px 6px 0;font-size:12px;color:#C15F3C}
  .batch-header{max-width:700px;margin:0 auto 16px}.batch-header h1{font-size:18px;font-weight:600}.batch-header p{font-size:13px;color:var(--dim);margin-top:4px}
  .attachment{font-size:12px;padding:4px 10px;background:#F3F0FF;border-radius:6px;color:var(--accent)}
</style>"""

    project_name = issues_data[0].get("project", {}).get("name", "") if issues_data else ""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    cards = "\n".join(render_card(i) for i in issues_data)

    html = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><title>Issue 回显</title>{css}</head><body>
<div class="batch-header"><h1>已发布到 {project_name}</h1><p>共 {len(issues_data)} 个 Issue | {now}</p></div>
<div class="warning-bar">你没有删除 Issue 的权限。以下 Issue 一旦发布无法撤回，只能修改。</div>
{cards}
</body></html>"""

    out = f"/tmp/issue-preview-{datetime.now().strftime('%Y%m%d%H%M%S')}.html"
    Path(out).write_text(html, encoding="utf-8")
    print(f"已生成: {out}")


if __name__ == "__main__":
    main()
