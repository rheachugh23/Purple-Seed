#!/usr/bin/env python3
"""Writes the posed scenes for the NSB Padel Challenge Reel ("Then straight to school") into the HyperFrames project.
One-off generator: after this, the HTML files are the source.

    python3 tools/gen_scenes.py project

Scenes (film times):
  s1 hook    0.0-5.5   over plate 1: "Everyone's playing padel.", then a White Pot crop rises with "These 18 are playing all night."
  s2 title   5.5-9.0   the event's name on White, over a Gold and a Black Pot crop
  s3 clock   9.0-21.0  a White Pot crop hangs from the top and holds the clock over plates 2-5; "Then straight to school."
  s4 chip    13.5-16.0 4:00am on White: Chip asleep (render 95), a Gold Pot crop below him
  s5 end     21.0-29.0 the facts, the line, Chip with his megaphone (render 124), the logo and LINK IN BIO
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
"""      // local = film. The hook lands on the cut, holds; at 2.5 it leaves and the White Pot rises with line 2
      tl.fromTo("#s1-l1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.15);
      tl.to("#s1-l1", { opacity: 0, duration: 0.2, ease: "power1.in" }, 2.4);
      tl.fromTo("#s1-rise", { y: 1100 }, { y: 0, duration: 0.5, ease: "power3.out" }, 2.5);
      tl.fromTo("#s1-l2", { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power1.out" }, 2.95);""")

# ---------------------------------------------------------------- s2: the title card (5.5-9.0)
s2 = scene("s2", 3.5, f"""    <div id="s2-bg" style="position:absolute; inset:0; background:{WHITE}"></div>
    {pot("s2-gold", 2500, 560, 1040, GOLD, rot=-8)}
    {pot("s2-black", 2500, 560, 1170, BLACK, rot=-8)}
    <p class="sf ink" id="s2-sf" style="left:110px; top:400px; font-size:62px" data-var-text="standfirst">NSB Year 13's</p>
    <h1 class="h ink" id="s2-name" style="left:110px; top:500px; width:880px; font-size:114px" data-var-text="eventName">12 Hour<br>overnight<br>Padel Challenge</h1>""",
"",
"""      // film = local + 5.5. A hard cut to the card; the standfirst, then the name. Hold.
      tl.fromTo("#s2-sf", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.1);
      tl.fromTo("#s2-name", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.3);""")

# ---------------------------------------------------------------- s3: the clock over plates 2-5 (9.0-21.0)
CLOCK_CSS = """    .clk { left:0; width:1080px; text-align:center; }
    .clk-big { top:395px; font-size:190px; }
    .clk-sf { top:318px; font-size:52px; }
    #s3-t2, #s3-t3, #s3-t4, #s3-sf4, #s3-line { opacity: 0; }"""
s3 = scene("s3", 12.0, f"""    {pot("s3-crop", 1900, 540, 720, WHITE, rot=0, hang=True)}
    <p class="sf ink clk clk-sf" id="s3-sf1" data-var-text="day1">Thu 17 Dec</p>
    <h2 class="h ink clk clk-big" id="s3-t1" data-var-text="time1">8:30pm</h2>
    <h2 class="h ink clk clk-big" id="s3-t2" data-var-text="time2">1:00am</h2>
    <h2 class="h ink clk clk-big" id="s3-t3" data-var-text="time3">7:00am</h2>
    <p class="sf ink clk clk-sf" id="s3-sf4" data-var-text="day2">Fri</p>
    <h2 class="h ink clk clk-big" id="s3-t4" data-var-text="time4">8:30am</h2>
    <h2 class="h on-plate" id="s3-line" style="left:110px; top:800px; width:860px; font-size:104px" data-var-text="punchline">Then straight<br>to school.</h2>""",
CLOCK_CSS,
"""      // film = local + 9.0. The crop drops in on the first serve and stays; only the clock changes.
      // 9.0 8:30pm (plate 2) · 11.5 1:00am (plate 3) · 13.5-16.0 under the Chip frame · 16.0 7:00am (plate 4) · 18.0 Fri 8:30am (plate 5)
      tl.fromTo("#s3-crop", { y: -760 }, { y: 0, duration: 0.45, ease: "power3.out" }, 0.0);
      tl.fromTo(["#s3-sf1", "#s3-t1"], { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0.35);
      tl.set(["#s3-sf1", "#s3-t1"], { opacity: 0 }, 2.5);
      tl.set("#s3-t2", { opacity: 1 }, 2.5);
      tl.set("#s3-t2", { opacity: 0 }, 4.5);
      tl.set("#s3-t3", { opacity: 1 }, 7.0);
      tl.set("#s3-t3", { opacity: 0 }, 9.0);
      tl.set(["#s3-sf4", "#s3-t4"], { opacity: 1 }, 9.0);
      // cause, then effect: the racket lands (18.0), then the line (18.7)
      tl.fromTo("#s3-line", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 9.7);""")

# ---------------------------------------------------------------- s4: 4:00am, Chip in bed (13.5-16.0)
s4 = scene("s4", 2.5, f"""    <div style="position:absolute; inset:0; background:{WHITE}"></div>
    {pot("s4-gold", 2400, 540, 1400, GOLD, rot=10)}
    <h2 class="h ink" id="s4-time" style="left:0; width:1080px; text-align:center; top:395px; font-size:190px" data-var-text="time">4:00am</h2>
    <h2 class="h ink" id="s4-line" style="left:0; width:1080px; text-align:center; top:640px; font-size:84px" data-var-text="joke">Chip's in bed.<br>They're not.</h2>
    <img id="s4-chip" src="assets/chip/95-napping-trim.png" alt="Chip asleep on his pillow (official render 95)" style="position:absolute; left:200px; top:880px; width:680px">""",
"",
"""      // film = local + 13.5. Hard cut to White: the time sits where the clock was; Chip pops up, then the line.
      tl.fromTo("#s4-chip", { opacity: 0, scale: 0.9, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.6)" }, 0.1);
      tl.fromTo("#s4-line", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.6);""")

# ---------------------------------------------------------------- s5: the end card (21.0-29.0)
S5_CSS = """    #s5-line, #s5-chip, #s5-logo, #s5-btn { opacity: 0; }"""
s5 = scene("s5", 8.0, f"""    <div style="position:absolute; inset:0; background:{BLACK}"></div>
    {pot("s5-gold", 2300, 540, 1470, GOLD, rot=0, hang=True)}
    {pot("s5-white", 2300, 540, 1400, WHITE, rot=0, hang=True)}
    <div id="s5-facts">
      <h2 class="h ink" id="s5-f1" style="left:110px; top:330px; font-size:120px" data-var-text="fact1">12 hours.</h2>
      <h2 class="h ink" id="s5-f2" style="left:110px; top:460px; font-size:120px" data-var-text="fact2">18 players.</h2>
      <h2 class="h ink" id="s5-f3" style="left:110px; top:590px; font-size:120px" data-var-text="fact3">14 charities.</h2>
    </div>
    <h2 class="h ink" id="s5-line" style="left:110px; top:330px; width:880px; font-size:92px" data-var-text="campaignLine">They play all night.<br>You chip in.</h2>
    <img id="s5-chip" src="assets/chip/124-megaphone-trim.png" alt="Chip with his megaphone (official render 124)" style="position:absolute; left:290px; top:640px; width:520px">
    <img id="s5-logo" src="assets/logo/collection-pot-logo-linear-black.svg" alt="Collection Pot" style="position:absolute; left:230px; top:360px; width:620px">
    <div id="s5-btn" style="position:absolute; left:340px; top:470px; width:400px; height:84px; border-radius:42px; background:{BLACK}; color:{WHITE};
      display:flex; align-items:center; justify-content:center; font-family:'Inter', sans-serif; font-weight:600; font-size:34px; letter-spacing:0.025em; text-transform:uppercase" data-var-text="button">Link in bio</div>""",
S5_CSS,
"""      // film = local + 21.0. The facts build on their words; the line replaces them; then Chip; then the logo and button.
      tl.fromTo("#s5-f1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.15);
      tl.fromTo("#s5-f2", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 1.05);
      tl.fromTo("#s5-f3", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 1.95);
      tl.to("#s5-facts", { opacity: 0, duration: 0.2 }, 2.95);
      tl.fromTo("#s5-line", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 3.05);
      tl.fromTo("#s5-chip", { opacity: 0, scale: 0.85, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, 3.8);
      tl.to("#s5-line", { opacity: 0, duration: 0.2 }, 5.4);
      tl.fromTo("#s5-logo", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 5.55);
      tl.fromTo("#s5-btn", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 5.95);""")

os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
for name, html in (("s1-hook", s1), ("s2-title", s2), ("s3-clock", s3), ("s4-chip", s4), ("s5-end", s5)):
    open(os.path.join(OUT, "compositions", name + ".html"), "w").write(html)
    print("wrote", name)

INDEX = """<!doctype html>
<html lang="en-GB" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Then straight to school · NSB Year 13 Padel Challenge · Collection Pot</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      :root { --cp-gold: #f9b910; --cp-black: #2f2f32; --cp-white: #fffcf8; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: var(--cp-black); }
      #root { position: relative; width: 100%; height: 100%; }
      #cam { position: absolute; inset: 0; z-index: 1; overflow: hidden; }
      #cam img, #cam video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    </style>
  </head>
  <body>
    <!--
      Storyboard v1: the plates are flat sketches (tools/sketch_plates.py) until the Higgsfield takes arrive.
      Paint order: plates (z 1) < clock and hook graphics (z 5) < title card, Chip frame and end card (z 10).
      Pacing (Dec 2026 feedback): one thing moves at a time; the camera is still on every plate.
    -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="29" data-width="1080" data-height="1920">
      <div id="cam">
        <img id="plate-1" class="clip" src="assets/plates/plate-1-sketch.png" alt="Sketch of plate 1" data-start="0" data-duration="5.5" data-track-index="1">
        <img id="plate-2" class="clip" src="assets/plates/plate-2-sketch.png" alt="Sketch of plate 2" data-start="9" data-duration="2.5" data-track-index="1">
        <img id="plate-3" class="clip" src="assets/plates/plate-3-sketch.png" alt="Sketch of plate 3" data-start="11.5" data-duration="2" data-track-index="1">
        <img id="plate-4" class="clip" src="assets/plates/plate-4-sketch.png" alt="Sketch of plate 4" data-start="16" data-duration="2" data-track-index="1">
        <img id="plate-5" class="clip" src="assets/plates/plate-5-sketch.png" alt="Sketch of plate 5" data-start="18" data-duration="3" data-track-index="1">
      </div>
      <div id="s1" data-composition-id="s1" data-composition-src="compositions/s1-hook.html" data-start="0" data-duration="5.5" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 5"></div>
      <div id="s3" data-composition-id="s3" data-composition-src="compositions/s3-clock.html" data-start="9" data-duration="12" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 5"></div>
      <div id="s2" data-composition-id="s2" data-composition-src="compositions/s2-title.html" data-start="5.5" data-duration="3.5" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 10"></div>
      <div id="s4" data-composition-id="s4" data-composition-src="compositions/s4-chip.html" data-start="13.5" data-duration="2.5" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 10"></div>
      <div id="s5" data-composition-id="s5" data-composition-src="compositions/s5-end.html" data-start="21" data-duration="8" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: 10"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(OUT, "index.html"), "w").write(INDEX)
print("wrote index.html")
