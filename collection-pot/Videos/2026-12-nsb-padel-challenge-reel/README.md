# NSB Year 13 overnight Padel Challenge: hype Reel

| | |
|---|---|
| **Brief** | Build hype and awareness for NSB Year 13's 12-hour overnight charity padel challenge, and drive donations to their Pot. Collection Pot is a sponsor of the event. |
| **Source** | `source-pot-page.md` (the Pot page's title and description, verbatim): https://app.collectionpot.com/pot/3587314 |
| **Event** | 8:30pm Thu 17 Dec → 8:30am Fri 18 Dec 2026, Padel Power, Northampton. 18 Year 13 students, 14 charities, part of NSB Charity Week. |
| **Channel** | Instagram Reel, ideally a Collab post with the team's or the school's account. Post by Wed 16 Dec. |
| **Format** | 1080×1920, 30 fps, 33.0 s, VO, music and SFX |
| **Territory** | 5. Cultural moments (the padel boom) |
| **Closing line** | Whatever you're collecting for, we're here for you. (cut 3; cuts 1 and 2 used "They play all night. You chip in.") |
| **Status** | **Final cut v1 turned down by the client (14 Dec 2026):** "Our messaging focus is to promote collection pot as a group gifting platform. This doesn't fit. This is more akin to gofundme style content." Three new storylines followed (`STORYLINES-v2.md`). Rhea then set the direction: show Collection Pot as proud partners and how the tournament uses it, in the gifting-together territory. That script is `SCRIPT-partners.md` (v4, with a client PDF). **Then the client approved the original film (16 Dec 2026)** with one addition: Collection Pot or Chip saying "whatever you're collecting for, we're here for you". Cut 2 added it after the old call to action and sounded unnatural. **Cut 3** (`export/nsb-padel-challenge-reel_cut-3_1080x1920.mp4`, 33.0 s) drops that call to action and ends on the new line; the rest is cut 1 unchanged. The partners script is parked. Spent: 290.36 Higgsfield credits and 1,106 ElevenLabs credits on cut 1, plus 124 ElevenLabs credits for the new line. |

## Files
- `source-pot-page.md`: the brief, from the Pot page, plus the facts the film may use
- `STORYLINES.md`: the mood card and the three storylines, each as a draft four-column script (A was picked)
- `STORYLINES-v2.md`: three group-gifting storylines with padel as the backdrop, written after the client turned down cut v1
- `SCRIPT-partners.md`: the proud partners cut, "Everyone's in" (territory 2); `Proud-partners-Reel_script-v4.pdf` is the client copy, printed from `tools/pdf/script-partners.html` with `tools/pdf/print.cjs`
- `SCRIPT.md`: script v2, as built (v1 was approved; the changes are listed under the table)
- `CAPTION.md`: the caption, alt text, cover and posting notes
- `higgsfield/`: the five plate takes and the music take, with `PROMPTS.md` (the prompts as sent, quotes and the generation log)
- `elevenlabs/`: the two VO takes (A is used)
- `export/`: cut 3 (the approved film with the new close), cut 1 for the record, and the cover frame. Cut 2 is in the git history only.
- `project/`: the HyperFrames project
  - `STORYBOARD.md`: the frame list; `REVIEW.md`: what was checked on the final cut
  - `boards/storyboard-onepager.png`: the one-page storyboard, with stills in `boards/stills/`; `boards/final-contact-sheet.png`: frames from the render
  - `index.html` + `compositions/`: `s1-hook`, `s2-title`, `s3-clock`, `s4-chip`, `s5-end`
  - `assets/`:
    - copies of the brand files used: fonts, `pot.svg`, Chip 95 and 124, the linear logos
    - the plates: `plates/plate-1..5.mp4`, with the storyboard's sketches kept beside them
    - the voiceover lines and music: `audio/`, with `vo/VO.md`
    - the sound effects: `sfx/`, with `CREDITS.md`
- `tools/`:
  - `sketch_plates.py` drew the plate sketches
  - `prep_plates.sh` turns the takes into plates (shot 1's crop, shot 2's blur band, shot 5's held frame)
  - `cut_vo.py` levels the VO and cuts it into lines
  - `gen_scenes.py` writes the scenes and the root timeline (sound included)

## Open questions
- **The trainers in the 1:00am shot** have three tone-on-tone stripes, close to a sportswear brand's mark (see `project/REVIEW.md`). Keep, re-roll the take (52 credits), or swap in the team's own footage?
- **The VO** was made on the ElevenLabs free plan, which isn't licensed for commercial posting. Rhea OK'd using it, as for the advent Doors. The client still has to accept that, or it's re-recorded on a paid plan.
- **The caption** names the school, the venue and Collection Pot as sponsor. Confirm all three, and the team's and the school's handles for the Collab (see `CAPTION.md`).
- **The live total and any target:** the page loads them in the app, so they weren't read. They're left off the film.

## Rules for this piece
- No faces and no names: the players are school students aged 17 to 18. Hands, feet, rackets, balls and places only. No school crest or venue logo unless they OK it.
- Jokes are about the all-nighter, never about the causes.
- Chip, the logo and the Pot shape come from `../../brand/` unchanged. Higgsfield makes live-action plates only.
