# Voiceover: generation log

| | |
|---|---|
| **Service** | ElevenLabs (hosted MCP), text to speech |
| **Model** | eleven_v4 |
| **Voice** | "Lynarya" (`v7uYkDmNwcM5BMLxmhqF`), an ElevenLabs library voice: warm, young, friendly British female ("vlog voice"). Chosen to be chatty rather than announcer-like, for a cosy Instagram Reel. |
| **Takes** | 2 from one request (the MCP default). Take B is used (`vo-take.mp3`). Take A, a near-identical read, is in `../../../../elevenlabs/vo-take-a.mp3`. |
| **Cost** | 316 characters (158 a take) on the account's free plan, 9 Dec 2026. The client is fine with the free plan for this Reel. |
| **ElevenLabs flow** | `4rVsmmSBKLLepxrmJYqp` |

**Prompt (sent exactly as written):**

> [warmly] Door one. [playfully] Before the office party, the school-run chaos and three weeks of "is it Friday yet?"... [happy] here's Chip to kick things off.

This is the brief's VO with "hot chocolate in hand" taken out. The person chose that on 9 Dec 2026 because Chip in this film (render 139 + Santa hat) holds no mug. The hands in the window shot hold the hot chocolate instead.

**Processing:**
1. **Level the take.** High-pass at 80 Hz, a 3:1 compressor from −24 dB, then loudnorm to −16 LUFS with a true peak of −1.5 dB. Mono, 44.1 kHz.
2. **Find the lines.** silencedetect at −38 dB for 0.12 s finds pauses at 0.98–1.45 s and 6.98–7.37 s.
3. **Cut the clips.** Each line is cut inside its silence with `atrim` + `asetpts`, a 15 ms fade-in and a 60 ms fade-out.

| Clip | Take (s) | In the film (s) | Line |
|---|---|---|---|
| vo-01.wav | 0.00–1.15 | 0.05 ("Door" at 0.21) | Door one. |
| vo-02.wav | 1.35–7.12 | 1.35 (speech 1.45–6.95) | Before the office party, the school-run chaos and three weeks of "is it Friday yet?" |
| vo-03.wav | 7.28–9.32 | 7.15 ("here's" 7.31, "Chip" 7.79, ends 8.85) | here's Chip to kick things off. |

**The mix in `index.html`:**
- **Voice clips:** grouped as `voiceover`.
- **Music:** starts 0.5 s into its file, so its final chord lands at 9.555 s. A volume lane holds it at 0.28 under the voice (0–8.8 s), then lifts it to 0.85 for the final chord. There's no carve.
- **Effects:** turned down under the voice. Creak 0.55, chime 0.3, push whoosh 0.35, sparkle 0.25, pull whoosh 0.3.
- **Measured offline** with `sim_mix.py`: the voice sits 10.3–11.6 dB above the music in each line, and the whole mix is −15.9 LUFS, peaking at −3.1 dBFS.

**Licence:** ElevenLabs's free plan doesn't include a commercial licence. The client has accepted the free-plan read for this Reel (9 Dec 2026), so it posts as is. If that changes, upgrade the account (Starter or above) and regenerate the same prompt with the same voice: about 160 characters, and the cut points above still apply if the read comes out the same length.
