# Storyboard v1.1 · Door 05 · "Out of office, not out of the loop"

9:16 · 1080×1920 · 30 fps · 10 s · VO. One page: `boards/storyboard-onepager.png`. Stills: `boards/stills/`. v1.1 adds the Santa hat (approved 9 Dec 2026). The final cut swaps the sketches for the real plates; see `REVIEW.md`. Frames 3–7 show labelled sketches of Higgsfield plates 1–3 (`../tools/sketch_plates.py`), with the real Pot page on the phones (`../tools/pot-screen.html`). Every brand frame is posed with the real fonts, the Pot shape, Chip 23 and the logo.

| # | Time | Scene | VO | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|---|
| 1 | 0.0–0.3 | The Door 05 tile from the Reel cover: the closed Gold door, Pot-shaped lights, still snow. | | Out of office, not out of the loop | Music downbeat | `compositions/s1-door.html` |
| 2 | 0.3–1.2 | The door swings open (0.3–0.7 s) on the sofa. Then we push through it (0.8–1.2 s). | | (the same title) | Door creak, bell shimmer; soft whoosh | `s1-door.html` + plate 1 through the opening |
| 3 | 1.2–1.75 | Parents' sofa: the phone in one hand, tea in the other, the tree lights behind. The empty Pot outline lands (1.25 s), then the sticker (1.5 s). | Whether half the team's already… | PARENTS' SOFA | Music | Higgsfield 1 (sketch) + `s2-pot.html` |
| 4 | 1.75–3.2 | The thumb taps ADD TO THIS POT. A Gold Pot pops out of the button and rises into the big Pot, which fills a third (2.45 s). Hold. | …on their parents' sofa | PARENTS' SOFA | Tap, pop; plink | Higgsfield 1 (sketch) + `s2-pot.html` |
| 5 | 3.2–5.2 | Cut: the last train home at dusk. The sticker changes, the thumb taps (3.75 s), the second Pot rises, and the big Pot is two thirds full (4.45 s). | …or chasing the last train home, | LAST TRAIN HOME | Tap, pop; plink | Higgsfield 2 (sketch) + `s2-pot.html` |
| 6 | 5.2–6.45 | Cut: working from home by a snowy window. The sticker changes, the thumb taps (5.75 s), and the third Pot rises. | nobody gets left off the card. | WORKING FROM HOME | Tap, pop | Higgsfield 3 (sketch) + `s2-pot.html` |
| 7 | 6.45–7.2 | The big Pot fills to the top (6.45 s) and glows (6.7 s). Hold. | | WORKING FROM HOME | Plink, shimmer | Higgsfield 3 (sketch) + `s2-pot.html` |
| 8 | 7.2–7.8 | Cut on the beat to the open Door 05 tile: an empty White window with a Gold rim. The line lands on the ledge (7.28 s). | Or the gift. | **No limit on who can chip in. Or where from.** | | `compositions/s3-end.html` |
| 9 | 7.8–8.4 | Chip pops up inside the window in a Santa hat, sharing a Pot on his phone, and holds. | | (the same line) | Sparkle | `s3-end.html` · Chip 23 |
| 10 | 8.4–10.0 | The logo lands above the door. Hold to the end. | | (the same line) · Logo | Final chord | `s3-end.html` · linear White logo |

**Composition rules kept**
- **Chip:** only on Wedding White inside the window, never on Black. Render 23 as supplied, as on the approved Door 05 inside tile, with the Santa-hat layer lifted from render 108 (as on Door 01), added at the client's request in v1.1.
- **Colour:** Black, White and Gold share every brand frame, and Gold appears only as the door, the rim, the bulbs and the Pots. Secondary tints appear only in the fairy-light bulbs. Over the plates, the big Pot is a White outline round a dark glass that fills with Gold, so it reads on dark and bright plates alike.
- **Type:** headlines in standard Faro Display Lucky, sentence case. Stickers in Inter SemiBold, uppercase. No expressive letters, no Pot full stops.
- **Pacing:** one thing moves at a time. Door, then push. In each place: the cut, the sticker, the tap, the rising Pot, the fill. On the end card: the line, then Chip, then the logo. The snow holds still on every brand frame.
- **Phones:** held in the hand, with the thumb tapping the real ADD TO THIS POT button. The screen is composited and tracked on the plate's green screen.
- **Safe zone:** every word sits inside the Reels safe zone (288–1248 px down). `check --safe-zone reels` gives 0 errors.

**Check notes kept on purpose**
- `line_unread` on the sting title (1.1 s on screen). It's the Reel cover's own title, so viewers have just seen it on the cover; Bonus 1's and Door 01's stings work the same way.
- `audio_none`: the VO, music and effects go in after the go.

**The sting vs the Reel cover:** the sting is the cover's tile lifted about 230 px (door top 606 → 360, title 1490 → 1090), so the title clears Instagram's caption area. The cover image itself is unchanged and is uploaded as the Reel's custom cover.
