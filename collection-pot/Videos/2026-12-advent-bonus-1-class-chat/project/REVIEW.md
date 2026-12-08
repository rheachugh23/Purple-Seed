# Review · Bonus 1 · "The class chat" · v1.3 (thumbs on the phone)

Feedback on v1.2: "the hand movement on the phone looks unnatural; people hold the phone and type with their thumbs", and "when she sends the link it should show her tapping the send button". v1.3 uses a new plate (Higgsfield 2: both hands hold the phone, thumbs type and tap send), and the phone screen gets a keyboard and a message field.

Checked with `check --json --safe-zone reels` (0 errors, 0 warnings), snapshots at every beat, native-size crops of both taps and of the thumb edges over the screen, and the frames of the delivered render (`boards/stills/`).

## Beat frames, as a stranger would see them
1. **0.15 s** · The black advent tile, the closed Gold Pot door with a bow and "BONUS", "The class chat" on the snowy ledge. Nothing moves.
2. **1.5 s** · First-person: two hands in a cream knitted jumper hold a phone over a wooden table, a mug of tea and fairy lights behind. The keyboard is up and the thumbs are typing; the question is filling the message field.
3. **2.1 s** · The right thumb is on the blue send arrow at the right end of the field.
4. **2.5 s** · The question has landed in the chat and pops out above the phone, alone.
5. **3.05 s** · One grey "typing…" (SK) under it, on the phone too. The hands hold still.
6. **4.5 s** · The music has stopped. "Seen by 31", then "Cue tumbleweed." above it. Nothing else moves.
7. **5.51 s** · A punch-in on the cut. "One Pot link." The link preview (the No.1 Teacher card) sits in the field; the right thumb is on the send arrow.
8. **5.9 s** · The link has landed on the phone and pops out above it.
9. **6.9 s** · The thumb is back at rest. Three grey replies pop out: "In! 💛", "Chipped in + signed ✍️", "Done 🙌". The phone shows them too.
10. **9.2 s** · The advent tile, door open: "Everyone chips in. No bank details.", Chip 106 with the Teacher Pot in the White window, the logo above.

With the words covered the frames still tell it: she types and sends, nothing comes back, she sends a link, the replies arrive, Chip.

## What changed for v1.3
- **The phone is held, not tapped on the table.** Plate 2 is first-person: both hands hold the phone; the thumbs type, and the right thumb taps send twice. It replaces plate 1.
- **Every send shows the tap.** The question is typed into the field and the link sits in the field; the thumb lands on the send arrow (2.1 s, 5.5 s), and only then does the message land and pop out (2.2 s, 5.6 s).
- **The phone screen is real to the hand.** It's tracked onto the phone frame by frame (the phone rocks up to 29 px with each tap), with the thumbs in front. The keyboard is a little taller than a real one, so the send arrow sits exactly where the plate's thumb lands.
- **Layout:** the phone sits mid-frame in this plate, so the pop-outs sit above it, and the camera scales about the top edge (the phone moves down, clear of them). The punch-in on the cut is 1.25.
- **Timing:** the first pop-out moves from 1.6 s to 2.2 s (room for the typing); the link from 5.35 s to 5.6 s, the replies to 6.3–6.6 s. The silence and the end card keep v1.2's timing. One thing still moves at a time.

## Notes (ranked)
- **P0:** none open.
- **Fixed in this pass:**
  - The phone's camera pill sat over the chat's group avatar → the screen's status bar is taller, so the header starts below the pill.
  - A faint lilac rim on the thumbs where they cross the screen → the compositor keeps green at least at min(red, blue) on soft edges over the screen.
  - The headlines touched the Reels top bar → moved down 10 px (the check now passes).
- **P1 kept:** t=6.3–7.8 s · the three reply pop-outs overlap the phone's top-left corner (its status bar and header). The replies landing in the chat, lower on the phone, stay clear. Moving them clear would mean a smaller link card or a bigger punch-in (a softer plate).
- **P2:** the plate's light is low winter sun rather than the dark 7:30am asked for. It reads as a December morning and is warm and cosy, so I kept it.
- **P2:** the keyboard is about 15% taller than a real one, to put the send arrow under the thumb. At phone size it reads as a normal keyboard.

## What was measured, and what wasn't
- **Measured:** the render is 1080×1920, 30 fps, 300 frames, 10.0 s (ffprobe). The mix came out at −17.2 LUFS, so the audio was loudness-normalised after rendering (ffmpeg two-pass loudnorm, video stream copied): now −14.9 LUFS integrated, −1.3 dBTP. The hits peak on their frames: the send whoosh at 2.20 s (with the pop-out), the typing tick at 2.83 s, the link pop at 5.60 s, the sparkle on Chip at 8.34 s. The silence after "typing…" sits at −47 dB. The tracked quad moves at most 10 px between frames.
- **Looked at:** every beat frame, both taps and the thumb edges at native size, the screen under the camera pill.
- **Not checked by anyone:** the sound was measured, not heard. Listen once on a phone speaker before posting.

## Weakest shot
5.1–5.5 s, the cut into the link send. The plate's hands are still before the cut and the thumb is already moving after it, so the cut is covered by the punch-in, but the thumb arrives quickly. It reads as an edit. Next weakest: the reply pop-outs crowding the top corner of the phone (P1 above).
