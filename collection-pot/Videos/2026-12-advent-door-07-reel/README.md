# Chip's Advent Pot · Door 07 · "Peak December panic" (Reel)

| | |
|---|---|
| **Brief** | Door 07 of the advent calendar: the last Saturday before Christmas. Fast chaos cuts, then calm as a Pot is set up in a few taps. |
| **Source** | `source-brief.md` (the approved Door 07 brief and caption, verbatim, from the campaign master doc) |
| **Channel** | Instagram Reel (feed), Sat 19 Dec 2026 |
| **Format** | 1080×1920, 30 fps, 10 s, VO, music and SFX |
| **Territory** | 1. Awkwardness of a gift organiser |
| **Look** | The approved advent look: Black + White tiles, Gold Pot doors, Pot-shaped lights and snow. Reel cover: `project/assets/cover/door-07_reel-cover_1080x1920.png` (from the campaign's `production/reel-covers/`) |
| **Tools** | Higgsfield (four live-action plates, music bed) + ElevenLabs (VO) + HyperFrames (door sting, checklist, phone screens, Chip, logo, edit, render) |
| **Chip** | 3D only: official render 67, "Christmas chilling with hot cocoa and snowflakes", as on the approved Door 07 inside tile (its Santa hat is part of the render) |
| **Status** | **Final cut v1 rendered (9 Dec 2026), for review:** `export/advent-door-07-reel_1080x1920.mp4`. Built from script and storyboard v1 after the go, with the changes in `SCRIPT.md` (v2, as built). Higgsfield: 209.75 credits (four 1080p plates and the music; balance 43.28). ElevenLabs: 268 credits on the free plan. |

## Files
- `SCRIPT.md`: the script as built (v2) in the four-column format, with sound and production notes, the changes from v1 and from the brief
- `CAPTION.md`: the caption (the campaign's rewrite, the same as in `../../campaigns/2026-12-chips-advent-pot/captions.md`), alt text, cover and AI label
- `higgsfield/PROMPTS.md`: the four plate prompts and the music prompt, the generation log with job IDs, and the plate review. The takes (`plate-N-take-a.mp4`, `music-take-a.mp3`) and the phone comp's working files (`comp/`) sit beside it
- `elevenlabs/`: both VO takes
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list (v1, as approved)
  - `REVIEW.md`: what was checked on the final cut, the sound measurements and the weakest moment
  - `boards/storyboard-onepager.png`: the one-page storyboard (v1, as approved); stills in `boards/stills/`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-list.html` (the checklist over the chaos plates), `s3-end.html` (the open door, the line, Chip and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 67, the linear logos), the Reel cover, the plates (`plates/plate-1..4.mp4`; the storyboard's sketches are kept beside them), the phone screens (`screen/`: the two real app screenshots extracted from the website's phone graphic, and the storyboard's screens rendered from them), the voiceover and music (`audio/`, with `vo/VO.md`) and the sound effects (`sfx/`, with `CREDITS.md`)
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Door 05's, so the sting matches); `sketch_plates.py` drew the storyboard's plate stand-ins; `app-screen.html` + `render_screens.mjs` make the phone screen (now at the plate phone's own shape, animated on the plate's clock); `build_plates.sh` rebuilds the plates, keying the app onto plate 4
- `export/`: the final cut

## Open questions for the client
- **The phone beat changed:** the thumb opens the family's Christmas Pot from My Pots, instead of pressing CREATE A POT (the take's thumb taps a third of the way down, where CREATE A POT can't be without faking the app). Fine, or worth a re-take of plate 4 (52 credits at 1080p; the balance is 43.28)?
- **The voiceover was made on the ElevenLabs free plan,** as Door 05's. The client OK'd that for Door 05; it needs the same OK for Door 07.
- **The made-up Pot** on the phone: "Mum and Dad's Christmas Pot.", its note, £0 and "Created by Sam".

## Rules for this piece
- No faces: hands and forearms only, and no reflection of a person in the fridge or any glass.
- Chip, the logo, the Pot shape and the app screens come from `../../brand/` unchanged (the Christmas Pot's title, note, photo panel, amounts and creator on the phone are made up). Higgsfield makes the four places only.
