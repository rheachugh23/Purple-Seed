# Voiceover: generation log

| | |
|---|---|
| **Service** | ElevenLabs (hosted MCP), text to speech |
| **Model** | eleven_v4 |
| **Voice** | "Lynarya" (`v7uYkDmNwcM5BMLxmhqF`), the same voice as Doors 01 and 05: warm, young, friendly British female |
| **Takes** | 2 from one request (the MCP default). Take A is used (`vo-take.mp3` = `../../../../elevenlabs/vo-take-a.mp3`). Take B, a near-identical read, is in `../../../../elevenlabs/vo-take-b.mp3`. |
| **Cost** | 268 ElevenLabs credits on the account's free plan, 9 Dec 2026. The client was fine with the free plan for Door 05; **not yet confirmed for Door 07** (see the delivery note). |
| **ElevenLabs flow** | `4dtRhYLd0AN3AGIljOi5` (take A: generation `AFPKPxYcmTIGKohiquwy`) |

**Prompt (sent exactly as written):**

> [deadpan] Fairy lights tangled? Check. ... Food shop still to do? Check. ... [warmly] At least the group gift only takes a few clicks.

This is the brief's line, word for word. The ellipses ask for a pause after each "Check.", so the read can be cut and laid on the plates.

**Processing:**
1. **Level and tighten the take.** High-pass at 80 Hz, a 3:1 compressor from −24 dB, loudnorm to −14 LUFS with a true peak of −1.5 dB, then 12% faster (`atempo=1.12`). Mono, 44.1 kHz. The take is 8.12 s; the cuts give the voice about 7.2 s, so the read needed to be brisker. At 1.12 the pitch is kept; the deadpan "Check."s stay deadpan.
2. **Find the lines.** silencedetect at −38 dB for 0.1 s finds pauses at 1.44–1.61 (before the first "Check."), 2.13–2.53, 3.62–3.91 (before the second "Check.") and 4.30–4.75 s.
3. **Cut the clips.** Each line is cut inside its silence with `atrim` + `asetpts`, a 15 ms fade-in and a 60 ms fade-out.

| Clip | Levelled take (s) | In the film (s) | Over | Line |
|---|---|---|---|---|
| vo-01.wav | 0.06–2.17 | 0.46 (speech 0.54–2.52; "Check." 2.02) | the door sting and the fairy lights | Fairy lights tangled? Check. |
| vo-02.wav | 2.45–4.52 | 2.578 (speech 2.66–4.43; "Check." 4.04) | the fridge | Food shop still to do? Check. |
| vo-03.wav | 4.62–7.22 | 5.967 (speech 6.10–8.56) | the phone, running on into the end card | At least the group gift only takes a few clicks. |

Each "Check." starts as its box ticks (2.02 and 4.04 s). The sellotape has no line: its box ticks on the picture alone (5.45 s), in the music's last bars before the drop. The last line runs 0.66 s past the cut to the end card, so "a few clicks" is heard as the headline "Group gift: sorted in a few clicks." lands.

**The mix in `../../../index.html`:**
- **Music** (`../music-bed.mp3`: the Higgsfield take, +7 dB through a limiter, as it came back at −27.3 LUFS): starts 1.677 s into its file, so the cuts at 1.2, 2.64, 4.54 and 5.96 s land on its beats (126 bpm) and its drop (the percussion stops and a low boom hits) lands on the calm cut at 5.96 s. A volume lane holds it at 0.95 over the chaos, ducks the boom to 0.3 under the start of the last line, then lifts the calm chord to 1.0 from 7.2 s. The chord has decayed by about 9.5 s, so the end card's last half-second is near silence.
- **Effects** sit under the voice (see `../../sfx/CREDITS.md`).
- **Measured offline** with the brand-reel skill's `sim_mix.py`: the voice is 9.3, 9.3 and 13.0 dB above the music in its three lines, and the effects sit 10–19 dB under it. **Measured on the render:** −12.9 LUFS integrated, peaking at −1.2 dBFS, with no clipping. The mix was measured, not listened to.
