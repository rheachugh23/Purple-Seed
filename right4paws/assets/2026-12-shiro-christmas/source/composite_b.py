"""Option B: Shiro and the pack in a nicer room. The room is a Higgsfield plate (../higgsfield/,
prompt and log in PROMPTS.md). Shiro is the cut-out from the owner's photo (cutout_shiro.py) and the
pack is the brand's packshot: neither is AI-made. Both are scaled to the plate's perspective, toned to
its light, and cast shadows the way the presents in the plate do.

v2 (feedback, 18 Dec 2026: "shiro and the box are placed unnaturally. Add shadows and make it look
natural"):
- The plate is mirrored. Its light came from the left, Shiro's (in the photo) from the right; mirrored,
  the room's light comes from the front right, as on Shiro. Shiro is never mirrored: the markings stay.
- Shiro was much brighter than anything upright in the room. Upright surfaces here face away from the
  high light and sit well below the rug: the white present's front reads 0.26 (linear luminance), the
  rug 0.41. Shiro comes down to that level, warmed to the presents' colour, and the hard photo light is
  softened a little (a gentle tone curve), as the room's light is soft.
- Shadows are cast, not painted: Shiro (as a thick card) and the box (as a box) are projected onto the
  floor from a front-right light 45 degrees up, layer by layer by height, each layer softer the higher it
  is, as a soft lamp's shadow is. Under that, a narrow dark contact line and a short occlusion where each
  meets the rug, like those under the presents.
- The rug's pile covers the bottom edge of the paws and the box a little.

Usage (from this folder):  python3 -I composite_b.py
Writes assets/images/option-b-photo-1080x1350.jpg (what index-b.html shows, at 1:1)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from composite import blur, lin, polygon_mask, srgb  # noqa: E402
PLATE = HERE / "../higgsfield/plate-1-living-room.png"
SHIRO = HERE / "assets/images/shiro-cutout.png"
PACK = HERE / "../../../brand/references/website/pack-ultimate-diet-toy-small-adult.png"
OUT = HERE / "assets/images/option-b-photo-1080x1350.jpg"
W, H = 1080, 1350
LUM = np.array([0.2126, 0.7152, 0.0722])

# The plate's perspective at 1080x1350: a level camera ~50 cm up, horizon at row 630 (from the floor
# lamp, ~150 cm, and the presents). Floor scale at row y: (y - HORIZON) / CAM_H px per cm.
HORIZON, CAM_H, FOCAL, CX = 630.0, 50.0, 1050.0, 540.0

# The light (after mirroring): soft, from the front right, 45 degrees up, 50 degrees off the camera axis.
# A point h cm up casts its shadow h * (DX, DZ) cm away on the floor: to the left and back.
ELEV, AZIM = np.radians(45), np.radians(50)
DX, DZ = -np.sin(AZIM) / np.tan(ELEV), np.cos(AZIM) / np.tan(ELEV)
SHADOW = 0.80          # darkening of the rug in full shadow (the presents' shadows reach ~0.75)
TINT = np.array([0.96, 1.0, 1.03])   # shadow side gets only the warm ambient: a touch less red

# Upright white surfaces in this light: the white present's front face (plate, sRGB).
GIFT_RGB = np.array([160, 132, 109]) / 255

# Shiro: head top ~37 cm when sitting. Sits on the rug just right of the frame's centre, in front of the
# presents. Tone: brightest fur (90th percentile) a little above the present's front, being nearer the
# light; contrast eased with a gentle curve.
SHIRO_BASE, SHIRO_CX, SHIRO_CM, SHIRO_DEPTH_CM = 1092, 528, 37.0, 22.0
SHIRO_P90, SHIRO_CURVE = 0.33, 0.84

# The pack (2 kg box, ~30 cm): on the rug at Shiro's right, a little further back, in the light.
PACK_BASE, PACK_LEFT, BOX_H_CM, BOX_D_CM = 1046, 688, 30.0, 9.0
PACK_SOLID = (217, 96, 907, 1112)
PACK_GAIN = np.array([0.42, 0.305, 0.20])   # its cream lands a touch above the white present's front
DESAT = 0.10

GRAIN = 2.0


def gauss(a, r):
    hi = max(float(a.max()), 1e-6)
    return blur(a / hi, r) * hi if r > 0.3 else a


def to_image(X, Z):
    """Floor point (X cm right of the axis, Z cm deep) to image (x, y)."""
    return CX + X * FOCAL / Z, HORIZON + CAM_H * FOCAL / Z


def depth_at(y):
    return CAM_H * FOCAL / (y - HORIZON)


def cast(X, Z, h, bins=(0, 3, 7, 12, 18, 25, 33, 45)):
    """Shadow of 3D points (X, Z on the floor under them, h cm up) on the floor, as darkness 0..1.
    Each height band is splatted, filled, and blurred by the soft light's penumbra at that height."""
    out = np.zeros((H, W), np.float32)
    Xs, Zs = X + h * DX, Z + h * DZ
    xs, ys = to_image(Xs, Zs)
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (h >= lo) & (h < hi)
        if not m.any():
            continue
        grid = np.zeros((H, W), np.float32)
        xi, yi = np.round(xs[m]).astype(int), np.round(ys[m]).astype(int)
        ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
        grid[yi[ok], xi[ok]] = 1
        grid = np.asarray(Image.fromarray(grid).filter(ImageFilter.MaxFilter(5)))
        hm = 0.5 * (lo + hi)
        z_mid = float(np.median(Zs[m]))
        sigma = (0.35 + 0.085 * hm) * FOCAL / z_mid           # penumbra in cm, to px at that depth
        out = np.maximum(out, gauss(grid, sigma) * (1 - 0.25 * hm / 45))
    return np.clip(out, 0, 1)


def main():
    rng = np.random.default_rng(2512)
    plate = ImageOps.mirror(Image.open(PLATE).convert("RGB")).resize((W, H), Image.LANCZOS)
    room = lin(np.asarray(plate).astype(np.float32) / 255)
    out = room.copy()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # The rug's pile: bright tufts as 0..1, to let the pile stand over the bottom edges.
    pl = (room * LUM).sum(2)
    pile = np.clip((pl - gauss(pl, 3)) / 0.06 + 0.5, 0, 1)

    # ---- Shiro: size, place, tone -------------------------------------------------------------
    cut = Image.open(SHIRO).convert("RGBA")
    sh_h = round(SHIRO_CM * (SHIRO_BASE - HORIZON) / CAM_H)
    sh_w = round(cut.width * sh_h / cut.height)
    cut = np.asarray(cut.resize((sh_w, sh_h), Image.LANCZOS)).astype(np.float32) / 255
    sa = cut[..., 3]
    c = lin(cut[..., :3])
    y = (c * LUM).sum(2)
    ratio = c / np.maximum(y, 1e-4)[..., None]
    solid = sa > 0.95
    hi = solid & (y > np.percentile(y[solid], 85))
    white_ratio = c[hi].mean(0) / y[hi].mean()
    gift = lin(GIFT_RGB)
    warm = (gift / (gift * LUM).sum()) / white_ratio
    y2 = y ** SHIRO_CURVE
    y2 *= SHIRO_P90 / np.percentile(y2[solid], 90)
    s_rgb = y2[..., None] * ratio * warm
    sx0, sy0 = SHIRO_CX - sh_w // 2, SHIRO_BASE - sh_h
    S = np.zeros((H, W), np.float32)
    S[sy0:sy0 + sh_h, sx0:sx0 + sh_w] = sa

    # Where Shiro meets the floor: the lowest point of each column, and the local lower envelope (the
    # floor line under the paws and rump, bridging the gaps between legs).
    cols = np.where(S.max(0) > 0.5)[0]
    bottom = np.full(W, -1, np.int32)
    for x in cols:
        bottom[x] = np.where(S[:, x] > 0.5)[0].max()
    env = bottom.copy()
    for x in cols:
        lo, hi_ = max(x - 70, 0), min(x + 71, W)
        env[x] = bottom[lo:hi_].max()
    touch = np.zeros(W, np.float32)
    touch[cols] = np.clip(1 - (env[cols] - bottom[cols]) / 25.0, 0, 1)

    # Shiro's shadow: every pixel as a point above its column's floor line, extruded back over the body's
    # depth, so it casts like a solid dog and not a flat card.
    py, px = np.where(S > 0.5)
    e = env[px].astype(np.float32)
    Zb = depth_at(e)
    hgt = (e - py) * CAM_H / (e - HORIZON)
    Xb = (px - CX) * Zb / FOCAL
    layers = [(Xb, Zb + d, hgt) for d in np.linspace(0, SHIRO_DEPTH_CM, 5)]
    shade_shiro = cast(*(np.concatenate(v) for v in zip(*layers)))

    # Contact: a narrow dark line where paws and rump touch, and a short occlusion around it.
    rim = np.zeros((H, W), np.float32)
    occ = np.zeros((H, W), np.float32)
    for x in cols:
        b = bottom[x]
        ys = np.arange(max(b - 8, 0), min(b + 30, H))
        rim[ys, x] = touch[x] * np.exp(-((ys - b - 1) / 3.0) ** 2)
        occ[ys, x] = (0.3 + 0.7 * touch[x]) * np.exp(-np.clip(ys - b, 0, None) / 9.0)
    contact_shiro = np.clip(gauss(rim, 1.6) * 0.85 + gauss(occ, 7) * 0.55, 0, 1)

    # ---- Pack: size, place, tone --------------------------------------------------------------
    s = (PACK_BASE - HORIZON) / CAM_H
    box_h = round(BOX_H_CM * s)
    x0, y0, x1, y1 = PACK_SOLID
    box_w = round(box_h * (x1 - x0) / (y1 - y0))
    L, R, T = PACK_LEFT, PACK_LEFT + box_w, PACK_BASE - box_h
    z = FOCAL / s
    back = z / (z + BOX_D_CM)
    y_back_top = HORIZON + (CAM_H - BOX_H_CM) * FOCAL / (z + BOX_D_CM)
    pk = Image.open(PACK).convert("RGBA").crop((x0, y0, x1, y1))
    pk = np.asarray(pk).astype(np.float32) / 255
    pre = Image.fromarray(np.uint8(np.concatenate([pk[..., :3] * pk[..., 3:], pk[..., 3:]], 2) * 255), "RGBA")
    pre = np.asarray(pre.resize((box_w, box_h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32) / 255
    pa = pre[..., 3]
    p_rgb = lin(pre[..., :3] / np.maximum(pa[..., None], 1e-4))
    luma = (p_rgb * LUM).sum(2, keepdims=True)
    gx = np.linspace(0, 1, box_w)[None, :, None]
    gy = np.linspace(0, 1, box_h)[:, None, None]
    # Lit from the front right and above: brighter to the right and the top; the foot of the box is in
    # the rug's occlusion.
    light = (0.90 + 0.14 * gx) * (1.05 - 0.10 * gy) * (1 - 0.22 * np.clip((gy - 0.86) / 0.14, 0, 1) ** 1.5)
    p_rgb = (p_rgb * (1 - DESAT) + luma * DESAT) * PACK_GAIN * light

    # The box's shadow: a solid 30 x 9 cm block of points.
    Xl, Xr = (L - CX) * z / FOCAL, (R - CX) * z / FOCAL
    gX, gZ, gh = np.meshgrid(np.linspace(Xl, Xr, 60), np.linspace(z, z + BOX_D_CM, 8),
                             np.linspace(0, BOX_H_CM, 80), indexing="ij")
    shade_pack = cast(gX.ravel(), gZ.ravel(), gh.ravel())
    below = yy - PACK_BASE
    span = np.clip(np.minimum(xx - (L - 4), (R + 4) - xx) / 6, 0, 1)
    contact_pack = (np.exp(-((below - 1) / 3.0) ** 2) * 0.85 * (below > -3)
                    + np.exp(-np.clip(below, 0, None) / 9.0) * 0.5 * (below >= 0)) * span
    contact_pack = gauss(contact_pack, 1.2)

    # ---- Shade the rug, then layer the pack, then Shiro in front -----------------------------------
    dark = np.clip(np.maximum(np.maximum(shade_shiro, shade_pack) * SHADOW,
                              np.maximum(contact_shiro, contact_pack) * 0.88), 0, 0.90)
    out = out * (1 - dark[..., None] * TINT)

    # The pack's foot sits into the pile: the tufts stand over its last few rows.
    sink = np.clip((np.arange(box_h)[:, None] - (box_h - 4)) / 4.0, 0, 1) * pile[T:PACK_BASE, L:R]
    pa_f = pa * (1 - 0.7 * sink)
    region = out[T:PACK_BASE, L:R]
    out[T:PACK_BASE, L:R] = region * (1 - pa_f[..., None]) + p_rgb * pa_f[..., None]
    # Top face (the camera is ~20 cm above it): the pack's plain cream, lit from above.
    top_pts = [(L, T), (R, T), (CX + (R - CX) * back, y_back_top), (CX + (L - CX) * back, y_back_top)]
    tm = polygon_mask((W, H), top_pts)
    tm[T:, :] = 0
    top_col = lin(np.array([243, 233, 230]) / 255) * PACK_GAIN * 1.35
    out = out * (1 - tm[..., None]) + top_col * tm[..., None]

    # Shiro: the paws and rump sit into the pile in the same way.
    rows = sy0 + np.arange(sh_h)[:, None]
    near = np.clip(1 - (env[sx0:sx0 + sh_w][None, :] - rows) / 5.0, 0, 1)
    sa_f = sa * (1 - 0.65 * near * pile[sy0:SHIRO_BASE, sx0:sx0 + sh_w])
    region = out[sy0:SHIRO_BASE, sx0:sx0 + sh_w]
    out[sy0:SHIRO_BASE, sx0:sx0 + sh_w] = region * (1 - sa_f[..., None]) + s_rgb * sa_f[..., None]

    # One grain over everything, so the photo, the packshot and the plate read as one picture.
    y = srgb(out) + rng.normal(0, GRAIN / 255, out.shape)
    Image.fromarray(np.uint8(np.clip(y, 0, 1) * 255 + 0.5)).save(OUT, quality=95, subsampling=0)
    print(f"Shiro {sh_w}x{sh_h} at x {sx0}-{sx0 + sh_w}, y {sy0}-{SHIRO_BASE}; "
          f"pack {box_w}x{box_h} at x {L}-{R}, y {T}-{PACK_BASE} -> {OUT.name}")


if __name__ == "__main__":
    main()
