# Music and effects

## Score

The score was generated with ElevenLabs Music (`eleven_music_v2_5`), instrumental, 35 s, 4 takes from one prompt. **Take C** was used: 120.2 BPM, with a near-silent 1 s stop just before its drop.

> Upbeat electro-funk pop instrumental at 120 BPM in a bright major key, crisp modern production, no vocals. The first 11 seconds are sparse and suspenseful: ticking muted plucks, light clock-like hi-hat ticks and a soft pulsing synth bass, building tension with a short riser into a big hit at 11 seconds. Then it bursts into a high-energy, exciting, celebratory groove: punchy drums, handclaps, slap bass, bright brass stabs and shimmering synths, driving and festive all the way, with a snare-roll build around 25 seconds, a triumphant peak at 28 seconds, and a clean final brass hit at 34 seconds.

### How take C is cut to the film (`tools/arrange_music.py`)

Film time is F; track time is T. The beat grid is T = 15.013 + 0.4998k. The drop (T 15.013) is placed on the card reveal (F 10.80), so the track runs 4.213 s ahead of the film.

| Film (s) | Track (s) | What it does |
|---|---|---|
| 0.00–9.69 | 4.21–13.90, +9 dB | Sparse ticking build under the "Hey, you!" callouts |
| 9.69–10.80 | 13.90–15.01 | The track's own stop lands right after "Stop calculating!" |
| 10.80–25.30 | 15.01–29.51 | **Drop on the card reveal**: full groove under the food morphs and the offers |
| 25.30–27.62 | groove under a 380 Hz low-pass, fading out | Muffled breakdown under the 10-9-8 countdown, leaving room for the projector |
| 28.00–32.00 | 19.01–23.01 | Groove bursts back on the auditorium and confetti |
| 32.00–34.16 | 31.01–33.17 | The track's ending bar (hits at 32.0, 32.5 and 33.0) and its ringing tail under the end card |

It is written at mix level (−12.8 dB): the groove sits at about −25 LUFS under the VO at about −17.5 LUFS.

## Effects

These are ElevenLabs Sound Effects (`eleven_text_to_sound_v2`), one take each. Each is placed on its on-screen cause in `project/index.html`.

| File | Prompt (short) | Placed at (F) |
|---|---|---|
| light-burst | Cinematic light burst: soft boom, sparkling shimmer tail | 0.45 (the flash) |
| calculator | Fast tapping on plastic calculator keys | 7.20 (bill counter) |
| cloche-lift | Brass cloche lifted: metallic ring, steam whoosh | 9.85 (cloche lift) |
| gold-sweep, -up, -down | Golden shimmer swoosh (up/down are the same, pitch-shifted) | 13.08, 14.74, 16.54, 18.14, 19.96 (each morph) |
| popcorn | Popcorn kernels popping | 13.80 |
| ice-fizz | Ice into cola, fizz | 18.95 |
| whoosh-up | Airy whoosh rising away | 20.75 (cloche leaves) |
| projector | 35 mm projector running | 25.32 (countdown) |
| riser | Reverse cymbal swell | 26.86 (peaks on the whip at 27.76) |
| confetti | Party popper + confetti | 27.45 (auditorium) |
| whoosh-through | Whoosh passing camera | 30.22 (fly-through) |

## Mix (measured on the export, not listened to)

| | |
|---|---|
| Whole film | −16.1 LUFS integrated, true peak −1.6 dBTP (the first cut was −17.2 LUFS) |
| VO above everything else | +9 LU on the intro callouts, +6 LU under the offers, +5 LU on the countdown, +6 LU on the auditorium payoff, +7 LU on the end card |

The effect files are very hot (−6 to −17 LUFS raw), so their volumes in `project/index.html` are low (mostly 0.18–0.55) on purpose. VO and music both play at 1.1.

## Licence

These were generated on an ElevenLabs **free** plan. Free-plan output is generally not cleared for commercial use. Before this goes on air, regenerate or re-licence the score and effects on a paid ElevenLabs plan, or swap in licensed library music. The arrangement map above works for any replacement track with a hard drop.
