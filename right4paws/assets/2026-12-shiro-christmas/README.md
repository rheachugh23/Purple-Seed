# Shiro's Christmas: Instagram post, December 2026

**Status:** design v4 plus option B v2, 18 Dec 2026, waiting for a pick. v4 is Shiro's own photo by the tree (`export/shiro-christmas_1080x1350_DRAFT.png`); option B puts the same Shiro and pack in a new Christmas living room (`export/shiro-christmas-b_1080x1350_DRAFT.png`). Both are rendered in stand-in fonts because the licensed fonts aren't in this checkout. Re-render once Degular Display Bold and Sofia Pro SemiBold are back in `source/assets/fonts/`.
**Channel:** Instagram feed, one image at 1080×1350 (4:5).
**Job:** a warm Christmas post: Shiro by the tree with the Right4Paws food for adult small dogs, in a natural home photo.
**End line:** "Merry Christmas." (Purple Seed, 18 Dec 2026, in place of the campaign line "More time for love."). The logo tagline still carries "Raw Made Right".

### Option B v2 (feedback, 18 Dec 2026: "shiro and the box are placed unnaturally. Add shadows and make it look natural")
- **The room is mirrored,** so its light comes from the front right, as on Shiro in the photo. Before, the room was lit from the left and Shiro from the right, which is much of why Shiro looked stuck on. The tree and presents are now on the left. Shiro is never mirrored, so the markings stay true.
- **Shiro is toned to the room.** In this room, anything upright faces away from the high light and is darker than the rug (the white present's front reads 0.26 linear luminance, the rug 0.41). Shiro was at 0.43, brighter than the rug. Shiro's brightest fur is now 0.33, warmed to the presents' colour, with the photo's hard light softened a little by a gentle tone curve. Shiro's pixels are only toned, never generated.
- **Real cast shadows.** Shiro (as a solid, about 22 cm deep) and the box (30 × 9 cm) are projected onto the floor from a soft light at the front right, 45 degrees up, layer by layer by height, each layer softer the higher it is. The shadows fall to the left and back, like the presents' shadows, and are about as dark near the base (up to 80%).
- **Contact:** a narrow dark line and a short occlusion where the paws, rump and box meet the rug, like those under the presents. The rug's pile covers their bottom edges a little.
- **New layout:** Shiro sits just right of centre in front of the presents, with the pack at Shiro's right, a little further back, in the light.

### Option B (ask, 18 Dec 2026: "Can you also give me an option with a picture created using shiro and r4p product in a nicer encironemt?")
A second option, next to v4. Same copy, logo tab and caption.
- **Only the room is AI-made.** One Higgsfield plate (`higgsfield/plate-1-living-room.png`; prompt and log in `higgsfield/PROMPTS.md`): a warm Christmas living room in an Indian city apartment, with a tree, wrapped presents, a brass floor lamp, a window with sheer curtains, and an empty ivory rug in front. It was asked for with no dogs, no pet food, no packaging and no text.
- **Shiro is the real Shiro,** cut out of photo 5 (`source/cutout_shiro.py`, rembg `isnet-general-use`, then a tightened, decontaminated edge). Nothing of Shiro is generated, redrawn or extended.
- **The pack is the brand's packshot,** the same file as in v4, never AI-made. It faces the camera square-on, as the flat packshot does.
- **Placed in the room's perspective** (`source/composite_b.py`): the camera is about 50 cm up with the horizon at row 630, judged from the lamp and the presents. Shiro is about 37 cm sitting and the box 30 cm.
- **White copy.** The rug under the copy is a mid warm beige, so Cherry Red would read at only 1.6:1. White reads at 3.3:1, with a soft shadow off the weave. The logo stays on its red tab.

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
3. **The pack is added in.** A real photo of Shiro with the pack would be the most honest version and drops straight into the same layout. In option B the room is AI-made too, with Shiro and the pack added in; Shiro was photographed by the tree at home, not in this room.
4. **Fonts.** The draft uses open stand-ins (Hanken Grotesk, Figtree). Final needs Degular Display Bold and Sofia Pro SemiBold.

## Rebuild

```bash
cd right4paws/assets/2026-12-shiro-christmas/source
python3 -I composite.py
python3 -I crop.py
NODE_PATH=$(npm root -g) node render.js
# Option B (the new room). cutout_shiro.py needs rembg (pip install "rembg[cpu]"); its output,
# assets/images/shiro-cutout.png, is committed, so it only needs running again to change the cut-out.
python3 -I cutout_shiro.py
python3 -I composite_b.py
NODE_PATH=$(npm root -g) node render.js b
```
`source/assets/fonts/` is git-ignored (licensed fonts, public repo). Copy `Degular/Degular Display (14)/DegularDisplay-Bold.otf` (same name) and `Sofia Pro/Sofia Pro Semi Bold Az.otf` (as `SofiaPro-SemiBold.otf`) from `../../brand/fonts/`. Without them the page falls back to the stand-ins in the git-ignored `source/assets/fonts-standin/` (`HankenGrotesk.ttf` and `Figtree.ttf`, the variable fonts from github.com/google/fonts) and the export is named `_DRAFT`. With the real fonts in place, the render stops if a stand-in loads.
