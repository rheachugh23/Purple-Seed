#!/usr/bin/env python3
"""Writes collection-pot/campaigns/2026-12-chips-advent-pot/README.md from the deck content plus the approved look."""
import json

REPO = "/home/user/Purple-Seed/collection-pot"
C = json.load(open(f"{REPO}/assets/2026-12-advent-calendar-instagram/source/deck/deck_content.json"))
OUT = f"{REPO}/campaigns/2026-12-chips-advent-pot/README.md"

FIX = {  # the deck still describes the earlier Red + White look
    "Christmas Day lands on a Red door. Pure warmth, no sell.": "Christmas Day lands on an open White door, with Chip inside. Pure warmth, no sell.",
    "Inside slides alternate White and Red.": "Inside slides alternate Black and White, with Gold accents.",
    "The TV-guide slide is White with Red and Black type.": "The TV-guide slide is White with Black type and Gold accents.",
}
def fix(t):
    for a, b in FIX.items():
        t = t.replace(a, b)
    return t

CHIP = {"w1": "102 → 106", "w2": "143, 121", "w3": "2", "door-01": "108 → 107", "door-02": "85, 123", "door-03": "98, 99",
        "door-04": "11", "door-05": "23", "door-06": "141", "door-07": "67", "door-08": "64", "door-09": "81",
        "door-10": "57", "door-11": "33, 28", "door-12": "96", "door-13": "44"}
LABEL = {"ON SCREEN": "On screen", "SLIDES": "Slides", "BEHIND THE DOOR": "Behind the door"}
FEED = ["w1", "w2", "door-01", "door-02", "door-03", "door-04", "door-05", "door-06", "door-07", "door-08",
        "door-09", "door-10", "door-11", "door-12", "door-13"]
posts = {p["sid"]: p for p in C["posts"]}


def cover(sid):
    if sid == "w3":
        return "Story (9:16), White"
    p = posts[sid]
    i = FEED.index(sid)
    colour = "Black" if i % 2 == 0 else "White"
    state = "open" if p.get("inside") is None else "closed"
    return f"{colour} · {state}"


def fmt(p):
    part = p["eyebrow"].split(" · ")[2]
    return (part[0] + part[1:].lower()).replace("reel recap", "Reel recap")


def tag(sid):
    return {"w1": "W1", "w2": "W2", "w3": "W3"}.get(sid, sid.replace("door-", ""))


# Launch moved: Bonus 1, Bonus 2 and Door 01 go out together on launch day, with a launch Story.
LAUNCH = "Launch day (Tue 8 or Wed 9 Dec)"
SHOW = {"W1": "B1", "W2": "B2", "W3": "Story"}
posts["w3"]["title"] = "Our advent calendar opens today"
posts["w3"]["eyebrow"] = "LAUNCH STORY · LAUNCH DAY · STORY ONLY"
posts["w3"]["idea"] = "Owns the late start with a joke on launch day. It lives in Stories, so the feed stays at exactly 15 posts."
posts["w3"]["items"] = ["“Our advent calendar opens today.”", "“Yes, we know what the date is. Fashionably late, like Dave from Sales’ tenner.”",
                        "Door 01, closed, with a tag: “Tap to open”, and a link sticker to the Door 01 post."]
posts["w3"]["meta"] = [["FOR", "Everyone"], ["STICKER", "Link sticker: “Door 01 is open”"], ["CALL TO ACTION", "Tap through to Door 01"]]
posts["w3"]["notes"] = "Introduces Dave from Sales, the running joke: always late with his tenner, illegible on cards. He returns in Doors 05, 06 and 08. Chip 2 (Christmas chilling with gift) sits on the White snow."
posts["door-01"]["eyebrow"] = posts["door-01"]["eyebrow"].replace("MON 7 DEC", "LAUNCH DAY")


# ---------- calendar table ----------
order = ["w1", "w2", "w3"] + [f"door-{n:02d}" for n in range(1, 14)]
dates = {r[0]: r[1] for r in C["rows"]}
dates.update({"W1": LAUNCH, "W2": LAUNCH, "W3": LAUNCH, "01": LAUNCH})
cal = ["| # | Date | Post | Format | Cover tile | For | Pot feature | Chip render |",
       "|---|---|---|---|---|---|---|---|"]
for sid in order:
    p = posts[sid]
    meta = dict(p["meta"])
    feat = meta.get("POT FEATURE", meta.get("STICKER", ""))
    cal.append(f"| {SHOW.get(tag(sid), tag(sid))} | {dates[tag(sid)]} | {p['title']} | {fmt(p)} | {cover(sid)} | {meta.get('FOR', '')} | {feat} | {CHIP[sid]} |")

# ---------- post briefs ----------
briefs = []
for sid in order:
    p = posts[sid]
    meta = p["meta"]
    name = {"w1": "Bonus 1", "w2": "Bonus 2", "w3": "Launch Story"}.get(sid, "Door " + tag(sid))
    head = f"### {name} · {dates[tag(sid)]} · {p['title']}"
    lines = [head, "",
             f"**Format:** {fmt(p)} · **Cover:** {cover(sid)} · **Chip:** {CHIP[sid]} · **For:** {dict(meta).get('FOR', '')}", "",
             fix(p["idea"]), ""]
    lab = LABEL.get(p["label"], p["label"].capitalize())
    if p["label"] == "BEHIND THE DOOR":
        lab += " (the cover is the closed door; this list starts when it opens)"
    lines += [f"**{lab}**", ""]
    lines += [f"{n}. {t}" for n, t in enumerate(p["items"], 1)]
    lines.append("")
    if p.get("vo"):
        lines += [f"**Voiceover:** {p['vo']}", ""]
    rest = [(a, b) for a, b in meta if a != "FOR"]
    lines += [" · ".join(f"**{a.capitalize()}:** {b}" for a, b in rest), ""]
    lines += [f"**Production notes:** {fix(p['notes'])}", ""]
    VIDEO = {"w1": "2026-12-advent-bonus-1-class-chat", "door-01": "2026-12-advent-door-01-reel", "door-05": "2026-12-advent-door-05-reel", "door-07": "2026-12-advent-door-07-reel"}
    if sid in VIDEO:
        lines += [f"**Built:** [`Videos/{VIDEO[sid]}/`](../../Videos/{VIDEO[sid]}/): script, storyboard and the final film in `export/`.", ""]
    briefs.append("\n".join(lines))

md = f"""# Chip’s Advent Pot · Instagram, December 2026

**Client:** Collection Pot · **Channel:** Instagram feed and Stories · **Run:** Thu 3 Dec to Thu 31 Dec 2026
**Status:** concept, content calendar and look approved by the client. Look: **Black + White tiles, Gold doors**. All statics, carousels, Reel covers and the launch Story are produced: see [`production/`](production/).
**Reels:** Bonus 1, Doors 01, 05 and 07 are built (in [`../../Videos/`](../../Videos/)); Door 12 is still to do. **Still to do:** that Reel. **Stories** from 17 Dec are made: [`stories.md`](stories.md) and `production/stories/`. Final captions are in [`captions.md`](captions.md).

> **Behind every door: one December headache, sorted.**

![The approved grid and tile close-ups](visuals/grid-and-closeups.png)

## Contents

1. [The campaign in brief](#1-the-campaign-in-brief)
2. [The idea](#2-the-idea)
3. [Structure and timing](#3-structure-and-timing)
4. [Look and feel](#4-look-and-feel)
5. [Content calendar](#5-content-calendar)
6. [Post briefs](#6-post-briefs)
7. [Stories](#7-stories)
8. [Brand guardrails](#8-brand-guardrails)
9. [Production rules](#9-production-rules)
10. [Files](#10-files)
11. [Status and next steps](#11-status-and-next-steps)

---

## 1. The campaign in brief

- **What:** an advent calendar built on the Instagram grid. 13 doors from launch day to Thu 31 Dec, plus two bonus posts and a launch Story. Every feed post is one door. By New Year’s Eve, the profile grid is the finished calendar.
- **Why:** December is packed with group-gifting moments: teacher gifts, office whip-rounds, team cards and last-minute presents. Each one is a reason to set up a Pot.
- **Objectives** (proposed):
  1. Show the whole product, one feature per door, without hard selling every day.
  2. Drive Pots for the time-critical moments: class teacher gifts before term ends, office gifts before the party.
  3. Build a series people come back to, save and share.
- **Audiences:** parents and class reps; office and hybrid teams; friends and family; newly engaged couples; people who receive a Pot.
- **Series name and line:** *Chip’s Advent Pot.* “A new door every other day till New Year.”

## 2. The idea

**Behind every door: one December headache, sorted.** Each door pairs a real December pain point with the one Pot feature that fixes it:

| The headache | The Pot fix |
|---|---|
| Nobody answers “who’s collecting for the teacher gift?” in the class chat | One link or QR code, no bank details |
| The office whip-round envelope goes round 40 people and comes back with £3.47 | One link or QR code: everyone chips in online, no cash, no envelope |
| Half the team is out of office | No limit on who can chip in, or from where |
| Nobody can read what Dave from Sales wrote on the card | The message wall, the AI writing tool, printed cards |
| The last post has gone | Pots are digital: no stamps, no queues, no posting dates |
| What to actually do with the Pot | Read every message, then swap it for gift cards at 60+ retailers |

The run follows the brand promise:

- **Doors 01–09: Easy to sort.** The organiser’s side: collecting, chasing, cards and last-minute gifts.
- **Doors 10–13: Impossible to forget.** The receiving side: Christmas Day, reading the messages, spending the Pot, New Year.

**Running character: Dave from Sales.** He’s made up and relatable, in the spirit of the brand’s story cast (Dan from Finance, Aunt Su, Sam and Chris). He’s always late with his tenner and his card handwriting is illegible. He appears in the teaser Story and in Doors 05, 06 and 08.

## 3. Structure and timing

| Phase | Dates | Posts | Job |
|---|---|---|---|
| Launch | Tue 8 or Wed 9 Dec | Bonus 1, Bonus 2 and Door 01 (feed), plus the launch Story | Fill the calendar’s first row in one go, catch the teacher-gift window and own the late start (“Fashionably late, like Dave from Sales’ tenner”) |
| Doors 02–09 | 9–23 Dec | 8 doors | Easy to sort |
| Doors 10–13 | 25–31 Dec | 4 doors | Impossible to forget |

- **Launch moved from 7 Dec.** The calendar now opens on Tue 8 or Wed 9 Dec. On launch day, Bonus 1, Bonus 2 and Door 01 go out together, in that order, so the first row of the grid appears complete. From Door 02 the doors keep their planned dates, every other day, landing on Christmas Day (Door 10) and New Year’s Eve (Door 13). If launch is Wed 9 Dec, Door 02 moves to Thu 10 Dec.
- **The two warm-ups are now bonus posts.** Their tiles show “BONUS” and a Gold Pot instead of a date, so they work whatever day they go out.
- **Teacher gifts come first** (Bonus 1, Door 02). Most English schools break up on Fri 18 Dec, and class reps need time to collect. A last-call Story runs on Mon 14 Dec.
- **The office whip-round lands on Fri 11 Dec,** giving teams a week to collect before most offices break up.
- **Peak panic lands on Sat 19 Dec,** the last Saturday before Christmas.
- **“Missed the last post?” lands on Wed 23 Dec,** expected to be Royal Mail’s last Special Delivery date (to confirm).
- **Posting time:** 7:30am, because advent doors get opened before school and work. Adjust once Insights shows when the audience is active.
- **Mix:** 15 feed posts (5 Reels, 6 carousels, 4 statics) plus 1 Story-only teaser, about four a week.

## 4. Look and feel

### Palette (approved)

| Element | Colour |
|---|---|
| Tiles, alternating | Work Bash Black `#2F2F32` and Wedding White `#FFFCF8` |
| Every closed door | Pot of Gold `#F9B910`: the Pot from the logo |
| Inside every door, behind Chip | Wedding White |
| Type | Work Bash Black on White and Gold; Gold or White on Black |
| Fairy-light bulbs | Gold, plus the brand’s secondary tints: pink `#F0ABD1`, turquoise `#78DEC2`, orange `#FC9E59`, blue `#A3DEF5`, purple `#CFB0F0`, green `#B5FA80` |

- **Gold is the hero without taking over:** it’s the door on every closed tile and the rim on every open one.
- **Secondary colours appear only in the fairy-light bulbs,** on Black or White tiles. The guidelines say to use them only where necessary, and never on Gold.
- **Inside slides** (carousels) use Black or White backgrounds with Gold accents. Any slide with Chip on it uses a White or Gold background.
- **Colour history:** Red + White (Red as the Christmas secondary colour) was explored and dropped. The client felt it was too much of a secondary colour.

### The grid

![The profile on 31 December](visuals/profile-31-dec.png)

- **15 feed posts make five full rows,** so on 31 Dec the calendar is a complete block at the top of the profile.
- **Black and White alternate by post order.** On a 3-column grid that always makes a checkerboard, at every stage of the month.
- **The rows join up:** the fairy lights and the snowy ledge meet every tile edge at the same height. No picture is split across tiles, so the grid never looks broken mid-month.
- **Reading order:** Instagram shows the newest post top-left, so the finished calendar reads 13 → 01 from the top, a countdown to New Year.
- **Build-up:** `visuals/grid-build-up.png` shows the grid on 3, 7, 19 and 31 Dec.

### Tile anatomy

![Tile close-ups](visuals/tile-closeups.png)

| Part | Closed door (Reels, carousels) | Open door (statics, warm-ups) |
|---|---|---|
| Door | The Gold Pot, flush in its frame with a perforated edge (a nod to cardboard advent calendars). A Black bow and knob, and a snow cap on top | The same frame as a White recess with a Gold rim and an inner shadow for depth |
| Number | “DOOR” and the number on the door, in Black Faro Display Lucky | On the background, top-left: Gold on Black, Black on White. Bonus posts show “BONUS” and a Gold Pot |
| Chip | Behind the door, revealed by the swipe or the Reel | Inside the opening, always on White |
| Fairy lights | Pot-shaped bulbs in Gold and the secondary tints, edge to edge across the top | Same |
| Snow | Small Pot shapes: White on Black, pale on White, never over Chip | Same |
| Ledge | A snowy shelf along the bottom carrying the title (the hook) in Faro, Work Bash Black | Same |

**Open or closed?** If people have to swipe or press play to see inside, the cover shows the door closed: Reels and carousels. In a carousel, slide 1 is the closed door and slide 2 opens it on Chip; each Reel opens the door in its first second. Statics are the content, so their door is already open.

### Type, Chip and motion

- **Type:** headlines in Faro Display Lucky, sentence case. Body text in Inter. Buttons and stickers in Inter SemiBold, uppercase.
- **Chip:** official 3D renders only, from `brand/mascot-3d/renders/` (numbers in the calendar below). He is never AI-generated, redrawn or re-dressed, and only ever on White or Gold. In AI or live-action video, the scene is made without him and he’s added in the edit with a matching shadow.
- **Motion:** every Reel opens with the same 1 to 1.5 s sting, the Gold door swinging open. Calm and intentional, per the brand’s motion rules. On-screen text holds for at least 2 s.
- **Sizes:** feed posts and carousels are 1080×1350 (4:5). Keep the door, number and title inside the centre 1012 px, which is the 3:4 grid crop, and run the lights and ledge full width. Reels are 1080×1920: keep the tile inside the centre 1080×1440 for the grid thumbnail, and nothing in the bottom ~320 px. Final tile references are in `visuals/tiles/`.

## 5. Content calendar

{chr(10).join(cal)}

## 6. Post briefs

The caption hooks below are from the original briefs. The final captions, rewritten under the caption rules, are in [`captions.md`](captions.md).

{chr(10).join(briefs)}
## 7. Stories

**From Thu 17 Dec, every day has a Story set: see [`stories.md`](stories.md)** (statics and carousels only). Version 3 (15 Dec) plays a different game each day, each in its own layout, and keeps links to a few days. The 44 frames are made, in `production/stories/` with one folder per day and a posting guide in each, which shows where every sticker goes and what it says. The Boxing Day gift-card frame waits for the client’s screen recording of a received Pot.

Planned before that:

- **Every door day:** a Story with that day’s door, an interactive sticker and a link sticker (“Create a Pot”). Every door is saved to an **Advent** highlight.
- **Launch day:** the launch Story (“Our advent calendar opens today”) with a link sticker to Door 01, plus a poll for Bonus 1, “Class rep this year? Yes / Thankfully not”.
- **Mon 14 Dec:** teacher-gift last call, “Term ends Friday. Class Pot sorted?”, with a link sticker.
- **Sun 13 Dec (Door 04):** poll, “Ever bought a gift just because it was on offer? Guilty / Never (sure)”.
- **Wed 23 Dec (Door 09):** poll, “Who’s sorting the family gift? Me / Someone else”.
- **Sun 27 Dec (Door 11):** quiz, “Dream honeymoon? Amalfi / Kyoto / Santorini / Beach week”.
- **Optional:** Christmas Jumper Day (Thu 10 Dec, to confirm with Save the Children) as a Story only.

## 8. Brand guardrails

- **Chip:** official 3D renders only. Only ever on White or Gold, never on Black, so he always sits inside the White opening. Expressions are Happy, Neutral, Wink, or Sad (Sad only for the old way of collecting). Don’t use render 80, which has a real person’s face on the phone.
- **Colour:**
  - Primary colours only, in legible pairs (Black on Gold, Gold on Black, Black on White).
  - Secondary tints appear only as fairy-light bulbs, never on Gold.
  - Nothing Gold sits on a secondary colour.
- **No faces:** hands, objects, screens and point-of-view shots only. This covers filmed, stock and AI footage, message-wall photos (pets, places, food) and chat avatars (initials).
- **Gifting:** mugs and candles appear only as the pile-up of individual gifts that one Pot replaces (30 separate teacher gifts), never as a group-gift idea.
- **Honeymoon Pots** talk to the couple, who set them up as their registry, not to their friends.
- **Claims** match the website: “a few clicks” (not “60 seconds”), 60+ gift cards, printed cards, Wishlists, free group e-cards.
- **Copy:** a capital P in Pot every time. No penguin puns. Never use “Chip in, chill out” in customer comms.

## 9. Production rules

1. **Exactly 15 feed posts from 3 to 31 Dec.** Anything extra (a reactive post, an ad boosted from the feed) goes to Stories, or the grid pattern breaks.
2. **Unpin any pinned posts.** Pinned posts sit top-left and push the calendar out of order.
3. **Reel covers are the closed-door tile,** uploaded as each Reel’s custom cover.
4. **Mind the crop:** the door and title stay inside the 3:4 centre of each 4:5 post.
5. **Audio:** business accounts can only use commercially licensed audio, so no chart Christmas songs.
6. **AI footage:** switch on Instagram’s AI label for photorealistic AI video (Reels 05, 07 and 12, if that route is chosen).

### What’s in `production/`

All feed files are 1080×1350 (4:5); Reel covers and the Story are 1080×1920. Slides in each carousel folder are numbered in posting order.

| Post | Slides as built |
|---|---|
| Bonus 2 (carousel, 5) | 1 open tile · 2 “The coffee snob: a proper espresso setup.” · 3 “The homebody: a weekend away they’d never book for themselves.” · 4 “The one who really means it: let them choose” (60+ gift cards) · 5 Chip with a gift: “Save this…”, Create a Pot |
| Door 02 (carousel, 6) | 1 closed door · 2 door opens on Chip (Stop): “You swiped, didn’t you.” · 3 “We said don’t. Fine. 30 kids. 30 separate gifts.” · 4 “Pool it, and it’s one gift worth having” (bookshop haul, spa day, night out) · 5 “One class Pot.” with Chip and the teacher Pot on a phone · 6 Gold sign-off: “Save this. Send it to your class rep.” |
| Door 03 (carousel, 5) | 1 closed door: “Who’s got the office envelope?” · 2 door opens on Chip buried in admin: “40 people. It came back with £3.47.” · 3 “One brown envelope. 40 people. One very long week.” · 4 **the envelope, counted**: a receipt graphic (coins £3.47, Dave’s IOU, six “I’ll pay you Friday”, thirty “No cash on me”; still to chase: 37 people) · 5 Chip with his feet up: “This year, one team Pot.” |
| Door 06 (carousel, 6) | 1 closed door · 2 door opens on Chip reading a card: “Even Chip can’t read it.” · 3 an **illustrated scrawled card**: “Is that ‘Merry Xmas’ or ‘Mary’s ex’?” · 4 a message-wall mock (Dave’s message is finally legible) · 5 “Lost for words? / Want it on paper?” (AI writing tool, printed cards) · 6 Gold sign-off: “Keep the words that actually meant something.” |
| Door 08 (carousel, 3) | 1 closed door · 2 door opens on Chip on the sofa: “Spoiler: it’s mostly sofa.” · 3 the TV guide, with “Chasing Dave for a tenner” highlighted |
| Door 11 (carousel, 6) | 1 closed door · 2 door opens on the cosy couple: “Congratulations, you two!” · 3 “The honeymoon”: Amalfi, Kyoto, Santorini · 4 “Or a lazy beach week…” · 5 a Honeymoon Pot Wishlist mock: “Make it your registry.” · 6 Chip and partner, just married: “Save this for when you start your wedding list.” |
| Statics | Doors 04, 09 (with a Gold “DEC 23” postmark), 10 and 13: the open-door tile |
| Reel covers | Bonus 1, Doors 01, 05, 07 and 12: the tile centred in 9:16, ready to upload as each Reel’s custom cover |
| Launch Story | “Our advent calendar opens today.”, with Door 01 closed and a “Door 01 is open” link sticker (add the real link sticker in Instagram) |

The receipt (Door 03) and the scrawled card (Door 06) are drawn in brand style, so no photos are needed. A real photo can replace the scrawled card later; no faces. On every carousel, slide 2 carries its own line rather than repeating the cover.

## 10. Files

| What | Where |
|---|---|
| **Captions** for every post, with hashtags and alt text | [`captions.md`](captions.md) |
| **Built Reels** (script, storyboard, final MP4, caption) | [`Bonus 1`](../../Videos/2026-12-advent-bonus-1-class-chat/) · [`Door 01`](../../Videos/2026-12-advent-door-01-reel/) · [`Door 05`](../../Videos/2026-12-advent-door-05-reel/) · [`Door 07`](../../Videos/2026-12-advent-door-07-reel/), each with its film in `export/` |
| **Ready-to-post files** (carousels, statics, Reel covers, launch Story) | `production/`, with `production/_contact-sheet.png` for a quick look |
| **Stories, 17 to 31 Dec** (44 frames and a posting guide per day) | [`stories.md`](stories.md) for the plan; `production/stories/`, with `production/stories/_stories-contact-sheet.png` for a quick look |
| Approved visuals: grid, close-ups, build-up | `visuals/` |
| Final tile references (1080×1440; W3 Story 1080×1920) | `visuals/tiles/`: `<door>_cover_…` is the grid tile, `<door>_inside-open_…` the opened door for Reels and carousels |
| Production source: every post, re-rendered from one file | `source/posts.html` and `source/render-posts.js` (`node source/render-posts.js`) |
| Production source: every Story | `source/stories.html` and `source/render-stories.js` (`node source/render-stories.js`). Both pages share `source/advent-shared.js` and `source/advent-shared.css` (colours, the Pot path, lights, snow, doors). The Stories also use the message wall’s four handwriting fonts (`source/fonts/`) and a real QR code (`source/qr-dec23.js`) |
| Working files, explorations and render scripts | `../../assets/2026-12-advent-calendar-instagram/` |
| Tile source (approved look) | `../../assets/2026-12-advent-calendar-instagram/source/grid/grid.html?theme=black-white` (views: `option`, `profile`, `closeup`, `buildup`, `tile`, `story`) |
| Client concept deck (online) | https://claude.ai/artifact/9DxksrHC7XHoMW1iVnqWeX. It still shows the earlier Red + White look |
| Canva-ready PowerPoint | `../../assets/2026-12-advent-calendar-instagram/export/advent-concept-deck_canva-ready.pptx`. It still shows the earlier Red + White look |
| Brand guidelines, Chip renders, fonts | `../../brand/` |

## 11. Status and next steps

**Approved:**
- [x] Concept, structure and content calendar
- [x] Look: Black + White tiles, Gold doors

**To confirm:**
- [ ] Launch day: Tue 8 or Wed 9 Dec. (If Wed 9, Door 02 moves to Thu 10.) The grid only completes as five full rows with all 15 feed posts.
- [ ] Royal Mail’s 2026 last posting dates (Door 09).
- [ ] “Dave from Sales” as the running character.
- [ ] Footage route for Reels 05, 07 and 12: filmed, stock or AI.
- [ ] The Faro Display Lucky licence covers Canva or other third-party tools, if the team builds there.

**Done:**
- [x] Production of every carousel (6), static (4), Reel cover (5) and the launch Story: `production/`.
- [x] Stories for 17 to 31 Dec, v3 (a different game each day): 44 still frames and a posting guide per day, in `production/stories/` (plan: `stories.md`).
- [x] Captions, hashtags and alt text for every post: `captions.md`, following the caption rules (never repeat the creative; hook first; campaign line only as a hashtag).
- [x] Reels built: Bonus 1, Doors 01, 05 and 07, in `../../Videos/`. The client is fine with the free-plan ElevenLabs voiceovers on Doors 01 and 05 (9 Dec 2026); Door 07's (also free plan) still needs the same OK.

**Next:**
1. Reels for Doors 07 and 12, built the same way as the other three (the door sting, then the film).
2. Optional: a real photo to swap in for the illustrated Door 06 scrawled card.
3. Update the client deck and the Canva PowerPoint to the approved look.
"""
open(OUT, "w").write(md)
print("wrote", OUT, len(md), "chars")
