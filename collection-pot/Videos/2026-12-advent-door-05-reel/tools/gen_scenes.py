#!/usr/bin/env python3
"""Writes the posed scenes for Door 05 ("Out of office, not out of the loop") into the HyperFrames project.
Adapted from Door 01's generator (../2026-12-advent-door-01-reel/tools/gen_scenes.py), so the door sting, lights,
snow, ledge and type match across the series. One-off generator: after this, the HTML files are the source.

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




# ---------------------------------------------------------------- s1: the Door 05 sting (0.0 to 1.2 s)
def s1():
    """The series sting (Bonus 1, Door 01) with the Door 05 cover's door and title. The tile is the cover lifted
    ~230 px so the title sits inside the Reels safe zone (288 to 1248 px down)."""
    sid = "s1"
    DX, DY, DW = 210, 360, 660
    DH = DW * PH / PW
    cx, cy = DX + DW / 2, DY + DH / 2
    accept = lambda x, y, s: not (150 < x < 930 and 296 < y < 1090) and y < 1030 and not (y < 300 and 60 < x < 1020 and y > 230)
    hole = f'url("assets/pot/pot.svg") {DX}px {DY}px / {DW}px {DH:.1f}px no-repeat'
    door_svg = f"""<svg id="s1-door-svg" viewBox="0 0 {DW} {DH:.1f}" width="{DW}" height="{DH:.1f}">
          {closed_door(sid, DW, "05")}
        </svg>"""
    return f"""<template id="s1-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #s1-tile {{ position: absolute; inset: 0; transform-origin: {cx:.0f}px {cy:.0f}px; }}
    #s1-bg {{ position: absolute; inset: 0; background: {BLACK};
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
        <g id="s1-snow">{snow(11, 20, WHITE, accept)}</g>
        <g filter="url(#{sid}-inset)">{pot_at(DX, DY, DW, "#fff")}</g>
        {pot_at(DX, DY, DW, "none", f'stroke="{GOLD}" stroke-width="0.8"')}
      </svg>
      <div id="s1-hinge"><div id="s1-door"><div id="s1-door-back"></div>{door_svg}</div></div>
      <svg class="layer" viewBox="0 0 1080 1920">
        {snowcap(DX, DY, DW, sid)}
        {lights(sid, WHITE, [SEC[4], SEC[5], GOLD, SEC[0], SEC[1], SEC[2]])}
        {ledge(1070)}<g id="s1-snow-low">{snow(5, 7, "#E3E8E8", lambda x, y, z: y > 1300, edge="rgba(10,10,10,.10)")}</g>
      </svg>
      <h1 id="s1-title" data-var-text="title">Out of office,<br>not out of the loop</h1>
    </div>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // one move at a time: the title holds, the Gold door swings open on the sofa plate, then we push through (the snow holds still)
      tl.fromTo("#s1-door", {{ rotationY: 0 }}, {{ rotationY: -112, duration: 0.4, ease: "power2.inOut" }}, 0.3);
      tl.fromTo("#s1-tile", {{ scale: 1 }}, {{ scale: 9, duration: 0.4, ease: "power3.in" }}, 0.8);
      window.__timelines["s1"] = tl;
    }})();
  </script>
</template>
"""


# ---------------------------------------------------------------- s2: one Pot, three places (1.2 to 7.2 s)
# Over the three plates: one big Pot holds still at the top of the frame. In each place the thumb taps ADD TO THIS POT
# (the plate), then a small Gold Pot pops out of the button and rises into the big Pot, which fills by a third.
# After the third tap it's full and glows. A location sticker names each place.
BX, BY, BW = 440, 318, 200                      # the big Pot
BH = BW * PH / PW
# ADD TO THIS POT on each plate's phone, in film px, at the moment its Pot pops (film 1.80, 3.80, 5.80): the button's
# centre in screen space (404 x 929 css, tools/pot-screen.html) mapped through that frame's tracked quad
# (higgsfield/comp/plate-N-quads.json).
BUTTONS = [(669, 954), (544, 1236), (543, 1325)]
SW = 84                                         # a small Pot
SH = SW * PH / PW
PLACES = ["Parents’ sofa", "Last train home", "Working from home"]
SCENE = 2.0                                     # each place holds 2.0 s (film 1.2, 3.2, 5.2)


def s2():
    k = BW / PW
    smalls = "".join(
        f'<div class="s2-small" id="s2-small-{i}" style="left:{bx - SW / 2:.0f}px;top:{by - SH / 2:.0f}px">'
        f'<svg viewBox="0 0 {PW:.0f} {PH:.0f}">{pot_at(0, 0, PW, GOLD)}</svg></div>'
        for i, (bx, by) in enumerate(BUTTONS, 1))
    tags = "".join(f'<div class="s2-tag-row"><div class="s2-tag" id="s2-tag-{i}" data-var-text="place{i}">{p}</div></div>'
                   for i, p in enumerate(PLACES, 1))
    tl = []
    for i in (1, 2, 3):
        t0 = (i - 1) * SCENE
        tl.append(f'      // place {i} (film {1.2 + t0:.1f}): the sticker lands, the thumb taps at film {1.75 + t0:.2f}, then the Pot rises')
        if i > 1:
            tl.append(f'      tl.set("#s2-tag-{i - 1}", {{ opacity: 0 }}, {t0:.2f});')
        tl.append(f'      tl.fromTo("#s2-tag-{i}", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, {t0 + (0.3 if i == 1 else 0.08):.2f});')
        tl.append(f'      tl.fromTo("#s2-small-{i}", {{ scale: 0 }}, {{ scale: 1, duration: 0.15, ease: "back.out(2)" }}, {t0 + 0.6:.2f});')
        bx, by = BUTTONS[i - 1]
        tl.append(f'      tl.to("#s2-small-{i}", {{ x: {BX + BW / 2 - bx:.0f}, y: {BY + BH * 0.42 - by:.0f}, scale: 0.7, duration: 0.5, ease: "power2.inOut" }}, {t0 + 0.75:.2f});')
        tl.append(f'      tl.set("#s2-small-{i}", {{ opacity: 0 }}, {t0 + 1.25:.2f});')
        tl.append(f'      tl.to("#s2-fill", {{ yPercent: {100 - 100 * i / 3:.3f}, duration: 0.25, ease: "power2.out" }}, {t0 + 1.25:.2f});')
    tl.append('      // full: the Pot glows and holds until the cut to the end card')
    tl.append(f'      tl.fromTo("#s2-glow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power1.out" }}, {2 * SCENE + 1.5:.2f});')
    timeline = "\n".join(tl)
    return f"""<template id="s2-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #s2-pot {{ position: absolute; left: {BX}px; top: {BY}px; width: {BW}px; height: {BH:.1f}px; }}
    #s2-pot > * {{ position: absolute; inset: 0; }}
    #s2-glow {{ inset: -60px !important; opacity: 0; }}
    #s2-glass {{ background: rgba(47, 47, 50, .5);
      -webkit-mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; }}
    #s2-fill-clip {{ overflow: hidden; -webkit-mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; }}
    #s2-fill {{ position: absolute; inset: 0; background: {GOLD}; }}
    #s2-pot svg {{ overflow: visible; }}
    .s2-small {{ position: absolute; width: {SW}px; height: {SH:.1f}px;
      filter: drop-shadow(0 6px 10px rgba(10, 10, 10, .35)); }}
    .s2-small svg {{ display: block; width: 100%; height: 100%; }}
    .s2-tag-row {{ position: absolute; left: 0; right: 0; top: {BY + BH + 30:.0f}px; display: flex; justify-content: center; }}
    .s2-tag {{ opacity: 0; white-space: nowrap;
      padding: 15px 28px 14px; border-radius: 40px; background: {WHITE}; color: {BLACK};
      font-family: "Inter", sans-serif; font-weight: 600; font-size: 30px; line-height: 1; letter-spacing: 0.025em; text-transform: uppercase;
      box-shadow: 0 6px 20px rgba(10, 10, 10, .25); }}
  </style>
  <div id="root" data-composition-id="s2" data-width="1080" data-height="1920">
    <div id="s2-pot" data-layout-allow-overflow>
      <svg id="s2-glow" viewBox="-15 -15 {PW + 30:.0f} {PH + 30:.0f}">
        <defs><filter id="s2-bloom" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter></defs>
        <path d="{POT}" fill="{GOLD}" filter="url(#s2-bloom)"/>
      </svg>
      <div id="s2-glass"></div>
      <div id="s2-fill-clip"><div id="s2-fill"></div></div>
      <svg viewBox="0 0 {PW:.0f} {PH:.0f}"><path d="{POT}" fill="none" stroke="{WHITE}" stroke-width="{5 / k:.2f}"/></svg>
    </div>
    {smalls}
    {tags}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // film = local + 1.2. One thing moves at a time: the empty Pot lands after the push through the door settles
      tl.set("#s2-fill", {{ yPercent: 100 }}, 0);
      tl.fromTo("#s2-pot", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)" }}, 0.05);
{timeline}
      window.__timelines["s2"] = tl;
    }})();
  </script>
</template>
"""


# ---------------------------------------------------------------- s3: the open door, Chip sharing a Pot (7.2 to 10.0 s)
WX, WY, WW = 260, 392, 560                       # the open window
WH = WW * PH / PW
LEDGE_Y = 998


def s3():
    sid = "s3"
    tile_accept = lambda x, y, s: not (WX - 60 < x < WX + WW + 60 and y < WY + WH + 40) and 250 < y < LEDGE_Y - 70 \
        and not (300 < x < 780 and y < 360)
    chip_w = 480
    return f"""<template id="s3-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {BLACK}; }}
    #root svg.layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
    #s3-inside {{ position: absolute; left: {WX}px; top: {WY}px; width: {WW}px; height: {WH:.1f}px; background: {WHITE};
      -webkit-mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; }}
    #s3-chip {{ position: absolute; left: 3px; bottom: 5px; width: {chip_w}px; height: {chip_w}px; }}
    #s3-chip img {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    #s3-chip img + img {{ inset: auto; }}   /* the Santa-hat layer from render 108 (as on Door 01), sized to Chip 23's head */
    #s3-logo {{ position: absolute; left: 340px; top: 292px; width: 400px; }}
    #s3-hl {{ position: absolute; left: 120px; top: {LEDGE_Y + 22}px; width: 840px; margin: 0; font-family: "Faro Display Lucky", sans-serif; font-weight: 400;
      font-size: 72px; line-height: 1; letter-spacing: -0.01em; color: {BLACK}; }}
  </style>
  <div id="root" data-composition-id="s3" data-width="1080" data-height="1920">
    <svg class="layer" viewBox="0 0 1080 1920">{defs(sid)}
      <g id="s3-snow">{snow(31, 16, WHITE, tile_accept)}</g>
    </svg>
    <div id="s3-inside">
      <div id="s3-chip">
        <img src="assets/chip/23-share-a-pot.png" alt="Chip in a Santa hat, sharing a Pot on his phone">
        <img src="assets/chip/santa-hat-from-108.png" alt="" style="left:29.687%;top:-1.64%;width:40.527%;height:24.59%">
      </div>
    </div>
    <svg class="layer" viewBox="0 0 1080 1920">
      <g filter="url(#{sid}-inset)">{pot_at(WX, WY, WW, "#fff")}</g>
      {pot_at(WX, WY, WW, "none", f'stroke="{GOLD}" stroke-width="0.9"')}
      {snowcap(WX, WY, WW, sid)}
      {lights(sid, WHITE, [GOLD] + SEC, y0=80, ym=180)}
      {ledge(LEDGE_Y)}<g id="s3-snow-low">{snow(37, 7, "#E3E8E8", lambda x, y, z: y > 1300, edge="rgba(10,10,10,.10)")}</g>
    </svg>
    <img id="s3-logo" src="assets/logo/collection-pot-logo-linear-white.svg" alt="Collection Pot">
    <h2 id="s3-hl" data-var-text="line2">No limit on who<br>can chip in.<br>Or where from.</h2>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // film = local + 7.2: a cut on the beat to the open Door 05 window, empty. Short-Reel end card order:
      // the line first (7.28, with the VO's "Or the gift.", so it holds 2.7 s), then Chip pops up sharing a Pot (7.8),
      // then the logo (8.4). Hold.
      tl.from("#s3-hl", {{ y: 30, opacity: 0, duration: 0.4, ease: "expo.out" }}, 0.08);
      tl.from("#s3-chip", {{ y: {WH:.0f}, duration: 0.45, ease: "back.out(1.2)" }}, 0.6);
      tl.from("#s3-logo", {{ y: -15, opacity: 0, duration: 0.4, ease: "expo.out" }}, 1.2);
      window.__timelines["s3"] = tl;
    }})();
  </script>
</template>
"""


files = {"s1-door.html": s1(), "s2-pot.html": s2(), "s3-end.html": s3()}
os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
for name, html in files.items():
    with open(os.path.join(OUT, "compositions", name), "w") as f:
        f.write(html)
print("wrote", ", ".join(files))
