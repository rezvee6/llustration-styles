#!/usr/bin/env bash
# Installs what the scripts need and downloads the draft voice (about 80 MB, not committed).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
mkdir -p models
V=vits-piper-en_GB-vctk-medium
[ -d "models/$V" ] || curl -fL "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$V.tar.bz2" | tar xj -C models
command -v ffmpeg >/dev/null || echo "Install ffmpeg as well, for example: sudo apt install ffmpeg"
