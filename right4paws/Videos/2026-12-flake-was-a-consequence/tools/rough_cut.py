# Rough-cut preview for the script gate: one part of the series, cut by tools/dialogue/dialogue_edl_part<N>.json, with a framing per sentence
# (W two-shot, M medium, C close; crops framed on Dhanu's head by tools/track_dhanu.py) and grey cards where the
# Higgsfield plates and brand frames will go. No graphics, subtitles or music.
# usage: python3 -I tools/rough_cut.py <part 1|2>   (needs footage/dji_0297.mp4 and project/assets/audio/dialogue-part<N>.wav)
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from track_dhanu import measure

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 1
E = json.load(open(f'tools/dialogue/dialogue_edl_part{PART}.json'))
WORDS = json.load(open('transcript/dji_0297.words.json'))
OUT = 'previews'; os.makedirs(OUT, exist_ok=True)
SRC = 'footage/dji_0297.mp4'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W_, H_ = 540, 960
SIZE = {'C': (640, 1138), 'M': (880, 1564)}
END_HOLD = {1: 2.6, 2: 2.0}[PART]   # the film runs on this long after the last word

# (first word of the sentence, or a word inside it, where the shot starts; framing or card label). END_CARD starts a
# card just after the last word.
END_CARD = -1
SHOTS = {
  1: [
    (0, 'M'),                                   # So, when Sameer and I started...
    (21, 'C'),                                  # But the problem was: raw food,
    (33, 'Higgsfield 1|frosted freezer'),       # is very difficult to store, to transport, and to handle.
    (43, 'C'),                                  # So, we developed MFCD.
    (47, 'M'),                                  # Now, in our beta versions...
    (66, 'C'),                                  # And we were very happy.
    (81, 'Higgsfield 2|industrial drying room'), # So when we turned industrial, we had... five hundred kilos... to experiment.
    (111, 'M'),                                 # And what went in, even after 36 hours...
    (129, 'C'),                                 # Absolutely no drying at all.
    (142, 'W'),                                 # So that got us thinking. So we went back...
    (159, 'Higgsfield 2|cabinet door opens'),   # We even had to intervene during the drying process itself.
    (169, 'M'),                                 # And then, as a consequence, we got irregular sized flakes...
    (END_CARD, 'End card|Part 2: how the flake got its shape'),
  ],
  2: [
    (171, 'M'),                                 # As a consequence... (title + Part 2 pill)
    (181, 'W'),                                 # But the first year...
    (194, 'M'),                                 # But then when we took customer feedback, the customers always felt
    (205, 'C'),                                 # that the product was not sophisticated or advanced enough...
    (226, 'Higgsfield 3|drawing board'),        # So we went back to drawing board.
    (254, 'M'),                                 # ...by which we were able to, at a particular time, cut the meat...
    (273, 'C'),                                 # The dried meat, especially...
    (286, 'M'),                                 # So, when we then went back to the stage, and we actually made it...
    (305, 'C'),                                 # ...that we could make this into a kind of regularised shape and form,
    (317, 'Brand frame|the real flakes in their bowl'),  # and that is how we actually came up with the flakes.
    (328, 'M'),                                 # This story is actually quite unique...
    (346, 'End card|Raw made right. + logo'),  # during our mission to deliver the goodness of raw.
  ],
}[PART]

def film_of_src(t):
    for s in E:
        if s['src_in'] - 0.2 <= t <= s['src_out']: return s['film_in'] + max(0.0, t - s['src_in'])
    raise ValueError(t)
def src_time(t):  # the source frame under film time t: inside a piece, or held from the piece before
    prev = E[0]
    for s in E:
        if s['film_in'] <= t < s['film_out']: return s['src_in'] + (t - s['film_in'])
        if s['film_in'] > t: return prev['src_out'] + (t - prev['film_out'])
        prev = s
    return prev['src_out'] + (t - prev['film_out'])

END = round(E[-1]['film_out'] + END_HOLD, 3)
# a shot starts in the silence just before its first word (or on the piece's own in-point)
starts = []
for wi, _ in SHOTS:
    if wi == END_CARD: starts.append(round(E[-1]['film_out'] + 0.3, 3)); continue
    t = film_of_src(WORDS[wi]['start'])
    piece_ins = [s['film_in'] for s in E if s['film_in'] <= t + 0.25]
    starts.append(round(max(t - 0.12, piece_ins[-1] if piece_ins else 0.0), 3) if t > 0.2 else 0.0)
spans = [(a, b, k) for (a, (_, k)), b in zip(zip(starts, SHOTS), starts[1:] + [END])]

def crop_for(kind, a, b):  # framed on his head: look-room on the left (he faces the interviewer), eyes ~30% down
    m = [measure(src_time(t)) for t in np.linspace(a + 0.1, b - 0.1, 3)]
    cx = np.mean([x for x, _ in m if x]); sh = np.median([y for _, y in m if y])
    w, h = SIZE[kind]
    return (int(np.clip(cx - 0.55 * w, 0, 1728 - w)), int(np.clip(sh - (480 if kind == 'C' else 545), 0, 3072 - h)), w, h)

edges = sorted({x for a, b, _ in spans for x in (a, b)} | {round(s['film_in'], 3) for s in E})
crops = {}
parts = []
for a, b in zip(edges[:-1], edges[1:]):
    if b - a < 0.02: continue
    sa, sb, kind = next(sp for sp in spans if sp[0] <= a < sp[1])
    f = os.path.join(OUT, f'part-{len(parts):03d}.mp4')
    if '|' in kind:
        t1, t2 = (t.replace(':', r'\:') for t in kind.split('|'))
        vf = (f"drawtext=fontfile={FONT}:text='{t1}':fontcolor=white:fontsize=40:x=(w-tw)/2:y=h/2-50,"
              f"drawtext=fontfile={FONT}:text='{t2}':fontcolor=white@0.85:fontsize=28:x=(w-tw)/2:y=h/2+10")
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x5a5a5a:s={W_}x{H_}:r=30:d={b-a:.3f}', '-vf', vf]
    else:
        c = None
        if kind != 'W':
            if (sa, sb) not in crops: crops[(sa, sb)] = crop_for(kind, sa, sb)
            c = crops[(sa, sb)]
        vf = (f'crop={c[2]}:{c[3]}:{c[0]}:{c[1]},' if c else '') + f'scale={W_}:{H_},fps=30,format=yuv420p'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', f'{src_time(a):.3f}', '-i', SRC, '-map', '0:v:0', '-t', f'{b-a:.3f}', '-vf', vf]
    subprocess.run(cmd + ['-an', '-c:v', 'libx264', '-crf', '24', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], check=True)
    parts.append(f)
lst = os.path.join(OUT, 'parts.txt'); open(lst, 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
dst = os.path.join(OUT, f'rough-cut-part{PART}.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', f'project/assets/audio/dialogue-part{PART}.wav',
                '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-t', f'{END}', dst], check=True)
for p in parts: os.remove(p)
os.remove(lst)
for (a, b, k) in spans: print(f'{a:7.2f}-{b:7.2f}  {k if "|" in k else k + " " + str(crops.get((a, b), ""))}')
print('wrote', dst, END, 's')
