#!/usr/bin/env bash
# Rebuilds the film's plates from the Higgsfield takes. Run from the video folder:
#   bash tools/build_plates.sh
# Plates 1-3 are used as generated. Plate 4 gets the real app on its green screen: tools/app-screen.html is rendered
# frame by frame on the plate's clock (24 fps, 97 frames: My Pots, the press on the Christmas Pot card at 0.38-0.58 s,
# the Pot page pushing in at 0.60-0.94 s), then keyed and tracked onto the take with the brand-reel skill's
# phone_screen_comp.py. Needs Playwright (pre-installed), ffmpeg and opencv-python-headless.
set -euo pipefail
COMP=../../../.claude/skills/brand-reel/scripts/phone_screen_comp.py
for i in 1 2 3; do cp "higgsfield/plate-$i-take-a.mp4" "project/assets/plates/plate-$i.mp4"; done
node tools/render_screens.mjs video higgsfield/comp/screen-plate-4.mp4 24 97
python3 "$COMP" --plate higgsfield/plate-4-take-a.mp4 --screen-video higgsfield/comp/screen-plate-4.mp4 \
  --seed 540,1000 --probe-time 1.5 --track --tint 1,0.95,0.88 \
  --quads-out higgsfield/comp/plate-4-quads.json --out project/assets/plates/plate-4.mp4
