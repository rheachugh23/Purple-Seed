#!/usr/bin/env python3
"""Writes compositions/phone-chat.html: the made-up "Year 4 Parents" group chat that plays on the phone,
plus a render-only root, screen.html, to render it on its own. screen.html must not stay in the project
(two root compositions confuse the runtime), so render it and delete it:

    cd project && python3 ../tools/gen_phone.py . 600 1372
    node <skills>/hyperframes/scripts/plugin-cli.mjs render -c screen.html -f 30 --quality delivery -o ../higgsfield/work/phone-screen.mp4
    rm screen.html
    cd .. && python3 <skills>/brand-reel/scripts/phone_screen_comp.py --plate higgsfield/work/plate-2-edit.mp4 \
        --screen-video higgsfield/work/phone-screen.mp4 --track --seed 507,1000 --probe-time 3.5 \
        --tint 0.96,0.93,0.87 --out project/assets/plates/plate-2-comp.mp4

Times are EDIT time: the plate edit starts at film 0.3 s, so edit time = film time - 0.3 s.
v1.3 (plate 2, thumbs on the phone): the question is typed into the field 0.92-1.5, the thumb taps the send arrow at 1.8
(its contact in the plate edit) and the bubble lands 1.85; typing 2.5-3.0, seen 3.3; the Pot link sits in the field from
the cut (4.8), the thumb taps send at 5.21 and the link lands 5.26; replies 6.0 / 6.16 / 6.32. The screen is 600 x 1372
(the plate's screen is 0.437 wide to tall). The keyboard is a little taller than a real one, so the send arrow sits where
the thumb lands in the plate (about half-way down the right edge). Sent = iMessage blue, received = iMessage grey. A keyboard is up throughout, as when typing.
Layout is computed here (fixed line counts) so the scroll is pure transforms."""
import sys, os

OUT = sys.argv[1]
W = int(sys.argv[2]) if len(sys.argv) > 2 else 600
H = int(sys.argv[3]) if len(sys.argv) > 3 else 1280
BLUE, GREY, INK, SUB = "#007AFF", "#E9E9EB", "#000000", "#8E8E93"
TINT = {"LM": "#CFB0F0", "AB": "#F0ABD1", "SK": "#78DEC2", "RK": "#A3DEF5", "JT": "#FC9E59"}
NAME = {"LM": "Lucy M.", "AB": "Amira B.", "SK": "Sam K.", "RK": "Raj K.", "JT": "Jo T."}

FS, LH, PADV, PADH = 25, 31, 13, 20           # bubble type
STATUS_H, HEAD_H, INPUT_H, KB_H = 100, 150, 74, 630
BOTTOM = H - KB_H - INPUT_H - 14               # where the newest item's bottom sits (one-line field)

ASK = ["Quick q: who's collecting for Miss", "Patel's gift this year? 🙏"]   # as typed in the field (two lines)
TYPE_AT, TYPE_END = 0.92, 1.5                  # thumbs type
SEND_1 = 1.8                                   # thumb taps send: the bubble lands at SEND_1 + 0.05
LINK_AT, SEND_2 = 4.8, 5.21                    # the Pot link is in the field from the cut; send tapped
FIELD_GROW = {"ask2": 28, "link": 96}          # how much taller the field is with two lines / the link preview
BW = int(W * 0.68)                             # max bubble width

# (kind, who, text-with-<br>, lines, appears_at, leaves_at)
ITEMS = [
    # older history fills the screen like a real chat
    ("stamp", None, "Yesterday 20:41", 1, None, None),
    ("in", "SK", "Does anyone have the PE<br>kit list? 🙈", 2, None, None),
    ("in", "JT", "It's on the school app<br>under letters 👍", 2, None, None),
    ("in", "SK", "Lifesaver, thank you!", 1, None, None),
    ("in", "RK", "Who's on cake duty for<br>the fair? 🍰", 2, None, None),
    ("in", "LM", "Me! Lemon drizzle x2 🍋", 1, None, None),
    ("stamp", None, "Today 07:29", 1, None, None),
    ("in", "LM", "Reminder: Christmas jumper<br>day is Thursday! 🎄", 2, None, None),
    ("in", "AB", "Thanks for the heads up 🙏", 1, None, None),
    ("out", None, "Quick q: who's collecting<br>for Miss Patel's gift<br>this year? 🙏", 3, SEND_1 + 0.05, None),
    ("seen", None, "Seen by 31", 1, 3.3, None),
    ("link", None, "", 0, SEND_2 + 0.05, None),
    ("in", "AB", "In! 💛", 1, 6.0, None),
    ("in", "RK", "Chipped in + signed ✍️", 1, 6.16, None),
    ("in", "JT", "Done 🙌", 1, 6.32, None),
]
TYPING = [(2.5, 3.0)]                          # "SK is typing" once, then gone

y = 0; prev_who = None; rows = []; tops = []
for kind, who, text, lines, t_in, _ in ITEMS:
    if kind == "stamp":
        y += 14 if y else 0
        h = 26; html = f'<div class="stamp" style="top:{y}px">{text}</div>'; gap = 14
    elif kind == "seen":
        y -= 4; h = 24; html = f'<div class="seen" style="top:{y}px">{text}</div>'; gap = 12
    elif kind == "link":
        h = 330; html = f'''<div class="link" style="top:{y}px"><div class="link-img"></div>
        <div class="link-foot"><b>Miss Patel's end-of-term gift</b><span>app.collectionpot.com</span></div></div>'''; gap = 12
    elif kind == "out":
        h = lines * LH + 2 * PADV
        html = f'<div class="b out" style="top:{y}px">{text}</div>'; gap = 8
    else:
        name_h = 0; name = ""
        if who != prev_who:
            name_h = 24; name = f'<div class="nm" style="top:{y}px">{NAME[who]}</div>'
        h_b = lines * LH + 2 * PADV
        html = (f'{name}<div class="b in" style="top:{y + name_h}px">{text}</div>'
                f'<div class="av" style="top:{y + name_h + h_b - 44}px;background:{TINT[who]}">{who}</div>')
        h = name_h + h_b; gap = 8
    prev_who = who if kind == "in" else None
    rows.append((kind, html, t_in, y, h))
    y += h + gap

# typing bubble sits under the last item that is visible when it shows (the question / seen line)
TYP_H = 60

def content_bottom(t):
    """Bottom of the lowest visible item at plate time t (list coordinates)."""
    b = 0
    for kind, html, t_in, top, h in rows:
        if t_in is None or t >= t_in:
            b = max(b, top + h)
    return b

def typing_top(t):
    return content_bottom(t) + 26  # name label room above it

# the field grows when the question wraps to its second line, and when the link preview is in it
N1 = len(ASK[0]); NCH = N1 + len(ASK[1])
LINE2_AT = TYPE_AT + (TYPE_END - TYPE_AT) * N1 / NCH
def field_grow(t):
    if LINE2_AT <= t < SEND_1 + 0.05:
        return FIELD_GROW["ask2"]
    if LINK_AT <= t < SEND_2 + 0.05:
        return FIELD_GROW["link"]
    return 0

# scroll keyframes: list y so that the newest bottom sits at BOTTOM
events = sorted({0.0, LINE2_AT, LINK_AT} | {r[2] for r in rows if r[2] is not None} | {a for a, _ in TYPING} | {b for _, b in TYPING})
def target(t):
    extra = field_grow(t)
    for a, b in TYPING:
        if a <= t < b:
            extra = 26 + TYP_H + 8
    return BOTTOM - (content_bottom(t) + extra)

items_html = []
for i, (kind, html, t_in, top, h) in enumerate(rows):
    cls = f' id="pc-i{i}"' if t_in is not None else ""
    items_html.append(f'<div class="it"{cls}>{html}</div>')

ty0 = typing_top(1.5)
script = [f'      tl.set("#pc-list", {{ y: {target(0):.0f} }}, 0);']
for i, (kind, html, t_in, top, h) in enumerate(rows):
    if t_in is None:
        continue
    script.append(f'      tl.set("#pc-i{i}", {{ opacity: 0 }}, 0);')
    script.append(f'      tl.fromTo("#pc-i{i}", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power2.out" }}, {t_in});')
for e in events:
    if e == 0.0:
        continue
    if e in (LINE2_AT, LINK_AT):
        script.append(f'      tl.set("#pc-list", {{ y: {target(e):.0f} }}, {e:.3f});')
    else:
        script.append(f'      tl.to("#pc-list", {{ y: {target(e):.0f}, duration: 0.24, ease: "power2.out" }}, {e:.3f});')
script.append('      tl.set("#pc-typing", { opacity: 0 }, 0);')
for a, b in TYPING:
    script.append(f'      tl.to("#pc-typing", {{ opacity: 1, duration: 0.12 }}, {a});')
    script.append(f'      tl.to("#pc-typing", {{ opacity: 0, duration: 0.12 }}, {b});')
# the field: placeholder, the typed question (one span per character), the link preview, the send arrow
script.append('      tl.set(".pc-ch, #pc-flink, #pc-send", { opacity: 0 }, 0);')
for i in range(NCH):
    script.append(f'      tl.set("#pc-c{i}", {{ opacity: 1 }}, {TYPE_AT + (TYPE_END - TYPE_AT) * i / NCH:.3f});')
script.append(f'      tl.set("#pc-ph", {{ opacity: 0 }}, {TYPE_AT:.3f});')
script.append(f'      tl.set("#pc-send", {{ opacity: 1 }}, {TYPE_AT:.3f});')
script.append(f'      tl.set(".pc-input", {{ height: {INPUT_H + FIELD_GROW["ask2"]} }}, {LINE2_AT:.3f});')
for t_tap, after in ((SEND_1, "ask"), (SEND_2, "link")):
    script.append(f'      tl.to("#pc-send", {{ scale: 0.82, backgroundColor: "#0060D0", duration: 0.05 }}, {t_tap:.3f});')
    script.append(f'      tl.to("#pc-send", {{ scale: 1, backgroundColor: "{BLUE}", duration: 0.08 }}, {t_tap + 0.05:.3f});')
    script.append(f'      tl.set("#pc-send", {{ opacity: 0 }}, {t_tap + 0.05:.3f});')
    script.append(f'      tl.set(".pc-input", {{ height: {INPUT_H} }}, {t_tap + 0.05:.3f});')
    script.append(f'      tl.set("#pc-ph", {{ opacity: 1 }}, {t_tap + 0.05:.3f});')
    script.append(f'      tl.set("{".pc-ch" if after == "ask" else "#pc-flink"}", {{ opacity: 0 }}, {t_tap + 0.05:.3f});')
script.append(f'      tl.set("#pc-ph", {{ opacity: 0 }}, {LINK_AT:.3f});')
script.append(f'      tl.set("#pc-flink, #pc-send", {{ opacity: 1 }}, {LINK_AT:.3f});')
script.append(f'      tl.set(".pc-input", {{ height: {INPUT_H + FIELD_GROW["link"]} }}, {LINK_AT:.3f});')
script.append(f'      tl.fromTo(".pc-dot", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.25, ease: "sine.inOut", stagger: 0.08, yoyo: true, repeat: 1 }}, {TYPING[0][0]});')

KEYS = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
kb_html = ('<div class="pc-kb"><div class="sug"><span>I</span><span>Thanks</span><span>The</span></div>'
    + '<div class="row">' + "".join(f'<div class="k">{c}</div>' for c in KEYS[0]) + '</div>'
    + '<div class="row">' + "".join(f'<div class="k">{c}</div>' for c in KEYS[1]) + '</div>'
    + '<div class="row"><div class="k f w">⇧</div>' + "".join(f'<div class="k">{c}</div>' for c in KEYS[2]) + '<div class="k f w">⌫</div></div>'
    + '<div class="row"><div class="k f w">123</div><div class="k sp"></div><div class="k f rt">return</div></div>'
    + '<div class="zone"><span>🙂</span><svg viewBox="0 0 28 40"><rect x="8" y="2" width="12" height="22" rx="6" fill="#5F6066"/>'
    + '<path d="M3 18a11 11 0 0 0 22 0M14 29v8" fill="none" stroke="#5F6066" stroke-width="2.6" stroke-linecap="round"/></svg></div>'
    + '</div>')
chars = []
n = 0
for li, line in enumerate(ASK):
    chars.append('<div>' + "".join(f'<span class="pc-ch" id="pc-c{n + j}">{c}</span>' for j, c in enumerate(line)) + '</div>')
    n += len(line)
field_html = ('<div class="field"><span id="pc-ph">Message</span><div class="pc-typed">' + "".join(chars) + '</div>'
    + '<div id="pc-flink"><i></i><div><b>Miss Patel\'s end-of-term gift</b><span>app.collectionpot.com</span></div></div>'
    + '<div id="pc-send"><svg viewBox="0 0 22 22"><path d="M11 18V4M4.5 10.5 11 4l6.5 6.5" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>')

html = f"""<template id="phone-template">
  <style>
    @font-face {{ font-family: "Inter"; src: url("assets/fonts/Inter-VariableFont_opszwght.ttf") format("truetype"); font-weight: 100 900; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #FFFFFF; font-family: "Inter", sans-serif; color: {INK}; }}
    .pc-status {{ position: absolute; left: 0; right: 0; top: 0; height: {STATUS_H}px; padding: 50px 40px 0; background: #F6F6F6; z-index: 3; font: 600 22px/1 "Inter"; display: flex; justify-content: space-between; }}
    .pc-status i {{ display: inline-block; width: 40px; height: 18px; border: 2px solid {INK}; border-radius: 5px; position: relative; }}
    .pc-status i::after {{ content: ""; position: absolute; inset: 2px 8px 2px 2px; background: {INK}; border-radius: 2px; }}
    .pc-head {{ position: absolute; left: 0; right: 0; top: {STATUS_H}px; height: {HEAD_H}px; background: rgba(246,246,246,.97); border-bottom: 1px solid #D8D8DC;
      text-align: center; z-index: 2; }}
    .pc-head .gav {{ width: 62px; height: 62px; margin: 8px auto 6px; border-radius: 50%; background: linear-gradient(#A5A9B4, #858994); color: #fff;
      font: 600 24px/62px "Inter"; }}
    .pc-head b {{ display: block; font: 600 21px/1.2 "Inter"; }}
    .pc-head span {{ display: block; font: 400 17px/1.3 "Inter"; color: {SUB}; }}
    .pc-input {{ position: absolute; left: 0; right: 0; bottom: {KB_H}px; height: {INPUT_H}px; background: #FFFFFF; z-index: 2; padding: 14px 22px 0; display: flex; gap: 14px; align-items: flex-start; }}
    .pc-input .plus {{ flex: none; width: 46px; height: 46px; border-radius: 50%; background: #EDEDF0; color: #7B7B80; font: 300 34px/44px "Inter"; text-align: center; }}
    .pc-input .field {{ position: relative; flex: 1; align-self: stretch; margin-bottom: 14px; border: 1.5px solid #D1D1D6; border-radius: 23px; padding: 0 58px 0 18px; font: 400 21px/28px "Inter"; color: {INK}; }}
    #pc-ph {{ position: absolute; left: 18px; top: 7px; color: #B0B0B5; }}
    .pc-typed {{ padding-top: 7px; white-space: nowrap; }}
    #pc-flink {{ position: absolute; left: 6px; right: 52px; top: 6px; height: 112px; border-radius: 18px; background: {GREY}; overflow: hidden; display: flex; }}
    #pc-flink i {{ flex: none; width: 112px; background: url("assets/card/no1-teacher-card.png") 50% 22% / 190% auto no-repeat; }}
    #pc-flink b {{ display: block; padding: 22px 14px 0; font: 600 19px/1.25 "Inter"; }}
    #pc-flink span {{ display: block; padding: 4px 14px; font: 400 16px/1.3 "Inter"; color: {SUB}; }}
    #pc-send {{ position: absolute; right: 5px; bottom: 5px; width: 36px; height: 36px; border-radius: 50%; background: {BLUE}; }}
    #pc-send svg {{ position: absolute; inset: 7px; width: 22px; height: 22px; }}
    .pc-kb {{ position: absolute; left: 0; right: 0; bottom: 0; height: {KB_H}px; background: #D1D4DA; z-index: 2; padding: 0 6px; }}
    .pc-kb .sug {{ display: flex; height: 70px; margin: 0 -6px 10px; font: 400 25px/70px "Inter"; color: {INK}; text-align: center; }}
    .pc-kb .sug span {{ flex: 1; }}
    .pc-kb .sug span + span {{ border-left: 1.5px solid #B4B7BE; margin: 16px 0; line-height: 38px; }}
    .pc-kb .row {{ display: flex; justify-content: center; gap: 10px; margin-bottom: 22px; }}
    .pc-kb .k {{ width: 49px; height: 90px; border-radius: 9px; background: #FFFFFF; box-shadow: 0 2px 0 #898A8D; font: 400 31px/90px "Inter"; text-align: center; color: {INK}; }}
    .pc-kb .zone {{ display: flex; justify-content: space-between; padding: 0 30px; font: 400 34px/60px "Inter"; color: #5F6066; }}
    .pc-kb .zone svg {{ width: 28px; height: 40px; margin-top: 10px; }}
    .pc-kb .k.f {{ background: #ABB0BA; font-size: 22px; }}
    .pc-kb .k.w {{ width: 74px; }}
    .pc-kb .k.sp {{ width: 330px; }}
    .pc-kb .k.rt {{ width: 120px; }}
    #pc-list {{ position: absolute; left: 0; right: 0; top: 0; }}
    .it > * {{ position: absolute; }}
    .stamp {{ left: 0; right: 0; text-align: center; font: 500 17px/26px "Inter"; color: {SUB}; }}
    .nm {{ left: {PADH + 62}px; font: 400 17px/24px "Inter"; color: {SUB}; }}
    .av {{ left: 16px; width: 44px; height: 44px; border-radius: 50%; font: 700 17px/44px "Inter"; text-align: center; color: #2F2F32; }}
    .b {{ max-width: {BW}px; padding: {PADV}px {PADH}px; border-radius: 26px; font: 400 {FS}px/{LH}px "Inter"; letter-spacing: -0.01em; white-space: nowrap; }}
    .b.out {{ right: 18px; background: {BLUE}; color: #fff; border-bottom-right-radius: 8px; }}
    .b.in {{ left: 70px; background: {GREY}; color: {INK}; border-bottom-left-radius: 8px; }}
    .seen {{ right: 24px; font: 500 17px/24px "Inter"; color: {SUB}; }}
    .link {{ right: 18px; width: {BW}px; height: 330px; border-radius: 26px; overflow: hidden; background: {GREY}; border-bottom-right-radius: 8px; }}
    .link-img {{ height: 236px; background: url("assets/card/no1-teacher-card.png") 50% 30% / 112% auto no-repeat; }}
    .link-foot {{ padding: 14px 20px; }}
    .link-foot b {{ display: block; font: 600 21px/1.25 "Inter"; }}
    .link-foot span {{ display: block; font: 400 18px/1.4 "Inter"; color: {SUB}; }}
    #pc-typing {{ position: absolute; left: 0; right: 0; top: {BOTTOM - TYP_H - 26}px; }}
    #pc-typing .nm {{ top: 0; }}
    #pc-typing .av {{ top: {26 + TYP_H - 44}px; background: {TINT["SK"]}; }}
    #pc-typing .bub {{ position: absolute; left: 70px; top: 26px; width: 96px; height: {TYP_H}px; border-radius: 30px; background: {GREY};
      display: flex; gap: 9px; align-items: center; justify-content: center; }}
    .pc-dot {{ width: 15px; height: 15px; border-radius: 50%; background: {SUB}; }}
  </style>
  <div id="root" data-composition-id="phone" data-width="{W}" data-height="{H}" data-layout-ignore>
    <div id="pc-list">
      {"".join(items_html)}
    </div>
    <div id="pc-typing"><div class="nm">{NAME["SK"]}</div><div class="bub"><span class="pc-dot"></span><span class="pc-dot"></span><span class="pc-dot"></span></div><div class="av">SK</div></div>
    <div class="pc-status"><span>7:31</span><i></i></div>
    <div class="pc-head"><div class="gav">Y4</div><b>Year 4 Parents 🎄</b><span>31 people</span></div>
    <div class="pc-input"><div class="plus">+</div>{field_html}</div>
    {kb_html}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(script)}
      window.__timelines["phone"] = tl;
    }})();
  </script>
</template>
"""
os.makedirs(os.path.join(OUT, "compositions"), exist_ok=True)
open(os.path.join(OUT, "compositions", "phone-chat.html"), "w").write(html)

screen = f"""<!doctype html>
<html lang="en-GB">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Phone screen · The class chat</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #fff; }} #root {{ position: relative; width: 100%; height: 100%; }}</style>
  </head>
  <body>
    <!-- Render-only root: the phone screen on its own, in plate time, for compositing onto the green phone.
         node plugin-cli.mjs render -c screen.html -f 30 -o ../higgsfield/work/phone-screen.mp4 -->
    <div id="root" data-composition-id="screen" data-start="0" data-duration="7.5" data-width="{W}" data-height="{H}">
      <div id="phone" data-composition-id="phone" data-composition-src="compositions/phone-chat.html" data-start="0" data-duration="7.5" data-track-index="1" data-width="{W}" data-height="{H}"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["screen"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(os.path.join(OUT, "screen.html"), "w").write(screen)
print("phone-chat", W, H, "list height", y, "targets", [(e, round(target(e))) for e in events])
