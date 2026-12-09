#!/usr/bin/env python3
"""Storyboard stand-in for Higgsfield plate 1 (not generated yet): a flat-colour sketch of the planned shot.
A window at dusk with snow falling outside, fairy lights along the top, and two hands in cream knitted sleeves
cupped round a hot chocolate on the sill. The top half is kept calm for the line, as the prompt asks.

    python3 tools/sketch_plate.py project/assets/plates/plate-1-sketch.png
"""
import random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1]
W, H = 1080, 1920
WALL, FRAME, SILL = (64, 48, 40), (232, 224, 210), (238, 230, 216)
KNIT, SKIN, LINE = (233, 223, 204), (217, 169, 140), (60, 42, 32)
rnd = random.Random(7)

img = Image.new("RGB", (W, H), WALL)
d = ImageDraw.Draw(img)

# the glass: dusk blue, darker at the top
GX0, GY0, GX1, GY1 = 70, 60, 1010, 1360
for y in range(GY0, GY1):
    t = (y - GY0) / (GY1 - GY0)
    c = tuple(int(a + (b - a) * t) for a, b in zip((22, 34, 70), (72, 98, 150)))
    d.line([(GX0, y), (GX1, y)], fill=c)
# far snowy rooftops and bare trees, soft
far = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(far)
x = GX0
while x < GX1:
    w, h = rnd.randint(140, 240), rnd.randint(90, 200)
    top = 1180 - h
    fd.polygon([(x, 1360), (x, top + 40), (x + w / 2, top), (x + w, top + 40), (x + w, 1360)], fill=(48, 62, 96, 255))
    fd.polygon([(x - 6, top + 46), (x + w / 2, top - 6), (x + w + 6, top + 46), (x + w / 2, top + 22)], fill=(214, 222, 236, 255))
    x += w - 10
for tx in (230, 610, 880):
    fd.line([(tx, 1180), (tx, 980)], fill=(40, 50, 78, 255), width=10)
    for k in range(5):
        y = 1000 + k * 34
        fd.line([(tx, y), (tx - 60 + k * 8, y - 50)], fill=(40, 50, 78, 255), width=5)
        fd.line([(tx, y + 12), (tx + 60 - k * 8, y - 38)], fill=(40, 50, 78, 255), width=5)
img.paste(far.filter(ImageFilter.GaussianBlur(5)), (0, 0), far.filter(ImageFilter.GaussianBlur(5)))
# snowflakes falling outside
snow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(snow)
for _ in range(240):
    sx, sy, r = rnd.randint(GX0, GX1), rnd.randint(GY0, GY1), rnd.choice([3, 4, 5, 6, 8, 10])
    sd.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 255, 255, rnd.randint(150, 235)))
img.paste(snow.filter(ImageFilter.GaussianBlur(1.2)), (0, 0), snow.filter(ImageFilter.GaussianBlur(1.2)))
d = ImageDraw.Draw(img)
# window frame and mullions
d.rectangle((GX0 - 30, GY0 - 30, GX1 + 30, GY1), outline=FRAME, width=34)
d.rectangle((W // 2 - 14, GY0, W // 2 + 14, GY1), fill=FRAME)
d.rectangle((GX0, 720, GX1, 744), fill=FRAME)
# fairy lights along the top of the frame, warm white with glow
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
pts = [(x, 92 + 26 * ((x - 540) / 540) ** 2 * -1 + 26) for x in range(30, 1060, 10)]
d.line(pts, fill=(40, 34, 30), width=4)
for i, (bx, by) in enumerate(pts[::9]):
    gd.ellipse((bx - 26, by - 14, bx + 26, by + 38), fill=(255, 214, 140, 110))
img.paste(glow.filter(ImageFilter.GaussianBlur(10)), (0, 0), glow.filter(ImageFilter.GaussianBlur(10)))
d = ImageDraw.Draw(img)
for bx, by in pts[::9]:
    d.ellipse((bx - 9, by + 2, bx + 9, by + 24), fill=(255, 236, 190))
# the sill
d.rectangle((0, GY1, W, 1500), fill=SILL)
d.rectangle((0, 1500, W, 1530), fill=(206, 196, 180))
# the mug of hot chocolate with steam
MX0, MX1, MY0, MY1 = 430, 650, 1150, 1440
steam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
std = ImageDraw.Draw(steam)
for k, sx in enumerate((500, 545, 590)):
    path = [(sx + 18 * ((-1) ** (j + k)) * (j % 3) / 2, 1130 - j * 38) for j in range(9)]
    std.line(path, fill=(255, 255, 255, 120), width=12, joint="curve")
img.paste(steam.filter(ImageFilter.GaussianBlur(6)), (0, 0), steam.filter(ImageFilter.GaussianBlur(6)))
d = ImageDraw.Draw(img)
d.rounded_rectangle((MX0, MY0, MX1, MY1), 22, fill=(248, 246, 242), outline=LINE, width=5)
d.ellipse((MX1 - 30, 1210, MX1 + 70, 1360), outline=LINE, width=26)
d.ellipse((MX1 - 22, 1218, MX1 + 62, 1352), outline=(248, 246, 242), width=14)
d.ellipse((MX0, MY0 - 26, MX1, MY0 + 26), fill=(118, 72, 46), outline=LINE, width=5)
for mx, my in ((490, 1150), (545, 1140), (600, 1154), (520, 1162)):
    d.rounded_rectangle((mx - 16, my - 11, mx + 16, my + 11), 6, fill=(255, 250, 244), outline=(210, 200, 190), width=2)
# two hands in cream knitted sleeves, cupped round the mug
d.polygon([(0, 1920), (0, 1600), (330, 1360), (470, 1440), (360, 1920)], fill=KNIT, outline=LINE)
d.polygon([(1080, 1920), (1080, 1600), (750, 1360), (610, 1440), (720, 1920)], fill=KNIT, outline=LINE)
for k in range(6):
    d.line([(40 + k * 52, 1920), (140 + k * 44, 1500)], fill=(214, 204, 186), width=6)
    d.line([(1040 - k * 52, 1920), (940 - k * 44, 1500)], fill=(214, 204, 186), width=6)
d.ellipse((330, 1240, 500, 1470), fill=SKIN, outline=LINE, width=5)
d.ellipse((580, 1240, 750, 1470), fill=SKIN, outline=LINE, width=5)
for k in range(3):
    d.line([(470, 1280 + k * 50), (440, 1300 + k * 50)], fill=LINE, width=4)
    d.line([(610, 1280 + k * 50), (640, 1300 + k * 50)], fill=LINE, width=4)
# the label, above the safe zone
font = ImageFont.truetype("/home/user/Purple-Seed/collection-pot/brand/fonts/Inter-VariableFont_opszwght.ttf", 30)
d.rounded_rectangle((36, 196, 576, 246), 25, fill=(0, 0, 0))
d.text((58, 204), "SKETCH · Higgsfield 1 · window at dusk", font=font, fill=(255, 255, 255))
img.save(OUT)
print("wrote", OUT)
