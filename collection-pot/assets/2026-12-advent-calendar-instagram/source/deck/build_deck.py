#!/usr/bin/env python3
"""Builds the Slides deck files for Chip's Advent Pot, plus a local preview page."""
import json, os, html
from datetime import datetime, timezone

SCR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(SCR, "deck")
os.makedirs(os.path.join(ROOT, "project", "slides"), exist_ok=True)

B = {  # uploaded assets
    "font": "/_blob/f58070d73dbad6f5ab6a570cf6529b88",
    "logo": "/_blob/63da3508ff319e5d083f0ae893528450",
    "grid": "/_blob/5584bd0a3594e87c39fe09c90e119315",
    "buildup": "/_blob/c27f1a1b50eb9803d5fe92e639779908",
    "story": "/_blob/b0a33ae4fb467500c612663d4ad648d0",
    "W1": "/_blob/fb62fee9f8aaf19b2f627bd2db847772",
    "W2": "/_blob/f525d58632ced2d922b268b278cd5960",
    "01": "/_blob/ddef49e98607877ada341acaaab423e2", "01o": "/_blob/26af0a2cbda96abfb0bae86a485ba2a0",
    "02": "/_blob/01ae94203d088d6da80eee84b0257d50", "02o": "/_blob/776326900dd2477a9fde04fd0ea4aa80",
    "03": "/_blob/0bb9e6871e5a3b8ae79c35d0aeae36d6", "03o": "/_blob/0a668a4153cab8afd035136745a4bc05",
    "04": "/_blob/0ca75f739cc0879d7ff3aed26454e29a",
    "05": "/_blob/5954f661a67cfc16f84684df89ccad50", "05o": "/_blob/2bb4baca4dc562e430cf1e7a8d2930c3",
    "06": "/_blob/3ffdd0c9f3f6f7a79243262c8f080ebe", "06o": "/_blob/25ed2f2918f7507bcc5431b425adbcb8",
    "07": "/_blob/f856b9f79bda01c054144152659a0487", "07o": "/_blob/e35daa511c5e06f392822559e3c955ce",
    "08": "/_blob/13b0cfb2c6ef1899bfd9620c40dbbe66", "08o": "/_blob/6159bc986431b0855f88b8acdc3be8ba",
    "09": "/_blob/1462fbfcdff9025d3137ff54df7bf2ba",
    "10": "/_blob/7f27d41867b0ace20e553c7dd561ec79",
    "11": "/_blob/b80071d2936cb8327a19e453ae0be794", "11o": "/_blob/431cda09233c433d8fc5245a82317778",
    "12": "/_blob/f90e38a2734bec1730d2bb51f150887d", "12o": "/_blob/77bb6223c93865d1c5e8f24e287e6fa6",
    "13": "/_blob/e2c2585890b79c65005c491a534cfdef",
}
# local files for the preview only
LOCAL = {"font": "/home/user/Purple-Seed/collection-pot/brand/fonts/Faro-DisplayLucky.otf",
         "logo": f"{SCR}/deck-up/logo-black.png", "grid": f"{SCR}/deck-up/grid-31dec.webp",
         "buildup": f"{SCR}/deck-up/grid-buildup.webp", "story": f"{SCR}/deck-up/story-w3.webp"}
for k in B:
    if k not in LOCAL:
        LOCAL[k] = f"{SCR}/deck-up/tile-{k[:2] if k.endswith('o') else k}-{'open' if k.endswith('o') else 'cover'}.webp"

e = html.escape

CSS = """
:root { --red:#B03D3D; --white:#FFFCF8; --cream:#F4EEE6; --black:#2F2F32; --soft:#55555A; --gold:#F9B910; }
body { font-family:'Inter', Arial, sans-serif; color:#2F2F32; }
section { padding:128px; background:#FFFCF8; color:#2F2F32; box-sizing:border-box; }
section.cream { background:#F4EEE6; }
section.red { background:#B03D3D; color:#FFFCF8; }
.eyebrow { font-size:24px; font-weight:600; letter-spacing:3px; color:#B03D3D; margin:0 0 20px; }
section.red .eyebrow { color:#FFFCF8; }
h1 { font-family:'Faro Display Lucky', Arial, sans-serif; font-weight:400; font-size:120px; line-height:1.0; margin:0; }
h2 { font-family:'Faro Display Lucky', Arial, sans-serif; font-weight:400; font-size:72px; line-height:1.05; margin:0; color:#2F2F32; }
section.red h1, section.red h2 { color:#FFFCF8; }
h3 { font-family:'Inter', Arial, sans-serif; font-weight:600; font-size:32px; line-height:1.2; margin:0 0 10px; color:#2F2F32; }
.lead { font-size:32px; line-height:1.35; margin:24px 0 0; color:#55555A; }
section.red .lead { color:#FFFCF8; }
.body { font-size:24px; line-height:1.4; margin:0; color:#55555A; }
.label { font-size:24px; font-weight:600; letter-spacing:2px; color:#B03D3D; margin:0 0 8px; }

/* cover */
.cover-panel { position:absolute; left:1080px; top:0; width:840px; height:1080px; background:#B03D3D; }
.cover-tile { position:absolute; width:405px; height:540px; box-shadow:0 18px 40px rgba(10,10,10,0.28); }
.cover-text { width:860px; }
.cover-text h1 { color:#B03D3D; margin-top:24px; }
.cover-logo { width:372px; height:32px; margin:0 0 150px; }
.cover-foot { font-size:24px; color:#55555A; margin:48px 0 0; }

/* grid slide */
section.gridslide { padding:128px 128px 128px 700px; }
.phone { position:absolute; left:128px; top:40px; width:461px; height:984px; background:#2F2F32; border-radius:44px; }
.phone-img { position:absolute; left:144px; top:56px; width:429px; height:952px; border-radius:30px; object-fit:cover; }
.points { font-size:32px; line-height:1.35; color:#2F2F32; margin:32px 0 0; padding-left:36px; }
.points li { margin:0 0 18px; }
.small { font-size:24px; line-height:1.4; color:#55555A; margin:8px 0 0; }

/* close-ups */
.tiles4 { display:flex; gap:40px; margin-top:40px; }
.tilecard { width:330px; }
.tilecard img { width:330px; height:440px; object-fit:cover; box-shadow:0 10px 26px rgba(10,10,10,0.16); }
.tilecard p { font-size:24px; line-height:1.3; margin:14px 0 0; color:#2F2F32; }

/* build-up */
.split { display:flex; gap:64px; margin-top:32px; align-items:flex-start; }
.buildup-img { width:1040px; height:668px; object-fit:contain; }

/* cards */
.cards3 { display:grid; grid-template-columns:1fr 1fr 1fr; gap:28px; margin-top:44px; }
.cards2 { display:grid; grid-template-columns:1fr 1fr; gap:28px; margin-top:44px; }
.card { background:#FFFCF8; border-radius:20px; padding:30px 32px; }
section.white .card { background:#F4EEE6; }
.card .num { font-family:'Faro Display Lucky', Arial, sans-serif; font-size:44px; line-height:1; color:#B03D3D; margin:0 0 12px; }

/* statement */
.statement { font-family:'Faro Display Lucky', Arial, sans-serif; font-size:72px; line-height:1.05; color:#B03D3D; margin:0; }
.pairs { display:grid; grid-template-columns:1fr 1fr 1fr; gap:28px; margin-top:56px; }
.pair { border-top:4px solid #B03D3D; padding-top:20px; }
.pair .from { font-size:32px; font-weight:600; line-height:1.25; margin:0 0 8px; color:#2F2F32; }

/* schedule */
.tables { display:flex; gap:64px; margin-top:36px; }
.tables table { width:800px; font-size:24px; color:#2F2F32; }

/* post slides */
section.post { display:flex; gap:64px; padding:112px 128px 96px; }
.visual { position:relative; width:560px; height:872px; flex:none; }
.v-cover { position:absolute; left:0; top:0; width:480px; height:640px; object-fit:cover; box-shadow:0 14px 34px rgba(10,10,10,0.18); }
.v-story { position:absolute; left:0; top:0; width:432px; height:768px; object-fit:cover; border-radius:24px; box-shadow:0 14px 34px rgba(10,10,10,0.18); }
.v-inside { position:absolute; left:372px; top:488px; width:210px; height:280px; object-fit:cover; border:6px solid #FFFCF8; box-shadow:0 12px 28px rgba(10,10,10,0.28); }
.v-label { position:absolute; left:0; top:664px; width:320px; font-size:24px; line-height:1.3; color:#55555A; margin:0; }
.v-label-story { top:792px; width:420px; }
.copy { width:1040px; }
.copy .eyebrow { margin-bottom:16px; }
.copy .idea { font-size:32px; line-height:1.3; color:#55555A; margin:20px 0 0; }
.block { margin-top:30px; }
.lines { font-size:24px; line-height:1.3; color:#2F2F32; margin:0; padding-left:36px; }
.lines li { margin:0 0 10px; }
.vo { font-size:24px; line-height:1.35; color:#2F2F32; font-style:italic; margin:0; }
.meta { display:grid; grid-template-columns:1fr 1fr 1.3fr; gap:32px; margin-top:30px; border-top:2px solid #E2D8CC; padding-top:22px; }
.meta p { font-size:24px; line-height:1.3; margin:0; color:#2F2F32; }
.meta .label { margin-bottom:6px; }

/* next steps */
.cols2 { display:grid; grid-template-columns:1fr 1fr; gap:80px; margin-top:48px; }
section.red .label { color:#FFFCF8; }
.redlist { font-size:32px; line-height:1.35; color:#FFFCF8; margin:12px 0 0; padding-left:36px; }
.redlist li { margin:0 0 16px; }
"""


def section(sid, cls, inner, notes):
    n = f"<aside>{e(notes)}</aside>" if notes else ""
    return f'<section id="{sid}" class="{cls}">\n{inner}\n{n}\n</section>\n'


slides = []  # (id, html)

# ---------- 1. Cover ----------
slides.append(("cover", section("cover", "white", f"""<div class="cover-panel"></div>
<img class="cover-tile" src="{B['01']}" alt="Door 01, closed: a Red Pot-shaped door on a White tile" style="left:1170px; top:150px; transform:rotate(-5deg);">
<img class="cover-tile" src="{B['13']}" alt="Door 13, open: Chip celebrating New Year inside the Pot-shaped door" style="left:1430px; top:380px; transform:rotate(6deg);">
<div class="cover-text">
<img class="cover-logo" src="{B['logo']}" alt="Collection Pot">
<p class="eyebrow">INSTAGRAM · DECEMBER 2026</p>
<h1>Chip’s Advent Pot</h1>
<p class="lead">An advent calendar on the Collection Pot grid: a new door every other day, from 7 December to New Year’s Eve.</p>
<p class="cover-foot">Concept proposal</p>
</div>""", "Chip’s Advent Pot: an Instagram advent calendar for December 2026. Each feed post is one door of the calendar, and together they turn the profile grid into the calendar itself.")))

# ---------- 2. Grid ----------
slides.append(("grid", section("grid", "white gridslide", f"""<div class="phone"></div>
<img class="phone-img" src="{B['grid']}" alt="The Instagram profile on 31 December: 15 tiles in five rows, alternating Red and White, each a Pot-shaped advent door">
<p class="eyebrow">THE GRID</p>
<h2>The profile becomes the calendar</h2>
<ul class="points">
<li>15 feed posts make five full rows. On 31 Dec the calendar is complete at the top of the profile.</li>
<li>Red and White alternate, so it’s a checkerboard on every day of the month.</li>
<li>Reels and carousels show the door closed: you swipe or press play to open it. Statics show it open, with Chip inside.</li>
<li>Fairy lights and a snowy ledge meet at every tile edge, so each row reads as one shelf.</li>
</ul>
<p class="small">The newest post sits top-left, so the finished calendar counts down to New Year.</p>""",
"This is the profile as it will look on 31 December. Thirteen doors plus two warm-up posts make 15 tiles, five full rows. Closed doors are Reels and carousels: the swipe or the first second of the Reel opens them. Open doors are statics and the two warm-ups. Red is Collection Pot’s secondary Red, used as the Christmas colour.")))

# ---------- 3. Close-ups ----------
cards = [("02", "Closed, on Red · Door 02 (carousel)"), ("10", "Open, on Red · Door 10 (static)"),
         ("01", "Closed, on White · Door 01 (Reel)"), ("13", "Open, on White · Door 13 (static)")]
tc = "\n".join(f'<div class="tilecard"><img src="{B[k]}" alt="{e(c)}"><p>{e(c)}</p></div>' for k, c in cards)
slides.append(("closeups", section("closeups", "cream", f"""<p class="eyebrow">THE TILES</p>
<h2>Four versions of one door</h2>
<div class="tiles4">
{tc}
</div>
<p class="body" style="margin-top:36px;">The Pot shape does the Christmas work: the doors, the snow and the fairy-light bulbs. Chip is always an official 3D render, always on White.</p>""",
"Closed doors carry DOOR and the number in Faro Display Lucky, a bow, a knob and a perforated edge, like a cardboard advent calendar. Open doors become a recess with Chip inside, and the number moves to the background. Fairy-light bulbs are White on Red and Gold on White, so Gold, the brand’s hero colour, stays in the grid without ever sitting on Red.")))

# ---------- 4. Build-up ----------
slides.append(("buildup", section("buildup", "white", f"""<p class="eyebrow">HOW IT FILLS UP</p>
<h2>It looks right on every day of December</h2>
<div class="split">
<img class="buildup-img" src="{B['buildup']}" alt="Four snapshots of the profile grid on 3, 7, 19 and 31 December, filling up row by row">
<div>
<p class="lead" style="margin-top:0;">Grey tiles are older posts.</p>
<p class="body" style="margin-top:20px;">Every new post shifts the grid along by one. Because no picture is split across tiles, the checkerboard, the fairy lights and the snowy ledges still line up, from the first warm-up to the last door.</p>
</div>
</div>""", "Snapshots on Thu 3 Dec (first warm-up), Mon 7 Dec (Door 01), Sat 19 Dec (halfway) and Thu 31 Dec (complete, five full rows).")))

# ---------- 5. Idea ----------
slides.append(("idea", section("idea", "white", f"""<p class="eyebrow">THE IDEA</p>
<p class="statement">Behind every door: one December headache, sorted.</p>
<p class="lead">Each door pairs a real December pain point with one Pot feature that fixes it. By New Year, people have seen the whole product without being sold to every other day.</p>
<div class="pairs">
<div class="pair"><p class="from">The silent class chat</p><p class="body">One link or QR code, and no bank details in the chat.</p></div>
<div class="pair"><p class="from">£200 of Secret Santa tat</p><p class="body">One team Pot for the person who kept the place running.</p></div>
<div class="pair"><p class="from">Missed the last post</p><p class="body">Pots are digital: no stamps, no queues, no posting dates.</p></div>
</div>""", "The series promise. Every door is a December pain point plus the Pot feature that solves it, so the campaign teaches the product as it entertains.")))

# ---------- 6. The run ----------
slides.append(("run", section("run", "cream", f"""<p class="eyebrow">THE RUN</p>
<h2>Three phases, 3 to 31 December</h2>
<div class="cards3">
<div class="card"><p class="num">3–6 Dec</p><h3>Warm-up</h3><p class="body">Two feed posts and a teaser Story. They catch the teacher-gift window early and own the late start.</p></div>
<div class="card"><p class="num">7–23 Dec</p><h3>Doors 01–09: easy to sort</h3><p class="body">The organiser’s side: collecting, chasing, cards and last-minute gifts.</p></div>
<div class="card"><p class="num">25–31 Dec</p><h3>Doors 10–13: impossible to forget</h3><p class="body">The receiving side: Christmas Day, reading the messages, spending the Pot, New Year.</p></div>
</div>
<p class="body" style="margin-top:40px;">A door every other day lands exactly on Christmas Day and New Year’s Eve. Doors open at 7:30am, before school and work.</p>""",
"The two halves follow the brand promise: Easy to sort, then Impossible to forget. Most English schools break up on Fri 18 Dec, so teacher-gift content comes first. Posting time can move once Insights shows when the audience is most active.")))

# ---------- 7. Schedule ----------
rows = [("W1", "Thu 3 Dec", "The class chat", "Reel"), ("W2", "Sat 5 Dec", "“I don’t need anything”", "Carousel"),
        ("W3", "Sun 6 Dec", "Doors open tomorrow", "Story"), ("01", "Mon 7 Dec", "December has entered the chat", "Reel"),
        ("02", "Wed 9 Dec", "Teacher gifts: “Do NOT swipe.”", "Carousel"), ("03", "Fri 11 Dec", "Secret Santa vs one team Pot", "Carousel"),
        ("04", "Sun 13 Dec", "“It was 30% off”", "Static"), ("05", "Tue 15 Dec", "Out of office, not out of the loop", "Reel"),
        ("06", "Thu 17 Dec", "What did Dave from Sales write?", "Carousel"), ("07", "Sat 19 Dec", "Peak December panic", "Reel"),
        ("08", "Mon 21 Dec", "The real Christmas schedule", "Carousel"), ("09", "Wed 23 Dec", "Missed the last post?", "Static"),
        ("10", "Fri 25 Dec", "Merry Christmas", "Static"), ("11", "Sun 27 Dec", "Engaged over Christmas?", "Carousel"),
        ("12", "Tue 29 Dec", "Twixmas: open the Pot", "Reel"), ("13", "Thu 31 Dec", "Last door of the year", "Static")]
def table(rs):
    head = '<tr><th style="width:9%">#</th><th style="width:19%">Date</th><th style="width:54%">Post</th><th style="width:18%">Format</th></tr>'
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{e(c)}</td><td>{d}</td></tr>" for a, b, c, d in rs)
    return f"<table>{head}{body}</table>"
slides.append(("schedule", section("schedule", "white", f"""<p class="eyebrow">AT A GLANCE</p>
<h2>The calendar</h2>
<div class="tables">
{table(rows[:8])}
{table(rows[8:])}
</div>
<p class="body" style="margin-top:28px;">15 feed posts plus one Story (W3). 5 Reels, 6 carousels, 4 statics: about four a week.</p>""",
"W = warm-up post. The Sun 6 Dec teaser is a Story only, so the feed has exactly 15 posts and the grid completes as five full rows.")))

# ---------- 8. Divider ----------
slides.append(("posts", section("posts", "red", """<p class="eyebrow">THE POSTS</p>
<h1>The doors, one by one</h1>
<p class="lead" style="max-width:1300px;">Each slide shows the post’s cover as it sits in the grid. For Reels and carousels, the small tile shows what’s behind the door.</p>""",
"Sixteen slides follow: two warm-up posts, the teaser Story, then Doors 01 to 13. Speaker notes on each slide carry the visual and production detail.")))

# ---------- Post slides ----------
POSTS = [
 dict(sid="w1", img="W1", eyebrow="WARM-UP 1 · THU 3 DEC · REEL", title="The class chat",
      idea="Ask who’s collecting for the teacher gift, and watch the class chat go silent. One Pot link fixes it.",
      label="ON SCREEN", items=["“Quick q: who’s collecting for Miss Patel’s gift this year?”",
        "typing… typing… Seen by 31. “Cue tumbleweed.”",
        "“One Pot link. Everyone chips in and signs the card. No bank details in the chat.”"],
      vo="“The quickest way to silence a class chat? Ask who’s sorting the teacher gift. Drop a Pot link instead.”",
      meta=[("FOR", "Parents and class reps"), ("POT FEATURE", "One link or QR code, no bank details"), ("CALL TO ACTION", "Send this to your class rep")],
      vlabel="Reel cover (warm-up, open)",
      notes="Goes first because most schools break up on Fri 18 Dec and class reps need time to collect. Visual: a phone-screen animation of a made-up chat, “Year 4 Parents”, with initials for avatars (no faces). The typing bubbles appear and vanish, “Seen by 31”, silence; then a Pot link drops in and the replies flood in. Ends on Chip with the teacher Pot on his phone. Caption hook: “Every class chat has a moment of silence. It’s usually this one.” Story poll: “Class rep this year? Yes / Thankfully not”."),
 dict(sid="w2", img="W2", eyebrow="WARM-UP 2 · SAT 5 DEC · CAROUSEL, 5 SLIDES", title="“I don’t need anything”",
      idea="A saveable gift guide for the hardest person to buy for, ending in “let them choose”.",
      label="SLIDES", items=["“Gift ideas for the person who says ‘I don’t need anything’.”",
        "“The coffee snob → a proper espresso setup.”",
        "“The homebody → a weekend away they’d never book for themselves.”",
        "“The one who means it → put it in a Pot. They swap it for gift cards at 60+ big-name retailers.”",
        "“Save this for the next ‘oh, don’t get me anything’.”"],
      meta=[("FOR", "Friends and family"), ("POT FEATURE", "E-gift, swapped for 60+ gift cards"), ("CAPTION HOOK", "“‘I don’t need anything’ is not a gift list, Aunt Su.”")],
      vlabel="Carousel cover (warm-up, open)",
      notes="Chip dreaming of presents on the cover; Chip with a gift on the last slide. Inside slides alternate White and Red. Call to action: save it, and tag the person who always says this."),
 dict(sid="w3", img="story", story=True, eyebrow="TEASER · SUN 6 DEC · STORY ONLY", title="Doors open tomorrow",
      idea="Owns the late start with a joke and sets up the series. It lives in Stories, so the feed stays at exactly 15 posts.",
      label="ON SCREEN", items=["“Our advent calendar starts tomorrow.”",
        "“Yes, on the 7th. Fashionably late, like Dave from Sales’ tenner.”",
        "Door 01, still closed, with a gift tag: “Do not open until Mon 7th”."],
      meta=[("FOR", "Everyone"), ("STICKER", "Countdown to Mon 7 Dec, 7:30am"), ("CALL TO ACTION", "Turn on post notifications")],
      vlabel="Story (9:16)",
      notes="Introduces Dave from Sales, the running joke: always late with his tenner, illegible on cards. He returns in Doors 05, 06 and 08. The countdown sticker lets followers set a reminder for Door 01."),
 dict(sid="door-01", img="01", inside="01o", eyebrow="DOOR 01 · MON 7 DEC · REEL", title="December has entered the chat",
      idea="The first door opens on Chip, hot chocolate raised, and shows what the series is.",
      label="ON SCREEN", items=["“Door 01: December has officially entered the chat.”", "“A new door every other day till New Year.”"],
      vo="“Door one. Before the office party, the school-run chaos and three weeks of ‘is it Friday yet?’, here’s Chip, hot chocolate in hand, to kick things off.”",
      meta=[("FOR", "Everyone"), ("POT FEATURE", "The series itself"), ("CALL TO ACTION", "Follow so you don’t miss a door")],
      vlabel="Cover · the Reel opens the door",
      notes="The Reel cover is the closed door. In the first second, under the fairy lights, the door swings open as Pot-shaped snow falls; Chip (smiling, Santa hat) cuts on the beat to Chip raising his hot chocolate. Pull back to the full calendar: 13 doors, 01 open. Warm, lightly jazzy audio. Motion stays calm and intentional, per the brand’s motion rules."),
 dict(sid="door-02", img="02", inside="02o", eyebrow="DOOR 02 · WED 9 DEC · CAROUSEL, 6 SLIDES", title="Teacher gifts: “Do NOT swipe.”",
      idea="Reverse psychology for the most time-critical Pot of December. A closed door that says “don’t swipe” is the perfect tease.",
      label="BEHIND THE DOOR", items=["Door opens on Chip, hand up: “Door 02: Do NOT swipe.”",
        "“We said don’t. Fine. 30 kids, 30 separate gifts: 14 mugs, 9 candles and enough chocolate to last till Easter.”",
        "“Pool it, and it’s one gift worth having: a bookshop haul, a spa day, a proper night out.”",
        "“One class Pot. Everyone chips in, adds a message, and Miss Patel picks her own treat.”",
        "“Save this. Send it to your class rep. Term ends sooner than you think.”"],
      meta=[("FOR", "Parents"), ("POT FEATURE", "Class Pot with everyone’s messages"), ("CALL TO ACTION", "Send it to your class rep")],
      vlabel="Cover · swipe to open",
      notes="Mugs and candles appear only as the pile-up of individual gifts a class Pot replaces. Slide 4 screen-records the teacher demo Pot, with the onboarding tooltip and chat widget hidden (it has no faces). Caption tip: some schools cap staff gift values, so check before setting a target. Last-call Story on Mon 14 Dec: “Term ends Friday. Class Pot sorted?”"),
 dict(sid="door-03", img="03", inside="03o", eyebrow="DOOR 03 · FRI 11 DEC · CAROUSEL, 5 SLIDES", title="Secret Santa vs one team Pot",
      idea="Pool the Secret Santa money into one team Pot for the person who kept the place running.",
      label="BEHIND THE DOOR", items=["Door opens on Chip at a desk buried in admin: “Office Secret Santa. Thrilling in theory. Chaotic in practice.”",
        "Photo flat-lay: “20 people. £10 each. £200 of novelty socks, scented candles and desk-sized snow globes.”",
        "“This year, pool it. One team Pot for the office manager, the IT hero, the one who never forgets a birthday.”",
        "Chip with his feet up: “One link, or a QR code on the kitchen fridge. Zero chasing. Happy holidays.”"],
      meta=[("FOR", "Office teams"), ("POT FEATURE", "Link or QR code; alerts as people chip in"), ("CALL TO ACTION", "Tag who deserves the team Pot")],
      vlabel="Cover · swipe to open",
      notes="Collection Pot doesn’t run Secret Santa, so the post doesn’t pretend to: it swaps the lottery for one meaningful team gift. The flat-lay shows typical £10 individual buys (socks, a candle, a ‘World’s Okayest Colleague’ mug), which is what the team Pot replaces. Caption hook: “No shade to Secret Santa. Just to the snow globe.”"),
 dict(sid="door-04", img="04", eyebrow="DOOR 04 · SUN 13 DEC · STATIC", title="“It was 30% off”",
      idea="A shareable one-liner for shopping day, built to get comments.",
      label="ON SCREEN", items=["“‘It was 30% off’ isn’t a gift strategy, mate.”", "Caption opens: “They pick the gift. You all get the credit.”"],
      meta=[("FOR", "Everyone"), ("POT FEATURE", "They pick, you all get the credit"), ("COMMENT PROMPT", "“Drop the worst ‘it was on offer’ gift you’ve ever had.”")],
      vlabel="Static (open door)",
      notes="Chip shrugging in the open door: the shrug does the ‘…mate’ without breaking character. Story poll: “Ever bought a gift just because it was on offer? Guilty / Never (sure)”."),
 dict(sid="door-05", img="05", inside="05o", eyebrow="DOOR 05 · TUE 15 DEC · REEL", title="Out of office, not out of the loop",
      idea="Half the team is working from home, one’s on a train, one’s already at their parents’. Everyone still signs the card and chips in.",
      label="ON SCREEN", items=["“Door 05: Out of office doesn’t mean out of the loop.”", "“No limit on who can chip in. Or where from.”"],
      vo="“Whether half the team’s already on their parents’ sofa or chasing the last train home, nobody gets left off the card. Or the gift.”",
      meta=[("FOR", "Hybrid teams"), ("POT FEATURE", "No limit on contributors"), ("CAPTION HOOK", "“Signed by everyone. Even Dave. Eventually.”")],
      vlabel="Cover · the Reel opens the door",
      notes="Three hands-only scenes, with no faces (stock, filmed or AI, and never Chip in the AI footage): a laptop by a snowy window, a phone against a train window at dusk, hands round a cuppa. Each taps a phone and a small Pot icon floats into one glowing Pot. Ends on Chip sharing a Pot, added in the edit. Caption adds: no gift budget? A Pot works as a free group e-card too."),
 dict(sid="door-06", img="06", inside="06o", eyebrow="DOOR 06 · THU 17 DEC · CAROUSEL, 6 SLIDES", title="What did Dave from Sales write?",
      idea="The card nobody can read, against a card wall everyone can.",
      label="BEHIND THE DOOR", items=["Door opens on Chip reading a card: “Nobody knows what Dave from Sales wrote in 2019.”",
        "Photo of a scrawled card: “Is that ‘Merry Xmas’ or ‘Mary’s ex’?”",
        "“Neat messages. Proper photos. GIFs. Zero squinting.”",
        "“Lost for words? The AI writing tool’s got you. Want it on paper? Turn it into a printed card.”",
        "“Keep the words that actually meant something.”"],
      meta=[("FOR", "Office teams"), ("POT FEATURE", "Message wall, AI writing tool, printed cards"), ("CAPTION HOOK", "“Every name. Every message. One Pot they’ll keep.”")],
      vlabel="Cover · swipe to open",
      notes="The scrawled card is a real photo: cheap to shoot and funnier than AI. Photos on the message wall show pets, places or food, never faces."),
 dict(sid="door-07", img="07", inside="07o", eyebrow="DOOR 07 · SAT 19 DEC · REEL", title="Peak December panic",
      idea="The last Saturday before Christmas: fast chaos cuts, then calm as a Pot is set up in a few taps.",
      label="ON SCREEN", items=["“Door 07: Peak December panic.”", "“Fairy lights: tangled. Food shop: not done. Sellotape: gone.”", "“Group gift: sorted in a few clicks.”"],
      vo="“Fairy lights tangled? Check. Food shop still to do? Check. At least the group gift only takes a few clicks.”",
      meta=[("FOR", "Everyone"), ("POT FEATURE", "Set up in a few clicks"), ("CALL TO ACTION", "Create a Pot, link in bio")],
      vlabel="Cover · the Reel opens the door",
      notes="Hands and objects only, no faces. Cosy percussion that slows at the switch to a calm screen recording. Ends on Chip with hot cocoa. “A few clicks” is the website’s own claim; a timed claim such as “60 seconds” would need proof under UK advertising rules."),
 dict(sid="door-08", img="08", inside="08o", eyebrow="DOOR 08 · MON 21 DEC · CAROUSEL, 3 SLIDES", title="The real Christmas schedule",
      idea="A festive TV guide of what Christmas actually looks like.",
      label="BEHIND THE DOOR", items=["Door opens on Chip on the sofa: “Door 08: The real Christmas schedule.”",
        "TV guide: 24th, the Christmas film you’ve seen 14 times · 25th, nap (unofficial) · 26th, leftovers sandwich, round 1 · 27th, rounds 2 to 6 · 28th, chasing Dave for a tenner. “Next time, use a Pot and skip the 28th.”"],
      meta=[("FOR", "Everyone"), ("POT FEATURE", "No chasing"), ("ALT HEADLINE", "“Shortest day of the year. Longest list of people who owe you a tenner.”")],
      vlabel="Cover · swipe to open",
      notes="21 Dec is the shortest day of the year, hence the alternative headline. The TV-guide slide is White with Red and Black type."),
 dict(sid="door-09", img="09", eyebrow="DOOR 09 · WED 23 DEC · STATIC", title="Missed the last post?",
      idea="23 Dec is expected to be Royal Mail’s last Special Delivery date. Pots are digital, so they don’t need the post.",
      label="ON SCREEN", items=["“Door 09: Missed the last post? Pots don’t need it.”", "“A card and gift in one, from everyone. No stamps. No queues. No posting dates.”"],
      meta=[("FOR", "Last-minute givers"), ("POT FEATURE", "Digital: no stamps, no posting dates"), ("CAPTION HOOK", "“Two days to go. Who ended up in charge of the gift?”")],
      vlabel="Static (open door)",
      notes="Chip sliding across the snow with an envelope. Add a postmark-style stamp, “DEC 23”. Confirm Royal Mail’s 2026 last posting dates before publishing. Story poll: “Who’s sorting the family gift? Me / Someone else”."),
 dict(sid="door-10", img="10", eyebrow="DOOR 10 · FRI 25 DEC · STATIC", title="Merry Christmas",
      idea="Christmas Day lands on a Red door. Pure warmth, no sell.",
      label="ON SCREEN", items=["“Door 10: Merry Christmas from Chip and the whole crew.”", "Caption: “May your roast be crispy, your Wi-Fi behave, and nobody argue over the washing-up.”"],
      meta=[("FOR", "Everyone"), ("POT FEATURE", "None today"), ("CALL TO ACTION", "None: no link-in-bio push")],
      vlabel="Static (open door)",
      notes="Chip with hot cocoa in the armchair, with a tree and presents: his own festive render carries the Christmas details."),
 dict(sid="door-11", img="11", inside="11o", eyebrow="DOOR 11 · SUN 27 DEC · CAROUSEL, 6 SLIDES", title="Engaged over Christmas?",
      idea="Christmas is peak proposal season. For newly engaged couples, a Honeymoon Pot with a Wishlist is an easy first registry.",
      label="BEHIND THE DOOR", items=["Door opens on the cosy couple: “Engaged over Christmas? Congratulations!”",
        "“Now for the fun bit: the honeymoon. Amalfi sunsets. Kyoto at night. Slow mornings in Santorini.”",
        "“Or a lazy beach week where the hardest decision is which cocktail to order.”",
        "“Make it your registry: a Honeymoon Pot with a Wishlist. Guests chip in towards the moments you’ll remember.”",
        "“Save this for when you start your wedding list. And tag your other half.”"],
      meta=[("FOR", "Newly engaged couples"), ("POT FEATURE", "Honeymoon Pot + Wishlist"), ("CAPTION HOOK", "“Your first wedding admin task is… daydreaming.”")],
      vlabel="Cover · swipe to open",
      notes="This talks to the couple, not their friends: couples set up Honeymoon Pots as their registry. Slide 4 screen-records the Japan honeymoon demo Pot and its Wishlist (no faces in it). Last slide: Chip and partner, just married, with suitcases. Story quiz: “Dream honeymoon? Amalfi / Kyoto / Santorini / Beach week”."),
 dict(sid="door-12", img="12", inside="12o", eyebrow="DOOR 12 · TUE 29 DEC · REEL", title="Twixmas: open the Pot",
      idea="The receiving side of the promise: read every message slowly, then spend the Pot in the sales.",
      label="ON SCREEN", items=["“Door 12: Twixmas energy.”", "“Read every message. Twice.”", "“Then swap it for gift cards from 60+ big-name retailers. Just in time for the sales.”"],
      vo="“Between Christmas and New Year, time goes a bit slow. Open the Pot, read what everyone wrote, then put it towards the thing you’ve been eyeing up.”",
      meta=[("FOR", "People receiving a Pot"), ("POT FEATURE", "Message wall; 60+ gift cards"), ("CAPTION HOOK", "“What day is it? Doesn’t matter. Read your Pot.”")],
      vlabel="Cover · the Reel opens the door",
      notes="A cosy point-of-view scene, hands only: jumper sleeves, a phone in both hands, a blanket, a hot chocolate on the sofa arm. Motion of the message wall, then the gift-card swap screen. Ends on Chip wrapped in a blanket, added in the edit."),
 dict(sid="door-13", img="13", eyebrow="DOOR 13 · THU 31 DEC · STATIC (OR REEL RECAP)", title="Last door of the year",
      idea="The finale: Chip at midnight. As a Reel, the grid opens door by door as a recap of the series.",
      label="ON SCREEN", items=["“Door 13: Last door of the year.”", "Caption: “Cheers to bigger milestones, better group chats, and showing up for your people in 2027.”"],
      meta=[("FOR", "Everyone"), ("POT FEATURE", "The series recap"), ("CAPTION TEASE", "“First Pot of 2027? January birthdays, we see you.”")],
      vlabel="Static (open door)",
      notes="Chip in a party hat with a clock at midnight. The optional Reel version opens every door in turn and lands on Chip."),
]

for p in POSTS:
    if p.get("story"):
        vis = f'<img class="v-story" src="{B["story"]}" alt="Story mock: closed Door 01 with a gift tag, a countdown sticker and Chip on the snow"><p class="v-label v-label-story">{e(p["vlabel"])}</p>'
    else:
        vis = f'<img class="v-cover" src="{B[p["img"]]}" alt="{e(p["title"])}: cover tile">'
        if p.get("inside"):
            vis += f'<img class="v-inside" src="{B[p["inside"]]}" alt="{e(p["title"])}: the door opened, Chip inside">'
        vis += f'<p class="v-label">{e(p["vlabel"])}</p>'
    items = "".join(f"<li>{e(i)}</li>" for i in p["items"])
    vo = f'<div class="block"><p class="label">VOICEOVER</p><p class="vo">{e(p["vo"])}</p></div>' if p.get("vo") else ""
    meta = "".join(f'<div><p class="label">{e(a)}</p><p>{e(b)}</p></div>' for a, b in p["meta"])
    inner = f"""<div class="visual">{vis}</div>
<div class="copy">
<p class="eyebrow">{e(p['eyebrow'])}</p>
<h2>{e(p['title'])}</h2>
<p class="idea">{e(p['idea'])}</p>
<div class="block"><p class="label">{e(p['label'])}</p><ol class="lines">{items}</ol></div>
{vo}
<div class="meta">{meta}</div>
</div>"""
    slides.append((p["sid"], section(p["sid"], "white post", inner, p["notes"])))

# ---------- On brand ----------
ob = [("Chip, as he is", "Official 3D renders only: never AI-generated, redrawn or re-dressed. Always on White, inside the door."),
      ("One Christmas colour", "Red is the secondary colour for the occasion. Nothing Gold sits on Red; Gold stays on the White tiles and in Chip."),
      ("The Pot does the work", "Doors, snow and fairy-light bulbs are all the Pot shape. No generic Christmas clip art."),
      ("No faces", "Hands, objects, screens and point-of-view shots only, in filmed, stock and AI footage alike."),
      ("Claims we can stand behind", "“A few clicks”, 60+ gift cards, printed cards and Wishlists, all as the website describes them."),
      ("Gifting, done right", "Mugs and candles appear only as the pile-up of individual gifts that one Pot replaces.")]
obc = "\n".join(f'<div class="card"><h3>{e(a)}</h3><p class="body">{e(b)}</p></div>' for a, b in ob)
slides.append(("onbrand", section("onbrand", "cream", f"""<p class="eyebrow">ON BRAND</p>
<h2>Built inside the Collection Pot guidelines</h2>
<div class="cards3">
{obc}
</div>""", "Every look and copy decision was checked against the November 2026 brand guidelines: Chip rules, colour rules, the Pot device, tone of voice (capital P in Pot, no penguin puns).")))

# ---------- Production rules ----------
pr = [("01", "Exactly 15 feed posts", "From 3 to 31 Dec. Anything extra goes to Stories, or the pattern breaks."),
      ("02", "Unpin pinned posts", "From 3 Dec. Pinned posts sit top-left and push the calendar out of order."),
      ("03", "Reel covers are the closed door", "Upload the door tile as each Reel’s custom cover."),
      ("04", "Mind the crop", "Posts are 4:5 (1080×1350); the grid shows the 3:4 centre, so the door and title stay in the middle 1012 px.")]
prc = "\n".join(f'<div class="card"><p class="num">{a}</p><h3>{e(b)}</h3><p class="body">{e(c)}</p></div>' for a, b, c in pr)
slides.append(("rules", section("rules", "white", f"""<p class="eyebrow">KEEPING THE GRID INTACT</p>
<h2>Four production rules</h2>
<div class="cards2">
{prc}
</div>""", "These keep the calendar whole on the profile for the full month. Reels 1080×1920: keep the tile inside the centre 1080×1440 for the grid thumbnail.")))

# ---------- Next steps ----------
slides.append(("next", section("next", "red", """<p class="eyebrow">NEXT STEPS</p>
<h2>What we need, and what comes next</h2>
<div class="cols2">
<div><p class="label">FROM YOU</p><ul class="redlist">
<li>Sign-off on the concept and the grid. Warm-up 1 goes live on Thu 3 Dec.</li>
<li>An OK on “Dave from Sales” as the running character.</li>
<li>The footage route for Reels 05, 07 and 12: filmed, stock or AI.</li>
</ul></div>
<div><p class="label">FROM US</p><ul class="redlist">
<li>The Stories calendar.</li>
<li>Captions and hashtags for every post.</li>
<li>Production: the door sting, tile templates, Reels and carousels.</li>
</ul></div>
</div>""", "Dates to confirm before publishing: Royal Mail’s 2026 last posting dates (Door 09) and local school term dates (warm-ups and Door 02).")))

# ---------- index ----------
order = [s for s, _ in slides]
deck = {
    "v": 5,
    "createdOnFiles": {"v": 1, "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
    "lists": "css",
    "format": {"v": 1, "shared": ["project/deck.css"]},
    "title": "Chip's Advent Pot: Instagram December 2026 concept deck",
    "cover": "cover",
    "order": order,
    "sections": {
        "s1": {"description": "The grid: how the profile becomes the advent calendar", "start": "cover"},
        "s2": {"description": "The idea, the run and the calendar at a glance", "start": "idea"},
        "s3": {"description": "Each post, door by door", "start": "posts"},
        "s4": {"description": "On brand, production rules and next steps", "start": "onbrand"},
    },
    "faces": {
        "faro-display-lucky": {"family": "Faro Display Lucky", "src": B["font"]},
        "inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap"},
    },
    "designSystems": [],
}
with open(os.path.join(ROOT, "project", "deck.json"), "w") as f:
    json.dump(deck, f, ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, "project", "deck.css"), "w") as f:
    f.write(CSS.strip() + "\n")
for sid, h in slides:
    with open(os.path.join(ROOT, "project", "slides", f"{sid}.html"), "w") as f:
        f.write(h)

# ---------- local preview ----------
prev_css = CSS.replace("'Faro Display Lucky'", "'FaroLocal'")
sections = []
for sid, h in slides:
    hh = h
    for k, v in B.items():
        hh = hh.replace(v, "file://" + LOCAL[k])
    sections.append(hh.replace("<aside>", '<aside style="display:none">'))
prev = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'FaroLocal'; src:url('file://{LOCAL['font']}'); }}
body {{ margin:0; background:#888; }}
section {{ position:relative; width:1920px; height:1080px; overflow:hidden; margin:0 0 20px; }}
{prev_css}
</style></head><body>{''.join(sections)}</body></html>"""
with open(os.path.join(SCR, "deck_preview.html"), "w") as f:
    f.write(prev)
print(len(slides), "slides:", ", ".join(order))

# ---------- content dump for the PowerPoint build ----------
with open(os.path.join(SCR, "deck_content.json"), "w") as f:
    json.dump({"posts": POSTS, "rows": rows}, f, ensure_ascii=False, indent=1)
