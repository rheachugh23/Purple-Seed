# Shiro's Christmas: Instagram post, December 2026

**Status:** design v1, 18 Dec 2026, waiting for a go. Rendered in stand-in fonts (`export/shiro-christmas_1080x1350_DRAFT.png`) because the licensed fonts aren't in this checkout. Re-render once Degular Display Bold and Sofia Pro SemiBold are back in `source/assets/fonts/`.
**Channel:** Instagram feed, one image at 1080×1350 (4:5).
**Job:** a warm Christmas post: Shiro by the tree with the Right4Paws food for adult small dogs, in a natural home photo.
**End line:** "More time for love." It's a post about the dog and the family at Christmas, not about how the food is made, so it closes on the campaign line rather than "Raw made right." (the logo tagline still carries that).

## Brief (verbatim, 18 Dec 2026)

> i want to create a instagram post with shiro at the christmas tree and a right4paws adult food. Sharing the image below, Make it natural. it sjould just be an image with copy

Eight phone photos of Shiro (a Shih Tzu) by the Christmas tree came with it.

## The post

| | |
|---|---|
| Photo | Photo 5 of the 8: Shiro sitting on the right, looking at the camera, the lit tree behind, open marble floor on the left for the pack. Kept as shot (`source/assets/images/shiro-tree-original.jpg`); the 4:5 frame keeps the tree's star and drops 90 px of floor at the bottom |
| Pack | **Ultimate Diet, Toy & Small Adult, 2 kg** (adult dogs 10+ months, Toy & Small breeds, 5–15 kg), the current pack from right4paws.com. A Shih Tzu is a Toy & Small dog |
| Headline | **All Shiro wanted for Christmas.** (Degular Display Bold, Cherry Red, on the floor, bottom-left) |
| Line | **More time for love.** (Sofia Pro SemiBold, Cherry Red) |
| Logo | The special logo (brand book p.11): the white full logo on a Cherry Red tab with rounded bottom corners, hanging from the top edge, top-right (p.17). The photo is too busy up there for a plain logo; the tab keeps it readable and echoes the tab on the pack. Logo 176 px wide (134 px tall, above the 100 px minimum) |

Also exported: `export/shiro-christmas_1080x1350_photo-only.jpg`, the same picture with no type or logo, if the post should be the photo alone with the copy in the caption.

### Copy options (if the headline should change)
- "Shiro's been good this year." / "More time for love."
- "Merry Christmas from Shiro." / "More time for love."

## Caption

```text
Shiro's Christmas is sorted. What about your dog's? 🎄🐾
Tag a dog who's been good this year 👇
#RawMadeRight #ShihTzu #DogsAtChristmas
```

- Short, per the Right4Paws caption rule in `CLAUDE.md`: a hook that names the dog, one line that sends people on, three hashtags.
- Nothing repeats the image ("All Shiro wanted for Christmas", "More time for love").
- If the post should sell: swap line 2 for "Ultimate Diet for small breeds, link in bio."

## How the pack got into the photo (nothing is AI-made)

`source/composite.py` stands the brand's own packshot (`../../brand/references/website/pack-ultimate-diet-toy-small-adult.png`, the same file as on the product page) on the floor beside Shiro. Shiro, the tree and the room are untouched.

- **Scale and place from the photo's perspective.** The phone was level and about 40 cm off the floor (horizon at row 980, from Shiro's height and the door). The box is taken as 30 cm tall, which puts it at 352 px with its base at row 1450, a little behind Shiro and clear of Shiro's shadow.
- **Facing the camera.** The website only has the flat front packshot (no 3D render), so the box faces the camera square-on, as if turned towards it. A thin top edge is added, since the camera sits about 10 cm above the box; it's the pack's plain cream, nothing drawn on it.
- **Light.** The cream is brought down to the level of Shiro's lit white fur, warmed and slightly muted to match the room. It is a little brighter on the right and top, where the ceiling light comes from.
- **Floor.** A cast shadow runs left and back, as Shiro's does, just as dark and softening with distance; a contact shadow at the base; and a faint, fast-fading reflection in the polished marble.
- **Grain and softness** to match the phone photo.

## To check before posting

1. **Shiro's owner** is happy for the photo to be used, and whether to tag them (or Shiro's account).
2. **Shiro eats Right4Paws.** The post implies it. If Shiro isn't on it, the copy should change (e.g. "Merry Christmas from Shiro.").
3. **The pack is added in.** A real photo of Shiro with the pack would be the most honest version and drops straight into the same layout.
4. **Fonts.** The draft uses open stand-ins (Hanken Grotesk, Figtree). Final needs Degular Display Bold and Sofia Pro SemiBold.

## Rebuild

```bash
cd right4paws/assets/2026-12-shiro-christmas/source
python3 -I composite.py
NODE_PATH=$(npm root -g) node render.js
```
`source/assets/fonts/` is git-ignored (licensed fonts, public repo). Copy `Degular/Degular Display (14)/DegularDisplay-Bold.otf` (same name) and `Sofia Pro/Sofia Pro Semi Bold Az.otf` (as `SofiaPro-SemiBold.otf`) from `../../brand/fonts/`. Without them the page falls back to the stand-ins in the git-ignored `source/assets/fonts-standin/` (`HankenGrotesk.ttf` and `Figtree.ttf`, the variable fonts from github.com/google/fonts) and the export is named `_DRAFT`. With the real fonts in place, the render stops if a stand-in loads.
