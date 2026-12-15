# Storyboard v1 · Door 12 · "Twixmas: open the Pot"

**For the go** (9 Dec 2026). Nothing is generated before it.

9:16 · 1080×1920 · 30 fps · 10 s · VO. One page: `boards/storyboard-onepager.png`. Stills: `boards/stills/`. Frames 3–7 show labelled sketches of the one Higgsfield plate (`../tools/sketch_plates.py`), one per thumb action, with the phone screens from `../tools/app-screen.html`. Every brand frame is posed with the real fonts, the Pot shape, Chip 96 and the logo.

| # | Time | Scene | VO | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|---|
| 1 | 0.0–0.3 | The White Door 12 tile from the Reel cover: the closed Gold door, Pot-shaped lights on a Black wire, still pale snow. | | Twixmas: open the Pot | Music downbeat | `compositions/s1-door.html` |
| 2 | 0.3–1.2 | The door swings open (0.3–0.7 s) on the sofa. Then we push through it (0.8–1.2 s). | Twixmas. | (the same title) | Door creak, bell shimmer; soft whoosh | `s1-door.html` + plate 1 through the opening |
| 3 | 1.2–2.4 | The sofa on a grey Twixmas afternoon, the Pot page on the phone: "Mum and Dad's Christmas Pot.", £280.00. Nothing moves. | Time goes a bit slow. | | A mug set down, a blanket rustle | Higgsfield 1 (sketch a) |
| 4 | 2.4–4.0 | The line lands (2.45 s). The thumb swipes up (2.9 s); the message wall scrolls down through the messages (3.0–3.7 s). | Open the Pot, read what everyone wrote, | Read every message. Twice. | Scroll swish | Higgsfield 1 (sketch b) + `s2-lines.html` |
| 5 | 4.0–5.0 | The thumb flicks down (4.0 s); the wall jumps back to the first message (4.1–4.5 s). Hold. | | (the same line) | A shorter swish | Higgsfield 1 (sketch c) + `s2-lines.html` |
| 6 | 5.0–5.6 | The line goes (5.0 s). The thumb presses SPEND POT (5.15 s). | then put it towards… | | Soft tap | Higgsfield 1 (sketch d); SPEND POT is a stand-in |
| 7 | 5.6–7.8 | The gift-card screen is in (5.25–5.6 s). The line lands (5.7 s). Hold. | …the thing you've been eyeing up. | Swap it for 60+ gift cards. | Page slide | Higgsfield 1 (sketch e); the gift-card screen is a placeholder |
| 8 | 7.8–8.4 | Cut to the open Door 12 tile: an empty White window with a Gold rim and the tile's inner shadow. The line lands on the ledge (7.82 s). | | **Just in time for the sales.** | | `compositions/s3-end.html` |
| 9 | 8.4–9.0 | Chip pops up in the window, wrapped in his pink blanket with a hot chocolate (8.4 s). | | (the same line) | Sparkle | `s3-end.html` · Chip 96 |
| 10 | 9.0–10.0 | The logo lands above the door (9.0 s). Hold to the end. | | (the same line) · Logo | Final chord | `s3-end.html` · linear Black logo |

**Composition rules kept**
- **Chip:** only on Wedding White inside the window. Render 96 as supplied, placed as on the approved Door 12 inside tile; no hat (the approved tile has none).
- **Colour:** White, Gold and Black share every brand frame; Gold appears only as the door, the rim and the bulbs. Secondary tints appear only in the fairy-light bulbs. Over the plate, the lines are White strips with Black type.
- **Type:** headlines and lines in standard Faro Display Lucky, sentence case. No expressive letters, no Pot full stops.
- **Pacing:** one thing moves at a time. Door, then push. On the sofa: the thumb, then the screen, then the line. On the end card: the line, then Chip, then the logo. The snow holds still on every brand frame.
- **Phones:** held in both hands, the thumb swiping and tapping the app. In the build, the screen is composited and tracked on the plate's green screen.
- **Safe zone:** every word sits inside the Reels safe zone (288–1248 px down). `check --safe-zone reels` gives 0 errors.
- **The end card's window** uses the approved tile's own inner shadow (`posts.html`, filter "inset", scaled), because on a White tile the opening only reads through its shadow. The sting keeps the series' smaller one.

**Check notes kept on purpose**
- `timeline_track_too_dense` (warning): the root holds five sketch images on the plate track. In the build they become one plate video.
- `line_unread` on the sting's title (warning): "Twixmas: open the Pot" is on screen 1.1 s, as every sting in the series; it's also the Reel cover, so it's read before play.
- `audio_none`: the VO, music and effects go in after the go.

**The sting vs the Reel cover:** the sting is the cover's tile lifted (door top 623 → 360, title 1560 → 1090), as on Doors 05 and 07, so the title clears Instagram's caption area. The cover image itself is unchanged and is uploaded as the Reel's custom cover.
