#!/bin/bash
# One-time setup for a fresh Linux workspace. Run from the repo root: bash setup.sh
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
pip install -q --break-system-packages pycairo numpy scipy soundfile kokoro-onnx Pillow 2>&1 | tail -1 || true
mkdir -p ~/.fonts && cp "$ROOT/fonts/Anton-Regular.ttf" ~/.fonts/ && fc-cache -f >/dev/null 2>&1 || true
cd "$ROOT/pipeline/last-stickman"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$f" ] || curl -sSL -o "$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
mkdir -p /home/claude/models && cp -n kokoro-v1.0.onnx voices-v1.0.bin /home/claude/models/ 2>/dev/null || true   # Waterline pipeline reads models from here
which ffmpeg >/dev/null || (apt-get install -y -q ffmpeg >/dev/null 2>&1 || true)
echo "setup ok"
