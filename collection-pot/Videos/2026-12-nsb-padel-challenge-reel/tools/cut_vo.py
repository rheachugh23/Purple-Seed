#!/usr/bin/env python3
"""Levels VO take A and cuts it into the 11 lines the film places one by one (project/assets/audio/vo/vo-01..11.wav).

    python3 tools/cut_vo.py

Levelling: high-pass 80 Hz, gentle compression, 1.1x tempo (the read ran 33.6 s against a 29 s script), loudness -14 LUFS.
Also cuts vo-12.wav, the pick-up line added in cut 2 of the film (16 Dec 2026), from its own take.
Each clip starts 60 ms before its speech and ends 120 ms after it, with 10 ms / 40 ms fades.
SPEECH = speech spans in the levelled take (s), measured from its loudness envelope.
"""
import os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "elevenlabs", "vo-take-a.mp3")
OUT = os.path.join(ROOT, "project", "assets", "audio", "vo")
LEVEL = "highpass=f=80,acompressor=threshold=-24dB:ratio=3:attack=5:release=80,atempo=1.1,loudnorm=I=-14:TP=-1.5:LRA=7"
SPEECH = [(0.153, 1.956), (2.386, 4.828), (5.179, 9.395), (9.642, 12.082), (12.349, 14.161), (14.411, 17.033),
          (17.318, 19.289), (19.558, 22.113), (22.420, 26.001), (26.255, 28.187), (28.454, 30.399)]
PRE, POST = 0.06, 0.12

os.makedirs(OUT, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    lev = os.path.join(tmp, "vo-lev.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-af", LEVEL, "-ac", "1", "-ar", "44100", lev], check=True)
    for i, (a, b) in enumerate(SPEECH, 1):
        s, e = max(0.0, a - PRE), b + POST
        d = e - s
        out = os.path.join(OUT, f"vo-{i:02d}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{d:.3f}", "-i", lev,
                        "-af", f"afade=t=in:d=0.01,afade=t=out:st={d - 0.04:.3f}:d=0.04", "-c:a", "pcm_s16le", out], check=True)
        print(f"vo-{i:02d}.wav  take {s:.3f}-{e:.3f}  ({d:.3f} s, speech starts {a - s:.3f} s in)")

# Pick-up line, recorded for cut 2 (16 Dec 2026); in cut 3 it closes the film: "Whatever you're collecting for... we're here for you."
# Same voice and model, its own request (take A of two). Same levelling, then a gain so it sits at the level of vo-10 and vo-11.
PICKUP = os.path.join(ROOT, "elevenlabs", "vo-pickup-take-a.mp3")
PICKUP_SPEECH = (0.193, 3.082)   # in the levelled pick-up (0.212-3.390 s in the take, / 1.1)
with tempfile.TemporaryDirectory() as tmp:
    lev = os.path.join(tmp, "pickup-lev.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", PICKUP, "-af", LEVEL, "-ac", "1", "-ar", "44100", lev], check=True)
    a, b = PICKUP_SPEECH
    s, e = max(0.0, a - PRE), b + POST
    d = e - s
    out = os.path.join(OUT, "vo-12.wav")
    gain = -0.7   # it came out 0.7 LU above vo-10 and vo-11 (-14.3, -14.8 LUFS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{d:.3f}", "-i", lev,
                    "-af", f"volume={gain}dB,afade=t=in:d=0.01,afade=t=out:st={d - 0.04:.3f}:d=0.04", "-c:a", "pcm_s16le", out], check=True)
    print(f"vo-12.wav  pick-up {s:.3f}-{e:.3f}  ({d:.3f} s, speech starts {a - s:.3f} s in, gain {gain} dB)")
