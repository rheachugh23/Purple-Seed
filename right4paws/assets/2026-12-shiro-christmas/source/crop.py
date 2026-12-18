"""Crop the composite to the post's 4:5 frame. The photo keeps its own colours: no grade.
(A brighter grade with a glow and vignette was tried in v2; the original colours were preferred.)

Reads  assets/images/shiro-tree-with-pack.jpg (1500x2000, from composite.py)
Writes assets/images/post-photo-1080x1350.jpg (what index.html shows, at 1:1)

Crop: x 70-1500 (drops the dining chair at the left edge), y 0-1788 (keeps the tree's star), to 1080x1350.

Usage (from this folder):  python3 -I crop.py
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "assets/images/shiro-tree-with-pack.jpg"
OUT = HERE / "assets/images/post-photo-1080x1350.jpg"

CROP = (70, 0, 1500, 1788)        # 1430 x 1788 = 4:5
SIZE = (1080, 1350)


def main():
    im = Image.open(SRC).convert("RGB").crop(CROP).resize(SIZE, Image.LANCZOS)
    im.save(OUT, quality=95, subsampling=0)
    print("->", OUT.name, im.size)


if __name__ == "__main__":
    main()
