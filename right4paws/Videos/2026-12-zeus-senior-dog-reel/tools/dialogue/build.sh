#!/usr/bin/env bash
# Rebuilds project/assets/audio/dialogue.wav from the camera files in footage/ (git-ignored; Drive IDs in source-brief.md).
# dialogue_edl.json is the cut list (film and source times for every segment); dialogue_edl.py is how its points
# were found (speech onsets/offsets on 5 ms levels) and rewrites it, so only run that to re-cut.
set -euo pipefail
cd "$(dirname "$0")/../.."
W=build-audio; mkdir -p "$W"
for c in 0354 0356; do
  ffmpeg -v error -y -i footage/dji_$c.mp4 -vn -ac 2 -ar 48000 "$W/a_$c.wav"
done
python3 -I - "$W" <<'PY'
import sys, numpy as np, soundfile as sf
W = sys.argv[1]
for c in ('0354', '0356'):
    x, sr = sf.read(f'{W}/a_{c}.wav', dtype='float32'); m = x.mean(1); h = sr // 200  # 5 ms
    r = 20 * np.log10(np.sqrt(np.convolve(m ** 2, np.ones(h * 4) / (h * 4), 'same'))[::h] + 1e-6)
    np.save(f'{W}/rms5_{c}.npy', r)
PY
python3 -I tools/dialogue/render_dialogue.py
ffmpeg -v error -y -i "$W/dialogue_raw.wav" -af "highpass=f=80,afftdn=nr=8:nf=-42,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 -c:a pcm_s16le project/assets/audio/dialogue.wav
echo "wrote project/assets/audio/dialogue.wav"
