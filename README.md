# PM Skill Pack for OpenClaw

**27 AI-Powered Product Management Skills | 27 个 AI 驱动的产品经理技能包**

A battle-tested collection of 27 OpenClaw skills that automate the entire PM workflow — from requirement analysis to Redmine publishing, from competitive research to daily delivery.

一套经过实战验证的 27 个 OpenClaw 技能，覆盖产品经理全流程工作自动化 —— 从需求拆解到 Redmine 发布，从竞品调研到每日交付。

---

## Why This Exists / 为什么做这个

Product managers spend 60%+ of their time on repetitive work: writing PRDs, updating Redmine, preparing reports, making slides. This skill pack turns those into one-sentence commands.

产品经理 60% 以上的时间花在重复性工作上：写需求文档、更新 Redmine、准备汇报、做 PPT。这个技能包把这些工作变成一句话命令。

**Before:** "Write a PRD" → 2 hours of formatting, screenshot-pasting, and cross-referencing  
**After:** "Write a PRD for user fuzzy search" → structured document with test cases in 3 minutes

---

## Skill Catalog / 技能目录

### 1. Requirement Line / 需求线 (3 skills)

From idea to Redmine issue in one pipeline.

| Skill | Trigger | Output |
|-------|---------|--------|
| `requirement-analysis` | "break down this requirement" / "拆解需求" | Structured feature list with priority, acceptance criteria, dependencies |
| `pm-write-prd` | "write PRD" / "写需求文档" | PRD document (.md + .docx) with diagrams and test cases |
| `redmine-publish` | "publish to Redmine" / "发到 Redmine" | Redmine issue with attachments, permission check, and email notification |

### 2. Management Line / 管理线 (3 skills)

Project monitoring and delivery automation.

| Skill | Trigger | Output |
|-------|---------|--------|
| `project-tracker` | "project status" / "看看进度" | Status report + architecture diagram + action brief |
| `brief` | "write report" / "写汇报" | Executive briefing script you can read directly to your boss |
| `deliver` | "submit deliverables" / "提交工时" | Redmine time entries + notes + attachments + daily work diagram |

### 3. Document Line / 文档线 (4 skills)

Professional document generation with CJK support.

| Skill | Trigger | Output |
|-------|---------|--------|
| `pptx` | "make slides" / "做个 PPT" | .pptx with Noto Sans CJK, 16:9 layout |
| `docx` | "write document" / "写个文档" | .docx (PRD, proposal, report) with proper Chinese typography |
| `xlsx` | "make spreadsheet" / "做个表" | .xlsx with formulas, conditional formatting, data validation |
| `drawio-diagram` | "draw a diagram" / "画个图" | .drawio + .png, 20+ diagram types, mobile/desktop layouts |

### 4. Research Line / 调研线 (3 skills)

Research, business planning, and content marketing.

| Skill | Trigger | Output |
|-------|---------|--------|
| `research` | "research this" / "调研一下" | Decision report: do/don't do, confidence level, action items |
| `product-pitch` | "business plan" / "产品企划" | Full business case: market, ROI, risks, milestones with kill criteria |
| `geo-content` | "write SEO article" / "写软文" | Platform-optimized articles for 6+ channels |

### 5. Intelligence Line / 情报线 (3 skills)

AI industry monitoring and deep analysis.

| Skill | Trigger | Output |
|-------|---------|--------|
| `scout` | "AI news" / "跑情报" | 4-layer output: news brief + deep analysis + opportunities + topic tracking |
| `ai-industry-intel-digest` | "AI briefing" / "AI 日报" | Deep narrative analysis (3000-5000 words) with signal scoring |
| `deep-decode` | "decode this article" / "拆解文章" | 4-piece set: vault note + SVG infographics + Word doc + podcast audio |

### 6. Knowledge & Insight / 知识库与洞察 (5 skills)

Capture decisions, surface hidden patterns, stress-test assumptions.

| Skill | Trigger | Output |
|-------|---------|--------|
| `capture` | "save this" / "记下来" | Decisions/insights persisted to vault at correct locations |
| `emerge` | "what am I missing" / "浮现洞察" | Hidden contradictions, trends, and unconnected dots across your vault |
| `challenge` | "stress test this" / "压力测试" | Adversarial arguments with evidence from your own knowledge base |
| `conflict` | "check alignment" / "检查冲突" | Stakeholder conflict matrix with source quotes and resolution suggestions |
| `pm-lens` | "product angle" / "怎么汇报" | Transforms experiments/research into product proposals + executive visuals |

### 7. Communication / 沟通线 (2 skills)

Internal forum and email automation.

| Skill | Trigger | Output |
|-------|---------|--------|
| `discourse-forum` | "post to forum" / "发帖" | Discourse posts, replies, notifications, social interactions |
| `chinadaas-email` | "send email" / "发邮件" | Corporate email send/receive/search via IMAP/SMTP |

### 8. Meta Skills / 元技能 (3 skills)

Optimize skills, ensure safety, record demos.

| Skill | Trigger | Output |
|-------|---------|--------|
| `skill-optimizer` | "optimize skill" / "优化技能" | 6-dimension diagnostic + optimization roadmap |
| `careful` | "safe mode" / "安全模式" | Destructive command warnings (rm -rf, DROP TABLE, force-push, etc.) |
| `demo-recorder` / `web-recorder` | "record tutorial" / "录教程" | Auto-generated tutorial video: Playwright + TTS + subtitles |

### 9. Router / 路由入口 (1 skill)

| Skill | Trigger | Output |
|-------|---------|--------|
| `pm-agent` | "handle this" / "帮我做" | Auto-routes to the best skill chain for any PM task |

---

## Skill Dependencies / 技能依赖关系

```
Requirement Line:    requirement-analysis → pm-write-prd → redmine-publish
Management Line:     project-tracker → brief → deliver
Document Line:       pptx / docx / xlsx / drawio-diagram (independent, composable)
Research Line:       research → product-pitch | geo-content (independent)
Intelligence Line:   scout (brief) | ai-industry-intel-digest (deep) | deep-decode (single article)
Knowledge:           capture → emerge | challenge | conflict | pm-lens
Communication:       discourse-forum | chinadaas-email
Meta:                skill-optimizer | careful | demo-recorder
Router:              pm-agent (routes to all above)
```

---

## Quick Start / 快速开始

### Prerequisites / 前置条件

- [OpenClaw](https://openclaw.ai) installed and configured
- Python 3.10+ (for document generation skills)
- Optional: Redmine instance, Discourse forum, corporate email

### Installation / 安装

```bash
# Clone this repo
git clone https://github.com/AmoryMing/pm-skill-pack.git

# Copy skills to your OpenClaw workspace
cp -r pm-skill-pack/skills/* ~/.openclaw/workspace/skills/

# Copy knowledge base (optional but recommended)
cp -r pm-skill-pack/knowledge/* ~/.openclaw/workspace/knowledge/
```

### Configuration / 配置

1. **Redmine** (for requirement/delivery skills):
   - Edit `knowledge/company-context.md` with your Redmine project IDs and user info

2. **Email** (for chinadaas-email skill):
   - Edit `skills/chinadaas-email/config.yaml` with your SMTP/IMAP credentials

3. **Scout/Intel** (for intelligence skills):
   - Edit `skills/scout/config.json` with your Brave API key and vault path

4. **Forum** (for discourse-forum skill):
   - Replace `<YOUR_DISCOURSE_HOST>` in `skills/discourse-forum/SKILL.md`

### Usage / 使用

```
# Route automatically — let pm-agent figure out the best skill
> "Help me break down the user search requirement and publish to Redmine"
> "帮我拆解用户搜索需求并发到 Redmine"

# Use specific skills
> "Write a PRD for the enterprise fuzzy search feature"
> "Draw an architecture diagram for the data pipeline"
> "What AI news happened today?"
> "Stress test my assumption that users need real-time data"
```

---

## Project Structure / 项目结构

```
pm-skill-pack/
├── skills/                     # 28 skill directories (27 skills + web-recorder variant)
│   ├── requirement-analysis/   # Requirement breakdown
│   ├── pm-write-prd/           # PRD generation
│   ├── redmine-publish/        # Redmine publishing
│   ├── project-tracker/        # Project monitoring
│   ├── brief/                  # Executive briefing
│   ├── deliver/                # Daily delivery pipeline
│   ├── pptx/                   # PowerPoint generation
│   ├── docx/                   # Word document generation
│   ├── xlsx/                   # Excel processing
│   ├── drawio-diagram/         # Diagram generation
│   ├── research/               # Research & decision support
│   ├── product-pitch/          # Business case generator
│   ├── geo-content/            # SEO content generator
│   ├── scout/                  # Intelligence scout
│   ├── ai-industry-intel-digest/ # Deep AI industry analysis
│   ├── deep-decode/            # Blog/article deep decoder
│   ├── capture/                # Conversation capture
│   ├── emerge/                 # Hidden insight surfacing
│   ├── challenge/              # Assumption stress testing
│   ├── conflict/               # Stakeholder conflict detection
│   ├── pm-lens/                # PM perspective transformer
│   ├── discourse-forum/        # Forum interaction
│   ├── chinadaas-email/        # Corporate email
│   ├── skill-optimizer/        # Skill optimization
│   ├── careful/                # Safety mode
│   ├── demo-recorder/          # Demo recording
│   ├── web-recorder/           # Web recording
│   └── pm-agent/               # Router (entry point)
├── knowledge/                  # Shared knowledge base
│   ├── company-context.md      # Company & Redmine config (template)
│   ├── redmine-api-guide.md    # Redmine API reference
│   ├── capability/             # Tool usage guides
│   └── opportunity/            # Business opportunity templates
├── docs/                       # Documentation
│   └── 技能手册.md              # Complete skill manual (Chinese)
├── diagrams/                   # Architecture diagrams
├── AGENTS.md                   # Session startup guide
├── SOUL.md                     # Agent persona definition
├── IDENTITY.md                 # Identity card
├── TOOLS.md                    # Available tools
└── LICENSE                     # Apache 2.0
```

---

## How Skills Are Structured / Skill 结构

Each skill follows a consistent pattern:

```
skills/<skill-name>/
├── SKILL.md           # Main skill definition (prompt + rules + examples)
├── gotchas.md         # Known pitfalls and lessons learned (optional)
├── references/        # Reference materials (API docs, templates, etc.)
├── scripts/           # Helper scripts (Python, Shell)
├── templates/         # Output templates
└── examples/          # Example inputs/outputs
```

The `SKILL.md` is the core file. It defines:
- **Trigger words** — when the skill activates
- **Output specification** — what the skill produces
- **Quality checklist** — self-verification before delivery
- **Gotchas** — hard-won lessons from production use

---

## Design Philosophy / 设计哲学

1. **Output = runnable artifact, not documentation.** Every skill produces something you can use immediately: a file, a Redmine issue, a diagram. Never just a plan.

2. **One sentence triggers a pipeline.** Say "break down this requirement and publish to Redmine" and the system chains `requirement-analysis → pm-write-prd → redmine-publish` automatically.

3. **Battle-tested gotchas.** Each skill includes a `gotchas.md` documenting real failures and their fixes. These are more valuable than the skill definitions themselves.

4. **CJK-first document generation.** All document skills (pptx/docx/xlsx) are designed for Chinese business documents with proper fonts, layouts, and formatting.

5. **Safety by default.** Destructive operations (Redmine writes, email sends, force-push) always require explicit user confirmation.

---

## Contributing / 贡献

Contributions welcome! To add a new skill:

1. Create a directory under `skills/` with a `SKILL.md`
2. Follow the existing skill structure
3. Add trigger words and output specification
4. Include at least one example
5. Submit a PR

---

## License

[Apache License 2.0](LICENSE) - Copyright 2026 Ming Mu (AmoryMing)

---

## Acknowledgements / 致谢

Built with [OpenClaw](https://openclaw.ai) and [Claude](https://claude.ai).

Inspired by the belief that PMs should spend their time thinking, not formatting.
