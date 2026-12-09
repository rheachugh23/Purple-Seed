# Review · final cut v1 · 9 Dec 2026

**Check:** `check --json --safe-zone reels` returns ok, with no errors. One warning is kept on purpose:
- **`line_unread`** on the sting title (1.1 s on screen). It's the Reel cover's own title, so viewers have just seen it on the cover, and the series sting is the same length on Bonus 1 and Door 01.

**Frames looked at** (snapshots at frame-exact times, then frames decoded from the render):
- **0.1 s:** the closed Door 05 tile matches the cover.
- **0.73 s:** the door is open, and the sofa plate shows through it with the Pot page already on the phone.
- **1.5 s:** the empty Pot outline and the PARENTS' SOFA sticker over the calm top of the plate.
- **1.77 s:** the thumb is on ADD TO THIS POT, and the button shows pressed.
- **1.9–2.2 s:** the small Gold Pot pops out of the button and rises to the big Pot.
- **2.5 s:** the big Pot is a third full.
- **3.5–4.5 s (train), 5.5–6.5 s (WFH):** the same beat; the Pot reaches two thirds, then full.
- **6.97 s:** the full Pot glows.
- **7.5 s:** the open door, empty, with the line on the ledge. **8.0 s:** Chip 23 in the Santa hat. **8.6–9.9 s:** the logo above the door; everything holds.
- **The thumbs land on the button** in all three plates (crops of each press at native size). The button sits at 51%, 56% and 60% of the way down each screen, where the thumb pads were measured.
- **No faces and no reflections** of a person in the train or snowy windows. Hands and forearms only.
- **The comp:** no green fringe on the hands. The sofa plate's green bounce on the palm and a sheen on its screen were removed (`--despill-band`, `--neutral-sheen`); the 2× crops are clean.

**Sound (measured, not heard):**
- **The render** is −13.5 LUFS integrated, peaking at −1.0 dBFS, with no clipping.
- **The voice above the music,** measured per line on the offline stems (`sim_mix.py`): 10.2 dB ("…parents' sofa"), 9.3 dB ("…last train home"), 8.9 dB ("nobody gets left off the card.") and 11.3 dB ("Or the gift."). The effects sit 13–17 dB under the voice on the plates.
- **Each line sits in its place:** "sofa" ends at 3.13 s (cut at 3.2), "home" at 5.15 s (cut at 5.2) and "card" at 7.15 s (cut at 7.2). "Or the gift." plays under the end-card line, before Chip.
- **The beats:** the cuts at 1.2, 3.2, 5.2 and 7.2 s land on the music's beats (90 bpm), and its final chord lands at about 9.2 s, after the last word (8.45 s).

**Weakest moment:** on the train and WFH cuts, the thumb starts moving towards the screen about 0.15 s after the cut, while the new place sticker is still landing (3.28 and 5.28 s). So for about 0.2 s two things move at once. The takes put the press this soon after their start, and the press has to land on the beat. If it bothers anyone, bring those two stickers in on the cut itself (3.2 and 5.2 s) so they've landed before the thumb moves.

**Render:** `../export/advent-door-05-reel_1080x1920.mp4`. 1080×1920, 30 fps, 10.0 s, H.264 + AAC, 7.5 MB.
