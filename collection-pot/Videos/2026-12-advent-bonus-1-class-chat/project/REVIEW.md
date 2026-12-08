# Review · Bonus 1 · "The class chat" · v1.1 (first cut)

Checked with `check --json --safe-zone reels` (0 errors) and `snapshot --review` (beat sheet, four seams, phone sheet at 360 px). The composited plate was also checked frame by frame where the hand crosses the phone.

## Beat frames, as a stranger would see them
1. **0.3 s** · A black advent tile with Pot-shaped fairy lights and snow, a closed Gold Pot door with a bow and "BONUS", and "The class chat" on a snowy White ledge.
2. **0.6 s** · The door has swung open; through the Pot-shaped opening we see a dark wooden table.
3. **1.3 s** · From above: a dark kitchen table, fairy lights top left, a mug of tea, a phone with a group chat. A hand in a cream jumper taps the phone; "Year 4 Parents 🎄 · 31" and a blue message pop out above.
4. **3.15 s** · The blue question, with a grey "typing…" bubble (SK) under it. The hand has moved to the mug.
5. **3.9 s** · "Cue tumbleweed." over the question; typing again, then "Seen by 31". Nobody answers.
6. **5.6 s** · A punch-in. The hand taps the phone again; "One Pot link." comes in.
7. **6.4 s** · A link card with the No.1 Teacher art, "Miss Patel's end-of-term gift · app.collectionpot.com", and three grey replies: "In! 💛", "Chipped in + signed ✍️", "Done 🙌". The phone shows the same.
8. **7.8 s** · Back to the advent tile with the door open: Chip waving beside a phone showing the Teacher Pot, inside the White opening. "Everyone chips in. No bank details."
9. **8.75 s** · The same, with the Collection Pot logo above the door.

The frames tell the story with the words covered: a message goes out, nothing comes back, a link goes out, replies flood in, Chip.

## Notes (ranked)
- **P0:** none open.
- **Fixed in this pass:**
  - t=6.1–6.4 s · the hand over the phone · a green-olive fringe on its motion-blurred edges → the comp key is now additive and skin-aware over the screen (`phone_screen_comp.py`) · the hand stays in front.
  - t=3.9 s · "Seen by 31" sat 110 px below the question → moved up under the bubble; typing moved up with it.
  - t=6.4 s · the link card cropped off "NO.1" → the art is framed higher.
  - The phone screen started half empty and the status bar let messages show through → it now opens on earlier chat history with a solid status bar.
  - `screen.html` (the render-only phone root) sat beside `index.html`, so the project had two roots → it's generated on demand by `../tools/gen_phone.py` and deleted after the render.
- **P1 kept:** t=0–0.62 s · "The class chat" reads for about 0.6 s before the push-through (check: under its 1.05 s floor). It's the series door sting, and the same title is on the Reel cover, so it's seen in the grid first. To fix: hold the closed door 0.3 s longer, which pushes everything else 0.3 s later inside the 10 s.
- **P2:** t=3.9 s · "Seen by 31" is 30 px white text over wood; at 360 px it's about 10 px tall. Readable, but small.
- **P2:** every pop-out enters with the same scale-up and overshoot. It's on purpose (one gesture for "a message lands"), but a second take on the link could make the payoff land harder.

## What was measured, and what wasn't
- **Measured:** the music's beat grid (111.8 bpm), each sound effect's peak (every effect is placed to peak one frame after its picture), and the render: 1080×1920, 30 fps, 300 frames, 10.0 s (ffprobe). The render's mix came out at −17.6 LUFS, so the audio was loudness-normalised after rendering (ffmpeg loudnorm, video stream copied): now −14.9 LUFS integrated, −1.2 dBTP. The effects still hit on their frames after it (typing ticks 2.61 s and 3.46 s, link pop 5.63 s, pings from 5.92 s).
- **Looked at:** every beat frame, the four seams, the phone sheet, and close crops of the composite.
- **Not checked by anyone:** the sound was measured, not heard. Listen once on a phone speaker before posting, especially the cricket and the gust in the silence.

## Weakest shot
5.3–5.6 s, the second tap. The plate put the tap 1.5 s late, so the take is cut in two (jump cut covered by a punch-in) and the second half runs at 0.85× speed. It reads as an edit, not a glitch, but the hand then sweeps over the phone (6.1–6.4 s) and briefly hides the replies landing on it. With more time: regenerate only that beat as a short second plate (about half the first plate's 104 credits; quote it first) with the tap at 0.3 s and the hand leaving the phone clear.
