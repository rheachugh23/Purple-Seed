# Chip's Advent Pot · Door 12 · "Twixmas: open the Pot" (Reel)

| | |
|---|---|
| **Brief** | Door 12 of the advent calendar: Twixmas, the lazy days between Christmas and New Year. Open the Pot, read every message (twice), then swap it for gift cards in the sales. |
| **Source** | `source-brief.md` (the approved Door 12 brief and caption, verbatim, from the campaign master doc) |
| **Channel** | Instagram Reel (feed), Tue 29 Dec 2026 |
| **Format** | 1080×1920, 30 fps, 10 s, VO, music and SFX |
| **Territory** | 2. Gifting is better when done together (the joy of the receiver) |
| **Look** | The approved advent look on the **White** tile: Gold Pot door and rim, Black wire, Pot-shaped lights and pale Pot snow. Reel cover: `project/assets/cover/door-12_reel-cover_1080x1920.png` (from the campaign's `production/reel-covers/`) |
| **Tools** | Higgsfield (one live-action plate, music bed) + ElevenLabs (VO) + HyperFrames (door sting, lines, phone screens, Chip, logo, edit, render) |
| **Chip** | 3D only: official render 96, "Blanket burrito", as on the approved Door 12 inside tile (no hat) |
| **Status** | **Script and storyboard v1 (9 Dec 2026), for the go.** Nothing generated, no credits spent. Plan: one 8 s plate (720p 40 or 1080p 104 credits) and the music (1.75); balance 43.28. |

## Files
- `SCRIPT.md`: script v1 in the four-column format, with sound and production notes and the changes from the brief
- `higgsfield/PROMPTS.md`: the plate prompt and the music prompt, the quotes, the planned VO, and the (empty) generation log
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list (v1)
  - `boards/storyboard-onepager.png`: the one-page storyboard (v1); stills in `boards/stills/`, manifest in `boards/onepager.json`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-lines.html` (the two lines over the plate), `s3-end.html` (the open door, the line, Chip and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 96, the linear Black logo), the Reel cover, the plate sketches (`plates/plate-1a..1e-sketch.png`, stand-ins until the plate is made) and the phone screens (`screen/`: the two real app screenshots extracted from the website's phone graphic, and the storyboard's screens rendered from them in `screen/sb/`)
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Door 07's, so the sting matches); `sketch_plates.py` draws the storyboard's plate stand-ins; `app-screen.html` + `render_screens.mjs` make the phone screen on the film's clock
- `export/`: the final cut, once made

## Open questions for the client
- **A screen recording of a received Pot** would make the last phone beat real: the receiver's spend button and the gift-card swap screen (60+ retailers). The storyboard has stand-ins for both. Without it, the fallback is the real My Pots screen ("Congrats! You've received a Collection Pot!" and its SPEND POT button), with no gift-card screen shown.
- **The VO is trimmed to fit 10 s:** "Between Christmas and New Year, time goes a bit slow." becomes "Twixmas. Time goes a bit slow." The rest is the brief's line, word for word.
- **720p or 1080p for the plate?** 720p (40) fits the balance but leaves no room for a re-take; 1080p (104), as Door 07, needs a top-up first.
- **The voiceover on the ElevenLabs free plan,** as Doors 01, 05 and 07: it needs the same OK.
- **The made-up Pot** on the phone: Door 07's "Mum and Dad's Christmas Pot." by Sam, now £280.00, with made-up messages from Sam, Ellie (and Biscuit the dog), Aunt Su, Josh and Nana.

## Rules for this piece
- No faces: hands and forearms only, and no reflection of a person in the window, the phone or the mug.
- Chip, the logo, the Pot shape and the app screens come from `../../brand/` unchanged (the Pot's title, note, photo panel, amount, messages and creator on the phone are made up). Higgsfield makes the sofa plate only.
- One thing moves at a time (Dec 2026 feedback): the thumb acts, the screen answers, then the line lands.
