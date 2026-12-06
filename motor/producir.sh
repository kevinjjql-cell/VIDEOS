#!/usr/bin/env bash
# Produce un vídeo completo a partir de scripts/SLUG.py (voz + tiempos + render + montaje).
# Uso: ELEVENLABS_API_KEY=... bash motor/producir.sh scripts/SLUG.py
set -euo pipefail
SPEC="$1"; SLUG=$(basename "$SPEC" .py); T="/tmp/prod/$SLUG"
cd "$(dirname "$0")/.."
rm -rf "$T"; mkdir -p "$T"
python3 motor/tts.py "$SPEC" "$T/voz"
python3 motor/build_audio.py "$T/voz" "$T/narracion.wav" "$T/timing.json"
python3 motor/video.py "$SPEC" full "$T" "$T/timing.json"
ffmpeg -y -loglevel error -i "$T/video_only.mp4" -i "$T/narracion.wav" -map 0:v -map 1:a -c:v copy \
  -c:a aac -b:a 160k -ar 44100 -ac 2 -shortest -movflags +faststart "videos/$SLUG.mp4"
ffprobe -v error -show_entries format=duration -of default=nw=1 "videos/$SLUG.mp4"
