#!/usr/bin/env bash
# Rebuild project/assets/footage and the countdown still from the first cut.
# Run from the video folder: bash tools/cut_footage.sh
# Source: 960x540, 25 fps, 854 frames. Every piece is upscaled to 1920x1080 (lanczos) and re-timed here,
# so the HyperFrames timeline only has to place them end to end.
set -euo pipefail
cd "$(dirname "$0")/.."
SRC=source/PVR_x_Kotak_first-cut_11.12.2026.mp4
OUT=project/assets/footage
mkdir -p "$OUT" project/assets/stills
ENC="-c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -g 25 -keyint_min 25 -r 25 -an"
UP="scale=1920:1080:flags=lanczos"
ff() { ffmpeg -hide_banner -loglevel error -y "$@"; }

# a  film 0.00-9.20   source frames 0-229, 1x: glowing card outline (the callouts sit inside it)
ff -i "$SRC" -vf "trim=start_frame=0:end_frame=230,setpts=PTS-STARTPTS,$UP" $ENC "$OUT/a-intro.mp4"
# b  film 9.20-12.80  frames 230-319, 1x: cloche reveal (the music drops at 10.80 as the card appears)
ff -i "$SRC" -vf "trim=start_frame=230:end_frame=320,setpts=PTS-STARTPTS,$UP" $ENC "$OUT/b-reveal.mp4"
# c  film 12.80-20.68 frames 320-614 at 1.5x (keep 2 of every 3 frames): card > popcorn > samosa > nachos > cola
ff -i "$SRC" -vf "trim=start_frame=320:end_frame=615,setpts=PTS-STARTPTS,select='not(eq(mod(n\,3)\,2))',setpts=N/25/TB,$UP" $ENC "$OUT/c-food.mp4"
# d  film 20.68-21.88 frames 615-644, 1x: back to the card, cloche lifts away
ff -i "$SRC" -vf "trim=start_frame=615:end_frame=645,setpts=PTS-STARTPTS,$UP" $ENC "$OUT/d-return.mp4"
# e  film 21.88-25.32 frames 645-692 slowed x88/47 with motion interpolation, trimmed to 86 frames: clean card hold
ff -i "$SRC" -vf "trim=start_frame=645:end_frame=693,setpts=(PTS-STARTPTS)*88/47,minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,trim=end_frame=86,$UP" $ENC "$OUT/e-hold.mp4"
# f  film 27.76-34.16 frame 694 to the end, 1x: whip, auditorium + confetti, fly-through, end card (untouched)
ff -i "$SRC" -vf "trim=start_frame=694,setpts=PTS-STARTPTS,$UP" $ENC "$OUT/f-tail.mp4"

# Countdown backdrop: the last clean hold frame, blurred and darkened
ff -i "$SRC" -vf "select='eq(n\,691)',$UP,gblur=sigma=28,eq=brightness=-0.12:saturation=1.1" -frames:v 1 project/assets/stills/countdown-bg.png

for f in "$OUT"/*.mp4; do
  echo "$f $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$f") frames"
done
