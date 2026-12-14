# Higgsfield plates

Plate 1 was quoted with storyboard v1 and generated after the go (14 Dec 2026). The music bed was generated at the build. 61.6 credits in all (balance 2,238.67 → 2,177.07).

## Plan

| # | Plate | Serves | Take | Status |
|---|---|---|---|---|
| 1 | Red bowl set down on the mint-green bench, contents hidden | "and he has a great diet" (film 23.76–25.91 s) | 4 s (the model's minimum), 2.15 s used (0.25–2.40) | generated, used |

### Plate 1: prompt (as quoted)

**Model:** Cinema Studio Video 3.0 (`cinematic_studio_3_0`), as on the Collection Pot reels · 9:16 · 4 s · genre `drama` · no audio (the film has its own sound).

> Vertical 9:16, one continuous shot, locked-off camera exactly at the height of a bench top, soft overcast morning daylight. A mint-green painted metal bench on the shaded verandah of a white house, with pale-green window grilles softly out of focus behind. At about one second, a hand and forearm enter from the upper right and gently set a plain glossy red pet-food bowl down in the centre of the bench, then withdraw by about three seconds. The camera stays level with the bowl's rim, so nothing inside the bowl is visible. The middle of the frame above the bowl stays calm and plain. Natural documentary look, like a phone clip. Only one hand and forearm are ever in frame, realistic skin, five fingers, never a face or head. No dog, no text, letters or logos anywhere, no packaging, no food visible.

**Quote** (`estimate_video_cost`, 14 Dec 2026; the price depends on model, resolution and length, not the prompt): **1080p 4 s = 52 credits** (recommended: it matches the 1728×3072 footage) · 720p 4 s = 20 credits. Balance at quoting: 2,238.67 credits. One take, `count` 1.

- It matches the verandah in `footage/dji_0354.mp4` so the cut feels like the same morning.
- The red bowl echoes the brand's product shots (book p.45; the website's top-down shot of the food in a red bowl).
- **No food in the plate.** Right4Paws food is gently dehydrated raw food and the brand positions against kibble; AI-made food would misrepresent it. The real food appears only in the brand frame at 51.7 s, from the brand's own photo.
- The pack is composited in HyperFrames from `brand/references/website/pack-ultimate-diet-toy-small-adult.png`, never generated.

## Music bed

**Model:** ElevenLabs Music v2.5 (`elevenlabs_music_v2_5`) on Higgsfield · 66 s · one take · prompt as sent:

> Warm, gentle instrumental for a heartfelt short film about an old dog and the man who loves him. Fingerpicked nylon acoustic guitar and soft felt piano, a light shaker, about 90 bpm, hopeful and tender, unhurried. It stays sparse, quiet and low in the mid-range for the first 52 seconds so a man's speaking voice sits clearly on top, with a gentle lift at 52 seconds, a warm swell with soft strings at 58 seconds, and it resolves with a soft final chord at 63 seconds that rings out to 66 seconds. No vocals, no drum kit, no build-ups or drops.

Measured (it can't be heard here): −17.3 LUFS, LRA 6.4. It is flat to 52 s, lifts at 52 s and 58 s, and decays from 62 s (−25 dB) to its last chord by 65 s. In the film it sits about 11–17 dB under Dhanu's voice (volume 0.26–0.3) and comes up to full on the end card.

## Generation log

| File | Model | Settings | Credits | Used |
|---|---|---|---|---|
| `project/assets/plates/plate-1.mp4` (job baa8e743-65cf-4858-a30a-96de99e7be42) | Cinema Studio Video 3.0 | 9:16, 1080p, 4 s, drama, no audio, count 1 | 52 | Yes. The hand lowers the bowl from 0.5 s, it touches the bench at about 1.12 s, the hand leaves by 2.25 s. Nothing in the bowl shows; no face, no dog. The hand is lighter-skinned than Dhanu's (see REVIEW.md). |
| `project/assets/audio/music-bed.mp3` (job fc3bb96f-3488-4758-8802-b87c402bb1e2) | ElevenLabs Music v2.5 | 66 s, count 1 | 9.6 | Yes, whole bed from 0 s, faded out at 64.7 s |
