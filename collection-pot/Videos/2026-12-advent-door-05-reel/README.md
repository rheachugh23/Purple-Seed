# Chip's Advent Pot · Door 05 · "Out of office, not out of the loop" (Reel)

| | |
|---|---|
| **Brief** | Door 05 of the advent calendar: half the team is out of office, but everyone still signs the card and chips in. |
| **Source** | `source-brief.md` (the approved Door 05 brief and caption, verbatim, from the campaign master doc) |
| **Channel** | Instagram Reel (feed), Tue 15 Dec 2026 |
| **Format** | 1080×1920, 30 fps, 10 s, VO, music and SFX |
| **Territory** | 2. Gifting is better when done together |
| **Look** | The approved advent look: Black + White tiles, Gold Pot doors, Pot-shaped lights and snow. Reel cover: `project/assets/cover/door-05_reel-cover_1080x1920.png` (from the campaign's `production/reel-covers/`) |
| **Tools** | Higgsfield (three live-action plates, music bed) + ElevenLabs (VO) + HyperFrames (door sting, the Pot, stickers, phone screens, Chip, logo, edit, render) |
| **Chip** | 3D only: official render 23, "Share a Pot", as on the approved Door 05 inside tile, with the Santa-hat layer from render 108 (as on Door 01) |
| **Status** | **Final cut v1 (9 Dec 2026)**: `export/advent-door-05-reel_1080x1920.mp4`, for review. Spent 157.75 Higgsfield credits (3 plates × 52 + music 1.75), as quoted, and 312 ElevenLabs characters. |

## Files
- `SCRIPT.md`: script v1 in the four-column format, with sound and production notes and the changes from the brief
- `CAPTION.md`: the Instagram caption, alt text, cover and AI label
- `higgsfield/PROMPTS.md`: the three plate prompts and the music prompt, the generation log, the review of each take and the phone comp settings. The takes are `higgsfield/plate-N-take-a.mp4` and `music-take-a.mp3`; the tracked phone quads are in `higgsfield/comp/`
- `elevenlabs/`: both voiceover takes
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list; `REVIEW.md`: the checks on the final cut
  - `boards/storyboard-onepager.png`: the one-page storyboard; stills in `boards/stills/`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-pot.html` (the big Pot, the stickers and the rising Pots over the plates), `s3-end.html` (the open door, Chip, the line and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 23 and the hat layer, the linear logos), the Reel cover, the composited plates and their sketches (`plates/`), the phone screens (`screen/`, with the ADD TO THIS POT card cropped from the demo Pot page capture), the voiceover (`audio/vo/`, with `VO.md`), the music and the sound effects (`sfx/`, with `CREDITS.md`)
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Door 01's, so the sting matches); `sketch_plates.py` draws the plate stand-ins; `pot-screen.html` + `render_screens.mjs` make the phone screens; `build_plates.sh` composites them onto the takes
- `export/`: the final cut

## Decisions (9 Dec 2026)
- **The phone screen** stays as built: the real ADD TO THIS POT card from the demo Pot page, which says "Created by Collection Pot", under a made-up title.
- **Chip 23 wears a Santa hat** (the layer from render 108, as on Door 01).
- **The voiceover** was made on ElevenLabs' free plan; the client is fine with that.

## Rules for this piece
- No faces: hands and forearms only, and no reflection of a person in any glass.
- Chip, the logo, the Pot shape and the Pot page come from `../../brand/` unchanged. Higgsfield makes the three places only.
