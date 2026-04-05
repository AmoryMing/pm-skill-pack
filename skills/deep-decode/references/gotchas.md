# 避坑指南

从 vibemarketing/.skill/gotchas.md 提炼，适配 deep-decode v3。

---

## SVG 相关

### 1. 中文字体顺序（关键！）
cairosvg 的 font-family fallback：**中文字体必须在英文字体前面**
- 正确：`font-family="PingFang SC, Inter, sans-serif"`
- 错误：`font-family="Inter, PingFang SC"` → 中文全是方框
- 错误：`font-family="Inter, 'PingFang SC'"` → 引号无效

### 2. 特殊 Unicode 符号
`✕` `✓` `√` `☑` 在 cairosvg + PingFang SC 下渲染为方框。
用文字替代。`→` 是安全的。

### 3. SVG 转 PNG 必须 2x
`cairosvg.svg2png(scale=2)` 确保高清。1x 在 Word 中模糊。

### 4. cairosvg 依赖
需要系统级 libcairo：`apt install libcairo2-dev` 或 `brew install cairo`
仅 `pip install cairosvg` 不够。

---

## docx 相关

### 5. Node.js 运行路径
docx 包在 `/tmp/node_modules/`：
```bash
NODE_PATH=/tmp/node_modules node material/create_doc.js "【AI笔记MMDD】标题"
```
如果包不存在：`npm install --prefix /tmp docx`

### 6. 脚本存放在 material/ 目录内
`img()` 函数用 `path.join(__dirname, "pngs", name + ".png")` 定位 PNG。
脚本必须在 `material/create_doc.js`，否则 PNG 读取失败。

### 7. 封面独立 section
封面用第一个 section，正文用第二个 section。用两个 section 保证封面无页眉、正文页码从 1 开始。

### 8. 不要连续放多张图
图文穿插：每张图前后应有文字。连续两张图排版松散。

### 9. 颜色值不带 #
docx 库的 color 属性不接受 `#` 前缀。写 `"2383E2"` 而不是 `"#2383E2"`。

### 10. practice-decode 必须给读者建立语境
practice-decode 拆解的是"自己的经验"，但读者没有你的上下文。文中提到的工具、报告、界面，读者可能完全没见过。
- 第一次提到任何工具/功能时，必须用 2-3 句话解释"这是什么、长什么样、怎么用"
- 如果有 UI 界面，必须配截图（Playwright 截取，存 screenshots/ 目录）
- 不要假设读者知道 CLAUDE.md / Hook / MCP / Skill 是什么——每个概念第一次出现都要配大白话解释
- 自检问题："如果一个从没用过 Claude Code 的同事读这篇文章，他能看懂吗？"

### 11. SVG 中文文本溢出（text overflow）
中文字符比英文宽约 1.5-2 倍。SVG 中 `<rect>` 内放中文文本时：
- 宽度按"中文字数 x 14px"估算（font-size=13 时），而不是按英文字符数
- 用 `text-anchor="middle"` 居中比左对齐更不容易溢出
- 如果文字可能很长，用 font-size=11-12 而不是 13
- 容器 rect 宽度至少比文本预估宽度多 20px 余量
- 测试：渲染后检查 PNG，中文文本是否被容器截断

### 10. ImageRun 尺寸
`transformation: { width, height }` 单位是 EMU。
从 twips 转换：`convertInchesToTwip(5.8) / 15`。

---

## 播客相关

### 11. edge-tts 限流
连续调用之间加 `await asyncio.sleep(0.5)`，否则可能被限流。

### 12. 节奏标注清理
TTS 前必须移除 `[停顿]` `[强调]` `[放慢]` 等标注，否则会被朗读出来。

### 13. ffmpeg loudnorm 两遍
单遍 loudnorm 可能不够精确。如果要求严格：
```bash
# 第一遍测量
ffmpeg -i input.mp3 -af loudnorm=print_format=json -f null -
# 第二遍用测量值
ffmpeg -i input.mp3 -af "loudnorm=I=-16:measured_I=xxx:measured_LRA=xxx" output.mp3
```

### 14. pydub 依赖 ffmpeg
`pip install pydub` 后还需要系统级 ffmpeg：`apt install ffmpeg`

### 15. 播客脚本字数控制（关键！）
中文朗读速度约 300 字/分钟。10 分钟播客 = 3000 字脚本。
首次测试 6100 字脚本产出 20 分钟，严重超标。
DeepSeek 改写 prompt 中必须明确写"控制在 2500-3000 字以内"，否则会自由发挥到 6000+。

### 16. cairosvg 不支持 orient="auto-start-auto"
SVG marker 的 orient 属性只能用 `orient="auto"`，不能用 `orient="auto-start-auto"`。
后者会报 `could not convert string to float` 错误。

### 17. pip3 install 需要 --break-system-packages
Ubuntu 24.04+ 遵循 PEP 668，pip3 安装需加 `--break-system-packages` 或使用 pipx。

### 18. 标题措辞：避免攻击性/消极表述
"该怎么活"→"该怎么进化"，"要失业了？"→"角色在变"，"XX已死"→"XX在进化"。
原则：deep-decode 的定位是客观中立的前沿分析，不是贩卖焦虑的自媒体。标题和正文中避免生存威胁感的措辞（怎么活、要完蛋、被取代、失业），改用成长/进化/变迁的框架。读者看完应该觉得"有方向可以努力"而不是"完了"。

### 19. 正文/小红书/公众号：不贩卖焦虑
跟 #18 同理但范围更广：不仅标题，正文和分发渠道文案也不能用"后背发凉""细思极恐""要完蛋了"这类消极渲染。
除非原文内容真的涉及明确的安全威胁、伦理违规或重大风险，否则一律用中性/积极的框架。
技术解析类内容的基调应该是"这很有意思，值得关注"，不是"天要塌了快跑"。
错误："看完这篇博客，后背有点凉。"
正确："看完这篇博客，有几个变化值得认真消化。"

### 20. 小红书发布策略：一条视频+短配文，不发两条
新账号同一话题发两条（视频+图文）会被算法判"水号"。小红书策略固定为：竖版视频 + 200-300字短配文 + 标签。
配文前 40 字是生死线（折叠后只看得到这些），最重要的钩子放最前面。
图文长文不在小红书发，放公众号。

### 21. 品牌片头声音必须跟主讲人一致
男声播客用男声片头，女声播客用女声片头。不能所有版本都用同一个片头。
生成播客时按 voice_type 同步生成对应的片头音频，存为 `intro_male.mp3` / `intro_female.mp3`。

### 22. 本期关键词格式：中文在前，英文括号附注
不要用"英文 -- 解释"的格式（像在教英语），用"中文概念（English）-- 解释"。
错误：**Dogfooding** -- 字面意思"吃自己的狗粮"...
正确：**吃自己的狗粮（Dogfooding）** -- 团队日常使用自己开发的产品...
错误：**Tastemaker** -- 品味把关者...
正确：**品味把关者（Tastemaker）** -- 当 AI 能快速生成 100 种方案时...

### 23. 视频必须有字幕
短视频平台（小红书/抖音/视频号）大量用户静音刷视频，没字幕 = 没人看。
生成视频时必须把播客脚本烧录为硬字幕（burnt-in subtitles），不依赖平台自动识别。
技术方案：播客脚本按段落生成 SRT 字幕文件，ffmpeg `-vf subtitles=sub.srt` 烧录。
字幕样式：白字黑边，居中底部。
- 竖版 FontSize=14，横版 FontSize=12，MarginV=20（贴近底部）
- SRT 按句号/问号/感叹号断句，不在句中截断。逗号处可断但仅当单句超 30 字时
- 每条字幕必须是完整语义单元（句号结尾或逗号结尾），不能出现"发起的一个自主小实验"这种半句
- 生成视频前先出 10 秒样本确认字号和位置，确认后再全量渲染

### 24. 字幕同步管线（v2，已验证 2026-03-31）：TTS 原生时间戳 → SRT
旧方案（已废弃）：TTS → Whisper base 识别 → DeepSeek 修字 → SRT。问题：Whisper base 中文时间戳偏差 0.5-2 秒，专有名词全错（"Claude Code"→"Clawed Code"），DeepSeek 只能修文字不能修时间。
**新方案**：豆包 TTS 原生字级时间戳，2 步替代原来 5 步，精度从秒级提升到 10ms 级。
完整链路：
1. 豆包 TTS 生成语音，同时返回每个字的 start_ms/end_ms/confidence
2. srt_generator.py 按句号断句 + 装配偏移量 → 精确 SRT
代码：`vault/1-knowledge/project/企媒运营/pipelines/scripts/tts_doubao_v2.py` + `srt_generator.py`

### 25. 豆包 TTS 时间戳参数（已验证，参数在 request 不在 audio！）
**正确写法**（在 `request_json["request"]` 里，不是 `audio` 里）：
```python
request_json["request"]["with_frontend"] = "1"      # 开启音素级时间戳
request_json["request"]["frontend_type"] = "unitTson" # 返回格式
request_json["request"]["with_timestamp"] = "1"       # 开启原文时间戳
```
**错误写法**（之前的 gotchas 写错了）：`request_json["audio"]["enable_timestamp"] = True` — 参数名和位置全错，服务器会静默忽略。
服务器在 message_type 0xc（frontend response）里返回双重编码 JSON：
```json
{"frontend": "{\"words\":[{\"confidence\":0.89,\"end_time\":205,\"start_time\":85,\"word\":\"这\"}, ...]}"}
```
注意 frontend 的值是 JSON 字符串，需要再 `json.loads()` 一次。
第二个 0xc 消息返回总时长：`{"duration": "5424", "first_pkg": "344"}`。

### 23. 播客脚本 [转场] 标记不是文本段落
按 \n\n 分段后，`[转场]` 标记可能独立成段。TTS 合成时必须跳过纯 `[转场]` 段落（不送 TTS），只在拼接时插入翻页音效。否则会产生"缺失段落"的假象。

---

## 微信公众号发布相关

### 26. 微信 HTML 必须内联样式（关键！）
微信编辑器会**剥除所有 `<style>` 标签和 `class` 属性**。所有样式必须写成 `style="..."` 内联。
错误：`<p class="content">` → 微信里变成无样式裸文本
正确：`<p style="font-size:15px;line-height:1.8;color:#37352F;">`

### 27. POST JSON 含中文必须 ensure_ascii=False
`json.dumps(data, ensure_ascii=False).encode('utf-8')`，否则中文变 `\uXXXX` 转义，微信显示乱码。

### 28. 图片上传用 uploadimg 不用 upload
- `/media/uploadimg` → 文章内嵌图（不占素材配额，无限量，返回 CDN URL）
- `/material/add_material` → 封面图（占配额上限 5000 张，返回 media_id）
- 每张图 ≤ 1MB，仅 JPG/PNG

### 29. 未认证个人号不能 API 发布
2025 年 7 月起，未认证的个人订阅号 `freepublish/submit` API 被收回。只能 API 创建草稿，最后一步必须人工登录 mp.weixin.qq.com 点"发布"。认证号不受影响。

### 30. IP 白名单绑的是"脚本跑在哪"不是"人在哪"
微信 API 强制 IP 白名单，不在白名单的 IP 拿不到 token。把发布脚本放在固定 IP 的服务器上，人在任何地方 SSH 过来触发即可。换网络（咖啡厅/家里）不影响。

### 31. 封面图是必填项
创建草稿时 `thumb_media_id` 不能为空，否则报 40007。脚本会优先找目录里文件名含"封面"或"cover"的图，找不到就用第一张。

### 32. 图片路径智能搜索
.md 里的图片引用路径可能和实际文件位置不一致（重组目录后常见）。发布脚本按三级策略查找：1) .md 同目录直接匹配 2) 按文件名在目录树中递归搜索 3) 相对于父目录匹配。

### 33. 发布脚本位置
`vault/1-knowledge/project/企媒运营/pipelines/scripts/wechat_publish.py`
用法：`python3 wechat_publish.py <markdown_file>`
密钥：`~/各种密钥.md` → 微信公众号段落

---

## 截图相关

### 15. Playwright 截图超时
某些网站加载慢，设置合理超时：
```
browser_navigate → URL (timeout 30s)
browser_wait_for → networkidle
browser_take_screenshot
```

### 16. 推文截图裁剪
x.com 推文页面有大量 UI 噪音，截取推文卡片区域而非全页。

---

> *v3.0 | 合并 SVG/docx/播客/截图 避坑经验*
