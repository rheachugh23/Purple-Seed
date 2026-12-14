# Review: "His greys" (Right4Paws), build 2

64.7 s, 1080×1920, 30 fps. Script v2 and storyboard v1, approved 14 Dec 2026.

## Build 2: feedback of 14 Dec 2026

**"I can hear background disturbance in the audio. Clean it without losing clarity."**
- Dhanu's voice now runs through a 90 Hz high-pass (rumble) and RNNoise (hiss, rustle, birds, distant voices), with a 1.5 dB lift at 4.5 kHz so his consonants stay crisp. All of it runs locally (`tools/dialogue/build.sh`).
- The noise between his words drops by ~19 dB (−29 → −48 dB). The speech bands move by under 0.5 dB.
- A speech-recognition pass hears exactly the same words before and after the clean-up.
- The voice still sits 9.5–16.3 dB above the music in every segment.

**"Try 1.1× or 1.2× without it feeling rushed."** Every version keeps every story beat.

| | 1.0× | 1.1× | 1.2× |
|---|---|---|---|
| Length | 64.7 s | 58.8 s | 53.9 s |
| Dhanu's pace | 157 wpm | 173 wpm | 189 wpm |
| Speech-recognition slips, voice alone | 2 | 2 | 6 |
| Lip sync (median drift) | — | 0 ms | 0 ms |
| Loudness, true peak | −16.1 LUFS, −2.3 dBTP | −16.1 LUFS, −1.8 dBTP | −16.1 LUFS, −1.8 dBTP |
| Diet frame / end card on screen | 2.5 s / 3.0 s | 2.3 s / 2.7 s | 2.1 s / 2.5 s |
| Shortest subtitle | 0.66 s | 0.60 s | 0.55 s |

- **How:** the film was rendered at 60 fps and retimed to 30 fps, taking the nearest frame. No blended frames, and no new repeats: the single repeats at 23.9–25.7 s (the 24 fps AI plate) and at 54.2 s are in the normal-speed file too.
- **The voice** is stretched with ffmpeg `atempo` and the music and effects with Rubber Band, each back at its original level (`tools/speed_audio.py`). The pitch doesn't change. Rubber Band on the voice was dropped: it lost 1.3–2.9 dB and smeared syllables a little.
- **Recommendation: 1.1×. Chosen, 14 Dec 2026: it's the final file.** It reads as brisk but natural, and his clarity is unchanged. At 1.2× he's at the quick end of natural speech, the recognition slips triple, and the diet frame gets 2.1 s.
- **Not checked:** nobody has listened. Judge the pace by ear.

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

## Measured (build 1, normal speed)

- **`check --safe-zone reels`:** 0 errors. Two warnings:
  - `timeline_track_too_dense` on `captions.html`: 37 groups in one captions host, kept on purpose so Studio shows one captions track.
  - `line_unread` on the handle: fixed. The handle now holds 2.05 s.
- **Face check:** didn't run (opencv.js couldn't be downloaded here). Every subtitle and card was checked by eye on the snapshots instead.
- **Mix:** simulated offline with `sim_mix.py`.
  - Whole film −15.9 LUFS, sample peak −1.9 dBFS.
  - The voice sits 11.1–17.0 dB above the music in every segment.
- **Rendered file:** `export/2026-12-zeus-senior-dog-reel_1080x1920.mp4` (build 1; replaced by the 1.1× final).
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
