#!/usr/bin/env bash
# Make the delivery files at normal speed and sped up, from the 60 fps render master.
#
#   bash tools/speed.sh            # 1.0, 1.1 and 1.2
#   bash tools/speed.sh 1.1        # one speed
#
# Render the master first, from project/:
#   render --fps 60 --quality delivery -o ../export/2026-12-zeus-senior-dog-reel_1080x1920_60fps_master.mp4
# and copy the render's lossless mix (work-*/audio-source.wav, kept only while the render runs) to
# build-audio/mix_render.wav (needed: the sped-up versions split it into voice and music).
#
# Video: the 60 fps frames are retimed and the nearest one is taken at 30 fps, so motion stays sharp
#        (no blended frames). 60 fps is what keeps the cadence even at 1.1x and 1.2x.
# Audio: tools/speed_audio.py splits the render's mix into Dhanu's voice (stretched with atempo) and the
#        music and effects (stretched with Rubber Band), matches each to its original level and sums them.
#        Pitch is kept in both.
set -euo pipefail
cd "$(dirname "$0")/.."
SLUG=2026-12-zeus-senior-dog-reel
MASTER=export/${SLUG}_1080x1920_60fps_master.mp4
MIX=build-audio/mix_render.wav
[ -f "$MIX" ] || { echo "Missing $MIX: copy work-*/audio-source.wav there while the render runs." >&2; exit 1; }
SPEEDS="${*:-1.0 1.1 1.2}"

for s in $SPEEDS; do
  if [ "$s" = "1.0" ]; then OUT=export/${SLUG}_1080x1920.mp4; A=$MIX
  else OUT=export/${SLUG}_1080x1920_${s}x.mp4; A=build-audio/mix_${s}x.wav
       python3 -I tools/speed_audio.py "$s" "$A"
  fi
  echo "== $s x -> $OUT"
  ffmpeg -v error -y -i "$MASTER" -i "$A" -map 0:v:0 -map 1:a:0 \
    -filter:v "setpts=(PTS-STARTPTS)/$s,fps=30" \
    -c:v libx264 -preset slow -crf 19 -maxrate 11M -bufsize 22M -profile:v high -level:v 4.2 \
    -pix_fmt yuv420p -g 60 -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
    -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$OUT.tmp.mp4"
  mv "$OUT.tmp.mp4" "$OUT"
done
