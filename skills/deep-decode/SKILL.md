---
name: deep-decode
description: "AI 大厂/顶级个人博客深度拆解器 v3。把博客/推文拆解为：观点密度极高的深度解读 + 漫画风信息图 + 图文 Word 文档 + 播客音频。四件套全方位产出。当用户说'拆解这篇文章'、'解读一下'、'深度分析这个帖子'、'拆解博客'、给出博客/推文URL时触发。Also triggers on: decode, deep decode, break down this post, analyze this blog, 拆解, 解读."
argument-hint: "[URL] [--quick 速拆|--deep 深拆(默认)|--md-only 不出文档|--podcast 含播客]"
user_invocable: true
---

# /deep-decode -- AI 博客深度拆解器 v3

不是翻译，不是摘要，是**用自己的框架重构原文逻辑，产出观点密度极高的深度解读**。

v3 升级：**四件套产出** -- vault 知识节点（.md）+ 漫画风信息图（SVG）+ 图文文档（.docx）+ 播客音频（.mp3）。
拆解完能看、能读、能听、能转发。

---

## 触发判断

- 用户给了博客/推文 URL（claude.com/blog, anthropic.com, openai.com, langchain.dev, vercel.com, x.com 长推等）
- "拆解"、"解读"、"分析这篇文章"、"这篇文章说了什么"
- 隐含："XX 发了篇博客"、"看看这个帖子"

---

## 铁律

1. **不是翻译是重构** -- 用自己的框架重新组织原文逻辑，不跟着原文顺序走
2. **观点密度 > 信息密度** -- 每个段落必须有"所以这意味着..."的判断，不搬运信息
3. **造概念** -- 如果原文揭示了一个没有名字的现象，给它起名字（如"建造鸿沟""高低语境"）
4. **跨信号交叉验证** -- 不孤立解读，必须拉至少 2-3 个外部信号源佐证或反驳
5. **说人话** -- 像《晚点》《虎嗅》深度稿，叙事驱动，不用 bullet 做主体
6. **敢下判断但保持客观** -- 必须有明确的分析结论，但基于证据推导，不用"我认为"，保持客观中立的第三方视角
7. **图文一体** -- 关键章节配 SVG 信息图，不是装饰，是用视觉语言压缩复杂逻辑

---

## 产出形态

每次拆解最多产出 **四件套**（按模式裁剪）：

| 产出 | 位置 | 用途 | 模式 |
|------|------|------|------|
| vault 知识节点 | `{slug}.md` | 知识库双链、/emerge /challenge | 所有 |
| 概念可视化图 | `{slug}/*.svg` + 原站截图 | 独立传播、社交媒体 | --deep |
| 图文 Word 文档 | `{slug}/【AI笔记MMDD】{标题}.docx` | 团队分享、论坛发布 | --deep |
| 播客音频 | `{slug}/podcast.mp3` | 通勤/碎片时间听 | --podcast |

路径前缀 `vault/1-knowledge/ai-frontier/decode/`，`{slug}` = `YYYY-MM-DD-英文短名`。

---

## 工作流

### Phase 0: 抓原文 + 截图（3分钟）

```
用户给 URL →
  1. WebFetch 抓原文全文
  2. 如果是 x.com 长推，尝试 WebFetch；失败则 tavily_extract
  3. Playwright 截取原文网页截图（保存到 {slug}/screenshots/）
     - 博客：截取标题+首屏+关键图表
     - 推文：截取完整推文卡片（含互动数据）
  4. 记录原文引用的数据/图表/链接
  5. 识别：作者是谁、什么身份、为什么他说这话有分量
```

### Phase 1: 结构解剖（5分钟）

不急着写，先拆骨架：

1. **核心论点**：这篇文章到底在说什么？一句话
2. **隐含假设**：作者没说出来但默认成立的前提是什么？
3. **关键证据**：支撑论点的最强 2-3 个证据/数据/案例
4. **盲区**：作者刻意没提或轻描淡写的是什么？为什么？
5. **读者画像**：这篇文章写给谁看的？对我们意味着什么不同？
6. **可视化规划**：哪 2-4 个概念适合图形化？用什么形式（对比图/流程图/矩阵/隐喻图）？

### Phase 2: 跨信号搜集（10分钟）

用 tavily_search + tavily_research 搜集交叉验证信号：

| 搜什么 | 为什么 |
|--------|--------|
| 同一作者的其他发言 | 看他一贯立场，判断这次是常规输出还是转向信号 |
| 同一话题的竞品/对手观点 | 看行业共识还是分歧 |
| 实际用户/从业者反馈 | HN评论、Reddit讨论、即刻/V2EX |
| 相关数据/benchmark | 验证原文引用的数据是否靠谱 |
| vault 内已有知识 | grep vault/ 看有没有相关历史分析可以交叉引用 |

**至少找到 3 个外部信号源**，用于佐证、补充或反驳原文观点。

### Phase 3: 写作 + 可视化设计（20-30分钟）

**文字和图同步产出。**

按照 [references/writing-style.md](references/writing-style.md) 的风格规范写作。

**核心结构**（不是模板，是思维框架，实际写作叙事驱动）：

```
1. 钩子开头（不用"今天XX发布了..."）
   - 反直觉数据、新词、措辞变化、时间压缩，任选一种

2. 作者身份 + 为什么值得关注（1-2句）

3. 核心论点重构
   - 用自己的话重述，加入自己的框架
   - 如果原文有隐含假设，先揭示再展开

4. 逐点深拆（原文的 3-5 个关键主张）
   - 每个主张：原文说了什么 → 这意味着什么 → 外部信号佐证/反驳
   - 用原文引号保留关键原话（不要意译掉精华）
   - [SVG] 在概念最抽象的 2-4 处配可视化图

5. 原创框架/概念（如果有的话）
   - 给没名字的现象起名字
   - [SVG] 用图形表达概念结构关系

6. 盲区与反面论证
   - 作者没说的、刻意避开的、过于乐观的
   - "但要注意..."

7. 对 AI 从业者/实践者来说意味着什么
   - 具体到：这改变了怎么做产品/怎么做技术选型/怎么看行业
   - 如果有可执行的 action，直接说

8. 本期关键词（3-8 个）
   - 文中出现的前沿术语/圈内黑话/新造概念
   - 每个词：英文原词 + 一段大白话解释 + 为什么值得知道
   - 风格：让读者觉得"看完这篇我知道了几个很内行的词"
```

### Phase 3b: 事实核查 + QA（5-10分钟）

写完初稿，**先过 fact-check 再出终稿**。不跳过。

**步骤**：

1. **提取事实声明** -- 扫描 Phase 3 产出的初稿，提取所有事实性声明：
   - 数据/数字（"性能提升 40%"、"上线 3 个月"）
   - 时间线（"2025 年发布"、"去年宣布"）
   - 人物角色/身份（"前 Google 工程师"、"CEO"）
   - 许可证/开源状态（"已开源"、"MIT 协议"）
   - 最高级声明（"最大的"、"第一个"、"唯一"）

2. **调用 /fact-checker** -- 用 tavily_search + 原文对照，逐条核实：
   - 原文明确说了的 → 核对原文原话，确保没有意译走样
   - 交叉验证补充的 → 核对信源，确保不是 AI 搜索的幻觉
   - 自己推断的 → 标注"分析判断"而非陈述为事实

3. **QA 自检清单**：
   - [ ] 所有数字/日期可溯源（原文引用 or 外部信源 URL）
   - [ ] 没有把"源码可见"说成"开源"之类的措辞升级
   - [ ] 原文引用的英文原话与原文一致（不是凭记忆写的）
   - [ ] 人名、公司名、产品名拼写正确
   - [ ] 因果关系没有过度推断（"导致"vs"相关"）
   - [ ] 盲区/反面论证部分没有编造不存在的批评

4. **修正 → 终稿** -- 修正发现的问题，产出终稿后再进入 Phase 4 打包

**跳过条件**：用户明确说"跳过 fact-check" 或 `--quick` 模式。

---

### Phase 4: 产出打包

#### 4a. vault 知识节点（.md）-- 所有模式都执行

保存到 `vault/1-knowledge/ai-frontier/decode/{slug}.md`

```markdown
---
title: {中文标题}
source: {原文URL}
author: {作者名} ({身份})
date: {原文发布日期}
decoded: {拆解日期}
tags: [AI产品, PM, ...]
---

{正文内容 -- 纯文字版，图片用 ![描述]({slug}/material/pngs/xx.png) 引用}

---

## 本期关键词

**{术语}** -- {大白话解释。为什么值得知道}
（3-8 个前沿术语/圈内黑话/新造概念，让读者觉得"看完知道了几个很内行的词"）

## 原文关键引用

> "{英文原话}"（中文翻译）-- {作者}

## 引用

1. [{原文标题}]({原文URL}) -- 本期拆解原文
2. [{来源1标题}]({URL}) -- {一句话说明关联}
3. [{来源2标题}]({URL})
（原文链接必须在第 1 条，英文引用必须附中文翻译）
```

Wikilink: 正文中对已有 vault 文件用 `[[文件名]]` 做双链。
反向更新: 如果拆解内容与 vault 中已有文件强相关，在已有文件末尾追加链接。

#### 4b. 概念可视化 + 图文文档（--deep 模式）

**目录结构**：
```
vault/1-knowledge/ai-frontier/decode/{slug}/
├── screenshots/
│   ├── original_page.png      ← Playwright 原网站截图
│   └── tweet_card.png         ← 推文卡片截图
├── 00_系列封面.svg
├── 01_xxx.svg                 ← 概念可视化图
├── 02_xxx.svg
├── material/
│   ├── pngs/                  ← SVG→PNG (2x)
│   └── create_doc.js
├── 【AI笔记MMDD】标题.docx
└── 【AI笔记MMDD】标题.md
```

**SVG 概念可视化设计**（详见 [references/svg-design.md](references/svg-design.md)）：

两种风格，按内容选择：

**风格 A：概念漫画图** -- 用图形隐喻讲解抽象 AI 概念
- 手绘线条感（stroke-linecap: round），可有简笔角色或纯图形隐喻
- 适合：对比（旧 vs 新）、隐喻、因果关系
- 图形排列符合认知规律（总分总、因果链）

**风格 B：结构化图形** -- 流程图、矩阵、层级关系
- Notion 式日间主题：白底 #FFFFFF / 极浅灰 #F7F7F5
- 文字 #37352F，强调 #2383E2（蓝），辅助 #EB5757(红) #4DB6AC(绿) #FFB020(黄)
- 干净留白，现代感，无多余装饰

共通规则：
- 字体：`PingFang SC, Inter, sans-serif`（中文在前！）
- 宽度 800，每张图是独立可传播的知识单元
- 避免特殊 Unicode 符号

**执行步骤**：
1. 制作 SVG（2-4 张 + 封面）
2. `cairosvg.svg2png(scale=2)` 转 PNG
3. 基于 [references/create_sharing_doc_template.js](references/create_sharing_doc_template.js) 生成 docx
4. docx 中嵌入可视化图 + 原站截图

#### 4c. 播客音频（--podcast 模式）

详见 [references/podcast-pipeline.md](references/podcast-pipeline.md)。

**听感目标**：节奏快不拖拉 / BGM 不抢戏 / 像朋友聊天 / 轻松氛围传递严肃知识
**标杆参考**：声动早咖啡（小宇宙FM）

**步骤 1：脚本生成**（DeepSeek，$0.002/次）
- 口语化独白，加语气词（"嗯""其实""对吧"），像朋友聊天不像念稿
- 开头 2-3 句话直接说最重要的结论，不铺垫
- 话题切换处标注 [转场]，结尾总结 3 个关键词
- 严格控制 2500-3000 字（10-12 分钟）
- 可选 `--dual` 切双人对话（A 男分析 + B 女追问）

**步骤 2：TTS 合成**（豆包 TTS，~$0.03/期）
- 代码：`archive/探索项目/完全复制体/voice_agent/src/tts_doubao.py`
- 男声：`zh_male_jingqiangkanye_moon_bigtts`
- 女声：`zh_female_roumeinvyou_emo_v2_mars_bigtts`
- 备用零成本：edge-tts + `rate="+15%"`

**步骤 3：音效 + 混音**
- 固定品牌片头（3-5 秒，音乐+人声"AI 前沿拆解"）
- 话题转场：纸张翻动音效（~0.5 秒）
- BGM 全程铺底，正文部分降 28dB（极低，不抢戏）
- 段落间停顿 200ms（紧凑节奏）
- ffmpeg 后处理：loudnorm -16 LUFS + LRA 4（声音稳定）
- 音效素材存 `references/bgm/`（intro.mp3 / page-turn.mp3 / lofi-podcast-bg.mp3）

### Phase 5: 入库 + 日志（2分钟）

追加到 `state/decode-log.jsonl`：

```json
{"date": "2026-03-29", "url": "...", "slug": "...", "author": "...", "tags": ["AI产品"], "key_concept": "建造鸿沟", "vault_md": "...", "has_docx": true, "has_podcast": false, "svg_count": 4, "screenshots": 2}
```

下次拆解前读 log，避免重复，并交叉引用历史拆解。

### Phase 6: 分发到公众号（可选，2分钟）

拆解完成后可一键推送到微信公众号草稿箱：

```bash
python3 vault/1-knowledge/project/企媒运营/pipelines/scripts/wechat_publish.py <markdown文件>
```

脚本自动完成：读 MD → 智能查找同目录 PNG → 上传图片到微信 CDN → 转内联样式 HTML → 创建草稿。

**注意**：
- 未认证个人号只能创建草稿，最后一步需人工登录 mp.weixin.qq.com 点"发布"
- 微信 HTML 不支持 class/style 标签，脚本已处理全内联样式
- 图片和 .md 放同一目录（不要嵌套 material/pngs/），脚本按文件名递归搜索
- 详见 [references/gotchas.md](references/gotchas.md) #26-33

---

## 模式选择

| 模式 | 耗时 | 产出 | 适用场景 |
|------|------|------|----------|
| `--quick` | ~15min | vault .md（简版，跳过 fact-check） | 快速消化 |
| `--md-only` | ~40min | vault .md（完整+交叉验证+fact-check） | 只需知识节点 |
| `--deep`（默认） | ~55min | .md + SVG + .docx + 截图（含 fact-check） | 重要信号，值得分享 |
| `--podcast` | ~70min | --deep 全部 + 单人播客 .mp3 | 想听着学 |
| `--podcast --dual` | ~80min | --deep 全部 + 双人播客 .mp3 | 科普向/轻松风 |

### --quick 速拆
跳过 Phase 2、Phase 3b（fact-check）和 Phase 4b/4c，核心论点 + 3 insight + "对我们意味着什么"。

### --md-only 深拆不出文档
完整 Phase 0-3（含截图），产出 vault .md，跳过 SVG/docx/播客。

### --deep 深拆（默认）
完整 Phase 0-5，含概念可视化 + 原站截图 + docx，不含播客。

### --podcast 含播客
--deep 全部 + Phase 4c 播客。默认单人，加 `--dual` 切双人对话。

---

## 写作风格（核心规范）

详见 [references/writing-style.md](references/writing-style.md)，关键点：

- **钩子开头**：反直觉数据 / 新词 / 措辞变化 / 时间压缩
- **证据驱动判断**：结论 + 因为{证据} + 但要注意{边界}，不用"我认为"，保持客观第三方视角
- **原文引用**：保留原话用引号，标注来源，不意译精华
- **叙事驱动**：不用 bullet 做主体，连贯的段落推进
- **口语化但不随意**：像《晚点》《虎嗅》深度稿
- **关键术语保留英文**：Agent、benchmark、inference、Skill
- **敢下判断**：每个分析段落必须有明确结论（"这意味着""数据表明""本质上是"），但基于证据不基于个人观点

## 概念可视化规范

详见 [references/svg-design.md](references/svg-design.md)，关键点：

- **双风格**：漫画概念图（手绘线条+图形隐喻）或结构化图形（Notion 式日间主题）
- 结构化图形配色：白底 #FFFFFF，文字 #37352F，强调 #2383E2（蓝），辅助红/绿/黄/紫
- 字体：`PingFang SC, Inter, sans-serif`（**中文在前**，否则渲染方框）
- 宽度 800，图形排列符合认知规律（总分总、因果链、对比）
- 每张图是独立可传播的知识单元

## docx 排版规范

详见 [references/gotchas.md](references/gotchas.md)，关键点：

- 图文穿插：每 1-2 章节配一张图，不连续放多张
- 封面独立 section，正文另起 section
- 结语：暖黄背景 + 上下边线 + 3 条关键启示
- PNG 必须 2x 渲染（scale=2）
- 脚本存放在 `material/` 目录内（`__dirname` 定位 PNG 依赖此路径）

---

## 质量自检

### 内容质量（所有模式）
- [ ] 开头不是"今天XX发布了..."（用了钩子）
- [ ] 有至少 3 处基于证据的明确判断（"这意味着""数据表明"等，不用"我认为"）
- [ ] 有至少 1 个原创概念/框架/命名
- [ ] 有至少 3 个外部信号源交叉验证（--deep/--md-only）
- [ ] 原文关键金句保留了原话引号
- [ ] 盲区/反面论证至少 1 段
- [ ] "对我们意味着什么"具体到可执行
- [ ] vault .md frontmatter 完整，wikilink >= 2

### 事实核查（--deep/--md-only/--podcast，--quick 豁免）
- [ ] 已跑 /fact-checker 或等效核查流程
- [ ] 所有数字/日期可溯源（原文引用 or 外部信源 URL）
- [ ] 没有措辞升级（"源码可见"→"开源"之类）
- [ ] 英文原话引用与原文一致
- [ ] 人名、公司名、产品名拼写正确
- [ ] 因果关系无过度推断

### 视觉产出（--deep / --podcast）
- [ ] 原站截图已截取并嵌入
- [ ] SVG 2-4 张 + 封面，概念清晰可独立传播
- [ ] 图形排列符合认知规律
- [ ] SVG 字体 PingFang SC 在前
- [ ] PNG 2x 渲染
- [ ] .docx 图文穿插

### 播客（--podcast）
- [ ] 脚本口语化，有节奏标注
- [ ] TTS 声音自然
- [ ] 有开场/结尾音乐
- [ ] 响度 -16 LUFS
- [ ] 时长 8-15 分钟

### 入库完整性
- [ ] decode-log.jsonl 已更新

---

## 目标源优先级

| 优先级 | 来源 | 为什么 |
|--------|------|--------|
| S | Anthropic 官方博客/工程师推文 | 我们重度使用 Claude，第一手信号 |
| S | OpenAI 官方博客 | 行业风向标 |
| A | LangChain/LlamaIndex 博客 | Agent 生态核心玩家 |
| A | Vercel/Next.js 博客 | AI 应用层基础设施 |
| A | 知名个人（Karpathy, Swyx, Simon Willison, Thariq 等） | 一线 practitioner 实战经验 |
| B | Google DeepMind/Meta AI | 基础研究信号 |
| B | 虎嗅/晚点/36氪深度稿 | 中文行业分析 |
| C | 其他技术博客 | 按内容质量判断 |

---

## 依赖

**所有模式**：tavily MCP

**--deep 追加**：
- Playwright MCP（原站截图）
- `pip3 install cairosvg`（+ libcairo）
- `npm install --prefix /tmp docx`

**--podcast 追加**：
- `pip3 install edge-tts pydub`（零成本方案）
- 或豆包 TTS（`archive/探索项目/完全复制体/voice_agent/src/tts_doubao.py`）
- ffmpeg（loudnorm 后处理）
- DeepSeek API（脚本改写 $0.002/次）
- lo-fi BGM：`references/bgm/`（Pixabay Music 免费）

详见 [references/gotchas.md](references/gotchas.md)

---

## 文件结构

```
.claude/skills/deep-decode/
├── SKILL.md                              # 本文档
├── references/
│   ├── writing-style.md                  # 写作风格规范
│   ├── svg-design.md                     # 概念可视化设计规范（双风格）
│   ├── gotchas.md                        # docx + SVG 避坑指南
│   ├── podcast-pipeline.md               # 播客生成管线
│   ├── create_sharing_doc_template.js    # Node.js docx 模板
│   └── bgm/                             # 播客 BGM 素材
├── state/
│   └── decode-log.jsonl                  # 拆解历史
└── SKILL.md.bak                          # v1 备份
```

---

> *v3.1 | 2026-04-03 | +Phase 3b 事实核查+QA（写完初稿先 fact-check 再打包终稿）*
