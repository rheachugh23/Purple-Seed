#!/usr/bin/env python3
"""Writes the posed storyboard scenes for Bonus 1 (The class chat) into the HyperFrames project.
One-off generator: after this, the HTML files are the source and are edited by hand."""
import math, os, sys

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


def snow(seed, n, fill, accept, edge="none", ids=None):
    r = rng(seed); out = []; k = 0; tries = 0
    while k < n and tries < 4000:
        tries += 1
        x, y, size = r() * 1050 + 15, 160 + r() * 1500, 18 + r() * 33
        if not accept(x, y, size):
            continue
        op = 0.6 + r() * 0.4; rot = r() * 40 - 20
        out.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})">{pot_at(-size/2, -size*0.52, size, fill, f"fill-opacity=\"{op:.2f}\" stroke=\"{edge}\" stroke-width=\"3\"")}</g>')
        k += 1
    return "".join(out)


def snowcap(fx, fy, fw):
    L, R, T = fx + fw * 0.27, fx + fw * 0.73, fy + 2
    w = R - L
    return (f'<path d="M{L-9:.1f} {T+4.5:.1f} C{L-12:.1f} {T-18:.1f} {L+18:.1f} {T-30:.1f} {L+w*.18:.1f} {T-24:.1f} '
            f'C{L+w*.28:.1f} {T-45:.1f} {L+w*.46:.1f} {T-42:.1f} {L+w*.55:.1f} {T-27:.1f} '
            f'C{L+w*.66:.1f} {T-42:.1f} {L+w*.86:.1f} {T-39:.1f} {L+w*.9:.1f} {T-21:.1f} '
            f'C{R+12:.1f} {T-24:.1f} {R+27:.1f} {T-9:.1f} {R+21:.1f} {T+4.5:.1f} '
            f'C{R+9:.1f} {T+12:.1f} {L:.1f} {T+12:.1f} {L-9:.1f} {T+4.5:.1f}Z" fill="{WHITE}" filter="url(#SID-soft)"/>')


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


# ---------------------------------------------------------------- s1: the BONUS door sting (0.0 to 1.0 s)
def s1():
    sid = "s1"
    DX, DY, DW = 210, 400, 660
    DH = DW * PH / PW
    k = DW / PW
    cx, cy = DX + DW / 2, DY + DH / 2
    accept = lambda x, y, s: not (150 < x < 930 and 330 < y < 1140) and not (x < 260 and 270 < y < 470) and y < 1080
    hole = f'url("assets/pot/pot.svg") {DX}px {DY}px / {DW}px {DH:.1f}px no-repeat'
    bow_k = DW / 33.88
    door_svg = f"""<svg id="s1-door-svg" viewBox="0 0 {DW} {DH:.1f}" width="{DW}" height="{DH:.1f}">
          <g filter="url(#{sid}-raised)">{pot_at(0, 0, DW, GOLD)}</g>
          {pot_at(0, 0, DW, "none", 'stroke="#0A0A0A" stroke-opacity=".3" stroke-width="0.3"')}
          <g transform="translate({DW/2:.1f} {DH/2:.1f}) scale(.93) translate({-DW/2:.1f} {-DH/2:.1f})">{pot_at(0, 0, DW, "none", 'stroke="rgba(10,10,10,.28)" stroke-width="0.24" stroke-dasharray=".6 .6"')}</g>
          {BOW.format(c=BLACK, x=DW/2 - 16.9*bow_k, y=-1.5*bow_k, k=bow_k)}
          <text data-layout-ignore x="{DW/2}" y="{DH*0.45:.0f}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="40" letter-spacing="7" fill="{BLACK}">BONUS</text>
          {pot_at(DW/2 - 70, DH*0.52, 140, BLACK)}
          <circle cx="{DW*0.874:.0f}" cy="{DH*0.585:.0f}" r="17" fill="{BLACK}"/>
        </svg>"""
    html = f"""<template id="s1-template">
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
    .s1-tag {{ position: absolute; left: 120px; top: 300px; color: {GOLD}; font: 600 30px/1 "Inter", sans-serif; letter-spacing: .16em; }}
    .s1-tag svg {{ display: block; width: 92px; height: 96px; margin-top: 12px; }}
    #s1-title {{ position: absolute; left: 120px; top: 1124px; width: 840px; margin: 0; font-family: "Faro Display Lucky", sans-serif;
      font-weight: 400; font-size: 100px; line-height: 1; letter-spacing: -0.01em; color: {BLACK}; }}
  </style>
  <div id="root" data-composition-id="s1" data-width="1080" data-height="1920">
    <div id="s1-tile">
      <div id="s1-bg"></div>
      <svg class="layer" viewBox="0 0 1080 1920">{defs(sid)}
        <g id="s1-snow">{snow(11, 18, WHITE, accept)}</g>
        <g filter="url(#{sid}-inset)">{pot_at(DX, DY, DW, "#fff")}</g>
        {pot_at(DX, DY, DW, "none", f'stroke="{GOLD}" stroke-width="0.8"')}
      </svg>
      <div id="s1-hinge"><div id="s1-door"><div id="s1-door-back"></div>{door_svg}</div></div>
      <svg class="layer" viewBox="0 0 1080 1920">
        {snowcap(DX, DY, DW).replace("SID", sid)}
        {lights(sid, WHITE, [GOLD] + SEC)}
        {ledge(1104)}<g id="s1-snow-low">{snow(5, 9, "#E3E8E8", lambda x, y, z: y > 1300, edge="rgba(10,10,10,.10)")}</g>
      </svg>
      <div class="s1-tag">BONUS<svg viewBox="0 0 50 52"><path d="{POT}" fill="{GOLD}"/></svg></div>
      <h1 id="s1-title" data-var-text="title">The class chat</h1>
    </div>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // the Gold door swings open on its left hinge
      tl.fromTo("#s1-door", {{ rotationY: 0 }}, {{ rotationY: -112, duration: 0.42, ease: "power2.inOut" }}, 0.22);
      // push through the open door into the plate
      tl.fromTo("#s1-tile", {{ scale: 1 }}, {{ scale: 9, duration: 0.36, ease: "power3.in" }}, 0.62);
      tl.fromTo("#s1-snow", {{ y: 0 }}, {{ y: 60, duration: 1, ease: "none" }}, 0);
      window.__timelines["s1"] = tl;
    }})();
  </script>
</template>
"""
    return html


# ---------------------------------------------------------------- plate sketch (0.3 to 7.6 s): stands in for Higgsfield plate 1
def plate_sketch():
    planks = "".join(f'<rect x="{x}" y="0" width="4" height="1920" fill="#7E5233" opacity=".55"/>' for x in (170, 395, 640, 905))
    grain = "".join(f'<path d="M{x} {y} q 40 30 0 120" fill="none" stroke="#86593A" stroke-width="3" opacity=".5"/>'
                    for x, y in ((90, 260), (300, 820), (520, 400), (760, 1180), (980, 600), (240, 1500), (840, 300)))
    bulbs = ""
    for i in range(9):
        y = 180 + i * 200
        x = 40 + 22 * math.sin(i * 1.3)
        bulbs += f'<circle cx="{x:.0f}" cy="{y}" r="34" fill="#FFD27A" opacity=".28"/><circle cx="{x:.0f}" cy="{y}" r="11" fill="#FFE9B0"/>'
    wire = "M40 100 " + " ".join(f"Q {70 if i%2==0 else 10} {180 + i*200 - 100} {40 + 22*math.sin(i*1.3):.0f} {180 + i*200}" for i in range(9))
    html = f"""<template id="plate-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #93623F; }}
    #plate-cam {{ position: absolute; inset: 0; transform-origin: 540px 1000px; }}
    #plate-cam svg {{ position: absolute; inset: 0; }}
    .plate-phone {{ position: absolute; left: 318px; top: 1110px; width: 444px; height: 900px; border-radius: 64px; background: #151517;
      box-shadow: 0 30px 60px rgba(0,0,0,.35); }}
    .plate-screen {{ position: absolute; left: 16px; top: 16px; right: 16px; bottom: 16px; border-radius: 50px; overflow: hidden;
      background: #F4F1EC; font-family: "Inter", sans-serif; color: {BLACK}; }}
    .ps-head {{ height: 118px; padding: 50px 22px 0; background: #fff; border-bottom: 1px solid #e6e1d9; display: flex; gap: 12px; align-items: center; }}
    .ps-av {{ width: 44px; height: 44px; border-radius: 50%; background: {SEC[4]}; font: 700 16px/44px "Inter"; text-align: center; }}
    .ps-name {{ font: 700 19px/1.1 "Inter"; }}
    .ps-name small {{ display: block; font: 400 14px/1.3 "Inter"; color: #8a857e; }}
    .ps-msg {{ margin: 16px 18px 0; padding: 12px 16px; border-radius: 20px; font: 400 17px/1.3 "Inter"; max-width: 300px; background: #fff; }}
    .ps-msg.me {{ margin-left: auto; background: {GOLD}; }}
    .sketch-tag {{ position: absolute; left: 24px; top: 34px; padding: 12px 22px; border-radius: 999px; background: rgba(47,47,50,.86); color: {WHITE};
      font: 600 24px/1 "Inter", sans-serif; letter-spacing: .04em; }}
  </style>
  <div id="root" data-composition-id="plate" data-width="1080" data-height="1920">
    <div id="plate-cam">
      <svg viewBox="0 0 1080 1920" width="1080" height="1920">
        <rect width="1080" height="1920" fill="#93623F"/>{planks}{grain}
        <path d="{wire}" fill="none" stroke="#3A2A1E" stroke-width="3"/>{bulbs}
        
        <circle cx="850" cy="1180" r="128" fill="#EFE9E0"/><circle cx="850" cy="1180" r="98" fill="#6B4026"/>
        <path d="M972 1140 a 52 52 0 1 1 0 80" fill="none" stroke="#EFE9E0" stroke-width="24"/>
        <path d="M820 1110 q -30 -40 0 -80 t 0 -80" fill="none" stroke="#FFFCF8" stroke-width="10" opacity=".45" stroke-linecap="round"/>
        <path d="M880 1120 q -30 -40 0 -80 t 0 -80" fill="none" stroke="#FFFCF8" stroke-width="10" opacity=".35" stroke-linecap="round"/>
        <path d="M1080 1560 L860 1640 L830 1780 L1080 1840Z" fill="#E7D9C2"/>
        <path d="M860 1640 C 800 1610 760 1560 790 1520 C 820 1490 880 1540 900 1590 C 905 1620 880 1650 860 1640Z" fill="#D7A07D"/>
        <path d="M790 1520 C 760 1490 770 1460 800 1470 L 830 1500" fill="none" stroke="#C48A66" stroke-width="22" stroke-linecap="round"/>
      </svg>
      <div class="plate-phone"><div class="plate-screen" data-layout-ignore>
        <div class="ps-head"><div class="ps-av">Y4</div><div class="ps-name">Year 4 Parents 🎄<small>31 members</small></div></div>
        <div class="ps-msg">Reminder: Christmas jumper day is Thursday!</div>
        <div class="ps-msg">Thanks for the heads up 🙏</div>
        <div class="ps-msg me">Quick q: who's collecting for Miss Patel's gift this year? 🙏</div>
      </div></div>
    </div>
    <div class="sketch-tag" data-layout-ignore>SKETCH · Higgsfield plate 1 · kitchen table from above, 7:30am</div>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#plate-cam", {{ scale: 1.22 }}, {{ scale: 1.0, duration: 1.1, ease: "power2.out" }}, 0);
      tl.to("#plate-cam", {{ scale: 1.06, duration: 6.2, ease: "sine.inOut" }}, 1.1);
      window.__timelines["plate"] = tl;
    }})();
  </script>
</template>
"""
    return html


# ---------------------------------------------------------------- chat overlays (s2 to s4)
CHAT_CSS = f"""
    .hl {{ position: absolute; left: 120px; top: 300px; width: 780px; margin: 0; font-family: "Faro Display Lucky", sans-serif; font-weight: 400;
      font-size: 112px; line-height: 1; letter-spacing: -0.01em; color: {WHITE}; text-shadow: 0 6px 28px rgba(0,0,0,.45); }}
    .grp {{ position: absolute; left: 120px; padding: 14px 26px 14px 14px; border-radius: 999px; background: rgba(255,252,248,.94); display: flex; gap: 14px; align-items: center;
      font: 600 30px/1 "Inter", sans-serif; color: {BLACK}; box-shadow: 0 10px 30px rgba(0,0,0,.25); }}
    .grp i {{ width: 56px; height: 56px; border-radius: 50%; background: {SEC[4]}; font: 700 28px/56px "Inter"; font-style: normal; text-align: center; }}
    .grp small {{ font: 400 28px/1 "Inter"; color: #6b665f; }}
    .b {{ position: absolute; padding: 26px 32px; border-radius: 40px; font: 400 42px/1.22 "Inter", sans-serif; letter-spacing: -0.015em; color: {BLACK};
      background: {WHITE}; box-shadow: 0 14px 40px rgba(0,0,0,.28); }}
    .b.me {{ background: #007AFF; color: #FFFFFF; border-bottom-right-radius: 12px; }}
    .b.them {{ background: #E9E9EB; color: #000000; border-bottom-left-radius: 12px; }}
    .b .meta {{ display: block; margin-top: 8px; text-align: right; font: 500 28px/1 "Inter"; color: rgba(47,47,50,.62); }}
    .who {{ position: absolute; display: flex; gap: 16px; align-items: flex-end; }}
    .who .av {{ flex: none; width: 76px; height: 76px; border-radius: 50%; font: 700 28px/76px "Inter", sans-serif; text-align: center; color: {BLACK};
      box-shadow: 0 8px 20px rgba(0,0,0,.25); }}
    .who .b {{ position: relative; }}
    .seen {{ position: absolute; font: 600 30px/1 "Inter", sans-serif; color: {WHITE}; text-shadow: 0 3px 14px rgba(0,0,0,.55); }}
    .dots {{ display: inline-flex; gap: 12px; padding: 6px 4px; }}
    .dots span {{ width: 18px; height: 18px; border-radius: 50%; background: #8E8E93; }}
"""


def scene(sid, body, script, extra_css=""):
    return f"""<template id="{sid}-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
{CHAT_CSS}{extra_css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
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


def s2():
    body = f"""    <h2 class="hl" id="s2-hl" data-var-text="silence">Cue tumbleweed.</h2>
    <div class="grp" id="s2-grp" style="top:470px"><i>Y4</i>Year 4 Parents 🎄 <small>· 31</small></div>
    <div class="b me" id="s2-ask" style="right:180px;top:580px;width:700px" data-var-text="ask">Quick q: who's collecting for Miss Patel's gift this year? 🙏</div>
    <div class="seen" id="s2-seen" style="right:186px;top:752px">Seen by 31</div>
    <div class="who" id="s2-typing" style="left:120px;top:806px"><div class="av" style="background:{SEC[1]}">SK</div>
      <div class="b them"><span class="dots"><span></span><span></span><span></span></span></div></div>"""
    script = """      // the ask (film 1.0 to 3.3)
      tl.from("#s2-grp", { y: 30, opacity: 0, duration: 0.4, ease: "expo.out" }, 0.05);
      tl.from("#s2-ask", { y: 260, scale: 0.42, opacity: 0, transformOrigin: "70% 100%", duration: 0.5, ease: "back.out(1.4)" }, 0.25);
      // the silence (film 3.3 to 5.3): typing... appears, vanishes, appears, vanishes; Seen by 31
      tl.to("#s2-grp", { opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }, 2.05);
      tl.from("#s2-hl", { y: 40, opacity: 0, duration: 0.45, ease: "expo.out" }, 2.35);
      tl.fromTo("#s2-typing", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.2 }, 1.6);
      tl.to("#s2-typing", { opacity: 0, duration: 0.15 }, 2.1);
      tl.to("#s2-typing", { opacity: 1, duration: 0.15 }, 2.45);
      tl.to("#s2-typing", { opacity: 0, duration: 0.15 }, 3.0);
      tl.from("#s2-seen", { opacity: 0, duration: 0.25 }, 2.9);"""
    return scene("s2", body, script)


def s4():
    replies = [("AB", SEC[0], "In! 💛", 840), ("RK", SEC[3], "Chipped in + signed ✍️", 930), ("JT", SEC[2], "Done 🙌", 1020)]
    rep = "".join(f"""
    <div class="who s4-rep" id="s4-rep-{i}" style="left:120px;top:{y}px"><div class="av" style="background:{c}">{ini}</div><div class="b them" style="padding:20px 28px;font-size:36px">{t}</div></div>"""
                  for i, (ini, c, t, y) in enumerate(replies))
    body = f"""    <h2 class="hl" id="s4-hl" data-var-text="fix">One Pot link.</h2>
    <div class="lk" id="s4-link"><div class="lk-img"></div><div class="lk-t">Miss Patel's end-of-term gift<small>app.collectionpot.com</small></div></div>{rep}"""
    css = f"""
    .lk {{ position: absolute; right: 180px; top: 430px; width: 600px; border-radius: 40px; border-bottom-right-radius: 12px; overflow: hidden;
      background: #E9E9EB; box-shadow: 0 14px 40px rgba(0,0,0,.28); }}
    .lk-img {{ height: 260px; background: url("assets/card/no1-teacher-card.png") 50% 20% / 112% auto no-repeat; }}
    .lk-t {{ padding: 22px 30px 26px; font: 600 36px/1.15 "Inter", sans-serif; letter-spacing: -0.02em; color: #000; }}
    .lk-t small {{ display: block; margin-top: 8px; font: 400 28px/1 "Inter"; color: #6C6C70; letter-spacing: 0; }}"""
    script = """      tl.from("#s4-hl", { y: 40, opacity: 0, duration: 0.45, ease: "expo.out" }, 0.05);
      // the link lands with the tap on the phone (film 5.6); replies at film 5.9, 6.1, 6.3, as on the phone
      tl.from("#s4-link", { y: 300, scale: 0.4, opacity: 0, transformOrigin: "70% 100%", duration: 0.45, ease: "back.out(1.4)" }, 0.3);
      tl.from(".s4-rep", { x: -60, opacity: 0, duration: 0.3, ease: "expo.out", stagger: 0.2 }, 0.6);"""
    return scene("s4", body, script, css)


# ---------------------------------------------------------------- s5: the end tile (7.6 to 10.0 s)
def s5():
    sid = "s5"
    DX, DY, DW = 260, 410, 560
    DH = DW * PH / PW
    accept = lambda x, y, s: not (200 < x < 880 and 350 < y < 1040) and not (230 < x < 850 and 150 < y < 400) and y < 1010
    html = f"""<template id="s5-template">
  <style>
{FONTS}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {BLACK}; }}
    #root svg.layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
    #s5-inside {{ position: absolute; left: {DX}px; top: {DY}px; width: {DW}px; height: {DH:.1f}px; background: {WHITE};
      -webkit-mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; mask: url("assets/pot/pot.svg") center / 100% 100% no-repeat; }}
    #s5-chip {{ position: absolute; left: 50%; bottom: 6px; width: 560px; margin-left: -280px; }}
    #s5-logo {{ position: absolute; left: 320px; top: 300px; width: 440px; }}
    #s5-hl {{ position: absolute; left: 120px; top: 1050px; width: 840px; margin: 0; font-family: "Faro Display Lucky", sans-serif; font-weight: 400;
      font-size: 84px; line-height: 1; letter-spacing: -0.01em; color: {BLACK}; }}
  </style>
  <div id="root" data-composition-id="s5" data-width="1080" data-height="1920">
    <svg class="layer" viewBox="0 0 1080 1920">{defs(sid)}<g id="s5-snow">{snow(23, 16, WHITE, accept)}</g></svg>
    <div id="s5-inside"><img id="s5-chip" src="assets/chip/106-teacher-pot-phone.png" alt="Chip with the Teacher Pot on a phone"></div>
    <svg class="layer" viewBox="0 0 1080 1920">
      <g filter="url(#{sid}-inset)">{pot_at(DX, DY, DW, "#fff")}</g>
      {pot_at(DX, DY, DW, "none", f'stroke="{GOLD}" stroke-width="0.9"')}
      {snowcap(DX, DY, DW).replace("SID", sid)}
      {lights(sid, WHITE, [GOLD] + SEC, y0=80, ym=180)}
      {ledge(1026)}<g id="s5-snow-low">{snow(31, 9, "#E3E8E8", lambda x, y, z: y > 1290, edge="rgba(10,10,10,.10)")}</g>
    </svg>
    <img id="s5-logo" src="assets/logo/collection-pot-logo-linear-white.svg" alt="Collection Pot">
    <h2 id="s5-hl" data-var-text="end">Everyone chips in.<br>No bank details.</h2>
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.from("#s5-chip", {{ y: 120, scale: 0.85, transformOrigin: "50% 100%", duration: 0.4, ease: "back.out(1.6)" }}, 0.15);
      tl.to("#s5-chip", {{ rotation: 1.5, transformOrigin: "50% 100%", duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.6);
      tl.from("#s5-logo", {{ y: -20, opacity: 0, duration: 0.4, ease: "expo.out" }}, 0.35);
      tl.from("#s5-hl", {{ y: 40, opacity: 0, duration: 0.4, ease: "expo.out" }}, 0.08);
      tl.fromTo("#s5-snow", {{ y: 0 }}, {{ y: 40, duration: 2.4, ease: "none" }}, 0);
      window.__timelines["s5"] = tl;
    }})();
  </script>
</template>
"""
    return html


files = {"s1-door.html": s1(), "s2-chat.html": s2(),
         "s4-link.html": s4(), "s5-end.html": s5()}
os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
for name, html in files.items():
    with open(os.path.join(OUT, "compositions", name), "w") as f:
        f.write(html)
print("wrote", ", ".join(files))
