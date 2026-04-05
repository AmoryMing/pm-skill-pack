#!/usr/bin/env bash
# drawio_to_png.sh — 将 .drawio 文件转为 PNG
# 用法: bash drawio_to_png.sh <input.drawio> [output.png]

set -euo pipefail

INPUT="${1:?用法: drawio_to_png.sh <input.drawio> [output.png]}"
OUTPUT="${2:-${INPUT%.drawio}.png}"

if [[ ! -f "$INPUT" ]]; then
  echo "错误: 文件不存在 — $INPUT" >&2
  exit 1
fi

# 查找 draw.io 可执行文件
DRAWIO=""
for candidate in \
  drawio \
  /home/super/stuff_AI_force/stuff/<YOUR_USERNAME>/AppImages/drawio.AppImage \
  /usr/bin/drawio \
  /opt/drawio/drawio; do
  if command -v "$candidate" &>/dev/null || [[ -x "$candidate" ]]; then
    DRAWIO="$candidate"
    break
  fi
done

if [[ -z "$DRAWIO" ]]; then
  echo "错误: 找不到 draw.io，请安装或下载 AppImage 到 AppImages/" >&2
  exit 1
fi

# 用 xvfb-run 运行无头导出（服务器环境无显示器）
if command -v xvfb-run &>/dev/null; then
  xvfb-run -a "$DRAWIO" --no-sandbox --export --format png --scale 2 --output "$OUTPUT" "$INPUT" 2>/dev/null
else
  "$DRAWIO" --no-sandbox --export --format png --scale 2 --output "$OUTPUT" "$INPUT" 2>/dev/null
fi

if [[ -f "$OUTPUT" ]]; then
  echo "已生成: $OUTPUT ($(du -h "$OUTPUT" | cut -f1))"
else
  echo "错误: PNG 生成失败" >&2
  exit 1
fi
