"""Shot list for the Zeus reel, and the proxy cutter.

Each shot is cut from the 10-bit HEVC camera files in ../footage/ (git-ignored,
Drive IDs in ../source-brief.md) to an 8-bit H.264 1080x1920 60 fps proxy (60 so the sped-up cuts, which resample time, stay smooth) in
../project/assets/footage/ (git-ignored). Crops are taken from the 1728x3072
source, so punch-ins keep full resolution.

  python3 tools/shots.py cut      # cut every proxy (skips ones that exist)
  python3 tools/shots.py html     # print the <video> clips for index.html
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOOT = os.path.join(HERE, '..', 'footage')
OUT = os.path.join(HERE, '..', 'project', 'assets', 'footage')
HANDLE = 0.2
FPS = 60
SRC_W, SRC_H = 1728, 3072

# id, film_in, film_out, clip, media_in, crop (x, y, w, h in source px) or None, note
SHOTS = [
    ('A', 0.000, 0.880, '0356', 14.500, None, 'cold open: Dhanu\'s grey beard and Zeus'),
    ('B', 0.880, 2.545, '0356', 3.040, None, 'Zeus\'s grey muzzle (sync)'),
    ('C1', 2.545, 4.385, '0354', 6.605, None, 'wide, Dhanu with Zeus (sync)'),
    ('C2', 4.385, 7.680, '0354', 9.035, None, 'wide, continued (sync, jump cut)'),
    ('D', 7.680, 10.210, '0342', 4.000, (320, 0, 1152, 2048), 'Zeus runs at the lens, 1.5x'),
    ('E', 10.210, 14.435, '0348', 15.000, (342, 52, 1234, 2194), 'Zeus noses along the path, 1.4x'),
    ('F', 14.435, 20.080, '0354', 19.380, None, 'Dhanu explains sniffing (sync)'),
    ('H', 20.080, 21.500, '0343', 3.600, (324, 0, 1080, 1920), 'Zeus running free, 1.6x'),
    ('G', 21.500, 23.760, '0348', 9.000, None, 'wide walk'),
    ('I', 25.910, 32.475, '0354', 40.890, None, 'Dhanu: not so common (sync)'),
    ('J', 32.475, 36.480, '0354', 47.705, (110, 148, 1330, 2364), 'Dhanu: don\'t put him in the corner, 1.3x punch (sync)'),
    ('K', 36.480, 40.250, '0354', 51.710, None, 'Dhanu: keep his lifestyle (sync)'),
    ('L', 40.250, 44.400, '0348', 11.000, None, 'walk, under the 40 -> 20 card'),
    ('M', 44.400, 47.050, '0348', 2.000, None, 'senses engaged'),
    ('N', 47.050, 48.650, '0343', 6.000, None, 'playtime'),
    ('O', 48.650, 52.050, '0348', 26.400, None, 'exercise, wide walk (runs on under the diet frame flood)'),
    ('Q', 54.200, 58.400, '0354', 72.045, None, 'Dhanu: younger for longer (sync)'),
    ('R', 58.400, 62.050, '0356', 5.600, None, 'hand on Zeus\'s head, eyes close (runs on under the end card flood)'),
]


def cut(shot):
    sid, fi, fo, clip, mi, crop, _ = shot
    dst = os.path.join(OUT, f'shot-{sid.lower()}.mp4')
    if os.path.exists(dst):
        return dst
    pre = min(HANDLE, mi)
    dur = (fo - fi) + pre + HANDLE
    vf = []
    if crop:
        x, y, w, h = crop
        vf.append(f'crop={w}:{h}:{x}:{y}')
    vf += ['scale=1080:1920:flags=lanczos', f'fps={FPS}', 'format=yuv420p']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{mi - pre:.3f}',
                    '-i', os.path.join(FOOT, f'dji_{clip}.mp4'), '-t', f'{dur:.3f}',
                    '-vf', ','.join(vf), '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-g', str(FPS), '-keyint_min', str(FPS),
                    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                    '-movflags', '+faststart', '-an', dst], check=True)
    return dst


def html():
    for sid, fi, fo, clip, mi, crop, note in SHOTS:
        pre = min(HANDLE, mi)
        print(f'      <!-- {sid}: {note} -->')
        print(f'      <video id="shot-{sid.lower()}" class="clip shot" data-start="{fi:.3f}" '
              f'data-duration="{fo - fi:.3f}" data-media-start="{pre:.3f}" data-track-index="0" '
              f'src="assets/footage/shot-{sid.lower()}.mp4" muted playsinline></video>')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:] == ['cut']:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(2) as ex:
            for d in ex.map(cut, SHOTS):
                print('ok', os.path.basename(d), flush=True)
    else:
        html()
