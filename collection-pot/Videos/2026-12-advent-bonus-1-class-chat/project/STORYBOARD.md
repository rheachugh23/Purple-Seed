# Storyboard v1 · Bonus 1 · "The class chat"

9:16 · 1080×1920 · 30 fps · 10 s · no VO. One page: `boards/storyboard-onepager.png`. Stills: `boards/stills/`.
Frames 3–5 show **Higgsfield plate 1 as a flat sketch** (labelled). Everything else is the real brand layer: the Faro and Inter fonts, the Pot shape from `potYellow.svg`, Chip render 106, the logo and the No.1 Teacher card art.

| # | Time | Scene | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|
| 1 | 0.0–0.6 | The Black advent tile. The Gold Pot door is closed (bow, knob, perforated edge, "BONUS"), under Pot-shaped fairy lights and snow. Frame 0 is the hook. | The class chat | Bell shimmer | Brand layer (`compositions/s1-door.html`) |
| 2 | 0.6–1.0 | The door swings open on its hinge and shows the kitchen table through the Pot opening. We push through the door (the tile scales ×9 around the opening). | The class chat | Door creak, whoosh | s1 + plate 1 |
| 3 | 1.0–3.3 | Overhead table. A hand taps send, and the message pops out of the phone at full size under the group pill. | Year 4 Parents 🎄 · 31 / "Quick q: who's collecting for Miss Patel's gift this year? 🙏" | Send whoosh, music in | Plate 1 + `s2-chat.html` |
| 4 | 3.3–5.3 | The same shot, slow push. typing… on, off, on, off. Seen by 31. Fingers drum. | **Cue tumbleweed.** | Music stops dead; typing ticks, one cricket, a gust | Plate 1 + `s2-chat.html` |
| 5 | 5.3–7.5 | A tap. The Pot link card drops in (No.1 Teacher art), then three replies, one every 0.2 s. | **One Pot link.** / "In! 💛" · "Chipped in + signed ✍️" · "Done 🙌" | Pop, three pings, music back fuller | Plate 1 + `s4-link.html` |
| 6 | 7.5–10.0 | Hard cut on the downbeat to the tile with the door open. Chip 106 pops up inside the White opening and sways gently. The logo sits above, snow falls. | Logo · **Everyone chips in. No bank details.** | Sparkle on Chip, final chord | `s5-end.html` |

**Composition rules kept**
- Chip is on Wedding White only (inside the door), never on Black. Gold appears only as the door, the rim, the bubbles and the bulbs, so no frame is all Gold.
- Every word sits inside the Reels safe zone (288–1248 px down, 120–888 px across). `check --safe-zone reels` gives 0 errors. One warning remains: "The class chat" is on screen 0.9 s on its own (it's also the cover and grid title).
- Headlines are standard Faro Display Lucky in sentence case: no expressive letters and no Pot full stops.

**After the go:** the sketch scene `plate-sketch.html` is replaced by the real plate `<video>`. The chat screen is placed on its green phone. Then motion, music and SFX are timed to the plate's taps.
