"""Arrange ElevenLabs take C to the re-edit. Film time F, track time T (beat grid: 120.2 BPM, drop/bar at T=15.013)."""
import sys, numpy as np, soundfile as sf, subprocess
from scipy.signal import butter, sosfilt
src, out = sys.argv[1], sys.argv[2]
SR = 48000
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
y = np.frombuffer(raw, dtype=np.float32).reshape(-1,2).copy()
DUR = 34.16
mix = np.zeros((int(round(DUR*SR)),2), np.float32)
def S(t): return int(round(t*SR))
def place(F0, T0, T1, gain_db=0.0, fade_in=0.005, fade_out=0.005):
    seg = y[S(T0):S(T1)].copy() * (10**(gain_db/20))
    n=len(seg); fi=S(fade_in); fo=S(fade_out)
    if fi: seg[:fi] *= np.linspace(0,1,fi)[:,None]
    if fo: seg[n-fo:] *= np.linspace(1,0,fo)[:,None]
    a=S(F0); b=min(a+n, len(mix)); mix[a:b] += seg[:b-a]
    return seg
DROP_T = 15.013; DROP_F = 10.80; OFF = DROP_T - DROP_F   # 4.213
INTRO_GAIN = 9.0   # lift the sparse "calculating" build so it reads under the VO
# A: intro build F 0 -> 10.80 (contains the track's own 1 s stop at F 9.79-10.79)
a_seg = place(0.0, OFF, 13.90, gain_db=INTRO_GAIN, fade_in=0.35, fade_out=0.0)
# from the track's stop (T 13.90) to the drop, no lift: the pickup into the drop stays at its own level
place(13.90 - OFF, 13.90, DROP_T - 0.003, gain_db=0.0, fade_in=0.0, fade_out=0.003)
# B: drop and groove F 10.80 -> 25.30
place(DROP_F, DROP_T, OFF + 25.30, fade_in=0.002, fade_out=0.004)
# Breakdown under the countdown F 25.30 -> 27.62: same groove continued, low-passed and pulled down, fading out
seg = y[S(OFF+25.30):S(OFF+27.62)].copy()
sos = butter(4, 380, btype="low", fs=SR, output="sos")
lp = sosfilt(sos, seg, axis=0).astype(np.float32) * 10**(-1.0/20)
n=len(seg); x=np.arange(n)/SR
w = np.clip(x/0.10, 0, 1)[:,None]                  # 0.1 s from dry into the filter
bd = seg*(1-w) + lp*w
env = np.ones(n); f0=S(1.85); env[f0:] = np.linspace(1,0,n-f0)   # fade out over the last ~0.47 s
bd *= env[:,None]
mix[S(25.30):S(25.30)+n] += bd
# C: burst on the cut to the auditorium F 28.00 -> 32.00 from bar T 19.013
place(28.00, 19.013, 23.013, fade_in=0.002, fade_out=0.010)
# D: the track's own ending bar (hits on 1-2-3, then the ringing tail) F 32.00 -> end
d = place(32.00 - 0.010 + 0.010, 31.013, 31.013 + (DUR - 32.00), fade_in=0.010, fade_out=0.30)
peak = np.abs(mix).max(); print("peak dBFS", 20*np.log10(peak))
sf.write(out, mix, SR, subtype="FLOAT")
# Deliver at the mix level: groove at about -25 LUFS (VO is -17.5), written as 24-bit PCM.
MASTER_DB = float(sys.argv[3]) if len(sys.argv) > 3 else -12.8
out_lvl = mix * 10**(MASTER_DB/20)
print("delivered peak dBFS", 20*np.log10(np.abs(out_lvl).max()))
sf.write(out.replace(".wav", "_mixlevel.wav"), out_lvl, SR, subtype="PCM_24")
