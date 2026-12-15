# For every cut frame in F0..F1, find the plate frame it shows: warp each candidate plate frame by the known
# transform and compare with the cut outside the phone screen (and, in the door sting, only inside the window).
#   python3 tools/match_frames.py project/source-cut/door-12_twixmas-open-the-pot_1080x1920.mp4 \
#       higgsfield/plate-1-take-a.mp4 higgsfield/comp/plate-1-quads.json <frame_map.json>
# Result (10 Dec 2026): the cut plays the plate about 7% fast; pj = floor(24 * 1.069 * (fi/30 - 0.28)) matches all
# 63 frames where the match is unambiguous (the rest are frames where the plate barely moves). patch_screen.py uses it.
import cv2, numpy as np, json, subprocess, sys, os
CUT, PL, QJ, OUTJ = sys.argv[1:5]
W, H = 1080, 1920
Q = json.load(open(QJ))["quads"]
def frames(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
cut = frames(CUT); pl = frames(PL)
gray = lambda a: cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
def T(fi): return (1.7, -507.6, -701.9) if fi >= 48 else (1.0, 0.0, 0.0)
def pj0(fi): return int(round((fi / 30 - 0.125) * 24))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch_screen.py")).read()
ns = {"np": np, "cv2": cv2, "H": H, "W": W}
exec(src[src.index("K = lambda"):src.index("\n", src.index("K = lambda"))], ns)
exec(src[src.index("def window_mask"):src.index("def half_plane")], ns)
out = {}
for fi in range(12, 161):
    s, tx, ty = T(fi); A = np.float32([[s, 0, tx], [0, s, ty]])
    c = pj0(fi)
    g = gray(cut[fi])
    valid = np.ones((H, W), np.uint8)
    q = (np.array(Q[min(c, len(Q) - 1)]) * s + [tx, ty]).astype(np.int32)
    scr = np.zeros((H, W), np.uint8); cv2.fillPoly(scr, [q], 1); scr = cv2.dilate(scr, np.ones((61, 61), np.uint8))
    valid[scr > 0] = 0
    valid[280:460, :] = 0                                   # the caption pill
    if fi <= 31:
        wm = ns["window_mask"](cut[fi]); valid &= cv2.erode(wm, np.ones((9, 9), np.uint8))
    # the plate's own edge after the punch-in
    edge = cv2.warpAffine(np.ones((H, W), np.uint8), A, (W, H), flags=cv2.INTER_NEAREST); valid &= edge
    if valid.sum() < 5000: continue
    res = []
    for p in range(max(0, c - 4), min(len(pl), c + 6)):
        w = gray(cv2.warpAffine(pl[p], A, (W, H), flags=cv2.INTER_LINEAR))
        res.append((float(np.mean(np.abs(w - g)[valid > 0])), p))
    res.sort()
    out[fi] = {"pj": res[0][1], "formula": c, "err": round(res[0][0], 2), "next": round(res[1][0], 2), "next_pj": res[1][1]}
    if res[0][1] != c: print(fi, out[fi])
json.dump(out, open(OUTJ, "w"), indent=0)
print("matched", len(out), "frames;", sum(v["pj"] != v["formula"] for v in out.values()), "differ from the formula")
