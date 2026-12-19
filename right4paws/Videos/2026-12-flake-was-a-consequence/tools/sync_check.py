# Lip-sync check (client feedback, 19 Dec 2026): for every 0.2 s of footage in a part, which moment of the take does the
# picture really show, against the moment the sound comes from (cut.src_time)? One decode of the take (grey, 1/8 size),
# each frame normalised, best match within +-1.5 s. A frame mid-dissolve can show up on its own; a run of them is a bug.
# usage (from the video folder): python3 -I tools/sync_check.py <part 1|2> <video>   e.g. the part's picture.mp4
#   add -v to print every sample. Needs footage/dji_0297.mp4 (git-ignored; Drive ID in source-brief.md).
import sys, os, subprocess, tempfile, numpy as np
from PIL import Image
sys.path.insert(0, 'tools'); from shots import load, SRC
PART = int(sys.argv[1]); VID = sys.argv[2]
c = load(PART)
def dec(path, w, h):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-vf', f'fps=30,scale={w}:{h}:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, h, w)
cache = os.path.join(tempfile.gettempdir(), 'flake-take-216x384.npy')
S = np.load(cache) if os.path.exists(cache) else dec(SRC, 216, 384)
if not os.path.exists(cache): np.save(cache, S)
P = dec(VID, 54, 96).astype(np.float32)
def norm(a): a = a - a.mean(); return a / (a.std() + 1e-6)
def thumb(k, crop):
    f = S[min(max(k, 0), len(S) - 1)]
    if crop: x, y, w, h = [round(v / 8) for v in crop]; f = f[y:y + h, x:x + w]
    return norm(np.asarray(Image.fromarray(f).resize((54, 96), Image.BILINEAR), np.float32))
bad = 0; worst = 0
for a, b, kind in c.spans:
    if kind not in ('T', 'C', 'M', 'W'): continue
    cr = c.crop((a, b, kind))
    for t in np.arange(a + 0.07, b - 0.07, 0.2):
        fi = int(round(t * 30)); st = c.src_time(fi / 30); k0 = int(round(st * 30))
        r = norm(P[fi][6:66])
        ks = range(k0 - 45, k0 + 46)
        d = [np.abs(thumb(k, cr)[6:66] - r).mean() for k in ks]
        j = int(np.argmin(d)); off = (ks[j] - k0) / 30
        flag = abs(off) > 0.05 and d[45] - d[j] > 0.05
        bad += flag; worst = max(worst, abs(off) if flag else 0)
        if flag or '-v' in sys.argv: print(f'{t:6.2f} {kind} sound-src {st:7.2f} picture-src {ks[j]/30:7.2f} offset {off:+.2f} diff {d[j]:.3f} (at 0: {d[45]:.3f})')
print(f'part {PART}: {bad} samples off sync, worst {worst:.2f} s')
