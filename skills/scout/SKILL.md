---
name: scout
description: >
  情报侦察兵。四层输出：新闻速览 + 深度解读 + 可能商机 + 专题追踪。
  触发词：/scout、情报、今天有什么新鲜事、AI 新闻、行业动态、scout、
  跑一次情报、市场有什么动静、有什么新消息。
user_invocable: true
---

# /scout -- 情报侦察兵

一次跑出四层情报：速览 → 深度 → 商机 → 专题追踪。
速览给广度，深度给判断，商机碰公司能力，专题追踪 diff 变化。

## 四层输出结构

```
/scout 跑一次 →

第一层：新闻速览
  10 条精选，表格，带信号评分（1-15分，5维度x3分）
  标注来源、类型标签、新鲜度

第二层：深度解读
  挑 1-3 件高分事件（10分+）写叙事分析
  有观点、有原文引用、有判断

第三层：可能商机
  简短概要（3-5句话点到为止）
  值得深挖的标注"建议跑 /intel 深挖"

第四层：专题追踪
  和上次跑的结果对比，标注"新增/变化/消失"
```

---

## 第一层：新闻速览

### 信号评分框架

对每条情报按 5 个维度打分，每维度 1-3 分，满分 15：

| 维度 | 3分 | 2分 | 1分 |
|------|-----|-----|-----|
| **新鲜度** | <24h | 24-72h | >72h |
| **来源权威** | 官方/一线 Practitioner | 知名媒体 | 社区讨论 |
| **多源共振** | 3+ 独立来源 | 2-3 源 | 单源 |
| **实操含义** | 立即影响工作判断 | 中期影响 | 背景了解 |
| **反直觉性** | 颠覆认知 | 确认认知 | 无新意 |

### 输出格式

```markdown
| # | 事件 | 评分 | 来源 | 标签 | 新鲜度 |
|---|------|------|------|------|--------|
| 1 | ... | 12/15 | Anthropic 官方 | 模型发布 | <24h |
| 2 | ... | 10/15 | HN + Reddit | 开源工具 | <24h |
| ... | | | | | |
```

### 评分 → 深度决策

- **10分+** → 进入第二层深度解读
- **6-9分** → 留在速览表格，一句话点评
- **3-5分** → 列标题即可
- **<3分** → 不收录

---

## 第二层：深度解读

挑 1-3 件 10分+ 事件，写叙事分析。

### 写作规范

**核心原则**：
- 深度 > 广度，宁可把 1 件事写透
- 叙事驱动，有主线、有论点、有推进节奏
- 独立判断，敢下结论，不只是复述事实

**钩子开头**（不用"今天XX发布了"）：
1. 新词钩子：「最近 AI 圈最火的一个新词，叫 SaaSpocalypse」
2. 反直觉数据钩子：「App Store 第一名不是 TikTok，是 Claude」
3. 措辞变化钩子：「他们第一次承认模型在某些任务上已经超过初级工程师」
4. 时间压缩钩子：「Llama 3.1 发布后 72 小时，r/LocalLLaMA 做了一件官方没做的事」

**"小爪观点"模式**：
结构 = 我认为{结论} + 因为{证据} + 但要注意{边界}

示例：
> 我倾向于认为这是结构性变化的起点，而不是终点。用户在移动，但移动能否持续，
> 取决于两件事：服务稳定性和产品深度。App Store 榜单不等于市场份额，
> 但它代表着一个信号：有相当多的人愿意主动换一个「可信任」的 AI 助手。

**来源引用方式**：

正确：
> Hacker News 上，最高赞评论（847分）说：「I'm not giving it access to my email.」
> 官方发布材料里，「隐私」这个词出现了 0 次。

错误：
> 根据 Hacker News 的讨论，用户对隐私表示担忧。

**写作风格**：
- 叙事驱动，不用 bullet 做主体
- 原文引用用引号+来源说明
- 口语化但不随意，像《晚点》《虎嗅》深度稿
- 关键术语保留英文（Agent、benchmark、inference）
- 不堆砌来源（5个好来源 > 20个浅来源）
- 不做无端预测（每个判断要有证据基础）

---

## 第三层：可能商机

读 `vault/1-knowledge/opportunity/公司业务上下文.md`，把高分事件和公司能力做简单碰撞。

**输出要求**：
- 每条商机 3-5 句话，点到为止
- 说清楚"这件事可能意味着什么商机"
- 如果值得深挖，标注 **"建议跑 /intel 深挖"**
- 不做完整五步证据链（那是 /intel 的活）

**碰撞逻辑**：
1. 从速览表中找有实操含义的事件
2. 对照公司能力清单（数据能力、技术能力、客户资源、资质）
3. 如果能力和需求有交集 → 输出简短商机概要
4. 没交集就跳过，不硬凑

---

## 第四层：专题追踪

### 预设专题

**OpenClaw 生态**：
- 追踪维度：厂商数量、状态变化、价格变动、生态事件、新工具/新集成
- 状态文件：`state/tracking-openclaw.json`
- 专题源：OpenClaw GitHub Releases, ClawHub, 界面新闻

**OPC 一人公司**：
- 追踪维度：人物/案例/工具/政策变化
- 状态文件：`state/tracking-opc.json`
- 专题源：即刻(一人公司圈), V2EX分享创造(RSS), 电鸭社区(RSS), 少数派(RSS), 新华网OPC专题

### Diff 逻辑

每次跑 /scout：
1. 读 `state/tracking-*.json`（上次状态）
2. 采集新数据
3. 对比 diff：**新增** / **变化** / **消失**
4. 更新 tracking JSON
5. 输出中明确标注变化类型

首次运行时如果 state/ 下没有 tracking JSON，初始化空状态并标注"首次采集，无 diff 基线"。

### 输出格式

```markdown
### OpenClaw 生态 (vs. 上次: YYYY-MM-DD)

- [新增] XX 厂商宣布支持 OpenClaw 协议
- [变化] YY 的价格从 $X 调整到 $Y
- [消失] ZZ 项目已归档/停更

### OPC 一人公司 (vs. 上次: YYYY-MM-DD)

- [新增] 某某用 AI 做到月收入 $XX
- [变化] 某工具从免费转付费
```

---

## 数据源

### 通用源（10个，每次必跑）

| # | 源 | URL | 代理 |
|---|------|-----|------|
| 1 | 量子位 | https://www.qbitai.com/ | 直连 |
| 2 | 机器之心 | https://www.jiqizhixin.com/ | 直连 |
| 3 | 36氪 | https://36kr.com/ | 直连 |
| 4 | Hacker News API | https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=30 | 直连 |
| 5 | r/LocalLLaMA | https://www.reddit.com/r/LocalLLaMA/hot.json?limit=20 | proxy |
| 6 | HuggingFace Papers | https://huggingface.co/papers | proxy |
| 7 | Anthropic Blog | https://www.anthropic.com/news | proxy |
| 8 | OpenAI Blog | https://openai.com/blog | proxy |
| 9 | SmolAI News | https://news.smol.ai/ | proxy |
| 10 | LM Arena | https://lmarena.ai/ | proxy |

### OpenClaw 专题源

- OpenClaw GitHub Releases
- ClawHub
- 界面新闻

### OPC 专题源

- 即刻（一人公司圈）
- V2EX 分享创造（RSS）
- 电鸭社区（RSS）
- 少数派（RSS）
- 新华网 OPC 专题

### 补充：Brave Search API

```bash
curl -s --proxy "http://127.0.0.1:7890" --compressed \
  -H "Accept: application/json" \
  -H "X-Subscription-Token: <YOUR_BRAVE_API_KEY>" \
  "https://api.search.brave.com/res/v1/web/search?q={query}&freshness=pd&count=20"
```

---

## 采集方式

并行 curl，需要代理的走 proxy，国内源直连。

```bash
# === 通用源并行采集 ===

# 国内源（直连）
curl -s "https://www.qbitai.com/" > /tmp/scout-qbitai.html &
curl -s "https://www.jiqizhixin.com/" > /tmp/scout-jiqizhixin.html &
curl -s "https://36kr.com/" > /tmp/scout-36kr.html &
curl -s "https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=30" > /tmp/scout-hn.json &

# 国外源（走代理）
PROXY="http://127.0.0.1:7890"
curl -s --proxy "$PROXY" -A "Mozilla/5.0" \
  "https://www.reddit.com/r/LocalLLaMA/hot.json?limit=20" > /tmp/scout-llama.json &
curl -s --proxy "$PROXY" "https://huggingface.co/papers" > /tmp/scout-hf.html &
curl -s --proxy "$PROXY" "https://www.anthropic.com/news" > /tmp/scout-anthropic.html &
curl -s --proxy "$PROXY" "https://openai.com/blog" > /tmp/scout-openai.html &
curl -s --proxy "$PROXY" "https://news.smol.ai/" > /tmp/scout-smolai.html &
curl -s --proxy "$PROXY" "https://lmarena.ai/" > /tmp/scout-lmarena.html &

# Brave Search 补充
curl -s --proxy "$PROXY" --compressed \
  -H "Accept: application/json" \
  -H "X-Subscription-Token: <YOUR_BRAVE_API_KEY>" \
  "https://api.search.brave.com/res/v1/web/search?q=AI+news+major+announcement&freshness=pd&count=20" \
  > /tmp/scout-brave.json &

wait
```

### 深挖高分事件

```bash
# 对 10分+ 事件找多角度来源
# 1. 抓官方原文
curl -s --proxy "$PROXY" "{官方URL}" | python3 -c "
import sys, re
html = sys.stdin.read()
text = re.sub(r'<[^>]+>', '', html)
text = re.sub(r'\s+', ' ', text).strip()
print(text[:8000])
" > /tmp/scout-topic-official.txt

# 2. HN 评论区
curl -s "https://hn.algolia.com/api/v1/search?query={关键词}&tags=comment&hitsPerPage=20" \
  > /tmp/scout-topic-hn-comments.json

# 3. Brave 多角度搜索
curl -s --proxy "$PROXY" --compressed \
  -H "Accept: application/json" \
  -H "X-Subscription-Token: <YOUR_BRAVE_API_KEY>" \
  "https://api.search.brave.com/res/v1/web/search?q={事件关键词}&freshness=pd&count=10" \
  > /tmp/scout-topic-brave.json
```

---

## 工作流

```
第一步：采集+筛选（20-30分钟）
  并行 curl 抓取 10 通用源 + 专题源
  信号评分筛选，产出速览表格草稿

第二步：深挖高分事件（30-40分钟）
  对 10分+ 事件找多角度来源
  抓原文关键段落，保留原文引号

第三步：生成四层输出（30-40分钟）
  第一层：新闻速览表格（10条精选）
  第二层：深度解读叙事（1-3件高分事件）
  第三层：可能商机概要（碰公司能力，3-5句话）
  第四层：专题 diff（对比 tracking JSON）

第四步：存储+发布（5分钟）
  更新 state/tracking-*.json
  写入 vault/05_Inbox/scout-{YYYY-MM-DD}.md
  生成 /tmp/scout-{date}.html（可视化）
  自动打开浏览器
```

---

## 存储设计

### 文件结构

```
.claude/skills/scout/
├── SKILL.md              # 本文件
├── config.json           # 用户配置
├── references/           # 参考资料
│   ├── source-catalog.md # 信息源完整目录
│   └── writing-style.md  # 写作风格参考
└── state/
    ├── last-run.json           # 上次运行元数据
    ├── tracking-openclaw.json  # OpenClaw 专题追踪状态
    └── tracking-opc.json       # OPC 专题追踪状态
```

### 配置文件

读 `config.json` 获取运行参数。首次运行如果不存在，创建默认配置。

### 输出文件

**Markdown**：`vault/05_Inbox/scout-{YYYY-MM-DD}.md`

文档结构：
```markdown
# Scout 情报 | {YYYY-MM-DD}

## 一、新闻速览

| # | 事件 | 评分 | 来源 | 标签 | 新鲜度 |
|---|------|------|------|------|--------|
...

## 二、深度解读

### {事件标题}
{叙事分析...}

#### 小爪观点
{独立判断...}

## 三、可能商机

### {商机方向}
{3-5句话概要}
> 建议跑 /intel 深挖

## 四、专题追踪

### OpenClaw 生态 (vs. {上次日期})
- [新增] ...
- [变化] ...

### OPC 一人公司 (vs. {上次日期})
- [新增] ...
- [变化] ...

---
来源列表：
- ...
```

**HTML 可视化**：`/tmp/scout-{YYYY-MM-DD}.html`

设计风格：
- 字体：Newsreader（衬线，正文）+ DM Sans（无衬线，标题/标签）
- 配色：bg=#F6F5F2, accent=#1D6B50, red=#B34434, blue=#2D6FA0, amber=#C28210
- 卡片式布局
- 信号评分用圆点热度指示（绿=高分，黄=中分，灰=低分）
- 四个 section 对应四层输出
- 生成后自动打开浏览器：`python3 -c "import webbrowser; webbrowser.open('file:///tmp/scout-{date}.html')"`

---

## 状态管理

### last-run.json

```json
{
  "date": "2026-03-24",
  "timestamp": "2026-03-24T10:30:00+08:00",
  "stats": {
    "sources_fetched": 10,
    "signals_collected": 45,
    "signals_scored": 10,
    "deep_dives": 2,
    "opportunities": 1
  },
  "top_signal": {
    "title": "...",
    "score": 12
  }
}
```

### tracking-openclaw.json

```json
{
  "last_updated": "2026-03-24",
  "vendors": [
    {"name": "XX", "status": "active", "price": "$Y/mo", "first_seen": "2026-03-24"}
  ],
  "ecosystem_events": [
    {"date": "2026-03-24", "event": "..."}
  ],
  "metrics": {
    "total_vendors": 0,
    "active_projects": 0
  }
}
```

### tracking-opc.json

```json
{
  "last_updated": "2026-03-24",
  "cases": [
    {"name": "XX", "revenue": "$Y/mo", "tool": "ZZ", "first_seen": "2026-03-24"}
  ],
  "tools": [
    {"name": "XX", "status": "free/paid", "first_seen": "2026-03-24"}
  ],
  "policy_events": [
    {"date": "2026-03-24", "event": "..."}
  ]
}
```

---

## 失败处理

| 失败类型 | 处理方式 |
|----------|----------|
| 源采集失败（网络） | 重试 2 次；仍失败标注"源不可达"，用可用来源继续 |
| 今日无高分事件（全部 <6分） | 降低标准，写 2 个 5分+ 事件的标准分析 |
| 公司业务上下文文件不存在 | 跳过第三层商机，标注"缺少公司上下文" |
| tracking JSON 不存在 | 初始化空状态，标注"首次采集，无 diff 基线" |
| HTML 生成失败 | Fallback 到纯 Markdown 输出 |
| 写作超时（>90分钟） | 输出当前内容，标注"待补充"章节 |

---

## 重要约束

- 中文输出，说人话，不堆术语
- 不用 emoji
- 商机层要简短，3-5句话，不做完整五步证据链
- 专题追踪的 diff 要明确标注变化类型
- 深度解读不用 bullet 做主体，叙事驱动
- 每个判断要有证据基础，不做无端预测

---

## 参数

- 无参数：跑全部四层
- `/scout --quick`：只跑第一层速览
- `/scout --topic openclaw`：只跑 OpenClaw 专题追踪
- `/scout --topic opc`：只跑 OPC 专题追踪
- `/scout --no-html`：不生成 HTML，只输出 Markdown

---

## 运行后验证

- [ ] 速览表格有 10 条精选，评分合理
- [ ] 至少 1 篇深度解读有钩子开头（不是"今天XX发布了"）
- [ ] 深度解读有至少 2 个原文引用（用引号）
- [ ] 深度解读有"小爪观点"（独立判断）
- [ ] 商机层碰了公司能力，不是空对空
- [ ] 专题追踪有 diff 标注
- [ ] state/ 下 JSON 已更新
- [ ] vault/05_Inbox/scout-{date}.md 已写入
- [ ] /tmp/scout-{date}.html 已生成并打开

---

> *Skill 版本：v1.0 | 创建：2026-03-24 | 合并自：ai-industry-intel-digest v3.0 + intel v1.0*
