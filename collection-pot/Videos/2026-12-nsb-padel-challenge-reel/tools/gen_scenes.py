#!/usr/bin/env python3
"""Writes the scenes and the root timeline of the NSB Padel Challenge Reel ("Then straight to school") into the HyperFrames project.

    python3 tools/gen_scenes.py project

Cut 2 (as built, 16 Dec 2026): v2 (33.0 s, approved by the client) plus one 4 s beat on the end card, 37.0 s.
Film times; every cue is set on a VO word (word times in SCRIPT.md).
  s1 hook    0.0-5.5   over plate 1: "Everyone's playing padel.", the racket hits (2.15), then a White Pot crop rises with "These 18 are playing all night."
  s2 title   5.5-10.0  the event's name on White, over a Gold and a Black Pot crop: "NSB Year 13's" on "N.S.B.", the name on "twelve-hour"
  s3 clock   10.0-23.5 a White Pot crop hangs from the top and holds the clock over plates 2-5; "Then straight to school." just after the racket lands
  s4 chip    15.0-18.0 4:00am on White: Chip asleep (render 95), then "Chip's in bed.", then "They're not."
  s5 end     23.5-37.0 the facts on their words, the line, Chip with his megaphone (render 124) on "You chip in",
                       cut 2: "Whatever you're collecting for, we're here for you." while Chip holds the megaphone, then the logo and LINK IN BIO
"""
import os, sys

OUT = sys.argv[1]
GOLD, BLACK, WHITE = "#F9B910", "#2F2F32", "#FFFCF8"
# The Pot: path from brand/references/website/site-assets/Marketing Website/Icons/potYellow.svg (viewBox 50 x 52), unchanged.
POT = ("M33.4026 0H15.7481C12.1464 0 11.7026 1.20578 10.7315 3.11657C10.2363 4.24328 1.35433 21.4404 0.550385 23.114"
       "C0.0230001 24.0958 -0.0155893 25.2093 0.00370528 26.3031C0.331713 43.5925 12.4423 52 24.5593 52H24.5914"
       "C36.7084 52 48.8254 43.5925 49.147 26.3031C49.1663 25.2093 49.1277 24.0892 48.6003 23.114"
       "C47.7964 21.4339 38.9209 4.23669 38.4192 3.11657C37.4416 1.19919 36.9978 0 33.4026 0Z")

FONTS = """    @font-face { font-family: "Faro Display Lucky"; src: url("assets/fonts/Faro-DisplayLucky.otf") format("opentype"); }
    @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-VariableFont_opszwght.ttf") format("truetype"); font-weight: 100 900; }"""

TYPE = f"""    .h {{ position: absolute; font-family: "Faro Display Lucky", sans-serif; font-weight: 400; line-height: 1; letter-spacing: -0.01em; margin: 0; }}
    .sf {{ position: absolute; font-family: "Faro Display Lucky", sans-serif; font-weight: 400; line-height: 1; letter-spacing: 0.02em; text-transform: uppercase; margin: 0; }}
    .on-plate {{ color: {WHITE}; text-shadow: 0 4px 28px rgba(0, 0, 0, .45); }}
    .ink {{ color: {BLACK}; }}
    .crop {{ position: absolute; overflow: visible; }}"""


def pot(cid, w, cx, top, fill, rot=0, hang=False):
    """A Pot crop: the brand's Pot, w px wide, centred on cx. top = where the Pot's flat top sits (rising crops);
    with hang=True, top = where its rounded bottom sits (crops hanging from the top of the frame)."""
    h = w * 52 / 50
    y = top - h if hang else top
    return (f'<div class="crop" id="{cid}" data-layout-allow-overflow style="left:{cx - w / 2:.0f}px; top:{y:.0f}px; width:{w}px; height:{h:.0f}px">'
            f'<svg viewBox="0 0 50 52" width="{w}" height="{h:.0f}" style="transform: rotate({rot}deg); transform-origin: 50% {"100%" if hang else "0%"}">'
            f'<path d="{POT}" fill="{fill}"/></svg></div>')


def scene(sid, dur, body, css, script):
    return f"""<template id="{sid}-template">
  <style>
{FONTS}
{TYPE}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920" data-layout-allow-overlap>
{body}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{script}
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""


# ---------------------------------------------------------------- s1: the hook, over plate 1 (0.0-5.5)
s1 = scene("s1", 5.5, f"""    <h1 class="h on-plate" id="s1-l1" style="left:110px; top:330px; width:860px; font-size:112px" data-var-text="hook">Everyone's<br>playing padel.</h1>
    <div id="s1-rise">
      {pot("s1-pot", 1500, 540, 880, WHITE, rot=-6)}
      <h2 class="h ink" id="s1-l2" style="left:0; top:965px; width:1080px; text-align:center; font-size:92px" data-var-text="line2">These 18<br>are playing<br>all night.</h2>
    </div>""",
"",
"""      // local = film. The hook lands on the cut and holds; the racket hits (2.15); the hook leaves, then the White Pot rises with line 2
      tl.fromTo("#s1-l1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.15);
      tl.to("#s1-l1", { opacity: 0, duration: 0.2, ease: "power1.in" }, 2.4);
      tl.fromTo("#s1-rise", { y: 1100 }, { y: 0, duration: 0.5, ease: "power3.out" }, 2.55);
      tl.fromTo("#s1-l2", { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power1.out" }, 3.05);""")

# ---------------------------------------------------------------- s2: the title card (5.5-10.0)
s2 = scene("s2", 4.5, f"""    <div id="s2-bg" style="position:absolute; inset:0; background:{WHITE}"></div>
    {pot("s2-gold", 2500, 560, 1040, GOLD, rot=-8)}
    {pot("s2-black", 2500, 560, 1170, BLACK, rot=-8)}
    <p class="sf ink" id="s2-sf" style="left:110px; top:400px; font-size:62px" data-var-text="standfirst">NSB Year 13's</p>
    <h1 class="h ink" id="s2-name" style="left:110px; top:500px; width:880px; font-size:114px" data-var-text="eventName">12 Hour<br>overnight<br>Padel Challenge</h1>""",
"",
"""      // film = local + 5.5. A hard cut to the card on "This is"; the standfirst on "N.S.B." (6.14), the name on "twelve-hour" (7.59). Hold.
      tl.fromTo("#s2-sf", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.6);
      tl.fromTo("#s2-name", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 2.05);""")

# ---------------------------------------------------------------- s3: the clock over plates 2-5 (10.0-23.5)
CLOCK_CSS = """    .clk { left:0; width:1080px; text-align:center; }
    .clk-big { top:395px; font-size:190px; }
    .clk-sf { top:318px; font-size:52px; }
    #s3-sf1, #s3-t1, #s3-t2, #s3-t3, #s3-t4, #s3-sf4, #s3-line { opacity: 0; }"""
s3 = scene("s3", 13.5, f"""    {pot("s3-crop", 1900, 540, 720, WHITE, rot=0, hang=True)}
    <p class="sf ink clk clk-sf" id="s3-sf1" data-var-text="day1">Thu 17 Dec</p>
    <h2 class="h ink clk clk-big" id="s3-t1" data-var-text="time1">8:30pm</h2>
    <h2 class="h ink clk clk-big" id="s3-t2" data-var-text="time2">1:00am</h2>
    <h2 class="h ink clk clk-big" id="s3-t3" data-var-text="time3">7:00am</h2>
    <p class="sf ink clk clk-sf" id="s3-sf4" data-var-text="day2">Fri</p>
    <h2 class="h ink clk clk-big" id="s3-t4" data-var-text="time4">8:30am</h2>
    <h2 class="h on-plate" id="s3-line" style="left:110px; top:800px; width:860px; font-size:104px" data-var-text="punchline">Then straight<br>to school.</h2>""",
CLOCK_CSS,
"""      // film = local + 10.0. The crop is already in place on the cut (only the plate moves); the clock fades up on "Thursday".
      // 10.0 Thu 8:30pm (plate 2) · 13.0 1:00am (plate 3) · 15.0-18.0 under the Chip frame · 18.0 7:00am (plate 4) · 20.5 Fri 8:30am (plate 5)
      tl.to(["#s3-sf1", "#s3-t1"], { opacity: 1, duration: 0.2 }, 0.15);
      tl.set(["#s3-sf1", "#s3-t1"], { opacity: 0 }, 3.0);
      tl.set("#s3-t2", { opacity: 1 }, 3.0);
      tl.set("#s3-t2", { opacity: 0 }, 5.0);
      tl.set("#s3-t3", { opacity: 1 }, 8.0);
      tl.set("#s3-t3", { opacity: 0 }, 10.5);
      tl.set(["#s3-sf4", "#s3-t4"], { opacity: 1 }, 10.5);
      // cause, then effect: the racket lands on "Racket down" (21.5), then the line (21.8), held 1.7 s to read
      tl.fromTo("#s3-line", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 11.8);""")

# ---------------------------------------------------------------- s4: 4:00am, Chip in bed (15.0-18.0)
s4 = scene("s4", 3.0, f"""    <div style="position:absolute; inset:0; background:{WHITE}"></div>
    {pot("s4-gold", 2400, 540, 1400, GOLD, rot=10)}
    <h2 class="h ink" id="s4-time" style="left:0; width:1080px; text-align:center; top:395px; font-size:190px" data-var-text="time">4:00am</h2>
    <h2 class="h ink" id="s4-l1" style="left:0; width:1080px; text-align:center; top:640px; font-size:84px" data-var-text="joke1">Chip's in bed.</h2>
    <h2 class="h ink" id="s4-l2" style="left:0; width:1080px; text-align:center; top:730px; font-size:84px" data-var-text="joke2">They're not.</h2>
    <img id="s4-chip" src="assets/chip/95-napping-trim.png" alt="Chip asleep on his pillow (official render 95)" style="position:absolute; left:200px; top:880px; width:680px">""",
"    #s4-chip, #s4-l1, #s4-l2 { opacity: 0; }",
"""      // film = local + 15.0. Hard cut to White: the time sits where the clock was; Chip pops up, then "Chip's in bed." (16.09), then "They're not." (17.14)
      tl.fromTo("#s4-chip", { opacity: 0, scale: 0.9, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }, 0.15);
      tl.fromTo("#s4-l1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 1.09);
      tl.fromTo("#s4-l2", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 2.14);""")

# ---------------------------------------------------------------- s5: the end card (23.5-37.0)
S5_CSS = """    #s5-f1, #s5-f2, #s5-f3, #s5-line, #s5-here, #s5-chip, #s5-logo, #s5-btn { opacity: 0; }"""
s5 = scene("s5", 13.5, f"""    <div style="position:absolute; inset:0; background:{BLACK}"></div>
    {pot("s5-gold", 2300, 540, 1470, GOLD, rot=0, hang=True)}
    {pot("s5-white", 2300, 540, 1400, WHITE, rot=0, hang=True)}
    <div id="s5-facts">
      <h2 class="h ink" id="s5-f1" style="left:110px; top:330px; font-size:120px" data-var-text="fact1">12 hours.</h2>
      <h2 class="h ink" id="s5-f2" style="left:110px; top:460px; font-size:120px" data-var-text="fact2">18 players.</h2>
      <h2 class="h ink" id="s5-f3" style="left:110px; top:590px; font-size:120px" data-var-text="fact3">14 charities.</h2>
    </div>
    <h2 class="h ink" id="s5-line" style="left:110px; top:330px; width:880px; font-size:92px" data-var-text="campaignLine">They play all night.<br>You chip in.</h2>
    <h2 class="h ink" id="s5-here" style="left:110px; top:330px; width:880px; font-size:92px" data-var-text="hereForYou" data-hold>Whatever you're<br>collecting for,<br>we're here for you.</h2>
    <img id="s5-chip" src="assets/chip/124-megaphone-trim.png" alt="Chip with his megaphone (official render 124)" style="position:absolute; left:290px; top:640px; width:520px">
    <img id="s5-logo" src="assets/logo/collection-pot-logo-linear-black.svg" alt="Collection Pot" style="position:absolute; left:230px; top:360px; width:620px">
    <div id="s5-btn" style="position:absolute; left:340px; top:470px; width:400px; height:84px; border-radius:42px; background:{BLACK}; color:{WHITE};
      display:flex; align-items:center; justify-content:center; font-family:'Inter', sans-serif; font-weight:600; font-size:34px; letter-spacing:0.025em; text-transform:uppercase" data-var-text="button">Link in bio</div>""",
S5_CSS,
"""      // film = local + 23.5. The beat comes back on the cut. The facts land on their words (23.6, 24.83, 26.04); the line replaces them (27.6);
      // Chip pops on "You chip in" (28.9). Cut 2: the line changes (30.0) to "Whatever you're collecting for, we're here for you." (speech 30.10-32.99)
      // while Chip holds the megaphone; it holds, then leaves; the logo lands on "Any amount helps" (34.0); the button (34.95, ahead of "Link in bio") holds 2 s.
      tl.fromTo("#s5-f1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.1);
      tl.fromTo("#s5-f2", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 1.33);
      tl.fromTo("#s5-f3", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 2.54);
      tl.to("#s5-facts", { opacity: 0, duration: 0.2 }, 3.9);
      tl.fromTo("#s5-line", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 4.1);
      tl.fromTo("#s5-chip", { opacity: 0, scale: 0.85, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, 5.4);
      tl.to("#s5-line", { opacity: 0, duration: 0.2 }, 6.25);
      tl.fromTo("#s5-here", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 6.5);
      tl.to("#s5-here", { opacity: 0, duration: 0.2 }, 10.25);
      tl.fromTo("#s5-logo", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 10.5);
      tl.fromTo("#s5-btn", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 11.45);""")

os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
for name, html in (("s1-hook", s1), ("s2-title", s2), ("s3-clock", s3), ("s4-chip", s4), ("s5-end", s5)):
    open(os.path.join(OUT, "compositions", name + ".html"), "w").write(html)
    print("wrote", name)

import json

DUR = 37.0
# (id, src, film start, duration, media start, extra style)  — see tools/prep_plates.sh for what was done to each take
PLATES = [
    ("plate-1", "plate-1.mp4", 0.0, 5.5, 0.45, ""),                                    # the racket hits at 2.15
    ("plate-2", "plate-2.mp4", 10.0, 3.0, 0.0, "top:250px; bottom:auto; height:1920px"),  # lowered under the clock crop; bounce 10.8, contact 11.45
    ("plate-3", "plate-3.mp4", 13.0, 2.0, 0.45, ""),                                   # the skid at 13.65
    ("plate-4", "plate-4.mp4", 18.0, 2.5, 0.0, ""),
    ("plate-5", "plate-5.mp4", 20.5, 3.0, 1.45, ""),                                   # the racket lands at 21.5
]
# VO: (clip number, film start of the clip, its length). Each clip's speech starts 60 ms in (tools/cut_vo.py).
# Cut 2: vo-12 is the pick-up line at 30.04; vo-11 moves 4 s later.
VO = [(1, 0.24, 1.983), (2, 2.56, 2.622), (3, 5.56, 4.396), (4, 10.04, 2.62), (5, 13.04, 1.992), (6, 15.04, 2.802),
      (7, 18.02, 2.151), (8, 20.54, 2.735), (9, 23.54, 3.761), (10, 27.54, 2.112), (12, 30.04, 3.069), (11, 34.04, 2.125)]
# SFX: (id, file, transient time in the film, volume). Start = transient - the file's onset.
ONSET = {"es-racket-hit-1": 0.056, "es-racket-hit-2": 0.058, "es-racket-hit-3": 0.058, "es-racket-hit-4": 0.059,
         "es-shoe-squeak": 0.046, "es-racket-drop": 0.189, "pop-high": 0.114, "sparkle": 0.025}
LEN = {"es-racket-hit-1": 0.35, "es-racket-hit-2": 0.35, "es-racket-hit-3": 0.35, "es-racket-hit-4": 0.35,
       "es-shoe-squeak": 0.4, "es-racket-drop": 0.5, "pop-high": 0.7, "sparkle": 1.8}
SFX = [
    ("sfx-hit-hook", "es-racket-hit-1", 2.15, 0.6),     # plate 1: the racket hits
    ("sfx-bounce", "es-racket-hit-2", 10.8, 0.25),     # plate 2: the ball bounces on the turf
    ("sfx-serve", "es-racket-hit-3", 11.45, 0.7),      # plate 2: first serve
    ("sfx-squeak", "es-shoe-squeak", 13.65, 1.0),      # plate 3: the skid
    ("sfx-pop-nap", "pop-high", 15.15, 0.2),           # Chip pops up, asleep
    ("sfx-drop", "es-racket-drop", 21.5, 0.8),         # plate 5: the racket lands; the music stops dead
    ("sfx-fact-1", "es-racket-hit-1", 23.6, 0.5),      # 12 hours.
    ("sfx-fact-2", "es-racket-hit-3", 24.83, 0.5),     # 18 players.
    ("sfx-fact-3", "es-racket-hit-4", 26.04, 0.5),     # 14 charities.
    ("sfx-pop-chip", "pop-high", 28.9, 0.25),          # Chip with his megaphone
    ("sfx-sparkle", "sparkle", 34.0, 0.22),            # the logo lands
]


def automation(points):
    return json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t, "v": v} for t, v in points]}]},
                      separators=(",", ":")).replace('"', "&quot;")


plates = "\n".join(
    f'        <video id="{i}" class="clip" src="assets/plates/{f}" muted playsinline data-start="{st}" data-duration="{d}" data-media-start="{ms}" data-track-index="1"'
    + (f' data-layout-allow-overflow style="{sty}"' if sty else "") + "></video>"
    for i, f, st, d, ms, sty in PLATES)
# Music part A: 0-21.5, stops dead as the racket lands. Part B: the beat comes back on the end card, from a downbeat (20.02 s in its file).
# Cut 2: part B is split at 30.0 (26.52 s in the file, on a beat). Part C repeats two bars (4 s at 120 bpm, from 22.52 s) and runs on to the
# bed's end, so the film still ends on the same last bar. The two bars match closely (waveform correlation 0.84).
music = (
    f'      <audio id="music-a" class="clip" src="assets/audio/music-bed.mp3" data-start="0" data-duration="21.5" data-media-start="0.02" data-volume="1" data-fade-out="0.03" data-track-index="10" data-timeline-role="music" '
    f'data-automation="{automation([(0, 0.7), (0.22, 0.19), (2.1, 0.19), (2.4, 0.23), (15.0, 0.23), (15.4, 0.18), (21.5, 0.18)])}"></audio>\n'
    f'      <audio id="music-b" class="clip" src="assets/audio/music-bed.mp3" data-start="23.5" data-duration="6.5" data-media-start="20.02" data-volume="1" data-fade-out="0.02" data-track-index="10" data-timeline-role="music" '
    f'data-automation="{automation([(0, 0.22), (6.5, 0.22)])}"></audio>\n'
    f'      <audio id="music-c" class="clip" src="assets/audio/music-bed.mp3" data-start="30.0" data-duration="{DUR - 30.0:.1f}" data-media-start="22.52" data-volume="1" data-fade-in="0.02" data-fade-out="0.8" data-track-index="10" data-timeline-role="music" '
    f'data-automation="{automation([(0, 0.22), (6.05, 0.22), (6.25, 0.36), (7.0, 0.36)])}"></audio>')
vo = "\n".join(
    f'      <audio id="vo-{n:02d}" class="clip" src="assets/audio/vo/vo-{n:02d}.wav" data-start="{st}" data-duration="{d}" data-volume="1" data-track-index="11" data-audio-group="voiceover"></audio>'
    for n, st, d in VO)
sfx = "\n".join(
    f'      <audio id="{i}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t - ONSET[f]:.3f}" data-duration="{LEN[f]}" data-volume="{v}" data-track-index="{12 + k % 3}"'
    + (' data-fade-out="0.4"' if f == "sparkle" else "") + "></audio>"
    for k, (i, f, t, v) in enumerate(SFX))

INDEX = f"""<!doctype html>
<html lang="en-GB" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Then straight to school · NSB Year 13 Padel Challenge · Collection Pot</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      :root {{ --cp-gold: #f9b910; --cp-black: #2f2f32; --cp-white: #fffcf8; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: var(--cp-black); }}
      #root {{ position: relative; width: 100%; height: 100%; }}
      #cam {{ position: absolute; inset: 0; z-index: 1; overflow: hidden; background: #000; }}
      #cam video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
    </style>
  </head>
  <body>
    <!--
      Cut 2 as built: 37.0 s, timed to the voiceover (tools/gen_scenes.py writes this file and compositions/). v2 (33.0 s) plus the "here for you" beat.
      Paint order: plates (z 1) < clock and hook graphics (z 5) < title card, Chip frame and end card (z 10).
      Pacing (Dec 2026 feedback): one thing moves at a time; the camera is still on every plate.
    -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="cam">
{plates}
      </div>
      <div id="s1" data-composition-id="s1" data-composition-src="compositions/s1-hook.html" data-start="0" data-duration="5.5" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 5"></div>
      <div id="s3" data-composition-id="s3" data-composition-src="compositions/s3-clock.html" data-start="10" data-duration="13.5" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 5"></div>
      <div id="s2" data-composition-id="s2" data-composition-src="compositions/s2-title.html" data-start="5.5" data-duration="4.5" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 10"></div>
      <div id="s4" data-composition-id="s4" data-composition-src="compositions/s4-chip.html" data-start="15" data-duration="3" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 10"></div>
      <div id="s5" data-composition-id="s5" data-composition-src="compositions/s5-end.html" data-start="23.5" data-duration="13.5" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 10"></div>

{music}

{vo}

{sfx}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(OUT, "index.html"), "w").write(INDEX)
print("wrote index.html")
