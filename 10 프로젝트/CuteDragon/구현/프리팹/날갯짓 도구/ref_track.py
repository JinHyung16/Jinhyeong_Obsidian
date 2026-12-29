import json
import math
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np
from PIL import Image
from scipy import ndimage

HUE = (30, 80)
MIDLINE = 198

video, start, crop, root, mid_start, inner_start, period, key_start, out = sys.argv[1:10]
cx, cy, cw, ch = map(int, crop.split(','))
root = np.array(list(map(float, root.split(','))))
mid_start = np.array(list(map(float, mid_start.split(','))))
inner_start = np.array(list(map(float, inner_start.split(','))))
period = int(period)
key_start = int(key_start)
os.makedirs(out + '/frames', exist_ok=True)
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-y', '-ss', start, '-t', str(period / 30 + 0.2), '-i', video,
                '-vf', f'fps=30,crop={cw}:{ch}:{cx}:{cy},scale={cw * 2}:-1', out + '/frames/r%03d.png'], check=True)
files = sorted(os.listdir(out + '/frames'))[:period]


def blobs(path):
    im = np.asarray(Image.open(path).convert('RGB')).astype(float) / 255
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    mx = im.max(2); mn = im.min(2); d = mx - mn + 1e-6; s = d / (mx + 1e-6)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    m = (h > HUE[0]) & (h < HUE[1]) & (s > 0.25) & (mx > 0.35)
    m[:, :40] = False
    m[:, MIDLINE - 8:] = False
    m = ndimage.binary_dilation(m, iterations=1)
    lab, n = ndimage.label(m)
    out = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(xs) >= 8:
            out.append(np.array([xs.mean(), ys.mean(), len(xs)]))
    return out


comps = [blobs(out + '/frames/' + f) for f in files]
wrist = []
for cs in comps:
    c = [c for c in cs if c[0] > root[0] - 40 and c[1] < root[1] - 13]
    wrist.append(max(c, key=lambda c: c[2])[:2] if c else None)
outer = [min([c for c in cs if c[2] >= 30], key=lambda c: c[0])[:2] for cs in comps]


def track(start_point):
    pos = {}
    prev = np.array(start_point)
    for k in range(period):
        cand = [c[:2] for c in comps[k] if np.linalg.norm(c[:2] - prev) < 22 and np.linalg.norm(c[:2] - outer[k]) > 8
                and (wrist[k] is None or np.linalg.norm(c[:2] - wrist[k]) > 8)]
        if cand:
            p = min(cand, key=lambda c: np.linalg.norm(c - prev))
            pos[k] = p
            prev = p
    return pos


def fill(dct):
    arr = np.full((period, 2), np.nan)
    for k, v in dct.items():
        arr[k] = v
    idx = np.arange(period)
    for j in range(2):
        ok = ~np.isnan(arr[:, j])
        arr[:, j] = np.interp(idx, np.concatenate([idx[ok] - period, idx[ok], idx[ok] + period]), np.concatenate([arr[ok, j]] * 3))
    return arr


def smooth(a):
    k = np.array([1, 2, 3, 2, 1], float); k /= k.sum()
    return np.stack([np.convolve(np.concatenate([a[-2:, j], a[:, j], a[:2, j]]), k, 'valid') for j in range(2)], 1)


W = smooth(fill({k: v for k, v in enumerate(wrist) if v is not None}))
O = smooth(fill(dict(enumerate(outer))))
M = smooth(fill(track(mid_start)))
I = smooth(fill(track(inner_start)))


def ang(v):
    return math.degrees(math.atan2(-v[1], v[0])) % 360


rows = []
for k in range(period):
    rows.append([ang(W[k] - root), ang(O[k] - W[k]), ang(M[k] - W[k]), ang(I[k] - W[k]),
                 np.linalg.norm(W[k] - root), np.linalg.norm(O[k] - W[k]), np.linalg.norm(M[k] - W[k]), np.linalg.norm(I[k] - W[k])])
R = np.array(rows)
json.dump({'rows': R.tolist()}, open(out + '/refbones.json', 'w'))
lines = []
for i in range(period + 1):
    k = (key_start + i) % period
    d = [((R[k, j] - R[0, j] + 180) % 360) - 180 for j in range(4)]
    s = [R[k, 4 + j] / R[0, 4 + j] for j in range(4)]
    lines.append(','.join(f'{v:.3f}' for v in d + s))
open(out + '/keys.csv', 'w').write('\n'.join(lines))
print('keys.csv', len(lines), '줄')
