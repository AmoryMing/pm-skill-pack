# 播客生成管线 v2

文章 → LLM 脚本改写 → TTS 合成（豆包） → 音效拼接 → BGM 混音 → 后处理 → podcast.mp3

参考标杆：声动早咖啡（小宇宙FM）

---

## 0. 播客设计美学（铁律）

**听感目标**：节奏快不拖拉 / BGM 不抢戏 / 像朋友在聊天 / 轻松的氛围传递好玩有用的严肃知识

| 设计决策 | 做法 | 为什么 |
|---------|------|--------|
| 开场 | 固定品牌片头（音乐+人声，3-5 秒） | 建立品牌识别 |
| 进入正文 | 开头 2-3 句话说重点，直接进精解 | 不废话，尊重时间 |
| 转场 | 纸张翻动音效（~0.5 秒） | 轻提示换话题，不打断 |
| BGM | 全程铺底，正文部分音量极低（降 25-30dB） | 有氛围感但不抢戏 |
| 语速 | 快但清晰，像朋友聊天不像念稿 | 密度感 + 亲切感 |
| 结尾 | 说完最后要点 → 短结语 → 品牌片尾（2-3 秒） | 干脆利落 |
| 时长 | 10-12 分钟 | 一段通勤刚好 |
| 脚本字数 | 2500-3000 字（中文朗读 ~300 字/分钟） | 严格控制 |

---

## 1. 脚本改写（DeepSeek，$0.002/次）

### 单人模式（默认）

```python
from openai import OpenAI
client = OpenAI(api_key="...", base_url="https://api.deepseek.com")

SINGLE_PROMPT = """你是播客脚本编辑。把用户给的文章改写为单人口语化独白脚本。

风格参考：声动早咖啡 -- 节奏快、信息密、像朋友聊天、轻松传递严肃知识。

要求：
- 口语化：用"说到这儿"、"有意思的是"、"回过头看"、"其实"、"对吧"等连接词
- 加语气词：适当用"嗯"、"那"、"所以呢"让节奏更自然
- 不要"我认为"等主观表述，用"数据表明"、"这意味着"、"值得注意的是"
- 开头 2-3 句话直接说最重要的结论，不要铺垫
- 结尾总结 3 个关键词/要点，每个一句话
- 话题切换处标注 [转场]
- 严格控制在 2500-3000 字（这是硬性要求，超过就删减）
- 输出纯文本"""
```

### 双人模式（--dual）

```python
DUAL_PROMPT = """你是播客脚本编辑。把文章改写成两人讨论的播客脚本。
- A（男，理性分析派）+ B（女，好奇追问派）
- 对话自然有互动（"等等你刚才说的意思是..."、"对而且更有意思的是..."）
- 每段 2-4 句话，15-25 轮
- 话题切换处标注 [转场]
- 输出 JSON：[{"speaker": "A", "text": "..."}, ...]
- 严格控制总字数 2500-3000 字"""
```

---

## 2. TTS 合成（豆包 TTS，正式方案）

项目已有完整代码：`archive/探索项目/完全复制体/voice_agent/src/tts_doubao.py`

```python
from tts_doubao import text_to_mp3_sync

# 单人模式推荐声音
# 男声（沉稳但不沉闷）：zh_male_jingqiangkanye_moon_bigtts
# 女声（自然活泼）：zh_female_roumeinvyou_emo_v2_mars_bigtts

# 按段落逐段合成
for i, paragraph in enumerate(paragraphs):
    clean = paragraph.replace('[转场]', '').strip()
    if not clean:
        continue
    text_to_mp3_sync(clean, f"tts_segments/seg_{i:03d}.mp3",
        voice_type="zh_male_jingqiangkanye_moon_bigtts")
```

**备用方案（零成本原型）**：edge-tts + `rate="+15%"` 加速
```python
import edge_tts
communicate = edge_tts.Communicate(text, "zh-CN-YunjianNeural", rate="+15%")
```

---

## 3. 音效素材

需要准备 3 个音效文件，存 `references/bgm/` 下：

| 文件 | 用途 | 时长 | 来源 |
|------|------|------|------|
| `intro.mp3` | 固定品牌片头（音乐+预录人声） | 3-5 秒 | 自制或 Pixabay |
| `page-turn.mp3` | 话题转场（纸张翻动声） | ~0.5 秒 | Pixabay 搜 "page turn" |
| `lofi-podcast-bg.mp3` | 全程铺底 BGM | 循环 | 已下载 |

片头人声建议预录一句固定的：比如"AI 前沿拆解"（用豆包 TTS 生成即可）。

---

## 4. 拼接 + 混音

```python
from pydub import AudioSegment
from pydub.effects import normalize, compress_dynamic_range

def assemble_podcast(segments, script_text, output_path="podcast.mp3"):
    """
    segments: [{"index": 0, "file": "seg_000.mp3", "has_transition": False}, ...]
    """
    # 加载音效
    intro = AudioSegment.from_file("references/bgm/intro.mp3")
    page_turn = AudioSegment.from_file("references/bgm/page-turn.mp3")
    bgm = AudioSegment.from_file("references/bgm/lofi-podcast-bg.mp3")

    # 1. 开场：品牌片头（原始音量）
    podcast = intro

    # 2. 拼接正文段落
    for seg in segments:
        audio = AudioSegment.from_mp3(seg["file"])

        if seg.get("has_transition"):
            # 话题切换：插入翻页音效
            podcast += AudioSegment.silent(duration=200)
            podcast += page_turn
            podcast += AudioSegment.silent(duration=200)
        else:
            # 普通段落间：短停顿 200ms
            podcast += AudioSegment.silent(duration=200)

        podcast += audio

    # 3. 结尾：短静音后结束
    podcast += AudioSegment.silent(duration=500)

    # 4. 混入 BGM（全程铺底）
    # 片头段不加额外 BGM（片头自带音乐）
    intro_len = len(intro)

    # BGM 循环到播客长度
    while len(bgm) < len(podcast):
        bgm += bgm
    bgm = bgm[:len(podcast)]

    # 片头部分 BGM 静音，正文部分降 28dB（极低铺底）
    bgm_mixed = AudioSegment.silent(duration=intro_len) + (bgm[intro_len:] - 28)
    bgm_mixed = bgm_mixed[:len(podcast)]

    # 混合
    podcast = podcast.overlay(bgm_mixed)

    # 5. 后处理
    podcast = normalize(podcast)
    podcast = compress_dynamic_range(podcast, threshold=-20.0, ratio=4.0)

    # 导出原始版
    raw_path = output_path.replace('.mp3', '_raw.mp3')
    podcast.export(raw_path, format="mp3", bitrate="192k",
                   parameters=["-ar", "44100", "-ac", "1"])

    return raw_path
```

---

## 5. ffmpeg 后处理

```bash
# 播客标准响度 + 动态压缩让声音更"稳"
ffmpeg -y -i podcast_raw.mp3 \
  -af "loudnorm=I=-16:TP=-1.5:LRA=4,compand=attacks=0.3:decays=0.8:points=-80/-80|-45/-35|-27/-25|0/-7" \
  -ar 44100 -ac 1 -b:a 192k \
  podcast.mp3
```

注意 LRA 目标设为 4（参考声动早咖啡的 4.1），让声音更稳定。

---

## 6. 播客结构模板

```
[0:00-0:04]  品牌片头（固定音乐+人声："AI 前沿拆解"）
[0:04-0:15]  2-3 句话说最重要的结论（钩子）
[0:15-正文]  逐章节精解
             章节间：翻页音效（0.5s）+ 200ms 停顿
[结尾前30s]  "最后总结三个关键词：第一... 第二... 第三..."
[结尾]       短结语 → 品牌片尾（2-3 秒）
```

全程 BGM 铺底，正文部分极低音量（-28dB），不抢人声。

---

## 7. 成本估算

| 环节 | 方案 | 成本/期 |
|------|------|---------|
| 脚本改写 | DeepSeek | $0.002 |
| TTS | 豆包 | ~$0.03 |
| 音效 | Pixabay 免费 | $0 |
| 后处理 | ffmpeg 本地 | $0 |
| **总计** | | **~$0.03/期** |

---

## 8. 待准备素材

- [ ] 品牌片头音频（`intro.mp3`）：用豆包 TTS 生成"AI 前沿拆解" + 配一段 3 秒轻快音乐
- [ ] 翻页音效（`page-turn.mp3`）：Pixabay 下载
- [ ] 品牌片尾音频（`outro.mp3`，可选）：和片头同系列

---

---

## 9. 字幕生成（v2，2026-03-31 已验证）

**旧方案（已废弃）**：Whisper base 识别 → DeepSeek 修字 → SRT。时间戳偏差 0.5-2 秒，专有名词全错。

**新方案**：豆包 TTS 原生字级时间戳，2 步替代 5 步。

### 核心原理

豆包 TTS 在 `request["with_frontend"]="1"` 时，会在音频之外额外返回每个字的精确起止时间（ms）。我们已经知道文本是什么（脚本是我们写的），所以不需要 Whisper "猜"他说了什么，直接用 TTS 给的时间戳生成 SRT。

### 代码

```python
# 1. TTS 合成（带时间戳）
from tts_doubao_v2 import text_to_mp3_sync
result = text_to_mp3_sync(paragraph, f"seg_{i:03d}.mp3",
    voice_type="zh_male_jingqiangkanye_moon_bigtts",
    enable_timestamp=True)

# result.timestamps = [{"text":"这","start_ms":85,"end_ms":205}, ...]
# result.duration_ms = 5424

# 2. 装配后生成 SRT
from srt_generator import generate_srt_from_segments, calculate_assembly_offsets

offsets = calculate_assembly_offsets(
    intro_duration_ms=len(intro),  # PyDub 的 len() 返回 ms
    segment_durations_ms=[seg.duration_ms for seg in results],
    has_transitions=[seg.get("has_transition", False) for seg in segments]
)
srt = generate_srt_from_segments(
    [{"timestamps": r.timestamps} for r in results],
    offsets
)
with open("subtitles.srt", "w") as f:
    f.write(srt)
```

### 精度对比

| 方案 | 时间精度 | 文字准确率 | 步骤数 | 成本/期 |
|------|---------|-----------|--------|---------|
| Whisper base + DeepSeek（旧） | 0.5-2 秒 | ~85%（需修正） | 5 步 | ~$0.01 |
| 豆包原生时间戳（新） | 10ms | 100%（用原始脚本） | 2 步 | $0（TTS 已含） |

代码位置：`vault/1-knowledge/project/企媒运营/pipelines/scripts/`
- `tts_doubao_v2.py` -- 带时间戳的 TTS
- `srt_generator.py` -- 时间戳→SRT（含装配偏移量）

---

> *v2.1 | 2026-03-31 | 新增字幕管线（豆包原生时间戳替代 Whisper）*
