# Script: "The flake was a consequence" (v1)

**Status:** v1, 14 Dec 2026, waiting for the go.
**Territory:** founder's story, the science of MFCD (product origin). Right4Paws has no territories on file yet.
**Campaign line:** **More Time For Love** · *Keeping them younger for longer* closes the film on the end card. The logo carries the tagline **Raw Made Right**, which answers his last words, "the goodness of raw".
**Format:** Instagram Reel, 1080×1920, 30 fps. **62.0 s** at natural speed, **59.6 s delivered at 1.04×**. The film is mastered at 60 fps so the retime stays clean. Dhanu's sync sound is the voice (no recorded VO), with burned-in subtitles, a soft music bed and a few SFX.
**Framings** (one locked-off camera; see `source-brief.md`):
- **W:** the wide two-shot as filmed.
- **M:** medium on Dhanu, ~2× crop.
- **C:** close on Dhanu, ~2.7× crop.

**The story in three parts:**
1. **The goal and the problem** (0–17 s): raw's goodness with dry convenience; raw is hard to keep, so MFCD; the beta gives a dry powder.
2. **The failure and the consequence** (17–39 s): at industrial scale nothing dries; they intervene mid-drying; irregular flakes; customers want more.
3. **The fix and the flake** (39–62 s): back to the drawing board; cut the meat at the right moment; a regular shape, the flakes; why it matters.

| Timing | What happens on the screen | VO | On screen text |
|---|---|---|---|
| 0.0–5.4s | **M**: Dhanu at the marble table, mid-gesture (the Reel cover). The title lands top-centre (0–2.6 s), then gives way to the name card (2.8–5.4 s). | Dhanu: "So, when Sameer and I started, we wanted to deliver the goodness of raw with the convenience of dry extruded food." | **The flake was a consequence.** → **Dhanu** · *Co-founder, Right4Paws* |
| 5.4–10.6s | **[Higgsfield 1]** A hand lifts the lid of a frosted chest freezer packed with plain, unlabelled frozen tubs. Cold mist rolls over the rim. | "Raw food is very difficult to store, to transport, and to handle." | |
| 10.6–12.4s | **C**: Dhanu names it. A card slides in beside him. | "So, we developed MFCD." | **MFCD** · *Multi Factor Controlled Dehydration* |
| 12.4–17.1s | **M**, then **C** on "And we were very happy." | "Now, in our beta versions, it came out as dry powder form. And we were very happy." | |
| 17.1–25.3s | **[Higgsfield 2]** An industrial food-drying room: tall stainless-steel drying cabinets in a row, slow push in. At ~6 s a gloved hand swings one cabinet door open; warm air shimmers out. The trays are edge-on, so nothing on them shows. | "So when we turned industrial, even after 36 hours, absolutely no drying at all. We even had to intervene" | **36 hrs** (counts up from 0 on "36 hours") |
| 25.3–27.4s | **C**: Dhanu. | "during the drying process itself." | |
| 27.4–31.1s | **M**: the title beat, then **C** on "irregular-sized flakes". | "As a consequence, we got irregular-sized flakes." | |
| 31.1–34.6s | **W**: the two-shot. The interviewer listens. | "The first year, we actually went to the market with irregular shapes." | |
| 34.6–39.3s | **C**. | "The customers always felt that the product was not sophisticated or advanced enough." | |
| 39.3–42.7s | **[Higgsfield 3]** Top-down on a wooden desk: a hand sketches clean, rounded outlines in pencil on grid paper, next to a crumpled sheet. | "So we went back to drawing board. We broke down that process further," | |
| 42.7–48.6s | **M**: Dhanu's hands mime the cut. A thin bar fills across the frame, labelled MFCD; on "at a particular time" it stops and a cut mark drops in, then it runs on. | "by which we were able to, at a particular time, cut the meat, because it's very fibrous, it doesn't really cut clean." | **MFCD** (bar) · **cut** (marker) |
| 48.6–52.0s | **C**, then **M** on "regularised shape". | "We could make this into a regularised shape," | |
| 52.0–55.0s | **Brand frame** on a Blue `#90D7EC` field, one big white toe (50%) cropping in, logo top-right. The headline lands, then the real flakes in their red bowl (the brand's photo) come down on "the flakes". | "and that is how we actually came up with the flakes." | **Made with the science of MFCD.** |
| 55.0–58.1s | **M**. | "It came out of the challenges that we had to face," | |
| 58.1–62.0s | **End card** on a Pink `#F8B7C9` field, white toes (50%) cropping in from the corners. The line lands in Cherry Red, then the full logo with its tagline top-right on "raw", then the handle. | "during our mission to deliver the goodness of raw." | **More time for love.** · logo (*Raw Made Right*) · @right4pawsofficial |

**Brand layer** (from `../../brand/BRAND.md`):
- **Type:** Degular Display for the title, name card, cards and headlines; Sofia Pro for subtitles and sublines. Venice Blvd isn't licensed to us.
- **Colour:** Cherry Red `#CF1E29`, white and one pastel per frame. On a pastel, text is Cherry Red.
- **Graphics:** the toe pattern (white, 50%) on brand frames only, never over the footage. The logo sits top-right in its clear space.
- **Product:** the flakes appear once, from the brand's own photo, in their bowl. They're never called or shown as kibble, and "dry extruded food" is only ever his word, never a picture.
- **Copy:** "Made with the science of MFCD." is verbatim from right4paws.com. "Multi Factor Controlled Dehydration" is the brand's own name for MFCD.

**Subtitles:** Dhanu's words as burned-in subtitles throughout, 3–5 words at a time: white Sofia Pro Bold on Cherry Red, low-centre over the marble table and inside the Reels safe zone (Reels autoplay muted). Spelling: Sameer, MFCD, irregular-sized, regularised, drawing board. The "On screen text" column holds only the graphics.

**Picture cuts:** the dialogue is cut word by word, so his picture jumps at every splice. Sentence-level splices switch framing (W, M, C) or cut to a plate. The three small pause cuts left inside a shot (at 30.6, 35.4 and 49.2 s) get a 3-frame dissolve (a morph cut), so they don't pop. Each crop is framed on his head, which drifts a little as the gimbal settles (`tools/track_dhanu.py`).

**Sound:** Dhanu's sync sound, de-noised as on the Zeus reel (90 Hz high-pass, RNNoise, a light presence lift; `tools/dialogue/build.sh`), with room tone from the same room under every gap. A soft, curious bed (felt piano and light plucks, ~95 BPM) is ducked under his voice and resolves on the logo. SFX: a soft freezer-lid creak and cold hiss on plate 1, a cabinet-door latch on plate 2, a pencil scratch on plate 3, light ticks on the 36-hour count, and a soft set-down as the bowl lands (never a kibble rattle).

**Higgsfield plates (3).** No product, no packs, no dogs, no faces, no text. Prompts and quotes come with the storyboard.
1. *Frosted freezer* (row 5.4 s): ~5 s used. The problem with raw.
2. *Industrial drying room* (row 17.1 s): one 8 s take, used whole. The push-in carries "turned industrial… 36 hours"; the door opening carries "intervene". The trays are shown edge-on, so no food is visible.
3. *Drawing board* (row 39.3 s): ~3.5 s used.

## Getting under a minute

The cut above keeps every story beat. At natural speed it's 62.0 s. Ways to land under 60 s:
- **1.04× (recommended), 59.6 s:** no words lost, and the speed-up isn't noticeable.
- **1.1×, 56.4 s:** what the Zeus reel used. He's a quick talker, though: the cut already runs ~185 words a minute, and 1.1× takes it past 200. Judge it by ear.
- **Trim, at natural speed:** drop "And we were very happy" (−1.3 s; but without it, the dry powder could read as a failure) and the three "So"/"Now" openers (about −1 s): ~59.7 s.

**Lines that were cut and can come back** (each is a detail inside a beat the film keeps):
- "…even if it is made scientifically…": +1.9 s
- "We had, I think, close to about 300 kilos, 500 kilos to start with": +3.5 s
- "…what went in… would come out pretty much exactly how it went in": +3.0 s
- "So we went back, and every step of our process was redesigned": +2.6 s
- "…because cutting meat is damn difficult": +1.6 s
- "This story is actually quite unique, because…" (before the last line): +2.5 s

**To confirm by ear:** "irregular **sized** flakes" (both models hear "side") and "back to **drawing** board".

**The cut list** (`tools/dialogue/dialogue_edl.json`, made by `tools/dialogue/dialogue_edl.py`; source and film times in seconds at natural speed). Read back by both speech models after the cut: every kept word is present, nothing clipped.

| # | Source in–out | Film in–out | Words |
|---|---|---|---|
| 1 | 0.25–5.66 | 0.00–5.41 | So, when Sameer and I started, we wanted to deliver the goodness of raw with the convenience of dry extruded food. |
| 2 | 7.77–8.56 | 5.65–6.45 | Raw food, |
| 3 | 10.77–15.70 | 6.50–10.59 | is very difficult to store, to transport, and to handle. |
| 4 | 16.89–18.43 | 10.83–12.37 | So, we developed MFCD. |
| 5 | 18.73–20.23 | 12.61–14.11 | Now, in our beta versions, |
| 6 | 22.30–25.33 | 14.17–17.01 | it came out as dry powder form. And we were very happy. |
| 7 | 29.62–31.89 | 17.25–19.52 | So when we turned industrial, |
| 8 | 40.85–42.20 | 19.68–21.04 | even after 36 hours, |
| 9 | 44.42–46.11 | 21.20–22.89 | absolutely no drying at all. |
| 10 | 60.34–65.27 | 23.12–27.29 | We even had to intervene during the drying process itself. |
| 11 | 66.82–71.20 | 27.52–31.02 | As a consequence, we got irregular-sized flakes. |
| 12 | 73.22–76.42 | 31.25–34.45 | The first year, we actually went to the market with irregular shapes. |
| 13 | 78.23–83.00 | 34.70–39.16 | The customers always felt that the product was not sophisticated or advanced enough. |
| 14 | 85.81–87.22 | 39.40–40.80 | So we went back to drawing board. |
| 15 | 94.85–100.15 | 41.05–45.97 | We broke down that process further, by which we were able to, at a particular time, cut the meat, |
| 16 | 102.94–105.39 | 46.02–48.48 | because it's very fibrous, it doesn't really cut clean. |
| 17 | 109.88–111.95 | 48.72–50.52 | We could make this into a |
| 18 | 112.78–114.14 | 50.58–51.93 | regularised shape, |
| 19 | 115.27–118.29 | 51.99–54.84 | and that is how we actually came up with the flakes. |
| 20 | 121.05–127.23 | 55.09–60.73 | It came out of the challenges that we had to face, during our mission to deliver the goodness of raw. |

Pauses inside a line over 0.26 s are cut to 0.13 s; the JSON lists every sub-piece.
