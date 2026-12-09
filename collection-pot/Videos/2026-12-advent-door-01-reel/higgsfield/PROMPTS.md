# Higgsfield prompts · Door 01 · "December has entered the chat"

**Status:** generated after the go on storyboard v1 (9 Dec 2026). One take of each, both used. 66.75 credits, as quoted: the balance went from 477.53 to 410.78.

## Plate 1: the window at dusk, hands round a hot chocolate

- **Model:** Cinema Studio Video 3.0 (`cinematic_studio_3_0`), the same model as Bonus 1, so the knitted sleeves and the warm light carry over across the series
- **Settings:** 9:16 · 1080p · 5 s · genre drama · no audio
- **Quoted:** 65 credits (`quote:ZdTN86Kf7d9jquM6oPBV0w`)
- **Film use:** plate time = film time − 0.3 s. It shows through the opening door from 0.3 s, then fills the frame from 1.2 to 5.18 s, so the film uses plate 0–4.88 s of 5.04 s. (The final cut holds it longer than the storyboard to carry the VO.)
- **What has to come through:** snow falling outside the whole time; steam on the mug; the hands almost still. The top half stays calm (blue glass and snow) for the line. No face, and no reflection of a person in the glass.
- **Storyboard stand-in (before the go):** `../project/assets/plates/plate-1-sketch.png`, drawn by `../tools/sketch_plate.py`.
- **Take A, checked:** snow falls the whole time, steam rises, the fairy lights glow, and the top half is calm for the line. The hands are sweater-paws round the mug: thumbs and fingertips are clean, there are no faces and no reflections. 24 fps, 1080×1920, with a very slight drift, no visible camera move.

**Prompt:**
> Locked-off shot from inside a cosy living room at dusk in early December, looking straight at a large window with a deep white wooden sill. Outside, the sky is a deep winter blue and big, soft snowflakes fall slowly and steadily past the glass; snowy rooftops and bare trees sit far away, soft and out of focus. A string of small warm-white fairy lights runs along the top of the window frame, glowing gently. On the sill in the lower third of the frame stands a plain white mug of hot chocolate topped with marshmallows, with soft steam rising. Two hands in the sleeves of a cosy cream knitted jumper are cupped around the mug, warming up; they stay almost still, the thumbs shifting slightly once or twice. Warm lamplight from the left inside the room against the cool blue outside. The upper half of the frame is calm window glass, blue sky and falling snow with nothing else in it, to leave room for titles. Only the two hands and forearms are ever in frame, never a face, head or body, and no reflection of a person in the glass. No text, letters, logos or writing anywhere. The camera is completely still. Realistic skin, five fingers on each hand, natural colour, shallow depth of field, gentle film grain.

## Music bed

- **Model:** ElevenLabs Music v2.5 (`elevenlabs_music_v2_5`), instrumental, 12 s
- **Quoted:** 1.75 credits (`quote:TwE-ZaA_kMGDcWdXmQwfBw`)
- **Prompt:**
> Warm, lightly jazzy festive instrumental for a short, cosy social video: brushed drums, warm upright bass, celesta and soft sleigh bells, about 96 bpm, gentle and smiling, no vocals. A clear downbeat at the start and a neat final chord at the end.

**Quoted total: 66.75 credits**, one take of each, submitted together after the go. The music is 12.04 s at 95.8 bpm, −15.4 LUFS, and its final chord falls at 10.055 s in the file. The film starts it 0.5 s in, so the chord lands at 9.555 s.

## Voiceover (not Higgsfield)
It's made on ElevenLabs, as the person asked ("choose an apt VO from ElevenLabs"). The voice, prompt, cost and cut points are in `../project/assets/audio/vo/VO.md`; the takes as delivered are in `../elevenlabs/`.

## Not from Higgsfield (by brand rule)
- **Chip:** official 3D render 139 (`brand/mascot-3d/renders/139 - Wink left.png`), with the Santa-hat layer lifted from render 108 (`santa-hat-from-108.png`, from the teacher Reel)
- **Logo:** `brand/logos/collection-pot-logo-linear-white.svg`
- **The Pot shape** (doors, window, lights, snow): `potYellow.svg`, recoloured
- **Sound effects:** the Bonus 1 sting sounds (door creak, bell shimmer, whoosh, sparkle), reused so the series sting sounds the same. Credits are in Bonus 1's `project/assets/sfx/CREDITS.md`.

## Generation log
| File | Model | Settings | Job | Credits | Used? |
|---|---|---|---|---|---|
| `plate-1-window-take-a.mp4` | cinematic_studio_3_0 | 9:16 · 1080p · 5 s · drama · no audio | `82e8eb55-e1f6-455f-a117-1b3744949f73` | 65 | Yes, as `project/assets/plates/plate-1-window.mp4` (audio stripped) |
| `music-take-a.mp3` | elevenlabs_music_v2_5 | 12 s · instrumental | `97765512-0712-41f1-9669-8d58d2c6a8c8` | 1.75 | Yes, as `project/assets/audio/music-bed.mp3` |
