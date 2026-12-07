# SPEC: "Your 2026, gift-wrapped"

Script: `../script.md` (v1.1, signed off 7 Dec 2026). Brand: `collection-pot/brand/BRAND.md`.

```text
GOAL:    An organiser smiles at their own year (12 Pots, zero bank details sent round) and
         remembers "Collection Pot: easy to sort, impossible to forget", then taps CREATE A POT.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps. Reel size only.
TIME:    33.5 s x 30 = 1005 frames (was 29.5 s; stretched 7 Dec 2026 for reading time). Music 120 BPM = 15 frames a beat, 60 frames a bar.
         Every cut on the 0.5 s grid (a beat).
LOOK:    Two worlds.
         Story world (scenes 1-6): ground Work Bash Black #2F2F32, film grain 5% (tiled noise,
           overlay blend). Ink Wedding White #FFFCF8. Accent Pot of Gold #F9B910 on numbers and
           the one key word. Occasion tints, one per Pot, only on black: Leaving #78DEC2,
           Birthday #F0ABD1, Wedding #FC9E59, Teacher #CFB0F0, New baby #A3DEF5.
         Payoff world (scenes 7-8): ground Pot of Gold #F9B910, flat, no grain. Ink Work Bash
           Black. No secondary colours. 3D Chip appears only here.
         Type: Faro Display Lucky. Headlines 120-150 px, tracking -0.01em, leading 1.0, sentence
           case. Hero numerals 560 px. Standfirsts uppercase 44 px.
           Inter 600 for labels (40-44 px, tracking -0.025em); Inter 600 UPPERCASE for buttons
           and stat labels (32-36 px, tracking +0.025em); Inter 400 for body (40 px).
         Medium: topographic Pot contours. Nested outlines of the Pot shape (assets/brand/pot.svg),
           3 px strokes, centres drifting ring to ring like terrain. Gold, plus every third ring in
           the scene's occasion tint. Crisp lines only: no glow, no blur, no gradient blobs.
         Story chrome: 8 progress ticks, 6 px tall, at y=96, white 30% (black 25% on Gold),
           the current one filling.
OBJECTS: The Pot (gold, the logo's counter shape). A real office desk at day's end (Higgs still:
         leaving box, cake with one candle, a glowing phone). The real leaver Pot wall (product
         screenshot). A trading card: Wedding White face, Pink band, cupcake cover photo, stats
         row. 3D Chip at his desk, from the official renders (98 admin, 99 sorted, 116 wink).
         The linear logo, Black on Gold.
MOTION:  Arrivals expo.out 0.5 s; type per the brand: Max relaxing for <5 words, line-by-line
         from below the baseline for longer copy; counters power2.out; card flip power3.inOut
         0.6 s; colour flood to Gold power2.inOut 0.4 s. Chip: whole-render moves only
         (pop-in back.out(1.4), one settle bob, 10-degree lean max). Contours pulse +3% scale
         on each kick, then settle. Landed text is dead still.
SHOTS:   see STORYBOARD.md (9 frames, one per beat of the script).
BANNED:  glow, bloom, neon, mesh or purple-blue gradient blobs (Spotify's look; ours is crisp
         contour lines); Spotify's name, logo, green, SpotifyMix, or "Wrapped" as a word;
         a title over a dimmed screenshot; text that drifts after landing; 3D Chip on black;
         secondary colours on Gold; grain, shine or gradient on the logo; any AI-made Chip;
         everything centred (scenes 2, 3, 4 are left-aligned); every scene entering the same way.
QA:      every word inside the reels safe band (y 288-1248, x 120-888, x <= 780 below y 840);
         each read held >= 2 s once settled; frame 0 not empty; Chip only on Gold.
```
