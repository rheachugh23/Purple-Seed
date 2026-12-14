# Zeus, ten years young: Instagram Reel

**Brand:** Right4Paws (premium dog nutrition)
**Channel:** Instagram Reels, 1080×1920, 30 fps
**Length:** 64.7 s. As short as possible without losing the story (v1 at 26 s lost the essence); the optional trims in `SCRIPT.md` would take it to ~51 s.
**Story:** Dhanu, co-founder, on caring for Zeus, a ten-year-old Dachshund.
**Status:** delivered for review, 14 Dec 2026: `export/2026-12-zeus-senior-dog-reel_1080x1920.mp4`. Script v2 and storyboard v1 approved the same day. Higgsfield: one plate (52 credits) and the music bed (9.6 credits). Review notes: `project/REVIEW.md`.

## Files

| File | What it is |
|---|---|
| `source-brief.md` | The brief, verbatim, and the footage log with Drive IDs |
| `source-transcript.md` | What Dhanu says, with timings |
| `transcript/` | Word- and segment-level timings (JSON) for the build |
| `STORYLINES.md` | The story Dhanu tells, round-1 feedback, and the v2 approach |
| `SCRIPT.md` | Script v2 in the four-column format, with the cut list |
| `higgsfield/PROMPTS.md` | The plate and the music bed: prompts, quotes and the generation log |
| `tools/` | `shots.py` (shot list; cuts the footage proxies), `captions.py` (subtitle groups), `dialogue/` (Dhanu's audio cut list and rebuild) |
| `footage/` | The five source clips (git-ignored; fetch them again from Drive). The project's per-shot proxies in `project/assets/footage/` are git-ignored too: rebuild them with `python3 tools/shots.py cut` |
| `project/` | The HyperFrames project. `STORYBOARD.md` and `boards/storyboard-onepager.png` are the storyboard |
| `export/` | The delivery file, `2026-12-zeus-senior-dog-reel_1080x1920.mp4` (H.264, ~9.5 Mbps, 77 MB). The 228 MB render master is git-ignored |

## Have (from the brand book and right4paws.com)

The logo vectors, colours, type rules, toe pattern, the current *Ultimate Diet – Toy & Small* packshot, the real food in a bowl, the campaign line (**More Time For Love**) and the handle (@right4pawsofficial). See `../../brand/BRAND.md`.

## Settled with Right4Paws (14 Dec 2026)

- **Fonts:** Degular and Sofia Pro supplied (git-ignored, `../../brand/fonts/`). No Venice Blvd, so headlines are Degular Display (the book's social font).
- **Product images:** none beyond the website, so the website packshot and bowl photo are used. The bowl is ~470 px across in the source; it's shown at 440 px, so it holds up.
- **Lower third:** "Dog breeder for 30 years" approved.
- **"Walking"** confirmed (both transcription models hear "working").
