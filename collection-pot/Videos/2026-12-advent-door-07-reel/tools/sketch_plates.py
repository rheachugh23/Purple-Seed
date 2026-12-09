#!/usr/bin/env python3
"""Storyboard stand-ins for Higgsfield plates 1-4 (not generated yet): flat-colour sketches of the planned shots.
Hands only, no faces. The top third of every chaos plate stays calm for the checklist card.

  1. fairy lights: tangled. Looking down at the rug, both hands hold up a knotted ball of warm-white lights (oatmeal knit)
  2. food shop: not done. The fridge door swings open on almost bare shelves: one jar of cranberry sauce, half a lemon,
     one sprout (navy sleeve on the door)
  3. sellotape: gone. Overhead on a table in wrapping chaos, a hand holds up an empty sellotape core (rust jumper)
  4. calm: on the sofa under a blanket, hot chocolate on the arm, both hands hold the phone (green screen in the take,
     the real app here). Two poses: (a) the thumb taps CREATE A POT on "My Pots"; (b) the new Pot, thumbs resting.

The phone screens come from tools/app-screen.html (rendered by tools/render_screens.mjs).

    python3 tools/sketch_plates.py project/assets/plates
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
W, H = 1080, 1920
LINE = (40, 30, 26)
HERE = os.path.dirname(os.path.abspath(__file__))
INTER = os.path.join(HERE, "..", "project", "assets", "fonts", "Inter-VariableFont_opszwght.ttf")
SCREENS = os.path.join(HERE, "..", "project", "assets", "screen")
# the phone (plate 4), upright and centred in the lower half; the screen keeps app-screen.html's 404 x 864 shape
PX0, PY0, PX1, PY1 = 330, 860, 750, 1740
SX0, SY0, SW = 346, 878, 388
SH = round(SW * 864 / 404)
K = SW / 404                                            # css px -> film px on the screen
CREATE = (SX0 + round(323 * K), SY0 + round(97 * SH / 864))   # the centre of CREATE A POT on "My Pots"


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


def label(img, text):
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(INTER, 30)
    w = d.textlength(text, font=font)
    d.rounded_rectangle((36, 196, 36 + w + 44, 246), 25, fill=(0, 0, 0))
    d.text((58, 204), text, font=font, fill=(255, 255, 255))


def hand(d, cx, cy, skin, rx=120, ry=150, fingers=4, angle=0):
    """A palm with fingers curled over the top, seen from the holder's side."""
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=skin, outline=LINE, width=4)
    for k in range(fingers):
        fx = cx - rx * 0.75 + k * rx * 1.5 / max(1, fingers - 1)
        d.rounded_rectangle((fx - 26, cy - ry - 40, fx + 26, cy - ry + 50), 24, fill=skin, outline=LINE, width=3)


# ---------------------------------------------------------------- 1. fairy lights: tangled
def lights():
    rnd = random.Random(7)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, 760), (70, 56, 48), (98, 80, 66))              # the room beyond, warm and soft
    gradient(d, (0, 760, W, H), (150, 120, 96), (176, 146, 118))          # the rug
    bokeh(img, [(140, 380), (930, 300)], (255, 214, 160), 150, 60, 60)    # lamp glow
    d = ImageDraw.Draw(img)
    for k in range(14):                                                    # the rug's weave
        d.line([(0, 820 + k * 80), (W, 800 + k * 80)], fill=(160, 130, 104), width=6)
    d.rectangle((0, 700, W, 760), fill=(124, 100, 82))                     # the sofa base, out of focus
    # half a box of baubles, bottom left, out of focus
    box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(box)
    bd.rectangle((-20, 1560, 300, 1800), fill=(196, 170, 130, 255))
    for bx, col in ((60, (200, 60, 60)), (150, (60, 120, 90)), (240, (230, 190, 90))):
        bd.ellipse((bx - 40, 1510, bx + 40, 1590), fill=col + (255,))
    blur_paste(img, box, 6)
    d = ImageDraw.Draw(img)
    # sleeves and hands under the ball
    knit = (226, 214, 192)
    d.polygon([(0, 1920), (0, 1480), (200, 1380), (420, 1560), (330, 1920)], fill=knit, outline=LINE)
    d.polygon([(1080, 1920), (1080, 1480), (880, 1380), (660, 1560), (750, 1920)], fill=knit, outline=LINE)
    skin = (232, 186, 156)
    hand(d, 380, 1330, skin)
    hand(d, 700, 1330, skin)
    # the knot: dark-green wire looping over itself, with warm-white bulbs
    knot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    kd = ImageDraw.Draw(knot)
    cx, cy = 540, 1080
    pts = []
    for _ in range(26):
        a, r = rnd.random() * 6.283, 60 + rnd.random() * 230
        pts.append((cx + math.cos(a) * r * 1.15, cy + math.sin(a) * r * 0.85))
    kd.line(pts, fill=(36, 58, 40, 255), width=7, joint="curve")
    pts2 = [(cx + math.cos(t / 4) * (120 + 140 * math.sin(t / 3)), cy + math.sin(t / 5) * (110 + 120 * math.cos(t / 2))) for t in range(60)]
    kd.line(pts2, fill=(30, 50, 34, 255), width=6, joint="curve")
    for x, y in pts[::1] + pts2[::4]:
        kd.ellipse((x - 9, y - 13, x + 9, y + 13), fill=(255, 238, 190, 255))
    img.paste(knot, (0, 0), knot)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for x, y in pts + pts2[::4]:
        gd.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(255, 220, 150, 120))
    blur_paste(img, glow, 10)
    # a loose end trailing to the plug, off right
    d = ImageDraw.Draw(img)
    d.line([(820, 1180), (930, 1300), (1090, 1260)], fill=(36, 58, 40), width=7)
    label(img, "SKETCH · Higgsfield 1 · fairy lights, tangled")
    return img


# ---------------------------------------------------------------- 2. food shop: not done
def fridge():
    img = Image.new("RGB", (W, H), (210, 214, 216))
    d = ImageDraw.Draw(img)
    # the kitchen around the open fridge, evening
    gradient(d, (0, 0, W, H), (92, 84, 78), (70, 64, 60))
    # the fridge's inside, lit: white walls, glass shelves
    FX0, FY0, FX1, FY1 = 90, 240, 880, 1920
    gradient(d, (FX0, FY0, FX1, FY1), (250, 251, 252), (222, 228, 232))
    bokeh(img, [(480, 300)], (255, 255, 250), 260, 140, 60)                 # the fridge light, top
    d = ImageDraw.Draw(img)
    d.rectangle((FX0, FY0, FX1, FY1), outline=(190, 196, 200), width=10)
    for y in (700, 1060, 1400):
        d.rectangle((FX0 + 10, y, FX1 - 10, y + 16), fill=(206, 222, 230))  # glass shelves
        d.line([(FX0 + 10, y), (FX1 - 10, y)], fill=(170, 186, 196), width=3)
    d.rounded_rectangle((FX0 + 30, 1440, FX1 - 30, 1900), 30, fill=(232, 236, 238), outline=(196, 202, 206), width=5)  # the crisper
    # the lonely three on the middle shelf: a jar of cranberry sauce (no label), half a lemon, one sprout
    d.rounded_rectangle((300, 900, 400, 1060), 16, fill=(160, 28, 46), outline=LINE, width=4)
    d.rounded_rectangle((292, 880, 408, 918), 8, fill=(214, 200, 170), outline=LINE, width=4)
    d.pieslice((470, 1000, 590, 1120), 180, 360, fill=(250, 214, 60), outline=LINE, width=4)
    d.line([(470, 1060), (590, 1060)], fill=LINE, width=4)
    d.ellipse((520, 1018, 540, 1040), fill=(255, 240, 160))
    d.ellipse((660, 1024, 696, 1060), fill=(110, 160, 70), outline=LINE, width=3)
    # the door, swung open on the right: empty door shelves
    d.polygon([(880, 220), (1080, 120), (1080, 1920), (880, 1920)], fill=(236, 240, 242), outline=(180, 186, 190))
    for y in (520, 900, 1280):
        d.polygon([(900, y), (1080, y - 70), (1080, y + 10), (900, y + 70)], fill=(214, 226, 232), outline=(170, 186, 196))
    # the right hand on the door's edge (navy sleeve)
    d.polygon([(1080, 1500), (1080, 1720), (980, 1700), (960, 1560)], fill=(40, 50, 80), outline=LINE)
    d.rounded_rectangle((870, 1440, 990, 1600), 50, fill=(196, 140, 108), outline=LINE, width=4)
    for k in range(4):
        d.rounded_rectangle((850, 1440 + k * 40, 900, 1476 + k * 40), 18, fill=(196, 140, 108), outline=LINE, width=3)
    label(img, "SKETCH · Higgsfield 2 · the fridge, nearly empty")
    return img


# ---------------------------------------------------------------- 3. sellotape: gone
def sellotape():
    rnd = random.Random(11)
    img = Image.new("RGB", (W, H), (178, 136, 96))
    d = ImageDraw.Draw(img)
    for k in range(40):                                                    # wood grain, overhead
        y = k * 50 + rnd.randint(-8, 8)
        d.line([(0, y), (W, y + rnd.randint(-20, 20))], fill=(166, 124, 86), width=rnd.choice([3, 5, 8]))
    # wrapping chaos: a half-wrapped present, scraps, scissors, ribbon (all below the card zone)
    d.polygon([(40, 1250), (520, 1180), (600, 1700), (70, 1780)], fill=(176, 40, 46), outline=LINE)        # red paper
    for x in range(80, 560, 60):
        for y in range(1240, 1740, 60):
            d.ellipse((x, y, x + 14, y + 14), fill=(240, 236, 226))
    d.rectangle((140, 1380, 430, 1640), fill=(196, 160, 112), outline=LINE, width=4)                       # the present
    d.polygon([(140, 1380), (290, 1290), (430, 1380)], fill=(214, 182, 132), outline=LINE)                  # the flap that won't stay down
    d.polygon([(700, 1450), (1060, 1380), (1080, 1720), (760, 1760)], fill=(40, 104, 70), outline=LINE)     # green paper
    d.ellipse((780, 1560, 850, 1630), outline=(60, 60, 66), width=9)                                        # scissors
    d.ellipse((860, 1580, 930, 1650), outline=(60, 60, 66), width=9)
    d.polygon([(840, 1560), (870, 1575), (990, 1440), (975, 1430)], fill=(190, 196, 200), outline=LINE)
    d.line([(600, 1780), (650, 1700), (700, 1790), (750, 1700), (800, 1800)], fill=(250, 200, 40), width=8)  # ribbon
    # the hand from the bottom right (rust jumper) holding up the empty sellotape core
    d.polygon([(1080, 1920), (1080, 1600), (880, 1500), (700, 1700), (760, 1920)], fill=(170, 80, 50), outline=LINE)
    skin = (220, 170, 136)
    d.ellipse((560, 1260, 820, 1540), fill=skin, outline=LINE, width=4)
    cx, cy = 600, 1140                                                     # the core: bare cardboard, no tape
    d.ellipse((cx - 130, cy - 130, cx + 130, cy + 130), fill=(160, 120, 80), outline=LINE, width=5)
    d.ellipse((cx - 92, cy - 92, cx + 92, cy + 92), fill=(178, 136, 96), outline=LINE, width=4)
    d.ellipse((cx - 118, cy - 118, cx + 118, cy + 118), outline=(190, 150, 104), width=6)
    for k in range(3):                                                     # finger and thumb through the core
        d.rounded_rectangle((640 + k * 44, 1180, 684 + k * 44, 1300), 20, fill=skin, outline=LINE, width=3)
    d.rounded_rectangle((500, 1200, 560, 1320), 26, fill=skin, outline=LINE, width=3)
    label(img, "SKETCH · Higgsfield 3 · sellotape, gone")
    return img


# ---------------------------------------------------------------- 4. calm: the sofa, the phone
def sofa(screen, tap):
    rnd = random.Random(3)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, H), (54, 38, 32), (84, 60, 48))                 # a calm room, lamplight
    tree = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(tree).polygon([(260, 160), (620, 1060), (-100, 1060)], fill=(32, 58, 42, 255))
    blur_paste(img, tree, 16)
    bokeh(img, [(rnd.randint(20, 560), rnd.randint(260, 1040)) for _ in range(40)], (255, 214, 150), 14, 180, 7)
    bokeh(img, [(900, 360)], (255, 220, 170), 200, 70, 70)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((-40, 920, 1120, 1300), 90, fill=(150, 132, 112))                  # the sofa back
    d.rounded_rectangle((-40, 1220, 1120, 1960), 60, fill=(206, 196, 180))                 # the blanket over the knees
    for k in range(12):
        d.line([(0, 1300 + k * 54), (W, 1270 + k * 54)], fill=(196, 186, 170), width=8)
    # the hot chocolate on the sofa arm, right, steam rising
    steam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(steam)
    for k, sx in enumerate((900, 940, 980)):
        sd.line([(sx + 14 * ((-1) ** (j + k)) * (j % 3) / 2, 1060 - j * 32) for j in range(7)], fill=(255, 255, 255, 110), width=10)
    blur_paste(img, steam, 6)
    d = ImageDraw.Draw(img)
    d.rectangle((820, 1240, 1080, 1290), fill=(126, 108, 92))
    d.rounded_rectangle((860, 1080, 1010, 1250), 18, fill=(250, 248, 244), outline=LINE, width=4)
    d.ellipse((860, 1062, 1010, 1100), fill=(110, 70, 46), outline=LINE, width=4)
    for mx in (900, 935, 965):
        d.rounded_rectangle((mx, 1070, mx + 22, 1088), 6, fill=(255, 255, 255))
    # both hands hold the phone (dark-green knit sleeves)
    sleeve, skin = (52, 84, 66), (212, 160, 126)
    d.polygon([(1080, 1920), (1080, 1500), (860, 1430), (700, 1560), (760, 1920)], fill=sleeve, outline=LINE)
    d.polygon([(0, 1920), (0, 1500), (220, 1430), (380, 1560), (320, 1920)], fill=sleeve, outline=LINE)
    d.ellipse((250, 1400, 470, 1700), fill=skin, outline=LINE, width=4)
    d.ellipse((610, 1400, 830, 1700), fill=skin, outline=LINE, width=4)
    d.rounded_rectangle((PX0, PY0, PX1, PY1), 64, fill=(24, 24, 26), outline=(70, 70, 74), width=4)
    scr = Image.open(os.path.join(SCREENS, screen)).convert("RGB").resize((SW, SH), Image.LANCZOS)
    mask = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SW, SH), 50, fill=255)
    img.paste(scr, (SX0, SY0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((482, SY0 + 12, 598, SY0 + 44), 16, fill=(10, 10, 10))        # the camera pill
    for k in range(3):                                                                 # fingers round the sides
        d.rounded_rectangle((300, 1260 + k * 86, 352, 1330 + k * 86), 24, fill=skin, outline=LINE, width=3)
        d.rounded_rectangle((728, 1260 + k * 86, 780, 1330 + k * 86), 24, fill=skin, outline=LINE, width=3)
    d.line([(290, 1700), (330, 1620), (360, 1590)], fill=skin, width=58)              # the left thumb, resting low on the edge
    d.ellipse((326, 1556, 392, 1622), fill=skin, outline=LINE, width=4)
    if tap:                                                                            # the right thumb on CREATE A POT
        bx, by = tap
        d.line([(790, 1460), (760, 1200), (bx + 40, by + 70)], fill=skin, width=62)
        d.ellipse((bx - 30, by - 30, bx + 52, by + 48), fill=skin, outline=LINE, width=4)
        d.ellipse((bx - 10, by - 20, bx + 34, by + 14), outline=(190, 140, 112), width=3)
    else:                                                                              # resting at the edge
        d.line([(790, 1700), (750, 1620), (720, 1590)], fill=skin, width=58)
        d.ellipse((688, 1556, 754, 1622), fill=skin, outline=LINE, width=4)
    label(img, "SKETCH · Higgsfield 4 · the sofa, calm")
    return img


os.makedirs(OUT, exist_ok=True)
for name, fn in (("plate-1-sketch.png", lights), ("plate-2-sketch.png", fridge), ("plate-3-sketch.png", sellotape),
                 ("plate-4a-sketch.png", lambda: sofa("screen-my-pots-pressed.png", CREATE)),
                 ("plate-4b-sketch.png", lambda: sofa("screen-new-pot.png", None))):
    fn().save(os.path.join(OUT, name))
    print("wrote", name)
print("CREATE A POT centre", CREATE)
