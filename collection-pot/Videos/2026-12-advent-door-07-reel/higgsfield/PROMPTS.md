# Higgsfield prompts · Door 07 · "Peak December panic"

**Status:** generated 9 Dec 2026, after the go on script and storyboard v1, all four plates at 1080p (the client's choice). One take each; all four passed review, no re-takes. **Spent 209.75 credits** (253.03 → 43.28).

Four short plates on Cinema Studio Video 3.0 (`cinematic_studio_3_0`), the model used for Bonus 1, Doors 01 and 05, so the light and grain match across the series. 4 s is the model's shortest take; each plate is on screen for 1.4–2.3 s, so 4 s leaves room to trim round the action.

| Plate | Shot | Settings | Quoted | Film use |
|---|---|---|---|---|
| 1 | Fairy lights, tangled | 9:16 · 1080p · 4 s · drama · no audio | 52 | Film 0.3–2.64 s (plate 0.15–2.49 s): through the opening door, then full frame from 1.2 s |
| 2 | The fridge, nearly empty | 9:16 · 1080p · 4 s · drama · no audio | 52 | Film 2.64–4.54 s (plate 0.75–2.65 s) |
| 3 | Sellotape, gone | 9:16 · 1080p · 4 s · drama · no audio | 52 | Film 4.54–5.96 s (plate 2.1–3.52 s) |
| 4 | The sofa, calm, green-screen phone | 9:16 · 1080p · 4 s · drama · no audio | 52 | Film 5.96–7.9 s (plate 0–1.94 s). The thumb taps at plate 0.38–0.58 s = film 6.34–6.54 s |
| Music | ElevenLabs Music v2.5 | 12 s · instrumental | 1.75 | The whole film (from 1.677 s into the file) |
| **Total** | | | **209.75** | Leaves 43.28: not enough for a 1080p re-take (52), so every plate had to work first time, and did |

The storyboard offered plates 1–3 at 720p (113.75 in total) to keep credits for a re-take; the client chose all four at 1080p.

Quotes from `estimate_video_cost` on 9 Dec 2026 (the price depends on model, resolution and length, not the prompt): 720p 4 s = 20, 1080p 4 s = 52; music 12 s = 1.75. Each plate was quoted again with its final prompt and submitted from that quote.

**What has to come through in every plate:** one clear action early in the take, then stillness; a calm top third for the checklist (plates 1–3) or nothing (plate 4); hands and forearms only, no face, head or body, and **no reflection of a person** in the fridge or any glass; no text, labels or logos anywhere.

## Plate 1: fairy lights, tangled

> First-person view looking down at a living-room rug on a December evening, in warm lamplight. Both hands, in the sleeves of an oatmeal knitted jumper, hold up a hopelessly tangled ball of warm-white Christmas fairy lights towards the camera, a few bulbs glowing inside the knot and a loose end trailing off to the side. At about one second the hands give the knot one helpless little shake, then hold it still. Softly out of focus on the rug around it: an open box of baubles and a roll of wrapping paper. The upper third of the frame is calm, softly out-of-focus rug and the base of a sofa, with nothing else in it, to leave room for titles. Only the hands and forearms are ever in frame, never a face, head or body. No text, letters, logos or writing anywhere. The camera is still. Realistic skin, five fingers on each hand, shallow depth of field, gentle film grain.

## Plate 2: the fridge, nearly empty

> First-person view standing in front of a home fridge in a kitchen on a December evening. At about half a second, the right hand, in a navy jumper sleeve, swings the fridge door open, and the fridge light falls on almost empty white shelves: one plain unlabelled jar of cranberry sauce, half a lemon and a single Brussels sprout on the middle shelf, and nothing else. The hand stays on the edge of the open door and holds still. The upper third of the frame is the fridge's empty top shelf and plain white back wall, calm and bright, to leave room for titles. Only the hand and forearm are ever in frame, never a face, head or body, and no reflection of a person anywhere. No text, letters, labels, logos or writing anywhere. The camera is still. Realistic skin, five fingers, cool light from inside the fridge, gentle film grain.

## Plate 3: sellotape, gone

> Overhead view looking straight down at a wooden table covered in Christmas wrapping chaos: a half-wrapped present with its paper flapping open, offcuts of red and green wrapping paper, a pair of scissors and a curl of gold ribbon. At about half a second, the right hand, in a rust-coloured jumper sleeve, picks up a roll of sticky tape, turns it towards the camera and holds it up: it is just the bare cardboard core, with no tape left on it at all. Then the hand holds still. The upper third of the frame is plain wooden tabletop with nothing on it, calm, to leave room for titles. Only the hand and forearm are ever in frame, never a face, head or body. No text, letters, logos or writing anywhere, and no words on the wrapping paper. The camera is locked off overhead and still. Realistic skin, five fingers, warm evening light, gentle film grain.

## Plate 4: the sofa, calm

> First-person view on a sofa in a calm, softly lit living room on a December evening, a cream knitted blanket over the knees. A mug of hot chocolate with marshmallows sits on the sofa arm to the right; behind, softly out of focus, a Christmas tree glows with warm-white fairy lights. Both hands, in dark-green knitted sleeves, hold a smartphone upright in the lower half of the frame, centred, screen facing the camera, with a plain bright green screen edge to edge. The fingers wrap round the back and sides of the phone and both thumbs rest at its edges. At about one second the right thumb reaches up and taps once, calmly, near the top right of the screen; at about two seconds it taps once more in the middle of the screen; then it goes back to the edge and the hands hold still. Everything is calm and unhurried. The upper third of the frame is calm, out-of-focus tree lights and room, with nothing else in it. Only the hands and forearms are ever in frame, never a face, head or body, and no reflection of a person anywhere. No text, letters, logos or writing anywhere, and nothing on the green screen. The camera is still; the phone moves only with the gentle natural sway of hands holding it. Realistic skin, five fingers on each hand, natural thumb joints, shallow depth of field, gentle film grain.

The real app goes onto the green screen afterwards (`phone_screen_comp.py --track`, as Door 05). **What came back:** the thumb taps a third of the way down the screen, on the right (0.38–0.58 s), and again two-thirds down (2.5–2.8 s), not near the top. CREATE A POT is at the very top of the real My Pots screen, so it can't sit under either tap without faking the app's layout. The first tap lands on the first Pot card instead, so in the film the thumb opens the family's Christmas Pot from My Pots (see `../SCRIPT.md`). The second tap falls after the cut.

## Music bed

- **Model:** ElevenLabs Music v2.5 (`elevenlabs_music_v2_5`), instrumental, 12 s
- **Prompt:**
> Festive instrumental for a short, funny social video, in two halves. For the first six seconds: busy, slightly frantic, cosy percussion at about 126 bpm, with sleigh bells, woodblock, brushed snare and pizzicato strings, a little comic and harried. Then it stops dead, and a calm, slow celesta melody comes in over a soft warm pad, unhurried, ending on a warm final chord at about eleven seconds. No vocals.

## Voiceover (not Higgsfield)
ElevenLabs, the same voice as Doors 01 and 05 ("Lynarya", `v7uYkDmNwcM5BMLxmhqF`, eleven_v4), one take of the brief's line, verbatim (about 105 characters), cut at its pauses. Planned prompt:

> [deadpan] Fairy lights tangled? Check. ... Food shop still to do? Check. ... [warmly] At least the group gift only takes a few clicks.

## Not from Higgsfield (by brand rule)
- **Chip:** official 3D render 67, "Christmas chilling with hot cocoa and snowflakes" (`brand/mascot-3d/renders/67 - Christmas chilling with hot cocoa and snowflakes.png`), as on the approved Door 07 inside tile. Its Santa hat is part of the render.
- **Logo:** `brand/logos/collection-pot-logo-linear-white.svg` (end card).
- **The Pot shape** (door, window, lights, snow, the tick boxes): `potYellow.svg`, recoloured or as an outline, never redrawn.
- **The phone screens:** the real app: the two app screenshots embedded in the website's `Marketing Website/mobile app/both phones.svg` (no screen recording, the client's choice: "use what we have"), cut into slices and restacked for the plate phone's taller screen by `../tools/app-screen.html`.
- **Sound effects:** the series sting sounds (door creak, bell shimmer, whoosh) from Bonus 1, Doors 01 and 05, plus a pen tick, a bulb rattle, a fridge unseal, phone taps, a pop and a sparkle.

## Generation log
| File | Model | Settings | Job | Credits | Used? |
|---|---|---|---|---|---|
| `plate-1-take-a.mp4` | cinematic_studio_3_0 | 9:16 · 1080p · 4 s · 24 fps | `7741890b-336e-415d-8071-b30e1826e357` | 52 | Yes, as generated (`project/assets/plates/plate-1.mp4`) |
| `plate-2-take-a.mp4` | cinematic_studio_3_0 | 9:16 · 1080p · 4 s · 24 fps | `256ccf8e-794a-4ad1-8c67-87fd22b76cd7` | 52 | Yes, as generated (`plate-2.mp4`) |
| `plate-3-take-a.mp4` | cinematic_studio_3_0 | 9:16 · 1080p · 4 s · 24 fps | `ec723a30-6d6e-4af1-a385-2ab02314f53f` | 52 | Yes, as generated (`plate-3.mp4`) |
| `plate-4-take-a.mp4` | cinematic_studio_3_0 | 9:16 · 1080p · 4 s · 24 fps | `cd600f5e-acb0-442e-8366-b73459bcfd10` | 52 | Yes, with the app keyed on (`plate-4.mp4`, built by `../tools/build_plates.sh`) |
| `music-take-a.mp3` | elevenlabs_music_v2_5 | 12 s · instrumental | `a7ae224a-619c-4a58-ae54-e91e2713c215` | 1.75 | Yes, +7 dB through a limiter (`project/assets/audio/music-bed.mp3`) |

Plate 3 was submitted a minute after the others: the first batch hit the account's limit of three jobs at once, and nothing was charged for the refused job.

## Review (9 Dec 2026, every frame at 8 fps)
- **Faces and reflections:** none in any plate. Hands and forearms only, in four different sleeves (oatmeal, navy, rust, dark green). The fridge's back wall and shelves reflect nothing.
- **Plate 1:** both hands hold the glowing knot; the shake comes at 1.37–1.9 s (asked for at about 1 s). Trimmed to start 0.15 s in, so the first line lands, then the hands shake, then the box ticks on "Check.". The knot fills the middle third; the checklist sits on calm rug above it.
- **Plate 2:** the hand reaches the handle at 0.4 s, the door cracks at 1.1 s and swings fully open by 2.1 s, on bare shelves: a jar, half a lemon and a sprout. Trimmed to start 0.75 s in, so the shelves are fully revealed just before "Check.". The jar has no label.
- **Plate 3:** the hand reaches for the tape at 1.0 s, lifts it at 2.0 s and holds up the bare cardboard core from 2.9 s: the clearest "gone" in the film. Trimmed to start 2.1 s in, so the empty core is up 0.15 s before its tick. Plain wooden tabletop in the top third.
- **Plate 4:** a calm, still frame: tree lights above, hot chocolate to the right, the phone held in both hands (the phone moves at most 15 px over the take, so the tracking is easy). The green screen keys cleanly round the thumb; no green or olive edge at native size. In the film the plate is held at 1.2× round the phone (a fixed crop for the whole shot, not a move) so the app reads at Reel size.
- **Weakest shot:** plate 1. The shake is small, so the beat reads more as "holding a tangle" than "giving up on it"; the bulb rattle and the VO carry it.
