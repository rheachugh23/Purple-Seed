# Audio in this film

| File | What | Source and licence |
|---|---|---|
| `dialogue.wav` | Dhanu's own sync sound, cut word by word, de-noised locally with RNNoise (`tools/dialogue/models/sh.rnnn`), levelled to −16 LUFS | Right4Paws footage (`dji_0354`, `dji_0356`); rebuild with `../../../tools/dialogue/build.sh` |
| `music-bed.mp3` | 66 s acoustic bed | Generated on Higgsfield with ElevenLabs Music v2.5 (job fc3bb96f-3488-4758-8802-b87c402bb1e2); prompt in `../../../higgsfield/PROMPTS.md` |
| `sfx-bowl-set-down.mp3`, `sfx-bowl-set-down-b.mp3` (8% higher) | The bowl touching the bench (plate, 24.63 s) and the yellow frame (52.95 s) | Epidemic Sound "Glass Jar, Set Down On Wood 02", downloaded via Higgsfield for this video. Licensed for use in the video only, so git-ignored; re-download with `download_sound_effect` (epidemic_sound:d933eb3d-05cc-4b66-bc43-902b03ba7214) |
| `sfx-tick.mp3` | Tick as 20 locks in (43.08 s) | `click-soft.mp3` from the media-use skill's Pixabay set, Pixabay Content License (free commercial use, no attribution required) |
