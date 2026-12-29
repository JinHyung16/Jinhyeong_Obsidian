import re, collections, sys
p = sys.argv[1]
ULT = {'굵은광선', '바위방벽', '오룡'}
def dec(s):
    return re.sub(r'U([0-9a-f]{4})', lambda m: chr(int(m.group(1), 16)), s)
acc = collections.defaultdict(lambda: collections.defaultdict(list))
for line in open(p, encoding='utf-8'):
    f = line.rstrip('\n').split('\t')
    if f[0] != 'CFG':
        continue
    tot = 0
    for kv in f[5].split():
        k, v = kv.rsplit('=', 1)
        if dec(k) in ULT:
            continue
        tot += float(v) / 12
    acc[f[1]][f[2]].append(tot)
avg = {d: {s: sum(v) / len(v) for s, v in sc.items()} for d, sc in acc.items()}
paths = ['mainAll', 'mainBasic', 'oneSide', 'even']
for setn in ['B', 'A', 'C']:
    if setn + '_base' not in avg:
        continue
    b = avg[setn + '_base']
    base = b['wave'] + b['legion']
    best = max(avg[setn + '_' + d]['legion'] for d in paths)
    tots = []
    print(f'== 벌 {setn}')
    print('덱\t대열\t군단장\t합\t카드몫\t군단장비')
    print(f"base\t{b['wave']:.0f}\t{b['legion']:.0f}\t{base:.0f}")
    shares = []
    ratios = []
    for d in paths:
        a = avg[setn + '_' + d]
        t = a['wave'] + a['legion']
        tots.append(t)
        sh = (t - base) / 6 / t * 100
        r = best / a['legion']
        shares.append(sh)
        ratios.append(r)
        print(f"{d}\t{a['wave']:.0f}\t{a['legion']:.0f}\t{t:.0f}\t{sh:.1f}%\t{r:.2f}")
    print(f"덱길 {max(tots)/min(tots):.2f}  카드 {min(shares):.1f}~{max(shares):.1f}  군단장 {max(ratios):.2f}")
