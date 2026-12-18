# Scales the two photos to the exact size they're shown at (Lanczos, then a light unsharp mask), so the
# browser shows them 1:1 instead of upscaling them softly. Writes assets/images/*-display.png.
# usage: python3 -I prep.py
import os
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'assets', 'images')

# name: (source, display width in px). Keep the widths in step with index.html.
JOBS = {
    'dhanu-display.png': ('dhanu-cutout.png', 1156),          # 797 px wide source, 1.45x
    'food-bowl-display.png': ('food-bowl-cutout-475.png', 540),  # 475 px brand photo, 1.14x
}

for out, (src, w) in JOBS.items():
    im = Image.open(os.path.join(IMG, src)).convert('RGBA')
    h = round(im.height * w / im.width)
    # Scale premultiplied, so the transparent edge doesn't pick up a dark or light fringe.
    rgb = im.convert('RGBa').resize((w, h), Image.LANCZOS).convert('RGBA')
    sharp = rgb.convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=2))
    sharp.putalpha(rgb.getchannel('A'))
    sharp.save(os.path.join(IMG, out), optimize=True)
    print(out, sharp.size)
