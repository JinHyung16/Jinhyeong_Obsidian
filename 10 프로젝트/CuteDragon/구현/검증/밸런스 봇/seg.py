import re, sys

def dec(s):
    return re.sub(r'U([0-9a-f]{4})', lambda m: chr(int(m.group(1), 16)), s)

def parse(path):
    lines = open(path, encoding='utf-8').read().splitlines()
    nodes = {}
    out = []
    for ln in lines:
        p = ln.split('\t')
        if len(p) > 3 and p[1] == 'NODE':
            nodes[p[2]] = p[3]
        if len(p) > 5 and p[1] == 'SEG':
            dur = float(p[3].split()[1])
            dm = dict((dec(k), float(v.split('(')[0])) for k, v in re.findall(r'(\S+)=([0-9.]+\(\d+%\))', p[5]))
            out.append((p[2], nodes.get(p[2], '?'), dur, dm))
    return out

def summary(path, skill='가시부채'):
    segs = parse(path)
    agg = {}
    for f, kind, dur, dm in segs:
        if sum(dm.values()) <= 0:
            continue
        k = 'LEGION' if kind == 'LEGION' else ('ELITE' if 'Elite' in kind or 'Boss' in kind else 'WAVE')
        a = agg.setdefault(k, [0.0, 0.0, 0.0])
        a[0] += dur; a[1] += dm.get(skill, 0.0); a[2] += sum(dm.values())
    for k, (dur, sd, tot) in agg.items():
        print('%s\tdur %.1f\t%s dps %.0f\tshare %.0f%%\ttotal dps %.0f' % (k, dur, skill, sd / dur, sd / tot * 100, tot / dur))
    for ln in open(path, encoding='utf-8'):
        if '\tEND\t' in ln:
            print(dec(ln.strip()))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print('==', p)
        summary(p)
