# Web Recorder Skill

全自动生成教程视频：人写场景集，AI 用 Playwright 操作 Web 页面 + 录屏 + AI 配音 + 字幕烧录。

## 适用场景

用户提供一个 Web 应用的教程脚本（操作步骤 + 旁白文案），自动生成带配音和字幕的教学视频。

## 核心原则

**动作-旁白配对**：每段旁白必须描述画面上正在发生的事。不能引用画面上没出现过的内容。

## 工具列表

- `scripts/record.py` — Playwright 自动化操作 + 内置录屏
- `scripts/compose.sh` — 裁剪 + TTS 配音 + 字幕烧录 + 最终合成
- 依赖：video-postprod Skill 的 `scripts/generate_tts.py`（edge-tts 配音）

## 工作流

### Step 0: 理解用户需求

用户会提供以下信息（部分可选）：

| 输入 | 必须？ | 说明 |
|------|--------|------|
| 目标页面 URL | 是 | 要录制的 Web 应用地址 |
| 登录凭据 | 视情况 | 如需登录则必须 |
| 操作步骤 | 是 | 要在页面上执行的动作序列 |
| 旁白文案 | 可选 | 每步对应的解说词；不提供则由 AI 根据操作自动撰写 |
| 配音语音 | 可选 | 默认 zh-CN-YunxiNeural（男声） |

### Step 1: 编写场景配置

将用户需求转化为场景 JSON，遵循三段式结构：

```json
{
  "title": "场景标题",
  "site_url": "http://...",
  "credentials": {"username": "...", "password": "..."},

  "intro": {
    "narrate": "开场白：说明本节做什么、为什么做",
    "hold": 8.0
  },

  "acts": [
    {
      "action": "new_chat",
      "narrate": "描述这个动作——只能说画面上发生的事",
      "post_wait": 2.0
    },
    {
      "action": "type_prompt",
      "text": "要输入的文本",
      "narrate": "描述正在输入什么",
      "post_wait": 5.0
    },
    {
      "action": "send",
      "narrate": "发送消息。",
      "post_wait": 0.5
    },
    {
      "action": "wait_response",
      "timeout": 90,
      "narrate": "等待回复中...",
      "post_wait": 0
    },
    {
      "action": "click",
      "selector": "button.some-class",
      "narrate": "点击某个按钮",
      "post_wait": 2.0
    }
  ],

  "outro": {
    "narrate": "结尾评述：基于画面实际内容总结学到了什么",
    "hold": 10.0
  }
}
```

### Step 2: 旁白撰写规范

**必须遵守：**

1. **所见即所说** — 每段 narrate 只描述当前画面上正在发生或刚发生的事
2. **不引用画外内容** — 不说"刚才我们配置了..."除非配置动作在本视频中确实发生过
3. **开场白说 what/why** — 本节做什么、为什么要做
4. **结尾说 what happened** — 实际看到了什么结果、说明什么问题
5. **操作中旁白要短** — 每步 1-2 句，不超过 20 字最佳
6. **post_wait 留足时间** — 配音说完之前不要执行下一步动作。估算：中文约 4 字/秒

**反面案例（禁止）：**
- "和我们开启的工具技能对得上" ← 本视频没打开配置面板，观众不知道开了什么
- "在 Level 1 我们学过..." ← 这是独立视频，不能假设观众看过其他集
- "这个功能很强大" ← 空洞评价，应描述画面上看到的具体内容

### Step 3: 检查依赖

```bash
# 需要：ffmpeg, python3, playwright, edge-tts, pysubs2
bash /path/to/video-postprod/scripts/check_deps.sh
python3 -c "from playwright.sync_api import sync_playwright; print('OK')"
```

### Step 4: 录制

```bash
python3 scripts/record.py --config scenario.json --output output_dir/
```

录制过程：
1. Playwright headless 打开目标页面
2. 自动登录（如需要）
3. 开场白阶段：画面静止，配音介绍
4. 按 acts 顺序执行每个动作，记录时间戳
5. 结尾阶段：画面静止，配音总结
6. 输出：录屏 .webm + script.json + subtitles.srt + events.json

### Step 5: 合成

```bash
bash scripts/compose.sh output_dir/ [voice]
```

合成过程：
1. 裁剪掉登录阶段（events.json 记录的 login_offset）
2. 添加静音音轨（录屏无音频）
3. edge-tts 生成配音（默认 zh-CN-YunxiNeural 男声）
4. ffmpeg 烧录字幕（字号 18，半透明黑底，底部居中）
5. 混合配音音频
6. 输出 final_tutorial.mp4

### Step 6: 验证

用 ffmpeg 抽取关键帧，人工检查：
- 开场白阶段：画面静止 + 字幕显示开场介绍
- 操作阶段：每个动作时字幕描述对应操作
- 字幕无重叠
- 结尾阶段：展示最终结果 + 字幕总结
- AI 配音与字幕内容一致

```bash
ffmpeg -ss 5 -i final_tutorial.mp4 -frames:v 1 check_5s.png
```

## 支持的动作类型

| action | 参数 | 说明 |
|--------|------|------|
| `goto` | `url` | 导航到指定页面 |
| `click` | `selector` | 点击元素 |
| `fill` | `selector`, `text` | 填充表单字段 |
| `type_prompt` | `text` | 在聊天输入框输入（自动查找 textarea） |
| `send` | — | 按 Enter 发送 |
| `wait_response` | `timeout` | 等待 AI 回复完成 |
| `scroll_to_top` | — | 滚动聊天区到顶部 |
| `scroll_to_bottom` | — | 滚动聊天区到底部 |
| `open_settings` | — | 点击右上角齿轮按钮打开配置中心 |
| `scroll_config_down` | — | 滚动配置面板到底部（展示工具/MCP） |
| `close_settings` | — | 关闭配置面板 |
| `wait` | `seconds` | 等待指定秒数 |
| `screenshot` | `name` | 截图保存 |
| `new_chat` | — | 点击新对话按钮 |

## 可用配音语音

```bash
edge-tts --list-voices | grep zh-CN
```

常用：
- `zh-CN-YunxiNeural` — 男声，专业叙述（默认）
- `zh-CN-XiaoxiaoNeural` — 女声，自然活泼
- `zh-CN-YunjianNeural` — 男声，沉稳

## 字幕样式参数

通过 compose.sh 的环境变量调整：

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `SUB_FONT_SIZE` | 18 | 字号 |
| `SUB_MARGIN_V` | 30 | 底部边距 |
| `SUB_BG_ALPHA` | 80 | 背景透明度（00=全透明, FF=不透明） |

## 经验教训

1. **Playwright fill() 是瞬间完成的**，但配音需要时间。post_wait 必须留足让配音说完。
2. **登录阶段的录屏必须裁掉**，否则开头十几秒是登录页，观众体验差。
3. **SPA 应用需要 networkidle + 额外等待**，wait_for_selector 比固定 sleep 更可靠。
4. **录屏无音频轨道**，合成前必须用 anullsrc 添加静音轨，否则 ffmpeg amix 会报错。
5. **字幕不要太大**，18 号字 + 半透明底足够，太大会遮挡操作区域。
6. **三段式叙事**（开场-操作-结尾）比直接开始操作效果好得多，观众需要 context。
