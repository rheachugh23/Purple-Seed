"""Stand the real Ultimate Diet Toy & Small Adult pack (right4paws.com packshot) on the floor
beside Shiro, in Purple Seed's own photo. Nothing is AI-made: the pack is the brand's packshot,
scaled to the room's perspective, colour-matched to its warm light, with a cast shadow, a contact
shadow and a faint reflection on the polished marble. Shiro and the room are not touched.

Usage (from this folder):  python3 -I composite.py
Writes assets/images/shiro-tree-with-pack.jpg (1500x2000, the photo's own size).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PHOTO = HERE / "assets/images/shiro-tree-original.jpg"
PACK = HERE / "../../../brand/references/website/pack-ultimate-diet-toy-small-adult.png"
OUT = HERE / "assets/images/shiro-tree-with-pack.jpg"

# --- The room, read off the photo (1500x2000) -------------------------------------------------
# The phone was level (door and cabinet edges are vertical), about 40 cm off the floor.
# Horizon from Shiro (head top ~37 cm, paws at y 1590) and the door: y ~980. Scale on the floor
# at row y is (y - HORIZON) / CAM_H px per cm.
HORIZON, CAM_H, FOCAL, CX = 980.0, 40.0, 1455.0, 750.0
# Key light: a warm ceiling light front-right. Shiro's shadow runs left and a little back:
# per pixel of object height, (-0.70, -0.26) in the image.
SHADOW_DIR = np.array([-0.70, -0.26])

# --- The pack -----------------------------------------------------------------------------------
BOX_H_CM, BOX_D_CM = 30.0, 9.0       # 2 kg Ultimate Diet box, about 30 cm tall
BASE_Y, LEFT_X = 1400, 390            # front bottom edge; under the tree's lower branches, left of Shiro's shadow
PACK_SOLID = (217, 96, 907, 1112)     # the box front inside the 1200 px packshot (alpha 255)
# Warm, dimmer room light on the pack's cream (243,233,230): it lands just above Shiro's lit
# white chest (177,152,135), with the photo's slightly muted colour.
GAIN_LIN = np.array([0.56, 0.505, 0.42])
DESAT = 0.12
NOISE_SD = 2.2                        # photo grain on flat areas, 0-255 scale


def lin(a):
    return np.power(np.clip(a, 0, 1), 2.2)


def srgb(a):
    return np.power(np.clip(a, 0, 1), 1 / 2.2)


def blur(mask, sigma):
    img = Image.fromarray(np.uint8(np.clip(mask, 0, 1) * 255))
    return np.asarray(img.filter(ImageFilter.GaussianBlur(sigma))).astype(np.float32) / 255


def polygon_mask(size, pts, ss=4):
    w, h = size
    img = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(img).polygon([(x * ss, y * ss) for x, y in pts], fill=255)
    return np.asarray(img.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255


def main():
    rng = np.random.default_rng(1225)
    photo = Image.open(PHOTO).convert("RGB")
    W, H = photo.size
    room = lin(np.asarray(photo).astype(np.float32) / 255)

    # Pack size and place from the perspective.
    s = (BASE_Y - HORIZON) / CAM_H                    # px per cm at the base
    box_h = round(BOX_H_CM * s)
    x0, y0, x1, y1 = PACK_SOLID
    box_w = round(box_h * (x1 - x0) / (y1 - y0))
    L, R, T = LEFT_X, LEFT_X + box_w, BASE_Y - box_h
    z = FOCAL / s                                     # distance to the pack's front, cm
    back = z / (z + BOX_D_CM)                         # scale of the box's back edge

    def to_back(x, y_floor_offset=0.0):
        return CX + (x - CX) * back

    y_back_floor = HORIZON + CAM_H * FOCAL / (z + BOX_D_CM)
    y_back_top = HORIZON + (CAM_H - BOX_H_CM) * FOCAL / (z + BOX_D_CM)

    # Packshot -> premultiplied resize -> room colour.
    pk = Image.open(PACK).convert("RGBA").crop((x0, y0, x1, y1))
    pk = np.asarray(pk).astype(np.float32) / 255
    a = pk[:, :, 3:4]
    pre = Image.fromarray(np.uint8(np.concatenate([pk[:, :, :3] * a, a], 2) * 255), "RGBA")
    pre = pre.resize((box_w, box_h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.8))
    pre = np.asarray(pre).astype(np.float32) / 255
    alpha = pre[:, :, 3]
    rgb = pre[:, :, :3] / np.maximum(alpha[:, :, None], 1e-4)
    gx = np.linspace(0, 1, box_w)[None, :, None]
    gy = np.linspace(0, 1, box_h)[:, None, None]
    shade = (0.92 + 0.10 * gx) * (1.04 - 0.12 * gy)  # key from the right and above
    pack_lin = lin(rgb)
    luma = (pack_lin * np.array([0.2126, 0.7152, 0.0722])).sum(2, keepdims=True)
    pack_lin = (pack_lin * (1 - DESAT) + luma * DESAT) * GAIN_LIN * shade
    pack_lin = lin(srgb(pack_lin) + rng.normal(0, NOISE_SD / 255, pack_lin.shape))

    out = room.copy()

    # 1. Cast shadow: the box's footprint swept along the light direction.
    v = SHADOW_DIR * box_h
    foot = [(L, BASE_Y), (R, BASE_Y), (to_back(R), y_back_floor), (to_back(L), y_back_floor)]
    tops = [(x + v[0] * (1 if i < 2 else back), y + v[1] * (1 if i < 2 else back))
            for i, (x, y) in enumerate(foot)]
    pts = np.array(foot + tops)
    from_hull = _hull(pts)
    m = polygon_mask((W, H), [tuple(p) for p in from_hull])
    near, far = blur(m, 3.0), blur(m, 11.0)
    xx = np.arange(W)[None, :].astype(np.float32)
    t = np.clip((L - xx) / abs(v[0]), 0, 1)           # 0 at the box, 1 at the shadow's far end
    sh = near * (1 - t) + far * t
    depth = (np.array([0.38, 0.34, 0.25])[None, None, :] * (1 - t[..., None] * 0.35)
             + np.array([0.58, 0.54, 0.46])[None, None, :] * (t[..., None] * 0.35))
    out = out * (1 - sh[..., None] * (1 - depth))

    # 2. Contact shadow and a little occlusion just in front of the base.
    yy = np.arange(H)[:, None].astype(np.float32)
    span = np.clip(np.minimum(xx - (L - 6), (R + 6) - xx) / 8, 0, 1)
    below = np.clip(yy - BASE_Y, 0, None)
    contact = np.exp(-(below / 5.0) ** 2) * 0.55 + np.exp(-below / 22.0) * 0.22
    contact = contact * span * (yy >= BASE_Y - 2)
    out = out * (1 - contact[..., None] * 0.75)

    # 3. Reflection in the polished marble: the pack mirrored at the base line, fading fast.
    refl = pack_lin[::-1]
    ra = alpha[::-1]
    rh = min(box_h, H - BASE_Y)
    fade = 0.24 * np.exp(-np.arange(rh) / (0.20 * box_h))
    refl_img = np.zeros((H, W, 3), np.float32)
    refl_a = np.zeros((H, W), np.float32)
    refl_img[BASE_Y:BASE_Y + rh, L:R] = refl[:rh]
    refl_a[BASE_Y:BASE_Y + rh, L:R] = ra[:rh] * fade[:, None]
    for c in range(3):
        refl_img[..., c] = _blur_f(refl_img[..., c] * refl_a, 2.5)
    refl_a = _blur_f(refl_a, 2.5)
    out = out * (1 - refl_a[..., None]) + refl_img

    # 4. The pack itself.
    region = out[T:BASE_Y, L:R]
    out[T:BASE_Y, L:R] = region * (1 - alpha[..., None]) + pack_lin * alpha[..., None]

    # 5. A sliver of the box's top: the camera sits ~10 cm above it.
    top_pts = [(L, T), (R, T), (to_back(R), y_back_top), (to_back(L), y_back_top)]
    tm = polygon_mask((W, H), top_pts)
    tm[T:, :] = 0
    # The tree's lights are just above and behind: the top catches their warm glow.
    top_col = lin(np.array([243, 233, 230]) / 255) * GAIN_LIN * np.array([1.25, 1.08, 0.82])
    out = out * (1 - tm[..., None]) + top_col * tm[..., None]

    Image.fromarray(np.uint8(np.clip(srgb(out), 0, 1) * 255 + 0.5)).save(OUT, quality=95, subsampling=0)
    print(f"pack {box_w}x{box_h} px at x {L}-{R}, y {T}-{BASE_Y}; top sliver {T - y_back_top:.1f} px; -> {OUT.name}")


def _blur_f(a, sigma):
    hi = max(float(a.max()), 1e-6)
    return blur(a / hi, sigma) * hi


def _hull(pts):
    pts = sorted(map(tuple, pts))
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


if __name__ == "__main__":
    main()
