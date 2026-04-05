---
name: ai-industry-intel-digest
description: >
  生成 AI 行业深度情报分析。触发条件：用户问 AI 新闻、AI 动态、
  "今天 AI 有什么新消息"、"AI 圈有啥新鲜事"、"今日 AI"、"最近 AI 有什么进展"、
  "帮我看看 AI 新闻"、"AI briefing"、"AI 日报"、"早报"、"晚报"、
  "深度解读"、"行业情报"、"跑一次情报"、"手动触发情报"、
  或任何关于 AI 行业动态/新闻/趋势的询问。
---

# AI Industry Intel Digest — 质量优先版

## 🎯 任务目标

从信息源池采集原始素材，**挑选 3-5 件真正值得分析的事件**，写出有观点、有深度、可读性强的叙事型分析。

**核心原则**：

- **深度 > 广度**：宁可把 3 件事写透，不要把 15 件事列完
- **叙事驱动**：有主线、有论点、有推进节奏（参考：《AI Agents 的现状与困境》）
- **独立判断**：敢下结论，不只是复述事实
- **信号强度优先**：用评分框架筛选，不是靠「来源数量」达标

**黄金参考文章**：见 [references/参考文章.md](../参考文章.md)——切入点是新词/反直觉数字，引用多来源，最后给结构性判断。这是目标写作风格。

---

## 📊 信号强度评分框架（替代原有数量 Gate）

对每条情报按 5 个维度打分，每维度 1-3 分：

| 维度 | 3分 | 2分 | 1分 |
|------|-----|-----|-----|
| **新鲜度** | <24h | 24-72h | >72h |
| **来源权威** | 官方/一线 Practitioner | 知名媒体 | 社区讨论 |
| **多源共振** | 3+ 独立来源 | 2-3 源 | 单源 |
| **实操含义** | 立即影响工作判断 | 中期影响 | 背景了解 |
| **反直觉性** | 颠覆认知 | 确认认知 | 无关 |

**评分 → 深度决策**：
- **10分+** → 深度叙事（3000-5000字）
- **6-9分** → 标准分析（1000-2000字）
- **3-5分** → 速报（300字以内）
- **<3分** → 不写

---

## 🔥 信息筛选漏斗

**L0 必写（全源共振）**：
- 多个一级来源同日报道同一事件（官方 + Practitioner + 社区同时出现）
- 示例：GPT-4o 发布日、Claude 3.5 Sonnet 发布、DeepSeek V3 发布

**L1 应写（高价值单源）**：
- 官方源的能力跃迁公告（不是小更新，是能力阶跃）
- Karpathy / Altman / Amodei 的新文章或重要帖子
- arXiv 论文同时被 HN 首页 + r/ML 讨论（双重筛选通过）
- r/LocalLLaMA 出现大规模众测，结果与官方 benchmark 显著偏差

**L2 选写（有角度才写）**：
- 中国源独有事件：需要提供全局视角才值得写，否则只是翻译
- HN 热门讨论：顶评有反直觉批评才写
- Reddit 实验结论：有统计意义且反直觉才写

**L3 不写**：
- 纯转载/翻译（无新信息，无新角度）
- 模型跑分新闻（除非有反直觉发现）
- 公司 PR 稿（没有引发外部评论的官方声明）

---

## 🗂️ 信息源优先级（重新排序）

### Tier 0 — 黄金源（每条都看）

```
官方：
- https://openai.com/blog
- https://www.anthropic.com/news
- https://platform.openai.com/docs/changelog (API 变更)
- https://support.anthropic.com/en/articles/10089087 (Claude changelog)

Practitioner：
- Karpathy blog: http://karpathy.github.io/ + X: @karpathy
- Simon Willison: https://simonwillison.net/
- Sam Altman X: @sama

社区：
- Hacker News: https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=30
- r/LocalLLaMA: https://www.reddit.com/r/LocalLLaMA/hot.json?limit=20
```

### Tier 1 — 高价值源（每日扫描）

```
官方：
- https://deepmind.google/discover/blog/
- https://blog.google/technology/ai/
- https://ai.meta.com/blog/
- https://www.anthropic.com/research

Practitioner：
- Lilian Weng: https://lilianweng.github.io/
- Ethan Mollick: https://www.oneusefulthing.org/

社区：
- r/MachineLearning: https://www.reddit.com/r/MachineLearning/hot.json?limit=20
- arXiv cs.CL recent: https://arxiv.org/list/cs.CL/recent (配合 HN 过滤)

中国源：
- 量子位: https://www.qbitai.com/
- 机器之心: https://www.jiqizhixin.com/
```

### Tier 2 — 补充源（有事件时查阅）

```
- 36kr: https://36kr.com/information/technology/ (商业/融资/政策)
- Stratechery: https://stratechery.com/ (竞争战略框架)
- HuggingFace blog: https://huggingface.co/blog
- r/artificial: https://www.reddit.com/r/artificial/hot.json (公众情绪基线)
- Papers With Code: https://paperswithcode.com/
- MIT Tech Review AI: https://www.technologyreview.com/topic/artificial-intelligence/
```

---

## 🔧 工作流程（总计 ~2小时）

### 第一步：采集 + 筛选（20-30 分钟）

**快速扫描 Tier 0 源**：

```bash
# Tier 0 并行采集（黄金源，必须）
curl -s --proxy "http://127.0.0.1:7890" "https://openai.com/blog" > /tmp/openai.html &
curl -s --proxy "http://127.0.0.1:7890" "https://www.anthropic.com/news" > /tmp/anthropic.html &
curl -s "https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=30" > /tmp/hn.json &
curl -s --proxy "http://127.0.0.1:7890" \
  -A "Mozilla/5.0" "https://www.reddit.com/r/LocalLLaMA/hot.json?limit=20" > /tmp/llama.json &
curl -s --proxy "http://127.0.0.1:7890" "https://www.qbitai.com/" > /tmp/qbitai.html &
wait

# Brave Search 补充热点（过去24h）
curl -s --proxy "http://127.0.0.1:7890" --compressed \
  -H "Accept: application/json" \
  -H "X-Subscription-Token: <YOUR_BRAVE_API_KEY>" \
  "https://api.search.brave.com/res/v1/web/search?q=AI+news+major+announcement&freshness=pd&count=20" > /tmp/brave.json
```

**评分筛选**：

对采集到的所有事件，用信号强度框架快速打分，找出今天值得写的 3-5 件事。
目标不是采集越多越好，而是找到高质量的主题。

### 第二步：深挖高分事件（30-40 分钟）

**对每个 10分+ 事件**：
- 找 5-10 个独立来源（重点找不同视角：官方 vs 社区 vs 中国源）
- 特别寻找：有没有反直觉的发现？社区批评和官方定性有没有偏差？
- 抓取原文关键段落，保留原文引号

```bash
# 深挖示例：对 HN 热门事件找多角度来源
# 1. 抓官方原文完整内容
curl -s --proxy "http://127.0.0.1:7890" "{官方URL}" | python3 -c "
import sys, re
html = sys.stdin.read()
text = re.sub(r'<[^>]+>', '', html)
text = re.sub(r'\s+', ' ', text).strip()
print(text[:8000])
" > /tmp/topic_official.txt

# 2. 抓 Simon Willison 的评论（如有）
curl -s --proxy "http://127.0.0.1:7890" "https://simonwillison.net/" | grep -A5 "关键词" > /tmp/topic_simon.txt

# 3. 抓 HN 评论区（顶评最有价值）
curl -s "https://hn.algolia.com/api/v1/search?query={关键词}&tags=comment&hitsPerPage=20" > /tmp/topic_hn_comments.json
```

### 第三步：写作（60-80 分钟）

**确定今日主线问题**（例：「AI Agent 的真实能力边界在哪？」「消费者 AI 市场格局正在改变吗？」）

**文章结构**（根据内容灵活调整）：

```markdown
## 文章结构模板

### 钩子开头（200-400字）
- 用一个具体细节/反直觉数字/新词切入
- 不要用「今天 XX 发布了……」开头
- 建立今日主线

### 核心叙事（主体，按深度决定长度）
- 叙事驱动，段落流动，不用 bullet 做主体
- 多源编织：不同来源的信息融合成连贯故事
- 引用原文时用引号 + 来源说明
- 每引入新来源时有自然过渡，不是罗列

### 小爪观点（400-600字）
- 独立判断，不是复述
- 明确说「我认为」，给出理由
- 可以有不确定性，但要说明不确定的边界

### 结尾落地（100-200字）
- 接下来 72h 关注什么
- 读者具体可以做什么调整
```

**写作风格要求**：
- ✅ 叙事驱动，有主线、有论点、有推进节奏
- ✅ 原文引用（用引号标注，说明来源，保留语气）
- ✅ 有态度：敢下判断，给出独立解读（「小爪观点」）
- ✅ 口语化但不随意：像《晚点》《虎嗅》深度稿
- ✅ 关键术语保留英文（Agent、benchmark、inference）
- ❌ 不用 bullet list 做主体内容（引用列表除外）
- ❌ 不堆砌来源（5个好来源 > 20个浅来源）
- ❌ 不做无端预测（每个判断要有证据基础）

### 第四步：发布 + 归档（10 分钟）

**飞书文档**（必须创建）：

```json
{
  "title": "📊 AI 情报 | {YYYY-MM-DD} | {今日主线主题}"
}
```

**文档结构**（严格按此顺序，不要添加简化版/摘要版）：
1. 今日主线问题（200-400 字钩子开头）
2. 深度分析正文（核心叙事，按主题展开）
3. 小爪观点（400-600 字独立判断）
4. 72h Watchlist（接下来关注什么）
5. 参考来源（URL 列表）

**⚠️ 禁止**：
- ❌ 不要写简化版/摘要版/核心总结（用户只看完整深度分析）
- ❌ 不要在开头放"一句话总结"（用钩子开头，不是摘要）
- ❌ 不要在结尾重复正文内容

**消息卡片**（推送到「智能助手」群）：

```markdown
# 📊 AI 情报 | {YYYY-MM-DD}

> **{今日最重要的一句话判断}**

今日主题：{3-5个主题，一句话描述}

---

📄 **完整分析**：[点击打开飞书文档]({doc_url})

> 信号强度最高：{最高分事件}（{分数}分）| 分析深度：{浅/中/深}
```

**memory 归档**：

在 `memory/{YYYY-MM-DD}.md` 追加：
```text
[AI-INTEL] {YYYY-MM-DD} 核心主题
今日主线：{主线问题}
结论：{一句话总结}
最高信号事件：{事件名}（{分数}分）
标签：#ai-intel #日报
```

---

## ✍️ 写作风格参考

### 参考文章写法（钩子类型总结）

1. **新词钩子**：「最近 AI 圈最火的一个新词，叫 SaaSpocalypse，SaaS 末日」
2. **反直觉数据钩子**：「一张截图在 AI 圈悄悄流传。App Store 第一名不是 TikTok，是 Claude」
3. **措辞变化钩子**：「他们第一次承认模型在某些任务上已经超过初级工程师。这个定语之前从没出现过」
4. **时间压缩钩子**：「Llama 3.1 发布后 72 小时，r/LocalLLaMA 做了一件官方没做的事」

### 来源引用方式

✅ 正确：
> Hacker News 上，一个帖子里最高赞评论（847分）说：「I'm not giving it access to my email.」官方发布材料里，「隐私」这个词出现了 0 次。

❌ 错误：
> 根据 Hacker News 的讨论，用户对隐私表示担忧。

### 「小爪观点」写法

**结构**：我认为 {结论} + 因为 {证据1} + {证据2} + 但要注意 {反例/边界}

**示例**：
> 我倾向于认为这是结构性变化的起点，而不是终点。用户在移动，但移动能否持续，取决于两件事：服务稳定性（新用户遇到中断会很快离开）和产品深度（能否替代 ChatGPT 已经建立的使用习惯）。App Store 榜单不等于市场份额，但它代表着一个信号：有相当多的人愿意主动换一个「可信任」的 AI 助手。

---

## 🧪 运行后验证

- [ ] 今日最重要事件的信号强度评分是否 ≥ 6分
- [ ] 文章是否有钩子开头（不是「今天XX发布了」）
- [ ] 是否有至少 2 个原文引用（用引号）
- [ ] 是否有「小爪观点」（独立判断，不只是复述）
- [ ] 结尾是否有 72h 关注点或可执行建议
- [ ] 飞书文档已创建，消息卡片已发送
- [ ] memory/{date}.md 已更新

---

## 🔄 失败处理

| 失败类型 | 处理方式 |
|----------|----------|
| 源采集失败（网络）| 重试 2 次；仍失败则标注「源不可达」，用可用来源继续 |
| 今日无高分事件（全部 <6分）| 降低标准，写 2 个 5分+ 事件的标准分析 |
| 飞书文档创建失败 | Fallback 到 `output/{date}-ai-intel.md` |
| 写作超时（>90分钟）| 输出当前内容，标注「待补充」章节 |

---

## 📝 配置变更记录

| 日期 | 变更 | 原因 |
|------|------|------|
| 2026-03-07 | 重构为「质量优先版」 | 原版数量指标驱动，导致凑字数现象；改用信号强度评分框架 |
| 2026-03-07 | 信息源精简为 Tier 0/1/2 | 减少采集噪声，聚焦高信号来源 |
| 2026-03-07 | 写作规范增加黄金参考文章 | 锚定具体写作风格，而不是抽象描述 |
| 2026-03-07 | 工作流从 40+40+80 改为 20+30+60+10 | 减少采集时间，增加分析和写作时间 |
| 2026-03-05 | v2.0：质量 Gate 大幅提升，添加插图/视频要求 | 用户要求深度版 |

---

> *Skill 版本：v3.0（质量优先版） | 最后更新：2026-03-07 | 黄金参考：references/参考文章.md | 完整分析方法：[飞书文档](https://open.feishu.cn/docx/SyRSdn09KoKZ76xPuHicKyZUnLc)*
