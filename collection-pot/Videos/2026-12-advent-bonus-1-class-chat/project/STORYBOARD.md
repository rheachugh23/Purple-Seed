# Storyboard v1.3 · Bonus 1 · "The class chat"

9:16 · 1080×1920 · 30 fps · 10 s · no VO. One page: `boards/storyboard-onepager.png` (v1.3: frames from the project, with Higgsfield 2 shown as a labelled sketch until it's approved and generated). Stills: `boards/stills/`. The sketch phone carries the real screen render, so each frame shows the chat, the field and the send arrow at that moment.

**v1.3 changes (feedback on v1.2: hold the phone and type with thumbs; show the tap on send):** a new plate, Higgsfield 2: the phone held in both hands, first-person, thumbs typing. The phone screen gets a keyboard and a message field: the question is typed into it, the thumb taps the send arrow, then the bubble lands and pops out; the link sits in the field until the thumb taps send. The first pop-out moves to 2.0 s; everything after keeps v1.2's timing. The camera now scales about the top of the phone, so the punch-in never pushes the phone up into the pop-outs.

**v1.2 changes (feedback on the first cut: too busy, no clear focus):** one thing moves at a time, and each beat lands, then holds. The door opens, then we push through. The camera is still on the table, with one punch-in at 5.1 s. The tap comes before each message, and the hand settles before the replies. No group pill, one "typing…", no snow drift or Chip sway. The end card leads with the line, then Chip, then the logo. Timings below are v1.2.

**v1.1 changes (feedback on v1, Dec 2026):** the chat on the phone now updates with every message, typing indicator and the link, and scrolls like a real chat (v1 had one static screenshot). Sent messages are iMessage blue (`#007AFF`, white text) and received ones iMessage grey (`#E9E9EB`, black text), on the phone and in the pop-outs. The sketch is replaced by Higgsfield plate 1, and the link now lands at 5.6 s on the plate's second tap. v1 is in git history.

| # | Time | Scene | On screen text | Sound | Asset or plate |
|---|---|---|---|---|---|
| 1 | 0.0–1.2 | The Black advent tile: the closed Gold Pot door, Pot-shaped lights and still snow. The door opens at 0.3 s, then we push through it at 0.8 s. | The class chat | Door creak, bell shimmer | `compositions/s1-door.html` |
| 2 | 1.2–1.9 | First-person: two hands hold the phone over the table, keyboard up. Both thumbs type; the question fills the field. | — | Music | Plate 2 + the phone screen |
| 3 | 1.9–2.8 | The right thumb taps the blue send arrow (1.9 s); the bubble lands on the phone, then pops out (2.0 s) and holds. | "Quick q: who's collecting for Miss Patel's gift this year? 🙏" | Send whoosh | Plate 2 + `s2-chat.html` |
| 4 | 2.8–3.3 | typing… once, on the phone and popped out. The hands are still. | typing… | One tick | Plate 2 + `s2-chat.html` |
| 5 | 3.3–5.1 | The music stops. Seen by 31 (3.6 s), then the headline alone (3.95 s). The hands just hold the phone. | Seen by 31 · **Cue tumbleweed.** | Cricket, a gust | Plate 2 + `s2-chat.html` |
| 6 | 5.1–7.8 | Punch-in on a cut. The headline first. The link is in the field; the thumb taps send (5.35 s); the link card lands and pops out (5.45 s). Then three grey replies (6.25–6.55 s), and the phone scrolls with each. | **One Pot link.** / "In! 💛" · "Chipped in + signed ✍️" · "Done 🙌" | Music back; pop, three pings | Plate 2 + `s4-link.html` |
| 7 | 7.8–10.0 | Hard cut on the beat to the tile, door open. The line, then Chip 106 (8.2 s), then the logo (8.65 s). | **Everyone chips in. No bank details.** · Logo | Sparkle on Chip, final chord | `s5-end.html` |

**Composition rules kept**
- Chip is on Wedding White only (inside the door), never on Black. Gold appears only as the door, the rim, the bubbles and the bulbs, so no frame is all Gold.
- Every word sits inside the Reels safe zone (288–1248 px down, 120–888 px across). `check --safe-zone reels` gives 0 errors and 0 warnings: every line is on screen long enough to read.
- Headlines are standard Faro Display Lucky in sentence case: no expressive letters and no Pot full stops.

**Built:** the plate is a `<video>` in `index.html` inside an untimed camera wrapper (still at 1.08, one punch-in to 1.22 on the cut at 5.1 s, both about the top of the phone). The chat screen is `compositions/phone-chat.html`, rendered on its own and composited onto the green phone (`../tools/gen_phone.py`, `phone_screen_comp.py`). Music and effects are in `index.html` (credits in `assets/sfx/CREDITS.md`).
