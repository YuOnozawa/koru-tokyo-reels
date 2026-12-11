#!/bin/bash
# Rebuild the reel toolchain after the sandbox is reset (12/12: /home/claude/render, tts, fonts, asr were gone).
# Usage: tools/setup_render.sh [clip ids...]   e.g. tools/setup_render.sh 46122 35909 4454
set -e
R=repos/YuOnozawa/koru-tokyo-reels
mkdir -p /home/claude/render/stockv /home/claude/render/out /home/claude/tts /home/claude/fonts videos
pip install --break-system-packages -q kokoro-onnx soundfile
[ -s /home/claude/tts/kokoro-v1.0.onnx ] || for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -sSL -o /home/claude/tts/$f "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"; done
for p in ofl/delagothicone/DelaGothicOne-Regular.ttf ofl/poppins/Poppins-Black.ttf ofl/zenkakugothicnew/ZenKakuGothicNew-Black.ttf; do
  [ -s /home/claude/fonts/$(basename $p) ] || curl -sSL -o /home/claude/fonts/$(basename $p) "https://raw.githubusercontent.com/google/fonts/main/$p"; done
cp render_kit/tts.py tools/app_reel/scripts_v3.py /home/claude/render/
for id in "$@"; do f=/home/claude/render/stockv/mixkit_$id.mp4; [ -s $f ] && continue
  u=$(gh api $R/releases/tags/stock-video --jq ".assets[]|select(.name==\"mixkit_$id.mp4\")|.url"); gh api -H "Accept: application/octet-stream" $u > $f; done
echo "render toolchain ready"
