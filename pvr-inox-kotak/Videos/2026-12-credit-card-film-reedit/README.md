# PVR INOX Kotak Credit Card: re-edit of the first cut (Dec 2026)

This is a tighter, beat-cut re-edit of the 11.12.2026 first cut (34.16 s, 16:9). It uses the same shots, VO and end card. The new score holds back, stops on "Stop calculating!", and drops into an upbeat groove the moment the card is revealed.

- **Film:** `export/pvr-inox-kotak-reedit_1920x1080.mp4` (1920x1080, 25 fps, 34.16 s)
- **Source:** `source/PVR_x_Kotak_first-cut_11.12.2026.mp4` (960x540; the re-edit is upscaled from it)
- **Project:** `project/` (HyperFrames). Run `npx hyperframes preview` to open it, or `npx hyperframes render` to render it.
- **Rebuild:** `tools/cut_footage.sh` (footage) and `tools/build_audio.sh` (VO separation, score arrangement, effects)
- **Music notes:** `audio/MUSIC.md` (prompt, arrangement map, licence note)

## What changed

1. **Intro callouts.** The glowing card outline was empty for 9 s. Now each line of the VO lands inside it on its word: HEY, YOU! / RECLINER / SEAT 15 / GREEN SHIRT. A ₹ snack-bill counter ticks up on "calculating that snack bill?".
2. **Stop, then drop.** The music cuts out right after "Stop calculating!", and the new score drops on the frame the card appears from under the cloche.
3. **Faster food morphs.** Card, popcorn, samosa, nachos and cola run at 1.5x, so each morph lands on a beat with a gold shimmer sweep and its own sound (pops, ice and fizz).
4. **Offer supers on the VO.** FLAT 20% OFF* on food & beverages, BUY 1 GET 1* on LUX & Insignia tickets, and UNLIMITED FREE MOVIE TICKETS* all year long. Each word appears as it is said.
5. **Clean card hold.** The card hold is slowed (motion-interpolated) to sit under "unlimited free movie tickets all year long".
6. **10-9-8 countdown.** A gold film-leader countdown runs on the VO's "10, 9, 8" with a projector clatter. It zooms through into the original whip.
7. **Payoff.** The score bursts back on the auditorium and confetti and ends on the track's final hits under the end card. The end card itself is untouched.

## The cut

| Timing | What happens on the screen | VO | On screen text |
|---|---|---|---|
| 0:00–0:09.2 | Glowing card outline; light-burst flash; callouts land inside the outline | Hey, you! Yes, you on the recliner, you on seat 15, and you in the green shirt, already calculating that snack bill? | HEY, YOU! · YES, YOU ON THE RECLINER · YOU ON SEAT 15 · AND YOU IN THE GREEN SHIRT · CALCULATING THAT SNACK BILL? ₹0 → ₹1,480 |
| 0:09.2–0:10.8 | Black, gold cloche on the table, starts to lift (music stops) | Stop calculating! | |
| 0:10.8–0:12.8 | Cloche lifts: the card is revealed (music drops) | Save a flat 20% on food and beverages | FLAT 20% OFF* |
| 0:12.8–0:20.7 | Card morphs: popcorn, samosa, nachos, cola, back to card (1.5x, on the beat) | right now with the PVR INOX Kotak Credit Card. Want more? Get Buy One Get One free on LUX and Insignia tickets | FLAT 20% OFF* on food & beverages → BUY 1 GET 1* on LUX & Insignia tickets |
| 0:20.7–0:25.3 | Cloche rises away; clean card hold | and unlimited free movie tickets all year long. | UNLIMITED FREE MOVIE TICKETS* all year long |
| 0:25.3–0:27.8 | Gold film-leader countdown over the blurred lounge; zooms through | 10, 9, 8 | 10 · 9 · 8 |
| 0:27.8–0:30.8 | Whip into the auditorium, card flies over the recliners in confetti (music bursts back) | and a year full of reasons to go to the movies. | |
| 0:30.8–0:34.2 | First cut's end card, untouched | Get your PVR INOX Kotak Credit Card now. | (as in the first cut) |

**Sound:** the first cut's VO, separated from its old music bed with UVR-MDX (no re-record), plus the new ElevenLabs score arranged to the cut and effects placed on their on-screen causes. See `audio/MUSIC.md`.

## For client sign-off

- **Copy:** all supers, callouts and the ₹1,480 figure are new suggestions. The asterisks point to the T&Cs on the end card; check them against the approved offer wording.
- **Resolution:** the source cut is 960x540, so this 1080p export is an upscale. Re-conform from the 1080p/4K masters for delivery.
- **Music and effects licence:** they were made on an ElevenLabs free plan, so treat them as temp until they are licensed (see `audio/MUSIC.md`).
