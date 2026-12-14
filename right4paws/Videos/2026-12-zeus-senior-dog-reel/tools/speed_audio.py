"""Build the sped-up soundtrack for one speed:  python3 tools/speed_audio.py 1.1 build-audio/mix_1.1x.wav

The render's lossless mix (build-audio/mix_render.wav) is the dialogue at exactly unity plus the music and
effects, so subtracting project/assets/audio/dialogue.wav leaves the music and effects alone (checked: no
voice left, gain −0.0001). Each part gets the stretcher that suits it:
  - Dhanu's voice: ffmpeg atempo (WSOLA). Keeps its tone and level to 0.3 dB, keeps syllables crisp, and had
    the fewest speech-recognition errors in our test. Rubber Band lost 1.3–2.9 dB and smeared syllables a little.
  - Music and effects: Rubber Band (phase vocoder), which handles sustained notes better than WSOLA.
Each part is brought back to its original level (equal power per second), so the voice-to-music balance and
the loudness match the normal-speed film. Run from the video folder.
"""
import subprocess, sys, tempfile, os
import numpy as np, soundfile as sf

s, out = float(sys.argv[1]), sys.argv[2]
mix, sr = sf.read("build-audio/mix_render.wav", always_2d=True)
dlg, sr2 = sf.read("project/assets/audio/dialogue.wav", always_2d=True)
assert sr == sr2 == 48000
if dlg.shape[1] == 1: dlg = np.repeat(dlg, 2, 1)
n = len(mix); dlg = np.pad(dlg, ((0, max(0, n - len(dlg))), (0, 0)))[:n]
parts = {"voice": (dlg, f"atempo={s}"),
         "music": (mix - dlg, f"rubberband=tempo={s}:pitchq=quality:channels=together")}
m = int(round(n / s)); total = np.zeros((m, 2))
with tempfile.TemporaryDirectory() as tmp:
    for name, (x, af) in parts.items():
        a, b = f"{tmp}/{name}_in.wav", f"{tmp}/{name}_out.wav"
        sf.write(a, x.astype(np.float32), sr, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", af, "-c:a", "pcm_f32le", b], check=True)
        y, _ = sf.read(b, always_2d=True); y = np.pad(y, ((0, max(0, m - len(y))), (0, 0)))[:m]
        g = np.sqrt(np.mean(x**2) / np.mean(y**2))
        print(f"{name}: {af.split('=')[0]}, level corrected by {20*np.log10(g):+.2f} dB")
        total += g * y
print(f"{s}x: {m/sr:.3f} s, peak {20*np.log10(np.abs(total).max()):.1f} dBFS")
sf.write(out, total.astype(np.float32), sr, subtype="FLOAT")
