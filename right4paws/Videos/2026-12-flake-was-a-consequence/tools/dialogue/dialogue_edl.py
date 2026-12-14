# Word-level dialogue cut for "The flake was a consequence".
# Each kept piece is a range of word indices from transcript/dji_0297.words.json. Its in and out points are snapped to
# the speech onset and offset on 5 ms levels of the raw camera track, and any pause inside a piece longer than
# MAXP is shortened to KEEP. Writes dialogue_edl.json (the committed cut list) and prints the running time.
# usage: python3 -I tools/dialogue/dialogue_edl.py   (needs build-audio/raw.wav; see build.sh)
import json, os, numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
W = json.load(open(os.path.join(ROOT, 'transcript', 'dji_0297.words.json')))
x, sr = sf.read(os.path.join(ROOT, 'build-audio', 'raw.wav'), dtype='float32')
m = x.mean(1); h = sr // 200  # 5 ms frames
R = 20 * np.log10(np.sqrt(np.convolve(m ** 2, np.ones(h * 4) / (h * 4), 'same'))[::h] + 1e-6)
FLOOR = np.percentile(R, 8)   # the room's level between words
THR = FLOOR + 10              # speech is anything 10 dB over the room

PRE, POST = 0.05, 0.12        # padding into the room tone at a hard in / out
MAXP, KEEP = 0.26, 0.13       # between two kept words, a pause over 0.26 s shrinks to 0.14 s
GAP = {'tight': 0.06, 'comma': 0.16, 'stop': 0.24, 'end': 0.0}  # silence after a piece, by how it ends

def fr(t): return int(round(t * 200))
def quiet_runs(a, b, min_len):  # [(start, end)] of runs below THR in [a, b], at least min_len long
    r = R[fr(a):fr(b)] < THR; runs, k = [], 0
    while k < len(r):
        if r[k]:
            e = k
            while e < len(r) and r[e]: e += 1
            if (e - k) / 200 >= min_len: runs.append((a + k / 200, a + e / 200))
            k = e
        else: k += 1
    return runs
def valley(a, b):
    r = R[fr(a):fr(b)]; return a + int(np.argmin(np.convolve(r, np.ones(4) / 4, 'same'))) / 200
def speech_in(i):   # where word i's sound starts: the end of the last pause before it, else the quietest point
    lo = (W[i - 1]['start'] + 0.12) if i > 0 else 0.0
    runs = quiet_runs(lo, W[i]['start'] + 0.06, 0.06)
    return (runs[-1][1], True) if runs else (valley(max(lo, W[i]['start'] - 0.12), W[i]['start'] + 0.04), False)
def speech_out(j):  # where word j's sound ends: the start of the first pause after it, else the quietest point
    hi = W[j + 1]['start'] - 0.04 if j + 1 < len(W) else W[j]['end'] + 0.6
    runs = quiet_runs(W[j]['start'] + 0.10, hi, 0.08)
    return (runs[0][0], True) if runs else (valley(max(W[j]['start'] + 0.1, hi - 0.16), hi), False)

# (first word, last word, gap after) -- every piece the film keeps, in order
PIECES = [
    (0, 20, 'stop'),    # So, when Sameer and I started, we wanted to deliver the goodness of raw with the convenience of dry extruded food.
    (25, 26, 'tight'),  # Raw food,
    (33, 42, 'stop'),   # is very difficult to store, to transport, and to handle.
    (43, 46, 'stop'),   # So, we developed MFCD.
    (47, 51, 'tight'),  # Now, in our beta versions,
    (59, 70, 'stop'),   # it came out as dry powder form. And we were very happy.
    (81, 85, 'comma'),  # So when we turned industrial,
    (115, 118, 'comma'),# even after 36 hours,
    (129, 133, 'stop'), # absolutely no drying at all.
    (159, 168, 'stop'), # We even had to intervene during the drying process itself.
    (171, 178, 'stop'), # As a consequence, we got irregular sized flakes.
    (182, 193, 'stop'), # The first year, we actually went to the market with irregular shapes.
    (201, 213, 'stop'), # The customers always felt that the product was not sophisticated or advanced enough.
    (226, 232, 'stop'), # So we went back to drawing board.
    (248, 266, 'tight'),# We broke down that process further by which we were able to, at a particular time, cut the meat,
    (277, 285, 'stop'), # because it's very fibrous, it doesn't really cut clean.
    (305, 310, 'tight'),# We could make this into a
    (313, 314, 'tight'),# regularised shape,
    (317, 327, 'stop'), # and that is how we actually came up with the flakes.
    (335, 354, 'end'),  # It came out of the challenges that we had to face, during our mission to deliver the goodness of raw.
]
# in-points set by hand from the 10 ms levels, where the automatic one clips a word
IN_AT = {305: 109.88}   # "we" sits at 109.92-109.98, before Parakeet's timestamp

out, t = [], 0.0
for n, (i, j, gap) in enumerate(PIECES):
    si, hard_in = (IN_AT[i], False) if i in IN_AT else speech_in(i); so_, hard_out = speech_out(j)
    a = si - (PRE if hard_in else 0.0); b = so_ + (POST if hard_out else 0.0)
    subs, start = [], a
    for k in range(i, j):   # pauses between consecutive kept words
        runs = quiet_runs(W[k]['start'] + 0.10, W[k + 1]['start'] + 0.04, MAXP)
        for ra, rb in runs:
            subs.append((round(start, 3), round(ra + KEEP / 2, 3))); start = rb - KEEP / 2
    subs.append((round(start, 3), round(b, 3)))
    words = ' '.join(w['w'] for w in W[i:j + 1])
    for q, (sa, sb) in enumerate(subs):
        out.append(dict(id=f'P{n+1:02d}' + (chr(97 + q) if len(subs) > 1 else ''), piece=n + 1, src_in=sa, src_out=sb,
                        film_in=round(t, 3), film_out=round(t + sb - sa, 3), words=words if q == 0 else '…',
                        hard_in=bool(hard_in) if q == 0 else False, hard_out=bool(hard_out) if q == len(subs) - 1 else False))
        t += sb - sa
    t += GAP[gap]

for s in out:
    print(f"{s['id']:>5} src {s['src_in']:7.2f}-{s['src_out']:7.2f}  film {s['film_in']:6.2f}-{s['film_out']:6.2f}  {s['words'][:70]}")
json.dump(out, open(os.path.join(HERE, 'dialogue_edl.json'), 'w'), indent=1)
kept = sum(len(W[i:j + 1]) for i, j, _ in PIECES)
print(f'speech ends at film {out[-1]["film_out"]:.2f} s; {kept} of {len(W)} words kept; room floor {FLOOR:.1f} dB')
