#!/usr/bin/env python3
"""Storyboard stand-ins for Door 12's one Higgsfield plate (not generated yet): flat-colour sketches of the planned shot.
Hands only, no faces.

  Higgsfield 1, Twixmas on the sofa: a grey, lazy afternoon between Christmas and New Year. First-person on the sofa,
  legs under a chunky knitted blanket, a green paper cracker crown dropped on it, a hot chocolate on the left sofa arm,
  the tree lights still on behind, pale daylight from the window. Both hands, in a cream Christmas jumper with red
  cuffs, hold the phone (a green screen in the take; the app here, from tools/app-screen.html). Five poses:
    a  thumbs resting: the Pot at the top                      b  the right thumb swipes up: down through the messages
    c  the thumb flicks down: back to the first message        d  the thumb presses SPEND POT (stand-in)
    e  thumbs resting: the gift-card screen (stand-in)

The top third stays calm (wall, window, tree lights) for the line. Adapted from Door 07's sofa sketch so the two read as
one series, with daylight instead of lamplight so they don't look like the same evening.

    node tools/render_screens.mjs stills project/assets/screen/sb 864 1.5,3.8,4.6,5.15,6.5
    python3 tools/sketch_plates.py project/assets/plates
"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
W, H = 1080, 1920
LINE = (40, 30, 26)
HERE = os.path.dirname(os.path.abspath(__file__))
INTER = os.path.join(HERE, "..", "project", "assets", "fonts", "Inter-VariableFont_opszwght.ttf")
SCREENS = os.path.join(HERE, "..", "project", "assets", "screen", "sb")
# the phone, upright and centred in the lower half (as Door 07); the screen keeps app-screen.html's 404 x 864 shape
PX0, PY0, PX1, PY1 = 330, 860, 750, 1740
SX0, SY0, SW = 346, 878, 388
SH = round(SW * 864 / 404)
K = SW / 404                                                    # css px -> film px on the screen
SPEND = (SX0 + round(202 * K), SY0 + round((864 - 96 + 20 + 29) * K))   # the centre of SPEND POT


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


def thumb_at(d, skin, bx, by, base=(790, 1460)):
    d.line([base, (base[0] - 20, base[1] - 200), (bx + 40, by + 70)], fill=skin, width=62)
    d.ellipse((bx - 30, by - 30, bx + 52, by + 48), fill=skin, outline=LINE, width=4)
    d.ellipse((bx - 10, by - 20, bx + 34, by + 14), outline=(190, 140, 112), width=3)


def arrow(img, x, y0, y1):
    """A motion cue for the storyboard only: the thumb's swipe."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.line([(x, y0), (x, y1)], fill=(255, 255, 255, 230), width=10)
    s = 26 if y1 < y0 else -26
    ld.polygon([(x - 26, y1 + s), (x + 26, y1 + s), (x, y1)], fill=(255, 255, 255, 230))
    img.paste(layer, (0, 0), layer)


def sofa(screen, pose):
    rnd = random.Random(12)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, H), (196, 188, 178), (168, 156, 142))           # a grey Twixmas afternoon, daylight
    win = Image.new("RGBA", (W, H), (0, 0, 0, 0))                           # the window, upper left, soft
    wd = ImageDraw.Draw(win)
    wd.rectangle((-40, 120, 420, 980), fill=(236, 238, 238, 255))
    wd.rectangle((-40, 120, 420, 980), outline=(214, 208, 200, 255), width=26)
    wd.line([(190, 120), (190, 980)], fill=(214, 208, 200, 255), width=18)
    blur_paste(img, win, 18)
    tree = Image.new("RGBA", (W, H), (0, 0, 0, 0))                          # the tree, upper right, lights still on
    ImageDraw.Draw(tree).polygon([(860, 150), (1200, 1060), (520, 1060)], fill=(46, 70, 54, 255))
    blur_paste(img, tree, 18)
    bokeh(img, [(rnd.randint(600, 1060), rnd.randint(300, 1040)) for _ in range(34)], (255, 214, 150), 13, 170, 7)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((-40, 930, 1120, 1300), 90, fill=(122, 116, 110))                 # the sofa back
    d.rounded_rectangle((-40, 1220, 1120, 1960), 60, fill=(222, 214, 198))                # the chunky knitted blanket
    for k in range(6):                                                                     # its cables
        x = 60 + k * 190
        for j in range(14):
            y = 1250 + j * 50
            d.arc((x - 30, y - 26, x + 30, y + 26), 200, 340, fill=(204, 194, 176), width=8)
    # the paper cracker crown, dropped on the blanket, lower left
    d.polygon([(30, 1700), (60, 1610), (100, 1680), (140, 1600), (180, 1670), (220, 1590), (250, 1690), (240, 1740), (40, 1760)],
              fill=(82, 160, 98), outline=LINE)
    # the hot chocolate on the left sofa arm, steam rising
    steam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(steam)
    for k, sx in enumerate((100, 140, 180)):
        sd.line([(sx + 14 * ((-1) ** (j + k)) * (j % 3) / 2, 1060 - j * 32) for j in range(7)], fill=(255, 255, 255, 120), width=10)
    blur_paste(img, steam, 6)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 1240, 260, 1290), fill=(110, 104, 98))
    d.rounded_rectangle((70, 1080, 220, 1250), 18, fill=(196, 64, 56), outline=LINE, width=4)
    d.ellipse((70, 1062, 220, 1100), fill=(110, 70, 46), outline=LINE, width=4)
    for mx in (100, 135, 165):
        d.rounded_rectangle((mx, 1070, mx + 22, 1088), 6, fill=(255, 255, 255))
    # both hands hold the phone (cream Christmas jumper, red cuffs)
    sleeve, cuff, skin = (232, 224, 208), (176, 52, 48), (206, 152, 118)
    d.polygon([(1080, 1920), (1080, 1500), (860, 1430), (700, 1560), (760, 1920)], fill=sleeve, outline=LINE)
    d.polygon([(0, 1920), (0, 1500), (220, 1430), (380, 1560), (320, 1920)], fill=sleeve, outline=LINE)
    d.polygon([(700, 1560), (860, 1430), (884, 1462), (724, 1592)], fill=cuff)       # the red cuffs at the wrists
    d.polygon([(380, 1560), (220, 1430), (196, 1462), (356, 1592)], fill=cuff)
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
    d.line([(290, 1700), (330, 1620), (360, 1590)], fill=skin, width=58)              # the left thumb, resting on the edge
    d.ellipse((326, 1556, 392, 1622), fill=skin, outline=LINE, width=4)
    if pose == "swipe":
        thumb_at(d, skin, 600, 1240)
        arrow(img, 640, 1500, 1200)
    elif pose == "flick":
        thumb_at(d, skin, 600, 1420)
        arrow(img, 640, 1180, 1460)
    elif pose == "spend":
        thumb_at(d, skin, SPEND[0] + 20, SPEND[1] - 14)
    else:                                                                              # resting at the edge
        d.line([(790, 1700), (750, 1620), (720, 1590)], fill=skin, width=58)
        d.ellipse((688, 1556, 754, 1622), fill=skin, outline=LINE, width=4)
    label(img, "SKETCH · Higgsfield 1 · Twixmas on the sofa")
    return img


os.makedirs(OUT, exist_ok=True)
for name, screen, pose in (("plate-1a-sketch.png", "screen-t1.50.png", "rest"),
                           ("plate-1b-sketch.png", "screen-t3.80.png", "swipe"),
                           ("plate-1c-sketch.png", "screen-t4.60.png", "flick"),
                           ("plate-1d-sketch.png", "screen-t5.15.png", "spend"),
                           ("plate-1e-sketch.png", "screen-t6.50.png", "rest")):
    sofa(screen, pose).save(os.path.join(OUT, name))
    print("wrote", name)
print("SPEND POT centre", SPEND)
