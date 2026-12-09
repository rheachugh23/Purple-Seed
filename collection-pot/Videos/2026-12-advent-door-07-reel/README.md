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
| **Status** | **Script and storyboard v1 (9 Dec 2026), waiting for the go.** Nothing generated yet. Plates quoted at 113.75 credits with the music (balance 253.03). |

## Files
- `SCRIPT.md`: script v1 in the four-column format, with sound and production notes and the changes from the brief
- `higgsfield/PROMPTS.md`: the four plate prompts and the music prompt, with quotes
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list
  - `boards/storyboard-onepager.png`: the one-page storyboard; stills in `boards/stills/`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-list.html` (the checklist over the chaos plates), `s3-end.html` (the open door, the line, Chip and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 67, the linear logos), the Reel cover, the plate sketches (`plates/`) and the phone screens (`screen/`: the two real app screenshots extracted from the website's phone graphic, and the screens rendered from them)
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Door 05's, so the sting matches); `sketch_plates.py` draws the plate stand-ins; `app-screen.html` + `render_screens.mjs` make the phone screens
- `export/`: the final cut (later)

## Open questions for the client
- **A screen recording of creating a Christmas Pot in the app** (iPhone, about 15 s), for the phone in the calm beat. Without it, the build uses the two real app screens from the website, with a made-up Pot title, as Door 05 did.
- **Plates 1–3 at 720p** to keep credits for a re-take (113.75 in total), or all four at 1080p (209.75).

## Rules for this piece
- No faces: hands and forearms only, and no reflection of a person in the fridge or any glass.
- Chip, the logo, the Pot shape and the app screens come from `../../brand/` unchanged (the Pot title on the new-Pot screen is made up). Higgsfield makes the four places only.
