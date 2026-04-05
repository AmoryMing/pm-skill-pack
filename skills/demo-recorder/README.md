# 教程视频自动生成器

自动操作 Web 页面 + 录屏 + AI 配音 + 字幕 = 成品教学视频。

## 快速开始

```bash
# 1. 录制场景
python3 scripts/record.py --scenario S0-3

# 2. 合成视频（默认云希男声）
bash scripts/compose.sh output_S0-3/

# 3. 播放验证
ffplay output_S0-3/final_tutorial.mp4
```

## 你可以怎么说

> "帮我录一个教程视频，演示在 skill-agent 页面上发送一句话的过程"

> "根据这份教程文档，自动生成演示视频"

> "录一个对比视频：先不指定格式，再指定输出 Word"

## 依赖

- Python 3.10+, Playwright, edge-tts, pysubs2
- ffmpeg (libx264, libass, aac)
- video-production Skill（TTS 生成脚本）
