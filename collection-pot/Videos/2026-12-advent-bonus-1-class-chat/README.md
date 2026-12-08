# Chip's Advent Pot · Bonus 1 · "The class chat" (Reel)

| | |
|---|---|
| **Brief** | Bonus 1 of the advent calendar: ask who's collecting for the teacher gift and the class chat goes silent. One Pot link fixes it. |
| **Source** | `source-brief.md` (the approved brief, verbatim, from the campaign master doc) |
| **Channel** | Instagram Reel (feed), launch day, posted before Door 01 |
| **Format** | 1080×1920, 30 fps, **10 s max**, music and SFX, no VO |
| **Territory** | 1. Awkwardness of a gift organiser |
| **Look** | The approved advent look: Black + White tiles, Gold Pot doors, Pot-shaped lights and snow |
| **Tools** | Higgsfield (one live-action plate, music bed) + HyperFrames (door sting, chat, Chip, logo, edit, render) |
| **Chip** | 3D only: official render 106 (Teacher Pot phone), matching the Reel cover |
| **Status** | **v1.3 storyboard, waiting for the go.** After the v1.2 feedback (hold the phone, type with thumbs, show the tap on send), a new plate is planned: Higgsfield 2, quoted at 104 credits. `project/boards/storyboard-onepager.png` shows it as a sketch. The last delivered cut (v1.2) is still `export/advent-bonus-1-class-chat_1080x1920.mp4`. Spent so far: 105.75 credits (plate 1: 104, music: 1.75). |

## Files
- `SCRIPT.md`: script v1.3 (for approval) in the four-column format, with sound and production notes
- `CAPTION.md`: the Instagram caption and post settings
- `higgsfield/PROMPTS.md`: the plate prompt and the music prompt, quotes, and the generation log
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list
  - `boards/storyboard-onepager.png`: the one-page storyboard; stills in `boards/stills/`
  - `index.html` + `compositions/`: the film (plate video, camera, sound) and its scenes; `phone-chat.html` is the chat on the phone
  - `REVIEW.md`: the review notes, what was measured, the weakest shot
  - `assets/`: copies of the brand files used (fonts, `pot.svg`, Chip 106, logos, No.1 Teacher card art), the Reel cover, the composited plate, music and sound effects
- `tools/`: `gen_scenes.py` writes the scene files; `gen_phone.py` writes the phone chat and has the screen render and comp commands
- `export/`: the render, `advent-bonus-1-class-chat_1080x1920.mp4` (10 s, −15 LUFS)

## Rules for this piece
- No faces: one hand and forearm only. Chat avatars are initials.
- Chip, the logo, the Pot shape and the card art come from `../../brand/` unchanged. Higgsfield makes the kitchen table only.
