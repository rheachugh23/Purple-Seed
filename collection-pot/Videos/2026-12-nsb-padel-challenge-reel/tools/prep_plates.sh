#!/usr/bin/env bash
# Turns the Higgsfield takes (higgsfield/plate-N-take-a.mp4) into the plates the film uses (project/assets/plates/plate-N.mp4).
#   plate 1: cropped to its left 90% (and scaled back up) so the edge of a player's cap and cheek, in shot for about a second, stays out of frame
#   plate 5: the last frame is held for 1 s, so the shot can start late enough for the racket to land on "Racket down"
#   plate 2: a soft blur band (y 840-1190, feathered) over the far court, so the out-of-focus player there reads as a smudge, not a person
#   plates 3-4: re-encoded only (short keyframe interval for exact seeking)
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=project/assets/plates; mkdir -p "$OUT"
ENC=(-an -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -g 12 -movflags +faststart)
ffmpeg -v error -y -i higgsfield/plate-1-take-a.mp4 -vf "crop=972:1728:0:96,scale=1080:1920:flags=lanczos" "${ENC[@]}" "$OUT/plate-1.mp4"
ffmpeg -v error -y -i higgsfield/plate-2-take-a.mp4 -f lavfi -i "color=c=black:s=1080x1920:r=24:d=4.05,drawbox=x=0:y=840:w=1080:h=350:color=white:t=fill,gblur=sigma=40,format=gray" \
  -filter_complex "[0:v]split[a][b];[b]gblur=sigma=22,eq=brightness=-0.03[bl];[a][bl][1:v]maskedmerge,format=yuv420p[v]" -map "[v]" -t 4.0417 "${ENC[@]}" "$OUT/plate-2.mp4"
for n in 3 4; do ffmpeg -v error -y -i "higgsfield/plate-$n-take-a.mp4" "${ENC[@]}" "$OUT/plate-$n.mp4"; done
ffmpeg -v error -y -i higgsfield/plate-5-take-a.mp4 -vf "tpad=stop_mode=clone:stop_duration=1" "${ENC[@]}" "$OUT/plate-5.mp4"
for n in 1 2 3 4 5; do printf "plate-%s " $n; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/plate-$n.mp4"; done
