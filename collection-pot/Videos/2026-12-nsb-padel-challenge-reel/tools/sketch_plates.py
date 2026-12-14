#!/usr/bin/env python3
"""Storyboard stand-ins for Higgsfield plates 1-5 (not generated yet): flat-colour sketches of the planned shots.
No faces: legs, hands, rackets, balls and places only. The top of every plate stays calm and dark, for the clock crop
and the type. Each sketch's tag sits at the bottom, under Instagram's caption area.

  1. a floodlit padel court at night, low through the glass: a rally, legs and rackets only, a ball cracking off the back wall
  2. close-up: a padel racket meets the ball on the first serve
  3. low on the blue turf: trainers slide and skid, sand kicks up
  4. dawn through frosted glass: grey-blue light, empty ball tubes piled by the net post, no people
  5. a racket drops onto a plain navy school blazer and bag on the courtside bench, no people

    python3 tools/sketch_plates.py project/assets/plates
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
W, H = 1080, 1920
LINE = (20, 20, 26)
HERE = os.path.dirname(os.path.abspath(__file__))
INTER = os.path.join(HERE, "..", "project", "assets", "fonts", "Inter-VariableFont_opszwght.ttf")
TURF = (38, 92, 168)
TURF_DARK = (28, 70, 132)
BALL = (222, 236, 92)
SKIN = (214, 168, 138)


def blur_paste(img, layer, r):
    b = layer.filter(ImageFilter.GaussianBlur(r))
    img.paste(b, (0, 0), b)


def gradient(d, box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        d.line([(x0, y), (x1, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))


def glow(img, pts, colour, r, alpha=170, blur=30):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for x, y in pts:
        ld.ellipse((x - r, y - r, x + r, y + r), fill=colour + (alpha,))
    blur_paste(img, layer, blur)


def label(img, text):
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(INTER, 30)
    w = d.textlength(text, font=font)
    # at the bottom, under Instagram's caption area, so the clock crop at the top never hides it
    d.rounded_rectangle((36, 1790, 36 + w + 44, 1840), 25, fill=(0, 0, 0))
    d.text((58, 1798), text, font=font, fill=(255, 255, 255))


def ball(d, x, y, r):
    d.ellipse((x - r, y - r, x + r, y + r), fill=BALL, outline=LINE, width=3)
    d.arc((x - r * 0.9, y - r * 1.6, x + r * 0.9, y + r * 0.2), 30, 150, fill=(250, 250, 240), width=3)


def racket(d, cx, cy, scale=1.0, angle=0.0, face=(30, 30, 36), rim=(240, 120, 40)):
    """A padel racket: a solid, perforated teardrop face and a short handle (no strings). No brand marks."""
    ca, sa = math.cos(angle), math.sin(angle)
    def P(x, y):
        x, y = x * scale, y * scale
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    outline = [P(150 * math.cos(t / 40 * 6.283), -40 + 175 * math.sin(t / 40 * 6.283) * (1 if math.sin(t / 40 * 6.283) < 0 else 0.92)) for t in range(40)]
    d.polygon(outline, fill=face, outline=rim, width=max(2, int(10 * scale)))
    for row in range(-4, 5):
        for col in range(-4, 5):
            x, y = col * 30 + (15 if row % 2 else 0), -40 + row * 30
            if (x / 135) ** 2 + ((y + 40) / 160) ** 2 < 0.8:
                px, py = P(x, y)
                rr = 6 * scale
                d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(70, 70, 80))
    neck = [P(-38, 120), P(38, 120), P(22, 190), P(-22, 190)]
    d.polygon(neck, fill=face, outline=rim)
    grip = [P(-20, 190), P(20, 190), P(20, 330), P(-20, 330)]
    d.polygon(grip, fill=(240, 240, 236), outline=LINE)


def legs(d, x, y_top, shorts, sock=(245, 245, 245), shoe=(240, 240, 240), flip=1, stride=60):
    """A player from the waist down, seen low: shorts, legs, trainers. No body above the waist."""
    d.rounded_rectangle((x - 90, y_top, x + 90, y_top + 170), 30, fill=shorts, outline=LINE, width=3)
    for k, dx in enumerate((-50, 50)):
        lx = x + dx + (stride if k == 1 else -stride) * flip * 0.4
        d.line([(x + dx, y_top + 150), (lx, y_top + 470)], fill=SKIN, width=58)
        d.rectangle((lx - 30, y_top + 420, lx + 30, y_top + 480), fill=sock)
        d.rounded_rectangle((lx - 44 + 18 * flip, y_top + 470, lx + 60 * flip + (0 if flip > 0 else 0) + 44, y_top + 520), 22,
                            fill=shoe, outline=LINE, width=3)


def court_floor(d, y0):
    gradient(d, (0, y0, W, H), TURF_DARK, TURF)
    d.line([(0, y0 + 260), (W, y0 + 230)], fill=(235, 240, 245), width=10)     # the service line
    d.line([(540, y0 + 245), (560, H)], fill=(235, 240, 245), width=9)          # the centre line


def night_backdrop(img, d, horizon=980):
    gradient(d, (0, 0, W, horizon), (8, 12, 22), (22, 30, 48))
    glow(img, [(180, 120), (900, 120)], (255, 255, 240), 120, 200, 40)           # the floodlights
    d = ImageDraw.Draw(img)
    for x in (180, 900):
        d.rectangle((x - 70, 104, x + 70, 132), fill=(250, 250, 240))
    return d


def glass(d, y0, y1, alpha_lines=((70, 90, 120),)):
    for x in range(-200, W, 270):                                                 # the glass panels' frames and sheen
        d.line([(x, y0), (x, y1)], fill=(40, 48, 66), width=10)
        d.line([(x + 60, y1 - 40), (x + 180, y0 + 40)], fill=alpha_lines[0], width=4)


# ---------------------------------------------------------------- 1. the court at night, low through the glass
def court():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    d = night_backdrop(img, d, 1040)
    glass(d, 560, 1040)
    d.rectangle((0, 1000, W, 1040), fill=(30, 36, 52))                         # the back wall's base
    court_floor(d, 1040)
    d.line([(0, 1380), (W, 1360)], fill=(250, 250, 250), width=6)               # the net's top band
    for x in range(0, W, 26):
        d.line([(x, 1360), (x, 1500)], fill=(60, 66, 80), width=2)
    legs(d, 170, 1090, (40, 40, 46), flip=1)                                     # far player, left edge
    legs(d, 900, 1100, (230, 230, 230), flip=-1)                                 # far player, right edge
    racket(d, 330, 1080, 0.7, -0.6)
    ball(d, 640, 760, 22)                                                        # the ball cracking off the back glass
    for k in range(5):
        a = -0.6 + k * 0.3
        d.line([(640 + 40 * math.cos(a), 760 + 40 * math.sin(a)), (640 + 80 * math.cos(a), 760 + 80 * math.sin(a))], fill=(240, 240, 200), width=4)
    # the glass we shoot through: a soft reflection band in the foreground
    sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sheen).polygon([(0, 1500), (W, 1300), (W, 1360), (0, 1560)], fill=(255, 255, 255, 40))
    blur_paste(img, sheen, 10)
    label(img, "SKETCH · Higgsfield 1 · court at night, through the glass")
    return img


# ---------------------------------------------------------------- 2. the first serve, close-up
def serve():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    d = night_backdrop(img, d, 1250)
    glass(d, 700, 1250)
    court_floor(d, 1250)
    glow(img, [(560, 1020)], (255, 255, 230), 260, 60, 60)
    d = ImageDraw.Draw(img)
    racket(d, 560, 1030, 1.45, -0.25)
    ball(d, 760, 900, 46)                                                        # the ball meets the face
    d.polygon([(700, 1920), (600, 1540), (760, 1500), (900, 1920)], fill=(36, 36, 42), outline=LINE)  # the forearm, dark sleeve
    d.ellipse((590, 1380, 770, 1560), fill=SKIN, outline=LINE, width=3)          # the hand round the grip
    label(img, "SKETCH · Higgsfield 2 · first serve, close-up")
    return img


# ---------------------------------------------------------------- 3. trainers skid on the turf
def turf():
    rnd = random.Random(3)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, 900), (10, 14, 26), (30, 40, 62))                     # the dark court beyond, out of focus
    glow(img, [(300, 420), (820, 360)], (250, 250, 235), 140, 110, 60)
    d = ImageDraw.Draw(img)
    gradient(d, (0, 900, W, H), TURF_DARK, TURF)
    d.line([(0, 1500), (W, 1440)], fill=(238, 242, 246), width=16)              # a court line, low and close
    for k in range(18):                                                          # the turf's grain
        y = 940 + k * 55
        d.line([(0, y), (W, y - 30)], fill=(34, 82, 150), width=3)
    shoe = (246, 246, 242)
    d.polygon([(250, 1140), (640, 1120), (700, 1230), (230, 1260)], fill=shoe, outline=LINE)        # the sliding trainer
    d.rectangle((230, 1240, 700, 1268), fill=(200, 200, 196))
    d.line([(380, 1140), (420, 700)], fill=SKIN, width=110)                                         # ankle and calf
    d.rectangle((350, 1040, 470, 1135), fill=(250, 250, 250))                                        # sock
    d.polygon([(740, 1030), (1000, 980), (1040, 1080), (760, 1110)], fill=shoe, outline=LINE)       # the other trainer
    d.line([(860, 1010), (880, 640)], fill=SKIN, width=100)
    sand = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sand)
    for _ in range(260):                                                         # sand kicking up from the skid
        x, y = 160 + rnd.random() * 260, 1120 + rnd.random() * 160
        r = 2 + rnd.random() * 5
        sd.ellipse((x - r, y - r, x + r, y + r), fill=(230, 200, 150, 200))
    blur_paste(img, sand, 1.5)
    label(img, "SKETCH · Higgsfield 3 · trainers skid on the turf")
    return img


# ---------------------------------------------------------------- 4. dawn through frosted glass
def dawn():
    rnd = random.Random(11)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, 1200), (112, 132, 160), (196, 206, 220))             # grey-blue dawn beyond the glass
    glow(img, [(820, 980)], (255, 226, 190), 260, 120, 90)                       # the low sun, soft
    d = ImageDraw.Draw(img)
    frost = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frost)
    for _ in range(900):                                                         # frost on the glass
        x, y = rnd.random() * W, 500 + rnd.random() * 700
        r = 1 + rnd.random() * 4
        fd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 110))
    blur_paste(img, frost, 1)
    d = ImageDraw.Draw(img)
    glass(d, 420, 1200, ((150, 166, 190),))
    court_floor(d, 1200)
    d.rectangle((160, 900, 196, 1500), fill=(40, 44, 52))                       # the net post
    d.line([(196, 1120), (W, 1080)], fill=(245, 245, 245), width=6)             # the net's top band
    for x in range(200, W, 26):
        d.line([(x, 1110), (x - 4, 1260)], fill=(80, 86, 100), width=2)
    for k, (x, y, a) in enumerate([(270, 1480, 0.0), (350, 1500, 0.15), (300, 1400, -1.4), (420, 1460, 1.5), (230, 1560, 0.4)]):
        ca, sa = math.cos(a), math.sin(a)                                        # empty ball tubes, plain, no brand
        pts = [(x + dx * ca - dy * sa, y + dx * sa + dy * ca) for dx, dy in ((-28, -90), (28, -90), (28, 90), (-28, 90))]
        d.polygon(pts, fill=(226, 230, 236), outline=LINE)
    label(img, "SKETCH · Higgsfield 4 · dawn, frost, empty ball tubes")
    return img


# ---------------------------------------------------------------- 5. racket down on the blazer and bag
def bench():
    """The bench sits in the lower third, so the wall above it stays calm for "Then straight to school."
    Posed after the drop: the racket has landed on the blazer."""
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    gradient(d, (0, 0, W, 1350), (26, 30, 40), (56, 62, 76))                    # the dark back wall, calm for type
    glow(img, [(540, 300)], (210, 220, 240), 300, 50, 80)                        # cold morning light from above
    d = ImageDraw.Draw(img)
    gradient(d, (0, 1350, W, H), TURF_DARK, TURF)
    d.rectangle((60, 1440, 1020, 1500), fill=(150, 112, 78), outline=LINE)      # the bench seat
    for x in (120, 960):
        d.rectangle((x - 18, 1500, x + 18, 1720), fill=(60, 60, 66))
    d.polygon([(140, 1440), (520, 1440), (560, 1350), (480, 1260), (200, 1280), (120, 1380)], fill=(30, 40, 72), outline=LINE)  # navy blazer, no crest
    d.line([(330, 1280), (300, 1440)], fill=(20, 28, 54), width=4)
    d.rounded_rectangle((600, 1200, 920, 1445), 40, fill=(26, 26, 30), outline=LINE, width=3)   # the school bag, plain
    d.rounded_rectangle((690, 1140, 830, 1210), 30, outline=(26, 26, 30), width=18)
    racket(d, 360, 1330, 0.7, 1.45)                                               # the racket, landed on the blazer
    label(img, "SKETCH · Higgsfield 5 · racket drops on blazer and bag")
    return img


os.makedirs(OUT, exist_ok=True)
for name, fn in (("plate-1-sketch", court), ("plate-2-sketch", serve), ("plate-3-sketch", turf),
                 ("plate-4-sketch", dawn), ("plate-5-sketch", bench)):
    fn().save(os.path.join(OUT, name + ".png"))
    print("wrote", name)
