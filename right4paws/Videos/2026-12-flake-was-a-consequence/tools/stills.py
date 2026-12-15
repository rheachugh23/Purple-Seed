# Storyboard stills: one 1080x1920 frame of the footage per shot, at the moment its storyboard frame is posed, in the
# shot's own crop (tools/shots.py). Written to project/part<N>/assets/stills/s<NN>.jpg, NN = the shot's place in the part.
# usage: python3 -I tools/stills.py <part 1|2>   (needs footage/dji_0297.mp4)
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots import load, ROOT, SRC

# The film time each storyboard frame is posed at (STORYBOARD.md lists them). A footage shot's still is taken at the
# first of these that falls inside it; a shot with none is taken at its middle.
POSE = {
    1: [1.2, 3.6, 7.5, 12.5, 16.2, 19.5, 23.2, 27.5, 33.5, 36.6, 40.3, 45.5, 50.0, 56.4],
    2: [1.2, 3.8, 7.3, 10.9, 15.2, 19.4, 24.6, 29.0, 33.0, 37.6, 43.2, 46.4, 53.9],
}

if __name__ == '__main__':
    part = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    cut = load(part)
    out = os.path.join(ROOT, 'project', f'part{part}', 'assets', 'stills'); os.makedirs(out, exist_ok=True)
    for n, span in enumerate(cut.spans):
        a, b, kind = span
        if '|' in kind: continue   # plates, brand frames and cards are posed as compositions
        t = next((p for p in POSE[part] if a <= p < b), (a + b) / 2)
        c = cut.crop(span)
        vf = (f'crop={c[2]}:{c[3]}:{c[0]}:{c[1]},' if c else '') + 'scale=1080:1920:flags=lanczos'
        f = os.path.join(out, f's{n + 1:02d}.jpg')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{cut.src_time(t):.3f}', '-i', SRC, '-frames:v', '1',
                        '-vf', vf, '-q:v', '2', f], check=True)
        print(f's{n + 1:02d}  film {a:6.2f}-{b:6.2f}  {kind}  still at film {t:5.2f} (source {cut.src_time(t):6.2f})')
