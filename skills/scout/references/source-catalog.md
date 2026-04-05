# Scout 信息源目录

版本：v1.0 | 更新：2026-03-24

## 通用源（每次必跑，10个）

### 国内源（直连）

| # | 源 | URL | 类型 | 看什么 |
|---|------|-----|------|--------|
| 1 | 量子位 | https://www.qbitai.com/ | 媒体 | AI 产品/融资/政策 |
| 2 | 机器之心 | https://www.jiqizhixin.com/ | 媒体 | 技术深度/论文解读 |
| 3 | 36氪 | https://36kr.com/ | 媒体 | 商业/融资/创业 |

### 国际源（走代理）

| # | 源 | URL | 类型 | 看什么 |
|---|------|-----|------|--------|
| 4 | Hacker News | https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=30 | 社区(API) | 技术趋势/热点讨论 |
| 5 | r/LocalLLaMA | https://www.reddit.com/r/LocalLLaMA/hot.json?limit=20 | 社区(API) | 开源模型/本地部署 |
| 6 | HuggingFace Papers | https://huggingface.co/papers | 学术 | 每日热门论文 |
| 7 | Anthropic Blog | https://www.anthropic.com/news | 官方 | Claude/安全/研究 |
| 8 | OpenAI Blog | https://openai.com/blog | 官方 | GPT/产品/API |
| 9 | SmolAI News | https://news.smol.ai/ | 聚合 | AI 新闻聚合 |
| 10 | LM Arena | https://lmarena.ai/ | 基准 | 模型排名/众测 |

### 补充：Brave Search API

用途：热点补充、多角度验证、专题深挖
```
https://api.search.brave.com/res/v1/web/search?q={query}&freshness=pd&count=20
Header: X-Subscription-Token: <YOUR_BRAVE_API_KEY>
```

## OpenClaw 专题源

| 源 | URL | 看什么 |
|------|-----|--------|
| OpenClaw GitHub | GitHub Releases | 版本更新/新功能 |
| ClawHub | https://clawhub.com/ | 生态/插件/集成 |
| 界面新闻 | https://www.jiemian.com/ | 国内企业动态 |

Brave Search 补充查询：`OpenClaw OR "open claw" OR ClawHub`

## OPC 一人公司专题源

| 源 | URL | 看什么 |
|------|-----|--------|
| 即刻 | 一人公司圈 | 案例/工具/心得 |
| V2EX 分享创造 | https://www.v2ex.com/go/create | 独立开发者产品 |
| 电鸭社区 | https://eleduck.com/ | 远程工作/独立开发 |
| 少数派 | https://sspai.com/ | 效率工具/数字生活 |
| 新华网 | OPC 专题 | 政策/趋势 |

Brave Search 补充查询：`"一人公司" OR "solo founder" OR "indie hacker" AI`

## 扩展源池（按需启用）

继承自 ai-industry-intel-digest 的完整源目录，按需在 config.json 中启用：

### Practitioner
- Karpathy: http://karpathy.github.io/ + @karpathy
- Simon Willison: https://simonwillison.net/
- Ethan Mollick: https://www.oneusefulthing.org/
- Lilian Weng: https://lilianweng.github.io/

### 官方
- Google DeepMind: https://deepmind.google/discover/blog/
- Meta AI: https://ai.meta.com/blog/
- Anthropic Research: https://www.anthropic.com/research

### 社区
- r/MachineLearning: https://www.reddit.com/r/MachineLearning/hot.json
- arXiv cs.CL: https://arxiv.org/list/cs.CL/recent
- GitHub Trending: https://github.com/trending

### 更多媒体
- Stratechery: https://stratechery.com/
- MIT Tech Review: https://www.technologyreview.com/topic/artificial-intelligence/
- The Batch: https://www.deeplearning.ai/the-batch/

## 源优先级规则

1. **Tier 0（每条都看）**：官方博客（Anthropic/OpenAI）+ HN + Reddit
2. **Tier 1（每日扫描）**：量子位/机器之心/36氪 + HuggingFace Papers
3. **Tier 2（事件驱动）**：Brave Search 按关键词补充 + 扩展源池

## 代理规则

- 国内源（量子位/机器之心/36氪/即刻/V2EX/电鸭/少数派）→ 直连
- 国际源（Reddit/HuggingFace/Anthropic/OpenAI/SmolAI/LM Arena）→ `http://127.0.0.1:7890`
- HN API → 直连（Algolia CDN 国内可达）
