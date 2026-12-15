#!/usr/bin/env python3
"""Writes the posed scenes for Door 12 ("Twixmas: open the Pot") into the HyperFrames project.
Adapted from Door 07's generator (../2026-12-advent-door-07-reel/tools/gen_scenes.py, itself from Doors 05 and 01), so
the door sting, lights, snow, ledge and type match across the series. Door 12 is the first White tile Reel: the tile's
colours follow the campaign's White theme (campaigns/2026-12-chips-advent-pot/source/posts.html, KIND.white): White
ground, Black wire, pale snow with a soft edge, a grey ledge line, Black type. One-off generator: after this, the HTML
files are the source.

    python3 tools/gen_scenes.py project
"""
import os, sys

OUT = sys.argv[1]
GOLD, BLACK, WHITE = "#F9B910", "#2F2F32", "#FFFCF8"
SEC = ["#F0ABD1", "#78DEC2", "#FC9E59", "#A3DEF5", "#CFB0F0", "#B5FA80"]
# The Pot: path from brand/references/website/site-assets/Marketing Website/Icons/potYellow.svg (viewBox 50 x 52), unchanged.
POT = ("M33.4026 0H15.7481C12.1464 0 11.7026 1.20578 10.7315 3.11657C10.2363 4.24328 1.35433 21.4404 0.550385 23.114"
       "C0.0230001 24.0958 -0.0155893 25.2093 0.00370528 26.3031C0.331713 43.5925 12.4423 52 24.5593 52H24.5914"
       "C36.7084 52 48.8254 43.5925 49.147 26.3031C49.1663 25.2093 49.1277 24.0892 48.6003 23.114"
       "C47.7964 21.4339 38.9209 4.23669 38.4192 3.11657C37.4416 1.19919 36.9978 0 33.4026 0Z")
PW, PH = 50.0, 52.0

FONTS = """    @font-face { font-family: "Faro Display Lucky"; src: url("assets/fonts/Faro-DisplayLucky.otf") format("opentype"); }
    @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-VariableFont_opszwght.ttf") format("truetype"); font-weight: 100 900; }"""


def rng(seed):
    s = seed * 9301 + 49297
    def r():
        nonlocal s
        s = (s * 9301 + 49297) % 233280
        return s / 233280
    return r


def pot_at(x, y, w, fill, extra=""):
    k = w / PW
    return f'<path d="{POT}" fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" {extra}/>'


def lights(sid, wire, bulbs, y0=112, ym=232):
    ctrl = 2 * ym - y0
    s = f'<path d="M-6 {y0} Q540 {ctrl} 1086 {y0}" fill="none" stroke="{wire}" stroke-opacity=".9" stroke-width="4.8"/>'
    for j, t in enumerate([0.08, 0.25, 0.42, 0.58, 0.75, 0.92]):
        x = (1 - t) ** 2 * -6 + 2 * (1 - t) * t * 540 + t * t * 1086
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * ctrl + t * t * y0
        b = bulbs[j % len(bulbs)]
        s += (f'<rect x="{x-8:.1f}" y="{y-3:.1f}" width="16" height="13" rx="3" fill="{BLACK}"/>'
              f'<g filter="url(#{sid}-glow)">{pot_at(x-19, y+8, 38, b)}</g>')
    return s


def snow(seed, n, fill, accept, edge="none", smin=18, srange=33):
    r = rng(seed); out = []; k = 0; tries = 0
    while k < n and tries < 6000:
        tries += 1
        x, y, size = r() * 1050 + 15, 160 + r() * 1500, smin + r() * srange
        if not accept(x, y, size):
            continue
        op = 0.6 + r() * 0.4; rot = r() * 40 - 20
        out.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})">{pot_at(-size/2, -size*0.52, size, fill, f"fill-opacity=\"{op:.2f}\" stroke=\"{edge}\" stroke-width=\"3\"")}</g>')
        k += 1
    return "".join(out)


def snowcap(fx, fy, fw, sid):
    L, R, T = fx + fw * 0.27, fx + fw * 0.73, fy + 2
    w = R - L
    q = fw / 660   # the cap's bumps scale with the door
    return (f'<path d="M{L-9*q:.1f} {T+4.5*q:.1f} C{L-12*q:.1f} {T-18*q:.1f} {L+18*q:.1f} {T-30*q:.1f} {L+w*.18:.1f} {T-24*q:.1f} '
            f'C{L+w*.28:.1f} {T-45*q:.1f} {L+w*.46:.1f} {T-42*q:.1f} {L+w*.55:.1f} {T-27*q:.1f} '
            f'C{L+w*.66:.1f} {T-42*q:.1f} {L+w*.86:.1f} {T-39*q:.1f} {L+w*.9:.1f} {T-21*q:.1f} '
            f'C{R+12*q:.1f} {T-24*q:.1f} {R+27*q:.1f} {T-9*q:.1f} {R+21*q:.1f} {T+4.5*q:.1f} '
            f'C{R+9*q:.1f} {T+12*q:.1f} {L:.1f} {T+12*q:.1f} {L-9*q:.1f} {T+4.5*q:.1f}Z" fill="{WHITE}" filter="url(#{sid}-soft)"/>')


def ledge(y, shade=0.08):
    d = (f"M-6 {y} C120 {y-36} 252 {y-30} 372 {y-12} C498 {y+6} 618 {y-48} 756 {y-30} "
         f"C876 {y-15} 978 {y+9} 1086 {y}")
    return (f'<path d="{d} L1086 1926 L-6 1926Z" fill="{WHITE}"/>'
            f'<path d="{d}" fill="none" stroke="#0A0A0A" stroke-opacity="{shade}" stroke-width="9" transform="translate(0 9)"/>')


def defs(sid):
    return f"""<defs>
        <filter id="{sid}-glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="7" in="SourceGraphic" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
        <filter id="{sid}-soft" x="-20%" y="-50%" width="140%" height="200%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#0A0A0A" flood-opacity=".18"/></filter>
        <filter id="{sid}-raised" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="1.5" dy="2.7" stdDeviation="2.1" flood-color="#0A0A0A" flood-opacity=".3"/></filter>
        <filter id="{sid}-inset" x="-20%" y="-20%" width="140%" height="140%">
          <feOffset dx="6" dy="7" in="SourceAlpha" result="off"/><feGaussianBlur stdDeviation="5" in="off" result="blur"/>
          <feComposite operator="out" in="SourceAlpha" in2="blur" result="inv"/><feFlood flood-color="#0A0A0A" flood-opacity=".38"/>
          <feComposite operator="in" in2="inv"/>
        </filter>
      </defs>"""


BOW = """<g fill="{c}" transform="translate({x:.1f} {y:.1f}) scale({k:.3f})">
  <path d="M16.9 5.4 C14.6 2.8 11.2 2.6 11.3 4.8 C11.4 6.8 14.6 6.8 16.9 5.4Z"/><path d="M16.9 5.4 C19.2 2.8 22.6 2.6 22.5 4.8 C22.4 6.8 19.2 6.8 16.9 5.4Z"/>
  <path d="M16.4 5.6 L14.6 9.8 L15.9 9.4 L16.6 10.6 L17.2 5.8Z"/><path d="M17.4 5.6 L19.2 9.8 L17.9 9.4 L17.2 10.6 L16.6 5.8Z"/>
  <circle cx="16.9" cy="5.4" r="1.25"/></g>"""


def closed_door(sid, w, num):
    """The closed Gold door, as on the Reel cover: perforated edge, Black bow, DOOR and the number in Black, a knob.
    Drawn in its own box (0, 0, w, h); proportions from the cover (production/reel-covers, posts.html)."""
    h = w * PH / PW
    k = w / 33.88
    return f"""<g filter="url(#{sid}-raised)">{pot_at(0, 0, w, GOLD)}</g>
          {pot_at(0, 0, w, "none", 'stroke="#0A0A0A" stroke-opacity=".3" stroke-width="0.3"')}
          <g transform="translate({w/2:.1f} {h/2:.1f}) scale(.93) translate({-w/2:.1f} {-h/2:.1f})">{pot_at(0, 0, w, "none", 'stroke="rgba(10,10,10,.28)" stroke-width="0.24" stroke-dasharray=".6 .6"')}</g>
          {BOW.format(c=BLACK, x=w/2 - 16.9*k, y=0, k=k)}
          <text data-layout-ignore x="{w/2:.1f}" y="{h*0.434:.1f}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="{w*0.065:.1f}" letter-spacing="{w*0.0124:.1f}" fill="{BLACK}">DOOR</text>
          <text data-layout-ignore x="{w/2:.1f}" y="{h*0.817:.1f}" text-anchor="middle" font-family="Faro Display Lucky" font-size="{w*0.3955:.1f}" fill="{BLACK}">{num}</text>
          <circle cx="{w*0.8737:.1f}" cy="{h*0.583:.1f}" r="{w*0.0266:.1f}" fill="{BLACK}"/>"""





SNOW_W, SNOW_EDGE, LEDGE_SHADE = "#E3E8E8", "rgba(10,10,10,.10)", 0.13   # the White tile's snow and ledge (KIND.white)


# ---------------------------------------------------------------- s1: the Door 12 sting (0.0 to 1.2 s)
def s1():
    """The series sting with the Door 12 cover's door and title, on the White tile. The tile is the cover lifted
    ~260 px (door top 623 -> 360) so the title sits inside the Reels safe zone (288 to 1248 px down)."""
    sid = "s1"
    DX, DY, DW = 210, 360, 660
    DH = DW * PH / PW
    cx, cy = DX + DW / 2, DY + DH / 2
    accept = lambda x, y, s: not (150 < x < 930 and 296 < y < 1090) and y < 1030 and not (y < 300 and 60 < x < 1020 and y > 230)
    hole = f'url("assets/pot/pot.svg") {DX}px {DY}px / {DW}px {DH:.1f}px no-repeat'
    door_svg = f"""<svg id="s1-door-svg" viewBox="0 0 {DW} {DH:.1f}" width="{DW}" height="{DH:.1f}">
          {closed_door(sid, DW, "12")}
        </svg>"""
    return f"""<template id="s1-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #s1-tile {{ position: absolute; inset: 0; transform-origin: {cx:.0f}px {cy:.0f}px; }}
    #s1-bg {{ position: absolute; inset: 0; background: {WHITE};
      -webkit-mask: linear-gradient(#000, #000), {hole}; -webkit-mask-composite: xor;
      mask: linear-gradient(#000, #000), {hole}; mask-composite: exclude; }}
    #root svg.layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
    #s1-hinge {{ position: absolute; left: {DX}px; top: {DY}px; width: {DW}px; height: {DH:.1f}px; perspective: 2600px; }}
    #s1-door {{ position: absolute; inset: 0; transform-origin: 0% 55%; transform-style: preserve-3d; }}
    #s1-door-svg {{ backface-visibility: hidden; }}
    #s1-door-back {{ position: absolute; inset: 0; background: #E9AC0C; transform: rotateY(180deg); backface-visibility: hidden;
      -webkit-mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; }}
    #s1-door svg {{ position: absolute; inset: 0; overflow: visible; }}
    #s1-title {{ position: absolute; left: 120px; top: 1090px; width: 860px; margin: 0; font-family: "Faro Display Lucky", sans-serif;
      font-weight: 400; font-size: 70px; line-height: 1; letter-spacing: -0.01em; color: {BLACK}; }}
  </style>
  <div id="root" data-composition-id="s1" data-width="1080" data-height="1920">
    <div id="s1-tile">
      <div id="s1-bg"></div>
      <svg class="layer" viewBox="0 0 1080 1920">{defs(sid)}
        <g id="s1-snow">{snow(12, 20, SNOW_W, accept, edge=SNOW_EDGE)}</g>
        <g filter="url(#{sid}-inset)">{pot_at(DX, DY, DW, "#fff")}</g>
        {pot_at(DX, DY, DW, "none", f'stroke="{GOLD}" stroke-width="0.8"')}
      </svg>
      <div id="s1-hinge"><div id="s1-door"><div id="s1-door-back"></div>{door_svg}</div></div>
      <svg class="layer" viewBox="0 0 1080 1920">
        {snowcap(DX, DY, DW, sid)}
        {lights(sid, BLACK, [SEC[4], SEC[5], GOLD, SEC[0], SEC[1], SEC[2]])}
        {ledge(1070, LEDGE_SHADE)}<g id="s1-snow-low">{snow(6, 7, SNOW_W, lambda x, y, z: y > 1300, edge=SNOW_EDGE)}</g>
      </svg>
      <h1 id="s1-title" data-var-text="title">Twixmas: open the Pot</h1>
    </div>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // one move at a time: the title holds, the Gold door swings open on the sofa, then we push through (the snow holds still)
      tl.fromTo("#s1-door", {{ rotationY: 0 }}, {{ rotationY: -112, duration: 0.4, ease: "power2.inOut" }}, 0.3);
      tl.fromTo("#s1-tile", {{ scale: 1 }}, {{ scale: 9, duration: 0.4, ease: "power3.in" }}, 0.8);
      window.__timelines["s1"] = tl;
    }})();
  </script>
</template>
"""


# ---------------------------------------------------------------- s2: the lines over the sofa (1.2 to 7.8 s)
# Two lines, one at a time, each a White strip with Black Faro Display Lucky at the top of the calm plate (as Door 07's
# checklist strips, without the boxes). Each lands only after the thumb's action has landed on the phone:
#   "Read every message. Twice."  lands 2.45 (before the swipe at 2.9), holds to 5.0   (2.55 s)
#   "Swap it for 60+ gift cards." lands 5.7 (after the gift-card screen is in, 5.6), holds to 7.8   (2.1 s)
LINES = ["Read every message. Twice.", "Swap it for 60+ gift cards."]
RX, RY, RH = 80, 318, 108
LAND = [1.25, 4.5]      # local (film 2.45, 5.7)
LEAVE = [3.8]           # local (film 5.0): line 1 goes before the thumb presses SPEND POT (5.15)


def s2():
    strips = "\n".join(f'    <div class="s2-row" id="s2-row-{i}" style="top:{RY}px"><div class="s2-text" data-var-text="line{i}">{t}</div></div>'
                       for i, t in enumerate(LINES, 1))
    return f"""<template id="s2-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    .s2-row {{ position: absolute; left: {RX}px; height: {RH}px; padding: 0 40px; border-radius: 30px; background: {WHITE};
      box-shadow: 0 8px 26px rgba(10, 10, 10, .24); display: flex; align-items: center; opacity: 0; }}
    .s2-text {{ white-space: nowrap; font-family: "Faro Display Lucky", sans-serif; font-weight: 400; font-size: 60px; line-height: 1;
      letter-spacing: -0.01em; color: {BLACK}; }}
  </style>
  <div id="root" data-composition-id="s2" data-width="1080" data-height="1920">
{strips}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // film = local + 1.2. The camera never moves; each line lands, holds, then goes before the next action
      tl.fromTo("#s2-row-1", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power2.out" }}, {LAND[0]});
      tl.to("#s2-row-1", {{ opacity: 0, duration: 0.15, ease: "power1.in" }}, {LEAVE[0]});
      tl.fromTo("#s2-row-2", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power2.out" }}, {LAND[1]});
      window.__timelines["s2"] = tl;
    }})();
  </script>
</template>
"""


# ---------------------------------------------------------------- s3: the open door, Chip in his blanket (7.8 to 10.0 s)
WX, WY, WW = 260, 392, 560                       # the open window (as Doors 05 and 07)
WH = WW * PH / PW
LEDGE_Y = 998
# On the White tile the open window reads as an opening only through its inner shadow, so the end card uses the approved
# tile's own (posts.html, filter "inset": dx 2, dy 2.4, blur 1.5 in a 33.88-wide Pot drawn 660 px wide), scaled to this
# 560 px window. The Black-tile Reels' smaller inset is kept for the sting.
DEEP = (33, 40, 25)


def s3():
    sid = "s3"
    tile_accept = lambda x, y, s: not (WX - 60 < x < WX + WW + 60 and y < WY + WH + 40) and 250 < y < LEDGE_Y - 70 \
        and not (300 < x < 780 and y < 360)
    # Chip 96 sits as on the approved Door 12 inside tile (visuals/tiles/12_inside-open_1080x1440.jpg): the render (2400 x
    # 1792, Chip centred) at 1.24x the window's width, centred, its top 0.12x the window's width below the window's top,
    # so his quiff sits ~17% of the window's width down and his feet just above its base
    chip_w = round(WW * 1.24)
    return f"""<template id="s3-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {WHITE}; }}
    #root svg.layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
    #s3-inside {{ position: absolute; left: {WX}px; top: {WY}px; width: {WW}px; height: {WH:.1f}px; background: {WHITE};
      -webkit-mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; }}
    #s3-chip {{ position: absolute; left: {(WW - chip_w) / 2:.0f}px; top: {WW * 0.12:.0f}px; width: {chip_w}px; }}
    #s3-chip img {{ display: block; width: 100%; height: auto; }}
    #s3-logo {{ position: absolute; left: 340px; top: 292px; width: 400px; }}
    #s3-hl {{ position: absolute; left: 120px; top: {LEDGE_Y + 22}px; width: 840px; margin: 0; font-family: "Faro Display Lucky", sans-serif; font-weight: 400;
      font-size: 72px; line-height: 1; letter-spacing: -0.01em; color: {BLACK}; }}
  </style>
  <div id="root" data-composition-id="s3" data-width="1080" data-height="1920">
    <svg class="layer" viewBox="0 0 1080 1920">{defs(sid)}
      <g id="s3-snow">{snow(32, 16, SNOW_W, tile_accept, edge=SNOW_EDGE)}</g>
    </svg>
    <div id="s3-inside">
      <div id="s3-chip">
        <img src="assets/chip/96-blanket-burrito.png" alt="Chip wrapped in a pink blanket, holding a hot chocolate">
      </div>
    </div>
    <svg class="layer" viewBox="0 0 1080 1920">
      <defs><filter id="{sid}-deep" x="-20%" y="-20%" width="140%" height="140%">
        <feOffset dx="{DEEP[0]}" dy="{DEEP[1]}" in="SourceAlpha" result="off"/><feGaussianBlur stdDeviation="{DEEP[2]}" in="off" result="blur"/>
        <feComposite operator="out" in="SourceAlpha" in2="blur" result="inv"/><feFlood flood-color="#0A0A0A" flood-opacity=".34"/>
        <feComposite operator="in" in2="inv"/></filter></defs>
      <g filter="url(#{sid}-deep)">{pot_at(WX, WY, WW, "#fff")}</g>
      {pot_at(WX, WY, WW, "none", f'stroke="{GOLD}" stroke-width="0.9"')}
      {snowcap(WX, WY, WW, sid)}
      {lights(sid, BLACK, [GOLD] + SEC, y0=80, ym=180)}
      {ledge(LEDGE_Y, LEDGE_SHADE)}<g id="s3-snow-low">{snow(38, 7, SNOW_W, lambda x, y, z: y > 1300, edge=SNOW_EDGE)}</g>
    </svg>
    <img id="s3-logo" src="assets/logo/collection-pot-logo-linear-black.svg" alt="Collection Pot">
    <h2 id="s3-hl" data-var-text="line">Just in time<br>for the sales.</h2>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // film = local + 7.8: a cut to the open Door 12 window, empty. Short-Reel end card order:
      // the line first (7.82, so it holds 2.2 s), then Chip pops up in his blanket (8.4), then the logo (9.0). Hold.
      tl.from("#s3-hl", {{ y: 30, opacity: 0, duration: 0.4, ease: "expo.out" }}, 0.02);
      tl.from("#s3-chip", {{ y: {WH:.0f}, duration: 0.45, ease: "back.out(1.2)" }}, 0.6);
      tl.from("#s3-logo", {{ y: -15, opacity: 0, duration: 0.4, ease: "expo.out" }}, 1.2);
      window.__timelines["s3"] = tl;
    }})();
  </script>
</template>
"""


files = {"s1-door.html": s1(), "s2-lines.html": s2(), "s3-end.html": s3()}
os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
for name, html in files.items():
    with open(os.path.join(OUT, "compositions", name), "w") as f:
        f.write(html)
print("wrote", ", ".join(files))
