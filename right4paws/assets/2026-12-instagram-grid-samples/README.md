# Instagram grid samples: "Pastel studio, cherry pop"

**Status:** samples for the client's first look, not final artwork.
**Channel:** Instagram feed. Posts 1080×1350 (4:5), Reel covers 1080×1920 (9:16), checked in the 3:4 profile-grid crop.
**Pillars asked for:** founder videos, graphic statics, real dogs and cats, pets with typography on them.

## The aesthetic

**Pastel studio, cherry pop.** The brand book already has a strong visual world: healthy dogs on seamless pastel studio backdrops, Cherry Red as the "red of raw meat", Snow White for air, the toe pattern at 50% white, and headlines that pair a solid line with an outline line. The grid turns that into a rhythm:

- **Pastel studio portraits** (pink, yellow, sky blue, purple, green) carry the pets. Text colour follows the book's pairings: purple on blue, red on yellow, red on pink, yellow and white on purple, white on green.
- **Cherry Red and Snow White tiles** carry the graphics (values, myth vs fact, founder Reels). They punctuate the pastels so the grid never turns into one wash of colour.
- **One headline device everywhere:** a solid line and an outline line. Caps (Venice Blvd) on statics and pet posts; lowercase (Degular, social only) on Reel titles and name cards.
- **Brand furniture on every tile:** the logo top-right (bottom-right on Reel covers, so Instagram's Reel icon never covers it), the toes at 50% white cropped off the edges, and the book's red-circle icons for facts.
- **Real life gets a white photo frame** (founder plates, community photos) so phone photos sit happily next to studio shots.

**Rhythm rule:** each row of three holds three different pillars, and no two neighbouring tiles share a backdrop colour. Twelve posts = three of each pillar, arranged as a Latin square (the pillar pattern shifts one place each row).

## The grid (newest first, as on the profile)

| | Left | Middle | Right |
|---|---|---|---|
| Row 1 | P01 Pets with type · blue | P02 Founder Reel · red | P03 Graphic · white |
| Row 2 | P04 Real pets · green | P05 Pets with type · yellow | P06 Founder Reel · purple |
| Row 3 | P07 Graphic · red | P08 Real pets · photo | P09 Pets with type · pink |
| Row 4 | P10 Founder Reel · white | P11 Graphic · pink | P12 Real pets · blue |

## The posts

| # | Pillar | On screen | Image | Caption (hook first; adds to the post, doesn't repeat it) |
|---|---|---|---|---|
| P01 | Pets with type | CATS AREN'T / SMALL DOGS. So why feed them like one? | Ginger cat on blue (generated) | Cats are obligate carnivores: their bodies run on animal protein in a way a dog's doesn't. What's in your cat's bowl today? |
| P02 | Founder video | founder diaries · ep. 01 / we were fed up with pet food. | Hands spooning raw food, beagle waiting (generated stand-in) | Sound on. It started at home, with one dog and one very full notebook. Got a question for the founder? Drop it below; it might be the next episode. #FounderDiaries |
| P03 | Graphic static | WHAT "MADE RIGHT" REALLY MEANS + 4 icon rows | Brand icons | Which of the four matters most to you: 1, 2, 3 or 4? Tell us in the comments. |
| P04 | Real pets | #R4PFam / bowl: licked clean. / Kaalu, 4 | Indie dog by an empty bowl (generated stand-in for a community photo) | Share your pet's after-dinner face with #R4PFam. We feature our favourites every Friday. |
| P05 | Pets with type | PICKY / EATER? Or just picky about what goes in the bowl? | Poodle on yellow (brand book) | Most fussy eaters are bored eaters. Switch slowly: a little more of the new food each day, over about a week. Tag a pawrent with a fussy one. |
| P06 | Founder video | ask the founder · ep. 02 / is raw food actually safe? | Notes, scale and a golden retriever (generated stand-in) | The question we get asked most, answered by the person who asked it first. Sound on. Ask yours below for episode 3. |
| P07 | Graphic static | myth vs fact / RAW FOOD IS A HASSLE TO SERVE. / WE MADE RAW SAFER, BETTER AND EASY TO SERVE. | Toes on red | Raw used to mean a freezer full of mince and a kitchen to scrub. What's the raw-feeding myth you hear most? We'll bust the top one next week. |
| P08 | Real pets | sunday windowsill duty. / Mishti, 2 | Tabby on a Bengaluru windowsill (generated stand-in) | Mishti takes this post very seriously. Every Sunday, 4 pm, no exceptions. Tag us in your pet's favourite spot with #R4PFam. |
| P09 | Pets with type | INDIE BY BIRTH. / RAW BY CHOICE. | Indie dog on pink (generated) | Adopted, loved, and fed like family. If an indie runs your house, introduce them in the comments. #AdoptDontShop |
| P10 | Founder video | founder diaries · ep. 03 / first read, then serve. | Hands setting down a bowl, indie dog waiting (generated stand-in) | Switching to raw? Our founder's week-one plan, step by step. Save it for day one. |
| P11 | Graphic static | MEET THE / ULTIMATE DIET. + the range of three | Ultimate Diet pack (brand book) | Not sure which suits your dog? DM us their age, size and how active they are, and we'll help you pick. |
| P12 | Real pets | meet bodhi, 6. / Professional floor-warmer. | Bernese on blue (brand book) | Bodhi's review: 10/10, would lie on the kitchen floor again. Want your dog in Meet the pack? Tag #MeetThePack. |

Pet names, ages and quotes are samples. Hashtags (#R4PFam, #FounderDiaries, #MeetThePack) are proposals.

## Open items before anything goes live

1. **Fonts:** the samples use Google stand-ins (Barlow Semi Condensed for Venice Blvd, Figtree for Degular, Outfit for Sofia Pro). Swap in the licensed fonts.
2. **Founder footage:** the three founder plates are AI-generated stand-ins (hands only, no faces) to show the layout. Replace them with real stills from the founder videos. The founder's name isn't readable in the book; get it from the client.
3. **Community photos:** P04 and P08 are generated stand-ins for real customer photos. Use real #R4PFam submissions, with permission.
4. **Claims to check with the client:** "species-specific", "tested", "safer, better and easy to serve" and "nutrition intact" come from the brand book. The cat fact and the switching tip are general pet-care knowledge; have the vet nutritionist sign them off. Confirm R4P feeds cats before posting P01.
5. **Brand-book photos** (poodle, Bernese, pack) are low-res placements. Get the originals and check their licences.
6. **Handle and bio** in the profile mock-up are assumptions.

## Files

- `export/`: the 12 posts, the profile grid view (`r4p-ig_grid-profile-view_1080x2717.png`, 2×) and the style tile (`r4p-ig_grid-aesthetic-style-tile_1920x1200.png`).
- `source/posts.js`: every post as inline-styled HTML (one definition per post). `source/boards.js`: the grid view and the style tile. `source/render.js`: writes `source/html/` and screenshots into `export/`. `source/build-canvas.js`: writes the same posts as Design canvas artboards.
- `source/images/`: the photos, cropped to size. `gen_*` = generated on Higgsfield (gpt_image_2_6, Dec 2026), `bb_*` = cropped from the brand book.

Re-render after an edit (Playwright and Chromium are pre-installed):

```bash
node right4paws/assets/2026-12-instagram-grid-samples/source/render.js
```

Pass post ids (`P01 P05`) or `boards` to render only those.
