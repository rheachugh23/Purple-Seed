"""Photo edit for the post: crop to 4:5, then a natural evening grade, like a careful phone edit.

Reads  assets/images/shiro-tree-with-pack.jpg (1500x2000, from composite.py)
Writes assets/images/post-photo-1080x1350.jpg (what index.html shows, at 1:1)

- Crop: x 70-1500 (drops the chair at the left edge), y 0-1788 (keeps the tree's star), to 1080x1350.
- Light: about +0.4 EV with a soft highlight roll-off, so the room is brighter but the bulbs don't clip
  into flat blobs; the shadows lift a little.
- Colour: whites less yellow (still warm), a touch of vibrance for the tree's greens and reds.
- Glow: the bulbs and their reflections in the floor get a soft bloom, as a lens would give them.
- Depth: a little local contrast, and a gentle vignette that darkens the door and the cabinet so the eye
  lands on Shiro, the tree and the pack.
Nothing is added to or taken out of the picture.

Usage (from this folder):  python3 -I grade.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
SRC = HERE / "assets/images/shiro-tree-with-pack.jpg"
OUT = HERE / "assets/images/post-photo-1080x1350.jpg"

CROP = (70, 0, 1500, 1788)        # 1430 x 1788 = 4:5
SIZE = (1080, 1350)

WB = np.array([1.0, 1.03, 1.08])  # in linear light: pull the yellow cast back, keep it warm
EXPOSURE = 1.32                   # ~ +0.4 EV
KNEE = 0.72                       # highlights above this (linear) roll off instead of clipping
VIBRANCE = 0.14
GLOW = ((9, 0.30), (32, 0.18))    # (blur radius px, strength) for the bulbs' bloom
CLARITY = (22, 0.14)              # (radius px, amount) local contrast on luminance
VIGNETTE = 0.20                   # how much the far corners darken


def lin(a):
    return np.power(np.clip(a, 0, 1), 2.2)


def srgb(a):
    return np.power(np.clip(a, 0, 1), 1 / 2.2)


def gblur(a, r):
    """Gaussian blur (sigma r) of a float image (H, W) or (H, W, 3), separable, edges extended."""
    if a.ndim == 3:
        return np.stack([gblur(a[..., c], r) for c in range(3)], -1)
    n = int(3 * r)
    k = np.exp(-0.5 * (np.arange(-n, n + 1) / r) ** 2)
    k /= k.sum()
    p = np.pad(a, n, mode="edge")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)


def main():
    im = Image.open(SRC).convert("RGB").crop(CROP).resize(SIZE, Image.LANCZOS)
    x = lin(np.asarray(im).astype(np.float32) / 255)
    h, w = x.shape[:2]

    # Bloom source: the bulbs, the star and their reflections (the brightest ~0.5% of the frame).
    luma0 = srgb(x) @ np.array([0.2126, 0.7152, 0.0722])
    bright = np.clip((luma0 - 0.80) / 0.15, 0, 1)[..., None] * x

    # Light: white balance, exposure, then a soft shoulder.
    x = x * WB * EXPOSURE
    over = np.clip(x - KNEE, 0, None)
    x = np.minimum(x, KNEE) + (1 - KNEE) * np.tanh(over / (1 - KNEE))

    # Glow, added like light (screen).
    for r, k in GLOW:
        g = gblur(bright, r) * k * np.array([1.0, 0.86, 0.6])  # warm, like the bulbs
        x = 1 - (1 - x) * (1 - g)

    y = srgb(x)

    # Shadows up a little, a gentle S for contrast in the mids.
    y = y + 0.06 * (1 - y) ** 3 * y * 4
    y = y + 0.05 * np.sin((y - 0.5) * np.pi) * (1 - np.abs(2 * y - 1)) * 2

    # Vibrance: lift the less saturated colours more than the saturated ones.
    mx, mn = y.max(2, keepdims=True), y.min(2, keepdims=True)
    sat = (mx - mn) / np.maximum(mx, 1e-4)
    luma = (y @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
    y = luma + (y - luma) * (1 + VIBRANCE * (1 - sat))

    # Local contrast on luminance.
    luma = y @ np.array([0.2126, 0.7152, 0.0722])
    detail = luma - gblur(luma, CLARITY[0])
    y = y + CLARITY[1] * detail[..., None]

    # Vignette, centred low between the tree and Shiro.
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = 0.55 * w, 0.58 * h
    r = np.sqrt(((xx - cx) / (0.62 * w)) ** 2 + ((yy - cy) / (0.66 * h)) ** 2)
    v = 1 - VIGNETTE * np.clip((r - 0.55) / 0.6, 0, 1) ** 2
    y = srgb(lin(y) * v[..., None])

    out = Image.fromarray(np.uint8(np.clip(y, 0, 1) * 255 + 0.5))
    out = out.filter(ImageFilter.UnsharpMask(radius=1.0, percent=35, threshold=2))  # crisp on phones
    out.save(OUT, quality=95, subsampling=0)
    print("->", OUT.name, out.size)


if __name__ == "__main__":
    main()
