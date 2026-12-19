# Dialogue cut for "The flake was a consequence" (v3: whole sentences, as a two-part series).
# Each kept piece is a run of whole sentences, as word indices from transcript/dji_0297.words.json. Its in and out
# points are snapped to the speech onset and offset on 5 ms levels of the raw camera track. Inside a piece, only a
# pause longer than MAXP is shortened, to KEEP; shorter pauses are his own rhythm and stay.
# v1 spliced mid-sentence and squeezed every pause to 0.13 s; it sounded unnatural and lost connecting lines.
# Writes dialogue_edl_part<N>.json (the committed cut list for that part) and prints the running time.
# usage: python3 -I tools/dialogue/dialogue_edl.py <part 1|2>   (needs build-audio/raw.wav; see build.sh)
import json, os, sys, numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
W = json.load(open(os.path.join(ROOT, 'transcript', 'dji_0297.words.json')))
x, sr = sf.read(os.path.join(ROOT, 'build-audio', 'raw.wav'), dtype='float32')
m = x.mean(1); h = sr // 200  # 5 ms frames
R = 20 * np.log10(np.sqrt(np.convolve(m ** 2, np.ones(h * 4) / (h * 4), 'same'))[::h] + 1e-6)
FLOOR = np.percentile(R, 8)   # the room's level between words
THR = FLOOR + 10              # speech is anything 10 dB over the room

PRE, POST = 0.05, 0.12        # padding into the room tone at a hard in / out
MAXP, KEEP = 0.55, 0.40       # between two kept words, only a pause over 0.55 s shrinks, to 0.40 s
GAP = {'comma': 0.30, 'stop': 0.40, 'end': 0.0}  # silence after a piece, by how it ends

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

# (first word, last word, gap after) -- every piece each part keeps, in order. Cuts fall only between sentences.
# The talk runs 108 s told whole, so it is a two-part series, split at the title line: Part 1 ends on it as a
# cliffhanger, and Part 2 opens on it as a recap.
PARTS = {
  1: [  # "Why MFCD" -- from the first idea to the first, irregular flakes
    # So, when Sameer and I started, we wanted to deliver the goodness of raw with the convenience of dry extruded food.
    # But the problem was: raw food, even if it is made scientifically, is very difficult to store, to transport, and
    # to handle. So, we developed MFCD. Now, in our beta versions, we actually put the product in and it came out as
    # dry powder form. And we were very happy.
    (0, 70, 'stop'),
    #   cut: "Even this was good for us at that stage, right?" (says "we were very happy" again)
    # So when we turned industrial,
    (81, 85, 'comma'),
    #   cut: "we actually put all of these products." (a false start; he restarts with "We had")
    # We had, I think, close to about three hundred kilos, five hundred kilos to start with, to experiment. And what
    # went in, even after 36 hours, would come out pretty much exactly how it went in. Absolutely no drying at all.
    (93, 133, 'stop'),
    #   cut: "Absolutely no dehydration that could really be shelf-stable." (says "no drying at all" again; keeps
    #   Part 1 under a minute)
    # So that got us thinking. So we went back, and every step of our process was redesigned. We even had to intervene
    # during the drying process itself.
    (142, 168, 'end'),
    #   cut (build 5, client, 19 Dec 2026): "And then, as a consequence, we got irregular sized flakes, irregular shaped."
    #   He stumbles on it ("got…" stretches to 0.9 s, "sized" comes out as "side"), as at Part 2's old opening, so
    #   Part 1 now ends on the sentence before it, and the title "The flake was a consequence." comes back over it.
  ],
  2: [  # "The flake" -- from irregular flakes to the shape customers trusted
    # Build 2 (client, 16 Dec 2026): Part 2 no longer opens on the recap "As a consequence, we got irregular sized
    # flakes, irregular shaped." He stumbles there ("got…" stretches to 0.9 s and "sized" comes out as "side"), and
    # re-splicing those words would stitch a sentence. It opens on his next sentence, minus its leading "But" (as the
    # recap dropped its leading "And then,"), which still recaps the irregular flakes:
    # The first year, we actually went to the market with irregular shapes. But then when we took customer
    # feedback, the customers always felt that the product was not sophisticated or advanced enough for them to believe
    # that you can't come up with a shape. So we went back to drawing board.
    (182, 232, 'stop'),
    #   cut: "And then we made some interventions again. And then we actually did the MFCD itself." (filler; the next
    #   sentence says what they did)
    # We broke down that process further, by which we were able to, at a particular time, cut the meat, because cutting
    # meat is damn difficult. The dried meat, especially, because it's very fibrous, it doesn't really cut clean. So,
    # when we then went back to the stage, and we actually made it in such a way that we could make this into a kind of
    # regularised shape and form, and that is how we actually came up with the flakes. This story is actually quite
    # unique, because it came out of the challenges that we had to face, during our mission to deliver the goodness of raw.
    (248, 354, 'end'),
  ],
}
# in-points set by hand from the 10 ms levels, where the automatic one clips a word
IN_AT = {182: 73.28}   # "the": "But" fades out by 73.27 (only 60 ms apart; no pause for the automatic in-point)

PART = int(sys.argv[1]) if len(sys.argv) > 1 else 1
PIECES = PARTS[PART]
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

# What the picture shows in the silence after a piece (tools/shots.py): the take running on past the out-point, or
# the take's lead-in to the next piece. Run-on keeps his motion, so it wins unless he is already speaking there
# (he would be mouthing a cut line); then the lead-in, if that is quieter.
def speech(a, b): r = R[fr(a):fr(b)]; return float((r > THR).mean()) if len(r) else 0.0
for e, n in zip(out, out[1:]):
    g = n['film_in'] - e['film_out']
    if g > 0.01:
        on, pre = speech(e['src_out'], e['src_out'] + g), speech(n['src_in'] - g, n['src_in'])
        e['gap_picture'] = 'run-on' if on == 0 or on <= pre else 'lead-in'

for s in out:
    print(f"{s['id']:>5} src {s['src_in']:7.2f}-{s['src_out']:7.2f}  film {s['film_in']:6.2f}-{s['film_out']:6.2f}  {s['words'][:62]}" + (f"  [gap: {s['gap_picture']}]" if 'gap_picture' in s else ''))
json.dump(out, open(os.path.join(HERE, f'dialogue_edl_part{PART}.json'), 'w'), indent=1)
kept = sum(len(W[i:j + 1]) for i, j, _ in PIECES)
print(f'part {PART}: speech ends at film {out[-1]["film_out"]:.2f} s; {kept} of {len(W)} words kept; room floor {FLOOR:.1f} dB')
