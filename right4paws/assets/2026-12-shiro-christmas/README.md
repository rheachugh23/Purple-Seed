# Shiro's Christmas: Instagram post, December 2026

**Status:** design v4, 18 Dec 2026, waiting for a go. The line now reads "Merry Christmas."; the photo is in its original colours. Rendered in stand-in fonts (`export/shiro-christmas_1080x1350_DRAFT.png`) because the licensed fonts aren't in this checkout. Re-render once Degular Display Bold and Sofia Pro SemiBold are back in `source/assets/fonts/`.
**Channel:** Instagram feed, one image at 1080×1350 (4:5).
**Job:** a warm Christmas post: Shiro by the tree with the Right4Paws food for adult small dogs, in a natural home photo.
**End line:** "Merry Christmas." (Purple Seed, 18 Dec 2026, in place of the campaign line "More time for love."). The logo tagline still carries "Raw Made Right".

### v4 (feedback, 18 Dec 2026: "remove 'more time for love' and make it Merry Christmas")
- The line under the headline is now **Merry Christmas.** Same type and place.

### v3 (feedback, 18 Dec 2026: "colour grading in og is better")
- **No colour grade.** The photo keeps the colours it was shot in; `source/crop.py` only crops it to 4:5. Outside the pack, every pixel matches the original.
- The rest of v2 stays: the chair cropped out, the pack under the tree, the smaller logo tab.

### v2 (feedback, 18 Dec 2026: "can you edit the image in a way that it looks nicer?")
- **A photo edit** (dropped in v3): brighter and cleaner (whites less yellow, still warm), highlights roll off so the bulbs don't clip, a soft glow on the bulbs and their reflections in the floor, a little local contrast and vibrance, and a gentle vignette that darkens the door and the cabinet so the eye lands on Shiro, the tree and the pack. Nothing is added to or taken out of the picture by the grade.
- **Tighter crop:** 70 px off the left edge takes out the sliver of dining chair.
- **The pack sits under the tree** now, just below its lower branches, like a present (it was out on the floor to the left). That suits the headline. Its top catches the tree lights' warm glow.
- **Smaller logo tab** (logo 160 px wide, 122 px tall), so it sits more quietly in the corner.

v1 and v2 are in the git history.

## Brief (verbatim, 18 Dec 2026)

> i want to create a instagram post with shiro at the christmas tree and a right4paws adult food. Sharing the image below, Make it natural. it sjould just be an image with copy

Eight phone photos of Shiro (a Shih Tzu) by the Christmas tree came with it.

## The post

| | |
|---|---|
| Photo | Photo 5 of the 8: Shiro sitting on the right, looking at the camera, the lit tree behind, open marble floor on the left for the pack (`source/assets/images/shiro-tree-original.jpg`, as shot). `crop.py` crops it to 4:5 (x 70–1500, y 0–1788: the chair goes, the tree's star stays), in its own colours |
| Pack | **Ultimate Diet, Toy & Small Adult, 2 kg** (adult dogs 10+ months, Toy & Small breeds, 5–15 kg), the current pack from right4paws.com. A Shih Tzu is a Toy & Small dog |
| Headline | **All Shiro wanted for Christmas.** (Degular Display Bold, Cherry Red, on the floor, bottom-left) |
| Line | **Merry Christmas.** (Sofia Pro SemiBold, Cherry Red) |
| Logo | The special logo (brand book p.11): the white full logo on a Cherry Red tab with rounded bottom corners, hanging from the top edge, top-right (p.17). The photo is too busy up there for a plain logo; the tab keeps it readable and echoes the tab on the pack. Logo 160 px wide (122 px tall, above the 100 px minimum) |

Also exported: `export/shiro-christmas_1080x1350_photo-only.jpg`, the same picture with no type or logo, if the post should be the photo alone with the copy in the caption.

### Copy options (if the headline should change)
- "All Shiro wanted this year." / "Merry Christmas." (says "Christmas" once)
- "Shiro's been good this year." / "Merry Christmas."

## Caption

```text
Shiro's Christmas is sorted. What about your dog's? 🎄🐾
Tag a dog who's been good this year 👇
#RawMadeRight #ShihTzu #DogsAtChristmas
```

- Short, per the Right4Paws caption rule in `CLAUDE.md`: a hook that names the dog, one line that sends people on, three hashtags.
- Nothing repeats the image ("All Shiro wanted for Christmas", "Merry Christmas").
- If the post should sell: swap line 2 for "Ultimate Diet for small breeds, link in bio."

## How the pack got into the photo (nothing is AI-made)

`source/composite.py` stands the brand's own packshot (`../../brand/references/website/pack-ultimate-diet-toy-small-adult.png`, the same file as on the product page) on the floor beside Shiro. Shiro, the tree and the room are untouched.

- **Scale and place from the photo's perspective.** The phone was level and about 40 cm off the floor (horizon at row 980, from Shiro's height and the door). The box is taken as 30 cm tall, which puts it at 315 px with its base at row 1400, under the tree's lower branches, a little behind Shiro and clear of Shiro's shadow.
- **Facing the camera.** The website only has the flat front packshot (no 3D render), so the box faces the camera square-on, as if turned towards it. A thin top edge is added, since the camera sits about 10 cm above the box; it's the pack's plain cream, nothing drawn on it.
- **Light.** The cream is brought down to the level of Shiro's lit white fur, warmed and slightly muted to match the room. It is a little brighter on the right and top, where the ceiling light comes from, and its top edge picks up the tree lights' warm glow.
- **Floor.** A cast shadow runs left and back, as Shiro's does, just as dark and softening with distance; a contact shadow at the base; and a faint, fast-fading reflection in the polished marble.
- **Grain and softness** to match the phone photo.

## To check before posting

1. **Shiro's owner** is happy for the photo to be used, and whether to tag them (or Shiro's account).
2. **Shiro eats Right4Paws.** The post implies it. If Shiro isn't on it, the headline should change (e.g. "Merry Christmas from Shiro.", with no line under it).
3. **The pack is added in.** A real photo of Shiro with the pack would be the most honest version and drops straight into the same layout.
4. **Fonts.** The draft uses open stand-ins (Hanken Grotesk, Figtree). Final needs Degular Display Bold and Sofia Pro SemiBold.

## Rebuild

```bash
cd right4paws/assets/2026-12-shiro-christmas/source
python3 -I composite.py
python3 -I crop.py
NODE_PATH=$(npm root -g) node render.js
```
`source/assets/fonts/` is git-ignored (licensed fonts, public repo). Copy `Degular/Degular Display (14)/DegularDisplay-Bold.otf` (same name) and `Sofia Pro/Sofia Pro Semi Bold Az.otf` (as `SofiaPro-SemiBold.otf`) from `../../brand/fonts/`. Without them the page falls back to the stand-ins in the git-ignored `source/assets/fonts-standin/` (`HankenGrotesk.ttf` and `Figtree.ttf`, the variable fonts from github.com/google/fonts) and the export is named `_DRAFT`. With the real fonts in place, the render stops if a stand-in loads.
