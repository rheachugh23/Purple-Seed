# Rough-cut preview for the script gate: the talk cut by tools/dialogue/dialogue_edl.json, in the planned framings
# (W/M/C), with grey cards where Higgsfield plates and brand frames will go. No graphics, subtitles or music.
# usage: python3 -I tools/rough_cut.py   (needs footage/dji_0297.mp4 and project/assets/audio/dialogue.wav)
import json, os, subprocess

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
E = json.load(open(os.path.join(ROOT, 'tools', 'dialogue', 'dialogue_edl.json')))
OUT = os.path.join(ROOT, 'previews'); os.makedirs(OUT, exist_ok=True)
SRC = os.path.join(ROOT, 'footage', 'dji_0297.mp4')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W_, H_ = 540, 960
END = 62.0

# crops (x, y, w, h in source px), one per shot: framed on Dhanu's head (tools/track_dhanu.py, averaged across the
# shot), with look-room on the left where he faces the interviewer and his eyes about a third of the way down
def C(x, y): return (x, y, 640, 1138)   # close, ~2.7x
def M(x, y): return (x, y, 880, 1564)   # medium, ~2x

# film-time spans: a crop, 'W' (the full two-shot), or a card label
SPANS = [
    (0.000, 5.530, M(848, 976)), (5.530, 10.710, 'Higgsfield 1|frosted freezer'), (10.710, 12.485, C(797, 1032)),
    (12.485, 15.760, M(667, 965)), (15.760, 17.130, C(833, 1023)), (17.130, 25.280, 'Higgsfield 2|industrial drying room'),
    (25.280, 27.405, C(866, 1005)), (27.405, 29.360, M(733, 943)), (29.360, 31.135, C(867, 1004)), (31.135, 34.575, 'W'),
    (34.575, 39.275, C(896, 996)), (39.275, 42.735, 'Higgsfield 3|drawing board'), (42.735, 48.595, M(737, 927)),
    (48.595, 50.225, C(883, 989)), (50.225, 51.960, M(744, 926)), (51.960, 54.965, 'Brand frame|the real flakes in their bowl'),
    (54.965, 58.060, M(757, 922)), (58.060, END, 'End card|More time for love. + logo'),
]

def src_time(t):  # the source frame under film time t: inside a piece, or held from the piece before
    prev = E[0]
    for s in E:
        if s['film_in'] <= t < s['film_out']: return s['src_in'] + (t - s['film_in'])
        if s['film_in'] > t: return prev['src_out'] + (t - prev['film_out'])
        prev = s
    return prev['src_out'] + (t - prev['film_out'])

# every picture cut: span edges and dialogue piece edges (so jump cuts land on splices)
edges = sorted({round(x, 3) for a, b, _ in SPANS for x in (a, b)} | {round(s['film_in'], 3) for s in E if s['film_in'] < END})
parts = []
for a, b in zip(edges[:-1], edges[1:]):
    if b - a < 0.02: continue
    kind = next(k for sa, sb, k in SPANS if sa <= a < sb)
    f = os.path.join(OUT, f'part-{len(parts):03d}.mp4')
    if isinstance(kind, str) and '|' in kind:
        t1, t2 = kind.split('|')
        vf = (f"drawtext=fontfile={FONT}:text='{t1}':fontcolor=white:fontsize=40:x=(w-tw)/2:y=h/2-50,"
              f"drawtext=fontfile={FONT}:text='{t2}':fontcolor=white@0.85:fontsize=28:x=(w-tw)/2:y=h/2+10")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x5a5a5a:s={W_}x{H_}:r=30:d={b-a:.3f}', '-vf', vf]
    else:
        c = None if kind == 'W' else kind; vf = (f'crop={c[2]}:{c[3]}:{c[0]}:{c[1]},' if c else '') + f'scale={W_}:{H_},fps=30,format=yuv420p'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{src_time(a):.3f}', '-i', SRC, '-map', '0:v:0', '-t', f'{b-a:.3f}', '-vf', vf]
    subprocess.run(cmd + ['-an', '-c:v', 'libx264', '-crf', '24', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], check=True)
    parts.append(f)
lst = os.path.join(OUT, 'parts.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
dst = os.path.join(OUT, 'rough-cut-v1.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i',
                os.path.join(ROOT, 'project', 'assets', 'audio', 'dialogue.wav'), '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', f'{END}', dst], check=True)
for p in parts: os.remove(p)
os.remove(lst)
print('wrote', dst)
