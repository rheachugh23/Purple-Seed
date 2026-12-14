# The flake was a consequence: a two-part Instagram Reel series

**Brand:** Right4Paws (premium dog nutrition)
**Channel:** Instagram Reels, 1080×1920, 30 fps (mastered at 60 fps so the speed-up retimes cleanly)
**Length:** two Reels, each under a minute: Part 1 "Why MFCD" 56.5 s, Part 2 "The flake" 54.2 s (decision, 14 Dec 2026). The whole story, cut only between sentences, runs 108 s; the brief asked for "within 1 minute", and v1 squeezed it into 62 s but felt unnatural and incomplete.
**Story:** Dhanu, co-founder, on how MFCD came about and how the flake came out of the problems they hit along the way.
**Status:** script v3 (the two-part series), 14 Dec 2026, waiting for the go. v1 (62 s) was turned down as unnatural and incomplete; v2 was the whole story in one 108 s film. Nothing generated on Higgsfield yet.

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
| `project/assets/audio/dialogue-part1.wav`, `-part2.wav` | Dhanu's voice for each part, cut and de-noised (rebuild with `bash tools/dialogue/build.sh <part>`) |

## Have (from the brand book and right4paws.com)

The logo vectors, colours, type rules, toe pattern, the real flakes in their red bowl (website photo; cut out in the Zeus reel project), the logo tagline (**Raw Made Right**, the end line of Part 2), the MFCD copy ("Made with the science of MFCD.") and the handle (@right4pawsofficial). See `../../brand/BRAND.md`.

## Needed before the storyboard

- **Fonts:** Degular and Sofia Pro. They're git-ignored (`../../brand/fonts/`), so they aren't in this checkout.
