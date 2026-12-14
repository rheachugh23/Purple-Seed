# Purple Seed

Video and marketing work for brands. Each brand has its own workspace folder (`collection-pot/`, `right4paws/`).

For any brand video (AI clips + brand graphic frames: brief → brand study → 4-column script → one-page storyboard image → Higgsfield plates → HyperFrames film), use the `brand-reel` skill in `.claude/skills/brand-reel/`. The brand-specific rules below sit on top of it. **Exception: Right4Paws allows no AI content**, so skip the Higgsfield step there (see below).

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

## Right4Paws

Dehydrated-raw pet food from Bengaluru, tagline *Raw Made Right*. We run its Instagram (@right4pawsofficial). Before making anything, read:
- `right4paws/brand/BRAND.md`
- the 2027 strategy: `right4paws/strategy/2027-social-strategy/STRATEGY.md`
- the numbers behind it: `PERFORMANCE.md` in the same folder

Monthly reports and Instagram screenshots stay in Google Drive, never in this public repo; `right4paws/reports/README.md` indexes them and records the numbers.

### Hard rules (client brief, Dec 2026)
- **No AI content.** Real dogs, real homes and real experts, filmed for real.
  - No Higgsfield or other AI-generated footage, images or voices.
  - No voiced or lip-synced dogs.
- **No frivolous trends.** A trend runs only if it passes the four checks:
  1. It fits a series.
  2. It says something true.
  3. It's real.
  4. It lasts.
- **Claims:** every health or nutrition claim is checked against the formulation data, in line with ASCI (India's advertising standards body).
  - Never show or name a competitor's pack.
  - Never repost a customer's health claim.

### The line-up
Everything belongs to one of:
- **The four series:**
  - **First Read, Then Serve:** fronted by the founders, not vets. Weekly, Monday.
  - **What's for Dinner?:** weekly, Thursday.
  - **What I Know Now:** fortnightly, posted as a Collab.
  - **Right By Them:** when a story is ready.
- **The always-on strands:**
  - customer posts (First Bowl, Clean Bowl)
  - four pinned product reels
  - moments and trends told through a series

The Switch and Batch Notes are the next series, added only once the first ones beat baseline. One call to action: the ₹149 taster pack.

### Every reel (from Jun–Nov 2026 performance)
- **Hook in 2 seconds:** open on the label, the bowl or the dog, with no intro or logo.
- **15 to 30 seconds,** with the point made by second 5. (What's for Dinner? is 15–20 s.)
- **Founders cut at 1.2×.**
- **End on the series name and its day,** to give a reason to follow.
- **End on a question,** never "comment for a DM".
- **Carousels lead with a picture,** never text-only slides.
- **Post at 7 pm** on Monday, Tuesday and Thursday.
- **Stop these formats:** panels, podcast clips, testimonials and before-and-afters, and comment-to-DM giveaways.

### Look
- Cherry red `#CF1E29` and white, on the brand pastels (`#F8B7C9`, `#FFCD67`, `#90D7EC`, `#7670B3`, `#AFD46C`).
- The Toe pattern, only in white at 50% opacity.
- Degular for social headlines (Fredoka until the font files arrive).
- Clean, even light, and healthy dogs with most of the face in frame.
- The logo is always stacked with *Raw Made Right* below it, never horizontal. Use the files in `right4paws/brand/logos/` and never redraw them.
