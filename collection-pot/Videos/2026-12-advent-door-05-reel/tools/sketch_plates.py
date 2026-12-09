#!/usr/bin/env python3
"""Storyboard stand-ins for Higgsfield plates 1-3 (not generated yet): flat-colour sketches of the planned shots.
Each is a first-person view of hands holding a phone, the team's Pot page on its screen (tools/pot-screen.html,
rendered by tools/render_screens.mjs) and the thumb over ADD TO THIS POT. The top third stays calm for the Pot graphic.

  1. parents' sofa, evening: a mug of tea in the left hand, the tree lights behind (cream knit)
  2. the last train home at dusk: fields and house lights streaking past the window (navy wool coat)
  3. working from home: a desk by a snowy window, the laptop side-on (grey sweatshirt)

    python3 tools/sketch_plates.py project/assets/plates
"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
W, H = 1080, 1920
LINE = (40, 30, 26)
INTER = os.path.join(os.path.dirname(__file__), "..", "project", "assets", "fonts", "Inter-VariableFont_opszwght.ttf")
SCREENS = os.path.join(os.path.dirname(__file__), "..", "project", "assets", "screen")
# the phone, upright and centred; the screen keeps pot-screen.html's 404 x 864 shape
PX0, PY0, PX1, PY1 = 330, 860, 750, 1740
SX0, SY0, SW = 346, 878, 388
SH = round(SW * 864 / 404)
BUTTON = (540, SY0 + round(258 * SW / 404))          # the centre of ADD TO THIS POT: where the thumb lands


def blur_paste(img, layer, r):
    b = layer.filter(ImageFilter.GaussianBlur(r))
    img.paste(b, (0, 0), b)


def gradient(d, box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        d.line([(x0, y), (x1, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))


def bokeh(img, pts, colour, r, alpha=150, blur=8):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for x, y in pts:
        ld.ellipse((x - r, y - r, x + r, y + r), fill=colour + (alpha,))
    blur_paste(img, layer, blur)


def phone(img, screen, sleeve, skin, two_hands=True):
    d = ImageDraw.Draw(img)
    # sleeves and palms behind the phone
    d.polygon([(1080, 1920), (1080, 1500), (860, 1430), (700, 1560), (760, 1920)], fill=sleeve, outline=LINE)
    if two_hands:
        d.polygon([(0, 1920), (0, 1500), (220, 1430), (380, 1560), (320, 1920)], fill=sleeve, outline=LINE)
        d.ellipse((250, 1400, 470, 1700), fill=skin, outline=LINE, width=4)
    d.ellipse((610, 1400, 830, 1700), fill=skin, outline=LINE, width=4)
    # the phone
    d.rounded_rectangle((PX0, PY0, PX1, PY1), 64, fill=(24, 24, 26), outline=(70, 70, 74), width=4)
    scr = Image.open(os.path.join(SCREENS, screen)).convert("RGB").resize((SW, SH), Image.LANCZOS)
    mask = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SW, SH), 50, fill=255)
    img.paste(scr, (SX0, SY0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((482, SY0 + 12, 598, SY0 + 44), 16, fill=(10, 10, 10))      # the camera pill
    # fingers wrapping the sides
    for k in range(3):
        if two_hands:
            d.rounded_rectangle((300, 1260 + k * 86, 352, 1330 + k * 86), 24, fill=skin, outline=LINE, width=3)
        d.rounded_rectangle((728, 1260 + k * 86, 780, 1330 + k * 86), 24, fill=skin, outline=LINE, width=3)
    # the right thumb, reaching over to ADD TO THIS POT
    bx, by = BUTTON
    d.line([(760, 1420), (690, 1300), (bx + 70, by + 40)], fill=skin, width=62, joint="curve")
    d.line([(760, 1420), (690, 1300), (bx + 70, by + 40)], fill=skin, width=62)
    d.ellipse((bx + 30, by - 4, bx + 112, by + 74), fill=skin, outline=LINE, width=4)
    d.ellipse((bx + 50, by + 6, bx + 94, by + 40), outline=(190, 140, 112), width=3)              # the nail
    if two_hands:
        d.line([(300, 1420), (360, 1330), (420, 1300)], fill=skin, width=58)                     # the left thumb, resting
        d.ellipse((392, 1268, 458, 1334), fill=skin, outline=LINE, width=4)


def label(img, text):
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(INTER, 30)
    w = d.textlength(text, font=font)
    d.rounded_rectangle((36, 196, 36 + w + 44, 246), 25, fill=(0, 0, 0))
    d.text((58, 204), text, font=font, fill=(255, 255, 255))


def sofa():
    rnd = random.Random(3)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, H), (58, 40, 34), (92, 66, 52))                          # warm evening room
    # the tree, out of focus, right of frame, with warm-white lights
    tree = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(tree)
    td.polygon([(800, 180), (1180, 1100), (420, 1100)], fill=(34, 62, 44, 255))
    blur_paste(img, tree, 14)
    bokeh(img, [(rnd.randint(520, 1060), rnd.randint(260, 1080)) for _ in range(46)], (255, 214, 150), 15, 190, 6)
    bokeh(img, [(160, 380)], (255, 220, 170), 180, 70, 60)                           # the lamp glow, left
    d = ImageDraw.Draw(img)
    # the sofa back and seat, oatmeal, with a knitted throw
    d.rounded_rectangle((-40, 900, 1120, 1300), 90, fill=(176, 158, 134))
    d.rounded_rectangle((-40, 1200, 1120, 1960), 60, fill=(196, 178, 152))
    for k in range(9):
        d.line([(60 + k * 34, 1240), (20 + k * 34, 1960)], fill=(184, 72, 66), width=10)        # throw stripes
    # the left hand round a mug of tea on the knee, steam rising
    d.polygon([(0, 1920), (0, 1560), (150, 1500), (300, 1620), (230, 1920)], fill=(233, 223, 204), outline=LINE)
    steam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(steam)
    for k, sx in enumerate((120, 165, 210)):
        sd.line([(sx + 16 * ((-1) ** (j + k)) * (j % 3) / 2, 1330 - j * 34) for j in range(8)], fill=(255, 255, 255, 120), width=11)
    blur_paste(img, steam, 6)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((70, 1340, 270, 1580), 20, fill=(246, 244, 240), outline=LINE, width=4)
    d.ellipse((70, 1318, 270, 1362), fill=(152, 104, 70), outline=LINE, width=4)
    d.ellipse((150, 1430, 330, 1620), fill=(226, 180, 150), outline=LINE, width=4)
    phone(img, "screen-sofa.png", (233, 223, 204), (226, 180, 150), two_hands=False)
    label(img, "SKETCH · Higgsfield 1 · parents' sofa, evening")
    return img


def train():
    rnd = random.Random(5)
    img = Image.new("RGB", (W, H), (52, 58, 70))
    d = ImageDraw.Draw(img)
    # the window: blue hour, a band of last light on the horizon, fields and house lights streaking past
    GX0, GY0, GX1, GY1 = 40, 120, 1040, 1180
    gradient(d, (GX0, GY0, GX1, 760), (34, 46, 86), (112, 116, 158))
    gradient(d, (GX0, 760, GX1, 860), (112, 116, 158), (232, 160, 118))
    gradient(d, (GX0, 860, GX1, GY1), (40, 44, 56), (24, 26, 34))
    far = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(far)
    for tx in (180, 430, 760, 930):
        fd.line([(tx, 870), (tx, 700)], fill=(28, 30, 40, 255), width=8)
        for k in range(4):
            fd.line([(tx, 720 + k * 34), (tx - 44 + k * 8, 680 + k * 34)], fill=(28, 30, 40, 255), width=4)
            fd.line([(tx, 730 + k * 34), (tx + 44 - k * 8, 690 + k * 34)], fill=(28, 30, 40, 255), width=4)
    blur_paste(img, far, 3)
    streaks = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    std = ImageDraw.Draw(streaks)
    for _ in range(16):
        x, y = rnd.randint(GX0, GX1 - 120), rnd.randint(880, 1060)
        std.rounded_rectangle((x, y, x + rnd.randint(70, 170), y + 7), 4, fill=(255, 196, 120, 220))
    blur_paste(img, streaks, 3)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((GX0 - 18, GY0 - 18, GX1 + 18, GY1 + 18), 70, outline=(170, 176, 186), width=30)   # the window frame
    d.rectangle((0, GY1 + 40, W, H), fill=(70, 78, 96))                                                    # the seat-back table
    d.rectangle((0, GY1 + 40, W, GY1 + 70), fill=(110, 118, 136))
    phone(img, "screen-train.png", (36, 44, 74), (120, 78, 54))
    label(img, "SKETCH · Higgsfield 2 · the last train home, dusk")
    return img


def wfh():
    rnd = random.Random(9)
    img = Image.new("RGB", (W, H), (226, 222, 214))
    d = ImageDraw.Draw(img)
    # a big window on a snowy garden, snow falling
    GX0, GY0, GX1, GY1 = 60, 90, 1020, 1140
    gradient(d, (GX0, GY0, GX1, 760), (188, 202, 214), (222, 228, 234))
    d.rectangle((GX0, 760, GX1, GY1), fill=(242, 244, 246))
    for hx, hw in ((120, 220), (430, 150), (700, 260)):
        d.polygon([(hx, 770), (hx + hw / 2, 650), (hx + hw, 770)], fill=(150, 160, 150))
        d.polygon([(hx + 10, 762), (hx + hw / 2, 660), (hx + hw - 10, 762), (hx + hw / 2, 700)], fill=(250, 250, 252))
    flakes = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(flakes)
    for _ in range(190):
        sx, sy, r = rnd.randint(GX0, GX1), rnd.randint(GY0, GY1), rnd.choice([3, 4, 5, 7, 9])
        fd.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 255, 255, rnd.randint(170, 240)))
    blur_paste(img, flakes, 1.2)
    d = ImageDraw.Draw(img)
    d.rectangle((GX0 - 30, GY0 - 30, GX1 + 30, GY1), outline=(250, 248, 244), width=34)
    d.rectangle((W // 2 - 14, GY0, W // 2 + 14, GY1), fill=(250, 248, 244))
    # the desk, the laptop side-on (no screen to read), a mug, the lamp glow
    d.rectangle((0, GY1, W, H), fill=(196, 160, 118))
    d.polygon([(60, 1160), (330, 1100), (330, 1130), (90, 1190)], fill=(120, 122, 128), outline=LINE)
    d.polygon([(70, 1180), (100, 900), (130, 902), (110, 1176)], fill=(90, 92, 98), outline=LINE)
    d.rounded_rectangle((850, 1150, 990, 1300), 16, fill=(248, 246, 242), outline=LINE, width=4)
    bokeh(img, [(140, 700)], (255, 210, 150), 160, 60, 50)
    phone(img, "screen-wfh.png", (150, 152, 158), (196, 148, 112))
    label(img, "SKETCH · Higgsfield 3 · working from home, snowy window")
    return img


os.makedirs(OUT, exist_ok=True)
for name, fn in (("plate-1-sketch.png", sofa), ("plate-2-sketch.png", train), ("plate-3-sketch.png", wfh)):
    fn().save(os.path.join(OUT, name))
    print("wrote", name)
print("button centre", BUTTON)
