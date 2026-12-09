# Voiceover: generation log

| | |
|---|---|
| **Service** | ElevenLabs (hosted MCP), text to speech |
| **Model** | eleven_v4 |
| **Voice** | "Lynarya" (`v7uYkDmNwcM5BMLxmhqF`), the same voice as Door 01: warm, young, friendly British female |
| **Takes** | 2 from one request (the MCP default). Take A is used (`vo-take.mp3` = `../../../../elevenlabs/vo-take-a.mp3`). Take B, a near-identical read, is in `../../../../elevenlabs/vo-take-b.mp3`. |
| **Cost** | 312 characters (156 a take) on the account's free plan, 9 Dec 2026. The client is fine with the free plan for this Reel. |
| **ElevenLabs flow** | `dngSJbsf2Jd0ybiUm0JL` |

**Prompt (sent exactly as written):**

> [warmly] Whether half the team's already on their parents' sofa... or chasing the last train home... nobody gets left off the card. [playfully] Or the gift.

This is the brief's line, word for word. The ellipses ask for a pause at each place, so the read can be cut and laid on the plates.

**Processing:**
1. **Level and tighten the take.** High-pass at 80 Hz, a 3:1 compressor from −24 dB, loudnorm to −16 LUFS with a true peak of −1.5 dB, then 8% faster (`atempo=1.08`). Mono, 44.1 kHz. The take is 9.48 s; the plates give the voice about 8.3 s, so the read needed to be a touch brisker. At 1.08 the pitch is kept and the speed-up doesn't show.
2. **Find the lines.** silencedetect at −38 dB for 0.1 s finds pauses at 2.98–3.34, 5.12–5.58 (with a breath at 5.25–5.42, left out) and 7.40–7.70 s.
3. **Cut the clips.** Each line is cut inside its silence with `atrim` + `asetpts`, a 15 ms fade-in and a 60 ms fade-out.

| Clip | Levelled take (s) | In the film (s) | Over | Line |
|---|---|---|---|---|
| vo-01.wav | 0.00–3.10 | 0.15 (speech 0.25–3.13) | the door sting and the sofa | Whether half the team's already on their parents' sofa… |
| vo-02.wav | 3.22–5.16 | 3.25 (speech 3.37–5.15) | the train | …or chasing the last train home… |
| vo-03.wav | 5.47–7.52 | 5.22 (speech 5.33–7.15) | working from home | nobody gets left off the card. |
| vo-04.wav | 7.60–8.75 | 7.40 (speech 7.50–8.45) | the end card, under the line | Or the gift. |

Each line sits inside its place: "sofa" ends before the cut to the train at 3.2 s, "home" before the cut at 5.2 s, and "card" before the end card at 7.2 s.

**The mix in `index.html`:**
- **Music:** starts 0.825 s into its file, so the cuts at 1.2, 3.2, 5.2 and 7.2 s land on its beats (90 bpm) and the final chord lands at about 9.2 s. A volume lane holds it at 0.24 under the voice (0–8.6 s), then lifts it to 0.85 for the final chord.
- **Effects** sit under the voice: creak 0.55, chime 0.3 and whoosh 0.35 (the series sting), tap 0.3, rise 0.25, plinks 0.35, shimmer 0.18, sparkle 0.2.
- **Measured offline** with `sim_mix.py`: the voice is 10.2, 9.3, 8.9 and 11.3 dB above the music in its four lines, and the effects sit 13–17 dB under it on the plates. Measured on the render: −13.5 LUFS integrated, peaking at −1.0 dBFS, with no clipping.
