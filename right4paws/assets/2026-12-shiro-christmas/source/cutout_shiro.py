"""Cut Shiro out of Purple Seed's photo for option B. Nothing on Shiro is added, redrawn or extended:
only transparency is set, and the colour of the semi-transparent edge pixels is taken from the fur just
inside them, so the dark cabinet and the floor shadow behind the fur don't leave a fringe.

Usage (from this folder):  python3 -I cutout_shiro.py      (needs rembg; the model downloads once)
Writes assets/images/shiro-cutout.png
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove

HERE = Path(__file__).resolve().parent
PHOTO = HERE / "assets/images/shiro-tree-original.jpg"
OUT = HERE / "assets/images/shiro-cutout.png"
CROP = (850, 950, 1450, 1700)      # Shiro, sitting, with room around


def fblur(a, r):
    img = Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255))
    return np.asarray(img.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255


def main():
    src = Image.open(PHOTO).convert("RGB").crop(CROP)
    cut = remove(src, session=new_session("isnet-general-use"))
    rgb = np.asarray(src).astype(np.float32) / 255
    a = np.asarray(cut)[..., 3].astype(np.float32) / 255

    # Tighten the matte: drop the faint haze where the floor shadow and reflection were.
    a = np.clip((a - 0.25) / 0.6, 0, 1)
    a = np.asarray(Image.fromarray(np.uint8(a * 255)).filter(ImageFilter.MinFilter(3))).astype(np.float32) / 255
    a = fblur(a, 0.6)   # 1 px in from the edge, then soft: trims the dark rim from the cabinet

    # Edge colour from the fur just inside the edge.
    solid = (a > 0.97).astype(np.float32)
    w = np.stack([fblur(solid, 5)] * 3, -1)
    inner = np.stack([fblur(rgb[..., c] * solid, 5) for c in range(3)], -1) / np.maximum(w, 1e-3)
    k = (a ** 2)[..., None]
    edge = (a < 0.97)[..., None] & (w > 0.05)
    rgb = np.where(edge, rgb * k + inner * (1 - k), rgb)

    out = Image.fromarray(np.uint8(np.clip(np.dstack([rgb, a]), 0, 1) * 255 + 0.5), "RGBA")
    out = out.crop(out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
    out.save(OUT)
    print("->", OUT.name, out.size)


if __name__ == "__main__":
    main()
