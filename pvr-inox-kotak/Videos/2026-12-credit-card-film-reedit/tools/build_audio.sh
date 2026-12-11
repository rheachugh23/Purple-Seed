#!/usr/bin/env bash
# Rebuild project/assets/audio and project/assets/sfx. Run from the video folder: bash tools/build_audio.sh
# Needs a Python with sherpa-onnx, soundfile, numpy and scipy, plus two models from the k2-fsa/sherpa-onnx GitHub releases:
#   UVR-MDX-NET-Voc_FT.onnx                         (vocal / music separation)
#   sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/     (word timings; only needed for transcribe.py)
# MODELS=<dir with both>  PY=<python>  MUSIC=<folder with the ElevenLabs downloads, see audio/MUSIC.md>
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python3}; MODELS=${MODELS:?set MODELS}; MUSIC=${MUSIC:?set MUSIC}
W=$(mktemp -d)
ffmpeg -hide_banner -loglevel error -y -i source/PVR_x_Kotak_first-cut_11.12.2026.mp4 -vn -ac 2 -ar 44100 "$W/orig.wav"
# 1. Pull the VO out of the first cut's mix (its old music bed goes)
"$PY" -I tools/separate.py "$MODELS/UVR-MDX-NET-Voc_FT.onnx" "$W/orig.wav" "$W/vo_stem.wav" "$W/bed_stem.wav"
ffmpeg -hide_banner -loglevel error -y -i "$W/vo_stem.wav" -ar 48000 -c:a pcm_s24le project/assets/audio/vo.wav
# 2. Arrange take C to the cut, delivered at mix level (-12.8 dB)
"$PY" -I tools/arrange_music.py "$MUSIC/take-c.mp3" "$W/music_arranged.wav" -12.8
cp "$W/music_arranged_mixlevel.wav" project/assets/audio/music.wav
# 3. Effects at 48 kHz; the two extra gold sweeps are the same sweep pitched up and down
for f in "$MUSIC"/sfx/*.mp3; do n=$(basename "${f%.mp3}"); ffmpeg -hide_banner -loglevel error -y -i "$f" -ar 48000 -c:a pcm_s16le "project/assets/sfx/$n.wav"; done
ffmpeg -hide_banner -loglevel error -y -i "$MUSIC/sfx/gold-sweep.mp3" -af "asetrate=48000*1.189,aresample=48000" -c:a pcm_s16le project/assets/sfx/gold-sweep-up.wav
ffmpeg -hide_banner -loglevel error -y -i "$MUSIC/sfx/gold-sweep.mp3" -af "asetrate=48000*0.891,aresample=48000" -c:a pcm_s16le project/assets/sfx/gold-sweep-down.wav
rm -rf "$W"
