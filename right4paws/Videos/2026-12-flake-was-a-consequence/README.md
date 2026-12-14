# The flake was a consequence: Instagram Reel

**Brand:** Right4Paws (premium dog nutrition)
**Channel:** Instagram Reels, 1080×1920, 30 fps (mastered at 60 fps so the speed-up retimes cleanly)
**Length:** to be decided. The whole story, cut only between sentences, runs 108 s. Recommended: a two-part series, each part under a minute (~56 s and ~55 s). The brief asked for "within 1 minute"; v1 got there at 62 s but felt unnatural and incomplete.
**Story:** Dhanu, co-founder, on how MFCD came about and how the flake came out of the problems they hit along the way.
**Status:** script v2, 14 Dec 2026, waiting for the go and the length decision. v1 (62 s) was turned down as unnatural and incomplete. Nothing generated on Higgsfield yet.

## Files

| File | What it is |
|---|---|
| `source-brief.md` | The brief, verbatim, and the footage log with the Drive ID |
| `source-transcript.md` | What Dhanu says, with timings, and the words to confirm by ear |
| `transcript/` | Word- and chunk-level timings (JSON) from `tools/transcribe.py` |
| `STORYLINES.md` | The story beats, what the cut removes, and the two ways to tell it |
| `SCRIPT.md` | Script v2 in the four-column format, with the cut list and the length options (v1 is in the git history) |
| `tools/dialogue/` | The word-level cut (`dialogue_edl.py` → `dialogue_edl.json`) and the de-noise and rebuild (`build.sh`, `render_dialogue.py`) |
| `tools/track_dhanu.py` | Finds Dhanu's head in a frame (by his polo), for the per-shot crops |
| `tools/rough_cut.py` | The script-gate rough cut: the cut talk in its framings, with grey cards for plates and brand frames |
| `footage/` | The source clip (git-ignored; fetch it again from Drive) |
| `previews/` | `rough-cut-v2.mp4` (git-ignored; rebuild with `python3 -I tools/rough_cut.py`) |
| `project/assets/audio/dialogue.wav` | Dhanu's voice, cut and de-noised (rebuild with `bash tools/dialogue/build.sh`) |

## Have (from the brand book and right4paws.com)

The logo vectors, colours, type rules, toe pattern, the real flakes in their red bowl (website photo; cut out in the Zeus reel project), the logo tagline (**Raw Made Right**, the end line here), the MFCD copy ("Made with the science of MFCD.") and the handle (@right4pawsofficial). See `../../brand/BRAND.md`.

## Needed before the storyboard

- **Fonts:** Degular and Sofia Pro. They're git-ignored (`../../brand/fonts/`), so they aren't in this checkout.
