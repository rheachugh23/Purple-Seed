# Review · final cut v1 · 9 Dec 2026

**Check:** `check --json --safe-zone reels` returns ok, with no errors and no warnings. (Two warnings on the first pass were fixed: the first voice clip's silent tail overlapped the second, and the closing line was on screen 1.96 s; it now lands at 7.92 s and holds 2.08 s.)

**Frames looked at** (snapshots, then frames decoded from the render):
- **0.5 s:** the Door 07 tile from the cover; the door is open and plate 1's lights show through it.
- **1.1 s:** the push through the door.
- **1.5 s:** "Fairy lights: tangled" on a White strip over the calm rug; the hands start their shake.
- **2.3 s:** the first box is ticked Gold.
- **3.2 s:** the fridge door is cracking; line 2 has landed. **4.3 s:** the bare shelves, line 2 ticked.
- **5.0 s:** the hand lifting the roll, line 3 landed. **5.7 s:** the empty core held up, all three ticked.
- **6.2 s:** the calm sofa shot, the real My Pots with the Christmas Pot card first. **6.45 s:** the thumb on the card, which shows pressed. **7.3 s:** the Christmas Pot's page.
- **8.1 s:** the open door, empty, with the line on the ledge. **8.8 s:** Chip 67 in his armchair. **9.7 s:** the logo above the door; everything holds.
- **The tap lands on the card:** the plate's frames rectified to the screen show the thumb pad at about 31% of the way down and 84% across, over the card's title. Checked again on the comp at native size.
- **The comp:** no green or olive fringe round the thumb at native size; the screen is warmed to the room (`--tint 1,0.95,0.88`). Held at 1.2× round the phone; the app's smallest type ("Closes in 14 days, 4 hours") is still legible.
- **No faces and no reflections** of a person in the fridge or anywhere else. Hands and forearms only.

**Sound (measured, not heard):**
- **The render** is −12.9 LUFS integrated, peaking at −1.2 dBFS, with no clipping.
- **The voice above the music,** measured per line on the offline stems (`sim_mix.py`): 9.3 dB ("Fairy lights tangled? Check."), 9.3 dB ("Food shop still to do? Check.") and 13.0 dB ("At least the group gift only takes a few clicks."). The effects sit 10–19 dB under the voice.
- **Each "Check." starts as its box ticks** (2.02 and 4.04 s); the pen tick follows as the tick is drawn (2.10 and 4.10 s). The sellotape ticks with no VO (5.45 s).
- **The beats:** the cuts at 1.2, 2.64, 4.54 and 5.96 s land on the music's beats (126 bpm); the percussion stops and a soft boom lands on the calm cut at 5.96 s, ducked under the start of the last line.

**Weakest moment:** on the sellotape cut, line 3 lands (4.62–4.87 s) while the hand is still lifting the roll, so for about a quarter of a second two things move at once. The take lifts the roll late (2.0 s in) and the empty core has to be up before its tick and the cut at 5.96 s, so there's no room to let the hand finish first. If it bothers anyone, land line 3 on the cut itself (4.54 s). The fairy-light shake (plate 1) is also small: the beat reads as "holding a tangle" more than "giving up on it", and the bulb rattle carries it.

**Render:** `../export/advent-door-07-reel_1080x1920.mp4`. 1080×1920, 30 fps, 10.0 s, H.264 + AAC, 9.2 MB.
