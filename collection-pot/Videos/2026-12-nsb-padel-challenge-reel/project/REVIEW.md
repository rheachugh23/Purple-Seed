# Review · final cut v1 · 14 Dec 2026

**Check:** `check --json --safe-zone reels` returns ok, with no errors and no warnings. Two warnings on the first pass were fixed:
- "Then straight to school." was on screen 1.13 s. It now lands 0.3 s after the racket (21.8 s) and holds 1.7 s.
- "LINK IN BIO" was on screen 1.64 s. It now lands at 30.95 s and holds 2.05 s.

**Frames looked at** (snapshots, then frames decoded from the render: `boards/final-contact-sheet.png`):
- **0.8 and 2.2 s:** the hook in White over the dark ceiling of the club. The racket swings through at the right edge at 2.15 s.
- **3.8 s:** the White Pot crop has risen, holding line 2.
- **6.5 and 8.2 s:** the title card. The standfirst lands first, then the event's name; Gold and Black below, no frame all Gold.
- **10.5 and 11.6 s:** the 8:30pm clock in the hanging White crop. The ball drops into frame from under it; the racket meets it.
- **13.7 s:** 1:00am, the trainer skids.
- **15.6 and 17.5 s:** Chip asleep, then each line.
- **19.0 s:** 7:00am, dawn in the empty hall. **21.2 and 22.6 s:** Fri 8:30am, the racket on the blazer, then the line in White over the dark wall.
- **24.2 to 32.75 s:** the facts one at a time, the line, Chip with his megaphone, the logo and the button. Everything holds to the end.
- **No faces and no reflections.**
  - Shot 1 had the edge of a cap and cheek at its right edge for about a second (2.75–3.75 s into the take). It's cropped out.
  - Shot 2 had an out-of-focus player on the far court, with no face visible. A soft blur band makes it a smudge.
  - Shot 3 has two small, out-of-focus figures far back, mostly under the clock crop. No face is legible.

**Sound (measured, not heard):**
- **The render** is −14.8 LUFS integrated, with a −5.0 dBTP true peak and no clipping.
- **The voice above the music,** per line on the offline stems (`sim_mix.py`): 7.2–9.5 dB. The first line is the closest (the music is ducked to 0.19 under it).
- **The hits land on their pictures** (onsets in the render):
  - the hook's racket at 2.145 s
  - the bounce at 10.755 s and the serve at 11.445 s
  - the squeak at 13.65 s
  - the racket drop at 21.45 s
  - the facts' "poks" at 23.595, 24.825 and 26.0 s
  - Chip's pop at 28.88 s
- **The music stops dead at 21.5 s.** "Straight to school" is said over room tone only, then near silence (23.16–23.52 s) before the beat comes back on the end card.

**Weakest moments:**
- **1:00am (13.0–15.0 s):** the trainers carry three tone-on-tone diagonal stripes, close to a well-known sportswear brand's mark. A soft blur was tried and looked like something was being hidden, so it stays and is flagged. A re-roll with "plain trainers, no stripes" is one 52-credit take, or the team's own footage could replace it.
- **The serve (11.45–12.4 s):** the ball sits on the racket face for most of a second before it leaves (the model's physics). The racket also has small made-up lettering on its frame.
- **The hook (0–2.5 s):** the rally sits mostly off frame. The shot reads as "a court at night" with a foot and a racket at the edge, more than as a rally.

**Render:** `../export/nsb-padel-challenge-reel_1080x1920.mp4`. 1080×1920, 30 fps, 33.0 s, H.264 + AAC, 12.2 MB. Cover frame: `../export/nsb-padel-challenge-reel_cover_1080x1920.png` (the title card, 8.5 s).

## Cut 2 · 16 Dec 2026

The client approved cut 1 with one addition: Collection Pot or Chip saying "whatever you're collecting for, we're here for you".

- **The change:** a 4 s beat at 30.0–34.0s. "They play all night. You chip in." changes to "Whatever you're collecting for, we're here for you." while Chip holds his megaphone; the logo and LINK IN BIO follow 4 s later than before.
- **Check:** passes. `dead_stretch` on the new line is a deliberate hold, read with the VO (marked `data-hold`). The other warnings are TikTok and YouTube Shorts safe zones, the same as cut 1; the Reel is for Instagram.
- **Before 30.0s:** audio bit-identical to cut 1; picture PSNR 53 dB against cut 1 (re-encode only).
- **Music splice at 30.0s:** on a beat; the largest sample jump there is 0.012, far under the music's own (0.32), so no click.
- **Loudness:** −14.8 LUFS, −5.0 dBTP, the same as cut 1. The new VO line sits at −14.5 LUFS, with vo-10 (−14.3) and vo-11 (−14.8).
- **Not checked by ear:** nobody has listened to the new line in the mix yet.

**Render:** `../export/nsb-padel-challenge-reel_cut-2_1080x1920.mp4`. 1080×1920, 30 fps, 37.0 s, H.264 + AAC, 10.8 MB. The cover frame is unchanged.

## Cut 3 · 16 Dec 2026

Cut 2 sounded unnatural ("You chip in", then the new line, then "Any amount helps"). Rhea asked to drop the old call to action and end on the new line.

- **The change:** at 27.5s, "Whatever you're collecting for, we're here for you." replaces the facts, with the VO. Chip pops in with his megaphone on "we're here for you" (29.66s). The line leaves, and the logo lands above Chip at 31.0s and holds to 33.0s. No button. The logo sits 90 px lower than in cut 1 so it groups with Chip.
- **Check:** passes; only the TikTok and YouTube Shorts safe-zone warnings remain, the same as cut 1.
- **Before 27.4s:** audio bit-identical to cut 1; picture PSNR 53.7 dB against cut 1 (re-encode only).
- **Loudness:** −15.0 LUFS, −5.0 dBTP.
- **Not checked by ear:** nobody has listened to the new close yet.

**Render:** `../export/nsb-padel-challenge-reel_cut-3_1080x1920.mp4`. 1080×1920, 30 fps, 33.0 s, H.264 + AAC, 10.5 MB. The cover frame is unchanged. Cut 2's file was removed from `export/` (it stays in the git history).
