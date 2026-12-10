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
| **Status** | **Built; phone screen fixed (v2, 10 Dec 2026).** The film was built outside this repo (`project/source-cut/door-12_twixmas-open-the-pot_1080x1920.mp4`); its phone showed a placeholder wall. v2 puts a real-looking message wall on the phone and changes nothing else: `export/advent-door-12-reel_1080x1920.mp4`. No credits spent on the fix. |

## Files
- `SCRIPT.md`: script v1 in the four-column format, with sound and production notes and the changes from the brief
- `higgsfield/PROMPTS.md`: the plate prompt and the music prompt, the quotes, the planned VO, and the (empty) generation log
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list (v1)
  - `boards/storyboard-onepager.png`: the one-page storyboard (v1); stills in `boards/stills/`, manifest in `boards/onepager.json`
  - `index.html` + `compositions/`: `s1-door.html` (the sting), `s2-lines.html` (the two lines over the plate), `s3-end.html` (the open door, the line, Chip and the logo)
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 96, the linear Black logo), the Reel cover, the plate sketches (`plates/plate-1a..1e-sketch.png`, stand-ins until the plate is made) and the phone screens (`screen/`: the two real app screenshots extracted from the website's phone graphic, and the storyboard's screens rendered from them in `screen/sb/`)
- `tools/`: `gen_scenes.py` writes the scene files (adapted from Door 07's, so the sting matches); `sketch_plates.py` draws the storyboard's plate stand-ins; `app-screen.html` + `render_screens.mjs` make the phone screen on the film's clock
- `export/advent-door-12-reel_1080x1920.mp4`: the final cut, with the screen fix v2
- `project/source-cut/`: the cut as delivered before the fix (built outside this repo), the input of the fix
- `higgsfield/plate-1-take-a.mp4`: the film's one plate; `higgsfield/comp/`: the wall screen rendered on the plate's clock and the tracked screen quads
- `tools/app-screen-wall.html`: the message wall (v2); `render_screens.mjs` renders it (`SCREEN_PAGE`, `SCREEN_T0`); `patch_screen.py` and `match_frames.py` lay it into the cut (see below)

## Open questions for the client
- **A screen recording of a received Pot** would make the last phone beat real: the receiver's spend button and the gift-card swap screen (60+ retailers). The storyboard has stand-ins for both. Without it, the fallback is the real My Pots screen ("Congrats! You've received a Collection Pot!" and its SPEND POT button), with no gift-card screen shown.
- **The VO is trimmed to fit 10 s:** "Between Christmas and New Year, time goes a bit slow." becomes "Twixmas. Time goes a bit slow." The rest is the brief's line, word for word.
- **720p or 1080p for the plate?** 720p (40) fits the balance but leaves no room for a re-take; 1080p (104), as Door 07, needs a top-up first.
- **The voiceover on the ElevenLabs free plan,** as Doors 01, 05 and 07: it needs the same OK.
- **The made-up Pot** on the phone: Door 07's "Mum and Dad's Christmas Pot." by Sam, with made-up messages from Sam, Josh, Aunt Su, Ellie, Nana, Dan and Uncle Rob (v2). The three photo cards are stills from the campaign's own plates (the near-empty fridge and the tangled fairy lights from Door 07, the snowy window from Door 01), no faces.

## Rules for this piece
- No faces: hands and forearms only, and no reflection of a person in the window, the phone or the mug.
- Chip, the logo, the Pot shape and the app screens come from `../../brand/` unchanged (the Pot's title, note, photo panel, amount, messages and creator on the phone are made up). Higgsfield makes the sofa plate only.
- One thing moves at a time (Dec 2026 feedback): the thumb acts, the screen answers, then the line lands.

## Screen fix v2 (10 Dec 2026)
The delivered cut's phone showed a placeholder wall (drawn photo blobs labelled "PHOTO · BISCUIT IN HIS JUMPER"). v2 replaces the screen from the door sting (0.4 s) to the push to My Pots (5.37 s). The door sting, the lines, My Pots, the end card and the audio are the cut's own: frames outside the fix are passed through untouched in YUV (54.9 dB, compression only) and the audio is the same stream, bit for bit.

- **The wall** (`tools/app-screen-wall.html`, 404 css wide at 2×): the app's real header (back button, "Pot 1946478") over the real wall's layout read from the demo Pots: the Pot's title in Faro and its note in a cream card, then white message cards with the "•••" button, the message in one of the wall's fonts (Inter, Atma, Charm, EB Garamond, Fuzzy Bubbles; `project/assets/fonts/wall/`) and the name in Inter SemiBold. Photos: `project/assets/screen/wall/`.
- **Timing:** the scroll follows the plate's thumbs: swipe up (the content tracks the thumb, then coasts), swipe up again, the flick down back to the title, then the back button is pressed and My Pots pushes in.
- **Key and patch:** the wall is keyed onto the plate with `phone_screen_comp.py --track --seed 600,1150 --probe-time 1.0 --tint 0.973,0.956,0.914` (the tint matches the old screen's white), then laid into the cut by `patch_screen.py`. The cut plays the plate about 7% fast (`match_frames.py`), at identity until 1.6 s and then punched in 1.7×; in the door sting the new screen shows only through the Pot window, and in the push only right of My Pots' edge.
- **Rebuild:**
  ```
  SCREEN_PAGE=app-screen-wall.html SCREEN_T0=0.125 node tools/render_screens.mjs video higgsfield/comp/screen-wall-plate-1.mp4 957 24 193
  python3 ../../../.claude/skills/brand-reel/scripts/phone_screen_comp.py --plate higgsfield/plate-1-take-a.mp4 --screen-video higgsfield/comp/screen-wall-plate-1.mp4 --seed 600,1150 --probe-time 1.0 --track --tint 0.973,0.956,0.914 --crf 8 --out /tmp/comp.mp4
  YOFF=1 python3 tools/patch_screen.py project/source-cut/door-12_twixmas-open-the-pot_1080x1920.mp4 /tmp/comp.mp4 higgsfield/comp/plate-1-quads.json export/advent-door-12-reel_1080x1920.mp4 --encode
  ```
