# Higgsfield prompts · Bonus 1 · "The class chat"

**v1.3 (waiting for the go):** plate 2 below replaces plate 1, after the feedback that a finger tapping a phone on the table looks unnatural.

v1.2 used one live-action plate, for 1.0–7.5 s of the film. The sting looks through the open door into it from 0.3 s. Generated after the storyboard go (Dec 2026), one take each, nothing regenerated.

## Plate 2 (planned, not generated): hands hold the phone, thumbs type and tap send

- **Model:** Cinema Studio Video 3.0 (`cinematic_studio_3_0`), the same as plate 1, so the look and the knitted sleeves carry over
- **Settings:** 9:16 · 1080p · 8 s · genre drama · no audio
- **Quoted:** 104 credits (`estimate_video_cost`, Dec 2026). One take.
- **Film use:** plate time ≈ film time − 0.3 s, re-cut to the beats: thumbs type at film 1.25 s, the first tap on send at 1.9 s, the hands still through the silence, the second tap on send at 5.35 s (after a cut at 5.1 s). The first frame holds behind the door.
- **Compositing:** the phone moves a little in the hands, so the screen quad is tracked frame by frame (an extension of `phone_screen_comp.py`), and the thumbs are keyed in front of the screen.
- **Storyboard stand-in:** `../project/assets/plates/plate-2-sketch.mp4`, drawn by `../tools/sketch_plate.py`.

**Prompt:**
> First-person view looking down at a smartphone held upright in both hands, above a wooden kitchen table on a dark December school morning, about 7:30am. Warm, cosy, low light from a lamp above left; out of focus on the table beyond, a string of small warm-white fairy lights glows softly and a white mug of tea gives off gentle steam. The phone is held in the lower half of the frame, centred, screen facing the camera, with a plain bright green screen edge to edge. The hands are in the sleeves of a cosy cream knitted jumper; the fingers wrap around the back and sides of the phone and both thumbs rest on the lower part of the screen. At about half a second, both thumbs type quickly and naturally on the lower part of the screen for about one second, then the right thumb lifts and taps once, firmly, near the right edge of the screen just above where it was typing, as if pressing send. Then both thumbs rest on the edges of the phone and the hands hold it still, waiting, for about four seconds. At about six seconds, the right thumb taps once more on the same spot near the right edge, then the hands hold still again. The upper half of the frame is calm, softly out-of-focus tabletop with nothing on it, to leave room for titles. Only the two hands and forearms are ever in frame, never a face, head or body. No text, letters, logos or writing anywhere, and nothing on the green screen. The camera is still; the phone moves only with the gentle natural sway of hands holding it. Realistic skin, five fingers on each hand, natural thumb joints, shallow depth of field, gentle film grain.

## Plate 1 (v1 to v1.2): kitchen table from above, 7:30am (one take, used for three beats)

- **Model:** Cinema Studio Video 3.0 (`cinematic_studio_3_0`)
- **Settings:** 9:16 · 1080p · 8 s · genre drama · no audio (we add our own sound)
- **Quoted:** 104 credits (8 s at 1080p)
- **Film use:** plate time = film time − 0.3 s. The tap at ~1.0 s lands on the send (film 1.3 s), the finger drum at ~3.5 s lands in the silence, and the second tap at ~5.2 s lands on the link drop.
- **Camera:** locked off. We place the chat screen onto the phone afterwards, so the phone must not move.

**Prompt:**
> Locked-off overhead shot looking straight down at a wooden kitchen table on a dark December school morning, about 7:30am. Warm, cosy, low light: it's still dark outside, the light comes from a lamp above left, and a string of small warm-white fairy lights runs down the left edge of the table, glowing softly. A smartphone lies face up on the table in the lower half of the frame, centred, with a plain bright green screen; the phone never moves. To its right sits a white mug of tea with gentle steam rising. At about one second, a hand in the sleeve of a cosy cream knitted jumper reaches in from the bottom right, taps the phone screen once with a fingertip, then withdraws and wraps around the mug. Around three and a half seconds, the fingers drum slowly and impatiently on the table beside the mug, then stop and wait. At about five seconds, the hand reaches over and taps the phone screen once more, then rests on the table beside it. The upper half of the frame is plain, calm wooden tabletop with nothing on it, to leave room for titles. Only one hand and forearm are ever in frame, never a face, head or body. No text, letters, logos or writing anywhere. Camera completely still. Realistic skin, five fingers, natural colour, shallow depth of field, gentle film grain.

**If the green screen doesn't hold:** a plain black screen also works, as long as the phone stays still.

## Music bed

- **Model:** ElevenLabs Music v2.5 (`elevenlabs_music_v2_5`), instrumental, 12 s
- **Quoted:** 1.75 credits
- **Prompt:**
> Cheeky, bouncy festive instrumental for a short comedy social video: pizzicato strings, sleigh bells, glockenspiel and a warm upright bass, about 112 bpm, light and witty, no vocals. A clear downbeat at the start and a neat final chord at the end.

The stop at 3.3 s and the return at 5.3 s are cut in the edit, on the beat, not asked of the model.

## Not from Higgsfield (by brand rule)
- **Chip:** official 3D render 106 (`brand/mascot-3d/renders/106 - Teacher Pot phone.png`).
- **Logo:** `brand/logos/collection-pot-logo-linear-white.svg`.
- **The Pot shape** (door, lights, snow): `potYellow.svg`, recoloured.
- **Link preview art:** the real No.1 Teacher printed card (`site-assets/PrintedCards/HIPPY_NO1LARGE.png`).
- **The chat:** built in HyperFrames (Inter; iMessage blue for sent, iMessage grey for received) and placed on the phone, message by message (`../tools/gen_phone.py`).
- **Sound effects:** Epidemic Sound (door creak, cricket, wind gust) through the Higgsfield sound-effect library, no credits; Pixabay for the rest. See `../project/assets/sfx/CREDITS.md`.

## Generation log
| File | Model | Settings | Job | Credits | Used? |
|---|---|---|---|---|---|
| `plate-1-kitchen-table.mp4` | Cinema Studio Video 3.0 | 9:16 · 1080p · 8 s · drama · no audio | `a5db15f6-3709-42ee-9104-b7f521a5e849` | 104 | Yes, re-cut (below) |
| `music-bed-festive.mp3` | ElevenLabs Music v2.5 | 12 s · instrumental | `36d238ec-e02a-4d96-b743-f74749ba59c5` | 1.75 | Yes: 0–3.3 s and 5.3–10 s of the film |
| **Total** | | | | **105.75** | |

**Plate review:** overhead dark wood table, fairy lights and a lamp top left, a white mug with steam, the green phone lower left, one hand in a cream knitted sleeve. No face, no text. The phone holds still through the take, so one fitted screen quad works for every frame.

**How the plate is used (v1.2, the calmer cut).** The model put the second tap at ~6.6 s, not the ~5 s asked for, so the take is cut in two (`work/plate-1-edit.mp4`, 7.5 s at 30 fps, film 0.3–7.8 s):
- the first frame held 0.2 s, then plate 0.0–4.6 s → film 0.3–5.1 s. The first tap lands at film ~1.5 s, after the push through the door; the hand waits at the mug through the silence;
- a jump cut at film 5.1 s, covered by the one camera punch-in. Then plate 6.3–7.5 s at normal speed → film 5.1–6.3 s: the second tap lands at film ~5.3 s, then the hand moves off the phone;
- plate 7.5–8.04 s at 0.4× → film 6.3–7.65 s, with the last frame held to 7.8 s. The hand is resting, so the slow motion doesn't show, and the replies land on a still frame.

The chat screen (`work/phone-screen.mp4`, rendered from `project/compositions/phone-chat.html`) is placed on the green phone with `phone_screen_comp.py --screen-video` (additive key, so the hand stays in front and its motion-blurred edges don't go green). Result: `project/assets/plates/plate-1-comp.mp4`. The commands are in `../tools/gen_phone.py`.
