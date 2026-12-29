import glob
import itertools
import json
import os
import sys

import numpy as np
from PIL import Image

parts_dir, composite, out = sys.argv[1:4]
order = sys.argv[4].split(',') if len(sys.argv) > 4 else None
comp = np.asarray(Image.open(composite).convert('RGBA')).astype(float)
names = [os.path.basename(f)[:-4] for f in sorted(glob.glob(os.path.join(parts_dir, '*.png')))]
place_path = os.path.join(out, 'place.json')

if os.path.exists(place_path):
    place = json.load(open(place_path))
else:
    place = {}
    for n in names:
        p = np.asarray(Image.open(os.path.join(parts_dir, n + '.png')).convert('RGBA')).astype(float)
        ys, xs = np.nonzero(p[..., 3] > 200)
        best = None
        for dy in range(-130, 131):
            for dx in range(-110, 111):
                y2, x2 = ys + dy, xs + dx
                ok = (y2 >= 0) & (y2 < comp.shape[0]) & (x2 >= 0) & (x2 < comp.shape[1])
                if ok.sum() < len(xs) * 0.95:
                    continue
                c = comp[y2[ok], x2[ok]]
                d = np.abs(c[:, :3] - p[ys[ok], xs[ok], :3]).sum(1)
                m = ((d < 40) & (c[:, 3] > 200)).sum() / len(xs)
                if best is None or m > best[0]:
                    best = (float(m), dx, dy)
        place[n] = list(best)
        print(n, best)
    json.dump(place, open(place_path, 'w'))

layers = {}
for n, (m, dx, dy) in place.items():
    p = Image.open(os.path.join(parts_dir, n + '.png')).convert('RGBA')
    layer = Image.new('RGBA', p.size, (0, 0, 0, 0))
    layer.paste(p, (dx, dy), p)
    layers[n] = layer
arr = {n: np.asarray(l).astype(float) for n, l in layers.items()}

for a, b in itertools.combinations(sorted(arr), 2):
    ov = (arr[a][..., 3] > 230) & (arr[b][..., 3] > 230)
    if ov.sum() < 15:
        continue
    da = np.abs(arr[a][ov][:, :3] - comp[ov][:, :3]).sum(1)
    db = np.abs(arr[b][ov][:, :3] - comp[ov][:, :3]).sum(1)
    print(f'{a:18s} {b:18s} 겹침 {ov.sum():5d}  {a} 위 {(da < db - 10).sum():5d}  {b} 위 {(db < da - 10).sum():5d}')

if order:
    canvas = Image.new('RGBA', layers[order[0]].size, (0, 0, 0, 0))
    for n in order:
        canvas.alpha_composite(layers[n])
    o = np.asarray(canvas).astype(float)
    vis = (comp[..., 3] > 200) | (o[..., 3] > 200)
    print('순서 합성과 합본의 보이는 픽셀 평균 색 차', np.abs(o[..., :3] - comp[..., :3]).sum(2)[vis].mean())
    canvas.save(os.path.join(out, 'order_composite.png'))
