# Script v2 (as built) · Door 07 · "Peak December panic"

**Status:** v2, as built and rendered (9 Dec 2026). v1 got the go with storyboard v1 ("use what we have" for the app screens, all plates at 1080p). What changed from v1 is listed under the table.
**Territory:** 1. Awkwardness of a gift organiser. It's the last Saturday before Christmas, everything else has gone wrong, and you're still the one sorting the group gift. At least that bit is easy.
**Series:** Chip's Advent Pot · Door 07 (Sat 19 Dec)
**Campaign line:** *Behind every door: one December headache, sorted.* It isn't spelled out on screen or in the VO. The end card's "sorted" lands it, and the caption can carry the line as a hashtag.
**Format:** Instagram Reel · 1080×1920 · 30 fps · 10 s · VO, music and sound effects
**Source:** `source-brief.md` (the approved Door 07 brief, verbatim)

| Timing | What happens on the screen | VO | On screen text |
|---|---|---|---|
| 0.0–1.2s | **Door sting** (the same as Bonus 1, Doors 01 and 05). The Black advent tile from the Reel cover: the Gold Pot door marked DOOR 07, Pot-shaped fairy lights, still Pot snow. The door swings open (0.3 s) on the tangled lights. Only then do we push through it (0.8 s). | Fairy lights tangled? (from 0.54 s) | **Peak December panic** (on the snowy ledge, as on the Reel cover) |
| 1.2–2.64s | **[Higgsfield 1]** Looking down at the rug: both hands hold up a hopeless glowing knot of warm-white fairy lights. The first line of a checklist lands at the top (1.28 s). Then the hands give the knot a helpless little shake (1.5 s). Its Pot-shaped box ticks Gold on "Check." (2.02 s). | Check. | Fairy lights: tangled |
| 2.64–4.54s | **[Higgsfield 2]** Cut on the beat. A hand on the fridge handle. Line 2 lands under line 1 (2.72 s). Then the door unseals (3.0 s) and swings open on bare shelves: one jar, half a lemon and a single sprout (fully open 4.0 s). Line 2 ticks on "Check." (4.04 s). | Food shop still to do? Check. | Food shop: not done |
| 4.54–5.96s | **[Higgsfield 3]** Cut on the beat. Overhead, wrapping chaos. Line 3 lands (4.62 s) as a hand lifts the sellotape roll and holds it up: just the bare cardboard core (5.3 s). Line 3 ticks on the empty roll (5.45 s), with no VO. | | Sellotape: gone |
| 5.96–7.9s | **[Higgsfield 4]** Cut to calm on the music's drop: the percussion stops dead. On the sofa under a blanket, a hot chocolate on the arm, tree lights behind, both hands hold the phone: the real Collection Pot app, on My Pots. The thumb taps the family's "Mum and Dad's Christmas Pot." card (6.36 s), and its Pot page slides in (6.56 s): £0.00, created by Sam, Invite others. Hold. | At least the group gift only takes a few clicks. (6.10–8.56 s) | |
| 7.9–10.0s | Cut to the Door 07 tile, now open: an empty White Pot window with a Gold rim on Black. The line lands on the ledge first (7.92 s). Then Chip pops up inside the window in his armchair with his hot cocoa (8.5 s, render 67, which has its own Santa hat). Then the logo lands above the door (9.1 s). Hold. | | **Group gift: sorted in a few clicks.** · Logo |

**VO:** ElevenLabs, the same voice as Doors 01 and 05 ("Lynarya", eleven_v4: warm, young, friendly British female). One take of the brief's line, verbatim, with a deadpan "Check." each time, cut at its pauses and laid so each "Check." starts as its box ticks. The last line runs 0.66 s past the cut to the end card, as Door 05's "Or the gift." does. Details: `project/assets/audio/vo/VO.md`.

**Music:** cosy, slightly frantic festive percussion (sleigh bells, woodblock, brushed snare, pizzicato strings, 126 bpm) under the three chaos plates; every cut lands on its beat. It stops dead with a soft low boom on the cut to the sofa (5.96 s), then a calm celesta and a soft pad carry the phone and the end card, fading by about 9.5 s. One 12 s ElevenLabs Music take on Higgsfield, used from 1.677 s into the file.

**Sound effects** (each one a frame or two after its picture, all under the voice):
- 0.3 s: the series door creak and bell shimmer (the same files as Bonus 1, Doors 01 and 05).
- 0.85 s: a soft whoosh as we push through the door.
- 1.62 s: a little rattle of bulbs as the knot is shaken.
- 2.10, 4.10 and 5.52 s: a pen tick as each box ticks (three different ticks).
- 2.73 s: the fridge door's soft unseal.
- 6.36 s: a soft tap as the thumb presses the Pot; 6.62 s: a gentle pop as its page lands.
- 8.5 s: a sparkle as Chip pops up.

**Changes from v1 (as built)**
- **The tap opens the family's Christmas Pot from My Pots, instead of pressing CREATE A POT.** In the Higgsfield take, the thumb taps a third of the way down the screen; CREATE A POT is at the very top of the real My Pots screen, so it could only sit under the thumb by faking the app's layout. The first Pot card sits exactly under the tap once the "Congrats! You've received a Collection Pot" banner is left off (the app only shows it after you receive a Pot). So the card is the family's Christmas Pot, and the tap opens its page. Both screens are still the real app's, from the website's own phone graphic. The made-up parts are the Pot's title, note, photo panel, £0/£0.00 and "Created by Sam", as Door 05 put a made-up title on the real Pot card. One tap, not two: the take's second tap comes after the cut.
- **New timings.** The VO is longer than the storyboard's slots, so the cuts moved: 1.2, 2.64, 4.54, 5.96 and 7.9 s (v1: 1.2, 2.6, 4.0, 5.4, 7.6). Each plate is trimmed so its action lands between its line and its tick. The end card holds the line for 2.08 s.
- **The phone is held at 1.2×** round the phone for the whole calm shot (a fixed crop, not a camera move), so the app reads at Reel size.

**Higgsfield plates (4, one take each, all used):** prompts, job IDs and review in `higgsfield/PROMPTS.md`.
- **Higgsfield 1:** fairy lights, tangled. 4 s, film 0.3–2.64 s (through the opening door, then full frame).
- **Higgsfield 2:** the fridge, nearly empty. 4 s, film 2.64–4.54 s.
- **Higgsfield 3:** sellotape, gone. 4 s, film 4.54–5.96 s.
- **Higgsfield 4:** the sofa, calm, with a green-screen phone. 4 s, film 5.96–7.9 s.

**Changes from the brief**
- **Line 1 isn't repeated over the plates.** The sting already shows the Reel cover's title, "Peak December panic", on the door marked DOOR 07, which says what "Door 07: Peak December panic." says.
- **Line 2 becomes a checklist,** one line per plate, so it reads with the sound off. The VO's two "Check."s tick the first two boxes, and the sellotape ticks on the picture alone, so the client's VO stays word for word.
- **"Food shop: not done" is a nearly bare fridge,** not a supermarket: no other shoppers, so no faces, and an empty shelf says "not done" more clearly than a full trolley. The approved alt text mentions "an overflowing trolley", so it changes with the film (see `CAPTION.md`).
- **"A calm screen recording" is the phone held in both hands** (Dec 2026 feedback: phones are held and tapped with thumbs), showing the real app.
- **Chip 67 already wears a Santa hat** in the official render, as on the approved Door 07 inside tile, so no hat layer is added.

**Production notes**
- **No faces:** hands and forearms only, four different sleeves (oatmeal knit, navy, rust, dark-green knit). No reflection of a person in the fridge or any glass; each plate is checked frame by frame.
- **The phone screen:** the two real app screens from the website's own phone graphic (no screen recording: "use what we have"), restacked for the plate phone's taller screen (`tools/app-screen.html`), rendered on the plate's clock and keyed onto its green screen, tracked, with the tap under the thumb (`tools/build_plates.sh`).
- **Pacing** (Dec 2026 feedback): the brief asks for fast chaos cuts, so each chaos plate is 1.4–1.9 s, but one thing still moves at a time: the cut, then the line, then the tick. The camera is still on every plate, nothing decorative moves, and the checklist is the only graphic over the chaos. The calm beat has no graphic at all: the phone speaks. "Sellotape: gone" is on screen 1.3 s before the calm cut, as in the storyboard (three words, and its tick is the beat).
- **Chip:** official render 67 as supplied, only on Wedding White inside the window, never on Black. He pops up and holds, with no sway and no AI animation.
- **Look:** the approved advent look. Black tile, Gold door, White ledge, Pot-shaped lights and snow. The checklist is White strips with Black Faro Display Lucky and Gold Pot-shaped tick boxes (the Pot from `potYellow.svg`, unchanged). Headlines in standard Faro Display Lucky, sentence case. No frame is all Gold.
- **Short Reel end card** (Dec 2026 feedback): the closing line gets 2.08 s, and the end card leads with the line, then Chip, then the logo.
- **Claim:** "a few clicks" is the website's own ("Create a Pot in just a few clicks"); no time claim.
- **Safe zone:** every word sits 288–1248 px down (`check --safe-zone reels`: 0 errors).
- **Reel cover:** the approved `door-07_reel-cover_1080x1920.png`, uploaded as the custom cover. The sting is the same tile lifted, so its title clears Instagram's caption area.
- **AI label:** switch on Instagram's AI label (photorealistic AI footage).
- **Caption:** `CAPTION.md`, the same as the campaign's `captions.md`. The approved caption opened with "Fairy lights: tangled. Food shop: not done. Sellotape: gone.", which repeats the film's checklist; the campaign's caption pass rewrote it to open with "Sound on 🔊" and give a three-step how-to.
