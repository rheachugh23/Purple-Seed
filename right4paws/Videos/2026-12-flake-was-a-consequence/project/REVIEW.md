# Review: "The flake was a consequence" (Right4Paws), build 1

A two-part Reel series, 1080×1920, 30 fps. Script v3 and storyboard v1, approved 15 Dec 2026.

| | Part 1 "Why MFCD" | Part 2 "The flake" |
|---|---|---|
| Length | 57.2 s | 54.7 s |
| Project | `part1/` | `part2/` |
| File | `../export/2026-12-flake-was-a-consequence_part1_1080x1920.mp4` | `../export/2026-12-flake-was-a-consequence_part2_1080x1920.mp4` |
| Ends on | Yellow card: **Part 2: how the flake got its shape.** | Pink card: **Raw made right.** |

## Creative calls

- **Dhanu's own voice carries both films.** It's cut between his sentences, never inside one (`../tools/dialogue/`), with no voiceover. Every point of his story is kept across the two parts. Only whole sentences that restate the one before, and one false start, are dropped (listed in `../SCRIPT.md`).
- **The split falls on the title line.** Part 1 ends on "…as a consequence, we got irregular-sized flakes", with the title coming back on "as a consequence". Part 2 opens on that same line as its hook and recap.
- **One picture track per part** is cut from the locked-off take in four framings (W, M, C and T). It's frame-exact to the dialogue cut (`../tools/picture.py`). Where a shortened pause leaves a jump inside a framing, a 3-frame dissolve softens it. Under the end cards and the brand frame, the shot before keeps running, because those cards flood in over the footage.
- **The subtitles are his words, corrected:** "Sameer", "irregular-sized" (confirmed by the client), "300 kilos, 500 kilos", "regularised". They run 3–6 words at a time in white Sofia Pro Bold on Cherry Red, in one low band over his hands and the table, clear of his face in every framing. A hyphenated word never breaks across lines.
- **Graphics on the footage, each tied to a word:**
  - Part 1: the title and name card; the MFCD card on "we developed MFCD"; the 36-hour count, which locks on 36 as he says it; the title coming back on "as a consequence".
  - Part 2: the title and name card; the MFCD bar, cut on "broke down that process".
- **Brand frames:**
  - Part 1 ends on Yellow: the Part 2 line, then the logo, then the handle.
  - Part 2's flakes appear once, from the brand's own photo in the red bowl, on a Blue frame under "Made with the science of MFCD.". The bowl lands with a set-down sound.
  - Part 2 ends on Pink: "Raw made right." on his last word, "raw", then the logo, then the handle.
- **Three Higgsfield plates:**
  - the freezer (Part 1, "difficult to store, to transport…");
  - the drying room, one take for two shots: the push on "when we turned industrial" and the door on "we had to intervene";
  - the drawing board (Part 2, "back to drawing board").
  None shows food, packs, dogs, faces or text.
- **One music bed** is shared across the series. It sits about 14 dB under his voice and comes up for each end card. Part 1 leaves on an accent mid-phrase; Part 2 lands on the bed's final chord as the logo arrives.

## Measured

- **`check --json --safe-zone reels`:** 0 errors in both parts.
  - `timeline_track_too_dense` on `captions.html` (37 and 40 groups in one captions host), kept on purpose so Studio shows one captions track.
  - Part 2 showed `video_slot_outlasts_source`: its picture track was 14 frames short, because the talk ends 0.47 s before the end card does. It's fixed: `tools/picture.py` now holds the last frame under the card (the card covers the frame by then) and counts every piece's frames.
- **Face check:** didn't run (opencv.js couldn't be downloaded here). Every subtitle and card was checked by eye on the snapshots instead.
- **Subtitles:** the shortest group holds 0.56 s in each part; none has more than six words.
- **Mix** (simulated offline with `sim_mix.py`):
  - Part 1: −16.7 LUFS, sample peak −1.4 dBFS. Part 2: −16.4 LUFS, sample peak −1.5 dBFS.
  - The music bed sits at −26.9 / −27.7 LUFS. Dhanu's voice sits a median 14 dB above it, never less than 7 dB.
  - The effects each peak one frame after their picture: the freezer lid, the mist, the MFCD card, the 36 count locking, the cabinet latch (Part 1); the pencil, the cut mark on the MFCD bar, the bowl landing (Part 2).
- **Rendered files** (`../export/`), each checked with ffprobe, an EBU R128 pass and frames decoded from every act:
  - Part 1: 1080×1920, 30 fps, 57.2 s, H.264 High, about 12.1 Mbps (84 MB), AAC 48 kHz stereo. −16.7 LUFS, LRA 3.1, true peak −1.6 dBTP.
  - Part 2: 1080×1920, 30 fps, 54.7 s, H.264 High, about 11.6 Mbps (77 MB), AAC 48 kHz stereo. −16.4 LUFS, LRA 2.3, true peak −1.6 dBTP.
- **Not checked:** the sound was measured, not heard. Nobody has listened to the music bed, the splices or the effects, or checked lip sync by eye at full speed.

## Notes, ranked

- **P2 · Part 2, 49.5–52.0 s · end card:** the Pink field holds only his subtitles for 2.5 s before "Raw made right." lands on "raw". To tighten it, the card can flood in about 1.5 s later, keeping him on screen for "during our mission to deliver".
- **P2 · Part 1, 45.9–46.7 s · plate 2, the door:** the camera swings with the door as it opens, although the prompt asked for a locked camera. It reads as following the door, then settles on the empty racks.
- **P2 · Part 1, 11.9–12.6 s · plate 1:** a small, unreadable sticker on the inside of the freezer lid shows through the mist.
- **P2 · Part 2, 18.3–22.2 s · plate 3:** the hand drawing is lighter than Dhanu's. Nothing in the film says it's his, but some viewers will read it that way.
- **P2 · Part 2, end card:** "Raw made right." appears twice, as the line and in the logo's own tagline. That's usual when a tagline closes an ad; the paw logo alone would avoid it.
- **P2 · both parts · the wide shot:** the person opposite Dhanu is seen from behind, in partial profile (Part 1 37.6–43.1 s, Part 2 5.5–9.2 s), as in the approved storyboard.

## Weakest shot

Plate 2's door (Part 1, 43.0–47.7 s), on "We even had to intervene during the drying process itself". The fast camera swing and the empty racks are the one moment that can read as AI. Two fixes:

- **Free:** end the plate at 45.8 s, as the hand takes the handle, and cut back to Dhanu (T framing) for "during the drying process itself". The door then never opens on screen.
- **78 credits:** regenerate a 6 s take with the camera locked and the door opening slowly.

## For the client

- **The person opposite Dhanu** shows in the wide shot. Please confirm they're happy to appear.
- **The flakes photo:** the bowl cutout from the brand's website photo is 475 px across and shows at 310 px on the Blue frame, so it holds. A sharper original would let the flakes fill more of the frame.
