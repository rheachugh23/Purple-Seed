# Higgsfield: plate prompts and generation log

**Status:** generated (14 Dec 2026) after the go on storyboard v1, all five plates and the music in one take each. Spent **290.36 credits**, exactly the quote (balance 2,529.03 → 2,238.67).

**Change at the go:** Rhea asked for "actual padel court style visuals", so every prompt was rewritten for an indoor padel club (blue turf, glass walls, LED lights in a dark hall) before it was sent, and plate 4 became dawn through the hall's windows instead of frost on the court glass. The prompts below are the ones sent.

**Model:** Cinema Studio Video 3.0 (`cinematic_studio_3_0`), the model used for the teacher gifts Reel and the advent Doors, so the look matches. Settings for every plate: 9:16, 1080p, `genre` action, `generate_audio` false (the film has its own sound), one take each. 4 s is the model's shortest take.

**Balance before:** 2,529.03 credits (14 Dec 2026).

## Quotes (`estimate_video_cost` / `estimate_audio_cost`, 14 Dec 2026)

| Plate | Length | Credits |
|---|---|---|
| 1. The court at night, through the glass | 6 s (used 0.0–5.5 s) | 78 |
| 2. The first serve, close-up | 4 s | 52 |
| 3. Trainers skid on the turf | 4 s | 52 |
| 4. Dawn in the empty hall, ball tubes | 4 s | 52 |
| 5. The racket drops on the blazer and bag | 4 s | 52 |
| Music bed: ElevenLabs Music v2.5, instrumental | 30 s | 4.36 |
| **Total** | | **290.36** |

For reference, 720p is 20 credits per 4 s plate instead of 52.

## The prompts (as sent)

Every prompt keeps faces, text and branding out, and leaves the top third calm for the clock crop and titles. Settings for every plate: 9:16, 1080p, `generate_audio` false; `genre` action for plates 1–3 and drama for 4–5.

### Plate 1: the court at night, through the glass (6 s)
> Night inside an indoor padel club: a blue artificial-turf padel court enclosed by tall glass back walls and black steel mesh side fences, lit by bright cold-white LED panels in the dark ceiling. The camera sits at ground level just outside the back glass wall, looking through the glass along the court. In the foreground, just beyond the glass, one player's white trainers and lower legs shuffle, lunge and turn during a fast rally, and a plain matte-black padel racket swings low through the frame. At about one second a yellow padel ball cracks off the back glass right in front of the lens, then the rally carries on. The rest of the court beyond is softly out of focus: the net, the far glass wall and the bright lights in the dark ceiling; the far side of the court is empty. Locked-off camera, 35mm lens, shallow depth of field. The top third of the frame is the dark, softly lit hall and ceiling lights, calm, to leave room for titles. Only feet, lower legs, a hand and a racket are ever in frame, never a face, head or upper body, and no reflection of a person in the glass. No text, letters, logos, sponsor boards or writing anywhere; plain unbranded racket, ball and clothes. Realistic, cinematic, cold blue-white light.

### Plate 2: the first serve, close-up (4 s)
> Night inside an indoor padel club with a blue artificial-turf court, glass walls and bright cold-white LED lights in the dark ceiling. A close-up at waist height of a padel serve: a hand drops a yellow padel ball, it bounces once on the blue turf, and at about one second a plain matte-black padel racket swings underarm and strikes it; the ball squashes against the racket face and flies out of frame. Locked-off camera, 50mm lens, shallow depth of field, the glass wall and the dark hall softly out of focus behind. The top third of the frame is the dark ceiling and the soft glow of the lights, calm, to leave room for titles. Only the hand, forearm, racket, ball and turf are in frame, never a face, head or upper body. No text, letters or logos on the racket, the ball or anywhere. Realistic skin, five fingers, cinematic.

### Plate 3: trainers skid on the turf (4 s)
> Ground level on the blue artificial-turf court of an indoor padel club at night, under bright cold-white LED lights. Two white trainers slide and skid sideways across the turf, kicking up a little sand, then push off out of frame. Locked-off camera at turf level, 35mm lens, shallow depth of field, a white court line close in the foreground. Only the feet and lower legs are in frame, never a face, head or body. The top third of the frame is the court beyond, the glass walls and the dark hall, out of focus and calm, to leave room for titles. No text, letters or logos on the shoes or anywhere. Realistic, cinematic.

### Plate 4: dawn in the empty hall, ball tubes (4 s)
> An empty indoor padel club at an early winter dawn. The overhead lights are off, and cold grey-blue daylight comes in through tall windows along the far wall of the hall, falling across the glass walls, the black mesh fences and the blue artificial-turf court. Five empty plain white ball tubes lie in a small pile at the foot of the net post. No people anywhere. Locked-off camera at low height, 35mm lens, still and quiet, a faint haze in the light. The top third of the frame is the pale windows and the plain hall wall, calm, to leave room for titles. No text, letters or logos on the tubes or anywhere. Realistic, cinematic.

### Plate 5: the racket drops on the blazer and bag (4 s)
> Morning in an indoor padel club, cool grey daylight from tall windows. Just outside the court's glass wall, a plain navy school blazer (no crest, no badge) lies folded on a wooden courtside bench next to a plain black school backpack. At about one second a plain matte-black padel racket drops into frame from above, lands on the blazer with a small bounce, then lies still. No people and no hands anywhere. Locked-off camera at bench height. The bench sits in the lower third of the frame, and the plain dark wall of the hall above it fills the upper half, calm and empty, to leave room for titles. No text, letters, logos or badges anywhere. Realistic, cinematic.

### Music bed (30 s, ElevenLabs Music v2.5)
> Instrumental only, no vocals. A punchy, minimal late-night sports beat at about 120 bpm, built from padel sounds: the hollow pok of a padel ball as the kick, squeaking trainers as hats, a thud on glass as the snare, with a deep sub bass. It builds from a few poks to the full groove over the first 9 seconds, holds a steady groove, then thins out from about 14 seconds. At 18 seconds it stops dead: three seconds of near silence. From 21 seconds the full beat returns, brighter and celebratory, and ends on one clean final hit at 30 seconds.

The take ignored the structure (it is one steady 120 bpm loop), so the stop and the return are built in the edit: part A plays from 0.02 s and cuts dead at 21.5 s as the racket lands; part B comes back at 23.5 s from a downbeat (20.02 s into the file).

## Generation log

| File | Model | Settings | Job | Credits | Used? |
|---|---|---|---|---|---|
| `plate-1-take-a.mp4` | Cinema Studio Video 3.0 | 6 s, 1080p, 9:16 | `fb0c0117-6649-4720-aafa-d56ab1d61be0` | 78 | Yes, 0.45–5.95 s. Cropped to its left 90%: the edge of a player's cap and cheek is in shot at the right edge from about 2.75 to 3.75 s. |
| `plate-2-take-a.mp4` | Cinema Studio Video 3.0 | 4 s, 1080p, 9:16 | `f3142b0d-0a9e-4a93-8d2e-0245fcd3f35a` | 52 | Yes, 0.0–3.0 s, lowered 250 px under the clock crop. A soft blur band over the far court: an out-of-focus player there (no face visible) now reads as a smudge. The racket carries small made-up lettering. |
| `plate-3-take-a.mp4` | Cinema Studio Video 3.0 | 4 s, 1080p, 9:16 | `cc8453a7-c544-4040-b798-4c739ee64a6c` | 52 | Yes, 0.45–2.45 s. Resubmitted alone: the first batch hit the account's 3-job limit (no charge). **The trainers have three tone-on-tone diagonal stripes**, close to a sportswear brand's mark; a soft blur was tried and looked worse, so it is flagged instead. |
| `plate-4-take-a.mp4` | Cinema Studio Video 3.0 | 4 s, 1080p, 9:16 | `113a500f-7e0e-4f34-9912-aa6b5849289e` | 52 | Yes, 0.0–2.5 s. Tiny made-up lettering on the tubes, not legible. |
| `plate-5-take-a.mp4` | Cinema Studio Video 3.0 | 4 s, 1080p, 9:16 | `76476cf9-fe1c-49f2-9fcd-64678f06e96b` | 52 | Yes, 1.45–4.45 s; the last frame is held 1 s so the racket lands on "Racket down". A small label on the blazer, not legible. |
| `music-take-a.mp3` | ElevenLabs Music v2.5 | 30 s, instrumental | `bf5e58ba-ce0b-4ddf-9d7f-8935dc532f3a` | 4.36 | Yes, in two parts (see above). |
| **Total** | | | | **290.36** | |

`tools/prep_plates.sh` turns these takes into `project/assets/plates/plate-N.mp4` (the crop, the blur band and the held frame).
