#!/usr/bin/env bash
# Rebuilds project/assets/audio/dialogue.wav from the camera files in footage/ (git-ignored; Drive IDs in source-brief.md).
# dialogue_edl.json is the cut list (film and source times for every segment); dialogue_edl.py is how its points
# were found (speech onsets/offsets on 5 ms levels) and rewrites it, so only run that to re-cut.
#
# Cleanup (build 2, after "background disturbance" feedback): each camera track is high-passed at 90 Hz (wind and
# traffic rumble) and run through RNNoise with a speech model (hiss, birds, rustle, distant voices) before the cut,
# so the room tone that fills the gaps is cleaned too. arnndn outputs one 480-sample frame late; the atrim puts
# every splice back on its word. After the cut: a 1.5 dB presence lift at 4.5 kHz (the noise model takes a little
# of the top end), a light compressor, and loudness to -16 LUFS.
set -euo pipefail
cd "$(dirname "$0")/../.."
W=build-audio; mkdir -p "$W"
DENOISE="highpass=f=90,arnndn=m=tools/dialogue/models/sh.rnnn,atrim=start_sample=480,asetpts=PTS-STARTPTS"
MASTER="equalizer=f=4500:t=q:w=0.9:g=1.5,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"
for c in 0354 0356; do
  ffmpeg -v error -y -i footage/dji_$c.mp4 -vn -ac 2 -ar 48000 "$W/raw_$c.wav"
  ffmpeg -v error -y -i "$W/raw_$c.wav" -af "$DENOISE" -ar 48000 -c:a pcm_f32le "$W/a_$c.wav"
done
python3 -I - "$W" <<'PY'
import sys, numpy as np, soundfile as sf
W = sys.argv[1]
for c in ('0354', '0356'):
    x, sr = sf.read(f'{W}/raw_{c}.wav', dtype='float32'); m = x.mean(1); h = sr // 200  # 5 ms, on the uncleaned track
    r = 20 * np.log10(np.sqrt(np.convolve(m ** 2, np.ones(h * 4) / (h * 4), 'same'))[::h] + 1e-6)
    np.save(f'{W}/rms5_{c}.npy', r)
PY
python3 -I tools/dialogue/render_dialogue.py "$W"
ffmpeg -v error -y -i "$W/dialogue_raw.wav" -af "$MASTER" -ar 48000 -c:a pcm_s16le project/assets/audio/dialogue.wav
echo "wrote project/assets/audio/dialogue.wav"
