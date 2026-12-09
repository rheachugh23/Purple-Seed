# Storyboard v1 · Door 01 · "December has entered the chat"

**Approved on 9 Dec 2026, with the VO added.** The final cut keeps these six frames, re-timed to the VO and the music's beats: the window shot runs 1.2–5.18 s, Chip pops at about 5.85 s, the pull-back runs 7.05–7.65 s, the line lands at 7.56 s and the logo at 8.3 s. `../SCRIPT.md` (v2) has the final timings. The times below are the storyboard's.

9:16 · 1080×1920 · 30 fps · 10 s · no VO. One page: `boards/storyboard-onepager.png`. Stills: `boards/stills/`. Frame 3 is a labelled sketch of Higgsfield plate 1 (`tools/sketch_plate.py`); every brand frame is posed with the real fonts, the Pot shape, Chip 139 and the logo.

| # | Time | Scene | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|
| 1 | 0.0–0.3 | The Door 01 tile from the Reel cover: the closed Gold door, Pot-shaped lights and still snow. | December has entered the chat | Music downbeat | `compositions/s1-door.html` |
| 2 | 0.3–1.2 | The door swings open (0.3–0.7 s) on the snowy window. Then we push through it (0.8–1.2 s). | (the same title) | Door creak, bell shimmer; soft whoosh | `s1-door.html` + plate 1 through the opening |
| 3 | 1.2–4.4 | Inside at dusk: hands in cream knitted sleeves cupped round a hot chocolate on the sill, snow falling outside, fairy lights at the top. The camera is still. The line lands at 1.55 s and holds. | **December has officially entered the chat.** | Music | Higgsfield 1 (sketch for now) + `s2-line.html` |
| 4 | 4.4–6.6 | A cut on the beat to the open Door 01 tile: an empty White window with a Gold rim. Chip pops up inside (4.75 s), waving with a wink, and holds. | — | Sparkle on Chip | `s3-calendar.html` · Chip 139 + Santa-hat layer |
| 5 | 6.6–7.2 | Pull back: the open door shrinks into its slot, and the other twelve Gold doors come into view around it. | — | Soft reverse whoosh | `s3-calendar.html` |
| 6 | 7.2–10.0 | The calendar: 13 doors, 01 open with Chip. The line lands on the ledge (7.25 s), then the logo above the calendar (7.75 s). Hold. | **A new door every other day till New Year.** · Logo | Final chord | `s3-calendar.html` · linear White logo |

**Composition rules kept**
- **Chip:** only on Wedding White inside the window, never on Black. He's a standard render (139) with the Santa-hat layer from render 108, per the seasonal-Chip rule in CLAUDE.md.
- **Colour:** Black, White and Gold share every brand frame, with Gold only as the doors, the rim and the bulbs. Secondary tints appear only in the fairy-light bulbs.
- **Type:** headlines in standard Faro Display Lucky, sentence case. No expressive letters, no Pot full stops.
- **Pacing:** one thing moves at a time. The door opens, then we push through. The line lands after the push settles. Chip pops after the cut. The line and then the logo land after the pull-back. The Pot snow holds still on every brand frame.
- **Safe zone:** every word sits inside the Reels safe zone (288–1248 px down). `check --safe-zone reels` gives 0 errors.

**Check notes kept on purpose**
- `line_unread` on the sting title (1.1 s on screen). It's the Reel cover's own title, so viewers have just seen it on the cover, and the next line says the same thing and holds 2.85 s. Bonus 1's sting works the same way.
- `audio_none`: the music and effects go in after the go.

**The sting vs the Reel cover:** the sting is the cover's tile lifted about 230 px (door top 606 → 360, title 1490 → 1090), so the title clears Instagram's caption area. The cover image itself is unchanged and is uploaded as the Reel's custom cover.
