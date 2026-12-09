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
| **Chip** | 3D only: official render 23, "Share a Pot", as on the approved Door 05 inside tile |
| **Status** | **Script v1 + storyboard v1 (9 Dec 2026), waiting for the go.** Nothing generated yet. Planned spend: 157.75 Higgsfield credits (3 plates × 52 + music 1.75), quoted. |

## Files
- `SCRIPT.md`: script v1 in the four-column format, with sound and production notes and the changes from the brief
- `higgsfield/PROMPTS.md`: the three plate prompts and the music prompt, with quotes and how each plate is trimmed
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list
  - `boards/storyboard-onepager.png`: the one-page storyboard; stills in `boards/stills/`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-pot.html` (the big Pot, the stickers and the rising Pots over the plates), `s3-end.html` (the open door, Chip, the line and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 23, the linear logos), the Reel cover, the plate sketches (`plates/`) and the phone screens (`screen/`, with the ADD TO THIS POT card cropped from the demo Pot page capture)
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Door 01's, so the sting matches); `sketch_plates.py` draws the plate stand-ins; `pot-screen.html` + `render_screens.mjs` make the phone screens
- `export/`: the final cut goes here

## Open questions for the client
- **A clean capture of a real team Pot page** (phone size) for the phone screens. The storyboard uses the real ADD TO THIS POT card from the demo Pot page, which says "Created by Collection Pot", under a made-up title.
- **Santa hat on Chip 23?** The approved inside tile has none, so the storyboard has none.

## Rules for this piece
- No faces: hands and forearms only, and no reflection of a person in any glass.
- Chip, the logo, the Pot shape and the Pot page come from `../../brand/` unchanged. Higgsfield makes the three places only.
