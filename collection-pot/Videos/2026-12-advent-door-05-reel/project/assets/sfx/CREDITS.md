# Sound effect credits

The door sting uses the same files as Bonus 1 (`2026-12-advent-bonus-1-class-chat`) and Door 01, so every advent Reel's sting sounds the same.

## Epidemic Sound (through the Higgsfield sound-effect library)

Used under the Epidemic Sound licence that comes with the Higgsfield account. Check that the account's licence covers paid social before boosting the post.

| File | Epidemic Sound title | ID | Use |
|---|---|---|---|
| `es-door-creak.mp3` | Doors, Creak, Wood, Clicky, Weak, Short, Small | `b1af0011-e329-4bf0-899b-d03e41db9a08` | The advent door opens (0.3 s) |

## Pixabay

These come from the HyperFrames sound-effect set, sourced from [Pixabay](https://pixabay.com/sound-effects/) under the [Pixabay Content License](https://pixabay.com/service/license-summary/) (commercial use allowed, no attribution required). Copied from Bonus 1's `assets/sfx/`.

| File | Use |
|---|---|
| `chime.mp3` | The bell shimmer on the door sting (0.3 s), and again, quieter, as the full Pot glows (6.31 s) |
| `whoosh-short.mp3` | The push through the door (0.85 s) |
| `click-soft.mp3` | Each thumb press (1.71, 3.71, 5.71 s) |
| `pop-high.mp3` | Each small Pot leaves the phone (1.86, 3.86, 5.86 s) |
| `plink-1.mp3`, `plink-2.mp3`, `plink-3.mp3` | Each small Pot lands in the big one (2.35, 4.365, 6.377 s). They're `pop.mp3` from the same set, raised 0, 2 and 4 semitones (`ffmpeg -af asetrate=44100*r,aresample=44100`), so the Pot rises in pitch as it fills. |
| `sparkle.mp3` | Chip pops up (7.8 s) |

## Music

`../audio/music-bed.mp3` was generated with ElevenLabs Music on Higgsfield for this film. Details are in `../../../higgsfield/PROMPTS.md`.
