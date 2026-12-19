# Review: "The flake was a consequence" (Right4Paws): Part 1 build 5, Part 2 build 3

A two-part Reel series, 1080×1920, 30 fps. Script v3 and storyboard v1, approved 15 Dec 2026. The client gave feedback one video at a time on 15 Dec (Part 1 build 2; Part 2 had no notes), then on both on 16 Dec.

## Feedback of 19 Dec 2026: Part 1 build 5 (Part 2 unchanged)

- **"There are 2 places where the lip sync is not there."** Found and fixed: a bug in how the picture track maps film time to the take (`../tools/shots.py`).
  - **The two places:**
    - 26.4–30.8 s: the sound is "we had, I think, close to about 300 kilos…", but the picture showed the cut false start, "we actually put all of these products".
    - 37.6–43.0 s, the wide two-shot: the sound is "So that got us thinking…", but the picture showed the cut "Absolutely no dehydration that could really be shelf-stable".
  - **The cause:** each shot's first frame time is rounded to the frame. When that rounding fell 3–12 ms before the sentence's in-point, the tool read it as the pause before. So the whole shot ran on from the sentence before, through the cut line.
  - **Two smaller slips with the same cause:**
    - 0.45 s before the drying-room plate, which showed "Even this was good…".
    - 3 s of the old ending, which ran 0.44 s late.
  - **The fix:** the picture now takes every frame's source time from one map, with half a frame of slack at each in-point. In a pause between two kept sentences, it shows a silent stretch of the take: the run-on past the last word, or the next sentence's lead-in when he is already speaking in the run-on (before "So when we turned industrial").
  - **Checked by frame matching:** each picture frame was compared with the take, every 0.2 s of footage.
    - Part 1 build 5: no frame out of sync, apart from one frame mid-dissolve.
    - The same check flags both stretches in build 4.
    - Part 2, as delivered (build 3): no frame out of sync, so it isn't re-rendered.
- **"Can we also fix the irregular sized shapes here too?"** Part 1 no longer ends on "And then, as a consequence, we got irregular-sized flakes, irregular shaped." It ends on his sentence before, "We even had to intervene during the drying process itself."
  - The title "The flake was a consequence." comes back on the cut into that line (45.5 s) and holds until the Yellow end card (47.9 s).
  - Part 1 now runs **50.9 s** (was 57.2 s). The words before it, the cards and the plates are unchanged.
  - The music comes in 6.245 s into the bed, so its 49.3 s accent still meets the logo.
  - Both speech models read the new ending back word for word: "…We even had to intervene during the drying process itself."
- **The rule** in the repo's `CLAUDE.md` now covers endings too: a film or part never opens or closes on a stumble.

## Feedback of 18 Dec 2026: Part 1 build 4, Part 2 build 3

- **"Dhanu is founder, not co-founder."** Both name cards now read "Dhanu / Founder, Right4Paws". The card fits its text, so it is a little narrower. Nothing else changed. The title is recorded in `../../../brand/BRAND.md` and the repo's `CLAUDE.md`.

## Feedback of 16 Dec 2026: Part 1 build 3, Part 2 build 2

- **"In both parts, Dhanu's name tag has a paw at the corner. Remove it: it's too far and looks weird."** The paw is gone from the name card in both parts (`compositions/name-card.html`). The card now fits its two lines, "Dhanu" and "Co-founder, Right4Paws" (now "Founder", 18 Dec), with no empty corner where the paw was. Nothing else in Part 1 changed.
- **"In Part 2, Dhanu starts with a mispronunciation of the words 'irregular flakes'. Don't start with that, or find a way to make it sound better."** Part 2 no longer opens on "As a consequence, we got irregular-sized flakes, irregular shaped." There "got…" hangs for 0.9 s and "sized" comes out as "side". Re-splicing those words would stitch a sentence, so it opens on his next sentence instead: "The first year, we actually went to the market with irregular shapes." That line still recaps the irregular flakes. Only its leading "But" is cut, as the old opening's "And then," was.
  - The in-point is set by hand at 73.28 s in the take, after "But" fades and before "the" (`IN_AT` in `../tools/dialogue/dialogue_edl.py`). A speech-recognition read-back starts "the first year…", with no trace of "But".
  - The opening T shot now holds both of his first sentences (0–6.6 s), under the title and then the name card; the W and M shots there went with the recap. Everything after moves 5.875 s earlier, and Part 2 runs **48.9 s** (was 54.7 s).
  - The music bed now starts 9.075 s in (was 3.2 s), so its final chord still lands on the logo (46.5 s).
- **Part 1 still ends on the same line** ("…we got irregular-sized flakes, irregular shaped."), as its cliffhanger with the title's return. The client didn't flag it there. Trimming it would cost Part 1 its title beat.
- **The rules for later videos** are in the repo's `CLAUDE.md`: name cards have no paw; a film never opens on a stumble.

## Build 2 of Part 1: feedback of 15 Dec 2026

- **"The first higgs clip, of the smoke coming out of the boxes, feels very unnatural."** The freezer plate is out. "…is very difficult to store, to transport, and to handle" (10.0–15.1 s) is on Dhanu, in the medium framing, between the two close-ups. Its two effects (the freezer seal, the cold air) went with it.
- **"The higgs clip on 'when we went industrial' can be shorter, and we can switch back to Dhanu faster."** The drying-room push now runs 2.1 s, on "So when we turned industrial," only (24.32–26.45 s, was 6.5 s). The cut back to him lands on the join before "We had, I think…", so that join is hidden too.
- **"The 3rd higgs clip shows the opening of the storage, but it's empty, so it doesn't make sense."** The door shot is out, with its latch sound. The fix can't be a cabinet with food in it, because AI may never show the food. "We even had to intervene" is on a close-up of Dhanu (43.0–45.5 s). On "during the drying process itself" it cuts to the T framing that carries on into the title's return. That cut also hides the join at 45.49 s, where he leans to one side.
- **The rule for later videos** is in the repo's `CLAUDE.md`: plates must look real and make sense with the line; no plate that needs food inside it; no AI smoke, mist or steam; about 2 s per plate, then back to the founder.
- **Unchanged:** the length (57.2 s), every word, the subtitles, the cards, the music. The mix measures the same: −16.7 LUFS, sample peak −1.4 dBFS (simulated).

| | Part 1 "Why MFCD" | Part 2 "The flake" |
|---|---|---|
| Length | 50.9 s | 48.9 s |
| Project | `part1/` | `part2/` |
| File | `../export/2026-12-flake-was-a-consequence_part1_1080x1920.mp4` | `../export/2026-12-flake-was-a-consequence_part2_1080x1920.mp4` |
| Ends on | Yellow card: **Part 2: how the flake got its shape.** | Pink card: **Raw made right.** |

## Creative calls

- **Dhanu's own voice carries both films.** It's cut between his sentences, never inside one (`../tools/dialogue/`), with no voiceover. Every point of his story is kept across the two parts. Only whole sentences that restate the one before, and one false start, are dropped (listed in `../SCRIPT.md`).
- **The split falls on the title line.** Part 1 ends on "…as a consequence, we got irregular-sized flakes", with the title coming back on "as a consequence". Part 2 (build 2) opens on his next sentence, "The first year, we actually went to the market with irregular shapes.", which recaps it.
- **One picture track per part** is cut from the locked-off take in four framings (W, M, C and T). It's frame-exact to the dialogue cut (`../tools/picture.py`). Where a shortened pause leaves a jump inside a framing, a 3-frame dissolve softens it. Under the end cards and the brand frame, the shot before keeps running, because those cards flood in over the footage.
- **The subtitles are his words, corrected:** "Sameer", "irregular-sized" (confirmed by the client), "300 kilos, 500 kilos", "regularised". They run 3–6 words at a time in white Sofia Pro Bold on Cherry Red, in one low band over his hands and the table, clear of his face in every framing. A hyphenated word never breaks across lines.
- **Graphics on the footage, each tied to a word:**
  - Part 1: the title and name card (no paw); the MFCD card on "we developed MFCD"; the 36-hour count, which locks on 36 as he says it; the title coming back on "as a consequence".
  - Part 2: the title and name card (no paw); the MFCD bar, cut on "broke down that process".
- **Brand frames:**
  - Part 1 ends on Yellow: the Part 2 line, then the logo, then the handle.
  - Part 2's flakes appear once, from the brand's own photo in the red bowl, on a Blue frame under "Made with the science of MFCD.". The bowl lands with a set-down sound.
  - Part 2 ends on Pink: "Raw made right." on his last word, "raw", then the logo, then the handle.
- **Two Higgsfield plates** (build 2): the drying-room push (Part 1, "So when we turned industrial", 2.1 s) and the drawing board (Part 2, "back to drawing board"). Neither shows food, packs, dogs, faces or text.
- **One music bed** is shared across the series. It sits about 14 dB under his voice and comes up for each end card. Part 1 leaves on an accent mid-phrase; Part 2 lands on the bed's final chord as the logo arrives.

## Measured

- **`check --json --safe-zone reels`:** 0 errors in both parts.
  - `timeline_track_too_dense` on `captions.html` (37 groups in each part's captions host), kept on purpose so Studio shows one captions track.
  - Part 2 showed `video_slot_outlasts_source`: its picture track was 14 frames short, because the talk ends 0.47 s before the end card does. It's fixed: `tools/picture.py` now holds the last frame under the card (the card covers the frame by then) and counts every piece's frames.
- **Face check:** didn't run (opencv.js couldn't be downloaded here). Every subtitle and card was checked by eye on the snapshots instead.
- **Subtitles:** the shortest group holds 0.56 s in each part; none has more than six words.
- **Mix** (simulated offline with `sim_mix.py`):
  - Part 1: −16.7 LUFS, sample peak −1.4 dBFS. Part 2 (build 2): −16.3 LUFS, sample peak −1.5 dBFS.
  - The music bed sits at −26.9 / −27.7 LUFS. Dhanu's voice sits a median 14 dB above it, never less than 7 dB.
  - The effects each peak one frame after their picture: the MFCD card and the 36 count locking (Part 1); the pencil, the cut mark on the MFCD bar, the bowl landing (Part 2).
- **Rendered files** (`../export/`), each checked with ffprobe, an EBU R128 pass and frames decoded from every act:
  - Part 1, build 5: 1080×1920, 30 fps, 50.9 s (1,528 frames), H.264 High, 83 MB, AAC stereo. −16.6 LUFS, peak −1.6 dBFS. The dialogue sits at 0.0 ms offset in the render (cross-correlated at five points). `tools/sync_check.py` finds every footage frame on its sound's moment of the take, apart from one mid-dissolve frame at 23.5 s. (Earlier builds are in git history.)
  - Part 2, build 3: 1080×1920, 30 fps, 48.9 s (1,466 frames), H.264 High, 67.5 MB, AAC stereo. −16.4 LUFS, peak −1.5 dBFS. Both speech models read its first 14 s back as "The first year we actually went to the market with irregular shapes. But then when we took customer feedback…": nothing before "The", no clipped word. (Earlier builds, including build 1 at 54.7 s, are in git history.)
- **Not checked:** the sound was measured, not heard. Nobody has listened to the music bed, the splices or the effects, or checked lip sync by eye at full speed.

## Notes, ranked

- **P2 · Part 2, 43.6–46.1 s · end card:** the Pink field holds only his subtitles for 2.5 s before "Raw made right." lands on "raw". To tighten it, the card can flood in about 1.5 s later, keeping him on screen for "during our mission to deliver".
- **P2 · Part 2, 12.4–16.4 s · plate 3:** the hand drawing is lighter than Dhanu's. Nothing in the film says it's his, but some viewers will read it that way.
- **P2 · Part 2, end card:** "Raw made right." appears twice, as the line and in the logo's own tagline. That's usual when a tagline closes an ad; the paw logo alone would avoid it.
- **P2 · Part 1 · the wide shot:** the person opposite Dhanu is seen from behind, in partial profile (37.6–43.0 s), as in the approved storyboard. (Part 2's wide shot went with the recap in build 2.)

## Weakest stretch

Part 1, 26.4–54.2 s: with two plates out, it's 28 s of Dhanu at the table, relieved only by the 36-hour count and the title's return. The cuts between framings keep it moving, but it's the most likely place for viewers to scroll on. Two fixes:

- **Free:** one more brand graphic on the footage, on "every step of our process was redesigned" (39.4–41.9 s), in the style of the MFCD card.
- **About 65 credits:** a new plate that makes sense without food, e.g. a gloved hand turning a plain steel dial on a drying cabinet for "We even had to intervene". It would be one 5 s take (13 credits a second, as for the plates so far), with about 2 s used. It would be quoted exactly before anything is generated.

(Build 1's weakest shot, the door, is gone in build 2.)

## For the client

- **The person opposite Dhanu** shows in the wide shot. Please confirm they're happy to appear.
- **The flakes photo:** the bowl cutout from the brand's website photo is 475 px across and shows at 310 px on the Blue frame, so it holds. A sharper original would let the flakes fill more of the frame.
