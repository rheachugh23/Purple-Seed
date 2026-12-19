# Purple Seed

Video and marketing work for brands. Each brand has its own workspace folder (e.g. `collection-pot/`).

For any brand video (AI clips + brand graphic frames: brief → brand study → 4-column script → one-page storyboard image → Higgsfield plates → HyperFrames film), use the `brand-reel` skill in `.claude/skills/brand-reel/`. The brand-specific rules below sit on top of it.

## Right4Paws

Premium dog nutrition. Read `right4paws/brand/BRAND.md` (digest of `R4P_Brand_Book.pdf` and right4paws.com) before making anything. Videos live in `right4paws/Videos/<YYYY-MM-slug>/`, laid out like Collection Pot's. The Collection Pot rules below (no faces, Chip, the Pot shape) don't apply here: Right4Paws reels feature the founders on camera.
- **Never call or show their food as kibble.** It is gently dehydrated raw food (MFCD), and the brand positions against kibble. The food is only ever shown in a bowl (brand book p.45), from the brand's own photos, never AI-made.
- **Use the current packs from right4paws.com.** The brand book's red-box packs are the old 2024 design.
- **Campaign line:** "More Time For Love · Keeping them younger for longer"; the logo tagline is "Raw Made Right". Logo top-right in its clear space; Cherry Red `#CF1E29` + white + one pastel per frame; toe pattern in white at 50%.
- **The end line fits the story** (feedback, Dec 2026, flake reel): "More time for love." closes films about longevity and care (e.g. the Zeus reel). Films about the food, MFCD or how it's made close on "Raw made right."
- **Type on social:** Degular Display for headlines and names, Sofia Pro for subtitles and sublines (the brand book allows Degular for social media only). Venice Blvd, the primary font, isn't licensed to us. Font files live in the git-ignored `right4paws/brand/fonts/` because the repo is public; copy them into each project's git-ignored `assets/fonts/`.
- **Higgsfield plates must look real and make sense with the line** (feedback, Dec 2026, flake reel). AI mist or smoke pouring out of things looked very unnatural. A drying cabinet that opened onto empty racks "doesn't make sense", and AI may never show the food. So don't plan a plate whose meaning needs food inside it (an open cabinet, a tray, a bowl), and avoid smoke, mist and steam effects. Keep a plate to one phrase (about 2 s) and cut back to the founder fast.
- **Captions are short** (feedback, Dec 2026, flake reel: "too long, people don't have patience to read unless it adds more value"). A hook line that pulls people into the Reel, one line that sends them on (follow for the next part, the part before, a comment prompt), and about three hashtags. Add a product fact only when it's something the film leaves out and the caption needs it. Never repeat the film's text or the founder's lines.
- **Social copy** (feedback, Dec 2026, kibble vs flakes carousel): plain, everyday words that say exactly what they mean, never flowery or vague. Keep slides to a headline and one short line, and end every slide before the CTA on a reason to swipe. Hooks should be emotional, educational and topical, and name the dog directly (e.g. "You're quitting ultra-processed food. But what about your dog?").
- **Name cards have no paw** (feedback, Dec 2026, flake reel): the paw in the card's corner sat "too far" and looked weird. A name card is the name and role only, with the card fitted to the text. Dhanu's role reads "Founder, Right4Paws", never "Co-founder" (client, Dec 2026).
- **Never open or close on a stumble** (feedback, Dec 2026, flake reel): a film or part must not start or end on a line the founder trips over or mispronounces. Open on their next whole sentence (dropping only a leading "But" or "And then"), or end on the one before, and never re-splice the words to fix it.
- **Lips match the words** (feedback, Dec 2026, flake reel: two shots showed a cut line under the kept one). Before delivery, check every shot of the founder against the take, frame by frame, and never let a pause show them mouthing a cut line.
- Real dogs in client footage are never AI-generated or AI-extended. Higgsfield makes only objects and places around them, and never Right4Paws packs or product.
- Source footage is large: keep it in the video's git-ignored `footage/` folder, and log Drive IDs in `source-brief.md`.
- **Story before running time** (feedback, Dec 2026): when cutting a founder's talk, keep every point of their story, the proof as well as the advice (e.g. the dog's own routine before the tips). Cut filler, false starts and pauses, not content. "As short as possible" never means dropping a story beat; offer optional trims separately.
- **Cut between sentences, not inside them** (feedback, Dec 2026, flake reel: v1 felt "unnatural and incomplete"). Keep the founder's sentences whole, including the connecting lines ("But the problem was…", "So that got us thinking", "when we took customer feedback"); drop only a whole sentence that restates one before it, or a clear false start. Never stitch a sentence from several places, never end a line on a rising comma, and keep their rhythm: shorten only long pauses (over ~0.5 s, to ~0.4 s). When the whole story won't fit the asked length, say so and offer a two-part series or a longer cut, rather than splicing words.

## Collection Pot

Read `collection-pot/brand/BRAND.md` before making anything. Videos live in `collection-pot/Videos/<YYYY-MM-slug>/`, one folder per video (see `collection-pot/Videos/README.md`).

### Scripts: always this format
Every script is a table with these four columns, in this order. Leave a cell empty when the script doesn't need it (e.g. no VO).

| Timing | What happens on the screen | VO | On screen text |
|---|---|---|---|

Sound, music and production notes go under the table, not in extra columns. Show the full table in the chat reply, not only in a file.

### Communication territories
Every script or storyline names its territory at the top. When offering options, spread them across different territories. Details are in `collection-pot/brand/BRAND.md` → "Communication territories".
1. Awkwardness of a gift organiser
2. Gifting is better when done together (meaningful gifting, joy of the receiver)
3. Poor gift giving
4. Post brown envelope era
5. Cultural moments (e.g. GTA 6 launch, The Traitors, Dune 3, Avengers)

### Look and feel (feedback, Nov 2026)
- **Not too yellow.** Never a frame that's all Gold. Mix Wedding White, Gold and a touch of Work Bash Black, divided by big crops of the Pot shape (brand pp.42–44).
- **The Pot shape** comes from `collection-pot/brand/references/website/site-assets/Marketing Website/Icons/potYellow.svg`. Recolour it (CSS mask) or reuse its path for outlines, but never redraw it. Use it as background crops, shapes around Chip, and seasonal props (e.g. baubles, snow).
- **Type:** standard Faro Display Lucky headlines only (sentence case). No expressive bouncing letters and no Pot full stops: the client found them too messy.
- **Seasonal pieces must feel seasonal,** with props built from the Pot shape (baubles, snow, a snowy hill).
- **Seasonal Chip:** use the standard renders with at most a seasonal hat added as its own layer (a Santa hat lifted from an official render), or the seasonal versions the client supplied (`collection-pot/brand/mascot-3d/christmas-emailer/`). Don't use other Chip variants for seasonal looks.

### Captions (feedback, Nov 2026)
- **Never repeat the video.** A caption must not repeat the on-screen text or the VO. It earns its place by adding value (a tip, a how-to, a detail the film leaves out) or by making people watch to the end (a hook, a tease, "sound on" when there's VO).
- **Open with the hook.** Put it in the first line, the part that shows before "…more". Close on a CTA or a tag/comment prompt.
- **Keep the campaign line out of the body.** It can go in a hashtag (e.g. #TeachersGiftMadeEasy) instead.

### Chat screens (feedback, Dec 2026)
- **Sent messages in iMessage blue, received in iMessage grey** (`#007AFF` with white text; `#E9E9EB` with black text), on the phone and in the big pop-out bubbles. Avatars show initials only.
- **The phone screen updates with the story.** Every new message, typing indicator or link that pops out also lands on the phone, which scrolls like a real chat. Never one static screenshot across frames.
- **Phones are held and typed on with thumbs** (feedback, Dec 2026): a finger tapping a phone that lies on a table looked unnatural. Show the phone in the hand(s), with a keyboard up on screen.
- **Every sent message shows the send.** The text (or the pasted link) sits in the message field, the thumb taps the blue send arrow, and only then does the bubble land and pop out.

### Pacing (feedback, Dec 2026)
- **One thing moves at a time.** The client found a cut confusing when the door, the zoom, the snow, the camera and the chat all moved together. Each beat lands, then holds long enough to read before the next one starts.
- **Cause, then effect.** The live-action action comes first (the tap), then the graphic it causes (the message). Keep the camera still on a plate while graphics animate; one punch-in on a cut is fine.
- **Few elements per beat.** Drop anything that doesn't carry the message (e.g. a group-name pill when the title already says "class chat"). Decorative motion (snow drift, mascot sway) only when nothing else is moving, or not at all.
- **Short Reels (≤10 s):** give the closing line about 2 s, and lead the end card with the line, then Chip, then the logo.

### Hard rules
- **No people's faces** in any video. Hands, objects and places only.
- **Never recreate a brand asset** (logo, Chip, the Pot icon, printed cards, fonts). Always use the files in `collection-pot/brand/` as they are. Chip is never AI-generated, re-drawn or animated by an AI video model.
- Higgsfield is for live-action plates only (rooms, desks, hands, phones). Never Chip, the logo or card artwork.
- Workflow for a video: script → storyboard → final video, with the person's go between each step.
