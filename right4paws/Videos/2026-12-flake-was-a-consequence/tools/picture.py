# The picture track of one part: Dhanu's footage cut by tools/dialogue/dialogue_edl_part<N>.json, in the framings of
# tools/shots.py, as one 1080x1920 30 fps video that lines up frame for frame with project/part<N>/assets/audio/dialogue.wav.
# Plate spans are black (the plates cut in hard over them). Under a brand frame or an end card the shot before runs on,
# because those flood in over the footage. A jump in the cut inside a shot (a shortened pause) gets a 3-frame dissolve,
# so it reads as a breath, not a jump. Rendered pieces are cached in the scratchpad, so a re-run only renders changes.
# usage: python3 -I tools/picture.py <part 1|2>   -> project/part<N>/assets/footage/picture.mp4
import hashlib, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shots import load, ROOT, SRC, FRAMING

os.chdir(ROOT)
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 1
FPS, MORPH = 30, 3
cut = load(PART)
OUT = f'project/part{PART}/assets/footage'; os.makedirs(OUT, exist_ok=True)
tmp = tempfile.mkdtemp(dir='/tmp/claude-0/s/665507137468/scratchpad' if os.path.isdir('/tmp/claude-0/s/665507137468/scratchpad') else None)
fr = lambda t: int(round(t * FPS))
ENC = ['-c:v', 'libx264', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-color_primaries', 'bt709',
       '-color_trc', 'bt709', '-colorspace', 'bt709', '-an']

CACHE = '/tmp/claude-0/s/665507137468/scratchpad/picture-cache'
os.makedirs(CACHE, exist_ok=True)

def render(src_t, frames, crop, dst, crf=10):
    key = hashlib.sha1(repr((round(src_t, 4), frames, crop, crf, FPS)).encode()).hexdigest()[:16]
    hit = os.path.join(CACHE, key + '.mp4')
    if os.path.exists(hit) and count(hit) == frames: shutil.copy(hit, dst); return
    _render(src_t, frames, crop, hit, crf); shutil.copy(hit, dst)

def count(f):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries',
                               'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

def _render(src_t, frames, crop, dst, crf):
    # tpad holds the last frame when a piece runs past the end of the take (Part 2's end card: the talk ends on "raw")
    vf = (f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]},' if crop else '') + \
         f'scale=1080:1920:flags=lanczos,fps={FPS},format=yuv420p,tpad=stop_mode=clone:stop=-1'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{src_t:.4f}', '-i', SRC, '-map', '0:v:0', '-vf', vf,
                    '-frames:v', str(frames)] + ENC + ['-crf', str(crf), dst], check=True)

files, prev = [], None
for i, sp in enumerate(cut.spans):
    a, b, kind = sp
    n = fr(b) - fr(a); dst = os.path.join(tmp, f's{i:02d}.mp4')
    if kind.startswith(('End card', 'Brand frame')) and prev is not None:   # the shot before runs on underneath
        render(cut.src_time(a), n, cut.crop(prev), dst); files.append(dst)
        print(f'{a:7.3f}-{b:7.3f} {kind[:11]:11s} {n:4d} frames, the shot before runs on', flush=True); continue
    if kind not in FRAMING and kind != 'W':
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black:s=1080x1920:r={FPS}',
                        '-frames:v', str(n)] + ENC + ['-crf', '10', dst], check=True)
        files.append(dst); continue
    crop, prev = cut.crop(sp), sp
    jumps = [e['film_in'] for e in cut.E if fr(a) < fr(e['film_in']) < fr(b)]
    edges = [fr(a)] + [fr(j) for j in jumps] + [fr(b)]
    subs = []
    for k, (fa, fb) in enumerate(zip(edges[:-1], edges[1:])):
        extra = MORPH if k < len(edges) - 2 else 0          # run on under the dissolve into the next piece
        f = os.path.join(tmp, f's{i:02d}_{k}.mp4')
        render(cut.src_time(fa / FPS), fb - fa + extra, crop, f)
        subs.append((f, fb - fa))
    if len(subs) == 1:
        shutil.move(subs[0][0], dst)
    else:                                                    # chain the dissolves
        inputs, chain, off, last = [], '', 0, '[0:v]'
        for k, (f, nf) in enumerate(subs):
            inputs += ['-i', f]
            if k == 0: off = nf; continue
            lab = f'[x{k}]'
            chain += f'{last}[{k}:v]xfade=transition=fade:duration={MORPH / FPS:.4f}:offset={off / FPS:.4f}{lab};'
            last, off = lab, off + nf
        subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', chain.rstrip(';'), '-map', last,
                        '-frames:v', str(n)] + ENC + ['-crf', '10', dst], check=True)
    files.append(dst)
    print(f'{a:7.3f}-{b:7.3f} {kind:3s} {n:4d} frames, {len(jumps)} dissolve(s) {crop or ""}', flush=True)

lst = os.path.join(tmp, 'list.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
dst = os.path.join(OUT, 'picture.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst] + ENC +
               ['-crf', '16', '-g', str(FPS), '-movflags', '+faststart', dst], check=True)
shutil.rmtree(tmp)
n = count(dst)
print('wrote', dst, n, 'frames =', round(n / FPS, 3), 's', '' if n == fr(cut.end) else f'(expected {fr(cut.end)}!)')
