# Voiceover

**Voice:** "Lynarya" (`v7uYkDmNwcM5BMLxmhqF`), the brand's VO voice on the advent Reels. **Model:** ElevenLabs v4 (`eleven_v4`), one request, two takes.
**Account:** ElevenLabs free plan. Rhea gave the go on 14 Dec 2026 to use the free plan for this Reel, as for the advent Doors. The free plan isn't licensed for commercial use: the client has to accept that, or the line is re-recorded on a paid plan before posting.
**Cost:** 553 credits per take, 1,106 in all (6,387 → 5,281 left this month).

| Take | Generation | Used? |
|---|---|---|
| A | `5bZXhMsU9bK5cf9Kb31c` (`elevenlabs/vo-take-a.mp3`, 33.65 s) | Yes |
| B | `xmce076nJwJkuModXSFd` (`elevenlabs/vo-take-b.mp3`, 33.80 s) | No: kept as the alternate |

Flow: `ud50CPii5LcJBzZgBfAl`.

**Prompt (as sent):** numbers and N.S.B. spelled out so they're read right; the tags set the delivery.
> [hushed, like a late-night sports commentator] Everyone's playing padel right now. ... But these eighteen? They're playing all night. ... This is N.S.B. Year Thirteen's twelve-hour overnight Padel Challenge. ... Thursday, eight-thirty p.m. First serve. ... One a.m. Still going. ... Four a.m. Chip's in bed... [deadpan] They're not. ... Seven a.m. Still serving. ... Eight-thirty. Racket down... straight to school. ... [warmly] Twelve hours. Eighteen players. Fourteen charities. ... They play all night. You chip in. ... Any amount helps. Link in bio.

**Edit:** `tools/cut_vo.py` levels take A (high-pass 80 Hz, gentle compression, **1.1× tempo**: the read ran 33.6 s against a 29 s script, loudness −14 LUFS) and cuts it into `vo-01.wav` … `vo-11.wav`, one per line. Each clip starts 60 ms before its speech. `tools/gen_scenes.py` places them:

| Clip | Line | Speech in the film (s) |
|---|---|---|
| vo-01 | Everyone's playing padel right now. | 0.30–2.10 |
| vo-02 | But these 18? They're playing all night. | 2.62–5.06 |
| vo-03 | This is NSB Year 13's 12-hour overnight Padel Challenge. | 5.62–9.84 |
| vo-04 | Thursday, 8:30pm. First serve. | 10.10–12.54 |
| vo-05 | 1am. Still going. | 13.10–14.91 |
| vo-06 | 4am. Chip's in bed… They're not. | 15.10–17.72 |
| vo-07 | 7am. Still serving. | 18.08–20.05 |
| vo-08 | 8:30. Racket down… straight to school. | 20.60–23.15 |
| vo-09 | 12 hours. 18 players. 14 charities. | 23.60–27.18 |
| vo-12 | Whatever you're collecting for, we're here for you. (cut 3: closes the film) | 27.60–30.49 |

Not used since cut 3 (the call to action was dropped): vo-10 "They play all night. You chip in." and vo-11 "Any amount helps. Link in bio.".

## Pick-up line (recorded for cut 2, used in cut 3, 16 Dec 2026)

The client approved the original film with one addition. **Line:** "Whatever you're collecting for, we're here for you."
**Voice and model:** the same, "Lynarya" (`v7uYkDmNwcM5BMLxmhqF`) on `eleven_v4`, free plan (the same licence caveat as above). One request, two takes.
**Prompt (as sent):** `[warmly] Whatever you're collecting for... we're here for you.`
**Cost:** 62 credits per take, 124 in all (5,281 → 5,157 left this month).

| Take | Generation | Used? |
|---|---|---|
| A | `42Mmh4LP31tpRg1ELLwy` (`elevenlabs/vo-pickup-take-a.mp3`, 3.63 s) | Yes: one continuous phrase, a natural pause after "for" |
| B | `mw1iGODE18c5igUoN9Wa` (`elevenlabs/vo-pickup-take-b.mp3`, 3.63 s) | No: a small break between "collecting" and "for" |

Flow: `BPKYOQ5Q3fF453cULnaZ`. `tools/cut_vo.py` levels it with the same chain (1.1× tempo), lowers it 0.7 dB to sit with vo-10 and vo-11, and cuts `vo-12.wav`.
