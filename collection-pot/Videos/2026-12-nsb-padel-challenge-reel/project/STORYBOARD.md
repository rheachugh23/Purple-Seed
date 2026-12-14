# Storyboard v1 · "Then straight to school"

**Status:** v1, waiting for the go (14 Dec 2026). Built from script v1 (`../SCRIPT.md`).
**One-pager:** `boards/storyboard-onepager.png` (manifest `boards/onepager.json`); stills in `boards/stills/`.
**Plates:** frames 1, 2, 4, 5, 7 and 8 show flat sketches of the Higgsfield plates (`assets/plates/plate-N-sketch.png`, drawn by `../tools/sketch_plates.py`). The brand frames (3, 6, 9, 10, 11) are final. Prompts and quotes: `../higgsfield/PROMPTS.md`.
**Scenes:** written by `../tools/gen_scenes.py`; after the go, the HTML files are the source.

| # | Still | Time | Scene | VO | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|---|---|
| 1 | `frame-00-at-1.5s` | 0.0–2.5 | `s1-hook` over plate 1 | Everyone's playing padel right now. | Everyone's playing padel. (White, top) | the ball cracks off the glass (0.3) | Higgsfield 1 |
| 2 | `frame-01-at-4.5s` | 2.5–5.5 | `s1-hook`: a White Pot crop rises (tilted −6°) | But these 18? They're playing all night. | These 18 are playing all night. (Black, in the crop) | the beat builds | Higgsfield 1; Pot from `potYellow.svg` |
| 3 | `frame-02-at-7.5s` | 5.5–9.0 | `s2-title`: White over a Gold and a Black Pot crop (−8°) | This is NSB Year 13's 12-hour overnight Padel Challenge. | NSB YEAR 13'S · 12 Hour overnight Padel Challenge | | Pot crops |
| 4 | `frame-03-at-10.5s` | 9.0–11.5 | `s3-clock`: a White Pot crop hangs from the top and holds the clock | Thursday, 8:30pm. First serve. | THU 17 DEC · 8:30pm | the serve's "pok" (9.1) | Higgsfield 2 |
| 5 | `frame-04-at-12.5s` | 11.5–13.5 | `s3-clock`: only the clock changes | 1am. Still going. | 1:00am | a shoe squeak (11.6) | Higgsfield 3 |
| 6 | `frame-05-at-15s` | 13.5–16.0 | `s4-chip`: White, a Gold Pot crop below (+10°) | 4am. Chip's in bed… They're not. | 4:00am · Chip's in bed. They're not. | a soft shimmer as Chip appears (13.6) | Chip render 95 (Napping), on White |
| 7 | `frame-06-at-17s` | 16.0–18.0 | `s3-clock` | 7am. Still serving. | 7:00am | the beat thins | Higgsfield 4 |
| 8 | `frame-07-at-20s` | 18.0–21.0 | `s3-clock`: the racket lands, then the line | 8:30. Racket down… straight to school. | FRI · 8:30am · Then straight to school. (White, on the wall) | the music stops dead; one thud (18.0) | Higgsfield 5 |
| 9 | `frame-08-at-23.5s` | 21.0–24.0 | `s5-end`: White over a Gold and a Black Pot crop; the facts build on their words | 12 hours. 18 players. 14 charities. | 12 hours. · 18 players. · 14 charities. | the beat returns; a "pok" per fact | Pot crops |
| 10 | `frame-09-at-26s` | 24.0–26.5 | `s5-end`: the line, then Chip | They play all night. You chip in. | They play all night. You chip in. | a pop as Chip appears (24.8) | Chip render 124 (Megaphone), on White |
| 11 | `frame-10-at-28s` | 26.5–29.0 | `s5-end`: the logo, then the button | Any amount helps. Link in bio. | Collection Pot logo · LINK IN BIO | the final hit | `collection-pot-logo-linear-black.svg` |

## Notes
- **Brand files, unchanged:** Chip renders 95 and 124 (only their transparent margins trimmed: `assets/chip/*-trim.png`), the linear black logo, the Pot path from `potYellow.svg`, Faro Display Lucky and Inter.
- **Chip** is only ever on Wedding White. Render 95's lilac pillow never touches Gold.
- **Colour:** every brand frame mixes White, Gold and Black, divided by Pot crops. None is all Gold.
- **Type:** standard Faro Display Lucky, sentence case. Uppercase only for standfirsts (NSB YEAR 13'S, THU 17 DEC, FRI) and the Inter button. No expressive letters, no Pot full stops.
- **Safe zone:** every word sits 288–1248 px down; `check --safe-zone reels` passes. The sketch tags sit at the bottom, outside the film's words.
- **Pacing:** one thing moves at a time. The camera is still on every plate; the clock crop drops in once on the first serve and stays.
- **Plate 5's bench sits in the lower third,** so the wall above it stays calm for "Then straight to school."
