# Storyboard v1.1 · Bonus 1 · "The class chat"

9:16 · 1080×1920 · 30 fps · 10 s · no VO. One page: `boards/storyboard-onepager.png` (v1.1, made from the final render). Stills: `boards/stills/`. Each plate frame has an inset of the phone screen at that moment, to show the chat updating.

**v1.1 changes (feedback on v1, Dec 2026):** the chat on the phone now updates with every message, typing indicator and the link, and scrolls like a real chat (v1 had one static screenshot). Sent messages are iMessage blue (`#007AFF`, white text) and received ones iMessage grey (`#E9E9EB`, black text), on the phone and in the pop-outs. The sketch is replaced by Higgsfield plate 1, and the link now lands at 5.6 s on the plate's second tap. v1 is in git history.

| # | Time | Scene | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|
| 1 | 0.0–0.6 | The Black advent tile. The Gold Pot door is closed (bow, knob, perforated edge, "BONUS"), under Pot-shaped fairy lights and snow. Frame 0 is the hook. | The class chat | Bell shimmer | Brand layer (`compositions/s1-door.html`) |
| 2 | 0.6–1.0 | The door swings open on its hinge and shows the kitchen table through the Pot opening. We push through the door (the tile scales ×9 around the opening). | The class chat | Door creak, whoosh | s1 + plate 1 |
| 3 | 1.0–3.3 | Overhead table. A hand taps send: the blue message lands on the phone and pops out of it at full size under the group pill. typing… shows on both at 2.6 s. | Year 4 Parents 🎄 · 31 / "Quick q: who's collecting for Miss Patel's gift this year? 🙏" | Send whoosh, music in | Plate 1 + `s2-chat.html` |
| 4 | 3.3–5.3 | The same shot, slow push. typing… on again, off. Seen by 31, on both. The hand waits at the mug. | **Cue tumbleweed.** | Music stops dead; typing ticks, one cricket, a gust | Plate 1 + `s2-chat.html` |
| 5 | 5.3–7.5 | Punch-in on a jump cut. A tap (5.6 s): the Pot link card (No.1 Teacher art) drops in, then three grey replies, one every 0.2 s. The phone scrolls with each. | **One Pot link.** / "In! 💛" · "Chipped in + signed ✍️" · "Done 🙌" | Pop, three pings, music back fuller | Plate 1 + `s4-link.html` |
| 6 | 7.5–10.0 | Hard cut on the downbeat to the tile with the door open. Chip 106 pops up inside the White opening and sways gently. The logo sits above, snow falls. | Logo · **Everyone chips in. No bank details.** | Sparkle on Chip, final chord | `s5-end.html` |

**Composition rules kept**
- Chip is on Wedding White only (inside the door), never on Black. Gold appears only as the door, the rim, the bubbles and the bulbs, so no frame is all Gold.
- Every word sits inside the Reels safe zone (288–1248 px down, 120–888 px across). `check --safe-zone reels` gives 0 errors. One warning remains: "The class chat" is on screen 0.9 s on its own (it's also the cover and grid title).
- Headlines are standard Faro Display Lucky in sentence case: no expressive letters and no Pot full stops.

**Built:** the plate is a `<video>` in `index.html` inside an untimed camera wrapper (settle 1.16→1.05 after the door, push to 1.1, punch to 1.18 at the jump cut, drift to 1.21). The chat screen is `compositions/phone-chat.html`, rendered on its own and composited onto the green phone (`../tools/gen_phone.py`, `phone_screen_comp.py`). Music and effects are in `index.html` (credits in `assets/sfx/CREDITS.md`).
