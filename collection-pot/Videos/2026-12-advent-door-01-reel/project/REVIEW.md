# Review · final cut v1 (with VO) · 9 Dec 2026

**Check:** `check --json --safe-zone reels` returns ok, with no errors. One warning is kept on purpose:
- **`line_unread`** on the sting title (1.1 s on screen). It's the Reel cover's own title, so viewers have just seen it on the cover. The VO says "Door one" over it, and the next line says the same thing and holds 3.6 s. Bonus 1's sting works the same way.

**Frames looked at** (snapshots, then frames decoded from the render):
- **0.2 s:** the closed door matches the cover.
- **0.6 s:** the door is open, and the snowy window plate shows through it.
- **1.0 s:** we push through the door.
- **1.6–4.9 s:** the line reads cleanly over the calm upper half of the plate.
- **5.4 s:** the empty White window.
- **6.1 s:** Chip pops up in it.
- **7.3 s:** mid pull-back; the tile's ground fades with no hard edge.
- **7.8–9.9 s:** the calendar, the line and the logo, all inside the safe zone.
- **The plate moves** (the frame difference between 2.0 s and 4.0 s is 3.7): snow, steam and lights.
- **No faces and no reflections.** Hands and forearms only.

**Sound (measured, not heard):**
- **The render** is −13.3 LUFS integrated, with a true peak of −1.1 dBTP and no clipping.
- **The voice above everything else,** measured per line by projecting the render onto the voice stem:
  - "Door one.": 10.2 dB
  - "Before the office party… is it Friday yet?": 10.8 dB
  - "here's Chip to kick things off.": 10.5 dB
- **The beats:** the music's final chord lands at 9.555 s, after the last word (8.85 s). Cuts and moves land on the music's beats (95.8 bpm).

**Weakest moment:** the pull-back starts about 0.25 s before the VO says "here's Chip". So the line names Chip just as we start moving away from him. He stays visible in Door 01 the whole time, so it reads as Chip taking his place in the calendar. If it bothers anyone, hold the pull-back 0.3 s later (to 7.35 s) and trim 0.15 s off the closing line's hold.

**Render:** `../export/advent-door-01-reel_1080x1920.mp4`. 1080×1920, 30 fps, 10.0 s, H.264 + AAC, 5.1 MB.
