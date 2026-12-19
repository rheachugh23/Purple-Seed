# Script: "The flake was a consequence", a two-part series (v3)

**Status:** v3, approved 15 Dec 2026 ("Scripts work."). Storyboard v1 poses it: `project/part1/STORYBOARD.md`, `project/part2/STORYBOARD.md`.
**Why v3:** v2 told the whole story in one 108 s film, keeping his sentences whole (v1, at 62 s, spliced inside sentences and felt unnatural and incomplete). We're splitting it into two Reels, each under a minute (decision, 14 Dec 2026).
**The split:** the story breaks at its own title line, "…as a consequence, we got irregular-sized flakes, irregular shaped." He stumbles on it, so neither part keeps it any more (client, 16 and 19 Dec 2026): Part 1 ends on the sentence before it, with the title coming back as the cliffhanger, and Part 2 opens on the sentence after it.
**Territory:** founder's story, the science of MFCD (product origin). Right4Paws has no territories on file yet.
**End line:** Part 2 closes on **Raw made right.**, the logo's own tagline, which answers his last words, "the goodness of raw". Part 1 closes on the hook for Part 2. (*More Time For Love* is about longevity and doesn't fit a story about how the food is made; feedback, 14 Dec 2026.)
**Format:** two Instagram Reels, 1080×1920, 30 fps. Dhanu's sync sound is the voice (no recorded VO), with burned-in subtitles, a soft music bed and a few SFX.
**Framings** (one locked-off camera, each crop framed on his head):
- **W:** the wide two-shot as filmed.
- **M:** medium on Dhanu, ~2× crop.
- **C:** close on Dhanu, ~2.7× crop.
- **T:** the medium crop with Dhanu lower and to the right, so the clean wall top-left holds a card (added at the storyboard: the title beats, the 36-hour count and the MFCD bar).

## Part 1: "Why MFCD", 50.9 s (build 5)

From the first idea to the redesign: raw's goodness with dry convenience; raw is hard to keep, so MFCD; the beta gives a powder; at scale nothing dries; they redesign and intervene in the drying; the title promises the consequence, and Part 2 shows it.

**Build 5 (client, 19 Dec 2026):** two fixes.
- **Lip sync.** In two places his lips didn't match his words. From 26.4 to 30.8 s ("we had, I think, close to about 300 kilos…") and from 37.6 to 43.0 s ("So that got us thinking…") the picture ran on past a cut, showing him say the line that was cut ("we actually put all of these products", "Absolutely no dehydration…"). It was a rounding bug in the picture tool (`tools/shots.py`): a shot that starts a fraction of a frame before its sentence ran on from the sentence before. Two shorter slips had the same cause: 0.45 s before the drying-room plate, and 3 s of the old ending, 0.44 s late. The picture now follows the sound frame for frame in both parts. A frame-matching check (each frame of the picture against the take) finds no frame out of sync. In a pause between two kept sentences, the picture now shows a silent stretch of the take, never the start of a cut line.
- **The ending.** Part 1 no longer ends on the stumbled "And then, as a consequence, we got irregular-sized flakes, irregular shaped." It ends on "…during the drying process itself.", and the title comes back on that line. The film is 6.3 s shorter.

| Timing | What happens on the screen | VO | On screen text |
|---|---|---|---|
| 0.0–5.5s | **T**: Dhanu at the marble table (the Reel cover). The title lands top-left with a small "Part 1" pill above it (0–2.7 s), then gives way to the name card (no paw, build 2). | Dhanu: "So, when Sameer and I started, we wanted to deliver the goodness of raw with the convenience of dry extruded food." | **The flake was a consequence.** · *Part 1* → **Dhanu** · *Founder, Right4Paws* |
| 5.5–10.0s | **C** | "But the problem was: raw food, even if it is made scientifically," | |
| 10.0–15.1s | **M** (build 2; the freezer plate came out, feedback 15 Dec 2026) | "is very difficult to store, to transport, and to handle." | |
| 15.1–16.9s | **C**: a card slides in beside him. | "So, we developed MFCD." | **MFCD** · *Multi Factor Controlled Dehydration* |
| 16.9–22.2s | **M** | "Now, in our beta versions, we actually put the product in, and it came out as dry powder form." | |
| 22.2–24.3s | **C** | "And we were very happy." | |
| 24.3–26.4s | **[Higgsfield 2]** An industrial food-drying room: tall stainless-steel drying cabinets in a row, slow push in. Build 2: 2.1 s, then straight back to Dhanu. | "So when we turned industrial," | |
| 26.4–30.8s | **C** | "we had, I think, close to about 300 kilos, 500 kilos to start with, to experiment." | |
| 30.8–35.5s | **T** | "And what went in, even after 36 hours, would come out pretty much exactly how it went in." | **36 hrs** (counts up from 0 on "36 hours") |
| 35.5–37.6s | **C** | "Absolutely no drying at all." | |
| 37.6–43.1s | **W**: the two-shot. | "So that got us thinking. So we went back, and every step of our process was redesigned." | |
| 43.0–45.5s | **C** (build 2; the door shot came out: the cabinet opened onto empty racks) | "We even had to intervene" | |
| 45.5–47.9s | **T**: the title beat. On the cut, the title comes back, top-left (build 5: his last line is "during the drying process itself."). | "during the drying process itself." | **The flake was a consequence.** |
| 47.9–50.9s | **End card** on a Yellow `#FFCD67` field, white toes (50%) cropping in from the corners. The line lands in Cherry Red, then the full logo top-right in its clear space, then the handle. The music hangs on an open chord. | | **Part 2: how the flake got its shape.** · logo · @right4pawsofficial |

**Cut from Part 1** (each a whole sentence or a false start):
- "Even this was good for us at that stage, right?" It says "we were very happy" again.
- "we actually put all of these products." A false start: he restarts with "We had…".
- "Absolutely no dehydration that could really be shelf-stable." It restates "Absolutely no drying at all", and dropping it keeps Part 1 under a minute. With it back, Part 1 runs about 63 s.
- "And then, as a consequence, we got irregular-sized flakes, irregular shaped." He stumbles on it (build 5, client, 19 Dec 2026).
- Pauses: his pauses over 0.55 s are now 0.4 s each. Every other pause is his own.

## Part 2: "The flake", 48.9 s (build 2)

From irregular flakes to the shape customers trusted: they sell irregular shapes, and customers find them unsophisticated; back to the drawing board; cut the meat at the right moment; a regular shape, the flakes; a story born of challenges.

**Build 2 (client, 16 Dec 2026):** Part 2 no longer opens on the recap "As a consequence, we got irregular-sized flakes, irregular shaped.", where he stumbles ("got…" hangs and "sized" sounds like "side"). It opens on his next sentence, which still recaps the irregular flakes. Everything after moves 5.9 s earlier.

| Timing | What happens on the screen | VO | On screen text |
|---|---|---|---|
| 0.0–6.6s | **T**: Dhanu at the marble table (the Reel cover). The title lands top-left with a small "Part 2" pill above it (0–2.7 s), then gives way to the name card (no paw, build 2). | Dhanu: "The first year, we actually went to the market with irregular shapes. But then when we took customer feedback, the customers always felt" | **The flake was a consequence.** · *Part 2* → **Dhanu** · *Founder, Right4Paws* |
| 6.6–12.4s | **C** | "that the product was not sophisticated or advanced enough for them to believe that you can't come up with a shape." | |
| 12.4–16.4s | **[Higgsfield 3]** Top-down on a wooden desk: a hand sketches clean, rounded outlines in pencil on grid paper, next to a crumpled sheet. | "So we went back to drawing board. We broke down that process further," | |
| 16.4–21.2s | **T**: a thin bar fills across the frame, labelled MFCD; on "at a particular time" it stops and a cut mark drops in, then it runs on. | "by which we were able to, at a particular time, cut the meat, because cutting meat is damn difficult." | **MFCD** (bar) · **cut** (marker) |
| 21.2–25.0s | **C** | "The dried meat, especially, because it's very fibrous, it doesn't really cut clean." | |
| 25.0–29.0s | **M** | "So, when we then went back to the stage, and we actually made it in such a way" | |
| 29.0–34.4s | **C** | "that we could make this into a kind of regularised shape and form," | |
| 34.4–37.6s | **Brand frame** on a Blue `#90D7EC` field, one big white toe (50%) cropping in, logo top-right. The headline lands, then the real flakes in their red bowl (the brand's photo) come down on "the flakes". | "and that is how we actually came up with the flakes." | **Made with the science of MFCD.** |
| 37.6–43.6s | **M** | "This story is actually quite unique, because it came out of the challenges that we had to face," | |
| 43.6–48.9s | **End card** on a Pink `#F8B7C9` field, white toes (50%) cropping in from the corners. The line lands in Cherry Red on his word "raw", then the full logo top-right in its clear space, then the handle. | "during our mission to deliver the goodness of raw." | **Raw made right.** · logo · @right4pawsofficial |

**Cut from Part 2:**
- "And then we made some interventions again. And then we actually did the MFCD itself." Filler: the next sentence says what they did.
- Build 2: the recap "As a consequence, we got irregular-sized flakes, irregular shaped." (he stumbles on it; Part 1 cut it too in build 5), and "But" at the start of the next sentence, so Part 2 starts clean on "The first year". The sentence is otherwise whole.
- Pauses: 2 over 0.55 s, each now 0.4 s (0.8 s saved).

## Both parts

**Brand layer** (from `../../brand/BRAND.md`):
- **Type:** Degular Display for the title, name card, cards and headlines; Sofia Pro for subtitles, sublines and the Part pill. Venice Blvd isn't licensed to us.
- **Colour:** Cherry Red `#CF1E29`, white and one pastel per frame. On a pastel, text is Cherry Red. The Part pill is white on Cherry Red.
- **Graphics:** the toe pattern (white, 50%) on brand frames only, never over the footage. The logo sits top-right in its clear space.
- **Product:** the flakes appear once (Part 2), from the brand's own photo, in their bowl. They're never called or shown as kibble, and "dry extruded food" is only ever his word, never a picture.
- **Copy:** "Made with the science of MFCD." is verbatim from right4paws.com. "Multi Factor Controlled Dehydration" is the brand's own name for MFCD.

**Subtitles:** his words as he says them, 3–5 words at a time: white Sofia Pro Bold on Cherry Red, low-centre over the marble table, inside the Reels safe zone. Spelling: Sameer, MFCD, irregular-sized, regularised, drawing board.

**Picture cuts:** framing changes at sentence starts, or at a breath inside a long sentence. Where a long pause is shortened inside a shot, a 3-frame dissolve (a morph cut) hides the jump.

**Sound:** Dhanu's sync sound, de-noised as on the Zeus reel (`tools/dialogue/build.sh`), with room tone from the same room under every gap. The same soft, curious bed in both parts (felt piano and light plucks, ~95 BPM), ducked under his voice. It hangs unresolved on Part 1's end card and resolves on the logo in Part 2. SFX:
- light ticks on the 36-hour count (Part 1);
- a pencil scratch on plate 3 (Part 2);
- a soft set-down as the bowl lands (Part 2; never a kibble rattle).

**Higgsfield plates (build 2: two in the series; Part 1 keeps only the drying-room push, Part 2 the drawing board).** No product, no packs, no dogs, no faces, no text. Prompts and quotes: `higgsfield/PROMPTS.md`.
1. *Frosted freezer*: generated, not used since build 2 of Part 1.
2. *Industrial drying room* (Part 1, 24.3 s): 2.1 s of the push-in. The door opening isn't used since build 2.
3. *Drawing board* (Part 2, 12.4 s): ~4 s used.

**Confirmed by the client (15 Dec 2026):** "irregular **sized** flakes" (both speech models hear "side").

## The cut lists

`tools/dialogue/dialogue_edl_part1.json` and `_part2.json`, made by `tools/dialogue/dialogue_edl.py <part>`. Times are in seconds. Both were read back by Whisper after the cut: every kept word present, nothing clipped.

**Part 1** (build 5, 144 of 355 words):

| # | Source in–out | Film in–out | Words |
|---|---|---|---|
| 1 | 0.25–25.33 | 0.00–23.47 | So, when Sameer and I started… And we were very happy. |
| 2 | 29.62–31.89 | 23.87–26.14 | So when we turned industrial, |
| 3 | 35.08–46.11 | 26.45–37.17 | We had, I think, close to about 300 kilos… Absolutely no drying at all. |
| 4 | 54.30–65.27 | 37.58–47.63 | So that got us thinking… during the drying process itself. |

**Part 2** (build 2, 158 words):

| # | Source in–out | Film in–out | Words |
|---|---|---|---|
| 1 | 73.28–87.22 | 0.00–13.94 | The first year… So we went back to drawing board. |
| 2 | 94.85–127.23 | 14.34–46.35 | We broke down that process further… the goodness of raw. |
