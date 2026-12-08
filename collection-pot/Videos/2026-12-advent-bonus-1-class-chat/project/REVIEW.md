# Review · Bonus 1 · "The class chat" · v1.2 (second cut, calmer pacing)

Feedback on v1.1: "confusing, I don't know where to concentrate", because the door, the zoom, the snow, the camera and the chat all moved at once in the first seconds. v1.2 is re-timed so one thing moves at a time.

Checked with `check --json --safe-zone reels` (0 errors, 0 warnings), snapshots at every beat, and the frames of the delivered render (`boards/stills/`, with the phone screen inset).

## Beat frames, as a stranger would see them
1. **0.15 s** · A black advent tile with Pot-shaped fairy lights and still snow, a closed Gold Pot door with a bow and "BONUS", and "The class chat" on a snowy White ledge. Nothing moves.
2. **0.6 s** · The door has swung open; the Pot-shaped opening shows the dark wooden table. Then (0.8 s) we push through it.
3. **1.9 s** · From above, a still camera: a kitchen table, fairy lights, a mug, a phone. The hand has just tapped; the blue question pops out above, alone.
4. **3.05 s** · The question holds; one grey "typing…" (SK) under it. The hand has gone to the mug.
5. **4.5 s** · The music has stopped. "Seen by 31" under the question, then "Cue tumbleweed." above it. Nothing else moves.
6. **5.7 s** · A punch-in on the cut. "One Pot link." first, then the hand taps and the link card with the No.1 Teacher art lands.
7. **6.9 s** · The hand rests on the table, clear of the phone. Three grey replies: "In! 💛", "Chipped in + signed ✍️", "Done 🙌". The phone has scrolled to show them.
8. **9.2 s** · The advent tile, door open: "Everyone chips in. No bank details." first, then Chip 106 with the Teacher Pot inside the White window, then the logo above.

With the words covered the frames still tell it: a message goes out, nothing comes back, a link goes out, replies arrive, Chip.

## What changed for clarity
- **One move per beat.** v1.1 had the door, the push, a camera settle and the snow drift overlapping in the first second, then the pill, the question and the camera drift on the table. Now: the door opens (0.3 s) → the push (0.8 s) → the tap (1.5 s) → the question (1.6 s) → typing (2.8 s) → Seen (3.6 s) → the headline (3.95 s). Each lands and holds before the next starts.
- **A still camera.** Scale 1.08 on the table, one punch-in to 1.22 on the cut at 5.1 s. No drift.
- **Cause, then effect.** Each tap comes before its message, and the replies wait until the hand has left the phone.
- **Fewer elements.** No "Year 4 Parents" pill, one "typing…" instead of two, no snow drift, no Chip sway.
- **Read time.** The silence is 0.2 s shorter, so the replies and the closing line each get their full time. The closing line holds 2.2 s and leads the end card.

## Notes (ranked)
- **P0:** none open.
- **P1:** none open. (v1.1's "The class chat" read-time warning is gone: the title now holds through the door opening, 0.8 s, and it's the Reel cover too.)
- **P2:** t=3.6–5.1 s · "Seen by 31" is 30 px white text over wood; at phone size it's small. Readable, but it could go to 34 px.
- **P2:** t=0.6 s · through the open door the table reads as dark wood until the push lands. A slightly lighter first frame of the plate would help, but it would mean grading the plate.

## What was measured, and what wasn't
- **Measured:** the render is 1080×1920, 30 fps, 300 frames, 10.0 s (ffprobe). The mix came out at −17.2 LUFS, so the audio was loudness-normalised after rendering (ffmpeg two-pass loudnorm, video stream copied): now −14.9 LUFS integrated, −1.4 dBTP. The silence after "typing…" sits at −51 dB (3.3–3.9 s). The hits peak on their frames after normalising: the cricket at ~4.1 s, the link pop at 5.38 s, the reply pings from 6.28 s (loudest at 6.44 s), the sparkle at 8.34 s.
- **Looked at:** every beat frame, the phone screen at each beat, and the end card.
- **Not checked by anyone:** the sound was measured, not heard. Listen once on a phone speaker before posting, especially the silence, the cricket and the gust.

## Weakest shot
5.1–5.4 s, the jump cut. The plate put the second tap 1.5 s late, so the take is cut in two: the hand jumps from the mug to the phone, covered by the one punch-in. After the tap (6.3–7.8 s) the plate runs at 0.4× so the hand rests still while the replies land; it reads as a pause, not slow motion. With more time: regenerate only that beat as a short second plate (about half the first plate's 104 credits; quote it first) with the tap at 0.3 s and the hand leaving the phone clear.
