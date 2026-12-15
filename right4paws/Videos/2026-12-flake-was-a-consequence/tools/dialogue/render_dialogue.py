# Cuts Dhanu's cleaned camera track by one part's cut list into one dialogue file, with room tone under every gap.
# usage: python3 -I tools/dialogue/render_dialogue.py <work dir> <tail s> <part>
#   (reads <work>/a.wav and dialogue_edl_part<part>.json, writes <work>/dialogue_raw.wav)
import numpy as np, soundfile as sf, json, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
W = sys.argv[1]
PART = sys.argv[3] if len(sys.argv) > 3 else '1'
E = json.load(open(os.path.join(HERE, f'dialogue_edl_part{PART}.json')))
src, SR = sf.read(f'{W}/a.wav', dtype='float32')
TAIL = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0   # room tone / silence after the last word
def seg(a, b): return src[int(round(a * SR)):int(round(b * SR))].copy()
def fade(x, fi, fo):
    n1, n2 = int(fi * SR), int(fo * SR); x = x.copy()
    if n1: x[:n1] *= np.linspace(0, 1, n1)[:, None]
    if n2: x[-n2:] *= np.linspace(1, 0, n2)[:, None]
    return x
total = E[-1]['film_out'] + TAIL
out = np.zeros((int(total * SR), 2), np.float32)
# room tone: the 1 s pause after "to handle." (source 15.75-16.75), looped with crossfades
rt = seg(15.75, 16.75); L = len(rt); hop = L - int(0.15 * SR); bed = np.zeros_like(out); p = 0
while p < len(bed):
    piece = fade(rt, 0.15, 0.15)[:len(bed) - p]; bed[p:p + len(piece)] += piece; p += hop
mask = np.zeros(len(out), np.float32)
for s in E:
    x = seg(s['src_in'], s['src_out'])
    # short fades: 6 ms on a splice that sits on a quiet point, 25 ms where the cut runs into room tone
    x = fade(x, 0.025 if s['hard_in'] else 0.006, 0.03 if s['hard_out'] else 0.006)
    i = int(round(s['film_in'] * SR)); out[i:i + len(x)] += x; mask[i:i + len(x)] = 1
k = int(0.03 * SR); m = np.convolve(mask, np.ones(k) / k, 'same')
out += bed * (1 - m)[:, None]
# room tone fades out 0.5 s after the last word (the music carries the end card)
end = int((E[-1]['film_out'] + 0.5) * SR); n = int(0.4 * SR)
out[end - n:end] *= np.linspace(1, 0, n)[:, None]; out[end:] = 0
sf.write(f'{W}/dialogue_raw.wav', out, SR, subtype='PCM_24')
print(f'wrote {W}/dialogue_raw.wav, {total:.2f} s')
