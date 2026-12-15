# Higgsfield prompts · Door 12 · "Twixmas: open the Pot"

**Status:** planned with storyboard v1 (9 Dec 2026). **Nothing is generated yet.** One plate and the music bed, one take each, submitted only after the go.

One plate on Cinema Studio Video 3.0 (`cinematic_studio_3_0`), the model used for Bonus 1 and Doors 01, 05 and 07, so the light and grain match across the series. The whole Reel's live action is one locked-off sofa shot, so one 8 s take covers film 0.3–7.8 s (through the opening door, then full frame), with the three thumb actions spaced out inside it.

| Plate | Shot | Settings | Quoted | Film use |
|---|---|---|---|---|
| 1 | Twixmas on the sofa, green-screen phone in both hands | 9:16 · **720p** or **1080p** · 8 s · drama · no audio | 720p **40** · 1080p **104** | Film 0.3–7.8 s (plate 0–7.5 s): the swipe at about plate 2.6 s (film 2.9 s), the flick at about 3.7 s (film 4.0 s), the tap at about 4.85 s (film 5.15 s). The screen changes are retimed to whatever the take does |
| Music | ElevenLabs Music v2.5 | 12 s · instrumental | **1.75** | The whole film |
| **Total** | | | 720p **41.75** · 1080p **105.75** | |

**Balance: 43.28 credits.**
- **720p (41.75 in total)** fits, but leaves 1.53: no room for a re-take if the plate fails review.
- **1080p (105.75 in total)**, as Door 07's plates, needs a top-up of about 62.5 credits first, plus 104 more for any re-take.

Quotes from `estimate_video_cost` / `estimate_audio_cost` on 9 Dec 2026 (the price depends on model, resolution and length, not the prompt): 720p 8 s = 40 (`quote:04npBrV8AnPD_k-oHLWqZw`), 1080p 8 s = 104 (`quote:Rwqj2YQ49lurmQ-2P0n1-w`), music 12 s = 1.75 (`quote:u1vY7UcJL3G-kPhUffMEmQ`). The plate is quoted again with its final prompt and submitted from that quote.

**What has to come through:** stillness for the first 2.5 s; then three separate, clear thumb actions (swipe up, flick down, one tap low in the middle) with stillness between them; a calm upper third for the titles; hands and forearms only, no face, head or body, and **no reflection of a person** in the window, the phone or the mug; no text, labels or logos anywhere; a clean green screen to key.

## Plate 1: Twixmas on the sofa

> First-person view on a sofa on a grey, lazy afternoon between Christmas and New Year, in soft pale daylight from a window on the left. Legs under a chunky cream knitted blanket, a green paper cracker crown dropped on it. A red mug of hot chocolate with marshmallows on the left sofa arm, gently steaming; behind, softly out of focus, the Christmas tree's warm-white fairy lights still on. Both hands, in the sleeves of a cream Christmas jumper with red knitted cuffs, hold a smartphone upright in the lower half of the frame, centred, screen facing the camera, with a plain bright green screen edge to edge. The fingers wrap round the back and sides and both thumbs rest at its edges. For the first two and a half seconds nothing moves. At about two and a half seconds the right thumb slowly swipes up the screen from the lower middle to the upper middle, then rests at the edge. At about four seconds it flicks down the screen once, quickly, then rests. At about five seconds it taps once near the bottom centre of the screen, then the hands hold still to the end. Calm and unhurried. The upper third is calm: soft out-of-focus window, wall and tree lights, nothing else, to leave room for titles. Only hands and forearms, never a face, head or body, no reflection of a person anywhere. No text, letters, logos or writing anywhere, nothing on the green screen. Camera still; the phone moves only with the gentle natural sway of hands holding it. Realistic skin, five fingers on each hand, natural thumb joints, shallow depth of field, gentle film grain.

The real app goes onto the green screen afterwards (`phone_screen_comp.py --track`, as Doors 05 and 07), with each screen change landing just after the thumb's swipe, flick or tap in the take. If the take's actions land somewhere else on the screen, the screens follow the take, as on Door 07; the app's layout is never faked to fit.

## Music bed

- **Model:** ElevenLabs Music v2.5 (`elevenlabs_music_v2_5`), instrumental, 12 s
- **Prompt:**
> Warm, unhurried festive instrumental for a cosy 10-second social video about the lazy days between Christmas and New Year: soft brushed drums, upright bass, celesta, a little glockenspiel, gentle sleigh bells, about 84 bpm, relaxed and sleepy-happy, lifting slightly to a warm final chord at about nine seconds. No vocals.

## Voiceover (not Higgsfield)
ElevenLabs, the same voice as Doors 01, 05 and 07 ("Lynarya", `v7uYkDmNwcM5BMLxmhqF`, eleven_v4), one take, cut at its pauses. The brief's line, with the opening trimmed to fit 10 s (see `../SCRIPT.md`). Planned prompt:

> [warmly, unhurried] Twixmas. ... Time goes a bit slow. ... Open the Pot, read what everyone wrote, ... then put it towards the thing you've been eyeing up.

## Not from Higgsfield (by brand rule)
- **Chip:** official 3D render 96, "Blanket burrito" (`brand/mascot-3d/renders/`), as on the approved Door 12 inside tile, with no hat.
- **Logo:** `brand/logos/collection-pot-logo-linear-black.svg` (end card).
- **The Pot shape** (door, window, lights, snow): `potYellow.svg`, recoloured or as an outline, never redrawn.
- **The phone screens:** the real app screenshots embedded in the website's `Marketing Website/mobile app/both phones.svg`, as Door 07, with Door 07's made-up Pot on top (`../tools/app-screen.html`; the message wall from the screen fix v2 is `../tools/app-screen-wall.html`). The receiver's spend button and the gift-card screen are stand-ins until the client sends a screen recording of a received Pot.
- **Sound effects:** the series sting sounds (door creak, bell shimmer, whoosh) from Bonus 1, Doors 01, 05 and 07, plus a mug and blanket Foley, scroll swishes, a tap, a page slide and a sparkle.

## Generation log
| File | Model | Settings | Job | Credits | Used? |
|---|---|---|---|---|---|
| `plate-1-take-a.mp4` | Cinema Studio Video 3.0 (`cinematic_studio_3_0`) | 9:16 · 1080p · 8 s (193 frames at 24 fps) | `4e0780f0-92a5-4f91-b2aa-14f27ec0a4bd` (10 Dec 2026) | not logged (generated outside this log) | Yes: the whole film's live action. Copied here on 10 Dec 2026 for the screen fix |

`comp/`: the screen fix v2 (10 Dec 2026, no credits): `screen-wall-plate-1.mp4` is the message wall rendered on the plate's clock (`../tools/app-screen-wall.html`), `plate-1-quads.json` the phone screen tracked on every plate frame (`phone_screen_comp.py --track --seed 600,1150 --probe-time 1.0`).
