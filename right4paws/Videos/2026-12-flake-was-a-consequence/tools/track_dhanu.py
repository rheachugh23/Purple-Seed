# Where Dhanu's head is, horizontally and vertically, at a source time: the light-blue polo is the one colour in the
# room that is his alone (the wall is near-white, the cabinet brown, the interviewer beige). Its top edge is his
# shoulder line; the midpoint of its left and right edges, just below the shoulders, sits under his head.
# usage: python3 -I tools/track_dhanu.py <src time> [...]   -> x_centre, shoulder_y
import sys, subprocess, numpy as np
from PIL import Image
SRC = 'footage/dji_0297.mp4'
def measure(t, tmp='/tmp/claude-0/s/665507137468/scratchpad/trk.png'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', SRC, '-map', '0:v:0', '-frames:v', '1',
                    '-vf', 'crop=1128:1000:600:1000', tmp], check=True)
    a = np.asarray(Image.open(tmp).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    polo = (b - r > 45) & (b > 150) & (b - g > 15)
    rows = np.where(polo.sum(1) > 60)[0]
    if not len(rows): return None, None
    top = rows[0]; band = polo[top + 80:top + 220]
    ys, xs = np.nonzero(band)
    return 600 + (np.percentile(xs, 2) + np.percentile(xs, 98)) / 2, 1000 + int(top)
if __name__ == '__main__':
    for t in sys.argv[1:]:
        x, y = measure(float(t)); print(t, round(x) if x else None, y)
