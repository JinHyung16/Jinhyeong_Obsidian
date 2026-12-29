from PIL import Image
import numpy as np, json, math
from scipy import ndimage
from scipy.spatial import Delaunay

import sys
SRC = sys.argv[1].rstrip('/') + '/'
OUT = sys.argv[2].rstrip('/') + '/'
H = 256

place = json.load(open(OUT + 'place.json'))
if 'c_1_tail' in place:
    place['c_2_tail'] = place.pop('c_1_tail')

ORDER = {'c_2_dress_l': -2, 'c_2_dress_shawl': -1, 'c_2_body': 0, 'c_2_dress_r': 1, 'c_2_dress': 2, 'c_2_front-hair': 3,
         'c_2_arm_l': 4, 'c_2_arm_r': 4, 'c_2_head': 5, 'c_2_hair_l': 6, 'c_2_hair_r': 7, 'c_2_wing_l': 8,
         'c_2_wing_r': 8, 'c_2_tail': 9}
NODE = {'c_2_dress_shawl': 'shawl', 'c_2_body': 'body', 'c_2_front-hair': 'bang', 'c_2_arm_l': 'arm_left',
        'c_2_arm_r': 'arm_right', 'c_2_dress': 'dress', 'c_2_dress_l': 'dress_left', 'c_2_dress_r': 'dress_right',
        'c_2_head': 'head', 'c_2_hair_l': 'hair_left', 'c_2_hair_r': 'hair_right', 'c_2_wing_l': 'wing_left',
        'c_2_wing_r': 'wing_right', 'c_2_tail': 'tail'}


def wing_left_bones():
    R = (170.5, 123.5); W = (143.0, 92.0)
    E = (R[0] + 0.47 * (W[0] - R[0]), R[1] + 0.47 * (W[1] - R[1]))
    return [
        ('upper', None, R, E), ('forearm', 'upper', E, W),
        ('outer_1', 'forearm', W, (124, 103)), ('outer_2', 'outer_1', (124, 103), (104, 118)),
        ('outer_3', 'outer_2', (104, 118), (91, 139)), ('outer_claw', 'outer_3', (91, 139), (86, 162)),
        ('middle_1', 'forearm', W, (131, 115)), ('middle_2', 'middle_1', (131, 115), (120, 137)),
        ('middle_claw', 'middle_2', (120, 137), (114, 160)),
        ('inner_1', 'forearm', W, (146, 117)), ('inner_2', 'inner_1', (146, 117), (150, 137)),
        ('inner_claw', 'inner_2', (150, 137), (154, 152)),
    ]


def mirror(bones):
    f = lambda p: (256.0 - p[0], p[1])
    return [(n, par, f(a), f(b)) for n, par, a, b in bones]


def centerline(mask, count):
    ys, xs = np.nonzero(mask)
    pts = np.stack([xs + 0.5, ys + 0.5], 1)
    c = pts.mean(0)
    u, s, vt = np.linalg.svd(pts - c, full_matrices=False)
    axis = vt[0]
    if axis[1] < 0:
        axis = -axis
    t = (pts - c) @ axis
    lo, hi = t.min(), t.max()
    samples = []
    for k in np.linspace(lo + 1, hi - 1, 24):
        sel = np.abs(t - k) < 2.5
        if sel.sum() > 0:
            samples.append(pts[sel].mean(0))
    samples = np.array(samples)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(samples, axis=0), axis=1))]
    targets = np.linspace(0, seg[-1], count + 1)
    joints = np.stack([np.interp(targets, seg, samples[:, 0]), np.interp(targets, seg, samples[:, 1])], 1)
    return [tuple(p) for p in joints]


def chain(prefix, joints, names=None):
    out = []
    for i in range(len(joints) - 1):
        n = names[i] if names else f'{prefix}_{i}'
        p = None if i == 0 else (names[i - 1] if names else f'{prefix}_{i - 1}')
        out.append((n, p, joints[i], joints[i + 1]))
    return out


CHAIN = {'c_2_tail': ('tail_bone', 7), 'c_2_dress': ('dress_bone', 3), 'c_2_dress_l': ('dress_left_bone', 4),
         'c_2_dress_r': ('dress_right_bone', 4), 'c_2_dress_shawl': ('shawl_bone', 3),
         'c_2_hair_l': ('hair_left_bone', 2), 'c_2_hair_r': ('hair_right_bone', 2)}


def seg_dist(p, a, b):
    a = np.array(a); b = np.array(b); ab = b - a
    t = np.clip(((p - a) @ ab) / max(ab @ ab, 1e-6), 0, 1)
    q = a + t[:, None] * ab
    return np.linalg.norm(p - q, axis=1)


def mesh(mask):
    dil = ndimage.binary_dilation(mask, iterations=3)
    h, w = mask.shape
    pts = set()
    edge = dil & ~ndimage.binary_erosion(dil)
    ys, xs = np.nonzero(edge)
    for y, x in zip(ys, xs):
        if (x + y) % 3 == 0:
            pts.add((x + 0.5, y + 0.5))
    for y in range(0, h, 5):
        for x in range(0, w, 5):
            if dil[y, x]:
                pts.add((x + 0.5, y + 0.5))
    P = np.array(sorted(pts))
    tri = Delaunay(P)
    keep = []
    for s in tri.simplices:
        c = P[s].mean(0)
        if dil[min(h - 1, int(c[1])), min(w - 1, int(c[0]))]:
            keep.append(s)
    T = np.array(keep)
    used = np.unique(T)
    remap = -np.ones(len(P), int); remap[used] = np.arange(len(used))
    P = P[used]; T = remap[T]
    from collections import Counter
    cnt = Counter()
    for s in T:
        for a, b in ((s[0], s[1]), (s[1], s[2]), (s[2], s[0])):
            cnt[tuple(sorted((a, b)))] += 1
    E = [k for k, v in cnt.items() if v == 1]
    return P, T, E


def covered(P, T, mask):
    ys, xs = np.nonzero(mask)
    q = np.stack([xs + 0.5, ys + 0.5], 1)
    inside = np.zeros(len(q), bool)
    for s in T:
        a, b, c = P[s]
        v0, v1, v2 = c - a, b - a, q - a
        d00, d01, d11 = v0 @ v0, v0 @ v1, v1 @ v1
        d20, d21 = v2 @ v0, v2 @ v1
        den = d00 * d11 - d01 * d01
        if abs(den) < 1e-9:
            continue
        u = (d11 * d20 - d01 * d21) / den
        v = (d00 * d21 - d01 * d20) / den
        inside |= (u >= -0.02) & (v >= -0.02) & (u + v <= 1.02)
    return inside.mean()


parts = {}
for name, node in NODE.items():
    img = np.asarray(Image.open(SRC + name + '.png').convert('RGBA'))
    alpha = img[..., 3] > 8
    ys, xs = np.nonzero(alpha)
    x0, x1, y0, y1 = xs.min() - 1, xs.max() + 2, ys.min() - 1, ys.max() + 2
    rect = (int(x0), int(H - y1), int(x1 - x0), int(y1 - y0))
    m, dx, dy = place[name]
    part = {'node': node, 'order': ORDER[name], 'rect': rect, 'offset': (dx, dy)}
    bones = None
    if name == 'c_2_wing_l':
        bones = wing_left_bones()
    elif name == 'c_2_wing_r':
        bones = mirror(wing_left_bones())
    elif name in CHAIN:
        prefix, n = CHAIN[name]
        bones = chain(prefix, centerline(alpha, n))
    elif name in ('c_2_arm_l', 'c_2_arm_r'):
        side = 'left' if name.endswith('_l') else 'right'
        bones = chain(None, centerline(alpha, 2), [f'arm_{side}_upper', f'arm_{side}_lower'])
    if bones:
        sub = alpha[y0:y1, x0:x1]
        P, T, E = mesh(sub)
        cov = covered(P, T, sub)
        Pc = P + np.array([x0, y0])
        D = np.stack([seg_dist(Pc, a, b) for _, _, a, b in bones], 1)
        Wt = 1.0 / (D + 2.0) ** 4
        idx = np.argsort(-Wt, axis=1)[:, :4]
        top = np.take_along_axis(Wt, idx, 1)
        top = top / top.sum(1, keepdims=True)
        local = np.stack([P[:, 0], (y1 - y0) - P[:, 1]], 1)
        names = [b[0] for b in bones]
        world = {}
        blist = []
        for bn, par, a, b in bones:
            ang = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))
            ln = math.hypot(b[0] - a[0], b[1] - a[1])
            if par is None:
                pos = (a[0] - x0, (y1 - y0) - (a[1] - y0))
                rot = ang
            else:
                pa, pang = world[par]
                vx, vy = a[0] - pa[0], -(a[1] - pa[1])
                c, s = math.cos(math.radians(-pang)), math.sin(math.radians(-pang))
                pos = (vx * c - vy * s, vx * s + vy * c)
                rot = ang - pang
            world[bn] = (a, ang)
            blist.append({'name': bn, 'parent': names.index(par) if par else -1, 'pos': pos, 'rot': rot, 'len': ln,
                          'start': a, 'end': b, 'world_angle': ang})
        part.update({'bones': blist, 'verts': local.round(2).tolist(), 'tris': T.tolist(), 'edges': [list(e) for e in E],
                     'wi': idx.tolist(), 'ww': top.round(4).tolist(), 'coverage': float(cov)})
        print(name, 'bones', len(blist), 'verts', len(P), 'tris', len(T), 'coverage', round(cov, 4))
    parts[name] = part
json.dump(parts, open(OUT + 'rig.json', 'w'), default=lambda o: o.item() if hasattr(o, 'item') else list(o))

with open(OUT + 'rig.txt', 'w') as f:
    for name, p in parts.items():
        r = p['rect']
        f.write(f"P|{name}|{p['node']}|{p['order']}|{r[0]}|{r[1]}|{r[2]}|{r[3]}|{p['offset'][0]}|{p['offset'][1]}\n")
        if 'bones' not in p:
            continue
        for b in p['bones']:
            f.write(f"B|{b['name']}|{b['parent']}|{b['pos'][0]:.3f}|{b['pos'][1]:.3f}|{b['rot']:.3f}|{b['len']:.3f}\n")
        for v, wi, ww in zip(p['verts'], p['wi'], p['ww']):
            f.write('V|%.2f|%.2f|%s|%s\n' % (v[0], v[1], ','.join(map(str, wi)), ','.join('%.4f' % x for x in ww)))
        f.write('T|' + ','.join(str(i) for s in p['tris'] for i in s) + '\n')
        f.write('E|' + ','.join(str(i) for e in p['edges'] for i in e) + '\n')
