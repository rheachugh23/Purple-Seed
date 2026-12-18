# What does MFCD stand for? Instagram Story, December 2026

**Status:** final, 18 Dec 2026. **Set B (Pink, then Blue)** was picked and is rendered in the licensed fonts: `export/mfcd-story_b_1080x1920_01.png` and `_02.png`, with `export/mfcd-story_review-sheet.png` showing the Story UI zones. The `_DRAFT` files in `export/` are the v1 stand-in-font renders of both sets. They're out of date and can be deleted.
**Channel:** Instagram Stories, 2 frames at 1080×1920.
**Job:** a quick question and answer on MFCD that sends people to Dhanu's video on the process.
**End:** the logo tagline "Raw Made Right" is on both frames, and the copy plays on it ("It's how we make raw, right."). This piece is about the food and how it's made, so it doesn't close on "More time for love."

## Brief (verbatim, 18 Dec 2026)

> I want to create an instagram story carousel for right4paws.
> Attaching a screenshot of a design that doesnt work but the content is fine. Please design is as per the brand guideline.

The screenshot showed two frames in several colourways (purple, green):
1. A paper note pinned to the top: "What does MFCD stand for?", with Dhanu cut out below it.
2. "Multi-Factor Controlled Dehydration.", with the food in a red bowl (or on drying racks), then "It's how we make raw, right. Our watch our founder Dhanu Roy explain the process in our latest video."

## Frames

| # | Field (set B, picked · set A) | Headline | Line | Picture | Cue |
|---|---|---|---|---|---|
| 1 · Question | Pink · Yellow | What does **MFCD** stand for? | | Dhanu, from the MFCD talk, on the bottom edge | Tap to find out → |
| 2 · Answer | Blue · Green | Multi- / Factor / Controlled / Dehydration. | **It's how we make raw, right.** Watch our founder **Dhanu Roy** explain the process in our latest video. | The food in its red bowl (brand photo) | Link sticker to the video, added in Instagram |

**Copy:** as supplied, with one fix: "Our watch our founder…" now reads "Watch our founder…". The only addition is the "Tap to find out" pill on frame 1, so the first frame ends on a reason to keep going, as every Right4Paws slide before the payoff does. It can come out.

## Why the mock-up didn't work, and what changed

| Mock-up | Brand rule | Now |
|---|---|---|
| No logo | Logo top-right, in its clear space (pp.15–17) | Full red logo top-right on both frames, placed below the Story header |
| White and yellow text on Purple | On a secondary colour, text is Cherry Red or another secondary (p.24). Cherry Red on Purple is too low-contrast to read | Cherry Red text on Pink, then Blue (set B, picked). Set A used Yellow, then Green. Purple is left out |
| A pinned paper note | Not a brand graphic. The brand's graphic is the toe pattern (pp.39–42) | The question is set big in Degular Display. Two single toes, white at 50%, crop in from the edges |
| Round blobs along the top edge | The toes are single toes of the paw, scaled up and cropped | The real toe shapes, from the logo's paw vectors |
| The food on drying racks (two variants) | The food is only ever shown in a bowl (p.45; `CLAUDE.md`) | The bowl only |
| Small, light body text near the bottom edge | Text has to stay clear of the Story UI | Every word sits between the Story header (top 250 px) and the reply bar. The bottom of frame 2 is left free for the link sticker |
| The headline split oddly across lines ("MULTI-FACTOR / CONTROLLED / DEHYDRATION.") | | One word a line, so the initials M, F, C and D run down the left edge and spell out the answer |

## Pictures

- **Dhanu** (`source/assets/images/dhanu-cutout.png`, 797×601) is a frame of the MFCD talk itself (`../../Videos/2026-12-flake-was-a-consequence`, `dji_0297.mp4` at 94.5 s, Drive ID in that folder's `source-brief.md`). He has both hands open, mid-explanation, and looks back towards the question. It's cut out with rembg's `birefnet-portrait` model and cropped straight just above the table. Nothing was added or redrawn. The mock-up's photo (Dhanu in a black T-shirt) wasn't in the repo. If you'd rather use it, send the original, and it drops into the same spot.
- **The food** is the brand's own top-down bowl photo (`food-bowl-cutout-475.png`, the cutout made for the Zeus reel). The client has no hi-res original, so it's shown at 540 px (1.14×).
- `source/prep.py` scales both to their display size (Lanczos, then a light unsharp mask). Run it again if a size changes in `index.html`.
- Neither picture is AI-made.

## Layout notes

- **Story safe zones:** the logo and all text sit below 236 px (the progress bar, name and close button) and above about 1,740 px (the reply bar). Dhanu's hands run under the reply bar; his face doesn't. `export/mfcd-story_review-sheet*.png` shows both zones, and where the link sticker goes on frame 2.
- **Type:** Degular Display Bold headlines with no extra tracking (it's already tight; negative tracking made letters touch). "MFCD" is 360 px, the lines around it 124 px, and the answer 150 px. Sofia Pro Bold for the subline, Regular for the line, SemiBold for the tap pill. Margins are 80 px.
- **Fonts:** Degular and Sofia Pro, re-supplied by Purple Seed on 18 Dec 2026, are in the git-ignored `../../brand/fonts/` (`Degular/`, `Sofia Pro/`).
- **Brand:** one pastel per frame, with Cherry Red and white. The full logo is red, 210 px wide (160 px tall, above the 100 px minimum). The toes are white at 50%.

## To post

1. Add Instagram's **link sticker** on frame 2, in the marked spot below the copy. Link it to the MFCD Reel (the flake reel, Part 1 "Why MFCD"). A drawn button wouldn't be tappable, so the design leaves the space and the sticker does the job.
2. Post set B in order: `mfcd-story_b_1080x1920_01.png`, then `_02.png`.

## To check with the client

1. **Dhanu's surname.** The mock-up says "Dhanu Roy". Our brand notes only have "Dhanu", so please confirm the spelling.
2. **The photo.** It's a frame from the video, so it's a little softer than a still photo would be. A proper portrait from the same shoot would be sharper.

## Rebuild

```bash
cd right4paws/assets/2026-12-mfcd-story/source
python3 -I prep.py
NODE_PATH=$(npm root -g) node render.js --both
```
`source/assets/fonts/` is git-ignored (licensed fonts, public repo). Copy these four from `../../brand/fonts/`: `Degular/Degular Display (14)/DegularDisplay-Bold.otf` (same name), and `Sofia Pro/Sofia Pro Regular Az.otf`, `Sofia Pro Semi Bold Az.otf` and `Sofia Pro Bold Az.otf` (as `SofiaPro-Regular.otf`, `SofiaPro-SemiBold.otf` and `SofiaPro-Bold.otf`). If any are missing, the page falls back to open stand-ins (Hanken Grotesk and Figtree, in the git-ignored `source/assets/fonts-standin/`), and `render.js` names every file `_DRAFT`. Without a flag it renders set B, the picked one. `--both` adds set A. With the real fonts in place, the render stops if a stand-in font loads.
