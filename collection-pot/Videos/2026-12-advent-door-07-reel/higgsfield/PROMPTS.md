# Higgsfield prompts · Door 07 · "Peak December panic"

**Status:** planned, waiting for the go on the storyboard. Nothing generated yet. Balance on 9 Dec 2026: 253.03 credits.

Four short plates on Cinema Studio Video 3.0 (`cinematic_studio_3_0`), the model used for Bonus 1, Doors 01 and 05, so the light and grain match across the series. 4 s is the model's shortest take; each plate is on screen for 1.4–2.3 s, so 4 s leaves room to trim round the action.

| Plate | Shot | Settings | Quoted | Film use |
|---|---|---|---|---|
| 1 | Fairy lights, tangled | 9:16 · **720p** · 4 s · drama · no audio | 20 | Film 0.3–2.6 s: through the opening door, then full frame from 1.2 s |
| 2 | The fridge, nearly empty | 9:16 · **720p** · 4 s · drama · no audio | 20 | Film 2.6–4.0 s |
| 3 | Sellotape, gone | 9:16 · **720p** · 4 s · drama · no audio | 20 | Film 4.0–5.4 s |
| 4 | The sofa, calm, green-screen phone | 9:16 · 1080p · 4 s · drama · no audio | 52 | Film 5.4–7.6 s. The thumb's first tap at about plate 1.0 s = film 5.8 s |
| Music | ElevenLabs Music v2.5 | 12 s · instrumental | 1.75 | The whole film |
| **Total** | | | **113.75** | Leaves 139.28 for one re-take if a plate fails review |

**Why 720p for plates 1–3:** they're fast cuts of 1.4 s each under the checklist, and at 20 credits a plate (against 52 at 1080p) the three cost 60 instead of 156. Plate 4 carries the phone screen comp and holds for 2.2 s, so it stays at 1080p. **All four at 1080p: 209.75**, which leaves 43.28, not enough for a re-take of any plate.

Quotes from `estimate_video_cost` on 9 Dec 2026 (the price depends on model, resolution and length, not the prompt): 720p 4 s = 20 (`quote:ISaD4BouJsQEYCY0gLvZwA`), 1080p 4 s = 52 (`quote:MnEjQ0wFujgwQnAMQGEE7g`); music 12 s = 1.75 (`quote:Lc_fGlNC_evALDFUqDJHqg`). Each plate is quoted again with its final prompt before the batch goes in.

**What has to come through in every plate:** one clear action early in the take, then stillness; a calm top third for the checklist (plates 1–3) or nothing (plate 4); hands and forearms only, no face, head or body, and **no reflection of a person** in the fridge or any glass; no text, labels or logos anywhere.

## Plate 1: fairy lights, tangled

> First-person view looking down at a living-room rug on a December evening, in warm lamplight. Both hands, in the sleeves of an oatmeal knitted jumper, hold up a hopelessly tangled ball of warm-white Christmas fairy lights towards the camera, a few bulbs glowing inside the knot and a loose end trailing off to the side. At about one second the hands give the knot one helpless little shake, then hold it still. Softly out of focus on the rug around it: an open box of baubles and a roll of wrapping paper. The upper third of the frame is calm, softly out-of-focus rug and the base of a sofa, with nothing else in it, to leave room for titles. Only the hands and forearms are ever in frame, never a face, head or body. No text, letters, logos or writing anywhere. The camera is still. Realistic skin, five fingers on each hand, shallow depth of field, gentle film grain.

## Plate 2: the fridge, nearly empty

> First-person view standing in front of a home fridge in a kitchen on a December evening. At about half a second, the right hand, in a navy jumper sleeve, swings the fridge door open, and the fridge light falls on almost empty white shelves: one plain unlabelled jar of cranberry sauce, half a lemon and a single Brussels sprout on the middle shelf, and nothing else. The hand stays on the edge of the open door and holds still. The upper third of the frame is the fridge's empty top shelf and plain white back wall, calm and bright, to leave room for titles. Only the hand and forearm are ever in frame, never a face, head or body, and no reflection of a person anywhere. No text, letters, labels, logos or writing anywhere. The camera is still. Realistic skin, five fingers, cool light from inside the fridge, gentle film grain.

## Plate 3: sellotape, gone

> Overhead view looking straight down at a wooden table covered in Christmas wrapping chaos: a half-wrapped present with its paper flapping open, offcuts of red and green wrapping paper, a pair of scissors and a curl of gold ribbon. At about half a second, the right hand, in a rust-coloured jumper sleeve, picks up a roll of sticky tape, turns it towards the camera and holds it up: it is just the bare cardboard core, with no tape left on it at all. Then the hand holds still. The upper third of the frame is plain wooden tabletop with nothing on it, calm, to leave room for titles. Only the hand and forearm are ever in frame, never a face, head or body. No text, letters, logos or writing anywhere, and no words on the wrapping paper. The camera is locked off overhead and still. Realistic skin, five fingers, warm evening light, gentle film grain.

## Plate 4: the sofa, calm

> First-person view on a sofa in a calm, softly lit living room on a December evening, a cream knitted blanket over the knees. A mug of hot chocolate with marshmallows sits on the sofa arm to the right; behind, softly out of focus, a Christmas tree glows with warm-white fairy lights. Both hands, in dark-green knitted sleeves, hold a smartphone upright in the lower half of the frame, centred, screen facing the camera, with a plain bright green screen edge to edge. The fingers wrap round the back and sides of the phone and both thumbs rest at its edges. At about one second the right thumb reaches up and taps once, calmly, near the top right of the screen; at about two seconds it taps once more in the middle of the screen; then it goes back to the edge and the hands hold still. Everything is calm and unhurried. The upper third of the frame is calm, out-of-focus tree lights and room, with nothing else in it. Only the hands and forearms are ever in frame, never a face, head or body, and no reflection of a person anywhere. No text, letters, logos or writing anywhere, and nothing on the green screen. The camera is still; the phone moves only with the gentle natural sway of hands holding it. Realistic skin, five fingers on each hand, natural thumb joints, shallow depth of field, gentle film grain.

The real app goes onto the green screen afterwards (`phone_screen_comp.py --track`, as Door 05), laid out so CREATE A POT sits wherever the thumb actually lands.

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
- **The phone screens:** the real app. For the build, the client's screen recording of creating a Christmas Pot; for the storyboard, the two app screenshots embedded in the website's `Marketing Website/mobile app/both phones.svg`.
- **Sound effects:** the series sting sounds (door creak, bell shimmer, whoosh) from Bonus 1, Doors 01 and 05, plus a pen tick, a bulb rattle, a fridge unseal, phone taps, a pop and a sparkle.

## Generation log
| File | Model | Settings | Job | Credits | Used? |
|---|---|---|---|---|---|
| | | | | | Nothing generated yet |
