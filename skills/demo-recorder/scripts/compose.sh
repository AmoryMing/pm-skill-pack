#!/usr/bin/env bash
# compose_video.sh v2 — 三段式教程视频合成
# 自动裁剪登录、添加静音音轨、TTS配音、字幕烧录
set -euo pipefail

SKILL_DIR="/home/super/stuff_AI_force/stuff/<YOUR_USERNAME>/画图/video-production/scripts"
DIR="${1:?用法: bash compose_video.sh <scenario_output_dir>}"
VOICE="${2:-zh-CN-YunxiNeural}"

echo ""
echo "=============================="
echo "  教程视频合成 v2"
echo "=============================="
echo "  目录: $DIR"

# ---- 1. 找录屏 ----
RAW=$(find "$DIR/raw_videos" -name "*.webm" -type f | sort | tail -1)
[ -z "$RAW" ] && { echo "ERROR: 无录屏文件"; exit 1; }
echo "  录屏: $RAW"

# ---- 2. 读取登录偏移 ----
LOGIN_OFFSET=$(python3 -c "
import json
e = json.load(open('$DIR/events.json'))
print(f\"{e.get('login_offset', 0):.2f}\")
")
echo "  登录耗时: ${LOGIN_OFFSET}s（将裁剪）"

# ---- 3. webm → mp4（从登录后开始，加静音音轨） ----
MP4="$DIR/recording.mp4"
echo "  转码+裁剪登录..."
ffmpeg -y -ss "$LOGIN_OFFSET" -i "$RAW" \
  -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=44100 \
  -c:v libx264 -crf 20 -preset fast \
  -c:a aac -shortest \
  "$MP4" 2>/dev/null
DURATION=$(ffprobe -v quiet -show_entries format=duration -of csv=p=0 "$MP4")
echo "  MP4: $MP4 (${DURATION}s)"

# ---- 4. 生成 TTS ----
TTS_DIR="$DIR/tts_output"
rm -rf "$TTS_DIR"
echo "  生成 AI 配音 ($VOICE)..."
python3 "$SKILL_DIR/generate_tts.py" "$DIR/script.json" "$TTS_DIR" --voice "$VOICE" >/dev/null 2>&1

# 显示 TTS 信息
python3 -c "
import json
m = json.load(open('$TTS_DIR/tts_manifest.json'))
for s in m:
    print(f\"    #{s['id']}: [{s['target_start']:.1f}s-{s['target_end']:.1f}s] {s['actual_duration']:.1f}s \u2014 {s['text'][:35]}...\")
"
echo "  TTS 完成: ${TTS_DIR}"

# ---- 5. 构建 ffmpeg 合成命令 ----
FINAL="$DIR/final_tutorial.mp4"
SUBS="$DIR/subtitles.srt"

# 收集 TTS 输入
MANIFEST="$TTS_DIR/tts_manifest.json"
TTS_COUNT=$(python3 -c "import json; print(len(json.load(open('$MANIFEST'))))")

INPUTS=(-i "$MP4")
FILTER_PARTS=()
INPUT_IDX=1

# 字幕烧录（字号 18，底部，半透明黑色背景）
if [ -f "$SUBS" ]; then
  ESCAPED_SUBS=$(echo "$SUBS" | sed "s/'/\\\\'/g" | sed 's/:/\\:/g')
  FILTER_PARTS+=("[0:v]subtitles='${ESCAPED_SUBS}':force_style='FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,BorderStyle=4,BackColour=&H80000000,Outline=0,Shadow=0,MarginV=30,Alignment=2'[subbed]")
fi

# TTS 混音
ADELAY_PARTS=""
TTS_LABELS=""
for i in $(seq 0 $((TTS_COUNT - 1))); do
  TTS_FILE=$(python3 -c "import json; print(json.load(open('$MANIFEST'))[$i]['filename'])")
  TTS_START_MS=$(python3 -c "import json; print(int(json.load(open('$MANIFEST'))[$i]['target_start'] * 1000))")
  TTS_PATH="$TTS_DIR/$TTS_FILE"
  if [ -f "$TTS_PATH" ]; then
    INPUTS+=(-i "$TTS_PATH")
    ADELAY_PARTS+="[${INPUT_IDX}:a]adelay=${TTS_START_MS}|${TTS_START_MS},volume=1.2[tts${i}];"
    TTS_LABELS+="[tts${i}]"
    INPUT_IDX=$((INPUT_IDX + 1))
  fi
done

# 原始音频静音 + 混入 TTS
FILTER_PARTS+=("[0:a]volume=0.0[orig]")
FILTER_PARTS+=("${ADELAY_PARTS}[orig]${TTS_LABELS}amix=inputs=$((TTS_COUNT + 1)):duration=longest:normalize=0[audio]")

FILTER_COMPLEX=$(IFS=';'; echo "${FILTER_PARTS[*]}")

echo "  合成中..."
ffmpeg -y "${INPUTS[@]}" \
  -filter_complex "$FILTER_COMPLEX" \
  -map "[subbed]" -map "[audio]" \
  -c:v libx264 -crf 23 -preset medium \
  -c:a aac -b:a 128k \
  -movflags +faststart \
  "$FINAL" 2>/dev/null

if [ -f "$FINAL" ]; then
  SIZE=$(stat -c%s "$FINAL" 2>/dev/null || echo 0)
  FDUR=$(ffprobe -v quiet -show_entries format=duration -of csv=p=0 "$FINAL" 2>/dev/null)
  echo ""
  echo "=============================="
  echo "  完成"
  echo "=============================="
  echo "  文件: $FINAL"
  echo "  大小: $((SIZE / 1024)) KB"
  echo "  时长: ${FDUR}s"
else
  echo "ERROR: 合成失败" >&2
  exit 1
fi
