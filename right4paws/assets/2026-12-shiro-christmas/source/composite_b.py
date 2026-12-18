"""Option B: Shiro and the pack in a nicer room. The room is a Higgsfield plate (../higgsfield/,
prompt and log in PROMPTS.md). Shiro is the cut-out from Purple Seed's photo (cutout_shiro.py) and the
pack is the brand's packshot: neither is AI-made. Both are scaled to the plate's perspective, matched to
its soft, warm front light, and given soft contact shadows on the matte wool rug.

Usage (from this folder):  python3 -I composite_b.py
Writes assets/images/option-b-photo-1080x1350.jpg (what index-b.html shows, at 1:1)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from composite import blur, lin, polygon_mask, srgb  # noqa: E402
PLATE = HERE / "../higgsfield/plate-1-living-room.png"
SHIRO = HERE / "assets/images/shiro-cutout.png"
PACK = HERE / "../../../brand/references/website/pack-ultimate-diet-toy-small-adult.png"
OUT = HERE / "assets/images/option-b-photo-1080x1350.jpg"
W, H = 1080, 1350

# The plate's perspective at 1080x1350: a level camera ~50 cm up, horizon at row 630 (from the floor
# lamp, ~150 cm, and the gifts, ~20 cm). Floor scale at row y: (y - HORIZON) / CAM_H px per cm.
HORIZON, CAM_H, FOCAL, CX = 630.0, 50.0, 1050.0, 540.0

# Shiro: head top ~37 cm when sitting. Front paws on the rug at row 1170, in front of the white gift.
SHIRO_BASE, SHIRO_CX, SHIRO_CM = 1170, 772, 37.0
# The room is warm and dim: the plate's white gift paper reads (150,122,98). Shiro comes down and warms
# to sit in it (linear gains), still a little brighter than the gift, being nearer the light.
SHIRO_GAIN = np.array([0.80, 0.69, 0.54])

# The pack (2 kg box, ~30 cm): on the rug at Shiro's side, a hand's width to the left and a little
# further back, so the two read as one group. Near the frame's centre line, so it faces the camera.
PACK_BASE, PACK_RIGHT, BOX_H_CM, BOX_D_CM = 1112, 612, 30.0, 9.0
PACK_SOLID = (217, 96, 907, 1112)
PACK_GAIN = np.array([0.40, 0.29, 0.19])    # its cream lands just above the white gift paper
DESAT = 0.10

GRAIN = 2.0


def gauss(a, r):
    hi = max(float(a.max()), 1e-6)
    return blur(a / hi, r) * hi


def main():
    rng = np.random.default_rng(2512)
    room = lin(np.asarray(Image.open(PLATE).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32) / 255)
    out = room.copy()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

    # ---- Shiro: size and place --------------------------------------------------------------
    cut = Image.open(SHIRO).convert("RGBA")
    sh_h = round(SHIRO_CM * (SHIRO_BASE - HORIZON) / CAM_H)
    sh_w = round(cut.width * sh_h / cut.height)
    cut = np.asarray(cut.resize((sh_w, sh_h), Image.LANCZOS)).astype(np.float32) / 255
    sa = cut[..., 3]
    s_rgb = lin(cut[..., :3]) * SHIRO_GAIN
    sx0, sy0 = SHIRO_CX - sh_w // 2, SHIRO_BASE - sh_h
    S = np.zeros((H, W), np.float32)
    S[sy0:sy0 + sh_h, sx0:sx0 + sh_w] = sa

    # ---- Pack: size and place -----------------------------------------------------------------
    s = (PACK_BASE - HORIZON) / CAM_H
    box_h = round(BOX_H_CM * s)
    x0, y0, x1, y1 = PACK_SOLID
    box_w = round(box_h * (x1 - x0) / (y1 - y0))
    L, R, T = PACK_RIGHT - box_w, PACK_RIGHT, PACK_BASE - box_h
    z = FOCAL / s
    back = z / (z + BOX_D_CM)
    y_back_top = HORIZON + (CAM_H - BOX_H_CM) * FOCAL / (z + BOX_D_CM)
    pk = Image.open(PACK).convert("RGBA").crop((x0, y0, x1, y1))
    pk = np.asarray(pk).astype(np.float32) / 255
    pre = Image.fromarray(np.uint8(np.concatenate([pk[..., :3] * pk[..., 3:], pk[..., 3:]], 2) * 255), "RGBA")
    pre = np.asarray(pre.resize((box_w, box_h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255
    pa = pre[..., 3]
    p_rgb = lin(pre[..., :3] / np.maximum(pa[..., None], 1e-4))
    luma = (p_rgb * np.array([0.2126, 0.7152, 0.0722])).sum(2, keepdims=True)
    gx = np.linspace(0, 1, box_w)[None, :, None]
    gy = np.linspace(0, 1, box_h)[:, None, None]
    p_rgb = (p_rgb * (1 - DESAT) + luma * DESAT) * PACK_GAIN * (0.96 + 0.06 * gx) * (1.04 - 0.10 * gy)

    # ---- Shadows on the rug: soft, from the soft front light ------------------------------------
    # Shiro sits: the front paws touch the rug lowest in the frame, the rump higher up (further back).
    # A contact shadow runs under the whole underside, strongest where it rests on the rug (the lowest
    # points of the outline), with a softer occlusion around it and a faint shadow laid back behind.
    cols = np.where(S.max(0) > 0.5)[0]
    bottom = np.full(W, -1, np.int32)
    for x in cols:
        bottom[x] = np.where(S[:, x] > 0.5)[0].max()
    env = bottom.copy()
    for x in cols:                                   # local lower envelope of the outline
        lo, hi = max(x - 45, 0), min(x + 46, W)
        env[x] = bottom[lo:hi].max()
    touch = np.zeros(W, np.float32)
    touch[cols] = np.clip(1 - (env[cols] - bottom[cols]) / 30.0, 0, 1)
    rim = np.zeros((H, W), np.float32)
    occ = np.zeros((H, W), np.float32)
    for x in cols:
        b = bottom[x]
        ys = np.arange(max(b - 10, 0), min(b + 30, H))
        rim[ys, x] = touch[x] * np.exp(-((ys - b - 1) / 4.5) ** 2)
        occ[ys, x] = (0.35 + 0.65 * touch[x]) * np.exp(-np.clip(ys - b, 0, None) / 12.0)
    contact = gauss(rim, 2.5) * 0.85 + gauss(occ, 9) * 0.45
    flat = np.zeros((H, W), np.float32)
    for j in range(sh_h):                            # the silhouette laid flat behind, a little left
        yd = int(round(SHIRO_BASE - (SHIRO_BASE - (sy0 + j)) * 0.20))
        if 0 <= yd < H:
            xs = sx0 - int((sy0 + sh_h - (sy0 + j)) * 0.10)
            lo, hi = max(xs, 0), min(xs + sh_w, W)
            flat[yd, lo:hi] = np.maximum(flat[yd, lo:hi], sa[j][lo - xs:hi - xs])
    cast = gauss(flat, 12) * 0.40
    shade = np.clip(contact + cast, 0, 0.85) * (1 - S)
    out = out * (1 - shade[..., None] * np.array([0.62, 0.66, 0.72]))

    # Pack: contact line and occlusion in front of the base, a soft shadow to the back-left.
    span = np.clip(np.minimum(xx - (L - 6), (R + 6) - xx) / 10, 0, 1)
    below = np.clip(yy - PACK_BASE, 0, None)
    p_contact = (np.exp(-(below / 4.0) ** 2) * 0.80 + np.exp(-below / 16.0) * 0.42) * span * (yy >= PACK_BASE - 2)
    back_sh = polygon_mask((W, H), [(L, PACK_BASE), (R, PACK_BASE), (R - 30, PACK_BASE - 26), (L - 60, PACK_BASE - 26)])
    p_shade = np.clip(p_contact + gauss(back_sh, 10) * 0.45, 0, 0.85)
    out = out * (1 - p_shade[..., None] * np.array([0.62, 0.66, 0.72]))

    # ---- Layer the pack, then Shiro in front -------------------------------------------------
    region = out[T:PACK_BASE, L:R]
    out[T:PACK_BASE, L:R] = region * (1 - pa[..., None]) + p_rgb * pa[..., None]
    top_pts = [(L, T), (R, T), (CX + (R - CX) * back, y_back_top), (CX + (L - CX) * back, y_back_top)]
    tm = polygon_mask((W, H), top_pts)
    tm[T:, :] = 0
    top_col = lin(np.array([243, 233, 230]) / 255) * PACK_GAIN * 1.12
    out = out * (1 - tm[..., None]) + top_col * tm[..., None]

    # Shiro's paws sit into the rug's pile: soften the bottom few pixels of the matte.
    fade = np.clip((SHIRO_BASE - (sy0 + np.arange(sh_h))) / 5.0, 0.35, 1)[:, None]
    sa_f = sa * fade
    region = out[sy0:SHIRO_BASE, sx0:sx0 + sh_w]
    out[sy0:SHIRO_BASE, sx0:sx0 + sh_w] = region * (1 - sa_f[..., None]) + s_rgb * sa_f[..., None]

    # One grain over everything, so the photo, the packshot and the plate read as one picture.
    y = srgb(out) + rng.normal(0, GRAIN / 255, out.shape)
    Image.fromarray(np.uint8(np.clip(y, 0, 1) * 255 + 0.5)).save(OUT, quality=95, subsampling=0)
    print(f"Shiro {sh_w}x{sh_h} at x {sx0}-{sx0 + sh_w}, y {sy0}-{SHIRO_BASE}; "
          f"pack {box_w}x{box_h} at x {L}-{R}, y {T}-{PACK_BASE} -> {OUT.name}")


if __name__ == "__main__":
    main()
