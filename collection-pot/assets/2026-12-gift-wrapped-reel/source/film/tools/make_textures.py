"""Builds the film's textures: the topographic Pot-contour SVGs and the grain tile.

Run from the project root:  python3 tools/make_textures.py
Deterministic: the same output every run.
"""
import math, random
from pathlib import Path

POT = ("M33.4026 0H15.7481C12.1464 0 11.7026 1.20578 10.7315 3.11657C10.2363 4.24328 1.35433 21.4404 "
       "0.550385 23.114C0.0230001 24.0958 -0.0155893 25.2093 0.00370528 26.3031C0.331713 43.5925 12.4423 "
       "52 24.5593 52H24.5914C36.7084 52 48.8254 43.5925 49.147 26.3031C49.1663 25.2093 49.1277 24.0892 "
       "48.6003 23.114C47.7964 21.4339 38.9209 4.23669 38.4192 3.11657C37.4416 1.19919 36.9978 0 33.4026 0Z")
GOLD = "#F9B910"
TINTS = {"leaving": "#78DEC2", "birthday": "#F0ABD1", "none": GOLD}

def contours(name, cx, cy, first_w, step_w, rings, tint="none", drift=(60, 40), tilt=4.0,
             stroke=3.0, w=1080, h=1920, fade=(1.0, 0.28), seed=1):
    rnd = random.Random(seed)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">']
    for i in range(rings):
        rw = first_w + i * step_w                      # ring width in px
        s = rw / 50.0                                  # pot path is 50 x 52
        ox = cx + drift[0] * math.sin(i * 0.55 + seed)  # terrain-like drift of each ring's centre
        oy = cy + drift[1] * math.cos(i * 0.42 + seed)
        rot = tilt * math.sin(i * 0.8 + seed) + rnd.uniform(-1, 1)
        colour = TINTS[tint] if (tint != "none" and i % 3 == 1) else GOLD
        a = fade[0] + (fade[1] - fade[0]) * (i / max(1, rings - 1))
        sw = stroke / s                                # keep the stroke constant on screen
        out.append(f'<g id="ring-{i}" transform="translate({ox:.1f} {oy:.1f}) rotate({rot:.2f}) scale({s:.4f}) translate(-25 -26)">'
                   f'<path d="{POT}" stroke="{colour}" stroke-opacity="{a:.3f}" stroke-width="{sw:.4f}"/></g>')
    out.append("</svg>")
    Path(f"assets/contours/{name}.svg").write_text("\n".join(out))

Path("assets/contours").mkdir(parents=True, exist_ok=True)
# 1 Intro: rings radiate from the Pot in the middle of the frame.
contours("intro", 540, 815, 360, 150, 18, tint="none", drift=(26, 18), seed=2)
# 3 Dan's Pot: terrain rising from bottom right, gold + turquoise.
contours("leaving", 860, 1560, 260, 120, 18, tint="leaving", drift=(70, 50), seed=5)
# 5 Quiz: big rings whose arcs frame the top and bottom of the frame.
contours("quiz-top", 540, -520, 900, 110, 9, tint="none", drift=(40, 20), seed=7)
contours("quiz-bottom", 540, 2380, 900, 110, 9, tint="none", drift=(40, 20), seed=9)

# Grain: a 512 px tile of mid-grey noise, used at low opacity with an overlay blend.
from PIL import Image
rnd = random.Random(42)
img = Image.new("L", (512, 512))
img.putdata([max(0, min(255, int(rnd.gauss(128, 38)))) for _ in range(512 * 512)])
Path("assets/textures").mkdir(parents=True, exist_ok=True)
img.save("assets/textures/grain.png")
print("textures written")
