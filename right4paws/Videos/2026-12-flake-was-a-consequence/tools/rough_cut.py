# Rough-cut preview for the script gate: one part of the series, cut by tools/dialogue/dialogue_edl_part<N>.json, with
# the framings and shot list from tools/shots.py, and grey cards where the Higgsfield plates and brand frames will go.
# No graphics, subtitles or music.
# usage: python3 -I tools/rough_cut.py <part 1|2>   (needs footage/dji_0297.mp4 and project/part<N>/assets/audio/dialogue.wav)
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots import load, ROOT, SRC

os.chdir(ROOT)
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 1
cut = load(PART); E, spans, END = cut.E, cut.spans, cut.end
OUT = 'previews'; os.makedirs(OUT, exist_ok=True)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W_, H_ = 540, 960

edges = sorted({x for a, b, _ in spans for x in (a, b)} | {round(s['film_in'], 3) for s in E})
parts = []
for a, b in zip(edges[:-1], edges[1:]):
    if b - a < 0.02: continue
    span = next(sp for sp in spans if sp[0] <= a < sp[1]); kind = span[2]
    f = os.path.join(OUT, f'part-{len(parts):03d}.mp4')
    if '|' in kind:
        t1, t2 = (t.replace(':', r'\:') for t in kind.split('|'))
        vf = (f"drawtext=fontfile={FONT}:text='{t1}':fontcolor=white:fontsize=40:x=(w-tw)/2:y=h/2-50,"
              f"drawtext=fontfile={FONT}:text='{t2}':fontcolor=white@0.85:fontsize=28:x=(w-tw)/2:y=h/2+10")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x5a5a5a:s={W_}x{H_}:r=30:d={b-a:.3f}', '-vf', vf]
    else:
        c = cut.crop(span)
        vf = (f'crop={c[2]}:{c[3]}:{c[0]}:{c[1]},' if c else '') + f'scale={W_}:{H_},fps=30,format=yuv420p'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{cut.src_time(a):.3f}', '-i', SRC, '-map', '0:v:0', '-t', f'{b-a:.3f}', '-vf', vf]
    subprocess.run(cmd + ['-an', '-c:v', 'libx264', '-crf', '24', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], check=True)
    parts.append(f)
lst = os.path.join(OUT, 'parts.txt'); open(lst, 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
dst = os.path.join(OUT, f'rough-cut-part{PART}.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', f'project/part{PART}/assets/audio/dialogue.wav',
                '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', f'{END}', dst], check=True)
for p in parts: os.remove(p)
os.remove(lst)
for sp in spans: print(f'{sp[0]:7.2f}-{sp[1]:7.2f}  {sp[2]} {cut.crop(sp) or ""}')
print('wrote', dst, END, 's')
