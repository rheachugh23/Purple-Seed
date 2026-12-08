#!/usr/bin/env python3
"""Storyboard stand-in for Higgsfield plate 2 (not generated yet): a labelled sketch of two hands holding the
phone, thumbs typing, with the real phone screen render on it. It plays on the plate's clock (edit time = film - 0.3 s),
so the storyboard shows where the thumbs are at each beat: typing, tapping the send arrow, holding still.

    python3 tools/sketch_plate.py higgsfield/work/phone-screen-v13.mp4 higgsfield/plate-1-kitchen-table.mp4 project/assets/plates/plate-2-sketch.mp4
"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SCREEN, BG_SRC, OUT = sys.argv[1:4]
W, H, FPS, DUR = 1080, 1920, 30, 7.5
N = int(round(DUR * FPS)) + 1
PH = (340, 1040, 740, 1860)                  # phone body
SC = (352, 1052, 728, 1848)                  # screen (376 x 796)
SS = (SC[2] - SC[0]) / 600                   # screen render (600 x 1280) to sketch scale
def scr(x, y):
    return SC[0] + x * SS, SC[1] + y * SS
SEND = scr(555, 773)                         # the send arrow on the screen
SKIN, KNIT, LINE = (217, 169, 140), (233, 223, 204), (60, 42, 32)

def frames(path, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        yield Image.frombuffer("RGB", (w, h), b)

# background: the calm upper half of plate 1's tabletop, out of focus
bg = next(frames(BG_SRC, 1080, 1920)).crop((0, 0, 1080, 960)).resize((W, H)).filter(ImageFilter.GaussianBlur(16))
bg = Image.fromarray((np.asarray(bg) * 0.8).astype(np.uint8))

def thumb(d, base, tip, w=64):
    d.line([base, tip], fill=LINE, width=w + 8)
    d.line([base, tip], fill=SKIN, width=w)
    for (x, y), r, c in ((tip, w // 2 + 4, LINE), (tip, w // 2, SKIN), (base, w // 2 + 4, LINE), (base, w // 2, SKIN)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    tx, ty = tip; bx, by = base
    n = np.hypot(tx - bx, ty - by); ux, uy = (tx - bx) / n, (ty - by) / n
    cx, cy = tx - ux * 18, ty - uy * 18
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), outline=LINE, width=3)   # the nail

def hands(img, pose, k):
    d = ImageDraw.Draw(img)
    # sleeves from the bottom corners, palms wrapping the phone's lower sides
    d.polygon([(0, 1920), (0, 1700), (250, 1600), (360, 1760), (330, 1920)], fill=KNIT, outline=LINE, width=5)
    d.polygon([(1080, 1920), (1080, 1700), (830, 1600), (720, 1760), (750, 1920)], fill=KNIT, outline=LINE, width=5)
    d.ellipse((255, 1520, 395, 1880), fill=SKIN, outline=LINE, width=5)
    d.ellipse((685, 1520, 825, 1880), fill=SKIN, outline=LINE, width=5)
    lb, rb = (345, 1720), (735, 1720)
    if pose == "type":
        a = k % 2
        thumb(d, lb, (470, 1660 if a else 1610))
        thumb(d, rb, (615, 1610 if a else 1665))
    elif pose == "send":
        thumb(d, lb, (380, 1600))
        thumb(d, rb, (SEND[0] + 4, SEND[1] + 6))
    else:
        thumb(d, lb, (378, 1610))
        thumb(d, rb, (702, 1610))

font = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 30)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", OUT], stdin=subprocess.PIPE)
mask = Image.new("L", (SC[2] - SC[0], SC[3] - SC[1]), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), 44, fill=255)
last = None
src = frames(SCREEN, 600, 1280)
for i in range(N):
    e = i / FPS                                  # edit time
    f = e + 0.3                                  # film time
    s = next(src, None) or last
    last = s
    img = bg.copy()
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(PH, 58, fill=(24, 24, 26), outline=(70, 70, 74), width=3)
    img.paste(s.resize(mask.size, Image.LANCZOS), SC[:2], mask)
    if 1.25 <= f < 1.85:
        pose = "type"
    elif 1.85 <= f < 2.0 or 5.25 <= f < 5.45:
        pose = "send"
    else:
        pose = "rest"
    hands(img, pose, int(f / 0.1))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((40, 975, 410, 1025), 25, fill=(0, 0, 0))
    d.text((62, 984), "Higgsfield 2 · sketch", font=font, fill=(255, 255, 255))
    enc.stdin.write(img.tobytes())
enc.stdin.close(); enc.wait()
print("wrote", OUT, N, "frames; send arrow at", tuple(round(v) for v in SEND))
