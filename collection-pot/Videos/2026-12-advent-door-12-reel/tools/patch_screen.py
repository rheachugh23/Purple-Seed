# Screen fix v2: patch the finished Door 12 cut so the phone shows the new message wall, and nothing else changes.
#   python3 tools/patch_screen.py project/source-cut/door-12_twixmas-open-the-pot_1080x1920.mp4 <comp.mp4> \
#       higgsfield/comp/plate-1-quads.json export/advent-door-12-reel_1080x1920.mp4 --encode     (YOFF=1 in the env)
#   ... <out_dir> --masks-only 15,29,156                                                        stills + masks to check
# <comp.mp4> is the plate keyed with the wall (phone_screen_comp.py --track, see ../README.md). For each cut frame:
# the plate frame it shows (pj, fitted by match_frames.py), the plate-to-film transform (identity, then the 1.7x
# punch-in from 1.6 s), the screen quad dilated a little, cut by the door window in the sting and by My Pots' edge in
# the push; the new pixels go into the cut's own YUV, so every other pixel and the audio stay the cut's.
import cv2, numpy as np, json, subprocess, sys, os
CUT, COMP, QJ, OUT = sys.argv[1:5]
ONLY = [int(x) for x in sys.argv[6].split(",")] if len(sys.argv) > 6 and sys.argv[5] == "--masks-only" else None
ENCODE = len(sys.argv) > 5 and sys.argv[5] == "--encode"
if not ENCODE: os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
F0, F1 = 12, 161
Q = json.load(open(QJ))["quads"]
def frames(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
cut = frames(CUT); comp = frames(COMP)
YOFF = float(os.environ.get("YOFF", "0"))    # luma offset for the new pixels (calibrated against the cut's bezel)

def to_yuv709(bgr):
    """Exact BT.709 limited-range conversion (the cut is tagged BT.709; ffmpeg's own rgb->yuv here defaults to BT.601)."""
    f = bgr.astype(np.float64) / 255; B, G, R = f[..., 0], f[..., 1], f[..., 2]
    Y = 0.2126 * R + 0.7152 * G + 0.0722 * B
    return 16 + 219 * Y + YOFF, 128 + 224 * (B - Y) / 1.8556, 128 + 224 * (R - Y) / 1.5748

def yuv_frames(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, W * H * 3 // 2)

def blend_yuv(yuv, new_bgr, m):
    """The cut's own YUV, with the new pixels laid in under the mask: untouched pixels stay bit-exact."""
    Y0 = yuv[:W * H].reshape(H, W).astype(np.float64)
    U0 = yuv[W * H:W * H * 5 // 4].reshape(H // 2, W // 2).astype(np.float64)
    V0 = yuv[W * H * 5 // 4:].reshape(H // 2, W // 2).astype(np.float64)
    Yn, Un, Vn = to_yuv709(new_bgr)
    half = lambda a: a.reshape(H // 2, 2, W // 2, 2).mean((1, 3))
    m2 = half(m)
    Y = Y0 * (1 - m) + Yn * m; U = U0 * (1 - m2) + half(Un) * m2; V = V0 * (1 - m2) + half(Vn) * m2
    return np.concatenate([np.round(a).clip(0, 255).astype(np.uint8).ravel() for a in (Y, U, V)])
def T(fi): return (1.7, -507.6, -701.9) if fi >= 48 else (1.0, 0.0, 0.0)
# the cut plays the plate about 7% fast: fitted on every frame where the match was unambiguous (63 frames, 0 misses)
def pj(fi): return int(np.floor(24 * 1.069 * (fi / 30 - 0.28) + 1e-6))
# the wall's left edge on the screen (808-px units) while My Pots pushes in, measured on the cut
EDGE = {155: 56, 156: 340, 157: 542, 158: 542, 159: 676, 160: 754, 161: 792}
K = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))

def window_mask(img):
    """Door sting: where the cut shows the plate through the Pot-shaped window (gold rim, door and white card excluded).
    The edge band (anti-aliasing between the old screen and the graphics) goes to the new screen too, so no sliver of
    the old screen survives along the rim; the solid graphics are kept."""
    f = img.astype(int); b, g, r = f[..., 0], f[..., 1], f[..., 2]
    # the rim and door, #F9B910, also where the door's 30% dark outline sits on it
    gold = (r > 150) & (b < 60) & (r - g > 35) & (r - g < 95) & (g > 100)
    # the sting's flat white (#FFFCF8: the ledge and the card around the window) is brighter in blue than
    # anything on the tinted screen (its white is about 248,242,232)
    flat = (r > 250) & (g > 247) & (b > 242)
    # only solid graphics: specks of the old screen that happen to be gold-coloured (an emoji, a blend along
    # the rim) are opened away
    solid = cv2.morphologyEx((gold | flat).astype(np.uint8), cv2.MORPH_OPEN, K(2))
    wall = cv2.dilate(solid, K(2))
    n, lab = cv2.connectedComponents((1 - wall).astype(np.uint8), connectivity=4)
    seeds = [(700, 950), (650, 900), (720, 1000), (600, 950), (560, 880)]
    keep = {lab[y, x] for x, y in seeds if wall[y, x] == 0}
    reg = np.isin(lab, list(keep)).astype(np.uint8) if keep else np.zeros((H, W), np.uint8)
    # fill enclosed holes (an emoji, a placeholder photo or a bokeh light in the window that reads as gold)
    holes = np.zeros((H, W), np.uint8)
    n2, lab2, st, _ = cv2.connectedComponentsWithStats((1 - reg).astype(np.uint8), connectivity=4)
    for i in range(1, n2):
        x, y, w, h, a = st[i]
        if a < 80000 and x > 0 and y > 0 and x + w < W and y + h < H:
            holes[lab2 == i] = 1
    if not reg.any(): return reg
    return cv2.dilate(reg | holes, K(3)) & (1 - (solid & (1 - holes)))

def half_plane(fi, s, tx, ty, q):
    """Right of the wall's left edge (the part My Pots hasn't covered yet), in film pixels."""
    e = EDGE[fi]
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [808, 0], [808, 1914], [0, 1914]]), np.float32(q))
    p = cv2.perspectiveTransform(np.float32([[[e, -400], [e, 2300]]]), Hm)[0] * s + [tx, ty]
    (x0, y0), (x1, y1) = p
    yy, xx = np.mgrid[0:H, 0:W]
    side = (x1 - x0) * (yy - y0) - (y1 - y0) * (xx - x0)   # < 0 on the right for a line pointing down
    return (side < 0).astype(np.float32)

def patch(fi):
    p = min(pj(fi), len(comp) - 1); s, tx, ty = T(fi)
    A = np.float32([[s, 0, tx], [0, s, ty]])
    q = np.array(Q[min(p, len(Q) - 1)], np.float32)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(q).astype(np.int32)], 255)
    m = cv2.dilate(m, K(9))                                   # the screen and a ring of bezel (plate px)
    m = cv2.warpAffine(m, A, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    if fi <= 31:
        m *= window_mask(cut[fi]).astype(np.float32)
    if fi in EDGE:
        m *= half_plane(fi, s, tx, ty, q)
    m = cv2.GaussianBlur(m, (0, 0), 0.8 if fi <= 31 else 1.2)
    new = cv2.warpAffine(comp[p], A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    o = (cut[fi] * (1 - m[..., None]) + new * m[..., None] + 0.5).clip(0, 255).astype(np.uint8)
    return o, m, new

if ENCODE:
    yuv = yuv_frames(CUT)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", "30",
        "-i", "-", "-i", CUT, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "12",
        "-profile:v", "high", "-color_range", "tv", "-colorspace", "bt709", "-color_trc", "bt709",
        "-color_primaries", "bt709", "-c:a", "copy", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for fi in range(len(cut)):
        if F0 <= fi <= F1:
            _, m, new = patch(fi)
            enc.stdin.write(blend_yuv(yuv[fi], new, m).tobytes())
        else:
            enc.stdin.write(yuv[fi].tobytes())
    enc.stdin.close(); enc.wait()
    print("wrote", OUT, "patched frames", F0, "-", F1, "of", len(cut))
else:
    idx = ONLY if ONLY else range(F0, F1 + 1)
    for fi in idx:
        o, m, _ = patch(fi)
        cv2.imwrite(f"{OUT}/p{fi:03d}.png", o)
        if ONLY: cv2.imwrite(f"{OUT}/m{fi:03d}.png", (m * 255).astype(np.uint8))
    print("patched", len(list(idx)), "frames")
