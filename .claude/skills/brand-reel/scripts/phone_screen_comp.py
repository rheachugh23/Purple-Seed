#!/usr/bin/env python3
"""Place a real product screenshot, or a screen recording, onto a green-screen phone in a locked-off plate.

    python3 phone_screen_comp.py --plate plate.mp4 --screen screen.png --seed 540,1035 --out plate-comp.mp4
        [--probe-time 0.5] [--tint 0.97,0.93,0.86] [--margin 16] [--crf 15]
    python3 phone_screen_comp.py --plate plate.mp4 --screen-video screen.mp4 --seed 540,1035 --out plate-comp.mp4

- --screen-video: a screen that changes over time (e.g. a chat filling up), rendered at the plate's frame rate.
  Frame n of the screen goes onto frame n of the plate; when the screen video ends, its last frame holds.

- --seed: any pixel inside the green screen (x,y) on the probe frame.
- The green region connected to the seed is found, its four corners fitted, and the screenshot is
  perspective-warped into that quad. Green is keyed only inside the phone's box, so hands in front stay
  in front. The key is additive: the backing green (measured on the probe frame) is subtracted from each
  part-green pixel before the screen is added, so motion-blurred and soft finger edges show the screen
  through them instead of an olive fringe. --key-low is the green excess
  (g - max(r, b)) below which a pixel counts as fully foreground; --key-high (0 = auto, 85% of the
  backing's excess) is where it counts as fully screen. Skin sits well below zero excess, so a soft
  edge of a hand reads near zero: inside the screen and within --edge-px of clear green, --edge-low
  (the foreground's excess, about -40 for skin) is used instead, which keys those edges in proportion.
  The bezel and anything away from the green keep the strict --key-low. Leftover spill is held to
  max(r, b) on the bezel and to the mean of r and b over the screen. --tint multiplies the screen's RGB to sit it in
  the plate's light (1,1,1 = untouched).
Needs numpy, Pillow and ffmpeg/ffprobe on PATH. The phone must not move during the take.
"""
import argparse, json, subprocess, sys
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height,r_frame_rate", "-of", "json", path])
    s = json.loads(out)["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den), s["r_frame_rate"]


def frame_at(path, t, W, H):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(int)


def green_region(a, seed):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (g > 100) & (g > r + 35) & (g > b + 35)
    x, y = seed
    if not m[y, x]:
        sys.exit(f"seed {seed} is not on the green screen (rgb {a[y, x].tolist()}); pick a point inside it")
    H, W = m.shape
    seen = np.zeros_like(m)
    q = deque([(y, x)])
    seen[y, x] = True
    while q:
        cy, cx = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < H and 0 <= nx < W and m[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True
                q.append((ny, nx))
    return seen


def corners(mask, grow=1):
    """Fit a straight line to each edge (ignoring the rounded corners) and intersect them."""
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    rows = np.arange(int(y0 + 0.2 * (y1 - y0)), int(y1 - 0.2 * (y1 - y0)))
    w = x1 - x0  # top/bottom edges from the side bands only, so a notch or home bar doesn't bend the fit
    cols = np.concatenate([np.arange(int(x0 + 0.12 * w), int(x0 + 0.32 * w)), np.arange(int(x1 - 0.32 * w), int(x1 - 0.12 * w))])
    left = np.array([np.where(mask[r])[0].min() for r in rows])
    right = np.array([np.where(mask[r])[0].max() for r in rows])
    top = np.array([np.where(mask[:, c])[0].min() for c in cols])
    bottom = np.array([np.where(mask[:, c])[0].max() for c in cols])
    lx = np.polyfit(rows, left - grow, 1)      # x = a*y + b
    rx = np.polyfit(rows, right + grow, 1)
    ty = np.polyfit(cols, top - grow, 1)       # y = c*x + d
    by = np.polyfit(cols, bottom + grow, 1)

    def meet(xl, yl):
        a, b = xl
        c, d = yl
        y = (c * b + d) / (1 - c * a)
        return (int(round(a * y + b)), int(round(y)))

    quad = [meet(lx, ty), meet(rx, ty), meet(rx, by), meet(lx, by)]
    return quad, (x0, y0, x1, y1)


def persp_coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plate", required=True)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--screen", help="a still screenshot")
    src.add_argument("--screen-video", help="a screen video, same fps as the plate")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", required=True, help="x,y inside the green screen")
    ap.add_argument("--probe-time", type=float, default=0.5)
    ap.add_argument("--tint", default="0.97,0.93,0.86")
    ap.add_argument("--margin", type=int, default=16)
    ap.add_argument("--crf", type=int, default=15)
    ap.add_argument("--key-low", type=float, default=8)
    ap.add_argument("--key-high", type=float, default=0, help="0 = auto from the backing green")
    ap.add_argument("--edge-low", type=float, default=-40, help="foreground excess at soft edges over the screen")
    ap.add_argument("--edge-px", type=int, default=7, help="how far from clear green a soft edge can be")
    a = ap.parse_args()

    W, H, fps, rate = probe(a.plate)
    seed = tuple(int(v) for v in a.seed.split(","))
    probe_frame = frame_at(a.plate, a.probe_time, W, H)
    mask = green_region(probe_frame, seed)
    quad, (x0, y0, x1, y1) = corners(mask)
    backing = np.median(probe_frame[mask], axis=0).astype(np.float32)   # the screen's green, r g b
    excess = float(backing[1] - max(backing[0], backing[2]))
    key_high = a.key_high or 0.85 * excess
    print("screen quad TL,TR,BR,BL:", quad, "green px:", int(mask.sum()), "backing rgb:", backing.round().tolist(),
          f"key {a.key_low:.0f}..{key_high:.0f}")
    X0, Y0 = max(0, x0 - a.margin), max(0, y0 - a.margin)
    X1, Y1 = min(W, x1 + a.margin + 1), min(H, y1 + a.margin + 1)

    tint = np.array([float(v) for v in a.tint.split(",")], np.float32)
    # the screen itself, 2 px in from the bezel: soft edges are only keyed in proportion here
    inner = Image.new("L", (X1 - X0, Y1 - Y0), 0)
    ImageDraw.Draw(inner).polygon([(x - X0, y - Y0) for x, y in quad], fill=255)
    inner = np.asarray(inner.filter(ImageFilter.MinFilter(5))) > 127
    local = [(x - X0, y - Y0) for x, y in quad]          # warp straight into the phone's box

    def warp(img):
        sw, sh = img.size
        out = img.transform((X1 - X0, Y1 - Y0), Image.PERSPECTIVE, persp_coeffs(local, [(0, 0), (sw, 0), (sw, sh), (0, sh)]),
                            Image.BICUBIC).filter(ImageFilter.GaussianBlur(0.6))
        return np.asarray(out).astype(np.float32) * tint

    sdec = None
    if a.screen_video:
        SW, SH, _, _ = probe(a.screen_video)
        sdec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.screen_video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                stdout=subprocess.PIPE)
        wbox = None
    else:
        wbox = warp(Image.open(a.screen).convert("RGB"))

    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.plate, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", rate, "-i", "-", "-c:v", "libx264", "-crf", str(a.crf), "-preset", "slow",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    n = 0
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        if sdec is not None:
            sbuf = sdec.stdout.read(SW * SH * 3)
            if len(sbuf) == SW * SH * 3:                  # else the last screen frame holds
                wbox = warp(Image.frombuffer("RGB", (SW, SH), sbuf, "raw", "RGB", 0, 1))
        box = f[Y0:Y1, X0:X1].astype(np.float32)
        r, g, b = box[..., 0], box[..., 1], box[..., 2]
        d = g - np.maximum(r, b)
        clear = Image.fromarray(((d > 0.4 * excess) * 255).astype(np.uint8))
        near = np.asarray(clear.filter(ImageFilter.MaxFilter(2 * a.edge_px + 1))) > 127
        low = np.where(inner & near, a.edge_low, a.key_low)
        k = np.clip((d - low) / (key_high - low), 0, 1)[..., None]
        fg = np.maximum(box - k * backing, 0)                     # unmix: what is left of the hand or bezel
        # clamp leftover spill: to max(r, b) on the bezel and table, harder (mean of r and b) over the screen,
        # where a blurred hand over green otherwise comes out olive
        cap = np.where(inner, (fg[..., 0] + fg[..., 2]) / 2, np.maximum(fg[..., 0], fg[..., 2]))
        fg[..., 1] = np.minimum(fg[..., 1], cap)
        f[Y0:Y1, X0:X1] = np.clip(fg + wbox * k, 0, 255).astype(np.uint8)
        enc.stdin.write(f.tobytes())
        n += 1
    enc.stdin.close()
    enc.wait()
    dec.wait()
    if sdec is not None:
        sdec.stdout.close()
        sdec.wait()
    print(f"wrote {a.out}: {n} frames at {fps:.3f} fps")


if __name__ == "__main__":
    main()
