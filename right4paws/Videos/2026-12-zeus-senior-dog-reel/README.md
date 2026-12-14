# Zeus, ten years young: Instagram Reel

**Brand:** Right4Paws (premium dog nutrition)
**Channel:** Instagram Reels, 1080×1920, 30 fps (rendered at 60 fps so the sped-up versions retime cleanly)
**Length:** 64.7 s at normal speed; 58.8 s at 1.1× and 53.9 s at 1.2×, for Right4Paws to choose. As short as possible without losing the story (v1 at 26 s lost the essence); the optional trims in `SCRIPT.md` would take it to ~51 s.
**Story:** Dhanu, co-founder, on caring for Zeus, a ten-year-old Dachshund.
**Status:** delivered for review, 14 Dec 2026: `export/2026-12-zeus-senior-dog-reel_1080x1920.mp4`. Script v2 and storyboard v1 approved the same day. Higgsfield: one plate (52 credits) and the music bed (9.6 credits). Review notes: `project/REVIEW.md`. **Build 2, the same day, after feedback:** Dhanu's voice de-noised, and 1.1× and 1.2× versions made (`tools/speed.sh`).

## Files

| File | What it is |
|---|---|
| `source-brief.md` | The brief, verbatim, and the footage log with Drive IDs |
| `source-transcript.md` | What Dhanu says, with timings |
| `transcript/` | Word- and segment-level timings (JSON) for the build |
| `STORYLINES.md` | The story Dhanu tells, round-1 feedback, and the v2 approach |
| `SCRIPT.md` | Script v2 in the four-column format, with the cut list |
| `higgsfield/PROMPTS.md` | The plate and the music bed: prompts, quotes and the generation log |
| `tools/` | `shots.py` (shot list; cuts the footage proxies), `captions.py` (subtitle groups), `dialogue/` (Dhanu's audio cut list, de-noise and rebuild), `speed.sh` with `speed_audio.py` (the 1.0×, 1.1× and 1.2× files from the 60 fps master) |
| `footage/` | The five source clips (git-ignored; fetch them again from Drive). The project's per-shot proxies in `project/assets/footage/` are git-ignored too: rebuild them with `python3 tools/shots.py cut` |
| `project/` | The HyperFrames project. `STORYBOARD.md` and `boards/storyboard-onepager.png` are the storyboard |
| `export/` | Three delivery files, H.264 ~9.7 Mbps: `2026-12-zeus-senior-dog-reel_1080x1920.mp4` (normal speed, 64.7 s, 78 MB), `…_1.1x.mp4` (58.8 s, 72 MB) and `…_1.2x.mp4` (53.9 s, 67 MB). The 60 fps render master (281 MB) is git-ignored |

## Have (from the brand book and right4paws.com)

The logo vectors, colours, type rules, toe pattern, the current *Ultimate Diet – Toy & Small* packshot, the real food in a bowl, the campaign line (**More Time For Love**) and the handle (@right4pawsofficial). See `../../brand/BRAND.md`.

## Settled with Right4Paws (14 Dec 2026)

- **Fonts:** Degular and Sofia Pro supplied (git-ignored, `../../brand/fonts/`). No Venice Blvd, so headlines are Degular Display (the book's social font).
- **Product images:** none beyond the website, so the website packshot and bowl photo are used. The bowl is ~470 px across in the source; it's shown at 440 px, so it holds up.
- **Lower third:** "Dog breeder for 30 years" approved.
- **"Walking"** confirmed (both transcription models hear "working").
