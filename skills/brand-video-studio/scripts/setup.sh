#!/usr/bin/env bash
# One-time setup for Brand Video Studio. Safe to re-run: it skips anything already present.
# Installs Python packages and downloads the free, local models (no API keys, no paid services):
#   - Kokoro TTS (natural male/female voices)          ~355 MB  github.com/thewh1teagle/kokoro-onnx
#   - NeMo CTC English aligner (word-timed captions)    ~76 MB  github.com/k2-fsa/sherpa-onnx
#   - Real-ESRGAN general x4v3 (photo upscaling)          ~5 MB  github.com/xinntao/Real-ESRGAN
# Models go to $BVS_MODELS (default: ~/.cache/brand-video-studio).
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
M="${BVS_MODELS:-$HOME/.cache/brand-video-studio}"
mkdir -p "$M/kokoro" "$M/ctc" "$M/sr"

PY="${PYTHON:-python3}"
command -v "$PY" >/dev/null || PY=python
echo "== Python packages ($PY)"
"$PY" -m pip install --quiet --disable-pip-version-check \
  kokoro-onnx soundfile sherpa-onnx onnxruntime onnx numpy pillow

fetch() { # url dest
  if [ -s "$2" ]; then echo "   have $(basename "$2")"; return; fi
  echo "   downloading $(basename "$2")"
  curl -fL --retry 4 --retry-delay 3 -o "$2.part" "$1" && mv "$2.part" "$2"
}

echo "== Models in $M"
fetch https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx "$M/kokoro/kokoro-v1.0.onnx"
fetch https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin "$M/kokoro/voices-v1.0.bin"

CTC_DIR="$M/ctc/sherpa-onnx-nemo-ctc-en-conformer-small"
if [ ! -f "$CTC_DIR/tokens.txt" ]; then
  fetch https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-ctc-en-conformer-small.tar.bz2 "$M/ctc/ctc.tar.bz2"
  tar -xjf "$M/ctc/ctc.tar.bz2" -C "$M/ctc" && rm -f "$M/ctc/ctc.tar.bz2"
else
  echo "   have CTC aligner"
fi

fetch https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth "$M/sr/realesr-general-x4v3.pth"
if [ ! -s "$M/sr/srvgg.onnx" ]; then
  "$PY" "$HERE/sr_convert.py" "$M/sr/realesr-general-x4v3.pth" "$M/sr/srvgg.onnx"
else
  echo "   have srvgg.onnx"
fi

echo "== Tools"
for t in ffmpeg ffprobe node npx; do
  if command -v "$t" >/dev/null; then echo "   ok  $t"; else echo "   MISSING $t (install it, then re-run)"; fi
done
echo "Done. Models: $M"
