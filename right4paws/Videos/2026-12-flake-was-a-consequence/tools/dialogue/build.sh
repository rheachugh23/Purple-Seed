#!/usr/bin/env bash
# Rebuilds project/part<N>/assets/audio/dialogue.wav (usage: build.sh 1|2) from footage/dji_0297.mp4 (git-ignored; Drive ID in source-brief.md).
# dialogue_edl_part<N>.json is that part's cut list; dialogue_edl.py <N> made it from the word timings and rewrites it (only run that to re-cut).
#
# Clean-up, as on the Zeus reel: a 90 Hz high-pass (rumble), then RNNoise with a speech model (hiss, fan, distant
# sounds) before the cut, so the room tone that fills the gaps is clean too. arnndn outputs one 480-sample frame late;
# the atrim puts every splice back on its word. After the cut: a 1.5 dB presence lift at 4.5 kHz, a light compressor,
# and loudness to -16 LUFS.
set -euo pipefail
PART="${1:-1}"
cd "$(dirname "$0")/../.."
W=build-audio; mkdir -p "$W"
DENOISE="highpass=f=90,arnndn=m=tools/dialogue/models/sh.rnnn,atrim=start_sample=480,asetpts=PTS-STARTPTS"
MASTER="equalizer=f=4500:t=q:w=0.9:g=1.5,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"
[ -f "$W/raw.wav" ] || ffmpeg -v error -y -i footage/dji_0297.mp4 -map 0:a:0 -vn -ac 2 -ar 48000 "$W/raw.wav"
ffmpeg -v error -y -i "$W/raw.wav" -af "$DENOISE" -ar 48000 -c:a pcm_f32le "$W/a.wav"
python3 -I tools/dialogue/render_dialogue.py "$W" "${TAIL:-3.0}" "$PART"
mkdir -p project/part$PART/assets/audio
ffmpeg -v error -y -i "$W/dialogue_raw.wav" -af "$MASTER" -ar 48000 -c:a pcm_s16le project/part$PART/assets/audio/dialogue.wav
echo "wrote project/part$PART/assets/audio/dialogue.wav"
