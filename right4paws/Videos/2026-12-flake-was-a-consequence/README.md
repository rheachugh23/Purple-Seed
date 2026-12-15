# The flake was a consequence: a two-part Instagram Reel series

**Brand:** Right4Paws (premium dog nutrition)
**Channel:** Instagram Reels, 1080×1920, 30 fps, at his natural speed
**Length:** two Reels, each under a minute: Part 1 "Why MFCD" 57.2 s, Part 2 "The flake" 54.7 s (decision, 14 Dec 2026). The whole story, cut only between sentences, runs 108 s; the brief asked for "within 1 minute", and v1 squeezed it into 62 s but felt unnatural and incomplete.
**Story:** Dhanu, co-founder, on how MFCD came about and how the flake came out of the problems they hit along the way.
**Status:** Part 1 build 2 delivered, 15 Dec 2026, after the client's notes on it: the freezer plate and the door shot came out, and the drying-room plate is down to 2.1 s. Part 2 is build 1, waiting for its notes. Both are in `export/` and reviewed in `project/REVIEW.md`. Storyboard v1 approved 15 Dec 2026 ("Go ahead with 1080p"); the three Higgsfield plates and the music bed cost 308.6 credits. Script v3 (the two-part series) was approved the same day; v1 (62 s) was turned down as unnatural and incomplete, and v2 was the whole story in one 108 s film.

## Files

| File | What it is |
|---|---|
| `source-brief.md` | The brief, verbatim, and the footage log with the Drive ID |
| `source-transcript.md` | What Dhanu says, with timings, and the words to confirm by ear |
| `transcript/` | Word- and chunk-level timings (JSON) from `tools/transcribe.py` |
| `STORYLINES.md` | The story beats, what the cut removes, and the two ways to tell it |
| `SCRIPT.md` | Script v3: both parts in the four-column format, with their cut lists (v1 and v2 are in the git history) |
| `tools/dialogue/` | The word-level cut per part (`dialogue_edl.py <part>` → `dialogue_edl_part<N>.json`) and the de-noise and rebuild (`build.sh <part>`, `render_dialogue.py`) |
| `tools/track_dhanu.py` | Finds Dhanu's head in a frame (by his polo), for the per-shot crops |
| `tools/rough_cut.py` | The script-gate rough cut of one part: the cut talk in its framings, with grey cards for plates and brand frames |
| `footage/` | The source clip (git-ignored; fetch it again from Drive) |
| `previews/` | `rough-cut-part1.mp4`, `rough-cut-part2.mp4` (git-ignored; rebuild with `python3 -I tools/rough_cut.py <part>`) |
| `project/part1/`, `project/part2/` | One HyperFrames project per part (local renders always start at `index.html`): `STORYBOARD.md`, `boards/storyboard-part<N>.png` (the one-pager), `compositions/` (title, name card, cards, plate sketches, end card, subtitles), `assets/` |
| `project/part<N>/assets/audio/dialogue.wav` | Dhanu's voice for each part, cut and de-noised (rebuild with `bash tools/dialogue/build.sh <part>`) |
| `project/part<N>/assets/stills/` | Stills of the take in each shot's framing, for the storyboard (`python3 -I tools/stills.py <part>`) |
| `tools/shots.py` | The shot list and framings of both parts, shared by the rough cut, the stills and the picture track |
| `tools/picture.py` | Each part's footage, cut to its dialogue in the shot framings, as one video (`project/part<N>/assets/footage/picture.mp4`, git-ignored; `python3 -I tools/picture.py <part>`) |
| `tools/captions.py` | Each part's subtitle groups, timed from the word timings through the cut (`python3 -I tools/captions.py <part>`) |
| `CAPTIONS.md` | The Instagram captions for both Reels |
| `project/REVIEW.md` | The build review of both parts: creative calls, measurements, notes ranked, the weakest shot |
| `export/` | The two Reels: `2026-12-flake-was-a-consequence_part1_1080x1920.mp4` (57.2 s), `…_part2_1080x1920.mp4` (54.7 s) |
| `higgsfield/PROMPTS.md` | The three plates and the music bed: prompts, quotes and the generation log. The plates live in `project/part<N>/assets/plates/`, the bed in each part's `assets/audio/` (with `CREDITS.md`; the Epidemic Sound effects are git-ignored) |

## Have (from the brand book and right4paws.com)

The logo vectors, colours, type rules, toe pattern, the real flakes in their red bowl (website photo; cut out in the Zeus reel project), the logo tagline (**Raw Made Right**, the end line of Part 2), the MFCD copy ("Made with the science of MFCD.") and the handle (@right4pawsofficial). See `../../brand/BRAND.md`.

## Fonts

Degular and Sofia Pro came from the client on 15 Dec 2026. They live in the git-ignored `../../brand/fonts/` (the repo is public), with copies in each project's git-ignored `assets/fonts/`.
