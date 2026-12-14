import numpy as np, soundfile as sf, json, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
W = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'build-audio')  # git-ignored work folder (a_*.wav in, dialogue_raw.wav out)
E = json.load(open(os.path.join(HERE, 'dialogue_edl.json')))  # the committed cut list
SR = 48000
src = {c: sf.read(f'{W}/a_{c}.wav', dtype='float32')[0] for c in ('0354', '0356')}
def seg(c, a, b): return src[c][int(round(a*SR)):int(round(b*SR))].copy()
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
# level-match: loudest 50% of 20 ms frames of each segment's speech, to the 0354 median
def speech_level(x):
    f = x.mean(1)[:len(x)//960*960].reshape(-1, 960); r = np.sqrt((f**2).mean(1)); r = np.sort(r)[len(r)//2:]
    return 20*np.log10(np.sqrt((r**2).mean())+1e-9)
lv = {s['id']: speech_level(seg(s['clip'], s['speech_in'], s['speech_out'])) for s in E}
ref = np.median([v for k, v in lv.items() if k != 'S1'])
total = E[-1]['film_out'] + 4.0
out = np.zeros((int(total*SR), 2), np.float32)
# room tone from a quiet stretch of 0354 (between "old," and "and even"), looped with crossfades under every gap
rt = seg('0354', 8.30, 8.95); rt_db = db(rt)
def fade(x, fi, fo):
    n1, n2 = int(fi*SR), int(fo*SR); x = x.copy()
    if n1: x[:n1] *= np.linspace(0, 1, n1)[:, None]
    if n2: x[-n2:] *= np.linspace(1, 0, n2)[:, None]
    return x
bed = np.zeros_like(out); L = len(rt); hop = L - int(0.1*SR); p = 0
while p < len(bed):
    piece = fade(rt, 0.1, 0.1)[:len(bed)-p]; bed[p:p+len(piece)] += piece; p += hop
mask = np.zeros(len(out), np.float32)  # 1 where dialogue plays; room tone fills the rest
log = []
for s in E:
    x = seg(s['clip'], s['src_in'], s['src_out'])
    g = ref - lv[s['id']] if s['clip'] == '0356' else 0.0
    x *= 10**(g/20)
    fi = 0.008 if s['src_in'] == s['speech_in'] else 0.03
    fo = 0.008 if s['src_out'] == s['speech_out'] else 0.04
    x = fade(x, fi, fo); i = int(round(s['film_in']*SR)); out[i:i+len(x)] += x
    mask[i:i+len(x)] = 1; log.append((s['id'], round(lv[s['id']], 1), round(g, 1)))
# room tone at the clips' own ambience level, ducked smoothly wherever dialogue plays
k = int(0.03*SR); m = np.convolve(mask, np.ones(k)/k, 'same')
out += bed * (1 - m)[:, None]
# 0.6 s of room tone fade-out after the last word, then silence under the end card (music carries it)
end = int((E[-1]['film_out'] + 0.6)*SR); out[end:] = 0; out[end-int(0.4*SR):end] *= np.linspace(1, 0, int(0.4*SR))[:, None]
sf.write(f'{W}/dialogue_raw.wav', out, SR, subtype='PCM_24')
print('levels (seg, speech dB, gain):', log); print('ref', round(ref, 1), 'room tone', round(rt_db, 1), 'len', round(total, 2))
