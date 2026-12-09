# Chip's Advent Pot · Door 01 · "December has entered the chat" (Reel)

| | |
|---|---|
| **Brief** | Door 01 of the advent calendar: the first door opens on Chip and shows what the series is. |
| **Source** | `source-brief.md` (the approved Door 01 brief and caption, verbatim, from the campaign master doc) |
| **Channel** | Instagram Reel (feed), launch day, posted after Bonus 1 and Bonus 2 |
| **Format** | 1080×1920, 30 fps, 10 s, VO, music and SFX |
| **Territory** | 5. Cultural moments (the start of December), setting up the series |
| **Look** | The approved advent look: Black + White tiles, Gold Pot doors, Pot-shaped lights and snow. Reel cover: `project/assets/cover/door-01_reel-cover_1080x1920.png` (final) |
| **Tools** | Higgsfield (one live-action plate, music bed) + ElevenLabs (VO) + HyperFrames (door sting, Chip, calendar, logo, edit, render) |
| **Chip** | 3D only: official render 139 (wink) with the Santa-hat layer lifted from render 108 |
| **Status** | **Final cut v1, with VO (9 Dec 2026):** `export/advent-door-01-reel_1080x1920.mp4`. Higgsfield: 66.75 credits (plate 65 + music 1.75). ElevenLabs: 316 characters on the free plan; the client is fine with the free-plan VO for this Reel (9 Dec 2026), so it posts as is. |

## Files
- `SCRIPT.md`: script v2 (the final cut, with VO) in the four-column format, with sound and production notes and the changes from the brief
- `higgsfield/PROMPTS.md`: the plate prompt and the music prompt, with the generation log. The takes as delivered sit next to it.
- `elevenlabs/`: both VO takes as delivered (B is used)
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list
  - `boards/storyboard-onepager.png`: the one-page storyboard; stills in `boards/stills/`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-line.html` (the line over the plate), `s3-calendar.html` (the open door, the pull-back, the calendar and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 139, the Santa-hat layer, the White linear logo), the Reel cover, the plate (and its storyboard sketch), the music, the VO lines (`audio/vo/`, with `VO.md`) and the sound effects (`sfx/`, with `CREDITS.md`)
  - `REVIEW.md`: what was checked before delivery
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Bonus 1's, so the sting matches); `sketch_plate.py` draws the plate stand-in
- `export/`: `advent-door-01-reel_1080x1920.mp4`, the final cut

## Rules for this piece
- No faces: two hands and forearms only, and no reflection in the glass.
- Chip, the logo and the Pot shape come from `../../brand/` unchanged. Higgsfield makes the window scene only.
