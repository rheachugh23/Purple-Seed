# Review: "Your 2026, gift-wrapped"

Export: `../../export/gift-wrapped-reel_1080x1920.mp4`
H.264, 1080×1920, 30 fps, 33.5 s (1005 frames), AAC 48 kHz stereo, 46 MB. Rendered 7 Dec 2026 with HyperFrames 0.10.18, delivery quality.

## v2: slowed down for reading (7 Dec 2026)

The first cut (29.5 s) moved too fast to finish reading the wordy cards. We let the reel run past the 30 s cap to 33.5 s. That adds exactly two bars at 120 BPM, so every cut still lands on a kick. The extra 4 s all went to the cards with the most copy. The intro, "Sorted." and the end card are unchanged.

**Scene lengths**

| Card | Was | Now |
|---|---|---|
| 2 · Your first Pot | 2.5 s | 3.0 s |
| 3 · Dan's Pot in numbers | 4.0 s | 4.5 s |
| 4 · Your top occasions | 4.0 s | 5.0 s |
| 5 · Quiz (question / answer) | 5.0 s (2.5 / 2.5) | 6.0 s (3.0 / 3.0) |
| 6 · Your top Pot | 4.0 s | 5.0 s |

**Reading time**

"Reading time" runs from the moment the last word on the card has landed until the card swipes away.

| Card | Was | Now |
|---|---|---|
| Your first Pot | 1.7 s | 2.2 s |
| Dan's Pot, all three lines | 2.45 s | 2.95 s |
| Occasions list | 3.0 s | 4.0 s |
| Occasions footer, "12 Pots. That's a lot of cake." | 1.55 s | 2.55 s |
| Quiz question | 1.65 s | 2.15 s, then the pick sits for 0.75 s |
| Quiz answer, "One link. Everyone chipped in." | 1.3 s | 1.95 s |
| Top Pot card | 2.2 s | 3.2 s |

**Music.** The Higgs bed changes chord every bar and repeats every two bars. I repeated one two-bar cycle (18.02–22.02 s of the original) at 22.02 s, with a 10 ms crossfade at the single join. Harmony, groove and the button ending all carry on unchanged; the ending now lands at 33.5 s. The new bed is `assets/music/bed-higgs-33.wav`. It is saved as WAV so the kicks can't drift through MP3 encoder delay. The original is kept as `bed-higgs.mp3`.

One side effect: the music's only fill (a half-beat drop at 15.52 s) used to fall on "Not quite.". It now falls as the quiz question appears. Every SFX, the music dip before "Sorted." and the progress ticks were retimed to the new cuts.

## What was checked, and how

| Check | How | Result |
|---|---|---|
| Render contract, layout, motion, contrast | `hyperframes check` | Clean. One info notice (below). |
| Safe zone (y 288–1248, x 120–888, x ≤ 780 below y 840) | `check` layout pass, plus TikTok and Reels overlays on the review sheets | All words inside. |
| Every beat, every seam | Snapshot sheets at each read, and at ±2 frames around each cut | No blank frames at the cuts. Incoming content is already partly on screen. |
| Phone width | Frames looked at at about 390 px wide | Every read is legible. The smallest is the end-card URL, still readable. |
| Final file | Frames from the exported MP4 (v1 at 10 points; v2 at every new seam and every quiz beat) | Matches the build. The Higgs clip decodes and plays in scene 2. |
| Brand | Against `collection-pot/brand/BRAND.md` and `SPEC.md` | Faro and Inter only. 3D Chip on Gold only, official renders 98, 99 and 116. Capital P in Pot. No exclamation marks. |
| Spotify IP | Searched every scene for text and colours | No Spotify name, logo, green or SpotifyMix. "Wrapped" appears only inside the approved pun "gift-wrapped". |
| Loudness | `hyperframes audio` on the export | −15.8 LUFS integrated, short-term max −14.6, true peak −1.1 dBTP, no clipping. The kicks still sit on the 0.5 s cut grid after the music splice (strong onsets at 0.02 + 0.5n, hats on the off-beats). |

**Measured, not heard.** The sound was checked by meter and waveform only; nobody has listened to it yet. Listen once on a phone speaker and once on earbuds before posting, especially the counter ticks in scene 3 and the low impact under "Sorted.".

## Creative calls made in the build

- **Cuts on the beat.** The Higgs bed runs at 120 BPM with kicks on the 0.5 s grid. Every scene cut and every hero arrival lands on a kick. The contours pulse on the kicks rather than reacting to the live audio. That keeps the render deterministic, and it looks the same.
- **Story swipe.** Each outgoing scene lifts 170 px and fades in 0.12–0.15 s, the way a story card leaves. Each scene enters differently: the Pot drops (1), the card rises (2), lines blur in (3), stacks drop in (4), arcs slide in (5), the pack tears (6), the Gold floods up (7), the logo builds (8).
- **The music dips for half a beat** before "Sorted.", from 26.52 to 26.72 s, down to 30%. The drop plus the low impact do the job of the ding.
- **SFX sit one frame after the picture.** Each effect's peak lands one frame after the action it belongs to, so the sound reads as caused by it.
- **Text holds.** Landed text holds still. Nothing drifts after it lands, apart from the scene 3 wall pan, which moves the screenshot, not the type.

## Weakest shot

**Scene 2, the desk clip (2.5–5.5 s).** The Higgs push-in is slow, so even in the longer 3 s window the clip reads almost as a still. It is the one shot without a Wrapped-style mechanic (no count, no rank, no reveal). If there is budget for one more pass, either:

1. Re-prompt Higgs for a faster push-in or a rack focus onto the candle.
2. Or add a small reveal: the label types on, or the phone screen lights on the beat.

Runner-up: **frame 0.** The headline starts at 25% opacity so the first frame isn't empty, but frame 0 makes a dim cover. Set the Reels/TikTok cover by hand. The 23.8 s frame ("Sorted." with Chip) or the 11.5 s frame (the occasions list) both make a strong cover.

## Kept on purpose

- **`container_overflow` (info) on `#f-stage`.** The Higgs clip is larger than its card so the push-in never shows an edge. The card crops it.
- **The standfirst crosses the Pot for 2–3 frames (about 0.4 s).** The gold standfirst passes over the gold Pot as the Pot falls behind it. It is gone before the Pot lands, and it is invisible at speed.
- **Three reads hold for slightly less than 2 s** (the brand asks for at least 2 s). The intro and "Sorted." are each a single short line and kept their lengths in v2.

  | Read | Held for |
  |---|---|
  | Intro headline | about 1.8 s |
  | Quiz subline "One link. Everyone chipped in." | about 1.95 s (was 1.3 s) |
  | "Sorted." | about 1.85 s |

## Deviations from the script and storyboard

| Script / board | As built | Why |
|---|---|---|
| Foil crinkle on the pack tear | A short whoosh | The bundled SFX library has no foil or paper crinkle, and a synthesised one sounded fake. |
| A warm "ding" on "Sorted." | A soft low impact, plus the half-beat music dip | A synthesised ding sounded cheap against the Higgs bed. |
| A "nope" note on "Not quite." | Dropped | Same reason. The roll-down tick does the job. |
| Card flip, 3D (power3.inOut 0.6 s) | A flat flip (scaleX 1 → 0 → 1) with a pink card back showing the Pot outline | The 3D turn distorted badly mid-flip at this size. |
| Logo: the Pot bounces in and lands in the 'O' | The Pot pops in above its slot, drops into the 'O', flips once and lands. Then the letters reveal right to left. | Bouncing in from off-screen sent the Pot through the line above. The brand beats (bounce, one flip, land, letters) are all still there. |

## Placeholders to swap for the client's real numbers

| Number | Where | Current value |
|---|---|---|
| Messages, GIFs | `compositions/s3-dans-pot.html`, `N1` and `N2` | 23, 9 |
| The quiz roll starting number | `compositions/s5-quiz.html`, `GUESS` | 12 |
| Occasion counts and the total | `compositions/s4-occasions.html` (text) | 4 / 3 / 2 / 2 / 1, "12 Pots." |
| Top Pot stats | `compositions/s6-top-pot.html` (text) | MESSAGES 41, CHIPPED IN 28, HAPPY TEARS YES |

If a count changes, the stack heights in scene 4 change with it: one Pot per count.

## Re-render

From `source/film/`:

```bash
node ../../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs check
```

```bash
node ../../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs render --quality delivery -o ../../export/gift-wrapped-reel_1080x1920.mp4
```

## Media credits

| Media | Source | Cost |
|---|---|---|
| Scene 2 clip | Higgs, Seedance 2.5, 1080p. The HEVC original is `assets/footage/desk-pushin-higgs.mp4`; the H.264 30 fps conform used in the film is `desk-pushin.mp4`. | 64 credits |
| Music bed | Higgs, ElevenLabs Music v2.5 (`assets/music/bed-higgs.mp3`). Extended to 33.5 s by repeating one two-bar cycle (`bed-higgs-33.wav`). | 4.36 credits (the extension cost nothing) |
| SFX | The bundled HyperFrames library (Pixabay licence) | Free |
| 3D Chip | Official renders only | — |
