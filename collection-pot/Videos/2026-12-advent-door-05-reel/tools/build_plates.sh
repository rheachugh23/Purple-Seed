#!/usr/bin/env bash
# Rebuild the three composited plates: the Pot page (rest and pressed) as a 97-frame screen video per plate,
# then phone_screen_comp.py --track onto each Higgsfield take. Run from the video folder:
#   NODE_PATH=$(npm root -g) node tools/render_screens.mjs && bash tools/build_plates.sh
set -euo pipefail
COMP=../../../.claude/skills/brand-reel/scripts/phone_screen_comp.py
work=$(mktemp -d)
# plate : screen : green seed : pressed frames : tint
for spec in 1:sofa:660,980:60:65:0.98,0.95,0.90 2:train:540,1150:43:51:0.94,0.95,0.98 3:wfh:550,1200:39:45:0.98,0.96,0.93; do
  IFS=: read -r i name seed a b tint <<< "$spec"
  ffmpeg -v error -y -framerate 24 -loop 1 -i "project/assets/screen/screen-$name.png" \
    -framerate 24 -loop 1 -i "project/assets/screen/screen-$name-pressed.png" \
    -filter_complex "[0][1]overlay=enable='between(n,$a,$b)',format=rgb24" -frames:v 97 \
    -c:v libx264rgb -crf 0 -preset ultrafast "$work/screen-$name.mkv"
  python3 "$COMP" --plate "higgsfield/plate-$i-take-a.mp4" --screen-video "$work/screen-$name.mkv" --seed "$seed" \
    --probe-time 0.5 --track --smooth 2 --tint "$tint" --neutral-sheen --despill-band 30 --margin 40 \
    --quads-out "higgsfield/comp/plate-$i-quads.json" --out "project/assets/plates/plate-$i.mp4"
done
rm -rf "$work"
