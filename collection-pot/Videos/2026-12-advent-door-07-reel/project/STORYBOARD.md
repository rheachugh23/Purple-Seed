# Storyboard v1 · Door 07 · "Peak December panic"

**As approved.** The film was built from this storyboard with new timings and one change on the phone (the thumb opens the family's Christmas Pot instead of pressing CREATE A POT): see `../SCRIPT.md` (v2, as built) and `REVIEW.md`.

9:16 · 1080×1920 · 30 fps · 10 s · VO. One page: `boards/storyboard-onepager.png`. Stills: `boards/stills/`. Frames 2–8 show labelled sketches of Higgsfield plates 1–4 (`../tools/sketch_plates.py`), with the real app on the phone (`../tools/app-screen.html`). Every brand frame is posed with the real fonts, the Pot shape, Chip 67 and the logo.

| # | Time | Scene | VO | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|---|
| 1 | 0.0–0.3 | The Door 07 tile from the Reel cover: the closed Gold door, Pot-shaped lights, still snow. | | Peak December panic | Music downbeat | `compositions/s1-door.html` |
| 2 | 0.3–1.2 | The door swings open (0.3–0.7 s) on the tangled lights. Then we push through it (0.8–1.2 s). | | (the same title) | Door creak, bell shimmer; soft whoosh | `s1-door.html` + plate 1 through the opening |
| 3 | 1.2–2.15 | Both hands hold up the knot of fairy lights and shake it once. The first checklist line lands (1.28 s), its box empty. | Fairy lights tangled? | Fairy lights: tangled | Bulb rattle | Higgsfield 1 (sketch) + `s2-list.html` |
| 4 | 2.15–2.6 | The box ticks Gold. Hold. | Check. | Fairy lights: tangled | Pen tick | Higgsfield 1 (sketch) + `s2-list.html` |
| 5 | 2.6–4.0 | Cut: the fridge swings open on a jar, half a lemon and a sprout. Line 2 lands (2.68 s) and ticks (3.55 s). | Food shop still to do? Check. | + Food shop: not done | Fridge unseal; pen tick | Higgsfield 2 (sketch) + `s2-list.html` |
| 6 | 4.0–5.4 | Cut: overhead, a hand holds up the empty sellotape core. Line 3 lands (4.08 s) and ticks (4.85 s). The percussion stops. | | + Sellotape: gone | Pen tick; silence | Higgsfield 3 (sketch) + `s2-list.html` |
| 7 | 5.4–6.6 | Cut to calm: the sofa, a blanket, hot chocolate on the arm. The thumb taps CREATE A POT on "My Pots" (5.8 s). | At least the group gift… | | Celesta comes in; tap | Higgsfield 4 (sketch) with the real "My Pots" screen |
| 8 | 6.6–7.6 | After one more tap, the new Pot lands: "Mum and Dad's Christmas Pot." Hold. | …only takes a few clicks. | | Tap; soft pop | Higgsfield 4 (sketch) with the app's Pot page, made-up title |
| 9 | 7.6–8.2 | Cut on the beat to the open Door 07 tile: an empty White window with a Gold rim. The line lands on the ledge (7.68 s). | | **Group gift: sorted in a few clicks.** | | `compositions/s3-end.html` |
| 10 | 8.2–10.0 | Chip pops up in the window with his hot cocoa (8.2 s), then the logo lands above the door (8.8 s). Hold to the end. | | (the same line) · Logo | Sparkle; final chord | `s3-end.html` · Chip 67 · linear White logo |

**Composition rules kept**
- **Chip:** only on Wedding White inside the window, never on Black. Render 67 as supplied, as on the approved Door 07 inside tile; its Santa hat is part of the render.
- **Colour:** Black, White and Gold share every brand frame, and Gold appears only as the door, the rim, the bulbs and the tick boxes. Secondary tints appear only in the fairy-light bulbs. Over the plates, the checklist is White strips with Black type and Gold boxes.
- **Type:** headlines and checklist lines in standard Faro Display Lucky, sentence case. No expressive letters, no Pot full stops.
- **Pacing:** one thing moves at a time. Door, then push. On each chaos plate: the cut, the line, the tick. On the sofa: the tap, then the screen changes. On the end card: the line, then Chip, then the logo. The snow holds still on every brand frame.
- **Phones:** held in both hands, the thumb tapping the real app. In the build, the screen is composited and tracked on the plate's green screen.
- **Safe zone:** every word sits inside the Reels safe zone (288–1248 px down). `check --safe-zone reels` gives 0 errors.

**Check notes kept on purpose**
- `timeline_track_too_dense` (warning): the root holds five sketch images on the plate track. In the build they become four plate videos.
- `audio_none`: the VO, music and effects go in after the go.

**The sting vs the Reel cover:** the sting is the cover's tile lifted (door top 623 → 360, title 1560 → 1090), as on Door 05, so the title clears Instagram's caption area. The cover image itself is unchanged and is uploaded as the Reel's custom cover.
