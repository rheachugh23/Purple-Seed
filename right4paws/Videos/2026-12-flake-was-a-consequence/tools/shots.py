# The shot list for each part of "The flake was a consequence", and the maths every tool shares: where each shot
# starts and ends in the film, which source frame sits under a film time, and each shot's crop, framed on Dhanu's head
# (W two-shot as filmed, M medium, C close; tools/track_dhanu.py finds his head by his polo).
# Used by tools/rough_cut.py (script gate), tools/stills.py (storyboard stills) and, at the build, the footage proxies.
#   from shots import load; cut = load(1); cut.spans, cut.crop(span), cut.src_time(t)
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from track_dhanu import measure

ROOT = os.path.join(HERE, '..')
SRC = os.path.join(ROOT, 'footage', 'dji_0297.mp4')
# Crops of the 1728x3072 source (W is the whole frame): width, height, where his head sits across (0-1), and how far
# above the top of his polo the crop starts. T is the medium crop with Dhanu lower and to the right, leaving clean wall
# top-left (inside the Reels safe zone) for the title, the name card, the 36-hour count and the MFCD bar.
FRAMING = {'C': (640, 1138, 0.55, 480), 'M': (880, 1564, 0.55, 545), 'T': (880, 1564, 0.70, 757)}
END_HOLD = {1: 3.3, 2: 2.5}                   # each part runs on this long after its last word
SNAP = 0.15                                   # see Cut.__init__
HALF = 0.5 / 30 + 1e-6                        # half a frame at 30 fps (see Cut.src_time)

# (first word of the sentence, or a word inside it, where the shot starts; framing or card label). END_CARD starts a
# card just after the last word.
END_CARD = -1
SHOTS = {
  1: [
    (0, 'T'),                                   # So, when Sameer and I started... (title, then name card)
    (21, 'C'),                                  # But the problem was: raw food,
    (33, 'M'),                                  # is very difficult to store, to transport, and to handle. (build 2: was plate 1)
    (43, 'C'),                                  # So, we developed MFCD.
    (47, 'M'),                                  # Now, in our beta versions...
    (66, 'C'),                                  # And we were very happy.
    (81, 'Higgsfield 2|industrial drying room'), # So when we turned industrial,
    (93, 'C'),                                  # we had, I think... 300 kilos, 500 kilos to start with, to experiment. (build 2)
    (111, 'T'),                                 # And what went in, even after 36 hours... (36 hrs count)
    (129, 'C'),                                 # Absolutely no drying at all.
    (142, 'W'),                                 # So that got us thinking. So we went back...
    (159, 'C'),                                 # We even had to intervene (build 2: was the door)
    (164, 'T'),                                 # during the drying process itself. (title returns; build 5: the stumbled
                                                #   "as a consequence" line after it is cut). Cut on the join at "during".
    (END_CARD, 'End card|Part 2: how the flake got its shape'),
  ],
  2: [
    (182, 'T'),                                 # The first year... But then when we took customer feedback, the
                                                #   customers always felt (title + Part 2 pill, then name card). Build 2:
                                                #   the recap line is gone, so T holds both sentences (W and M went).
    (205, 'C'),                                 # that the product was not sophisticated or advanced enough...
    (226, 'Higgsfield 3|drawing board'),        # So we went back to drawing board.
    (254, 'T'),                                 # ...by which we were able to, at a particular time, cut the meat... (MFCD bar)
    (273, 'C'),                                 # The dried meat, especially...
    (286, 'M'),                                 # So, when we then went back to the stage, and we actually made it...
    (305, 'C'),                                 # ...that we could make this into a kind of regularised shape and form,
    (317, 'Brand frame|the real flakes in their bowl'),  # and that is how we actually came up with the flakes.
    (328, 'M'),                                 # This story is actually quite unique...
    (346, 'End card|Raw made right. + logo'),  # during our mission to deliver the goodness of raw.
  ],
}

class Cut:
    def __init__(self, part):
        self.part = part
        self.E = E = json.load(open(os.path.join(ROOT, 'tools', 'dialogue', f'dialogue_edl_part{part}.json')))
        W = json.load(open(os.path.join(ROOT, 'transcript', 'dji_0297.words.json')))
        self.shots = SHOTS[part]
        self.end = round(E[-1]['film_out'] + END_HOLD[part], 3)
        # a shot starts in the silence just before its first word (or on the piece's own in-point)
        starts = []
        for wi, _ in self.shots:
            if wi == END_CARD: starts.append(round(E[-1]['film_out'] + 0.3, 3)); continue
            t = self.film_of_src(W[wi]['start'])
            piece_ins = [s['film_in'] for s in E if s['film_in'] <= t + 0.25]
            st = round(max(t - 0.12, piece_ins[-1] if piece_ins else 0.0), 3) if t > 0.2 else 0.0
            # a shot change within SNAP of a jump in the cut moves onto the jump, so the jump hides in the cut
            near = [s['film_in'] for s in E if abs(s['film_in'] - st) <= SNAP and s['film_in'] <= t]
            starts.append(round(min(near, key=lambda x: abs(x - st)), 3) if near else st)
        self.spans = [(a, b, k) for (a, (_, k)), b in zip(zip(starts, self.shots), starts[1:] + [self.end])]
        self._crops = {}

        # The picture's map, film time -> source time, as contiguous segments (film_a, film_b, src_a). Each piece is one;
        # the silence after a piece is the take running on or the next piece's lead-in, as dialogue_edl.py chose.
        segs, prev_end = [], 0.0
        for k, s in enumerate(E):
            a, src = s['film_in'], s['src_in']
            if k and E[k - 1].get('gap_picture') == 'lead-in':
                src -= a - prev_end; a = prev_end
            elif k and a > prev_end:                        # run-on: the piece before reaches to this one
                segs[-1] = (segs[-1][0], a, segs[-1][2])
            segs.append((a, s['film_out'], src)); prev_end = s['film_out']
        segs[-1] = (segs[-1][0], 1e9, segs[-1][2])         # the last piece runs on (under the end card)
        if segs[0][0] > 0: segs[0] = (0.0, segs[0][1], segs[0][2] - segs[0][0])
        self.segs = segs

    def film_of_src(self, t):
        for s in self.E:
            if s['src_in'] - 0.2 <= t <= s['src_out']: return s['film_in'] + max(0.0, t - s['src_in'])
        raise ValueError(t)

    def src_time(self, t):  # the source frame under film time t
        # Half a frame of slack: a frame time rounded to just before a segment's start belongs to that segment. Without
        # it (builds 1-4), a frame 3-12 ms early ran on from the piece before, and whole shots showed a cut line.
        for a, b, src in self.segs:
            if a - HALF <= t < b - HALF: return src + (t - a)
        return self.segs[-1][2] + (t - self.segs[-1][0])

    def crop(self, span):  # (x, y, w, h) in the source, or None for W and cards
        a, b, kind = span
        if kind not in FRAMING: return None
        if (a, b) not in self._crops:  # framed on his head: look-room on the left (he faces the interviewer), eyes ~30% down
            m = [measure(self.src_time(t)) for t in np.linspace(a + 0.1, b - 0.1, 3)]
            cx = np.mean([x for x, _ in m if x]); sh = np.median([y for _, y in m if y])
            w, h, across, above = FRAMING[kind]
            self._crops[(a, b)] = (int(np.clip(cx - across * w, 0, 1728 - w)), int(np.clip(sh - above, 0, 3072 - h)), w, h)
        return self._crops[(a, b)]

def load(part): return Cut(int(part))
