# The flake was a consequence: Instagram Reel

**Brand:** Right4Paws (premium dog nutrition)
**Channel:** Instagram Reels, 1080×1920, 30 fps (mastered at 60 fps so the speed-up retimes cleanly)
**Length:** 62.0 s at natural speed; 59.6 s delivered at 1.04×. The brief asks for "within 1 minute", cutting repetition, empty spaces and repeated information.
**Story:** Dhanu, co-founder, on how MFCD came about and how the flake came out of the problems they hit along the way.
**Status:** script v1, 14 Dec 2026, waiting for the go. Nothing generated on Higgsfield yet.

## Files

| File | What it is |
|---|---|
| `source-brief.md` | The brief, verbatim, and the footage log with the Drive ID |
| `source-transcript.md` | What Dhanu says, with timings, and the words to confirm by ear |
| `transcript/` | Word- and chunk-level timings (JSON) from `tools/transcribe.py` |
| `STORYLINES.md` | The story beats, what the cut removes, and the two ways to tell it |
| `SCRIPT.md` | Script v1 in the four-column format, with the cut list, add-backs and speed options |
| `tools/dialogue/` | The word-level cut (`dialogue_edl.py` → `dialogue_edl.json`) and the de-noise and rebuild (`build.sh`, `render_dialogue.py`) |
| `tools/track_dhanu.py` | Finds Dhanu's head in a frame (by his polo), for the per-shot crops |
| `tools/rough_cut.py` | The script-gate rough cut: the cut talk in its framings, with grey cards for plates and brand frames |
| `footage/` | The source clip (git-ignored; fetch it again from Drive) |
| `previews/` | `rough-cut-v1.mp4` (git-ignored; rebuild with `python3 -I tools/rough_cut.py`) |
| `project/assets/audio/dialogue.wav` | Dhanu's voice, cut and de-noised (rebuild with `bash tools/dialogue/build.sh`) |

## Have (from the brand book and right4paws.com)

The logo vectors, colours, type rules, toe pattern, the real flakes in their red bowl (website photo; cut out in the Zeus reel project), the campaign line (**More Time For Love**), the MFCD copy ("Made with the science of MFCD.") and the handle (@right4pawsofficial). See `../../brand/BRAND.md`.

## Needed before the storyboard

- **Fonts:** Degular and Sofia Pro. They're git-ignored (`../../brand/fonts/`), so they aren't in this checkout.
