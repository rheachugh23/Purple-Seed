# Review: "His greys" (Right4Paws), build 1

64.7 s, 1080×1920, 30 fps. Script v2 and storyboard v1, approved 14 Dec 2026.

## Creative calls

- **Dhanu's own voice carries the film.** It's cut word by word (`tools/dialogue/`), with no voiceover. Every story point is kept: the proof (Zeus's routine, the rarity of ten) and then the advice.
- **The subtitles are his words, corrected.** They read "greys" not "graze" and "walking" not "working". They run 3–6 words at a time in white Sofia Pro Bold on Cherry Red, with balanced lines and a band that hugs each line.
  - On close-ups, and on the playtime shot, they drop to the low band so they never cover Zeus.
- **Only three graphics sit on the footage, each tied to a word:**
  - the name card, as he first speaks;
  - the Zeus tag, as Zeus runs;
  - the walks card, where 40 is struck on "earlier" and 20 rolls in on "20".
- **Two brand frames, each rising over the footage in its own colour:**
  - **Yellow, "a great diet":** the line, then the real food bowl (from the brand's photo) comes down with a set-down sound, then the Toy & Small pack slides in.
  - **Pink, "More time for love.":** the end card, then the logo, then the handle.
- **One AI plate:** a hand sets the red bowl on the bench. Its set-down is timed to land on "great diet".
- **The music** is a soft acoustic bed, about 11–17 dB under his voice, that comes up for the end card.

## Measured

- **`check --safe-zone reels`:** 0 errors. Two warnings:
  - `timeline_track_too_dense` on `captions.html`: 37 groups in one captions host, kept on purpose so Studio shows one captions track.
  - `line_unread` on the handle: fixed. The handle now holds 2.05 s.
- **Face check:** didn't run (opencv.js couldn't be downloaded here). Every subtitle and card was checked by eye on the snapshots instead.
- **Mix:** simulated offline with `sim_mix.py`.
  - Whole film −15.9 LUFS, sample peak −1.9 dBFS.
  - The voice sits 11.1–17.0 dB above the music in every segment.
- **Rendered file:** `export/2026-12-zeus-senior-dog-reel_1080x1920.mp4`.
  - 1080×1920, 30 fps, 64.7 s, H.264 high, about 9.5 Mbps (77 MB), AAC 48 kHz stereo.
  - −16.0 LUFS, LRA 2.6, sample peak −2.1 dBFS.
  - Dhanu's voice sits 9.6–16.6 dB above the music and effects in every segment (render projected onto the voice stem). The end card sits at about −25 dB, with the music resolving.
  - Frames from every act checked in the file itself.
  - The ~30 Mbps render master (228 MB) is kept locally, not in git (over GitHub's limit).
- **Not checked:** the sound was measured, not heard. Nobody has listened to the music bed, the splices or the effects.

## Notes, ranked

- **P2 · 23.9–24.2 s · plate:** the bowl passes behind the subtitle for about 0.3 s on its way down. It lands clear of it at 24.63 s. Leave it, or start the subtitle 0.3 s later.
- **P2 · 4.39 s · C1 → C2:** a small jump cut in the wide shot, where "This guy is ten years old," meets "and even with ten years". The name card covers it.
- **P2 · 21.5–23.8 s · G:** in the wide walk, Zeus is small in frame and the person walking him isn't Dhanu. It reads as "his walks", but a closer walk shot would be stronger.

## Weakest shot

The Higgsfield plate (23.76–25.91 s): the hand is lighter-skinned than Dhanu's. Viewers who notice will read it as someone else's hand. Two fixes:

- Shoot two seconds of Dhanu setting a red bowl on that bench.
- Regenerate the plate with the hand described to match him: one 4 s take, 52 credits.

## For the client

- **Hi-res food bowl photo and pack render.** The website files are 1200 px, and the bowl is about 470 px across; at 440 px on screen it holds, but sharper originals would help.
- **A shot of Dhanu's own hands setting down Zeus's bowl,** if they can film one (see above).
