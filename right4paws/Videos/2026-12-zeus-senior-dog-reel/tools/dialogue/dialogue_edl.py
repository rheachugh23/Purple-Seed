# Word-level dialogue edit: find each segment's speech onset/offset near the planned cut, then pad into the ambience.
import numpy as np, json, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build-audio')  # git-ignored work folder
R = {c: np.load(f'{W}/rms5_{c}.npy') for c in ('0354', '0356')}
def onset(c, a, b):   # first frame above (local floor + 12 dB) in [a,b]
    r = R[c][int(a*200):int(b*200)]; thr = r.min() + 12; i = np.argmax(r > thr); return a + i/200
def offset(c, a, b):  # last frame above threshold in [a,b]
    r = R[c][int(a*200):int(b*200)]; thr = r.min() + 12; i = len(r) - 1 - np.argmax(r[::-1] > thr); return a + (i+1)/200
def valley(c, a, b):  # quietest 5 ms in [a,b] (for mid-phrase splices)
    r = R[c][int(a*200):int(b*200)]; return a + np.argmin(np.convolve(r, np.ones(4)/4, 'same'))/200
# (id, clip, in, out, gap_after, words)   in/out: ('on'|'off'|'v', a, b)
SEG = [
 ('S1', '0356', ('on', 1.95, 2.40), ('off', 4.20, 4.90), 0.30, "Just like me, he's getting his greys."),
 ('S2', '0354', ('on', 6.30, 6.90), ('off', 7.90, 8.80), 0.20, "This guy is ten years old,"),
 ('S3', '0354', ('on', 8.80, 9.30), ('off', 14.20, 14.85), 0.35, "and even with ten years, he has his daily routine of play."),
 ('S4', '0354', ('on', 14.70, 15.10), ('v', 19.08, 19.24), 0.00, "He smells around the garden, which is actually very good for dogs, because it"),
 ('S5', '0354', ('v', 19.34, 19.43), ('off', 25.70, 26.40), 0.40, "brings out some of the innate characteristics of smelling, sniffing, running around free."),
 ('S6', '0354', ('on', 27.38, 27.80), ('off', 30.80, 31.38), 0.45, "He goes for his walks, and he has a great diet."),
 ('S7', '0354', ('on', 40.40, 41.00), ('off', 46.70, 47.70), 0.35, "But very often, even in a breed like the Dachshund, it's not so common that we get dogs that are ten years and above."),
 ('S8', '0354', ('on', 47.50, 47.95), ('off', 58.90, 59.55), 0.35, "But if you have a ten-year-old dog, don't just put him in the corner. Keep his lifestyle a little reduced than what he was perhaps earlier, or if he's walking for 40 minutes earlier, do for 20 minutes now."),
 ('S9', '0354', ('on', 59.45, 59.75), ('v', 59.84, 59.99), 0.04, "But"),
 ('S10','0354', ('x', 60.865, 0), ('off', 61.40, 62.25), 0.18, "keep his senses"),
 ('S11','0354', ('on', 63.40, 63.95), ('off', 78.60, 79.40), 0.00, "engaged, give him his playtime, and give him his exercise, and, of course, a great diet, because the idea is that we can keep him younger for longer, so they can have a lot more time for our love."),
]
PRE, POST = 0.10, 0.16
out = []; t = 0.0
for sid, c, i, o, gap, words in SEG:
    si = {'on': onset, 'off': offset, 'v': valley, 'x': lambda c,a,b: a}[i[0]](c, i[1], i[2])
    so = {'on': onset, 'off': offset, 'v': valley}[o[0]](c, o[1], o[2])
    a = si - (PRE if i[0] not in ('v','x') else 0); b = so + (POST if o[0] != 'v' else 0)
    out.append(dict(id=sid, clip=c, speech_in=round(si, 3), speech_out=round(so, 3), src_in=round(a, 3), src_out=round(b, 3), film_in=round(t, 3), film_out=round(t + b - a, 3), words=words))
    t += (b - a) + gap
for s in out: print(f"{s['id']:>4} {s['clip']} src {s['src_in']:6.2f}-{s['src_out']:6.2f} (speech {s['speech_in']:6.2f}-{s['speech_out']:6.2f})  film {s['film_in']:6.2f}-{s['film_out']:6.2f}  {s['words'][:60]}")
json.dump(out, open(os.path.join(HERE, 'dialogue_edl.json'), 'w'), indent=1)
print('speech ends at film %.2f' % out[-1]['film_out'])
