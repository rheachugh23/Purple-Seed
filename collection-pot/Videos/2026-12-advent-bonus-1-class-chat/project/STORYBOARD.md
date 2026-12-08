# Storyboard v1.2 · Bonus 1 · "The class chat"

9:16 · 1080×1920 · 30 fps · 10 s · no VO. One page: `boards/storyboard-onepager.png` (v1.2, made from the render). Stills: `boards/stills/`. Each plate frame has an inset of the phone screen at that moment, to show the chat updating.

**v1.2 changes (feedback on the first cut: too busy, no clear focus):** one thing moves at a time, and each beat lands, then holds. The door opens, then we push through. The camera is still on the table, with one punch-in at 5.1 s. The tap comes before each message, and the hand settles before the replies. No group pill, one "typing…", no snow drift or Chip sway. The end card leads with the line, then Chip, then the logo. Timings below are v1.2.

**v1.1 changes (feedback on v1, Dec 2026):** the chat on the phone now updates with every message, typing indicator and the link, and scrolls like a real chat (v1 had one static screenshot). Sent messages are iMessage blue (`#007AFF`, white text) and received ones iMessage grey (`#E9E9EB`, black text), on the phone and in the pop-outs. The sketch is replaced by Higgsfield plate 1, and the link now lands at 5.6 s on the plate's second tap. v1 is in git history.

| # | Time | Scene | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|
| 1 | 0.0–0.8 | The Black advent tile, still: the closed Gold Pot door (bow, knob, perforated edge, "BONUS"), Pot-shaped fairy lights and snow. The door swings open at 0.3 s and shows the table through the Pot opening. | The class chat | Door creak, bell shimmer | Brand layer (`compositions/s1-door.html`) |
| 2 | 0.8–1.2 | Push through the open door (the tile scales ×9 around the opening). The table behind holds still. | The class chat | — | s1 + plate 1 |
| 3 | 1.2–3.3 | Overhead table, still camera. The hand taps send (1.5 s), then the blue question pops out alone (1.6 s) and holds. typing… once, on the phone and popped out (2.8–3.3 s). | "Quick q: who's collecting for Miss Patel's gift this year? 🙏" | Send whoosh, music; one tick | Plate 1 + `s2-chat.html` |
| 4 | 3.3–5.1 | Same shot. Music stops. Seen by 31 (3.6 s), then the headline alone (3.95 s). The hand waits at the mug. | Seen by 31 · **Cue tumbleweed.** | Cricket, a gust | Plate 1 + `s2-chat.html` |
| 5 | 5.1–7.8 | Punch-in on a jump cut. The headline first, then the tap and the link card (5.35 s). The hand moves off and settles, then three grey replies (6.25–6.55 s). The phone scrolls with each. | **One Pot link.** / "In! 💛" · "Chipped in + signed ✍️" · "Done 🙌" | Music back; pop, three pings | Plate 1 + `s4-link.html` |
| 6 | 7.8–10.0 | Hard cut on the beat to the tile, door open, the White window empty. The line lands, then Chip 106 pops up inside the window (8.2 s), then the logo above (8.65 s). Nothing else moves. | **Everyone chips in. No bank details.** · Logo | Sparkle on Chip, final chord | `s5-end.html` |

**Composition rules kept**
- Chip is on Wedding White only (inside the door), never on Black. Gold appears only as the door, the rim, the bubbles and the bulbs, so no frame is all Gold.
- Every word sits inside the Reels safe zone (288–1248 px down, 120–888 px across). `check --safe-zone reels` gives 0 errors and 0 warnings: every line is on screen long enough to read.
- Headlines are standard Faro Display Lucky in sentence case: no expressive letters and no Pot full stops.

**Built:** the plate is a `<video>` in `index.html` inside an untimed camera wrapper (still at 1.08, one punch-in to 1.22 on the jump cut at 5.1 s). The chat screen is `compositions/phone-chat.html`, rendered on its own and composited onto the green phone (`../tools/gen_phone.py`, `phone_screen_comp.py`). Music and effects are in `index.html` (credits in `assets/sfx/CREDITS.md`).
